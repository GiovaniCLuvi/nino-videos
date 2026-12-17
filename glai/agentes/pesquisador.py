"""Agente PESQUISADOR da Glai: notícias de IA e ideias de post, sem IA paga.

Roda todo dia às 7h40 (workflow glai-agentes). Lê feeds RSS públicos (Google Notícias,
blogs oficiais, sites de tecnologia BR), dá nota para cada notícia pelos temas que
interessam ao @glai.ia (WhatsApp, Instagram, Claude, ChatGPT, Gemini, Meta AI, pequenos
negócios) e grava dados/glai/ideias.json com:
- as melhores notícias das últimas 48 h (título, fonte, link: SEMPRE com fonte no slide);
- 3 pautas evergreen do banco (glai/agentes/banco-pautas.json), girando por dia;
- a sugestão do dia (formato, paleta e palavra de CTA).
Quem escreve o carrossel é o Produtor (sessão do Claude) a partir deste arquivo.
"""
import hashlib, re, sys
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import quote
from xml.etree import ElementTree as ET

import requests

from base import DADOS, agora, iso, ler_json, gravar_json, normalizar, registrar_agente
from pathlib import Path

BANCO = Path(__file__).resolve().parent / "banco-pautas.json"
SAIDA = DADOS / "ideias.json"

GN = "https://news.google.com/rss/search?hl=pt-BR&gl=BR&ceid=BR:pt-419&q="
FEEDS = [
    ("Google Notícias", GN + quote("inteligência artificial WhatsApp when:2d")),
    ("Google Notícias", GN + quote("ChatGPT OR Claude OR Gemini OR \"Meta AI\" when:2d")),
    ("Google Notícias", GN + quote("Instagram novidade recurso when:2d")),
    ("Google Notícias", GN + quote("IA pequenas empresas atendimento when:3d")),
    ("Google Notícias", GN + quote("Anthropic Claude when:3d")),
    ("OpenAI", "https://openai.com/news/rss.xml"),
    ("Google", "https://blog.google/technology/ai/rss/"),
    ("Tecnoblog", "https://tecnoblog.net/feed/"),
    ("Canaltech", "https://canaltech.com.br/rss/"),
    ("Olhar Digital", "https://olhardigital.com.br/feed/"),
]

# tema -> (peso, palavras que marcam o tema, paleta sugerida pro carrossel)
TEMAS = {
    "whatsapp": (5, ["WHATSAPP", "ZAP"], "whatsapp"),
    "instagram": (4, ["INSTAGRAM", "REELS", "THREADS"], "meta"),
    "meta": (3, ["META AI", "META", "LLAMA", "MUSE", "ZUCKERBERG"], "meta"),
    "claude": (5, ["CLAUDE", "ANTHROPIC"], "claude"),
    "openai": (4, ["CHATGPT", "OPENAI", "GPT", "SORA"], "openai"),
    "google": (4, ["GEMINI", "GOOGLE", "NANO BANANA", "VEO"], "google"),
    "negocio": (4, ["PEQUENAS EMPRESAS", "PEQUENO NEGOCIO", "EMPREENDEDOR", "VAREJO", "ATENDIMENTO", "VENDAS", "PIX", "SEBRAE"], "glai"),
    "golpe": (3, ["GOLPE", "FRAUDE", "DEEPFAKE", "CLONADO"], "alerta"),
}
EVITAR = ["APOSTA", "BET ", "MORTE", "MORRE", "POLITICA", "ELEICAO", "CRIPTO"]
CTA_POR_TEMA = {"whatsapp": "WHATS", "negocio": "PROMPTS", "claude": "PROMPT", "openai": "PROMPTS",
                "google": "PROMPTS", "meta": "PROMPTS", "instagram": "PROMPTS", "golpe": "WHATS"}


def _texto(el, *nomes):
    for n in nomes:
        x = el.find(n)
        if x is not None and (x.text or "").strip():
            return x.text.strip()
        if x is not None and x.get("href"):
            return x.get("href")
    return ""


def _data(txt):
    if not txt:
        return None
    try:
        return parsedate_to_datetime(txt).astimezone(timezone.utc)
    except Exception:
        pass
    try:
        return datetime.fromisoformat(txt.replace("Z", "+00:00")).astimezone(timezone.utc)
    except Exception:
        return None


def ler_feed(xml, nome):
    """RSS 2.0 ou Atom -> [{titulo, link, publicado, fonte}]"""
    itens = []
    raiz = ET.fromstring(xml)
    atom = "{http://www.w3.org/2005/Atom}"
    for it in raiz.iter("item"):
        fonte = _texto(it, "source") or nome
        titulo = _texto(it, "title")
        if nome == "Google Notícias" and " - " in titulo:  # "Título - Veículo"
            titulo, fonte = titulo.rsplit(" - ", 1)
        itens.append({"titulo": titulo.strip(), "link": _texto(it, "link"),
                      "publicado": _data(_texto(it, "pubDate")), "fonte": fonte.strip()})
    for it in raiz.iter(atom + "entry"):
        itens.append({"titulo": _texto(it, atom + "title"), "link": _texto(it, atom + "link"),
                      "publicado": _data(_texto(it, atom + "updated", atom + "published")), "fonte": nome})
    return itens


def nota(item, agora_utc):
    t = " " + normalizar(item["titulo"]) + " "
    if any(e in t for e in EVITAR):
        return 0, []
    pontos, temas = 0, []
    for tema, (peso, chaves, _) in TEMAS.items():
        if any(" " + k + " " in t or t.find(" " + k) >= 0 for k in chaves):
            pontos += peso
            temas.append(tema)
    if not temas:
        return 0, []
    if item.get("publicado"):
        horas = (agora_utc - item["publicado"]).total_seconds() / 3600
        if horas > 72:
            return 0, []
        pontos += 3 if horas < 24 else 1
    if "?" in item["titulo"] or re.search(r"\b(NOVO|NOVA|LANCA|CHEGA|AGORA|LIBERA|MUDA)\b", t):
        pontos += 1
    return pontos, temas


def gancho(item, temas):
    """Frase de partida pro Produtor (ele reescreve). Sem inventar dado: só reaproveita o título."""
    t = item["titulo"].rstrip(".")
    if "whatsapp" in temas:
        return f"Mudou no WhatsApp: {t}. O que isso muda pro seu negócio?"
    if "negocio" in temas:
        return f"{t}. Traduzindo pro dono de negócio:"
    if "golpe" in temas:
        return f"Alerta: {t}. Como não cair:"
    return f"{t}. Explicado em 7 slides, sem enrolação."


def pautas_do_dia(banco, hoje):
    lista = banco.get("pautas", [])
    if not lista:
        return []
    i = int(hashlib.md5(hoje.encode()).hexdigest(), 16) % len(lista)
    return [lista[(i + k * 7) % len(lista)] for k in range(3)]


def rodar(baixar=None):
    baixar = baixar or (lambda u: requests.get(u, timeout=30, headers={"User-Agent": "glai-pesquisador/1.0"}))
    agora_utc = datetime.now(timezone.utc)
    vistos, noticias, falhas = set(), [], []
    for nome, url in FEEDS:
        try:
            r = baixar(url)
            if r.status_code >= 400:
                falhas.append(f"{nome}: {r.status_code}")
                continue
            for it in ler_feed(r.content, nome):
                chave = normalizar(it["titulo"])[:60]
                if not it["titulo"] or chave in vistos:
                    continue
                vistos.add(chave)
                n, temas = nota(it, agora_utc)
                if n <= 0:
                    continue
                noticias.append({"titulo": it["titulo"], "fonte": it["fonte"], "link": it["link"],
                                 "publicado": it["publicado"].astimezone(agora().tzinfo).isoformat(timespec="minutes") if it["publicado"] else "",
                                 "nota": n, "temas": temas, "paleta": TEMAS[temas[0]][2],
                                 "cta": CTA_POR_TEMA.get(temas[0], "PROMPTS"), "gancho": gancho(it, temas)})
        except Exception as e:
            falhas.append(f"{nome}: {str(e)[:80]}")
    noticias.sort(key=lambda x: x["publicado"], reverse=True)
    noticias.sort(key=lambda x: -x["nota"])
    noticias = noticias[:12]
    hoje = agora().date().isoformat()
    banco = ler_json(BANCO, {}) or {}
    dicas = pautas_do_dia(banco, hoje)
    melhor = noticias[0] if noticias else None
    sugestao = ({"tipo": "noticia", "titulo": melhor["titulo"], "formato": "carrossel 7 slides", "paleta": melhor["paleta"],
                 "cta": melhor["cta"], "fonte": melhor["link"]} if melhor and melhor["nota"] >= 8
                else ({"tipo": "dica", **dicas[0]} if dicas else None))
    gravar_json(SAIDA, {"_leia": "Ideias do dia para o @glai.ia (pesquisador automático, sem IA paga). O Produtor escreve o post a partir daqui.",
                        "data": hoje, "atualizado": iso(), "sugestao_do_dia": sugestao,
                        "noticias": noticias, "pautas_evergreen": dicas, "falhas": falhas})
    frase = (f"Melhor do dia: {melhor['titulo'][:70]}" if melhor else "Sem notícia forte hoje; sugeri pauta do banco")
    registrar_agente("pesquisador", "trabalhou" if noticias else "ok", frase, noticias=len(noticias))
    print(frase, "|", len(noticias), "notícias |", len(falhas), "falha(s)")
    for f in falhas:
        print("  falha:", f)


if __name__ == "__main__":
    rodar()
