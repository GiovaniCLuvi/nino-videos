"""python3 stems.py roteiro.ep  -> separa voz, efeitos e musica; lista onde o efeito cobre a voz (efeito menos voz, em dB, janela de 0,2 s)"""
import sys, os, numpy as np, soundfile as sf
R = '/mnt/project-files/fabrica/estudio'
sys.path[:0] = [R + '/motor', R + '/motor/pecas', R, R + '/videos/rua_dez']
os.chdir(R + '/motor')
import motor, som
from somkit import mixar_com
cab, frases, V = motor.video(sys.argv[1]); n = len(frases)
som.ALINHA = cab.get("som_no_quadro") == "sim"; som.VOLUME = None; cap = {}
def salvar(self, nome="x"): cap.update(v=self.voz.copy(), s=self.sfx.copy(), m=self.musica.copy()); return None
som.Mix.salvar = salvar
mixar_com(V, motor.trilha(cab, n), motor.sons(frases), ambientes=motor.ambientes(cab))
SR = som.SR; w = int(.2 * SR); L = min(len(x) for x in cap.values()) // w; rms = lambda x: np.sqrt((x[:L * w].reshape(L, w) ** 2).mean(1) + 1e-12)
v, s = 20 * np.log10(rms(cap['v'])), 20 * np.log10(rms(cap['s'])); voz = np.median(v[v > -45])
for k, x in cap.items(): sf.write(f'/tmp/stem_{k}.wav', x, SR)
print("voz mediana", round(voz, 1), "dB; efeito mais alto", round(s.max(), 1), "dB")
ev = [(round(i * .2, 1), round(s[i] - max(v[i], voz - 14), 1), v[i] > voz - 12) for i in range(L)]
print("cobre a voz (efeito > voz - 5 dB enquanto ele fala):"); print('  '.join(f"{t}s:{d:+}" for t, d, f in ev if f and d > -5) or "nada")
print("efeito forte fora da fala:"); print('  '.join(f"{t}s:{d:+}" for t, d, f in ev if not f and d > 0) or "nada")
top = sorted(ev, key=lambda e: -s[int(round(e[0] * 5))])[:14]; print("janelas com efeito mais alto (dB acima da voz mediana):", '  '.join(f"{t}s:{s[int(round(t * 5))] - voz:+.1f}" for t, d, f in top))
