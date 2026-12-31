"""falas.py ID vivoNN nome repo : grava dados/falas/<nome>.json com o que e dito e o que aparece em cada frase (o robo usa pra dizer em que frase o publico sai)."""
import sys, re, json
from pathlib import Path
ID, mod, nome, repo = sys.argv[1:5]; MOT = '/mnt/project-files/fabrica/estudio/motor'; sys.path[:0] = [MOT, MOT + '/..', MOT + '/pecas']
import motor
s = (Path(MOT) / 'pecas' / (mod + '.py')).read_text(); C = []
for m in re.finditer(r'^@pl\(([\d.]+)[^\n]*\n(?:#[^\n]*\n)*def (\w+)\([^)]*\):[ \t]*(#[^\n]*)?', s, re.M): C.append((float(m.group(1)), (m.group(3) or m.group(2)).lstrip('# ').strip()))
fr = json.loads(Path(f'/mnt/project-files/producao/{ID}/tempos.json').read_text())['frases']; ini = [f['ini'] - .25 for f in fr] + [1e9]; ini[0] = -1
cenas = [' + '.join(c for t, c in C if a <= t < b) or [c for t, c in C if t < b][-1] for a, b in zip(ini, ini[1:])]
motor.gravar_falas(ID, nome, repo, cenas); print(nome, len(fr), 'frases', len(C), 'cenas')
