"""Testes sem rede nem segredo: python glai/agentes/teste_simulado.py
Simula a API da Meta e confere o respondedor, o analista e o pesquisador."""
import json, os, shutil, sys, tempfile
from datetime import timedelta
from pathlib import Path

import base

FALHAS = []


def igual(nome, a, b):
    if a != b:
        FALHAS.append(f"{nome}: esperado {b!r}, veio {a!r}")
        print("FALHOU", nome, a, b)
    else:
        print("ok   ", nome)


class Resp:
    def __init__(self, status, dados):
        self.status_code, self._d = status, dados
        self.ok = status < 400
        self.text = json.dumps(dados)

    def json(self):
        return self._d


def _isolar():
    tmp = Path(tempfile.mkdtemp())
    base.DADOS = tmp
    return tmp


def simular_comentarios(dm_permitida=True):
    import comentarios as C
    tmp = _isolar()
    C.DADOS, C.ESTADO, C.RESUMO = tmp, tmp / "comentarios-estado.json", tmp / "comentarios.json"
    agora = base.agora()
    ts = lambda h: (agora - timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%S+0000")
    enviados = []

    def falso(metodo, url, **kw):
        if url.endswith("/media"):
            return Resp(200, {"data": [{"id": "m1", "permalink": "https://instagram.com/p/x", "comments_count": 4}]})
        if url.endswith("/m1/comments"):
            return Resp(200, {"data": [
                {"id": "c1", "text": "Prompt!!", "timestamp": ts(1), "username": "fulano"},
                {"id": "c2", "text": "que legal", "timestamp": ts(1), "username": "ciclana"},
                {"id": "c3", "text": "zap por favor", "timestamp": ts(2), "username": "beltrano"},
                {"id": "c4", "text": "PROMPT", "timestamp": ts(1), "username": "glai.ia"},
                {"id": "c5", "text": "prompt", "timestamp": ts(24 * 9), "username": "velho"},
            ]})
        if url.endswith("/messages"):
            enviados.append(("dm", kw["json"]["recipient"]["comment_id"]))
            if dm_permitida:
                return Resp(200, {"recipient_id": "1", "message_id": "x"})
            return Resp(403, {"error": {"code": 10, "message": "Application does not have permission for this action"}})
        if url.endswith("/replies"):
            enviados.append(("pub", url.split("/")[-2], kw["data"]["message"]))
            return Resp(200, {"id": "r"})
        if url.startswith("https://giovanicluvi.github.io"):
            return Resp(200, {})
        return Resp(404, {"error": {"message": "?"}})

    C.chamar = falso
    C._LINKS.clear()
    C.acesso = lambda: ("https://graph.facebook.com/v23.0", "TK", "123")
    C.registrar_agente = lambda *a, **k: None
    gravar = C.gravar_json
    C.gravar_json(C.ESTADO, {"iniciado": "2026-12-01T00:00-03:00", "vistos": {}})
    C.rodar()
    dms = [e for e in enviados if e[0] == "dm"]
    pubs = [e for e in enviados if e[0] == "pub"]
    resumo = json.loads(C.RESUMO.read_text())
    if dm_permitida:
        igual("dm para PROMPT e ZAP (sinônimo de WHATS)", sorted({d[1] for d in dms}), ["c1", "c3"])
        igual("resposta pública só nos com palavra", sorted(p[1] for p in pubs), ["c1", "c3"])
        igual("não responde o próprio comentário nem o de 9 dias", "c4" in str(enviados) or "c5" in str(enviados), False)
        igual("contagem por palavra", resumo["por_palavra"], {"PROMPT": 2, "WHATS": 1})
        antes = len(enviados)
        C.rodar()
        igual("segunda rodada não repete nada", len(enviados), antes)
        txt = C.RESUMO.read_text() + C.ESTADO.read_text()
        igual("nada de @ de quem comentou nos arquivos públicos", any(n in txt for n in ("fulano", "ciclana", "beltrano")), False)
    else:
        igual("sem permissão: vira pendente", len(resumo["pendentes"]), 2)
        igual("sem permissão: pede pra chamar no direct", all("Me chama no direct" in p[2] for p in pubs), True)
    shutil.rmtree(tmp)


def simular_revisor():
    import revisor_agenda as revisor
    agora = base.agora()
    q = lambda d: (agora + timedelta(days=d)).strftime("%Y-%m-%dT12:00:00-03:00")
    fila = {"posts": [
        {"id": "a", "quando": q(1), "instagram_conta": "glai.ia", "titulo": "A", "imagem": "x.png",
         "legenda": "Comenta PROMPT que eu te mando", "redes": {"instagram": {"status": "pendente"}}},
        {"id": "b", "quando": q(2), "instagram_conta": "glai.ia", "titulo": "B", "midias": ["1.jpg", "2.jpg"],
         "legenda": "Comente \"BANANA\" que te mando o link", "redes": {"instagram": {"status": "pendente"}}},
        {"id": "c", "quando": q(1), "titulo": "Nino", "legenda": "comenta FOGO", "redes": {"instagram": {"status": "pendente"}}},
    ]}
    r = revisor.revisar(fila, base.config(), agora)
    textos = " | ".join(a["texto"] for a in r["alertas"])
    igual("revisor: PNG vira alerta", "JPEG" in textos, True)
    igual("revisor: CTA sem palavra configurada vira alerta", "BANANA" in textos, True)
    igual("revisor: CTA configurada (PROMPT) não alerta", "comenta PROMPT" in textos, False)
    igual("revisor: post do Nino é ignorado", "FOGO" in textos, False)
    igual("revisor: dias de fila", r["dias_de_fila"], 3)


def simular_pesquisador():
    import pesquisador as P
    from email.utils import format_datetime
    from datetime import datetime, timezone
    tmp = _isolar()
    P.SAIDA = tmp / "ideias.json"
    P.registrar_agente = lambda *a, **k: None
    agora = format_datetime(datetime.now(timezone.utc))
    rss = f"""<rss><channel>
<item><title>WhatsApp libera novo recurso para empresas - Tecnoblog</title><link>https://x/1</link><pubDate>{agora}</pubDate></item>
<item><title>WhatsApp libera novo recurso para empresas - Outro</title><link>https://x/2</link><pubDate>{agora}</pubDate></item>
<item><title>Receita de bolo de cenoura - Site</title><link>https://x/3</link><pubDate>{agora}</pubDate></item>
<item><title>Bet usa ChatGPT em aposta - Site</title><link>https://x/4</link><pubDate>{agora}</pubDate></item>
</channel></rss>""".encode()
    P.FEEDS = [("Google Notícias", "u")]
    P.rodar(baixar=lambda u: Resp(200, {}) if False else type("R", (), {"status_code": 200, "content": rss})())
    out = json.loads(P.SAIDA.read_text())
    igual("pesquisador: só 1 notícia (duplicada, fora do tema e 'bet' saem)", len(out["noticias"]), 1)
    igual("pesquisador: fonte separada do título", out["noticias"][0]["fonte"], "Tecnoblog")
    igual("pesquisador: CTA sugerida pro WhatsApp", out["noticias"][0]["cta"], "WHATS")
    igual("pesquisador: 3 pautas do banco", len(out["pautas_evergreen"]), 3)
    shutil.rmtree(tmp)


def simular_radar():
    import radar as R
    tmp = _isolar()
    R.CIFRADO, R.RESUMO = tmp / "radar.enc", tmp / "radar.json"
    perfis = {
        "barbearia.do.ze": (200, {"business_discovery": {"username": "barbearia.do.ze", "name": "Barbearia do Zé",
                                  "biography": "Agende pelo WhatsApp 📍 Rua 300", "website": "https://wa.me/55"}}),
        "maria.silva": (400, {"error": {"code": 110, "message": "Invalid user id"}}),
        "studio.ana": (200, {"business_discovery": {"username": "studio.ana", "name": "Ana", "biography": "Fotos e vídeos"}}),
    }

    def chamar(m, u, **kw):
        f = kw.get("params", {}).get("fields", "")
        if u.endswith("/media"):
            return Resp(200, {"data": [{"id": "m1"}]})
        if u.endswith("/comments"):
            return Resp(200, {"data": [{"username": "barbearia.do.ze", "text": "KIT", "timestamp": "2026-12-20T10:00:00+0000"},
                                       {"username": "maria.silva", "text": "amei", "timestamp": "2026-12-20T11:00:00+0000"},
                                       {"username": "studio.ana", "text": "comenta video", "timestamp": "2026-12-20T12:00:00+0000"},
                                       {"username": "glai.ia", "text": "obrigado", "timestamp": "2026-12-20T12:00:00+0000"}]})
        if "conversations" in u:
            return Resp(400, {"error": {"code": 10, "message": "permission"}})
        nome = f.split("username(")[1].split(")")[0]
        return Resp(*perfis[nome])

    R.rodar(chamar=chamar, acesso_fn=lambda: ("g", "t", "1"))
    lista = R.abrir()["perfis"]
    igual("radar: 3 pessoas (a própria Glai fica de fora)", sorted(lista), ["barbearia.do.ze", "maria.silva", "studio.ana"])
    igual("radar: barbearia é negócio", lista["barbearia.do.ze"]["rotulo"], "negócio")
    igual("radar: ramo da barbearia", lista["barbearia.do.ze"]["ramo"], "barbearia")
    igual("radar: palavra KIT anotada", lista["barbearia.do.ze"]["palavras"], ["KIT"])
    igual("radar: conta pessoal é pessoa", lista["maria.silva"]["rotulo"], "pessoa")
    igual("radar: studio comercial é talvez ou negócio", lista["studio.ana"]["rotulo"] in ("talvez", "negócio"), True)
    pub = json.loads(R.RESUMO.read_text())
    igual("radar: resumo público sem nomes", "barbearia.do.ze" in json.dumps(pub) or "maria" in json.dumps(pub), False)
    igual("radar: arquivo cifrado sem nomes", "barbearia" in R.CIFRADO.read_text(), False)
    antes = R.CIFRADO.read_text()
    R.rodar(chamar=chamar, acesso_fn=lambda: ("g", "t", "1"))
    igual("radar: sem mudança não regrava o cifrado", R.CIFRADO.read_text(), antes)
    shutil.rmtree(tmp)


def testar_radar():
    os.environ.setdefault("COFRE_CHAVE", "teste-teste-teste")
    simular_radar()
    print("\n" + ("TUDO OK" if not FALHAS else f"{len(FALHAS)} FALHA(S)"))


if __name__ == "__main__":
    os.environ.setdefault("COFRE_CHAVE", "teste-teste-teste")
    simular_comentarios(True)
    simular_comentarios(False)
    for extra in ("simular_revisor", "simular_pesquisador", "simular_radar"):
        if hasattr(sys.modules[__name__], extra):
            getattr(sys.modules[__name__], extra)()
    print("\n" + ("TUDO OK" if not FALHAS else f"{len(FALHAS)} FALHA(S)"))
    sys.exit(1 if FALHAS else 0)
