"""Peças comuns dos agentes da Glai (@glai.ia).

Só LÊ o cofre do robô (robo/cofre.json) com a COFRE_CHAVE: nunca grava nele.
Tudo o que os agentes produzem vai para dados/glai/ (público: nada de nome,
@ ou texto de quem comentou; só contagens, ids embaralhados e links dos NOSSOS posts).
"""
import hashlib, json, os, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.append(str(RAIZ / "robo"))  # no fim: nossos módulos têm prioridade

DADOS = RAIZ / "dados" / "glai"
CONFIG = Path(__file__).resolve().parent / "config.json"
BRT = timezone(timedelta(hours=-3))
CONTA = "glai.ia"
VERSAO = "v23.0"


def agora():
    return datetime.now(BRT)


def iso(dt=None):
    return (dt or agora()).isoformat(timespec="minutes")


def ler_json(caminho, padrao=None):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except Exception:
        return padrao


def gravar_json(caminho, dados):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def gravar_se_mudou(caminho, dados, ignorar=("atualizado", "em", "links_conferidos_em")):
    """Só grava se algo além dos horários mudou (evita um commit a cada 15 min no GitHub)."""
    def limpo(x):
        if isinstance(x, dict):
            return {k: limpo(v) for k, v in x.items() if k not in ignorar}
        if isinstance(x, list):
            return [limpo(v) for v in x]
        return x
    antes = ler_json(caminho)
    if antes is not None and limpo(antes) == limpo(dados):
        return False
    gravar_json(caminho, dados)
    return True


def config():
    return ler_json(CONFIG, {})


def normalizar(txt):
    """'Prômpt!!' -> 'PROMPT'. Sem acento, maiúsculo, só letras/números/espaço."""
    t = unicodedata.normalize("NFKD", txt or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z0-9 ]+", " ", t.upper()).strip()


def palavras(txt):
    return set(normalizar(txt).split())


def embaralhar(valor):
    """Id público de um comentário/conversa sem expor o id real (o repositório é aberto)."""
    sal = os.environ.get("COFRE_CHAVE", "glai")
    return hashlib.sha256((sal + "|" + str(valor)).encode()).hexdigest()[:16]


def acesso():
    """(graph_base, token, ig_user_id) da conta da Glai, lidos do cofre do robô."""
    from comum import ler_cofre
    cofre = ler_cofre()
    ig = cofre.get("instagram@" + CONTA)
    if not ig:
        raise RuntimeError("A conta @glai.ia não está no cofre do robô. Reconecte pelo conectar.html (ver agenda/GLAI-LEIAME.md).")
    base = "https://graph.facebook.com" if ig.get("modo") == "facebook" else "https://graph.instagram.com"
    return f"{base}/{VERSAO}", ig["token"], ig["user_id"]


def erro_meta(r):
    """Resumo curto e sem token de uma resposta de erro da Meta."""
    try:
        e = r.json().get("error", {})
        return f"{r.status_code} {e.get('type', '')} {e.get('code', '')}/{e.get('error_subcode', '')}: {e.get('message', '')[:200]}"
    except Exception:
        return f"{r.status_code}: {r.text[:200]}"


def eh_falta_permissao(r):
    try:
        e = r.json().get("error", {})
    except Exception:
        return False
    return e.get("code") in (3, 10, 200, 230, 551) or "permission" in (e.get("message", "").lower())


def registrar_agente(nome, estado, resumo, **extra):
    """Atualiza dados/glai/agentes.json (lido pelo escritório da Glai)."""
    caminho = DADOS / "agentes.json"
    tudo = ler_json(caminho, {}) or {}
    tudo.setdefault("_leia", "Estado dos agentes da Glai. Gerado por glai/agentes/*.py; lido por docs/escritorio-glai.html.")
    tudo.setdefault("agentes", {})
    tudo["agentes"][nome] = {"estado": estado, "resumo": resumo[:160], "em": iso(), **extra}
    tudo["atualizado"] = iso()
    gravar_se_mudou(caminho, tudo)
