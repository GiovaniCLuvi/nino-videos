"""Agente RESPONDEDOR DE DM da Glai (desligado até a Meta liberar a permissão de mensagens).

Quando ligado ("dm": {"ativo": true} no config.json), a cada 15 min:
- lê as conversas do direct com mensagem nova nas últimas 24 h (janela da Meta);
- se a última mensagem é da pessoa e tem palavra-chave (PROMPT, WHATS, KIT...), manda o link;
- se é pergunta comum (preço, como funciona), manda a resposta pronta do config;
- o resto fica pro Gio (o escritório mostra quantas conversas estão esperando).
Só RESPONDE quem escreveu primeiro. Nunca inicia conversa, nunca manda DM pra seguidor novo.
Precisa: permissão instagram_manage_messages (Login do Facebook) aprovada para o app. Ver LEIAME.
"""
import sys

import requests

from base import gravar_se_mudou, DADOS, agora, iso, ler_json, gravar_json, config, normalizar, palavras, embaralhar, \
    acesso, erro_meta, eh_falta_permissao, registrar_agente

ESTADO = DADOS / "dm-estado.json"
RESUMO = DADOS / "dm.json"


def chamar(metodo, url, **kw):
    kw.setdefault("timeout", 60)
    return requests.request(metodo, url, **kw)


def resposta_para(texto, cfg):
    ws = palavras(texto)
    sin = cfg.get("sinonimos", {})
    for w in ws:
        w = sin.get(w, w)
        if w in cfg.get("palavras", {}):
            item = cfg["palavras"][w]
            return "palavra:" + w, item["dm"].replace("{link}", item["link"])
    t = " " + normalizar(texto) + " "
    for faq in cfg.get("faq_dm", []):
        if any(" " + s + " " in t or s in t for s in faq["se"]):
            return "faq", faq["resposta"]
    return None, None


def rodar():
    cfg = config()
    if not cfg.get("dm", {}).get("ativo"):
        registrar_agente("dm", "pausado", "Esperando a Meta liberar a permissão de mensagens (ver LEIAME)")
        print("DM desligado no config.json")
        return
    G, tk, uid = acesso()
    estado = ler_json(ESTADO, {}) or {}
    feitas = estado.setdefault("respondidas", {})
    r = chamar("GET", f"{G}/me/conversations", params={
        "platform": "instagram", "fields": "updated_time,messages.limit(1){id,message,from,created_time}",
        "limit": 30, "access_token": tk})
    if not r.ok:
        motivo = erro_meta(r)
        registrar_agente("dm", "bloqueado" if eh_falta_permissao(r) else "erro", "Não consegui ler o direct: " + motivo[:90])
        print(motivo)
        return
    respondidas, esperando, avisos = 0, 0, []
    for conv in r.json().get("data", []):
        msgs = (conv.get("messages") or {}).get("data") or []
        if not msgs:
            continue
        m = msgs[0]
        de = (m.get("from") or {}).get("id")
        if de == uid or not de:
            continue  # última mensagem é nossa
        h = embaralhar(m["id"])
        if h in feitas:
            continue
        tipo, texto = resposta_para(m.get("message", ""), cfg)
        if not texto:
            esperando += 1
            continue
        env = chamar("POST", f"{G}/me/messages", params={"access_token": tk},
                     json={"recipient": {"id": de}, "message": {"text": texto}})
        if env.ok:
            respondidas += 1
            feitas[h] = {"em": iso(), "tipo": tipo}
        else:
            avisos.append(erro_meta(env))
    estado["respondidas"] = dict(list(feitas.items())[-500:])
    gravar_se_mudou(ESTADO, estado)
    resumo = ler_json(RESUMO, {}) or {}
    resumo.update({"_leia": "Resumo do respondedor de DM da Glai (sem dados de quem escreveu).", "atualizado": iso(),
                   "respondidas_agora": respondidas, "esperando_gio": esperando,
                   "total_respondidas": resumo.get("total_respondidas", 0) + respondidas, "avisos": avisos[:3]})
    gravar_se_mudou(RESUMO, resumo)
    frase = f"{respondidas} DM(s) respondida(s); {esperando} esperando o Gio"
    registrar_agente("dm", "trabalhou" if respondidas else "ok", frase, esperando=esperando)
    print(frase)


if __name__ == "__main__":
    rodar()
