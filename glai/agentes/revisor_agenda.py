"""Agente REVISOR DA AGENDA da Glai: confere os posts do @glai.ia antes de sair.

Rápido (a cada 15 min, sem rede): dias de fila, próximo post, legenda grande demais,
hashtags demais, horário sem -03:00, foto que não é JPEG, id repetido, e principalmente:
legenda que pede "comenta PALAVRA" sem essa palavra configurada no respondedor
(o que deixaria gente sem resposta).
Completo (1x por dia, --completo): também abre o link de cada mídia das próximas 48 h.
Grava dados/glai/agenda.json (lido pelo escritório).
"""
import re, sys
from datetime import datetime, timedelta

import requests

from base import gravar_se_mudou, RAIZ, DADOS, CONTA, agora, iso, ler_json, gravar_json, config, normalizar, registrar_agente

SAIDA = DADOS / "agenda.json"
CTA = re.compile(r"\bcomenta?(?:e)?\s+[\"'“]?([A-Za-zÀ-ú]{3,15})[\"'”]?", re.I)


def quando(p):
    try:
        return datetime.fromisoformat(p["quando"])
    except Exception:
        return None


def midias(p):
    return p.get("midias") or [x for x in (p.get("imagem"), p.get("video")) if x]


def revisar(fila, cfg, agora_, checar_link=None):
    posts = [p for p in fila.get("posts", []) if p.get("instagram_conta") == CONTA]
    palavras = set(cfg.get("palavras", {})) | set(cfg.get("sinonimos", {}))
    alertas, ids = [], {}
    for p in posts:
        ids[p.get("id")] = ids.get(p.get("id"), 0) + 1
    pend = sorted([p for p in posts if ((p.get("redes") or {}).get("instagram") or {}).get("status") == "pendente" and quando(p)],
                  key=quando)
    futuros = [p for p in pend if quando(p) >= agora_ - timedelta(hours=3)]
    for p in futuros:
        nome = p.get("titulo") or p.get("id")
        q = p.get("quando", "")
        if not q.endswith("-03:00"):
            alertas.append({"nivel": "aviso", "post": p["id"], "texto": f"{nome}: horário sem -03:00 (Brasília)"})
        leg = p.get("legenda") or ""
        if len(leg) > 2200:
            alertas.append({"nivel": "ruim", "post": p["id"], "texto": f"{nome}: legenda com {len(leg)} caracteres (máx. 2.200)"})
        if leg.count("#") > 5:
            alertas.append({"nivel": "aviso", "post": p["id"], "texto": f"{nome}: {leg.count('#')} hashtags (o Instagram limita a 5)"})
        for m in midias(p):
            u = m.split("?")[0].lower()
            if u.endswith((".png", ".webp", ".gif")):
                alertas.append({"nivel": "ruim", "post": p["id"], "texto": f"{nome}: foto precisa ser JPEG"})
            if checar_link and quando(p) <= agora_ + timedelta(hours=48) and not checar_link(m):
                alertas.append({"nivel": "ruim", "post": p["id"], "texto": f"{nome}: mídia não abre ({m.rsplit('/', 1)[-1]})"})
        for palavra in {normalizar(x) for x in CTA.findall(leg + " " + (p.get("comentario") or ""))}:
            if palavra not in palavras and palavra not in ("AQUI", "ABAIXO", "SIM", "NAO", "EU", "QUAL", "O", "NUMERO"):
                alertas.append({"nivel": "ruim", "post": p["id"],
                                "texto": f"{nome}: pede \"comenta {palavra}\" mas {palavra} não está no respondedor (glai/agentes/config.json)"})
    for i, n in ids.items():
        if n > 1:
            alertas.append({"nivel": "ruim", "post": i, "texto": f"id repetido na agenda: {i}"})
    dias = sorted({quando(p).date() for p in futuros})
    ultimo = dias[-1] if dias else None
    dias_fila = (ultimo - agora_.date()).days + 1 if ultimo else 0
    if dias_fila < 3:
        alertas.append({"nivel": "aviso", "post": "", "texto": f"Fila da Glai acaba em {dias_fila} dia(s): hora de produzir"})
    prox = futuros[0] if futuros else None
    postados = [p for p in posts if ((p.get("redes") or {}).get("instagram") or {}).get("status") == "postado"]
    erros = [p for p in posts if ((p.get("redes") or {}).get("instagram") or {}).get("status") in ("erro", "perdido")]
    for p in erros:
        alertas.append({"nivel": "ruim", "post": p["id"], "texto": f"{p.get('titulo')}: {p['redes']['instagram'].get('status')} no robô"})
    return {"dias_de_fila": dias_fila, "ultimo_dia": ultimo.isoformat() if ultimo else None,
            "pendentes": len(futuros), "postados": len(postados), "erros": len(erros),
            "proximo": {"titulo": prox.get("titulo"), "quando": prox["quando"], "id": prox["id"]} if prox else None,
            "alertas": alertas}


def link_ok(url):
    try:
        r = requests.head(url, timeout=20, allow_redirects=True)
        return r.status_code < 400
    except Exception:
        return False


def rodar(completo=False):
    fila = ler_json(RAIZ / "agenda" / "fila.json", {}) or {}
    r = revisar(fila, config(), agora(), link_ok if completo else None)
    anterior = ler_json(SAIDA, {}) or {}
    if not completo and anterior.get("links_conferidos_em"):
        r["links_conferidos_em"] = anterior["links_conferidos_em"]
        r["alertas"] += [a for a in anterior.get("alertas", []) if "não abre" in a["texto"]]
    if completo:
        r["links_conferidos_em"] = iso()
    r.update({"_leia": "Revisão da agenda da Glai (glai/agentes/revisor_agenda.py).", "atualizado": iso()})
    gravar_se_mudou(SAIDA, r)
    ruins = [a for a in r["alertas"] if a["nivel"] == "ruim"]
    frase = (f"{len(ruins)} problema(s): {ruins[0]['texto'][:70]}" if ruins else
             f"Agenda ok: {r['dias_de_fila']} dia(s) de fila" + (f", próximo: {r['proximo']['titulo']}" if r["proximo"] else ""))
    registrar_agente("revisor", "alerta" if ruins else "ok", frase, dias_de_fila=r["dias_de_fila"])
    print(frase)


if __name__ == "__main__":
    rodar("--completo" in sys.argv)
