"""N70 versao 3: 'Quem deve anda de costas' com lugares, objetos e acoes feitos so para esta historia.
Cada plano = uma ideia, em cadeia (causa -> efeito -> reacao). Tempos no relogio do VIDEO. Ferramentas em palco.py, lugares em cen70.py."""
from palco import *
import palco as PA, cen70 as S, vivo70 as Z
from cen70 import H, JV, VL
from vivo70 import J, N, LEO, VD, CD, MAE, VO, PR, LARA, PRI, RAFA, ZE, PIJ_, OURO, saco_pao, cao_corre, lesma
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N70V3-quem-deve-anda-de-costas.ep"
RUA, RUAT = cen(S.rua, "#5E5372", .72), cen(lambda c, t, d: S.rua(c, t, d, True), "#4A3558", .72)
RUAS = cen(lambda c, t, d: S.rua(c, t, d, placa=False), "#5E5372", .72)
C0 = (540, 960, 1.0)


def costas_lado(L, x0, x1, a, b, y=1700, s=1.0, dir=1, **k):
    """anda pra um lado olhando pro outro: isso e andar de costas, com a cara aparecendo."""
    k.setdefault("olhar", (.8, .1)); k.setdefault("inclina", -6)
    return V(L, ate(x0, x1, a, b), y, s, vira=-dir, **k)


# ---------------------------------------------------------------- a foto rasgada dos dois irmaos (aparece escondida, rasga e se junta no fim)
JM = dict(B.look(tipo="cacheado", cabelo="#4A3226", camisa=JV, estampa="listras_v", cor2="#FFFFFF", iris="#5B7FB0"), pele=J["pele"])
VM = dict(B.look(tipo="liso", cabelo="#4A3226", camisa=VL, oculos=True, iris="#5B7FB0"), pele=VD["pele"])
J1, V1 = dict(J, tipo="cacheado", cabelo=H("#4A3226"), bigode=None, sobr=None), dict(VD, tipo="liso", cabelo=H("#4A3226"), bigode=None, barba=None, sobr=None)      # moços
J2, V2 = dict(J, tipo="curto", cabelo=H("#9A9AA2"), bigode=H("#8E8E98"), sobr=None), dict(VD, tipo="curto", cabelo=H("#8A8A94"), bigode=H("#8E8E98"), barba=H("#A9A9B2"), sobr=None)      # grisalhos
def idade_de(ano): return 0 if ano < 1994 else 1 if ano < 2005 else 2 if ano < 2016 else 3
RG = [(0, -290), (16, -230), (-14, -170), (12, -110), (-16, -40), (14, 30), (-12, 100), (15, 170), (-10, 230), (0, 290)]


def _rasgo(cr, l):
    cr.new_path(); cr.move_to(l * 400, -290); [cr.line_to(*a) for a in RG]; cr.line_to(l * 400, 290); cr.close_path()


def foto(cr, t, lado=0, expr="riso"):
    """polaroid 440x540 centrada em (0,0). lado -1 = metade do Jorge, 1 = metade do Valdir, 0 = inteira."""
    cr.save()
    if lado: _rasgo(cr, lado); cr.clip()
    rrect(cr, -220, -270, 440, 540, 14, H("#FFFDF4"), lw=9)
    cr.save(); cr.new_path(); cr.rectangle(-190, -240, 380, 380); cr.clip(); cr.set_source_rgb(*H("#F6D79A")); cr.paint()
    ellipse(cr, 0, 190, 330, 130, H("#A9C77A"), lw=6); circ(cr, 0, -180, 40, H("#FFF3C0"), stroke=False)
    B._boneco(cr, -92, 262, .66, .6, JM, expr=expr, bd=62, ad=-10, be=8, sombra=False, semente=1.0); B._boneco(cr, 92, 262, .66, .6, VM, expr=expr, be=62, ae=-10, bd=8, sombra=False, semente=2.0)
    cr.save(); cr.translate(0, 142); cr.scale(.52, .52); desenha_fusca(cr, 0, "#4FA3E3"); cr.restore(); cr.set_source_rgba(.85, .55, .22, .14); cr.paint(); cr.restore()
    cr.new_path(); cr.rectangle(-190, -240, 380, 380); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke(); texto(cr, "1986", 0, 218, 58, H("#6A4A3A")); cr.restore()
    if lado:
        cr.save(); _rasgo(cr, lado); cr.clip(); cr.new_path(); [cr.line_to(*a) for a in [(0, -272)] + RG[1:-1] + [(0, 272)]]
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(28); cr.stroke_preserve(); cr.restore(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()


# ==================================================================== 1. Na minha rua, quem deve um pedido de desculpa anda de costas
def espelhinho(pele, iris, sobr, cor="#F2B632"):
    """espelho de mao: da pra ver o olho de quem anda de costas."""
    def f(cr, hx, hy):
        cr.save(); cr.translate(hx, hy); cr.rotate(.16); rrect(cr, -13, -70, 26, 96, 12, H(cor), lw=7); circ(cr, 0, -128, 78, H(cor), lw=8)
        cr.save(); cr.new_path(); cr.arc(0, -128, 60, 0, 6.3); cr.clip(); cr.set_source_rgb(*pele); cr.paint(); T_ = B.K.get("tg", 0); q = .5 * sen(T_ * 5)
        circ(cr, 2, -122, 36, (1, 1, 1), lw=6); circ(cr, 2 + 10 * q, -122, 21, iris, lw=4); circ(cr, 2 + 10 * q, -122, 12, (.1, .07, .1), stroke=False); circ(cr, 10 + 10 * q, -130, 6, (1, 1, 1), stroke=False)
        cr.new_path(); cr.move_to(-34, -166); cr.curve_to(-14, -182, 20, -180, 38, -162); cr.set_source_rgb(*sobr); cr.set_line_width(13); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()
        cr.new_path(); cr.arc(0, -128, 60, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke(); cr.restore(); circ(cr, hx, hy, 29, pele, lw=7)
    return f


@pl(0.000, "passos:-27@0.06~0.5", "ov_sopro:-34@0.02")
def chega():                                                                   # a nuca vem vindo pra cima da camera
    k = lambda t: min(1, t / .8)
    a = V(J, lambda t, d: 500 - 64 * k(t), lambda t, d: 1640 + 380 * k(t), lambda t, d: 1.02 + .80 * k(t), P(bd=104, ad=62, be=16, ae=-14), costas=True, fundo_z=True, cad=2.4, mao_d=espelhinho(J["pele"], J["iris"], (.93, .92, .9)))
    v = [V(MAE, 216, 1500, .66, at((0, P(expr="feliz")), (.12, SUSTO2, .14)), vira=1, olhar=(.7, .2)), V(LARA, 905, 1500, .70, at((0, P(expr="feliz")), (.26, APONTA, .16)), vira=-1, olhar=(.7, .1), expr="riso")]
    return plano(RUAS, v + [a], cam=(540, 1010, 1.10))


@pl(0.830, "risco_caneta:-26@0.89~0.9", "carimbo:-20@1.86", "impacto:-30@1.86", clima="dentro", cortes=[(2.02, (540, 1085, 1.62))])
def bilhete():                                                                 # a divida escrita a mao leva um carimbo
    ls = ((.84, "EU DEVO", -212, 110, .34), (1.20, "um pedido de", -65, 74, .34), (1.43, "desculpa", 66, 118, .32))
    def f(cr, t, d):
        h = T(1.86); u = t - h; cr.save(); cr.translate(540, 860 + (16 * math.exp(-u * 12) if u > 0 else 0)); cr.rotate(-.05); rrect(cr, -330 + 18, -400 + 24, 660, 800, 20, (.3, .1, .2), stroke=False, alfa=.25); rrect(cr, -330, -400, 660, 800, 20, H("#FFFBEA"), lw=11)
        for i in range(7): linha(cr, [(-290, -190 + i * 86), (290, -190 + i * 86)], H("#BFD4EA"), 5)
        linha(cr, [(-235, -390), (-235, 390)], H("#F0A0A0"), 6); [circ(cr, -270 + i * 108, -352, 15, H("#E8A62C"), lw=6) for i in range(6)]
        px, py = 200, 40
        for a, tx, yy, tm, du in ls:
            q = min(1, max(0, (t - T(a)) / du))
            if q > 0:
                cr.save(); cr.new_path(); cr.rectangle(-220, yy - 100, 520 * q, 150); cr.clip(); texto(cr, tx, 25, yy, tm, B.LINHA if yy < -200 else H("#3A62B0")); cr.restore()
                if q < 1: px, py = -205 + 490 * q, yy - 30 + 26 * sen(t * 60)
                else: px, py = 285, yy
        if u >= 0:
            cr.save(); cr.translate(30, 240); cr.rotate(-.13); c = H("#D6312B"); rrect(cr, -250, -76, 500, 152, 22, c, stroke=False, alfa=.10); cr.new_path(); B.rrect_path(cr, -250, -76, 500, 152, 22); cr.set_source_rgb(*c); cr.set_line_width(15); cr.stroke(); texto(cr, "NÃO PAGO", 0, 32, 88, c); cr.restore()
        if t < T(1.77):                                                        # a mao que escreve
            s = max(0, (t - T(1.68)) / .12); cr.save(); cr.translate(px + 900 * s, py + 500 * s); cr.rotate(.62); rrect(cr, -17, -330, 34, 270, 8, H("#F2A03D"), lw=8); poly(cr, [(-17, -62), (17, -62), (0, 0)], H("#F6D9A8"), lw=8); poly(cr, [(-6, -20), (6, -20), (0, 0)], B.LINHA, lw=3); cr.restore()
            braco_entra(cr, 760 + 900 * s, 900 + 500 * s, px + 112 + 900 * s, py - 150 + 500 * s, J["camisa"], J["pele"], 128, .55)
        cr.restore()
        k = min(1, max(0, (t - T(1.68)) / .23)); q = 1 - k ** 2.4 if u < 0 else 2.6 * max(0, u - .07); y = 1160 - 620 * q
        if t > T(1.68) and q < 2.2:
            cr.save(); cr.translate(575 + 860 * q, y); cr.rotate(.30 * min(1, q)); B._tubo(cr, [(700, -760), (0, -200)], 170, H("#3E7F63")); circ(cr, 0, -200, 100, H("#E2A074"), lw=10); rrect(cr, -36, -180, 72, 130, 22, H("#8A5A34"), lw=10); rrect(cr, -220, -76, 440, 80, 18, H("#6A4226"), lw=10); cr.restore()
    return plano(raios("#F7C948", "#FFE08A"), [f, riscos(560, 1100, T(1.86), .3, 14, 330, 520, (1, 1, 1), 20)], cam=C0)


@pl(2.530, "passos:-24@2.56~0.45")
def trilho():                                                                  # so os pes, no caminho que ele gastou
    a = costas_lado(J, 380, 640, 2.45, 3.04, 1705, 1.15)
    return plano(cen(S.pes, "#6B9A8C", .8), [a] + [poeira_pe(400 + 120 * i, 1712, .04 + .22 * i, 8, 1.5) for i in range(3)], cam=(560, 1575, 2.75))


@pl(2.827, "passos:-28@2.85~0.7", "pombo:-34@2.97~0.5")
def rua_toda():                                                                # a rua inteira ja sabe: abre caminho
    a = costas_lado(J, 330, 760, 2.95, 4.0, 1735, 1.04, expr="feliz", pose=at((2.827, P(bd=20)), (3.00, P(bd=132, ad=20), .16), (3.25, P(bd=132, ad=48), .12), (3.45, P(bd=132, ad=18), .12)))
    m = V(MAE, lambda t, d: 330 - 175 * ek(t, 2.87, 3.15), 1530, .70, at((2.827, P(expr="feliz")), (2.87, SUSTO2, .14), (3.29, P(bd=110, ad=20, expr="riso"), .18)), vira=1, olhar=(.7, .3), anda=False)
    l = V(LEO, lambda t, d: 800 + 130 * ek(t, 3.10, 3.38), 1540, .76, at((2.827, P(expr="feliz")), (3.10, SUSTO, .12), (3.6, P(expr="riso", be=70, ae=70, bd=70, ad=70), .16)), vira=-1, olhar=(.7, .2), anda=False)
    def jan(cr, t, i, x, y): V(VO if i == 1 else VD, x, y + 300, .56, P(expr="serio" if i == 2 else "feliz"), vira=1 if i == 1 else -1, sombra=False).desenhar(cr, t, 1) if (x < 350 or 700 < x < 760) else None
    return plano(cen(lambda c, t, d: S.rua(c, t, d, gente=jan), "#5E5372", .72), [m, l, pombo(600, 1810, 1.1, foge=.22), a], cam=(540, 1085, 1.06))


# ==================================================================== 2. O seu Jorge anda de costas faz quarenta anos
@pl(3.820, "porta_abre:-28@3.79", "passos:-26@3.85~0.35", "ov_pisca:-30@4.15", cortes=[(4.12, (722, 1150, 1.50))])
def sai_de_casa():                                                             # quem e ele: sai pela porta 27, de costas, e para do lado do nome dele
    a = V(J, ate(270, 610, 3.73, 4.12), 1740, 1.08, at((3.779, P(bd=18, expr="feliz", olhar=(.8, .1))), (4.12, P(bd=136, ad=14, expr="riso", olhar=(.1, 0), cab=-5), .12), (4.26, P(bd=136, ad=46, expr="riso", olhar=(.1, 0), cab=3), .10), (4.40, P(bd=136, ad=14, expr="riso", olhar=(.1, 0), cab=-4), .10)), vira=-1, idle=.3, inclina=lambda t, d: -6 * (1 - k01(t, 4.05, 4.15)))
    return plano(cen(S.frente27, "#4E6E60", .74), [lambda cr, t, d: S.correio(cr, 935, 1650), a], cam=(560, 1160, 1.12))


@pl(4.599, "passos:-27@4.61~0.25", "ov_sopro:-28@4.76", "chinelo:-28@5.05", "passos:-27@5.09~0.2")
def passa_gato():                                                              # 40 anos de pratica: passa por cima do gato dormindo sem olhar
    t0, t1 = 4.74, 5.05; pu = lambda t, d: 190 * sen(k01(t, t0, t1) * 3.1416) if T(t0) < t < T(t1) else 0
    a = costas_lado(J, 120, 860, 4.46, 5.34, 1745, 1.08, expr="feliz", pulo=pu, amassa=lambda t, d: -.07 * math.exp(-max(0, t - T(t1)) * 9) if t > T(t1) else 0, pose=at((4.599, P()), (4.68, P(agacha=18, be=-10, bd=-10), .1), (4.76, P(be=104, bd=104, ae=10, ad=10), .1), (5.07, P(be=30, bd=30, expr="riso"), .14)))
    def g(cr, t, d):
        cr.save(); cr.translate(560, 1690); ellipse(cr, 8, 62, 190, 18, (.1, .04, .2), stroke=False, alfa=.25); cr.scale(.80, .80); S.gato(cr, t + 2, "dorme"); cr.restore()
        for i in range(3): k = (t * .9 + i / 3) % 1; cr.save(); cr.translate(430 - 60 * k, 1590 - 150 * k); cr.rotate(-.2); texto(cr, "Z", 0, 0, 34 + 34 * k, (1, 1, 1), contorno=B.LINHA, lw=9); cr.restore()
    return plano(RUAS, [g, a, poeira_pe(660, 1750, T(t1), 7, 1.4)], cam=(540, 1180, 1.20))


@pl(5.285, "pagina:-25@5.285", "pagina:-25@5.67", "pagina:-25@6.08", "brilho:-33@5.67~0.4", "brilho:-33@6.08~0.4", clima="dentro")
def quarenta():                                                                # mesmo passo, 40 anos: o cabelo e que vai embora
    j1, j2 = JM, J2
    fs = [(T(5.285), "1986", j1, raios("#F2879B", "#F9B5C0"), "riso"), (T(5.67), "2006", j2, raios("#6BC2B4", "#A5DED4"), "serio"), (T(6.08), "2026", J, raios("#8E7CC9", "#B8ABE2"), "triste")]
    def f(cr, t, d):
        i = len([q for q in fs if t >= q[0] - 1e-6]) - 1; a, ano, L, fu, e = fs[i]; u = t - a; fu(cr, t, d); m = .24 * math.exp(-u * 12) * math.cos(u * 26); pop_ = 1 if not i else 1
        cr.save(); cr.translate(540, 400); cr.scale(1 + m, 1 - m); texto(cr, ano, 0, 80, 290, (1, 1, 1), contorno=B.LINHA, lw=30); cr.restore()
        ellipse(cr, 540, 1700, 330, 44, (1, 1, 1), stroke=False, alfa=.35)
        V(L, 540, 1690, 1.46 if i else 1.66, P(expr=e, amassa=-m * .5, inclina=-5, olhar=(.6, 0)), vira=-1, andar=lambda t, d: -t * 1.9 - .01, anda=False).desenhar(cr, t, d)
        if i: estouro(540, 830, a, .42, 330)(cr, t, d)
        if i: C_ = fs[i - 1][2]["cabelo"] if i == 1 else fs[1][2]["cabelo"]; papelada(540, 700, a, 16, 620, ["#%02x%02x%02x" % tuple(int(v * 255) for v in C_)], 26, .5)(cr, t, d)
    return plano(None, [f], cam=C0)


# ==================================================================== 3. Ele vai na padaria de costas, sobe a escada de costas, danca de costas
@pl(6.500, "campainha:-30@6.56~0.5", "ov_sopro:-28@7.03", "papel_amassa:-25@7.25", clima="dentro", cortes=[(6.99, (596, 1150, 1.42))])
def padaria():                                                                 # o pao voa e ele pega sem olhar
    a = costas_lado(J, 20, 330, 6.42, 6.96, 1770, 1.12, expr="feliz", mao_e=None, pose=at((6.5, P()), (6.98, P(be=96, ae=4, curva=-6)), (7.25, P(be=78, ae=6, curva=2, expr="riso"), .1), dur=.18))
    c = V(CD, 850, 1490, 1.0, at((6.5, P(expr="feliz", bd=20)), (7.0, P(be=-20, bd=60, ad=-90, curva=8, expr="serio"), .2), (7.01, P(bd=120, ad=-10, be=20, curva=-9, expr="riso"), .1), (7.30, P(expr="riso", be=70, bd=70, ae=-100, ad=-100, frente=(True, True)), .16)), vira=-1, olhar=(.8, .1), sombra=False)
    def pao(cr, t, d):
        k = k01(t, 7.03, 7.25); x, y = 654 + 6 * k, 1010 + (1290 - 1010) * k - 1150 * k * (1 - k); r = -6.3 * k
        if t < T(6.83): return
        if t < T(7.03): x, y, r = 654, 1040, 0
        if k >= 1: x, y, r = a.pos(t, d)[0] + 330, 1300 + 24 * math.exp(-(t - T(7.25)) * 9) * math.cos((t - T(7.25)) * 26), .06 * sen(t * 9)
        cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(1.0, 1.0); saco_pao(cr, t); cr.restore()
    return plano(cen(S.padaria, "#8A5A46", .74), [c, cen(S.balcao, "#6A3E36", .9), a, pao, riscos(660, 1270, T(7.25), .24, 9, 120, 230)], cam=(540, 1120, 1.12))


@pl(7.365, "campainha:-28@7.38~0.4", "passos:-26@7.41~0.6")
def sai_padaria():                                                             # sai da padaria do mesmo jeito que entrou: de costas, dando tchau
    def cida(cr, t, x, y): V(CD, x - 40, y + 60, .92, at((7.365, P(bd=128, ad=10, expr="riso")), (7.50, P(bd=128, ad=44, expr="riso"), .12), (7.75, P(bd=128, ad=10, expr="riso"), .12), (8.00, P(bd=128, ad=44, expr="riso"), .12)), vira=1, olhar=(.6, .1), sombra=False, sem=2.0).desenhar(cr, t, 1)
    a = costas_lado(J, 330, 720, 7.32, 8.36, 1750, 1.12, expr="riso", pose=at((7.365, P(bd=40, ad=50, be=110, ae=20, frente=(False, True))), (7.47, P(bd=40, ad=50, be=118, ae=50, frente=(False, True)), .13), (7.69, P(bd=40, ad=50, be=118, ae=10, frente=(False, True)), .13), (7.93, P(bd=40, ad=50, be=118, ae=50, frente=(False, True)), .13)))
    def pao(cr, t, d): X_, Y_ = mao(cr, 1); cr.save(); cr.translate(X_ - 8, Y_ - 44); cr.rotate(-.10 + .05 * sen(t * 14)); saco_pao(cr, t); cr.restore(); circ(cr, X_, Y_ + 6, 27, J["pele"], lw=7)
    return plano(cen(lambda c, t, d: S.frente_padaria(c, t, d, cida), "#7A5040", .76), [a, pao], cam=(500, 1120, 1.10))


@pl(8.242, "passos:-26@8.31~0.9", "vaso:-34@9.08", "toc_balao:-30@9.23", "toc_balao:-28@9.47", "boing:-32@9.84", cortes=[(8.98, (590, 1050, 2.7)), (9.23, (800, 1350, 1.55))])
def escada():                                                                  # ele nem percebe o vaso; o Nino salva
    n = 5; t0, du = 8.31, .26
    def deg(t): u = max(0, (t - T(t0)) / du); return (min(n, int(u)), min(1, (u - int(u)) * 1.5)) if u < n else (n, 0)
    def xs(t, d): i, k = deg(t); return 805 - (i + ease(k) * (i < n)) * 88
    def ys(t, d): i, k = deg(t); return 1500 - (i + ease(k) * (i < n)) * 124 - (54 * sen(k * math.pi) if i < n else 0)
    a = V(J, xs, ys, .78, anda=False, vira=1, expr="feliz", olhar=(.8, .3), be=lambda t, d: 40 + 24 * sen(t * 24), bd=lambda t, d: 40 + 24 * sen(t * 24 + 2.4), curva=lambda t, d: 5 * sen(t * 12), pernas_x=lambda t, d: (-14 - 30 * sen(deg(t)[1] * math.pi), 12 + 34 * sen(deg(t)[1] * math.pi)))
    pt = ((9.12, 588, 1096, 0), (9.23, 690, 1216, 1.6), (9.47, 782, 1340, 3.3), (9.67, 862, 1450, 5.0), (9.86, 915, 1520, 6.28))
    def vz(cr, t, d):
        if t < T(9.08): return S.vaso(cr, 588, 1096, .72, 0)
        if t < T(9.12): return S.vaso(cr, 588 + 10 * k01(t, 9.08, 9.12), 1096, .72, .25 * k01(t, 9.08, 9.12))
        for p, q in zip(pt, pt[1:]):
            if t < T(q[0]): k = k01(t, p[0], q[0]); return S.vaso(cr, p[1] + (q[1] - p[1]) * k, p[2] + (q[2] - p[2]) * k - 250 * k * (1 - k), .72, p[3] + (q[3] - p[3]) * k)
        S.vaso(cr, 915, 1520 + 18 * math.exp(-(t - T(9.86)) * 9) * math.cos((t - T(9.86)) * 24), .72, 0)
    hv = [alcance(N, .98, l * 44, -204, l, -1, 20) for l in (-1, 1)]                                                            # as duas maos no vaso
    nn = V(N, lambda t, d: 985 - 70 * ek(t, 9.23, 9.9), 1735, .98, at((8.242, P(expr="surpreso", olhar=(.2, -.8))), (9.5, dict(PREPARA, expr="medo")), (9.40, P(be=70, bd=70, ae=-40, ad=-40, frente=(True, True), expr="medo", olhar=(0, -.8), curva=-6), .14), (9.81, P(be=hv[0][0], ae=hv[0][1], bd=hv[1][0], ad=hv[1][1], frente=(True, True), agacha=20, expr="riso"), .08)), vira=-1, anda=False)
    fs = [riscos(p[1], p[2] + 30, T(p[0]), .16, 6, 20, 90, lw=9) for p in pt[1:4]]
    maos = lambda cr, t, d: [circ(cr, 915 + l * 46, 1531, 27, N["pele"], lw=7) for l in (-1, 1)] and None if t > T(9.93) else None
    return plano(cen(S.escadaria, "#6E4A62", .78), [a, nn, vz, maos] + fs, cam=(652, 1130, 1.08), livre=True)


@pl(10.046, "disco_risca:-32@10.08~0.4", "palmas:-28@10.67~0.7", "festa_amb:-36@10.18~1.0", "assobio_mao:-34@10.97~0.3", clima="dentro", cortes=[(10.63, None)])
def baile():                                                                   # moonwalk: o unico passo que ja nasceu de costas
    b = lambda t: t * 13.2; pose_ = T(10.99)
    a = V(J, lambda t, d: 648 - 200 * k01(t, 9.96, 10.64) if t < T(10.63) else 540, 1690, lambda t, d: 1.2 if t < T(10.63) else 1.08, anda=False, idle=0, expr="riso", vira=lambda t, d: 1 if t < T(10.63) or t > pose_ else (1 if int(b(t) / 3.1416) % 2 else -1),
          be=lambda t, d: 40 if t > pose_ else 95 + 62 * sen(b(t)), bd=lambda t, d: 152 if t > pose_ else 95 - 62 * sen(b(t)), ae=lambda t, d: -110 if t > pose_ else 30, ad=lambda t, d: 0 if t > pose_ else 30, dedo=lambda t, d: (False, t > pose_), quadril=lambda t, d: 24 if t > pose_ else 30 * sen(b(t)), curva=lambda t, d: -8 if t > pose_ else -11 * sen(b(t)),
          agacha=lambda t, d: 24 * abs(sen(b(t))) if t < pose_ else 0, costas=lambda t, d: T(10.71) < t < T(10.84), cab=lambda t, d: 9 * sen(b(t)) if t < pose_ else 6, pernas_x=lambda t, d: (-60 * max(0, sen(b(t) * .8)), 60 * max(0, -sen(b(t) * .8))) if t < pose_ else (-30, 26))
    g = [V(L, x, 1535 if i < 2 else 1772, .78 if i < 2 else .84, idle=0, expr="riso", vira=v, be=lambda t, d: 62 + 16 * sen(b(t) * 1.5), bd=lambda t, d: 62 + 16 * sen(b(t) * 1.5), ae=-98, ad=-98, frente=(True, True), pulo=lambda t, d, i=i: 30 * abs(sen(b(t) / 2 + i))) for i, (L, x, v) in enumerate(((VO, 158, 1), (CD, 922, -1), (LARA, 186, 1), (PRI, 894, -1)))]
    st = [lambda cr, t, d: [linha(cr, [(610 + 60 * i + 200 * (1 - k01(t, 9.96, 10.64)), 1650 + i * 16), (740 + 80 * i + 200 * (1 - k01(t, 9.96, 10.64)), 1650 + i * 16)], (1, 1, 1), 9, .7) for i in range(3)] and None if t < T(10.63) else None]
    return plano(cen(S.baile, "#3A1E63", .8), [lambda cr, t, d: [q.desenhar(cr, t, d) for q in g[:2]] and None if t > T(10.62) else None] + st + [a] + [lambda cr, t, d: [q.desenhar(cr, t, d) for q in g[2:]] and None if t > T(10.62) else None] + [pisca([(370, 1560), (690, 1610), (480, 1660), (610, 1500)], 0, .3, 40), estouro(700, 1010, pose_, .4, 200), papelada(540, 1100, pose_, 30, 1300, leque=2.2)], cam=lambda t, d: (560, 1625, 2.9) if t < T(10.63) else (540, 1080, 1.06))


# ==================================================================== 4. Ninguem sabe pra quem ele deve. Ele fala que esqueceu
@pl(11.310, "cochicho:-26@11.35~0.6", "passos:-32@11.46~0.6", "ov_pisca:-34@12.09")
def varal():                                                                   # a sombra dele passa no lencol e a fofoca para
    jj = costas_lado(J, 60, 1120, 11.31, 12.36, 1600, 1.12)
    m = V(MAE, 284, 1800, 1.10, at((11.291, P(**dict(SUSSURRA, expr="serio"))), (11.99, P(expr="surpreso", pulo=14, be=26, bd=26), .1), (12.16, P(expr="neutro", be=30, bd=30, ae=-120, ad=-120, olhar=(-.2, -.9)), .12)), vira=1, olhar=(.9, 0))
    c = V(CD, 776, 1800, 1.08, at((11.291, P(expr="surpreso", curva=9, cab=-8)), (11.53, P(expr="surpreso", be=104, bd=104, ae=-148, ad=-148, frente=(True, True), alcance=1.15), .14), (12.04, P(expr="surpreso", pulo=14), .1), (12.18, P(expr="riso", be=26, bd=26, olhar=(-.3, -.9)), .12)), vira=-1, olhar=(.9, 0))
    return plano(cen(S.quintal, "#5E8A5A", .74), [cen(S.lencois(lambda cr, t, d: jj.desenhar(cr, t, d)), "#6A5E80", .85), borboleta(560, 700), m, c, lambda cr, t, d: notas(700, 1000, 2, "#FFFFFF", 160, 200)(cr, t, d) if t > T(12.20) else None], cam=(530, 1240, 1.20))


@pl(12.313, "toc_balao:-26@12.33", "toc_balao:-26@12.43", "toc_balao:-26@12.54", "toc_balao:-26@12.73")
def janelas():                                                                 # pra quem? ninguem na rua sabe
    q = [(VO, "#8E7CC9", "#F2C230"), (ZE, "#3FAE7C", "#FFE9B8"), (PR, "#E2553F", "#CFEAF5"), (RAFA, "#2E8BE0", "#F9B5C0")]
    def f(cr, t, d):
        cr.set_source_rgb(*H("#E9A07A")); cr.paint()
        for j in range(16):
            for i in range(7): rrect(cr, -150 + i * 210 + 105 * (j % 2), -40 + j * 124, 200, 114, 8, H("#E39470" if (i + j) % 3 else "#D98660"), stroke=False)
        for i, (L, cx, fu) in enumerate(q):
            x, y, w, h = 110 + 480 * (i % 2), 330 + 520 * (i // 2), 380, 440; a = T(12.33 + .16 * i); e = B.pop(t, a, .2); ok = t >= a
            rrect(cr, x - 22, y - 22, w + 44, h + 44, 12, (1, 1, 1), lw=11); cr.save(); cr.rectangle(x, y, w, h); cr.clip(); cr.set_source_rgb(*H(fu)); cr.paint()
            s = 1.02 if L["adulto"] else 1.22; yb = y + h + (300 if L["adulto"] else 210) * s + 330 * (1 - min(1, e)); V(L, x + w / 2, yb, s, dict(OMBROS, expr=("vergonha", "surpreso", "serio", "surpreso")[i], cab=9 if i % 2 else -9), sombra=False, olhar=((.6, -.3) if i % 2 == 0 else (-.6, -.3)), idle=.8).desenhar(cr, t, d); cr.restore()
            cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke()
            for l in (-1, 1): poly(cr, [(x + (w if l > 0 else 0), y - 6), (x + (w if l > 0 else 0) + l * 44, y + 26), (x + (w if l > 0 else 0) + l * 44, y + h - 20), (x + (w if l > 0 else 0), y + h + 6)], H(cx), lw=9)
            rrect(cr, x - 36, y + h + 6, w + 72, 34, 8, (1, 1, 1), lw=9)
        for i in range(4):
            a = T(12.33 + .16 * i); e = B.pop(t, a + .05, .2)
            if t >= a + .05: cr.save(); cr.translate(110 + 480 * (i % 2) + (350 if i % 2 == 0 else 30), 330 + 520 * (i // 2) + 40 + 8 * sen(t * 8 + i)); cr.rotate(.18 * (1 if i % 2 == 0 else -1)); cr.scale(e, e); texto(cr, "?", 0, 60, 210, H("#FFD84D"), contorno=B.LINHA, lw=26); cr.restore()
    return plano(None, [f], cam=C0)


@pl(13.259, "orbe:-32@13.33~0.4", clima="dentro")
def retratos():                                                                # ele diz que esqueceu, mas falta um retrato na parede
    a = V(J, 540, 1810, 1.16, at((13.259, P(expr="serio")), (13.30, P(**dict(COCA, expr="pensativo", olhar=(.7, -.6))), .14), (13.61, P(**dict(OMBROS, expr="vergonha", olhar=(-.9, .2), cab=-7)), .14)), idle=.4)
    def suor(cr, t, d):
        k = k01(t, 13.56, 13.77)
        if k > 0: X_, Y_ = 705, 1000 + 120 * k; cr.new_path(); cr.move_to(X_, Y_ - 34); cr.curve_to(X_ + 26, Y_, X_ + 20, Y_ + 26, X_, Y_ + 26); cr.curve_to(X_ - 20, Y_ + 26, X_ - 26, Y_, X_, Y_ - 34); B.fill_stroke(cr, H("#9AD4F5"), lw=7)
    return plano(cen(S.retratos, "#6E2E42", .8), [a, suor], cam=(540, 1010, 1.03), livre=True)


@pl(13.725, "gaveta_fecha:-20@13.98", "plic:-18@14.17", clima="dentro")
def esconde(): return plano(cen(S.gaveta(foto, T(13.84), ponta=T(14.18)), "#3A1E1E", .95), [riscos(540, 1040, T(13.98), .2, 10, 300, 470, lw=12), riscos(700, 690, T(14.18), .16, 8, 60, 190, lw=12)], cam=C0)


# ==================================================================== 5. Ontem eu levantei da cama, e bati na parede. Eu tava andando de costas
def despertador_(cr, x, y, s, t, toca, soco):
    cr.save(); cr.translate(x + (9 * sen(t * 95) if toca else 0), y); cr.scale(s * (1 + soco * .5), s * (1 - soco)); cr.rotate(.07 * sen(t * 70) if toca else 0)
    for l in (-1, 1): linha(cr, [(l * 70, 90), (l * 110, 165)], B.LINHA, 34); linha(cr, [(l * 70, 90), (l * 110, 165)], H("#C9CED8"), 20); cr.save(); cr.rotate(l * .62); cr.new_path(); cr.arc(0, -165, 62, math.pi, 0); cr.close_path(); B.fill_stroke(cr, H("#F2C230"), lw=10); cr.restore()
    linha(cr, [(0, -150), (26 * sen(t * 95) if toca else 0, -218)], B.LINHA, 14); circ(cr, 26 * sen(t * 95) if toca else 0, -222, 17, H("#C9CED8"), lw=7)
    circ(cr, 0, 0, 160, H("#E2553F"), lw=11); circ(cr, 0, 0, 124, (1, 1, 1), lw=8); [circ(cr, 98 * math.cos(i * .5236), 98 * sen(i * .5236), 7, B.LINHA, stroke=False) for i in range(12)]
    linha(cr, [(0, 0), (0, 58)], B.LINHA, 14); linha(cr, [(0, 0), (0, -84)], B.LINHA, 10); circ(cr, 0, 0, 12, H("#E2553F"), lw=5); cr.restore()


@pl(14.290, "despertador:-24@14.29~0.36", "impacto:-26@14.69", clima="dentro")
def alarme():                                                                  # tapa no despertador
    h = T(14.69)
    def f(cr, t, d):
        toca = t < h; u = t - h; soco = .30 * math.exp(-u * 8) * math.cos(u * 22) + .06 if u > 0 else 0
        rrect(cr, 160, 1150, 760, 900, 26, H("#C97B4B"), lw=11); rrect(cr, 120, 1100, 840, 78, 24, H("#E09A62"), lw=11); rrect(cr, 230, 1240, 620, 210, 16, H("#B5683C"), lw=9); circ(cr, 540, 1345, 28, H("#F2C230"), lw=8)
        despertador_(cr, 540, 860 + 60 * soco, 1.42, t, toca, soco)
        if toca:
            for l in (-1, 1):
                for i in range(3): k = (t * 5 + i / 3) % 1; cr.new_path(); cr.arc(540 + l * 180, 560, 60 + 130 * k, (-.7 if l > 0 else 3.14 - .1), (.1 if l > 0 else 3.14 + .7)); cr.set_source_rgba(1, 1, 1, .9 * (1 - k)); cr.set_line_width(13); cr.stroke()
        k = k01(t, 14.49, 14.69); y = -150 + 640 * k ** 2.2 if u < 0 else 500 + 44 * soco * 6 - 60 * ek(t, 14.81, 14.92); braco_entra(cr, 900, -300 + (y - 490) * .4, 560, y, PIJ_["camisa"], PIJ_["pele"], 170, .5)
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.5, 1.5), c.translate(-560, -700), S.quarto(c, t, d), c.restore()), "#4A5E98", .7, .10, (.7, .8, 1)), [f, riscos(540, 620, h, .28, 14, 210, 420, lw=18)], cam=C0)


PIJ = dict(PIJ_, pantufa=H("#F2A05A")); PIJD = dict(PIJ_, sapato=PIJ_["pele"], sola=PIJ_["pele"])


@pl(14.850, "chinelo:-22@14.93", "boing:-32@14.94", "passos:-28@15.02~0.4", clima="dentro")
def pantufas():                                                                # pula nas pantufas e elas saem andando sozinhas, de re
    h, s_ = T(14.93), 1.5; y = lambda t, d: 1700 if t >= h else 1700 - 620 * (1 - t / h) ** 1.2
    p0 = V(PIJD, 520, y, s_, P(), vira=-1, pe_vira=1, idle=0, sombra=False)
    p1 = V(dict(PIJ, olho_pantufa=1.5), lambda t, d: 520 + 140 * k01(t, 15.01, 15.34), 1700, s_, P(), vira=-1, idle=0, pe_vira=1, amassa=lambda t, d: -.10 * math.exp(-(t - h) * 9) * math.cos((t - h) * 26))
    def f(cr, t, d):
        if t < h: p0.desenhar(cr, t, d); [B._sapato(cr, 520 - l * 34.8 * s_, 1700 - 16 * s_, 60 * s_, PIJ, -1) for l in (1, -1)]
        else: p1.desenhar(cr, t, d)
    def cama(cr, t, d): rrect(cr, -140, 1330, 460, 260, 22, H("#E8705A"), lw=10); rrect(cr, -140, 1270, 470, 150, 40, H("#F2C230"), lw=10); [linha(cr, [(-60 + i * 110, 1290), (-60 + i * 110, 1405)], H("#D9A820"), 7) for i in range(4)]
    return plano(cen(lambda c, t, d: S.quarto(c, t, d, False), "#4A5AA0", .8), [cama, f, riscos(520, 1690, h, .2, 9, 130, 250, lw=10), poeira_pe(560, 1712, T(15.05), 8, 1.4), poeira_pe(630, 1712, T(15.16), 8, 1.4)], cam=(540, 1652, 2.3), livre=True)


def amassado(cr, x, y, s, k, corte=1424):
    """rachaduras em volta da marca do Nino na parede."""
    if k <= 0: return
    cr.save(); cr.rectangle(-300, -300, 1700, 300 + corte); cr.clip(); cr.set_line_cap(cairo.LINE_CAP_ROUND); px, py = x, y - 320 * s
    for i in range(12):
        a = i * .5236 + .2; L_ = (120 + 70 * abs(sen(i * 2.3))) * s * min(1, k * 1.4); cr.new_path(); cr.move_to(px + 130 * s * math.cos(a), py + 210 * s * sen(a))
        for j in range(1, 5): q = a + .14 * sen(i * 3 + j * 2.6); r = 130 * s + L_ * j / 4; cr.line_to(px + r * math.cos(q), py + r * 1.25 * sen(q))
        cr.set_source_rgb(*H("#3E4E86")); cr.set_line_width(8); cr.stroke()
    cr.restore()


@pl(15.338, "passos:-28@15.39~0.8", "bate_porta:-19@16.38", "impacto:-24@16.38", "rachadura:-28@16.40", clima="dentro", cortes=[(16.36, (770, 1030, 1.55)), (17.28, (806, 1130, 1.75))])
def parede():                                                                  # vai de costas ate a parede e deixa a marca dele
    h = T(16.38); PX = 806
    a = V(PIJ, lambda t, d: 540 + (PX - 540) * k01(t, 15.28, 16.38), lambda t, d: 1910 - 440 * k01(t, 15.28, 16.38) + 190 * ek(t, 17.28, 17.45), lambda t, d: 1.42 - .42 * k01(t, 15.28, 16.38) + .10 * ek(t, 17.28, 17.45),
          at((15.28, P(expr="sono", be=40, bd=40)), (15.72, P(expr="surpreso", be=60, bd=60, ae=20, ad=20, olhar=(0, .9)), .16), (16.38, P(be=100, bd=100, ae=30, ad=30, expr="medo", cab=0, olhar=(0, -.5)), .05), (16.64, P(be=100, bd=100, ae=30, ad=30, expr="tonto", cab=0), .05), (17.28, P(be=14, bd=14, ae=30, ad=30, agacha=64, expr="tonto", cab=12), .2)), fundo_z=True, cad=2.6)
    def marca(cr, t, d):
        if t > h: silhueta(lambda cr, t, d: B.boneco(cr, PX, 1470, 1.03, 0, PIJ_, be=100, bd=100, ae=30, ad=30, sombra=False, expr="medo"), "#4F64A6")(cr, t, d)
    def quadro_(cr, t, d):
        u = t - h; r = 0 if u < 0 else .62 * (1 - math.exp(-u * 5) * math.cos(u * 15)); cr.save(); cr.translate(PX, 560); cr.rotate(r); rrect(cr, -92, 0, 184, 226, 8, H("#7A4630"), lw=8); rrect(cr, -70, 22, 140, 182, 4, H("#FBE3B8"), lw=6); cr.save(); cr.rectangle(-66, 26, 132, 174); cr.clip(); B._boneco(cr, 0, 272, .34, .5, N, expr="riso", sombra=False); cr.restore(); cr.restore(); circ(cr, PX, 552, 10, H("#C9CED8"), lw=5)
    est = estrelas_tonto(lambda t, d: (a.pos(t, d)[0], a.pos(t, d)[1] - 640 * a.s(t, d) + 60 * ek(t, 17.28, 17.45)), h + .1, 9, 130, 4)
    return plano(cen(S.quarto, "#4A5AA0", .74), [quadro_, lambda cr, t, d: amassado(cr, PX, 1470, 1.0, k01(t, 16.38, 16.50)), marca, fumaca(PX, 1290, h, .30, 270, "#F3F0E6"), a, riscos(PX, 1130, h, .28, 14, 260, 480, lw=18), est, papelada(PX, 900, h, 16, 760, ("#8FB2E0", "#A9C6EE", "#7C9AD0"), 26, 1.0)], cam=(575, 1130, 1.10))


@pl(17.557, "passos:-27@17.57~1.2", "boing:-30@18.19", clima="dentro", cortes=[(17.83, (550, 1682, 2.9)), (18.18, (612, 1130, 1.85))])
def pernas():                                                                  # ele segura na cama e as pernas continuam indo
    AX = 560; a = V(PIJ, AX, 1720, 1.14, at((17.557, P(be=36, bd=92, ad=-4, curva=-13, expr="medo", olhar=(-.2, .9))), (18.14, P(be=74, ae=50, bd=92, ad=-4, curva=-13, expr="surpreso", olhar=(0, 0), cab=-6), .12)), vira=-1, anda=False, andar=lambda t, d: -t * 3.4 - .01, corre=.7, inclina=-8, idle=0, cab=0)
    hx, hy = onde(a, .3, 1)
    def cama(cr, t, d): rrect(cr, -140, 1300, hx + 140, 270, 20, H("#E8705A"), lw=9); rrect(cr, -140, 1240, hx + 130, 140, 40, H("#F2C230"), lw=9)
    def poste(cr, t, d): rrect(cr, hx - 30, 1040, 60, 660, 22, H("#E8705A"), lw=9); circ(cr, hx, 1026, 42, H("#F2C230"), lw=9); X_, Y_ = mao(cr, 1); [B._tubo(cr, [(hx - 30, Y_ - 22 + q * 21), (hx + 24, Y_ - 22 + q * 21)], 25, PIJ["pele"]) for q in range(3)]
    p = [poeira_pe(AX + 60 + 26 * (i % 2), 1728, .06 + .12 * i, 7, 1.5) for i in range(12)]
    return plano(cen(lambda c, t, d: S.quarto(c, t, d, False), "#4A5AA0", .74), [cama] + p + [a, poste], cam=(500, 1200, 1.24), livre=True)


# ==================================================================== 6. E eu sabia muito bem por que. Eu chamei o Leo de burro, na frente da sala inteira
@pl(18.770, "vassoura:-34@18.77~0.4", "orbe:-26@19.09~0.5", "ov_pisca:-30@19.38", clima="dentro", cortes=[(19.31, (572, 880, 1.52))])
def espelho():                                                                 # escova o dente e o Leo aparece no espelho
    av = T(19.09); L1 = V(LEO, 774, 1330, 1.05, P(**dict(TRISTE, expr="triste", olhar=(-.3, .1))), sombra=False, idle=.3)
    n = V(N, 455, 1490, 1.38, at((18.745, P(expr="serio", olhar=(0, 0))), (19.20, P(expr="medo", olhar=(.9, -.1), cab=5), .1)), sombra=False, idle=.4)
    def f(cr, t, d):
        rrect(cr, 120, 300, 840, 900, 60, H("#F2C230"), lw=11); cr.save(); B.rrect_path(cr, 158, 338, 764, 824, 40); cr.clip(); cr.set_source_rgb(*H("#D9F3F5")); cr.paint()
        for i in range(8): rrect(cr, 90 + i * 130, 330, 122, 122, 8, H("#C6E8EA"), stroke=False); rrect(cr, 90 + i * 130 + 65, 460, 122, 122, 8, H("#C6E8EA"), stroke=False)
        if t > av: k = min(1, (t - av) / .12); cr.push_group(); X._grad(cr, 800, 860, 40, 330, (.35, .45, .85), .55, 0); L1.desenhar(cr, t, d); g = cr.pop_group(); cr.set_source(g); cr.paint_with_alpha(k)
        n.desenhar(cr, t, d); fy = 1490 - 465 * 1.38; esc_ = 34 * sen(t * 34) if t < av + .08 else 0; yb = fy + 98
        if t < av + .10:
            B._tubo(cr, [(760 + esc_, 1330), (700 + esc_, yb + 60)], 92, N["pele"]); rrect(cr, 455 + esc_, yb - 15, 250, 30, 12, H("#2E8BE0"), lw=9); rrect(cr, 455 + esc_, yb - 40, 86, 32, 8, (1, 1, 1), lw=8); circ(cr, 694 + esc_, yb + 26, 50, N["pele"], lw=10)
        for dx, dy, r in ((-52, 2, 24), (-20, 22, 30), (22, 20, 28), (52, 0, 20), (0, 44, 18)): circ(cr, 455 + dx * (1 + .1 * sen(t * 20 + dx)), yb + dy, r, (1, 1, 1), lw=7)
        [circ(cr, 455 + dx, yb + dy, r, (1, 1, 1), stroke=False) for dx, dy, r in ((-36, 10, 20), (0, 20, 22), (34, 10, 20))]
        poly(cr, [(190, 820), (480, 338), (560, 338), (190, 960)], (1, 1, 1), stroke=False, alfa=.24); cr.restore(); cr.new_path(); B.rrect_path(cr, 158, 338, 764, 824, 40); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke()
        rrect(cr, -60, 1420, 1200, 700, 40, (1, 1, 1), lw=11); ellipse(cr, 540, 1470, 420, 44, H("#D5EEF0"), lw=9)
        for x, c in ((180, "#E2553F"), (880, "#3FAE7C")): rrect(cr, x - 46, 1290, 92, 140, 14, H(c), lw=9)
        V(N, 540, 2330, 1.75, P(cab=3 if t > av else 0), costas=True, sombra=False, idle=.5).desenhar(cr, t, d)
    return plano(cen(S.banheiro, "#6BB0A6", .8), [f], cam=C0)


@pl(19.878, "ov_pisca:-28@20.03", "coracao:-26@20.05~0.5", clima="dentro")
def culpa():                                                                   # o olho dele foge
    def ol(t): k = ek(t, 20.01, 20.09); q = ek(t, 20.27, 20.46); return (-.95 * k + .55 * q + .025 * sen(t * 47) * k, .08 * k + .30 * q + .02 * sen(t * 61) * k)
    def suor(cr, t, d):
        k = k01(t, 20.01, 20.91); Y = 330 + 760 * k * k; cr.new_path(); cr.move_to(930, Y - 92); cr.curve_to(996, Y, 978, Y + 62, 930, Y + 62); cr.curve_to(882, Y + 62, 864, Y, 930, Y - 92); B.fill_stroke(cr, H("#9AD4F5"), lw=11); ellipse(cr, 912, Y + 16, 11, 22, (1, 1, 1), stroke=False, alfa=.8)
    return plano(olhao(N, ol, abre=lambda t: 1 - .14 * k01(t, 20.01, 20.51), triste=.35, pisca=T(20.17)), [suor], cam=C0)


def cabecas(cr, t, y=1985, s=1.12, quem=(1, 0, 3, 2), pula=0):
    """a turma vista de tras, cabecas na frente da tela (profundidade)."""
    for i, q in enumerate(quem): V(pessoa(q), 60 + i * 320, y + 24 * (i % 2) - pula * abs(sen(t * 9 + i)), s, P(cab=4 * sen(t * 2 + i)), costas=True, sombra=False).desenhar(cr, t, 1)


@pl(20.913, "giz_escreve:-24@20.94~0.5", "ov_sopro:-32@21.31", clima="sepia", cortes=[(21.31, (540, 1035, 1.5))])
def quadro_negro():                                                            # lembranca: o Leo no quadro, todo orgulhoso da conta errada
    def fundo(cr, t, d): S.ESCREVE[0] = .16 + .84 * k01(t, 20.913, 21.27); S.sala(cr, t, d); S.ESCREVE[0] = 1.0
    x = lambda t, d: 330 + 420 * k01(t, 20.913, 21.27) if t < T(21.31) else 560
    a = V(LEO, x, lambda t, d: 1560 if t < T(21.31) else 1640, 1.02, P(bd=158, ad=6), costas=True, anda=False); b_ = V(LEO, 560, 1640, 1.10, at((21.31, P(expr="surpreso", be=20, bd=20)), (21.33, P(expr="riso", bd=122, ad=20, be=46, ae=-112, peito=.6, pulo=14), .14), (21.48, P(expr="riso", bd=122, ad=20, be=46, ae=-112, peito=.6), .1)))
    def leo(cr, t, d):
        q = a if t < T(21.31) else b_; q.desenhar(cr, t, d); X_, Y_ = mao(cr, 1); cr.save(); cr.translate(X_, Y_); cr.rotate(.4); rrect(cr, -9, -62, 18, 56, 5, (1, 1, 1), lw=6); cr.restore(); circ(cr, X_, Y_, 27, LEO["pele"], lw=7)
    frente_ = lambda cr, t, d: cabecas(cr, t) if t < T(21.31) else None
    return plano(cen(fundo, "#7A5A46", .78), [leo, frente_, pisca([(330, 930), (830, 860)], T(21.33), .5, 44, H("#FFF3B0"))], cam=(540, 1060, 1.10))


@pl(21.662, "grito_abafado:-30@21.71~0.3", clima="sepia")
def burro():                                                                   # a palavra sai da boca dele
    def letras(cr, t, d):
        for i, c in enumerate("BURRO"):
            k = k01(t, 21.73 + i * .045, 22.10 + i * .03)
            if k > 0: e = .18 + 1.0 * k ** 1.4; cr.save(); cr.translate(540 + (i - 2) * 186 * k ** .8, 940 - 430 * k ** .9 + 30 * sen(i * 2)); cr.rotate((i - 2) * .10 * k); cr.scale(e, e); texto(cr, c, 0, 100, 270, H("#E2553F"), contorno=B.LINHA, lw=40); cr.restore()
    return plano(bocao(N, bravo=1), [letras], cam=C0)


@pl(22.202, "pedras_caem:-24@22.22~0.6", "encaixe:-28@22.45", clima="sepia")
def atinge():                                                                  # as letras caem em cima do Leo; o giz quebra
    a = V(LEO, 540, 1640, 1.12, at((22.202, P(expr="riso", bd=122, ad=20, be=46, ae=-112)), (22.27, P(expr="surpreso", be=70, bd=70, ae=-60, ad=-60, agacha=16), .1), (22.45, P(expr="triste", be=6, bd=6, curva=6, agacha=14, cab=8, olhar=(0, .9)), .16)), idle=.3)
    def letras(cr, t, d):
        for i, (c, x, r) in enumerate((("B", 190, -.25), ("U", 372, .2), ("R", 545, -.15), ("R", 720, .3), ("O", 900, -.2))):
            q = 22.22 + .045 * i; k = k01(t, q, q + .13); alvo = 1640 - 575 if i == 2 else 1600 + 26 * (i % 2); y = -200 + (alvo + 200) * k * k; u = t - T(q + .13)
            if i == 2 and u > 0: b = min(1, u / .24); y = alvo + (1650 - alvo) * b - 720 * b * (1 - b); x += 60 * sen(3.14 * b); r += 6.283 * b          # quica na cabeca e cai completando a palavra
            cr.save(); cr.translate(x, y); cr.rotate(r); texto(cr, c, 0, 74, 220, H("#E2553F"), contorno=B.LINHA, lw=32); cr.restore()
    def giz(cr, t, d):
        u = t - T(22.40)
        for l in (-1, 1):
            if u > 0: cr.save(); cr.translate(735 + l * 70 * min(1, u * 3), min(1700, 1180 + 1900 * u * u)); cr.rotate(l * u * 9); rrect(cr, -10, -26, 20, 40, 5, (1, 1, 1), lw=6); cr.restore()
    return plano(cen(S.sala, "#7A5A46", .78), [a, letras, giz, pancada(540, 1010, T(22.40), .14, 150)] + [poeira_pe(x, 1660, T(22.32 + .045 * i), 7, 1.3) for i, x in enumerate((190, 372, 720, 900))], cam=(540, 1345, 1.14), livre=True)


@pl(22.673, "risadas_criancas:-25@22.673~1.1", clima="sepia")
def turma():                                                                   # a sala inteira rindo na cara dele
    def L_(c): return [N, pessoa(1), pessoa(0), pessoa(3), pessoa(2), pessoa(9), pessoa(4)][c]
    ps = [(300, 1500, .95), (550, 1480, .95), (800, 1500, .95), (176, 1760, 1.08), (420, 1790, 1.12), (664, 1790, 1.12), (906, 1760, 1.08)]
    g = [V((pessoa(1), pessoa(2), pessoa(5), pessoa(4), N, pessoa(8), pessoa(3))[i], x, y, s, P(be=66, bd=66, ae=-96, ad=-96, frente=(True, True), curva=6 * sen(i * 2)) if i % 3 else dict(BRACOS_CIMA, curva=5 * sen(i)), expr="riso", vira=1 if x < 540 else -1, idle=.4, pulo=lambda t, d, i=i: 40 * abs(sen(t * 9 + i * 1.3)), sombra=False) for i, (x, y, s) in enumerate(ps)]
    def ha(cr, t, d):
        for i, (x, y, r) in enumerate(((318, 575, -.14), (762, 575, .14), (540, 425, 0))):
            e = B.pop(t, .03 + .09 * i, .16); 
            if e > 0: cr.save(); cr.translate(x, y + 16 * sen(t * 16 + i * 2)); cr.rotate(r + .06 * sen(t * 18 + i)); cr.scale(e, e); texto(cr, "HA HA", 0, 40, 118, H("#FFD84D"), contorno=B.LINHA, lw=22); cr.restore()
    return plano(cen(lambda c, t, d: (S.ceu_(c, "#F3D9A8", "#E3B98A"), [S.janela(c, -60 + i * 420, 520, 300, 420) for i in range(3)], S.faixa(c, 1440, "#B97B50")), "#8A6446", .75), g + [ha], cam=(540, 1170, 1.02), livre=True)


@pl(23.115, "coracao:-26@23.17~0.6", clima="frio")
def leo_olho():                                                                # o olho do Leo: a sala rindo la dentro, e enche
    g = [V(pessoa(i), (i - 1.5) * 88, 190 + 14 * (i % 2), .40, P(expr="riso", be=60, bd=60, ae=-90, ad=-90, frente=(True, True)), sombra=False, idle=.3, pulo=lambda t, d, i=i: 16 * abs(sen(t * 10 + i))) for i in range(1, 4)]
    def r(cr, t): cr.set_source_rgb(*H("#F0D2A0")); cr.paint(); ret = B.ret; ret(cr, -200, 90, 400, 200, H("#C98B5A")); [q.desenhar(cr, t, 1) for q in g]
    return plano(olhao(LEO, lambda t: (.02, .10), abre=.95, triste=.7, reflexo=r, lagrima=.5), [], cam=C0)


# ==================================================================== 7. Tentei disfarcar. Fui pra escola de re. Entrei na sala errada. Duas vezes
def _cara_papel(cr, L, hrx=130, hry=117, t=0, **k):
    """a cara desenhada de giz de cera, colada na nuca."""
    s_ = L.get("solta", 0.0); cr.save(); cr.translate(0, -hry * .80); cr.rotate(s_); cr.translate(0, hry * .80); cr.rotate(-.04)
    rrect(cr, -92, -96, 184, 196, 6, H("#FFFDF4"), lw=7)
    for l in (-1, 1): cr.save(); cr.translate(l * 84, -92); cr.rotate(l * .7); rrect(cr, -30, -10, 60, 20, 2, H("#CFE6F8"), lw=4, alfa=.95); cr.restore()
    for l in (-1, 1): circ(cr, l * 36, -22, 19, (1, 1, 1), lw=7); circ(cr, l * 36 + 3, -20, 8, B.LINHA, stroke=False); cr.new_path(); cr.move_to(l * 20, -58); cr.curve_to(l * 30, -68, l * 46, -66, l * 56, -56); cr.set_source_rgb(*H("#5A3A2C")); cr.set_line_width(8); cr.stroke()
    cr.new_path(); cr.move_to(-46, 26); cr.curve_to(-26, 74, 26, 74, 46, 26); cr.close_path(); B.fill_stroke(cr, H("#E2553F"), lw=7); rrect(cr, -30, 27, 60, 13, 4, (1, 1, 1), stroke=False)
    for l in (-1, 1): circ(cr, l * 64, 16, 14, H("#F9B5C0"), stroke=False)
    cr.restore()


B.EXTRAS["cara_papel"] = {"nuca": _cara_papel}
NM = dict(N, extras=tuple(N.get("extras", ())) + ("cara_papel",))


@pl(23.740, "fita_adesiva:-22@23.91~0.4", clima="dentro")
def disfarce():                                                                # cola uma cara de papel na propria nuca
    s = 1.9; Y0 = 1960; hy = Y0 - 465 * s; al = lambda x, y: [alcance(N, s, l * x, y - Y0, l, 1, 0) for l in (-1, 1)]
    q0, q1 = al(190, hy + 400), al(196, hy + 34); po = lambda q: P(be=q[0][0], ae=q[0][1], bd=q[1][0], ad=q[1][1], frente=(True, True))
    a = V(N, 540, Y0, s, at((23.725, po(q0)), (23.74, po(q1), .22), (24.01, P(be=20, bd=20, ae=-14, ad=-14), .16)), costas=True, sombra=False, idle=.2)
    def papel(cr, t, d):
        (x0, y0), (x1, y1) = mao(cr, -1), mao(cr, 1); solto = t < T(23.91); u = max(0, t - T(23.91)); am = .07 * math.exp(-u * 10) * math.cos(u * 26) if not solto else 0
        X_, Y_ = ((x0 + x1) / 2, (y0 + y1) / 2 - 34) if solto else (540, hy)
        cr.save(); cr.translate(X_, Y_); cr.scale(s * (1 + am), s * (1 - am)); _cara_papel(cr, N); cr.restore()
        if t < T(24.02): [circ(cr, x, y, 46, N["pele"], lw=11) for x, y in ((x0, y0), (x1, y1))]
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.5, 1.5), c.translate(-700, -720), S.quarto(c, t, d, False), c.restore()), "#4A5AA0", .7, .12, (.8, .86, 1)), [a, papel, riscos(540, 1076, T(23.91), .2, 10, 300, 430, lw=14)], cam=C0)


@pl(24.155, "passos:-28@24.18~0.5", "vento:-30@24.42~0.5", "papel_amassa:-28@24.58")
def normal():                                                                  # finge que anda pra frente; o vento entrega
    n = dict(NM); a = V(n, 440, lambda t, d: 1580 + 160 * k01(t, 24.155, 24.93), lambda t, d: 1.06 + .26 * k01(t, 24.155, 24.93), P(be=34, bd=34, ae=-20, ad=-20), costas=True, fundo_z=True, cad=2.3)
    def f(cr, t, d): u = t - T(24.56); n["solta"] = 0 if u < 0 else -2.5 * (1 - math.exp(-u * 7)) + .16 * sen(u * 30); a.desenhar(cr, t, d)
    c = V(CD, 822, 1640, .98, at((24.155, P(expr="feliz", olhar=(.8, .3))), (24.37, P(expr="serio", olhar=(.9, .3), cab=9, curva=8), .14), (24.64, P(**dict(OMBROS, expr="surpreso", olhar=(.9, .1))), .12)), vira=-1)
    return plano(RUA, [folhas(7, 0, 1080, 500, 1500), c, f], cam=(560, 1150, 1.24))


@pl(24.931, "ov_sopro:-34@24.94", "passos:-32@24.99~0.4")
def retrovisor():                                                              # vai pra escola se guiando pelo espelhinho
    def f(cr, t, d):
        b = 9 * abs(sen(t * 9)); cr.save(); cr.translate(530, 800 + b); cr.rotate(-.05)
        cr.save(); cr.translate(60, 330); B._tubo(cr, [(0, 0), (60, 350)], 74, H("#2BA79A")); cr.restore(); rrect(cr, -430, -400, 860, 800, 130, H("#2BB5A6"), lw=12); cr.save(); cr.new_path(); B.rrect_path(cr, -376, -346, 752, 692, 90); cr.clip()
        k = .60 + .46 * ease(k01(t, 24.931, 25.19)); cr.save(); cr.scale(k, k); cr.translate(-430, -800); S.muro_escola(cr, t, d); cr.restore()                             # a escola chegando
        cr.save(); cr.translate(-150, 214 + 465 * 1.5); B._boneco(cr, 0, 0, 1.5, t, N, expr="feliz", olhar=(.7, -.5), giro=.5, sombra=False, cab=-6, semente=1.0); cr.restore()
        poly(cr, [(-340, -60), (-60, -340), (70, -340), (-340, 90)], (1, 1, 1), stroke=False, alfa=.28); cr.restore(); cr.new_path(); B.rrect_path(cr, -376, -346, 752, 692, 90); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke(); cr.restore(); braco_entra(cr, 930, 2000, 640, 1440 + b, N["camisa"], N["pele"], 160, .5)
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.25, 1.25), c.translate(-540, -900), S.rua(c, t, d, placa=False), c.restore()), "#5E5372", .7, .22), [f], cam=C0)


@pl(25.190, "monitor:-28@25.21~0.8", "apito_juiz:-28@25.64~0.3")
def vem_vem():                                                                 # estaciona igual caminhao: vem, vem, vem... para!
    z = dict(ZE, camisa=H("#F08A3C"), estampa="xadrez", cor2=H("#FFE58A")); mv = lambda t: 44 * sen(t * 17)
    a = costas_lado(N, 190, 500, 25.17, 25.64, 1740, 1.12, expr="serio", olhar=(.5, -.2), pose=P(be=30, bd=30, ae=-90, ad=-90, frente=(True, True)))
    g = V(z, 818, 1720, 1.0, at((25.190, P(expr="riso", olhar=(.8, .2), be=34, ae=-96)), (25.63, P(be=62, ae=104, bd=112, ad=52, expr="surpreso", olhar=(.8, .2)), .1)), vira=-1, bd=lambda t, d: 72 + mv(t) if t < T(25.63) else 112, ad=lambda t, d: 62 + mv(t) if t < T(25.63) else 52)
    def pisca_re(cr, t, d):                                                      # luz de re na mochila
        x, y, _ = a.pos(t, d); on = int(t * 7) % 2 == 0; rrect(cr, x + 44, y - 390, 118, 176, 40, H("#2E8BE0"), lw=9); rrect(cr, x + 62, y - 290, 82, 60, 16, H("#1F6BB5"), lw=7)
        for dy in (-352, -198): circ(cr, x + 150, y + dy, 20, H("#FFF3B0" if on else "#B98A5A"), lw=7); on and X._grad(cr, x + 160, y + dy, 10, 150, (1, .95, .6), .8, 0)
    ondas = lambda cr, t, d: [(cr.new_path(), cr.arc(a.pos(t, d)[0] + 170, 1470, 50 + 34 * i, -.6, .6), cr.set_source_rgba(1, 1, 1, .95), cr.set_line_width(12), cr.stroke()) for i in range(3)] and None if int(t * 7) % 2 == 0 and t < T(25.63) else None
    return plano(cen(S.muro_escola, "#8A5A60", .74), [g, pisca_re, a, ondas], cam=(530, 1150, 1.10))


@pl(26.244, "porta_abre:-28@26.26", "passos:-30@26.32~0.4", "tchibum:-28@26.92", "faisca:-32@26.98~0.4", clima="dentro", cortes=[(26.96, (560, 1130, 1.9))])
def laboratorio():                                                             # sala errada, uma: da de costas no esqueleto
    b = T(26.68); f_ = T(26.87); vd = "#8CF07A"
    a = costas_lado(N, 1000, 620, 26.26, 26.68, 1730, 1.12, dir=-1, olhar=(.6, -.1), pose=at((26.244, P(expr="feliz", bd=20)), (26.68, dict(SUSTO, pulo=20), .08), (26.77, P(be=60, bd=60, ae=-20, ad=-20, expr="medo", olhar=(-.9, -.2), cab=-6), .12)))
    def esq(cr, t, d):
        k = ek(t, 26.68, 26.83); cr.save(); cr.translate(400 + 60 * k, 1720); cr.rotate(.14 * k + .02 * sen(t * 30) * k); S.esqueleto(cr, 0, 0, t, 1.0, .25 + .5 * k); cr.restore()
    def bracos_osso(cr, t, d):                                                   # o esqueleto se segura nele
        if t > T(26.72):
            k = ek(t, 26.72, 26.81); x, y = a.pos(t, d)[:2]; os_ = (.96, .95, .88)
            for dy, g_ in ((-352, 1.0), (-282, .86)): X0, X1, Y = x - 108, x - 108 + 196 * k * g_, y + dy; linha(cr, [(X0, Y), (X1, Y + 16)], B.LINHA, 32); linha(cr, [(X0, Y), (X1, Y + 16)], os_, 19); [circ(cr, X1 + 12 + 5 * (q == 1), Y - 6 + q * 21, 14, os_, lw=6) for q in (0, 1, 2)] if k > .7 else None
    def espuma(cr, t, d):
        u = t - f_
        if u <= 0: return
        k = 1 - math.exp(-u * 7); T_ = B.K.get("tg", 0); pts = [(130 + (i * 137) % 900 * k, 1190 - 60 * k + 90 * sen(i * 2.1) - 260 * k * abs(sen(i * 1.7)) + 330 * k * ((i * 7) % 5) / 4, (34 + 40 * abs(sen(i * 3.1))) * k * (1 + .08 * sen(T_ * 9 + i))) for i in range(26)]
        pts = [p for p in pts if p[2] > 15 and (p[0] < 400 or p[1] > 1500)]; B._bolhas(cr, pts, H(vd)); [circ(cr, x - r * .3, y - r * .3, r * .22, (1, 1, 1), stroke=False, alfa=.7) for x, y, r in pts]
    def melado(cr, t, d):                                                        # espuma na cabeca dele
        if t > T(26.92): x, y = a.pos(t, d)[0], 1730 - 465 * 1.12; B._bolhas(cr, [(x - 100, y - 74, 40), (x - 44, y - 122, 54), (x + 26, y - 132, 58), (x + 92, y - 92, 44), (x + 128, y - 40, 28), (x - 128, y - 30, 26)], H(vd)); [circ(cr, x + q, y - 60, 16, H(vd), stroke=False) for q in (-60, 0, 60)]; [(linha(cr, [(x + q, y - 80), (x + q, y - 80 + w)], B.LINHA, 34), linha(cr, [(x + q, y - 84), (x + q, y - 80 + w)], H(vd), 21)) for q, w in ((-96, 60), (104, 84))]
    return plano(cen(S.laboratorio, "#123A44", .78), [esq, a, bracos_osso, espuma, melado, riscos(520, 1250, b, .22, 9, 110, 230, lw=13), estouro(130, 1040, f_, .4, 260, ("#B8FFA8", "#FFFFFF", "#8CF07A", "#FFE58A"))], cam=(560, 1120, 1.14))


@pl(27.653, "porta_abre:-32@27.67", "pop:-26@28.12", "pop:-26@28.17", "pop:-26@28.23", "choro_bebe:-25@28.25~0.5", clima="dentro", cortes=[(28.12, (540, 1330, 1.10))])
def bercario():                                                                # sala errada, duas: o bercario
    ch = T(28.23)
    n = V(N, lambda t, d: 540 + 330 * (1 - ek(t, 27.61, 27.95)), 1600, 1.16, at((27.653, P(expr="feliz")), (27.95, P(expr="surpreso", bd=40, ad=80, be=20, olhar=(0, .6)), .12), (28.25, P(be=100, bd=100, ae=-152, ad=-152, frente=(True, True), expr="medo", olhar=(0, .7)), .1)), vira=1, anda=False, andar=lambda t, d: -t * 2.4 - .01 if t < T(27.95) else 0)
    def bebes(cr, t, d):
        for i in range(3):
            x, y = 540 + (i - 1) * (345 if t < T(28.12) else 326), 1680; tc = T(28.12 + .06 * i); S.bebe(cr, x, y, i, t, (1, 0, -1)[i], t > tc)
            u = t - tc
            if u > 0: cr.save(); cr.translate(x + (i - 1) * 260 * u, y - 190 - 1500 * u + 3300 * u * u); cr.rotate(u * 9); circ(cr, 0, 0, 30, H(("#F2647A", "#2E8BE0", "#3FAE7C")[i]), lw=7); circ(cr, 0, 0, 12, (1, 1, 1), lw=5); cr.restore()
            if t > tc + .08:                                                       # chafariz de lagrima
                for l in (-1, 1):
                    for j in range(7): k = ((t * 3.2 + j / 7) % 1); X_, Y_ = x + l * (50 + 150 * k), y - 262 - 330 * k * (1 - k) * 1.6 + 150 * k * k; circ(cr, X_, Y_, 15 * (1 - .4 * k), H("#8FD3F5"), lw=5)
    return plano(cen(S.bercario, "#C98A9A", .76), [n, bebes], cam=(540, 1215, 1.0), livre=True)


# ==================================================================== 8. So que, de costas, voce so enxerga o que deixou pra tras
RUA_ESCOLA = ("arv", "flor", "luz", "arv", "arv", "luz", "flor", "arv", "arv", "flor", "luz", "arv", "flor", "arv", "arv", "luz")


def escola_fim(s0, s1, a, b, x=540):
    """a escola la no fim da rua, encolhendo conforme ele se afasta de costas."""
    def f(cr, t, d):
        k = s0 + (s1 - s0) * k01(t, a, b); cr.save(); cr.translate(x, 1034); cr.scale(k, k); rrect(cr, -430, -330, 860, 330, 6, H("#F2A08C"), lw=9); poly(cr, [(-460, -330), (-300, -430), (300, -430), (460, -330)], H("#C9524F"), lw=9); [S.janela(cr, q, -250, 110, 130, luz="#FFE29A") for q in (-390, -240, 130, 280)]; S.porta(cr, -65, -210, 130, 210, "#2F6B8C")
        rrect(cr, -210, -470, 420, 120, 14, H("#2F6B8C"), lw=9); texto(cr, "ESCOLA", 0, -380, 96, (1, 1, 1)); linha(cr, [(300, -430), (300, -620)], B.LINHA, 12); q = 10 * sen(t * 9); poly(cr, [(306, -616), (420, -600 + q), (420, -540 + q), (306, -548)], H("#3FAE7C"), lw=8); cr.restore()
    return f


def leo_longe(cr, t, d):
    """bem no fim da estrada: a gangorra com o Leo sozinho."""
    g, l = leo_gangorra(lambda t: -.17 + .06 * sen(t * 6)); cr.save(); cr.translate(652, 1122); cr.scale(.25, .25); cr.translate(-540, -1700); g[0](cr, t, d); l.desenhar(cr, t, d); cr.restore()


@pl(28.680, "passos:-28@28.71~0.55", "ov_sopro:-30@28.84", "vento:-34@28.663~0.6", clima="poente")
def estrada():                                                                 # ele vai de costas e a escola vai ficando pequena la atras
    a = V(N, lambda t, d: 540 + 10 * sen(t * 10), 1690, 1.12, P(be=20, bd=20, cab=0), costas=True, anda=False, andar=lambda t, d: t * 2.6 + .01, fundo_z=True)
    return plano(cen(S.estrada(fila=RUA_ESCOLA, fim=escola_fim(1.0, .66, 28.663, 29.53)), "#4A2E6E", .8), [a], cam=(540, 1130, 1.0), livre=True)


@pl(29.526, "passos:-30@29.57~0.6", "ov_sopro:-32@29.69", "ov_pisca:-30@30.02", clima="poente")
def ombro():                                                                   # por cima do ombro dele: la no fundo, pequenininho, o Leo
    a = V(N, lambda t, d: 214 + 6 * sen(t * 9), 1950, 1.72, P(be=14, bd=14, cab=3), costas=True, anda=False, sombra=False, idle=.7, pulo=lambda t, d: 12 * abs(sen(t * 9)))
    return plano(cen(S.estrada(leo_longe, pe=(330, 1900), fila=RUA_ESCOLA, fim=escola_fim(.46, .40, 29.526, 30.46, 600)), "#4A2E6E", .8), [a], cam=(520, 1080, 1.62), livre=True)


LG = lambda c, t, k: None


def leo_gangorra(ang=lambda t: -.17, exp=lambda t: "triste", **k):
    """o Leo sozinho na ponta de baixo da gangorra."""
    g = S.gangorra(ang); l = S.senta(LEO, g, -1, 1.0, lambda t: P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=6, cab=5, olhar=(.4, .5), expr=exp(t)), **k); return g, l


@pl(30.457, "orbe:-28@30.62~0.6", "ov_batida:-30@30.84", "coracao:-28@30.93~0.6", "ov_batida:-28@31.29", clima="poente", cortes=[(30.84, (540, 838, 1.72)), (31.29, (540, 846, 2.72))])
def reflexo():                                                                 # e o que ficou la atras cabe inteiro no olho dele: 3 cortes pra dentro da pupila
    g = S.gangorra(lambda t: -.17 + .05 * sen(t * 5)); l = S.senta(LEO, g, -1, 1.0, lambda t: P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=6 + 5 * sen(t * 4), cab=5 + 7 * sen(t * 4 - .8), olhar=(.4 - .9 * k01(t, 30.93, 31.05), .5 - .7 * k01(t, 30.93, 31.05)), expr="triste"), idle=.6)
    fo = folhas(9, 0, 1000, 700, 1750)
    def r(cr, t): cr.save(); cr.scale(.36, .36); cr.translate(-440, -1285); S.parque(cr, t, 1); fo(cr, t, 1); g[0](cr, t, 1); l.desenhar(cr, t, 1); cr.restore()
    ol = lambda t: (.03 * sen(t * 9) * (1 - k01(t, 30.77, 30.84)), .04)
    return plano(olhao(N, ol, abre=lambda t: .72 + .28 * ek(t, 30.51, 30.69), triste=.40, reflexo=r, pisca=T(31.21)), [], cam=C0)


@pl(31.431, "ov_batida:-30@31.431", "ov_batida:-28@31.64", "ov_batida:-26@31.84", clima="frio", cortes=[(31.64, (300, 1400, 1.9)), (31.84, (194, 1408, 2.8))])
def deixou():                                                                  # tres cortes ate chegar no Leo
    g, l = leo_gangorra(); return plano(cen(S.parque, "#55707E", .74), [g[0], l], cam=(480, 1190, 1.10), livre=True)


# ==================================================================== 9. E la atras tava o Leo. Sozinho no recreio
PQ = cen(S.parque, "#55707E", .74)
PQA = cen(lambda c, t, d: S.parque(c, t, d, False, True), "#4F7A62", .74)


@pl(32.340, "portao_range:-30@32.43~0.4", "impacto:-32@32.83", clima="frio")
def empurra():                                                                 # tenta subir sozinho; a gangorra nao deixa
    def ang(t): u = t - T(32.83); return -.17 + .20 * ek(t, 32.42, 32.62) if t < T(32.66) else (.03 - .22 * k01(t, 32.66, 32.83) ** 2 if u < 0 else -.17 - .02 * math.exp(-u * 9) + .06 * abs(sen(u * 17)) * math.exp(-u * 8))
    g = S.gangorra(ang); pt = g[1]
    l = V(LEO, lambda t, d: pt(t, -1)[0] - 26, 1741, 1.0, at((32.323, P(expr="serio", olhar=(.5, .3), be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=8)), (32.42, P(expr="bravo", olhar=(.3, .5), be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=-6, cab=-6), .1), (32.68, P(expr="surpreso", olhar=(.2, .2), be=40, bd=40, ae=-60, ad=-60, frente=(True, True), curva=2), .08), (32.86, P(expr="triste", olhar=(.6, -.1), be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=10, cab=8), .16)), vira=1, anda=False, agacha=lambda t, d: 72 - max(0, 1628.6 - pt(t, -1)[1]), idle=.2)
    return plano(PQ, [folhas(4, 300, 1100, 700, 1500, ("#C98A55", "#B9A05A")), g[0], l, poeira_pe(170, 1752, T(32.83), 8, 1.5), riscos(175, 1640, T(32.83), .2, 9, 120, 220, lw=11)], cam=(350, 1400, 1.32), livre=True)


@pl(33.333, "queda_folhas:-30@33.34", clima="frio")
def lugar_dele():                                                              # o outro lado da gangorra tem dono: NINO
    def f(cr, t, d):
        cr.save(); cr.translate(560, 1120); cr.rotate(-.12); ellipse(cr, 40, 330, 700, 60, (.1, .06, .2), stroke=False, alfa=.18)
        rrect(cr, -900, -40, 1360, 190, 46, H("#F2C230"), lw=12); rrect(cr, -880, -22, 1320, 40, 20, (1, 1, 1), stroke=False, alfa=.45); rrect(cr, -900, 92, 1330, 40, 20, H("#D69A1E"), stroke=False, alfa=.7)
        rrect(cr, -430, -330, 52, 300, 24, H("#E2553F"), lw=11); rrect(cr, -540, -380, 270, 78, 38, H("#E2553F"), lw=11)
        rrect(cr, -190, -92, 560, 70, 34, H("#2E8BE0"), lw=11); texto(cr, "NINO", 92, 118, 150, (1, 1, 1), contorno=H("#B5761A"), lw=14)
        k = ek(t, 33.333, 33.45); cr.translate(90 + 170 * (1 - k), -118 - 420 * (1 - k)); cr.rotate(.3 + 1.5 * (1 - k) + (.10 * sen((t - T(33.45)) * 16) * math.exp(-(t - T(33.45)) * 7) if t > T(33.45) else 0)); cr.new_path(); cr.move_to(-88, 0); cr.curve_to(-40, -66, 50, -58, 96, 0); cr.curve_to(50, 58, -40, 66, -88, 0); B.fill_stroke(cr, H("#D98445"), lw=10); linha(cr, [(-120, 6), (70, 0)], esc(H("#D98445"), .35), 8); [linha(cr, [(q, 0), (q + 26, l * 26)], esc(H("#D98445"), .35), 6) for q in (-30, 10) for l in (-1, 1)]; cr.restore()
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 960), c.scale(2.0, 2.0), c.translate(-900, -1360), S.parque(c, t, d), c.restore()), "#55707E", .6, .12, (.8, .86, .95)), [f], cam=C0)


@pl(33.531, "suspiro:-28@33.57~0.5", clima="frio")
def leo_olha():                                                                # ele olha pro lugar vazio e suspira
    g, l = leo_gangorra(); l = S.senta(LEO, g, -1, 1.0, at((33.531, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=4, cab=2, olhar=(.9, -.1), expr="triste")), (33.58, P(be=36, bd=36, ae=-70, ad=-70, frente=(True, True), curva=2, cab=-2, peito=.9, olhar=(.9, -.2), expr="triste"), .12), (33.81, P(be=30, bd=30, ae=-70, ad=-70, frente=(True, True), curva=12, cab=10, olhar=(.1, .9), expr="triste"), .2)), idle=.1)
    def bafo(cr, t, d):
        k = k01(t, 33.81, 34.20)
        if 0 < k < 1: [circ(cr, 340 + 46 * k + i * 20, 1392 + 16 * k - 6 * i, (8 + 6 * i) * (.5 + k * .8), (1, 1, 1), stroke=False, alfa=.85 * (1 - k)) for i in range(3)]
    def folha(cr, t, d): k = k01(t, 33.531, 33.96); cr.save(); cr.translate(330 - 70 * k + 40 * sen(k * 7), 1195 + 128 * k); cr.rotate(1.2 * sen(k * 8) * (1 - k) + .15); cr.new_path(); cr.move_to(-26, 0); cr.curve_to(-10, -19, 14, -17, 28, 0); cr.curve_to(14, 17, -10, 19, -26, 0); B.fill_stroke(cr, H("#E2943F"), lw=4); linha(cr, [(-34, 2), (20, 0)], esc(H("#E2943F"), .35), 3); cr.restore()
    return plano(PQ, [g[0], l, bafo, folha], cam=(190, 1418, 2.55), livre=True)


@pl(34.110, "escola_amb:-24@34.110~0.6", "bola_chute:-28@34.22", clima="dia", cortes=[(34.63, (420, 1330, 1.62))])
def recreio():                                                                 # o recreio inteiro brinca; so ele fica com cor
    k = lambda t: ek(t, 34.22, 34.58); g = S.gangorra(lambda t: -.17, x=760, y=1560, w=300, s=1.0); l = S.senta(LEO, g, -1, 1.0, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=8, cab=8, olhar=(0, .8), expr="triste"), idle=.2); w = lambda t: t * 15
    def cordas(cr, t, d): c = math.cos(w(t)); corda(cr, 610, 1230, 930, 1230, 190 * c, "#F2C230", 8)
    G_ = [V(pessoa(4), 590, 1440, .64, P(bd=70, ad=10, be=20), expr="riso", vira=1), V(pessoa(9), 950, 1440, .64, P(bd=70, ad=10, be=20), expr="riso", vira=-1), V(pessoa(2), 770, 1440, .66, P(be=60, bd=60), expr="riso", pulo=lambda t, d: 70 * max(0, -math.cos(w(t) + .5)) ** .7),
          V(pessoa(1), ate(-60, 520, 34.04, 35.16), 1450, .66, P(be=60, bd=60), expr="riso", vira=1, corre=.8), V(pessoa(6), ate(-230, 350, 34.04, 35.16), 1460, .66, P(be=90, bd=90), expr="riso", vira=1, corre=.8)]
    F_ = [V(pessoa(3), ate(960, -560, 34.04, 34.87), 1560, .96, P(be=60, bd=60), expr="riso", vira=-1, corre=.8, sombra=False), V(pessoa(8), ate(1290, -300, 34.04, 34.87), 1575, .98, P(be=90, bd=90), expr="riso", vira=-1, corre=.8, sombra=False)]
    def chao(cr, t, d): [ellipse(cr, q.pos(t, d)[0], q.pos(t, d)[1] + 6, 170, 28, (.12, .12, .14), stroke=False, alfa=.24) for q in F_]
    return plano(cen(S.parque, "#55707E", .74), [bola_quica(200, 1500, 330, .5, 44, .1, 260), cordas] + G_ + [apaga_cor(lambda t: .94 * k(t), (390, 1330, 250)), chao] + [cinzento(q, lambda t: .94 * k(t)) for q in F_] + [g[0], l], cam=(520, 1190, 1.08), livre=True)


@pl(35.026, "bola_chute:-32@35.04", "ov_corrida:-30@35.25~0.4", "risadinha:-32@35.31~0.3", clima="frio")
def bola_vem():                                                                # a bola rola ate ele, ele se anima, e outro menino leva
    g, _ = leo_gangorra(); s0 = dict(be=34, bd=34, ae=-70, ad=-70, frente=(True, True)); hm = 35.31
    l = S.senta(LEO, g, -1, 1.0, at((35.026, P(**s0, curva=8, cab=8, olhar=(.1, .8), expr="triste")), (35.09, P(**s0, curva=2, cab=0, olhar=(.8, .6), expr="surpreso"), .12), (35.18, P(be=34, ae=-70, bd=74, ad=4, frente=(True, False), curva=12, cab=-2, olhar=(.8, .6), expr="feliz"), .14), (35.38, P(be=34, ae=-70, bd=74, ad=4, frente=(True, False), curva=8, cab=-4, olhar=(.95, -.1), expr="surpreso"), .12), (35.50, P(**s0, curva=12, cab=11, olhar=(.2, .9), expr="triste"), .2)), idle=.1)
    m = V(pessoa(3), lambda t, d: 1010 - 480 * k01(t, 35.13, hm) if t < T(hm) else 530 + 1150 * k01(t, hm + .06, 35.72), 1750, 1.02, at((35.026, P(expr="riso", be=50, bd=50)), (35.22, P(expr="riso", bd=52, be=52, ad=-20, ae=-20, agacha=30, curva=16), .1), (35.35, P(expr="riso", bd=70, be=70, ae=-76, ad=-76, frente=(True, True)), .1)), corre=.8, vira=-1)
    def m_(cr, t, d): m.kw["vira"] = -1 if t < T(hm + .05) else 1; m.desenhar(cr, t, d) if t > T(35.12) else None
    def bola(cr, t, d):
        if t < T(hm): k = ek(t, 34.98, 35.19); x, y, r = 1000 - 590 * k, 1712, -9 * k
        else: q = ek(t, hm, hm + .10); mx = m.pos(t, d)[0] + (74 if t > T(hm + .05) else -74); x, y, r = 410 + (mx - 410) * q, 1712 - 246 * q, -9 + 6 * q
        cr.save(); ellipse(cr, x, 1754, 46, 9, (.1, .06, .2), stroke=False, alfa=.22) if t < T(hm) else None; cr.translate(x, y); cr.rotate(r); circ(cr, 0, 0, 46, H("#F7C948"), lw=7)
        for a0, c in ((-.5, "#E2553F"), (2.6, "#4FA3E3")): cr.new_path(); cr.arc(0, 0, 45, a0, a0 + 1); cr.line_to(0, 0); cr.close_path(); B.fill_stroke(cr, H(c), lw=5)
        cr.restore()
    return plano(PQ, [g[0], l, m_, bola], cam=(410, 1400, 1.42), livre=True)


# ==================================================================== 10. Eu fui ate ele. Demorou. De costas, tudo fica mais longe
@pl(35.659, "passos:-28@35.68~1.0", "bola_chute:-32@35.86", clima="frio")
def fui():                                                                     # vai de costas, o Leo so ve a nuca chegando
    a = costas_lado(N, 1130, 640, 35.61, 36.9, 1712, 1.0, dir=-1, expr="medo", olhar=(-.9, .1), cab=-5)
    g, l = leo_gangorra(); l = S.senta(LEO, g, -1, 1.0, at((35.659, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=8, cab=8, olhar=(0, .8), expr="triste")), (35.82, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=0, cab=-4, olhar=(.95, -.1), expr="surpreso"), .14)), idle=.2)
    return plano(PQ, [g[0], l, a], cam=(506, 1200, 1.0), livre=True)


@pl(36.008, "passos:-26@36.09~0.5", clima="frio")
def por_cima():                                                                # visto por cima do ombro do Leo
    a = V(N, lambda t, d: 720 + 8 * sen(t * 7), lambda t, d: 1500 + 70 * k01(t, 36.008, 36.83), lambda t, d: .80 + .10 * k01(t, 36.008, 36.83), P(be=16, bd=16, cab=0), costas=True, fundo_z=True, cad=2.6)
    l = V(LEO, 300, 2250, 1.9, P(cab=-3, curva=3), costas=True, idle=.4, sombra=False)
    return plano(PQ, [a, l], cam=(540, 1120, 1.16), livre=True)


@pl(36.804, "relogio_tique:-24@36.86~0.2", "relogio_tique:-24@37.08~0.2", "relogio_tique:-24@37.30~0.2", "relogio_tique:-24@37.52~0.2", "canarinho:-36@36.83~0.2", "noite_grilos:-28@37.13~0.3")
def demorou():                                                                 # amanhece, anoitece, e a lesma passa na frente
    f = S.passa_dia(2.6, (T(36.804), T(37.65)))
    def ceu(cr, t, d): f(cr, t + .02, d)
    a = V(N, lambda t, d: 560 - 50 * k01(t, 36.804, 37.72), 1690, 1.12, P(be=20, bd=20), vira=1, anda=False, andar=lambda t, d: -t * 3.2 - .01, expr="medo", olhar=(-.8, .1))
    return plano(cen(ceu, "#5A6480", .7), [a, lambda cr, t, d: (cr.save(), cr.translate(980 - 900 * k01(t, 36.804, 37.72), 1800), cr.scale(-1.35, 1.35), Z.lesma(cr, 0, 0, t, 1.0), cr.restore()) and None], cam=(540, 1160, 1.14), livre=True)


@pl(37.724, "linha_puxao:-24@37.81~0.7", "passos:-30@37.81~0.8", cortes=[(38.36, (540, 1130, 3.1))])
def longe():                                                                   # a amarelinha estica e o Leo vai sumindo
    es = lambda t: .55 * ek(t, 37.81, 38.33) + .45 * ek(t, 38.36, 38.85)
    def leo(cr, t, d): n = 7 + 16 * es(t); q = 1 / (1 + n * .55); y = 1010 + 918 * q * q; V(LEO, 540, y + 5, .34 * (1 - es(t)) + .045, P(bd=120 + 30 * sen(t * 12), ad=20), expr="triste", idle=0).desenhar(cr, t, d)
    a = V(N, 540, 1830, 1.36, at((37.724, P(expr="medo", olhar=(.9, -.2), cab=6)), (37.93, P(expr="surpreso", olhar=(-.9, -.2), cab=-6), .14)), anda=False, andar=lambda t, d: -t * 2.6 - .01, fundo_z=True)
    def nino(cr, t, d):
        if t < T(38.36): cr.save(); cr.translate(-250, 0); a.desenhar(cr, t, d); cr.restore()
    return plano(cen(lambda c, t, d: S.amarelinha(c, t, d, es(t)), "#5A5070", .9), [leo, nino], cam=(540, 1190, 1.06), livre=True)


@pl(38.876, "ov_sopro:-30@38.89", "respingo:-34@39.01", clima="frio")
def suando():                                                                  # olha por cima do ombro, suando
    a = V(N, 540, 1800, 1.0, at((38.876, P(expr="medo", olhar=(-.95, 0), cab=-7)), (38.99, P(expr="surpreso", olhar=(-.95, -.1), cab=-11), .1)), sombra=False, idle=.2); a.s = 2.9; a.y = lambda t, d: 860 + 465 * 2.9
    def suor(cr, t, d):
        for i, (x, y0, v) in enumerate(((200, 700, 1.0), (850, 640, .8), (880, 900, 1.2))): k = ((t * 2.6 * v + i * .37) % 1); X_, Y_ = x + (x - 540) * .16 * k, y0 + 260 * k; cr.new_path(); cr.move_to(X_, Y_ - 48); cr.curve_to(X_ + 34, Y_, X_ + 27, Y_ + 34, X_, Y_ + 34); cr.curve_to(X_ - 27, Y_ + 34, X_ - 34, Y_, X_, Y_ - 48); B.fill_stroke(cr, H("#9AD4F5"), lw=9)
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.7, 1.7), c.translate(-420, -1240), S.parque(c, t, d), c.restore()), "#55707E", .6, .10, (.8, .86, .95)), [a, suor], cam=C0)


@pl(39.146, "ov_interruptor:-24@39.16", "ov_interruptor:-24@39.25", "ov_interruptor:-22@39.36", "linha_puxao:-30@39.22~0.5", cortes=[(39.36, (540, 1010, 1.22))])
def placa_longe():                                                             # no caminho da amarelinha a placa vai mudando: 5 m, 50 m, 900 km
    qs = [(T(39.146), "5 m"), (T(39.25), "50 m"), (T(39.36), "900 km")]; es = lambda t: .10 + .38 * ek(t, 39.23, 39.31) + .52 * ek(t, 39.34, 39.46)
    def leo(cr, t, d): n = 7 + 16 * es(t); q = 1 / (1 + n * .55); V(LEO, 540, 1016 + 918 * q * q, .30 * (1 - es(t)) + .06, P(bd=120 + 30 * sen(t * 12), ad=20), expr="triste", idle=0, sem=1.0).desenhar(cr, t, d)
    def f(cr, t, d):
        i = len([q for q in qs if t >= q[0] - 1e-6]) - 1; u = t - qs[i][0]; vr = max(.05, abs(math.cos(min(1, u / .10) * 3.1416))) if i else 1
        for l in (-1, 1): rrect(cr, 540 + l * 300 - 20, 860, 40, 760, 6, H("#9AA3B2"), lw=9); ellipse(cr, 540 + l * 300, 1624, 60, 14, (.12, .05, .2), stroke=False, alfa=.25)
        rrect(cr, 130, 420, 820, 500, 44, H("#2E9E6B"), lw=13); cr.new_path(); B.rrect_path(cr, 158, 448, 764, 444, 30); cr.set_source_rgb(1, 1, 1); cr.set_line_width(12); cr.stroke(); texto(cr, "LÉO", 540, 610, 168, (1, 1, 1))
        cr.save(); cr.translate(540, 780); cr.scale(1, vr); rrect(cr, -330, -98, 660, 190, 22, H("#1F7A51"), stroke=False); texto(cr, qs[i][1], 0, 62, 180 if i < 2 else 172, H("#FFE36E")); cr.restore()
    a = V(N, 540, 1640, .92, at((39.146, P(expr="medo", olhar=(0, -.9), cab=0)), (39.36, P(expr="triste", olhar=(0, -.9), be=36, bd=36, ae=60, ad=60, curva=6), .14)), anda=False, andar=lambda t, d: -t * 2.4 - .01 if t < T(39.36) else 0, fundo_z=True)
    return plano(cen(lambda c, t, d: S.amarelinha(c, t, d, es(t)), "#5A5070", .9), [leo, f, a], cam=(540, 1050, 1.04), livre=True)


# ==================================================================== 11. Falei: Desculpa. E as minhas pernas viraram na hora
def frio_(k=.62):
    def f(cr, t, d): X.cinza(cr, k); cr.set_source_rgba(.22, .32, .66, .16); cr.paint()
    return f


def cena_perdao(alegre, expr_leo, expr_nino="calmo", fala=None):
    """os dois na gangorra; Nino ainda de costas pro Leo."""
    g, _ = leo_gangorra(); l = S.senta(LEO, g, -1, 1.0, expr_leo, idle=.2)
    n = V(N, 690, 1716, 1.02, expr_nino, vira=1, idle=.3, **(dict(fala=fala) if fala else {}))
    fu = PQA if alegre else PQ
    def f(cr, t, d): fu(cr, t, d); g[0](cr, t, d); l.desenhar(cr, t, d); n.desenhar(cr, t, d); None if alegre else frio_(.40)(cr, t, d)
    return f


@pl(39.860, "suspiro:-26@39.90~0.4", cortes=[(40.54, (690, 1300, 2.35)), (41.55, (478, 1250, 1.16))])
def desculpa():                                                                # fecha o olho, respira e fala. a cor volta
    ex = at((39.852, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), curva=2, cab=-3, olhar=(.95, -.1), expr="triste")), (41.61, P(be=60, bd=60, ae=-40, ad=-40, curva=-4, cab=-6, olhar=(.95, -.1), expr="surpreso"), .14), (41.79, P(be=40, bd=40, ae=-70, ad=-70, frente=(True, True), curva=0, olhar=(.95, -.1), expr="feliz"), .16))
    en = at((39.852, P(expr="medo", olhar=(.2, .8), be=20, bd=20, cab=6)), (39.98, P(expr="sono", peito=1.0, be=26, bd=26, cab=-5, curva=-4), .18), (40.54, P(expr="triste", olhar=(-.5, .1), bd=40, ad=-128, be=14, frente=(False, True), cab=5), .12), (41.67, P(expr="surpreso", olhar=(.2, -.5), be=30, bd=30, cab=-4), .12), (41.81, P(expr="feliz", olhar=(-.7, 0), be=30, bd=30, cab=3), .14))
    a_, b_ = cena_perdao(False, ex, en, lambda t, d: T(40.58) < t < T(41.61)), cena_perdao(True, ex, en)
    return plano(None, [iris(a_, b_, 690, 1290, 41.55, .42), pisca([(300, 900), (820, 820), (520, 760), (180, 1120), (930, 1080)], T(41.67), .5, 44, H("#FFF3B0"))], cam=(474, 1210, 1.08), livre=True)


@pl(41.908, "tomada:-30@42.00~0.4", "magia_sobe:-26@42.15~0.4")
def tremem():                                                                  # as pernas dele comecam a tremer sozinhas
    a = V(N, 540, 1700, 1.0, P(), costas=True, idle=0, treme=lambda t, d: 12 * k01(t, 41.95, 42.43), pe_vira=lambda t, d: None if t < T(42.06) else (1 if int((t - T(42.06)) * 11) % 2 else -1))
    br = lambda cr, t, d: [brilho4(cr, 540 + 108 * math.cos(t * 9 + i * 1.05) * 1.0, 1650 + 44 * sen(t * 9 + i * 1.05), 20 * k01(t, 42.03, 42.34), H(("#FFE36E", "#FFFFFF", "#9FF0D8")[i % 3]), 1) for i in range(6)] and None
    cr_ = lambda cr, t, d: [(cr.new_path(), cr.arc(540, 1650, 100 + 14 * i, q - .3, q + .3), cr.set_source_rgba(1, 1, 1, .9 * k01(t, 42.00, 42.15)), cr.set_line_width(7), cr.stroke()) for i in range(2) for q in (0, 3.14)] and None
    return plano(PQA, [cr_, a, br], cam=(540, 1656, 4.1), livre=True)


@pl(42.471, "whoosh:-24@42.471", "magia_sobe:-22@42.51~0.4", "letra_plin:-26@42.76")
def viraram():                                                                 # o corpo dele desvira
    g = girando(N, 540, 1640, 1.34, 42.471, 42.74, 1.5, at((42.471, P(be=70, bd=70)), (42.73, P(**dict(BRACOS_CIMA, expr="riso")), .12)), ini=.5, idle=.3)
    return plano(raios("#43B8E8", "#8FDDF7", 540, 1050, .5), [estouro(540, 1080, T(42.471), .42, 420), estouro(540, 1080, T(42.73), .4, 620), g, papelada(540, 1000, T(42.73), 22, 1100)], cam=C0)


@pl(42.864, "boing:-24@43.02", "risadinha:-27@43.08~0.5", cortes=[(43.12, (262, 960, 1.7))])
def voa_leo():                                                                 # senta no lugar dele e o Leo sai voando de rir
    h = T(43.02); al = lambda t: 0 if t < h else 780 * sen(min(1, (t - h) / .62) * 1.5708)
    def ang(t): return -.17 if t < h else .19 + .05 * math.exp(-(t - h) * 9) * math.cos((t - h) * 26) - .36 * math.exp(-(t - h) * 40)
    g = S.gangorra(ang); pt = g[1]
    l = V(LEO, lambda t, d: 150 + 60 * k01(t, 43.02, 43.38), 1741, 1.0, at((42.864, P(be=34, bd=34, ae=-70, ad=-70, frente=(True, True), expr="feliz", olhar=(.9, 0))), (43.03, P(**dict(BRACOS_CIMA, expr="riso", olhar=(.5, .4))), .1)), vira=1, anda=False, agacha=lambda t, d: 72 if t < h else 0, pulo=lambda t, d: al(t), idle=.3, treme=0)
    n = V(N, lambda t, d: 905 + 18 if t >= h else 860 + 45 * k01(t, 42.864, 43.02), lambda t, d: 1741, 1.0, at((42.864, P(**dict(BRACOS_CIMA, expr="riso"))), (43.03, P(be=40, bd=40, ae=-70, ad=-70, frente=(True, True), expr="riso", olhar=(.9, -.9)), .1)), vira=-1, anda=False, agacha=lambda t, d: 0 if t < h else 72 + 4 * sen(t * 20), pulo=lambda t, d: 190 * (1 - k01(t, 42.864, 43.02) ** 2) if t < h else 0)
    lin = lambda cr, t, d: [linha(cr, [(150 + i * 46 - 60, 1741 - al(t) + 40 + 30 * (i % 2)), (150 + i * 46 - 60, 1741 - al(t) + 40 + 190 * min(1, (t - h) * 8))], (1, 1, 1), 11, .85) for i in range(4)] and None if t > h else None
    return plano(PQA, [g[0], lin, l, n, poeira_pe(910, 1756, h, 8, 1.5), riscos(905, 1600, h, .24, 10, 130, 250, lw=13)], cam=(540, 1130, .98), livre=True)


# ==================================================================== 12. O seu Jorge viu tudo do portao. E falou um nome: Valdir
def regador(cr, x, y, r=0.0, s=1.0, t=0.0, agua=True, fundo=1600):
    cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(s, s); c = H("#3FA7A0")
    cr.new_path(); cr.arc(66, -44, 58, -2.0, 1.4); cr.set_source_rgb(*B.LINHA); cr.set_line_width(26); cr.stroke(); cr.new_path(); cr.arc(66, -44, 58, -2.0, 1.4); cr.set_source_rgb(*c); cr.set_line_width(13); cr.stroke()
    B._tubo(cr, [(-60, 16), (-158, -74)], 26, c); poly(cr, [(-186, -64), (-142, -106), (-128, -90), (-170, -44)], H("#2E857F"), lw=6); rrect(cr, -74, -66, 146, 124, 16, c, lw=8); rrect(cr, -74, -10, 146, 20, 2, H("#2E857F"), stroke=False); cr.restore()


@pl(43.410, "risadas_criancas:-34@43.43~0.6", "chuveiro:-32@43.401~0.8", "ov_pisca:-28@43.73", clima="poente", cortes=[(43.72, (706, 1000, 1.66))])
def regando():                                                                 # ele rega as flores de costas pra rua; escuta a risada e levanta o espelho
    esp_ = espelhinho(J["pele"], J["iris"], (.93, .92, .9))
    a = V(J, 600, 1690, 1.10, at((43.401, P(be=64, ae=-30, bd=22, ad=-20, curva=-4)), (43.58, P(be=52, ae=-30, bd=112, ad=48, curva=2, cab=5), .18)), costas=True, mao_d=esp_, idle=.4)
    def agua(cr, t, d):
        X_, Y_ = mao(cr, -1); regador(cr, X_ - 58, Y_ + 44, -.32, .9, t)
        for i in range(9): k = (t * 2.4 + i / 9) % 1; x, y = X_ - 214 - 70 * k, Y_ + 12 + 330 * k * k; linha(cr, [(x, y), (x - 6, y + 26)], H("#8FD3F5"), 9)
    return plano(cen(S.quintal_jorge, "#7A4A50", .76), [a, agua, cen(lambda c, t, d: S.portao(c, t, d, .95), "#1E3440", 1.0)], cam=(540, 1090, 1.04), livre=True)


def espelhao(dentro, manga, pele, y=800, r=360, treme=lambda t: 0):
    """espelho de mao gigante: dentro(cr, t) desenha com origem no centro do vidro."""
    def f(cr, t, d):
        q = treme(t); cr.save(); cr.translate(540 + q, y); cr.rotate(-.05); cr.save(); cr.translate(50, r - 20); B._tubo(cr, [(0, 0), (56, 330)], 74, H("#F2B632")); cr.restore(); circ(cr, 0, 0, r + 50, H("#F2B632"), lw=12); cr.save(); cr.new_path(); cr.arc(0, 0, r, 0, 6.3); cr.clip()
        cr.save(); cr.rotate(.05); dentro(cr, t); cr.restore(); poly(cr, [(-r, -60), (-60, -r), (70, -r), (-r, 90)], (1, 1, 1), stroke=False, alfa=.26); cr.restore(); cr.new_path(); cr.arc(0, 0, r, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke(); cr.restore(); braco_entra(cr, 930, 2000, 636 + q, y + 630, manga, pele, 160, .5)
    return f


@pl(44.185, "coracao:-24@44.25~0.5", clima="poente")
def viu_tudo():                                                                # no espelho dele: os dois meninos na gangorra
    g = S.gangorra(lambda t: .17 * sen(t * 9)); pt = g[1]
    k = [V(L, lambda t, d, l=l: pt(t, l)[0] + l * 26, lambda t, d, l=l: pt(t, l)[1] + 112, 1.0, P(be=140, bd=140, ae=-20, ad=-20), expr="riso", vira=-l, agacha=lambda t, d, l=l: 72 - max(0, l * -.17 * 370 * sen(t * 9)) * .5, anda=False, idle=.4) for L, l in ((LEO, -1), (N, 1))]
    def dentro(cr, t): cr.scale(.66, .66); cr.translate(-540, -1430); S.parque(cr, t, 1, False, True); g[0](cr, t, 1); [q.desenhar(cr, t, 1) for q in k]
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.5, 1.5), c.translate(-700, -1150), S.quintal_jorge(c, t, d), c.restore()), "#7A4A50", .6, .14, (1, .9, .75)), [espelhao(dentro, J["camisa"], J["pele"], treme=lambda t: 7 * sen(t * 40) * k01(t, 44.42, 44.66))], cam=C0)


@pl(44.699, "risadas_criancas:-31@44.699~0.6", "portao_range:-34@44.75~0.3", clima="poente")
def do_portao():                                                               # visto da rua: ele agarrado na grade do portao, e os dois brincando na frente dele
    w = lambda t: .15 * sen(t * 10 + .6); g = S.gangorra(w, x=540, y=1640, w=400); pt = g[1]
    k = [V(L, lambda t, d, l=l: pt(t, l)[0] + l * 26, lambda t, d, l=l: pt(t, l)[1] + 112, 1.0, P(be=130, bd=130, ae=-20, ad=-20), expr="riso", vira=-l, agacha=lambda t, d, l=l: 72 - max(0, -l * w(t) * 400) * .5, anda=False, idle=.4) for L, l in ((LEO, -1), (N, 1))]
    a = V(J, 540, 1580, 1.06, at((44.699, P(be=52, bd=52, ae=-118, ad=-118, frente=(True, True), expr="surpreso", olhar=(-.6, .6))), (44.92, P(be=52, bd=52, ae=-118, ad=-118, frente=(True, True), expr="aliviado", olhar=(.6, .6), cab=5), .16), (45.23, P(be=52, bd=52, ae=-118, ad=-118, frente=(True, True), expr="triste", olhar=(-.4, .6), cab=-5), .16)), idle=.3, sombra=False)
    pos = []
    def jorge(cr, t, d): a.desenhar(cr, t, d); pos[:] = [mao(cr, -1), mao(cr, 1)]
    def grade(cr, t, d):
        c = H("#2F4F5C"); xs = [540 + i * 92 for i in range(-9, 10)]
        for x in xs: y0 = 1096 - 18 * math.cos((x - 540) / 540 * 1.57); linha(cr, [(x, y0), (x, 1600)], B.LINHA, 30); linha(cr, [(x, y0), (x, 1600)], c, 18); poly(cr, [(x - 20, y0), (x, y0 - 46), (x + 20, y0)], H("#F2C230"), lw=6)
        for y in (1150, 1530): rrect(cr, -320, y, 1740, 28, 6, c, lw=6)
        rrect(cr, 704, 1196, 140, 90, 12, H("#FFF6DC"), lw=8); texto(cr, "27", 774, 1264, 68, B.LINHA)
        for x, y in pos: circ(cr, x, y, 34, J["pele"], lw=8); [linha(cr, [(x - 22, y + q), (x + 22, y + q)], esc(J["pele"], .3), 5) for q in (-10, 8)]
    chao = cen(lambda c, t, d: (S.faixa(c, 1590, "#D9C0A0"), S.faixa(c, 1660, "#C2A088"), [S.pegada(c, -40 + i * 100, 1850 + 24 * (i % 2), -1.57, 1.0, "#8A6A5E", .7) for i in range(12)]), "#7A4A50", .8)
    return plano(cen(S.quintal_jorge, "#7A4A50", .76), [jorge, cen(grade, "#1E3440", 1.0), chao, g[0]] + k, cam=(540, 1190, 1.10), livre=True)


@pl(45.473, "suspiro:-28@45.50~0.5", clima="poente", cortes=[(45.81, (540, 860, 1.26))])
def quase_fala():                                                              # a boca treme antes do nome sair
    a = V(J, 540, 830 + 610 * 2.55, 2.55, at((45.473, P(expr="surpreso", olhar=(.7, .5), cab=5)), (45.64, P(expr="vergonha", olhar=(0, .5), cab=0), .16), (45.82, P(expr="vergonha", olhar=(0, .1), cab=0, peito=.6), .12)), sombra=False, idle=.25, lagrima=lambda t, d: t > T(45.86))
    return plano(cen(lambda c, t, d: (S.ceu_(c, "#F6A56A", "#FFE1A8", 1900), circ(c, 830, 420, 170, H("#FFF0B8"), stroke=False, alfa=.9), S.portao(c, t, d, 0.0, "#4F7280")), "#5E5060", .8, .10, (1, .85, .6)), [a], cam=C0)


@pl(46.402, "magia_sobe:-26@46.50~0.6", "plic:-28@46.99", clima="poente")
def valdir():                                                                  # o nome sai da boca leve, em letras de ouro (o contrario do BURRO)
    def letras(cr, t, d):
        for i, c in enumerate("VALDIR"):
            q = 46.52 + .055 * i + (.06 if i > 2 else 0); k = k01(t, q, q + .24)
            if k > 0: e = (.12 + .92 * k ** 1.2) * (1 + .10 * sen(3.14 * k)); fl = 14 * sen(t * 6 + i * .9) * k; cr.save(); cr.translate(540 + (-2.2, -1.17, -.24, .69, 1.44, 2.17)[i] * 178 * k ** .7, 930 - 480 * (1 - (1 - k) ** 2) + 26 * abs(i - 2.5) * k + fl); cr.rotate((i - 2.5) * .07 * k + .03 * sen(t * 5 + i)); cr.scale(e, e); texto(cr, c, 0, 84, 226, H("#FFD24A"), contorno=B.LINHA, lw=34); cr.restore()
    def choro(cr, t, d):                                                         # a lagrima desce ate o bigode
        k = k01(t, 46.75, 47.10); Y = -120 + 1010 * k * k; cr.new_path(); cr.move_to(905, Y - 120); cr.curve_to(985, Y, 965, Y + 78, 905, Y + 78); cr.curve_to(845, Y + 78, 825, Y, 905, Y - 120); B.fill_stroke(cr, H("#9AD4F5"), lw=12); ellipse(cr, 882, Y + 16, 13, 26, (1, 1, 1), stroke=False, alfa=.8)
    return plano(bocao(J, janela=(T(46.46), T(47.10))), [choro, letras, pisca([(190, 330), (880, 300), (560, 260), (330, 640), (760, 650)], T(46.74), .42, 54, H("#FFF3B0"))], cam=C0)


# ==================================================================== 13. Era o irmao dele. Moram na mesma rua. Quarenta anos sem se falar por causa de um fusca
@pl(47.190, "camera:-24@47.20", "ov_corte:-20@47.73", "papel_amassa:-22@47.77", clima="dentro", cortes=[(47.73, C0)])
def irmao():                                                                   # os dois irmaos na mesma foto. rasga
    h = T(47.73)
    def f(cr, t, d):
        u = t - h; e = B.pop(t, -.04, .2); tr = 5 * sen(t * 60) * k01(t, 47.43, 47.71)
        for l, L in ((-1, J), (1, VD)):
            q = 0 if u < 0 else (1 - math.exp(-u * 13)); dx = l * 104 * q; cr.save(); cr.translate(540 + dx + tr * l, 850 + 40 * q); cr.rotate(l * .16 * q + (.045 * sen((t - .05) * 9) if u < 0 else .03 * sen(t * 8 + l))); cr.scale(1.6 * e, 1.6 * e)
            foto(cr, t, l if u > 0 else 0, "triste" if u > .05 else "riso") if (u > 0 or l < 0) else None
            if u < 0 and l < 0 and 0 < k01(t, 47.25, 47.47) < 1: z_ = -420 + 840 * k01(t, 47.25, 47.47); cr.rectangle(-190, -240, 380, 380); cr.clip(); poly(cr, [(z_ - 40, 160), (z_ + 60, 160), (z_ + 200, -260), (z_ + 100, -260)], (1, 1, 1), lw=1, stroke=False, alfa=.45)
            cr.restore()
        for l, L in ((-1, J), (1, VD)): q = 0 if u < 0 else (1 - math.exp(-u * 13)); dx = l * 104 * q; braco_entra(cr, 540 + l * 640, 2000, 540 + l * 322 + dx + tr * l, 1112 + 50 * q, L["camisa"], L["pele"], 160, .66)
    return plano(raios("#E9A85C", "#F6CB8C", 540, 860), [f, estouro(540, 850, h, .34, 420), papelada(540, 850, h, 18, 900, ("#FFFFFF", "#FFF3D8", "#F6D79A"), 24, 1.0)], cam=C0)


@pl(48.271, "porta_abre:-34@48.29", "janela_fecha:-21@48.83", "bate_porta:-26@48.83", "encaixe:-24@48.95", "encaixe:-24@49.10", "encaixe:-22@49.26", clima="poente", cortes=[(48.53, (540, 1060, 1.36))])
def moram():                                                                   # vizinhos de muro: um ve o outro e bate a janela
    fe = lambda t: k01(t, 48.77, 48.85) ** 2
    def dentro(cr, t, l, x, y):
        L = J if l < 0 else VD; V(L, x + 6 * l, y + 268, .66, at((48.271, P(expr="feliz", olhar=(-.6, 0))), (48.49, P(expr="surpreso", olhar=(.95, 0), cab=6), .1), (48.64, P(expr="bravo", olhar=(.95, 0), cab=-4), .1)), vira=-l, sombra=False, idle=.4).desenhar(cr, t, 1)
    def bam(cr, t, d):
        for l in (-1, 1): riscos(540 + l * 245, 1035, T(48.84), .24, 12, 170, 300, lw=15)(cr, t, d)
    def muro(cr, t, d):                                                          # e o muro cresce entre as duas casas
        n = 0
        for j in range(3):
            k = k01(t, 48.90 + .08 * j, 48.96 + .08 * j)
            if k > 0:
                n = j + 1
                for i in range(2): rrect(cr, 490 + i * 52 - 18 * ((j + 1) % 2), 792 - 58 * j - 260 * (1 - k * k), 62, 54, 5, H("#B5583C" if (i + j) % 3 else "#C9705A"), lw=6)
        if n and t > T(48.96): y = 850 - 58 * sum(t > T(48.96 + .08 * j) for j in range(3)); [poly(cr, [(486 + i * 36, y), (500 + i * 36, y - 44), (516 + i * 36, y)], H("#BFE6E0"), lw=5) for i in range(3)]
    return plano(cen(lambda c, t, d: (S.gemeas(c, t, d, fe(t), dentro, T(48.84)), muro(c, t, d)), "#7A4A40", .8), [bam, poeira_pe(540, 800, T(48.96), 6, 1.1), poeira_pe(540, 684, T(49.28), 6, 1.2), poeira_pe(300, 1180, T(48.84), 6, 1.3), poeira_pe(780, 1180, T(48.84), 6, 1.3)], cam=(540, 1090, 1.03), livre=True)


@pl(49.554, "colher_panela:-26@49.71", "relogio_tique:-24@49.60~0.2", "relogio_tique:-26@49.87~0.2", "relogio_tique:-24@50.15~0.2", "relogio_tique:-26@50.33~0.2", "colher_panela:-26@50.20", clima="dentro")
def quarenta_anos():                                                           # jantam sozinhos, iguaizinhos, e os anos passam no meio
    ck = lambda t: .5 - .5 * math.cos((t - T(49.554)) * 16)
    anoq = lambda t: int(round(1986 + 40 * k01(t, 49.64, 50.36))); trocas = [T(49.64 + .63 * (a - 1986) / 40) for a in (1994, 2005, 2016)]
    def f(cr, t, d):
        n_ = idade_de(anoq(t)); u = t - ([0] + trocas)[n_]; am = -.10 * math.exp(-u * 14) * math.cos(u * 30) if n_ else 0
        for l, L, c in ((0, (JM, J1, J2, J)[n_], "#E2553F"), (1, (VM, V1, V2, VD)[n_], "#2E8BE0")):
            cr.save(); cr.rectangle(l * 540, 0, 540, 1920); cr.clip(); x = 270 + l * 540; k = ck(t); s_, y_ = (1.12, 1690) if n_ else (1.20, 1592)
            colher = lambda cr, hx, hy: (linha(cr, [(hx, hy), (hx - 34, hy - 58)], B.LINHA, 17), linha(cr, [(hx, hy), (hx - 34, hy - 58)], H("#DDE3EC"), 9), ellipse(cr, hx - 40, hy - 68, 21, 14, H("#DDE3EC"), lw=5))
            V(L, x, y_, s_, P(amassa=am, bd=52 + 10 * k, ad=-(70 + 74 * k), be=30, ae=-40, frente=(False, True), curva=6 - 5 * k, cab=5 - 5 * k, olhar=(0, .8 - .4 * k), expr="triste"), vira=1, sombra=False, idle=.1, mao_d=colher).desenhar(cr, t, d); S.mesa(cr, x, c, t); cr.restore()
        rrect(cr, 531, -20, 18, 1980, 2, (1, 1, 1), lw=8)
        for tr in trocas: estouro(270, 1000, tr, .3, 230)(cr, t, d); estouro(810, 1000, tr, .3, 230)(cr, t, d)
        ano = anoq(t); v = abs(sen(t * 46)) if ano < 2026 else 1
        rrect(cr, 330, 560, 420, 190, 30, H("#2B2338"), lw=12); rrect(cr, 352, 582, 376, 146, 18, H("#FFF6DC"), lw=7); cr.save(); cr.translate(540, 656); cr.scale(1, .75 + .25 * v); texto(cr, str(ano), 0, 48, 136, H("#2B2338")); cr.restore(); linha(cr, [(352, 655), (728, 655)], H("#C9BBA0"), 6)
    return plano(cen(S.jantar, "#4A3A40", .8), [f], cam=(540, 1050, 1.0), livre=True)


@pl(50.423, "toc_balao:-26@50.47", "pop:-22@50.69", "ov_sopro:-30@50.76", clima="frio")
def sem_oi():                                                                  # por cima do muro: quase sai um oi, o balao estoura e cada um vira a cara
    h = 50.67
    def f(cr, t, d):
        for l, L in ((-1, J), (1, VD)):
            v = V(L, 540 + l * 292, 1800, 1.28, at((50.423, P(expr="surpreso", olhar=(.9, 0), cab=-4, be=14, bd=14)), (h, P(expr="bravo", olhar=(.9, 0), cab=4, be=20, bd=16, ae=-112, ad=-118, frente=(True, True)), .10), (h + .12, P(expr="bravo", olhar=(.9, -.4), cab=-7, be=20, bd=16, ae=-112, ad=-118, frente=(True, True), peito=.4), .14)), vira=(-l if t < T(h + .12) else l), sombra=False, idle=.2); v.desenhar(cr, t, d)
            k = ek(t, 50.44, 50.55); X_, Y_ = 540 + l * 250, 760
            if t < T(h):
                cr.save(); cr.translate(X_ - l * 10, Y_ + 110); cr.scale(k, k); cr.translate(l * 10, -110); poly(cr, [(l * 40 - 30, 80), (l * 40 + 34, 80), (l * 34, 178)], (1, 1, 1), lw=10); ellipse(cr, 0, 0, 176, 122, (1, 1, 1), lw=11); poly(cr, [(l * 40 - 24, 78), (l * 40 + 28, 78), (l * 36, 130)], (1, 1, 1), stroke=False); texto(cr, "OI", 0, 50, 150, B.LINHA); cr.restore()
            riscos(X_, Y_, T(h), .22, 11, 90, 250, lw=15)(cr, t, d); papelada(X_, Y_, T(h), 9, 620, ("#FFFFFF", "#F4F1EA"), 34, .7)(cr, t, d)
    def muro(cr, t, d): S.muro_tijolo(cr, 492, 1090, 2000, 2, 50); [poly(cr, [(480 + i * 38, 1070), (494 + i * 38, 1022), (512 + i * 38, 1070)], H("#BFE6E0"), lw=5) for i in range(4)]
    def quintais(cr, t, d):
        S.ceu_(cr, "#6A6FA8", "#E8C4B0", 1100); nuvens(260, 2)(cr, t, d)
        for l, c, te, fl in ((-1, "#7FBF9A", "#2B6B4A", "#F2879B"), (1, "#F2A868", "#A8502E", "#F2C230")):
            cr.save(); cr.translate(540, 0); cr.scale(l, 1); rrect(cr, 330, 640, 560, 900, 2, H(c), lw=8); poly(cr, [(296, 646), (380, 470), (900, 470), (900, 646)], H(te), lw=8); [linha(cr, [(312 + 40 * i, 602 - 44 * i), (900, 602 - 44 * i)], esc(H(te), .25), 6) for i in range(3)]; S.janela(cr, 400, 760, 190, 220, luz="#FFE29A"); cr.restore()
            rrect(cr, 540 if l > 0 else -320, 1500, 860, 900, 0, H("#8FB87A" if l < 0 else "#C9B36A"), lw=8); [(linha(cr, [(540 + l * q, 1500), (540 + l * q, 1440)], H("#3E8E6B"), 9), circ(cr, 540 + l * q, 1430, 24, H(fl), lw=6), circ(cr, 540 + l * q, 1430, 8, H("#FFF6DC"), stroke=False)) for q in (120, 480)]
    return plano(cen(quintais, "#4E4A6A", .76), [f, cen(muro, "#5A3040", 1.0)], cam=C0)


MAOY = 1390                                                                    # altura em que os dois seguram o fusca


@pl(51.210, "saco_arrasta:-24@51.22~0.7", "linha_puxao:-24@51.42~0.4", clima="sepia")
def cabo_guerra():                                                             # lembranca de 1986: e meu! e meu! o fusca na mao dos dois
    w = lambda t: sen(t * 17); est = lambda t: .04 + .13 * k01(t, 51.22, 51.66) + .05 * abs(w(t)); s = 1.16
    cx = lambda t: 540 + 24 * w(t); hw = lambda t: 236 * .70 * (1 + est(t)); inc = lambda t, l: -9 - 5 * w(t) * -l
    def carro_(cr, t, d): cr.save(); cr.translate(cx(t), MAOY + 40); cr.rotate(.05 * sen(t * 17 + 1)); cr.scale(.70 * (1 + est(t)), .70 * (1 - est(t) * .7)); desenha_fusca(cr, t, "#4FA3E3"); cr.restore()
    def braco(l, lado, i): return lambda t, d: alcance(JM, s, -l * 96, MAOY - 1700, lado, -l, 14, giro=.85, inclina=inc(t, l))[i]
    m = [V(L, lambda t, d, l=l: cx(t) + l * (hw(t) + 90), 1700, s, P(agacha=14, expr="bravo", olhar=(.9, .1), cab=-4), vira=-l, anda=False, pernas_x=(-14, 60), idle=0, inclina=lambda t, d, l=l: inc(t, l), giro=.85, be=braco(l, -1, 0), ae=braco(l, -1, 1), bd=braco(l, 1, 0), ad=braco(l, 1, 1)) for L, l in ((JM, -1), (VM, 1))]
    def dedos(cr, t, d): [circ(cr, cx(t) + l * (hw(t) - 6), MAOY + dy, 29, L["pele"], lw=7) for L, l in ((JM, -1), (VM, 1)) for dy in (-16, 22)]
    return plano(cen(S.oficina, "#3E4660", .8), m + [carro_, dedos] + [poeira_pe(170 + 740 * (i % 2), 1716, .05 + .10 * i, 6, 1.3) for i in range(7)], cam=(540, 1330, 1.0), livre=True)


@pl(51.672, "cano_quebra:-21@51.70", "impacto:-28@51.90", clima="sepia")
def racha():                                                                   # o fusca parte no meio e, desde esse dia, um deu as costas pro outro
    h, q, vr, s = T(51.70), T(51.90), T(52.07), 1.16; sp = lambda t: 1 - math.exp(-max(0, t - h) * 11)
    def lado(l, L):
        ar = [alcance(L, s, -l * 96, MAOY - 1700, z, -l, giro=.85) for z in (-1, 1)]; hx = 236 * .70 * 1.2 + 90
        def f(cr, t, d):
            k = sp(t); c = t > vr; u = t - vr; X_ = 540 + l * (hx - 33 + 76 * k) if not c else 540 + l * (hx + 43 - (hx - 119) * ease(min(1, u / .12)))
            a = V(L, X_, 1700, s, P(be=ar[0][0], ae=ar[0][1], bd=ar[1][0], ad=ar[1][1], expr="surpreso" if not c else "bravo", olhar=(.8, .1 if not c else -.2), cab=0 if not c else -7, agacha=18 * k * (t < vr)), vira=l if c else -l, anda=False, idle=.1, sem=1.4 + l * .2, giro=.85, inclina=(-14 * k * math.exp(-max(0, t - q) * 9)) if not c else -3, pulo=60 * sen(3.14 * k01(t, 51.70, 51.90)) if not c else 0, amassa=-.10 * math.exp(-max(0, u if c else t - q) * 11) * math.cos(max(0, u if c else t - q) * 28) if t > q else 0)
            a.desenhar(cr, t, d); py = MAOY + 40 - (60 * sen(3.14 * k01(t, 51.70, 51.90)) if not c else 0)
            if not c: cr.save(); cr.translate(X_ - l * 90, py); cr.rotate(l * .30 * k + .05 * sen(t * 40) * k); cr.scale(.70, .70); cr.translate(-l * 236, 0); S.meio_fusca(cr, t, l); cr.restore(); hands = X_ - l * 96
            else: cr.save(); cr.translate(X_ + l * 78, py); cr.rotate(-l * .10); cr.scale(.70 * -1, .70); S.meio_fusca(cr, t, -l) if False else (cr.scale(-1, 1), S.meio_fusca(cr, t, l)); cr.restore(); hands = X_ + l * 104
            [circ(cr, hands, py - 40 + dy, 29, L["pele"], lw=7) for dy in (-16, 22)]
        return f
    return plano(cen(S.oficina, "#3E4660", .8), [lado(-1, JM), lado(1, VM), estouro(540, MAOY - 40, h, .4, 420), papelada(540, MAOY - 40, h, 20, 1000, ("#4FA3E3", "#C9CED8", "#CDEBF7"), 30, 1.2), poeira_pe(200, 1716, q, 7, 1.4), poeira_pe(880, 1716, q, 7, 1.4)], cam=(540, 1350, 1.02), livre=True)


# ==================================================================== 14. O seu Jorge respirou fundo e saiu andando. De costas, do jeito dele
def segura_foto(lado, s=.36, r=.08, flip=1, dy=-34):
    return lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy + dy), cr.rotate(r), cr.scale(s * flip, s), foto(cr, 0, lado), cr.restore(), circ(cr, hx, hy, 30, J["pele"], lw=7)) and None


@pl(52.410, "gaveta_fecha:-26@52.50", "papel_amassa:-28@52.65~0.3", "brilho:-28@52.76~0.4", clima="dentro")
def gaveta_abre():                                                             # a gaveta do comeco abre de novo, e ele tira a meia foto la de dentro
    g = S.gaveta(foto, 1.0, tira=lambda t: ek(t, 52.63, 52.98))
    def f(cr, t, d): g(cr, 1.0 + .17 * (1 - ek(t, 52.44, 52.59)), d); a = ek(t, 52.55, 52.67); X._grad(cr, 540, 900, 30, 620, (1, .93, .62), .42 * a, 0) if a > 0 else None
    def pega(cr, t, d):                                                          # a mao entra, pega e traz pra perto
        k = ek(t, 52.63, 52.98); v = k01(t, 52.53, 52.63) if t < T(52.63) else 1
        X_, Y_ = 540 - 30 * k, 1020 - 130 * k; s_ = .98 + .62 * k
        if k > 0: cr.save(); cr.translate(X_, Y_); cr.rotate(-.12 + .17 * k); cr.scale(s_, s_); rrect(cr, -205, -250, 205, 530, 12, (.1, .04, .05), stroke=False, alfa=.25 * k); foto(cr, t, -1); cr.restore()
        if v > 0: hx, hy = X_ - 62 * s_ + 240 * (1 - v), Y_ + 218 * s_ + 720 * (1 - v); braco_entra(cr, 1010, 2150, hx, hy, J["camisa"], J["pele"], 150, .58)
    return plano(cen(f, "#3A1E1E", .95), [pega, pisca([(300, 640), (760, 700), (330, 980), (720, 1010)], T(52.76), .45, 50, H("#FFF3B0"))], cam=C0)


@pl(53.058, "vento:-26@53.12~0.6", "pop:-22@53.56", "plic:-24@53.74", "suspiro:-24@53.79~0.3", clima="frio")
def respira():                                                                 # enche o peito ate o botao pular
    k = lambda t: ek(t, 53.14, 53.50); so = lambda t: ek(t, 53.65, 53.95); h = T(53.56)
    a = V(J, 540, 1790, 1.36, at((53.058, P(expr="triste", olhar=(-.6, .8), bd=40, ad=-92, frente=(False, True), cab=4)), (53.17, P(expr="sono", bd=40, ad=-92, frente=(False, True), cab=-8, curva=-5), .2), (53.56, P(expr="surpreso", bd=40, ad=-92, frente=(False, True), cab=-3, olhar=(-.4, .7)), .08), (53.79, P(expr="serio", bd=40, ad=-92, frente=(False, True), cab=3), .14)), idle=0, mao_d=segura_foto(-1), peito=lambda t, d: 4.2 * k(t) * (1 - so(t)), amassa=lambda t, d: .07 * k(t) * (1 - so(t)))
    def ar_(cr, t, d):
        if t < T(53.53):
            for i in range(12): a0 = i * 2.4; u = (t * 2.6 + i / 12) % 1; r = 620 * (1 - u) + 150; x, y = 540 + r * math.cos(a0), 960 + r * .8 * sen(a0); linha(cr, [(x, y), (540 + (r + 70 * (1 - u) + 14) * math.cos(a0), 960 + (r + 70 * (1 - u) + 14) * .8 * sen(a0))], (.85, .92, 1), 8, .65 * u)
    def botao(cr, t, d):
        u = t - h
        if u >= 0 and u < .5: s_ = 1 + 6.5 * u; cr.save(); cr.translate(560 + 620 * u, 1330 - 900 * u + 500 * u * u); cr.rotate(u * 16); circ(cr, 0, 0, 20 * s_, H("#FFF1D0"), lw=6 * min(2, s_)); [circ(cr, x * s_, y * s_, 3.4 * s_, B.LINHA, stroke=False) for x in (-6, 6) for y in (-6, 6)]; cr.restore()
    return plano(cen(S.corredor(lambda t: 0), "#150E26", .8), [ar_, a, riscos(556, 1330, h, .2, 9, 40, 130, lw=11), botao], cam=C0)


@pl(54.011, "porta_abre:-26@54.10", "passos:-26@54.37~0.6", "magia_sobe:-34@54.14~0.5", clima="poente")
def abre_porta():                                                              # abre a porta e sai de re, olhando pra casa que fica
    k = lambda t: ek(t, 54.10, 54.34)
    a = V(J, 540, lambda t, d: 1800 - 262 * k01(t, 54.34, 55.14), lambda t, d: 1.18 - .42 * k01(t, 54.34, 55.14), at((54.011, P(expr="serio", bd=38, ad=-92, frente=(False, True), olhar=(0, 0))), (54.36, P(expr="feliz", bd=38, ad=-92, frente=(False, True), olhar=(0, 0)), .16)), fundo_z=True, cad=2.1, mao_d=segura_foto(-1))
    halo = lambda cr, t, d: X._grad(cr, 540, 1050, 60, 760, (1, .85, .5), .55 * k(t), 0)
    return plano(cen(S.corredor(k), "#150E26", .8), [halo, a], cam=(540, 1080, 1.10))


@pl(55.144, "passos:-26@55.18~0.6", "vizinhos_oh:-28@55.28~0.5", clima="poente")
def rua_tarde():                                                               # a rua toda na janela pra ver
    a = costas_lado(J, 300, 700, 54.99, 56.1, 1740, 1.12, expr="serio", mao_d=segura_foto(-1, .36, .08, -1), pose=P(bd=40, ad=-112, frente=(False, True)))
    def jan(cr, t, i, x, y): V({1: ZE, 2: VO, 4: MAE, 5: PR}.get(int(x // 168), ZE), x, y + 300, .56, P(expr="surpreso"), vira=1 if i == 1 else -1, sombra=False).desenhar(cr, t, 1)
    k = [V(LEO, 150, 1500, .70, at((55.144, P(expr="surpreso")), (55.37, P(**dict(APONTA, expr="riso")), .14)), vira=1, olhar=(.9, 0)), V(LARA, 918, 1500, .70, at((55.144, P(expr="feliz")), (55.54, P(be=60, bd=60, ae=-96, ad=-96, frente=(True, True), expr="riso")), ), vira=-1, olhar=(.9, 0))]
    return plano(cen(lambda c, t, d: S.rua(c, t, d, True, placa=False, gente=jan), "#4A3558", .72), k + [a], cam=(540, 1085, 1.06), livre=True)


@pl(56.024, "passos:-24@56.05~0.4", "chinelo:-26@56.05", "chinelo:-26@56.16", clima="poente", cortes=[(56.33, None)])
def jeito():                                                                   # o passo dele: arrasta, arrasta, e o espelho na frente
    a = costas_lado(J, 440, 610, 55.94, 56.39, 1710, 1.15); b_ = V(J, 625, 820 + 610 * 1.95, 1.95, at((56.024, P(expr="serio", be=62, ae=92, olhar=(-.9, -.3), bd=36, ad=-92, frente=(False, True), cab=-4)), (56.52, P(expr="feliz", be=62, ae=92, olhar=(-.9, -.3), bd=36, ad=-92, frente=(False, True), cab=3), .16)), sombra=False, idle=.4, mao_e=espelhinho(J["pele"], J["iris"], (.93, .92, .9)), mao_d=segura_foto(-1), pulo=lambda t, d: 12 * abs(sen(t * 10)))
    fu1, fu2 = cen(lambda c, t, d: S.pes(c, t, d, "#C98A9A", "#B5738A", "#A97A86"), "#5E3A5A", .8), cen(lambda c, t, d: S.rua(c, t, d, True, placa=False), "#4A3558", .72)
    def f(cr, t, d):
        if t < T(56.33): fu1(cr, t, d); a.desenhar(cr, t, d); [poeira_pe(430 + 90 * i, 1716, .04 + .2 * i, 8, 1.4)(cr, t, d) for i in range(3)]
        else: cr.save(); cr.translate(540, 900); cr.scale(1.5, 1.5); cr.translate(-(640 - 90 * k01(t, 56.33, 56.77)), -1180); fu2(cr, t, d); cr.restore(); b_.desenhar(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (520, 1640, 3.3) if t < T(56.33) else C0, livre=True)


# ==================================================================== 15. So que, da outra ponta da rua, vinha outro velho. Tambem de costas
esp_v = espelhinho(VD["pele"], VD["iris"], (.93, .92, .9), "#2E8BE0")


def no_morro(t, d=1):
    """Valdir de costas subindo por tras do morro (so silhueta)."""
    return V(VD, 540, lambda t, d: 1372 + 330 * (1 - ek(t, 56.92, 57.75)), .62, P(be=16, bd=112, ad=48), costas=True, fundo_z=True, cad=2.0, mao_d=esp_v, sombra=False)


def silh_morro(cr, t, d, a=[None]):
    a[0] = a[0] or no_morro(0); cr.save(); cr.rectangle(-300, -300, 1700, 1300 + 372); cr.clip(); silhueta(a[0], "#2B1642")(cr, t, d); cr.restore()


@pl(56.780, "trovao:-34@56.78~0.7", "passaro_canto_triste:-32@56.97~0.6", clima="poente")
def horizonte():                                                               # alguem sobe por tras do morro, contra o sol
    def som(cr, t, d):                                                         # a sombra dele desce a rua
        k = ek(t, 57.02, 57.63); cr.new_path(); cr.move_to(500, 1374); cr.line_to(580, 1374); cr.line_to(580 + 150 * k, 1374 + 600 * k); cr.line_to(500 - 150 * k, 1374 + 600 * k); cr.close_path(); cr.set_source_rgba(.10, .04, .20, .45 * k); cr.fill()
    return plano(cen(S.morro, "#2A1840", .8), [som, silh_morro, silhueta(passaros(700, 4, 420, .1, .8, 1), "#5B2A55")], cam=(540, 1090, 1.05), livre=True)


@pl(57.610, "passos:-28@57.64~0.7", "ov_sopro:-32@57.77", clima="poente", cortes=[(58.01, (590, 1078, 2.5))])
def outra_ponta():                                                             # o Jorge vai de costas e nao ve: la no fim da rua, alguem vem vindo de costas tambem
    a = V(J, lambda t, d: 300 + 8 * sen(t * 8), lambda t, d: 1800 - 40 * k01(t, 57.60, 58.24), 1.36, at((57.610, P(expr="feliz", olhar=(-.5, 0), be=16, bd=52, ad=-112, frente=(False, True))), (57.82, P(expr="feliz", olhar=(-.8, -.1), be=16, bd=52, ad=-112, frente=(False, True), cab=-5), .16)), anda=False, andar=lambda t, d: -t * 2.0 - .01, fundo_z=True, mao_d=None)
    def meia(cr, t, d): X_, Y_ = mao(cr, 1); cr.save(); cr.translate(X_ + 8, Y_ - 40); cr.rotate(.10); cr.scale(.42, .42); foto(cr, t, -1); cr.restore(); circ(cr, X_, Y_, 32, J["pele"], lw=8)
    z = V(VD, lambda t, d: 596 + 4 * sen(t * 9), lambda t, d: 1110 + 26 * k01(t, 57.60, 58.25), lambda t, d: .20 + .055 * k01(t, 57.60, 58.25), P(be=16, bd=112, ad=48), costas=True, anda=False, andar=lambda t, d: t * 1.9 + .01, fundo_z=True, mao_d=esp_v, sombra=False)
    def som(cr, t, d): x, y, _ = z.pos(t, d); poly(cr, [(x - 16, y), (x + 16, y), (x + 60, y + 190), (x - 40, y + 190)], (.16, .06, .26), stroke=False, alfa=.38)
    return plano(cen(S.rua_funda, "#4A2E5E", .8), [som, silhueta(z, "#2B1642"), a, meia], cam=(540, 1130, 1.02), livre=True)


@pl(58.247, "ov_batida:-26@58.247", "ov_batida:-24@58.52", "ov_batida:-22@58.92", "brilho:-26@58.99~0.3", clima="poente", cortes=[(58.52, (540, 1190, 2.3)), (58.92, (600, 1040, 3.0))])
def quem_e():                                                                  # tres cortes na silhueta, que vem andando de costas: quem e?
    v = V(VD, lambda t, d: 540 + 7 * sen(t * 8.5), 1376, lambda t, d: .62 * (1 + .07 * t), P(be=16, bd=112, ad=48), costas=True, anda=False, andar=lambda t, d: t * 1.45 + .01, fundo_z=True, mao_d=esp_v, sombra=False, pulo=lambda t, d: 12 * abs(sen(t * 8.5)), cab=lambda t, d: 5 * sen(t * 8.5 - .6)); s = silhueta(v, "#2B1642")
    def sil(cr, t, d): cr.save(); cr.rectangle(-300, -300, 1700, 1672); cr.clip(); s(cr, t, d); cr.restore()
    def luzinha(cr, t, d):                                                       # o espelho pisca na mao dele
        k = k01(t, 58.96, 59.20)
        if 0 < k < 1: x, y = onde(v, t); brilho4(cr, x + 14, y - 92, 58 * sen(3.14 * k), (1, 1, .85), 1, .5 * k)
    return plano(cen(S.morro, "#2A1840", .8), [sil, luzinha, silhueta(passaros(640, 3, 300, -1.2, .7, 1), "#5B2A55")], cam=(540, 1180, 1.4), livre=True)


@pl(59.209, "letra_plin:-24@59.23", "passos:-28@59.30~0.6", clima="poente")
def outro_velho():                                                             # a cor volta: outro velho, outro espelho
    si = lambda t: 1 - ek(t, 59.23, 59.43)
    a = V(VD, 580, 830 + 610 * 1.72, 1.72, at((59.209, P(expr="serio", bd=62, ad=92, olhar=(.9, -.3), be=14, cab=4)), (59.59, P(expr="surpreso", bd=62, ad=92, olhar=(-.2, 0), be=14, cab=-4), .14)), sombra=False, idle=.4, mao_d=esp_v, pulo=lambda t, d: 12 * abs(sen(t * 9)), x=None) if False else V(VD, 470, 830 + 610 * 1.72, 1.72, at((59.209, P(expr="serio", bd=62, ad=92, olhar=(.9, -.3), be=14, cab=4)), (59.59, P(expr="surpreso", bd=62, ad=92, olhar=(-.1, 0), be=14, cab=-4), .14)), sombra=False, idle=.4, mao_d=esp_v, pulo=lambda t, d: 12 * abs(sen(t * 9)))
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.35, 1.35), c.translate(-540, -1010), S.morro(c, t, d), c.restore()), "#2A1840", .8), [silhueta(a, "#2B1642", si), estouro(470, 830, T(59.25), .4, 460)], cam=C0)


def meia_tela(fundo, atores, cx, cy, z):
    def f(cr, t, d): cr.save(); B.camera(cr, cx, cy, z); fundo(cr, t, d); [q.desenhar(cr, t, d) if hasattr(q, "desenhar") else q(cr, t, d) for q in atores]; cr.restore()
    return f


@pl(60.114, "passos:-24@60.15~1.0", clima="poente")
def pes_iguais():                                                              # mesmo passo, dos dois lados da rua
    p1, p2 = cen(lambda c, t, d: S.pes(c, t, d, "#8FBFA6", "#6FA58A", "#E3CDA6"), "#3E6B56", .8), cen(lambda c, t, d: S.pes(c, t, d, "#EFB07A", "#D9925A", "#E3CDA6"), "#8A4A2E", .8)
    a = costas_lado(J, 408, 640, 60.04, 60.64, 1705, 1.15); b_ = costas_lado(VD, 672, 440, 60.04, 60.64, 1705, 1.15, dir=-1)
    return plano(None, [divide(meia_tela(p1, [a] + [poeira_pe(430 + 110 * i, 1712, .04 + .2 * i, 7, 1.3) for i in range(3)], 540, 1610, 2.2), meia_tela(p2, [b_] + [poeira_pe(650 - 110 * i, 1712, .04 + .2 * i, 7, 1.3) for i in range(3)], 540, 1610, 2.2))], cam=C0)


@pl(60.549, "ov_pisca:-28@60.60", "ov_pisca:-28@60.93", clima="poente")
def espelhos_iguais():                                                         # e o mesmo jeito de olhar pra tras
    ps = lambda: at((60.549, P(expr="serio", bd=62, ad=92, olhar=(.9, -.3), be=14, cab=3)), (60.71, P(expr="pensativo", bd=62, ad=92, olhar=(.9, -.3), be=14, cab=-5), .14), (60.98, P(expr="feliz", bd=62, ad=92, olhar=(.9, -.3), be=14, cab=3), .14)); pu = lambda t, d: 10 * abs(sen(t * 9))
    a = V(J, 440, 940 + 610 * 1.62, 1.62, ps(), sombra=False, idle=.2, pulo=pu, mao_d=espelhinho(J["pele"], J["iris"], (.93, .92, .9))); b_ = V(VD, 640, 752 + 610 * 1.42, 1.42, ps(), vira=-1, sombra=False, idle=.2, pulo=pu, mao_d=esp_v)
    r1, r2 = raios("#6FBF97", "#9FDDBB", 540, 960), raios("#F0A05A", "#F8C48E", 540, 960)
    return plano(None, [divide(lambda cr, t, d: (r1(cr, t, d), a.desenhar(cr, t, d)) and None, lambda cr, t, d: (r2(cr, t, d), b_.desenhar(cr, t, d)) and None)], cam=C0)


# ==================================================================== 16. O Valdir tambem devia
@pl(61.240, "assobio_mao:-32@61.27~0.4", clima="poente", cortes=[(61.77, None)])
def valdir_devia():                                                            # disfarca na frente; atras, a outra metade da foto
    a = V(VD, 540, 830 + 610 * 2.3, 2.3, at((61.220, P(expr="surpreso", olhar=(-.9, -.2), cab=-6)), (61.47, P(expr="surpreso", olhar=(.9, -.2), cab=6), .12)), sombra=False, idle=.2)
    b_ = V(VD, 540, 600 + 610 * 1.7, 1.7, P(be=26, ae=-96, bd=26, ad=-96, cab=4, frente=(True, True)), costas=True, sombra=False, idle=.3)
    def suor(cr, t, d): k = (t * 2.2) % 1; x, y = 800, 640 + 260 * k; cr.new_path(); cr.move_to(x, y - 48); cr.curve_to(x + 34, y, x + 27, y + 34, x, y + 34); cr.curve_to(x - 27, y + 34, x - 34, y, x, y - 48); B.fill_stroke(cr, H("#9AD4F5"), lw=9)
    fu = cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.5, 1.5), c.translate(-760, -1180), S.rua(c, t, d, True, placa=False), c.restore()), "#4A3558", .7, .06, (1, .8, .6))
    def f(cr, t, d):
        fu(cr, t, d)
        if t < T(61.77): a.desenhar(cr, t, d); suor(cr, t, d)
        else:
            b_.desenhar(cr, t, d); u = t - T(61.77); cr.save(); cr.translate(470, 1040); cr.rotate(.10 + .05 * sen(t * 7)); e = B.pop(t, T(61.77), .16); cr.scale(.98 * e, .98 * e); foto(cr, t, 1); cr.restore()
            for l in (-1, 1): circ(cr, 556 + l * 122, 1140, 50, VD["pele"], lw=10)
    return plano(None, [f], cam=C0)


@pl(62.220, "pagina:-20@62.28", "carimbo:-20@62.47", clima="dentro")
def verso():                                                                   # no verso da foto, a mesma divida
    h, Z_ = T(62.47), 2.15
    def f(cr, t, d):
        k = k01(t, 62.25, 62.40); c = math.cos(3.1416 * ease(k)); cr.save(); cr.translate(540 - 110 * Z_ * c, 740 + 12 * math.exp(-max(0, t - h) * 12) * (t > h)); cr.rotate(.04); cr.scale(max(.05, abs(c)) * Z_ * (1 if c > 0 else -1), Z_)
        if c > 0: foto(cr, t, 1)
        else:
            cr.save(); _rasgo(cr, 1); cr.clip(); rrect(cr, -220, -270, 440, 540, 14, H("#F6EBD3"), lw=9); [linha(cr, [(20, -166 + i * 62), (206, -166 + i * 62)], H("#D9C7A0"), 4) for i in range(7)]; cr.scale(-1, 1); texto(cr, "EU DEVO", -114, -158, 38, B.LINHA); texto(cr, "uma", -114, -96, 40, H("#3A62B0")); texto(cr, "desculpa", -114, -34, 36, H("#3A62B0")); cr.restore()
            cr.save(); _rasgo(cr, 1); cr.clip(); cr.new_path(); [cr.line_to(*a) for a in [(0, -272)] + RG[1:-1] + [(0, 272)]]; cr.set_source_rgb(1, 1, 1); cr.set_line_width(22); cr.stroke_preserve(); cr.restore(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke()
        cr.restore()
        if c < 0 and t > h: cr.save(); cr.translate(548, 1075); cr.rotate(-.13); cc = H("#D6312B"); e = 1 + .5 * math.exp(-(t - h) * 22); cr.scale(e, e); rrect(cr, -190, -62, 380, 124, 18, cc, stroke=False, alfa=.10); cr.new_path(); B.rrect_path(cr, -190, -62, 380, 124, 18); cr.set_source_rgb(*cc); cr.set_line_width(13); cr.stroke(); texto(cr, "NÃO PAGO", 0, 24, 66, cc); cr.restore()
        braco_entra(cr, 1180, 2050, 800, 1262, VD["camisa"], VD["pele"], 160, .5)
    return plano(raios("#F0A05A", "#F8C48E", 540, 800), [f, riscos(548, 1075, h, .24, 12, 240, 380, lw=14)], cam=C0)


# ==================================================================== 17. Nenhum dos dois tava vendo. Ate que bateram. Costas com costas, no meio da rua
@pl(62.800, "passos:-26@62.80~1.0", "ov_sopro:-34@63.27", clima="poente")
def de_drone():                                                                # vistos de cima: um de re pro outro, e ninguem ve
    y1, y2 = (lambda t: 190 + 400 * k01(t, 62.75, 63.73)), (lambda t: 1290 - 330 * k01(t, 62.75, 63.73))
    def f(cr, t, d):
        for i in range(7): S.pegada(cr, 520 + 40 * (i % 2), y1(t) - 150 - i * 74, 0, 1.0, "#9A7F86", .8); S.pegada(cr, 520 + 40 * (i % 2), y2(t) + 150 + i * 74, 3.14, 1.0, "#9A7F86", .8)
        S.de_cima(cr, 540, y1(t), JV, t, -1, 1.25); S.de_cima(cr, 540, y2(t), VL, t + .1, 1, 1.25)
        for i, (x, y, c, h) in enumerate(((392, 560, "#E2553F", "#4A3226"), (688, 700, "#F2C230", "#2A1D1A"), (392, 1010, "#2B2B38", "#4B2E22"), (688, 1090, "#F2879B", "#C8632C"), (392, 1300, "#8E7CC9", "#E8C26A"))): S.de_cima(cr, x, y - 10 * abs(sen(t * 9 + i)), c, t, 1 if y < 900 else -1, .62, False, h, "#E2A074", False)
        if t > T(63.31): [(cr.save(), cr.translate(x, y - 70), cr.scale(*(B.pop(t, T(63.31) + .07 * i, .16),) * 2), texto(cr, "!", 0, 30, 120, H("#FFD84D"), contorno=B.LINHA, lw=20), cr.restore()) for i, (x, y) in enumerate(((392, 560), (688, 700), (392, 1010)))]
    return plano(cen(S.aereo, "#5A4460", .8), [f], cam=C0)


def _embaca(cr, L, hrx=130, hry=117, t=0, **k):
    a = L.get("nevoa", 1.0)
    for l in (-1, 1): cr.new_path(); cr.arc(l * 40, 12, 37, 0, 6.3); cr.set_source_rgba(.93, .96, 1, .93 * a); cr.fill(); [linha(cr, [(l * 40 + q, 12 - 10 + 4 * abs(q) * .1), (l * 40 + q, 12 + 20 + (t * 60 + q) % 14)], (.70, .82, .93), 4, a) for q in (-16, 2, 18)]


B.EXTRAS["embaca"] = {"cabeca": _embaca}
VDE = dict(VD, extras=tuple(VD.get("extras", ())) + ("embaca",))


@pl(63.683, "ov_sopro:-28@63.70", "respingo:-30@64.08", clima="poente", cortes=[(63.99, None)])
def nao_ve():                                                                  # um com o oculos embacado, o outro com o olho cheio
    a = V(VDE, 540, 850 + 610 * 2.9, 2.9, P(expr="triste", cab=0), sombra=False, idle=.15, pulo=lambda t, d: 14 * abs(sen(t * 10)))
    b_ = V(J, 540, 850 + 610 * 2.9, 2.9, P(expr="choro", olhar=(0, .4), cab=-3), sombra=False, idle=.15, pulo=lambda t, d: 14 * abs(sen(t * 10)))
    f1, f2 = raios("#F0A05A", "#F8C48E", 540, 850), raios("#6FBF97", "#9FDDBB", 540, 850)
    def f(cr, t, d): (f1(cr, t, d), a.desenhar(cr, t, d)) if t < T(63.99) else (f2(cr, t, d), b_.desenhar(cr, t, d))
    return plano(None, [f], cam=C0)


@pl(64.523, "passos:-24@64.523~0.45", "asas_passaro:-26@64.80~0.3", clima="poente")
def ate_que():                                                                 # calcanhar com calcanhar, e o pombo no meio
    a = costas_lado(J, 190, 414, 64.37, 64.87, 1705, 1.12); b_ = costas_lado(VD, 890, 666, 64.37, 64.87, 1705, 1.12, dir=-1)
    return plano(cen(lambda c, t, d: S.pes(c, t, d, "#C98A9A", "#B5738A", "#A97A86"), "#5E3A5A", .8), [pombo(540, 1716, .95, foge=T(64.80), sem=.3), a, b_], cam=(540, 1650, 2.5), livre=True)


def par(expr1, expr2, x=116, y=1700, s=1.12, giro=.95, **k):
    """os dois irmaos, costas com costas (Jorge a esquerda olhando pra esquerda, Valdir a direita)."""
    return V(J, 540 - x, y, s, expr1, vira=-1, giro_c=giro, **dict({"giro": giro}, **k)), V(VD, 540 + x, y, s, expr2, vira=1, giro_c=giro, **dict({"giro": giro}, **k))


@pl(64.871, "impacto:-17@64.871", "bate_porta:-23@64.871", clima="poente")
def bateram():                                                                 # BAM
    am = lambda t, d: -.16 * math.exp(-t * 9) * math.cos(t * 24); p = lambda l: at((64.871, P(be=60, bd=60, ae=60, ad=60, curva=10, cab=-14, expr="surpreso", olhar=(.2, -.8))), (64.93, P(be=96, bd=112, ae=20, ad=20, curva=7, cab=8, expr="surpreso", olhar=(.3, 0), pulo=30), .12), (65.34, P(be=56, bd=66, ae=30, ad=30, curva=3, cab=0, expr="surpreso", olhar=(.2, 0)), .16))
    a, b_ = par(p(1), p(-1), x=118, idle=0, anda=False, amassa=am)
    def voa(cr, t, d):
        for l, L in ((-1, -1), (1, 1)):
            k = t; cr.save(); cr.translate(540 + l * (26 + 250 * k + 260 * k * k), 1150 - 2300 * k + 2100 * k * k); cr.rotate(l * k * 7); cr.scale(.46, .46); foto(cr, t, L); cr.restore()
    return plano(cen(lambda c, t, d: S.rua(c, t, d, True, placa=False), "#4A3558", .72), [riscos(540, 1240, 0, .32, 20, 230, 620, lw=26), a, b_, pancada(540, 1300, 0, .15, 260, "#FFD84D"), voa, poeira_pe(400, 1716, 0, 8, 1.6), poeira_pe(680, 1716, 0, 8, 1.6)], cam=(540, 1130, 1.12), livre=True)


@pl(65.669, "noite_grilos:-30@65.87~0.8", "ov_pisca:-26@66.26", clima="poente", cortes=[(66.23, (540, 1086, 1.9))])
def costas_costas():                                                           # ninguem respira: as metades descem balancando e os olhos vao virando
    p = at((65.669, P(be=16, bd=16, ae=6, ad=6, expr="surpreso", olhar=(.1, -.7), cab=-3, curva=3)), (66.05, P(be=14, bd=14, ae=6, ad=6, expr="surpreso", olhar=(.5, .2), cab=2, curva=3), .2), (66.26, P(be=12, bd=12, ae=4, ad=4, expr="medo", olhar=(-.95, 0), cab=-2, curva=2), .2), (66.55, P(be=12, bd=12, ae=4, ad=4, expr="medo", olhar=(-.95, -.05), cab=-6, curva=0), .2))
    a, b_ = par(p, p, x=122, idle=.35, anda=False)
    g = [V(L, x, 1500, .72, P(be=104, bd=104, ae=-148, ad=-148, frente=(True, True), expr="surpreso", olhar=(.5, .1)), vira=v, idle=.5, pulo=lambda t, d: 60 * math.exp(-t * 7) * abs(sen(t * 13))) for L, x, v in ((N, 176, 1), (LEO, 904, -1))]
    def cai(cr, t, d):                                                           # folha de papel: desce em zigue-zague
        for l in (-1, 1): u = t + .02; cr.save(); cr.translate(540 + l * (240 + 70 * min(1, u * 3) + 62 * sen(u * 6.5) + (170 if t > T(66.22) else 0)), 520 + 640 * u + 40 * abs(sen(u * 6.5))); cr.rotate(l * (.55 * math.cos(u * 6.5) + .2)); cr.scale(.46, .46); foto(cr, t, l); cr.restore()
    def suor(cr, t, d):                                                          # uma gota fria em cada testa
        for l, a0 in ((-1, 66.26), (1, 66.38)):
            k = k01(t, a0, a0 + .5); X_, Y_ = 540 + l * (98 + 6 * k), 878 + 226 * k * k
            if 0 < k < 1: cr.new_path(); cr.move_to(X_, Y_ - 24); cr.curve_to(X_ + 17, Y_, X_ + 14, Y_ + 17, X_, Y_ + 17); cr.curve_to(X_ - 14, Y_ + 17, X_ - 17, Y_, X_, Y_ - 24); B.fill_stroke(cr, H("#9AD4F5"), lw=5)
    olham = lambda cr, t, d: [q.desenhar(cr, t, d) for q in g] and None if t < T(66.22) else None
    return plano(cen(lambda c, t, d: S.rua(c, t, d, True, placa=False), "#4A3558", .72), [olham, a, b_, cai, suor], cam=(540, 1110, 1.06), livre=True)


@pl(66.872, "queda_folhas:-26@66.89~0.4", "encaixe:-16@67.34", "letra_plin:-22@67.35", clima="poente", cortes=[(67.29, (540, 890, 1.34))])
def junta():                                                                   # as metades caem na calcada e se encaixam
    h = T(67.34)
    def f(cr, t, d):
        k = ek(t, 66.70, 67.07); j = k01(t, 67.13, 67.34) ** 2; u = t - h; am = .06 * math.exp(-u * 10) * math.cos(u * 28) if u > 0 else 0
        for l in (-1, 1):
            if u > 0 and l > 0: continue
            dx = l * (150 * (1 - j)); cr.save(); cr.translate(540 + dx + l * 130 * (1 - k), 830 - 1250 * (1 - k) + 40 * l * (1 - j)); cr.rotate(l * (.26 * (1 - j) + 2.0 * (1 - k))); s_ = 1.35 * (1 + .5 * (1 - k)) * (1 + am)
            cr.save(); cr.scale(s_, s_); rrect(cr, -205 if l < 0 else 0, -255, 205 if u <= 0 else 440, 540, 12, (.1, .04, .2), stroke=False, alfa=.22); cr.restore(); cr.scale(s_, s_); foto(cr, t, l if u <= 0 else 0, "triste" if u <= 0 else "riso"); cr.restore()
        if u > 0: cr.save(); cr.translate(540, 830); cr.scale(1.35, 1.35); cr.new_path(); [cr.line_to(*q) for q in [(0, -268)] + RG[1:-1] + [(0, 268)]]; cr.set_source_rgba(1, 1, 1, max(.35, 1 - u * 2)); cr.set_line_width(7 + 16 * math.exp(-u * 9)); cr.stroke(); cr.restore()
    return plano(cen(S.asfalto, "#5E4A6A", .8), [f, estouro(540, 830, h, .45, 520), pisca([(330, 570), (760, 630), (300, 1050), (790, 1060)], h, .5, 48, H("#FFF3B0"))], cam=C0)


# ==================================================================== 18. E os dois viraram ao mesmo tempo
@pl(67.850, "suspiro:-30@67.87~0.4", clima="poente")
def espiam():                                                                  # um olha por cima do ombro do outro
    p = at((67.832, P(be=14, bd=14, expr="medo", olhar=(-.95, 0), cab=-4, giro=.95)), (68.00, P(be=14, bd=14, expr="triste", olhar=(-.95, -.05), cab=-7, giro=-.55), .2))
    a, b_ = par(p, p, x=252, y=850 + 610 * 1.85, s=1.85, giro=.95, idle=.15, anda=False, sombra=False); a.kw.pop("giro", None); b_.kw.pop("giro", None)
    return plano(cen(lambda c, t, d: (c.save(), c.translate(540, 900), c.scale(1.5, 1.5), c.translate(-540, -1120), S.rua(c, t, d, True, placa=False), c.restore()), "#4A3558", .7, .08, (1, .8, .6)), [a, b_], cam=C0)


@pl(68.464, "whoosh:-20@68.49", "magia_sobe:-24@68.53~0.4", clima="dentro")
def viram_dois():                                                              # os dois rodam juntos
    p = P(be=36, bd=36, ae=-92, ad=-92, expr="surpreso", frente=(True, True))
    a, b_ = girando(J, 300, 1610, 1.14, 68.49, 68.85, 1.5, p, ini=.5, idle=0), girando(VD, 780, 1610, 1.14, 68.49, 68.85, 1.5, p, ini=.5, idle=0)
    return plano(raios("#F7B733", "#FFDB7A", 540, 1000, .5), [estouro(540, 960, T(68.49), .45, 520), a, b_], cam=C0)


@pl(68.876, "coracao:-20@68.89~0.4", clima="poente")
def cara_a_cara():                                                             # quarenta anos depois, olho no olho
    ps = lambda: at((68.876, P(be=10, bd=10, expr="surpreso", olhar=(.6, 0), cab=0, giro=.95)), (68.95, P(be=10, bd=10, expr="choro", olhar=(.6, 0), cab=5, curva=3, giro=.95), .16))
    a, b_ = V(J, 282, 860 + 610 * 1.72, 1.72, ps(), vira=1, sombra=False, idle=.2), V(VD, 798, 860 + 610 * 1.72, 1.72, ps(), vira=-1, sombra=False, idle=.2)
    sol = lambda cr, t, d: (S.ceu_(cr, "#F2708A", "#FFD98A", 1900), circ(cr, 540, 860, 430, H("#FFF0B0"), stroke=False, alfa=.95), circ(cr, 540, 860, 560, H("#FFE58A"), stroke=False, alfa=.35)) and None
    return plano(cen(sol, "#8A3E62", .8), [a, b_], cam=C0)


@pl(69.240, "palmas:-20@69.27~0.6", "festa_amb:-26@69.240~0.6", "campainha:-32@69.46~0.3", clima="poente")
def abraco():                                                                  # abraco no meio da rua, e o fusca de curativo
    def janela_(cr, t, i, x, y): c = int(x // 90); V(pessoa(c, True), x, y + 196 + 22 * abs(sen(t * 10 + c)), .42, P(**dict(BRACOS_CIMA, expr="riso")), sombra=False, idle=.2, anda=False).desenhar(cr, t, 1)
    def bandeiras(cr, t, d):
        for k, (y0, y1, h) in enumerate(((330, 470, 150), (560, 420, 130))):
            pt = lambda u: (-40 + 1160 * u, y0 + (y1 - y0) * u + h * 4 * u * (1 - u) + 7 * sen(t * 6 + u * 9 + k)); ps_ = [pt(i / 26) for i in range(27)]; linha(cr, ps_, B.LINHA, 6)
            for i in range(1, 26, 2): x, y = ps_[i]; q = 9 * sen(t * 9 + i); poly(cr, [(x - 34, y), (x + 34, y), (x + 30 + q, y + 74), (x + q, y + 46), (x - 30 + q, y + 74)], hexc(("#F2647A", "#F7C948", "#4FC0E8", "#7CC96B", "#B07BE0")[(i // 2 + k) % 5]), lw=6)
    ps = lambda: at((69.240, P(be=60, bd=66, expr="choro", olhar=(.5, 0), giro=.8, giro_c=.8)), (69.32, P(be=40, bd=78, ae=-60, ad=-40, curva=2, cab=7, expr="riso", alcance=1.2, giro=.35, giro_c=.35), .12))
    a = V(J, lambda t, d: 350 + 38 * ek(t, 69.19, 69.39), 1700, 1.16, ps(), vira=1, anda=False, idle=.4)
    b_ = V(VD, lambda t, d: 730 - 38 * ek(t, 69.19, 69.39), 1700, 1.16, ps(), vira=-1, anda=False, idle=.4, frente=(False, True))
    pu = lambda i: (lambda t, d: 46 * abs(sen(t * 10 + i)))
    g = [V(L, x, y, s, P(**dict(BRACOS_CIMA, expr="riso")), vira=v, pulo=pu(i), idle=.3) for i, (L, x, y, s, v) in enumerate(((MAE, 122, 1490, .70, 1), (LARA, 262, 1500, .68, 1), (ZE, 958, 1490, .70, -1), (RAFA, 818, 1500, .68, -1)))]
    k = [V(L, x, 1860, .94, P(**dict(BRACOS_CIMA, expr="riso")), vira=v, pulo=pu(i + 2), idle=.3) for i, (L, x, v) in enumerate(((N, 152, 1), (LEO, 928, -1)))]
    return plano(cen(lambda c, t, d: S.rua(c, t, d, True, placa=False, coberto=False, gente=janela_), "#4A3558", .72), [estouro(230, 470, T(69.29), .42, 230), estouro(860, 420, T(69.42), .42, 250), estouro(520, 330, T(69.56), .30, 200), bandeiras] + g + [a, b_] + k + [papelada(540, 700, T(69.27), 60, 1500, tam=28, leque=6.28)], cam=(540, 1140, 1.0), livre=True)


# ==================================================================== 19. Pra quem voce ta devendo uma desculpa?
def bilhete_vazio(cr, t, s=1.0, pisca_=True):
    """EU DEVO uma desculpa pra ____ (o nome e com voce)."""
    cr.save(); cr.scale(s, s); rrect(cr, -330 + 14, -300 + 18, 660, 600, 20, (.3, .1, .2), stroke=False, alfa=.22); rrect(cr, -330, -300, 660, 600, 20, H("#FFFBEA"), lw=11); [linha(cr, [(-290, -110 + i * 86), (290, -110 + i * 86)], H("#BFD4EA"), 5) for i in range(4)]; [circ(cr, -270 + i * 108, -256, 14, H("#E8A62C"), lw=6) for i in range(6)]
    texto(cr, "EU DEVO", 0, -118, 108, B.LINHA); texto(cr, "uma desculpa pra", 0, -10, 70, H("#3A62B0")); on = int(t * 4) % 2 == 0
    linha(cr, [(-230, 182), (230, 182)], H("#E2553F"), 13)
    if pisca_ and on: rrect(cr, -222, 78, 14, 92, 4, H("#E2553F"), stroke=False)
    cr.restore()


@pl(69.870, "caminhao:-32@69.90~0.6", "campainha:-34@70.17~0.3", clima="dia")
def pergunta():                                                                # o Nino pergunta pra voce; atras, os irmaos passam de re no fusca
    s = 1.26; n = V(N, 322, 1800, s, at((69.856, P(expr="feliz", bd=84, ad=18, be=12)), (70.28, P(expr="serio", bd=84, ad=18, be=48, ae=-120, curva=2, cab=-4), .16), (70.59, P(expr="serio", bd=84, ad=18, be=30, ae=50, curva=3, cab=3), .16)), fala=True, idle=.35)
    def fus(cr, t, d):
        k = k01(t, 69.81, 70.88); x = -300 + 1840 * (k + .125 * sen(6.283 * k)); y = 1500; e = 1.0
        V(VD, x - 40, y - 330 * e + 610 * .56, .56, P(expr="riso", be=150 + 24 * sen(t * 14), bd=20), sombra=False, so_busto=True, vira=1, sem=1.2).desenhar(cr, t, d)
        cr.save(); cr.translate(x, y); cr.scale(-e, e); desenha_fusca(cr, t, "#4FA3E3", J, -x / 44, 0)
        for q, yy, r in ((0, -112, .5), (6, -70, -.4)): cr.save(); cr.translate(q, yy); cr.rotate(r); rrect(cr, -48, -14, 96, 28, 14, H("#F6D2A8"), lw=5); rrect(cr, -15, -12, 30, 24, 3, H("#FBE8CF"), stroke=False); cr.restore()
        cr.restore()
    def nota(cr, t, d):                                                        # placa no pau, ao lado dele: nada tapa o rosto
        X_, Y_ = mao(cr, 1); cr.save(); cr.translate(X_, Y_); cr.rotate(.05 + .02 * sen(t * 5)); rrect(cr, -17, -560, 34, 800, 10, H("#C98F55"), lw=9); cr.translate(62, -640); cr.rotate(-.05); bilhete_vazio(cr, t, .88); cr.restore(); circ(cr, X_, Y_, 38, N["pele"], lw=8)
    return plano(cen(lambda c, t, d: S.rua(c, t, d, placa=False, coberto=False), "#5E5372", .72), [fus, n, nota], cam=(540, 1060, 1.10), livre=True)


@pl(70.751, "risco_caneta:-24@70.80~0.4", clima="dia", cortes=[(71.11, None)])
def e_voce():                                                                  # o espaco em branco e seu
    a = V(N, 540, 860 + 465 * 2.7, 2.7, at((70.751, P(expr="serio")), (71.15, P(expr="pensativo", cab=-6, olhar=(0, 0)), .14)), fala=True, sombra=False, idle=.3)
    r1 = raios("#43B8E8", "#8FDDF7", 540, 900)
    def f(cr, t, d):
        r1(cr, t, d)
        if t < T(71.11):
            cr.save(); cr.translate(540, 830); cr.rotate(-.04); bilhete_vazio(cr, t, 1.38); cr.restore(); k = ek(t, 70.77, 70.92); x, y = 640 + 420 * (1 - k), 1070 + 300 * (1 - k); cr.save(); cr.translate(x, y + 10 * sen(t * 12)); cr.rotate(1.12); rrect(cr, -20, -330, 40, 250, 8, H("#F2A03D"), lw=9); poly(cr, [(-20, -82), (20, -82), (0, 0)], H("#F6D9A8"), lw=9); poly(cr, [(-7, -26), (7, -26), (0, 0)], B.LINHA, lw=3); cr.restore(); braco_entra(cr, 1250, 1750, x + 150, y - 66 + 10 * sen(t * 12), N["camisa"], N["pele"], 150, .5)
        else: a.desenhar(cr, t, d)
    return plano(None, [f], cam=C0)


if __name__ == "__main__": pass


def gera():
    PA.grava("vivo70c", "N70-quem-deve-anda-de-costas.ep", Path(EP).name, [("id: N70\n", "id: N70V\n"), ("saida: N70-", "saida: N70V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 64\n", "regra: 64\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N70V/tempos.json", "N70V3")
