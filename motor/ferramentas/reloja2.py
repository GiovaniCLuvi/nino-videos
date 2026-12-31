"""reloja2.py vivoNN ID plano.json : passa as cenas pro tempo certo. plano.json: {"fora": [cenas que saem], "cenas": {nome: [[velho, novo], ...]}, "corta": {nome: [cortes que saem (tempo velho)]}}
Cena sem regra no plano segue o mapa das palavras. Depois rode encosta.py."""
import sys, json, re, bisect
mod, ID, pj = sys.argv[1:4]; PQ = '/mnt/project-files/fabrica/estudio/motor/pecas/'; P = f'/mnt/project-files/producao/{ID}/'; pl = json.load(open(pj))
A = json.load(open(P + 'tempos_antigo.json')); N = json.load(open(P + 'tempos.json')); tot = N['total']; xs, ys = [0.0], [0.0]
for a, b in zip([w[1] for w in A['palavras']], [w[1] for w in N['palavras']]):
    if a > xs[-1] + .02 and b > ys[-1] + .005: xs.append(a); ys.append(b)
xs.append(max(A['total'], xs[-1] + .1)); ys.append(tot); totv = xs[-1]                       # o fim do rascunho vira o fim da voz
def mapa(xs, ys):
    def W(t):
        i = min(max(bisect.bisect_right(xs, t) - 1, 0), len(xs) - 2); return ys[i] + (ys[i + 1] - ys[i]) * (t - xs[i]) / (xs[i + 1] - xs[i])
    return W
geral = mapa(xs, ys); s = open(PQ + mod + '.py').read(); ms = list(re.finditer(r'^@pl\(([\d.]+)', s, re.M)); fim = s.rfind('\n', 0, s.find('FIM DOS PLANOS')) + 1 if 'FIM DOS PLANOS' in s else s.find('\ndef gera'); cen = []
for i, m in enumerate(ms):
    b = ms[i + 1].start() if i + 1 < len(ms) else fim; nome = re.search(r'^def (\w+)', s[m.start():b], re.M); nome = re.search(r'@pl\([^\n]*\)\n(?:#[^\n]*\n)*def (\w+)', s[m.start():b]).group(1); cen.append((float(m.group(1)), nome, m.start(), b))
def fim_cena(i): return cen[i + 1][0] if i + 1 < len(cen) else totv
out = [s[:cen[0][2]]]; usados = set(); sobra = []
for i, (t, nome, a, b) in enumerate(cen):
    f = fim_cena(i); bl = s[a:b]
    if nome in pl.get('fora', []):                                          # some so a cena; as funcoes de ajuda que vierem depois ficam
        usados.add(nome); m = re.match(r'@pl\([^\n]*\n(?:#[^\n]*\n)*def \w+\([^\n]*\n(?:[ \t]+[^\n]*\n|\n(?=[ \t]))*', bl); out.append(bl[m.end():]); continue
    W = geral
    if nome in pl.get('cenas', {}): q = pl['cenas'][nome]; usados.add(nome); W = mapa([p[0] for p in q], [p[1] for p in q])
    for c in pl.get('corta', {}).get(nome, []):
        n0 = bl; bl = re.sub(r'\(%s0*, (?:\([^()]*\)|None|C0|R0|\w+)\)(?:, )?' % re.escape(f'{c}'), '', bl, count=1); print('corte fora' if bl != n0 else '!! corte nao achado', nome, c)
    bl = re.sub(r', cortes=\[(\([^\]]*\)), \]', r', cortes=[\1]', bl).replace(', cortes=[]', '')
    def tr(m):
        g = m.group(); v = float(g); dec = len(g.split('.')[1])
        if g in ('3.14', '6.28', '9.42', '12.57') and re.search(r'\*\s*$', bl[max(0, m.start() - 3):m.start()]): return g
        if dec == 1 and t - .01 <= v <= f + .01 and re.match(r', (\(|None|C0|R0)', bl[m.end():m.end() + 6]) and re.search(r'(cortes=\[|\), |0\), |None\), )\($', bl[max(0, m.start() - 12):m.start()]): return f'{W(v):.2f}'   # corte com uma casa so
        if dec == 1 and t - .6 <= v <= f + .6 and re.search(r'\b(ek|k01|pop_|bate_)\(t, (\d*\.\d+, )?$', bl[max(0, m.start() - 24):m.start()]): return f'{max(0, W(v)):.2f}'   # tempo com uma casa so dentro de ek/k01
        if abs(v - t) < 1e-6 or (dec >= 2 and t - .75 <= v <= f + .75 and (v >= 3 or re.search(r'(T\(|t, |@|, \(|\(\(|\[\()$', bl[max(0, m.start() - 4):m.start()]) or re.search(r'\b(ek|k01)\(t, [^(),]*, $', bl[max(0, m.start() - 40):m.start()]))) or (dec == 1 and t - .3 <= v <= f + .3 and (t > 12 or re.search(r'(T\(|@)$', bl[max(0, m.start() - 4):m.start()]))): return f'{W(v):.3f}' if abs(v - t) < 1e-6 else f'{max(0, W(v)):.2f}'
        if (t >= 3 or 'cortes' in bl[max(0, m.start() - 60):m.start()]) and t - .01 <= v <= f + .01 and v not in (3.14, 6.28, 9.42): sobra.append(f'{nome} {t:.2f}-{f:.2f}: {bl[max(0, m.start() - 34):m.end() + 14]!r}')
        return g
    out.append(re.sub(r'(?<![\w.#-])\d+\.\d+(?![\w.])', tr, bl))
out.append(s[fim:]); falta = (set(pl.get('fora', [])) | set(pl.get('cenas', {}))) - usados
if falta: print('!! nao achei', falta)
for q in sobra: print('  conferir (nao trocado):', q)
open(PQ + mod + '.py', 'w').write(''.join(out)); print('ok', mod, len(cen) - len([c for c in cen if c[1] in pl.get('fora', [])]), 'cenas')
