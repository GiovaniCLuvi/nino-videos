"""N70V: 'Quem deve anda de costas' refeito com animacao de verdade (vivo.py). PLANOS = (inicio absoluto, nome, sons).
Tempos de pose sao escritos no relogio do VIDEO (absoluto) e viram tempo do plano com T(). Gera o .ep: python3 vivo70.py"""
import sys
from vivo import *
import encena2 as E2
from encena2 import diz, bal, JORGE_, LEO_, VALD_, CIDA_, PIJ_, pers, VERM, BRANCO, OURO
from motor_ref import peca
J, N, LEO, VD, CD, MAE, VO, PR = JORGE_, kit.NINO, LEO_, VALD_, CIDA_, kit.MAE, kit.VO, pers("PROFESSORA")
LARA, PRI, RAFA, ZE = kit.LARA, kit.PRIMO, pers("RAFA"), pers("ZE")
_br = lambda L, c: dict(L, cilios=True, brinco=hexc(c))                              # mulher e menina: cilios e brinco, para nunca parecer menino
MAE, CD, VO, PR, LARA = _br(MAE, "#F2C230"), _br(CD, "#FFFFFF"), _br(VO, "#FFFFFF"), _br(PR, "#F2C230"), dict(LARA, cilios=True)
PLANOS = []
_I = [0.0]


def pl(ini, *sons):
    """sons: 'nome:ganho@tempo_absoluto~dur'"""
    def dec(f):
        def g():
            _I[0] = ini; _N[0] = f.__name__; c = f()
            def h(cr, t, d): _I[0] = ini; c(cr, t, d)
            return h
        g.raw = f; g.__name__ = f.__name__; PLANOS.append((ini, f.__name__, sons)); return g
    return dec


def T(a): return a - _I[0]
# cortes secos dentro da cena (camera parada em cada um): nome -> [(segundo do video, camera ou None = volta pra aberta)]
CORTES = {"v00": [(1.2, (620, 1200, 1.75))], "v02": [(4.6, (600, 1190, 1.8))], "v04": [(7.5, (640, 1230, 1.75))], "v05": [(9.6, (420, 820, 1.9))], "v06": [(10.72, (540, 1230, 1.8))],
          "v07": [(12.15, (790, 1180, 2.1))], "v09": [(15.35, (510, 1330, 1.8))], "v10": [(16.9, (690, 1420, 1.9))], "v11": [(17.95, (540, 1130, 2.0))], "v12": [(19.7, (540, 1250, 2.3))],
          "v15": [(25.0, (660, 1330, 1.8))], "v18": [(29.4, (240, 1330, 2.25)), (30.1, (700, 1350, 1.8))], "v20": [(33.1, (430, 1380, 1.9))], "v21": [(34.75, (540, 1230, 2.3))],
          "v24": [(38.5, (350, 1300, 2.0)), (39.2, None)], "v25": [(41.62, (370, 1620, 2.0)), (41.95, None), (42.75, (585, 1330, 1.6))], "v26": [(44.15, (430, 1230, 1.9)), (44.5, None)], "v27": [(0, (540, 1200, 1.3)), (46.1, None)],
          "v30": [(50.1, (280, 1330, 1.95)), (50.8, (800, 1330, 1.95))], "v32": [(53.2, (540, 1130, 1.9))], "v33": [(55.3, (620, 1250, 1.75))], "v34": [(58.3, (650, 1330, 1.8))], "v36": [(62.05, (540, 1270, 2.5))],
          "v37": [(63.5, (545, 1290, 2.2)), (64.1, None)], "v38": [(66.0, (540, 1200, 1.7))], "v39": [(67.2, (540, 1150, 2.2))], "v40": [(69.15, (540, 1250, 1.9))]}
_N = [""]


def plano(fundo, coisas, cam=(540, 1180, 1.1), **k):
    cs, i0 = CORTES.get(_N[0], []), _I[0]
    def c(t, d):
        r = cam
        for a, q in cs:
            if t + i0 >= a - 1e-3: r = q or cam
        return r
    return sys.modules["vivo"].plano(fundo, coisas, cam=c, **k)


def at(*ks, dur=.24): return atua(*[(T(k[0]) if i else 0, *k[1:]) for i, k in enumerate(ks)], dur=dur)
def ate(x0, x1, a, b, suave=False): return vai(x0, x1, b - a, T(a), suave)
def topo(a, dy=0): return lambda t, d: (a.cabeca(t, d)[0], a.cabeca(t, d)[1] - 95 * (a.s(t, d) if callable(a.s) else a.s) + dy)


def ceu(): return [nuvens(230, 3), passaros(430, 3, 210, ini=-1.2)]


def sombra(cr, x, y, w):
    cr.save(); cr.set_source_rgba(.1, .06, .2, .2); cr.translate(x, y); cr.scale(w, 13); cr.arc(0, 0, 1, 0, 6.3); cr.fill(); cr.restore()


def fala_em(a, cam, txt, ini, tam=78):
    i = T(ini); return lambda cr, t, d: diz(a, (*cam, cam[2]), txt, tam=tam, ini=i)(cr, t, d) if t >= i else None


def costas_lado(L, x0, x1, a, b, y=YR, s=1.0, dir=1, **k):
    """anda pra um lado olhando pro outro: isso e andar de costas, com a cara aparecendo."""
    k.setdefault("olhar", (.8, .1)); k.setdefault("inclina", -6)
    return V(L, ate(x0, x1, a, b), y, s, vira=-dir, **k)


# ---------------------------------------------------------------- 0: a regra
@pl(0.0, "passos:-30@0.1", "pombo:-30@0.9~0.8")
def v00():
    a = costas_lado(J, 150, 800, 0, 2.6, 1690, 1.0, expr="feliz", pose=at((0, P(bd=20)), (1.0, P(bd=120, ad=40)), (1.35, P(bd=120, ad=5)), (1.6, P(bd=120, ad=45)), (1.85, P(bd=20)), dur=.18))
    m = V(MAE, 250, 1480, .74, at((0, P(expr="feliz")), (.35, PREPARA, .1), (.45, SUSTO, .14), (.75, SUSTO2), (1.5, P(bd=100, ad=20, dedo=(False, True), expr="surpreso", curva=6))), vira=1, olhar=(.8, .1))
    l = V(LEO, 860, 1500, .8, at((0, P(expr="feliz")), (.9, PREPARA, .1), (1.0, SUSTO, .14), (1.3, P(expr="riso", be=70, ae=70, bd=70, ad=70)), (1.8, APONTA)), vira=-1, olhar=(.7, .1))
    return plano("duas_casas", ceu() + [carro(1420, 620, -.2, 1, "#E2553F", .55, ZE), m, l, pombo(560, 1770, 1.1, foge=.75), a], cam=(540, 1130, 1.12))


@pl(2.60, "passos:-28@2.65")
def v01():                                                                     # so os pes, indo pra tras
    a = costas_lado(J, 380, 700, 2.45, 3.95, 1700, 1.15)
    q = [poeira_pe(330 + 175 * i, 1705, .12 + .36 * i) for i in range(4)]
    return plano("duas_casas", [carro(1440, 700, -.5, -1, "#4FA3E3", .6), a] + q + [bola_quica(160, 1790, 210, .55, 40, vx=70)], cam=(540, 1545, 2.35))


@pl(3.84, "latido:-34@4.2")
def v02():                                                                     # atravessa a rua dando oi
    a = costas_lado(J, 140, 760, 3.84, 5.6, 1700, 1.05, expr="riso", pose=at((3.84, P()), (4.3, P(be=150, ae=-20)), (4.55, P(be=150, ae=25)), (4.8, P(be=150, ae=-20)), (5.05, P(be=150, ae=25)), dur=.16))
    cao = ator(None, ate(-60, 520, 3.84, 5.6), 1790, .62, cao=True)
    return plano("duas_casas", ceu() + [passante(LARA, 1440, 190, -.6, -1, .66, corre=1.0, expr="riso"), carro(1430, 560, .1, 1, "#F7C948", .55, VO), a,
                                       lambda cr, t, d: cao_corre(cr, ate(-120, 560, 3.84, 5.6)(t, d), 1800, .72, t)], cam=(540, 1150, 1.15))


def cao_corre(cr, x, y, s, t, cor="#C98B4B"):
    c = hexc(cor); q = sen(t * 15)
    sombra(cr, x, y + 4, 110 * s); cr.save(); cr.translate(x, y - 10 * abs(q) * s); cr.scale(s, s); cr.rotate(.05 * q)
    cr.new_path(); cr.move_to(-84, -112); cr.curve_to(-120, -130, -128, -160 + 26 * sen(t * 26), -112, -176 + 30 * sen(t * 26)); cr.set_line_width(24); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(15); cr.set_source_rgb(*c); cr.stroke()
    for i, px in enumerate((-66, -48, 56, 74)):
        a = q * (.75 if i % 2 else -.75) * (1 if i < 2 else -1); B._tubo(cr, [(px, -72), (px + 22 * sen(a), -42), (px + 58 * sen(a), -72 + 72 * math.cos(a))], 26, c)
    rrect(cr, -98, -134, 196, 82, 40, c, lw=5); ellipse(cr, -30, -112, 34, 20, esc(c, .22), stroke=False)
    cr.translate(112, -158 + 5 * q); ellipse(cr, 0, 0, 56, 50, c, lw=5); ellipse(cr, 40, 14, 34, 24, cla(c, .45), lw=5); circ(cr, 66, 4, 11, B.LINHA, stroke=False)
    circ(cr, 10, -12, 9, B.LINHA, stroke=False); circ(cr, 13, -15, 3, (1, 1, 1), stroke=False)
    rrect(cr, 30, 26, 18, 30 + 6 * q, 9, hexc("#F2647A"), lw=4); cr.save(); cr.translate(-26, -36); cr.rotate(.35 + .5 * q); rrect(cr, -17, 0, 34, 66, 17, esc(c, .28), lw=5); cr.restore(); cr.restore()


@pl(5.34, "pagina:-30@5.4", "pagina:-32@5.8", "pagina:-32@6.1")
def v03():                                                                     # 40 anos: folhinha voando
    a = V(J, 330, 1700, 1.05, vira=-1, expr="serio", andar=lambda t, d: -t * 1.7 - .01, olhar=(.7, 0), inclina=-5)
    def cal(cr, t, d):
        x, y, w = 760, 1010, 340
        n = int(t * 16); ano = min(2026, 1986 + int(40 * min(1, t / .95)))
        for i in range(max(0, n - 9), n + 1):
            u = t - i / 16
            if 0 <= u < .8:
                cr.save(); cr.translate(x + 120 + (260 + 60 * (i % 3)) * u * (-1 if i % 2 else 1), y - 60 - 700 * u + 1150 * u * u); cr.rotate(u * (5 if i % 2 else -4) + .2); rrect(cr, -90, -70, 180, 140, 8, (1, 1, 1), lw=4)
                for q in range(3): linha(cr, [(-60, -30 + q * 32), (60, -30 + q * 32)], hexc("#C9CED8"), 6)
                cr.restore()
        cr.save(); cr.translate(x, y); cr.rotate(.03 * sen(t * 30)); rrect(cr, -w / 2, -170, w, 350, 22, (1, 1, 1), lw=7); rrect(cr, -w / 2, -170, w, 96, 22, VERM, lw=7)
        for q in (-90, 90): rrect(cr, q - 11, -205, 22, 64, 11, hexc("#C9CED8"), lw=5)
        texto(cr, "ANO", 0, -103, 58, (1, 1, 1)); texto(cr, str(ano), 0, 80, 138, B.LINHA); cr.restore()
    return plano("rua_prefeito", [nuvens(230, 2), folhas(5), passante(CD, 1420, 120, -1.5, 1, .6), a, cal], cam=(560, 1190, 1.15))


# ---------------------------------------------------------------- 2: padaria, escada, danca
def saco_pao(cr, t=0.0):
    for i, a in enumerate((-.35, 0, .3)):
        cr.save(); cr.rotate(a); rrect(cr, -20, -175, 40, 130, 20, hexc("#E0A050"), lw=6)
        for q in (-150, -120): linha(cr, [(-9, q + 10), (9, q)], hexc("#B97B34"), 6)
        cr.restore()
    poly(cr, [(-68, -80), (68, -80), (56, 70), (-56, 70)], hexc("#EBD3A8"), lw=6); texto(cr, "PÃO", 0, 14, 46, hexc("#9A5B2E"))


@pl(6.52, "passos:-32@6.6", "papel_amassa:-32@7.75")
def v04():
    a = costas_lado(J, 60, 500, 6.4, 7.5, 1740, 1.0, expr="riso", mao_e=None, pose=at((6.5, P()), (7.45, P(be=95, ae=0, curva=-8)), (7.95, P(be=70, ae=-95, frente=(True, False), curva=0, pulo=0)), dur=.2))
    c = V(CD, 830, 1700, .95, at((6.5, P(expr="surpreso")), (7.0, PEGA), (7.5, P(bd=92, ad=0, curva=12, expr="feliz")), (7.95, P(bd=150, ad=10, expr="riso"))), vira=-1, olhar=(.8, .1))
    def pao(cr, t, d):
        k = ease(min(1, max(0, (t - T(7.55)) / .3))); hx = 640 + (590 - 640) * k; hy = 1330 + 10 * k - 60 * sen(k * math.pi)
        if t > T(6.95): cr.save(); cr.translate(hx, hy); cr.rotate(-.5 + .5 * k + .05 * sen(t * 9)); cr.scale(.95, .95); saco_pao(cr, t); cr.restore()
    def vapor(cr, t, d):
        for i in range(5):
            k = (t * .8 + i / 5) % 1; circ(cr, 890 + 40 * sen(i * 2 + t * 3), 520 - 230 * k, 18 + 34 * k, (1, 1, 1), stroke=False, alfa=.6 * (1 - k))
        for i in range(6): ellipse(cr, 760 + (t * 260 + i * 46) % 260, 900, 20, 12, hexc("#E0A050"), lw=4)
    g = V(LARA, 170, 1520, .66, P(expr="riso"), vira=1, olhar=(.6, 0))
    return plano("padaria", [vapor, g, a, c, pao], cam=(540, 1190, 1.15))


@pl(8.50, "passos:-30@8.55", "ov_sopro:-34@9.5")
def v05():                                                                     # sobe degrau por degrau, quase cai
    n = 5; t0 = T(8.6); du = .29
    def deg(t): u = max(0, (t - t0) / du); return min(n, int(u)), min(1, u - int(u)) if u < n else 1
    def xs(t, d): i, k = deg(t); return 800 - (i + (ease(min(1, k * 1.5)) if i < n else 0)) * 88
    def ys(t, d): i, k = deg(t); return 1500 - (i + (ease(min(1, k * 1.5)) if i < n else 0)) * 124 - (60 * sen(min(1, k * 1.5) * math.pi) if i < n else 0)
    def bam(t, d): return 0 if t < T(9.85) else 15 * sen((t - T(9.85)) * 17) * max(0, 1 - (t - T(9.85)) * 1.5)
    a = V(J, xs, ys, .74, anda=False, vira=1, expr=lambda t, d: "serio" if t < T(9.8) else "surpreso", olhar=(.8, .4), curva=bam, be=lambda t, d: 60 + 30 * sen(t * 21), bd=lambda t, d: 60 + 30 * sen(t * 21 + 2), agacha=lambda t, d: 16 * abs(sen((t - t0) / du * math.pi)), pernas_x=(-6, 10))
    m = V(N, 220, 1790, .95, at((8.5, P(expr="surpreso", olhar=(.6, -.8))), (9.75, P(be=130, bd=130, ae=20, ad=20, expr="medo", olhar=(.4, -1)))), vira=1)
    return plano("escada", [lambda cr, t, d: gato_muro(1500, 90, 60)(cr, t, d), a, m], cam=(540, 1130, 1.08))


@pl(10.10, "palmas:-30@10.15")
def v06():
    b = lambda t: t * 13.2
    a = V(J, lambda t, d: 540 + 70 * sen(b(t) / 2), 1700, 1.08, anda=False, idle=0, expr="riso", be=lambda t, d: 95 + 62 * sen(b(t)), bd=lambda t, d: 95 - 62 * sen(b(t)), ae=30, ad=30, quadril=lambda t, d: 30 * sen(b(t)), curva=lambda t, d: -11 * sen(b(t)), agacha=lambda t, d: 24 * abs(sen(b(t))),
          vira=lambda t, d: 1 if int(b(t) / 6.283) % 2 else -1, costas=lambda t, d: .42 < t < .78, cab=lambda t, d: 9 * sen(b(t)), pernas_x=lambda t, d: (-24 * max(0, sen(b(t))), 24 * max(0, -sen(b(t)))))
    g = [V(L, x, 1560, .82, idle=0, expr="riso", vira=v, be=lambda t, d: 62 + 16 * sen(b(t) * 1.5), bd=lambda t, d: 62 + 16 * sen(b(t) * 1.5), ae=-98, ad=-98, frente=(True, True), pulo=lambda t, d, i=i: 26 * abs(sen(b(t) / 2 + i)), curva=lambda t, d, i=i: 5 * sen(b(t) / 2 + i)) for i, (L, x, v) in enumerate(((VO, 170, 1), (CD, 910, -1), (LARA, 360, 1), (PRI, 740, -1)))]
    def luz(cr, t, d):
        for i in range(5):
            q = b(t) / 3 + i * 1.257; cr.save(); cr.new_path(); cr.move_to(540, 120); cr.line_to(540 + 900 * sen(q), 1900); cr.line_to(540 + 900 * sen(q) + 240, 1900); cr.close_path(); cr.set_source_rgba(*hexc(("#F7C948", "#F2879B", "#4FA3E3", "#6FBF73", "#B07BE0")[i]), .2); cr.fill(); cr.restore()
    return plano("sala_festa", [luz] + g + [a, C.confete(26)], cam=(540, 1170, 1.12))


# ---------------------------------------------------------------- 3: ninguem sabe
@pl(11.34, "cochicho:-32@11.5")
def v07():                                                                     # fofoca no portao; ele passa atras
    m = V(MAE, 300, 1780, 1.12, at((11.34, P(expr="surpreso")), (11.55, SUSSURRA), (12.6, P(bd=100, ad=30, expr="surpreso"))), vira=1, olhar=(.9, 0), fala=lambda t, d: t < T(12.5))
    c = V(CD, 790, 1780, 1.08, at((11.34, P(expr="serio")), (12.0, P(expr="surpreso", be=104, bd=104, ae=-148, ad=-148, frente=(True, True), alcance=1.15)), (12.65, OMBROS)), vira=-1, olhar=(.9, 0))
    a = costas_lado(J, 1130, 240, 11.3, 13.1, 1440, .72, dir=-1, expr="feliz")
    return plano("duas_casas", ceu() + [a, borboleta(560, 950), m, c], cam=(540, 1200, 1.2))


@pl(13.02, "orbe:-34@13.3")
def v08():
    a = V(J, 540, 1720, 1.1, at((13.02, P(expr="serio")), (13.18, P(**dict(COCA, expr="pensativo", olhar=(.6, -.9)))), (13.72, P(**dict(OMBROS, expr="vergonha", olhar=(0, 0))))), fala=lambda t, d: T(13.4) < t < T(14.2))
    k = lambda t: B.pop(t, T(13.2), .25)
    def it(cr, t, d):
        for i, (x, y, q) in enumerate(((270, 760, 0), (800, 700, .15), (830, 1050, .3))):
            e = B.pop(t, T(13.15) + q, .28)
            if e > 0: cr.save(); cr.translate(x, y + 14 * sen(t * 5 + i)); cr.rotate(.22 * sen(t * 6 + i * 2)); cr.scale(e, e); B.texto(cr, "?", 0, 60, 190, OURO, contorno=B.LINHA, lw=18); cr.restore()
    return plano("duas_casas", [nuvens(230, 2), passante(LEO, 1430, 210, -.8, 1, .62, corre=.6), it, a], cam=(540, 1130, 1.4))


# ---------------------------------------------------------------- 4: o Nino acorda de costas
@pl(14.31, "despertador:-32@14.35~0.7", "passos:-32@15.2")
def v09():                                                                     # pula da cama, espreguica e as pernas vao sozinhas pra tras
    x = lambda t, d: 300 if t < T(15.1) else 300 + 330 * ease(min(1, (t - T(15.1)) / 1.0))
    n = V(PIJ_, x, lambda t, d: 1560 + 110 * ease(min(1, max(0, (t - T(14.62)) / .25))), 1.05, at((14.31, P(expr="sono", agacha=30, curva=8)), (14.5, PREPARA, .1), (14.62, P(**dict(BRACOS_CIMA, pulo=70, expr="riso")), .16), (14.86, P(**dict(BRACOS_CIMA, agacha=18, expr="sono")), .12), (15.12, P(expr="surpreso", be=80, bd=80, ae=40, ad=40, curva=9, olhar=(.3, .9))), dur=.2), vira=-1)
    def rel(cr, t, d):
        cr.save(); cr.translate(960, 980 - 8 * abs(sen(t * 40)) * (t < .8)); cr.rotate(.12 * sen(t * 60) * (t < .8)); C.relogio_ic(7, 0)(cr, t); cr.restore()
    return plano("quarto_dia", [rel, n, poeira_pe(300, 1670, T(14.85))], cam=(520, 1190, 1.18))


@pl(15.90, "passos:-34@15.95~0.4", "bate_porta:-26@16.42", "impacto:-32@17.0")
def v10():                                                                     # bate na parede e cai sentado
    h = T(16.45); q = T(17.0)
    def x(t, d): return 300 + 470 * min(1, t / h) - (70 * ease(min(1, max(0, (t - h - .12) / .4))))
    def am(t, d): u = t - h; return 0 if u < 0 else -.30 * math.exp(-u * 9) * math.cos(u * 26)
    n = V(PIJ_, x, 1690, 1.1, at((15.9, P(expr="feliz", olhar=(.6, .1))), (16.45, P(expr="surpreso", be=100, bd=100, ae=20, ad=20, curva=-7), .06), (16.62, P(expr="surpreso", be=70, bd=70, ae=30, ad=30, curva=9)), (16.9, P(expr="vergonha", agacha=128, be=28, bd=28, ae=6, ad=6, curva=3, pernas_x=(-66, 66), olhar=(0, .4)), .16)), vira=-1, amassa=am, idle=.6)
    par = lambda cr, t, d: rrect(cr, 905, 150, 300, 1900, 4, hexc("#6E8FC9"), lw=8)
    def quadro(cr, t, d):                                                        # o quadro da parede balanca e cai torto
        u = max(0, t - h); cr.save(); cr.translate(760, 760); cr.rotate(.55 * (1 - math.exp(-u * 6) * math.cos(u * 16)) if u else 0); rrect(cr, -75, 0, 150, 120, 6, hexc("#9A5B2E"), lw=6); rrect(cr, -58, 16, 116, 88, 3, hexc("#BFE6F7"), lw=4); circ(cr, 14, 52, 20, hexc("#F7C948"), lw=4); cr.restore()
    return plano("quarto_dia", [quadro, par, n, riscos(880, 1300, h, .35, 9, 60, 260, OURO), poeira_pe(750, 1700, q, 8, 1.3), estrelas_tonto(topo(n, -30), T(17.05), 9)], cam=(620, 1230, 1.2))


@pl(17.38, "boing:-32@17.95")
def v11():                                                                     # as pernas andam sozinhas pra tras e ele olha pra elas
    n = V(PIJ_, 540, 1650, 1.25, at((17.38, P(expr="surpreso", be=70, bd=70, ae=50, ad=50, curva=8, olhar=(.2, .95))), (17.95, P(expr="medo", be=118, bd=118, ae=52, ad=52, olhar=(0, 0)))), vira=-1, andar=lambda t, d: -t * 2.0 - .01, anda=False)
    def risca(cr, t, d):
        for i in range(5):
            k = (t * 2.2 + i / 5) % 1; linha(cr, [(560 - 420 * k, 1420 + i * 58), (480 - 420 * k, 1420 + i * 58)], (1, 1, 1), 9, .8 * (1 - k))
    return plano("quarto_dia", [risca, n], cam=(540, 1230, 1.45))


# ---------------------------------------------------------------- 5: chamei o Leo de burro
@pl(18.78)
def v12():
    n = V(N, 540, 1720, 1.15, at((18.78, P(expr="vergonha")), (19.45, P(**dict(COCA, expr="vergonha", olhar=(-.9, .4)))), (20.05, P(**dict(TRISTE, expr="triste")))), fala=True)
    return plano("casa_porta", [passante(MAE, 1480, 160, -.4, 1, .6), borboleta(250, 1000, "#F7C948"), n], cam=(540, 1190, 1.55))


@pl(20.52, "risadas_criancas:-32@21.75")
def v13():
    cam = (540, 1200, 1.15); h = 21.62
    n = V(N, 290, 1740, 1.05, at((20.52, P(expr="feliz")), (21.1, P(be=20, bd=-10, ad=-60, curva=-9, expr="riso"), .2), (21.55, P(**dict(APONTA, curva=13, expr="riso")), .13), (22.2, P(**dict(APONTA, curva=6, expr="riso")))), vira=1, olhar=(.9, 0), fala=lambda t, d: T(21.5) < t < T(22.1))
    l = V(LEO, 800, 1740, 1.0, at((20.52, P(expr="feliz")), (21.62, P(curva=-13, be=50, bd=50, expr="surpreso", agacha=10), .1), (22.1, P(**dict(TRISTE, curva=11, agacha=20, expr="triste")), .4)), vira=-1, olhar=(.6, .3))
    bk = [V(L, x, 1470, .68, at((20.52, P(expr="feliz")), (21.75 + i * .06, P(expr="riso", be=62, bd=62, ae=-95, ad=-95, frente=(True, True)))), vira=v, pulo=lambda t, d, i=i: 24 * abs(sen(t * 11 + i)) if t > T(21.8) else 0) for i, (L, x, v) in enumerate(((LARA, 110, 1), (PRI, 450, 1), (RAFA, 630, -1)))]
    def avi(cr, t, d):                                                           # aviaozinho de papel cruza a sala
        x = 1150 - t * 640; cr.save(); cr.translate(x, 760 + 50 * sen(t * 4)); cr.rotate(-.15 * math.cos(t * 4)); poly(cr, [(-70, 0), (56, -34), (30, 14)], (1, 1, 1), lw=5); poly(cr, [(-20, 4), (56, -34), (4, 34)], (.86, .88, .93), lw=5); cr.restore()
    return plano("sala_aula", [avi] + bk + [l, n, riscos(620, 1240, T(h), .3, 7, 40, 170, (1, 1, 1))], cam=cam, tela=[fala_em(n, cam, "BURRO!", 21.6, 100)])


@pl(22.60, "risadas_criancas:-34@22.7")
def v14():                                                                     # so o Leo, encolhendo, com a turma rindo atras
    l = V(LEO, 540, 1760, lambda t, d: 1.32 - .16 * ease(min(1, t / 1.1)), at((22.6, P(expr="surpreso", olhar=(0, 0))), (22.85, P(**dict(TRISTE, expr="triste", curva=7)), .4), (23.3, P(**dict(TRISTE, expr="choro", curva=9, agacha=14)), .3)), sem=1.0)
    bk = [V(L, x, 1500, .8, dict(APONTA, expr="riso"), vira=v, idle=.5, pulo=lambda t, d, i=i: 26 * abs(sen(t * 11 + i))) for i, (L, x, v) in enumerate(((LARA, 130, 1), (N, 330, 1), (PRI, 770, -1), (RAFA, 960, -1)))]
    return plano("sala_aula", bk + [C.escurece(.28, 0, .5), l], cam=(540, 1190, 1.3))


# ---------------------------------------------------------------- 6: escola de re
@pl(23.74, "passos:-30@23.8", "passos:-30@24.9")
def v15():                                                                     # de re pela calcada, desviando do Ze de bicicleta
    n = costas_lado(N, 120, 820, 23.7, 26.3, 1730, 1.05, expr="feliz", pose=at((23.7, P(**dict(CINTURA))), (24.55, P(be=150, ae=20)), (24.8, P(be=150, ae=-20)), (25.05, P(be=150, ae=20)), (25.4, P(**dict(CINTURA, expr="riso"))), dur=.18), olhar=(.7, -.2))
    g = [V(LARA, 160, 1500, .72, at((23.74, P(expr="feliz")), (24.4, P(expr="surpreso", be=60, bd=60)), (25.3, dict(APONTA, expr="riso"))), vira=1, olhar=(.8, 0)), passante(PRI, 1470, 250, -.2, -1, .68, corre=1.0, expr="riso")]
    return plano("escola", [nuvens(210, 2), passaros(560, 3, 240, .3)] + g + [bola_quica(960, 1500, 200, .5, 34, vx=-60), n], cam=(540, 1230, 1.15))


@pl(26.26, "porta_abre:-32@26.3", "vizinhos_oh:-32@27.3")
def v16():                                                                     # entra de costas na sala da professora; todo mundo olha
    n = V(N, ate(1130, 740, 26.2, 27.05), 1750, 1.05, at((26.2, P(expr="feliz")), (27.12, PREPARA, .1), (27.24, P(**dict(SUSTO, pulo=60)), .13), (27.5, P(**dict(SUSTO2, expr="vergonha")))), vira=lambda t, d: 1 if t < T(27.2) else -1, olhar=(.7, .1))
    p = V(PR, 300, 1700, 1.0, at((26.2, P(bd=140, ad=10, expr="feliz")), (27.0, P(expr="surpreso", bd=30)), (27.4, P(**dict(CINTURA, expr="serio")))), vira=1, olhar=(.9, 0))
    bk = [V(L, x, 1500, .66, P(expr="feliz"), vira=1, olhar=lambda t, d: (.0, 0) if t < T(27.1) else (.9, .1)) for L, x in ((LARA, 480), (RAFA, 640))]
    return plano("sala_aula", bk + [p, n], cam=(560, 1190, 1.15))


@pl(27.72, "palmas:-34@27.8")
def v17():                                                                     # segunda sala errada: danca das avos, ele entra no passo
    q = lambda t: t * 12
    v = [V(L, x, 1660, .95, idle=0, expr=lambda t, d: "riso" if t > .45 else "surpreso", be=lambda t, d: 120 + 30 * sen(q(t)), bd=lambda t, d: 120 - 30 * sen(q(t)), quadril=lambda t, d: 22 * sen(q(t)), curva=lambda t, d: -8 * sen(q(t)), agacha=lambda t, d: 16 * abs(sen(q(t)))) for L, x in ((VO, 190), (CD, 430))]
    n = V(N, ate(1080, 800, 27.72, 28.05), 1760, 1.05, vira=1, expr=lambda t, d: "medo" if t < .5 else "vergonha", be=lambda t, d: 60 if t < .5 else 120 + 30 * sen(q(t)), bd=lambda t, d: 60 if t < .5 else 120 - 30 * sen(q(t)), curva=lambda t, d: 0 if t < .5 else -8 * sen(q(t)), agacha=lambda t, d: 14 * abs(sen(q(t))), olhar=(-.7, -.1))
    return plano("estudio_danca", v + [n], cam=(540, 1190, 1.12))


# ---------------------------------------------------------------- 7: so enxerga o que deixou pra tras
@pl(28.70, "passos:-32@28.8")
def v18():
    n = costas_lado(N, 300, 860, 28.6, 31.3, 1740, 1.1, expr="serio", pose=at((28.7, P(expr="feliz")), (29.9, P(expr="serio", be=100, ae=70, olhar=(.9, 0))), (30.6, P(expr="triste", olhar=(.9, .1))), dur=.25))
    l = V(LEO, 150, 1500, lambda t, d: .72 - .1 * t / d, P(**dict(TRISTE, expr="triste")), vira=1, olhar=(.4, .5))
    return plano("patio_escola", [nuvens(180, 3), l, folhas(5, 0, 1080, 700), n], cam=(540, 1230, 1.12))


@pl(31.10)
def v19():                                                                     # close: o olho dele acha o Leo
    n = V(N, 540, 1740, 1.2, at((31.1, P(expr="serio", olhar=(-.9, 0))), (31.6, P(expr="surpreso", olhar=(-.9, .1), curva=-5), .15), (32.0, P(expr="triste", olhar=(-.7, .4)))), andar=lambda t, d: -t * 1.5 - .01, vira=1, anda=False)
    return plano("patio_escola", [nuvens(180, 2), folhas(6, 0, 1080, 500), n], cam=(540, 1170, 1.75))


# ---------------------------------------------------------------- 8: Leo sozinho
def leo_banco(x=380, y=1560, s=.95, expr="triste", **k):
    """sentado no banco balancando as pernas."""
    return V(LEO, x, y, s, dict(TRISTE, expr=expr, **k), agacha=70, idle=.8, pernas_x=lambda t, d: (0, 0), olhar=(.2, .8))


@pl(32.38, "vento:-32@32.4", "risadas_criancas:-38@32.6")
def v20():                                                                     # os outros brincam la atras, ele nao
    bk = [passante(PRI, 1330, 330, -.3, 1, .5, corre=1.0, expr="riso"), passante(LARA, 1330, 330, -.9, 1, .5, corre=1.0, expr="riso"), bola_quica(300, 1335, 170, .5, 26, vx=330)]
    l = V(LEO, 400, 1590, 1.0, at((32.38, P(**dict(TRISTE, expr="triste"))), (33.0, P(**dict(TRISTE, expr="triste", olhar=(.9, -.1), cab=-4))), (33.7, P(**dict(TRISTE, expr="triste", curva=9, agacha=14)))), chuta=lambda t, d: (1, 70 * max(0, sen((t - .9) * 5)) if t > .9 else 0, -16 * max(0, sen((t - .9) * 5)) if t > .9 else 0))
    def pedra(cr, t, d):
        u = max(0, t - 1.1); k = 1 - math.exp(-u * 3); circ(cr, 500 + 330 * k, 1580 - 70 * abs(sen(u * 7)) * math.exp(-u * 3), 15, hexc("#9AA0AC"), lw=5)
    return plano("patio_escola", [nuvens(180, 3)] + bk + [l, pedra, folhas(6)], cam=(540, 1230, 1.15))


@pl(34.02, "suspiro:-30@34.3")
def v21():
    l = V(LEO, 540, 1730, 1.2, at((34.02, P(**dict(TRISTE, expr="triste"))), (34.3, P(**dict(TRISTE, peito=1.4, curva=-4, agacha=-2, expr="calmo")), .35), (34.75, P(**dict(TRISTE, peito=-.6, curva=9, agacha=20, expr="triste")), .4)), idle=.6)
    return plano("patio_escola", [nuvens(180, 2), passante(RAFA, 1400, 380, -.1, -1, .55, corre=1.0, expr="riso"), l, folhas(7, 0, 1080, 500)], cam=(540, 1190, 1.5))


# ---------------------------------------------------------------- 9: demorou
@pl(35.67, "passos:-32@35.75")
def v22():
    n = costas_lado(N, 180, 480, 35.6, 36.95, 1740, 1.0, expr="medo", pose=dict(BASE, be=50, bd=50, ae=30, ad=30))
    l = V(LEO, 900, 1660, .92, dict(TRISTE, expr="triste"), vira=-1)
    return plano("patio_escola", [nuvens(180, 3), pombo(720, 1810, .9), l, n, folhas(4)], cam=(540, 1230, 1.12))


def lesma(cr, x, y, t, s=1.0):
    k = .5 + .5 * sen(t * 9); cr.save(); cr.translate(x, y); cr.scale(s, s); c = hexc("#E9C46A")
    cr.new_path(); cr.move_to(-110 - 16 * k, 0); cr.curve_to(-60, -34, 60, -30, 96, -40); cr.curve_to(104, -96, 150, -100, 150, -52); cr.curve_to(150, -10, 120, 0, 100, 0); cr.close_path(); B.fill_stroke(cr, c, lw=6)
    for q in (112, 138):
        e = 5 * sen(t * 6 + q); linha(cr, [(q, -84), (q + e, -126)], lw=9); circ(cr, q + e, -132, 11, (1, 1, 1), lw=4); circ(cr, q + e + 4, -132, 5, B.LINHA, stroke=False)
    cr.new_path(); cr.arc(136, -44, 13, .3, 2.2); cr.set_line_width(5); cr.set_source_rgb(*B.LINHA); cr.stroke()
    circ(cr, -14, -74, 66, hexc("#D9705A"), lw=6); cr.new_path()
    for i in range(40):
        a = i * .36; r = 54 - i * 1.3; cr.line_to(-14 + r * math.cos(a), -74 + r * sen(a))
    cr.set_line_width(6); cr.stroke(); cr.restore()


@pl(36.74, "boing:-36@37.0")
def v23():                                                                     # a lesma ultrapassa
    n = V(N, ate(430, 500, 36.74, 37.9), 1700, 1.15, dict(BASE, be=60, bd=60, ae=20, ad=20, expr="medo"), vira=-1, andar=lambda t, d: -t * 1.0 - .01, olhar=lambda t, d: (.4, .3) if t < .5 else (-.5, .9))
    return plano("patio_escola", [n, lambda cr, t, d: lesma(cr, 120 + 760 * t, 1790, t, 1.0), poeira_pe(180, 1790, 0, 4)], cam=(540, 1360, 1.4))


@pl(37.36, "passos:-34@37.4")
def v24():                                                                     # o patio estica: Leo la longe
    k = lambda t: ease(min(1, t / 1.6))
    l = V(LEO, 860, lambda t, d: 1610 - 190 * k(t), lambda t, d: .8 - .5 * k(t), dict(TRISTE, expr="triste"), vira=-1, anda=False)
    n = costas_lado(N, 200, 420, 37.3, 39.9, 1760, 1.12, pose=at((37.3, P(expr="medo")), (38.5, P(**dict(COCA, bd=9, ad=-10, be=112, ae=98, expr="medo"))), (39.1, P(expr="triste", curva=8, agacha=12))))
    return plano("patio_escola", [nuvens(180, 3), l, n, C.gotas_suor(330, 1240), folhas(4)], cam=(540, 1230, 1.12))


# ---------------------------------------------------------------- 10: desculpa
@pl(39.84, "ov_sopro:-32@41.7", "boing:-28@42.25")
def v25():
    cam = (560, 1230, 1.22); g0, g1 = T(41.75), T(42.3)
    def gira(t, d): u = min(1, max(0, (t - g0) / (g1 - g0))); return 1 if u >= 1 or int(u * 6) % 2 == 0 else -1
    n = V(N, 370, 1730, 1.08, at((39.84, P(**dict(TRISTE, expr="vergonha", olhar=(.9, .2)))), (40.3, P(be=20, bd=66, ad=30, expr="triste", olhar=(.9, 0), curva=8)), (41.3, P(expr="surpreso", olhar=(.2, .95), be=60, bd=60, ae=40, ad=40)), (41.7, PREPARA, .1), (41.82, P(**dict(BRACOS_CIMA, pulo=120, expr="surpreso")), .25), (42.25, P(agacha=34, be=80, bd=80, ae=20, ad=20, expr="riso"), .1), (42.5, P(**dict(BRACOS_CIMA, expr="riso", pulo=0)))),
          vira=gira, costas=lambda t, d: g0 < t < g1 and int((t - g0) / (g1 - g0) * 6) % 2 == 1, fala=lambda t, d: T(40.3) < t < T(41.05), pe_vira=lambda t, d: -1 if t < g0 else None)
    l = V(LEO, 800, 1730, 1.02, at((39.84, P(**dict(TRISTE, expr="triste"))), (40.55, P(expr="surpreso", olhar=(.8, 0))), (41.9, P(expr="surpreso", be=90, bd=90, ae=50, ad=50)), (42.45, P(expr="riso", be=70, bd=70, ae=-90, ad=-90, frente=(True, True)))), vira=-1)
    def rod(cr, t, d):
        if g0 < t < g1:
            for i in range(4): cr.save(); cr.translate(370, 1500 - i * 95); cr.scale(150, 34); cr.new_path(); cr.arc(0, 0, 1, t * 28 + i, t * 28 + i + 3.6); cr.restore(); cr.set_source_rgba(1, 1, 1, .85); cr.set_line_width(12); cr.stroke()
    return plano("patio_escola", [nuvens(180, 3), folhas(4), l, n, rod, poeira_pe(370, 1735, T(42.28), 8, 1.3), riscos(370, 1690, T(42.28), .3, 7, 90, 220)], cam=cam, tela=[lambda cr, t, d: fala_em(n, cam, "Desculpa.", 40.35)(cr, t, d) if t < T(41.6) else None])


# ---------------------------------------------------------------- 11: Jorge viu
@pl(43.42, "vaso:-32@44.55")
def v26():                                                                     # regando a planta, ele ve e larga o regador
    a = V(J, 420, 1740, 1.05, at((43.42, P(bd=70, ad=10, curva=8, expr="feliz", olhar=(.8, .6))), (44.2, P(bd=70, ad=10, expr="surpreso", olhar=(-.9, 0), curva=-4), .14), (44.45, P(bd=40, be=40, ad=-20, ae=-20, expr="surpreso", olhar=(-.9, 0), curva=-7)), (45.0, P(**dict(TRISTE, expr="triste", olhar=(-.7, .1))))))
    def reg(cr, t, d):
        q = T(44.35); u = max(0, t - q); y = 1330 + min(350, 1500 * u * u); rot = .45 if u == 0 else max(0, .45 - u) + .16 * sen(u * 22) * math.exp(-u * 3)
        cr.save(); cr.translate(640, y); cr.rotate(rot); poly(cr, [(60, -20), (150, -70), (160, -52), (62, 26)], hexc("#3E8CC0"), lw=6); rrect(cr, -65, -52, 130, 104, 18, hexc("#4FA3E3"), lw=6); cr.new_path(); cr.arc(-62, 0, 40, 1.7, 4.6); cr.set_line_width(15); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(7); cr.set_source_rgb(*hexc("#4FA3E3")); cr.stroke(); cr.restore()
        if u == 0:
            for i in range(9): k = (t * 2.4 + i / 9) % 1; ellipse(cr, 806 + 44 * k + (i % 3) * 10, 1342 + 62 * k * k + 12 * k, 6, 11, hexc("#7CC4F2"), stroke=False)
    return plano("casa_porta", [borboleta(820, 1050, "#F7C948"), a, reg, poeira_pe(650, 1740, T(44.87), 6)], cam=(540, 1200, 1.2))


@pl(45.40)
def v27():
    cam = (540, 1130, 1.6)
    a = V(J, 540, 1720, 1.1, at((45.4, P(expr="triste", olhar=(-.8, .1))), (45.75, P(expr="calmo", curva=5)), (46.35, P(expr="triste", olhar=(-.3, -.1), be=30, ae=-130, alcance=1.1, frente=(True, False), curva=-2))), fala=lambda t, d: t > T(46.4), lagrima=lambda t, d: t > T(46.5))
    return plano("casa_porta", [borboleta(860, 900, "#F7C948"), folhas(4, 0, 1080, 300), a], cam=cam, tela=[fala_em(a, cam, "Valdir.", 46.42, 84)])


# ---------------------------------------------------------------- 12: os irmaos
@pl(47.20)
def v28():                                                                     # viram a cara um pro outro
    a = V(J, 290, 1730, 1.02, at((47.2, P(expr="serio", olhar=(.9, 0))), (47.75, P(**dict(CRUZA, expr="bravo", curva=-7, olhar=(-.9, -.3))), .18)), vira=1)
    b = V(VD, 790, 1730, 1.02, at((47.2, P(expr="serio", olhar=(.9, 0))), (47.75, P(**dict(CRUZA, expr="bravo", curva=-7, olhar=(-.9, -.3))), .18)), vira=-1)
    return plano("duas_casas", ceu() + [passante(LARA, 1430, 240, -.4, 1, .55, corre=.8), a, b, pombo(540, 1650)], cam=(540, 1180, 1.12), tela=[C.placa("IRMÃOS", 540, 470, 104, T(47.55))])


@pl(48.20, "janela_fecha:-30@49.05")
def v29():                                                                     # um em cada porta: aparecem, se veem, batem a porta
    def porta(L, x, dir, cor):
        esp = V(L, x, 1500, .62, at((48.2, P(expr="feliz", olhar=(0, 0))), (48.65, P(expr="surpreso", olhar=(.9, 0), curva=6), .12), (48.85, P(expr="bravo", olhar=(.9, 0), curva=9), .1)), vira=dir, x_=0) if False else None
        ab = lambda t: 1 - ease(min(1, max(0, (t - T(48.98)) / .1)))
        at_ = V(L, lambda t, d: x + dir * 40 * ease(min(1, t / .3)) * ab(t), 1262, .56, at((48.2, P(expr="feliz")), (48.62, P(expr="surpreso", curva=7), .12), (48.82, P(expr="bravo", curva=11), .1)), vira=dir, olhar=(.9, 0), anda=False)
        def f(cr, t, d):
            k = ab(t); cr.save(); cr.rectangle(x - 88, 850, 176, 402); cr.clip(); cr.set_source_rgb(*hexc("#4A3550")); cr.paint()
            if k > .02: at_.desenhar(cr, t, d)
            cr.restore(); w = 176 * (1 - k) + 26 * k; x0 = x - 88 if dir > 0 else x + 88 - w
            rrect(cr, x0, 850, w, 402, 6, hexc(cor), lw=7); rrect(cr, x - 92, 846, 184, 410, 6, (0, 0, 0), stroke=False, alfa=0)
            if k < .3: circ(cr, x + dir * 62, 1060, 9, hexc("#F7C948"), lw=3); rrect(cr, x - 46, 884, 92, 84, 6, hexc("#BFE0F5"), lw=5)
        return f
    imp = [riscos(378, 1050, T(49.06), .3, 8, 110, 210), riscos(698, 1050, T(49.06), .3, 8, 110, 210)]
    return plano("duas_casas", ceu() + [porta(J, 378, 1, "#2B9A82"), porta(VD, 698, -1, "#7E3FA8")] + imp + [carro(1450, 640, .1, -1, "#6FBF73", .6, MAE)], cam=(540, 1090, 1.5))


@pl(49.38, "ov_corrida:-36@50.1", "borracha:-30@50.4")
def v30():                                                                     # cabo de guerra com o fusca
    w = lambda t: sen(t * 5.2)
    def fus(cr, t, d):
        X = 540 + 48 * w(t); cr.save(); cr.translate(X, 1650); cr.rotate(.035 * w(t + .1)); cr.scale(1.0, 1.0); desenha_carro(cr, t * .4, "#4FA3E3", None, X / 30); cr.restore()
    def puxa(L, lado):
        x = lambda t, d: 540 + lado * 285 + 48 * w(t); f = lambda t: (w(t + .25) * lado + 1) / 2
        return V(L, x, 1740, .9, anda=False, idle=0, vira=-lado, expr=lambda t, d: "bravo", be=60, bd=84, ad=-4, ae=-66, frente=(True, True), curva=lambda t, d: -8 - 14 * f(t), inclina=lambda t, d: -4 - 9 * f(t), agacha=lambda t, d: 22 + 26 * f(t), cab=lambda t, d: 4 * sen(t * 19), olhar=(.9, .2), pernas_x=(-18, 26))
    def suor(cr, t, d):
        for l in (-1, 1):
            for i in range(3): k = (t * 1.7 + i / 3) % 1; ellipse(cr, 540 + l * (340 + 110 * k) + 48 * w(t), 1010 - 90 * sen(k * 3.1) + 60 * k, 8, 13, hexc("#7CC4F2"), stroke=False, alfa=1 - k)
    return plano("garagem", [fus, puxa(J, -1), puxa(VD, 1), suor, poeira_pe(170, 1745, .5), poeira_pe(910, 1745, 1.1), poeira_pe(170, 1745, 1.75)], cam=(540, 1230, 1.05))


@pl(51.50, "boing:-32@51.95")
def v31():                                                                     # solta a buzina / porta cai: o fusca desmonta
    q = T(51.92)
    def fus(cr, t, d):
        u = max(0, t - q); cr.save(); cr.translate(540, 1640 + (0 if u == 0 else 12)); cr.rotate(.05 * sen(u * 30) * math.exp(-u * 6)); cr.scale(1.7, 1.7); desenha_carro(cr, 0 if u else t, "#4FA3E3", None, 0, rodas=not u); cr.restore()
        if u > 0:
            for i, l in enumerate((-1, 1)):
                X = 540 + l * (240 + 420 * u); Y = 1610 - abs(sen(u * 7)) * 190 * math.exp(-u * 1.6); circ(cr, X, Y, 72, hexc("#2B2B38"), lw=8); circ(cr, X, Y, 36, hexc("#E9ECF2"), lw=6)
                for j in range(4): a = l * u * 9 + j * 1.571; linha(cr, [(X, Y), (X + 32 * math.cos(a), Y + 32 * sen(a))], hexc("#8A90A0"), 6)
    return plano("garagem", [fus, riscos(540, 1330, q, .35, 11, 300, 470, OURO), poeira_pe(540, 1660, q, 8, 2.4)], cam=(540, 1330, 1.2))


# ---------------------------------------------------------------- 13: respira fundo e vai
@pl(52.43, "suspiro:-28@53.2")
def v32():
    a = V(J, 540, 1730, 1.12, at((52.43, P(**dict(TRISTE, expr="triste"))), (53.2, P(peito=2.6, curva=-6, be=24, bd=24, ae=16, ad=16, agacha=-6, amassa=.035, expr="calmo"), .45), (53.8, P(peito=-.5, curva=5, expr="serio", agacha=8), .22), (54.0, P(**dict(CINTURA, expr="serio", peito=.9)))), idle=.5)
    def sopro(cr, t, d):
        u = t - T(53.8)
        if 0 < u < .6:
            for i in range(4): k = min(1, u / .5 + i * .06); circ(cr, 560 + 210 * k + i * 22, 1130 + 20 * i - 30 * k, 16 + 30 * k, (1, 1, 1), stroke=False, alfa=.8 * (1 - u / .6))
    return plano("casa_porta", [folhas(4, 0, 1080, 300), a, sopro], cam=(540, 1150, 1.45))


@pl(54.17, "portao:-34@54.25", "passos:-30@54.6")
def v33():                                                                     # sai decidido, de costas, e a rua abre caminho
    a = costas_lado(J, 90, 800, 54.1, 56.85, 1720, 1.05, expr="serio", pose=at((54.17, P()), (55.1, P(be=70, ae=-160, alcance=1.1, frente=(True, False), peito=.8)), (55.8, P(peito=.8))))
    m = V(MAE, 330, 1470, .72, at((54.17, P(expr="feliz")), (54.9, PREPARA, .1), (55.0, SUSTO, .14), (55.3, dict(APONTA, expr="surpreso"))), vira=1, olhar=(.7, .1)); l = V(LEO, 880, 1480, .76, at((54.17, P(expr="feliz")), (55.9, dict(BRACOS_CIMA, expr="riso", pulo=20))), vira=-1, olhar=(.7, .1))
    return plano("duas_casas", ceu() + [carro(1410, 480, .2, 1, "#B07BE0", .5, PR), m, l, a, pombo(640, 1790, 1.0, foge=T(55.6)), lambda cr, t, d: cao_corre(cr, -140 + 270 * t, 1810, .66, t)], cam=(540, 1140, 1.12))


# ---------------------------------------------------------------- 14: o outro velho
@pl(56.79, "passos:-32@57.0", "orbe:-34@58.6")
def v34():                                                                     # rua vazia, folhas, e um velho entra de re pela direita
    a = costas_lado(VD, 1110, 430, 56.7, 60.3, 1660, .92, dir=-1, expr="serio")
    return plano("rua_prefeito", [nuvens(230, 2), folhas(8, 0, 1080, 500), gato_muro(1450, 105, 330), pombo(300, 1700, 1.1, foge=T(59.0)), a], cam=(540, 1190, 1.15))


@pl(59.92, "passos:-28@60.0")
def v35():                                                                     # os pes do Valdir
    a = costas_lado(VD, 700, 390, 59.85, 61.35, 1700, 1.15, dir=-1)
    return plano("rua_prefeito", [folhas(6, 0, 1080, 1150, 1720), a] + [poeira_pe(760 - 170 * i, 1705, .12 + .36 * i) for i in range(4)], cam=(540, 1545, 2.35))


@pl(61.25, "suspiro:-32@61.8")
def v36():
    a = V(VD, 540, 1720, 1.12, at((61.25, P(expr="serio", olhar=(.3, 0))), (61.7, P(**dict(SEGURA, expr="triste", olhar=(.1, .9), curva=5)))), idle=1.0)
    def mini(cr, t, d):                                                          # um fusquinha de brinquedo na mao
        e = B.pop(t, T(61.7), .28)
        if e > 0: cr.save(); cr.translate(540, 1300 + 5 * sen(t * 5)); cr.rotate(.06 * sen(t * 4)); cr.scale(.52 * e, .52 * e); desenha_carro(cr, 0, "#4FA3E3", None, t * 3); cr.restore()
    return plano("rua_prefeito", [nuvens(230, 2), folhas(6, 0, 1080, 400), a, mini], cam=(540, 1140, 1.55))


# ---------------------------------------------------------------- 16 e 17: batem e viram
@pl(62.83, "passos:-30@62.9", "passos:-30@64.0")
def v37():
    a = costas_lado(J, 60, 400, 62.8, 65.2, 1720, .98, expr="serio"); b = costas_lado(VD, 1020, 680, 62.8, 65.2, 1720, .98, dir=-1, expr="serio")
    g = [V(L, x, 1455, .62, at((62.83, P(expr="surpreso")), (63.5 + .2 * i, P(expr="medo", be=104, bd=104, ae=-148, ad=-148, frente=(True, True), alcance=1.15) if i % 2 else P(expr="surpreso", be=125, bd=125, ae=20, ad=20))), vira=v) for i, (L, x, v) in enumerate(((MAE, 360, 1), (LEO, 535, 1), (LARA, 745, -1)))]
    return plano("duas_casas", ceu() + g + [a, b], cam=(540, 1180, 1.1))


@pl(64.98, "impacto:-25@65.3", "vizinhos_oh:-30@65.5")
def v38():                                                                     # a batida
    h = T(65.32)
    def x(l): return lambda t, d: 540 + l * (112 + (150 * (1 - t / h) if t < h else 74 * (1 - math.exp(-(t - h) * 9)) - 74 * ease(min(1, max(0, (t - h - .5) / .5)))))
    def am(t, d): u = t - h; return 0 if u < 0 else .24 * math.exp(-u * 7) * math.cos(u * 24)
    def pu(t, d): u = t - h; return 90 * sen(u / .34 * math.pi) if 0 < u < .34 else 0
    def mk(L, l): return V(L, x(l), 1730, 1.08, at((64.98, P(expr="serio", olhar=(.8, 0))), (65.32, P(expr="surpreso", be=150, bd=150, ae=20, ad=20, curva=12, olhar=(0, -.4)), .07), (65.8, P(expr="surpreso", curva=2, be=30, bd=30, ae=40, ad=40, olhar=(.5, .1))), (66.4, P(expr="medo", olhar=(-.95, 0), cab=-6))), vira=l, amassa=am, pulo=pu, inclina=0)
    a, b = mk(J, -1), mk(VD, 1)
    def fusq(cr, t, d):                                                          # o fusquinha voa da mao
        u = t - h
        if u > 0: X = 660 + 210 * min(u, .9); Y = min(1755, 1300 - 900 * u + 1700 * u * u); cr.save(); cr.translate(X, Y); cr.rotate(min(6.283, u * 8)); cr.scale(.42, .42); desenha_carro(cr, 0, "#4FA3E3", None, 0); cr.restore()
    g = [V(L, xx, 1455, .62, at((64.98, P(expr="surpreso")), (65.36, dict(SUSTO, pulo=60), .12), (65.7, dict(SUSTO2))), vira=v) for L, xx, v in ((MAE, 130, 1), (LEO, 960, -1))]
    return plano("duas_casas", ceu() + g + [a, b, riscos(540, 1240, h, .42, 13, 90, 420, OURO, 16), poeira_pe(540, 1740, h, 10, 1.8), estrelas_tonto(topo(a, -20), h + .15, h + 1.4, 105), estrelas_tonto(topo(b, -20), h + .15, h + 1.4, 105), fusq], cam=(540, 1180, 1.22))


@pl(66.72, "passos:-36@66.8")
def v39():                                                                     # um olha por cima do ombro do outro
    def mk(L, l): return V(L, 540 + l * 118, 1740, 1.12, at((66.72, P(expr="medo", olhar=(-.95, 0), cab=-5)), (67.2, P(expr="medo", olhar=(.6, .3)), .1), (67.5, P(expr="triste", olhar=(-.95, .1), cab=-8, curva=-3), .15)), vira=l, sem=1 + l)
    return plano("duas_casas", [nuvens(230, 2), folhas(4, 0, 1080, 500), mk(J, -1), mk(VD, 1)], cam=(540, 1130, 1.65))


@pl(67.86, "ov_sopro:-32@68.0", "boing:-30@68.5", "coro_anjo:-34@68.8")
def v40():
    v = T(68.48)
    def mk(L, l):
        x = lambda t, d: 540 + l * (165 - 82 * ease(min(1, max(0, (t - v - .3) / .28))))
        return V(L, x, 1740, 1.05, at((67.86, P(expr="surpreso", olhar=(.2, 0))), (68.2, PREPARA, .12), (68.36, P(**dict(BRACOS_CIMA, pulo=84, expr="surpreso", be=100, bd=100)), .14), (68.62, P(agacha=20, be=70, bd=70, expr="choro"), .1), (68.82, P(**dict(ABRACO, expr="choro" if l < 0 else "riso", curva=9, cab=8)), .16)), anda=False, vira=lambda t, d: l if t < v else -l, lagrima=lambda t, d: t > v + .3)
    a, b = mk(J, -1), mk(VD, 1)
    g = [V(L, x, 1460, .64, at((67.86, P(expr="surpreso")), (68.9 + .07 * i, dict(BRACOS_CIMA, expr="riso"))), vira=w, pulo=lambda t, d, i=i: 40 * abs(sen(t * 9 + i)) if t > T(68.95) else 0) for i, (L, x, w) in enumerate(((MAE, 120, 1), (LEO, 290, 1), (LARA, 800, -1), (CD, 965, -1)))]
    return plano("duas_casas", ceu() + g + [b, a, poeira_pe(540, 1745, v + .1, 8, 1.8), lambda cr, t, d: C.coracoes(540, 900, 7, ini=v + .35)(cr, t, d) if t > v + .35 else None, lambda cr, t, d: B.confete(cr, t, n=34, alfa=min(1, max(0, t - v - .3) * 3))], cam=(540, 1180, 1.18))


# ---------------------------------------------------------------- 18: pergunta
@pl(69.90)
def v41():
    cam = (540, 1130, 1.45)
    n = V(N, 540, 1730, 1.12, at((69.9, P(expr="serio")), (70.2, P(**dict(CINTURA, expr="serio"))), (70.62, P(bd=74, ad=12, be=46, ae=-112, dedo=(False, True), curva=-5, expr="serio")), (71.15, P(**dict(OMBROS, expr="feliz")))), fala=True)
    return plano("sala_estar", [gato_muro(1640, 260, -60, 1, 1.0), n], cam=cam, tela=[bal("Pra quem você tá\ndevendo uma desculpa?", 540, 480, (540, 660), tam=62, ini=.05)])


if __name__ == "__main__":                                                      # gera o .ep a partir do N70 (mesmas falas, novas cenas)
    from pathlib import Path
    R = Path("/mnt/project-files/fabrica/estudio/motor/roteiros"); velho = (R / "N70-quem-deve-anda-de-costas.ep").read_text()
    cab, corpo = velho.split("---\n", 1)
    cab = cab.replace("id: N70\n", "id: N70V\n").replace("saida: N70-", "saida: N70V-").replace("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo").replace("energia: firme", "energia: nao")
    falas = [l for l in corpo.splitlines() if l.strip() and not l.strip().startswith(">")]
    fr = json.loads(Path("/mnt/project-files/producao/N70/tempos.json").read_text()); tot = fr["total"]; cs = [f["corte"] for f in fr["frases"]]; out = []
    bib = {p.stem for p in Path("/mnt/project-files/som/biblioteca").glob("*.mp3")}
    for i, f in enumerate(falas):
        a, b = cs[i], cs[i + 1] if i + 1 < len(cs) else tot; out.append(f)
        for ini, nome, sons in [p for p in PLANOS if a - .02 <= p[0] < b - .02]:
            ss = []
            for s in sons:
                import re
                m = re.match(r"(\w+):(-\d+)@([\d.]+)(~[\d.]+)?", s)
                if m[1] in bib: ss.append(f"{m[1]}:{m[2]}@{max(0, (float(m[3]) - a) / (b - a)):.3f}{m[4] or ''}")
            out.append(f"  >@{max(0, (ini - a) / (b - a)):.4f} encena vivo70.{nome}" + (" som=" + ",".join(ss) if ss else ""))
    (R / "N70V-quem-deve-anda-de-costas-vivo.ep").write_text(cab + "---\n" + "\n".join(out) + "\n"); print(len(PLANOS), "planos")
