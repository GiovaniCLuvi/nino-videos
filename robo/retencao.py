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
    saida = {}
    for v in publicos:
        try:
            pontos = curva(h, v["id"])
        except Exception as e:
            saida[v["id"]] = {"titulo": v["titulo"], "erro": str(e)[:200]}
            continue
        saida[v["id"]] = {"titulo": v["titulo"], "data": v["data"], "views": v["views"], "duracao_s": dur.get(v["id"]), "pontos": pontos}
    return saida
