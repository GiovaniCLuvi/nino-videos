"""Roda 1 vez por dia: puxa as métricas das 3 redes e renova os acessos que estão perto de vencer."""
import csv, json, sys, traceback
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from comum import RAIZ, agora, ler_cofre, gravar_cofre
import youtube, instagram, tiktok, zernio

REDES = {"youtube": youtube, "instagram": instagram, "tiktok": tiktok}

if __name__ == "__main__":
    cofre = ler_cofre()
    mudou = False
    for ch in [k for k in cofre if k.split("@")[0] == "instagram"]:
        mudou |= instagram.renovar(cofre, ch)
    if "tiktok" in cofre:
        mudou |= tiktok.renovar(cofre)
    saida = {"atualizado": agora().isoformat(timespec="minutes"), "redes": {}}
    for nome, mod in REDES.items():
        if nome not in cofre:
            saida["redes"][nome] = {"erro": "rede ainda não conectada"}
            continue
        try:
            saida["redes"][nome] = mod.metricas(cofre)
        except Exception as e:
            traceback.print_exc()
            saida["redes"][nome] = {"erro": str(e)[:300]}
    # Outras contas de Instagram (ex.: Glai), cada uma em "contas_instagram"
    saida["contas_instagram"] = {}
    for ch in [k for k in cofre if k.startswith("instagram@")]:
        try:
            saida["contas_instagram"][ch.split("@", 1)[1]] = instagram.metricas(cofre, ch)
        except Exception as e:
            traceback.print_exc()
            saida["contas_instagram"][ch.split("@", 1)[1]] = {"erro": str(e)[:300]}
    try:
        saida["contas"] = zernio.metricas_contas()  # contas novas (TikTok via Zernio)
    except Exception as e:
        traceback.print_exc()
        saida["contas"] = {"_erro": str(e)[:300]}
    if mudou:
        gravar_cofre(cofre)
    dados = RAIZ / "dados"
    dados.mkdir(exist_ok=True)
    (dados / "metricas.json").write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n")
    hist = dados / "historico.csv"
    novo = not hist.exists()
    with open(hist, "a", newline="") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(["data", "rede", "seguidores", "views_somadas", "videos"])
        for nome, r in saida["redes"].items():
            if "erro" in r:
                continue
            w.writerow([agora().date().isoformat(), nome, r.get("seguidores", 0),
                        sum(v.get("views", 0) or 0 for v in r.get("videos", [])), len(r.get("videos", []))])
    with open(hist, "a", newline="") as f:
        w = csv.writer(f)
        for user, r in saida.get("contas", {}).items():
            if user.startswith("_") or r.get("seguidores") is None:
                continue
            w.writerow([agora().date().isoformat(), "tiktok@" + user, r["seguidores"],
                        sum(v.get("views", 0) or 0 for v in r.get("videos", [])), len(r.get("videos", []))])
    with open(hist, "a", newline="") as f:
        w = csv.writer(f)
        for user, r in saida.get("contas_instagram", {}).items():
            if "erro" in r:
                continue
            w.writerow([agora().date().isoformat(), "instagram@" + user, r.get("seguidores", 0),
                        sum(v.get("views", 0) or 0 for v in r.get("videos", [])), len(r.get("videos", []))])
    # Curva de retenção do YouTube (em que segundo as pessoas saem). Refeita inteira todo dia.
    try:
        import retencao
        curvas = retencao.baixar(cofre, saida["redes"]["youtube"].get("videos", []))
        (dados / "retencao_youtube.json").write_text(json.dumps(
            {"atualizado": saida["atualizado"], "videos": curvas}, ensure_ascii=False, separators=(",", ":")) + "\n")
        print("retenção:", {v["titulo"][:25]: v.get("erro") or len(v["pontos"]) for v in curvas.values()})
    except Exception:
        traceback.print_exc()
    # Política da API do YouTube: dados do YouTube guardados no máximo 30 dias.
    import datetime as _dt
    limite = (agora().date() - _dt.timedelta(days=30)).isoformat()
    linhas = list(csv.reader(open(hist, newline="")))
    manter = [l for l in linhas[1:] if not (l[1] == "youtube" and l[0] < limite)]
    if len(manter) != len(linhas) - 1:
        with open(hist, "w", newline="") as f:
            csv.writer(f).writerows([linhas[0]] + manter)
    for nome, r in saida["redes"].items():
        print(nome, r.get("erro") or f"{r.get('seguidores')} seguidores, {len(r.get('videos', []))} vídeos")
    for user, r in saida.get("contas", {}).items():
        print("tiktok @" + user, r if user.startswith("_") else f"{r.get('seguidores')} seguidores, {len(r.get('videos', []))} vídeos, avisos: {r.get('avisos')}")
