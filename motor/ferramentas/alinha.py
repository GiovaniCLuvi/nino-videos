"""alinha.py ID [--grava]: confere/refaz o tempo de cada palavra pela pausa real da voz.
Casa os trechos falados (entre silencios) com pedacos do texto por contagem de silabas (programacao dinamica).
Mostra o quanto o tempos.json atual esta fora do lugar."""
import sys, json, re, subprocess, unicodedata, math
import numpy as np
ID = sys.argv[1]; P = f'/mnt/project-files/producao/{ID}/'; SR = 16000
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', P + 'narracao.wav', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float) / 32768
H = 160; n = len(a) // H; e = np.sqrt((a[:n * H].reshape(n, H) ** 2).mean(1)) + 1e-7; db = 20 * np.log10(e); db = np.convolve(db, np.ones(3) / 3, 'same')
LIM = -37.0; MIN = .085
d = json.load(open(P + 'tempos.json')); W = d['palavras']; F = d['frases']; tot = d['total']
sil = []; i = 0
while i < n:
    if db[i] < LIM:
        j = i
        while j < n and db[j] < LIM: j += 1
        if (j - i) * .01 >= MIN: sil.append((i * .01, j * .01))
        i = j
    else: i += 1
seg = []; t0 = 0.0
for s, f in sil:
    if s - t0 > .16: seg.append([t0, s])
    t0 = f
if tot - t0 > .16: seg.append([t0, tot])
VOG = 'aeiouy'
def silabas(p):
    q = unicodedata.normalize('NFD', p.lower()); cru = ''.join(c for c in q if not unicodedata.combining(c)); cru = re.sub(r'[^a-z]', '', cru)
    cru = re.sub(r'([qg])u(?=[ei])', r'\1', cru); cru = re.sub(r'qu', 'q', cru); g = re.findall(r'[aeiou]+', cru); k = 0
    for v in g: k += 1 if len(v) == 1 or re.fullmatch(r'(ai|ei|oi|ui|au|eu|iu|ou|ao|ae|oe|ua|uo|ia|io)', v) and not re.fullmatch(r'(ia|io|ua)', v) else max(1, len(v) - (1 if len(v) > 2 else 0))
    return max(1, k)
pal = [w[0] for w in W]; syl = [silabas(p) + (.25 if p[-1:] in '.,!?:"' else 0) for p in pal]; pont = [bool(re.search(r'[.,!?:;]["”]?$', p)) for p in pal]
fimf = {f['p1'] for f in F}; m = len(pal); cum = [0.0]
for i in range(m):
    x = syl[i]
    if i and unicodedata.normalize('NFD', pal[i].lower())[0] in 'aeiou' and unicodedata.normalize('NFD', pal[i - 1].lower().strip('",.'))[-1] in 'aeiou' and not pont[i - 1]: x -= .45
    cum.append(cum[-1] + x)
K = len(seg); fala = sum(b - a for a, b in seg); R = cum[-1] / fala
INF = 1e18; D = np.full((K + 1, m + 1), INF); B = np.zeros((K + 1, m + 1), int); D[0][0] = 0
for k in range(1, K + 1):
    L = seg[k - 1][1] - seg[k - 1][0]; gap = (seg[k][0] - seg[k - 1][1]) if k < K else 9
    for j in range(k, m + 1):
        pen = 0 if j == m else (0 if j - 1 in fimf else .10 if pont[j - 1] else 1.2 + 3 * gap)
        for i in range(max(0, j - 34), j):
            if D[k - 1][i] >= INF: continue
            s = cum[j] - cum[i]; ex = s / R; c = ((L - ex) / (.10 + .13 * ex)) ** 2 * .5
            # fim de frase sem pausa la dentro custa um pouco
            c += sum(.55 for q in range(i, j - 1) if q in fimf) + sum(.12 for q in range(i, j - 1) if pont[q] and q not in fimf); v = D[k - 1][i] + c + pen
            if v < D[k][j]: D[k][j] = v; B[k][j] = i
j = m; cortes = []
for k in range(K, 0, -1): i = B[k][j]; cortes.append((i, j)); j = i
cortes.reverse(); novo = [None] * m
for (i, j), (t0, t1) in zip(cortes, seg):
    s = cum[j] - cum[i]
    for q in range(i, j): novo[q] = [pal[q], round(t0 + (t1 - t0) * (cum[q] - cum[i]) / s, 3), round(t0 + (t1 - t0) * (cum[q + 1] - cum[i]) / s, 3)]
dif = [novo[q][1] - W[q][1] for q in range(m)]
print(f'{ID}: {K} trechos, {R:.2f} sil/s, custo {D[K][m]:.1f}; diferenca de inicio: mediana {np.median(np.abs(dif)):.2f} max {max(map(abs, dif)):.2f}')
if '-v' in sys.argv:
    for (i, j), (t0, t1) in zip(cortes, seg): print(f'{t0:6.2f}-{t1:6.2f} {(cum[j]-cum[i])/(t1-t0):4.1f} sil/s  antes {W[i][1]:6.2f}  {" ".join(pal[i:j])}')
for f in F:
    q = f['p0']
    if abs(dif[q]) > .2: print(f"  frase '{f['texto'][:38]}' antes {W[q][1]:.2f} -> agora {novo[q][1]:.2f}")
json.dump(novo, open(f'/root/w/alinha_{ID}.json', 'w'), ensure_ascii=False)
