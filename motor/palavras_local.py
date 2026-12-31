"""Gera words.json SEM transcrição paga: acha as pausas do áudio (ffmpeg silencedetect),
casa as N-1 maiores pausas com as fronteiras das frases do roteiro e espalha as palavras
de cada frase pelo tamanho (letras). Uso: python3 palavras_local.py ID roteiros/X.ep [--texto arquivo.txt]
Para Roça: --texto ../../formatos-novos/roca/RNN-narracao.txt (1 frase por linha)."""
import sys, re, json, subprocess, pathlib
PROD = pathlib.Path("/mnt/project-files/producao")

def frases_ep(ep):
    sys.path.insert(0, "/mnt/project-files/fabrica/estudio/motor")
    import motor
    cab, fr = motor.ler(ep)
    return [f["texto"] for f in fr]

def silencios(mp3, db=-35, d=0.18):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", f"silencedetect=noise={db}dB:d={d}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    dur = float(re.findall(r"Duration: (\d+):(\d+):([\d.]+)", r) and (lambda h, m, s: int(h)*3600+int(m)*60+float(s))(*re.findall(r"Duration: (\d+):(\d+):([\d.]+)", r)[0]))
    return list(zip(ini, fim)), dur

def main():
    ID, ep = sys.argv[1], sys.argv[2]
    if "--texto" in sys.argv:
        fr = [l.strip() for l in open(sys.argv[sys.argv.index("--texto") + 1], encoding="utf-8") if l.strip()]
    else:
        fr = frases_ep(ep)
    p = PROD / ID; mp3 = p / "narracao_bruta.mp3"
    n_ped = sum(len([x for x in re.split(r'(?<=[.!?:;])\s+', f) if x]) for f in fr)
    for db, d in ((-35, 0.18), (-32, 0.14), (-30, 0.10), (-28, 0.08)):
        sil, dur = silencios(mp3, db, d)
        if len(sil) >= n_ped + 1:
            break
    fala_ini = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    fala_fim = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
    meio = [s for s in sil if s[0] > fala_ini + 0.3 and s[1] < fala_fim - 0.3]
    n = len(fr)
    # quebra cada linha em pedaços pela pontuação (. ! ? : ;) para casar com as pausas reais
    ped = []   # (linha, texto)
    for i, f in enumerate(fr):
        for s in [x for x in re.split(r'(?<=[.!?:;])\s+', f) if x]:
            ped.append((i, s))
    if len(meio) < len(ped) - 1:   # poucas pausas: casa só as fronteiras de linha
        ped = [(i, f) for i, f in enumerate(fr)]
    tam = [len(s) for _, s in ped]; tot = sum(tam); acc = 0; esper = []
    for t in tam[:-1]:
        acc += t; esper.append(fala_ini + (fala_fim - fala_ini) * acc / tot)
    M, P = len(esper), len(meio)
    rate = (fala_fim - fala_ini) / tot
    exp = [t * rate for t in tam]
    INF = 1e9
    mid = [(a_ + b_) / 2 for a_, b_ in meio]; du = [b_ - a_ for a_, b_ in meio]
    if P < M:
        raise SystemExit(f"poucas pausas ({P}) para {M} fronteiras")
    def custo(dt, e):   # desvio relativo da duração do pedaço
        return abs(dt - e) / max(e, 0.6)
    D = [[INF] * P for _ in range(M)]; T = [[-1] * P for _ in range(M)]
    for j in range(P):
        D[0][j] = custo(mid[j] - fala_ini, exp[0]) - 1.5 * du[j]
    for i in range(1, M):
        for j in range(i, P):
            best, arg = INF, -1
            for k in range(i - 1, j):
                v = D[i - 1][k] + custo(mid[j] - mid[k], exp[i])
                if v < best:
                    best, arg = v, k
            D[i][j] = best - 1.5 * du[j]; T[i][j] = arg
    fimc = lambda j: D[M - 1][j] + custo(fala_fim - mid[j], exp[M])
    j = min(range(P), key=fimc); esc = [0] * M
    for i in range(M - 1, -1, -1):
        esc[i] = j; j = T[i][j]
    bpi = [meio[k] for k in esc]
    # fronteiras de linha = pausas dos pedaços que fecham linha
    escolh = [bpi[k] for k in range(M) if ped[k][0] != ped[k + 1][0]]
    bord = [fala_ini] + [x for a_, b_ in escolh for x in (a_, b_)] + [fala_fim]
    words = []
    for i, f in enumerate(fr):
        a, b = bord[2 * i], bord[2 * i + 1]
        ws = f.split(); pes = [len(w) + 1 for w in ws]; T = sum(pes); t = a
        for w, pw in zip(ws, pes):
            d = (b - a) * pw / T
            words.append({"text": w, "type": "word", "start": round(t, 3), "end": round(t + d * 0.92, 3)}); t += d
    # 31/12/2026: o casamento por pausas errava ate 7 s (N69, N71). O tempo final vem da propria voz.
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "ferramentas")); import escuta
        ini, fim, nota = escuta.ouve(str(mp3), [w["text"] for w in words]); pior = max(abs(w["start"] - float(a)) for w, a in zip(words, ini))
        for w, a, b in zip(words, ini, fim): w["start"], w["end"] = round(float(a), 3), round(float(b), 3)
        print(f"tempo de cada palavra medido na voz (nota {nota:.1f}; o chute por pausas errava ate {pior:.2f} s)")
    except Exception as e:
        print("ATENCAO: escuta.py falhou, ficou o chute por pausas (pode sair fora do tempo):", e)
    (p / "words.json").write_text(json.dumps({"words": words}, ensure_ascii=False))
    print(f"{ID}: {n} frases, {len(meio)} pausas internas, fala {fala_ini:.2f}-{fala_fim:.2f}s")

if __name__ == "__main__":
    main()
