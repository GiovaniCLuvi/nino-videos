"""Cenas encenadas dos episodios de janeiro/2027 (Regras 61 a 66, N67 a N72). Mesmo padrao do encena.py."""
from encena import *
import encena as _e
import math, cairo

MAEC = pers("MAE_CASA")
PIJ_ = pers("NINO_PIJ")
AVO_, TIO_, PRIMA_, ZE_, LEO_, CIDA_ = dict(pers("VOVO"), camisa=hexc("#A8485A"), estampa=None), pers("TIO"), pers("PRIMA"), pers("ZE"), pers("LEO"), pers("CIDA")
JORGE_ = pers("JORGE")
VALD_ = dict(JORGE_, camisa=hexc("#F08A3C"), estampa=None, calca=hexc("#5A4A3A"), barba=BRANCO, oculos=True)
CORDA, L_ = hexc("#C9A26B"), B.LINHA


def S(a, t, d): return a.s(t, d) if callable(a.s) else a.s


def em(x, y, s, f, rot=0.0):
    """desenha f(cr,t) em (x,y) com escala s."""
    def g(cr, t, d):
        cr.save(); cr.translate(kit.V(x, t, d), kit.V(y, t, d)); cr.rotate(rot); cr.scale(kit.V(s, t, d), kit.V(s, t, d)); f(cr, t); cr.restore()
    return g


def se(f, ini=0.0, fim=1.0):
    """so aparece entre as fracoes ini e fim da cena."""
    def g(cr, t, d):
        if ini <= t / max(d, 1e-6) <= fim: f(cr, t, d)
    return g


def rotulo(txt, x, y, tam=54, cor=BRANCO):
    def f(cr, t, d):
        cr.select_font_face("Fredoka One"); cr.set_font_size(tam); w = cr.text_extents(txt).width + tam
        rrect(cr, x - w / 2, y - tam * .85, w, tam * 1.4, 16, cor, lw=5); texto(cr, txt, x, y + tam * .2, tam, L_)
    return f


def escuro(al=0.6):
    def f(cr, t, d):
        cr.set_source_rgba(0.03, 0.03, 0.14, kit.V(al, t, d)); cr.rectangle(-400, -400, 1900, 2800); cr.fill()
    return f


# =================================================== N67: promessa amarrada no pe
def esteira(cr, t=0.0):
    rrect(cr, -210, -58, 380, 46, 20, hexc("#3B3F4C"), lw=6)
    for i in range(6):
        x = -190 + (i * 62) % 340; linha(cr, [(x, -52), (x + 14, -52)], hexc("#8A90A0"), 6)
    linha(cr, [(130, -50), (172, -270)], L_, 26); linha(cr, [(130, -50), (172, -270)], hexc("#9AA2B5"), 15)
    linha(cr, [(150, -205), (40, -190)], L_, 22); linha(cr, [(150, -205), (40, -190)], hexc("#9AA2B5"), 12)
    rrect(cr, 118, -322, 100, 70, 12, hexc("#2B2B38"), lw=6); rrect(cr, 130, -310, 76, 40, 6, hexc("#7BE0A0"), lw=3)
    for x in (-180, 130): circ(cr, x, -8, 15, hexc("#2B2B38"), lw=5)


def livros(cr, t=0.0):
    for i, (c, w) in enumerate((("#D9433B", 210), ("#3E7FD8", 190), ("#F7C948", 200))):
        rrect(cr, -w / 2, -62 - i * 62, w, 60, 8, hexc(c), lw=6)
        texto(cr, ("INGLÊS", "HELLO", "INGLÊS 2")[i], 0, -20 - i * 62, 38, BRANCO if i < 2 else L_)


def dieta(cr, t=0.0):
    for i in range(7): circ(cr, -78 + i * 26, -98 - 16 * (i % 2), 30, hexc(("#6FBF73", "#8AD08C")[i % 2]), lw=5)
    circ(cr, -20, -126, 20, VERM, lw=5); circ(cr, 50, -120, 20, VERM, lw=5)
    poly(cr, [(-120, -96), (120, -96), (72, -4), (-72, -4)], BRANCO, lw=6); texto(cr, "DIETA", 0, -34, 46, L_)


def praia(cr, t=0.0):
    linha(cr, [(0, -10), (0, -330)], L_, 18); linha(cr, [(0, -10), (0, -330)], hexc("#C98B4B"), 9)
    for i in range(4):
        c = VERM if i % 2 == 0 else BRANCO; x0, x1 = -170 + i * 85, -85 + i * 85
        poly(cr, [(0, -420), (x0, -270 - (30 if i in (1, 2) else 0) * (0 if i == 1 and False else 0)), (x1, -270)], c, lw=5)
    cr.save(); cr.translate(110, -62); cr.scale(.95, .95); peca("mala")(cr, t); cr.restore()


def caixinha67(cr, t=0.0, aberta=False):
    rrect(cr, -70, -92, 140, 90, 10, hexc("#C98B4B"), lw=6); rrect(cr, -13, -92, 26, 90, 2, hexc("#F2D9A6"), lw=3)
    if not aberta: rrect(cr, -80, -112, 160, 34, 8, hexc("#DDA766"), lw=6)
    else:
        cr.save(); cr.translate(-78, -96); cr.rotate(-1.9); rrect(cr, 0, -16, 160, 32, 8, hexc("#DDA766"), lw=6); cr.restore()


def viola(cr, t=0.0):
    cr.save(); cr.translate(0, -170); cr.rotate(0.12); cr.scale(.95, .95); peca("violao")(cr, t); cr.restore()


ITENS = dict(esteira=esteira, violao=viola, livros=livros, dieta=dieta, praia=praia, caixinha=caixinha67)


def arrasta(a, itens, y=None, passo=True):
    """corda do pe do ator ate cada item: itens=[(nome, dx, escala)] (dx negativo = atras). Vai em antes=[]."""
    def f(cr, t, d):
        x, y0, _ = a.pos(t, d); s = S(a, t, d); yy = y if y is not None else y0 + 10
        pts = [(x - 24 * s, y0 - 20)] + [(x + dx, yy - 26) for _, dx, _s in itens]
        for (x0, ya), (x1, yb) in zip(pts, pts[1:]):
            cr.move_to(x0, ya); cr.curve_to(x0 + (x1 - x0) * .3, max(ya, yb) + 30, x0 + (x1 - x0) * .7, max(ya, yb) + 30, x1, yb)
            cr.set_source_rgb(*L_); cr.set_line_width(20); cr.stroke_preserve(); cr.set_source_rgb(*CORDA); cr.set_line_width(12); cr.stroke()
        circ(cr, x - 24 * s, y0 - 26, 17, CORDA, lw=5)
        for i, (n, dx, e) in enumerate(itens):
            q = 9 * abs(math.sin(t * 7 + i * 1.3)) if passo else 0
            cr.save(); cr.translate(x + dx, yy - q); cr.rotate(0.05 * math.sin(t * 7 + i) if passo else 0); cr.scale(e, e); ITENS[n](cr, t); cr.restore()
            if passo:
                for j in range(3):
                    k = (t * 1.6 + j / 3 + i * .2) % 1; circ(cr, x + dx - 150 * e - k * 90, yy - 8 - k * 30, 20 * (1 - k) + 4, hexc("#EDE6D6"), stroke=False, alfa=.8 * (1 - k))
    return f


def puxando(L, x, x1=None, s=1.0, y=YR, **k):
    """ator andando pra direita, inclinado, fazendo forca."""
    x1 = x if x1 is None else x1
    k.setdefault("expr", "cansado"); k.setdefault("olhar", (0.8, 0.2))
    return ator(L, lambda t, d: x + (x1 - x) * min(1, t / max(d, .1)), y, s, andar=lambda t, d: t * 1.15, vira=1, **{**dict(inclina=11, be=40, bd=62, ad=25), **k})


def n67_a():
    a = puxando(kit.PAI, 620, 730, 1.02)
    return cena("sala_estar", [a], antes=[arrasta(a, [("esteira", -430, 1.25)])], cam=(560, 1180, 1.18, 1.2))


def n67_pe():
    a = puxando(kit.PAI, 600, 640, 1.02)
    return cena("sala_estar", [a], antes=[arrasta(a, [("esteira", -430, 1.25)])], cam=(500, 1625, 2.9, 3.05))


def n67_b():
    a = puxando(kit.PAI, 600, 800, .95)
    n = ator(kit.NINO, 180, YR - 60, .85, expr="surpreso", olhar=(1, 0))
    return cena("casa_porta", [n, a], antes=[arrasta(a, [("esteira", -400, 1.1)])], cam=(540, 1150, 1.1, 1.12), fx=[C.placa("2027", 540, 640, 150, 0.0)])


def n67_fila():
    a = puxando(kit.PAI, 870, 900, .74)
    it = [("esteira", -265, .72), ("violao", -480, .72), ("livros", -690, .8)]
    def f(cr, t, d):
        u = t / d; arrasta(a, it[:1 if u < .16 else 2 if u < .5 else 3])(cr, t, d)
    return cena("sala_estar", [a], antes=[f], cam=(540, 1330, 1.12, 1.14))


def n67_mae():
    a = puxando(kit.MAE, 640, 730, 1.0); return cena("cozinha_dia", [a], antes=[arrasta(a, [("dieta", -400, 1.5)])], cam=(540, 1200, 1.15, 1.17))


def n67_vo():
    a = puxando(kit.VO, 660, 760, 1.0); return cena("vila", [a], antes=[arrasta(a, [("praia", -440, 1.25)])], cam=(540, 1200, 1.12, 1.14))


def n67_solta():
    """o no no pe: puxa, puxa e nao abre."""
    a = ator(kit.PAI, 640, YR, 1.0, expr="bravo", inclina=14, olhar=(-.6, 1), be=30, bd=50, ad=-40, treme=4)
    return cena("sala_estar", [a], antes=[arrasta(a, [("esteira", -430, 1.25)], passo=False)], cam=(560, 1250, 1.3, 1.33), fx=[C.gotas_suor(760, 1010)])


def n67_corrida():
    ks = [(kit.PAI, 380, "esteira", .8), (kit.MAE, 640, "dieta", .95), (kit.VO, 900, "praia", .72), (TIO_, 1160, "livros", .85)]
    A = [ator(L, (lambda x0: lambda t, d: x0 - 330 + 330 * t / d)(x), YR + (30 if i % 2 else -70), .72, expr=("cansado", "bravo", "medo", "cansado")[i], andar=(lambda i: lambda t, d: t * 2.3 + i * .3)(i), inclina=10, be=60, bd=60, ae=-70, ad=-70, vira=1) for i, (L, x, _, _) in enumerate(ks)]
    return cena("duas_casas", [], antes=[g for i in (0, 2, 1, 3) for g in (arrasta(A[i], [(ks[i][2], -215, ks[i][3])]), A[i].desenhar)], cam=(540, 1330, 1.15, 1.17))


def n67_caiu():
    A = [ator(kit.PAI, 230, YR + 30, .85, expr="cansado", sentado=True, inclina=-13), ator(kit.MAE, 540, YR + 60, .85, expr="cansado", sentado=True), ator(TIO_, 850, YR + 30, .85, expr="cansado", sentado=True, inclina=13)]
    return cena("duas_casas", A, cam=(540, 1300, 1.15, 1.17), fx=[em(540, 760, 1.25, lambda cr, t: relogio_digital(cr, t, "6h10"))] + [C.gotas_suor(x + 90, 1180) for x in (230, 540, 850)])


def n67_caixa():
    n = ator(kit.NINO, lambda t, d: 820 - 160 * UP(t, 0, .8), YR + 20, 1.0, vira=-1, expr="surpreso", olhar=(1, .7), andar=lambda t, d: t * 1.6 if t < .8 else 0)
    f = lambda cr, t, d: (linha(cr, [(-60, YR - 10), (360, YR - 24)], L_, 20), linha(cr, [(-60, YR - 10), (360, YR - 24)], CORDA, 12))
    return cena("quintal", [n], antes=[f, em(380, YR + 6, 1.2, caixinha67)], cam=(520, 1330, 1.35, 1.4), fx=[C.brilhos(380, YR - 60, 130)])


def n67_ergue():
    n = ator(kit.NINO, 520, YR - 20, 1.1, expr="bravo", olhar=(0, 1), be=22, bd=22, ae=-30, ad=-30, frente=(True, True), treme=5, inclina=0)
    return cena("quintal", [n], cam=(520, 1400, 1.55, 1.6), fx=[em(520, YR + 40, 1.35, caixinha67), C.gotas_suor(650, 1180), rotulo("NEM MEXEU", 520, 980, 60)])


def n67_tio():
    n = ator(kit.NINO, 300, YR, 1.0, expr="bravo", olhar=(1, .6), bd=62, be=55, ad=20, ae=-90, inclina=-14, treme=4)
    k = ator(TIO_, 770, YR, .92, vira=-1, expr="bravo", olhar=(1, .6), bd=52, be=45, ad=20, ae=-90, inclina=-14, treme=4)
    return cena("quintal", [n, k], cam=(550, 1290, 1.2, 1.24), fx=[em(550, YR + 40, 1.4, caixinha67), C.gotas_suor(420, 1180), C.gotas_suor(930, 1010)])


def n67_balanca():
    def f(cr, t, d):
        a = 0.26 * UP(t, .1, .7) + .012 * math.sin(t * 4); cx, cy = 540, 1000
        poly(cr, [(cx - 34, cy), (cx + 34, cy), (cx + 90, YR), (cx - 90, YR)], hexc("#8A5A34"), lw=7)
        def ponta(l): return cx + l * 330 * math.cos(a), cy + l * 330 * math.sin(a)
        linha(cr, [ponta(-1), ponta(1)], L_, 40); linha(cr, [ponta(-1), ponta(1)], OURO, 26); circ(cr, cx, cy, 34, OURO, lw=7)
        for l, it, e in ((-1, esteira, .85), (1, caixinha67, 1.1)):
            x, y = ponta(l)
            for q in (-120, 120): linha(cr, [(x, y), (x + q, y + 300)], L_, 7)
            cr.save(); cr.translate(x, y + 304); cr.scale(e, e); it(cr, t); cr.restore()
            rrect(cr, x - 170, y + 300, 340, 40, 20, hexc("#D9A21B"), lw=6)
    return cena("quintal", [], antes=[f, rotulo("100 KG", 220, 830, 60)], cam=(540, 1180, 1.05, 1.08))


def n67_abre():
    n = ator(kit.NINO, 300, YR + 20, 1.1, expr=lambda t, d: "pensativo" if t < .5 else "surpreso", olhar=(.9, .5), bd=60, ad=10)
    def sobe(cr, t, d):
        k = UP(t, .35, .9); cr.save(); cr.translate(720, YR - 130 - 330 * k); cr.rotate(.15 * math.sin(t * 3)); cr.scale(1.0 + .7 * k, 1.0 + .7 * k)
        if k > 0: peca("pipa")(cr, t)
        cr.restore()
    return cena("quintal", [n], antes=[sobe], cam=(520, 1300, 1.25, 1.28), fx=[em(720, YR + 30, 1.6, lambda cr, t: caixinha67(cr, t, t > .3)), C.brilhos(720, 1300, 210, 8, ini=.5)])


def papel(txts, tam=74, w=760, h=470, cor=hexc("#FFF6DC")):
    def f(cr, t, d):
        k = pop(t, 0.0, .3); cr.save(); cr.translate(540, 960); cr.rotate(-.04); cr.scale(k, k); rrect(cr, -w / 2, -h / 2, w, h, 14, cor, lw=8)
        for i, s in enumerate(txts): texto(cr, s, 0, (i - (len(txts) - 1) / 2) * tam * 1.35 + tam * .35, tam, L_)
        cr.restore()
    return f


def n67_papel():
    return cena("quintal", [], antes=[escuro(.35), papel(["Soltar com", "o Nino.", "Domingo."], 96)], cam=(540, 960, 1.05, 1.1), fx=[em(840, 560, 1.0, peca("pipa"))])


def n67_le():
    p = ator(kit.PAI, 640, YR, 1.05, expr="triste", olhar=(-.5, .8), be=48, ae=-70, bd=48, ad=-70, frente=(True, True))
    n = ator(kit.NINO, 250, YR + 20, .95, expr="serio", olhar=(1, -.8))
    def bi(cr, t, d):
        x, y, s = peito_xy(p, t, d); cr.save(); cr.translate(x, y + 40); rrect(cr, -90, -60, 180, 130, 8, hexc("#FFF6DC"), lw=5)
        for i in range(3): linha(cr, [(-62, -28 + i * 32), (62 - i * 18, -28 + i * 32)], hexc("#8A8F9C"), 8)
        cr.restore()
    return cena("quintal", [n, p], cam=(520, 1200, 1.2, 1.25), fx=[bi])


def n67_maos():
    p = ator(kit.PAI, 400, YR, 1.0, expr="aliviado", olhar=(.7, .6), be=70, ae=20, bd=30, ad=8)
    n = ator(kit.NINO, 740, YR + 10, 1.0, expr="feliz", olhar=(-.6, -.8), be=60, ae=20)
    return cena("quintal", [p, n], cam=(540, 1200, 1.15, 1.18), fx=[em(170, 1130, 1.25, peca("pipa")), C.coracoes(600, 1300, 3, .2)])


def n67_puxa():
    p = puxando(kit.PAI, 730, 800, .8, be=0)
    n = ator(kit.NINO, lambda t, d: 905 + 65 * t / d, YR + 20, .72, expr="riso", olhar=(.6, -.2), andar=lambda t, d: t * 1.2, be=48)
    return cena("campinho", [p, n], antes=[arrasta(p, [("esteira", -260, .75), ("violao", -455, .72), ("livros", -650, .8)])], cam=(570, 1320, 1.06, 1.08), fx=[em(610, 1060, .8, peca("pipa"))])


def n67_voa():
    p = ator(kit.PAI, 400, YR + 20, .82, expr="riso", olhar=(.5, -1), bd=140, be=20)
    n = ator(kit.NINO, 640, YR + 30, .85, expr="riso", olhar=(.4, -1), anim="bracos_cima")
    px, py = lambda t, d: 780 + 60 * math.sin(t * 1.6), lambda t, d: 1150 - 640 * UP(t, 0, 1.0) + 20 * math.sin(t * 2.4)
    def fio(cr, t, d):
        x, y = px(t, d), py(t, d); cr.move_to(495, 1200); cr.curve_to(560, 1100, x - 40, y + 260, x, y + 60); cr.set_source_rgb(*BRANCO); cr.set_line_width(6); cr.stroke()
    return cena("campinho", [p, n], antes=[fio], cam=(540, 1000, 1.05, 1.02), fx=[em(px, py, 1.7, peca("pipa"))])


def n67_arrebenta():
    a = ator(kit.PAI, 720, YR, 1.0, expr="surpreso")
    def f(cr, t, d):
        k = UP(t, .35, .8)
        if k < .02: arrasta(a, [("esteira", -470, 1.1)], passo=False)(cr, t, d); return
        for p in ([(690, 1694), (690 - 90 * (1 - k * .5), 1740 - 60 * math.sin(k * 3)), (610, 1760)], [(480 - 60 * k, 1700), (430 - 60 * k, 1760), (360, 1740)]):
            linha(cr, p, L_, 20); linha(cr, p, CORDA, 12)
        cr.save(); cr.translate(250, YR + 10); cr.scale(1.1, 1.1); esteira(cr, t); cr.restore()
    return cena("campinho", [a], antes=[f], cam=(560, 1600, 1.8, 1.85), fx=[C.impacto(585, 1700, .35, r=170), poeira(585, 1660, .38)])


def n67_leve():
    p = ator(kit.PAI, 560, YR, 1.0, expr="riso", olhar=(0, -.8), anim="comemora")
    n = ator(kit.NINO, 860, YR + 20, .95, expr="riso", olhar=(-.4, -.6), anim="pula")
    return cena("campinho", [p, n], antes=[em(210, YR, .9, esteira)], cam=(540, 1180, 1.12, 1.15), fx=[em(790, 700, 1.3, peca("pipa"))])


def n67_vende():
    p = ator(kit.PAI, 800, YR, 1.0, vira=-1, expr="riso", olhar=(.6, .2), bd=70, ad=-60)
    return cena("duas_casas", [p], antes=[em(360, YR + 10, 1.35, esteira)], cam=(540, 1230, 1.18, 1.2), fx=[rotulo("VENDE-SE", 330, 1560, 74, OURO), em(655, 1230, 1.0, peca("pastel"))])


# =================================================== N68: nome inteiro congela
def gelo(a, ini=0.0, derrete=None, larg=205, al=.42, dx=0):
    """bloco de gelo em volta do ator. derrete=(t0,t1): some escorrendo e vira poca."""
    def f(cr, t, d):
        if t < ini: return
        x, y, _ = a.pos(t, d); s = S(a, t, d); top = (770 if a.L["adulto"] else 590) + 30; k = pop(t, ini, .22) if ini else 1.0
        m = UP(t, *derrete) if derrete else 0.0
        if m > 0: ellipse(cr, x, y + 14, (120 + 170 * m) * s, 26 * s, hexc("#A9DDF5"), lw=5, alfa=.9)
        if m >= 1: return
        cr.save(); cr.translate(x + dx * s, y + 20); cr.scale(s * k, s * k * (1 - .75 * m))
        rrect(cr, -larg, -top, 2 * larg, top, 46, hexc("#9BDCFA"), lw=9, alfa=al)
        rrect(cr, -larg + 24, -top + 26, 26, top * .55, 13, BRANCO, stroke=False, alfa=.75); rrect(cr, -larg + 62, -top + 26, 13, top * .3, 6, BRANCO, stroke=False, alfa=.6)
        for i, (px, h) in enumerate(((-150, 60), (-70, 36), (20, 74), (110, 44), (165, 66))):
            poly(cr, [(px - 22, -top + 4), (px + 22, -top + 4), (px, -top - 10 + h)], BRANCO, lw=4, alfa=.9)
        for i in range(3):
            q = (t * .5 + i / 3) % 1; ellipse(cr, (-120, 40, 150)[i], -top * .6 + q * top * .55, 8, 13, BRANCO, stroke=False, alfa=1 - q)
        cr.restore()
    return f


def janela(L, x, y, s=1.0, expr="bravo", olhar=(0, .6), **k):
    """alguem na janela."""
    def f(cr, t, d):
        rrect(cr, x - 190 * s, y - 230 * s, 380 * s, 440 * s, 16, BRANCO, lw=8); cr.save(); cr.rectangle(x - 165 * s, y - 205 * s, 330 * s, 390 * s); cr.clip()
        cr.set_source_rgb(*hexc("#5B4A6E")); cr.paint(); h = 640 if L["adulto"] else 430
        B.boneco(cr, x, y + (h + 20) * s * .95, s * .95, t, L, expr=expr, olhar=olhar, sombra=False, **k); cr.restore()
        rrect(cr, x - 215 * s, y + 195 * s, 430 * s, 36 * s, 8, hexc("#C98B4B"), lw=6)
    return f


NOME = "NINO AUGUSTO\nFERREIRA DA SILVA!"


def nino_chute(x=540, y=YR, s=1.1, **k):
    k.setdefault("expr", "medo"); k.setdefault("olhar", (.2, -.5))
    return ator(kit.NINO, x, y, s, be=95, bd=115, inclina=-16, **k)


def perna_cima(a):
    """perna de chute por cima do boneco."""
    def f(cr, t, d):
        x, y, _ = a.pos(t, d); s = S(a, t, d); cr.save(); cr.translate(x + 45 * s, y - 175 * s); cr.rotate(-1.15); cr.scale(s, s)
        rrect(cr, -23, -10, 46, 165, 23, a.L["calca"], lw=5); rrect(cr, -26, 140, 88, 46, 22, BRANCO, lw=5); cr.restore()
    return f


def n68_a():
    n = ator(kit.NINO, 560, YR, 1.15, expr=lambda t, d: "riso" if t < .5 else "medo", olhar=(.5, -.4), pulo=lambda t, d: 40 * abs(math.sin(t * 9)) if t < .5 else 0, be=100, bd=100)
    return cena("quintal", [n], cam=(540, 1230, 1.3, 1.33), fx=[gelo(n, .5), C.impacto(560, 1400, .5, r=300), bal(NOME, 540, 505, (180, 645), tam=66, ini=0.0)])


def n68_b():
    n = ator(kit.NINO, 560, YR, 1.15, expr="medo", olhar=(lambda t, d: (math.sin(t * 5), 0)), be=100, bd=100)
    return cena("quintal", [n], cam=(560, 1330, 1.75, 1.8), fx=[gelo(n)])


def n68_regra():
    n = ator(kit.NINO, 540, YR, 1.1, expr=lambda t, d: "medo" if t < d * .5 else "vergonha", be=30, bd=30, fala=lambda t, d: t > d * .45)
    return cena("quintal", [n], cam=(540, 1270, 1.35, 1.38), fx=[lambda cr, t, d: gelo(n, derrete=(d * .55, d * .95))(cr, t, d)])


def n68_mae():
    return cena("duas_casas", [], antes=[janela(MAEC, 540, 900, 1.5, fala=True)], cam=(540, 900, 1.05, 1.1), fx=[bal(NOME, 540, 340, (540, 560), tam=70, ini=0.0)])


def trave(cr, t, d):
    cr.save(); cr.translate(390, 0)
    for p in ([(90, YR - 60), (90, 1080), (620, 1080), (620, YR - 60)],):
        linha(cr, p, L_, 34); linha(cr, p, BRANCO, 22)
    for i in range(1, 9): linha(cr, [(90 + i * 59, 1095), (90 + i * 59, YR - 70)], BRANCO, 4, alfa=.7); linha(cr, [(100, 1080 + i * 66), (610, 1080 + i * 66)], BRANCO, 4, alfa=.7)
    cr.restore()


def n68_gol(z=1.12, extra=(), fx=(), expr="medo", olhar=(.3, -.5), fala=False, cam=None):
    n = nino_chute(330, YR + 10, 1.05, expr=expr, olhar=olhar, fala=fala)
    return cena("campinho", list(extra) + [n], antes=[trave], cam=cam or (540, 1230, z, z + .03), fx=[perna_cima(n), gelo(n, larg=265, dx=-25)] + list(fx))


def n68_gol_a(): return n68_gol(fx=[em(760, 1380, 1.5, peca("bola"))])
def n68_gol_b(): return n68_gol(cam=(350, 1330, 1.65, 1.7))


def n68_qual():
    def f(cr, t, d):
        for i, (n, x, y, s) in enumerate((("pedaco_pudim", 200, 620, 1.5), ("vaso_quebrado", 440, 480, 1.2), ("prova", 690, 520, .9), ("controle", 900, 660, 1.4))):
            cr.save(); cr.translate(x, y + 14 * math.sin(t * 3 + i)); circ(cr, 0, 0, 112, BRANCO, lw=6); cr.scale(s * .62, s * .62)
            try: peca(n)(cr, t)
            except Exception: pass
            cr.restore()
    return n68_gol(cam=(540, 1080, 1.0, 1.03), fx=[f], olhar=(0, -1))


def pensa(des, s=1.0, txt=None):
    def f(cr, t, d):
        k = pop(t, .05, .3); cr.save(); cr.translate(720, 640); cr.scale(k, k); B.balao_fala(cr, 0, 0, 480, 400, ponta=(-210, 330))
        cr.save(); cr.translate(0, -20); cr.scale(s, s); des(cr, t); cr.restore()
        if txt: texto(cr, txt, 0, 160, 46, L_)
        cr.restore()
    return tela(f)


def _conf(des, s, txt, nome="NADA."):
    return n68_gol(cam=(440, 1260, 1.25, 1.28), fala=True, olhar=(.4, .2), expr="vergonha", fx=[pensa(des, s, txt)])


def pudim(cr, t=0.0):
    poly(cr, [(-110, 60), (110, 60), (76, -60), (-76, -60)], hexc("#F2C05A"), lw=7); ellipse(cr, 0, -60, 78, 26, hexc("#9A5A24"), lw=7); ellipse(cr, 0, 74, 150, 26, BRANCO, lw=6)
    for x, h in ((-50, 40), (10, 60), (54, 34)): rrect(cr, x - 10, -52, 20, h, 10, hexc("#9A5A24"), stroke=False)


def vaso_chiclete(cr, t=0.0):
    poly(cr, [(-50, -110), (50, -110), (36, -70), (92, 10), (52, 100), (-52, 100), (-92, 10), (-36, -70)], hexc("#4F9BD8"), lw=7)
    for p in ([(-40, -90), (0, -40), (-60, 10), (-20, 90)], [(0, -40), (70, -10)], [(-10, 40), (60, 60)]): linha(cr, p, L_, 6)
    for x, y in ((0, -40), (-56, 8), (66, -8), (20, 48), (-22, 84)): circ(cr, x, y, 19, hexc("#F58AB5"), lw=4)


def colchao(cr, t=0.0):
    cr.save(); cr.translate(20, 20); cr.rotate(.12); rrect(cr, -80, -70, 160, 130, 6, BRANCO, lw=5); texto(cr, "3,5", 0, 10, 66, VERM); cr.restore()
    cr.save(); cr.translate(0, -52); cr.rotate(-.12); rrect(cr, -180, -54, 360, 86, 28, hexc("#8FB4F0"), lw=7); cr.restore(); rrect(cr, -180, 60, 360, 40, 10, hexc("#8A5A34"), lw=7)


def micro(cr, t=0.0):
    rrect(cr, -180, -110, 360, 220, 20, hexc("#D5D9E2"), lw=8); rrect(cr, -160, -88, 235, 176, 12, hexc("#FFE08A") if int(t * 6) % 2 else hexc("#FFB84D"), lw=6)
    cr.save(); cr.translate(-44, 14); cr.rotate(t * 2); cr.scale(.9, .9); peca("controle")(cr, t); cr.restore()
    for i in range(3): circ(cr, 128, -56 + i * 48, 15, hexc("#5B6070"), lw=4)
    for i in range(3): linha(cr, [(-110 + i * 60, -124 - 10 * math.sin(t * 9 + i)), (-96 + i * 60, -170)], hexc("#8A8F9C"), 12)


def n68_c1(): return _conf(pudim, 1.15, None)
def n68_c2(): return _conf(vaso_chiclete, 1.2, None)
def n68_c3(): return _conf(colchao, 1.05, None)
def n68_c4(): return _conf(micro, 1.05, None)


def plateia(n=3):
    P = [ator(LEO_, 150, YR + 130, .95, expr="riso", olhar=(.8, -.4), sentado=True, bd=50, ad=-90), ator(kit.LARA, 385, YR + 150, .9, expr="riso", olhar=(.6, -.6), sentado=True), ator(kit.PRIMO, 960, YR + 150, .9, expr="riso", olhar=(-.7, -.6), sentado=True)]
    return P[:n]


def balde(x, y, s=1.0):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        for i in range(9): circ(cr, -44 + (i % 5) * 22, -72 - 16 * (i % 2), 20, hexc("#FFF3C9"), lw=4)
        poly(cr, [(-62, -66), (62, -66), (46, 60), (-46, 60)], VERM, lw=6)
        for q in (-26, 14): poly(cr, [(q - 10, -66), (q + 14, -66), (q + 10, 60), (q - 8, 60)], BRANCO, lw=3)
        cr.restore()
    return f


def n68_plateia():
    n = nino_chute(560, YR - 60, .95, expr="vergonha", olhar=(-.8, .3), fala=True); P = plateia()
    return cena("campinho", [n], antes=[trave], cam=(560, 1290, 1.12, 1.15), fx=[perna_cima(n), gelo(n, larg=265, dx=-25)] + [p.desenhar for p in P] + [balde(258, YR - 30, 1.0)])


def n68_leo():
    l = ator(LEO_, 470, YR + 40, 1.35, expr="riso", olhar=(.6, .2), be=20, bd=55, ae=20, ad=70, fala=True)
    return cena("campinho", [l], cam=(540, 1200, 1.0, 1.0), fx=[balde(700, YR - 190, 1.7)])


def n68_janelas():
    def bloco(cr, t, d):
        janela(CIDA_, 300, 760, 1.05, expr="surpreso", olhar=(.5, .8))(cr, t, d); janela(kit.VO, 780, 760, 1.05, expr="riso", olhar=(-.5, .8))(cr, t, d); janela(TIO_, 540, 1330, 1.05, expr="riso", olhar=(0, .8))(cr, t, d)
    return cena("quintal_muro", [], antes=[bloco], cam=(540, 1020, 1.05, 1.08))


def n68_cida():
    def cad(cr, t, d):
        cr.save(); cr.translate(800, 1250); cr.rotate(-.1); rrect(cr, -130, -90, 260, 190, 12, BRANCO, lw=6); rrect(cr, -130, -90, 260, 34, 12, VERM, lw=5)
        for i in range(3): linha(cr, [(-104, -24 + i * 38), (-104 + 200 * min(1, max(0, t * 1.4 - i * .5)), -24 + i * 38)], hexc("#3E5FA8"), 9)
        cr.restore()
    return cena("quintal_muro", [], antes=[janela(CIDA_, 540, 940, 1.7, expr="serio", olhar=(.5, 1))], cam=(540, 960, 1.05, 1.1), fx=[cad])


def n68_pai():
    p = ator(kit.PAI, 600, YR, 1.05, expr="medo", olhar=(-.9, 0), bd=62, ad=30)
    return cena("casa_porta", [p], cam=(600, 1230, 1.3, 1.34), fx=[em(745, 1290, 1.0, peca("pastel")), gelo(p, larg=215)])


def n68_vo():
    p = ator(kit.PAI, 780, YR, .95, expr="medo", olhar=(-.9, 0), bd=62, ad=30)
    v = ator(kit.VO, 280, YR, 1.0, expr="bravo", olhar=(.9, 0), bd=95, ad=-8, fala=True)
    cam = (540, 1190, 1.12, 1.15)
    return cena("casa_porta", [v, p], cam=cam, fx=[em(910, 1315, .9, peca("pastel")), gelo(p, larg=215), diz(v, cam, "PAULO ROBERTO\nDA SILVA!", tam=56, ini=0.0)])


def diploma(x, y, s=1.0):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -170, -120, 340, 240, 8, hexc("#FFF6DC"), lw=7); rrect(cr, -150, -100, 300, 200, 4, hexc("#FFF6DC"), lw=4)
        texto(cr, "1º LUGAR", 0, -26, 62, VERM); texto(cr, "REDAÇÃO", 0, 30, 46, L_); circ(cr, 100, 74, 34, OURO, lw=5); cr.restore()
    return f


def n68_chega():
    m = ator(MAEC, lambda t, d: 60 + 230 * UP(t, 0, .9), YR, 1.0, expr="serio", olhar=(.8, 0), bd=60, ad=-60, andar=lambda t, d: t * 1.5 if t < .9 else 0, vira=1)
    n = nino_chute(790, YR, .9, expr="medo", olhar=(-.8, 0))
    def pp(cr, t, d):
        x, y, s = peito_xy(m, t, d); rrect(cr, x + 90, y - 70, 110, 140, 6, BRANCO, lw=5)
    return cena("campinho", [m, n], cam=(540, 1200, 1.12, 1.15), fx=[pp, perna_cima(n), gelo(n, larg=265, dx=-25)])


def n68_le():
    m = ator(MAEC, 540, YR, 1.1, expr="serio", olhar=(0, .7), fala=True, be=46, bd=46, ae=-60, ad=-60, frente=(True, True))
    return cena("campinho", [m], cam=(540, 1170, 1.4, 1.44), fx=[em(540, 1330, .62, lambda cr, t: (rrect(cr, -190, -130, 380, 270, 8, hexc("#EFE6CC"), lw=8)))])


def n68_diploma():
    return cena("campinho", [], antes=[escuro(.25), diploma(540, 960, 2.3)], cam=(540, 960, 1.0, 1.06), fx=[C.brilhos(540, 960, 460, 10)])


def n68_feliz():
    m = ator(MAEC, 300, YR, 1.0, expr="riso", olhar=(.6, .2), be=30, bd=60, ad=-40)
    n = ator(kit.NINO, 740, YR + 10, 1.0, expr="surpreso", olhar=(-.8, -.3), be=60, bd=60)
    return cena("campinho", [m, n], cam=(540, 1220, 1.18, 1.2), fx=[diploma(480, 1240, .62), gelo(n, larg=205)])


def n68_derrete():
    n = ator(kit.NINO, 420, YR, 1.05, expr=lambda t, d: "surpreso" if t < .4 else "riso", olhar=(.5, -.2), be=40, bd=40); l = ator(LEO_, 800, YR + 20, 1.0, expr="riso", olhar=(-.6, 0), anim="pula")
    return cena("campinho", [n, l], cam=(580, 1260, 1.25, 1.28), fx=[gelo(n, derrete=(.05, .8))])


def n68_seria():
    m = ator(MAEC, 540, YR, 1.15, expr="serio", olhar=(0, .3), anim="cruza"); return cena("campinho", [m], cam=(540, 1130, 1.6, 1.75))


def n68_quevaso():
    m = ator(MAEC, 330, YR, 1.05, expr="bravo", olhar=(.8, .2), anim="maos_cintura", fala=True); n = ator(kit.NINO, 780, YR + 10, 1.0, expr="medo", olhar=(-.8, -.4)); cam = (540, 1190, 1.15, 1.2)
    return cena("campinho", [m, n], cam=cam, fx=[diz(m, cam, "Que vaso?", tam=84, ini=0.0)])


def n68_fim():
    n = ator(kit.NINO, 560, YR, 1.15, expr="medo", olhar=(-.2, -.5), be=100, bd=100)
    return cena("campinho", [n], cam=(540, 1230, 1.3, 1.36), fx=[gelo(n, .55), C.impacto(560, 1400, .55, r=300), bal(NOME, 540, 420, (180, 560), tam=66, ini=0.05)])


# =================================================== N69: bateria na testa da mae
def bateria(cr, v, t=0.0):
    c = hexc("#E2483D") if v <= 10 else OURO if v < 50 else hexc("#5FBF6A")
    rrect(cr, 92, -20, 18, 40, 6, L_, lw=3); rrect(cr, -94, -48, 188, 96, 20, BRANCO, lw=7)
    if v > 0 and not (v <= 5 and int(t * 5) % 2): rrect(cr, -82, -36, max(16, 164 * v / 100), 72, 12, c, stroke=False)
    texto(cr, f"{v}%", 0, 21, 60, L_, contorno=BRANCO, lw=9)


def bat(a, vs, esc_=.95):
    """bateria na testa: vs = numero ou [(fracao, valor), ...]"""
    def f(cr, t, d):
        x, y = a.cabeca(t, d); s = S(a, t, d); v, t0 = (vs, -9) if not isinstance(vs, list) else [(q, p * d) for p, q in vs if p * d <= t][-1]
        k = 1 + .5 * math.exp(-(t - t0) * 7) if t - t0 < 1 and t0 > 0 else 1
        if a.L is MAEC and not (a.kw.get("costas")):   # brinco: a mae nao pode parecer menino quando a bateria tampa o cabelo
            for l in (-1, 1): circ(cr, x + l * 128 * s, y + 52 * s, 13 * s, OURO, lw=4)
        e = s * esc_ * k * .72
        cr.save(); cr.translate(x, y - 68 * s); cr.scale(e, e); bateria(cr, v, t); cr.restore()
    return f


def panela(x, y, s=1.0):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        for i in range(3): q = (t * .7 + i / 3) % 1; circ(cr, -50 + i * 50, -110 - 150 * q, 22 + 12 * q, BRANCO, stroke=False, alfa=.6 * (1 - q))
        rrect(cr, -150, -40, 50, 26, 10, L_, lw=4); rrect(cr, 100, -40, 50, 26, 10, L_, lw=4); rrect(cr, -110, -80, 220, 120, 22, hexc("#8A93A5"), lw=7); ellipse(cr, 0, -80, 110, 22, hexc("#E08A3C"), lw=6); cr.restore()
    return f


def fogao(cr, t, d):
    rrect(cr, 610, 1390, 420, 400, 14, hexc("#E9ECF2"), lw=8); rrect(cr, 600, 1370, 440, 34, 10, hexc("#3B3F4C"), lw=6); rrect(cr, 660, 1500, 320, 210, 14, hexc("#3B3F4C"), lw=6)


def _n69_mae(x=440, expr="cansado", **k):
    k.setdefault("olhar", (.6, .5)); return ator(MAEC, x, YR + 10, 1.12, expr=expr, **k)


def n69_a():
    m = _n69_mae(bd=72, ad=-10); return cena("cozinha_noite", [m], cam=(560, 1130, 1.3, 1.33), antes=[fogao], fx=[bat(m, 4, 1.2), panela(800, 1335, 1.0)])


def n69_testa():
    m = _n69_mae(); return cena("cozinha_noite", [m], cam=(440, 1000, 2.2, 2.3), fx=[bat(m, 4, 1.2)])


def n69_janta():
    m = _n69_mae(expr="cansado", bd=lambda t, d: 68 + 9 * math.sin(t * 8), ad=-10); return cena("cozinha_noite", [m], antes=[fogao], cam=(620, 1220, 1.45, 1.5), fx=[bat(m, 4, 1.1), panela(800, 1335, 1.1), C.gotas_suor(580, 960)])


def n69_regra():
    m = _n69_mae(540, "medo", olhar=(0, 0)); P = [kit.LARA, kit.NINO, kit.PAI]
    def b(cr, t, d):
        for i, (x, y, tam) in enumerate(((210, 420, 74), (850, 520, 90), (190, 1130, 104))):
            if t > i * d * .3: bal("MÃE!", x, y, (x + (60 if x < 540 else -60), y + 130), tam=tam, ini=i * d * .3)(cr, t, d)
    b.tela = True
    return cena("cozinha_noite", [m], cam=(540, 1130, 1.25, 1.35), fx=[bat(m, [(0, 4), (.35, 3), (.65, 2), (.85, 1)], 1.2), b])


def _pede(L, txt, v0, v1, s=1.0, y=YR + 20):
    f = ator(L, 250, y, s, expr="riso", olhar=(.9, -.2), fala=True, bd=60, ad=-60); m = ator(MAEC, 790, YR + 10, 1.05, vira=-1, expr="cansado", olhar=(.8, .2)); cam = (540, 1170, 1.1, 1.12)
    return cena("cozinha_noite", [f, m], cam=cam, fx=[bat(m, [(0, v0), (.62, v1)], 1.15), diz(f, cam, txt, tam=60, ini=0.0)])


def n69_p1(): return _pede(kit.LARA, "Mãe, cadê a\nminha meia?", 4, 3)
def n69_p2(): return _pede(kit.NINO, "Mãe, tem pão?", 3, 2)
def n69_p3(): return _pede(kit.PAI, "Amor, viu a\nminha chave?", 2, 1)


def n69_apaga():
    m = ator(MAEC, 540, YR, 1.1, expr=lambda t, d: "cansado" if t < d * .22 or .1 < t % .5 < .2 and t < d * .4 else "sono", olhar=(0, .4), bd=88, ad=-30, inclina=lambda t, d: 5 * UP(t, d * .4, d * .5))
    return cena("cozinha_noite", [m], antes=[lambda cr, t, d: escuro(.55 * UP(t, d * .35, d * .45))(cr, t, d)], cam=(540, 1170, 1.25, 1.3), fx=[bat(m, [(0, 1), (.36, 0)], 1.2), em(790, 1190, 1.5, peca("colher"), .3)])


def mae_off(x=540, s=1.0): return ator(MAEC, x, YR, s, expr="sono", inclina=5, bd=88, ad=-30, treme=0)


def n69_silencio():
    m = mae_off(430, .95); A = [ator(kit.PAI, 130, YR + 30, .92, expr="medo", olhar=(.8, -.1)), m, ator(kit.NINO, 720, YR + 30, .85, expr="medo", olhar=(-.8, -.4)), ator(kit.LARA, 945, YR + 40, .78, expr="medo", olhar=(-.8, -.4))]
    return cena("cozinha_noite", A, antes=[escuro(.35)], cam=(540, 1200, 1.08, 1.12), fx=[bat(m, 0, 1.2)])


def n69_cabo():
    m = mae_off(700, 1.05); p = ator(kit.PAI, 270, YR + 10, 1.05, expr="pensativo", olhar=(.9, 0), bd=80, ad=-10)
    def cabo(cr, t, d):
        cr.move_to(480, 1290); cr.curve_to(420, 1560, 240, 1500, 120, 1780); cr.set_source_rgb(*L_); cr.set_line_width(18); cr.stroke_preserve(); cr.set_source_rgb(*BRANCO); cr.set_line_width(10); cr.stroke(); rrect(cr, 466, 1262, 62, 40, 8, BRANCO, lw=5); rrect(cr, 526, 1270, 26, 24, 4, hexc("#8A8F9C"), lw=4)
    return cena("cozinha_noite", [p, m], antes=[escuro(.3)], cam=(500, 1180, 1.2, 1.24), fx=[bat(m, 0, 1.2), cabo, C.simbolo("?", 330, 830, 110)])


def n69_perdidos():
    p = ator(kit.PAI, 270, YR + 10, 1.0, expr="medo", be=80, bd=80, ae=70, ad=70, olhar=(.5, .5)); n = ator(kit.NINO, 600, YR + 30, .95, expr="medo", olhar=(-.5, -.4), be=110, bd=110, ae=30, ad=30); l = ator(kit.LARA, 870, YR + 30, .95, expr="medo", olhar=(-.6, -.3))
    def tralha(cr, t, d):
        hx, hy = p.cabeca(t, d); cr.save(); cr.translate(hx, hy - 70); cr.rotate(-.12); rrect(cr, -125, -70, 250, 96, 24, hexc("#8A93A5"), lw=7); rrect(cr, 120, -40, 170, 26, 12, L_, lw=4); cr.restore()
        hx, hy = l.cabeca(t, d); cr.save(); cr.translate(hx + 10, hy - 96); cr.rotate(.3 + .1 * math.sin(t * 6)); cr.scale(1.3, 1.3); peca("meia")(cr, t); cr.restore()
    return cena("cozinha_dia", [p, n, l], cam=(560, 1200, 1.12, 1.15), fx=[tralha] + [C.simbolo("?", x, y, 100, i * .15) for i, (x, y) in enumerate(((180, 800), (600, 960), (900, 900)))])


def n69_cafe():
    p = ator(kit.PAI, 280, YR + 10, 1.0, expr="medo", olhar=(.9, 0), bd=80, ad=-15); m = mae_off(760, 1.05); return cena("cozinha_noite", [p, m], cam=(540, 1170, 1.15, 1.18), fx=[bat(m, [(0, 0), (.45, 1)], 1.2), em(500, 1215, 1.1, peca("xicara"))])


def n69_desenho():
    l = ator(kit.LARA, 300, YR + 20, 1.05, expr="feliz", olhar=(.9, -.5), bd=110, ad=-20); m = mae_off(760, 1.05)
    def des(cr, t, d):
        cr.save(); cr.translate(490, 1200); cr.rotate(.06); rrect(cr, -110, -85, 220, 170, 6, BRANCO, lw=6)
        for x, h, c in ((-50, 70, "#3FA7A3"), (10, 60, "#6FBF73"), (62, 42, "#F58AB5")): linha(cr, [(x, 60), (x, 60 - h)], hexc(c), 12); circ(cr, x, 40 - h, 17, hexc("#E8B48A"), lw=4)
        circ(cr, -80, -56, 16, OURO, lw=3); cr.restore()
    return cena("cozinha_noite", [l, m], cam=(540, 1190, 1.15, 1.18), fx=[bat(m, [(0, 1), (.45, 3)], 1.2), des])


def louca(cr, t, d):
    rrect(cr, 600, 1430, 440, 360, 14, hexc("#E08A4A"), lw=8); rrect(cr, 585, 1400, 470, 44, 12, BRANCO, lw=6)
    for j, x in enumerate((690, 830, 965)):
        for i in range(9 - j * 2): ellipse(cr, x + 7 * math.sin(i * 2.1 + j), 1392 - i * 40, 74, 20, (BRANCO, hexc("#8FD3FA"), hexc("#F7C948"))[(i + j) % 3], lw=5)


def n69_pia():
    m = ator(MAEC, 330, YR + 10, 1.1, expr=lambda t, d: "sono" if t < d * .12 or t > d * .7 else "surpreso", olhar=(.9, .1), inclina=lambda t, d: 5 * UP(t, d * .7, d * .8))
    return cena("cozinha_noite", [m], antes=[louca], cam=(560, 1170, 1.2, 1.24), fx=[bat(m, [(0, 3), (.7, 0)], 1.2)])


def n69_liga():
    n = ator(kit.NINO, 540, YR, 1.15, expr="medo", olhar=(.4, -.4), bd=100, ad=130, fala=True); cam = (540, 1220, 1.35, 1.38)
    return cena("sala_noite", [n], cam=cam, fx=[em(672, 1130, .75, lambda cr, t: fone(0, 0, 1, .1)(cr, t, 1)), diz(n, cam, "Vó, como é que\ncarrega uma mãe?", tam=62, ini=.05)])


def n69_vo(v=2, txt=None):
    a = ator(kit.VO, 540, YR, 1.08, expr=lambda t, d: "serio" if t < d * .4 else "triste", olhar=(-.3, .5), bd=100, ad=130, fala=bool(txt)); cam = (540, 1150, 1.35, 1.42)
    return cena("quarto_vo", [a], cam=cam, fx=[em(690, 960, .75, lambda cr, t: fone(0, 0, 1, .1)(cr, t, 1)), bat(a, v, 1.15)] + ([diz(a, cam, txt, tam=60, ini=.05)] if txt else []))


def n69_vo_a(): return n69_vo()
def n69_vo_b(): return n69_vo(2, "Não sei, meu filho.\nNunca ninguém\nperguntou.")


def n69_lava():
    p = ator(kit.PAI, 640, YR - 20, 1.1, costas=True, anim="lava_costas"); return cena("cozinha_dia", [p], cam=(560, 1200, 1.25, 1.28))


def n69_quieto():
    p = ator(kit.PAI, 540, YR, 1.1, expr="serio", olhar=(.7, 0), be=60, ae=-140, frente=(True, False)); return cena("cozinha_dia", [p], cam=(540, 1120, 1.5, 1.55), fx=[rotulo("NÃO AVISOU NINGUÉM", 540, 740, 50, OURO)])


def n69_meia():
    l = ator(kit.LARA, 540, YR + 10, 1.15, expr="riso", olhar=(.3, -.8), bd=150, be=30); return cena("quarto_dia", [l], cam=(540, 1230, 1.35, 1.38), fx=[em(760, 1040, 1.5, peca("meia")), C.brilhos(760, 1020, 130)])


def n69_senta(v=3, txt=None, em_m="cansado", falam=False, z=1.2, esc_al=0.0):
    m = ator(MAEC, 720, YR + 10, 1.05, expr=em_m, olhar=(-.6, .3), fala=falam, be=48, ae=-60); n = ator(kit.NINO, 330, YR + 20, 1.0, expr="feliz", olhar=(.8, -.5), fala=bool(txt)); cam = (540, 1190, z, z + .04)
    def cad(cr, t, d):
        for x in (330, 720): rrect(cr, x - 110, 1240, 220, 260, 20, hexc("#B9783F"), lw=7)
    return cena("cozinha_noite", [m, n], antes=[cad] + ([escuro(esc_al)] if esc_al else []), cam=cam, fx=[mesa("#7EC8A4"), bat(m, v, 1.2)] + ([diz(n, cam, txt, tam=58, ini=0.0, outros=(m,))] if txt else []))


def n69_pergunta(): return n69_senta(3, "Mãe, como foi\no seu dia?")
def n69_quase(): return n69_senta(3, None, "surpreso", z=1.4)
def n69_conta(): return n69_senta([(0, 3), (.25, 12), (.5, 25), (.75, 40)], None, "feliz", True)


def n69_luz():
    m = ator(MAEC, 540, YR, 1.1, expr="riso", olhar=(0, .2), be=30, bd=30)
    def aura_(cr, t, d):
        x, y = m.cabeca(t, d); k = UP(t, 0, .8)
        halo(cr, x, y - 60, 900 * k, 1000 * k, k)
    return cena("cozinha_noite", [m], antes=[escuro(.62), aura_], cam=(540, 1100, 1.2, 1.24), fx=[bat(m, [(0, 40), (.25, 55), (.5, 71)], 1.35), C.brilhos(540, 850, 300, 10)])


def n69_recorde():
    m = ator(MAEC, 540, YR, 1.05, expr="riso", anim="maos_cintura"); l = ator(kit.LARA, 200, YR + 40, .9, expr="riso", olhar=(.6, -.5), anim="palmas"); p = ator(kit.PAI, 880, YR + 20, .95, expr="riso", olhar=(-.6, 0), anim="palmas")
    return cena("cozinha_noite", [l, p, m], cam=(540, 1170, 1.12, 1.15), fx=[bat(m, 71, 1.35), rotulo("RECORDE DA RUA", 540, 680, 72, OURO), C.confete(n=40)] if hasattr(C, "confete") else [bat(m, 71, 1.35), rotulo("RECORDE DA RUA", 540, 680, 72, OURO)])


def n69_vai():
    A = [ator(kit.PAI, 105, YR + 10, .85, expr="feliz", olhar=(.8, 0)), ator(MAEC, 305, YR, .85, expr="feliz", olhar=(.8, 0)), ator(kit.NINO, 510, YR + 40, .75, expr="feliz", olhar=(.8, -.3)), ator(kit.LARA, 700, YR + 50, .72, expr="feliz", olhar=(.8, -.3)), ator(kit.VO, 935, YR, .95, vira=-1, expr="surpreso", olhar=(.8, 0))]
    return cena("casa_porta", A, cam=(540, 1190, 1.05, 1.08), fx=[bat(A[4], 2, 1.15)])


def n69_dia():
    v = ator(kit.VO, 730, YR, 1.08, vira=-1, expr=lambda t, d: "surpreso" if t < d * .35 else "choro", olhar=(.8, .3), be=40, bd=40, ae=-130, ad=-130, frente=(True, True)); n = ator(kit.NINO, 310, YR + 20, 1.0, expr="feliz", olhar=(.8, -.6), fala=True); cam = (540, 1170, 1.2, 1.24)
    return cena("casa_porta", [v, n], cam=cam, fx=[bat(v, [(0, 2), (.4, 20), (.6, 45), (.8, 80)], 1.2), diz(n, cam, "Vó, como foi\no seu dia?", tam=60, ini=0.0, outros=(v,))])


# =================================================== N70: quem deve desculpa anda de costas
def re_(L, x0, x1, s=1.0, y=YR, para=9, **k):
    """anda de costas: a NUCA vem na frente e cresce (boneco de frente andando de lado parece andar normal)."""
    q = lambda t, d: min(1, t / min(d, para))
    k.setdefault("expr", "serio"); k.pop("olhar", None)
    return ator(L, lambda t, d: x0 + (x1 - x0) * q(t, d), lambda t, d: y - 90 + 110 * q(t, d), lambda t, d: s * (.86 + .2 * q(t, d)), costas=True, andar=lambda t, d: t * 1.5 if t < para else 0, **k)


def vem(L, x, y0=1240, y1=1800, s0=.55, s1=1.25, **k):
    """vem na direcao da camera DE COSTAS (a nuca cresce na tela)."""
    q = lambda t, d: min(1, t / d)
    return ator(L, x, lambda t, d: y0 + (y1 - y0) * q(t, d), lambda t, d: s0 + (s1 - s0) * q(t, d), costas=True, andar=lambda t, d: t * 1.5, **k)


def seta_re(x, y, dir_=1):
    def f(cr, t, d):
        for i in range(3):
            q = (t * 1.4 + i / 3) % 1; X = x + dir_ * (i * 70); linha(cr, [(X - dir_ * 22, y - 34), (X + dir_ * 14, y), (X - dir_ * 22, y + 34)], L_, 24, alfa=1 - .6 * q); linha(cr, [(X - dir_ * 22, y - 34), (X + dir_ * 14, y), (X - dir_ * 22, y + 34)], OURO, 13, alfa=1 - .6 * q)
    return f


def n70_a():
    a = vem(JORGE_, 540, 1330, 1850, .62, 1.35); b = ator(kit.MAE, lambda t, d: 170 - 60 * t / d, YR - 120, .72, expr="surpreso", olhar=(.9, .1)); c = ator(LEO_, 920, YR - 110, .72, vira=-1, expr="surpreso", olhar=(.9, .1))
    return cena("duas_casas", [b, c, a], cam=(540, 1180, 1.1, 1.12))


def n70_b():
    a = re_(JORGE_, 240, 830, 1.0); return cena("duas_casas", [a], cam=(540, 1180, 1.12, 1.14))


def n70_40():
    a = re_(JORGE_, 300, 700, 1.05); return cena("vila", [a], cam=(540, 1160, 1.2, 1.22), fx=[C.placa("40 ANOS", 540, 640, 110, 0.0)])


def n70_padaria():
    z = ator(pers("CIDA"), 800, YR - 40, .9, vira=-1, expr="surpreso", olhar=(.9, 0)); a = re_(JORGE_, 180, 520, 1.0, y=YR + 20); return cena("padaria", [z, a], cam=(540, 1180, 1.12, 1.14))


def n70_escada():
    a = ator(JORGE_, lambda t, d: 330 + 330 * t / d, lambda t, d: YR - 90 - 330 * t / d, .78, costas=True, andar=lambda t, d: t * 1.4, be=70, bd=50); return cena("escada", [a], cam=(540, 1180, 1.05, 1.07))


def n70_danca():
    a = ator(JORGE_, 540, YR, 1.05, costas=True, be=lambda t, d: 95 + 45 * math.sin(t * 9), bd=lambda t, d: 95 - 45 * math.sin(t * 9), inclina=lambda t, d: 9 * math.sin(t * 9), pulo=lambda t, d: 24 * abs(math.sin(t * 9)))
    b = ator(CIDA_, 880, YR - 60, .85, vira=-1, expr="riso", olhar=(.8, 0), anim="palmas"); c = ator(kit.VO, 190, YR - 60, .85, expr="riso", olhar=(.8, 0), anim="palmas"); return cena("sala_festa", [b, c, a], cam=(540, 1170, 1.12, 1.14))


def n70_quem():
    a = ator(JORGE_, 540, YR, 1.1, expr="vergonha", olhar=(.8, .5), anim="ombros"); return cena("duas_casas", [a], cam=(540, 1130, 1.35, 1.4), fx=[C.simbolo("?", 300, 760, 150, 0.0), C.simbolo("?", 790, 700, 180, .2)])


def n70_acorda():
    a = ator(PIJ_, lambda t, d: 330 + 470 * min(1, t / (d * .55)), YR, 1.05, costas=True, andar=lambda t, d: t * 1.5 if t < d * .55 else 0, inclina=lambda t, d: -8 * UP(t, d * .55, d * .6))
    par = lambda cr, t, d: (rrect(cr, 930, 200, 300, 1800, 4, hexc("#6E8FC9"), lw=8))
    return cena("quarto_dia", [a], antes=[par], cam=(600, 1230, 1.2, 1.22), fx=[lambda cr, t, d: C.impacto(930, 1330, d * .55, r=230)(cr, t, d)])


def n70_burro():
    n = ator(kit.NINO, 260, YR + 10, 1.0, expr="riso", olhar=(.9, 0), bd=90, ad=-4, fala=True); l = ator(LEO_, 800, YR + 20, .98, expr="triste", olhar=(-.5, .7)); cam = (540, 1220, 1.15, 1.18)
    bk = [ator(L, x, YR - 230, .62, expr="riso", olhar=(.2, .4)) for L, x in ((kit.LARA, 430), (kit.PRIMO, 600), (pers("RAFA"), 960))]
    return cena("sala_aula", bk + [n, l], cam=cam, fx=[diz(n, cam, "BURRO!", tam=96, ini=0.0)])


def n70_re():
    a = re_(kit.NINO, 200, 820, 1.0, expr="vergonha"); g = [ator(kit.LARA, 130, YR - 130, .7, expr="surpreso", olhar=(.9, .1)), ator(kit.PRIMO, 960, YR - 130, .7, vira=-1, expr="surpreso", olhar=(.9, .1))]
    return cena("escola", g + [a], cam=(540, 1260, 1.15, 1.17), fx=[bal("bi, bi, bi", 660, 640, (560, 900), tam=66, ini=.0)])


def n70_sala(cen="sala_aula", L=None):
    p = ator(pers("PROFESSORA"), 330, YR - 20, 1.0, expr="surpreso", olhar=(.9, 0)); n = ator(kit.NINO, lambda t, d: 1000 - 260 * UP(t, 0, .7), YR + 20, 1.0, expr="vergonha", costas=lambda t, d: t < .7, andar=lambda t, d: t * 1.5 if t < .7 else 0, olhar=(0, .5)); return cena(cen, [p, n], cam=(560, 1190, 1.15, 1.17))


def n70_s1(): return n70_sala()
def n70_s2():
    v = [ator(kit.VO, 250, YR - 40, .9, expr="surpreso", olhar=(.8, 0)), ator(CIDA_, 480, YR - 40, .9, expr="surpreso", olhar=(.8, 0))]; n = ator(kit.NINO, 800, YR + 20, 1.0, expr="medo", olhar=(-.8, -.2))
    return cena("estudio_danca", v + [n], cam=(540, 1190, 1.12, 1.14))


def n70_atras():
    """Nino de frente andando de costas pro fundo: ele encolhe e o que ele deixou pra tras fica na cara dele."""
    n = ator(kit.NINO, 640, lambda t, d: YR + 120 - 230 * t / d, lambda t, d: 1.35 - .5 * t / d, expr="triste", olhar=(-.7, .3), andar=lambda t, d: -t * 1.3)
    return cena("patio_escola", [n], cam=(540, 1180, 1.1, 1.08))


def n70_leo():
    l = ator(LEO_, 540, YR - 20, .72, expr="triste", olhar=(-.3, .8), sentado=True); return cena("patio_escola", [l], cam=(540, 1280, 1.05, 1.22))


def n70_longe():
    a = re_(kit.NINO, 130, 560, .95, expr="medo"); l = ator(LEO_, 930, YR - 20, .9, vira=-1, expr="triste", olhar=(.3, .8), sentado=True); return cena("patio_escola", [l, a], cam=(540, 1250, 1.1, 1.12), fx=[C.gotas_suor(330, 1230)])


def n70_desculpa():
    v = lambda t, d: -1 if t < d * .42 else 1
    n = ator(kit.NINO, 360, YR, 1.05, costas=lambda t, d: t < d * .42, expr=lambda t, d: "vergonha" if t < d * .42 else "surpreso", olhar=(.9, .1), fala=lambda t, d: t < d * .35, pulo=lambda t, d: 60 * math.sin(min(1, max(0, (t - d * .38) / .3)) * math.pi)); l = ator(LEO_, 790, YR, 1.0, vira=-1, expr=lambda t, d: "triste" if t < d * .4 else "riso", olhar=(.9, 0)); cam = (560, 1240, 1.25, 1.28)
    return cena("patio_escola", [n, l], cam=cam, fx=[diz(n, cam, "Desculpa.", tam=78, ini=0.0), lambda cr, t, d: C.impacto(360, 1660, d * .42, r=170)(cr, t, d)])


def n70_viu():
    a = ator(JORGE_, 540, YR, 1.1, expr=lambda t, d: "surpreso" if t < d * .45 else "triste", olhar=(-.6, .2), fala=lambda t, d: t > d * .55); cam = (540, 1130, 1.35, 1.4)
    return cena("casa_porta", [a], cam=cam, fx=[lambda cr, t, d: diz(a, cam, "Valdir.", tam=84, ini=d * .55)(cr, t, d)])


def fusca(cr, t=0.0):
    c = hexc("#4FA3D9")
    def forma(cor, w):
        cr.new_path(); cr.move_to(-215, -40); cr.curve_to(-225, -120, -170, -140, -128, -140); cr.curve_to(-95, -235, 75, -245, 105, -138); cr.curve_to(175, -140, 222, -110, 214, -40); cr.close_path(); cr.set_source_rgb(*cor); cr.fill_preserve(); cr.set_source_rgb(*L_); cr.set_line_width(w); cr.stroke()
    forma(c, 9)
    for x0, x1 in ((-98, -14), (4, 76)):
        cr.new_path(); cr.move_to(x0, -138); cr.curve_to(x0 + (14 if x0 < 0 else 0), -205, x1 - (0 if x0 < 0 else 14), -205, x1, -138); cr.close_path(); cr.set_source_rgb(*hexc("#CDEBF7")); cr.fill_preserve(); cr.set_source_rgb(*L_); cr.set_line_width(6); cr.stroke()
    linha(cr, [(-5, -132), (-5, -46)], L_, 5); linha(cr, [(16, -104), (42, -104)], L_, 7)
    for x in (-132, 134):
        cr.new_path(); cr.arc(x, -34, 68, math.pi, 0); cr.close_path(); cr.set_source_rgb(*hexc("#3E8CC0")); cr.fill_preserve(); cr.set_source_rgb(*L_); cr.set_line_width(8); cr.stroke()
        circ(cr, x, -24, 44, hexc("#2B2B38"), lw=7); circ(cr, x, -24, 20, hexc("#E9ECF2"), lw=5)
    circ(cr, 190, -92, 20, hexc("#FFF3C9"), lw=6); rrect(cr, -240, -44, 34, 18, 8, hexc("#C9CED8"), lw=5); rrect(cr, 206, -44, 34, 18, 8, hexc("#C9CED8"), lw=5)


def n70_irmaos():
    a = ator(JORGE_, 270, YR + 10, 1.0, vira=-1, expr="bravo", olhar=(.8, -.2), anim="cruza"); b = ator(VALD_, 810, YR + 10, 1.0, expr="bravo", olhar=(.8, -.2), anim="cruza"); return cena("duas_casas", [a, b], cam=(540, 1180, 1.08, 1.1), fx=[C.placa("IRMÃOS", 540, 640, 100, 0.0)])


def n70_fusca():
    a = ator(JORGE_, 190, YR + 20, .95, expr="bravo", olhar=(.9, .2), bd=70, ad=10, treme=2); b = ator(VALD_, 890, YR + 20, .95, vira=-1, expr="bravo", olhar=(.9, .2), bd=70, ad=10, treme=2); return cena("garagem", [a, b], antes=[em(540, YR - 40, 1.25, fusca)], cam=(540, 1230, 1.1, 1.13))


def n70_sai():
    a = ator(JORGE_, 540, YR, 1.1, costas=True, be=20, bd=20, pulo=lambda t, d: 14 * math.sin(min(1, t / .8) * math.pi)); return cena("casa_porta", [a], cam=(540, 1120, 1.5, 1.55))


def n70_vai():
    a = re_(JORGE_, 160, 560, .95); return cena("duas_casas", [a], cam=(540, 1190, 1.12, 1.14))


def n70_outro():
    a = re_(VALD_, 960, 560, .95); return cena("duas_casas", [a], cam=(540, 1190, 1.12, 1.14))


def n70_devia():
    a = ator(VALD_, 540, YR, 1.1, expr="triste", olhar=(.5, .6)); return cena("duas_casas", [a], cam=(540, 1110, 1.55, 1.6))


def n70_bate():
    """Jorge vem de la do fundo (nuca pra gente); Valdir vem de ca pra la (de frente pra gente). Batem costas com costas."""
    k = lambda t, d: min(1, t / (d * .62)); u = lambda t, d: max(0, t - d * .62)
    b = ator(JORGE_, lambda t, d: 330 + 125 * k(t, d), lambda t, d: 1330 + 270 * k(t, d) - 26 * math.exp(-u(t, d) * 5) * (u(t, d) > 0), lambda t, d: .52 + .4 * k(t, d), costas=True, andar=lambda t, d: t * 1.5 if k(t, d) < 1 else 0)
    a = ator(VALD_, lambda t, d: 760 - 140 * k(t, d), lambda t, d: 1960 - 260 * k(t, d) + 26 * math.exp(-u(t, d) * 5) * (u(t, d) > 0), lambda t, d: 1.42 - .4 * k(t, d), expr=lambda t, d: "serio" if k(t, d) < 1 else "surpreso", olhar=(0, .2), andar=lambda t, d: -t * 1.5 if k(t, d) < 1 else 0)
    return cena("duas_casas", [b, a], cam=(540, 1190, 1.05, 1.08), fx=[lambda cr, t, d: C.impacto(540, 1240, d * .62, r=280)(cr, t, d)])


def n70_viram():
    """os dois giram: agora a gente ve a cara do Jorge."""
    a = ator(JORGE_, 330, YR + 20, 1.05, costas=lambda t, d: t < d * .3, expr=lambda t, d: "surpreso" if t < d * .6 else "choro", olhar=(.9, 0), pulo=lambda t, d: 40 * math.sin(min(1, max(0, (t - d * .22) / .3)) * math.pi)); b = ator(VALD_, 750, YR + 20, 1.05, costas=lambda t, d: t < d * .3, expr=lambda t, d: "surpreso" if t < d * .6 else "choro", olhar=(-.9, 0), pulo=lambda t, d: 40 * math.sin(min(1, max(0, (t - d * .22) / .3)) * math.pi)); return cena("duas_casas", [a, b], cam=(540, 1150, 1.2, 1.25))


def n70_abraco():
    a = ator(JORGE_, 440, YR + 20, 1.05, expr="choro", olhar=(.6, 0), anim="abraco_d"); b = ator(VALD_, 640, YR + 20, 1.05, expr="choro", olhar=(-.6, 0), anim="abraco_e"); return cena("duas_casas", [a, b], cam=(540, 1140, 1.3, 1.34), fx=[C.coracoes(540, 850, 5)])


# =================================================== N71: filho preferido brilha no escuro
def halo(cr, x, y, rx, ry, k=1.0, cor=(1, .9, .48)):
    """luz de verdade (soma em cima do escuro, sem neblina)."""
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    for p, al in ((0, .8), (.45, .55), (.72, .2), (1, 0)): g.add_color_stop_rgba(p, *cor, al * min(1.1, k) * .9)
    cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.set_operator(cairo.OPERATOR_SCREEN); cr.set_source(g); cr.rectangle(-1, -1, 2, 2); cr.fill(); cr.restore()


def aura(a, forca=1.0, cor=hexc("#FFE57A")):
    def f(cr, t, d):
        k = kit.V(forca, t, d)
        if k <= 0: return
        hx, hy = a.cabeca(t, d); x, y, _ = a.pos(t, d); s = S(a, t, d); cy = (hy + y) / 2; h = (y - hy) / 2
        halo(cr, x, cy - 30 * s, 430 * s, h + 330 * s, k * (1 + .06 * math.sin(t * 5)), cor)
    return f


def tinge(a, cor=(1, .92, .45), al=.28, forca=1.0):
    """pinta o proprio boneco de luz."""
    def f(cr, t, d):
        k = kit.V(forca, t, d)
        if k <= 0: return
        cr.push_group(); a.desenhar(cr, t, d); p = cr.pop_group(); cr.set_source_rgba(*cor, al * k); cr.mask(p)
    return f


def apagado(*as_):
    """atores que ficam no escuro (desenhados antes do veu)."""
    return [a.desenhar for a in as_]


def n71_a():
    l = ator(kit.LARA, 690, YR, 1.08, expr="riso", olhar=(-.4, 0), anim="maos_cintura"); n = ator(kit.NINO, 280, YR + 10, 1.02, expr="surpreso", olhar=(.9, 0)); on = lambda t, d: 0 if .16 < t < .26 else UP(t, 0, .12)
    return cena("quarto_noite", [l], antes=apagado(n) + [escuro(.58), aura(l, on)], cam=(520, 1230, 1.22, 1.25), fx=[tinge(l, forca=on), C.brilhos(690, 1300, 280, 9)])


def n71_b():
    l = ator(kit.LARA, 540, YR, 1.1, expr="riso", olhar=(0, 0), anim="comemora"); return cena("quarto_noite", [l], antes=[escuro(.62), aura(l)], cam=(540, 1250, 1.45, 1.5), fx=[tinge(l), C.brilhos(540, 1300, 300, 10)])


def n71_jura():
    m = ator(MAEC, 270, YR, 1.0, expr="serio", olhar=(.2, 0), be=150, ae=-10, fala=True); p = ator(kit.PAI, 770, YR, 1.0, expr="serio", olhar=(-.2, 0), bd=150, ad=-10); cam = (540, 1170, 1.12, 1.14)
    return cena("sala_estar", [m, p], cam=cam, fx=[bal("A gente ama os\ndois igual!", 540, 420, (330, 640), tam=62, ini=0.0)])


def n71_acaba():
    m = ator(MAEC, 200, YR - 10, .92, expr="vergonha", olhar=(.8, .2)); p = ator(kit.PAI, 410, YR - 10, .92, expr="vergonha", olhar=(.8, .2)); n = ator(kit.NINO, 940, YR + 20, .9, expr="triste", olhar=(-.8, 0)); l = ator(kit.LARA, 690, YR + 20, .95, expr="riso", olhar=(0, 0)); on = lambda t, d: UP(t, .12, .3)
    return cena("sala_noite", [l], antes=apagado(m, p, n) + [lambda cr, t, d: escuro(.6 if t > .08 else 0)(cr, t, d), aura(l, on)], cam=(570, 1210, 1.1, 1.13), fx=[tinge(l, forca=on)])


def n71_cao():
    c = ator(None, 640, YR, 1.15, cao=True); l = ator(LEO_, 270, YR + 10, 1.0, expr="triste", olhar=(.9, .5))
    def au(cr, t, d):
        halo(cr, 660, 1540, 470, 400)
    return cena("sala_noite", [c], antes=apagado(l) + [escuro(.55), au], cam=(520, 1310, 1.3, 1.33), fx=[C.brilhos(660, 1500, 280, 9)])


def cama(cr, y=1560, x0=140, x1=940, cor="#5B7FD0", cab="#8A5A34"):
    rrect(cr, x0 - 40, y - 330, 80, 560, 24, hexc(cab), lw=8); rrect(cr, x0, y, x1 - x0, 170, 26, hexc(cor), lw=8); rrect(cr, x0 + 20, y - 74, 250, 100, 40, BRANCO, lw=6)


def na_cama(L, x, y, s=1.0, cor="#7EA3EA", w=430, **k):
    """crianca sentada na cama, coberta ate a cintura. Devolve (ator, coberta)."""
    a = ator(L, x, y, s, sentado=True, sombra=False, **k)
    def cob(cr, t, d): rrect(cr, x - w * .42 * s, y - 150 * s, w * s, 190 * s, 40, hexc(cor), lw=7); rrect(cr, x - w * .42 * s, y - 150 * s, w * s, 46 * s, 22, BRANCO, lw=6)
    return a, cob


def n71_mao():
    n, cob = na_cama(PIJ_, 330, YR + 30, 1.05, expr="triste", olhar=(.8, -.1), bd=85, ad=70); l, cob2 = na_cama(kit.LARA, 800, YR + 10, .9, cor="#F5A6C8", expr="calmo", olhar=(0, 0))
    return cena("quarto_noite", [l], antes=[n.desenhar, cob, escuro(.58), aura(l)], cam=(560, 1290, 1.22, 1.26), fx=[tinge(l), cob2])


def n71_dedo():
    """so a mao dele no escuro: nada acende."""
    n = ator(PIJ_, 540, YR + 60, 1.25, expr="triste", olhar=(.7, -.6), bd=120, ad=40); return cena("quarto_noite", [n], cam=(590, 1230, 1.5, 1.55), fx=[escuro(.45)])


def n71_dez():
    n = ator(kit.NINO, 540, YR, 1.1, expr="riso", olhar=(.3, -.5), bd=140, be=140); return cena("sala_aula", [n], cam=(540, 1220, 1.3, 1.33), fx=[lambda cr, t, d: (cr.save(), cr.translate(540, 900), rrect(cr, -120, -110, 240, 210, 8, BRANCO, lw=7), texto(cr, "10", 0, 50, 150, hexc("#4FA85A")), cr.restore())])


def n71_quintal():
    n = ator(kit.NINO, 520, YR, 1.1, expr="cansado", olhar=(.5, .6), be=50, bd=70, ae=-40, ad=-40, frente=(True, True), inclina=lambda t, d: 6 * math.sin(t * 7)); return cena("quintal", [n], cam=(540, 1250, 1.3, 1.32), fx=[em(680, 1480, 1.8, peca("vassoura"), .25), C.gotas_suor(650, 1190)])


def n71_cedo():
    n, cob = na_cama(PIJ_, 540, YR + 20, 1.15, expr=lambda t, d: "sono" if t < d * .3 else "triste", olhar=(0, .9)); return cena("quarto_noite", [n], antes=[lambda cr, t, d: cama(cr)], cam=(540, 1300, 1.3, 1.33), fx=[cob, escuro(.4)])


def n71_vo():
    n = ator(kit.NINO, 270, YR + 20, 1.0, expr="pensativo", olhar=(.9, -.5), fala=True); v = ator(kit.VO, 780, YR, 1.0, vira=-1, expr="calmo", olhar=(.8, .3)); cam = (540, 1180, 1.12, 1.15)
    return cena("quarto_vo", [n, v], cam=cam, fx=[diz(n, cam, "O meu pai\nbrilhava?", tam=66, ini=0.0)])


def n71_vori():
    v = ator(kit.VO, 540, YR, 1.1, expr="riso", olhar=(0, 0), anim="maos_peito"); return cena("quarto_vo", [v], cam=(540, 1120, 1.4, 1.44))


CINCO = [dict(kit.PRIMO, camisa=hexc(c), cabelo=hexc(h), pele=kit.PAI["pele"]) for c, h in (("#D9433B", "#2B1D14"), ("#3E7FD8", "#4A2F1D"), ("#6FBF73", "#2B1D14"))]


def n71_cinco():
    F = [ator(L, 130 + i * 205, YR + (20 if i % 2 else 0), .74, expr="calmo") for i, L in enumerate([CINCO[0], dict(kit.LARA, camisa=hexc("#F7C948")), CINCO[1], dict(kit.LARA, camisa=hexc("#B88AE0")), CINCO[2]])]
    def f(cr, t, d):
        i = min(4, int(t / d * 5))
        for j, a in enumerate(F):
            if j != i: a.desenhar(cr, t, d)
        escuro(.55)(cr, t, d); aura(F[i])(cr, t, d); a = F[i]; a.kw["expr"] = "riso"; a.desenhar(cr, t, d); a.kw["expr"] = "calmo"; tinge(a)(cr, t, d)
    return cena("sala_noite", [], antes=[f], cam=(540, 1290, 1.02, 1.04), fx=[])


def n71_nada():
    n = ator(kit.NINO, 540, YR, 1.15, expr="pensativo", olhar=(.5, -.6), bd=130, ad=110); return cena("quarto_vo", [n], cam=(540, 1220, 1.45, 1.48), fx=[C.simbolo("?", 780, 850, 150, 0.0)])


def n71_some():
    l, cob = na_cama(kit.LARA, 540, YR + 20, 1.15, cor="#F5A6C8", expr="sono"); g = lambda t, d: 1 - .93 * UP(t, d * .25, d * .85)
    return cena("quarto_noite", [l], antes=[escuro(.58), aura(l, g), lambda cr, t, d: cama(cr)], cam=(540, 1290, 1.28, 1.32), fx=[tinge(l, forca=g), cob, C.zzz(720, 1080)])


def n71_febre():
    n, cob = na_cama(PIJ_, 540, YR + 20, 1.15, expr="cansado", olhar=(0, .4), corar=1.0)
    def term(cr, t, d): cr.save(); cr.translate(655, 1368); cr.rotate(-.35); rrect(cr, -110, -17, 200, 34, 17, BRANCO, lw=5); rrect(cr, -70, -6, 150 * UP(t, 0, .7), 12, 6, VERM, stroke=False); circ(cr, -112, 0, 25, VERM, lw=5); cr.restore()
    return cena("quarto_noite", [n], antes=[lambda cr, t, d: cama(cr)], cam=(540, 1280, 1.3, 1.34), fx=[cob, term, C.placa("40°", 770, 860, 130, .1, VERM, BRANCO), C.gotas_suor(660, 1130)])


def n71_luz():
    n, cob = na_cama(PIJ_, 540, YR + 20, 1.2, expr=lambda t, d: "sono" if t < d * .25 else "bravo", olhar=(.8, 0), be=lambda t, d: 0 if t < d * .3 else 110, ae=120, frente=(True, False), fala=lambda t, d: t > d * .5); cam = (540, 1200, 1.28, 1.3)
    def lz(cr, t, d): cr.set_source_rgba(1, .93, .55, .42 * UP(t, d * .1, d * .3)); cr.rectangle(-300, -300, 1700, 2600); cr.fill()
    return cena("quarto_noite", [n], antes=[lambda cr, t, d: cama(cr)], cam=cam, fx=[cob, lz, lambda cr, t, d: diz(n, cam, "Apaga isso, Lara.", tam=66, ini=d * .52)(cr, t, d)])


def n71_laradorme():
    l, cob = na_cama(kit.LARA, 540, YR + 20, 1.15, cor="#F5A6C8", expr="sono"); return cena("quarto_noite", [l], antes=[lambda cr, t, d: cama(cr)], cam=(540, 1290, 1.3, 1.33), fx=[cob, escuro(.5), C.zzz(720, 1080)])


def n71_minha(z=1.3):
    n, cob = na_cama(PIJ_, 540, YR + 20, 1.15, expr="surpreso", olhar=(0, .7), be=60, bd=60, ae=50, ad=50); return cena("quarto_noite", [n], antes=[escuro(.62), lambda cr, t, d: cama(cr), aura(n, lambda t, d: UP(t, 0, .5))], cam=(540, 1260, z, z + .05), fx=[tinge(n), cob, C.brilhos(540, 1250, 330, 11)])


def n71_maos():
    n, cob = na_cama(PIJ_, 540, YR + 30, 1.0, w=340, expr="aliviado", olhar=(-.5, -.4), be=62, bd=62, ae=20, ad=20); m = ator(MAEC, 200, YR + 60, 1.0, expr="cansado", olhar=(.8, .3), bd=48, ad=12, sentado=True); p = ator(kit.PAI, 880, YR + 60, 1.0, vira=-1, expr="cansado", olhar=(.8, .3), bd=48, ad=12, sentado=True)
    return cena("quarto_noite", [m, p, n], antes=[escuro(.5), lambda cr, t, d: cama(cr, 1590, 240, 840), aura(n)], cam=(540, 1260, 1.12, 1.16), fx=[tinge(n), tinge(m, al=.12), tinge(p, al=.12), cob])


def n71_familia():
    """todos no escuro; a luz vai pra quem precisa: Lara com medo, depois Nino doente."""
    l = ator(kit.LARA, 270, YR, .95, expr=lambda t, d: "medo" if t < d * .5 else "riso", olhar=(0, 0)); n = ator(PIJ_, 800, YR, .95, expr=lambda t, d: "riso" if t < d * .5 else "cansado", olhar=(0, 0)); m = ator(MAEC, 540, YR - 30, .95, expr="calmo", olhar=(lambda t, d: (-.8, .3) if t < d * .5 else (.8, .3)))
    gl, gn = (lambda t, d: 1 - UP(t, d * .4, d * .6)), (lambda t, d: UP(t, d * .4, d * .6))
    return cena("quarto_noite", [l, n], antes=[m.desenhar, escuro(.5), aura(l, gl), aura(n, gn)], cam=(540, 1210, 1.12, 1.15), fx=[tinge(l, forca=gl), tinge(n, forca=gn)])


def n71_manha():
    n = ator(PIJ_, 540, YR, 1.1, expr="riso", anim="bracos_cima"); return cena("quarto_dia", [n], cam=(540, 1230, 1.3, 1.34), fx=[C.placa("36°", 800, 760, 110, .1, hexc("#5FBF6A"), BRANCO)])


def n71_feliz():
    n, cob = na_cama(PIJ_, 540, YR + 20, 1.15, expr="riso", olhar=(0, 0), be=40, bd=40, ae=-130, ad=-130, frente=(True, True)); return cena("quarto_noite", [n], antes=[lambda cr, t, d: cama(cr)], cam=(540, 1280, 1.35, 1.4), fx=[cob, escuro(.42)])


# =================================================== N72: abraco negado vira pedra no bolso
PED, PED2 = hexc("#9A9FAB"), hexc("#7C818E")


def pedra(cr, t=0.0, nome="", s=1.0, seed=0):
    cr.save(); cr.scale(s, s); c = PED if seed % 2 == 0 else PED2
    poly(cr, [(-105, 40), (-120, -20), (-70, -78), (10, -92), (90, -62), (122, 4), (92, 58), (-40, 66)], c, lw=8); linha(cr, [(-62, -52), (-14, -66)], BRANCO, 10, alfa=.6)
    if nome: texto(cr, nome, 0, 16, 66 if len(nome) < 5 else 46 if len(nome) < 7 else 34, BRANCO, contorno=L_, lw=9)
    cr.restore()


def bolso(a, n=6, s=1.0, lado=1, arrasta=True):
    """bolso estufado de pedra, do quadril ate o chao."""
    def f(cr, t, d):
        x, y, _ = a.pos(t, d); q = S(a, t, d); X = x + lado * 128 * q; cr.save(); cr.translate(X, y); cr.scale(q * s, q * s)
        for i in range(n): cr.save(); cr.translate(-46 + (i % 3) * 48, -238 - (i // 3) * 46 + 7 * math.sin(i * 3)); pedra(cr, t, "", .46, i); cr.restore()
        cr.move_to(-92, -250); cr.curve_to(-140, -90, -150, 0, -86, 14); cr.line_to(96, 14); cr.curve_to(160, 0, 140, -90, 92, -250); cr.close_path(); cr.set_source_rgb(*a.L["calca"]); cr.fill_preserve(); cr.set_source_rgb(*L_); cr.set_line_width(8); cr.stroke()
        for i in range(8): linha(cr, [(-88 + i * 23, -232), (-76 + i * 23, -232)], BRANCO, 5, alfa=.8)
        for px, py in ((-50, -110), (36, -150), (10, -50), (70, -70)): cr.new_path(); cr.arc(px, py, 38, 3.5, 5.6); cr.set_source_rgba(*L_, .45); cr.set_line_width(6); cr.stroke()
        cr.restore()
    return f


def poltrona(x, y=YR, s=1.0, cor="#B5643C"):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s); c, c2 = hexc(cor), hexc("#8F4A2A"); rrect(cr, -210, -560, 420, 500, 70, c, lw=8); rrect(cr, -190, -230, 380, 150, 34, c2, lw=7)
        for l in (-1, 1): rrect(cr, l * 215 - 50, -330, 100, 320, 44, c, lw=8)
        cr.restore()
    return f


def vovo(x=540, s=1.0, y=YR, sent=False, **k):
    k.setdefault("expr", "triste"); k.setdefault("olhar", (0, .2)); return ator(AVO_, x, y, s, sentado=sent, **k)


def n72_a():
    """vovo abre os bracos; o pai no telefone vira as costas; NASCE uma pedra e cai no bolso."""
    v = vovo(330, 1.0, expr=lambda t, d: "riso" if t < .55 else "triste", olhar=(.8, 0), be=88, bd=88); p = ator(kit.PAI, lambda t, d: 780 + 90 * UP(t, .4, 1.2), YR + 10, .98, vira=lambda t, d: -1 if t < .35 else 1, expr="serio", olhar=(.7, .3), bd=95, ad=125)
    def cai(cr, t, d):
        k = min(1, max(0, (t - .6) / .4)); 
        if t < .55: return
        cr.save(); cr.translate(570 - 110 * k, 1090 + 340 * k * k - 60 * math.sin(k * 3.14)); cr.rotate(k * 3); pedra(cr, t, "", .72 * pop(t, .55, .15)); cr.restore()
    return cena("sala_estar", [v, p], cam=(560, 1190, 1.12, 1.15), fx=[se(cai, 0, .99), bolso(v, 4, .8), lambda cr, t, d: C.impacto(458, 1500, 1.0, r=150)(cr, t, d), em(890, 1000, .5, lambda cr, t: fone(0, 0, 1, .1)(cr, t, 1))])


def n72_b():
    v = vovo(400, 1.05, expr="triste", olhar=(.6, 1)); return cena("sala_estar", [v], cam=(500, 1420, 1.6, 1.66), fx=[bolso(v, 9, 1.15)])


def n72_cadeira():
    v = vovo(500, 1.08, sent=True, expr=lambda t, d: "bravo" if t % 1.1 < .7 else "cansado", olhar=(0, .5), be=30, bd=30, pulo=lambda t, d: 26 * max(0, math.sin(t * 5.7)), treme=3); return cena("sala_jorge", [v], antes=[poltrona(500, YR, 1.1)], cam=(560, 1230, 1.25, 1.28), fx=[bolso(v, 9, 1.05), C.gotas_suor(640, 1010)])


def n72_arrasta():
    v = vovo(560, 1.0, expr="cansado", olhar=(.8, .4)); v2 = puxando(AVO_, 480, 640, 1.0)
    def risco(cr, t, d): x = v2.pos(t, d)[0]; linha(cr, [(120, YR + 26), (x + 40, YR + 26)], hexc("#5E3A22"), 12, alfa=.7)
    return cena("sala_jorge", [v2], antes=[risco], cam=(560, 1290, 1.3, 1.34), fx=[bolso(v2, 9, 1.15, -1), poeira(330, 1680, .2)])


def n72_balanca():
    v = vovo(560, .95, y=YR - 60, expr="vergonha", olhar=(.4, .4)); m = ator(pers("LIA"), 190, YR + 20, .95, expr="surpreso", olhar=(.8, .2))
    def bl(cr, t, d): rrect(cr, 340, YR - 62, 500, 60, 18, hexc("#D5D9E2"), lw=8); rrect(cr, 700, 860, 290, 190, 20, hexc("#D5D9E2"), lw=8); rrect(cr, 725, 885, 240, 140, 10, hexc("#1B1630"), lw=5); texto(cr, str(int(190 * UP(t, 0, d * .5))), 845, 985, 110, hexc("#7BE0A0")); linha(cr, [(845, 1050), (845, YR - 50)], L_, 26)
    return cena("hospital_quarto", [m, v], antes=[bl], cam=(540, 1190, 1.1, 1.13), fx=[bolso(v, 9, .95)])


def n72_conta():
    v = vovo(270, .9, y=YR, expr="triste")
    def pil(cr, t, d):
        for i, (x, y) in enumerate(((620, 1660), (790, 1650), (950, 1665), (700, 1540), (870, 1545), (785, 1430))): cr.save(); cr.translate(x, y); pedra(cr, t, "", .85, i); cr.restore()
    return cena("hospital_quarto", [v], cam=(540, 1200, 1.08, 1.1), fx=[pil, rotulo("80 KG", 270, 880, 70), rotulo("110 KG", 785, 1230, 84, OURO)])


def pilha(nomes, y0=1640):
    def f(cr, t, d):
        P = ((200, 0), (450, 10), (700, 0), (930, 12), (320, -135), (580, -130), (830, -132), (450, -262), (710, -262))
        for i, nm in enumerate(nomes): cr.save(); cr.translate(P[i][0], y0 + P[i][1]); cr.rotate(.05 * math.sin(i * 7)); pedra(cr, t, nm, 1.05, i); cr.restore()
    return f


def n72_nomes():
    n = ator(kit.NINO, 540, YR - 230, 1.0, expr="surpreso", olhar=(0, .9), anim="maos_rosto"); return cena("sala_jorge", [n], cam=(560, 1350, 1.12, 1.18), fx=[pilha(["PAI", "PRIMA", "ZÉ", "CIDA", "TIO", "PAI", "PRIMA", "TIO", "PAI"])])


def n72_disse():
    v = vovo(560, 1.0, expr="triste", olhar=(-.2, .5), be=60, bd=60); A = [ator(L, x, YR - 60 if i % 2 else YR + 30, .85, costas=True) for i, (L, x) in enumerate(((kit.PAI, 120), (PRIMA_, 300), (TIO_, 800), (ZE_, 980)))]; return cena("sala_estar", [v] + A, cam=(540, 1190, 1.08, 1.12), fx=[bolso(v, 8, .9)])


def n72_tira():
    v = vovo(720, 1.0, sent=True, expr="vergonha", olhar=(-.8, .3)); n = ator(kit.NINO, 300, YR + 30, 1.0, expr="pensativo", olhar=(.4, -.6), bd=150, ad=-10)
    return cena("sala_jorge", [v, n], antes=[poltrona(720)], cam=(520, 1240, 1.18, 1.2), fx=[bolso(v, 8, .95, -1), em(400, 1130, .8, lambda cr, t: pedra(cr, t, "PAI"))])


def _neg(L, txt, x=720, fundo="sala_estar", **k):
    v = vovo(270, .95, expr="triste", olhar=(.8, 0), be=88, bd=88); p = ator(L, x, YR + 10, 1.0, olhar=(.7, .2), fala=True, **k); cam = (540, 1180, 1.14, 1.16)
    return cena(fundo, [v, p], cam=cam, fx=[diz(p, cam, txt, tam=58, ini=0.0)] + ([em(842, 1025, .52, lambda cr, t: fone(0, 0, 1, .1)(cr, t, 1))] if L is kit.PAI else []))


def n72_paidiz(): return _neg(kit.PAI, "Agora não,\ntô no telefone.", expr="serio", bd=95, ad=125)
def n72_tiodiz(): return _neg(TIO_, "Homem não\nabraça homem.", expr="bravo", anim="cruza")


def n72_tio():
    n = ator(kit.NINO, 200, YR + 20, .9, expr="medo", olhar=(.8, -.6), bd=110, ad=20, inclina=6); return cena("sala_jorge", [n], cam=(520, 1290, 1.0, 1.02), fx=[em(660, 1420, lambda t, d: 2.5 * pop(t, 0, .3), lambda cr, t: pedra(cr, t, "TIO"))])


def n72_tio2():
    n = ator(kit.NINO, 540, YR + 60, .62, expr="medo", olhar=(0, -1), be=130, bd=130, ae=20, ad=20)
    return cena("sala_jorge", [n], cam=(540, 1180, 1.0, 1.0), fx=[em(540, 1010, 3.3, lambda cr, t: pedra(cr, t, "TIO"))])


def n72_tres():
    n = ator(kit.NINO, 540, YR + 20, 1.05, expr="surpreso", olhar=(0, .5), be=80, bd=80, ae=60, ad=60)
    return cena("sala_jorge", [n], cam=(540, 1250, 1.2, 1.22), fx=[lambda cr, t, d: [em(x, y, .95 * pop(t, i * d * .3, .25), (lambda nm, i: lambda c, tt: pedra(c, tt, nm, 1, i))(nm, i))(cr, t, d) for i, (nm, x, y) in enumerate((("PRIMA", 270, 1130), ("CIDA", 810, 1130), ("ZÉ", 540, 940))) if t >= i * d * .3]])


def n72_raiva():
    n = ator(kit.NINO, 540, YR, 1.15, expr="bravo", anim="cruza", olhar=(0, 0)); return cena("sala_jorge", [n], cam=(540, 1210, 1.45, 1.5), fx=[C.fumaca(540, 900)] if hasattr(C, "fumaca") else [])


def n72_nova(nm=""):
    n = ator(kit.NINO, 540, YR + 30, 1.2, expr="surpreso", olhar=(0, .9), be=38, bd=38, ae=-75, ad=-75, frente=(True, True)); return cena("sala_jorge", [n], cam=(540, 1330, 1.55, 1.68), fx=[em(540, 1500, .62, lambda cr, t: pedra(cr, t, nm)), C.brilhos(540, 1490, 120)])


def n72_nino():
    return cena("sala_jorge", [], antes=[escuro(.45)], cam=(540, 960, 1.0, 1.08), fx=[em(540, 960, 3.4, lambda cr, t: pedra(cr, t, "NINO"))])


def n72_jogando():
    n = ator(kit.NINO, 700, YR + 10, 1.05, expr="riso", olhar=(.8, .3), be=50, bd=50, ae=-80, ad=-80, frente=(True, True), sentado=True, fala=True); v = vovo(270, 1.0, expr="triste", olhar=(.8, .2), be=88, bd=88); cam = (540, 1180, 1.14, 1.17)
    return cena("sala_noite", [v, n], antes=[], cam=cam, fx=[em(700, 1530, 1.3, peca("controle_game")), diz(n, cam, "Agora não, vô.\nTô jogando.", tam=58, ini=0.0)])


def n72_lembra():
    n = ator(kit.NINO, 540, YR, 1.2, expr="vergonha", olhar=(-.4, .9)); return cena("sala_jorge", [n], cam=(540, 1180, 1.7, 1.85))


def n72_costuma():
    n = ator(kit.NINO, 260, YR + 20, .98, expr="triste", olhar=(.8, -.4)); v = vovo(720, 1.05, sent=True, expr="calmo", olhar=(-.7, .4), fala=True); cam = (540, 1190, 1.15, 1.2)
    return cena("sala_jorge", [v, n], antes=[poltrona(720, YR, 1.05)], cam=cam, fx=[bolso(v, 9, .95), diz(v, cam, "Pedra, a gente\nacostuma.", tam=62, ini=.05)])


def areia(x, y, ini=0.0, n=60, larg=80):
    def f(cr, t, d):
        u = t - ini
        if u < 0: return
        for i in range(n * 2):
            r1, r2, r3 = ((math.sin(i * a) * 43758.5453) % 1.0 for a in (12.9898, 78.233, 39.425))
            q = min(1.0, max(0.0, u * 1.5 - r2 * .8))          # cada grao parte num momento e de um ponto do contorno da pedra
            px = x + (r1 * 2 - 1) * larg * (.8 + .5 * q); py = y + (r3 * 2 - 1) * larg * .5
            circ(cr, px, py + q * q * (YR + 14 + 16 * r3 - py), 6 + 6 * r2, hexc(("#EBCB8B", "#D9B36A", "#C99F55")[i % 3]), stroke=False)
        k = UP(t, ini + .3, ini + 1.2)
        if k > 0: ellipse(cr, x, YR + 24, 150 * k, 34 * k, hexc("#EBCB8B"), lw=5)
    return f


def n72_abraca():
    v = vovo(610, 1.05, sent=True, expr=lambda t, d: "surpreso" if t < d * .25 else "choro", olhar=(-.5, .4), be=75, bd=60, ae=-60, ad=-80, frente=(True, True)); n = ator(kit.NINO, lambda t, d: 240 + 210 * UP(t, 0, .35), YR + 20, 1.05, expr="choro", olhar=(.5, 0), anim="abraco_d")
    return cena("sala_jorge", [v, n], antes=[poltrona(610, YR, 1.05)], cam=(540, 1220, 1.3, 1.34), fx=[C.coracoes(520, 1050, 4, .4)])


def n72_areia():
    n = ator(kit.NINO, 540, YR + 30, 1.15, expr="surpreso", olhar=(0, .8), be=60, bd=60, ae=-30, ad=-30, frente=(True, True)); return cena("sala_jorge", [n], cam=(540, 1380, 1.45, 1.5), fx=[se(em(540, 1455, .7, lambda cr, t: pedra(cr, t, "NINO")), 0, .3), lambda cr, t, d: areia(540, 1440, d * .3)(cr, t, d)])


def n72_soa():
    v = vovo(560, 1.0, sent=True, expr="aliviado", olhar=(.5, .9)); return cena("sala_jorge", [v], antes=[poltrona(560)], cam=(580, 1330, 1.4, 1.44), fx=[bolso(v, 8, 1.1)])


def n72_liga():
    n = ator(kit.NINO, 380, YR, 1.12, expr="serio", olhar=(.8, .1), bd=100, ad=130, be=70, ae=-50, fala=True, frente=(True, False))
    def lista(cr, t, d):
        rrect(cr, 640, 900, 340, 480, 12, hexc("#FFF6DC"), lw=8)
        for i, nm in enumerate(("PAI", "PRIMA", "ZÉ", "CIDA", "TIO")):
            texto(cr, nm, 835, 990 + i * 84, 50, L_)
            if t > d * (.12 + i * .17): linha(cr, [(664, 972 + i * 84), (680, 990 + i * 84), (708, 952 + i * 84)], hexc("#4FA85A"), 13)
    return cena("sala_jorge", [n], cam=(560, 1200, 1.2, 1.23), fx=[lista, em(505, 1105, .62, lambda cr, t: fone(0, 0, 1, .1)(cr, t, 1))])


def n72_fila():
    A = [ator(L, x, YR + (10 if i % 2 else 40), .9, expr=e, olhar=(.8, 0)) for i, (L, x, e) in enumerate(((CIDA_, 110, "calmo"), (ZE_, 340, "vergonha"), (PRIMA_, 560, "vergonha"), (kit.PAI, 790, "vergonha")))]; return cena("casa_porta", A, cam=(500, 1200, 1.08, 1.1))


def n72_f(L, nm):
    v = vovo(640, 1.02, sent=True, expr="riso", olhar=(-.4, .2), be=70, bd=60, ae=-60, ad=-80, frente=(True, True)); p = ator(L, 420, YR + 20, 1.0, expr="choro", olhar=(.5, 0), anim="abraco_d")
    return cena("sala_jorge", [v, p], antes=[poltrona(640, YR, 1.05)], cam=(540, 1190, 1.2, 1.23), fx=[se(em(900, 1330, .8, lambda cr, t: pedra(cr, t, nm)), 0, .3), lambda cr, t, d: areia(900, 1330, d * .3)(cr, t, d), C.coracoes(520, 900, 3, .1)])


def n72_f1(): return n72_f(kit.PAI, "PAI")
def n72_f2(): return n72_f(PRIMA_, "PRIMA")
def n72_f3(): return n72_f(ZE_, "ZÉ")


def n72_praia():
    v = vovo(520, 1.0, sent=True, y=YR - 30, expr="riso", olhar=(0, 0)); n = ator(kit.NINO, 850, YR + 40, .9, expr="riso", olhar=(-.5, -.3), sentado=True)
    def ar(cr, t, d):
        cr.move_to(-300, 1640); 
        for i in range(17): cr.line_to(-300 + i * 105, 1640 + 26 * math.sin(i * 1.7))
        cr.line_to(1400, 2300); cr.line_to(-300, 2300); cr.close_path(); cr.set_source_rgb(*hexc("#EBCB8B")); cr.fill_preserve(); cr.set_source_rgb(*L_); cr.set_line_width(7); cr.stroke()
        for i in range(40): circ(cr, (i * 197) % 1080, 1700 + (i * 71) % 260, 6, hexc("#C99F57"), stroke=False)
    def castelo(cr, t): 
        for x, h in ((-70, 90), (0, 130), (70, 90)): rrect(cr, x - 36, -h, 72, h, 4, hexc("#DDB76F"), lw=6)
        poly(cr, [(0, -130), (0, -200), (50, -180), (0, -160)], VERM, lw=4)
    return cena("sala_jorge", [], antes=[poltrona(520, YR - 20), ar, em(230, 1780, 1.5, praia), v.desenhar, n.desenhar], cam=(540, 1230, 1.08, 1.12), fx=[em(860, 1880, 1.1, castelo)])


def n72_tioporta():
    t_ = ator(TIO_, 540, YR, 1.05, expr="vergonha", olhar=(-.7, .5), be=15, bd=15); return cena("casa_porta", [t_], cam=(560, 1180, 1.22, 1.26), fx=[bolso(t_, 9, 1.05)])


def n72_tiobolso():
    t_ = ator(TIO_, 420, YR, 1.05, expr="vergonha", olhar=(.5, 1)); return cena("casa_porta", [t_], cam=(520, 1440, 1.65, 1.72), fx=[bolso(t_, 9, 1.15), em(560, 1640, .0001, lambda cr, t: None)])


def n72_antes():
    m = dict(TIO_, cabelo=hexc("#2B1D14"), bigode=None, camisa=hexc("#D9433B")); a = ator(m, 290, YR + 10, .95, expr="triste", olhar=(.8, 0), be=88, bd=88); v = vovo(780, 1.0, vira=1, expr="serio", olhar=(.8, .1), anim="cruza"); cam = (540, 1180, 1.14, 1.17)
    return cena("sala_jorge", [a, v], cam=cam, fx=[diz(v, cam, "Homem não\nabraça homem.", tam=58, ini=.05)])


def n72_levanta():
    v = ator(AVO_, 500, YR, 1.08, sentado=lambda t, d: t < d * .35, expr=lambda t, d: "bravo" if t < d * .35 else "serio", olhar=(.8, -.1), be=30, bd=30, treme=lambda t, d: 4 if t < d * .35 else 0); n = ator(kit.NINO, 880, YR + 40, .85, vira=-1, expr="surpreso", olhar=(.7, -.6))
    return cena("sala_jorge", [n, v], antes=[poltrona(500, YR, 1.08)], cam=(560, 1190, 1.2, 1.22), fx=[bolso(v, 3, .8), lambda cr, t, d: C.impacto(500, 1250, d * .35, r=280)(cr, t, d)])


def n72_vaiate():
    v = ator(AVO_, lambda t, d: 170 + 250 * UP(t, 0, d * .5), YR, 1.05, expr=lambda t, d: "serio" if t < d * .45 else "choro", olhar=(.8, 0), andar=lambda t, d: t * 1.3 if t < d * .5 else 0, be=lambda t, d: 8 + 70 * UP(t, d * .4, d * .6), bd=lambda t, d: 8 + 70 * UP(t, d * .4, d * .6), vira=1)
    k = ator(TIO_, 650, YR + 10, 1.05, expr=lambda t, d: "vergonha" if t < d * .5 else "choro", olhar=(-.8, .2), be=lambda t, d: 8 + 67 * UP(t, d * .55, d * .7), bd=lambda t, d: 8 + 67 * UP(t, d * .55, d * .7), ae=lambda t, d: -60 * UP(t, d * .55, d * .7), ad=lambda t, d: -80 * UP(t, d * .55, d * .7))
    return cena("casa_porta", [k, v], cam=(540, 1160, 1.2, 1.26), fx=[se(bolso(k, 9, .95), 0, .65), lambda cr, t, d: areia(790, 1450, d * .65, 70, 90)(cr, t, d), lambda cr, t, d: C.coracoes(540, 850, 5, d * .7)(cr, t, d)])


# ---- N62 (loja de devolver o ano): bolo de verdade e a demissao
def bolo_real(x, y, s=1.0):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        rrect(cr, -175, 62, 350, 22, 11, hexc("#EDEDF2"), lw=6)
        rrect(cr, -135, -40, 270, 104, 18, hexc("#D9984F"), lw=7)
        rrect(cr, -135, 4, 270, 16, 4, hexc("#FFF3DA"), lw=0)
        rrect(cr, -145, -62, 290, 44, 20, hexc("#F58FB0"), lw=7)
        for i, h in enumerate((34, 52, 26, 46, 30)): rrect(cr, -128 + i * 53, -34, 36, h, 17, hexc("#F58FB0"), lw=0)
        for i in range(5): circ(cr, -104 + i * 52, -74, 17, hexc("#E23B3B"), lw=5)
        cr.restore()
    return f


def n62_demissao():
    p = ator(kit.PAI, 690, YR + 20, 1.05, expr="triste", olhar=(.2, .6), be=35, bd=35, ae=-25, ad=-25, frente=(True, True))
    c = ator(dict(TIO_, camisa=hexc("#F2F2F5"), cabelo=hexc("#C9A15A")), 250, YR, 1.1, expr="bravo", olhar=(.8, .1), be=60, ae=-95, bd=75, ad=20, fala=True)
    return cena("cartorio", [c, p], cam=(520, 1200, 1.12, 1.12), fx=[caixa_doc(690, YR - 235)])


def caixa_doc(x, y):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(1.2, 1.2)
        rrect(cr, -70, -95, 46, 90, 6, hexc("#FFFFFF"), lw=5); circ(cr, 40, -70, 34, hexc("#5DB954"), lw=5); rrect(cr, 14, -52, 52, 50, 6, hexc("#D9713C"), lw=5)
        rrect(cr, -115, -20, 230, 130, 8, hexc("#D9A35B"), lw=7); rrect(cr, -115, -20, 230, 26, 6, hexc("#C48A41"), lw=5)
        cr.restore()
    return f


def n62_bolo():
    return cena("cozinha_dia", [], cam=(540, 1000, 1.0, 1.0), fx=[bolo_real(540, 1010, 2.3)])


def n62_paibolo():
    p = ator(kit.PAI, 540, YR + 20, 1.2, expr="riso", olhar=(0, .7), be=45, bd=45, ae=-40, ad=-40, frente=(True, True))
    return cena("cozinha_dia", [p], cam=(540, 1200, 1.1, 1.1), fx=[bolo_real(540, YR - 285, 1.12)])


def n62_olha():
    p = ator(kit.PAI, 310, YR + 20, 1.15, expr="pensativo", olhar=(.9, .5))
    return cena("loja_horas", [p], cam=(540, 1180, 1.05, 1.05), fx=[mesinha, bolo_real(780, 1275, 1.15)])


def mesinha(cr, t, d):
    for x in (600, 930): rrect(cr, x, 1380, 34, 330, 6, hexc("#8A4F26"), lw=6)
    rrect(cr, 555, 1372, 450, 44, 12, hexc("#A9642F"), lw=7)
