"""python3 meio.py video.mp4 modulo pasta [frac] -> folhas 5x3 com UM quadro de cada imagem do video (a frac do trecho), para conferir desenho por desenho"""
import sys, subprocess, os, glob
from PIL import Image, ImageDraw
R = '/mnt/project-files/fabrica/estudio'; sys.path[:0] = [R + '/motor', R + '/motor/pecas', R]
os.chdir(R + '/motor'); import motor
from importlib import import_module
vid, mod, out = sys.argv[1], sys.argv[2], sys.argv[3]; fr = float(sys.argv[4]) if len(sys.argv) > 4 else .7
sys.argv = sys.argv[:1]
for n in ("encena", "natal", "linha", "vivo"):
    try: import_module(n)
    except Exception: pass
Z = import_module(mod); import palco as PA
ini = [p[0] for p in PA.PLANOS]; ts = sorted({round(a, 3) for a in ini} | {round(c[0], 3) for k in PA.CORTES.values() for c in k}); fim = 71.75; ts.append(fim)
nome = {p[0]: p[3] for p in PA.PLANOS}; q = [(a + fr * (b - a), next(p[3] for p in reversed(PA.PLANOS) if p[0] <= a + 1e-3)) for a, b in zip(ts, ts[1:])]
os.makedirs(out, exist_ok=True); [os.remove(f) for f in glob.glob(out + '/*.jpg')]
quadros = [round(t * 30) for t, _ in q]; sel = '+'.join(f'eq(n,{n})' for n in quadros)
r = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"select='{sel}',scale=384:683", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
n = 384 * 683 * 3; ims = [Image.frombytes("RGB", (384, 683), r[i * n:(i + 1) * n]) for i in range(len(r) // n)]
for k in range(0, len(ims), 15):
    S = Image.new("RGB", (1920, 2049))
    for j, im in enumerate(ims[k:k + 15]): ImageDraw.Draw(im).text((6, 4), f"{q[k + j][0]:.2f} {q[k + j][1]}", fill=(255, 0, 0)); S.paste(im, (384 * (j % 5), 683 * (j // 5)))
    S.save(f"{out}/m{k // 15:02d}.jpg", quality=88)
print(len(ims), "imagens")
