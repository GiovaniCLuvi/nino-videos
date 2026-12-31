"""encosta.py vivoNN ID: faz a primeira cena de cada frase comecar exatamente no corte da frase (tempo medido na voz)."""
import sys, json, re
mod, ID = sys.argv[1:3]; p = f'/mnt/project-files/fabrica/estudio/motor/pecas/{mod}.py'; s = open(p).read(); fr = json.load(open(f'/mnt/project-files/producao/{ID}/tempos.json'))['frases']
ms = [(m.start(1), m.end(1), float(m.group(1))) for m in re.finditer(r'^@pl\(([\d.]+)', s, re.M)]; troca = []
for f in fr[1:]:
    c = f['corte']; k = min(ms, key=lambda m: abs(m[2] - c)); dif = k[2] - c
    if abs(dif) > .16: print(f"!! sem cena no corte {c:.2f} ('{f['texto'][:30]}'), a mais perto comeca em {k[2]:.2f}")
    elif abs(dif) > .001: troca.append((k[0], k[1], c, k[2]))
for a, b, c, v in sorted(troca, reverse=True): s = s[:a] + f'{c:.3f}' + s[b:]
open(p, 'w').write(s); print(mod, len(troca), 'cenas encostadas no corte')
