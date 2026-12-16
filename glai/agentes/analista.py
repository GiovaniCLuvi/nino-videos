"""Agente ANALISTA DE MÉTRICAS da Glai.

Roda todo dia às 7h40, depois das "Métricas do dia" do robô (que já puxam o @glai.ia
para dados/metricas.json > contas_instagram > glai.ia). Não chama a Meta: só lê e calcula.
Grava dados/glai/analise.json com seguidores, crescimento, ranking dos posts por
taxa de salvamento e de envio (os sinais que o Instagram mais usa pra mostrar pra
quem não segue), comparação carrossel x reel e recomendações com regra clara.
Nunca afirma tendência com menos de 3 posts por grupo.
"""
import csv, sys
from datetime import datetime, timedelta
from statistics import mean

from base import RAIZ, DADOS, CONTA, agora, iso, ler_json, gravar_json, registrar_agente

SAIDA = DADOS / "analise.json"
MIN_GRUPO = 3


def taxa(a, b):
    return round(a / b, 4) if b else None


def ler_historico(caminho):
    pontos = []
    try:
        with open(caminho, encoding="utf-8") as f:
            for l in csv.DictReader(f):
                if l.get("rede") == "instagram@" + CONTA:
                    pontos.append((l["data"], int(float(l.get("seguidores") or 0))))
    except FileNotFoundError:
        pass
    return sorted(pontos)


def crescimento(pontos, dias, hoje):
    if not pontos:
        return None
    alvo = (hoje - timedelta(days=dias)).isoformat()
    antes = [p for p in pontos if p[0] <= alvo]
    base = antes[-1][1] if antes else pontos[0][1]
    return pontos[-1][1] - base


def info_fila(fila):
    """legenda (início) -> dados do post na agenda (pilar, cta, id)."""
    m = {}
    for p in fila.get("posts", []):
        if p.get("instagram_conta") != CONTA:
            continue
        link = ((p.get("redes") or {}).get("instagram") or {}).get("link", "")
        m[link or p["id"]] = p
        m[(p.get("legenda") or "")[:40]] = p
    return m


def analisar(metricas, fila, pontos, hoje):
    conta = (metricas.get("contas_instagram") or {}).get(CONTA) or {}
    if conta.get("erro"):
        return {"estado": "erro", "erro": conta["erro"][:200]}
    mapa = info_fila(fila)
    posts = []
    for v in conta.get("videos", []):
        alcance = v.get("alcance") or 0
        ag = mapa.get(v.get("link")) or mapa.get((v.get("titulo") or "")[:40]) or {}
        formato = "reel" if v.get("tipo") == "REELS" or "tempo_medio_s" in v else "carrossel"
        p = {"titulo": ag.get("titulo") or (v.get("titulo") or "")[:60], "data": v.get("data"), "link": v.get("link"),
             "formato": ag.get("formato") or formato, "pilar": ag.get("pilar", ""), "cta": ag.get("cta", ""),
             "alcance": alcance, "views": v.get("views"), "curtidas": v.get("likes", 0), "comentarios": v.get("comentarios", 0),
             "salvos": v.get("salvos", 0), "envios": v.get("compartilhamentos", 0), "seguidores_ganhos": v.get("seguidores_ganhos"),
             "taxa_salvar": taxa(v.get("salvos", 0), alcance), "taxa_enviar": taxa(v.get("compartilhamentos", 0), alcance),
             "taxa_curtir": taxa(v.get("likes", 0), alcance)}
        # nota simples: envio pesa mais (alcança quem não segue), depois salvar, depois curtir
        p["nota"] = round(3 * (p["taxa_enviar"] or 0) + 2 * (p["taxa_salvar"] or 0) + (p["taxa_curtir"] or 0), 4) if alcance else None
        posts.append(p)
    com_alcance = [p for p in posts if p["alcance"]]
    ranking = sorted(com_alcance, key=lambda p: -p["nota"])
    grupos = {}
    for chave in ("formato", "pilar", "cta"):
        g = {}
        for p in com_alcance:
            if p[chave]:
                g.setdefault(p[chave], []).append(p)
        grupos[chave] = {k: {"posts": len(v), "alcance_medio": round(mean(x["alcance"] for x in v)),
                             "nota_media": round(mean(x["nota"] for x in v), 4)} for k, v in g.items()}
    recs = []
    for chave, nome in (("formato", "formato"), ("pilar", "tipo de conteúdo"), ("cta", "chamada")):
        validos = {k: v for k, v in grupos[chave].items() if v["posts"] >= MIN_GRUPO}
        if len(validos) >= 2:
            melhor = max(validos, key=lambda k: validos[k]["nota_media"])
            pior = min(validos, key=lambda k: validos[k]["nota_media"])
            if validos[melhor]["nota_media"] >= 1.3 * max(validos[pior]["nota_media"], 1e-6):
                recs.append(f"No {nome}, '{melhor}' está indo melhor que '{pior}' ({validos[melhor]['posts']} x {validos[pior]['posts']} posts). Faz mais '{melhor}'.")
    if len(com_alcance) < 2 * MIN_GRUPO:
        recs.append(f"Ainda poucos posts com dados ({len(com_alcance)}). Com {2 * MIN_GRUPO} ou mais eu começo a comparar formatos.")
    seg = conta.get("seguidores")
    return {"estado": "ok", "seguidores": seg, "crescimento_7d": crescimento(pontos, 7, hoje),
            "crescimento_30d": crescimento(pontos, 30, hoje), "historico": pontos[-60:],
            "posts": len(posts), "melhores": ranking[:3], "piores": ranking[-3:][::-1] if len(ranking) > 3 else [],
            "grupos": grupos, "recomendacoes": recs,
            "comentarios_total": sum(p["comentarios"] or 0 for p in posts)}


def rodar():
    metricas = ler_json(RAIZ / "dados" / "metricas.json", {}) or {}
    fila = ler_json(RAIZ / "agenda" / "fila.json", {}) or {}
    pontos = ler_historico(RAIZ / "dados" / "historico.csv")
    a = analisar(metricas, fila, pontos, agora().date())
    a.update({"_leia": "Análise diária do @glai.ia (gerada por glai/agentes/analista.py).",
              "atualizado": iso(), "metricas_de": metricas.get("atualizado")})
    gravar_json(SAIDA, a)
    if a["estado"] != "ok":
        frase = "Sem métricas da Glai: " + a.get("erro", "")[:80]
    elif a.get("seguidores") is None:
        frase = "Métricas da Glai ainda não chegaram (saem às 7h17)"
    else:
        c7 = a.get("crescimento_7d")
        frase = f"{a['seguidores']} seguidores" + (f", {c7:+d} em 7 dias" if c7 is not None else "")
        if a["melhores"]:
            frase += f". Melhor post: {a['melhores'][0]['titulo'][:40]}"
    registrar_agente("analista", "trabalhou" if a.get("seguidores") is not None else "ok", frase)
    print(frase)
    for r in a.get("recomendacoes", []):
        print("  -", r)


if __name__ == "__main__":
    rodar()
