"""tres.py vivoNN total [passo] : tempos do comeco (+.10) de cada imagem do episodio, em linhas de 8, pra previa rapida."""
import re, sys, subprocess
mod, tot = sys.argv[1], float(sys.argv[2]); off = float(sys.argv[3]) if len(sys.argv) > 3 else .5
s = open(f'/mnt/project-files/fabrica/estudio/motor/pecas/{mod}.py').read(); ms = list(re.finditer(r'^@pl\(([\d.]+)', s, re.M)); T = set()
for i, m in enumerate(ms):
    b = ms[i + 1].start() if i + 1 < len(ms) else s.find('\ndef gera'); q = s[m.start():b]; t0 = float(m.group(1)); f = float(ms[i + 1].group(1)) if i + 1 < len(ms) else tot; T.add(t0)
    for v in re.findall(r'[<>]=? T\((\d*\.\d+)\)', q) + re.findall(r'[\[ ]\((\d*\.\d+), (?:\(|None|C0|R0)', q.split('\n')[0]):
        v = float(v)
        if t0 + .15 < v < f - .12: T.add(v)
T = sorted(T); k = [T[0]]
for t in T[1:]:
    if t - k[-1] > .14: k.append(t)
k.append(tot); r = [round(a + (b - a) * off, 2) for a, b in zip(k, k[1:])]
for i in range(0, len(r), 8): print(' '.join(map(str, r[i:i + 8])))
