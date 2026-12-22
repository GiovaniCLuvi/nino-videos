"""Curva de retenção: em que segundo de cada vídeo as pessoas saem.
Só o YouTube entrega a curva por API (YouTube Analytics, 100 pontos por vídeo). O Instagram entrega só a média e o "pulou nos 3 s",
e a API que usamos do TikTok não entrega nada disso."""
import datetime
import requests
from comum import checar
import youtube

URL = "https://youtubeanalytics.googleapis.com/v2/reports"
METRICAS = ("audienceWatchRatio,relativeRetentionPerformance,startedWatching,stoppedWatching,totalSegmentImpressions",
            "audienceWatchRatio,relativeRetentionPerformance")  # a 2ª é o plano B, se o Google recusar a 1ª


def curva(h, video_id, inicio="2026-11-01"):
    """Lista de dicts, um por centésimo do vídeo: {"r": 0.01..1.0, "audienceWatchRatio": ..., ...}. Vazia se o vídeo tem poucas views."""
    erro = None
    for metricas in METRICAS:
        r = requests.get(URL, headers=h, timeout=60, params={
            "ids": "channel==MINE", "startDate": inicio, "endDate": datetime.date.today().isoformat(),
            "dimensions": "elapsedVideoTimeRatio", "metrics": metricas, "filters": f"video=={video_id}", "sort": "elapsedVideoTimeRatio"})
        if r.status_code < 400:
            d = r.json()
            nomes = ["r"] + [c["name"] for c in d["columnHeaders"][1:]]
            return [dict(zip(nomes, l)) for l in d.get("rows", [])]
        erro = r
    checar(erro)


def duracoes(h, ids):
    import re
    r = checar(requests.get("https://www.googleapis.com/youtube/v3/videos", headers=h, timeout=60,
                            params={"part": "contentDetails", "id": ",".join(ids[:50])})).json()
    saida = {}
    for v in r.get("items", []):
        m = re.fullmatch(r"PT(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"])
        saida[v["id"]] = int(m[1] or 0) * 60 + int(m[2] or 0) if m else None
    return saida


def baixar(cofre, videos):
    h = {"Authorization": f"Bearer {youtube._token(cofre)}"}
    publicos = [v for v in videos if v.get("privacidade") == "public"]
    dur = duracoes(h, [v["id"] for v in publicos])
    saida, falas = {}, ler_falas()
    for v in publicos:
        try:
            pontos = curva(h, v["id"])
        except Exception as e:
            saida[v["id"]] = {"titulo": v["titulo"], "erro": str(e)[:200]}
            continue
        saida[v["id"]] = {"titulo": v["titulo"], "data": v["data"], "views": v["views"], "duracao_s": dur.get(v["id"]), "pontos": pontos}
        if pontos and v["id"] in falas:
            saida[v["id"]].update(analisar(pontos, falas[v["id"]]))
    return saida


# ---------- cruza a curva com a frase e a cena (dados/falas/<video>.json, gravado pelo motor na hora de pôr na fila)

def ler_falas():
    """id do YouTube -> falas do vídeo. Acha pela agenda (nome do arquivo) ou pelo campo "youtube" do próprio arquivo de falas."""
    import json
    from pathlib import Path
    from comum import RAIZ, ler_fila
    pasta = RAIZ / "dados" / "falas"
    por_nome = {a.stem: json.loads(a.read_text()) for a in pasta.glob("*.json")}
    saida = {f["youtube"]: f for f in por_nome.values() if f.get("youtube")}
    for p in ler_fila().get("posts", []):
        vid = (p.get("redes", {}).get("youtube") or {}).get("id")
        nome = Path(p.get("video") or "").stem
        if vid and nome in por_nome:
            saida[vid] = por_nome[nome]
    return saida


def _publico(pontos, total, t):
    """% de público no segundo t (cada ponto da curva é a média de 1/100 do vídeo, então vale para o meio do trecho)."""
    xs = [(p["r"] - 0.005) * total for p in pontos]
    ys = [p["audienceWatchRatio"] * 100 for p in pontos]
    if t <= xs[0]:
        return ys[0]
    for a, b, ya, yb in zip(xs, xs[1:], ys, ys[1:]):
        if t <= b:
            return ya + (yb - ya) * (t - a) / (b - a)
    return ys[-1]


def analisar(pontos, falas, minimo_s=2.0):
    """Quanto público cada fala perdeu. Junta falas curtas até dar 2 s, porque a curva não enxerga menos que isso."""
    total, blocos = falas["total"], []
    for f in falas["frases"]:
        if blocos and blocos[-1]["fim"] - blocos[-1]["ini"] < minimo_s:
            blocos[-1]["fim"] = f["fim"]
            blocos[-1]["texto"] += " " + f["texto"]
            blocos[-1]["cena"] = blocos[-1]["cena"] or f.get("cena")
        else:
            blocos.append({"ini": f["ini"], "fim": f["fim"], "texto": f["texto"], "cena": f.get("cena")})
    for i, b in enumerate(blocos):
        ate = blocos[i + 1]["ini"] if i + 1 < len(blocos) else total
        b["publico"] = round(_publico(pontos, total, b["ini"]), 1)
        b["perdeu"] = round(b["publico"] - _publico(pontos, total, ate), 1)
        b["por_s"] = round(b["perdeu"] / max(ate - b["ini"], 0.5), 2)
    ini, fim = min(10, total / 4), total - min(15, total / 4)
    p0, pa, pb, p1 = (_publico(pontos, total, t) for t in (0, ini, fim, total))
    ordem = sorted(blocos, key=lambda b: -b["por_s"])
    return {"zonas": {"comeco_ate_s": round(ini), "comeco": round(p0 - pa, 1), "meio": round(pa - pb, 1),
                      "final_desde_s": round(fim), "final": round(pb - p1, 1)},
            "quedas_inicio_e_meio": [b for b in ordem if b["ini"] < fim][:4],
            "quedas_final": [b for b in ordem if b["ini"] >= fim][:3],
            "segurou": sorted((b for b in blocos if ini <= b["ini"] < fim), key=lambda b: b["por_s"])[:3]}
