"""VIVO (30/12/2026): camada de animacao de verdade. Basta por `pecas: vivo` no roteiro .ep (com energia: nao).
O que ela troca: o boneco (joelho, cotovelo, quadril, piscada, boca na voz: boneco_vivo.py) e tira o soquinho de zoom dos cortes.
O que ela oferece para as cenas:
  V(L, x, y, s, pose=..., ...)   ator que respira, troca o peso, olha em volta e pisca na hora dele; se x muda, ele ANDA sem escorregar
                                 (e anda DE COSTAS sozinho quando vai pro lado contrario do que olha)
  atua((t, POSE), (t, POSE)...)  trilha de poses: o corpo desliza de uma para a outra com antecipacao e passa um pouco do ponto
  acoes prontas: PARADO APONTA ACENA PEGA ENTREGA SUSTO RI CRUZA TAPA_BOCA COCA_CABECA DA_DE_OMBROS TROPECA CHORA CHAMA ...
  mundo: nuvens carro passante passaros pombo folhas borboleta gato_muro bola_quica cortina  (vida atras dos personagens)
Camera: sempre parada (regra do Gio). O movimento e do desenho, nunca da camera."""
import math, json, cairo
from pathlib import Path
import numpy as np
import bonecos_e as B, cena as C, base, kit
from cena import ator, cena
from bonecos_e import rrect, circ, ellipse, poly, linha, texto, hexc, ease, estrela, pop, esc, cla

exec(compile((Path(__file__).with_name("boneco_vivo.py")).read_text(), "boneco_vivo.py", "exec"), B.__dict__)
B.LW = 7.5; B.LINHA = hexc("#241E38"); B._TR[0] = (B.LINHA, 5.0)                    # traco grosso, azul-noite (preto puro deixa duro)
linha, fill_stroke = B.linha, B.fill_stroke
YR = 1720
sen = math.sin

# ============================================================ voz -> boca
_VZ = {}
_VOG = dict(a=(.95, .95), e=(.62, 1.05), i=(.40, 1.12), o=(.72, .42), u=(.45, .25))
_AC = str.maketrans("áàâãéêíóôõúü", "aaaaeeiooouu")


def _prepara_voz(pasta, total, palavras):
    """Fala como animador faz: uma abertura por silaba forte (no minimo 5 quadros entre elas), boca parada em cada forma,
    meia-boca entre as silabas e fechada nas pausas. Nada de tremer junto com o volume."""
    n = int(total * 30) + 40; ch = [(-1.0, 0.0, 1.0)]; fim = 0.0                      # chaves (segundo, abertura, largura)
    for w, a, b in palavras:
        ls = [c for c in w.lower().translate(_AC) if c.isalpha()]
        if not ls: continue
        if a - fim > .11: ch.append((fim + .02, 0.0, 1.0))
        q = (b - a) / len(ls); ult = None
        for k, c in enumerate(ls):
            if c not in _VOG or (k and ls[k - 1] in _VOG): continue
            t0 = a + q * k - .03; o, g = _VOG[c]
            if ult is not None and t0 - ult < .165 or (ch[-1][1] > .3 and t0 - ch[-1][0] < .10): continue
            if ch[-1][1] > .3 and t0 - ch[-1][0] > .15: ch.append((t0 - .075, .04 if k and ls[k - 1] in "mbp" else .30, (g + ch[-1][2]) / 2))
            ch.append((t0, o, g)); ult = t0
        fim = b
    ch.append((fim + .03, 0.0, 1.0)); ab, lg = np.zeros(n), np.ones(n); k = 0
    for i in range(n):
        t = i / 30
        while k + 1 < len(ch) and ch[k + 1][0] <= t + 1e-6: k += 1
        u = min(1, (t - ch[k][0]) / .066 + .34); a0, g0 = (ch[k - 1][1:] if k else (0, 1)); u = u * u * (3 - 2 * u)
        ab[i] = a0 + (ch[k][1] - a0) * u; lg[i] = g0 + (ch[k][2] - g0) * u
    _VZ.update(ab=ab, lg=lg, ch=ch)


def voz_em():
    i = int(round(B.K.get("tg", 0) * 30))
    return (float(_VZ["ab"][i]), float(_VZ["lg"][i])) if _VZ and i < len(_VZ["ab"]) else (abs(sen(i * .35)), 1.0)


B.VOZ_EM = voz_em


def _quadro(self, cr, tg):
    if not _VZ:
        _prepara_voz(self.pasta, self.total, self.palavras)
    B.K["tg"] = tg
    k = max(i for i in range(len(self.blocos)) if self.blocos[i][0] <= tg + 1e-6)
    ini, fim, fn, i = self.blocos[k]
    cr.save(); cr.set_source_rgb(0, 0, 0); cr.paint(); fn(cr, tg - ini, max(.3, fim - ini)); cr.restore()
    if self.extras_quadro: self.extras_quadro(cr, tg)


base.Video.quadro = _quadro


def _montagem(partes):
    def fn(cr, t, d):
        i = max((j for j in range(len(partes)) if partes[j][0] <= t / d + 1e-9), default=0)
        a = partes[i][0] * d; b = partes[i + 1][0] * d if i + 1 < len(partes) else d
        partes[i][1](cr, t - a, b - a)
    fn.partes = [p[0] for p in partes]
    return fn


kit.montagem = C.montagem = _montagem

# ============================================================ poses
BASE = dict(be=9, bd=9, ae=-10, ad=-10, curva=0.0, quadril=0.0, agacha=0.0, cab=0.0, alcance=1.0, inclina=0.0, pulo=0.0, amassa=0.0, peito=0.0, olhar=(0, 0))


def P(**k): return dict(BASE, **k)


PARADO = P()
APONTA = P(bd=92, ad=-2, dedo=(False, True), curva=4, be=30, ae=-95)
APONTA_CIMA = P(bd=150, ad=0, dedo=(False, True), curva=-3)
PREPARA = P(agacha=26, be=-8, bd=-8, ae=-40, ad=-40, curva=6)                      # antecipacao: encolhe antes de pular/assustar
SUSTO = P(be=128, bd=128, ae=28, ad=28, pulo=46, amassa=.10, expr="surpreso", cab=-4)
SUSTO2 = P(be=100, bd=100, ae=55, ad=55, agacha=8, expr="surpreso", curva=-5)
PEGA = P(bd=74, ad=6, be=62, ae=-40, curva=13, agacha=14, olhar=(.7, .3))
SEGURA = P(bd=48, ad=-108, be=48, ae=-108, frente=(True, True))
CRUZA = P(be=24, bd=18, ae=-112, ad=-118, frente=(True, True), alcance=1.2, peito=.3)
CINTURA = P(be=46, bd=46, ae=-112, ad=-112, peito=.4)
TAPA_BOCA = P(bd=34, ad=200, be=12, frente=(False, True), curva=3, alcance=1.3)
COCA = P(bd=112, ad=98, be=20, frente=(False, True), cab=9, curva=-3, alcance=1.25)
OMBROS = P(be=58, bd=58, ae=64, ad=64, agacha=-3, cab=9)
MAOS_ROSTO = P(be=104, bd=104, ae=-148, ad=-148, frente=(True, True))
TRISTE = P(be=3, bd=3, ae=2, ad=2, curva=5, agacha=6, cab=5, olhar=(0, .7))
BRACOS_CIMA = P(be=158, bd=158, ae=-14, ad=-14, peito=.5)
ABRACO = P(be=66, bd=76, ae=-62, ad=-84, frente=(True, True), curva=6)
SUSSURRA = P(bd=100, ad=-150, frente=(False, True), curva=9, cab=6)


_ATRASO = dict(ae=.055, ad=.055, cab=.045, pulo=0, olhar=-.04)      # sobreposicao: nada chega junto


def _volta(k):                      # chega, passa um pouco do ponto e assenta
    k = min(1.0, max(0.0, k)); c = 1.55; u = k - 1
    return 1 + (c + 1) * u ** 3 + c * u * u


def atua(*chaves, dur=0.24):
    """(t, pose[, duracao]) em segundos do plano. Entre as chaves o corpo desliza (nunca pula) de uma pose para a outra."""
    ks = [(c[0], dict(BASE, **c[1]), c[2] if len(c) > 2 else dur) for c in chaves]

    def em(t):
        atual = ks[0][1]
        for t0, p, du in ks[1:]:
            if t < t0: break
            novo = {}
            for n in set(atual) | set(p):
                k = _volta((t - t0 - _ATRASO.get(n, 0)) / du)
                a, b = atual.get(n), p.get(n)
                if isinstance(b, bool) or isinstance(a, bool) or isinstance(b, str) or isinstance(a, str): v = b if (t - t0) > du * .25 else a
                elif isinstance(b, tuple) and b and not isinstance(b[0], bool): v = tuple(q + (w - q) * k for q, w in zip(a or (0,) * len(b), b))
                elif isinstance(b, tuple) or isinstance(a, tuple): v = b if (t - t0) > du * .35 else a
                elif isinstance(b, (int, float)): v = (a or 0) + (b - (a or 0)) * k
                else: v = b
                if v is not None: novo[n] = v
            atual = novo
        return dict(atual)
    return em


def _ruido(t, s):                   # olhar que salta de um ponto a outro, como olho de verdade
    def h(i): return sen(i * 127.1 + s * 311.7) * 43758.5 % 1
    p = .9 + .5 * h(3); i = int(t / p); k = min(1, (t / p - i) * p / .09)
    a = ((h(i - 1) - .5), (h(i + 50) - .5) * .6); b = ((h(i) - .5), (h(i + 51) - .5) * .6)
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k


class V(ator):
    """Ator vivo. pose = dict ou atua(...). idle = quanto o corpo se mexe parado. anda=False desliga o passo automatico."""
    def __init__(self, L, x, y=YR, s=1.0, pose=None, idle=.55, anda=True, sem=None, fundo_z=False, cad=1.7, **k):
        self.pose, self.idle, self.auto, self.fz, self.cad = pose, idle, anda, fundo_z, cad
        super().__init__(L, x, y, s, **k)
        self.sem = sem if sem is not None else ((x if not callable(x) else x(0, 1)) * .0137 + L["camisa"][0] * 3 + L["cabelo"][0]) % 6

    def estado(self, t, d):
        p = self.pose(t) if callable(self.pose) else dict(self.pose or BASE)
        for k, v in self.kw.items():
            p[k] = v if k in ("mao_e", "mao_d") else (v(t, d) if callable(v) else v)
        return p

    def desenhar(self, cr, t, d):
        if t < self.ini or (self.fim is not None and t > self.fim): return
        x, y, _ = self.pos(t, d); s = self.s(t, d) if callable(self.s) else self.s
        p = dict(BASE); p.update(self.estado(t, d)); m, q = self.idle, self.sem
        if self.auto and "andar" not in p:
            h = 1 / 60; x1, y1, _ = self.pos(t + h, d); x0, y0, _ = self.pos(max(0, t - h), d); vx = (x1 - x0) / (h * 2)
            if self.fz:
                if abs(y1 - y0) / (h * 2) > 8: p["andar"] = t * self.cad + .01; p["fundo_z"] = True
            elif abs(vx) > 25:
                xi = self.pos(0, d)[0]; ps = (76 if self.L["adulto"] else 54) * (1 + .55 * p.get("corre", 0))
                p["andar"] = (x - xi) * p.get("vira", 1) / (4 * ps * s) + .01
        if "andar" not in p or not p["andar"]:
            w = sen(t * 2.3 + q)                                              # parado: troca o peso do corpo de uma perna para a outra
            p["quadril"] += 9 * m * w; p["curva"] += 1.6 * m * sen(t * 2.3 + q - .5); p["cab"] += 2.6 * m * sen(t * 2.3 + q - 1.1)
            p["be"] += 3.5 * m * sen(t * 2.3 + q - .9); p["bd"] += 3.5 * m * sen(t * 2.3 + q + .7)
            p["agacha"] += 3 * m * (1 + sen(t * 4.6 + 2 * q)) / 2
        else:
            p["cab"] += 2.5 * sen(p["andar"] * 6.283 - .8)
        if p.get("fala"):                                                     # quem fala acompanha a voz com a cabeca
            p["cab"] += 3.2 * sen(t * 2.6) * p["fala"]; p["curva"] += 1.8 * sen(t * 2.1 + .6)
        p["peito"] = p.get("peito", 0) + .22 * m * (1 + sen(t * 2.0 + q)) / 2
        if "giro" not in p and not p.get("costas"):                           # quem anda de lado vira de lado; quem olha pro lado vira a cabeca junto
            if p.get("andar") and not p.get("fundo_z"): p["giro"] = .92
            else: gx = p["olhar"][0]; p["giro"] = (1 if gx > 0 else -1) * min(.62, max(0.0, (abs(gx) - .22) * 1.35)); p["giro_c"] = 0.0
        ox, oy = _ruido(t, q); p["olhar"] = (p["olhar"][0] + .38 * ox * m, p["olhar"][1] + .3 * oy * m)
        p.setdefault("semente", q)
        B.boneco(cr, x, y, s, t, self.L, **p)


# ============================================================ andar
def vai(x0, x1, dur, ini=0.0, suave=False):
    """posicao x(t): anda de x0 a x1. use em V(L, vai(...))."""
    def f(t, d):
        k = min(1, max(0, (t - ini) / dur)); return x0 + (x1 - x0) * (ease(k) if suave else k)
    return f


def queda(t, t0, alt=0, dur=.32):
    """altura (px) de um pulinho que comeca em t0."""
    u = (t - t0) / dur; return alt * 4 * u * (1 - u) if 0 < u < 1 else 0


# ============================================================ vida no fundo
def nuvens(y=230, n=3, vel=26, s=.9):
    def f(cr, t, d):
        T = B.K.get("tg", t)
        for i in range(n):
            x = (i * 520 + T * vel * (1 + .3 * (i % 2)) * 1.6) % 1560 - 240
            e = s * (.75 + .25 * (i % 2)); yy = y + 120 * (i % 2)
            for c, r0 in ((B.LINHA, 3.5), ((1, 1, .96), 0)):
                for dx, dy, r in ((-62, 10, 40), (-14, -14, 58), (48, 2, 46), (92, 16, 30)): circ(cr, x + dx * e, yy + dy * e, r * e + r0, c, stroke=False)
                rrect(cr, x - 100 * e - r0, yy + 14 * e - r0, 222 * e + 2 * r0, 36 * e + 2 * r0, 18 * e, c, stroke=False)
    return f


def passaros(y=420, n=3, vel=230, ini=0.0, s=1.0, dir=1):
    def f(cr, t, d):
        for i in range(n):
            x = -120 - i * 95 + (t - ini) * vel; x = x if dir > 0 else 1080 - x
            if not -150 < x < 1230: continue
            yy = y + 34 * (i % 2) + 14 * sen(t * 3 + i); a = sen(t * 17 + i * 1.7) * 26
            cr.save(); cr.translate(x, yy); cr.scale(s * dir, s)
            poly(cr, [(-34, 0), (-58, -9), (-52, 9)], hexc("#3E7FD8"), lw=3.5)
            ellipse(cr, 0, 0, 34, 19, hexc("#4FA3E3"), lw=4); circ(cr, 30, -12, 15, hexc("#4FA3E3"), lw=4); poly(cr, [(43, -15), (62, -9), (43, -4)], hexc("#F7C948"), lw=3)
            circ(cr, 34, -15, 3.5, B.LINHA, stroke=False); poly(cr, [(-14, -4), (16, -4), (-8, -4 - a * 1.7)], hexc("#2F6FC0"), lw=4)
            cr.restore()
    return f


def pombo(x, y, s=1.0, foge=None, sem=0.0):
    """pomba ciscando; foge = segundo em que ela voa embora."""
    def f(cr, t, d):
        u = t + sem; voa = foge is not None and t > foge; k = (t - foge) if voa else 0
        X, Y = x + (k * 620 if voa else 22 * sen(u * .9)), y - (k * 760 if voa else 0)
        bica = 0 if voa else max(0, sen(u * 6.5)) * (1 if sen(u * 1.3) > -.2 else 0)
        cr.save(); cr.translate(X, Y); cr.scale(s, s)
        if not voa:
            for q in (-8, 10): linha(cr, [(q, -22), (q + 6 * sen(u * 7 + q), 0)], hexc("#D9705A"), 6)
        cr.save(); cr.translate(0, -44); cr.rotate(.5 * bica)
        poly(cr, [(-36, -4), (-78, 2), (-40, 16)], hexc("#7C879B"), lw=4); ellipse(cr, 0, 0, 44, 27, hexc("#A3AEC2"), lw=4)
        circ(cr, 40, -30, 18, hexc("#8C98AE"), lw=4); poly(cr, [(56, -34), (76, -27), (56, -23)], hexc("#F0A640"), lw=3); circ(cr, 45, -34, 4, B.LINHA, stroke=False)
        a = -60 * sen(k * 40) if voa else 0
        poly(cr, [(-22, -6), (20, -6), (-14, 16 + a)], hexc("#7C879B"), lw=4); cr.restore(); cr.restore()
    return f


def folhas(n=6, x0=0, x1=1080, y0=500, y1=1650, cores=("#7DB957", "#F2A03D", "#E2653F")):
    def f(cr, t, d):
        T = B.K.get("tg", t)
        for i in range(n):
            k = (T * (.16 + .03 * (i % 3)) + i * .377) % 1; x = x0 + ((i * 263) % (x1 - x0)) + 70 * sen(T * 1.8 + i * 2) + 150 * k; y = y0 + (y1 - y0) * k
            cr.save(); cr.translate(x, y); cr.rotate(sen(T * 2.6 + i) * 1.1 + i); cr.new_path(); cr.move_to(-20, 0); cr.curve_to(-8, -15, 10, -13, 22, 0); cr.curve_to(10, 13, -8, 15, -20, 0)
            B.fill_stroke(cr, hexc(cores[i % len(cores)]), lw=3); linha(cr, [(-16, 0), (14, 0)], lw=2); cr.restore()
    f.atras = 1; return f


def borboleta(x, y, cor="#F2879B", s=1.0, sem=0.0):
    def f(cr, t, d):
        T = B.K.get("tg", t) + sem; X = x + 150 * sen(T * .9) + 30 * sen(T * 4); Y = y + 60 * sen(T * 1.7) + 18 * sen(T * 7); a = abs(sen(T * 13)) * .85 + .15
        cr.save(); cr.translate(X, Y); cr.rotate(.3 * sen(T * 2)); cr.scale(s, s)
        for l in (-1, 1):
            ellipse(cr, l * 17 * a, -8, 18 * a, 17, hexc(cor), lw=3); ellipse(cr, l * 13 * a, 13, 13 * a, 12, cla(hexc(cor), .35), lw=3)
        rrect(cr, -4, -16, 8, 36, 4, B.LINHA, stroke=False); cr.restore()
    return f


def desenha_carro(cr, t, cor="#E2553F", mot=None, giro=0.0, passo=0.0, rodas=True):
    c = hexc(cor); q = 3.5 * sen(t * 15)
    cr.save(); cr.translate(0, q)
    if passo:
        for i in range(4):
            k = (t * 2.2 + i / 4) % 1; circ(cr, -250 - k * 110, -40 - k * 46, 10 + 22 * k, (.93, .93, .95), stroke=False, alfa=.75 * (1 - k))
    cr.new_path(); cr.move_to(-128, -138); cr.curve_to(-95, -245, 85, -250, 118, -138); cr.close_path(); B.fill_stroke(cr, c, lw=7)
    cr.new_path(); cr.move_to(-100, -142); cr.curve_to(-76, -222, 66, -226, 92, -142); cr.close_path(); B.fill_stroke(cr, hexc("#CDEBF7"), lw=5)
    if mot:
        cr.save(); cr.new_path(); cr.move_to(-100, -142); cr.curve_to(-76, -222, 66, -226, 92, -142); cr.close_path(); cr.clip()
        alt = B.altura_cabeca(mot, .5); B._boneco(cr, 30, -165 + alt, .5, t, mot, so_busto=True, olhar=(.8, 0), expr="feliz", bd=60, ad=-20, cab=5 * sen(t * 5), semente=2.0); cr.restore()
    linha(cr, [(-6, -218), (-6, -140)], lw=6)
    cr.new_path(); cr.move_to(-226, -36); cr.curve_to(-236, -124, -190, -142, -128, -142); cr.line_to(118, -142); cr.curve_to(190, -140, 236, -112, 226, -36); cr.close_path(); B.fill_stroke(cr, c, lw=7)
    linha(cr, [(-6, -138), (-6, -48)], lw=5); linha(cr, [(18, -108), (46, -108)], lw=7); circ(cr, 200, -96, 18, hexc("#FFF3C9"), lw=5); rrect(cr, -226, -108, 20, 26, 6, hexc("#C9302C"), lw=4)
    cr.restore()
    for x in (-136, 136) if rodas else ():
        circ(cr, x, -28, 44, hexc("#2B2B38"), lw=6); circ(cr, x, -28, 22, hexc("#E9ECF2"), lw=4)
        for i in range(4):
            a = giro + i * math.pi / 2; linha(cr, [(x, -28), (x + 19 * math.cos(a), -28 + 19 * sen(a))], hexc("#8A90A0"), 4)


def desenha_fusca(cr, t, cor="#4FA3E3", mot=None, giro=0.0, passo=0.0, rodas=True):
    """fusca de verdade, virado para a direita, mesma caixa do desenha_carro (x -240..240, y -255..16): teto redondo, para-lamas gordos, farol redondo, estribo, para-choque cromado."""
    c = hexc(cor); cl, es, cromo, vid = cla(c, .28), esc(c, .14), hexc("#E6EBF2"), hexc("#CDEBF7"); q = 2.5 * sen(t * 15)
    if passo:
        for i in range(4): k = (t * 2.2 + i / 4) % 1; circ(cr, -262 - k * 110, -34 - k * 46, 10 + 22 * k, (.93, .93, .95), stroke=False, alfa=.75 * (1 - k))
    cr.save(); cr.translate(0, q)
    def corpo(): cr.new_path(); cr.move_to(-212, -44); cr.curve_to(-214, -104, -186, -168, -138, -206); cr.curve_to(-94, -240, -44, -256, 6, -254); cr.curve_to(50, -252, 78, -236, 96, -206); cr.line_to(122, -154); cr.curve_to(172, -158, 212, -132, 218, -84); cr.line_to(214, -44); cr.close_path()
    for x0, w in ((206, 34), (-244, 36)): rrect(cr, x0, -62, w, 20, 9, cromo, lw=5)
    corpo(); B.fill_stroke(cr, c, lw=7.5); cr.save(); corpo(); cr.clip()
    cr.new_path(); cr.move_to(-240, -150); cr.curve_to(-120, -136, 120, -136, 240, -150); cr.line_to(240, -20); cr.line_to(-240, -20); cr.close_path(); cr.set_source_rgb(*es); cr.fill()                                     # sombra da cintura pra baixo
    cr.new_path(); cr.move_to(-190, -168); cr.curve_to(-150, -228, -70, -248, 0, -246); cr.set_source_rgba(1, 1, 1, .55); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()                      # brilho do teto
    linha(cr, [(-200, -146), (212, -146)], cl, 6); cr.restore()
    def vidros():
        cr.new_path(); cr.move_to(-46, -156); cr.line_to(-120, -156); cr.curve_to(-118, -192, -84, -220, -46, -226); cr.close_path()
        cr.new_sub_path(); cr.move_to(-28, -156); cr.line_to(-28, -230); cr.curve_to(20, -236, 58, -230, 74, -202); cr.line_to(96, -156); cr.close_path()
    vidros(); cr.set_source_rgb(*vid); cr.fill()
    if mot:
        cr.save(); vidros(); cr.clip(); alt = B.altura_cabeca(mot, .34); B._boneco(cr, 26, -182 + alt, .34, t, mot, so_busto=True, olhar=(.8, 0), expr="feliz", bd=60, ad=-20, cab=5 * sen(t * 5), semente=2.0); cr.restore()
    cr.save(); vidros(); cr.clip(); poly(cr, [(4, -150), (34, -150), (62, -240), (32, -240)], (1, 1, 1), stroke=False, alfa=.40); cr.restore()
    vidros(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(13); cr.stroke(); vidros(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.move_to(-37, -150); cr.line_to(-37, -58); cr.move_to(104, -150); cr.curve_to(100, -120, 84, -96, 74, -58); cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke(); linha(cr, [(-22, -124), (6, -124)], B.LINHA, 11); linha(cr, [(-22, -124), (6, -124)], cromo, 5)
    for i in range(4): linha(cr, [(-178 + i * 13, -158 - i * 13), (-160 + i * 13, -150 - i * 13)], B.LINHA, 5)                                                                                                              # grade do motor, atras
    rrect(cr, -66, -46, 134, 18, 7, hexc("#3A3648"), lw=5)
    for x, a, b in ((-136, 88, 84), (138, 88, 92)):                                                                                                                                                                         # para-lamas
        cr.new_path(); cr.move_to(x - a, -30); cr.curve_to(x - a - 2, -96, x - 52, -134, x + 2, -134); cr.curve_to(x + 58, -134, x + b, -92, x + b, -30); cr.close_path(); B.fill_stroke(cr, c, lw=7.5)
        cr.new_path(); cr.move_to(x - 56, -86); cr.curve_to(x - 42, -110, x - 20, -119, x + 2, -119); cr.set_source_rgba(1, 1, 1, .5); cr.set_line_width(8); cr.stroke()
        circ(cr, x, -28, 55, hexc("#2B2338"), stroke=False)
    circ(cr, 196, -112, 27, cromo, lw=6); circ(cr, 197, -112, 18, hexc("#FFF3B8"), lw=4); circ(cr, 191, -118, 6, (1, 1, 1), stroke=False); ellipse(cr, -208, -96, 13, 19, hexc("#D93A33"), lw=5)
    cr.restore()
    for x in (-136, 138) if rodas else ():
        circ(cr, x, -28, 45, hexc("#2B2B38"), lw=6); circ(cr, x, -28, 31, (1, 1, 1), stroke=False); circ(cr, x, -28, 24, cromo, lw=5); circ(cr, x, -28, 9, hexc("#AEB6C6"), lw=4)
        a = giro; cr.new_path(); cr.arc(x, -28, 17, a, a + 1.2); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()


def carro(y=1500, vel=520, ini=0.0, dir=1, cor="#E2553F", s=.75, mot=None):
    def f(cr, t, d):
        x = -330 + (t - ini) * vel
        if t < ini or x > 1450: return
        cr.save(); cr.translate(x if dir > 0 else 1080 - x, y); cr.scale(s * dir, s)
        cr.save(); cr.set_source_rgba(.1, .06, .2, .2); cr.scale(240, 18); cr.arc(0, .6, 1, 0, 6.3); cr.fill(); cr.restore()
        desenha_carro(cr, t, cor, mot, x / 44 / s, 1); cr.restore()
    return f


def passante(L, y=1440, vel=150, ini=0.0, dir=1, s=.62, x0=None, **k):
    """gente que atravessa o fundo andando."""
    xi = (x0 if x0 is not None else (-160 if dir > 0 else 1240))
    a = V(L, lambda t, d: xi + dir * vel * (t - ini), y, s, vira=dir, **k)
    return lambda cr, t, d: a.desenhar(cr, t, d) if -200 < a.x(t, d) < 1280 else None


def bola_quica(x, y, alt=260, per=.62, r=44, ini=0.0, vx=0):
    def f(cr, t, d):
        u = (t + ini) / per; k = u % 1; h = alt * 4 * k * (1 - k); am = max(0, 1 - min(k, 1 - k) * 14) * .25; X = x + vx * t
        cr.save(); cr.set_source_rgba(.1, .06, .2, .22 * (1 - h / alt * .6)); cr.translate(X, y); cr.scale(r * 1.1, 9); cr.arc(0, 0, 1, 0, 6.3); cr.fill(); cr.restore()
        cr.save(); cr.translate(X, y - h - r * (1 - am)); cr.scale(1 + am, 1 - am); cr.rotate(t * 5)
        circ(cr, 0, 0, r, hexc("#F7C948"), lw=5); cr.new_path(); cr.arc(0, 0, r * .98, -.5, .5); cr.line_to(0, 0); cr.close_path(); B.fill_stroke(cr, hexc("#E2553F"), lw=4)
        cr.new_path(); cr.arc(0, 0, r * .98, 2.6, 3.6); cr.line_to(0, 0); cr.close_path(); B.fill_stroke(cr, hexc("#4FA3E3"), lw=4); cr.restore()
    return f


def gato_muro(y, vel=70, x0=-100, dir=1, s=.8, cor="#F2A03D"):
    def f(cr, t, d):
        T = B.K.get("tg", t); x = x0 + dir * vel * t; c = hexc(cor)
        cr.save(); cr.translate(x, y); cr.scale(s * dir, s)
        cr.new_path(); cr.move_to(-66, -58); cr.curve_to(-120, -70, -104 + 18 * sen(T * 4), -140, -84 + 34 * sen(T * 4), -152); cr.set_line_width(21); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(13); cr.set_source_rgb(*c); cr.stroke()
        for i, q in enumerate((-50, -30, 34, 54)):
            a = sen(T * 7 + (i % 2) * math.pi + i * .4) * .45; B._tubo(cr, [(q, -44), (q + sen(a) * 40, -44 + math.cos(a) * 40)], 17, c)
        rrect(cr, -72, -84, 146, 52, 26, c, lw=5)
        for q in (-30, 0, 28): linha(cr, [(q, -82), (q + 4, -62)], esc(c, .35), 6)
        cr.save(); cr.translate(80, -100 + 3 * sen(T * 7)); poly(cr, [(-26, -20), (-22, -54), (0, -30)], c, lw=5); poly(cr, [(26, -20), (22, -54), (0, -30)], c, lw=5); ellipse(cr, 0, 0, 35, 30, c, lw=5)
        for q in (-12, 14):
            if (T + .7) % 2.6 < .12: linha(cr, [(q - 6, -4), (q + 6, -4)], lw=4)
            else: circ(cr, q, -4, 5.5, B.LINHA, stroke=False)
        poly(cr, [(-3, 7), (5, 7), (1, 12)], hexc("#E58C7A"), lw=2); cr.restore(); cr.restore()
    return f


def estrelas_tonto(xy, ini=0.0, fim=9, r=110, n=4):
    """estrelinhas girando em volta da cabeca. xy = f(t, d) -> (x, y)"""
    def f(cr, t, d):
        if not ini <= t <= fim: return
        x, y = xy(t, d)
        for i in range(n):
            a = t * 5.5 + i * 6.283 / n; estrela(cr, x + r * math.cos(a), y + r * .32 * sen(a), 25 + 6 * sen(a), hexc("#F7C948"), stroke=True, rot=t * 200)
    return f


def poeira_pe(x, y, ini=0.0, n=6, s=1.0):
    """nuvenzinha no chao (freada, queda, passo forte)."""
    def f(cr, t, d):
        u = (t - ini) / .5
        if not 0 <= u < 1: return
        for i in range(n):
            l = -1 if i % 2 else 1; k = 1 - (1 - u) ** 2
            circ(cr, x + l * (30 + (60 + 34 * i) * k) * s, y - (14 + 13 * (i % 3)) * k * s, (24 - 2 * (i % 3)) * (1 - u) * s + 2, hexc("#F3E7D2"), stroke=False, alfa=.9 * (1 - u))
    return f


def riscos(x, y, ini=0.0, dur=.30, n=10, r0=150, r1=300, cor=(1, 1, 1), lw=14):
    """raio de impacto: riscos finos em cunha que saem do ponto (sem contorno, como no Vitinho)."""
    def f(cr, t, d):
        u = (t - ini) / dur
        if not 0 <= u < 1: return
        k = 1 - (1 - u) ** 3; cs = (cor, (1, .93, .62), (1, 1, 1))
        for i in range(n):
            a = i * 6.283 / n + .3 + .12 * sen(i * 5.1); e = .72 + .28 * abs(sen(i * 2.7)); a0 = r0 + (r1 - r0) * k * .78 * e; a1 = r0 + (r1 - r0) * min(1, k + .30) * e; w = lw * .5 * (1 - u * .7); c, s_ = math.cos(a), sen(a)
            cr.new_path(); cr.move_to(x + a0 * c - w * s_, y + a0 * s_ + w * c); cr.line_to(x + a1 * c, y + a1 * s_); cr.line_to(x + a0 * c + w * s_, y + a0 * s_ - w * c); cr.close_path(); cr.set_source_rgba(*cs[i % 3], 1 - u * u); cr.fill()
    return f


def _grad(cr, x0, y0, r0, r1, cor, a0, a1):
    g = __import__("cairo").RadialGradient(x0, y0, r0, x0, y0, r1); g.add_color_stop_rgba(0, *cor, a0); g.add_color_stop_rgba(1, *cor, a1); cr.set_source(g); cr.paint()


def cinza(cr, a):
    """tira a cor do que ja foi desenhado (0..1)."""
    import cairo
    cr.save(); cr.identity_matrix(); cr.set_operator(cairo.OPERATOR_HSL_SATURATION); cr.set_source_rgba(.5, .5, .5, a); cr.paint(); cr.restore()


def ar(clima):
    """logo depois do fundo: acalma o cenario para o personagem saltar."""
    def f(cr, t, d):
        cr.set_source_rgba(*{"dia": (1, .97, .88, .20), "poente": (1, .74, .50, .30), "frio": (.72, .78, .92, .26), "sepia": (.96, .86, .68, .22), "dentro": (1, .95, .86, .16), "noite": (.72, .78, .92, .10)}[clima]); cr.paint()
        g = __import__("cairo").LinearGradient(0, 1250, 0, 1920); g.add_color_stop_rgba(0, .2, .08, .25, 0); g.add_color_stop_rgba(1, .2, .08, .25, .22); cr.set_source(g); cr.paint()
    return f


def luz(clima):
    """por cima de tudo, na tela: claridade de um lado e borda escura."""
    def f(cr, t, d):
        if clima == "noite": _grad(cr, 540, 900, 560, 1240, (.03, .03, .12), 0, .55); return          # noite sem desbotar: so a borda escura (para luz que brilha)
        if clima == "frio": cinza(cr, .26); cr.set_source_rgba(.22, .32, .66, .12); cr.paint()
        if clima == "sepia": cinza(cr, .16); cr.set_source_rgba(.90, .56, .20, .13); cr.paint()
        if clima == "poente": cr.set_source_rgba(1, .42, .18, .08); cr.paint(); _grad(cr, 900, 330, 40, 1000, (1, .86, .45), .30, 0)
        elif clima != "frio": _grad(cr, 180, 200, 50, 1300, (1, .96, .74), .26, 0)
        _grad(cr, 540, 900, 620, 1260, (.13, .05, .22), 0, .42 if clima in ("frio", "sepia") else .30)
    return f


def plano(fundo, coisas, cam=(540, 1180, 1.1), tela=(), noite=0.0, tinta=None, clima="dia"):
    """cena com camera parada. coisas = lista em ordem de profundidade (V(...) ou f(cr, t, d))."""
    coisas = sorted(coisas, key=lambda c: 0 if getattr(c, "atras", 0) else 1); a = ar(clima)
    def des(cr, t, d):
        a(cr, t, d)
        for c in coisas: (c.desenhar if hasattr(c, "desenhar") else c)(cr, t, d)
    return cena(fundo, [], antes=[des], cam=cam if callable(cam) else (lambda t, d: cam), fx=[C.tela(luz(clima))] + [C.tela(f) for f in tela], noite=noite, tinta=tinta)
