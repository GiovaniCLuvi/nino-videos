"""fins.py ID vivoNN antes.py [grava] : acerta o fim de ek/k01 (terceiro numero) que ficou no tempo do rascunho nos 3 primeiros segundos."""
import re, sys, json, bisect
ID, mod, ant = sys.argv[1:4]; PQ = f'/mnt/project-files/fabrica/estudio/motor/pecas/{mod}.py'; P = f'/mnt/project-files/producao/{ID}/'
A = json.load(open(P + 'tempos_antigo.json')); N = json.load(open(P + 'tempos.json')); tot = N['total']; xs, ys = [0.0], [0.0]
for a, b in zip([w[1] for w in A['palavras']], [w[1] for w in N['palavras']]):
    if a > xs[-1] + .02 and b > ys[-1] + .005: xs.append(a); ys.append(b)
xs.append(max(A['total'], xs[-1] + .1)); ys.append(tot)
def W(t): i = min(max(bisect.bisect_right(xs, t) - 1, 0), len(xs) - 2); return ys[i] + (ys[i + 1] - ys[i]) * (t - xs[i]) / (xs[i + 1] - xs[i])
R = re.compile(r'\b(ek|k01)\(t, ([^(),]*), (\d*\.\d+)(?=[^\d])'); a = open(ant).read(); s = open(PQ).read()
MA, MS = list(R.finditer(a)), list(R.finditer(s)); print(mod, len(MA), len(MS), 'usos')
troca = []
import difflib
ka = [m.group(1) + '|' + m.group(3) for m in MA]; ks = [m.group(1) + '|' + m.group(3) for m in MS]
if len(MA) == len(MS): pares = list(zip(MA, MS))
else:
    sm = difflib.SequenceMatcher(None, [m.group(1) + a[m.end():m.end() + 20] for m in MA], [m.group(1) + s[m.end():m.end() + 20] for m in MS], autojunk=False); pares = [(MA[i + k], MS[j + k]) for i, j, n in sm.get_matching_blocks() for k in range(n)]
for x, y in pares:
    v = float(x.group(3))
    if x.group(3) == y.group(3) and v < 3.05 and x.group(2) != y.group(2):
        novo = f'{W(v):.2f}'; troca.append((y.start(3), y.end(3), novo)); print(f"  {s.count(chr(10), 0, y.start()) + 1}: {x.group()} => {y.group()} => fim {novo}")
    elif x.group(3) == y.group(3) and v < 8 and abs(W(v) - v) > .02: print(f"  olhar {s.count(chr(10), 0, y.start()) + 1}: {x.group()} => {y.group()} (mapa {W(v):.2f})")
if len(sys.argv) > 4:
    for i, j, n in sorted(troca, reverse=True): s = s[:i] + n + s[j:]
    open(PQ, 'w').write(s); print('gravado', len(troca))
