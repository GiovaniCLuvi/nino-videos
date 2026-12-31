"""Cenarios e objetos feitos SO para 'A cor da virada' (N74): cada um pintado da cor que vestiu (tinge), fogos que sao tinta, laje da virada, ano verde, goteira de moeda, quarto meio bege,
muro que engole o pai, mercado que nao abre, sofa bege, quintal da pintura, poco bege, notinha, loja, vitrine, rua de cada cor. Cenario = f(cr, t, d), folga de 300 px."""
from palco import *
import cen70 as S70, cen61 as S, cen69 as C9
from cen70 import ceu_, faixa, janela, arvore
from cen61 import papel, tabuas, rodape, moeda
from cen69 import mix, clarao, estrelas69
H = hexc; val = lambda q, t: q(t) if callable(q) else q
BEGE, BEGE_E, BEGE_C = "#D9C19B", "#B89B70", "#EDDDBE"
AMAR, VERM, VERD, AZUL, ROXO, TURQ, OURO = "#F7CB3A", "#E8474E", "#5DBB63", "#4FA3E3", "#9A6BD0", "#2FB5AE", "#FFC72E"
hx = lambda c: "#" + "".join(f"{int(round(min(1, max(0, q)) * 255)):02X}" for q in c)


def tinge(L, cor, k=1.0):
    """o boneco inteiro numa cor so (roupa, pele, cabelo), guardando claro e escuro."""
    c = H(cor); R = dict(L)
    for q in ("pele", "cabelo", "camisa", "calca", "sapato", "sola", "cor2", "bigode", "barba", "iris", "bochecha", "sobr", "manga_cor", "brinco"):
        v = L.get(q); v = H(v) if isinstance(v, str) and v.startswith("#") else v
        if isinstance(v, tuple) and len(v) == 3 and all(isinstance(a, (int, float)) for a in v):
            l = .3 * v[0] + .59 * v[1] + .11 * v[2]; R[q] = mix(v, esc(c, (.66 - l) * .80) if l < .66 else cla(c, min(.8, (l - .66) * 1.5)), k)
    return R


def _suave(cr, pts):
    """contorno fechado e redondo passando pelos pontos."""
    n = len(pts); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); cr.new_path(); cr.move_to(*m(pts[-1], pts[0]))
    for i in range(n): q = m(pts[i], pts[(i + 1) % n]); cr.curve_to(*pts[i], *pts[i], *q)
    cr.close_path()


def borrao74(cr, x, y, r, cor, u=1.0, sem=0.0, pinga=0.0, lw=11, gota=True):
    """mancha de tinta que estoura, de pontas redondas. u 0..1 = abre; pinga = quanto escorre (px)."""
    if u <= .02: return
    c, n, R = H(cor), 11, r * u; br = []
    for i in range(n): a = i * 6.2832 / n + sem + .16 * sen(i * 3.7 + sem); q = R * (.78 + .36 * abs(sen(i * 2.3 + sem * 5))); w = R * (.17 + .13 * abs(sen(i * 1.7 + sem))); br.append(((x, y), (x + q * math.cos(a), y + q * sen(a)), w, w * .66))
    if pinga > 0: br += [((x + q * R, y + R * .2), (x + q * R, y + R * .62 + pinga * (.45 + .55 * abs(sen(i * 2.3 + sem)))), R * .13, R * .085) for i, q in enumerate((-.50, -.14, .20, .52))]
    if gota: br += [((x + R * k * math.cos(a), y + R * k * sen(a)),) * 2 + (R * z, R * z * .5) for a, k, z in ((sem + .3, 1.36, .15), (sem + 1.5, 1.46, .10), (sem + 2.4, 1.32, .17), (sem + 3.6, 1.48, .12), (sem + 4.4, 1.34, .10), (sem + 5.5, 1.44, .15))]
    cr.save(); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for z, k in ((lw, B.LINHA), (0, c)):
        cr.set_source_rgb(*k)
        for p, q, w, e in br: cr.new_path(); cr.move_to(*p); cr.line_to(q[0] + .01, q[1]); cr.set_line_width(w + 2 * z); cr.stroke(); cr.new_path(); cr.arc(*q, e + z, 0, 6.3); cr.fill()
        cr.new_path(); cr.arc(x, y, R * .60 + z, 0, 6.3); cr.fill()
    cr.restore(); ellipse(cr, x - R * .26, y - R * .26, R * .17, R * .10, cla(c, .55), stroke=False); circ(cr, x - R * .02, y - R * .38, R * .05, cla(c, .55), stroke=False)


def fogo74(x, y, r, cor, ini, sem=0.0, dur=.22, pinga=150):
    """foguete de tinta: estoura no ceu, vira mancha e escorre."""
    def f(cr, t, d):
        u = t - ini
        if u < -.18: return
        if u < 0: k = 1 + u / .18; linha(cr, [(x, y + 900 * (1 - k) + 160), (x, y + 900 * (1 - k))], cla(H(cor), .5), 16); circ(cr, x, y + 900 * (1 - k), 20, H(cor), lw=8); return
        k = 1 - math.exp(-u * 16) * math.cos(u * 26); [linha(cr, [(x + r * a * math.cos(q), y + r * a * sen(q)), (x + r * b * math.cos(q), y + r * b * sen(q))], cla(H(cor), .35), 13) for i in range(12) for q in [i * .5236 + sem] for v in [min(1, u / dur)] if v < 1 for a, b in [(.5 + 1.1 * v, .7 + 1.25 * v)]]
        borrao74(cr, x, y, r, cor, k, sem, pinga * min(1, max(0, u - .08) * 2.2))
    return f


# ================================================================ roupa
def cabide74(cr, x, y, s=1.0): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.arc(0, -40, 26, 2.6, 7.3); cr.line_to(0, 10); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 22), (H("#C9CED8"), 9))]; cr.new_path(); [linha(cr, [(-120, 62), (0, 6), (120, 62)], c, w) for c, w in ((B.LINHA, 27), (H("#C98A4E"), 13))]; cr.restore()


def roupa74(cr, x, y, s=1.0, tipo="vestido", cor=AMAR, rot=0.0, cabide=True, remendo=False, t=0.0):
    """(x, y) = a gola. vestido, camisa, short."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cabide and cabide74(cr, 0, -62)
    if tipo == "vestido":
        [linha(cr, [(l * 62, -6), (l * 74, 60)], q, w) for l in (-1, 1) for q, w in ((B.LINHA, 34), (c, 17))]
        cr.new_path(); cr.move_to(-104, 40); cr.curve_to(-60, 84, 60, 84, 104, 40); cr.line_to(86, 230); cr.curve_to(150, 330, 206, 440, 226, 540); cr.curve_to(110, 586, -110, 586, -226, 540); cr.curve_to(-206, 440, -150, 330, -86, 230); cr.close_path(); B.fill_stroke(cr, c, lw=12)
        [linha(cr, [(q * .42, 260), (q, 540)], esc(c, .18), 8) for q in (-150, -56, 56, 150)]; rrect(cr, -92, 212, 184, 34, 12, esc(c, .22), lw=9); ellipse(cr, -52, 128, 14, 38, cla(c, .5), stroke=False)
    elif tipo == "camisa":
        for l in (-1, 1): poly(cr, [(l * 100, 0), (l * 226, 96), (l * 176, 206), (l * 104, 150)], c, lw=12); linha(cr, [(l * 210, 108), (l * 166, 194)], esc(c, .20), 8)
        poly(cr, [(-104, -4), (-46, -20), (0, 34), (46, -20), (104, -4), (122, 400), (-122, 400)], c, lw=12); linha(cr, [(0, 40), (0, 396)], esc(c, .24), 7); [circ(cr, 0, q, 9, cla(c, .5), lw=5) for q in (90, 180, 270, 350)]; [poly(cr, [(l * 46, -22), (0, 34), (l * 64, 64)], cla(c, .22), lw=9) for l in (-1, 1)]
        rrect(cr, 36, 128, 62, 70, 8, esc(c, .10), lw=7); ellipse(cr, -72, 110, 12, 40, cla(c, .5), stroke=False)
        if remendo: cr.save(); cr.translate(-48, 268); cr.rotate(-.12); rrect(cr, -44, -40, 88, 80, 6, esc(c, .20), lw=8); [linha(cr, [(q, -52), (q, -30)], B.LINHA, 6) for q in (-28, 0, 28)]; [linha(cr, [(q, 30), (q, 52)], B.LINHA, 6) for q in (-28, 0, 28)]; cr.restore()
    else:
        poly(cr, [(-104, 0), (104, 0), (142, 230), (16, 240), (0, 120), (-16, 240), (-142, 230)], c, lw=12); rrect(cr, -108, -14, 216, 42, 10, esc(c, .18), lw=10); linha(cr, [(0, 34), (0, 112)], esc(c, .22), 7)
    cr.restore()


def laco74(cr, x, y, s=1.0, cor="#F2679B", rot=0.0):
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for l in (-1, 1): poly(cr, [(l * 10, 20), (l * 70, 132), (l * 26, 120), (l * -4, 40)], esc(c, .12), lw=11); cr.new_path(); cr.move_to(0, 0); cr.curve_to(l * 60, -110, l * 176, -96, l * 166, 0); cr.curve_to(l * 176, 92, l * 60, 100, 0, 0); cr.close_path(); B.fill_stroke(cr, c, lw=12); linha(cr, [(l * 44, -8), (l * 112, -30)], esc(c, .22), 8)
    rrect(cr, -34, -36, 68, 72, 24, cla(c, .16), lw=11); cr.restore()


def tenis74(cr, x, y, s=1.0, cor="#7BE04A", rot=0.0, vira=1):
    """tenis de lado, bico pra direita. (x, y) = meio da sola."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * vira, s); cr.new_path(); cr.move_to(-150, -20); cr.curve_to(-170, -120, -150, -170, -120, -176); cr.curve_to(-90, -150, -50, -150, -30, -178); cr.curve_to(20, -130, 60, -96, 120, -84); cr.curve_to(180, -74, 186, -40, 180, -14); cr.close_path(); B.fill_stroke(cr, c, lw=12)
    [linha(cr, [(-34 + i * 32, -140 + i * 18), (0 + i * 30, -168 + i * 24)], (1, 1, 1), 13) for i in range(4)]; poly(cr, [(-96, -40), (-30, -100), (0, -88), (-50, -36)], (1, 1, 1), lw=8); rrect(cr, -172, -26, 368, 42, 20, (1, 1, 1), lw=11); [linha(cr, [(q, -10), (q + 14, -10)], esc(c, .1), 9) for q in range(-140, 170, 50)]; cr.restore()


# ================================================================ a laje da virada
def _morro(cr, dia=False):
    for j, (y, c) in enumerate(((760, "#3A2F73"), (900, "#463A84"), (1040, "#54469A"))):
        cor = H(c) if not dia else H(("#B9D6A6", "#A5CB94", "#93BF86")[j]); cr.new_path(); cr.move_to(-320, y + 120); cr.curve_to(100, y - 160, 420, y - 60, 700, y + 20); cr.curve_to(900, y - 90, 1200, y - 60, 1420, y + 60); cr.line_to(1420, 1700); cr.line_to(-320, 1700); cr.close_path(); cr.set_source_rgb(*cor); cr.fill()
        for i in range(15):
            q = -290 + i * 116 + 40 * (j % 2); h = 76 + 40 * abs(sen(i * 2.7 + j)); Y = y + 70 + 50 * sen(i * 1.3 + j * 2); k = H(("#F2A0A8", "#8EC9E8", "#F7CF6B", "#A9D8B0", "#D9A2D6")[(i * 3 + j) % 5]); k = k if dia else mix(k, H("#2C2560"), .62)
            rrect(cr, q, Y, 96, h + 60, 3, k, lw=6); on = (i * 7 + j * 3) % 4 > 0; rrect(cr, q + 30, Y + 26, 32, 32, 3, H("#FFE27A") if on and not dia else H("#CFEAF5") if dia else H("#3A3370"), lw=4)


def luzes74(cr, t, y=330, cai=120, n=12, cores=("#FFE27A", "#F2879B", "#8EE0D0", "#B79BF0")):
    for q in range(2):
        a, b = (-200, 560) if not q else (520, 1280); f = lambda u: (a + (b - a) * u, y + cai * 4 * u * (1 - u) * .9); linha(cr, [f(i / 20) for i in range(21)], H("#2A2140"), 8)
        for i in range(n // 2 + 1): X_, Y_ = f(i / (n / 2)); on = (i + q + int(t * 5)) % 3 > 0; c = H(cores[i % 4]); on and circ(cr, X_, Y_ + 30, 42, c, stroke=False, alfa=.28); circ(cr, X_, Y_ + 30, 21, cla(c, .35) if on else esc(c, .35), lw=7)


def laje74(cr, t, d, dia=False, porta_=None, caixa=True):
    """laje da casa do seu Jair na virada: morro com janelinhas, varal de luz, mureta de tijolo sem reboco, ferro de espera, caixa d'agua. porta_ = f(cr) desenhado dentro do vao da escada."""
    ceu_(cr, *(("#8FD3F2", "#F3F5DC") if dia else ("#15123F", "#6A4496")), 1200); dia or estrelas69(cr, 34, 60, 700); dia and nuvens(260, 3)(cr, t, d); _morro(cr, dia)
    if caixa: [rrect(cr, q, 1050, 34, 420, 4, H("#8E8AA6"), lw=9) for q in (830, 1040)]; rrect(cr, 790, 1030, 330, 40, 6, H("#A8A4BE"), lw=9); poly(cr, [(806, 1034), (836, 790), (1074, 790), (1104, 1034)], H("#3E86D0"), lw=11); rrect(cr, 816, 756, 278, 50, 20, H("#3476BC"), lw=10); [linha(cr, [(822 + q * 6, 850 + q * 66), (1088 - q * 6, 850 + q * 66)], H("#3476BC"), 8) for q in range(3)]
    luzes74(cr, t); rrect(cr, -320, 1360, 1740, 230, 4, H("#C9714A"), lw=10)
    for j in range(3):
        for i in range(13): q = -330 + i * 138 + 69 * (j % 2); rrect(cr, q, 1366 + j * 74, 126, 64, 6, H("#D9835A"), lw=6); [rrect(cr, q + 20 + z * 32, 1384 + j * 74, 20, 28, 4, H("#A8583A"), stroke=False) for z in range(3)]
    rrect(cr, -320, 1336, 1740, 40, 6, H("#B8B2C8"), lw=9); [linha(cr, [(q, 1340), (q + z, 1180)], c, w) for q in (40, 72, 104) for z in [6 * sen(q)] for c, w in ((B.LINHA, 17), (H("#A8583A"), 8))]
    faixa(cr, 1586, "#A9A2BC" if dia else "#7E769C"); [linha(cr, [(q, 1590), (540 + (q - 540) * 2.4, 2200)], H("#968FAE" if dia else "#6E668C"), 7) for q in range(-300, 1500, 180)]; linha(cr, [(-320, 1760), (1420, 1760)], H("#968FAE" if dia else "#6E668C"), 7)
    if porta_ is not None:
        rrect(cr, -340, 660, 760, 960, 6, H("#E8A9C4" if dia else "#8E5C96"), lw=12); rrect(cr, -360, 620, 800, 60, 8, H("#D98BB0" if dia else "#7A4A84"), lw=11); rrect(cr, 30, 860, 320, 760, 4, H("#FFE27A"), lw=13); cr.save(); cr.rectangle(38, 868, 304, 744); cr.clip(); porta_(cr); cr.restore(); circ(cr, 190, 780, 34, H("#FFF3B0"), lw=9)


def relogio74(cr, t, d, u=0.0):
    """relogio da igreja; o ponteiro grande e um pincel que vai deixando tinta. u 0..1 = chega na meia-noite."""
    ceu_(cr, "#15123F", "#5A3F8E", 1700); estrelas69(cr, 34, 60, 1500); poly(cr, [(60, 1980), (60, 620), (540, 60), (1020, 620), (1020, 1980)], H("#8A79B8"), lw=14); [linha(cr, [(80, q), (1000, q)], H("#7A69A8"), 8) for q in range(1420, 1950, 110)]
    circ(cr, 540, 860, 420, H("#F2C230"), lw=14); circ(cr, 540, 860, 368, H("#FFF9E6"), lw=11); X_, Y_ = 540, 860; a0 = -1.15; a = a0 * (1 - u) - 1.5708
    for i, c in enumerate((VERM, "#F2913D", AMAR, VERD, AZUL, ROXO)):
        cr.new_path(); cr.arc(X_, Y_, 316 - i * 27, a0 - 1.5708, a); cr.set_source_rgb(*H(c)); cr.set_line_width(28); cr.set_line_cap(cairo.LINE_CAP_BUTT); u > .02 and cr.stroke()
    for i in range(12): q = i * .5236 - 1.5708; i and linha(cr, [(X_ + 330 * math.cos(q), Y_ + 330 * sen(q)), (X_ + 356 * math.cos(q), Y_ + 356 * sen(q))], B.LINHA, 16)
    rrect(cr, 480, 474, 120, 92, 18, H("#E2453B"), lw=10); texto(cr, "12", 540, 546, 80, (1, 1, 1)); linha(cr, [(X_, Y_), (X_, Y_ - 190)], B.LINHA, 40)
    cr.save(); cr.translate(X_, Y_); cr.rotate(a + 1.5708); rrect(cr, -17, -210, 34, 270, 14, H("#C98A4E"), lw=10); rrect(cr, -34, -262, 68, 62, 8, H("#C9CED8"), lw=10); cr.new_path(); cr.move_to(-34, -262); cr.curve_to(-52, -330, -16, -350, 0, -392); cr.curve_to(16, -350, 52, -330, 34, -262); cr.close_path(); B.fill_stroke(cr, H(ROXO), lw=10); cr.restore(); circ(cr, X_, Y_, 38, H("#F2C230"), lw=12)


_MES = ("JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ")
def _folhinha74(cr, papel_, topo_, tinta, dot):
    rrect(cr, 60, 250, 960, 1300, 26, H(papel_), lw=13); rrect(cr, 60, 250, 960, 190, 26, H(topo_), lw=13); texto(cr, "2027", 540, 400, 170, (1, 1, 1)); [circ(cr, q, 250, 24, H("#C9CED8"), lw=9) for q in (260, 540, 820)]
    for i, m in enumerate(_MES): x, y = 100 + (i % 3) * 300, 476 + (i // 3) * 262; rrect(cr, x, y, 280, 236, 14, cla(H(papel_), .3), lw=8); texto(cr, m, x + 140, y + 66, 62, H(tinta)); [circ(cr, x + 40 + a * 40, y + 108 + b * 34, 11, H(dot), stroke=False) for a in range(6) for b in range(4)]


def ano74(cr, t, d, k=0.0, cor=VERD):
    """folhinha do ano inteiro; a tinta desce de janeiro a dezembro."""
    papel(cr, "#C9B7EA", "#BBA6E2", "listra", 1640); tabuas(cr, 1640, "#A8683C", 4); _folhinha74(cr, "#FFFDF4", "#E2553F", "#4A3F5C", "#C9C2D6"); c = H(cor)
    if k <= 0: return
    y = 250 + 1360 * k; cr.save(); cr.new_path(); cr.move_to(-320, -100); cr.line_to(1420, -100); cr.line_to(1420, y); [cr.line_to(q, y + 26 * sen(q * .021 + t * 9)) for q in range(1420, -330, -30)]; cr.close_path(); cr.clip(); _folhinha74(cr, hx(cla(c, .45)), hx(esc(c, .12)), hx(esc(c, .45)), cor); cr.restore()
    if k < 1: cr.save(); cr.rectangle(54, 0, 972, 1557); cr.clip(); [linha(cr, [(q, y + 26 * sen(q * .021 + t * 9)) for q in range(40, 1060, 20)], a, w) for a, w in ((B.LINHA, 40), (c, 22))]; [B._tubo(cr, [(q, y), (q, y + 60 + 46 * sen(q * .7))], 32, c) for q in (170, 330, 560, 700, 910)]; cr.restore()


# ================================================================ a dona Cida e a chuva de moeda
def nuvem74(cr, x, y, s=1.0, t=0.0, cor="#F4F1FA"):
    """nuvenzinha particular, de cara contente."""
    c = H(cor); cr.save(); cr.translate(x, y + 8 * sen(t * 5)); cr.scale(s, s); B._bolhas(cr, [(-150, 14, 76), (-64, -52, 92), (56, -46, 98), (150, 16, 72), (0, 34, 96)], c)
    [circ(cr, l * 46, 0, 12, B.LINHA, stroke=False) for l in (-1, 1)]; cr.new_path(); cr.arc(0, 12, 22, .3, 2.84); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); [ellipse(cr, l * 82, 26, 18, 11, H("#F7A9B8"), stroke=False, alfa=.7) for l in (-1, 1)]; cr.restore()


def chuva74(cr, x, y0, y1, larg, t, n=9, r=34, sem=0.0, vel=1500):
    """moedas caindo sem parar entre y0 e y1; quicam um pouco no fim."""
    h = y1 - y0
    for i in range(n): u = ((t * vel + i * h / n * 1.0 + 97 * sen(i * 5.1 + sem)) % h) / h; moeda(cr, x + larg * (sen(i * 7.7 + sem) * .5), y0 + h * u, r, t * 9 + i * 1.3)


def pilha74(cr, x, y, n=5, r=34, larg=1.0, sem=0.0):
    """montinho de moeda no chao."""
    for j in range(3):
        for i in range(n - j * 2): moeda(cr, x + (i - (n - j * 2 - 1) / 2) * r * 1.25 * larg, y - j * r * .8 - 6 * abs(sen(i * 3 + sem)), r, .5 * sen(i * 2.2 + sem))


def quintal_cida74(cr, t, d):
    """quintal com varal so de roupa amarela."""
    ceu_(cr, "#7CC8F0", "#E4F4EC", 1300); nuvens(170, 2, 20)(cr, t, d); rrect(cr, -320, 940, 1740, 640, 2, H("#A58CD6"), lw=10); [rrect(cr, -320 + i * 150 + 75 * (j % 2), 960 + j * 92, 130, 76, 8, H("#B29BDF"), lw=5) for i in range(12) for j in range(6)]; rrect(cr, -320, 906, 1740, 50, 6, H("#8C73C0"), lw=9)
    linha(cr, [(-320, 560), (100, 600), (540, 616), (980, 600), (1420, 560)], (1, 1, 1), 10); b = .05 * sen(t * 4)
    for x, tp in ((40, "camisa"), (330, "short"), (800, "vestido"), (1060, "camisa")): roupa74(cr, x, 646, .60, tp, AMAR, b + .03 * sen(t * 5 + x), False); [rrect(cr, x + l * 40 - 9, 586, 18, 60, 5, H("#C98A4E"), lw=6) for l in (-1, 1)]
    S.piso(cr, 1560, "#E9D9C4", "#DCC8AE", 200, 140, 5); [(rrect(cr, q, 1420, 150, 150, 14, H("#D9704A"), lw=10), [ellipse(cr, q + 75 + a, 1390 - abs(a) * .3, 22, 66, H("#5DAF62"), lw=8) for a in (-46, 0, 46)]) for q in (-60, 990)]


def quarto_cida74(cr, t, d):
    """de noite: goteira no teto pingando moeda em balde, panela e bacia."""
    papel(cr, "#4A3F86", "#564A96", "bola", 1500); rrect(cr, -320, -320, 1740, 470, 2, H("#6A5CA8"), lw=10); ellipse(cr, 560, 150, 230, 46, H("#4E4288"), lw=9); [linha(cr, [(560 + a, 150), (560 + a * 1.8, 150 + b)], H("#3E3472"), 8) for a, b in ((-120, 60), (130, 54), (-40, 74))]
    janela(cr, 80, 420, 250, 300, "#23235A", "#D9CFF0"); circ(cr, 250, 520, 34, H("#FFF3B0"), stroke=False); tabuas(cr, 1500, "#7A4E6E", 5)


def balde74(cr, x, y, s=1.0, cor="#4FA3E3", dentro=None, rot=0.0, alca=True):
    """balde de frente; y = fundo. dentro = cor da tinta (ou 'moeda')."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if alca: cr.new_path(); cr.arc(0, -230, 116, 3.3, 6.12); cr.set_line_width(20); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(8); cr.set_source_rgb(*H("#C9CED8")); cr.stroke()
    ellipse(cr, 0, -220, 128, 34, H(dentro) if dentro and dentro != "moeda" else esc(c, .45), lw=11)
    if dentro == "moeda": [moeda(cr, q, -232 - 26 * (1 - abs(q) / 100), 34, .4 * sen(q)) for q in (-84, -42, 0, 42, 84)]; [moeda(cr, q, -276, 34, .3) for q in (-34, 26)]
    cr.new_path(); cr.move_to(-128, -218); cr.curve_to(-110, -184, 110, -184, 128, -218); cr.line_to(94, 0); cr.curve_to(60, 16, -60, 16, -94, 0); cr.close_path(); B.fill_stroke(cr, c, lw=12); linha(cr, [(-92, -160), (-76, -40)], cla(c, .5), 14); cr.restore()


def panela74(cr, x, y, s=1.0, cor="#E2553F"): cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(120, -110), (250, -128)], B.LINHA, 40); linha(cr, [(124, -110), (244, -127)], H("#4A3F5C"), 20); ellipse(cr, 0, -140, 134, 30, esc(H(cor), .45), lw=11); [moeda(cr, q, -150 - 20 * (1 - abs(q) / 100), 32, .4 * sen(q)) for q in (-80, -30, 24, 78)]; rrect(cr, -134, -136, 268, 136, 34, H(cor), lw=12); cr.restore()


def banho_cida74(cr, t, d):
    """banheiro azulejado; do chuveiro sai moeda."""
    ceu_(cr, "#8FD8D2", "#8FD8D2"); [rrect(cr, -320 + i * 120, -120 + j * 120, 116, 116, 6, H("#9FE2DC" if (i + j) % 2 else "#86CFC9"), stroke=False) for i in range(15) for j in range(18)]; rrect(cr, -320, 640, 1740, 40, 4, H("#F28FB0"), lw=8)
    [linha(cr, [(540, -40), (540, 330)], c, w) for c, w in ((B.LINHA, 44), (H("#C9CED8"), 24))]; poly(cr, [(440, 400), (500, 320), (580, 320), (640, 400)], H("#C9CED8"), lw=12); ellipse(cr, 540, 404, 122, 28, H("#A9AFBE"), lw=11)


def cortina74(cr, t, y=930, cor="#F7F4FF"):
    """cortina com patinhos, na frente."""
    linha(cr, [(-320, y), (1420, y)], B.LINHA, 30); linha(cr, [(-320, y), (1420, y)], H("#C9CED8"), 15); cr.new_path(); cr.move_to(-320, y + 16); [cr.curve_to(-320 + i * 116 + 30, y + 40, -320 + i * 116 + 86, y + 40, -320 + (i + 1) * 116, y + 16) for i in range(15)]; cr.line_to(1420, 2100); cr.line_to(-320, 2100); cr.close_path(); B.fill_stroke(cr, H(cor), lw=11)
    [linha(cr, [(-320 + i * 116, y + 30), (-320 + i * 116 + 10 * sen(t * 5 + i), 2100)], H("#DCD4F0"), 8) for i in range(15)]
    for i, (a, b) in enumerate(((90, 1180), (330, 1380), (560, 1150), (800, 1360), (1010, 1170), (150, 1560), (620, 1580), (900, 1600))): ellipse(cr, a, b, 58, 40, H("#FFD84D"), lw=8); circ(cr, a + 44, b - 44, 30, H("#FFD84D"), lw=8); poly(cr, [(a + 70, b - 46), (a + 98, b - 36), (a + 70, b - 28)], H("#F2913D"), lw=6); circ(cr, a + 50, b - 50, 6, B.LINHA, stroke=False)


# ================================================================ a prima e as paixoes
def _coracao(cr, x, y, s): cr.new_path(); cr.move_to(x, y + 96 * s); cr.curve_to(x - 150 * s, y - 4 * s, x - 118 * s, y - 112 * s, x - 56 * s, y - 104 * s); cr.curve_to(x - 22 * s, y - 100 * s, x, y - 74 * s, x, y - 54 * s); cr.curve_to(x, y - 74 * s, x + 22 * s, y - 100 * s, x + 56 * s, y - 104 * s); cr.curve_to(x + 118 * s, y - 112 * s, x + 150 * s, y - 4 * s, x, y + 96 * s); cr.close_path()
def coracao74(cr, x, y, s=1.0, cor=VERM, lw=11, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); _coracao(cr, 0, 0, s); B.fill_stroke(cr, H(cor), lw=lw); ellipse(cr, -52 * s, -62 * s, 20 * s, 13 * s, cla(H(cor), .6), stroke=False); cr.restore()


def paixao74(cr, t, n, dentro, a="#F7A9C0", b="#FFD0DC", k=1.0):
    """o coracao com quem ela viu la dentro, e a conta das paixoes do lado."""
    raios(a, b, 540, 880, .5)(cr, t, .4); z = k * (1 + .035 * sen(t * 22)); cr.save(); cr.translate(540, 830); cr.scale(z, z); cr.translate(-540, -830)
    _coracao(cr, 540, 840, 4.75); B.fill_stroke(cr, H(VERM), lw=16); cr.save(); _coracao(cr, 540, 838, 4.30); cr.clip(); dentro(cr, t); cr.restore(); _coracao(cr, 540, 838, 4.30); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke(); cr.restore()
    q = pop74(t, .04); cr.save(); cr.translate(852, 1180); cr.rotate(.10); cr.scale(q, q); coracao74(cr, 0, 0, 1.55, "#FFFFFF", 13); texto(cr, str(n), 0, 48, 150, H(VERM)); cr.restore()


def pop74(t, a): u = max(0, t - a); return (1 - math.exp(-u * 16) * math.cos(u * 28)) if u > 0 else 0


def porta_pizza74(cr, t, d, abre=1.0):
    """corredor de predio com a porta do 302 aberta."""
    ceu_(cr, "#8ED6C4", "#B9E8DA"); [linha(cr, [(q, -300), (q, 1180)], H("#7CC7B4"), 9) for q in range(-300, 1420, 130)]; rrect(cr, -320, 1180, 1740, 340, 2, H("#F4EBDD"), lw=9); rrect(cr, -320, 1160, 1740, 34, 6, (1, 1, 1), lw=8); S.piso(cr, 1500, "#E8B48A", "#DDA376", 160, 130, 5)
    rrect(cr, 470, 420, 520, 1090, 10, (1, 1, 1), lw=12); rrect(cr, 510, 462, 440, 1048, 4, H("#5A4A8A"), lw=10); [rrect(cr, 510, 462 + q * 200, 440, 100, 0, H("#665699"), stroke=False) for q in range(5)]; circ(cr, 730, 560, 40, H("#FFF3B0"), lw=9); clarao(730, 560, 330, .8)(cr, t, d)
    poly(cr, [(950, 462), (1130, 400), (1130, 1600), (950, 1510)], H("#D9704A"), lw=12); circ(cr, 1090, 1030, 17, H("#F7C948"), lw=7); rrect(cr, 640, 330, 180, 76, 12, H("#FFF6DC"), lw=9); texto(cr, "302", 730, 390, 62, B.LINHA); poly(cr, [(480, 1560), (980, 1560), (1040, 1680), (420, 1680)], H("#8E62C9"), lw=10); texto(cr, "OI", 730, 1650, 76, (1, 1, 1))


def pizza74(cr, x, y, s=1.0, abre=1.0):
    """caixa de pizza aberta, de frente."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); abre and rrect(cr, -170, -250 * abre, 340, 240 * abre, 10, H("#F4EBDD"), lw=11); abre and texto(cr, "PIZZA", 0, -110 * abre, 74, H("#E2553F")); poly(cr, [(-170, -14), (170, -14), (200, 60), (-200, 60)], H("#E9D3B0"), lw=11); ellipse(cr, 0, 20, 150, 30, H("#F2B04A"), lw=9); ellipse(cr, 0, 16, 122, 21, H("#FFD766"), stroke=False); [ellipse(cr, a, 18 + b, 19, 8, H("#D9433B"), stroke=False) for a, b in ((-70, 0), (-16, -8), (30, 6), (78, -2))]; rrect(cr, -200, 58, 400, 36, 6, H("#D9BE94"), lw=10); cr.restore()


def volante74(cr, x, y, r, a): [(cr.new_path(), cr.arc(x, y, r, 0, 6.3), cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke()) for c, w in ((B.LINHA, 64), (H("#4A4560"), 42))]; [linha(cr, [(x, y), (x + r * math.cos(a + q), y + r * sen(a + q))], c, w) for q in (0, 2.09, 4.19) for c, w in ((B.LINHA, 46), (H("#4A4560"), 26))]; circ(cr, x, y, r * .28, H("#E2553F"), lw=11)


def cozinha_prima74(cr, t, d, hora="08:05"):
    """cozinha rosa de manha cedo, com relogio de numero grandao."""
    papel(cr, "#FBC7A8", "#F7B690", "bola", 1180); rrect(cr, -320, 1180, 1740, 400, 2, H("#FFF4E6"), lw=9); [linha(cr, [(q, 1184), (q, 1570)], H("#EBDCC8"), 7) for q in range(-300, 1420, 150)]; S.piso(cr, 1560, "#8FD3C8", "#7CC4B8", 170, 130, 4)
    janela(cr, 690, 420, 300, 340, "#FFE7A6", cort="#F28FB0"); rrect(cr, 90, 430, 470, 210, 26, H("#3A3355"), lw=13); texto(cr, hora if int(t * 3) % 2 or t < .3 else hora.replace(":", " "), 325, 584, 132, H("#7CFFB0"))


# ================================================================ o pai bege
def quarto_meio74(cr, t, d):
    """o lado dela e colorido, o lado dele ja amanheceu bege. risca no meio."""
    for i, (a, b) in enumerate((("#3FB8B0", "#6ACBC4"), (BEGE_C, "#E3CFA9"))): cr.save(); cr.rectangle(-320 if not i else 540, -320, 860, 2600); cr.clip(); papel(cr, a, b, "flor", 1480); tabuas(cr, 1480, ("#C97A4E", "#CDB286")[i], 5); rrect(cr, -320, 1440, 1740, 44, 6, H(("#FFFFFF", BEGE_C)[i]), lw=8); cr.restore()
    janela(cr, 60, 380, 270, 330, "#BFE9FB", cort="#F2679B"); janela(cr, 760, 380, 270, 330, "#F2E4C6", BEGE, cort=BEGE_E)
    for x, a, b in ((60, "#F2C230", "#F2679B"), (1020, BEGE, BEGE_C)): rrect(cr, x - 74, 1250, 148, 230, 10, H(esc_(a, .12)), lw=10); linha(cr, [(x, 1250), (x, 1150)], B.LINHA, 20); poly(cr, [(x - 84, 1160), (x - 50, 1030), (x + 50, 1030), (x + 84, 1160)], H(b), lw=11)
    linha(cr, [(540, -300), (540, 2200)], (1, 1, 1), 16)


def esc_(c, k): return hx(esc(H(c), k))


def cama74(cr, frente=False, y=1330):
    """cama de casal vista de frente, metade turquesa, metade bege."""
    if not frente:
        for i, c in enumerate(("#C97A4E", BEGE_E)): cr.save(); cr.rectangle(0 if not i else 540, 0, 540, 2000); cr.clip(); rrect(cr, 150, y - 330, 780, 520, 60, H(c), lw=13); cr.restore()
        rrect(cr, 206, y - 190, 310, 180, 50, H("#FDE3EC"), lw=11); rrect(cr, 564, y - 190, 310, 180, 50, H(BEGE_C), lw=11); return
    for i, (c, q) in enumerate((("#F2679B", "#FFFFFF"), (BEGE, BEGE_C))):
        cr.save(); cr.rectangle(0 if not i else 540, 0, 540, 2200); cr.clip(); cr.new_path(); cr.move_to(130, y + 60); cr.curve_to(300, y + 20, 780, y + 20, 950, y + 60); cr.line_to(984, y + 400); cr.line_to(96, y + 400); cr.close_path(); B.fill_stroke(cr, H(c), lw=13); rrect(cr, 124, y + 30, 832, 84, 30, H(q), lw=11)
        [circ(cr, 190 + a * 118 + 59 * (b % 2), y + 176 + b * 72, 20, H(q), stroke=False) for a in range(7) for b in range(3)]; cr.restore()
    [rrect(cr, q, y + 396, 44, 70, 8, H(c), lw=11) for q, c in ((130, "#C97A4E"), (906, BEGE_E))]; linha(cr, [(540, y + 34), (540, y + 396)], (1, 1, 1), 14)


def cafe74(cr, t, d, k=0.0):
    """o cafe cai preto e vira bege quando encosta na caneca dele. k = quanto encheu."""
    papel(cr, "#7CC4E8", "#6AB6DD", "listra", 1180); rrect(cr, -320, 1180, 1740, 1000, 4, H("#C97A4E"), lw=11); [linha(cr, [(-320, q), (1420, q)], H("#B4683E"), 7) for q in (1330, 1500, 1690)]; b = H(BEGE)
    cr.new_path(); cr.arc(790, 1080, 116, -1.5, 1.7); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 70), (b, 44))]; cr.new_path()
    ellipse(cr, 540, 1330, 330, 44, (.13, .07, .26), stroke=False, alfa=.2); cr.new_path(); cr.move_to(290, 860); cr.line_to(322, 1290); cr.curve_to(360, 1340, 720, 1340, 758, 1290); cr.line_to(790, 860); cr.close_path(); B.fill_stroke(cr, b, lw=14)
    ellipse(cr, 540, 860, 250, 70, esc(b, .30), lw=13); cr.save(); cr.new_path(); cr.save(); cr.translate(540, 860); cr.scale(238, 58); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.clip(); ellipse(cr, 540, 918 - 50 * k, 232, 56, cla(b, .25), lw=8)
    if k > .02: [(cr.new_path(), cr.save(), cr.translate(560, 918 - 50 * k), cr.scale(1, .26), cr.arc(0, 0, 40 + 150 * ((t * 1.6 + i * .33) % 1), 0, 6.3), cr.restore(), cr.set_source_rgba(*esc(b, .25), 1 - (t * 1.6 + i * .33) % 1), cr.set_line_width(9), cr.stroke()) for i in range(3)]
    cr.restore(); texto(cr, "PAI", 540, 1160, 170, esc(b, .32))


def jarra74(cr, x, y, rot, s=1.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.arc(180, -40, 90, -1.6, 1.6); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 58), (H("#3A3355"), 34))]; poly(cr, [(-150, -150), (-210, -110), (-150, -60)], H("#DDF1F8"), lw=11); rrect(cr, -160, -170, 330, 300, 50, H("#DDF1F8"), lw=13); rrect(cr, -146, -20, 302, 136, 40, H("#3E2418"), stroke=False); rrect(cr, -130, -214, 270, 54, 16, H("#3A3355"), lw=11); cr.restore()


def cozinha74(cr, t, d):
    """cozinha de casa, armario laranja e azulejo verde agua."""
    ceu_(cr, "#BFE9E0", "#BFE9E0"); [rrect(cr, -320 + i * 110, -100 + j * 110, 106, 106, 6, H("#CFF1EA" if (i + j) % 2 else "#B2E0D6"), stroke=False) for i in range(16) for j in range(13)]
    [(rrect(cr, q, 230, 250, 330, 12, H("#F2913D"), lw=10), rrect(cr, q + 26, 258, 198, 274, 8, H("#F7A85C"), lw=6), circ(cr, q + (210 if i % 2 else 40), 510, 11, H("#FFF6E4"), lw=5)) for i, q in enumerate((-160, 100, 730, 990))]; janela(cr, 400, 250, 280, 330, "#CFEAF5", cort="#F7CB3A"); rrect(cr, -320, 1300, 1740, 300, 2, H("#F2913D"), lw=10); tabuas(cr, 1560, "#8A5A6E", 4)


def mesa_cafe74(cr, k=0, y=1430, t=0.0):
    """mesa do cafe; os k primeiros objetos ja viraram bege."""
    rrect(cr, -60, y, 1200, 70, 16, H("#FFF6E4"), lw=12); [linha(cr, [(q, y + 70), (q, y + 480)], c, w) for q in (60, 1020) for c, w in ((B.LINHA, 58), (H("#E8D8C0"), 34))]; b = lambda i, c: BEGE if i < k else c; e = lambda i, c: BEGE_E if i < k else c; f = lambda i, c: BEGE_C if i < k else c
    ellipse(cr, 300, y - 8, 122, 22, H(f(1, "#FFFFFF")), lw=10); [B._tubo(cr, [(238 + q * 60, y - 44), (262 + q * 60, y - 44)], 62, H(b(1, "#D9954E"))) for q in range(3)]; [linha(cr, [(236 + q * 60, y - 60), (254 + q * 60, y - 40)], H(e(1, "#A8683C")), 7) for q in range(3)]
    rrect(cr, 470, y - 210, 130, 208, 14, H(f(2, "#FFFFFF")), lw=11); poly(cr, [(470, y - 208), (600, y - 208), (566, y - 270), (504, y - 270)], H(b(2, "#4FA3E3")), lw=11); texto(cr, "LEITE", 535, y - 92, 40, H(e(2, "#4FA3E3")))
    cr.new_path(); cr.move_to(680, y - 180); cr.line_to(700, y - 6); cr.line_to(810, y - 6); cr.line_to(830, y - 180); cr.close_path(); B.fill_stroke(cr, H(b(0, "#F2913D")), lw=11); ellipse(cr, 755, y - 180, 75, 17, H(f(0, "#FFC27A")), lw=9); poly(cr, [(884, y - 70), (1060, y - 70), (1030, y - 4), (914, y - 4)], H(b(3, "#8E62C9")), lw=11); [circ(cr, a, y - 86 - c, 38, H(b(3, q)), lw=9) for a, c, q in ((920, 0, "#E2553F"), (1020, 0, "#7DBB6A"), (970, 34, "#F2C230"))]


def barbearia74(cr, t, d):
    """barbearia por dentro: espelho com lampadas, prateleira de vidro colorido, xadrez no chao."""
    rrect(cr, -320, -320, 1740, 1860, 0, H("#3E6FA8"), stroke=False); [linha(cr, [(q, -300), (q, 1500)], H("#356299"), 9) for q in range(-300, 1420, 110)]; rrect(cr, -320, 1130, 1740, 420, 2, H("#F6E9D8"), lw=9); S.piso(cr, 1530, "#FFFFFF", "#D9433B", 150, 120, 5)
    rrect(cr, 60, 330, 640, 720, 40, H("#C98A4E"), lw=13); rrect(cr, 104, 374, 552, 632, 26, H("#CFEAF5"), lw=10); poly(cr, [(120, 780), (420, 390), (520, 390), (120, 920)], (1, 1, 1), stroke=False, alfa=.35); [circ(cr, a, b, 21, H("#FFF3B0"), lw=7) for a, b in [(82, 410 + i * 140) for i in range(5)] + [(678, 410 + i * 140) for i in range(5)] + [(180 + i * 100, 352) for i in range(5)]]
    rrect(cr, 760, 620, 400, 30, 8, H("#C98A4E"), lw=9); [(rrect(cr, 780 + i * 74, 520 + 20 * (i % 2), 50, 100 - 20 * (i % 2), 12, H(c), lw=8), rrect(cr, 794 + i * 74, 494 + 20 * (i % 2), 22, 30, 5, H("#F4F7FA"), lw=6)) for i, c in enumerate(("#F2679B", "#5DBB63", "#F7CB3A", "#9A6BD0"))]


def leque74(cr, x, y, s=1.0, itens=(), rot=0.0, abre=.17, solto=0.0):
    """leque de cor de loja de tinta; o primeiro item fica por cima."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for i in range(len(itens) - 1, -1, -1):
        c, nome = itens[i]; cr.save(); cr.rotate(i * abre); rrect(cr, -76, -560, 152, 610, 14, H("#FFFDF6"), lw=11); rrect(cr, -62, -546, 124, 330, 8, H(c), lw=8); cr.save(); cr.translate(0, -180); [texto(cr, q, 0, 42 + j * 50, min(46, 190 / max(1, len(q))), B.LINHA) for j, q in enumerate(nome.split("|"))]; cr.restore(); cr.restore()
    circ(cr, 0, 0, 24, H("#C9CED8"), lw=10); cr.restore()


def capa74(cr, x, y, s=1.0, cor="#8E62C9"):
    """capa de barbeiro por cima do corpo. (x, y) = pescoco."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-64, -8); cr.curve_to(-190, 40, -250, 260, -270, 470); cr.curve_to(-120, 520, 120, 520, 270, 470); cr.curve_to(250, 260, 190, 40, 64, -8); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); [linha(cr, [(q * .3, 30), (q, 480)], esc(H(cor), .18), 10) for q in (-160, -60, 60, 160)]; rrect(cr, -70, -26, 140, 40, 18, (1, 1, 1), lw=10); cr.restore()


# ================================================================ ninguem enxerga
def muro_bege74(cr, t, d, div=380):
    """a calcada: casa cor-de-rosa e, do lado, um muro inteiro bege."""
    ceu_(cr, "#7CC8F0", "#DDF1F0", 1000); nuvens(250, 2, 18)(cr, t, d); rrect(cr, -320, 560, 320 + div, 960, 2, H("#F2679B"), lw=11); [janela(cr, q, 760, 170, 210, cort="#FFF1D0") for q in (-140, 110)]; rrect(cr, -330, 520, 340 + div, 54, 6, H("#C0436A"), lw=10); [rrect(cr, q, 1270, 150, 60, 8, H("#D9704A"), lw=8) for q in (-130, 120)]; [circ(cr, q, 1256, 24, H(c), lw=7) for q, c in ((-100, AMAR), (-55, "#FFFFFF"), (-10, VERM), (150, AZUL), (195, AMAR), (240, "#FFFFFF"))]
    rrect(cr, div, 560, 1500, 960, 2, H(BEGE), lw=11); rrect(cr, div - 14, 520, 1520, 54, 6, H(BEGE_E), lw=10); [linha(cr, [(q, 640), (q, 1500)], esc(H(BEGE), .06), 8) for q in range(div + 130, 1420, 190)]; [rrect(cr, a, b, 90, 44, 4, esc(H(BEGE), .07), stroke=False) for a, b in ((div + 60, 700), (div + 300, 1060), (div + 520, 820), (div + 90, 1290), (div + 480, 1330))]
    faixa(cr, 1516, "#DDD3E6"); [linha(cr, [(q, 1520), (q - 60, 1690)], H("#C6BAD4"), 7) for q in range(-300, 1500, 190)]; faixa(cr, 1690, "#8A83A6")


def some74(cr, v, t, d, a, olhar=(0, 0), fecha=0.0, dy=0.0):
    """v some no fundo da mesma cor (a = quanto ainda aparece); so os olhos ficam. fecha 0..1."""
    cr.push_group(); v.desenhar(cr, t, d); cr.pop_group_to_source(); cr.paint_with_alpha(a); olhos74(cr, v, t, d, olhar, fecha, dy)


def olhos74(cr, v, t, d, olhar=(0, 0), fecha=0.0, dy=0.0, k=1.0):
    x, y = v.cabeca(t, d)[:2]; s = (v.s(t, d) if callable(v.s) else v.s) * k; u = (t + 1.1) % 1.5; pk = max(0, 1 - abs(u - .09) / .08) if u < .18 and t > .32 else 0; ab = max(.08, 1 - max(pk, fecha)); ox, oy = olhar[0] + .14 * sen(t * 7.3), olhar[1] + .10 * sen(t * 5.1)
    for l in (-1, 1): cx, cy = x + l * 50 * s, y + (6 + dy) * s; cr.save(); cr.translate(cx, cy); cr.scale(1, ab); circ(cr, 0, 0, 43 * s, (1, 1, 1), lw=8 * s); cr.restore(); ab > .4 and (circ(cr, cx + ox * 15 * s, cy + oy * 15 * s, 23 * s, esc(H(BEGE_E), .45), stroke=False), circ(cr, cx + ox * 15 * s, cy + oy * 15 * s, 12 * s, B.LINHA, stroke=False), circ(cr, cx + ox * 15 * s + 8 * s, cy + oy * 15 * s - 9 * s, 7 * s, (1, 1, 1), stroke=False))


def cartaz74(cr, x, y, s=1.0, rot=0.0, txt="ALUGA-SE", cor="#F7CB3A", enrola=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); h = 330 * (1 - enrola); rrect(cr, -230, -165, 460, h, 6, H(cor), lw=12); cr.save(); cr.rectangle(-226, -161, 452, max(1, h - 8)); cr.clip(); texto(cr, txt, 0, 10, min(104, 620 / len(txt)), B.LINHA); rrect(cr, -160, 52, 320, 22, 8, B.LINHA, stroke=False); rrect(cr, -110, 96, 220, 22, 8, B.LINHA, stroke=False); cr.restore(); enrola > 0 and rrect(cr, -240, -165 + h - 22, 480, 46, 22, esc(H(cor), .10), lw=12); cr.restore()


def mercado74(cr, t, d, abre=0.0, olho=1.0, olhar=0.0, dentro=None):
    """porta de correr do mercado, com um olho eletronico em cima que decide quem entra."""
    rrect(cr, -320, -320, 1740, 1840, 0, H("#F2913D"), stroke=False); [linha(cr, [(q, 200), (q, 1500)], H("#E5822C"), 9) for q in range(-300, 1420, 140)]; rrect(cr, 60, 190, 960, 190, 30, H("#2E7F78"), lw=13); texto(cr, "MERCADO", 540, 340, 158, (1, 1, 1)); [circ(cr, q, 398, 13, H("#FFF3B0" if (i + int(t * 6)) % 2 else "#F7CB3A"), lw=6) for i, q in enumerate(range(90, 1010, 60))]
    rrect(cr, 190, 540, 700, 980, 8, H("#C9CED8"), lw=13); cr.save(); cr.rectangle(220, 570, 640, 950); cr.clip(); rrect(cr, 200, 560, 700, 1000, 0, H("#FFF1C9"), stroke=False)
    for j in range(3): rrect(cr, 210, 830 + j * 210, 660, 24, 4, H("#C98A4E"), lw=7); [rrect(cr, 236 + i * 78, 740 + j * 210 + 14 * (i % 2), 56, 88 - 14 * (i % 2), 8, H((VERM, AMAR, VERD, AZUL, ROXO, "#F2913D", TURQ, "#F2679B")[(i * 3 + j) % 8]), lw=6) for i in range(8)]
    dentro and dentro(cr, t)
    for l in (-1, 1): X = 540 + l * 160 + l * 300 * abre; rrect(cr, X - 160, 570, 320, 960, 4, H("#BFE3F0"), lw=11, alfa=.80); poly(cr, [(X - 120, 1180), (X + 60, 640), (X + 120, 640), (X - 120, 1330)], (1, 1, 1), stroke=False, alfa=.45); rrect(cr, X - l * 130 - 11, 980, 22, 190, 9, H("#5A5E72"), lw=7)
    cr.restore(); rrect(cr, 430, 464, 220, 96, 40, H("#3A3355"), lw=12); circ(cr, 540, 512, 37, (1, 1, 1), lw=7); circ(cr, 540 + 13 * olhar, 512, 19, H("#E2453B" if abre < .1 else "#3FBF63"), stroke=False); circ(cr, 540 + 13 * olhar + 6, 504, 6, (1, 1, 1), stroke=False)
    if olho < 1: cr.save(); cr.new_path(); cr.arc(540, 512, 41, 0, 6.3); cr.clip(); rrect(cr, 490, 466, 100, 92 * (1 - olho), 0, H("#5A4F80"), lw=8); cr.restore()
    [(rrect(cr, q, 1180, 190, 340, 10, H("#8A5A34"), lw=10), [circ(cr, q + 38 + a * 40, 1176 - 26 * (b == 1), 34, H(c), lw=8) for b in (0, 1) for a in range(3 - b)]) for q, c in ((-60, "#E2553F"), (950, "#7DBB6A"))]; [cartaz74(cr, q, 900, .46, r, x, "#FFF6DC") for q, r, x in ((78, -.05, "BANANA"), (1006, .06, "OVO"))]; faixa(cr, 1516, "#E3D6DE"); faixa(cr, 1700, "#8A83A6")


def ponto74(cr, t, d):
    """avenida com ponto de onibus."""
    ceu_(cr, "#FFD98A", "#FFF1D6", 1200); circ(cr, 850, 380, 100, H("#FFF6C4"), stroke=False); [rrect(cr, -300 + i * 190, 1000 - 90 * abs(sen(i * 2.1)), 176, 600, 4, H(("#8E9AD9", "#A9B4E6", "#7C88CB")[i % 3]), lw=8) for i in range(9)]; [rrect(cr, -270 + i * 190 + a * 66, 1060 + b * 90, 38, 46, 4, H("#FFF1C9"), lw=5) for i in range(9) for a in range(2) for b in range(3)]
    faixa(cr, 1330, "#5DAF62"); faixa(cr, 1400, "#E3D6C2"); [linha(cr, [(q, 1404), (q - 40, 1500)], H("#CDBFA8"), 7) for q in range(-300, 1420, 170)]; faixa(cr, 1500, "#6E6A8C"); [rrect(cr, q, 1720, 220, 26, 6, H("#F7E9B0"), stroke=False) for q in range(-280, 1420, 360)]
    [linha(cr, [(q, 700), (q, 1470)], c, w) for q in (70, 520) for c, w in ((B.LINHA, 36), (H("#3E86D0"), 18))]; rrect(cr, 10, 650, 580, 60, 22, H("#3E86D0"), lw=12); rrect(cr, 100, 1290, 390, 34, 10, H("#C98A4E"), lw=10); [linha(cr, [(q, 1326), (q, 1470)], B.LINHA, 20) for q in (140, 450)]; linha(cr, [(760, 1470), (760, 760)], B.LINHA, 28); rrect(cr, 670, 640, 180, 180, 26, H("#E2553F"), lw=12); texto(cr, "BUS", 760, 756, 74, (1, 1, 1))


def onibus74(cr, x, y, s=1.0, t=0.0, gente=()):
    """onibus de lado, indo pra direita. (x, y) = meio do chao."""
    cr.save(); cr.translate(x, y + 7 * sen(t * 40)); cr.scale(s, s); rrect(cr, -700, -720, 1400, 640, 70, H("#2FB5AE"), lw=15); rrect(cr, -700, -330, 1400, 90, 0, H("#FFF6E4"), lw=9); rrect(cr, 230, -700, 300, 74, 14, H("#2A2140"), lw=9); texto(cr, "CENTRO", 380, -642, 58, H("#FFC94A"))
    for i in range(5): q = -650 + i * 212; rrect(cr, q, -600, 184, 220, 22, H("#CFEAF5"), lw=11); i < len(gente) and gente[i] and (cr.save(), cr.rectangle(q + 6, -594, 172, 208), cr.clip(), gente[i](cr, q + 92, -380), cr.restore())
    rrect(cr, 430, -600, 230, 260, 26, H("#CFEAF5"), lw=11); circ(cr, 676, -190, 30, H("#FFF3B0"), lw=10); [(circ(cr, q, -70, 104, H("#3A3355"), lw=14), circ(cr, q, -70, 46, H("#C9CED8"), lw=10), [linha(cr, [(q, -70), (q + 42 * math.cos(t * 30 + a), -70 + 42 * sen(t * 30 + a))], B.LINHA, 9) for a in (0, 2.09, 4.19)]) for q in (-420, 400)]; cr.restore()


def ventania74(cr, t, y0, y1, n=9, cor=(1, 1, 1), v=4200, sem=0.0): [linha(cr, [(q, y), (q + L_, y)], cor, 13) for i in range(n) for y in [y0 + (y1 - y0) * (sen(i * 7.3 + sem) * .5 + .5)] for L_ in [240 + 200 * abs(sen(i * 3.1))] for q in [((t * v + i * 611) % 2200) - 600]]


# ================================================================ o sofa
def sala74(cr, t, d, hora=0.0, volta=0.0):
    """sala de parede vinho com janela que escurece (hora 0..1) e relogio que dispara (volta = voltas do ponteiro)."""
    papel(cr, "#A8466E", "#B4547C", "flor", 1440); tabuas(cr, 1440, "#8A5238", 5); rrect(cr, -320, 1396, 1740, 48, 6, H("#FFF1D0"), lw=8); ceu = hx(mix(H("#9ADCF5"), H("#232560"), hora)); janela(cr, 90, 300, 300, 350, ceu, cort="#F2C230"); hora > .7 and circ(cr, 310, 400, 26, H("#FFF3B0"), stroke=False)
    circ(cr, 800, 440, 140, H("#F2C230"), lw=13); circ(cr, 800, 440, 112, H("#FFFDF4"), lw=9); [linha(cr, [(800 + 92 * math.cos(q * .5236), 440 + 92 * sen(q * .5236)), (800 + 102 * math.cos(q * .5236), 440 + 102 * sen(q * .5236))], B.LINHA, 9) for q in range(12)]; a, b = volta * 6.2832 - 1.5708, volta * .5236 + .6; linha(cr, [(800, 440), (800 + 84 * math.cos(a), 440 + 84 * sen(a))], B.LINHA, 13); linha(cr, [(800, 440), (800 + 56 * math.cos(b), 440 + 56 * sen(b))], H("#E2453B"), 16); circ(cr, 800, 440, 14, B.LINHA, stroke=False)
    ellipse(cr, 540, 1700, 620, 120, H("#3E9C94"), lw=11); ellipse(cr, 540, 1700, 520, 92, H("#57B0A8"), stroke=False)


def sofa74(cr, x=540, y=1640, s=1.0, afunda=0.0, frente=False):
    """sofa bege de tres lugares; y = pes. frente = so o assento da frente e os bracos (por cima de quem senta)."""
    b = H(BEGE); cr.save(); cr.translate(x, y); cr.scale(s, s)
    if not frente:
        [rrect(cr, q - 24, -60, 48, 70, 8, H(BEGE_E), lw=11) for q in (-360, 360)]; rrect(cr, -430, -690, 860, 560, 90, b, lw=14); [linha(cr, [(q, -660), (q, -330)], esc(b, .14), 9) for q in (-143, 143)]; [circ(cr, q, -520, 11, esc(b, .22), stroke=False) for q in (-286, 0, 286)]; [rrect(cr, -430 + i * 287 + 6, -330 + (16 * afunda if i == 1 else 0), 275, 130, 34, cla(b, .10), lw=12) for i in range(3)]
    else: rrect(cr, -420, -220, 840, 170, 26, b, lw=13); linha(cr, [(-380, -76), (380, -76)], esc(b, .14), 8)
    [(rrect(cr, l * 470 - 78, -440, 156, 400, 66, b, lw=14), linha(cr, [(l * 470 - 30, -400), (l * 470 + 30, -400)], esc(b, .14), 9)) for l in (-1, 1)]; cr.restore()


def procura74(cr, x, y, s=1.0, rot=0.0, t=0.0):
    """cartaz de PROCURA-SE com o retrato todo bege: so da pra ver os olhos."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -330, -470, 660, 940, 10, H("#FFF9E6"), lw=14); texto(cr, "PROCURA-SE", 0, -350, 96, H("#E2453B")); rrect(cr, -240, -300, 480, 480, 6, H(BEGE), lw=12); f = .08 if 1.0 < t % 1.6 < 1.1 else 1
    for l in (-1, 1): cr.save(); cr.translate(l * 66, -90); cr.scale(1, f); circ(cr, 0, 0, 52, (1, 1, 1), lw=10); f > .5 and circ(cr, 10 * sen(t * 3), 4, 24, B.LINHA, stroke=False); cr.restore()
    texto(cr, "NOME: PAI", 0, 290, 76, B.LINHA); texto(cr, "COR: BEGE", 0, 388, 76, B.LINHA); circ(cr, 0, -448, 20, H("#E2453B"), lw=8); cr.restore()


# ================================================================ a pintura
def lata74(cr, x, y, s=1.0, cor=AZUL, aberta=True):
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -90, -190, 180, 190, 10, H("#C9CED8"), lw=11); rrect(cr, -90, -140, 180, 92, 0, c, lw=8); ellipse(cr, 0, -190, 90, 24, c if aberta else H("#DDE2EA"), lw=10)
    aberta and [B._tubo(cr, [(q, -186), (q, -186 + h)], 24, c) for q, h in ((-58, 60), (-18, 34), (44, 82))]; cr.new_path(); cr.arc(0, -178, 104, .15, 2.99); cr.set_line_width(8); cr.set_source_rgb(*B.LINHA); cr.stroke(); cr.restore()


def rolo74(cr, x, y, s=1.0, rot=0.0, cor=AZUL):
    """rolo de pintura. (x, y) = a mao no cabo; a espuma fica em cima."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(0, -40), (0, -120), (120, -120), (120, -196), (100, -196)], c, w) for c, w in ((B.LINHA, 25), (H("#C9CED8"), 11))]; rrect(cr, -19, -60, 38, 130, 16, H("#E2553F"), lw=10); rrect(cr, -112, -242, 214, 92, 30, H(cor), lw=12); ellipse(cr, -40, -218, 44, 9, cla(H(cor), .5), stroke=False); cr.restore()


def pincel74(cr, x, y, s=1.0, rot=0.0, cor=ROXO): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -14, -90, 28, 160, 12, H("#C98A4E"), lw=9); rrect(cr, -30, -136, 60, 52, 6, H("#C9CED8"), lw=9); cr.new_path(); cr.move_to(-30, -136); cr.curve_to(-42, -190, -12, -210, 0, -242); cr.curve_to(12, -210, 42, -190, 30, -136); cr.close_path(); B.fill_stroke(cr, H(cor), lw=9); cr.restore()


def chapeu74(cr, v, t, d, dy=0.0):
    """chapeu de jornal na cabeca de v."""
    x, y = v.cabeca(t, d)[:2]; s = (v.s(t, d) if callable(v.s) else v.s); cr.save(); cr.translate(x, y - (92 + dy) * s); cr.rotate(.05 * sen(t * 6 + x)); cr.scale(s, s); poly(cr, [(-150, 10), (0, -130), (150, 10)], H("#F4F1E6"), lw=11); [linha(cr, [(-60 + 14 * i, -26 - 26 * i), (60 - 14 * i, -26 - 26 * i)], H("#B9B4A6"), 7) for i in range(3)]; poly(cr, [(-168, 0), (168, 0), (140, 46), (-140, 46)], H("#FFFDF4"), lw=11); [linha(cr, [(-110, 16 + i * 14), (100, 16 + i * 14)], H("#B9B4A6"), 6) for i in range(2)]; cr.restore()


def por_cima74(cr, v, t, d, desenha):
    """desenha(cr) so aparece em cima do corpo de v (bolinha, mancha)."""
    cr.push_group(); v.desenhar(cr, t, d); g = cr.pop_group(); cr.push_group(); desenha(cr); h = cr.pop_group(); cr.set_source(h); cr.mask(g)


def dois74(cr, a, b, t, d, y, cor=None, onda=16, pingos=True):
    """a de cima da linha y, b de baixo; na emenda, uma onda de tinta da cor dada."""
    lin = lambda q: y + onda * sen(q * .024 + t * 10)
    for v, m in ((a, -2500), (b, 4500)): cr.save(); cr.new_path(); cr.move_to(-500, m); [cr.line_to(q, lin(q)) for q in range(-500, 1600, 30)]; cr.line_to(1600, m); cr.close_path(); cr.clip(); (v.desenhar if hasattr(v, "desenhar") else v)(cr, t, d); cr.restore()
    if cor: por_cima74(cr, a if hasattr(a, "desenhar") else b, t, d, lambda cr: [linha(cr, [(q, lin(q)) for q in range(-100, 1200, 24)], c, w) for c, w in ((B.LINHA, 40), (H(cor), 24))])


def quintal_tinta74(cr, t, d):
    """quintal com lencol branco de fundo e plastico no chao, pronto pra pintar o pai."""
    ceu_(cr, "#8FD3F2", "#E9F6DC", 1200); nuvens(190, 3, 20)(cr, t, d); [circ(cr, q, 760 + 40 * sen(q), 190, H("#6DB56B"), lw=9) for q in range(-280, 1420, 190)]; [circ(cr, q, 790 + 40 * sen(q), 186, H("#6DB56B"), stroke=False) for q in range(-280, 1420, 190)]
    linha(cr, [(60, 470), (1020, 470)], B.LINHA, 34); linha(cr, [(60, 470), (1020, 470)], H("#C98A4E"), 18); [linha(cr, [(q, 440), (q, 1560)], c, w) for q in (70, 1010) for c, w in ((B.LINHA, 36), (H("#C98A4E"), 20))]; cr.new_path(); cr.move_to(110, 480); cr.line_to(970, 480); cr.curve_to(990, 900, 960, 1300, 990, 1600); cr.line_to(90, 1600); cr.curve_to(120, 1300, 90, 900, 110, 480); cr.close_path(); B.fill_stroke(cr, H("#F6F4FC"), lw=11)
    [linha(cr, [(q, 500), (q + 12 * sen(t * 3 + q), 1580)], H("#DDD8EE"), 9) for q in range(200, 960, 130)]; [circ(cr, q, 474, 15, H("#E2553F"), lw=7) for q in range(150, 960, 190)]; faixa(cr, 1580, "#8CCB7A"); cr.new_path(); cr.move_to(40, 1600); cr.line_to(1040, 1600); cr.line_to(1190, 1960); cr.line_to(-110, 1960); cr.close_path(); B.fill_stroke(cr, H("#CFE3F2"), lw=10); [linha(cr, [(540 + a, 1604), (540 + a * 1.3, 1950)], H("#B7CFE2"), 7) for a in (-360, -120, 120, 360)]


def poca_tinta74(cr, x, y, k, cores, t=0.0):
    """poca de tinta que cresce no chao, uma cor dentro da outra."""
    for i, c in enumerate(cores): r = 420 * k * (1 - i * .24); r > 14 and ellipse(cr, x + 20 * sen(i * 2.4), y + 4 * i, r, r * .20, H(c), lw=11 if i == 0 else 7)


# ================================================================ a regra e o poco
def cadeado74(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.arc(0, -60, 62, 3.1416, 0); cr.line_to(62, 0); cr.move_to(-62, -60); cr.line_to(-62, 0); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 50), (H("#C9CED8"), 28))]; cr.new_path(); rrect(cr, -106, -24, 212, 170, 26, H("#F2C230"), lw=13); circ(cr, 0, 46, 22, B.LINHA, stroke=False); rrect(cr, -9, 50, 18, 50, 6, B.LINHA, stroke=False); cr.restore()


def livro74(cr, x, y, s=1.0, tranca=0.0, t=0.0):
    """o livro das cores aberto: cada uma com o que ela traz. a pagina do bege tem cadeado."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -500, -390, 1000, 800, 30, H("#7A2E4A"), lw=15); [(cr.new_path(), cr.move_to(0, -350), cr.curve_to(l * 160, -400, l * 330, -390, l * 466, -356), cr.line_to(l * 466, 356), cr.curve_to(l * 330, 326, l * 160, 320, 0, 370), cr.close_path(), B.fill_stroke(cr, H("#FFF9E6"), lw=12)) for l in (-1, 1)]
    for i, (c, n) in enumerate(((AMAR, "DINHEIRO"), (VERM, "PAIXÃO"), (VERD, "SORTE"), (AZUL, "CALMA"))): yy = -280 + i * 158; borrao74(cr, -390, yy + 34, 50, c, 1, i * 1.3, lw=8, gota=False); texto(cr, n, -210, yy + 54, min(56, 380 / len(n)), B.LINHA)
    rrect(cr, 70, -300, 340, 420, 14, H(BEGE), lw=11); texto(cr, "BEGE", 240, 220, 104, B.LINHA); linha(cr, [(100, 264), (380, 264)], H("#E2453B"), 12)
    if tranca > .02: cadeado74(cr, 240, -70, 1.15 * tranca, .12 * sen(t * 20) * (tranca < .98)); 
    cr.restore()


def poco74(cr, t, d, placa=True, tampa=0.0):
    """o poco bege cortado ao meio: la em cima a rua, la no fundo quem caiu."""
    ceu_(cr, "#7CC8F0", "#DDF1F0", 420); nuvens(120, 2, 20)(cr, t, d); rrect(cr, -320, 330, 1740, 1900, 2, H("#7A4E6E"), lw=11); rrect(cr, -320, 300, 1740, 70, 20, H("#7DBB6A"), lw=10); [ellipse(cr, a, b, 44, 28, H("#8E6080"), stroke=False) for a, b in ((-60, 560), (40, 900), (10, 1280), (1050, 640), (1010, 1010), (1080, 1400), (60, 1620), (980, 1700))]
    g = cairo.LinearGradient(0, 330, 0, 1800); g.add_color_stop_rgb(0, *H("#F3E6CB")); g.add_color_stop_rgb(1, *H("#BFA279")); cr.new_path(); cr.move_to(170, 292); cr.line_to(910, 292); cr.line_to(870, 1760); cr.line_to(210, 1760); cr.close_path(); cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(14); cr.stroke()
    cr.save(); cr.rectangle(177, 284, 726, 30); ceu_(cr, "#BFE4F2", "#BFE4F2") if False else cr.set_source_rgb(*H("#CDE9F3")); cr.new_path(); cr.rectangle(178, 270, 724, 26); cr.fill(); cr.restore()
    cr.save(); cr.new_path(); cr.move_to(176, 296); cr.line_to(904, 296); cr.line_to(866, 1754); cr.line_to(214, 1754); cr.close_path(); cr.clip()
    for l in (0, 1): g = cairo.LinearGradient(170 if not l else 910, 0, 390 if not l else 690, 0); g.add_color_stop_rgba(0, .36, .25, .16, .62); g.add_color_stop_rgba(1, .36, .25, .16, 0); cr.set_source(g); cr.paint()
    for i in range(7): y = 420 + i * 215; cr.new_path(); cr.move_to(150, y - 46); cr.curve_to(330, y + 34, 750, y + 34, 930, y - 46); cr.set_source_rgb(.60, .47, .32); cr.set_line_width(8); cr.stroke()
    cr.restore(); ellipse(cr, 540, 300, 366, 40, H("#B8946A"), lw=13); ellipse(cr, 540, 292, 330, 26, H("#CDE9F3"), stroke=False); [linha(cr, [(a, b), (a - 8, b + 90)], (.55, .43, .29), 8) for a, b in ((250, 620), (286, 610), (322, 616), (780, 820), (816, 812), (270, 1100), (306, 1090))]
    if placa: linha(cr, [(80, 310), (80, 130)], B.LINHA, 26); linha(cr, [(80, 310), (80, 130)], H("#A8683C"), 11); rrect(cr, -90, 60, 320, 120, 14, H(BEGE), lw=11); texto(cr, "BEGE", 60, 148, 92, B.LINHA); poly(cr, [(186, 78), (260, 120), (186, 162)], H(BEGE), lw=11)


def placar74(cr, x, y, s=1.0, n=357, t=0.0):
    """placar da laje: quantos dias faltam."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(q, 190), (q, 620)], c, w) for q in (-260, 260) for c, w in ((B.LINHA, 44), (H("#8E8AA6"), 24))]; rrect(cr, -430, -260, 860, 470, 40, H("#2A2140"), lw=16); [circ(cr, a, b, 12, H("#FFE27A" if (i + int(t * 6)) % 2 else "#E2703A"), stroke=False) for i, (a, b) in enumerate([(-390 + q * 78, -234) for q in range(11)] + [(-390 + q * 78, 184) for q in range(11)])]
    texto(cr, "PRÓXIMA VIRADA", 0, -136, 80, (1, 1, 1)); texto(cr, str(n), -80, 130, 270, H("#FF6A4D")); texto(cr, "DIAS", 280, 126, 84, H("#FF6A4D")); cr.restore()


def festa_murcha74(cr, t):
    """sobra da festa: bexiga murcha, confete no chao, garrafa."""
    for x, y, c in ((90, 1690, VERM), (960, 1730, AZUL), (860, 1640, AMAR)): ellipse(cr, x, y, 44, 26, H(c), lw=9); [linha(cr, [(x + 40, y), (x + 84, y + 14), (x + 120, y - 4)], B.LINHA, 6)]
    [rrect(cr, (i * 137) % 1140 - 30, 1620 + (i * 53) % 270, 22, 13, 3, H((AMAR, VERM, VERD, AZUL, "#FFFFFF")[i % 5]), stroke=False) for i in range(30)]


# ================================================================ passando roupa
def lavanderia74(cr, t, d):
    """area de servico: azulejo amarelo claro, varal cheio de cor, maquina girando."""
    ceu_(cr, "#FBE7B0", "#FBE7B0"); [rrect(cr, -320 + i * 130, -100 + j * 130, 125, 125, 6, H("#FDF0C8" if (i + j) % 2 else "#F6DD9C"), stroke=False) for i in range(14) for j in range(13)]; janela(cr, 700, 340, 300, 330, "#BFE9FB"); S.piso(cr, 1500, "#6FB7C9", "#5FA6B9", 170, 130, 5); rrect(cr, -320, 1450, 1740, 56, 6, (1, 1, 1), lw=8)
    linha(cr, [(-320, 400), (240, 440), (640, 400)], (1, 1, 1), 11); [roupa74(cr, x, 500, .52, tp, c, .06 * sen(t * 3 + x), False) for x, tp, c in ((60, "vestido", TURQ), (300, "camisa", VERM), (520, "short", ROXO))]


def maquina74(cr, x, y, s=1.0, t=0.0):
    """maquina de lavar com a roupa colorida girando no vidro. y = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -210, -460, 420, 460, 26, (1, 1, 1), lw=13); rrect(cr, -210, -460, 420, 88, 24, H("#D6DEEA"), lw=11); [circ(cr, q, -416, 17, H(c), lw=7) for q, c in ((-160, "#E2553F"), (-110, "#F2C230"))]; rrect(cr, 30, -440, 150, 48, 10, H("#3A3355"), lw=7); circ(cr, 0, -190, 146, H("#C9CED8"), lw=12); circ(cr, 0, -190, 112, H("#7CC4E8"), lw=10); cr.save(); cr.new_path(); cr.arc(0, -190, 106, 0, 6.3); cr.clip(); cr.translate(0, -190); cr.rotate(t * 7); [ellipse(cr, 58 * math.cos(q), 58 * sen(q), 50, 34, H(c), lw=7) for q, c in ((0, VERM), (1.57, AMAR), (3.14, VERD), (4.71, ROXO))]; cr.restore(); cr.restore()


def tabua74(cr, x, y, s=1.0, cor="#F2679B"): cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(-a, 20), (a, 380)], c, w) for a in (-170, 170) for c, w in ((B.LINHA, 32), (H("#C9CED8"), 16))]; cr.new_path(); cr.move_to(-330, -20); cr.line_to(240, -20); cr.curve_to(330, -20, 390, 0, 400, 14); cr.curve_to(390, 34, 330, 44, 240, 44); cr.line_to(-330, 44); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); cr.restore()


def ferro74(cr, x, y, s=1.0, rot=0.0, cor="#3E86D0"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-110, -80); cr.curve_to(-90, -170, 40, -170, 60, -90); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 46), (H("#3A3355"), 25))]; cr.new_path(); cr.move_to(-130, 0); cr.line_to(-120, -78); cr.line_to(50, -96); cr.curve_to(120, -86, 160, -40, 180, 0); cr.close_path(); B.fill_stroke(cr, H(cor), lw=12); rrect(cr, -136, -8, 324, 26, 10, H("#DDE2EA"), lw=10); cr.restore()


def traca74(cr, x, y, s, t): cr.save(); cr.translate(x, y); cr.scale(s, s); a = .5 + .5 * abs(sen(t * 24)); [(cr.save(), cr.scale(l * a, 1), ellipse(cr, 40, -14, 42, 30, H("#8E82A8"), lw=7), ellipse(cr, 32, 20, 28, 20, H("#B3A8C9"), lw=7), cr.restore()) for l in (-1, 1)]; ellipse(cr, 0, 0, 13, 34, H("#5A4F70"), lw=7); [linha(cr, [(l * 4, -30), (l * 18, -56)], B.LINHA, 5) for l in (-1, 1)]; cr.restore()


def roupeiro74(cr, t, d, abre=1.0):
    """o guarda-roupa da casa: do lado dela nao cabe mais nada, do dele uma camisa so."""
    papel(cr, "#7A9ED9", "#8BACE2", "listra", 1660); tabuas(cr, 1660, "#8A5238", 4); rrect(cr, 20, 250, 1040, 1420, 20, H("#C98A4E"), lw=14); rrect(cr, 60, 300, 460, 1320, 8, H("#7A4E34"), lw=11); rrect(cr, 560, 300, 460, 1320, 8, H("#7A4E34"), lw=11)
    [linha(cr, [(q, 396), (q + 420, 396)], c, w) for q in (80, 580) for c, w in ((B.LINHA, 26), (H("#DDE2EA"), 12))]; cr.save(); cr.rectangle(66, 306, 448, 1308); cr.clip(); cs = (TURQ, "#F2679B", ROXO, AMAR, VERD, "#F2913D", VERM, AZUL)
    [roupa74(cr, 96 + i * 56, 520, .62, "vestido" if i % 2 else "camisa", cs[i], .02 * sen(t * 5 + i)) for i in range(8)]; [rrect(cr, 80 + (i % 4) * 106, 1000 + (i // 4) * 96, 96, 86, 10, H(cs[(i * 3 + 1) % 8]), lw=8) for i in range(8)]; [tenis74(cr, 150 + (i % 3) * 140, 1290 + (i // 3) * 130, .38, cs[(i * 5 + 2) % 8]) for i in range(6)]; cr.restore()
    roupa74(cr, 790, 500, .96, "camisa", BEGE, .04 * sen(t * 3), True, True)


# ================================================================ a notinha
def nota74(cr, x, y, s=1.0, rot=0.0, linhas=(), k=1.0, amassa=0.0, t=0.0, titulo="LOJA DA ESQUINA"):
    """notinha de loja. linhas = [(texto, riscado?)]. k = quanto desenrolou."""
    h = (190 + 118 * len(linhas) + 60) * k; cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); w = 300; n = 12; pts = [(-w + i * 2 * w / n, -14 if i % 2 else 8) for i in range(n + 1)] + [(w - i * 2 * w / n, h + (14 if i % 2 else -8)) for i in range(n + 1)]
    poly(cr, [(a + 12, b + 14) for a, b in pts], (.13, .07, .26), stroke=False, alfa=.18); poly(cr, pts, H("#FFFEF8"), lw=11); cr.save(); cr.rectangle(-w, 0, 2 * w, max(1, h - 10)); cr.clip(); texto(cr, titulo, 0, 90, 52, B.LINHA); linha(cr, [(-w + 40, 128), (w - 40, 128)], H("#B9B4C6"), 7)
    for i, (q, r) in enumerate(linhas):
        Y = 214 + i * 118; texto(cr, q, 0, Y, min(76, 780 / len(q)), H("#B0A9BE") if r else B.LINHA)
        if r: linha(cr, [(-w + 50, Y - 24), (w - 50, Y - 30)], H("#E2453B"), 15)
    cr.restore(); cr.restore()


def notinha74(cr, x, y, s=1.0, rot=0.0, onda=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-46, -80); cr.curve_to(-20, -80 - 20 * onda, 20, -80 + 20 * onda, 46, -80); cr.curve_to(46 + 30 * onda, -30, 46 - 30 * onda, 30, 46, 80); cr.curve_to(20, 80 - 20 * onda, -20, 80 + 20 * onda, -46, 80); cr.curve_to(-46 - 30 * onda, 30, -46 + 30 * onda, -30, -46, -80); cr.close_path(); B.fill_stroke(cr, H("#FFFEF8"), lw=10); [linha(cr, [(-26, -46 + i * 26), (26 - 12 * (i % 2), -46 + i * 26)], H("#9A93AC"), 7) for i in range(5)]; cr.restore()


# ================================================================ a loja, um dia antes da virada
def loja74(cr, t, d, faixa_=True):
    """loja de roupa por dentro: parede azul, arara cheia, faixa de fim de ano."""
    rrect(cr, -320, -320, 1740, 1900, 0, H("#5B6FC4"), stroke=False); [rrect(cr, -320 + i * 200, -320, 100, 1880, 0, H("#667ACE"), stroke=False) for i in range(9)]; tabuas(cr, 1500, "#C98A6A", 5); rrect(cr, -320, 1452, 1740, 52, 6, (1, 1, 1), lw=8)
    faixa_ and (poly(cr, [(60, 210), (1020, 210), (980, 280), (1020, 350), (60, 350), (100, 280)], H("#E2453B"), lw=12), texto(cr, "ÚLTIMO DIA", 540, 316, 98, (1, 1, 1))); [(linha(cr, [(q, -300), (q, 60)], B.LINHA, 9), poly(cr, [(q - 60, 130), (q - 26, 50), (q + 26, 50), (q + 60, 130)], H("#F2C230"), lw=10), circ(cr, q, 136, 24, H("#FFF3B0"), lw=8)) for q in (180, 900)]
    [linha(cr, [(a, 560), (b, 560)], c, w) for a, b in ((-320, 340), (740, 1420)) for c, w in ((B.LINHA, 30), (H("#DDE2EA"), 14))]; cs = (VERM, AMAR, VERD, "#F2679B", AZUL, "#F2913D"); [roupa74(cr, q, 690, .56, "vestido" if i % 2 else "camisa", cs[(i * 2 + (q > 500)) % 6], .03 * sen(t * 4 + i)) for i, q in enumerate((-70, 80, 230, 850, 1000, 1150))]


def balcao74(cr, x=540, y=1560, w=900, visor="0,00", t=0.0):
    """balcao da loja com a maquina registradora."""
    rrect(cr, x + w * .16, y - 520, 270, 170, 16, H("#3A3355"), lw=12); rrect(cr, x + w * .16 + 22, y - 498, 226, 74, 8, H("#12301F"), lw=8); texto(cr, visor, x + w * .16 + 135, y - 442, 58, H("#7CFFB0")); [circ(cr, x + w * .16 + 50 + i * 44, y - 392, 13, H("#C9CED8"), stroke=False) for i in range(5)]; rrect(cr, x - w / 2, y - 360, w, 360, 14, H("#8E62C9"), lw=13); rrect(cr, x - w / 2 - 24, y - 372, w + 48, 50, 12, H("#FFF6E4"), lw=12); [rrect(cr, x - w / 2 + 50 + i * (w - 60) / 3, y - 280, (w - 150) / 3, 220, 10, H("#A27BD8"), lw=8) for i in range(3)]


def carteira74(cr, x, y, s=1.0, rot=0.0, abre=1.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -190, -150 * abre, 380, 150 * abre + 6, 16, H("#6E4A3A"), lw=12); rrect(cr, -190, 0, 380, 150, 16, H("#8A5E48"), lw=12); [linha(cr, [(-170, 26), (170, 26)], H("#6E4A3A"), 7)]; rrect(cr, -150, -110 * abre, 300, 60, 6, H("#8A5E48"), lw=8); cr.restore()


def manequim74(cr, x, y, s=1.0, cor=OURO, t=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(0, -100), (0, -20)], B.LINHA, 34); linha(cr, [(0, -100), (0, -20)], H("#C9CED8"), 18); ellipse(cr, 0, -14, 130, 26, H("#C9CED8"), lw=11); ellipse(cr, 0, -640, 66, 84, H("#EFE4D6"), lw=12); rrect(cr, -28, -572, 56, 70, 10, H("#EFE4D6"), lw=10); roupa74(cr, 0, -506, 1.06, "camisa", cor, 0, False); cr.restore()


def vitrine74(cr, t, d, luz=1.0, camisa=True):
    """a loja vista da calcada, no fim da tarde; na vitrine, a camisa dourada. luz 1..0 = apaga."""
    ceu_(cr, "#4A3F8E", "#F2A08A", 1500); m = lambda c, e="#2A2550": hx(mix(H(e), H(c), .35 + .65 * luz)); rrect(cr, -320, 300, 1740, 1240, 2, H(m("#C0436A")), lw=12); rrect(cr, 60, 360, 960, 150, 24, H(m("#FFF1D0")), lw=12); texto(cr, "MODAS", 540, 480, 120, H("#7A2E4A"))
    rrect(cr, 60, 600, 640, 860, 14, H("#7A2E4A"), lw=13); rrect(cr, 92, 632, 576, 796, 6, H(m("#FFE9A8", "#3A3468")), lw=10); luz > .05 and clarao(380, 900, 460, .8 * luz)(cr, t, d); manequim74(cr, 380, 1420, 1.0, m(OURO) if luz < 1 else OURO, t); poly(cr, [(110, 1200), (420, 650), (500, 650), (110, 1360)], (1, 1, 1), stroke=False, alfa=.22)
    rrect(cr, 770, 640, 250, 880, 8, H(m("#8E62C9")), lw=13); rrect(cr, 800, 680, 190, 420, 6, H(m("#FFE9A8", "#3A3468")), lw=9); cr.save(); cr.translate(895, 860); rrect(cr, -84, -44, 168, 88, 10, H("#FFFDF4"), lw=9); texto(cr, "ABERTO" if luz > .5 else "FECHADO", 0, 16, 40 if luz > .5 else 34, H("#2E8B57" if luz > .5 else "#E2453B")); cr.restore(); circ(cr, 990, 1140, 15, H("#F7C948"), lw=7); faixa(cr, 1520, "#8E82B4"); [linha(cr, [(q, 1524), (q - 60, 1700)], H("#7D71A4"), 7) for q in range(-300, 1500, 190)]; faixa(cr, 1700, "#5A527E")


def enrola74(cr, x, y, w, h, k):
    """porta de enrolar da loja descendo na frente da vitrine. k 0..1."""
    if k <= .01: return
    cr.save(); cr.rectangle(x - 12, y - 6, w + 24, h + 30); cr.clip(); b = y + h * k; rrect(cr, x, b - h - 60, w, h + 60, 4, H("#8A86A6"), lw=11); [linha(cr, [(x + 8, b - q), (x + w - 8, b - q)], H("#6E6A8C"), 8) for q in range(58, int(h) + 60, 46)]; rrect(cr, x, b - 40, w, 40, 6, H("#5A5678"), lw=10); rrect(cr, x + w / 2 - 60, b - 30, 120, 18, 8, H("#C9CED8"), lw=6); cr.restore()


def corredor74(cr, t, d, abre=0.0, luz=1.0):
    """corredor de casa com a porta do quarto no meio. abre 0..1."""
    papel(cr, "#C5DE9E", "#B7D38C", "bola", 1500); tabuas(cr, 1500, "#A8683C", 5); rrect(cr, -320, 1452, 1740, 52, 6, (1, 1, 1), lw=8); rrect(cr, 300, 520, 480, 990, 10, (1, 1, 1), lw=13); rrect(cr, 344, 564, 392, 946, 4, H("#FFE9A8"), lw=11); abre > .02 and clarao(540, 1000, 700, .7 * luz * abre)(cr, t, d); w = 392 * (1 - abre * .86)
    poly(cr, [(344, 564), (344 + w, 564 + 60 * abre), (344 + w, 1510 + 70 * abre), (344, 1510)], H("#E2703A"), lw=12); abre < .5 and ([rrect(cr, 344 + w * .16, 630 + q * 420, w * .68, 340, 10, H("#C95A28"), lw=9) for q in (0, 1)], circ(cr, 344 + w * .87, 1050, 19, H("#F7C948"), lw=8))
    for x, y, c in ((140, 760, AZUL), (920, 700, AMAR), (950, 1080, VERM)): S.quadro(cr, x, y, 190, 230, "#FFF6E4", "#8A5238", lambda cr, c=c: (circ(cr, 0, 10, 46, H(c), lw=8), circ(cr, 0, -40, 28, H("#E5A57A"), lw=7)))


# ================================================================ a rua de cada cor
def rua74(cr, t, d, ouro=0.0):
    """rua em perspectiva, cada casa da cor do dono; ouro 0..1 = tudo banhado de dourado."""
    g = lambda c: hx(mix(H(c), H(OURO), .62 * ouro)); ceu_(cr, g("#FF9E7A"), g("#FFE3A8"), 1000); circ(cr, 540, 860, 170 + 60 * ouro, H("#FFF6C4"), stroke=False); [cr.save(), cr.restore()]
    if ouro > .02:
        for i in range(16): a = i * .3927 + t * .5; poly(cr, [(540, 860), (540 + 2000 * math.cos(a), 860 + 2000 * sen(a)), (540 + 2000 * math.cos(a + .18), 860 + 2000 * sen(a + .18))], (1, .95, .62), stroke=False, alfa=.42 * ouro)
    [rrect(cr, 330 + i * 60, 900 - 50 * abs(sen(i * 2.3)), 56, 200, 2, H(g(("#C98AB0", "#D99AB4", "#B97AA6")[i % 3])), lw=6) for i in range(7)]
    poly(cr, [(430, 1060), (650, 1060), (1420, 2000), (-340, 2000)], H(g("#7E7696")), lw=10); [poly(cr, [(540 - w1, y1), (540 + w1, y1), (540 + w2, y2), (540 - w2, y2)], H(g("#F7E9B0")), stroke=False) for y1, y2, w1, w2 in ((1110, 1150, 4, 6), (1200, 1270, 8, 11), (1350, 1460, 14, 19), (1580, 1750, 25, 34))]
    for l in (-1, 1):
        P_ = lambda x, y: (540 + l * x, y); poly(cr, [P_(110, 1060), P_(196, 1060), P_(1100, 1800), P_(1100, 2000), P_(880, 2000)], H(g("#E9DDD0")), lw=9)
        for (x0, x1, t0, t1, b0, b1, c) in (((196, 330, 700, 560, 1062, 1172, (AZUL, "#F2913D")[l > 0]), (330, 560, 480, 260, 1172, 1360, (VERM, ROXO)[l > 0]), (560, 1000, 200, -260, 1360, 1720, (AMAR, VERD)[l > 0]))):
            c = g(c); poly(cr, [P_(x0, t0), P_(x1, t1), P_(x1, b1), P_(x0, b0)], H(c), lw=11); poly(cr, [P_(x0 - 14, t0 - 14), P_(x1 + 6, t1 - 26), P_(x1 + 6, t1 + 40), P_(x0 - 14, t0 + 20)], esc(H(c), .20), lw=9); q = lambda u, v: P_(x0 + (x1 - x0) * u, (t0 + (t1 - t0) * u) * (1 - v) + (b0 + (b1 - b0) * u) * v)
            poly(cr, [q(.16, .24), q(.44, .24), q(.44, .46), q(.16, .46)], H("#FFF1C9"), lw=8); poly(cr, [q(.58, .24), q(.86, .24), q(.86, .46), q(.58, .46)], H("#FFF1C9"), lw=8); poly(cr, [q(.34, .60), q(.66, .60), q(.66, 1), q(.34, 1)], esc(H(c), .32), lw=8)


def janela_viz74(cr, x, y, w, h, cor, quem=None, t=0.0, k=1.0):
    """janela de um vizinho: moldura da cor dele, com ele dentro. quem = f(cr) desenhado com (0, 0) no peitoril."""
    c = H(cor); rrect(cr, x, y, w, h, 0, c, lw=11); [linha(cr, [(x, y + q), (x + w, y + q)], esc(c, .12), 7) for q in range(70, int(h), 90)]; a, b, W, H_ = x + w * .13, y + h * .16, w * .74, h * .62; rrect(cr, a - 16, b - 16, W + 32, H_ + 32, 12, cla(c, .5), lw=11); rrect(cr, a, b, W, H_, 4, esc(c, .45), lw=9)
    if quem: cr.save(); cr.rectangle(a + 4, b + 4, W - 8, H_ - 8); cr.clip(); cr.translate(x + w / 2, b + H_); quem(cr); cr.restore()
    rrect(cr, a - 34, b + H_ + 6, W + 68, 36, 10, cla(c, .5), lw=11)


def tintas74(cr, t, d):
    """loja de tinta: prateleira com lata de toda cor."""
    rrect(cr, -320, -320, 1740, 1900, 0, H("#E9E3F4"), stroke=False); cs = (VERM, "#F2913D", AMAR, VERD, TURQ, AZUL, ROXO, "#F2679B", "#B4552A", "#7DBB6A")
    for j in range(4): rrect(cr, -320, 420 + j * 270, 1740, 34, 4, H("#C98A4E"), lw=9); [lata74(cr, -60 + i * 150, 420 + j * 270, .78, cs[(i + j * 3) % 10], False) for i in range(9)]
    tabuas(cr, 1560, "#8A5238", 4)


def guarda_vira74(cr, x, y, s=1.0, cor="#E8659A", t=0.0):
    """guarda-chuva virado do avesso, feito bacia, cheio de moeda. (x, y) = a mao no cabo."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(.04 * sen(t * 13)); cr.scale(s, s); [linha(cr, [(0, 70), (0, -250)], k, w) for k, w in ((B.LINHA, 30), (H("#C98A4E"), 13))]; ellipse(cr, 0, -430, 316, 52, esc(c, .40), lw=12)
    pilha74(cr, 0, -432, 11, 44, .92, 1.0); cr.new_path(); cr.move_to(-316, -430); cr.curve_to(-290, -280, -130, -210, 0, -206); cr.curve_to(130, -210, 290, -280, 316, -430); cr.curve_to(210, -372, -210, -372, -316, -430); cr.close_path(); B.fill_stroke(cr, c, lw=13)
    [(cr.new_path(), cr.move_to(0, -208), cr.curve_to(q * .5, -240, q * .92, -320, q, -392 + abs(q) * .02), cr.set_source_rgb(*esc(c, .22)), cr.set_line_width(9), cr.stroke()) for q in (-190, -70, 70, 190)]; cr.restore()


def graos74(cr, x, y, s=1.0):
    """uma pipoca estourada."""
    c = H("#FFF7DA"); [circ(cr, x + a * s, y + b * s, r * s, B.LINHA, stroke=False) for a, b, r in ((-15, 5, 25), (14, 8, 24), (0, -14, 26))]; [circ(cr, x + a * s, y + b * s, r * s, c, stroke=False) for a, b, r in ((-15, 5, 18), (14, 8, 17), (0, -14, 19))]; circ(cr, x, y + 3 * s, 7 * s, H("#F2C86B"), stroke=False)


def pipoca74(cr, x, y, s=1.0, t=0.0, pula=0.0):
    """balde de pipoca listrado. (x, y) = meio da base."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [graos74(cr, -88 + (i % 5) * 44 + 22 * (i // 5), -190 - 34 * (i // 5) - 60 * pula * abs(sen(t * 17 + i * 1.9)), 1.0) for i in (9, 8, 7, 6, 5, 0, 1, 2, 3, 4) if not (i // 5 and i % 5 == 4)]
    pt = lambda u, v: ((-116 + 232 * u) * (1 - .30 * v), -176 + 176 * v); poly(cr, [pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)], (1, 1, 1), lw=12); [poly(cr, [pt(a, 0), pt(a + .143, 0), pt(a + .143, 1), pt(a, 1)], H("#E2453B"), stroke=False) for a in (0, .286, .572, .857)]; cr.new_path(); cr.move_to(*pt(0, 0)); [cr.line_to(*pt(*q)) for q in ((1, 0), (1, 1), (0, 1))]; cr.close_path(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); cr.restore()


def chuva_pipoca74(cr, t, ini, x, y, n=20):
    """o balde vira: pipoca pra todo lado. ini em segundos do VIDEO."""
    u = t - T(ini)
    if u > 0: [graos74(cr, x + 900 * math.cos(a) * v * u, y + 1150 * sen(a) * v * u + 1300 * u * u, .9) for i in range(n) for a, v in [(-3.0 + 2.86 * i / (n - 1), .7 + .5 * abs(sen(i * 2.7)))]]


def lanterna74(cr, x, y, s=1.0, a=0.0):
    """lanterna acesa apontada pro angulo a (rad); (x, y) = a mao."""
    cr.save(); cr.translate(x, y); cr.rotate(a); cr.scale(s, s); poly(cr, [(70, -40), (900, -250), (900, 250), (70, 40)], (1, .95, .60), stroke=False, alfa=.42); rrect(cr, -80, -24, 120, 48, 14, H("#E2453B"), lw=10); poly(cr, [(36, -26), (76, -46), (76, 46), (36, 26)], H("#C9CED8"), lw=10); cr.restore()


def sacola74(cr, x, y, s=1.0, cor=TURQ):
    """sacola de loja. (x, y) = meio do fundo; alca em cima (y - 330 s)."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); [(cr.new_path(), cr.arc(0, -236, 52, 3.1416, 0), cr.set_line_width(w), cr.set_source_rgb(*k), cr.stroke()) for k, w in ((B.LINHA, 26), (cla(c, .5), 10))]; poly(cr, [(-104, -240), (104, -240), (118, 0), (-118, 0)], c, lw=13); poly(cr, [(104, -240), (118, 0), (78, 0), (84, -240)], esc(c, .16), stroke=False); linha(cr, [(-104, -240), (104, -240)], B.LINHA, 13); circ(cr, -12, -120, 40, cla(c, .6), lw=9); cr.restore()


def carteira_aberta74(cr, x, y, s=1.0, t=0.0, foto=None):
    """carteira aberta de frente: em cima, o lugar do dinheiro vazio com teia; embaixo, a foto da familia e os cartoes."""
    c = H("#8A5E48"); cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -400, -260, 800, 200, 26, esc(c, .30), lw=14); rrect(cr, -372, -236, 744, 190, 14, H("#3A2620"), stroke=False)
    for l in (-1, 1): px, py = l * 372, -236; [linha(cr, [(px, py), (px - l * 190 * math.cos(a), py + 180 * sen(a))], (.92, .90, .88), 5) for a in (.06, .5, .98, 1.45)]; [linha(cr, [(px - l * r * math.cos(a), py + r * .95 * sen(a)) for a in (.06, .5, .98, 1.45)], (.92, .90, .88), 5) for r in (60, 110, 160)]
    rrect(cr, -400, -90, 800, 400, 30, c, lw=14); linha(cr, [(0, -84), (0, 304)], esc(c, .28), 12); rrect(cr, -380, -70, 760, 360, 20, None, stroke=False) if False else None; [linha(cr, [(-376, q), (-14, q)], esc(c, .22), 5) for q in (-72, 292)]; [linha(cr, [(14, q), (376, q)], esc(c, .22), 5) for q in (-72, 292)]
    rrect(cr, -350, -44, 310, 310, 14, H("#CFEAF5"), lw=11)
    if foto: cr.save(); cr.rectangle(-344, -38, 298, 298); cr.clip(); cr.translate(-195, 90); foto(cr, t); cr.restore(); poly(cr, [(-344, 120), (-200, -38), (-150, -38), (-344, 180)], (1, 1, 1), stroke=False, alfa=.35)
    [(rrect(cr, 52, -40 + i * 78, 300, 130, 14, H(k), lw=9), rrect(cr, 40, 4 + i * 78, 324, 110, 10, cla(c, .08), lw=9)) for i, k in enumerate(("#4FA3E3", "#5DBB63", "#F2C230"))]; cr.restore()


def porta_saida74(cr, x, y, abre=0.0, t=0.0):
    """porta SAIDA no fundo do poco: atras dela, parede de tijolo. (x, y) = meio do pe da porta."""
    cr.save(); cr.translate(x, y); rrect(cr, -128, -470, 256, 470, 8, H("#5A4F70"), lw=12); cr.save(); cr.rectangle(-112, -456, 224, 452); cr.clip(); [rrect(cr, -150 + i * 92 + 46 * (j % 2), -456 + j * 50, 86, 44, 4, H("#C9614A" if (i + j) % 3 else "#B5523D"), lw=6) for i in range(5) for j in range(10)]; cr.restore()
    w = 224 * (1 - .84 * abre); poly(cr, [(112, -456), (112 - w, -456 + 26 * abre), (112 - w, -4 + 30 * abre), (112, -4)], H("#5DBB63"), lw=11); abre < .5 and circ(cr, -82, -220, 15, H("#F7C948"), lw=7); rrect(cr, -140, -580, 280, 92, 14, H("#2E8B57"), lw=11); texto(cr, "SAÍDA", 0, -510, 74, (1, 1, 1)); on = int(t * 7) % 2; [circ(cr, q, -534, 11, H("#FFF3B0" if on else "#8FD39B"), lw=5) for q in (-118, 118)]; cr.restore()


def ventania_v74(cr, t, x0, x1, n=8, v=3600): [linha(cr, [(x, q), (x, q + L_)], (1, 1, 1), 12) for i in range(n) for x in [x0 + (x1 - x0) * (sen(i * 5.3) * .5 + .5)] for L_ in [150 + 130 * abs(sen(i * 3.1))] for q in [1900 - ((t * v + i * 487) % 2100)]]


def regra74(cr, x, y, s=1.0, t=0.0):
    """o livro aberto na regra do bege: SAIR, proibido; ENTRAR, nada escrito."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -510, -390, 1020, 760, 30, H("#7A2E4A"), lw=15); [(cr.new_path(), cr.move_to(0, -350), cr.curve_to(l * 160, -400, l * 330, -390, l * 476, -356), cr.line_to(l * 476, 326), cr.curve_to(l * 330, 296, l * 160, 290, 0, 340), cr.close_path(), B.fill_stroke(cr, H("#FFF9E6"), lw=12)) for l in (-1, 1)]
    texto(cr, "SAIR", -240, -190, 150, B.LINHA); texto(cr, "ENTRAR", 240, -200, 108, B.LINHA); [linha(cr, [(-240 - 120, 0 - 90 * a), (-240 + 120, 0 + 90 * a)], c, w) for c, w in ((B.LINHA, 62), (H("#E2453B"), 40)) for a in (-1, 1)]; texto(cr, "PROIBIDO", -240, 230, 74, H("#E2453B")); [linha(cr, [(110, q), (370, q)], H("#D9D2BC"), 9) for q in (-70, 30, 130, 230)]; cr.restore()


def bacia74(cr, x, y, s=1.0, cor=BEGE, t=0.0):
    """bacia larga com tinta girando. (x, y) = fundo."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 6, 300, 40, (.13, .07, .26), stroke=False, alfa=.25); cr.new_path(); cr.move_to(-430, -260); cr.curve_to(-400, -60, -260, 0, 0, 0); cr.curve_to(260, 0, 400, -60, 430, -260); cr.close_path(); B.fill_stroke(cr, H("#4FA3E3"), lw=14); ellipse(cr, 0, -260, 430, 92, cla(H("#4FA3E3"), .35), lw=14); ellipse(cr, 0, -250, 384, 74, c, lw=10)
    [(cr.save(), cr.translate(0, -250), cr.scale(1, .20), cr.new_path(), cr.arc(0, 0, r, t * 9 + i, t * 9 + i + 3.6), cr.restore(), cr.set_source_rgb(*cla(c, .45)), cr.set_line_width(13), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke()) for i, r in enumerate((300, 200, 100))]; cr.restore()
