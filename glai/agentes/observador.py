"""Agente OBSERVADOR DE REFERÊNCIAS da Glai: "rola o Instagram" de outros perfis pela API oficial.

Roda todo dia às 7h40 (workflow glai-agentes). Não faz login, não curte, não comenta,
não segue ninguém: só LÊ perfis públicos de contas comerciais/criador pelo Business
Discovery da Meta (o mesmo do radar) e, se a Meta deixar, os posts do topo de hashtags.

Para cada perfil de referência (config.json > referencias.perfis) puxa os últimos posts
com curtidas e comentários, calcula quanto cada post foi melhor que o normal DAQUELE
perfil (engajamento / mediana do perfil) e separa os "fora da curva" (2x ou mais).
Depois compara os fora da curva com os posts normais e com os do @glai.ia:
formato, horário, tamanho e tipo do gancho (1ª linha da legenda), número, pergunta,
"você", emoji no início, hashtags.

Grava dados/glai/referencias.json. A capa (1ª imagem do carrossel ou capa do Reel) vai
como link temporário da Meta: quem olha a imagem é a análise semanal do Claude
(ver LEIAME, "Análise semanal de ganchos"), que compara as capas e reescreve as da Glai.
Nunca inventa número: perfil que a Meta não devolve fica em "avisos".
"""
import re, sys
from datetime import datetime
from statistics import mean, median

import requests

from base import DADOS, BRT, CONTA, agora, iso, ler_json, gravar_json, config, normalizar, acesso, erro_meta, eh_falta_permissao, registrar_agente

SAIDA = DADOS / "referencias.json"
FOLHA = DADOS / "capas-referencias.jpg"
FORA_DA_CURVA = 2.0
CAMPOS_MIDIA = "id,caption,media_type,media_product_type,like_count,comments_count,timestamp,permalink,media_url,thumbnail_url"
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def gancho(legenda):
    """1ª linha útil da legenda (é o texto que aparece antes do 'mais')."""
    for linha in (legenda or "").splitlines():
        if linha.strip():
            return linha.strip()[:160]
    return ""


def formato(m):
    if m.get("media_product_type") == "REELS" or m.get("media_type") == "VIDEO":
        return "reel"
    return "carrossel" if m.get("media_type") == "CAROUSEL_ALBUM" else "foto"


def tracos(m):
    """Sinais simples do post que dá pra medir sem IA."""
    g = gancho(m.get("caption"))
    n = normalizar(g)
    quando = None
    try:
        quando = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(BRT)
    except Exception:
        pass
    return {
        "formato": formato(m),
        "gancho": g,
        "palavras_gancho": len(g.split()),
        "tem_numero": bool(re.search(r"\d", g)),
        "pergunta": "?" in g,
        "fala_com_voce": bool(re.search(r"\b(VOCE|VC|TEU|TUA|SEU|SUA)\b", n)),
        "emoji_no_inicio": bool(EMOJI.match(g)),
        "hashtags": (m.get("caption") or "").count("#"),
        "tamanho_legenda": len(m.get("caption") or ""),
        "hora": quando.hour if quando else None,
        "dia": DIAS[quando.weekday()] if quando else None,
    }


def resumo_grupo(posts):
    if not posts:
        return {"posts": 0}
    def pct(chave):
        return round(100 * sum(1 for p in posts if p[chave]) / len(posts))
    fmts = {}
    for p in posts:
        fmts[p["formato"]] = fmts.get(p["formato"], 0) + 1
    horas = [p["hora"] for p in posts if p["hora"] is not None]
    return {
        "posts": len(posts),
        "formatos_pct": {k: round(100 * v / len(posts)) for k, v in sorted(fmts.items(), key=lambda kv: -kv[1])},
        "palavras_gancho_media": round(mean(p["palavras_gancho"] for p in posts), 1),
        "com_numero_pct": pct("tem_numero"),
        "com_pergunta_pct": pct("pergunta"),
        "fala_com_voce_pct": pct("fala_com_voce"),
        "emoji_no_inicio_pct": pct("emoji_no_inicio"),
        "hashtags_media": round(mean(p["hashtags"] for p in posts), 1),
        "hora_mais_comum": max(set(horas), key=horas.count) if horas else None,
    }


def consultar_perfil(g, token, uid, username, n, chamar):
    campos = f"username,name,followers_count,media_count,media.limit({n}){{{CAMPOS_MIDIA}}}"
    r = chamar("GET", f"{g}/{uid}", params={"fields": f"business_discovery.username({username}){{{campos}}}", "access_token": token})
    if r.status_code == 200:
        return r.json().get("business_discovery") or {}, None
    if eh_falta_permissao(r):
        return None, "sem permissão: " + erro_meta(r)
    return None, erro_meta(r)


def posts_do_perfil(perfil):
    seg = perfil.get("followers_count") or 0
    brutos = ((perfil.get("media") or {}).get("data")) or []
    posts = []
    for m in brutos:
        if m.get("like_count") is None:   # perfil escondeu curtidas: não dá pra comparar esse post
            continue
        eng = (m.get("like_count") or 0) + (m.get("comments_count") or 0)
        p = {"perfil": perfil.get("username"), "link": m.get("permalink"), "data": m.get("timestamp"),
             "curtidas": m.get("like_count"), "comentarios": m.get("comments_count"), "engajamento": eng,
             "eng_por_seguidor_pct": round(100 * eng / seg, 3) if seg else None,
             "capa": m.get("thumbnail_url") or m.get("media_url"), **tracos(m)}
        posts.append(p)
    if posts:
        base = median(p["engajamento"] for p in posts) or 1
        for p in posts:
            p["vezes_o_normal"] = round(p["engajamento"] / base, 2)
    return posts


def hashtags_topo(g, token, uid, tags, chamar, avisos):
    """Posts do topo de hashtags (precisa do recurso 'Instagram Public Content Access' no app)."""
    achados = []
    for tag in tags:
        r = chamar("GET", f"{g}/ig_hashtag_search", params={"user_id": uid, "q": tag, "access_token": token})
        if r.status_code != 200:
            avisos.append(f"hashtag #{tag}: {erro_meta(r)}"[:200])
            if eh_falta_permissao(r):
                break
            continue
        ids = [x["id"] for x in r.json().get("data", [])]
        if not ids:
            continue
        r = chamar("GET", f"{g}/{ids[0]}/top_media", params={"user_id": uid, "fields": CAMPOS_MIDIA.replace(",thumbnail_url", ""),
                                                             "limit": 30, "access_token": token})
        if r.status_code != 200:
            avisos.append(f"topo #{tag}: {erro_meta(r)}"[:200])
            continue
        for m in r.json().get("data", []):
            eng = (m.get("like_count") or 0) + (m.get("comments_count") or 0)
            achados.append({"hashtag": tag, "link": m.get("permalink"), "data": m.get("timestamp"), "engajamento": eng,
                            "curtidas": m.get("like_count"), "comentarios": m.get("comments_count"),
                            "capa": m.get("media_url"), **tracos(m)})
    return sorted(achados, key=lambda p: -p["engajamento"])


def folha_de_capas(itens, destino, baixar=None):
    """Folha de contato pequena (6 colunas, miniaturas de 200 px) pra análise semanal olhar as capas.
    Só miniaturas: as capas originais não vão pro repositório."""
    try:
        from io import BytesIO
        from PIL import Image, ImageDraw
    except ImportError:
        return "sem Pillow"
    baixar = baixar or (lambda u: requests.get(u, timeout=30).content)
    L, A, R = 200, 250, 18
    tiles = []
    for rot, url in itens:
        try:
            im = Image.open(BytesIO(baixar(url))).convert("RGB")
        except Exception:
            continue
        esc = max(L / im.width, A / im.height)
        im = im.resize((max(L, round(im.width * esc)), max(A, round(im.height * esc))))
        x, y = (im.width - L) // 2, (im.height - A) // 2
        t = Image.new("RGB", (L, A + R), "white")
        t.paste(im.crop((x, y, x + L, y + A)), (0, 0))
        ImageDraw.Draw(t).text((3, A + 3), rot[:34], fill="black")
        tiles.append(t)
    if not tiles:
        return "nenhuma capa baixou"
    col = 6
    lin = (len(tiles) + col - 1) // col
    folha = Image.new("RGB", (col * (L + 4), lin * (A + R + 4)), (120, 120, 120))
    for i, t in enumerate(tiles):
        folha.paste(t, ((i % col) * (L + 4), (i // col) * (A + R + 4)))
    folha.save(destino, quality=72)
    return None


def rodar(chamar=None, acesso_fn=None):
    chamar = chamar or (lambda m, u, **kw: requests.request(m, u, timeout=60, **kw))
    cfg = (config().get("referencias") or {})
    nomes = [u.lstrip("@").strip() for u in cfg.get("perfis", []) if u.strip()]
    n = int(cfg.get("posts_por_perfil", 25))
    try:
        g, token, uid = (acesso_fn or acesso)()
    except Exception as e:
        registrar_agente("observador", "erro", f"Sem acesso à conta: {e}"[:160])
        return
    avisos, perfis, todos = [], [], []
    glai = {"perfil": None, "posts": [], "padrao": {"posts": 0}}
    for u in nomes + [CONTA]:
        perfil, erro = consultar_perfil(g, token, uid, u, n, chamar)
        if erro:
            avisos.append(f"@{u}: {erro}"[:200])
            if erro.startswith("sem permissão"):
                break
            continue
        posts = posts_do_perfil(perfil)
        resumo = {"username": perfil.get("username", u), "seguidores": perfil.get("followers_count"),
                  "posts_lidos": len(posts), "mediana_engajamento": median([p["engajamento"] for p in posts]) if posts else None}
        if u == CONTA:
            glai = {"perfil": resumo, "posts": posts, "padrao": resumo_grupo(posts)}
            continue
        perfis.append(resumo)
        todos += posts
    fora = sorted([p for p in todos if p.get("vezes_o_normal", 0) >= FORA_DA_CURVA], key=lambda p: -p["vezes_o_normal"])
    normais = [p for p in todos if p.get("vezes_o_normal", 0) < FORA_DA_CURVA]
    topo_tags = hashtags_topo(g, token, uid, cfg.get("hashtags", []), chamar, avisos) if cfg.get("hashtags") else []
    saida = {
        "_leia": "O que funciona em perfis de IA/tecnologia x @glai.ia (glai/agentes/observador.py). 'vezes_o_normal' = engajamento do post / mediana do próprio perfil. Capas são links temporários da Meta.",
        "atualizado": iso(),
        "perfis": perfis,
        "padrao_fora_da_curva": resumo_grupo(fora),
        "padrao_normal": resumo_grupo(normais),
        "padrao_glai": glai["padrao"],
        "fora_da_curva": fora[:40],
        "topo_hashtags": topo_tags[:40],
        "glai": glai["posts"],
        "avisos": avisos[:15],
    }
    itens = [(f"{p['perfil']} {p['formato']} {p['vezes_o_normal']}x", p["capa"]) for p in fora if p.get("capa")][:24]
    itens += [(f"GLAI {p['formato']} eng {p['engajamento']}", p["capa"]) for p in glai["posts"] if p.get("capa")][:12]
    erro_folha = folha_de_capas(itens, FOLHA) if itens else "sem capas"
    if erro_folha:
        avisos.append("folha de capas: " + erro_folha)
    saida["folha_de_capas"] = None if erro_folha else "dados/glai/capas-referencias.jpg"
    gravar_json(SAIDA, saida)
    if not perfis:
        estado, frase = "erro", "Não consegui ler nenhum perfil de referência" + (f": {avisos[0]}" if avisos else "")
    else:
        estado = "trabalhou"
        frase = f"Li {len(todos)} posts de {len(perfis)} perfis; {len(fora)} fora da curva"
        if fora:
            frase += f". Top: {fora[0]['formato']} de @{fora[0]['perfil']} ({fora[0]['vezes_o_normal']}x o normal)"
    registrar_agente("observador", estado, frase, perfis=len(perfis), fora_da_curva=len(fora))
    print(frase)
    for a in avisos:
        print("  aviso:", a)


if __name__ == "__main__":
    rodar()
