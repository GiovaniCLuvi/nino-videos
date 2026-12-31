"""duracoes.py antes.py depois.py [razao] : compara a duracao de cada cena antes e depois da voz; mostra as que mudaram muito, as curtas e as longas sem corte."""
import re, sys
def cenas(p):
    s = open(p).read(); ms = list(re.finditer(r'^@pl\(([\d.]+)', s, re.M)); fim = s.find('FIM DOS PLANOS'); fim = fim if fim > 0 else s.find('\ndef gera'); r = []
    for i, m in enumerate(ms):
        b = ms[i + 1].start() if i + 1 < len(ms) else fim; q = s[m.start():b]; nome = re.search(r'@pl\([^\n]*\)\n(?:#[^\n]*\n)*def (\w+)', q).group(1)
        c = re.search(r'cortes=\[(.*?)\](?:\)|, )', q.split('\n')[0]); cs = [float(x) for x in re.findall(r'\((\d*\.\d+), (?:\(|None|C0|R0|[a-zA-Z_])', c.group(1))] if c else []; r.append((nome, float(m.group(1)), cs))
    return r
A, B = cenas(sys.argv[1]), cenas(sys.argv[2]); lim = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25; tot = float(sys.argv[4]) if len(sys.argv) > 4 else 99
for i, (a, b) in enumerate(zip(A, B)):
    fa = A[i + 1][1] if i + 1 < len(A) else a[1] + 1; fb = B[i + 1][1] if i + 1 < len(B) else tot; da, db = fa - a[1], fb - b[1]; k = [b[1]] + sorted(b[2]) + [fb]; gaps = [round(y - x, 2) for x, y in zip(k, k[1:])]
    marca = ('MAIS ' if db / da > lim else '') + ('MENOS ' if da / db > lim else '') + ('CURTA ' if min(gaps) < .22 else '') + ('PARADA ' if max(gaps) > .80 else '')
    if marca: print(f'{b[0]:16s} {b[1]:6.2f}  {da:.2f} -> {db:.2f}  trechos {gaps}  {marca}')
