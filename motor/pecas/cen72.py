"""Cenarios e objetos feitos SO para 'O abraco que virou pedra' (N72): pedras com nome gravado, bolso que arrasta, sala de marinheiro do vo (parede azul de barquinho) que vira praia,
consultorio, bar do gol, quarto da prima, fila no portao. Pedra = cinza lilas; areia = amarelo claro. Cenario = f(cr, t, d), tela inteira com folga de 300 px pros lados."""
from palco import *
import cen70 as S70, cen61 as S, cen67 as S67, cen68 as C8, cen69 as C9
from cen70 import ceu_, faixa, janela, porta, casa, arvore
from cen61 import papel, tabuas, rodape, quadro
from cen68 import letrao
from cen69 import mix, clarao, estrelas69
H = hexc; val = lambda q, t: q(t) if callable(q) else q
PEDRA, AREIA, AREIA2 = "#9C9AB0", "#F4D48E", "#DDB565"


# ================================================================ pedra, bolso, areia
def pedra72(cr, x, y, s=1.0, nome=None, rot=0.0, sem=0.0, racha=0.0, boca=None, cor=PEDRA, k=1.0, lisa=False):
    """pedra de verdade, com o nome gravado. s = 1 -> uns 230 px de largura. racha 0..1 = rachadura acesa; boca 0..1 = a pedra fala."""
    if k <= .02: return
    s *= k; lw = max(11, 7 / s); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); R = [1 + .10 * sen(i * 2.3 + sem * 1.7) + .05 * sen(i * 4.1 + sem) for i in range(10)]
    pts = [(116 * R[i] * math.cos(i * .6283 + .2), 90 * R[i] * sen(i * .6283 + .2)) for i in range(10)]; poly(cr, pts, H(cor), lw=lw)
    cr.save(); cr.new_path(); [cr.line_to(*p) for p in pts]; cr.close_path(); cr.clip(); poly(cr, [(a * .96 - 14, b * .88 - 18) for a, b in pts], cla(H(cor), .22), stroke=False); poly(cr, [(-70, -62), (-20, -78), (30, -70), (-6, -52), (-58, -40)], cla(H(cor), .55), stroke=False)
    if not lisa: [circ(cr, a, b, r, esc(H(cor), .20), stroke=False) for a, b, r in ((78, 30, 9), (58, 52, 6), (-84, 40, 7), (-60, 58, 5), (90, -8, 5))]
    cr.restore()
    if boca is not None: ellipse(cr, 0, 30, 34, 6 + 26 * boca, H("#4A2A3A"), lw=9); boca > .3 and ellipse(cr, 0, 30 + 16 * boca, 18, 8 * boca, H("#E8788A"), stroke=False)
    if nome:
        ls = nome.split("|"); tam = min(74, 330 / max(4, max(len(q) for q in ls))); y0 = (26 if boca is None else -14) - (len(ls) - 1) * tam * .5
        for i, q in enumerate(ls): texto(cr, q, 0, y0 + 3 + i * tam, tam, cla(H(cor), .62)); texto(cr, q, 0, y0 + i * tam, tam, H("#3A3450"))
    if racha > .02:                                                     # rachaduras que abrem do meio pra borda, com luz dentro
        for i0, a0 in enumerate((-2.62, -1.35, -.25, .95, 2.05)):
            m = min(1, racha * 1.15) * 5; p = [(0, 0)] + [(j * 21 * math.cos(a0 + .17 * (-1) ** (j + i0)), j * 16.5 * sen(a0 + .17 * (-1) ** (j + i0))) for j in range(1, 6)]; n = max(2, min(6, 1 + int(m + .5))); linha(cr, p[:n], H("#3A3450"), 15); linha(cr, p[:n], H("#FFF0B0"), 6)
    cr.restore()


_MONTE = [(j, i) for j in range(5, -1, -1) for i in range(9 - j)]
def pilha72(cr, x, y, n=20, s=.8, nomes=(), t=0.0, base=6, sem=0.0, treme=0.0):
    """monte de pedras apoiado em y. n = quantas ja cairam; as da frente mostram nome."""
    ps = [(j, i) for j in range(9) for i in range(max(0, base - j))][:n]; m = 0
    for q, (j, i) in reversed(list(enumerate(ps))): x_ = x + (i - (base - j - 1) / 2) * 186 * s + 26 * s * sen(q * 3.1 + sem); y_ = y - 78 * s - j * 118 * s + 10 * s * sen(q * 5.3) + treme * sen(t * 50 + q); pedra72(cr, x_, y_, s * (1 + .10 * sen(q * 2.7)), nomes[q % len(nomes)] if nomes else None, .16 * sen(q * 4.7 + sem), q + sem)


def bolso72(cr, x, y, s=1.0, k=1.0, comp=1.0, t=0.0, cor="#6B6A74", bal=0.0, nomes=(), pedras=True):
    """o bolso da calca esticado que nem saco: (x, y) = boca do bolso. k = quao cheio, comp = comprimento (1 = 300 px)."""
    cr.save(); cr.translate(x, y); cr.rotate(bal); cr.scale(s, s); c = H(cor); w, h = 62 + 62 * k, 300 * comp
    if pedras and k > .25: [pedra72(cr, (-44, 40, 0)[i] * (.6 + .5 * k), (-16, -20, -62)[i] * min(1, k), .48 * (.7 + .4 * k), nomes[i] if i < len(nomes) else None, (.2, -.2, .1)[i], i + 2) for i in range(3 if k > .7 else 2 if k > .45 else 1)]
    cr.new_path(); cr.move_to(-58 - 12 * k, 0); cr.curve_to(-w * .8, h * .3, -w * 1.25, h * .62, -w * 1.02, h * .88); cr.curve_to(-w * .8, h * 1.06, w * .8, h * 1.06, w * 1.02, h * .88); cr.curve_to(w * 1.25, h * .62, w * .8, h * .3, 58 + 12 * k, 0); cr.curve_to(30, 22, -30, 22, -58 - 12 * k, 0); cr.close_path(); B.fill_stroke(cr, c, lw=12)
    for a, b, r in ((-.42, .70, 44), (.36, .78, 50), (-.02, .48, 40), (.40, .44, 32)):
        cr.new_path(); cr.arc(a * w * 1.5, b * h, r * (.5 + .5 * k), 3.5, 5.9); cr.set_source_rgb(*esc(c, .24)); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    [linha(cr, [(-52 + i * 21, 34 + 8 * math.cos((i - 2.5) * .5)), (-42 + i * 21, 34 + 8 * math.cos((i - 2) * .5))], H("#F4D48E"), 6) for i in range(6)]
    cr.save(); cr.translate(w * .45, h * .62); cr.rotate(.2); rrect(cr, -30, -28, 60, 56, 8, cla(H("#A8485A"), .1), lw=7); [linha(cr, [(a, b), (a + c_, b + e)], H("#FFF6E4"), 5) for a, b, c_, e in ((-38, -12, 16, 0), (22, 10, 16, 0), (-6, -36, 0, 16), (8, 20, 0, 16))]; cr.restore(); cr.restore()


def monte72(cr, x, y, w, h, sem=0.0, cor=AREIA):
    """montinho de areia apoiado em y."""
    if h < 3: return
    cr.new_path(); cr.move_to(x - w, y); cr.curve_to(x - w * .55, y - h * .15, x - w * .32, y - h, x + w * .04, y - h); cr.curve_to(x + w * .38, y - h, x + w * .55, y - h * .12, x + w, y); cr.curve_to(x + w * .4, y + h * .10 + 8, x - w * .4, y + h * .10 + 8, x - w, y); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H(cor), lw=10); cr.save(); cr.append_path(p); cr.clip()
    for i in range(int(16 + w / 14)): a, b = sen(i * 12.9 + sem) * 43758.5 % 1, sen(i * 78.2 + sem) * 24634.6 % 1; circ(cr, x - w * .8 + 1.6 * w * a, y - h * .85 * b, 5, H(AREIA2), stroke=False)
    cr.restore()


def escorre72(cr, x, y0, y1, t, larg=26, k=1.0, sem=0.0):
    """areia escorrendo: fio que abre embaixo, de beirada irregular (contorno marrom, nunca preto: preto vira tabua), com graos soltos dos lados."""
    if k <= .02 or y1 <= y0: return
    w = max(8, 1.05 * larg * k); h = y1 - y0; n = max(7, int(h / 30)); lado = lambda s: [(x + s * w * (.34 + .66 * i / n) * (.74 + .30 * sen(i * 2.3 + s * 1.7 + sem * 3 - t * 24)), y0 + h * i / n) for i in range(n + 1)]
    pts = lado(-1) + lado(1)[::-1]; cr.new_path(); cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]; cr.close_path(); cr.set_line_join(1); cr.set_source_rgb(*H("#B98A3E")); cr.set_line_width(9); cr.stroke_preserve(); cr.set_source_rgb(*H(AREIA)); cr.fill()
    for i in range(int(h / 22)): u = (t * 2.4 + i * .137 + sem) % 1; circ(cr, x + w * .55 * (.34 + .66 * u) * sen(i * 7.3 + sem), y0 + 8 + (h - 16) * u, 4.5, H(AREIA2), stroke=False)
    for i in range(max(5, int(h / 46))): u = (t * 1.9 + i * .231 + sem * .37) % 1; l = -1 if i % 2 else 1; circ(cr, x + l * (w * (.6 + .7 * u) + 26 * abs(sen(i * 3.7 + sem)) * u), y0 + h * u, 7 + 2 * (i % 3), H(AREIA if i % 3 else AREIA2), lw=5)


def puff72(cr, x, y, t, ini, r=170, n=18, dur=.6, sobe=80):
    """a pedra estoura em areia: graos pra todo lado e uma nuvem amarela."""
    u = (t - ini) / dur
    if not 0 <= u < 1: return
    e = 1 - (1 - u) ** 3; fumaca(x, y, ini, dur, r * 1.15, "#FBE6B4", 11, sobe)(cr, t, 1)
    for i in range(n): a = i * 2.4; v = r * (1.1 + .9 * (sen(i * 5.1) ** 2)); circ(cr, x + v * (.3 + .7 * e) * math.cos(a), y + v * (.3 + .7 * e) * sen(a) * .85 - sobe * e + 420 * u * u, max(7, .075 * r) * (1 - u * .5), H(AREIA if i % 3 else AREIA2), lw=6)


# ================================================================ a sala do vo (marinheiro aposentado): parede de barquinho
def _barquinho(cr, x, y, s, c): cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-34, 8), (34, 8), (20, 28), (-20, 28)], c, stroke=False); poly(cr, [(-4, 2), (-4, -40), (-30, 2)], c, stroke=False); poly(cr, [(4, 2), (4, -32), (26, 2)], c, stroke=False); cr.restore()


def garrafa_navio(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -130, -76, 210, 108, 46, H("#CFEDEA"), lw=9); rrect(cr, 74, -46, 56, 48, 8, H("#CFEDEA"), lw=9); rrect(cr, 126, -40, 28, 36, 6, H("#B97A4A"), lw=8); poly(cr, [(-92, -4), (34, -4), (14, 20), (-74, 20)], H("#A8485A"), lw=7); [linha(cr, [(q, -4), (q, -60)], B.LINHA, 6) for q in (-56, -8)]; poly(cr, [(-52, -58), (-52, -10), (-18, -10)], (1, 1, 1), lw=6); poly(cr, [(-4, -58), (-4, -10), (26, -10)], (1, 1, 1), lw=6); cr.restore()


def cuco72(cr, x, y, s=1.0, t=0.0, sai=0.0, h=3.0):
    """relogio cuco com pendulo; sai 0..1 = o passarinho pra fora."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); a = .32 * sen(t * 5.2); cr.save(); cr.translate(0, 110); cr.rotate(a); linha(cr, [(0, 0), (0, 170)], B.LINHA, 9); circ(cr, 0, 184, 30, H("#F2C230"), lw=8); cr.restore()
    rrect(cr, -92, -70, 184, 210, 10, H("#8A5238"), lw=10); poly(cr, [(-124, -58), (0, -160), (124, -58)], H("#6B3E2A"), lw=10); circ(cr, 0, 44, 66, H("#FFF6E4"), lw=9); linha(cr, [(0, 44), (38 * sen(h * .5236), 44 - 38 * math.cos(h * .5236))], B.LINHA, 10); linha(cr, [(0, 44), (0, -6)], B.LINHA, 7); rrect(cr, -28, -92, 56, 56, 6, H("#3E241A"), lw=7)
    if sai > .02: cr.save(); cr.translate(0, -62); cr.scale(.6 + .5 * sai, .6 + .5 * sai); circ(cr, 0, 0, 26, H("#4FA3E3"), lw=7); poly(cr, [(-9, 2), (9, 2), (0, 22)], H("#F2A03D"), lw=5); [circ(cr, l * 9, -7, 5, B.LINHA, stroke=False) for l in (-1, 1)]; cr.restore()
    cr.restore()


def chao_areia(cr, t, k, y=1470, buraco=None):
    """a sala coberta de areia: k 0..1 = quanto subiu."""
    if k <= .01: return
    Y = y + 60 - 150 * k; cr.new_path(); cr.move_to(-320, 2300); cr.line_to(-320, Y + 20); [cr.line_to(q, Y + 26 * k * sen(q * .0065 + 1) + 14 * k * sen(q * .013)) for q in range(-320, 1421, 40)]; cr.line_to(1420, 2300); cr.close_path(); B.fill_stroke(cr, H(AREIA), lw=11)
    for i in range(70): a, b = sen(i * 12.9 + 1) * 43758.5 % 1, sen(i * 78.2 + 2) * 24634.6 % 1; circ(cr, -200 + 1480 * a, Y + 50 + 560 * b, 5, H(AREIA2), stroke=False)
    for j in range(5): cr.new_path(); cr.move_to(-320, Y + 110 + j * 104); [cr.curve_to(-320 + q * 290 + 90, Y + 84 + j * 104, -320 + q * 290 + 200, Y + 136 + j * 104, -320 + (q + 1) * 290, Y + 110 + j * 104) for q in range(6)]; cr.set_source_rgb(*mix(H(AREIA), H(AREIA2), .55)); cr.set_line_width(7); cr.stroke()


def sala72(cr, t, d, areia=0.0, sulco=0.0, retratos=True, rachado=0.0, cuco=0.0, tapete=True):
    ceu_(cr, "#6FBFCB", "#A6DAD6"); [_barquinho(cr, -250 + i * 190 + 95 * (j % 2), 190 + j * 170, .74, H("#8CCED3")) for j in range(7) for i in range(9)]
    rrect(cr, -320, 1170, 1740, 304, 2, H("#F6EBD2"), lw=9); [linha(cr, [(-300 + i * 116, 1190), (-300 + i * 116, 1460)], esc(H("#F6EBD2"), .14), 6) for i in range(15)]; rrect(cr, -320, 1150, 1740, 34, 8, H("#FFF8E8"), lw=8)
    tabuas(cr, 1470, "#A8683C", 5); rodape(cr, 1470, "#FFF8E8"); janela(cr, 716, 400, 300, 400, vidro="#CFEFFB", cort="#E2553F"); circ(cr, 930, 520, 36, H("#FFE58A"), stroke=False)
    cuco72(cr, 170, 470, .92, t, cuco); rrect(cr, 380, 690, 260, 26, 6, H("#8A5238"), lw=8); garrafa_navio(cr, 500, 652, .86)
    if tapete: ellipse(cr, 540, 1680, 560, 92, H("#2F6F8F"), lw=10); ellipse(cr, 540, 1680, 440, 66, H("#4F97B4"), lw=7)
    if sulco > .01:
        for q in (0, 1): y0 = 1630 + q * 70; x1 = -320 + 1500 * sulco; cr.new_path(); cr.move_to(-320, y0 - 12); cr.line_to(x1, y0 - 12); cr.line_to(x1 + 20, y0 + 6); cr.line_to(x1, y0 + 24); cr.line_to(-320, y0 + 24); cr.close_path(); B.fill_stroke(cr, H("#4A2A1C"), lw=8); [poly(cr, [(-300 + i * 120, y0 - 14), (-270 + i * 120, y0 - 44 - 10 * (i % 2)), (-250 + i * 120, y0 - 14)], H("#C98A5A"), lw=6) for i in range(int(12 * sulco))]
    chao_areia(cr, t, areia)


def poltrona72(cr, x, y, s=1.0, cor="#3F7F6A", afunda=0.0, frente=False):
    """a poltrona do vo. frente=True desenha so os bracos (por cima de quem senta)."""
    c = H(cor); cr.save(); cr.translate(x, y + afunda); cr.scale(s, s)
    if not frente:
        [rrect(cr, q, -40, 34, 56, 8, H("#6E4A3A"), lw=8) for q in (-226, 192)]; rrect(cr, -236, -640, 472, 560, 96, c, lw=13); [linha(cr, [(q, -596), (q, -290)], esc(c, .20), 8) for q in (-118, 0, 118)]; [circ(cr, a, b, 11, esc(c, .30), lw=5) for a in (-59, 59) for b in (-500, -390)]; rrect(cr, -86, -654, 172, 104, 18, H("#FFF6E4"), lw=8); [linha(cr, [(-70 + i * 28, -550), (-70 + i * 28, -528)], H("#FFF6E4"), 8) for i in range(6)]; rrect(cr, -214, -262, 428, 224, 38, cla(c, .12), lw=12)
    else: [(rrect(cr, q, -374, 104, 334, 46, c, lw=13), rrect(cr, q + 20, -352, 24, 150, 12, (1, 1, 1), stroke=False, alfa=.22)) for q in (-300, 196)]
    cr.restore()


def gancho72(cr, x, y, s=1.0, corda=1600, rot=0.0, solta=0.0):
    """gancho de guindaste pendurado."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(q, -120), (q, -120 - corda)], B.LINHA, 14) for q in (-16, 16)]; [linha(cr, [(q, -120), (q, -120 - corda)], H("#AEB4C4"), 6) for q in (-16, 16)]; rrect(cr, -58, -190, 116, 120, 18, H("#F2C230"), lw=11); [poly(cr, [(-52 + i * 40, -78), (-32 + i * 40, -78), (-2 + i * 40, -182), (-22 + i * 40, -182)], H("#3A3450"), stroke=False) for i in range(3) if i < 2]
    cr.new_path(); cr.move_to(0, -70); cr.line_to(0, -20); cr.curve_to(0, 10, 58, 10, 58, 50); cr.curve_to(58, 100, -40, 104, -46, 48); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke_preserve()) for w, c in ((44, B.LINHA), (24, H("#C9CED8")))]; cr.new_path(); cr.restore()


# ================================================================ consultorio, balanca
def consultorio72(cr, t, d):
    ceu_(cr, "#D6EFE6", "#EAF7F1"); [rrect(cr, -320 + i * 116, 1010 + j * 116, 112, 112, 6, H("#C2E4DA" if (i + j) % 2 else "#D2ECE4"), lw=5) for j in range(4) for i in range(15)]; faixa(cr, 1470, "#B9C9D6"); [linha(cr, [(-320 + i * 220, 1474), (-520 + i * 280, 2300)], esc(H("#B9C9D6"), .14), 7) for i in range(9)]; rodape(cr, 1470, (1, 1, 1) if False else "#FFFFFF")
    rrect(cr, 90, 330, 290, 470, 12, (1, 1, 1), lw=10); [texto(cr, a, 235, y, q, B.LINHA) for a, y, q in (("A", 450, 120), ("B R", 550, 92), ("A Ç O", 640, 72), ("J Á J Á", 710, 52), ("p e d r a", 764, 36))]
    rrect(cr, 700, 330, 290, 470, 12, H("#FFF1D0"), lw=10); circ(cr, 845, 440, 58, H("#F2C9A8"), lw=8); rrect(cr, 778, 508, 134, 170, 40, H("#F2C9A8"), lw=8); S70_cor(cr, 868, 570, .30 * (1 + .12 * abs(sen(t * 6)))); texto(cr, "CORAÇÃO", 845, 762, 48, H("#E2553F"))
    rrect(cr, 430, 880, 220, 30, 6, (1, 1, 1), lw=8); [(rrect(cr, 452 + i * 48, 812 - 12 * (i % 2), 36, 68 + 12 * (i % 2), 8, H(c), lw=7), rrect(cr, 458 + i * 48, 794 - 12 * (i % 2), 24, 20, 4, (1, 1, 1), lw=6)) for i, c in enumerate(("#E2553F", "#4FA3E3", "#7DBB6A", "#F2C230"))]


def S70_cor(cr, x, y, s=1.0, cor="#E8457A"): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(0, 70); cr.curve_to(-120, -10, -70, -90, 0, -36); cr.curve_to(70, -90, 120, -10, 0, 70); cr.close_path(); B.fill_stroke(cr, H(cor), lw=min(20, 7 / s)); cr.restore()


def visor72(cr, x, y, txt, s=1.0, cor="#7CFFB0"): cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -210, -92, 420, 184, 26, H("#4A4560"), lw=13); rrect(cr, -176, -62, 352, 124, 14, H("#1C2438"), lw=8); texto(cr, txt, 0, 36, 108, H(cor)); cr.restore()


def balanca72(cr, x, y, s=1.0, txt="0", treme=0.0, t=0.0):
    """balanca de chao de consultorio, com visor na coluna. (x, y) = meio da plataforma, no topo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); q = treme * sen(t * 60); rrect(cr, 236, -760, 44, 800, 10, H("#C9CED8"), lw=10); rrect(cr, -290, 0, 600, 56, 18, H("#8C93A8"), lw=12); rrect(cr, -250, -14, 500, 26, 8, H("#3A3450"), lw=8); [rrect(cr, k, 52, 70, 26, 6, H("#3A3450"), lw=8) for k in (-250, 200)]; cr.save(); cr.translate(258, -800); cr.rotate(.03 * q); visor72(cr, 0, 0, txt, .92); cr.restore(); cr.restore()


def pratos72(cr, x, y, ang, esq=None, dire=None, s=1.0):
    """balanca de dois pratos gigante. ang > 0 = lado direito desce. esq/dire(cr) desenham em cima do prato, com o chao em (0, 0)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -26, 0, 52, 760, 12, H("#C98A4E"), lw=12); rrect(cr, -190, 740, 380, 60, 20, H("#A8683C"), lw=12); L = 360; pa = [(l * L * math.cos(ang), l * L * sen(ang)) for l in (-1, 1)]
    linha(cr, pa, B.LINHA, 48); linha(cr, pa, H("#E2B04A"), 28); circ(cr, 0, 0, 44, H("#E2553F"), lw=11)
    for (a, b), g in zip(pa, (esq, dire)):
        [linha(cr, [(a, b), (a + q * 190, b + 430)], B.LINHA, 9) for q in (-1, 1)]
        if g: cr.save(); cr.translate(a, b + 432); g(cr); cr.restore()
        cr.new_path(); cr.move_to(a - 220, b + 426); cr.curve_to(a - 150, b + 520, a + 150, b + 520, a + 220, b + 426); cr.close_path(); B.fill_stroke(cr, H("#E2B04A"), lw=12)
    cr.restore()


# ================================================================ ruas
def praca72(cr, t, d):
    """a pracinha da rua, de dia: coreto, arvores, banco, casas la atras."""
    ceu_(cr, "#7CCBF0", "#E4F6F0"); circ(cr, 890, 260, 84, H("#FFF0A8"), stroke=False); nuvens(270, 3)(cr, t, d)
    for x, w, h, c, te in ((-260, 250, 420, "#F2A0A8", "#B5583C"), (0, 230, 520, "#A6D8C4", "#4E8A7A"), (240, 260, 450, "#FFD479", "#C9603C"), (510, 240, 540, "#9CC3EA", "#4E6A9A"), (760, 250, 440, "#F2B27A", "#8A5238"), (1020, 260, 520, "#C7B4E2", "#6E5A9A")): casa(cr, x, 1290, w, h, c, te, "#3E7F8B", luz=None)
    faixa(cr, 1290, "#9BD07A"); arvore(cr, 60, 1330, 1.35, "#5FAF66"); arvore(cr, 1010, 1320, 1.5, "#6DB56B"); [circ(cr, -40 + i * 118, 1360 + 26 * sen(i * 2.1), 12, H(("#E2553F", "#FFFFFF", "#F2C230")[i % 3]), lw=6) for i in range(10)]
    cr.new_path(); cr.move_to(-320, 1500); cr.curve_to(200, 1440, 800, 1440, 1420, 1500); cr.line_to(1420, 2300); cr.line_to(-320, 2300); cr.close_path(); B.fill_stroke(cr, H("#EAD6B4"), lw=10); [ellipse(cr, -200 + i * 260, 1650 + 150 * (i % 2), 46, 12, esc(H("#EAD6B4"), .10), stroke=False) for i in range(7)]


def frente72(cr, t, d, sulco=0.0, aberto=1.0, porta_=0.0):
    """a frente da casa do vo: casa azul, porta 22, cerquinha branca com o portao, calcada."""
    ceu_(cr, "#8AD0F2", "#EAF7EE"); nuvens(230, 3)(cr, t, d); arvore(cr, 1040, 1370, 1.7, "#6DB56B"); rrect(cr, -330, 640, 1010, 740, 4, H("#5FA8CF"), lw=11); [linha(cr, [(-320, 720 + j * 84), (670, 720 + j * 84)], esc(H("#5FA8CF"), .12), 6) for j in range(8)]; poly(cr, [(-380, 660), (-250, 430), (600, 430), (740, 660)], H("#C9503C"), lw=12); [linha(cr, [(-330 + 44 * j, 600 - 76 * j), (690 - 46 * j, 600 - 76 * j)], esc(H("#C9503C"), .2), 7) for j in range(3)]
    janela(cr, -60, 800, 240, 270, vidro="#CFEFFB", cort="#E2553F"); rrect(cr, 316, 822, 260, 560, 8, (1, 1, 1), lw=11); rrect(cr, 340, 846, 212, 536, 4, H("#FFE9B0"), lw=9)
    w = 212 * (1 - .8 * porta_); rrect(cr, 340, 846, w, 536, 4, H("#E2553F"), lw=10); w > 100 and (rrect(cr, 340 + w * .16, 890, w * .68, 180, 8, esc(H("#E2553F"), .16), lw=7), rrect(cr, 340 + w * .16, 1110, w * .68, 200, 8, esc(H("#E2553F"), .16), lw=7)); circ(cr, 340 + w * .86, 1110, 13, H("#F7C948"), lw=6); rrect(cr, 402, 742, 88, 58, 10, (1, 1, 1), lw=8); texto(cr, "22", 446, 786, 50, B.LINHA)
    faixa(cr, 1380, "#8CCB74"); poly(cr, [(330, 1380), (562, 1380), (640, 1580), (250, 1580)], H("#E9DFCF"), lw=9)
    for i in range(18):
        x = -310 + i * 100
        if 240 < x < 620: continue
        rrect(cr, x, 1330, 54, 230, 8, (1, 1, 1), lw=8); poly(cr, [(x, 1334), (x + 27, 1296), (x + 54, 1334)], (1, 1, 1), lw=8)
    [rrect(cr, a, y, w_, 26, 6, (1, 1, 1), lw=8) for y in (1390, 1480) for a, w_ in ((-320, 560), (640, 780))]; [rrect(cr, x, 1280, 40, 300, 8, H("#E9DFCF"), lw=9) for x in (226, 612)]; faixa(cr, 1572, "#E0D3C2"); [linha(cr, [(-300 + i * 230, 1576), (-340 + i * 236, 1716)], esc(H("#E0D3C2"), .16), 6) for i in range(9)]; faixa(cr, 1716, "#A7ADBB")
    if sulco > .01: x0 = 1420 - 980 * sulco; [(rrect(cr, x0, 1612 + q * 50, 1420 - x0 + 40, 26, 12, H("#8A7A6A"), lw=8), [poly(cr, [(x0 + 40 + i * 110, 1614 + q * 50), (x0 + 64 + i * 110, 1588 + q * 50), (x0 + 84 + i * 110, 1614 + q * 50)], H("#E9DFCF"), lw=6) for i in range(int((1380 - x0) / 110))]) for q in (0, 1)]


def vao72(quem=None, abre=1.0, areia=0.0, sulco=0.0):
    """a porta da sala vista de dentro: a rua clara la fora. quem(cr, t, d) aparece no vao, com o pe em y = 1500."""
    def f(cr, t, d):
        k = val(abre, t); ceu_(cr, "#6FBFCB", "#A6DAD6"); [_barquinho(cr, -250 + i * 190 + 95 * (j % 2), 190 + j * 170, .74, H("#8CCED3")) for j in range(7) for i in range(9)]; rrect(cr, -320, 1170, 1740, 304, 2, H("#F6EBD2"), lw=9); [linha(cr, [(-300 + i * 116, 1190), (-300 + i * 116, 1460)], esc(H("#F6EBD2"), .14), 6) for i in range(15)]; rrect(cr, -320, 1150, 1740, 34, 8, H("#FFF8E8"), lw=8); tabuas(cr, 1470, "#A8683C", 5); rodape(cr, 1470, "#FFF8E8")
        rrect(cr, 200, 420, 680, 1090, 14, H("#FFF8E8"), lw=13); cr.save(); cr.rectangle(250, 470, 580, 1036); cr.clip(); ceu_(cr, "#9ED8F4", "#F4F9EA", 1400); circ(cr, 700, 640, 70, H("#FFF0A8"), stroke=False); nuvens(640, 2)(cr, t, d); casa(cr, 180, 1330, 330, 380, "#FFD479", "#C9603C", "#2F8F7E"); casa(cr, 560, 1330, 330, 330, "#F2A0A8", "#B5583C", "#3E7FB8"); faixa(cr, 1330, "#E0D3C2"); sulco > 0 and [rrect(cr, 480 + q * 90, 1340, 34, 200, 10, H("#8A7A6A"), lw=8) for q in (0, 1)]
        if quem and k > .05: quem(cr, t, d)
        cr.restore(); cr.new_path(); cr.rectangle(250, 470, 580, 1036); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke(); w = 580 * (1 - k) + 96 * k; rrect(cr, 250, 470, w, 1036, 6, H("#E2553F"), lw=12); w > 300 and [rrect(cr, 250 + w * .14, y, w * .72, h, 10, esc(H("#E2553F"), .16), lw=9) for y, h in ((540, 360), (980, 420))]; circ(cr, 250 + w * .88, 1010, 17, H("#F7C948"), lw=8); chao_areia(cr, t, val(areia, t), 1500)
    return f


# ================================================================ lugares dos que disseram nao
def corredor_pai72(cr, t, d):
    """corredor da casa do Nino, com cabideiro e porta."""
    papel(cr, "#F4C6A0", "#EFB88C", "listra", 1470); tabuas(cr, 1470, "#9A5F3C", 5); rodape(cr, 1470); rrect(cr, 90, 520, 330, 960, 8, (1, 1, 1), lw=12); rrect(cr, 124, 556, 262, 924, 4, H("#3E7F8B"), lw=10); [rrect(cr, 160, y, 190, h, 8, esc(H("#3E7F8B"), .16), lw=7) for y, h in ((610, 300), (980, 400))]; circ(cr, 352, 1030, 15, H("#F7C948"), lw=7); quadro(cr, 760, 560, 210, 250, "#CFE6F8", des=None)


def bar72(k=lambda t: 1.0):
    """o bar do gol: tv la em cima, bandeirinha, balcao. k(t) = 1 -> tela com GOL."""
    def f(cr, t, d):
        ceu_(cr, "#C9583C", "#E8894E"); [rrect(cr, -320 + i * 150, 900, 144, 560, 2, H("#A8482F" if i % 2 else "#B5523A"), lw=6) for i in range(12)]; faixa(cr, 1460, "#7A4A3A"); [rrect(cr, -320 + i * 150 + 75 * (j % 2), 1466 + j * 90, 146, 86, 4, H("#8A5646" if (i + j) % 2 else "#94604E"), lw=5) for j in range(6) for i in range(12)]
        linha(cr, [(540, -300), (540, 330)], B.LINHA, 18); rrect(cr, 180, 290, 720, 470, 28, H("#2A2638"), lw=14); rrect(cr, 214, 324, 652, 402, 14, H("#4FBF63"), lw=8); g = val(k, t)
        cr.save(); cr.rectangle(214, 324, 652, 402); cr.clip(); [rrect(cr, 214 + i * 130, 324, 65, 402, 0, H("#5CCB70"), stroke=False) for i in range(6)]; [linha(cr, [(560, 400 + j * 34), (850, 400 + j * 34)], (1, 1, 1), 5) for j in range(8)]; [linha(cr, [(560 + j * 36, 400), (560 + j * 36, 660)], (1, 1, 1), 5) for j in range(9)]; rrect(cr, 548, 388, 16, 290, 4, (1, 1, 1), lw=7)
        C8.bola(cr, 300 + 400 * min(1, g * 1.2), 640 - 130 * min(1, g * 1.2), 40, t * 9); g > .8 and texto(cr, "GOOOL!", 540, 582, 148 * (1 + .06 * sen(t * 24)), H("#FFD84D"), contorno=B.LINHA, lw=34); cr.restore(); [poly(cr, [(-280 + i * 118, 220 + 26 * abs(sen(i * .8))), (-180 + i * 118, 220 + 26 * abs(sen(i * .8))), (-230 + i * 118, 330 + 26 * abs(sen(i * .8)))], H(("#4FBF63", "#F7C948", "#4FA3E3")[i % 3]), lw=8) for i in range(14) if not 180 < -230 + i * 118 < 900]
    return f


def quarto_prima72(cr, t, d):
    ceu_(cr, "#B79AE8", "#E0C2F2"); [estrela(cr, 100 + (i * 263) % 960, 200 + (i * 197) % 900, 26, H("#CBB2F0")) for i in range(14)]; tabuas(cr, 1470, "#C98AA0", 5); rodape(cr, 1470)
    [circ(cr, -40 + i * 120, 180 + 30 * abs(sen(i * 1.1 + 1)), 20, H(("#FFF0A8", "#F2879B", "#9FF0D8")[(i + int(t * 5)) % 3]), lw=6) for i in range(10)]; linha(cr, [(-60 + i * 60, 162 + 30 * abs(sen(i * .55 + 1))) for i in range(20)], B.LINHA, 5); rrect(cr, 60, 420, 250, 330, 10, H("#FFF1D0"), lw=10); S70_cor(cr, 185, 580, .9); rrect(cr, 790, 470, 230, 480, 100, H("#CFEFFB"), lw=14)
    circ(cr, 880, 1040, 0.1, (1, 1, 1), stroke=False)


def anel72(cr, x, y, s=1.0):
    """anel de luz com celular no meio, no tripe."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(0, 160), (q, 640)], B.LINHA, 18) for q in (-120, 0, 120)]; cr.arc(0, 0, 150, 0, 6.3); cr.set_line_width(62); cr.set_source_rgb(*B.LINHA); cr.stroke(); cr.arc(0, 0, 150, 0, 6.3); cr.set_line_width(42); cr.set_source_rgb(1, .98, .88); cr.stroke(); rrect(cr, -52, -92, 104, 184, 14, H("#2A2638"), lw=8); cr.restore()


def antiga72(cr, t, d):
    """a mesma casa, muitos anos antes: papel de bolinha, radio grande. Desenhar com clima sepia."""
    ceu_(cr, "#D9B98A", "#E9D2A6"); [(circ(cr, -240 + i * 170 + 85 * (j % 2), 230 + j * 150, 50, H("#CBA878"), stroke=False), circ(cr, -240 + i * 170 + 85 * (j % 2), 230 + j * 150, 24, H("#E9D2A6"), stroke=False)) for j in range(8) for i in range(10)]; tabuas(cr, 1470, "#8A5E3C", 5); rodape(cr, 1470, "#F4E6C8"); janela(cr, 716, 400, 300, 400, vidro="#F4E9C4", cort="#A8683C")
    rrect(cr, 60, 1000, 300, 470, 14, H("#7A4E32"), lw=11); rrect(cr, 92, 1036, 236, 170, 10, H("#C9A070"), lw=8); [linha(cr, [(110 + i * 26, 1050), (110 + i * 26, 1192)], H("#7A4E32"), 7) for i in range(8)]; [circ(cr, q, 1270, 30, H("#E9D2A6"), lw=8) for q in (140, 280)]; rrect(cr, 104, 1330, 212, 100, 8, esc(H("#7A4E32"), .2), lw=7); cuco72(cr, 540, 470, .92, t)


def jornal72(cr, x, y, s=1.0, rot=0.0, tit="JORNAL"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -260, -190, 520, 380, 8, H("#F6EFDC"), lw=12); linha(cr, [(0, -186), (0, 186)], esc(H("#F6EFDC"), .22), 7); texto(cr, tit, 0, -110, 86, B.LINHA); [linha(cr, [(a, -60 + j * 40), (a + 190, -60 + j * 40)], H("#A79E8C"), 9) for a in (-226, 36) for j in range(6)]; cr.restore()


# ================================================================ objetos
def jogo72(cr, t, k=0.0):
    """tela do videogame (0..1080 x 0..700): dois bonecos de pixel; k 0..1 = um corre e abraca o outro."""
    rrect(cr, 0, 0, 1080, 700, 0, H("#2B2350"), stroke=False); [rrect(cr, (i * 157) % 1080, (i * 83) % 420, 12, 12, 0, H("#8E7CC9"), stroke=False) for i in range(26)]; [rrect(cr, i * 72, 560, 68, 68, 0, H("#4FBF63" if i % 2 else "#43A856"), lw=5) for i in range(15)]; [rrect(cr, i * 72, 632, 68, 68, 0, H("#8A5238" if i % 2 else "#9A6046"), lw=5) for i in range(15)]
    def bon(x, y, c, h, br, vira=1):
        cr.save(); cr.translate(x, y); cr.scale(vira, 1); q = 22; R = lambda a, b, w, hh, co: rrect(cr, a * q, b * q, w * q, hh * q, 0, H(co), stroke=False); R(-3, -13, 6, 5, "#F2C9A8"); R(-3.4, -14.4, 6.8, 2, h); R(.8, -11.4, 1, 1.6, "#24143A"); R(-3, -8, 6, 5, c); p = 1 if sen(t * 26) > 0 else 0; R(-2.6, -3, 2, 3 - .8 * p, "#3A3450"); R(.6, -3, 2, 3 - .8 * (1 - p), "#3A3450"); R(2 if br else 1, -7.4 - (1.4 if br else 0), 4.6 if br else 1.6, 1.6 if br else 4, c); cr.restore()
    bon(300 + 190 * k, 560, "#4FA3E3", "#6E3A2A", True); bon(660 - 30 * k, 560, "#E2553F", "#F2C230", True, -1)
    if k > .95: [S70_cor(cr, 570 + q * 90, 170 - 26 * abs(sen(t * 8 + q)), .62) for q in (-1, 0, 1)]
    rrect(cr, 30, 26, 420, 84, 12, H("#1B1638"), lw=7); texto(cr, "ABRAÇO +10" if k > .95 else "FASE 7", 240, 88, 60, H("#FFD84D"))


def tv72(cr, x, y, s, tela): cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(0, -390), (q, -520)], B.LINHA, 16) for q in (-110, 110)]; rrect(cr, -590, -400, 1180, 800, 46, H("#4A4560"), lw=18); cr.save(); cr.rectangle(-540, -350, 1080, 700); cr.clip(); cr.translate(-540, -350); tela(cr); cr.restore(); cr.rectangle(-540, -350, 1080, 700); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); cr.restore()


def lupa72(cr, x, y, s=1.0, rot=.7): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -24, 150, 48, 230, 20, H("#8A5238"), lw=11); circ(cr, 0, 0, 158, (.86, .96, 1), stroke=False, alfa=.32); [(cr.arc(0, 0, 158, 0, 6.3), cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke()) for w, c in ((44, B.LINHA), (24, H("#F2C230")))]; linha(cr, [(-96, -52), (-60, -96)], (1, 1, 1), 16); cr.restore()


_NOMES72 = ("PAI", "TIO BETO", "PRIMA", "SEU JAIR", "CARTEIRO", "DONA CIDA", "PADEIRO", "ZÉ", "RAFA", "VÓ", "LÉO", "CHEFE")
def lista72(cr, x, y, s=1.0, n=5, feito=0, comp=None, t=0.0):
    """a lista dos nomes das pedras, com telefone. feito = quantos ja levaram o certinho."""
    h = comp or 150 + n * 118; cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -330, 0, 660, h, 10, H("#FFFDF4"), lw=12); [circ(cr, -290 + i * 58, 0, 15, H("#8C93A8"), lw=7) for i in range(11)]; texto(cr, "PEDRAS DO VÔ", 0, 92, 70, H("#E2553F"))
    for i in range(n):
        yy = 200 + i * 118; linha(cr, [(-296, yy + 28), (296, yy + 28)], H("#BFD3E6"), 6); q = _NOMES72[i % 12]; tam = min(66, 480 / len(q) * 1.15); texto(cr, q, 40, yy, tam, B.LINHA); rrect(cr, -290, yy - 56, 62, 62, 10, (1, 1, 1), lw=8)
        if i < feito: linha(cr, [(-280, yy - 28), (-260, yy - 6), (-216, yy - 66)], H("#3FAE5A"), 17)
    cr.restore()


def disco72(cr, x, y, s=1.0, ang=0.0):
    """disco do telefone antigo bem de perto."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); circ(cr, 0, 0, 420, H("#C0432F"), lw=16); circ(cr, 0, 0, 372, H("#FFF6E4"), lw=11); [texto(cr, str((i + 1) % 10), 286 * math.cos(-1.0 - i * .5236), 286 * sen(-1.0 - i * .5236) + 24, 72, B.LINHA) for i in range(10)]
    cr.rotate(ang); cr.arc(0, 0, 286, 0, 6.3); cr.set_line_width(134); cr.set_source_rgba(.93, .90, .84, .55); cr.stroke(); [(circ(cr, 286 * math.cos(-1.0 - i * .5236), 286 * sen(-1.0 - i * .5236), 56, (1, 1, 1), lw=11, alfa=.12)) for i in range(10)]; circ(cr, 0, 0, 208, H("#E9DFCF"), lw=11); circ(cr, 0, 0, 120, H("#FFF6E4"), lw=9); texto(cr, "VÔ", 0, 32, 96, H("#C0432F")); cr.restore()


def senha72(cr, x, y, s=1.0, txt="03", t=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(q, -400), (q, -110)], B.LINHA, 10) for q in (-150, 150)]; rrect(cr, -260, -130, 520, 260, 24, H("#3A3450"), lw=13); rrect(cr, -228, -98, 456, 196, 12, H("#1C1630"), lw=8); texto(cr, "ABRAÇO", 0, -34, 66, H("#F7C948")); texto(cr, txt, 0, 78, 118, H("#FF6A5A") if sen(t * 14) > -.6 else H("#7A2A3A")); cr.restore()


def bandeja72(cr, x, y, s=1.0, n=3, t=0.0):
    """bandeja de aeroporto com os celulares do pai."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-230, -50), (230, -50), (196, 60), (-196, 60)], H("#8C93A8"), lw=12); ellipse(cr, 0, -50, 230, 30, H("#B4BACA"), lw=10); [(cr.save(), cr.translate(-120 + i * 112, -96 - 18 * (i % 2)), cr.rotate((-.2, .12, .3)[i % 3]), rrect(cr, -42, -78, 84, 156, 14, H(("#2A2638", "#E2553F", "#4FA3E3")[i % 3]), lw=9), rrect(cr, -30, -60, 60, 112, 6, H("#BFE6F7"), lw=6), cr.restore()) for i in range(n)]; poly(cr, [(-226, -44), (226, -44), (196, 60), (-196, 60)], H("#A2A9BC"), lw=12); cr.restore()


def caixa72(cr, x, y, s=1.0, abre=0.0, quem=None, sel=True):
    """caixa de papelao grande; quem(cr) sai de dentro (chao em (0, 0))."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H("#D9A566"); rrect(cr, -220, -420, 440, 60, 4, esc(c, .30), lw=11)
    if quem: cr.save(); cr.rectangle(-900, -2000, 1800, 1640); cr.clip(); quem(cr); cr.restore()
    rrect(cr, -230, -380, 460, 380, 8, c, lw=13); rrect(cr, -36, -380, 72, 380, 2, cla(c, .22), lw=7); texto(cr, "FRÁGIL", 0, -120, 92, H("#C0432F")); [poly(cr, [(l * 230, -380), (l * (230 + 150 * abre), -380 - 120 * abre + 90 * (1 - abre) * 0), (l * (190 + 150 * abre), -410 - 130 * abre), (l * 190, -400)], cla(c, .12), lw=11) for l in (-1, 1) if abre > .1]; abre <= .1 and rrect(cr, -236, -408, 472, 44, 6, cla(c, .12), lw=11); cr.restore()


def guarda_sol72(cr, x, y, s=1.0, rot=.12, t=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot + .02 * sen(t * 3)); cr.scale(s, s); linha(cr, [(0, 0), (0, -620)], B.LINHA, 30); linha(cr, [(0, 0), (0, -620)], H("#FFF6E4"), 15); c = ("#E2553F", "#FFFFFF")
    for i in range(6): a0, a1 = 3.1416 + i * .5236, 3.1416 + (i + 1) * .5236; cr.new_path(); cr.move_to(0, -820); cr.curve_to(330 * math.cos(a0) * .8, -800, 330 * math.cos(a0), -700, 330 * math.cos(a0), -590); cr.curve_to(330 * math.cos(a0) * .9 + 20, -624, 330 * math.cos(a1) * .9 - 20, -624, 330 * math.cos(a1), -590); cr.curve_to(330 * math.cos(a1), -700, 330 * math.cos(a1) * .8, -800, 0, -820); cr.close_path(); B.fill_stroke(cr, H(c[i % 2]), lw=10)
    circ(cr, 0, -826, 17, H("#F2C230"), lw=8); cr.restore()


def castelo72(cr, x, y, s=1.0, cai=0.0):
    c = H("#E9BE6C"); cr.save(); cr.translate(x, y); cr.scale(s, s * (1 - .62 * cai)); [(rrect(cr, q - 44, -h, 88, h, 4, c, lw=10), [rrect(cr, q - 48 + i * 36, -h - 26, 24, 30, 2, c, lw=8) for i in range(3)]) for q, h in ((-130, 190), (130, 190), (0, 270))]; rrect(cr, -150, -130, 300, 130, 4, cla(c, .10), lw=10); cr.new_path(); cr.arc(0, -46, 38, 3.14, 6.28); cr.line_to(38, 0); cr.line_to(-38, 0); cr.close_path(); B.fill_stroke(cr, H("#8A5E3C"), lw=9); linha(cr, [(0, -296), (0, -400)], B.LINHA, 9); poly(cr, [(4, -400), (86, -372), (4, -342)], H("#E2553F"), lw=8); cr.restore()


def caranguejo72(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(l * 50, -30), (l * (96 + i * 10), -50 + i * 26 + 8 * sen(t * 26 + i)), (l * (108 + i * 8), -8 + i * 12)], B.LINHA, 12) for l in (-1, 1) for i in range(3)]; [(linha(cr, [(l * 60, -56), (l * 104, -108)], B.LINHA, 15), circ(cr, l * 112, -128 - 10 * abs(sen(t * 9 + l)), 32, H("#E2553F"), lw=8), poly(cr, [(l * 112, -128), (l * 98, -176), (l * 130, -174)], H("#A6DAD6"), stroke=False)) for l in (-1, 1)]; ellipse(cr, 0, -44, 78, 50, H("#E2553F"), lw=10); [(linha(cr, [(l * 24, -84), (l * 28, -112)], B.LINHA, 9), circ(cr, l * 28, -122, 19, (1, 1, 1), lw=7), circ(cr, l * 28 + 5 * sen(t * 4), -122, 8, B.LINHA, stroke=False)) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -44, 26, .3, 2.84); cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke(); cr.restore()


def gaivota72(cr, x, y, s=1.0, t=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(q, 0), (q, 44)], H("#F2A03D"), 9) for q in (-14, 16)]; ellipse(cr, 0, -40, 74, 46, (1, 1, 1), lw=9); poly(cr, [(-60, -50), (-130, -30), (-66, -18)], H("#AEB8C6"), lw=8); ellipse(cr, -14, -44, 46, 24, H("#AEB8C6"), lw=8); b = 5 * sen(t * 7); circ(cr, 62, -92 + b, 38, (1, 1, 1), lw=9); poly(cr, [(94, -100 + b), (150, -84 + b), (94, -72 + b)], H("#F2A03D"), lw=8); circ(cr, 72, -100 + b, 8, B.LINHA, stroke=False); cr.restore()


def oculos72(cr, v, t, d, dy=0.0):
    x, y = v.cabeca(t, d)[:2]; s = v.s if not callable(v.s) else v.s(t, d); [rrect(cr, x + l * 56 * s - 52 * s, y - 30 * s + dy, 104 * s, 74 * s, 26 * s, H("#24143A"), lw=8 * s) for l in (-1, 1)]; linha(cr, [(x - 20 * s, y - 4 * s + dy), (x + 20 * s, y - 4 * s + dy)], H("#24143A"), 14 * s); [linha(cr, [(x + l * 56 * s - 26 * s, y - 8 * s + dy), (x + l * 56 * s - 4 * s, y - 18 * s + dy)], (1, 1, 1), 9 * s) for l in (-1, 1)]


def retrato72(cr, x, y, L, k, s=1.0, sem=1.0, t=0.0):
    """retrato pendurado que vira de costas: k 0 = de frente .. 1 = virado pra parede."""
    q = math.cos(k * 3.1416); w = max(.06, abs(q)); cr.save(); cr.translate(x, y); cr.scale(s * w, s); rrect(cr, -150, -190, 300, 380, 12, H("#8A5238"), lw=12)
    if q > 0: rrect(cr, -122, -162, 244, 324, 6, H("#CFE6F8"), lw=8); cr.save(); cr.rectangle(-118, -158, 236, 316); cr.clip(); V(L, 0, 560 if L["adulto"] else 420, .80 if L["adulto"] else .86, P(be=20, bd=20, expr="feliz"), sem=sem, anda=False, sombra=False, idle=.2).desenhar(cr, t, 9); cr.restore()
    else: rrect(cr, -122, -162, 244, 324, 6, H("#C9A070"), lw=8); linha(cr, [(-90, -90), (0, -140), (90, -90)], H("#6E4A3A"), 8); [linha(cr, [(-122, -162 + (324 if i else 0)), (122, 162 - (324 if i else 0))], H("#A8804E"), 7) for i in (0, 1)]
    cr.restore()


def fone72(cr, hx, hy, s=1.0, cor="#C0432F"): C9.fone69(cr, hx, hy - 20 * s, .82 * s, .16, cor)
def celular72(cr, x, y, s=1.0, rot=0.0, cor="#2A2638", acesa=True): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -36, -70, 72, 140, 14, H(cor), lw=8); rrect(cr, -26, -54, 52, 104, 5, H("#9FF0D8" if acesa else "#4A4560"), lw=5); cr.restore()


def manete72(cr, x, y, s=1.0, rot=0.0):
    """controle de videogame."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [rrect(cr, q - 34, -14, 68, 96, 30, H("#5B63B8"), lw=9) for q in (-78, 78)]; rrect(cr, -118, -44, 236, 84, 38, H("#6E77D0"), lw=9); rrect(cr, -86, -18, 44, 15, 4, H("#2A2638"), stroke=False); rrect(cr, -71, -33, 15, 44, 4, H("#2A2638"), stroke=False); [circ(cr, 62 + a, -8 + b, 9, H(c), lw=4) for a, b, c in ((-14, 0, "#4FBF63"), (14, 0, "#E2553F"), (0, -14, "#F2C230"), (0, 14, "#4FA3E3"))]; cr.restore()


def livro72(cr, x, y, s=1.0, t=0.0, abre=1.0):
    """o livro de reclamacoes do vo, aberto: em branco, com teia."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -430, -290, 860, 600, 16, H("#8A3A48"), lw=14); [rrect(cr, q, -262, 392, 540, 8, H("#FFFDF4"), lw=9) for q in (-404, 12)]; [linha(cr, [(q + 30, -120 + i * 62), (q + 362, -120 + i * 62)], H("#C7D3E6"), 6) for q in (-404, 12) for i in range(6)]; linha(cr, [(0, -270), (0, 290)], B.LINHA, 11)
    texto(cr, "RECLA-", -208, -160, 88, H("#E2553F")); texto(cr, "MAÇÕES", 208, -160, 88, H("#E2553F")); c = (.62, .62, .72)
    for a in (.05, .45, .85, 1.25, 1.5): linha(cr, [(404, 278), (404 - 240 * math.cos(a), 278 - 240 * sen(a))], c, 5)
    for r in (80, 150, 220): linha(cr, [(404 - r * math.cos(a), 278 - r * sen(a)) for a in (.05, .25, .45, .65, .85, 1.05, 1.25, 1.5)], c, 5)
    cr.restore()


def mesinha72(cr, x, y, s=1.0):
    """mesa redonda de cafe com toalha; (x, y) = meio do tampo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -22, 20, 44, 300, 10, H("#8A5238"), lw=11); ellipse(cr, 0, 324, 130, 24, H("#8A5238"), lw=11); ellipse(cr, 0, 10, 250, 46, H("#E2553F"), lw=12); cr.new_path(); cr.move_to(-250, 10); [cr.curve_to(-250 + i * 62.5 + 6, 90, -250 + (i + 1) * 62.5 - 6, 90, -250 + (i + 1) * 62.5, 26) for i in range(8)]; cr.line_to(250, 10); cr.curve_to(200, 64, -200, 64, -250, 10); cr.close_path(); B.fill_stroke(cr, H("#F2C9A8"), lw=9); cr.restore()


def xicara72(cr, x, y, s=1.0, t=0.0, cor="#FFFFFF", fumo=True):
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 6, 76, 16, H("#E9DFCF"), lw=8); cr.arc(52, -40, 24, -1.5, 1.7); cr.set_line_width(20); cr.set_source_rgb(*B.LINHA); cr.stroke(); cr.arc(52, -40, 24, -1.5, 1.7); cr.set_line_width(8); cr.set_source_rgb(*H(cor)); cr.stroke(); cr.new_path(); cr.move_to(-52, -76); cr.line_to(52, -76); cr.curve_to(50, -10, 26, 0, 0, 0); cr.curve_to(-26, 0, -50, -10, -52, -76); cr.close_path(); B.fill_stroke(cr, H(cor), lw=9); ellipse(cr, 0, -76, 52, 13, H("#6E4A3A"), lw=7)
    if fumo:
        for q in (-1, 1): cr.new_path(); cr.move_to(q * 17, -96); cr.curve_to(q * 17 + 22 * sen(t * 5 + q), -126, q * 17 - 22 * sen(t * 5 + q), -156, q * 17, -186); cr.set_line_width(9); cr.set_source_rgba(1, 1, 1, .9); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()


def quarto_vo72(cr, t, d):
    """o quarto do vo de noite: a mesma parede de barquinho, escura, e a lua na janela."""
    ceu_(cr, "#2E4A78", "#4A6C9C"); [_barquinho(cr, -250 + i * 190 + 95 * (j % 2), 190 + j * 170, .74, H("#3E5C8C")) for j in range(7) for i in range(9)]; tabuas(cr, 1470, "#6A4A5C", 5); rodape(cr, 1470, "#C9CFE6"); janela(cr, 660, 330, 320, 420, vidro="#23305E", cort="#A8485A"); circ(cr, 860, 460, 52, H("#FFF0B8"), stroke=False); circ(cr, 884, 446, 44, H("#23305E"), stroke=False); [estrela(cr, x, y, 13, H("#FFF0B8")) for x, y in ((720, 420), (760, 620), (900, 660))]
    rrect(cr, 120, 520, 210, 210, 10, H("#8A5238"), lw=10); rrect(cr, 144, 544, 162, 162, 6, H("#8FB4DC"), lw=7); poly(cr, [(170, 670), (290, 670), (266, 696), (194, 696)], H("#A8485A"), lw=7); poly(cr, [(228, 660), (228, 566), (178, 660)], (1, 1, 1), lw=7)


def cama72(cr, x, y, s=1.0, frente=False, resp=0.0, cor="#4F97B4"):
    """cama de lado, cabeceira na esquerda; (x, y) = canto do colchao em cima. frente=True = lencol e colchao por cima de quem dorme."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if not frente: rrect(cr, -70, -330, 60, 640, 20, H("#8A5238"), lw=12); circ(cr, -40, -346, 40, H("#8A5238"), lw=11); rrect(cr, 850, -130, 50, 440, 18, H("#8A5238"), lw=12)
    else:
        rrect(cr, -14, 0, 870, 130, 26, H("#F2F4FA"), lw=12); rrect(cr, -24, 120, 890, 70, 12, H("#A8683C"), lw=12); cr.new_path(); cr.move_to(290, 70); cr.curve_to(270, -60, 300, -190 - 26 * resp, 450, -196 - 34 * resp); cr.curve_to(600, -190 - 20 * resp, 760, -150, 862, -110); cr.line_to(872, 96); cr.curve_to(760, 128, 640, 84, 540, 108); cr.curve_to(450, 124, 380, 84, 290, 70); cr.close_path(); q = cr.copy_path(); B.fill_stroke(cr, H(cor), lw=13); cr.save(); cr.append_path(q); cr.clip(); [poly(cr, [(300 + i * 120, -260), (350 + i * 120, -260), (330 + i * 120, 200), (280 + i * 120, 200)], cla(H(cor), .22), stroke=False) for i in range(6)]; cr.restore(); cr.append_path(q); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke()
    cr.restore()


def cadeira72(cr, x, y, s=1.0, frente=False, cor="#C98A4E"):
    """cadeira de cozinha de frente; (x, y) = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H(cor)
    if not frente: [rrect(cr, q, -620, 34, 620, 10, c, lw=10) for q in (-132, 98)]; [rrect(cr, -120, q, 240, 48, 14, c, lw=9) for q in (-590, -500)]
    else: rrect(cr, -150, -262, 300, 46, 16, cla(c, .1), lw=11); [rrect(cr, q, -220, 36, 220, 8, c, lw=10) for q in (-138, 102)]
    cr.restore()


def fones72(cr, x, y, s=1.0, rot=0.0):
    """fone de ouvido grande (arco + duas conchas)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [(cr.new_path(), cr.arc(0, 0, 140, 3.3, 6.12), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke()) for w, c in ((42, B.LINHA), (22, H("#E2553F")))]; [rrect(cr, l * 142 - 34, -40, 68, 108, 28, H("#E2553F"), lw=10) for l in (-1, 1)]; cr.restore()


def pipoca72(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [circ(cr, -62 + i * 31, -78 - 14 * (i % 2), 28, H("#FFF6D8"), lw=8) for i in range(5)]; poly(cr, [(-88, -66), (88, -66), (62, 84), (-62, 84)], (1, 1, 1), lw=11); [poly(cr, [(-70 + i * 56, -62), (-42 + i * 56, -62), (-34 + i * 40, 80), (-54 + i * 40, 80)], H("#E2553F"), stroke=False) for i in range(3)]; cr.restore()


def aranha72(cr, x, y, s=1.0, t=0.0):
    """aranhinha dormindo pendurada na teia: ninguem nunca mexeu ali."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(0, -150), (0, -40)], (.62, .62, .72), 6); [linha(cr, [(l * 26, -6 + i * 12), (l * 62, -28 + i * 20), (l * 74, 6 + i * 22)], B.LINHA, 8) for l in (-1, 1) for i in range(3)]; circ(cr, 0, 0, 42, H("#5A5070"), lw=9); [(cr.new_path(), cr.arc(l * 16, -4, 9, .2, 2.94), cr.set_line_width(6), cr.set_source_rgb(1, 1, 1), cr.stroke()) for l in (-1, 1)]; poly(cr, [(-34, -26), (34, -26), (10, -78)], H("#4FA3E3"), lw=8); circ(cr, 12, -80, 11, (1, 1, 1), lw=6)
    for i in range(3): u = (t * .9 + i * .33) % 1; texto(cr, "z", 60 + 60 * u, -40 - 110 * u, 40 + 26 * u, B.LINHA)
    cr.restore()
