"""invertidos.py vivoNN.py [antes.py] : pares de tempo (inicio, fim) que ficaram ao contrario ou muito curtos depois do reloja2."""
import re, sys
s = open(sys.argv[1]).read(); a = open(sys.argv[2]).read() if len(sys.argv) > 2 else None
R = re.compile(r'\b(ek|k01|es|eo|ei|ate|anda|entre|janela|sobe_|vai)\(([^()]*)\)'); N = re.compile(r'(?<![\w.])-?\d*\.\d+|(?<![\w.])\d+')
def lista(x): return [(m.group(1), m.group(2), x.count('\n', 0, m.start()) + 1) for m in R.finditer(x)]
A = lista(a) if a else None; n = 0
for i, (f, args, l) in enumerate(lista(s)):
    p = [q.strip() for q in args.split(',')]; v = []
    for q in p:
        try: v.append(float(q))
        except ValueError: v.append(None)
    k = [z for z in v if z is not None]
    if f in ('ek', 'k01', 'es', 'eo', 'ei', 'entre', 'janela') and len(v) >= 3 and v[1] is not None and v[2] is not None: t0, t1 = v[1], v[2]
    elif f == 'ate' and len(v) >= 4 and v[2] is not None and v[3] is not None: t0, t1 = v[2], v[3]
    else: continue
    if t1 <= t0: n += 1; print('INVERTIDO', l, f, args, '| antes:', A[i][1] if A and i < len(A) else '')
print(n, 'invertidos')
