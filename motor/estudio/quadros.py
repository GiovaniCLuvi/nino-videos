"""python3 quadros.py <ID> <saida.jpg> t1 t2 ... (tempos globais em s, ou i:frac = frase i na fracao frac)"""
import sys, math
sys.path.insert(0, "/mnt/project-files/fabrica/estudio"); sys.path.insert(0, "/mnt/project-files/fabrica/estudio/videos")
from PIL import Image
ID, out, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
M = __import__(ID)
V = M.V
import base
from base import W, H
FR = V.frases
tg = []
for s in ts:
    if ":" in s:
        i, fr = s.split(":"); i = int(i); fr = float(fr)
        a = FR[i]["corte"]; b = FR[i + 1]["corte"] if i + 1 < len(FR) else V.total
        tg.append(a + (b - a) * fr)
    else:
        tg.append(float(s))
ims = []
for t in tg:
    surf, cr = base.novo_cr()
    V.quadro(cr, t); surf.flush()
    im = Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB").resize((270, 480))
    ims.append(im)
cols = min(8, len(ims)); rows = math.ceil(len(ims) / cols)
S = Image.new("RGB", (270 * cols, 480 * rows), "white")
for k, im in enumerate(ims):
    S.paste(im, ((k % cols) * 270, (k // cols) * 480))
S.save(out, quality=80)
print(out, [round(x, 2) for x in tg])
