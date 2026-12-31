"""Mixagem dos videos novos (receita aprovada em 16/11: trilha ~23 dB abaixo da voz, G_TRILHA=-5, G_SFX=9,
harmonicos acima de 180 Hz para alto-falante de celular, ducking sob a fala).
Efeitos gravados: /mnt/project-files/som/biblioteca/*.mp3 (gerados na ElevenLabs, Sound Effects v2).
Trilha: caixinha de musica + pads sintetizados (sem direitos de terceiros), mudando de clima por trecho."""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
sys.path.insert(0, "/mnt/project-files/som")
import efeitos as fx

SR = 44100
BIB = Path("/mnt/project-files/som/biblioteca")
G_TRILHA, G_SFX = -5.0, 9.0
db = lambda g: 10 ** (g / 20)
rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12))
_cache = {}
# 30/12: som no quadro certo. Muitos arquivos demoram para "bater" (a gaveta bate 0,43 s depois do inicio do arquivo, a virada de pagina 0,28 s).
# ALINHA = True ("som_no_quadro: sim" no cabecalho): o segundo escrito no roteiro passa a ser o segundo da PANCADA, nao o do inicio do arquivo.
ALINHA = False
VOLUME = None    # "volume: -19" no cabecalho = volume final do video em LUFS (o Vitinho mede -19,5)
LEAD = {"gaveta_fecha": .30, "pagina": .14, "ov_sopro": .16, "whoosh": .16, "ov_corte": .06, "ov_corrida": .10, "relogio_tique": .02, "carimbo": .09, "saco_arrasta": .04, "vento": .03, "rio": .03, "festa_amb": .03, "escola_amb": .03,
        "choro_bebe": .03, "caminhao": .05, "coracao": .02, "cochicho": .03, "passaro_canto_triste": .03}
SOLTO = {"monitor", "chuveiro", "vassoura", "campainha", "brilho"}      # estes comecam no proprio inicio do arquivo
_atq = {}


def ataque(nome):
    """segundos do inicio do arquivo ate o som chegar na metade da forca."""
    if nome not in _atq:
        x = efeito(nome); e = np.sqrt(np.maximum(0, uniform_filter1d(x ** 2, int(.005 * SR)))); _atq[nome] = float(np.argmax(e > .5 * e.max()) / SR)
    return _atq[nome]


def carregar(arq):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).astype(np.float64)


def efeito(nome, dur=None, fade=0.05, corta=0.0):
    """Som gravado da biblioteca (normalizado pelo pico). dur: corta (com fade) ou repete ate a duracao."""
    if nome not in _cache:
        x = carregar(BIB / f"{nome}.mp3")
        nz = np.where(np.abs(x) > 0.01 * np.max(np.abs(x)))[0]          # tira silencio do inicio
        x = x[max(0, nz[0] - int(0.01 * SR)):] if len(nz) else x
        _cache[nome] = x / (np.max(np.abs(x)) + 1e-9)
    x = _cache[nome].copy()
    if corta > .004:                                                    # entra ja perto da pancada, com 12 ms de subida
        x = x[int(corta * SR):]; r = min(len(x), int(.012 * SR)); x[:r] *= np.linspace(0, 1, r); fade = min(fade, .03)
    if dur:
        n = int(dur * SR)
        if len(x) < n:                                                  # repete com crossfade
            cf = min(int(0.08 * SR), len(x) // 4)
            out = x.copy()
            while len(out) < n:
                r = np.linspace(0, 1, cf)
                out[-cf:] = out[-cf:] * (1 - r) + x[:cf] * r
                out = np.concatenate([out, x[cf:]])
            x = out
        x = x[:n]
        f = int(fade * SR)
        if f and len(x) > 2 * f:
            x[-f:] *= np.linspace(1, 0, f); x[:f] *= np.linspace(0, 1, f)
    return x


def celular(x):
    p = np.max(np.abs(x)) + 1e-9
    h = sosfilt(butter(2, [180, 3500], "bp", fs=SR, output="sos"), np.tanh(5 * x / p))
    return x + .9 * h * p


def _nota(f, d, tipo="caixa"):
    t = np.arange(int(d * SR)) / SR
    if tipo == "caixa":
        env = np.exp(-t * 2.6) * (1 - np.exp(-t * 180))
        return (np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5) + .1 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9)) * env
    if tipo == "piano":
        env = np.exp(-t * 1.6) * (1 - np.exp(-t * 300))
        return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3) + .2 * np.sin(6 * np.pi * f * t) * np.exp(-t * 6)) * env
    if tipo == "pluck":
        env = np.exp(-t * 6) * (1 - np.exp(-t * 400))
        return (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * env


m2f = lambda m: 440 * 2 ** ((m - 69) / 12)
CLIMAS = {
    # acordes (midi), bpm, timbre, padrao de arpejo
    "leve":   ([[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]], 92, "pluck", [0, 2, 1, 3, 2, 1, 3, 2]),
    "curioso": ([[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]], 76, "caixa", [0, 2, 1, 3, 2, 1, 3, 2]),
    "triste": ([[57, 60, 64], [53, 57, 60], [48, 52, 55], [52, 55, 59]], 60, "piano", [0, 1, 2, 1]),
    "quente": ([[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]], 66, "piano", [0, 1, 2, 3, 2, 1]),
}


def arpejo(clima, d):
    ac, bpm, tipo, pad = CLIMAS[clima]
    n = int((d + 3) * SR); y = np.zeros(n)
    passo = 60 / bpm / 2; k = 0; t = 0.0
    while t < d:
        a = ac[(k // len(pad)) % len(ac)]
        nota = _nota(m2f(a[pad[k % len(pad)] % len(a)] + 12), 2.4, tipo)
        i0 = int(t * SR); i1 = min(n, i0 + len(nota)); y[i0:i1] += nota[:i1 - i0] * (.9 if k % len(pad) == 0 else .6)
        if k % len(pad) == 0:
            b = _nota(m2f(a[0] - 12), passo * len(pad) * .95, "piano") * .55
            j1 = min(n, i0 + len(b)); y[i0:j1] += b[:j1 - i0]
        t += passo; k += 1
    y = y[:int(d * SR)]
    # eco leve e corte de agudo (como a trilha aprovada)
    eco = np.zeros_like(y); dl = int(.18 * SR); eco[dl:] = y[:-dl] * .25
    y = sosfilt(butter(2, 3800, "lp", fs=SR, output="sos"), y + eco)
    return y / (rms(y) + 1e-9)


class Mix:
    def __init__(self, pasta):
        self.pasta = Path(pasta)
        j = json.loads((self.pasta / "tempos.json").read_text())
        self.total = j["total"]; self.pal = j["palavras"]
        voz = carregar(self.pasta / "narracao.wav")
        voz = sosfilt(butter(4, 75, "hp", fs=SR, output="sos"), voz)
        self.N = int(math.ceil(self.total * SR)) + SR
        v = np.zeros(self.N); v[:min(self.N, len(voz))] = voz[:self.N]
        env = np.sqrt(np.maximum(0, uniform_filter1d(v ** 2, int(.05 * SR))))
        self.muda = float(np.abs(v).max()) < 1e-4                               # versao sem voz (rascunho): so trilha e efeitos
        self.falando = np.ones(self.N, bool) if self.muda else env > np.percentile(env, 90) * .08
        if not self.muda: v *= db(-20) / rms(v[self.falando])
        self.voz = v
        self.env = np.sqrt(np.maximum(0, uniform_filter1d(v ** 2, int(.05 * SR))))
        self.musica = np.zeros(self.N); self.sfx = np.zeros(self.N)

    def _por(self, pista, som, t, g):
        i = int(t * SR)
        if i < 0:
            som, i = som[-i:], 0
        som = som[:max(0, self.N - i)]
        pista[i:i + len(som)] += som

    def efeito(self, nome, t, g=-12, dur=None):
        """Efeito gravado no tempo t (s), nivel g dB (pico) relativo a fala."""
        corta = 0.0
        if ALINHA and nome not in SOLTO:
            a = ataque(nome); lead = min(a, LEAD.get(nome, .10)); corta = a - lead; t = t - lead + (.04 if nome in ("ov_sopro", "whoosh") else 0)
            if dur: dur = dur + lead
        s = celular(efeito(nome, dur, corta=corta)) * db(-20 + g + G_SFX) * 1.4
        self._por(self.sfx, s, t, g)

    def sint(self, som, t, g=-12, trilha=False):
        """Som sintetizado de som/efeitos.py."""
        s = celular(som) * db(-20 + g + (G_TRILHA if trilha else G_SFX))
        self._por(self.musica if trilha else self.sfx, s, t, g)

    def trilha(self, trechos, g=-23):
        """trechos = [(t0, t1, clima)] com clima em CLIMAS, 'tenso' (drone), 'silencio', ou 'pad_triste'/'pad_quente'."""
        for t0, t1, cl in trechos:
            d = t1 - t0
            if d <= 0.2 or cl == "silencio":
                continue
            if cl in CLIMAS:
                y = arpejo(cl, d + 1.2)
            elif cl == "tenso":
                y = fx.drone_tenso(d + 1.2); y = y / (rms(y) + 1e-9) * .8
            elif cl == "pad_triste":
                y = fx.pad(d + 1.2, [220.0, 261.6, 329.6, 110.0], ataque=1.0, soltar=1.2); y = y / (rms(y) + 1e-9) * .8
            elif cl == "pad_quente":
                y = fx.pad(d + 1.2, [261.6, 329.6, 392.0, 523.3, 130.8], ataque=1.2, soltar=1.2); y = y / (rms(y) + 1e-9) * .8
            else:
                continue
            n = len(y); fi = int(.6 * SR); fo = int(1.2 * SR)
            y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
            self._por(self.musica, celular(y) * db(-20 + g + G_TRILHA), t0, g)

    def ambiente(self, nome, t0, t1, g=-24):
        self.efeito(nome, t0, g, dur=t1 - t0)

    def quando(self, palavra, depois=0.0, fim=False):
        import re
        alvo = re.sub(r"[^\wÀ-ÿ]", "", palavra).lower()
        for w, a, b in self.pal:
            if a >= depois - 1e-6 and re.sub(r"[^\wÀ-ÿ]", "", w).lower() == alvo:
                return b if fim else a
        raise KeyError(palavra)

    def salvar(self, nome="audio_final.wav"):
        fala = maximum_filter1d((self.env > db(-42)).astype(float), int(.18 * SR))
        fala = uniform_filter1d(fala, int(.12 * SR))
        mus = self.musica * db(-4 * fala); sfx = self.sfx * db(-1 * fala)
        mix = self.voz + mus + sfx
        alvo = VOLUME if not self.muda else -25
        if VOLUME is not None:
            for _ in range(2):                                          # mede em LUFS, ajusta e segura o pico
                tmp = self.pasta / "_volume.wav"; sf.write(tmp, np.tanh(mix / .95) * .95, SR)
                r = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
                l = float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); mix = mix * db(alvo - l)
            tmp.unlink(); print("volume antes do ajuste:", round(l, 1), "LUFS; alvo:", alvo)
        mix = np.tanh(mix / .86) * .86 if VOLUME is not None else np.tanh(mix / .95) * .95
        mix = mix[:int(self.total * SR) + int(.3 * SR)]
        for n, x in [("trilha", mus), ("efeitos", sfx)]:
            self.muda or print(n, "dB rel. fala:", round(20 * np.log10(rms(x[self.falando]) / rms(self.voz[self.falando]) + 1e-9), 1))
        out = self.pasta / nome
        sf.write(out, mix, SR)
        return out
