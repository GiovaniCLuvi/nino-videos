"""Cenarios e objetos feitos SO para 'Quem deve anda de costas' (N70). Tudo em codigo, simples e com cor propria por lugar, como o Vitinho faz.
Cada cenario e f(cr, t, d) e pinta a tela inteira (com folga de 250 px pros lados). Chao dos atores perto de y=1700."""
from palco import *
from palco import CAB, CAM, PEL
H = hexc
JV, VL = "#2B8C5A", "#F08A3C"                                                   # cor do Jorge, cor do Valdir


def ceu_(cr, a, b, y1=1300):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *H(a)); g.add_color_stop_rgb(1, *H(b)); cr.set_source(g); cr.rectangle(-300, -300, 1700, 2600); cr.fill()


def faixa(cr, y, cor, h=2000, lw=7): rrect(cr, -320, y, 1740, h, 2, H(cor), lw=lw)


def janela(cr, x, y, w, h, vidro="#CFEAF5", mold="#FFFFFF", luz=None, cort=None):
    rrect(cr, x, y, w, h, 8, H(mold), lw=6); m = w * .09
    rrect(cr, x + m, y + m, w - 2 * m, h - 2 * m, 4, H(luz or vidro), lw=4)
    if not luz: poly(cr, [(x + m + 6, y + h * .55), (x + w * .55, y + m + 6), (x + w * .72, y + m + 6), (x + m + 6, y + h * .74)], (1, 1, 1), stroke=False, alfa=.35)
    linha(cr, [(x + w / 2, y + m), (x + w / 2, y + h - m)], H(mold), 9); linha(cr, [(x + m, y + h / 2), (x + w - m, y + h / 2)], H(mold), 9)
    if cort:
        for l in (0, 1):
            X = x + m if not l else x + w - m; s = 1 if not l else -1; cr.new_path(); cr.move_to(X, y + m); cr.line_to(X + s * w * .34, y + m); cr.curve_to(X + s * w * .30, y + h * .5, X + s * w * .12, y + h * .6, X + s * w * .10, y + h - m); cr.line_to(X, y + h - m); cr.close_path(); B.fill_stroke(cr, H(cort), lw=4)
    rrect(cr, x - 10, y + h - 4, w + 20, 20, 6, H(mold), lw=5)


def porta(cr, x, y, w, h, cor, num=None):
    rrect(cr, x - 14, y - 14, w + 28, h + 14, 10, (1, 1, 1), lw=6); rrect(cr, x, y, w, h, 6, H(cor), lw=6)
    for q in (.10, .55): rrect(cr, x + w * .16, y + h * q, w * .68, h * .34, 8, esc(H(cor), .16), lw=4)
    circ(cr, x + w * .86, y + h * .52, 9, H("#F7C948"), lw=4)
    if num: rrect(cr, x + w / 2 - 34, y - 66, 68, 44, 8, H("#FFF6DC"), lw=5); texto(cr, str(num), x + w / 2, y - 32, 34, B.LINHA)


def casa(cr, x, y, w, h, cor, telha, pt, dois=True, luz=None, num=None):
    """frente de sobrado estreito; y = chao."""
    rrect(cr, x, y - h, w, h, 2, H(cor), lw=7); rrect(cr, x, y - 46, w, 46, 2, esc(H(cor), .22), lw=5)
    poly(cr, [(x - 26, y - h + 6), (x + w * .16, y - h - 120), (x + w * .84, y - h - 120), (x + w + 26, y - h + 6)], H(telha), lw=7)
    for i in range(1, 3): linha(cr, [(x - 26 + i * w * .06, y - h - 40 * i + 6), (x + w + 26 - i * w * .06, y - h - 40 * i + 6)], esc(H(telha), .25), 5)
    if dois:
        for q in (.14, .58): janela(cr, x + w * q, y - h + 60, w * .28, 130, luz=luz)
    porta(cr, x + w * .12, y - 300, w * .32, 296, pt, num); janela(cr, x + w * .56, y - 270, w * .30, 130, luz=luz)


def arvore(cr, x, y, s=1.0, cor="#6DB56B"):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -18, -190, 36, 190, 8, H("#9A6A44"), lw=6)
    for dx, dy, r in ((-62, -230, 74), (62, -236, 74), (0, -310, 88)): circ(cr, dx, dy, r, H(cor), lw=6)
    circ(cr, 0, -240, 70, H(cor), stroke=False); circ(cr, -28, -330, 26, cla(H(cor), .3), stroke=False); cr.restore()


def pegada(cr, x, y, r=0.0, s=1.0, cor="#A98B72", a=.8):
    cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(s, s); ellipse(cr, 0, -16, 17, 26, H(cor), stroke=False, alfa=a); ellipse(cr, 0, 26, 13, 14, H(cor), stroke=False, alfa=a); cr.restore()


def homem_re(cr, s=1.0, cor=B.LINHA, t=0.0):
    """bonequinho de placa andando de re."""
    cr.save(); cr.scale(s, s); circ(cr, 0, -98, 22, cor, stroke=False); q = .5 * sen(t * 7)
    for p in ([(0, -70), (6, -10)], [(6, -10), (34 * math.cos(q), 26), (46, 62)], [(6, -10), (-18, 28), (-44, 60)], [(0, -62), (-30, -34), (-22, -4)], [(0, -62), (32, -38), (40, -8)]): linha(cr, p, cor, 17)
    cr.restore()


def placa_re(cr, x, y, s=1.0, t=0.0):
    """placa de transito: CUIDADO, SEU JORGE DE RE."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -11, -330, 22, 330, 6, H("#9AA3B2"), lw=6)
    cr.save(); cr.translate(0, -440); cr.rotate(math.pi / 4); rrect(cr, -112, -112, 224, 224, 20, H("#F7C948"), lw=8); cr.new_path(); B.rrect_path(cr, -94, -94, 188, 188, 14); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke(); cr.restore()
    cr.save(); cr.translate(-6, -420); homem_re(cr, .92, B.LINHA, t); cr.restore()
    rrect(cr, -128, -278, 256, 62, 10, H("#F7C948"), lw=7); texto(cr, "SEU JORGE", 0, -232, 42, B.LINHA); cr.restore()


# ---------------------------------------------------------------- a rua
def carro_coberto(cr, x, y, s=1.0):
    """tem um carro embaixo daquele pano faz 40 anos."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q in (-136, 136): circ(cr, q, -24, 40, H("#3A3648"), lw=7)
    cr.new_path(); cr.move_to(-250, -14); cr.curve_to(-262, -130, -200, -152, -140, -152); cr.curve_to(-100, -262, 92, -266, 130, -152); cr.curve_to(206, -150, 258, -120, 250, -14)
    for i in range(7): x0 = 250 - i * 71; cr.curve_to(x0 - 16, 4, x0 - 50, 4, x0 - 71, -14)
    cr.close_path(); B.fill_stroke(cr, H("#D8D2C4"), lw=8)
    for a, b in (((-140, -150), (-160, -30)), ((130, -150), (150, -30)), ((0, -232), (-10, -40))): linha(cr, [a, b], H("#B9B2A4"), 7)
    for a, b in ((-60, -120), (60, -90)): cr.save(); cr.translate(a, b); cr.rotate(.2); rrect(cr, -26, -22, 52, 44, 4, H("#C2B8D8"), lw=5); cr.restore()
    cr.restore()


def muro_tijolo(cr, x, y0, y1, n=2, w=52):
    h = 48; j = 0
    while y0 + j * h < y1:
        for i in range(n): rrect(cr, x + i * w - 14 * (j % 2), y0 + j * h, w + 6, h, 4, H("#C2664A" if (i + j) % 3 else "#D58468"), lw=5)
        j += 1
    rrect(cr, x - 26, y0 - 22, n * w + 32, 26, 6, H("#E9D3BE"), lw=6)


def rua(cr, t, d, tarde=False, placa=True, coberto=True, gente=None):
    """a rua do seu Jorge: casa verde (dele, 27), muro, casa laranja (do Valdir, 29). gente(cr, t, lado, x, y) aparece nas janelas."""
    if tarde: ceu_(cr, "#6A4C93", "#FFB870"); circ(cr, 760, 640, 160, H("#FFE9A8"), stroke=False, alfa=.95); cs = (("#C9798A", "#7A3E5C", "#5B3A6B"), ("#7FA58E", "#3E5B5A", "#8A4A50"), ("#D9955F", "#8A4A50", "#5B3A6B"), ("#8E7FB0", "#54406F", "#C95F4A"))
    else: ceu_(cr, "#8FD0EC", "#E8F6F4"); circ(cr, 190, 330, 74, H("#FFE58A"), lw=6); cs = (("#F6B7BD", "#C75B5B", "#7A5CA8"), ("#A9D9B8", "#3E8E6B", "#D9614C"), ("#FAC58E", "#C9703C", "#3E7FB8"), ("#CFC4EA", "#8E6FB8", "#2F8F7E"))
    if not tarde: nuvens(230, 3)(cr, t, d)
    for i, (c, te, p) in enumerate(cs):
        x, h = (-300, 116, 584, 1000)[i], (520, 640, 640, 560)[i]; casa(cr, x, 1440, 380, h, c, te, p, luz="#FFE29A" if tarde else None, num=(25, 27, 29, 31)[i])
        if gente and i in (1, 2):
            for q in (.14, .58): X0, Y0, W0, H0 = x + 380 * q + 10, 1440 - h + 72, 380 * .28 - 20, 108; cr.save(); cr.rectangle(X0, Y0, W0, H0); cr.clip(); gente(cr, t, i, X0 + W0 / 2, Y0 + H0); cr.restore()
    faixa(cr, 1440, "#B98B86" if tarde else "#EBDFCA"); faixa(cr, 1540, "#8D6C86" if tarde else "#D9CAB4")
    muro_tijolo(cr, 512, 1130, 1450)
    if coberto: carro_coberto(cr, 300, 1530, .72)
    # 40 anos no mesmo caminho: o chao gastou
    ellipse(cr, 540, 1700, 760, 46, esc(H("#8D6C86" if tarde else "#D9CAB4"), .13), stroke=False)
    for i in range(12): pegada(cr, -20 + i * 100, 1690 + 26 * (i % 2), -1.57, .9, "#5F4868" if tarde else "#A98B72", .75)
    if placa: placa_re(cr, 940, 1560, .92, t)


def pes(cr, t, d, c1="#BFE3D6", c2="#8FC7B6", chao="#EAD9BE"):
    ceu_(cr, c1, c1)
    for j in range(6):
        for i in range(8): rrect(cr, -260 + i * 220 + 110 * (j % 2), 900 + j * 90, 214, 84, 10, H(c2), lw=5, alfa=.75)
    faixa(cr, 1440, chao); faixa(cr, 1500, "#D8C3A2")
    for i in range(16): pegada(cr, -60 + i * 80, 1690 + 22 * (i % 2), -1.57, 1.0)


def esquina(cr, t, d):
    ceu_(cr, "#B9B4E8", "#F3EAFB")
    for i, (x, h, c) in enumerate(((-200, 760, "#9C93D6"), (60, 960, "#ADA5E0"), (330, 700, "#9C93D6"), (600, 900, "#ADA5E0"), (880, 640, "#9C93D6"))):
        rrect(cr, x, 1400 - h, 268, h, 4, H(c), lw=6)
        for a in range(3):
            for b in range(int(h / 130)): rrect(cr, x + 34 + a * 74, 1440 - h + b * 124, 48, 70, 5, H("#FFF1B8" if (a + b + i) % 3 == 0 else "#D8D3F5"), lw=4)
    faixa(cr, 1400, "#E6E2EE"); faixa(cr, 1470, "#6D6A84")
    for i in range(8): poly(cr, [(-140 + i * 190, 1500), (-20 + i * 190, 1500), (-90 + i * 230 - 100, 1900), (-240 + i * 230 - 100, 1900)], (1, 1, 1), lw=5)
    # semaforo com o homenzinho de re
    rrect(cr, 925, 1000, 24, 480, 4, H("#4B4A5E"), lw=6); rrect(cr, 852, 700, 170, 320, 26, H("#4B4A5E"), lw=8); circ(cr, 937, 782, 58, H("#6E3A44"), lw=6); circ(cr, 937, 926, 64, H("#3FBF6B"), lw=6)
    cr.save(); cr.translate(935, 938); homem_re(cr, .56, (1, 1, 1), t); cr.restore()


def padaria(cr, t, d, placa=True, espelho=True):
    ceu_(cr, "#F7D9A8", "#F2C68A")
    for i in range(10): rrect(cr, -300 + i * 170, 0, 85, 1500, 0, H("#F3CB92"), stroke=False)
    if placa: rrect(cr, 150, 250, 780, 170, 26, H("#8A4A2E"), lw=8); texto(cr, "PADARIA", 540, 372, 116, H("#FFE9B8"))
    for j, y in enumerate((620, 800)):
        for i in range(7):
            x = 60 + i * 160; c = H("#D9924A" if (i + j) % 3 else "#C47A36")
            if (i + j) % 2: ellipse(cr, x, y - 34, 62, 34, c, lw=6); [linha(cr, [(x - 26 + q * 24, y - 50), (x - 14 + q * 24, y - 28)], esc(c, .25), 5) for q in range(3)]
            else:
                for q in (-24, 0, 24): rrect(cr, x + q - 13, y - 112, 26, 108, 13, c, lw=5)
        rrect(cr, -60, y, 1200, 30, 6, H("#9A5B36"), lw=6)
    # espelho de caminhao que a dona da padaria pendurou pra ele
    if espelho:
        cr.save(); cr.translate(210, 1010 + 4 * sen(t * 3)); cr.rotate(.05 * sen(t * 3)); linha(cr, [(0, -180), (0, -110)], B.LINHA, 7); rrect(cr, -90, -110, 180, 230, 40, H("#4B4A5E"), lw=7); rrect(cr, -70, -90, 140, 190, 28, H("#CFEAF5"), lw=5); poly(cr, [(-50, 40), (20, -70), (44, -70), (-50, 78)], (1, 1, 1), stroke=False, alfa=.6); cr.restore()
    faixa(cr, 1470, "#C98B5A")
    for i in range(9):
        for j in range(4): (i + j) % 2 and rrect(cr, -260 + i * 180, 1470 + j * 130, 180, 130, 0, H("#E9BE8C"), stroke=False)
    linha(cr, [(-300, 1470), (1400, 1470)], B.LINHA, 7)


def balcao(cr, t, d):
    rrect(cr, 620, 1130, 760, 440, 16, H("#B5583C"), lw=9); rrect(cr, 590, 1090, 840, 60, 14, H("#FFF1D0"), lw=9); rrect(cr, 670, 1200, 700, 230, 14, H("#FCE7C0"), lw=7)
    for i in range(5): circ(cr, 736 + i * 100, 1388, 40, H("#D9924A"), lw=6); circ(cr, 736 + i * 100, 1388, 13, H("#FCE7C0"), lw=5)
    for x in (690, 760): rrect(cr, x, 1010, 54, 84, 14, H("#E8A04C"), lw=6); rrect(cr, x - 4, 996, 62, 26, 8, H("#E2553F"), lw=6)


def escadaria(cr, t, d):
    """escadao do morro visto de lado; o degrau i fica em x=800-88i, y=1500-124i (igual aos passos da cena)."""
    ceu_(cr, "#7CCBD8", "#E3F6EC"); circ(cr, 900, 330, 86, H("#FFE58A"), lw=6); nuvens(560, 2, s=.7)(cr, t, d)
    ellipse(cr, 900, 1560, 620, 420, H("#8CCB86"), lw=6)
    for x, y, w, h, c, te in ((640, 1330, 170, 210, "#F2B04C", "#B5583C"), (840, 1250, 190, 230, "#F2879B", "#8A4A6A"), (1030, 1340, 180, 260, "#8E9FE0", "#5B4A8A")):          # casinhas do morro, longe
        rrect(cr, x, y - h, w, h, 4, H(c), lw=6); poly(cr, [(x - 16, y - h), (x + w / 2, y - h - 70), (x + w + 16, y - h)], H(te), lw=6); rrect(cr, x + 26, y - h + 46, 46, 56, 4, H("#FFE9A8"), lw=5); rrect(cr, x + w - 72, y - h + 46, 46, 56, 4, H("#FFE9A8"), lw=5)
    faixa(cr, 1620, "#D9C49A")
    # a casa la de cima: e pra ela que a escada leva
    rrect(cr, -330, 330, 520, 560, 6, H("#B9A6E0"), lw=8); poly(cr, [(-370, 336), (-70, 190), (232, 336)], H("#6B4A9A"), lw=8); rrect(cr, 30, 560, 130, 330, 10, H("#2F8F7E"), lw=8); circ(cr, 136, 730, 10, H("#F2C230"), lw=5); rrect(cr, -190, 520, 150, 150, 8, H("#FFE9A8"), lw=7); linha(cr, [(-115, 520), (-115, 670)], B.LINHA, 6)
    # corrimao, atras de quem sobe
    for i in range(6): x = 800 - 88 * i; linha(cr, [(x, 1500 - 124 * i), (x, 1290 - 124 * i)], B.LINHA, 22); linha(cr, [(x, 1500 - 124 * i), (x, 1290 - 124 * i)], H("#4E6E9E"), 10)
    for w, c in ((34, B.LINHA), (20, H("#6C90C6"))): cr.new_path(); cr.move_to(846, 1354); cr.line_to(800, 1290); cr.line_to(360, 670); cr.line_to(180, 670); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    # o corpo da escada: perfil em dente de serra, claro, com azulejo na frente de cada degrau
    pt = [(848, 1640)]
    for i in range(6): pt += [(848 - 88 * i, 1500 - 124 * i), (760 - 88 * i, 1500 - 124 * i)]
    pt[-1] = (-330, 880); pt += [(-330, 1640)]; poly(cr, pt, H("#F3DFB6"), lw=11)
    cr.save(); cr.new_path(); [cr.line_to(*p) for p in pt]; cr.close_path(); cr.clip()
    for i in range(14):
        for j in range(8): (i + j) % 2 and rrect(cr, -330 + i * 88, 900 + j * 124 - 20, 88, 124, 0, H("#EBCF9A"), stroke=False)
    cr.restore(); cz = ("#E2553F", "#F2C230", "#2E8BE0", "#3FAE7C", "#B07BE0")
    for i in range(6):
        x0, y = 760 - 88 * i, 1500 - 124 * i; w = 88 if i < 5 else 88 + 650
        for q in range(2 if i < 5 else 9): rx = x0 + 7 + 40 * q if i < 5 else x0 + 47 - 82 * q; rrect(cr, rx, y + 36, 34, 34, 4, H(cz[(i + q) % 5]), lw=4)
        linha(cr, [(x0 + 88, y), (x0 + 88, y + 124 if i else 1640)], B.LINHA, 10); rrect(cr, (x0 - 14) if i < 5 else -340, y - 12, 116 if i < 5 else x0 + 88 + 354, 34, 8, H("#FFFDF2"), lw=8)
    for x, y, r in ((250, 800, 46), (196, 770, 60), (232, 716, 44)): circ(cr, x, y, r, H("#E85D9A"), lw=6)                                                                                              # primavera no canto da varanda
    circ(cr, 216, 772, 48, H("#E85D9A"), stroke=False); rrect(cr, 176, 826, 90, 50, 8, H("#C95F3C"), lw=7); [circ(cr, 176 + (i * 37) % 90, 720 + (i * 29) % 96, 8, H("#FFC2DC"), stroke=False) for i in range(7)]


def vaso(cr, x, y, s=1.0, rot=0.0, quebra=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if not quebra:
        for a in (-.5, 0, .5): cr.save(); cr.rotate(a); linha(cr, [(0, -40), (0, -130)], H("#3F8F5C"), 12); circ(cr, 0, -146, 26, H("#F2C230"), lw=6); circ(cr, 0, -146, 10, H("#B5583C"), stroke=False); cr.restore()
        poly(cr, [(-50, -60), (50, -60), (36, 40), (-36, 40)], H("#C95F3C"), lw=8); rrect(cr, -60, -78, 120, 30, 8, H("#DB7850"), lw=8)
    else:
        for i, (a, b) in enumerate(((-1.2, .9), (-.5, 1.3), (.5, 1.2), (1.2, .8), (.1, .7))): cr.save(); cr.translate(a * 90 * quebra, 30 - 110 * b * quebra + 150 * quebra ** 2); cr.rotate(a * 5 * quebra); poly(cr, [(-26, -20), (22, -26), (30, 18), (-14, 24)], H("#C95F3C"), lw=7); cr.restore()
    cr.restore()


def baile(cr, t, d):
    ceu_(cr, "#3A1E63", "#7A2E86"); gx, gy = 540, 330; b = B.K.get("tg", t)
    for i in range(7):
        q = i * .9 + b * 1.1; cr.new_path(); cr.move_to(gx, gy); cr.line_to(gx + 1700 * math.cos(q), gy + 1700 * sen(q)); cr.line_to(gx + 1700 * math.cos(q + .16), gy + 1700 * sen(q + .16)); cr.close_path(); cr.set_source_rgba(*H(("#FF7AB8", "#FFD84D", "#5AD1FF")[i % 3]), .28); cr.fill()
    for i in range(40):
        x = (i * 197 + b * 130) % 1300 - 110; circ(cr, x, 500 + (sen(i * 47.3) * 24634.6 % 1) * 900, 9 + 7 * (i % 3), (1, .95, .8), stroke=False, alfa=.30)
    for i in range(14): y = 210 + 80 * sen(i / 13 * 3.14); poly(cr, [(i * 90 - 60, y), (i * 90 + 6, y), (i * 90 - 27, y + 78)], H(("#F7C948", "#F2879B", "#6BD0C0")[i % 3]), lw=5)
    linha(cr, [(gx, -50), (gx, gy - 130)], B.LINHA, 8); circ(cr, gx, gy, 138, H("#C9D3E8"), lw=8); cr.save(); cr.new_path(); cr.arc(gx, gy, 132, 0, 6.3); cr.clip()
    for j in range(-4, 5):
        for i in range(-5, 6):
            w = 30 * math.cos(min(1.4, abs(j) * .3)); X = gx + (i + (b * 1.6) % 1) * w; Y = gy + j * 30; k = (i * 7 + j * 13 + int(b * 9)) % 5; rrect(cr, X, Y, w - 4, 26, 3, H(("#FFFFFF", "#9FB6E0", "#E7B8E8", "#FFE9A8", "#8FD8E8")[k]), stroke=False)
    cr.restore(); X = gx - 60; estrela(cr, X, gy - 60, 34 + 12 * sen(b * 9), (1, 1, 1))
    faixa(cr, 1470, "#2A1448")
    for j in range(5):
        y0, y1 = 1470 + j * j * 22 + j * 40, 1470 + (j + 1) ** 2 * 22 + (j + 1) * 40; k0, k1 = 1 + (y0 - 1470) / 500, 1 + (y1 - 1470) / 500
        for i in range(-6, 6):
            c = H(("#FF5E9C", "#5AD1FF", "#FFD84D", "#8E6BE8")[(i * 3 + j * 5 + int(b * 4.6)) % 4]); poly(cr, [(540 + i * 130 * k0, y0), (540 + (i + 1) * 130 * k0, y0), (540 + (i + 1) * 130 * k1, y1), (540 + i * 130 * k1, y1)], c, lw=5, alfa=.9)


def quintal(cr, t, d):
    ceu_(cr, "#A9DDF3", "#E9F7EE"); nuvens(250, 2)(cr, t, d); ellipse(cr, 200, 1300, 700, 300, H("#A9D68E"), lw=7); ellipse(cr, 960, 1330, 620, 260, H("#93C87C"), lw=7)
    for i in range(12): poly(cr, [(-200 + i * 120, 1500), (-200 + i * 120, 1290), (-150 + i * 120, 1240), (-100 + i * 120, 1290), (-100 + i * 120, 1500)], H("#FFF6E2"), lw=6)
    faixa(cr, 1470, "#7DBB6A")
    for i in range(20): x = -200 + i * 83; linha(cr, [(x, 1620 + (i * 53) % 230), (x + 8, 1596 + (i * 53) % 230)], H("#5B9A50"), 7)


def lencois(sil):
    """varal com lencois; sil(cr, t, d) desenha quem passa atras (aparece so a sombra no pano)."""
    def f(cr, t, d):
        b = B.K.get("tg", t)
        for x in (-30, 1110): rrect(cr, x - 14, 700, 28, 860, 6, H("#9A6A44"), lw=7)
        cr.new_path(); cr.move_to(-30, 760); cr.curve_to(300, 800, 780, 800, 1110, 760); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
        for i, (x, w, c) in enumerate(((60, 300, "#FFF6E2"), (390, 300, "#FBD3DC"), (720, 300, "#CFE6F8"))):
            q = 16 * sen(b * 2.6 + i); cr.new_path(); cr.move_to(x, 782); cr.line_to(x + w, 782); cr.curve_to(x + w + q, 1000, x + w - q, 1200, x + w + q, 1400); cr.curve_to(x + w * .7, 1400 + q, x + w * .3, 1400 - q, x + q, 1400); cr.curve_to(x - q, 1200, x + q, 1000, x, 782); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H(c), lw=7)
            cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); cr.push_group(); sil(cr, t, d); g = cr.pop_group(); cr.set_source_rgba(.25, .16, .38, .62); cr.mask(g); cr.restore()
            for z in (.12, .88): rrect(cr, x + w * z - 9, 756, 18, 52, 6, H("#E2553F"), lw=4)
    return f


RT = [pessoa(2, True), pessoa(5, True), pessoa(3), pessoa(4)]


def retratos(cr, t, d):
    """a sala do Jorge: a parede tem um lugar vazio, onde ficava um retrato."""
    ceu_(cr, "#B9566A", "#B9566A")
    for i in range(9):
        for j in range(9): x, y = -180 + i * 170 + 85 * (j % 2), 120 + j * 160; estrela(cr, x, y, 20, H("#C9687A"))
    for x, y, w, h, c in ((60, 470, 210, 260, "#F2C230"), (810, 440, 220, 270, "#6BC2B4"), (70, 850, 200, 170, "#8E7CC9"), (820, 830, 200, 220, "#F2A05A")):
        rrect(cr, x, y, w, h, 10, H("#6A3E2A"), lw=7); rrect(cr, x + 20, y + 20, w - 40, h - 40, 4, H(c), lw=5); cr.save(); cr.rectangle(x + 22, y + 22, w - 44, h - 44); cr.clip(); L = RT[(x > 400) + 2 * (y > 700)]; B.K["fino"], _q = 1.0, B.K.get("fino", 1.0); q = .30 if L["adulto"] else .36; B._boneco(cr, x + w / 2, y + h * .52 + (616 if L["adulto"] else 466) * q, q, .4, L, expr=("feliz", "riso", "serio", "feliz")[(x > 400) + 2 * (y > 700)], sombra=False, semente=x * .01); B.K["fino"] = _q; cr.restore()
    rrect(cr, 370, 420, 340, 400, 6, H("#D98694"), stroke=False); cr.new_path(); cr.rectangle(370, 420, 340, 400); cr.set_dash([26, 20]); cr.set_source_rgb(*H("#8A3A4E")); cr.set_line_width(7); cr.stroke(); cr.set_dash([]); circ(cr, 540, 392, 11, H("#C9CED8"), lw=5)
    faixa(cr, 1420, "#8A5238"); rrect(cr, -300, 1390, 1700, 40, 4, H("#F1DFC2"), lw=6)


def gaveta(foto, fecha, ponta=None, tira=None):
    """close: ele esconde a meia foto na gaveta e fecha."""
    def f(cr, t, d):
        ceu_(cr, "#7A4630", "#5E3324"); k = min(1, max(0, (t - fecha) / .17)); o = 1 - k * k * (1.0 if k < 1 else 1); q_ = min(1, t / .13)
        for y in (230, 1172, 1640): rrect(cr, 60, y, 960, 430, 18, H("#96583A"), lw=9); rrect(cr, 110, y + 45, 860, 340, 12, H("#8A4E33"), lw=6); circ(cr, 540, y + 215, 40, H("#F2C230"), lw=8)
        rrect(cr, 60, 700, 960, 432, 18, H("#2E1A1E"), lw=9)
        y0 = 720 - 420 * (1 - o); yf = 700 + 700 * o
        cr.save(); cr.rectangle(70, 710, 940, yf - 700); cr.clip(); rrect(cr, 100, y0, 880, yf - y0 + 20, 6, H("#D9A878"), lw=7)
        for x, r, c in ((230, -.3, "#CFE6F8"), (830, .25, "#FBD3DC")): cr.save(); cr.translate(x, y0 + 200); cr.rotate(r); rrect(cr, -80, -110, 160, 220, 6, H(c), lw=5); cr.restore()
        if not (tira and tira(t) > 0): cr.save(); cr.translate(540 + 60 * (1 - q_), y0 + 300 - 620 * (1 - q_) ** 2); cr.rotate(-.12 + .9 * (1 - q_)); cr.scale(.98, .98); foto(cr, t, -1); cr.restore()
        cr.restore(); u = t - fecha - .17; bate = 11 * math.exp(-u * 13) * sen(u * 62) if u > 0 else 0; yf += bate           # so a frente da gaveta treme na batida
        e = 0
        if ponta is not None and u > 0:                                          # a ponta da foto sobrou pra fora: o dedo empurra
            e = min(1, max(0, (t - ponta) / .06)); a = min(1, u / .05) * (1 - e)
            if a > 0: cr.save(); cr.translate(700, yf + 8); cr.rotate(.16 + .05 * sen(t * 40)); rrect(cr, -112, -124 * a, 224, 180, 12, H("#FFFDF4"), lw=9); rrect(cr, -84, -94 * a, 168, 130, 4, H("#F6D79A"), lw=6); cr.restore()
        rrect(cr, 60, yf, 960, 430, 18, H("#A9653F"), lw=9); rrect(cr, 110, yf + 45, 860, 340, 12, H("#96583A"), lw=6); circ(cr, 540, yf + 215, 44, H("#F2C230"), lw=8)
        for x in ((360,) if tira else (360, 720)):
            X, Y = x + (540 - x) * .1, yf + 250
            if ponta is not None and x > 540 and t > ponta - .09: k = min(1, (t - ponta + .09) / .09); k = k * k * (3 - 2 * k); v = 1 - min(1, max(0, (t - ponta - .10) / .12)); X, Y = X - 8 * k, Y + (yf - 150 + 140 * e - Y) * k * (.25 + .75 * v)
            l_ = -1 if x < 540 else 1; q0, q1 = (X + l_ * 330, Y + 720), (X + l_ * 34, Y + 78)
            B._tubo(cr, [q0, q1], 118, H("#EDBB97")); B._tubo(cr, [q0, (q0[0] + (q1[0] - q0[0]) * .55, q0[1] + (q1[1] - q0[1]) * .55)], 176, H(JV)); circ(cr, X, Y, 86, H("#EDBB97"), lw=9); [linha(cr, [(X - 40 + q * 27, Y - 74 + abs(q - 1.5) * 8), (X - 40 + q * 27, Y - 36)], esc(H("#EDBB97"), .4), 7) for q in range(4)]
    return f


def quarto(cr, t, d, cama=True):
    """quarto do Nino, de madrugada azul."""
    ceu_(cr, "#5C7FC0", "#8FB2E0", 1500)
    for i in range(30): x, y = (sen(i * 91.7) * 43758.5 % 1) * 1300 - 110, 150 + (sen(i * 47.3) * 24634.6 % 1) * 1120; estrela(cr, x, y, 13 + 6 * (i % 3), H("#A9C6EE"))
    janela(cr, 400, 520, 300, 360, "#FFD9A0", "#F4F0FF", cort="#E8705A"); circ(cr, 560, 780, 46, H("#FFB870"), stroke=False, alfa=.9)
    poly(cr, [(60, 540), (330, 500), (330, 800), (60, 830)], H("#F2C230"), lw=6); cr.save(); cr.translate(200, 700); homem_re(cr, 1.0, H("#7A4630"), 0); cr.restore()
    faixa(cr, 1430, "#7B5EA8")
    for i in range(12): linha(cr, [(540 + (i - 6) * 150, 1430), (540 + (i - 6) * 290, 1930)], H("#6A4E96"), 6)
    if cama: rrect(cr, -140, 1120, 60, 480, 16, H("#E8705A"), lw=8); rrect(cr, -110, 1330, 620, 230, 22, H("#E8705A"), lw=8); rrect(cr, -110, 1290, 620, 150, 40, H("#F6F1E4"), lw=8); rrect(cr, 60, 1280, 450, 170, 36, H("#F2C230"), lw=8); rrect(cr, -70, 1230, 180, 96, 40, (1, 1, 1), lw=7)
    ellipse(cr, 620, 1720, 330, 70, H("#F2879B"), lw=7); ellipse(cr, 620, 1720, 230, 44, H("#F9B5C0"), lw=5)


def pantufa(cr, s=1.0, cor="#F2A05A"):
    """pantufa de coelho vista de cima, bico para baixo da tela."""
    cr.save(); cr.scale(s, s); rrect(cr, -58, -120, 116, 250, 58, H(cor), lw=8); ellipse(cr, 0, -56, 40, 50, esc(H(cor), .4), lw=6)
    for l in (-1, 1): ellipse(cr, l * 26, 30, 15, 44, cla(H(cor), .35), lw=6); circ(cr, l * 20, 84, 8, B.LINHA, stroke=False)
    circ(cr, 0, 104, 9, H("#F2647A"), lw=4); cr.restore()


def banheiro(cr, t, d):
    ceu_(cr, "#9FDCD0", "#9FDCD0")
    for i in range(12):
        for j in range(14): rrect(cr, -240 + i * 140, 40 + j * 140, 132, 132, 8, H("#B7E8DE" if (i + j) % 2 else "#8FD0C4"), lw=3)


ESCREVE = [1.0]                                                             # quanto da conta ja foi escrito (0..1)


def sala(cr, t, d):
    """sala de aula vista do fundo: o Leo no quadro com a conta errada."""
    ceu_(cr, "#F3E3B8", "#E9CF98"); rrect(cr, 70, 420, 940, 640, 14, H("#A8683C"), lw=8); rrect(cr, 100, 450, 880, 580, 8, H("#2F6B52"), lw=6)
    cr.save(); cr.rectangle(110, 460, 860 * ESCREVE[0], 560); cr.clip(); texto(cr, "7 x 8 = 54", 540, 650, 150, H("#F4F1E2")); cr.restore(); linha(cr, [(150, 760), (420, 752)], H("#F4F1E2"), 6, .5); linha(cr, [(150, 810), (360, 804)], H("#F4F1E2"), 6, .5)
    rrect(cr, 60, 1050, 960, 30, 8, H("#8A5238"), lw=6); circ(cr, 200, 250, 80, (1, 1, 1), lw=7); linha(cr, [(200, 250), (200, 200)], B.LINHA, 7); linha(cr, [(200, 250), (236, 262)], B.LINHA, 7)
    for i, c in enumerate(("#E2553F", "#F2C230", "#2E8BE0", "#3FAE7C")): rrect(cr, 420 + i * 140, 200, 110, 140, 6, H(c), lw=5)
    faixa(cr, 1440, "#C98B5A")


def muro_escola(cr, t, d):
    ceu_(cr, "#BFE3F6", "#F4F9E8"); nuvens(230, 2)(cr, t, d); rrect(cr, -300, 760, 1700, 760, 4, H("#EFA08C"), lw=7)
    for i in range(6): janela(cr, -160 + i * 250, 880, 170, 200)
    rrect(cr, 300, 560, 480, 150, 20, H("#2F6B8C"), lw=8); texto(cr, "ESCOLA", 540, 668, 104, (1, 1, 1)); faixa(cr, 1330, "#5FA85A", 190)
    for i in range(18): circ(cr, -240 + i * 92, 1330, 58, H("#6DB56B"), lw=6)
    rrect(cr, -300, 1336, 1700, 170, 0, H("#6DB56B"), stroke=False); faixa(cr, 1500, "#E4D2B2")


def laboratorio(cr, t, d):
    b = B.K.get("tg", t); ceu_(cr, "#1F5E6B", "#2F8A86")
    for j, y in enumerate((560, 800)):
        for i in range(6):
            x = 60 + i * 130; c = ("#8CF07A", "#FF7AB8", "#FFD84D", "#7AD8FF")[(i + j) % 4]
            if (i + j) % 2: poly(cr, [(x - 14, y - 130), (x + 14, y - 130), (x + 14, y - 84), (x + 48, y - 4), (x - 48, y - 4), (x - 14, y - 84)], H("#D7F2F0"), lw=5); poly(cr, [(x - 32, y - 42), (x + 32, y - 42), (x + 44, y - 8), (x - 44, y - 8)], H(c), stroke=False)
            else: rrect(cr, x - 26, y - 120, 52, 116, 20, H("#D7F2F0"), lw=5); rrect(cr, x - 20, y - 70, 40, 60, 14, H(c), stroke=False)
        rrect(cr, -80, y, 860, 26, 4, H("#153F48"), lw=6)
    faixa(cr, 1450, "#D9E6E4")
    for i in range(9):
        for j in range(4): (i + j) % 2 and rrect(cr, -260 + i * 180, 1450 + j * 130, 180, 130, 0, H("#A9C6C4"), stroke=False)
    linha(cr, [(-300, 1450), (1400, 1450)], B.LINHA, 7); rrect(cr, 830, 760, 300, 700, 8, H("#F2A05A"), lw=8); rrect(cr, 850, 780, 280, 680, 4, H("#FFF1C8"), lw=6)
    rrect(cr, -80, 1200, 520, 330, 10, H("#4B7A84"), lw=8); rrect(cr, -110, 1170, 580, 44, 10, H("#E9F4F2"), lw=7); x, y = 130, 1170
    poly(cr, [(x - 30, y - 220), (x + 30, y - 220), (x + 30, y - 140), (x + 110, y - 6), (x - 110, y - 6), (x - 30, y - 140)], H("#D7F2F0"), lw=7); poly(cr, [(x - 72, y - 78), (x + 72, y - 78), (x + 104, y - 12), (x - 104, y - 12)], H("#8CF07A"), stroke=False)
    for i in range(6): k = (b * 1.1 + i / 6) % 1; circ(cr, x + 34 * sen(i * 2 + b * 3), y - 60 - 330 * k, 14 + 26 * k, H("#B8FFA8"), lw=5, alfa=1 - k * .6)


def esqueleto(cr, x, y, t, s=1.0, susto=0.0):
    b = (.96, .95, .88); q = sen(t * 24) * .12 * susto; cr.save(); cr.translate(x, y); cr.scale(s, s)
    def o(p, w=20): linha(cr, p, B.LINHA, w + 12); linha(cr, p, b, w)
    for l in (-1, 1): o([(l * 34, -330), (l * (44 + 30 * susto), -180), (l * 40, -10)]); o([(l * 74, -580), (l * (120 + 30 * susto), -470 - 160 * susto), (l * (110 + 60 * susto), -340 - 420 * susto)], 17)
    o([(0, -600), (0, -330)], 24)
    for i in range(4): ellipse(cr, 0, -560 + i * 46, 84 - i * 8, 17, b, lw=6)
    ellipse(cr, 0, -330, 62, 34, b, lw=6); cr.translate(0, -720 - 60 * susto); cr.rotate(q); ellipse(cr, 0, 0, 104, 98, b, lw=8); rrect(cr, -56, 60 + 40 * susto, 112, 62, 20, b, lw=7)
    for l in (-1, 1): circ(cr, l * 40, -4, 32, B.LINHA, stroke=False); circ(cr, l * 40 + 6, -4, 10, (1, 1, 1), stroke=False)
    poly(cr, [(-10, 40), (10, 40), (0, 24)], B.LINHA, stroke=False)
    for i in range(4): linha(cr, [(-36 + i * 24, 66 + 40 * susto), (-36 + i * 24, 92 + 40 * susto)], B.LINHA, 5)
    cr.restore()


def bercario(cr, t, d):
    b = B.K.get("tg", t); ceu_(cr, "#FBD7E2", "#FDEBD8")
    for i in range(10): rrect(cr, -300 + i * 170, 0, 85, 1500, 0, H("#FCE3EA"), stroke=False)
    cr.save(); cr.translate(540, 190); linha(cr, [(0, -260), (0, 60)], B.LINHA, 6); linha(cr, [(-300, 60), (300, 60)], B.LINHA, 9)
    for i in range(5):
        x = -290 + i * 145; a = .25 * sen(b * 2 + i); L_ = 150 + 40 * (i % 2); X, Y = x + L_ * sen(a), 60 + L_ * math.cos(a); linha(cr, [(x, 60), (X, Y)], B.LINHA, 5)
        if i % 2: estrela(cr, X, Y + 20, 46, H("#F7C948"), stroke=True)
        else: circ(cr, X, Y + 20, 38, H(("#6BC2B4", "#8E7CC9", "#F2879B")[i // 2]), lw=6)
    cr.restore()
    rrect(cr, 306, 520, 468, 132, 26, H("#FFF6DC"), lw=8); texto(cr, "BERÇÁRIO", 540, 612, 84, H("#E2647A")); [linha(cr, [(540 + l * 180, 520), (540 + l * 130, 452)], B.LINHA, 5) for l in (-1, 1)]; circ(cr, 540, 440, 13, H("#F7C948"), lw=5)
    for l in (-1, 1):
        x = 540 + l * 400; rrect(cr, x - 150, 940, 300, 24, 8, H("#D9A070"), lw=7)
        if l < 0:                                                                 # ursinho e cubos
            circ(cr, x - 62, 800, 26, H("#C98A5A"), lw=6); circ(cr, x + 14, 800, 26, H("#C98A5A"), lw=6); ellipse(cr, x - 24, 900, 58, 48, H("#C98A5A"), lw=7); circ(cr, x - 24, 836, 52, H("#C98A5A"), lw=7); ellipse(cr, x - 24, 852, 24, 18, H("#F3D3A8"), lw=4); [circ(cr, x - 24 + q * 20, 826, 6, B.LINHA, stroke=False) for q in (-1, 1)]; ellipse(cr, x - 24, 845, 8, 6, B.LINHA, stroke=False)
            for i, (dx, dy, c, s) in enumerate(((70, 0, "#4FC0E8", "A"), (112, 0, "#7CC96B", "B"), (92, -60, "#F2C230", "C"))): rrect(cr, x + dx - 30, 880 + dy, 58, 58, 8, H(c), lw=6); texto(cr, s, x + dx, 924 + dy, 44, (1, 1, 1))
        else:                                                                    # abajur de lua e mamadeiras
            circ(cr, x - 60, 852, 72, H("#FFE58A"), lw=7); circ(cr, x - 30, 832, 56, H("#FCE3EA"), stroke=False); circ(cr, x - 82, 862, 6, B.LINHA, stroke=False); rrect(cr, x - 84, 922, 52, 18, 6, H("#D9A070"), lw=5)
            for i, dx in enumerate((56, 116)): rrect(cr, x + dx - 24, 856, 48, 84, 12, (1, 1, 1), lw=6); rrect(cr, x + dx - 24, 890, 48, 50, 12, H(("#F6B7BD", "#BFE6F7")[i]), lw=5); rrect(cr, x + dx - 26, 838, 52, 20, 6, H(("#F2647A", "#2E8BE0")[i]), lw=5); circ(cr, x + dx, 826, 13, H("#F0C08A"), lw=5)
    for i, (x, y) in enumerate(((70, 470), (960, 430), (200, 640), (880, 640), (1010, 760), (60, 760))): estrela(cr, x, y, 22 + 6 * sen(b * 4 + i * 1.7), H(("#F7C948", "#8E7CC9", "#6BC2B4")[i % 3]), stroke=False)
    faixa(cr, 1440, "#F4C9A0")


def bebe(cr, x, y, i, t, olha, chora=False):
    """bebe no berco: cabecao, chupeta e olhos arregalados."""
    p = H(PEL[(i * 5 + 1) % 6]); q = 8 * abs(sen(t * 5 + i)); cr.save(); cr.translate(x, y); rrect(cr, -140, -250, 280, 250, 14, H(("#CFE6F8", "#FFF1B8", "#D8F0D0")[i % 3]), lw=8); cr.save(); cr.translate(0, -230 - q)
    circ(cr, 0, 0, 100, p, lw=7); [circ(cr, l * 100, 10, 22, p, lw=6) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -96, 26, 1.2, 5.2); cr.set_source_rgb(*H("#5A3A2C")); cr.set_line_width(9); cr.stroke()
    if chora:
        for l in (-1, 1): linha(cr, [(l * 62, -26), (l * 24, -8)], B.LINHA, 9); linha(cr, [(l * 62, 8), (l * 24, -8)], B.LINHA, 9)
        a = 1 + .12 * sen(t * 30 + i); ellipse(cr, 0, 50, 46 * a, 38 * a, H("#7A1E2C"), lw=7); ellipse(cr, 0, 70, 26, 14, H("#F07878"), stroke=False)
    else:
        for l in (-1, 1): circ(cr, l * 40, -8, 30, (1, 1, 1), lw=5); circ(cr, l * 40 + 14 * olha, -8, 15, B.LINHA, stroke=False)
    if not chora: circ(cr, 0, 46, 27, H(("#F2647A", "#2E8BE0", "#3FAE7C")[i % 3]), lw=6); circ(cr, 0, 46, 10, (1, 1, 1), lw=4)
    cr.restore()
    for k in range(6): rrect(cr, -140 + k * 50, -150, 26, 190, 10, (1, 1, 1), lw=6)
    rrect(cr, -160, -178, 320, 38, 16, (1, 1, 1), lw=7); rrect(cr, -160, 30, 320, 38, 16, (1, 1, 1), lw=7); cr.restore()


def estrada(leo=None, pe=(540, 1690), deserto=False, v=2.5, fila=None, fim=None):
    """tudo que ele deixou para tras passa pelos lados e vai ficando pequeno ate o horizonte (perspectiva de verdade: tamanho = 1/distancia)."""
    HZ, V_ = 1010, v
    tudo = ("placa", "pao", "arv", "escada", "casa", "rel", "arv", "cama", "quadro", "arv", "esq", "bebe", "escola", "arv", "rel", "pao", "arv", "cama")
    fila = fila or tudo
    if deserto: fila = ("cacto", "pedra", "poste", "cacto", "osso", "poste", "pedra", "cacto", "poste", "cacto", "pedra", "poste")
    g1, g2, pista, mor = ("#69B25C", "#5BA251", "#F0C58A", ("#7A4C9C", "#8E57A6")) if not deserto else ("#F0A85E", "#E79A50", "#7C6A86", ("#A8506A", "#C2606A"))
    def um(cr, g, t, i):
        if g == "cacto":
            for w, c in ((104, B.LINHA), (88, H("#3F9A6B"))): linha(cr, [(0, -10), (0, -420)], c, w); linha(cr, [(0, -170), (-128, -170), (-128, -290)], c, w * .72); linha(cr, [(0, -120), (122, -120), (122, -330)], c, w * .72)
            [linha(cr, [(x, y), (x, y + 34)], H("#7CC98E"), 9) for x, y in ((-14, -380), (16, -300), (-12, -210), (12, -90), (-128, -270), (122, -300))]; circ(cr, 0, -468, 26, H("#F2647A"), lw=7); return
        if g == "pedra": ellipse(cr, 0, -50, 150, 76, H("#B9785A"), lw=9); ellipse(cr, 120, -26, 80, 46, H("#A8694E"), lw=9); ellipse(cr, -40, -78, 50, 18, H("#D69A78"), stroke=False); return
        if g == "osso": circ(cr, 0, -70, 62, H("#FFF3DC"), lw=8); rrect(cr, -34, -40, 68, 44, 12, H("#FFF3DC"), lw=8); [circ(cr, l * 24, -74, 15, B.LINHA, stroke=False) for l in (-1, 1)]; [poly(cr, [(l * 52, -104), (l * 140, -150), (l * 92, -70)], H("#FFF3DC"), lw=8) for l in (-1, 1)]; return
        if g == "poste": rrect(cr, -15, -900, 30, 900, 6, H("#8A5A48"), lw=8); rrect(cr, -130, -850, 260, 26, 6, H("#8A5A48"), lw=8); [circ(cr, x, -866, 15, H("#CDE6F0"), lw=6) for x in (-110, 0, 110)]; return
        ellipse(cr, 0, 0, 230, 26, (.12, .05, .22), stroke=False, alfa=.25)
        if g == "arv": arvore(cr, 0, 0, 1.5, "#4FA86A" if i % 2 else "#6CBF62")
        if g == "placa": placa_re(cr, 0, 0, 1.15, t)
        if g == "luz": rrect(cr, -13, -760, 26, 760, 6, H("#5B4A78"), lw=8); rrect(cr, -13, -772, 150, 24, 8, H("#5B4A78"), lw=8); poly(cr, [(84, -750), (176, -750), (156, -700), (104, -700)], H("#FFE58A"), lw=7)
        if g == "flor": [(linha(cr, [(q, 0), (q + 6, -70 - 24 * (i_ % 2))], H("#3E8E6B"), 11), circ(cr, q + 6, -84 - 24 * (i_ % 2), 28, H(("#F2647A", "#FFFFFF", "#F2C230")[i_ % 3]), lw=7), circ(cr, q + 6, -84 - 24 * (i_ % 2), 10, H("#F2A03D"), stroke=False)) for i_, q in enumerate((-130, -60, 10, 80, 146))]
        if g == "casa": casa(cr, -190, 0, 380, 520, "#A9D9B8", "#3E8E6B", "#D9614C", num=27)
        if g == "escola": rrect(cr, -330, -330, 660, 330, 6, H("#F2A08C"), lw=9); poly(cr, [(-360, -330), (0, -520), (360, -330)], H("#D0524F"), lw=9); [janela(cr, x, -250, 110, 130) for x in (-290, 180)]; porta(cr, -60, -200, 120, 200, "#2F6B8C"); rrect(cr, -150, -330, 300, 74, 8, H("#FFF6DC"), lw=6); texto(cr, "ESCOLA", 0, -276, 58, B.LINHA)
        if g == "escada":
            for j in range(5): rrect(cr, -250 + j * 76, -70 * (j + 1), 500 - j * 76, 70, 4, H("#E8B98A" if j % 2 else "#D99A6C"), lw=8)
        if g == "rel":
            cr.save(); cr.rotate(.10 * sen(t * 46)); [poly(cr, [(l * 40, -40), (l * 96, 0), (l * 70, -70)], B.LINHA) for l in (-1, 1)]; circ(cr, 0, -190, 158, H("#EF5340"), lw=11); circ(cr, 0, -190, 118, (1, 1, 1), lw=7); linha(cr, [(0, -190), (0, -272)], B.LINHA, 14); linha(cr, [(0, -190), (58, -168)], B.LINHA, 14); [circ(cr, l * 104, -342, 54, H("#F7C930"), lw=9) for l in (-1, 1)]; cr.restore()
        if g == "cama": rrect(cr, -280, -300, 46, 300, 14, H("#D9614C"), lw=9); rrect(cr, 236, -190, 44, 190, 14, H("#D9614C"), lw=9); rrect(cr, -250, -150, 500, 90, 16, H("#FFF6DC"), lw=8); rrect(cr, -232, -214, 170, 78, 30, (1, 1, 1), lw=8); rrect(cr, -90, -206, 330, 130, 26, H("#4FA3E3"), lw=8); [circ(cr, x, -140, 15, H("#FFE58A"), stroke=False) for x in (-30, 60, 150)]
        if g == "pao": rrect(cr, -14, -210, 28, 210, 6, H("#8A4A2E"), lw=7); rrect(cr, -220, -430, 440, 230, 16, H("#8A4A2E"), lw=9); texto(cr, "PÃO", 0, -262, 170, H("#FFE9B8"))
        if g == "quadro": [linha(cr, [(l * 170, -80), (l * 200, 0)], H("#A8693E"), 20) for l in (-1, 1)]; rrect(cr, -260, -390, 520, 320, 12, H("#C98A4E"), lw=9); rrect(cr, -232, -362, 464, 264, 6, H("#2F7A5C"), lw=6); texto(cr, "BURRO", 0, -196, 128, (1, 1, 1))
        if g == "esq": esqueleto(cr, 0, -330, t, .95, 0)
        if g == "bebe": bebe(cr, 0, 0, i, t, 0, True)
    def f(cr, t, d):
        b = B.K.get("tg", t); gr = cairo.LinearGradient(0, 250, 0, HZ); [gr.add_color_stop_rgb(k, *H(c)) for k, c in ((0, "#4B357F"), (.45, "#C4568A"), (.78, "#FF8A5C"), (1, "#FFD27A"))]; cr.set_source(gr); cr.rectangle(-400, -300, 1900, 2700); cr.fill()
        for i, r in enumerate((300, 235, 176)): circ(cr, 540, HZ - 30, r, H(("#FF9A5C", "#FFC36B", "#FFF0B0")[i]), stroke=False, alfa=(.45, .7, 1)[i])
        for i in range(4): rrect(cr, -260 + (i * 430 + b * 30) % 1700, 470 + 96 * i, 300 - 40 * (i % 2), 26, 13, H("#FFB08A"), stroke=False, alfa=.7)
        ellipse(cr, 90, HZ + 60, 560, 170, H(mor[0]), lw=6); ellipse(cr, 1010, HZ + 70, 600, 200, H(mor[1]), lw=6); faixa(cr, HZ, g1)
        z = lambda q: 1.0 / max(.05, q)
        for i in range(15):                                                       # faixas de grama correndo para o horizonte
            q = (i * .42 + V_ * b) % 6.3 + .55; y = HZ + 770 * z(q); y1 = HZ + 770 * z(q + .19); y - y1 > 1.5 and rrect(cr, -400, y1, 1900, y - y1, 0, H(g2), stroke=False)
        poly(cr, [(524, HZ), (556, HZ), (1719, 2500), (-639, 2500)], H(pista), lw=7); sp = (pe[1] - HZ) / 770
        if deserto:
            for i in range(9):
                q = (i * .55 + V_ * b) % 4.95 + .42; y, y1 = HZ + 770 * z(q), HZ + 770 * z(q + .24); y - y1 > 1 and poly(cr, [(540 - 26 * z(q), y), (540 + 26 * z(q), y), (540 + 26 * z(q + .24), y1), (540 - 26 * z(q + .24), y1)], H("#FFD84D"), stroke=False)
        for i in range(16):                                                       # as pegadas dele
            q = (i * .30 + V_ * b) % 4.8 + .62; s = z(q)
            if s < sp * .97 and not deserto: pegada(cr, 540 + (pe[0] - 540) * (s / sp) ** 2.2 + (34 if i % 2 else -34) * s, HZ + 770 * s, 3.14 - .5 * (pe[0] - 540) / 540 * s, 1.25 * s, "#B07A4C", .85)
        if fim: fim(cr, t, d)
        ps = []
        for i, g in enumerate(fila): q = (i * .47 + V_ * b) % (len(fila) * .47) + .50; ps.append((q, i, g))
        if leo: ps = [p for p in ps if p[0] < 3.1]
        for q, i, g in sorted(ps, key=lambda p: -p[0]):
            s = z(q); lado = 1 if i % 2 else -1; cr.save(); cr.translate(540 + lado * (780 if leo else 590) * s, HZ + 700 * s); cr.scale(s * 1.02, s * 1.02); um(cr, g, t, i); cr.restore()
        if leo: leo(cr, t, d)
    return f


# ---------------------------------------------------------------- parquinho
def parque(cr, t, d, vazio=False, alegre=False):
    """alegre=True e o mesmo parquinho depois do pedido de desculpa."""
    c0 = ("#5CC4F2", "#EAFBF2", "#A9E283", "#8AD373", "#97DB76", "#57C268", "#F8DF9F", "#E3C27C") if alegre else ("#7C9CC4", "#DCE6EA", "#7FA98C", "#739E84", "#8DB28C", "#5F9A78", "#E0CDA4", "#C7B083")
    b = B.K.get("tg", t); ceu_(cr, c0[0], c0[1])
    if alegre: circ(cr, 850, 330, 96, H("#FFE36E"), lw=6); [linha(cr, [(850 + 124 * math.cos(i * .5236 + b), 330 + 124 * sen(i * .5236 + b)), (850 + 160 * math.cos(i * .5236 + b), 330 + 160 * sen(i * .5236 + b))], H("#FFE36E"), 13) for i in range(12)]
    nuvens(260, 3)(cr, t, d); ellipse(cr, 100, 1340, 640, 210, H(c0[2]), lw=7); ellipse(cr, 980, 1360, 620, 230, H(c0[3]), lw=7); faixa(cr, 1400, c0[4]); arvore(cr, 90, 1420, 1.15, c0[5])
    if alegre: [(linha(cr, [(-60 + i * 104, 1496), (-60 + i * 104, 1462)], H("#4FA85A"), 6), circ(cr, -60 + i * 104, 1452, 15, H(("#F2647A", "#FFFFFF", "#F2C230")[i % 3]), lw=4)) for i in range(13)]
    # balanco vazio
    if not vazio:
        for l in (-1, 1): linha(cr, [(800 + l * 150, 960), (800 + l * 230, 1430)], B.LINHA, 30); linha(cr, [(800 + l * 150, 960), (800 + l * 230, 1430)], H("#E2553F"), 18)
        linha(cr, [(630, 960), (970, 960)], B.LINHA, 32); linha(cr, [(630, 960), (970, 960)], H("#E2553F"), 20); a = .32 * sen(b * 2.4); cr.save(); cr.translate(800, 960); cr.rotate(a); [linha(cr, [(l * 58, 8), (l * 58, 330)], B.LINHA, 7) for l in (-1, 1)]; rrect(cr, -78, 326, 156, 28, 8, H("#F2C230"), lw=6); cr.restore()
    faixa(cr, 1500, c0[6])
    for i in range(26): circ(cr, -200 + (i * 173) % 1500, 1560 + (i * 97) % 330, 6, H(c0[7]), stroke=False)


def gangorra(ang, x=540, y=1590, w=370, cor="#F2C230", s=1.0):
    """ang(t) rad (positivo = lado direito desce). devolve f e ponta(t, lado) -> (x, y) do assento."""
    def ponta(t, l): a = ang(t); return x + l * w * s * math.cos(a), y - 24 * s + l * w * s * sen(a)
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 128, 460, 26, (.1, .06, .2), stroke=False, alfa=.2); poly(cr, [(-90, 130), (90, 130), (30, 0), (-30, 0)], H("#2E8BE0"), lw=8)
        cr.save(); cr.rotate(ang(t)); rrect(cr, -w - 70, -24, 2 * w + 140, 42, 16, H(cor), lw=8); rrect(cr, -w - 70, -24, 2 * w + 140, 12, 6, (1, 1, 1), stroke=False, alfa=.4)
        for l in (-1, 1): rrect(cr, l * (w - 105) - 9, -112, 18, 92, 8, H("#E2553F"), lw=6); rrect(cr, l * (w - 105) - 34, -128, 68, 24, 12, H("#E2553F"), lw=6)
        cr.restore(); circ(cr, 0, 0, 20, H("#C9CED8"), lw=7); cr.restore()
    return f, ponta


def senta(L, g, l, s, pose, **k):
    """ator sentado na ponta l da gangorra g."""
    pt = g[1]; return V(L, lambda t, d: pt(t, l)[0] + l * 26 * s, lambda t, d: pt(t, l)[1] + 112 * s, s, pose, vira=-l, agacha=72, anda=False, **k)


def amarelinha(cr, t, d, estica=0.0):
    """o chao vira uma amarelinha que nao acaba mais. perspectiva: Leo no fundo; arvores e faixas da grama fogem junto."""
    ceu_(cr, "#4C8FE6", "#D6ECFB", 1000); circ(cr, 860, 520, 84, H("#FFE58A"), lw=6); nuvens(560, 4)(cr, t, d); ellipse(cr, 60, 1050, 520, 120, H("#6FB583"), lw=6); ellipse(cr, 1040, 1060, 560, 140, H("#7CC08C"), lw=6); faixa(cr, 1010, "#8ACB82")
    fz = 1 + 1.5 * estica
    def em(z): k = 1 / (1 + z * .55); return 1010 + 900 * k * k * 1.02, 380 * k * k + 14
    for i in range(16):
        ya, yb = em(i * .5 * fz - .9 + .001)[0], em((i * .5 + .25) * fz - .9)[0]; rrect(cr, -320, yb, 1740, ya - yb, 0, H("#7CC078"), stroke=False)
    poly(cr, [(490, 1010), (590, 1010), (1681, 2500), (-601, 2500)], H("#CDBCE6"), lw=7); n = 7 + 16 * estica; i = 0; y0 = 1.0
    while i < n and i < 24:
        ya, wa = em(i); yb, wb = em(i + 1); c = ("#F2879B", "#F2C230", "#6BC2B4", "#8E7CC9")[i % 4]
        poly(cr, [(540 - wa * .55, ya), (540 + wa * .55, ya), (540 + wb * .55, yb), (540 - wb * .55, yb)], H(c), lw=max(2, 9 * wa / 380)); h = (ya - yb)
        if h > 14: cr.save(); cr.translate(540, (ya + yb) / 2 + h * .30); cr.scale(1.25, 1); texto(cr, str(i + 1), 0, 0, h * .85, (1, 1, 1), contorno=B.LINHA, lw=max(3, h * .08)); cr.restore()
        i += 1
    for j in range(9, -1, -1):                                                   # beira do caminho, do fundo para a frente
        z = (.15 + j * .62) * fz; y, w = em(z); q = (w - 14) / 380; hw = 50 + .732 * (y - 1010); l = -1 if j % 2 else 1
        if q < .02: continue
        arvore(cr, 540 + l * (hw + 250 * q), y, 2.0 * q, ("#5FA36A", "#6DB56B", "#8BC46A")[j % 3])
        X = 540 - l * (hw + 190 * q)
        for a, c in ((-70, "#F08BA8"), (0, "#F2C230"), (66, "#FFFFFF")): cx, cy = X + a * q, y - (54 + abs(a) * .3) * q; linha(cr, [(X + a * q, y), (cx, cy)], H("#3E8E6B"), max(2, 10 * q)); circ(cr, cx, cy, 24 * q, H(c), lw=max(1.5, 7 * q)); circ(cr, cx, cy, 8 * q, H("#F2A03D"), stroke=False)


def passa_dia(vel=1.0, cresce=None):
    """o sol e a lua atravessam o ceu: demorou. cresce=(t0, t1): uma muda vira arvore enquanto os dias passam."""
    def f(cr, t, d):
        k = (t * vel) % 1; n = .5 + .5 * math.cos((t * vel) * 6.283); a, b_ = H("#1E2A5A"), H("#8FD0EC"); c = tuple(p * (1 - n) + q * n for p, q in zip(a, b_)); cr.set_source_rgb(*c); cr.rectangle(-300, -300, 1700, 2600); cr.fill()
        if n < .5: [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1080, 100 + (sen(i * 47.3) * 24634.6 % 1) * 1050, 10 + 5 * (i % 3), (1, 1, .85), alfa=1 - 2 * n) for i in range(34)]
        for q, cor, lua in ((0, "#FFD84D", 0), (.5, "#F4F1E2", 1)):
            u = (k + q + .25) % 1
            if u < .5: a_ = 3.1416 * (1 - u * 2); x, y = 540 + 430 * math.cos(a_), 1080 - 640 * sen(a_); circ(cr, x, y, 105, H(cor), lw=8); lua and [circ(cr, x + dx, y + dy, r, H("#D5D0BA"), stroke=False) for dx, dy, r in ((-34, -20, 22), (30, 26, 16), (20, -44, 12))]
        ellipse(cr, 100, 1340, 640, 210, H("#7FA98C"), lw=7); ellipse(cr, 980, 1360, 620, 230, H("#739E84"), lw=7); faixa(cr, 1400, "#8DB28C")
        faixa(cr, 1500, "#E0CDA4"); [circ(cr, -200 + (i * 173) % 1500, 1560 + (i * 97) % 330, 6, H("#C7B083"), stroke=False) for i in range(26)]
        cr.new_path()                                                            # a noite escurece so o chao e os morros (sem faixa no ceu)
        for ex, ey, rx, ry in ((100, 1340, 640, 210), (980, 1360, 620, 230)): cr.new_sub_path(); cr.save(); cr.translate(ex, ey); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.2832); cr.restore()
        cr.rectangle(-320, 1400, 1740, 1200); cr.set_source_rgba(.08, .08, .30, .45 * (1 - n)); cr.fill()
        if cresce:                                                               # as arvores escurecem inteiras, tambem a copa que passa do morro
            g = max(.10, min(1, (t - cresce[0]) / (cresce[1] - cresce[0]))); cr.push_group(); arvore(cr, 905, 1452, .95 * g, "#6BA583"); arvore(cr, 215, 1500, 1.55 * g * (1 + .06 * sen(t * 40) * (1 - g)), "#5F9A78"); q_ = cr.pop_group(); cr.set_source(q_); cr.paint(); cr.set_source_rgba(.08, .08, .30, .45 * (1 - n)); cr.mask(q_)
    return f


# ---------------------------------------------------------------- casa do Jorge, irmaos, fusca
def quintal_jorge(cr, t, d):
    ceu_(cr, "#F6A56A", "#FFE1A8"); circ(cr, 860, 420, 130, H("#FFF0B8"), stroke=False, alfa=.9); casa(cr, -60, 1500, 560, 760, "#7FBF9A", "#8A4A50", "#C95F4A", num=27, luz="#FFE9A8")
    for x, s in ((640, .8), (960, 1.0)): arvore(cr, x, 1500, s, "#7FA85A")
    faixa(cr, 1490, "#C98F6A")
    for i in range(3):
        x = 560 + i * 170; poly(cr, [(x - 50, 1490), (x + 50, 1490), (x + 38, 1570), (x - 38, 1570)], H("#B5583C"), lw=6); [circ(cr, x + q, 1450 - 14 * (q == 0), 28, H(("#F2879B", "#F2C230", "#E2553F")[(i + q // 20) % 3]), lw=5) for q in (-30, 0, 30)]


def portao(cr, t, d, abre=0.0, cor="#2F4F5C"):
    """portao de ferro na frente de tudo."""
    c = H(cor)
    for l in (-1, 1):
        cr.save(); cr.translate(540 + l * 560, 0); cr.scale((1 - .8 * abre) * -l, 1)
        for i in range(6): x = 40 + i * 98; linha(cr, [(x, 900 - 60 * sen(i / 5 * 1.57)), (x, 1960)], B.LINHA, 38); linha(cr, [(x, 900 - 60 * sen(i / 5 * 1.57)), (x, 1960)], c, 24); circ(cr, x, 880 - 60 * sen(i / 5 * 1.57), 22, H("#F2C230"), lw=6)
        for y in (1080, 1760): rrect(cr, 0, y, 556, 34, 6, c, lw=7)
        cr.restore()


def gemeas(cr, t, d, fecha=0.0, dentro=None, bate=None):
    """casas gemeas (27 e 29) com um muro no meio; a placa da rua diz AMIZADE e entorta quando as janelas batem (bate = segundo)."""
    ceu_(cr, "#EE9F6E", "#FBE3B8"); circ(cr, 540, 600, 190, H("#FFE9A8"), stroke=False, alfa=.45); circ(cr, 540, 600, 140, H("#FFF0BE"), stroke=False, alfa=.95); nuvens(330, 3)(cr, t, d)
    for l, c, te in ((-1, "#7FBF9A", "#2B6B4A"), (1, "#F2A868", "#A8502E")):
        cr.save(); cr.translate(540, 0); cr.scale(l, 1); x = 70
        for i in range(4): k = (t * .55 + i / 4) % 1; circ(cr, 392 + 150 * k, 500 - 210 * k, 20 + 34 * k, (1, 1, 1), stroke=False, alfa=.55 * (1 - k))              # ate a fumaca vai um pra cada lado
        rrect(cr, 352, 520, 80, 130, 4, H("#B5583C"), lw=8); rrect(cr, 338, 500, 108, 34, 6, H("#D58468"), lw=8)
        rrect(cr, x, 760, 520, 760, 2, H(c), lw=8); rrect(cr, x, 1452, 520, 68, 2, esc(H(c), .2), lw=6)
        for q, r in ((300, 836), (30, 1300), (240, 1360), (330, 880), (56, 1246)): linha(cr, [(x + q, r), (x + q + 44, r)], esc(H(c), .16), 7)
        poly(cr, [(x - 30, 766), (x + 90, 600), (x + 450, 600), (x + 560, 766)], H(te), lw=8)
        for i in range(1, 4): f = i / 4; linha(cr, [(x - 30 + 120 * (1 - f), 600 + 166 * f), (x + 560 - 110 * (1 - f), 600 + 166 * f)], esc(H(te), .28), 6)
        for j in range(4):
            for i in range(7): X = x + 70 + i * 62 + 31 * (j % 2) - 12 * j; linha(cr, [(X, 606 + 41 * j), (X - 3, 636 + 41 * j)], esc(H(te), .28), 5)
        porta(cr, x + 300, 1150, 150, 366, te); rrect(cr, x + 284, 1514, 182, 22, 8, H("#E9D3BE"), lw=6)
        wx, wy, ww, wh = x + 60, 900, 230, 270; rrect(cr, wx - 14, wy - 14, ww + 28, wh + 28, 8, (1, 1, 1), lw=7); cr.save(); cr.rectangle(wx, wy, ww, wh); cr.clip(); cr.set_source_rgb(*H("#4A3550")); cr.paint()
        cr.restore(); cr.restore()
        if dentro: cr.save(); cr.rectangle(540 + (wx if l > 0 else -wx - ww), wy, ww, wh); cr.clip(); dentro(cr, t, l, 540 + l * (wx + ww / 2), wy + wh); cr.restore()
        cr.save(); cr.translate(540, 0); cr.scale(l, 1)
        for q in (0, 1):
            w_ = ww / 2 * max(.12, fecha); X = wx if not q else wx + ww - w_; rrect(cr, X, wy, w_, wh, 4, H(te), lw=6)
            if fecha > .5: [linha(cr, [(X + 14, wy + 30 + j * 34), (X + w_ - 14, wy + 30 + j * 34)], esc(H(te), .3), 7) for j in range(7)]
        cr.new_path(); cr.rectangle(wx, wy, ww, wh); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
        for i in range(5):                                                       # jardineira na janela, igualzinha nas duas casas
            fx = wx + 30 + i * 43; b = 3 * sen(t * 3 + i); linha(cr, [(fx, 1212), (fx + b, 1192)], H("#3E8E6B"), 9); circ(cr, fx + b, 1184, 17, H(("#E2553F", "#F2C230", "#F08BA8")[i % 3]), lw=6); circ(cr, fx + b, 1184, 6, H("#FFF6DC"), stroke=False)
        rrect(cr, wx - 6, 1204, ww + 12, 46, 8, H("#9A6A44"), lw=7); cr.restore()
        nx = 540 + l * 445; rrect(cr, nx - 42, 1062, 84, 56, 10, H("#FFF6DC"), lw=7); texto(cr, "27" if l < 0 else "29", nx, 1106, 46, B.LINHA)
        for q, r in ((118, 40), (164, 54), (214, 42)): circ(cr, 540 + l * (q + 120), 1520 - r * .5, r, H("#5FA36A"), lw=7)
    faixa(cr, 1516, "#E9D0A8"); [linha(cr, [(x, 1520), (x - (540 - x) * .10, 1606)], esc(H("#E9D0A8"), .16), 5) for x in range(-180, 1300, 180)]
    faixa(cr, 1606, "#CDB08E"); faixa(cr, 1636, "#A98476")
    for i in range(12): pegada(cr, -60 + i * 100, 1700 + 26 * (i % 2), -1.57, .9, "#7C5C5A", .8)
    for i in range(7): rrect(cr, -140 + i * 220, 1822, 120, 20, 8, H("#F3E2C2"), stroke=False, alfa=.8)
    for j in range(12):
        for i in range(2): rrect(cr, 490 + i * 52 - 18 * (j % 2), 850 + j * 58, 62, 54, 5, H("#B5583C" if (i + j) % 3 else "#C9705A"), lw=5)
    for i in range(3): poly(cr, [(486 + i * 36, 850), (500 + i * 36, 806), (516 + i * 36, 850)], H("#BFE6E0"), lw=4)
    carro_coberto(cr, 236, 1924, 1.0)
    u = t - bate if bate and t > bate else 0; a = .17 * (1 - math.exp(-u * 7) * math.cos(u * 24)) if u else 0
    rrect(cr, 530, 1180, 20, 480, 6, H("#8E97A8"), lw=7); ellipse(cr, 540, 1662, 44, 13, esc(H("#A98476"), .2), stroke=False)
    cr.save(); cr.translate(0, -62); cr.translate(411, 1262); cr.rotate(a); cr.translate(-411, -1262); rrect(cr, 394, 1222, 292, 138, 16, H("#2F6DB5"), lw=10); cr.new_path(); B.rrect_path(cr, 407, 1235, 266, 112, 10); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
    texto(cr, "RUA DA", 540, 1273, 31, (1, 1, 1)); texto(cr, "AMIZADE", 540, 1329, 52, (1, 1, 1)); [circ(cr, q, 1262, 6, H("#C9CED8"), lw=3) for q in ((411, 669) if not u else (411,))]; cr.restore()


def jantar(cr, t, d):
    """tela dividida: os dois jantam sozinhos, iguaizinhos, na mesma hora."""
    for l, c, m in ((0, "#6FAE8E", "#2B6B4A"), (1, "#E89A62", "#A8502E")):
        cr.save(); cr.rectangle(l * 540, -300, 540, 2600); cr.clip(); x = l * 540; cr.set_source_rgb(*H(c)); cr.paint()
        for i in range(4): rrect(cr, x + i * 140, -300, 70, 1800, 0, cla(H(c), .12), stroke=False)
        poly(cr, [(x + 180, 330), (x + 360, 330), (x + 420, 470), (x + 120, 470)], H("#F2C230"), lw=7); linha(cr, [(x + 270, -50), (x + 270, 330)], B.LINHA, 7); poly(cr, [(x + 120, 470), (x + 420, 470), (x + 620, 1500), (x - 80, 1500)], (1, .95, .7), stroke=False, alfa=.22); cr.restore()


def mesa(cr, x, cor, t):
    rrect(cr, x - 240, 1370, 480, 800, 10, H(cor), lw=8)
    for i in range(6):
        for j in range(5): (i + j) % 2 and rrect(cr, x - 236 + i * 79, 1374 + j * 79, 79, 79, 0, (1, 1, 1), stroke=False, alfa=.55)
    ellipse(cr, x, 1380, 116, 30, (1, 1, 1), lw=7); ellipse(cr, x, 1374, 86, 18, H("#E8A04C"), lw=4)
    for i in range(3): k = (t * .7 + i / 3) % 1; circ(cr, x - 40 + i * 40 + 10 * sen(t * 3 + i), 1340 - 150 * k, 10 + 14 * k, (1, 1, 1), stroke=False, alfa=.5 * (1 - k))
    rrect(cr, x + 150, 1290, 44, 86, 8, H("#BFE6F7"), lw=6)


def oficina_fria(cr, t, d):
    ceu_(cr, "#5E6B8C", "#8797B4")
    for i in range(8): rrect(cr, -300 + i * 220, 0, 110, 1500, 0, H("#6A789B"), stroke=False)
    rrect(cr, 90, 420, 900, 330, 14, H("#B98A5E"), lw=8)
    for i in range(6): x = 180 + i * 145; linha(cr, [(x, 500), (x, 660)], B.LINHA, 34); linha(cr, [(x, 500), (x, 660)], H(("#C9CED8", "#E2553F")[i % 2]), 20); circ(cr, x, 490, 34, H("#C9CED8"), lw=7); circ(cr, x, 474, 15, H("#B98A5E"), lw=5)
    faixa(cr, 1480, "#4B5470"); ellipse(cr, 560, 1740, 420, 40, (.08, .08, .16), stroke=False, alfa=.35)


def oficina(cr, t, d):
    """a garagem do pai deles em 1986: tijolo, sol da janela, ferramentas, lata de tinta e pneu."""
    ceu_(cr, "#E9A877", "#D98C5C")
    for j in range(26):
        for i in range(12):
            if (i * 5 + j * 3) % 7 < 3: rrect(cr, -290 + i * 150 + 75 * (j % 2), 200 + j * 50, 142, 43, 6, H(("#DB9161", "#F0B98A", "#D08253")[(i + j) % 3]), lw=4)
    cr.save(); cr.translate(0, 46)
    janela(cr, 60, 440, 280, 330, luz="#FFF3B8", mold="#8A5A3A")
    poly(cr, [(84, 470), (320, 470), (980, 1500), (420, 1500)], (1, .93, .62), stroke=False, alfa=.28)
    rrect(cr, 396, 452, 250, 300, 8, H("#FFF6E2"), lw=7); rrect(cr, 396, 452, 250, 84, 8, H("#D9493C"), lw=7); texto(cr, "1986", 521, 516, 74, (1, 1, 1)); [circ(cr, 440 + 54 * (k % 4), 580 + 48 * (k // 4), 12, H("#D9493C" if k == 6 else "#B99A7C"), stroke=False) for k in range(12)]; [circ(cr, x, 452, 9, H("#8A5A3A"), lw=5) for x in (440, 602)]
    rrect(cr, 700, 430, 330, 340, 12, H("#8F5B38"), lw=8); a = .06 * sen(B.K.get("tg", t) * 5)
    for i, x in enumerate((752, 818, 884)): cr.save(); cr.translate(x, 470); cr.rotate(a * (1 if i % 2 else -1)); linha(cr, [(0, 30), (0, 220)], B.LINHA, 32); linha(cr, [(0, 30), (0, 220)], H(("#D5DAE2", "#E2553F", "#4F8FD0")[i]), 19); circ(cr, 0, 26, 30, H("#D5DAE2"), lw=6); circ(cr, 0, 10, 13, H("#8F5B38"), lw=5); cr.restore()
    cr.save(); cr.translate(966, 470); cr.rotate(-a); rrect(cr, -11, 40, 22, 210, 6, H("#E0A85C"), lw=6); rrect(cr, -46, 6, 92, 52, 10, H("#6E7484"), lw=6); cr.restore()
    rrect(cr, 30, 926, 1020, 26, 6, H("#8F5B38"), lw=7)
    for i in range(9): x = 60 + i * 112; h = (92, 70, 104)[i % 3]; rrect(cr, x, 926 - h, 82, h, 8, H(("#4F9AC9", "#F2C230", "#E2553F", "#6BB36B", "#F6E2C0")[i % 5]), lw=6); rrect(cr, x + 8, 926 - h * .66, 66, h * .34, 4, H("#FFF6E2"), lw=4)
    cr.restore()
    faixa(cr, 1480, "#C98B58"); [linha(cr, [(-300, y), (1400, y)], H("#B5774A"), 6) for y in (1560, 1660, 1790)]
    for x, n in ((-6, 3), (1086, 2)):
        for k in range(n): rrect(cr, x - 130, 1500 - 74 * (k + 1), 260, 70, 34, H("#4A3B44"), lw=7); [linha(cr, [(x - 96 + q * 38, 1500 - 74 * (k + 1) + 12), (x - 84 + q * 38, 1500 - 74 * k - 16)], H("#6B5A64"), 6) for q in range(6)]
    ellipse(cr, 540, 1722, 520, 46, (.25, .10, .10), stroke=False, alfa=.28)
    ellipse(cr, 560, 2060, 250, 40, H("#5A3A44"), stroke=False, alfa=.55); ellipse(cr, 480, 2050, 90, 12, H("#8A6A84"), stroke=False, alfa=.7)
    rrect(cr, 20, 1950, 330, 150, 14, H("#D9493C"), lw=9); rrect(cr, 20, 1950, 330, 40, 10, H("#B8382F"), lw=7); cr.new_path(); cr.arc(185, 1950, 84, 3.1416, 6.2832); cr.set_source_rgb(*B.LINHA); cr.set_line_width(24); cr.stroke_preserve(); cr.set_source_rgb(*H("#D5DAE2")); cr.set_line_width(11); cr.stroke(); rrect(cr, 160, 1976, 50, 40, 6, H("#F2C230"), lw=6)
    cr.save(); cr.translate(820, 2050); cr.rotate(.35); linha(cr, [(-120, 0), (120, 0)], B.LINHA, 36); linha(cr, [(-120, 0), (120, 0)], H("#D5DAE2"), 21); circ(cr, 128, 0, 38, H("#D5DAE2"), lw=8); circ(cr, 146, 0, 17, H("#C98B58"), lw=5); cr.restore()
    for x, y, r in ((700, 1880, .3), (420, 1900, -.6), (940, 1900, 1.2)): cr.save(); cr.translate(x, y); cr.rotate(r); rrect(cr, -26, -7, 44, 14, 3, H("#AEB6C4"), lw=5); rrect(cr, 14, -16, 16, 32, 4, H("#AEB6C4"), lw=5); cr.restore()


def meio_fusca(cr, t, lado, cor="#4FA3E3", curativo=False):
    """fusca serrado no meio. lado -1 = traseira, 1 = frente, 0 = remendado."""
    z = [(0, -260), (12, -230), (-10, -200), (12, -170), (-10, -140), (12, -110), (-10, -80), (12, -50), (0, 30)]
    cr.save()
    if lado: cr.new_path(); cr.move_to(lado * 400, -260); [cr.line_to(*p) for p in z]; cr.line_to(lado * 400, 30); cr.close_path(); cr.clip()
    desenha_fusca(cr, t, cor, None, 0)
    cr.restore()
    if lado: cr.new_path(); [cr.line_to(x, y) for x, y in z[1:-1] if -246 <= y <= -36]; cr.set_source_rgb(1, 1, 1); cr.set_line_width(14); cr.stroke_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke()
    if curativo:
        cr.new_path(); [cr.line_to(x, y) for x, y in z[1:-1] if -200 <= y <= -36]; cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke()
        for y, r in ((-122, .5), (-74, -.4)): cr.save(); cr.translate(0, y); cr.rotate(r); rrect(cr, -48, -14, 96, 28, 14, H("#F6D2A8"), lw=5); rrect(cr, -15, -12, 30, 24, 3, H("#FBE8CF"), stroke=False); cr.restore()


def corredor(abre):
    """corredor escuro; a porta abre e o por do sol entra. abre(t) 0..1"""
    def f(cr, t, d):
        k = abre(t); ceu_(cr, "#2B1E3F", "#3A2850"); [rrect(cr, -300 + i * 200, 0, 100, 1500, 0, H("#33244A"), stroke=False) for i in range(9)]; faixa(cr, 1500, "#21162F")
        rrect(cr, 270, 560, 540, 950, 10, H("#6A4A3A"), lw=9); cr.save(); cr.rectangle(300, 590, 480, 920); cr.clip(); cr.save(); cr.translate(0, 60); g = cairo.LinearGradient(0, 560, 0, 1450); g.add_color_stop_rgb(0, *H("#F2708A")); g.add_color_stop_rgb(1, *H("#FFD98A")); cr.set_source(g); cr.paint(); circ(cr, 540, 1080, 170, H("#FFF3C0"), stroke=False); ellipse(cr, 330, 1430, 330, 110, H("#A8506A"), stroke=False); ellipse(cr, 800, 1430, 330, 130, H("#8A3E62"), stroke=False); cr.restore(); cr.restore()
        w = 480 * (1 - k); w > 12 and (rrect(cr, 300, 590, w, 920, 6, H("#3F6B56"), lw=8), w > 200 and circ(cr, 300 + w - 50, 1060, 16, H("#F2C230"), lw=5))
        cr.set_source_rgba(1, .80, .45, .34 * k); cr.new_path(); cr.move_to(300 + w, 1510); cr.line_to(780, 1510); cr.line_to(1150, 1960); cr.line_to(-70 + w * 1.5, 1960); cr.close_path(); cr.fill()
        rrect(cr, 60, 760, 26, 760, 8, H("#8A5238"), lw=7); [circ(cr, 73, y, 17, H("#8A5238"), lw=6) for y in (750, 830)]; poly(cr, [(20, 800), (130, 800), (150, 860), (0, 860)], H("#5A4A3A"), lw=7)
    return f


def morro(cr, t, d):
    """fim da rua: sol gigante atras do morro."""
    ceu_(cr, "#3E2A6B", "#FF8A5C", 1250); b = B.K.get("tg", t)
    for i, r in enumerate((520, 430, 345)): circ(cr, 540, 1040, r, H(("#F2645A", "#FF9A5A", "#FFD98A")[i]), stroke=False, alfa=(.5, .7, 1)[i])
    for i in range(3): rrect(cr, -200 + (i * 460 + b * 24) % 1500, 420 + i * 120, 330, 30, 15, H("#FFB48A"), stroke=False, alfa=.6)
    cr.new_path(); cr.move_to(-300, 1480); cr.curve_to(200, 1330, 880, 1330, 1380, 1480); cr.line_to(1380, 2200); cr.line_to(-300, 2200); cr.close_path(); B.fill_stroke(cr, H("#4A2A5E"), lw=8)
    for x, y, s in ((-40, 1420, 1.1), (1040, 1425, .95)): cr.push_group(); casa(cr, x - 130, y + 40, 260 * s, 380 * s, "#4A2A5E", "#4A2A5E", "#4A2A5E"); g = cr.pop_group(); cr.set_source_rgb(*H("#2F1B47")); cr.mask(g); janela(cr, x + 20, y - 210, 60, 70, luz="#FFD98A", mold="#2F1B47")


def aereo(cr, t, d):
    """a rua vista de cima."""
    cr.set_source_rgb(*H("#B7A0A8")); cr.paint(); b = B.K.get("tg", t)
    for l in (0, 1):
        for i in range(6):
            y = -120 + i * 350; x = -140 if not l else 830; c = H((("#C75B5B", "#D88A45", "#6C8FB8"), ("#7A5CA8", "#4F9A78", "#C75B5B"))[l][i % 3]); rrect(cr, x, y, 390, 320, 6, c, lw=8); linha(cr, [(x + 195, y), (x + 195, y + 320)], B.LINHA, 7)
            for q in range(1, 6): linha(cr, [(x + 8, y + q * 53), (x + 382, y + q * 53)], esc(c, .22), 5)
            cx = 290 if not l else 790; circ(cr, cx, y + 335, 52, H("#6DB56B"), lw=6); circ(cr, cx - 14, y + 320, 18, H("#93CF8E"), stroke=False)
    rrect(cr, 350, -100, 380, 2200, 0, H("#D9C4BC"), lw=7)
    for i in range(9): rrect(cr, 531, -60 + i * 240, 18, 120, 6, (1, 1, 1), stroke=False, alfa=.7)


def de_cima(cr, x, y, cam, t, olha=-1, s=1.0, careca=True, cab="#4A3226", pele="#EDBB97", anda=True):
    """pessoa vista de cima. olha = -1 nariz pra cima da tela, 1 pra baixo."""
    q = sen(t * 11) if anda else 0; cr.save(); cr.translate(x, y); cr.scale(s, s * olha); ellipse(cr, 14, -10 * olha, 100, 66, (.1, .06, .2), stroke=False, alfa=.22)
    for l in (-1, 1): ellipse(cr, l * 34, l * q * 46 + 10, 24, 40, H("#3E2C22"), lw=6); circ(cr, l * 92, -l * q * 34 + 14, 22, H(pele), lw=6)
    ellipse(cr, 0, 0, 98, 52, H(cam), lw=8); circ(cr, 0, 10, 60, H(pele), lw=8); circ(cr, 0, 66, 13, H(pele), lw=6)
    if careca: [circ(cr, l * 56, 0, 20, (.97, .95, .92), lw=6) for l in (-1, 1)]; ellipse(cr, 0, -46, 44, 17, (.97, .95, .92), lw=6); ellipse(cr, -16, 0, 16, 11, (1, 1, 1), stroke=False, alfa=.6)
    else: circ(cr, 0, 2, 58, H(cab), lw=8)
    cr.restore()


def calcada(cr, t, d, c="#7A6A86", f="#D9C4BC"):
    """chao de pedra portuguesa visto de cima."""
    cr.set_source_rgb(*H(f)); cr.paint()
    for j in range(-1, 14):
        cr.new_path(); pts = [(-60 + i * 12, j * 170 + 52 * sen(i * .155)) for i in range(104)]
        for i, (x, y) in enumerate(pts): (cr.move_to if i == 0 else cr.line_to)(x, y)
        for x, y in pts[::-1]: cr.line_to(x, y + 78)
        cr.close_path(); B.fill_stroke(cr, H(c), lw=6)


def gato(cr, t, modo="dorme", c="#F2A03D"):
    """gato laranja, base dos pes em y=76. modo: dorme (bolinha, rabo na frente), susto (costas em arco, pelo em pe) ou corre (esticado, indo para a esquerda)."""
    c = H(c); es, cl = esc(c, .24), H("#FFE3B8")
    def pata(x0, y0, x1, y1, w=40, cor=c): B._tubo(cr, [(x0, y0), (x1, y1)], w, cor); rrect(cr, x1 - w * .72, y1 - 6, w * 1.35, 26, 13, cl, lw=6)
    def rabo(pts, w):
        for lw_, co in ((w + 17, B.LINHA), (w, c)): cr.new_path(); cr.move_to(*pts[0]); cr.curve_to(*pts[1], *pts[2], *pts[3]); cr.set_source_rgb(*co); cr.set_line_width(lw_); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    def cabeca(x, y, r, susto):
        cr.save(); cr.translate(x, y); cr.rotate(r)
        for l in (-1, 1):
            o = 14 if susto else 0; poly(cr, [(l * 98, -26 + o), (l * (104 + o), -128 + 2 * o), (l * 26, -84)], c, lw=9); poly(cr, [(l * 82, -50 + o), (l * (90 + o * .7), -100 + 2 * o), (l * 46, -80)], H("#F7B7A0"), stroke=False)
        ellipse(cr, 0, 0, 114, 94, c, lw=9); [linha(cr, [(q, -88), (q * .8, -52)], es, 13) for q in (-30, 0, 30)]
        ellipse(cr, 0, 40, 52, 36, cl, stroke=False)
        for l in (-1, 1):
            if not susto: cr.new_path(); cr.arc(l * 48, -12, 24, .3, 2.84); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke()
            else: circ(cr, l * 48, -10, 36, H("#E4F58A"), lw=8); ellipse(cr, l * 48, -10, 8, 25, B.LINHA, stroke=False); circ(cr, l * 48 - 12, -22, 7, (1, 1, 1), stroke=False)
            for j in (-1, 1): linha(cr, [(l * 72, 34 + j * 9), (l * 150, 26 + j * 22 - (14 if susto else 0))], B.LINHA, 5)
        poly(cr, [(-13, 18), (13, 18), (0, 32)], H("#E5745F"), lw=5)
        if susto: ellipse(cr, 0, 58, 25, 20, H("#7A1E2C"), lw=7); [poly(cr, [(l * 15 - 6, 42), (l * 15 + 6, 42), (l * 15, 56)], (1, 1, 1), stroke=False) for l in (-1, 1)]
        else: [(cr.new_path(), cr.arc(l * 13, 32, 13, .1, 3.04), cr.set_source_rgb(*B.LINHA), cr.set_line_width(6), cr.stroke()) for l in (-1, 1)]
        cr.restore()
    if modo == "dorme":
        k = 1 + .035 * sen(t * 4.6); cr.save(); cr.translate(0, 76); cr.scale(1, k); cr.translate(0, -76)
        cr.new_path(); cr.move_to(-150, 74); cr.curve_to(-214, 40, -196, -92, -70, -128); cr.curve_to(40, -158, 196, -120, 226, -10); cr.curve_to(242, 50, 200, 76, 150, 76); cr.close_path(); B.fill_stroke(cr, c, lw=9)
        for i in range(4): x = 10 + i * 48; cr.new_path(); cr.move_to(x, -136 + i * i * 6); cr.curve_to(x + 20, -112 + i * i * 6, x + 26, -88 + i * i * 6, x + 18, -62 + i * i * 7); cr.set_source_rgb(*es); cr.set_line_width(15); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        cr.new_path(); cr.move_to(96, 70); cr.curve_to(80, -8, 170, -34, 206, 24); cr.set_source_rgb(*es); cr.set_line_width(7); cr.stroke(); cr.restore()                      # coxa
        rabo([(206, 44), (250, 96), (120, 92), (10, 66)], 40); circ(cr, 8, 66, 17, cl, stroke=False)
        for x in (-196, -92): rrect(cr, x, 44, 82, 36, 18, cl, lw=7)
        cabeca(-128, -22 + 3 * sen(t * 4.6), -.06, False)
    elif modo == "susto":
        for x0, x1 in ((-78, -92), (152, 168)): pata(x0, -40, x1, 62, 38, es)
        rabo([(166, -70), (262, -110), (214, -250), (262, -352)], 58); [(cr.save(), cr.translate(x, y), cr.rotate(r), poly(cr, [(-18, 0), (0, -40), (18, 0)], c, lw=7), rrect(cr, -17, -2, 34, 16, 3, c, stroke=False), cr.restore()) for x, y, r in ((262, -150, 1.5), (262, -230, 1.5), (208, -200, -1.5), (212, -282, -1.4))]
        cr.new_path(); cr.move_to(-158, -14); cr.curve_to(-186, -140, -96, -238, 6, -238); cr.curve_to(112, -238, 200, -130, 184, -8); cr.curve_to(150, -26, 110, -80, 14, -84); cr.curve_to(-60, -80, -86, -44, -104, -6); cr.close_path(); B.fill_stroke(cr, c, lw=9)
        for u in (.16, .30, .44, .58, .72, .86):                               # pelo em pe em cima do arco
            q = 1 - u; x = q ** 3 * -158 + 3 * q * q * u * -150 + 3 * q * u * u * 120 + u ** 3 * 184; a = (u - .5) * 2.5; y = -236 + 212 * abs(2 * u - 1) ** 2.4
            cr.save(); cr.translate(x, y + 14); cr.rotate(a); cr.new_path(); cr.move_to(-24, 0); cr.line_to(0, -62); cr.line_to(24, 0); B.fill_stroke(cr, c, lw=8); rrect(cr, -23, -4, 46, 26, 4, c, stroke=False); cr.restore()
        for i in range(3): linha(cr, [(40 + i * 38, -206 + i * 20), (34 + i * 36, -140 + i * 24)], es, 14)
        for x0, x1 in ((-128, -140), (112, 104)): pata(x0, -30, x1, 62, 40)
        cabeca(-150, -140, -.05, True)
    else:
        g = sen(t * 44)
        for x0, a in ((-120, 1), (120, -1)): pata(x0, -40, x0 - 40 - 90 * g * a, 46, 36, es)
        rabo([(170, -70), (260, -80), (300, -140), (390, -120)], 38)
        cr.new_path(); cr.move_to(-190, -60); cr.curve_to(-170, -130, 120, -140, 190, -90); cr.curve_to(226, -50, 170, -6, 110, -14); cr.curve_to(20, -28, -90, -8, -150, -10); cr.curve_to(-190, -14, -200, -34, -190, -60); B.fill_stroke(cr, c, lw=9)
        for i in range(3): linha(cr, [(20 + i * 46, -118), (10 + i * 46, -74)], es, 14)
        for x0, a in ((-150, -1), (150, 1)): pata(x0, -36, x0 - 30 - 100 * g * a, 50, 38)
        cabeca(-236, -104, -.10, True)


def frente27(cr, t, d, abre=1.0):
    """a frente da casa verde do seu Jorge: porta 27 aberta e a caixa de correio com o nome dele."""
    ceu_(cr, "#8FD0EC", "#E8F6F4"); nuvens(190, 2)(cr, t, d); c = H("#A9D9B8")
    rrect(cr, -320, 520, 1740, 1020, 2, c, lw=8); [linha(cr, [(-320, y), (1420, y)], esc(c, .13), 5) for y in range(600, 1440, 84)]; rrect(cr, -320, 1440, 1740, 100, 2, esc(c, .22), lw=6)
    poly(cr, [(-360, 530), (-300, 350), (1400, 350), (1460, 530)], H("#3E8E6B"), lw=8); [linha(cr, [(-350, y), (1450, y)], esc(H("#3E8E6B"), .22), 6) for y in (410, 470)]
    x, y, w, h = 90, 800, 320, 730; rrect(cr, x - 22, y - 22, w + 44, h + 22, 10, (1, 1, 1), lw=8); rrect(cr, x, y, w, h, 4, H("#5B4660"), lw=7); X._grad(cr, x + w / 2, y + 360, 20, 330, (1, .86, .55), .55, 0) if False else None
    rrect(cr, x + 14, y + 14, w - 28, h - 20, 2, H("#F6D79A"), stroke=False); rrect(cr, x + 90, y + 120, 130, 150, 6, H("#C98A55"), lw=6); rrect(cr, x + 104, y + 134, 102, 122, 4, H("#CFEAF5"), lw=5); rrect(cr, x + 40, y + 560, 240, 160, 6, H("#C97A5A"), lw=6)
    q = 1 - .82 * abre; poly(cr, [(x, y), (x + w * q, y + 26 * abre), (x + w * q, y + h + 10 * abre), (x, y + h)], H("#D9614C"), lw=8); circ(cr, x + w * q - 14, y + h * .52, 11, H("#F7C948"), lw=5)
    rrect(cr, x + w / 2 - 52, y - 96, 104, 62, 10, H("#FFF6DC"), lw=6); texto(cr, "27", x + w / 2, y - 48, 50, B.LINHA)
    janela(cr, 600, 830, 340, 330, cort="#F2879B"); rrect(cr, 580, 1160, 380, 60, 8, H("#9A6A44"), lw=7)
    for i in range(6): b = 3 * sen(t * 3 + i); linha(cr, [(610 + i * 64, 1166), (610 + i * 64 + b, 1136)], H("#3E8E6B"), 9); circ(cr, 610 + i * 64 + b, 1124, 22, H(("#E2553F", "#F2C230", "#F08BA8")[i % 3]), lw=6); circ(cr, 610 + i * 64 + b, 1124, 8, H("#FFF6DC"), stroke=False)
    faixa(cr, 1530, "#EBDFCA"); faixa(cr, 1630, "#D9CAB4"); ellipse(cr, 640, 1735, 700, 44, esc(H("#D9CAB4"), .13), stroke=False); rrect(cr, 60, 1534, 380, 34, 8, H("#C9695A"), lw=6)
    for i in range(12): pegada(cr, 250 + i * 92, 1722 + 26 * (i % 2), -1.57, .9, "#A98B72", .75)


def correio(cr, x=900, y=1640):
    """caixa de correio com o nome do dono."""
    rrect(cr, x - 17, y - 420, 34, 420, 6, H("#9A6A44"), lw=8); ellipse(cr, x, y + 4, 60, 13, (.12, .05, .2), stroke=False, alfa=.22)
    cr.new_path(); cr.move_to(x - 170, y - 400); cr.line_to(x - 170, y - 520); cr.curve_to(x - 170, y - 620, x + 170, y - 620, x + 170, y - 520); cr.line_to(x + 170, y - 400); cr.close_path(); B.fill_stroke(cr, H("#2F6DB5"), lw=10)
    rrect(cr, x - 146, y - 536, 292, 118, 12, H("#FFFBEA"), lw=7); texto(cr, "SEU", x, y - 488, 40, H("#2F6DB5")); texto(cr, "JORGE", x, y - 430, 66, B.LINHA); rrect(cr, x + 170, y - 560, 16, 110, 4, H("#E2553F"), lw=6); rrect(cr, x + 170, y - 566, 66, 44, 4, H("#E2553F"), lw=6)


def frente_padaria(cr, t, d, dentro=None):
    """a padaria vista da calcada: placa em cima, toldo, vitrine e a porta aberta."""
    ceu_(cr, "#8FD0EC", "#E8F6F4"); c = H("#F2C08A"); rrect(cr, -320, 150, 1740, 1390, 2, c, lw=8)
    for j in range(16):
        for i in range(4): rrect(cr, (-290, 470, 40, 960)[(i + j) % 4] + 60 * (j % 3), 200 + j * 82, 96, 34, 4, esc(c, .09), stroke=False)
    rrect(cr, 130, 270, 820, 190, 30, H("#8A4A2E"), lw=11); rrect(cr, 152, 292, 776, 146, 20, H("#A85E3A"), lw=6); texto(cr, "PADARIA", 540, 412, 128, H("#FFE9B8"))
    x, y, w, h = 80, 800, 350, 730; rrect(cr, x - 24, y - 24, w + 48, h + 24, 10, H("#8A4A2E"), lw=9); rrect(cr, x, y, w, h, 2, H("#FBE3B0"), lw=7); cr.save(); cr.rectangle(x, y, w, h); cr.clip()
    for q in (150, 320): rrect(cr, x - 10, y + q, w + 20, 20, 2, H("#9A5B36"), lw=6); [rrect(cr, x + 24 + i * 46, y + q - 84, 26, 82, 13, H("#E0A050"), lw=5) for i in range(7)]
    if dentro: dentro(cr, t, x + w / 2, y + h)
    cr.restore(); poly(cr, [(x, y), (x - 96, y + 30), (x - 96, y + h + 34), (x, y + h)], H("#CFEAF5"), lw=9)
    rrect(cr, 560, 850, 440, 400, 12, H("#8A4A2E"), lw=9); rrect(cr, 584, 874, 392, 352, 6, H("#FFF1CF"), lw=6)
    for j, q in enumerate((1040, 1212)):
        for i in range(3): X_ = 650 + i * 130; (ellipse(cr, X_, q - 34, 56, 36, H("#D9924A"), lw=6), [linha(cr, [(X_ - 26 + z * 24, q - 52), (X_ - 14 + z * 24, q - 28)], H("#A8692E"), 6) for z in range(3)]) if (i + j) % 2 else (circ(cr, X_, q - 44, 44, H("#F2879B"), lw=6), circ(cr, X_, q - 44, 15, H("#FFF1CF"), lw=5))
        rrect(cr, 584, q, 392, 16, 2, H("#9A5B36"), lw=5)
    poly(cr, [(600, 1130), (840, 880), (900, 880), (600, 1196)], (1, 1, 1), stroke=False, alfa=.35); rrect(cr, 560, 1276, 440, 220, 8, esc(c, .16), lw=7)
    for i in range(12):                                                          # toldo listrado
        X_ = -180 + i * 124; q = H("#E2553F") if i % 2 else (1, 1, 1); cr.new_path(); cr.move_to(X_ + 20, 540); cr.line_to(X_ + 124, 540); cr.line_to(X_ + 124, 690); cr.curve_to(X_ + 124, 758, X_, 758, X_, 690); cr.close_path(); B.fill_stroke(cr, q, lw=7)
    rrect(cr, -320, 520, 1740, 30, 4, H("#8A4A2E"), lw=7); a = .5 * sen(t * 17) * math.exp(-t * 3); cr.save(); cr.translate(x + w + 60, 800); cr.rotate(a); linha(cr, [(0, -30), (0, 12)], B.LINHA, 6); cr.new_path(); cr.move_to(-32, 58); cr.curve_to(-22, 10, 22, 10, 32, 58); cr.close_path(); B.fill_stroke(cr, H("#F7C948"), lw=6); circ(cr, 0, 64, 9, B.LINHA, stroke=False); cr.restore()
    faixa(cr, 1530, "#EBDFCA"); faixa(cr, 1630, "#D9CAB4"); [linha(cr, [(q, 1534), (q - 26, 1626)], esc(H("#EBDFCA"), .16), 6) for q in range(-200, 1300, 190)]
    for i in range(12): pegada(cr, 120 + i * 92, 1722 + 26 * (i % 2), -1.57, .9, "#A98B72", .75)


def rua_funda(cr, t, d, V_=0.0):
    """a rua inteira vista de uma ponta: casas dos dois lados fugindo ate o sol, la no fim."""
    HZ = 1010; g = cairo.LinearGradient(0, 200, 0, HZ + 20); [g.add_color_stop_rgb(k, *H(c)) for k, c in ((0, "#54397E"), (.5, "#C4617E"), (.82, "#FF9A62"), (1, "#FFD98A"))]; cr.set_source(g); cr.rectangle(-400, -400, 1900, 2900); cr.fill()
    for r, c, a in ((330, "#FF9A5A", .5), (250, "#FFC36B", .75), (176, "#FFF0B8", 1)): circ(cr, 540, HZ - 40, r, H(c), stroke=False, alfa=a)
    q = lambda X_, Y_, z: (540 + X_ / z, HZ + Y_ / z)                               # X_ = lado, Y_ = altura (negativo = pra cima), z = distancia
    faixa(cr, HZ, "#8D6C86"); poly(cr, [q(-330, 700, .30), q(330, 700, .30), q(330, 700, 14), q(-330, 700, 14)], H("#A98492"), lw=7)
    for l in (-1, 1): poly(cr, [q(l * 330, 700, .30), q(l * 470, 700, .30), q(l * 470, 700, 14), q(l * 330, 700, 14)], H("#D3AFA0"), lw=7)
    zs = [.62 + .92 * i for i in range(11)]; cores = ("#7FA58E", "#D9955F", "#C9798A", "#8E7FB0", "#D9B25F", "#6F9FB5")
    for i in range(len(zs) - 2, -1, -1):
        for l in (-1, 1):
            z0, z1 = zs[i] + .05, zs[i + 1] - .02; c = H(cores[(i * 2 + (l > 0)) % 6]); X_ = l * 470; al = 1050 + 130 * ((i * 3 + (l > 0)) % 3); m = (z0 + z1) / 2
            poly(cr, [q(X_, 700, z1), q(X_ + l * 700, 700, z1), q(X_ + l * 700, 700 - al, z1), q(X_, 700 - al, z1)], esc(c, .30), lw=6)
            poly(cr, [q(X_, 700, z0), q(X_, 700, z1), q(X_, 700 - al, z1), q(X_, 700 - al, z0)], c, lw=max(3, 7 / z0)); poly(cr, [q(X_ - l * 40, 700 - al, z0), q(X_ - l * 40, 700 - al, z1), q(X_ + l * 160, 700 - al - 190, z1), q(X_ + l * 160, 700 - al - 190, z0)], esc(c, .42), lw=max(3, 7 / z0))
            f = lambda a: z0 + (z1 - z0) * a
            for a0, a1, y0, y1, cc in ((.12, .36, -190, 40, "#FFE29A"), (.60, .86, -190, 40, "#FFE29A"), (.14, .40, 230, 696, "#5B3A5B"), (.58, .84, 260, 480, "#FFE29A")): poly(cr, [q(X_, y0, f(a0)), q(X_, y0, f(a1)), q(X_, y1, f(a1)), q(X_, y1, f(a0))], H(cc), lw=max(2.5, 5 / z0))
    for i in range(16):                                                           # o caminho gasto no meio da rua
        z = .42 + i * .24; pegada(cr, *q((34 if i % 2 else -34) + 10, 700, z), 0, .95 / z, "#6B4A66", .75)


def asfalto(cr, t, d):
    """o meio da rua visto de cima: faixa amarela e as pegadas dos dois, vindo cada uma de um lado."""
    c = H("#8D7A98"); cr.set_source_rgb(*c); cr.paint()
    for i in range(70): circ(cr, (i * 263) % 1500 - 200, (i * 419) % 2300 - 200, 5 + i % 4, esc(c, .13 if i % 2 else -.0), stroke=False)
    for x in (-150, 960): rrect(cr, x, -300, 270, 2600, 4, H("#DCC6B8"), lw=9); [linha(cr, [(x, y), (x + 270, y)], H("#B99F95"), 6) for y in range(-200, 2200, 210)]
    for i in range(8): rrect(cr, 520, -230 + i * 310, 40, 190, 8, H("#F7C948"), lw=7)
    for i in range(7):
        s = 60 if i % 2 else -60; pegada(cr, 540 + s + 150, -60 + i * 105, 3.14, 1.7, "#5F4868", .7); pegada(cr, 540 + s - 150, 1980 - i * 105, 0, 1.7, "#5F4868", .7)


def feno(cr, x, y, r, rot):
    """bola de mato seco que o vento leva: lugar vazio."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); circ(cr, 0, 0, r, H("#C99A54"), lw=8)
    for i in range(9): a = i * .7; cr.new_path(); cr.arc(r * .34 * math.cos(a * 1.7), r * .34 * sen(a * 1.3), r * (.36 + .05 * (i % 4)), a, a + 3.6); cr.set_source_rgb(*H("#8A6230" if i % 2 else "#E8C487")); cr.set_line_width(6); cr.stroke()
    for i in range(8): a = i * .785; linha(cr, [(r * .96 * math.cos(a), r * .96 * sen(a)), (r * 1.2 * math.cos(a + .2), r * 1.2 * sen(a + .2))], B.LINHA, 6)
    cr.restore()
