"""fora.py vivoNN: lista tempos usados numa cena que caem fora dela (provavel sobra do tempo antigo)."""
import re, sys
s = open(f'/mnt/project-files/fabrica/estudio/motor/pecas/{sys.argv[1]}.py').read(); ms = list(re.finditer(r'^@pl\(([\d.]+)', s, re.M)); fim = s.find('FIM DOS PLANOS'); fim = fim if fim > 0 else s.find('\ndef gera')
for i, m in enumerate(ms):
    b = ms[i + 1].start() if i + 1 < len(ms) else fim; q = s[m.start():b]; nome = re.search(r'@pl\([^\n]*\)\n(?:#[^\n]*\n)*def (\w+)', q).group(1); t = float(m.group(1)); f = float(ms[i + 1].group(1)) if i + 1 < len(ms) else 99; r = set()
    for g in re.finditer(r'\bT\((\d*\.\d+)\)|(?:ek|k01)\(\w+, (\d*\.\d+), (\d*\.\d+)\)|(?:pop_|bate_)\(\w+, (\d*\.\d+)|@(\d*\.\d+)|cortes=\[\((\d+\.\d+)|, (\d+\.\d+), (\d+\.\d+)\)[,)]', q):
        for k, v in enumerate(g.groups()):
            if v and (k < 6 or float(v) > max(3, t - 6) and float(v) < f + 6 and '.' in v and len(v.split('.')[1]) == 2) and not (t - .06 <= float(v) <= f + .15): r.add(v)
    if r: print(f'{nome:14s} {t:.2f}-{f:.2f} fora: {sorted(r, key=float)}')
