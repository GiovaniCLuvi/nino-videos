"""compara cor, detalhe e contraste: python3 olhar.py a.mp4 b.mp4 ... (ate 71 s, 2 quadros por segundo)"""
import subprocess, sys, numpy as np
W, H_ = 270, 480
def q(v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-t", "71", "-i", v, "-vf", f"fps=2,scale={W}:{H_}:force_original_aspect_ratio=increase,crop={W}:{H_}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H_, W, 3).astype(np.float32)
for v in sys.argv[1:]:
    f = q(v); R, G, B = f[..., 0], f[..., 1], f[..., 2]
    mx, mn = f.max(-1), f.min(-1); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0); L = .299 * R + .587 * G + .114 * B
    rg, yb = R - G, .5 * (R + G) - B
    col = np.sqrt(rg.std((1, 2)) ** 2 + yb.std((1, 2)) ** 2) + .3 * np.sqrt(rg.mean((1, 2)) ** 2 + yb.mean((1, 2)) ** 2)
    gx, gy = np.abs(np.diff(L, axis=2))[:, :-1], np.abs(np.diff(L, axis=1))[:, :, :-1]; ed = ((gx + gy) > 28).mean((1, 2))
    esc = (L < 45).mean((1, 2)); med = lambda a: (round(float(np.percentile(a, 10)), 3), round(float(np.median(a)), 3), round(float(np.percentile(a, 90)), 3))
    print(v.split("/")[-1][:34].ljust(34), "sat", med(sat.mean((1, 2))), "brilho", med(L.mean((1, 2))), "contraste", med(L.std((1, 2))), "cores", med(col), "detalhe", med(ed), "preto", med(esc))
