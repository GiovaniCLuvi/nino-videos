"""acha quadro solto (defeito de 1 ou 2 quadros): muito diferente do anterior e do seguinte, mas o anterior e o seguinte sao parecidos entre si."""
import subprocess, sys, numpy as np
W, H_ = 180, 320
r = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H_}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
f = np.frombuffer(r, np.uint8).reshape(-1, H_, W, 3).astype(np.int16)[:, :200]      # sem a faixa da legenda
d = lambda a, b: (np.abs(a - b).max(-1) > 24).mean() * 100
out = []
for n in (1, 2):
    for i in range(1, len(f) - n):
        a, b, c = d(f[i - 1], f[i]), d(f[i + n - 1], f[i + n]), d(f[i - 1], f[i + n])
        m = min(a, b)
        if m > 1.2 and c < .55 * m: out.append((round(i / 30, 2), n, round(a, 1), round(b, 1), round(c, 1)))
print(len(f), "quadros;", len(out), "suspeitos (segundo, quadros, dif antes, dif depois, dif antes x depois)")
for o in out: print(o)
