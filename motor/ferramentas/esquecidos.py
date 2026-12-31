"""esquecidos.py antes.py depois.py : tempos que o reloja2 deixou parados dentro de uma cena em que os outros andaram (ou que ficaram ao contrario)."""
import re, sys, bisect
NUM = re.compile(r'(?<![\w.#])\d+\.\d+(?![\w.])')
def cenas(p):
    s = open(p).read(); ms = list(re.finditer(r'^@pl\(([\d.]+)', s, re.M)); fim = s.find('\ndef gera'); fim = fim if fim > 0 else len(s); r = {}
    ordem = []
    for i, m in enumerate(ms):
        b = ms[i + 1].start() if i + 1 < len(ms) else fim; q = s[m.start():b]; nome = re.search(r'\ndef (\w+)', q).group(1); r[nome] = (q, s.count('\n', 0, m.start()) + 1, float(m.group(1))); ordem.append(nome)
    return r, ordem
A, oa = cenas(sys.argv[1]); B, ob = cenas(sys.argv[2]); tot = 0
for k, n in enumerate(ob):
    if n not in A: print('cena nova', n); continue
    qa, la, ia = A[n]; qb, lb, ib = B[n]; na, nb = list(NUM.finditer(qa)), list(NUM.finditer(qb))
    fa = A[oa[k + 1]][2] if k + 1 < len(oa) else 99; fb = B[ob[k + 1]][2] if k + 1 < len(ob) else 99
    if len(na) != len(nb): print(f'-- {n} ({lb}): mexida a mao, {len(na)} e {len(nb)} numeros; conferir {ib}..{fb}'); 
    par = sorted({(float(x.group()), float(y.group())) for x, y in zip(na, nb) if x.group() != y.group() and ia - .3 <= float(x.group()) <= fa + .3}) if len(na) == len(nb) else [(ia, ib), (fa, fb)]
    par = sorted(set(par + [(ia, ib), (fa, fb)]))
    def esp(v):
        i = bisect.bisect([p[0] for p in par], v); i = min(max(i, 1), len(par) - 1); (a0, b0), (a1, b1) = par[i - 1], par[i]; return b0 + (b1 - b0) * (v - a0) / max(1e-6, a1 - a0)
    vistos = {x.group() for x in na}
    for y in nb:
        v = float(y.group()); pre = qb[max(0, y.start() - 34):y.start()]; pos = qb[y.end():y.end() + 14]
        if not (ia - .02 <= v <= fa + .02) or y.group() not in vistos: continue
        if abs(esp(v) - v) < .05: continue
        tempo = re.search(r'(\bT\(|\b(?:ek|k01|pop_|bate_|sobe_|cai_|es|eo)\([^()]*|@|cortes=\[[^\]]*\(|\bt\s*[<>]=?\s*|ate\([^()]*)$', pre)
        if len(na) == len(nb) and any(x.group() != z.group() and z.start() == y.start() for x, z in zip(na, nb)): continue
        tot += 1; print(f"{'TEMPO' if tempo else 'talvez'} {n} ({lb + qb.count(chr(10), 0, y.start())}) {v} (esperado {esp(v):.2f}): ...{pre.strip()}[{y.group()}]{pos.strip()}".replace('\n', ' / '))
print(tot, 'parados')
