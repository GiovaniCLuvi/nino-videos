"""Agente RESPONDEDOR DE COMENTÁRIOS + PALAVRA→DM da Glai.

Roda a cada 15 min (workflow glai-agentes). Para cada comentário novo nos posts do @glai.ia:
- tem palavra-chave (PROMPT, WHATS, CLIENTE...)? manda o link por DM privada (API oficial
  "Private Replies" da Meta: 1 mensagem por comentário, até 7 dias) e responde em público
  "te mandei no direct";
- se a Meta recusar a DM (falta permissão), responde em público pedindo pra pessoa chamar
  no direct com a palavra, e o comentário entra em "pendentes" pro Gio;
- sem palavra-chave: só conta (o Gio responde do jeito dele; o escritório mostra quantos).

Nunca comenta em perfil de terceiros, nunca manda DM pra quem não comentou.
Guarda só ids embaralhados e contagens (repositório público).
Uso: python glai/agentes/comentarios.py [--simular]
"""
import random, sys
from datetime import datetime, timedelta

import requests

from base import (gravar_se_mudou, DADOS, CONTA, agora, iso, ler_json, gravar_json, config, palavras, embaralhar,
                  acesso, erro_meta, eh_falta_permissao, registrar_agente)

ESTADO = DADOS / "comentarios-estado.json"
RESUMO = DADOS / "comentarios.json"


def chamar(metodo, url, **kw):
    kw.setdefault("timeout", 60)
    return requests.request(metodo, url, **kw)


def achar_palavra(texto, cfg):
    ws = palavras(texto)
    sin = cfg.get("sinonimos", {})
    for w in ws:
        w = sin.get(w, w)
        if w in cfg.get("palavras", {}):
            return w
    return None


def data(ts):
    try:
        return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%S%z")
    except Exception:
        return None


def listar_posts(G, tk, uid):
    r = chamar("GET", f"{G}/{uid}/media", params={
        "fields": "id,caption,permalink,timestamp,comments_count", "limit": 30, "access_token": tk})
    if not r.ok:
        raise RuntimeError("Não consegui listar os posts: " + erro_meta(r))
    return r.json().get("data", [])


def listar_comentarios(G, tk, mid):
    r = chamar("GET", f"{G}/{mid}/comments", params={
        "fields": "id,text,timestamp,username,replies{username}", "limit": 50, "access_token": tk})
    if not r.ok:
        return None, r
    return r.json().get("data", []), r


def dm_privada(G, tk, uid, cid, texto):
    corpo = {"recipient": {"comment_id": cid}, "message": {"text": texto}}
    r = chamar("POST", f"{G}/{uid}/messages", params={"access_token": tk}, json=corpo)
    if r.ok:
        return "ok", ""
    # Login do Facebook (token de Página): alguns apps só aceitam pelo /me/messages da Página
    r2 = chamar("POST", f"{G}/me/messages", params={"access_token": tk}, json=corpo)
    if r2.ok:
        return "ok", ""
    return ("sem_permissao" if eh_falta_permissao(r) or eh_falta_permissao(r2) else "falhou"), erro_meta(r2)


_LINKS = {}


def link_no_ar(url):
    """Não manda link quebrado: a página do brinde precisa abrir (ex.: antes do merge na main)."""
    if url not in _LINKS:
        try:
            _LINKS[url] = chamar("GET", url, timeout=20).status_code < 400
        except Exception:
            _LINKS[url] = False
    return _LINKS[url]


def responder_publico(G, tk, cid, texto):
    r = chamar("POST", f"{G}/{cid}/replies", data={"message": texto, "access_token": tk})
    return ("ok", "") if r.ok else ("sem_permissao" if eh_falta_permissao(r) else "falhou", erro_meta(r))


def rodar():
    cfg = config()
    cc = cfg.get("comentarios", {})
    if not cc.get("ativo", True):
        registrar_agente("respondedor", "pausado", "Desligado no config.json")
        return
    G, tk, uid = acesso()
    estado = ler_json(ESTADO, {}) or {}
    vistos = estado.setdefault("vistos", {})
    resumo = ler_json(RESUMO, {}) or {}
    tot = resumo.setdefault("totais", {"comentarios": 0, "com_palavra": 0, "dm_ok": 0, "dm_falhou": 0, "publica_ok": 0})
    por_palavra = resumo.setdefault("por_palavra", {})
    pendentes = resumo.setdefault("pendentes", [])
    limite = agora() - timedelta(days=cc.get("dias", 7))
    feitos, avisos = 0, []

    posts = listar_posts(G, tk, uid)
    diag = {"posts": len(posts), "posts_com_comentario": 0, "comentarios_segundo_a_meta": 0, "comentarios_entregues": 0}
    for p in posts:
        if not p.get("comments_count"):
            continue
        diag["posts_com_comentario"] += 1
        diag["comentarios_segundo_a_meta"] += p.get("comments_count", 0)
        coms, r = listar_comentarios(G, tk, p["id"])
        if coms is not None:
            diag["comentarios_entregues"] += len(coms)
        if coms is None:
            avisos.append("comentários: " + erro_meta(r))
            if eh_falta_permissao(r):
                break
            continue
        for c in coms:
            h = embaralhar(c["id"])
            if h in vistos or (c.get("username") or "").lower() == CONTA:
                continue
            if feitos >= cc.get("max_por_rodada", 25):
                continue  # fica pra próxima rodada
            quando = data(c.get("timestamp", "")) or agora()
            ja_respondido = any((x.get("username") or "").lower() == CONTA for x in (c.get("replies") or {}).get("data", []))
            palavra = achar_palavra(c.get("text", ""), cfg)
            reg = {"em": iso(quando), "palavra": palavra or "", "post": p.get("permalink", "")}
            tot["comentarios"] += 1
            if palavra:
                tot["com_palavra"] += 1
                por_palavra[palavra] = por_palavra.get(palavra, 0) + 1
            # comentário antigo, já respondido à mão ou da primeira rodada: só registra
            # a primeira rodada também responde palavra-chave dos últimos 7 dias (a Meta deixa até 7 dias)
            if ja_respondido or quando < limite or not palavra:
                reg["acao"] = "ja_respondido" if ja_respondido else ("antigo" if quando < limite else "sem_palavra")
                vistos[h] = reg
                continue
            item = cfg["palavras"][palavra]
            texto = item["dm"].replace("{link}", item["link"])
            dm, erro = ("desligada", "")
            if not link_no_ar(item["link"]):
                dm, erro = "link_fora_do_ar", "o link do brinde não abre: " + item["link"]
            elif cc.get("dm_privada", True):
                dm, erro = dm_privada(G, tk, uid, c["id"], texto)
            reg["dm"] = dm
            if dm == "ok":
                tot["dm_ok"] += 1
                publica = random.choice(item.get("publicas") or ["Te mandei no direct 📩"])
            else:
                tot["dm_falhou"] += 1
                avisos.append("DM: " + erro)
                publica = f"Me chama no direct com a palavra {palavra} que eu te mando 📩"
                pendentes.append({"em": reg["em"], "palavra": palavra, "post": reg["post"], "motivo": dm})
            if cc.get("resposta_publica", True):
                pub, erro_pub = responder_publico(G, tk, c["id"], publica)
                reg["publica"] = pub
                if pub == "ok":
                    tot["publica_ok"] += 1
                else:
                    avisos.append("resposta pública: " + erro_pub)
            vistos[h] = reg
            feitos += 1

    # limpa memória velha (60 dias) e pendentes velhos (7 dias: depois disso a Meta não deixa mais)
    corte = agora() - timedelta(days=60)
    estado["vistos"] = {k: v for k, v in vistos.items() if (data(v.get("em", "")) or agora()) > corte}
    estado["iniciado"] = estado.get("iniciado") or iso()
    resumo["pendentes"] = [x for x in pendentes if (data(x.get("em", "")) or agora()) > agora() - timedelta(days=7)][-30:]
    resumo["atualizado"] = iso()
    if diag["comentarios_segundo_a_meta"] > diag["comentarios_entregues"]:
        avisos.append("A Meta conta comentários que a API não entrega (app em modo de desenvolvimento só mostra quem tem papel no app)")
    resumo["ultima_rodada"] = {"respondidos": feitos, "avisos": sorted(set(avisos))[:5], **diag}
    resumo["_leia"] = "Resumo do respondedor de comentários da Glai (sem dados de quem comentou)."
    gravar_se_mudou(ESTADO, estado)
    gravar_se_mudou(RESUMO, resumo)
    sem_perm = any("sem_permissao" in a or "permission" in a.lower() for a in avisos)
    estado_ag = "bloqueado" if sem_perm else ("trabalhou" if feitos else "ok")
    frase = (f"{feitos} resposta(s) com link agora" if feitos else "Nenhum comentário novo com palavra-chave")
    if sem_perm:
        frase = "A Meta recusou a DM: falta permissão de mensagens (ver LEIAME)"
    registrar_agente("respondedor", estado_ag, frase, pendentes=len(resumo["pendentes"]), dm_ok=tot["dm_ok"])
    print(frase)
    print("  diagnóstico:", diag)
    for a in sorted(set(avisos))[:5]:
        print("  aviso:", a)


if __name__ == "__main__":
    if "--simular" in sys.argv:
        import teste_simulado
        teste_simulado.simular_comentarios()
    else:
        rodar()
