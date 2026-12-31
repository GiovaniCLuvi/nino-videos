"""Cenarios e objetos feitos SO para 'Quem ganha mais cresce' (N61): a casa numero 12, a regua da parede, a caneca do pai, os dois empregos da mae.
Cada cenario e f(cr, t, d) e pinta a tela inteira (com folga de 300 px pros lados). Chao dos atores perto de y=1700. 1 metro na regua = 432 px."""
from palco import *
from cen70 import ceu_, faixa, janela, porta, casa, arvore, H
import cen70 as S70
ROXO, VERDE, LARANJA = "#7A4FB0", "#2E8B57", "#E2703A"                           # lapis de cada um na regua: mae, pai, Nino
CHAO = 1700


def G(cr, k=0): return None
def tg(t=0): return B.K.get("tg", t)


def piso(cr, y, a, b, w=180, h=130, n=7):
    """piso quadriculado visto de frente."""
    faixa(cr, y, a)
    for i in range(12):
        for j in range(n): (i + j) % 2 and rrect(cr, -320 + i * w, y + j * h, w, h, 0, H(b), stroke=False)
    linha(cr, [(-320, y), (1420, y)], B.LINHA, 7)


def tabuas(cr, y, cor, n=5, h=96):
    """assoalho de madeira."""
    faixa(cr, y, cor)
    for j in range(n):
        linha(cr, [(-320, y + (j + 1) * h), (1420, y + (j + 1) * h)], esc(H(cor), .20), 6)
        for i in range(5): x = -260 + i * 380 + 190 * (j % 2); linha(cr, [(x, y + j * h), (x, y + (j + 1) * h)], esc(H(cor), .20), 6)


def papel(cr, a, b, tipo="flor", y1=1470):
    """parede com papel: flor, listra ou bola."""
    rrect(cr, -320, -320, 1740, y1 + 320, 0, H(a), stroke=False)
    if tipo == "listra":
        for i in range(12): rrect(cr, -320 + i * 150, -320, 70, y1 + 320, 0, H(b), stroke=False)
        return
    for j in range(-2, 11):
        for i in range(-2, 9):
            x, y = i * 170 + 85 * (j % 2), j * 150 + 40
            if y > y1 - 60: continue
            if tipo == "flor":
                for q in range(5): circ(cr, x + 13 * math.cos(q * 1.2566), y + 13 * sen(q * 1.2566), 9, H(b), stroke=False)
                circ(cr, x, y, 7, cla(H(b), .5), stroke=False)
            else: circ(cr, x, y, 17, H(b), stroke=False)


def rodape(cr, y, cor="#FFF6E4"): rrect(cr, -320, y - 52, 1740, 58, 6, H(cor), lw=6)


def quadro(cr, x, y, w, h, cor="#FFF1D0", mold="#8A5238", des=None, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); rrect(cr, -w / 2, -h / 2, w, h, 8, H(mold), lw=7); rrect(cr, -w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 4, H(cor), lw=5)
    if des: cr.save(); cr.rectangle(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36); cr.clip(); des(cr); cr.restore()
    cr.restore()


def caneca(cr, x, y, s=1.0, rot=0.0, vira=False, cor="#E2553F", txt="PAI", pes=0.0, t=0.0):
    """a caneca do pai. (x, y) = meio do fundo. vira = de boca pra baixo (ele se esconde ai dentro). pes > 0: dois pezinhos andando embaixo."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if pes:
        for l in (-1, 1): a = max(0, sen(t * 22 + (l > 0) * 3.1416)); rrect(cr, l * 30 - 24, -20 - 14 * a, 52, 26, 12, H("#3C3A45"), lw=6)
        cr.translate(0, -16 - 7 * abs(sen(t * 22)))
    if vira: cr.scale(1, -1); cr.translate(0, 170)
    for w, c in ((34, B.LINHA), (19, H(cor))): cr.new_path(); cr.move_to(78, -140); cr.curve_to(160, -150, 160, -34, 78, -44); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); cr.move_to(-88, -170); cr.line_to(88, -170); cr.line_to(80, -16); cr.curve_to(78, 0, 60, 0, 50, 0); cr.line_to(-50, 0); cr.curve_to(-60, 0, -78, 0, -80, -16); cr.close_path(); B.fill_stroke(cr, H(cor), lw=9)
    if not vira: ellipse(cr, 0, -170, 88, 16, cla(H(cor), .25), lw=8)
    rrect(cr, -74, -150, 20, 118, 10, (1, 1, 1), stroke=False, alfa=.28)
    texto(cr, txt, 0, -62, 66, (1, 1, 1), contorno=B.LINHA, lw=12); cr.restore()


def moeda(cr, x, y, r=40, giro=0.0, txt="$"):
    e = max(.16, abs(math.cos(giro))); cr.save(); cr.translate(x, y); cr.scale(e, 1); circ(cr, 0, 0, r, H("#F2B632"), lw=max(5, r * .16)); circ(cr, 0, 0, r * .72, H("#FFD766"), lw=max(3, r * .09))
    if e > .4: texto(cr, txt, 0, r * .42, r * 1.15, H("#A8701A"))
    cr.restore()


def nota_(cr, x, y, s=1.0, rot=0.0, cor="#7CC98A", v="100"):
    """nota de dinheiro."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -110, -52, 220, 104, 10, H(cor), lw=8); rrect(cr, -94, -38, 188, 76, 6, cla(H(cor), .35), lw=4); circ(cr, 0, 0, 30, H(cor), lw=4); texto(cr, v, 0, 14, 40, esc(H(cor), .55)); cr.restore()


def lapis(cr, x, y, rot=0.0, s=1.0, cor="#F2A03D"):
    """lapis com a ponta em (x, y)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -17, -300, 34, 238, 8, H(cor), lw=8); rrect(cr, -17, -330, 34, 40, 8, H("#F2879B"), lw=8); poly(cr, [(-17, -62), (17, -62), (0, 0)], H("#F6D9A8"), lw=8); poly(cr, [(-6, -20), (6, -20), (0, 0)], B.LINHA, lw=3); cr.restore()


# ================================================================ a rua (casa 12, a do Nino, e a amarela)
def poste(cr, x, y, h=900):
    rrect(cr, x - 13, y - h, 26, h, 5, H("#8C6A52"), lw=6); rrect(cr, x - 92, y - h + 50, 184, 22, 5, H("#8C6A52"), lw=6); [rrect(cr, x + q - 9, y - h + 26, 18, 28, 5, H("#CFE3EE"), lw=5) for q in (-74, 0, 74)]


def casinha(cr, x, y, w, h, cor, telha, pt, num=None, luz=None, vaso=True, noite=False):
    """casa terrea de frente, telhado de barro; y = chao."""
    rrect(cr, x, y - h, w, h, 3, H(cor), lw=7); rrect(cr, x, y - 54, w, 54, 2, esc(H(cor), .22), lw=5)
    cr.new_path(); cr.move_to(x - 40, y - h + 10); cr.line_to(x + w * .14, y - h - 150); cr.line_to(x + w * .86, y - h - 150); cr.line_to(x + w + 40, y - h + 10); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H(telha), lw=7)
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    for j in range(4):
        for i in range(int(w / 44) + 4): cr.new_path(); cr.arc(x - 60 + i * 44 + 22 * (j % 2), y - h - 150 + j * 42, 22, 0, 3.1416); cr.set_source_rgb(*esc(H(telha), .25)); cr.set_line_width(5); cr.stroke()
    cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
    porta(cr, x + w * .12, y - 306, w * .25, 300, pt, num); janela(cr, x + w * .50, y - 300, w * .36, 170, luz=luz, cort="#F2879B" if not luz else None)
    if vaso:
        rrect(cr, x + w * .50, y - 122, w * .36, 34, 6, H("#B5683C"), lw=6)
        for i in range(5): circ(cr, x + w * .53 + i * w * .075, y - 132 - 8 * (i % 2), 17, H(("#E2553F", "#F7C948", "#F2879B")[i % 3]), lw=5)


def rua12(cr, t, d, tarde=False, noite=False, meio=None):
    """a rua do Nino: casas terreas, poste e fio (a mae gigante passa por tras dos telhados: meio(cr, t, d) desenha atras das casas)."""
    if noite: ceu_(cr, "#1E2A5E", "#4E5AA0"); circ(cr, 850, 300, 92, H("#FFF3C9"), lw=6); [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1500 - 200, 60 + (sen(i * 47.3) * 24634.6 % 1) * 700, 9 + 5 * (i % 3), H("#C9D3F5")) for i in range(26)]
    elif tarde: ceu_(cr, "#F2A35E", "#FFE3AE"); circ(cr, 860, 560, 130, H("#FFF0B8"), stroke=False)
    else: ceu_(cr, "#7FC9EE", "#E6F6F2"); circ(cr, 130, 250, 80, H("#FFE58A"), lw=6); nuvens(260, 3)(cr, t, d)
    for i, (x, h) in enumerate(((-260, 520), (-40, 640), (250, 560), (560, 690), (840, 540), (1090, 620))): rrect(cr, x, 1300 - h, 210, h, 4, H(("#A9C4E6", "#BBD0EC")[i % 2] if not noite else ("#3A478A", "#33407E")[i % 2]), stroke=False)     # predios longe
    if meio: meio(cr, t, d)
    lz = "#FFDF8A" if noite or tarde else None
    casinha(cr, -290, 1450, 420, 430, "#F2A0A8", "#B5583C", "#3E7FB8", 10, lz); casinha(cr, 200, 1450, 560, 470, "#FFD479", "#C9603C", "#2F8F7E", 12, lz); casinha(cr, 850, 1450, 460, 420, "#A6D8C4", "#9A5B4A", "#D9614C", 14, lz)
    poste(cr, 160, 1450, 1010); poste(cr, 806, 1450, 1010)
    faixa(cr, 1450, "#EADCC4" if not noite else "#7C84B8"); faixa(cr, 1560, "#CDBFA9" if not noite else "#5C6499")
    for i in range(9): linha(cr, [(-300 + i * 200, 1452), (-330 + i * 200, 1558)], esc(H("#EADCC4" if not noite else "#7C84B8"), .18), 5)
    for i in range(6): rrect(cr, -260 + i * 300, 1730, 170, 26, 8, H("#FFF6D8" if not noite else "#A9B0DD"), stroke=False)


def fios(t=0):
    """fios do poste, na frente da mae gigante."""
    def f(cr, t, d):
        for q in (-74, 0, 74):
            for x0, x1 in ((-480, 160), (160, 806), (806, 1450)): cr.new_path(); cr.move_to(x0 + q, 474); cr.curve_to(x0 + q + 200, 560, x1 + q - 200, 560, x1 + q, 474); cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke()
    return f


# ================================================================ a regua da parede: onde a familia se mede
def alt_y(m): return CHAO - 432 * m                                              # altura em metros -> y


def regua(marcas=(), cor="#F2C46D", flor="#EDB653", teto=False):
    """parede com a regua de madeira. marcas = [(metros, texto, cor, segundo em que aparece)]."""
    def f(cr, t, d):
        papel(cr, cor, flor, y1=1570); tabuas(cr, 1560, "#B5794A")
        quadro(cr, 900, 700, 230, 280, "#CFE6F8", des=lambda c: (circ(c, 0, 90, 90, H("#7DBB6A"), lw=5), circ(c, -40, -50, 34, H("#FFE58A"), lw=5)))
        quadro(cr, 930, 1050, 180, 160, "#FBD3DC", "#6B4A9A", des=lambda c: (estrela(c, 0, 0, 50, H("#F7C948")),))
        rrect(cr, 780, 1330, 420, 40, 10, H("#8A5238"), lw=8); rrect(cr, 810, 1370, 30, 190, 4, H("#8A5238"), lw=7); rrect(cr, 1130, 1370, 30, 190, 4, H("#8A5238"), lw=7)                                             # aparador com vaso
        rrect(cr, 880, 1230, 90, 100, 22, H("#4FA3E3"), lw=7); [(linha(cr, [(925, 1235), (925 + q * 50, 1130)], H("#3F8F5C"), 9), circ(cr, 925 + q * 54, 1120, 26, H("#E2553F"), lw=6)) for q in (-1, 0, 1)]
        rodape(cr, 1560)
        if teto: rrect(cr, -320, -320, 1740, 320 + alt_y(3.18), 4, H("#FFF6E4"), lw=9); rrect(cr, -320, alt_y(3.18) - 6, 1740, 40, 6, H("#E9D3A6"), lw=7)
        rrect(cr, 170, alt_y(3.10), 200, 1560 - alt_y(3.10), 12, H("#F9E9C2"), lw=9); rrect(cr, 184, alt_y(3.10) + 14, 26, 1530 - alt_y(3.10), 6, H("#E9C98A"), stroke=False)
        for i in range(4, 31):
            y = alt_y(i / 10); g = i % 5 == 0; linha(cr, [(178, y), (178 + (62 if g else 32), y)], B.LINHA, 8 if g else 5)
            if i % 10 == 0: texto(cr, f"{i // 10}m", 292, y + 18, 50, B.LINHA)
        for m, tx, c, a in marcas:
            if a is None or t >= T(a):
                y = alt_y(m); k = 1 if a is None else min(1, (t - T(a)) / .12); linha(cr, [(174, y), (174 + 192 * k, y)], H(c), 13)
                if k >= 1 and tx: w = 34 + 27 * len(tx); rrect(cr, 382, y - 34, w, 62, 12, H(c), lw=6); texto(cr, tx, 382 + w / 2, y + 14, 46, (1, 1, 1))
    return f


# ================================================================ cozinha de manha, vista da altura do Nino
def geladeira(cr, x, y, s=1.0, cor="#F4F7FA"):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, 0, -900, 380, 900, 26, H(cor), lw=9); linha(cr, [(0, -590), (380, -590)], B.LINHA, 8); [rrect(cr, 30, q, 24, 110, 10, H("#AEB8C6"), lw=6) for q in (-760, -540)]
    for a, b, c in ((120, -800, "#E2553F"), (250, -760, "#F7C948"), (180, -690, "#4FA3E3")): circ(cr, a, b, 22, H(c), lw=6)
    rrect(cr, 130, -520, 170, 200, 6, H("#FFF6D8"), lw=6); circ(cr, 215, -440, 36, H("#7DBB6A"), lw=5); linha(cr, [(170, -370), (262, -370)], H("#E2553F"), 8); rrect(cr, 190, -540, 50, 30, 6, H("#F2879B"), lw=5); cr.restore()


def cozinha12(cr, t, d, mesa=True):
    papel(cr, "#BFE6DC", "#A6D9CC", "bola", 1100); rrect(cr, -320, 1096, 1740, 380, 0, H("#CFE0DB"), stroke=False)
    for i in range(15):
        for j in range(3): rrect(cr, -320 + i * 124, 1100 + j * 124, 118, 118, 8, H("#FFFFFF" if (i + j) % 2 else "#E6F3EF"), lw=4)
    piso(cr, 1470, "#F7EBD0", "#E9A583"); geladeira(cr, 760, 1500, 1.0); janela(cr, -30, 420, 360, 420, "#FFF0B8", cort="#F2A03D"); circ(cr, 150, 560, 40, H("#FFE58A"), stroke=False)
    rrect(cr, -320, 1130, 640, 380, 10, H("#4E9C8E"), lw=8); rrect(cr, -340, 1090, 690, 52, 10, H("#FFF1D0"), lw=8); [rrect(cr, q, 1180, 180, 280, 8, H("#3F8678"), lw=6) for q in (-290, -90, 110)]; [circ(cr, q, 1310, 10, H("#F7C948"), lw=5) for q in (-134, 66, 266)]
    rrect(cr, 20, 990, 120, 100, 14, H("#C9CED8"), lw=7); linha(cr, [(140, 1010), (182, 980)], B.LINHA, 18); linha(cr, [(140, 1010), (182, 980)], H("#C9CED8"), 8); rrect(cr, 44, 966, 72, 28, 8, H("#3A3648"), lw=6)
    for i in range(3): k = (tg(t) * .8 + i / 3) % 1; circ(cr, 186 + 16 * sen(k * 6 + i), 966 - 130 * k, 10 + 18 * k, (1, 1, 1), stroke=False, alfa=.7 * (1 - k))


# ================================================================ sala de teto baixo: a mae bate a cabeca
def sala12(cr, t, d, racha=0.0, treme=0.0, sofa=True):
    papel(cr, "#F7B48A", "#F2A373", "listra", 1470); tabuas(cr, 1470, "#A8683C"); rodape(cr, 1476)
    janela(cr, 730, 760, 260, 330, "#BFE6F7", cort="#3FA3A0"); quadro(cr, 180, 850, 210, 250, "#CFE6F8", des=lambda c: (B._boneco(c, 0, 250, .40, .4, kit.NINO, expr="riso", sombra=False, semente=1.0),))
    if sofa: sofa12(cr, 250, 1600, .92)
    q = 16 * math.exp(-max(0, treme)) * sen(t * 26) if treme else 0
    rrect(cr, -320, -340, 1740, 660, 4, H("#FFF6E4"), lw=9); rrect(cr, -320, 296, 1740, 44, 6, H("#EBD6AE"), lw=7)
    if racha > 0:
        for a, b in ((-1, 0), (1, 0), (-.6, -1), (.7, -1), (.1, -1.2)): e = racha; linha(cr, [(540, 300), (540 + a * 70 * e, 300 + b * 60 * e - 14), (540 + a * 150 * e, 300 + b * 130 * e - 2), (540 + a * 230 * e, 300 + b * 160 * e - 26)], B.LINHA, 8)


def sofa12(cr, x, y, s=1.0, cor="#4E8FC9", afunda=0.0, ass=(0, 0, 0)):
    """sofa azul de tres lugares; (x, y) = canto de baixo esquerdo. ass = quanto cada almofada afunda."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q in (40, 700): rrect(cr, q, -34, 40, 40, 6, H("#6A4226"), lw=7)
    rrect(cr, 20, -400, 740, 300, 60, c, lw=9); [linha(cr, [(q, -384), (q, -210)], esc(c, .22), 6) for q in (270, 510)]
    for i in range(3): rrect(cr, 88 + i * 202, -222 + ass[i], 200, 120, 28, cla(c, .16), lw=8)
    rrect(cr, 60, -110, 660, 84, 16, esc(c, .10), lw=8)
    for q in (0, 680): rrect(cr, q, -290, 100, 270, 44, c, lw=9); rrect(cr, q + 18, -274, 24, 120, 12, (1, 1, 1), stroke=False, alfa=.25)
    cr.restore()


def lustre(cr, x, y, ang=0.0, s=1.0, acesa=True):
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s, s); linha(cr, [(0, 0), (0, 150)], B.LINHA, 9); cr.new_path(); cr.move_to(-90, 250); cr.curve_to(-86, 160, -30, 140, 0, 140); cr.curve_to(30, 140, 86, 160, 90, 250); cr.close_path(); B.fill_stroke(cr, H("#E2553F"), lw=9)
    circ(cr, 0, 262, 34, H("#FFE58A") if acesa else H("#D8D3E0"), lw=7)
    if acesa: X._grad(cr, 0, 270, 10, 240, (1, .93, .6), .55, 0)
    cr.restore()


# ================================================================ quarto dos pais: a comoda e a gaveta
def comoda(cr, t, d, abre=0.0, foto=True, qual=1):
    """comoda vista de frente; a gaveta numero 'qual' sai 'abre' (0..1)."""
    papel(cr, "#C9B8E8", "#BBA7E0", "flor", 1470); tabuas(cr, 1470, "#9A6A44"); rodape(cr, 1476)
    janela(cr, -120, 520, 300, 400, "#FFF0B8", cort="#8E6BC9"); quadro(cr, 800, 420, 260, 220, "#CFE6F8", des=lambda c: (circ(c, 0, 80, 90, H("#7DBB6A"), lw=6), circ(c, 60, -40, 30, H("#FFE58A"), lw=5)))
    rrect(cr, 250, 880, 720, 660, 20, H("#C9814A"), lw=10); rrect(cr, 220, 840, 780, 60, 16, H("#DD9A60"), lw=10)
    for i in range(3):
        y = 920 + i * 200
        if i != qual: rrect(cr, 290, y, 640, 170, 14, H("#D98F55"), lw=8); [circ(cr, q, y + 85, 20, H("#F7C948"), lw=7) for q in (440, 780)]
    if foto: rrect(cr, 330, 620, 190, 224, 10, H("#F2C230"), lw=8); rrect(cr, 350, 640, 150, 184, 4, H("#CFE6F8"), lw=5)
    rrect(cr, 780, 780, 70, 66, 12, H("#4FA3E3"), lw=7); poly(cr, [(740, 780), (890, 780), (860, 630), (770, 630)], H("#FFF1B8"), lw=8)
    y = 920 + qual * 200; rrect(cr, 290, y, 640, 170, 14, H("#3A2230"), lw=8); o = 60 * abre; rrect(cr, 290 - o * .35, y + o, 640 + o * .7, 170 + o * .2, 14, H("#E09C62"), lw=9); [circ(cr, q, y + 85 + o * 1.1, 21, H("#F7C948"), lw=7) for q in (440, 780)]


def meia(cr, x, y, r=0.0, c1="#E2553F", c2="#FFFFFF", s=1.0):
    """meia dobrada ao meio, vista de cima: cano, calcanhar e ponta de outra cor."""
    c = H(c1); cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(s, s)
    cr.new_path(); cr.move_to(-40, -108); cr.line_to(40, -108); cr.line_to(42, 6); cr.curve_to(66, 26, 104, 30, 112, 62); cr.curve_to(116, 98, 78, 108, 34, 102); cr.curve_to(-20, 96, -44, 70, -42, 20); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, c, lw=8)
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); [rrect(cr, -60, q, 120, 17, 0, H(c2), stroke=False) for q in (-66, -32, 2)]; circ(cr, -34, 74, 34, H(c2), stroke=False); circ(cr, 106, 72, 36, H(c2), stroke=False); rrect(cr, -60, -112, 120, 26, 0, esc(c, .16), stroke=False); cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke(); cr.restore()


def gaveta12(abre, dentro=None):
    """a gaveta vista de cima, abrindo pra baixo: o pai mora entre as meias. abre(t) 0..1."""
    def f(cr, t, d):
        k = abre(t); ceu_(cr, "#8A5A3A", "#7A4C30", 1900); y1 = 470 + 1000 * k                                                                                              # borda da frente
        for j in range(10): linha(cr, [(-300, 480 + j * 160), (1400, 480 + j * 160)], esc(H("#8A5A3A"), .16), 7)
        rrect(cr, 70, 200, 940, y1 - 170, 14, H("#D98F55"), lw=11); rrect(cr, 112, 200, 856, y1 - 240, 8, H("#F3E3C4"), lw=8); cr.save(); cr.rectangle(116, 204, 848, y1 - 250); cr.clip()
        oy = y1 - 1470
        for i in range(8):
            for j in range(9): circ(cr, 130 + i * 118 + 59 * (j % 2), 240 + j * 130 + oy, 12, H("#E9CFA0"), stroke=False)
        for x, y, r, a, b in ((210, 330, .3, "#4FA3E3", "#FFFFFF"), (430, 300, -.2, "#7DBB6A", "#F7F1C8"), (680, 330, .5, "#E2553F", "#FFFFFF"), (870, 420, 1.2, "#8E6BC9", "#F2C230"), (200, 560, 1.4, "#F2C230", "#E2553F"), (190, 1230, .2, "#F2879B", "#FFFFFF"), (880, 1240, -.4, "#3FA3A0", "#FFFFFF"), (890, 1000, .9, "#F08A3C", "#FFF1D0")): meia(cr, x, y + oy, r, a, b, .98)
        if dentro: cr.save(); cr.translate(0, oy); dentro(cr, t, d); cr.restore()
        cr.restore()
        rrect(cr, -340, -300, 1760, 560, 10, H("#C9814A"), lw=11); rrect(cr, -340, 214, 1760, 60, 10, H("#DD9A60"), lw=11)                                                       # tampo da comoda por cima
        rrect(cr, 30, y1 - 40, 1020, 150, 22, H("#E09C62"), lw=12); [circ(cr, q, y1 + 40, 34, H("#F7C948"), lw=9) for q in (330, 750)]
    return f


# ================================================================ a folhinha: em marco...
def folhinha(rasga, mes0="FEVEREIRO", mes1="MARÇO", parede="#7FB7D8", bola="#74ACD0"):
    """calendario de parede; a folha de cima e arrancada em rasga (segundos do plano)."""
    def folha(cr, mes, cor):
        rrect(cr, -330, -300, 660, 760, 10, H("#FFFDF4"), lw=10); rrect(cr, -330, -300, 660, 190, 10, H(cor), lw=10); texto(cr, mes, 0, -168, 112 if len(mes) < 7 else 96, (1, 1, 1))
        for i in range(7):
            for j in range(5): rrect(cr, -296 + i * 86, -76 + j * 100, 72, 82, 8, H("#E9E2D0" if (i + j) % 7 else "#F7D9D2"), stroke=False)
    def f(cr, t, d):
        papel(cr, parede, bola, "bola", 2200); cr.save(); cr.translate(540, 790); rrect(cr, -300, -274, 660, 760, 10, (.1, .05, .2), stroke=False, alfa=.18); folha(cr, mes1, "#3E7FB8")
        u = t - rasga
        if u < 0: folha(cr, mes0, "#E2703A")
        else: cr.save(); cr.translate(60 * u + 900 * u * u, 120 * u + 2600 * u * u); cr.rotate(-.9 * u - 1.5 * u * u); folha(cr, mes0, "#E2703A"); cr.restore()
        rrect(cr, -340, -350, 680, 70, 12, H("#5E4632"), lw=9); [circ(cr, q, -316, 15, H("#C9CED8"), lw=6) for q in (-240, -80, 80, 240)]; cr.restore()
    return f


# ================================================================ parte 2 da historia: o emprego do pai
def escritorio(cr, t, d):
    """sala do chefe na fabrica: engrenagens na janela, quadro de funcionario do mes, mesa."""
    papel(cr, "#C7D3A8", "#BAC89A", "listra", 1470); tabuas(cr, 1470, "#8A6248"); rodape(cr, 1476)
    rrect(cr, 60, 360, 960, 430, 12, H("#FFFFFF"), lw=8); rrect(cr, 84, 384, 912, 382, 6, H("#BFE0EE"), lw=6)
    for x, r, v, c in ((250, 120, 1, "#8FA0B8"), (450, 90, -1.33, "#A9B6C9"), (680, 140, .86, "#8FA0B8"), (880, 80, -1.5, "#A9B6C9")):
        cr.save(); cr.rectangle(88, 388, 904, 374); cr.clip(); cr.translate(x, 600); cr.rotate(tg(t) * v); [(cr.save(), cr.rotate(i * .785), rrect(cr, -r * .17, -r * 1.2, r * .34, r * .4, 6, H(c), lw=6), cr.restore()) for i in range(8)]; circ(cr, 0, 0, r, H(c), lw=7); circ(cr, 0, 0, r * .38, H("#BFE0EE"), lw=6); cr.restore()
    linha(cr, [(540, 384), (540, 766)], H("#FFFFFF"), 12)
    rrect(cr, 640, 880, 330, 250, 8, H("#FFFDF4"), lw=8); linha(cr, [(676, 1090), (740, 1030), (800, 1050), (930, 920)], H("#2E8B57"), 14); poly(cr, [(944, 902), (900, 916), (934, 952)], H("#2E8B57"), lw=6)
    rrect(cr, 70, 900, 240, 570, 8, H("#8FA0B8"), lw=9); [(rrect(cr, 94, 924 + i * 138, 192, 116, 6, H("#A9B6C9"), lw=7), rrect(cr, 160, 972 + i * 138, 60, 18, 6, H("#4B5368"), stroke=False)) for i in range(4)]


def mesa_chefe(cr, t, d): rrect(cr, -40, 1290, 1160, 60, 12, H("#B0703E"), lw=10); rrect(cr, 20, 1350, 1040, 400, 6, H("#96592E"), lw=9); rrect(cr, 90, 1400, 900, 220, 10, H("#A8683A"), lw=7)


def fabrica(fecha, chuva=True):
    """portao da fabrica; fecha(t) 0 aberto .. 1 fechado."""
    def f(cr, t, d):
        ceu_(cr, "#8FA3B8", "#D9DCE0"); [(rrect(cr, x, 330, 90, 520, 4, H("#B5695A"), lw=7), rrect(cr, x - 8, 330, 106, 36, 6, H("#D98A78"), lw=6)) for x in (180, 420)]
        [linha(cr, [(x, 560), (x, 760)], H("#6A4A48"), 20) for x in (630, 916)]
        for i in range(6): k = (tg(t) * .35 + i / 6) % 1; circ(cr, 225 + 240 * (i % 2) + 90 * k, 320 - 260 * k, 34 + 60 * k, H("#F2F2F2"), stroke=False, alfa=.75 * (1 - k))
        rrect(cr, -100, 780, 1280, 660, 4, H("#C97B66"), lw=8); [poly(cr, [(-100 + i * 214, 784), (-100 + i * 214, 640), (114 + i * 214, 784)], H("#A85C4C"), lw=7) for i in range(6)]
        [janela(cr, 40 + i * 190, 880, 130, 130, "#FFE29A") for i in range(6)]; rrect(cr, 530, 446, 486, 132, 16, H("#2F4F6F"), lw=9); texto(cr, "FÁBRICA", 773, 548, 96, (1, 1, 1))
        rrect(cr, 330, 1190, 420, 260, 4, H("#5B3A34"), lw=8); faixa(cr, 1440, "#C9C4C0"); faixa(cr, 1530, "#A9A4A6")
        k = fecha(t)
        for l in (-1, 1):
            x0 = 540 + l * (330 - 330 * k)
            for i in range(9): x = x0 + l * i * 41; linha(cr, [(x, 1120), (x, 1560)], B.LINHA, 21); linha(cr, [(x, 1120), (x, 1560)], H("#3E5B78"), 10); poly(cr, [(x - 15, 1124), (x + 15, 1124), (x, 1078)], H("#3E5B78"), lw=5)
            for y in (1180, 1500): linha(cr, [(x0 - l * 10, y), (x0 + l * 340, y)], B.LINHA, 25); linha(cr, [(x0 - l * 10, y), (x0 + l * 340, y)], H("#3E5B78"), 13)
        for x in (150, 930): rrect(cr, x - 46, 1040, 92, 530, 6, H("#8E5648"), lw=8); circ(cr, x, 1022, 44, H("#E9D3BE"), lw=7)
    return f


def caixa_treco(cr, hx, hy, s=1.0):
    """caixa de papelao de quem foi mandado embora: planta, caneca e porta retrato."""
    cr.save(); cr.translate(hx, hy); cr.scale(s, s); linha(cr, [(-60, -70), (-74, -180)], H("#3F8F5C"), 10); [ellipse(cr, -74 + q * 30, -186 - 14 * (q == 0), 24, 34, H("#58B27A"), lw=6) for q in (-1, 1, 0)]
    caneca(cr, 40, -40, .62); rrect(cr, -130, -80, 260, 170, 8, H("#D9A566"), lw=9); rrect(cr, -146, -92, 292, 34, 8, H("#E9BC80"), lw=8); rrect(cr, -40, 0, 80, 26, 12, H("#8A5A34"), lw=6); cr.restore()


def tenis(cr, x, y, s=1.0, cor="#3C3A45", rot=0.0, frente=None):
    """tenis grande visto de lado, boca pra cima. frente(cr) desenha quem esta dentro (atras da lingua, na frente do fundo)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); ellipse(cr, 20, 6, 420, 30, (.1, .04, .2), stroke=False, alfa=.22)
    cr.new_path(); cr.move_to(-330, -330); cr.curve_to(-250, -372, -80, -372, 10, -330); cr.line_to(10, -240); cr.line_to(-330, -240); cr.close_path(); B.fill_stroke(cr, esc(H(cor), .45), lw=11)
    if frente: frente(cr)
    cr.new_path(); cr.move_to(-350, -40); cr.curve_to(-376, -160, -356, -270, -336, -332); cr.curve_to(-240, -276, -80, -276, 12, -330); cr.curve_to(60, -220, 160, -196, 270, -180); cr.curve_to(390, -160, 420, -100, 410, -40); cr.close_path(); B.fill_stroke(cr, cla(H(cor), .12), lw=12)
    rrect(cr, -368, -56, 796, 62, 28, H("#F4F1EA"), lw=11); linha(cr, [(-340, -26), (400, -26)], H("#D93A33"), 8)
    for i in range(4): a = (30 + i * 52, -262 + i * 20); linha(cr, [a, (a[0] + 60, a[1] - 34)], B.LINHA, 25); linha(cr, [a, (a[0] + 60, a[1] - 34)], (1, 1, 1), 14)
    cr.new_path(); cr.move_to(-230, -120); cr.curve_to(-120, -70, 40, -90, 130, -180); cr.set_source_rgb(1, 1, 1); cr.set_line_width(26); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()


def entrada(cr, t, d):
    """canto da porta, visto bem de baixo: tapete e sapatos."""
    papel(cr, "#F2C46D", "#EDB653", "listra", 1390); rrect(cr, -320, 1250, 1740, 150, 4, H("#FFF6E4"), lw=9); linha(cr, [(-320, 1290), (1420, 1290)], H("#E3D3B0"), 7); tabuas(cr, 1396, "#B5794A", 4, 130)
    rrect(cr, -60, 1640, 1200, 150, 30, H("#C95F4A"), lw=9); [rrect(cr, -20 + i * 130, 1650, 56, 130, 6, H("#F2C46D"), stroke=False) for i in range(9)]
    rrect(cr, 760, 500, 420, 760, 10, H("#4E9C8E"), lw=10); rrect(cr, 800, 560, 340, 300, 8, H("#3F8678"), lw=7)                                                                                                       # pe da porta


# ================================================================ o armario e a macaneta
def armario_alto(aberto=True, longe=False):
    """parede da cozinha: o armario la no alto, com a caneca dele na prateleira."""
    def f(cr, t, d):
        papel(cr, "#BFE6DC", "#A6D9CC", "bola", 1110); rrect(cr, -320, 1096, 1740, 380, 0, H("#CFE0DB"), stroke=False)
        for i in range(15):
            for j in range(3): rrect(cr, -320 + i * 124, 1100 + j * 124, 118, 118, 8, H("#FFFFFF" if (i + j) % 2 else "#E6F3EF"), lw=4)
        piso(cr, 1470, "#F7EBD0", "#E9A583")
        rrect(cr, 250, 250, 580, 440, 12, H("#E9A04E"), lw=11); rrect(cr, 280, 280, 520, 380, 6, H("#8A5230"), lw=8); rrect(cr, 280, 470, 520, 24, 2, H("#E9A04E"), lw=7); rrect(cr, 280, 636, 520, 24, 2, H("#E9A04E"), lw=7)
        for x, c in ((330, "#4FA3E3"), (420, "#F2879B"), (720, "#7DBB6A")): rrect(cr, x - 34, 392, 68, 78, 10, H(c), lw=7)
        rrect(cr, 520, 370, 110, 100, 12, H("#FFF1D0"), lw=7); texto(cr, "CAFÉ", 575, 434, 38, B.LINHA); [ellipse(cr, 700, 632 - i * 14, 74, 12, (1, 1, 1), lw=6) for i in range(4)]
        if aberto: [(poly(cr, [(q, 262), (q + l * 120, 214), (q + l * 120, 740), (q, 680)], H("#F2B566"), lw=10), circ(cr, q + l * 96, 500, 13, H("#8A5230"), lw=6)) for q, l in ((262, -1), (818, 1))]
    return f


def banco_torre(cr, x, y, bamba=0.0, n=4):
    """cadeira + panela + livros empilhados; bamba = angulo. devolve a altura do topo."""
    cr.save(); cr.translate(x, y); cr.rotate(bamba); [rrect(cr, q, -300, 30, 300, 5, H("#8A5238"), lw=8) for q in (-130, 100)]; rrect(cr, -150, -330, 300, 44, 8, H("#A8683C"), lw=9); rrect(cr, -146, -590, 30, 270, 5, H("#8A5238"), lw=8); rrect(cr, -150, -600, 60, 40, 8, H("#A8683C"), lw=8); linha(cr, [(-130, -170), (110, -170)], B.LINHA, 20); linha(cr, [(-130, -170), (110, -170)], H("#8A5238"), 9)
    cr.save(); cr.translate(20, -330); cr.rotate(bamba * .6); rrect(cr, -120, -130, 240, 130, 24, H("#C9CED8"), lw=9); rrect(cr, -176, -112, 60, 26, 10, H("#4B4A5E"), lw=7); rrect(cr, 116, -112, 60, 26, 10, H("#4B4A5E"), lw=7)
    for i, (w, c) in enumerate(((210, "#E2553F"), (180, "#4FA3E3"), (200, "#F2C230"), (160, "#7DBB6A"), (190, "#8E6BC9"), (170, "#F2879B"))[:n]): cr.save(); cr.translate(6 * (-1) ** i, -130 - i * 42); cr.rotate(bamba * .3 * (i + 1)); rrect(cr, -w / 2, -42, w, 42, 6, H(c), lw=7); rrect(cr, w / 2 - 34, -34, 30, 26, 2, H("#FFF6E4"), lw=4); cr.restore()
    cr.restore(); cr.restore()


def porta_gigante(cr, t, d):
    """a porta de casa vista por quem tem um palmo: macaneta la em cima, portinhola do gato embaixo."""
    papel(cr, "#F7B48A", "#F2A373", "listra", 1560); tabuas(cr, 1560, "#A8683C"); rrect(cr, 100, -300, 880, 1870, 14, H("#FFF6E4"), lw=11); rrect(cr, 160, -300, 760, 1864, 6, H("#4E9C8E"), lw=10)
    for y, h in ((-160, 640), (860, 290)): rrect(cr, 240, y, 600, h, 12, esc(H("#4E9C8E"), .14), lw=8)
    rrect(cr, 700, 560, 130, 210, 22, H("#E8B23C"), lw=10); circ(cr, 765, 690, 15, B.LINHA, stroke=False); rrect(cr, 757, 690, 16, 46, 4, B.LINHA, stroke=False)
    rrect(cr, 330, 1230, 330, 330, 40, H("#3A2230"), lw=11)


def macaneta(cr, gira=0.0):
    cr.save(); cr.translate(765, 612); cr.rotate(gira); circ(cr, 0, 0, 62, H("#F7C948"), lw=11); circ(cr, -18, -18, 17, (1, 1, .9), stroke=False, alfa=.8); cr.restore()


def portinhola(cr, ang=0.0, x=495, y=1236, w=330, h=324):
    """tampa da portinhola do gato: abre pra cima."""
    e = max(.12, math.cos(ang)); cr.save(); cr.translate(x, y); cr.scale(1, e); rrect(cr, -w / 2 + 10, 0, w - 20, h - 12, 34, H("#6DB8AA"), lw=9); circ(cr, 0, h * .42, 34, H("#4E9C8E"), stroke=False); [circ(cr, q, h * .27, 14, H("#4E9C8E"), stroke=False) for q in (-42, 0, 42)]; cr.restore()


# ================================================================ os dois empregos da mae
def mercado(cr, t, d, placa=0):
    """o caixa do mercado, de dia."""
    ceu_(cr, "#FFF3D6", "#FFE3B0")
    for j in range(3):
        rrect(cr, -320, 520 + j * 220, 1740, 26, 2, H("#E9D3A6"), lw=7)
        for i in range(15): c = ("#E2553F", "#4FA3E3", "#F2C230", "#7DBB6A", "#F2879B", "#8E6BC9")[(i * 5 + j) % 6]; h = 90 + 34 * ((i + j) % 3); rrect(cr, -300 + i * 104, 520 + j * 220 - h, 78, h, 10, H(c), lw=6); rrect(cr, -290 + i * 104, 520 + j * 220 - h * .66, 58, h * .34, 4, (1, 1, 1), stroke=False, alfa=.8)
    piso(cr, 1470, "#F4F1EA", "#CFE3EE"); rrect(cr, 300, 250 + placa, 480, 110, 18, H("#E2553F"), lw=9); texto(cr, "MERCADO", 540, 334 + placa, 84, (1, 1, 1)); [linha(cr, [(q, 0), (q, 250 + placa)], B.LINHA, 7) for q in (350, 730)]


def esteira(cr, t, d, v=260):
    """a esteira do caixa com as compras passando."""
    rrect(cr, -60, 1240, 1200, 460, 12, H("#D9614C"), lw=10); rrect(cr, -60, 1210, 1200, 60, 10, H("#3C3A45"), lw=9); [linha(cr, [((i * 90 - tg(t) * v) % 1260 - 80, 1216), ((i * 90 - tg(t) * v) % 1260 - 96, 1264)], H("#5A5866"), 7) for i in range(14)]
    for i in range(5):
        x = (i * 300 - tg(t) * v) % 1500 - 200
        if i % 3 == 0: rrect(cr, x - 40, 1090, 80, 122, 12, H("#F4F7FA"), lw=8); rrect(cr, x - 40, 1130, 80, 40, 2, H("#4FA3E3"), stroke=False)
        elif i % 3 == 1: [circ(cr, x + q, 1180, 32, H("#E2553F"), lw=7) for q in (-34, 30)]; circ(cr, x, 1140, 32, H("#E2553F"), lw=7)
        else: rrect(cr, x - 60, 1120, 120, 92, 10, H("#F2C230"), lw=8); texto(cr, "ARROZ", x, 1180, 34, B.LINHA)


def neon(cr, x, y, txt, cor, s=1.0, aceso=True, t=0.0):
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s)
    if aceso: X._grad(cr, 0, -30, 20, 380, c, .55, 0)
    texto(cr, txt, 0, 0, 190, cla(c, .72) if aceso else H("#5A5470"), contorno=c if aceso else H("#3A3450"), lw=26); cr.restore()


def lanchonete(aceso=None):
    """a lanchonete 24 horas, de noite."""
    def f(cr, t, d):
        ceu_(cr, "#2A2150", "#5B3A7A", 1500)
        for i in range(12): rrect(cr, -320 + i * 150, 560, 146, 620, 4, H("#3A2C66" if i % 2 else "#443474"), lw=5)
        a = True if aceso is None else aceso(t); neon(cr, 540, 470, "24H", "#FF5FA2", 1.25, a); rrect(cr, 130, 640, 380, 270, 16, H("#22183F"), lw=9); [(rrect(cr, 160, 670 + i * 74, 210, 22, 8, H("#FFD766"), stroke=False), rrect(cr, 400, 670 + i * 74, 80, 22, 8, H("#8FF0D8"), stroke=False)) for i in range(3)]
        circ(cr, 800, 780, 100, H("#FFF6E4"), lw=11); linha(cr, [(800, 780), (800, 712)], B.LINHA, 12); linha(cr, [(800, 780), (846, 806)], B.LINHA, 12)
        piso(cr, 1470, "#4B3A7A", "#5E4A94")
    return f


def balcao24(cr, t, d):
    rrect(cr, -60, 1230, 1200, 480, 12, H("#C23B6B"), lw=10); [rrect(cr, -40 + i * 116, 1290, 60, 400, 6, H("#E85F8E"), stroke=False) for i in range(11)]; rrect(cr, -80, 1196, 1240, 60, 14, H("#F4F1EA"), lw=10)


def lanche(cr, x, y, s=1.0, rot=0.0):
    """x-burguer no prato."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); ellipse(cr, 0, 6, 150, 26, (1, 1, 1), lw=8); rrect(cr, -92, -34, 184, 34, 14, H("#E0A050"), lw=7); rrect(cr, -100, -60, 200, 30, 12, H("#7A3E28"), lw=7); poly(cr, [(-104, -62), (104, -62), (70, -40), (40, -60), (0, -36), (-40, -60), (-74, -40)], H("#F7C948"), lw=6); rrect(cr, -104, -82, 208, 22, 10, H("#7DBB6A"), lw=6)
    cr.new_path(); cr.move_to(-100, -82); cr.curve_to(-96, -170, 96, -170, 100, -82); cr.close_path(); B.fill_stroke(cr, H("#EDB25E"), lw=8); [ellipse(cr, a, b, 8, 5, H("#FFF6D8"), stroke=False) for a, b in ((-40, -118), (0, -132), (40, -116), (14, -108), (-18, -104))]; cr.restore()


def cracha(cr, x, y, txt, cor, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -120, -150, 240, 290, 20, (1, 1, 1), lw=10); rrect(cr, -120, -150, 240, 84, 20, H(cor), lw=9); texto(cr, txt, 0, -92, 58 if len(txt) < 8 else 42, (1, 1, 1)); circ(cr, 0, 12, 56, MAE_["pele"], lw=7); cr.new_path(); cr.arc(0, 2, 58, 3.14, 6.28); cr.close_path(); B.fill_stroke(cr, MAE_["cabelo"], lw=7); circ(cr, 0, -58, 22, MAE_["cabelo"], lw=7); [circ(cr, q, 18, 7, B.LINHA, stroke=False) for q in (-20, 20)]; linha(cr, [(-60, 104), (60, 104)], H("#C9CED8"), 14); cr.restore()


import vivo70 as _Z
MAE_ = dict(_Z.MAE, extras=())
PAI_ = B.PAI


# ================================================================ a mae que nao cabe mais
def frente12(porta_=0.0, noite=False, tarde=True):
    """a frente da casa 12, bem de perto. porta_ = 1 aberta com luz dentro."""
    def f(cr, t, d):
        if noite: ceu_(cr, "#1E2A5E", "#4E5AA0"); [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1500 - 200, 20 + (sen(i * 47.3) * 24634.6 % 1) * 420, 9 + 5 * (i % 3), H("#C9D3F5")) for i in range(18)]
        else: ceu_(cr, "#F2A35E", "#FFE3AE", 900)
        L_ = "#FFE29A"; pr = "#FFD479" if not noite else "#8E86B8"; rrect(cr, 40, 620, 1000, 900, 4, H(pr), lw=10); rrect(cr, 40, 1420, 1000, 100, 2, esc(H(pr), .22), lw=8)
        cr.new_path(); cr.move_to(-60, 640); cr.line_to(120, 330); cr.line_to(960, 330); cr.line_to(1140, 640); cr.close_path(); p = cr.copy_path(); te = H("#C9603C" if not noite else "#6A4A78"); B.fill_stroke(cr, te, lw=10); cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
        for j in range(5):
            for i in range(17): cr.new_path(); cr.arc(-80 + i * 76 + 38 * (j % 2), 330 + j * 70, 38, 0, 3.1416); cr.set_source_rgb(*esc(te, .25)); cr.set_line_width(7); cr.stroke()
        cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke()
        janela(cr, 660, 880, 290, 300, luz=L_); rrect(cr, 640, 1210, 330, 56, 8, H("#B5683C"), lw=8); [circ(cr, 680 + i * 62, 1196 - 12 * (i % 2), 29, H(("#E2553F", "#F7C948", "#F2879B")[i % 3]), lw=7) for i in range(5)]
        rrect(cr, 146, 846, 388, 670, 12, (1, 1, 1), lw=9); rrect(cr, 170, 870, 340, 646, 6, H("#FFE9B0"), lw=8); poly(cr, [(170, 1516), (510, 1516), (640, 1800), (60, 1800)], H("#FFE9B0"), stroke=False, alfa=.55)
        vd = H("#2F8F7E")
        if porta_ < 1: rrect(cr, 170, 870, 340, 646, 6, vd, lw=9); [rrect(cr, 212, y, 256, h, 8, esc(vd, .16), lw=6) for y, h in ((914, 200), (1204, 262))]; circ(cr, 470, 1160, 19, H("#F7C948"), lw=7)
        else:                                                                       # aberta: da pra ver a sala la dentro
            cr.save(); cr.rectangle(174, 874, 332, 640); cr.clip(); rrect(cr, 160, 860, 360, 520, 0, H("#F7B48A"), stroke=False); [rrect(cr, 180 + i * 76, 860, 38, 520, 0, H("#F2A373"), stroke=False) for i in range(5)]; rrect(cr, 160, 1376, 360, 150, 0, H("#A8683C"), lw=8); rrect(cr, 330, 1010, 120, 140, 6, H("#CFE6F8"), lw=9); circ(cr, 390, 1106, 34, H("#7DBB6A"), lw=5); rrect(cr, 296, 1270, 230, 120, 24, H("#4E8FC9"), lw=8); cr.restore()
            poly(cr, [(170, 870), (254, 914), (254, 1466), (170, 1516)], vd, lw=9); circ(cr, 234, 1192, 14, H("#F7C948"), lw=6)
        rrect(cr, 284, 762, 112, 70, 12, H("#FFF6DC"), lw=8); texto(cr, "12", 340, 816, 56, B.LINHA); faixa(cr, 1516, "#D9CAB4" if not noite else "#6C74A8"); faixa(cr, 1640, "#C4B49C" if not noite else "#5C6499")
    return f


def corredor12(cr, t, d):
    """corredor estreito de teto baixo, em perspectiva: porta la no fundo, quadros tortos."""
    ceu_(cr, "#F2C46D", "#F2C46D"); poly(cr, [(-300, -200), (1380, -200), (760, 760), (320, 760)], H("#FFF6E4"), lw=9); poly(cr, [(-300, 2100), (1380, 2100), (760, 1220), (320, 1220)], H("#B5794A"), lw=9)
    for i in range(6): k = i / 6; linha(cr, [(320 - 620 * k ** 1.6, 1220 + 880 * k ** 1.6), (760 + 620 * k ** 1.6, 1220 + 880 * k ** 1.6)], esc(H("#B5794A"), .22), 6)
    poly(cr, [(-300, -200), (320, 760), (320, 1220), (-300, 2100)], H("#F2B25A"), lw=9); poly(cr, [(1380, -200), (760, 760), (760, 1220), (1380, 2100)], H("#E9A64C"), lw=9); rrect(cr, 320, 760, 440, 460, 2, H("#F7D48A"), lw=8); porta(cr, 460, 880, 160, 338, "#4E9C8E")
    for a, r, c in (((90, 700), -.2, "#CFE6F8"), ((960, 760), .24, "#FBD3DC")): cr.save(); cr.translate(*a); cr.transform(cairo.Matrix(1, .9 if a[0] < 500 else -.9, 0, 1, 0, 0)); cr.rotate(r); rrect(cr, -80, -100, 160, 200, 8, H("#8A5238"), lw=8); rrect(cr, -58, -78, 116, 156, 4, H(c), lw=6); cr.restore()


def bandeirinhas(cr, y, n=9, cai=80, cores=("#E2553F", "#F2C230", "#4FA3E3", "#7DBB6A", "#F2879B")):
    cr.new_path(); cr.move_to(-60, y); cr.curve_to(300, y + cai * 1.3, 780, y + cai * 1.3, 1140, y); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
    for i in range(n): u = (i + .5) / n; x = -60 + 1200 * u; yy = y + 4 * cai * u * (1 - u); poly(cr, [(x - 44, yy), (x + 44, yy), (x, yy + 92)], H(cores[i % 5]), lw=7)


def bolo_festa(cr, x, y, s=1.0, velas=3, acesas=1.0, t=0.0, morde=False):
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 0, 250, 40, (1, 1, 1), lw=9)
    for w, h, y0, c, g in ((210, 120, 0, "#F2A0B4", "#FFFFFF"), (150, 100, -120, "#FFF1D0", "#E2553F")):
        rrect(cr, -w, y0 - h, 2 * w, h, 18, H(c), lw=9); cr.new_path(); cr.move_to(-w, y0 - h + 34); n = 7
        for i in range(n): x0 = -w + 2 * w * i / n; x1 = -w + 2 * w * (i + 1) / n; cr.curve_to(x0 + 4, y0 - h + 34 + 40 + 16 * (i % 2), x1 - 4, y0 - h + 34 + 40 + 16 * (i % 2), x1, y0 - h + 34)
        cr.line_to(w, y0 - h + 10); cr.line_to(-w, y0 - h + 10); cr.close_path(); B.fill_stroke(cr, H(g), lw=8)
    for i in range(velas):
        vx = (i - (velas - 1) / 2) * 90; rrect(cr, vx - 11, -300, 22, 84, 6, H(("#4FA3E3", "#7DBB6A", "#F2C230")[i % 3]), lw=7)
        if acesas > 0: q = 1 + .12 * sen(t * 23 + i * 2); cr.save(); cr.translate(vx, -302); cr.scale(q * acesas, q * acesas); cr.new_path(); cr.move_to(0, -62); cr.curve_to(30, -24, 20, 0, 0, 0); cr.curve_to(-20, 0, -30, -24, 0, -62); B.fill_stroke(cr, H("#FFB238"), lw=6); ellipse(cr, 0, -14, 8, 13, H("#FFF3B8"), stroke=False); cr.restore()
        elif t: k = (t * .9 + i * .3) % 1; circ(cr, vx + 14 * sen(k * 6), -316 - 110 * k, 10 + 18 * k, (1, 1, 1), stroke=False, alfa=.75 * (1 - k))
    cr.restore()


def festa(cr, t, d):
    """a sala no dia do aniversario."""
    papel(cr, "#A6D3F2", "#97C8EA", "bola", 1470); tabuas(cr, 1470, "#C08A5A"); rodape(cr, 1476); bandeirinhas(cr, 420, 9, 90); bandeirinhas(cr, 300, 8, 60, ("#F2879B", "#7DBB6A", "#F2C230", "#8E6BC9", "#E2553F"))
    for x, y, c, q in ((90, 760, "#E2553F", 0), (180, 660, "#F2C230", 1), (900, 680, "#7DBB6A", 2), (1000, 790, "#F2879B", 3)): yy = y + 10 * sen(tg(t) * 2 + q); linha(cr, [(x, yy + 90), (x + 14, 1300)], B.LINHA, 5); ellipse(cr, x, yy, 74, 92, H(c), lw=8); ellipse(cr, x - 24, yy - 34, 14, 24, (1, 1, 1), stroke=False, alfa=.7)


def mesa_festa(cr, t, d):
    rrect(cr, 90, 1360, 900, 60, 14, H("#FFFFFF"), lw=9); cr.new_path(); cr.move_to(100, 1410)
    for i in range(8): cr.curve_to(110 + i * 110, 1500, 200 + i * 110, 1500, 210 + i * 110, 1410)
    cr.line_to(980, 1390); cr.line_to(100, 1390); cr.close_path(); B.fill_stroke(cr, H("#F2879B"), lw=8); [rrect(cr, q, 1470, 40, 260, 4, H("#8A5238"), lw=8) for q in (150, 890)]
    for x, c in ((220, "#4FA3E3"), (860, "#7DBB6A")): poly(cr, [(x - 34, 1290), (x + 34, 1290), (x + 26, 1364), (x - 26, 1364)], H(c), lw=7)


def sem_telhado(cr, t, d):
    """a sala vista do chao pra cima: as paredes sobem e no lugar do teto tem ceu."""
    ceu_(cr, "#7FC9EE", "#E6F6F2", 1000); nuvens(200, 3)(cr, t, d); poly(cr, [(-300, 560), (170, 800), (170, 2100), (-300, 2100)], H("#8FC4E6"), lw=10); poly(cr, [(1380, 560), (910, 800), (910, 2100), (1380, 2100)], H("#8FC4E6"), lw=10); rrect(cr, 170, 800, 740, 1300, 2, H("#A6D3F2"), lw=9)
    for i in range(5):
        for j in range(8): circ(cr, 240 + i * 150 + 75 * (j % 2), 880 + j * 130, 16, H("#97C8EA"), stroke=False)
    poly(cr, [(170, 1590), (910, 1590), (1500, 2060), (-420, 2060)], H("#B5794A"), lw=10); [linha(cr, [(170 + i * 148, 1594), (-420 + i * 384, 2060)], esc(H("#B5794A"), .2), 7) for i in range(1, 5)]
    poly(cr, [(-300, 520), (170, 764), (910, 764), (1380, 520), (1380, 566), (910, 808), (170, 808), (-300, 566)], H("#C9603C"), lw=9)


def alto_falante(cr, x, y, s=1.0, t=0.0, liga=True):
    """alto-falante de aeroporto, de corneta."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); q = 1 + (.04 * sen(t * 60) if liga else 0); rrect(cr, -18, -330, 36, 180, 6, H("#8A93A6"), lw=9); rrect(cr, -120, -360, 240, 40, 8, H("#6C7488"), lw=9); cr.scale(q, q)
    rrect(cr, 60, -120, 170, 200, 40, H("#8A93A6"), lw=11); cr.new_path(); cr.move_to(80, -80); cr.line_to(-170, -210); cr.curve_to(-230, -100, -230, 60, -170, 170); cr.line_to(80, 40); cr.close_path(); B.fill_stroke(cr, H("#C9D0DC"), lw=12); ellipse(cr, -186, -20, 62, 194, H("#4B5368"), lw=12); ellipse(cr, -190, -20, 30, 90, H("#2E3446"), lw=8); cr.restore()
    if liga:
        for i in range(3): k = (t * 2.2 + i / 3) % 1; cr.new_path(); cr.arc(x - 190 * s, y - 20 * s, (110 + 330 * k) * s, 2.55, 3.75); cr.set_source_rgba(*H("#F2C230"), 1 - k); cr.set_line_width(22 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()


def painel(linhas, t, vira=0.0):
    """painel de voos de plaquinha: linhas = [(texto, cor)]; antes de vira as letras rodam."""
    def f(cr):
        rrect(cr, -480, -300, 960, 640, 24, H("#23283A"), lw=13); rrect(cr, -480, -300, 960, 110, 24, H("#F2C230"), lw=10); texto(cr, "PARTIDAS", 0, -218, 84, B.LINHA); L_ = "ABCDEFGHIJKLMNOPQRSTUVXZ"
        for j, (tx, c) in enumerate(linhas):
            tx = tx.center(10)
            for i, ch in enumerate(tx):
                x, y = -414 + i * 92, -110 + j * 146; pronto = t > vira + .035 * i + .05 * j; rrect(cr, x - 41, y - 58, 82, 116, 10, H("#363D55"), lw=6)
                c_ = ch if pronto else L_[int(t * 24 + i * 7 + j * 5) % 24]
                if c_ != " ": texto(cr, c_, x, y + 32, 92, H(c) if pronto else H("#9AA3BC"))
                linha(cr, [(x - 40, y), (x + 40, y)], H("#23283A"), 6)
    return f


def aviao(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-200, -30), (-270, -150), (-200, -150), (-120, -40)], H("#E2553F"), lw=9); cr.new_path(); cr.move_to(-230, -10); cr.curve_to(-210, -60, 100, -66, 190, -40); cr.curve_to(250, -20, 250, 20, 190, 30); cr.curve_to(60, 50, -160, 40, -230, -10); cr.close_path(); B.fill_stroke(cr, (1, 1, 1), lw=10); [circ(cr, q, -18, 12, H("#7FC9EE"), lw=5) for q in range(-130, 150, 40)]; poly(cr, [(-30, 14), (60, 14), (-60, 130), (-110, 130)], H("#C9D0DC"), lw=9); cr.restore()


def aeroporto(cr, t, d):
    ceu_(cr, "#7FC9EE", "#F3EAFB", 1200); aviao(cr, -160 + 420 * t, 700 - 190 * t, 1.0, -.32); ellipse(cr, 540, 1260, 900, 110, H("#A9C77A"), lw=8); [linha(cr, [(q, 200), (q, 1300)], H("#8A93A6"), 26) for q in (120, 540, 960)]; linha(cr, [(-320, 520), (1420, 520)], H("#8A93A6"), 20); rrect(cr, -320, -300, 1740, 500, 4, H("#C9D0DC"), lw=9); piso(cr, 1290, "#E9EDF2", "#D3DAE6", 240, 150, 6)
    for i in range(3): rrect(cr, -80 + i * 470, 1120, 330, 150, 26, H("#4FA3E3"), lw=9); rrect(cr, -80 + i * 470, 1250, 330, 50, 14, H("#3E7FB8"), lw=8); [rrect(cr, -40 + i * 470 + q, 1298, 22, 90, 4, H("#6C7488"), lw=6) for q in (0, 230)]


def mala(cr, x, y, s=1.0, cor="#E2703A"):
    cr.save(); cr.translate(x, y); cr.scale(s, s); [circ(cr, q, -8, 22, H("#3C3A45"), lw=7) for q in (-110, 110)]; rrect(cr, -50, -320, 100, 90, 14, H(cor), stroke=False, alfa=0); rrect(cr, -170, -260, 340, 244, 30, H(cor), lw=10); [linha(cr, [(q, -250), (q, -28)], esc(H(cor), .2), 9) for q in (-80, 0, 80)]; cr.new_path(); cr.move_to(-54, -262); cr.line_to(-54, -300); cr.line_to(54, -300); cr.line_to(54, -262); cr.set_source_rgb(*B.LINHA); cr.set_line_width(16); cr.stroke(); cr.restore()


# ================================================================ o pai escondido
def bancada(hora):
    """em cima da pia, bem de perto: o sol anda na janela e a sombra muda. hora(t) 0 manha .. 1 noite."""
    def f(cr, t, d):
        h = hora(t); mix = lambda a, b, k: tuple(q + (w - q) * k for q, w in zip(H(a), H(b))); ce = mix("#BFE6F7", "#F7C08A", min(1, h * 2)) if h < .5 else (mix("#F7C08A", "#D9709A", (h - .5) * 5) if h < .7 else mix("#D9709A", "#2A2F63", min(1, (h - .7) / .3))); pr = mix("#BFE6DC", "#6E7FA8", max(0, h * 2 - 1) * .8); cr.set_source_rgb(*pr); cr.paint()
        for i in range(9):
            for j in range(7): rrect(cr, -140 + i * 170, 40 + j * 170, 162, 162, 10, cla(pr, .42 if (i + j) % 2 else .30), lw=5)
        rrect(cr, 210, 170, 660, 620, 14, (1, 1, 1), lw=10); rrect(cr, 244, 204, 592, 552, 8, ce, lw=8); cr.save(); cr.rectangle(248, 208, 584, 544); cr.clip(); sx, sy = 250 + 560 * h, 640 - 1250 * h * (1 - h) + 100 * h; circ(cr, sx, sy, 62, H("#FFE58A") if h < .8 else H("#FFF6D8"), lw=8); poly(cr, [(240, 760), (240, 690), (380, 620), (520, 700), (700, 610), (840, 680), (840, 760)], mix("#7DBB6A", "#2F4468", max(0, h * 2 - 1)), lw=7); cr.restore(); linha(cr, [(540, 204), (540, 756)], (1, 1, 1), 16)
        rrect(cr, -320, 1360, 1740, 90, 10, mix("#FFF1D0", "#A9A6C8", max(0, h * 2 - 1)), lw=11); rrect(cr, -320, 1440, 1740, 600, 4, mix("#4E9C8E", "#33507A", max(0, h * 2 - 1)), lw=9); [rrect(cr, -200 + i * 420, 1490, 380, 500, 12, mix("#3F8678", "#2B4468", max(0, h * 2 - 1)), lw=8) for i in range(4)]
    return f


def cereal(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -150, -560, 300, 560, 10, H("#F2703A"), lw=11); rrect(cr, -150, -560, 300, 90, 10, H("#F7C948"), lw=9); texto(cr, "CEREAL", 0, -494, 68, B.LINHA); circ(cr, 0, -270, 104, H("#FFF1D0"), lw=9); [circ(cr, 52 * math.cos(i * 1.05), -270 + 52 * sen(i * 1.05), 22, H("#E0A050"), lw=6) for i in range(6)]; cr.restore()


def colher_(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -13, -330, 26, 300, 12, H("#C9CED8"), lw=8); ellipse(cr, 0, 20, 48, 66, H("#D8DDE6"), lw=9); ellipse(cr, -10, 6, 18, 28, (1, 1, 1), stroke=False, alfa=.6); cr.restore()


def mesa_nino(cr, t, d):
    """a escrivaninha do Nino, bem de perto."""
    papel(cr, "#7FB7D8", "#74ACD0", "flor", 1360); rrect(cr, -320, 1356, 1740, 700, 6, H("#D9A05E"), lw=11); [linha(cr, [(-320, 1440 + j * 110), (1420, 1440 + j * 110)], H("#C08A4A"), 7) for j in range(5)]
    rrect(cr, 700, 380, 300, 380, 8, H("#FFF6D8"), lw=9); circ(cr, 850, 520, 70, H("#F2C230"), lw=7); linha(cr, [(770, 680), (930, 680)], H("#E2553F"), 13); quadro(cr, 220, 560, 260, 320, "#FBD3DC", des=lambda c: B._boneco(c, 0, 330, .52, .4, MAE_, expr="riso", sombra=False, semente=1.0))


def regua15(cr, x, y, h=900, w=150):
    """regua escolar de 15 cm em pe; y = base. 1 cm = h/15."""
    rrect(cr, x, y - h, w, h, 12, H("#F2D16B"), lw=11)
    for i in range(16):
        yy = y - i * h / 15; linha(cr, [(x + 4, yy), (x + (70 if i % 5 == 0 else 40), yy)], B.LINHA, 9 if i % 5 == 0 else 6)
        if i % 5 == 0 and 0 < i: texto(cr, str(i), x + 108, yy + (46 if i == 15 else 18), 54, B.LINHA)


def heroi(cr, x, y, s=1.0):
    """boneco de super-heroi de brinquedo, de peito estufado."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-90, -560), (90, -560), (170, -60), (-170, -60)], H("#E2553F"), lw=11); [rrect(cr, q, -240, 74, 220, 12, H("#3E7FD8"), lw=10) for q in (-84, 10)]; [rrect(cr, q, -60, 92, 60, 16, H("#F2C230"), lw=10) for q in (-94, 4)]
    poly(cr, [(-150, -580), (150, -580), (84, -230), (-84, -230)], H("#3E7FD8"), lw=11); rrect(cr, -88, -262, 176, 42, 8, H("#F2C230"), lw=9); estrela(cr, 0, -450, 62, H("#F2C230"), stroke=True)
    for l in (-1, 1): B._tubo(cr, [(l * 140, -540), (l * 214, -420), (l * 100, -290)], 62, H("#3E7FD8")); circ(cr, l * 100, -290, 40, H("#F2C230"), lw=9)
    rrect(cr, -84, -760, 168, 180, 40, H("#F0C09A"), lw=11); rrect(cr, -90, -720, 180, 58, 20, H("#E2553F"), lw=9); [ellipse(cr, q, -690, 19, 14, (1, 1, 1), lw=6) for q in (-38, 38)]; cr.new_path(); cr.move_to(-88, -716); cr.curve_to(-90, -800, 90, -810, 88, -716); cr.curve_to(40, -760, -20, -764, -88, -716); B.fill_stroke(cr, H("#2A1D1A"), lw=10); linha(cr, [(-26, -616), (30, -622)], B.LINHA, 9); cr.restore()


# ================================================================ a noite do telefonema
def quarto12(porta_=0.0):
    """quarto do Nino, de noite. porta_ = quanto a porta esta aberta (faixa de luz)."""
    def f(cr, t, d):
        papel(cr, "#4B5C9E", "#5567AC", "bola", 1470); tabuas(cr, 1470, "#5A4A72"); rodape(cr, 1476, "#8E9AC9")
        janela(cr, 90, 500, 330, 380, "#1E2A5E", mold="#C9D3F5"); circ(cr, 330, 600, 40, H("#FFF3C9"), stroke=False); [estrela(cr, a, b, 9, H("#C9D3F5")) for a, b in ((150, 580), (190, 780), (360, 800))]
        rrect(cr, 700, 640, 300, 24, 6, H("#8A6A9E"), lw=7); [rrect(cr, 716 + i * 46, 640 - h, 38, h, 4, H(c), lw=6) for i, (h, c) in enumerate(((120, "#C95F4A"), (100, "#F2C230"), (134, "#3FA3A0")))]; circ(cr, 920, 590, 48, H("#F2A03D"), lw=7); linha(cr, [(874, 590), (966, 590)], B.LINHA, 5)
        if porta_:
            rrect(cr, 700, 800, 330, 676, 8, H("#FFE9B0"), lw=9); poly(cr, [(700, 1476), (1030, 1476), (900, 1960), (240, 1960)], H("#FFE9B0"), stroke=False, alfa=.35); poly(cr, [(700, 800), (700 - 0 + 330 * (1 - porta_), 836), (700 + 330 * (1 - porta_), 1440), (700, 1476)], H("#6E7FC4"), lw=9)
    return f


def cama(cr, x, y, s=1.0, cor="#E2703A", quem=None, t=0.0):
    """cama vista de lado; quem(cr) desenha a cabeca no travesseiro antes do cobertor."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -430, -420, 60, 420, 14, H("#A8683C"), lw=10); rrect(cr, 380, -270, 50, 270, 14, H("#A8683C"), lw=10); rrect(cr, -400, -200, 800, 120, 20, (1, 1, 1), lw=10); rrect(cr, -370, -270, 260, 100, 44, H("#E9EDF7"), lw=9)
    if quem: cr.save(); cr.rectangle(-700, -1100, 1400, 1030); cr.clip(); quem(cr); cr.restore()                                       # nada do corpo aparece embaixo da cama
    q = 8 * sen(t * 2.2); cr.new_path(); cr.move_to(-130, -190); cr.curve_to(-130, -300 - q, 40, -330 - q, 180, -270 - q * .5); cr.curve_to(320, -250, 392, -230, 392, -170); cr.line_to(392, -60); cr.line_to(-150, -60); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H(cor), lw=10); cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); [linha(cr, [(i, -340), (i - 40, -40)], cla(H(cor), .30), 26) for i in range(-60, 460, 110)]; rrect(cr, -160, -200, 60, 160, 10, cla(H(cor), .55), stroke=False); cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke(); rrect(cr, -410, -90, 820, 50, 10, H("#C98350"), lw=9); cr.restore()


def quarto_chefe(cr, t, d):
    papel(cr, "#6A4C8E", "#7A5A9E", "listra", 1500); tabuas(cr, 1500, "#4B3560"); rrect(cr, 680, 420, 280, 330, 10, H("#C9A44A"), lw=10); rrect(cr, 712, 452, 216, 266, 4, H("#2F4F6F"), lw=7); estrela(cr, 820, 585, 74, H("#F2C230"), stroke=True); rrect(cr, 60, 1010, 210, 490, 10, H("#8A5238"), lw=9); poly(cr, [(90, 900), (240, 900), (210, 760), (120, 760)], H("#FFE9B0"), lw=9); rrect(cr, 154, 900, 22, 110, 4, H("#C9A44A"), lw=6); X._grad(cr, 165, 880, 20, 420, (1, .9, .6), .5, 0)


def celular(cr, x, y, s=1.0, rot=0.0, nome="CHEFE", sub="ligando...", cor="#23283A", t=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -190, -360, 380, 720, 50, H(cor), lw=13); rrect(cr, -164, -316, 328, 632, 26, H("#2F6F8E"), lw=7); circ(cr, 0, -130, 92, H("#F4F1EA"), lw=9); cr.new_path(); cr.arc(0, -84, 60, 3.14, 6.28); cr.close_path(); cr.set_source_rgb(*H("#6C7488")); cr.fill(); circ(cr, 0, -164, 34, H("#6C7488"), stroke=False)
    texto(cr, nome, 0, 40, 88, (1, 1, 1)); texto(cr, sub[:len(sub) - 3] + "." * (1 + int(t * 5) % 3), 0, 100, 44, H("#CFE6F8")); circ(cr, 0, 220, 58, H("#3FBF6B"), lw=9)
    for w, c in ((26, (1, 1, 1)),): cr.new_path(); cr.arc(0, 250, 46, 3.9, 5.5); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()


def vestiario(cr, t, d):
    """fundo da lanchonete: ganchos com o nome de cada um."""
    ceu_(cr, "#5B3A7A", "#5B3A7A"); [rrect(cr, -320 + i * 150, -300, 146, 1770, 4, H("#6A4690" if i % 2 else "#624086"), lw=5) for i in range(12)]; piso(cr, 1470, "#4B3A7A", "#5E4A94"); rrect(cr, 60, 560, 960, 90, 12, H("#C9814A"), lw=10)
    for x, n in ((240, "BIA"), (540, "MÃE"), (840, "LÉO")): rrect(cr, x - 84, 470, 168, 66, 10, H("#FFF6D8"), lw=7); texto(cr, n, x, 522, 52, B.LINHA); rrect(cr, x - 12, 590, 24, 70, 8, H("#C9CED8"), lw=7); cr.new_path(); cr.arc(x, 664, 26, 0, 3.14); cr.set_source_rgb(*B.LINHA); cr.set_line_width(24); cr.stroke_preserve(); cr.set_source_rgb(*H("#C9CED8")); cr.set_line_width(11); cr.stroke()


def avental(cr, x, y, s=1.0, rot=0.0, cor="#E85F8E", txt="24H"):
    """avental pendurado pela alca; (x, y) = onde pendura."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for w, c in ((22, B.LINHA), (10, H(cor))): cr.new_path(); cr.move_to(-70, 130); cr.curve_to(-60, 10, -20, 0, 0, 0); cr.curve_to(20, 0, 60, 10, 70, 130); cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
    cr.new_path(); cr.move_to(-84, 120); cr.line_to(84, 120); cr.curve_to(90, 220, 130, 250, 160, 270); cr.line_to(160, 560); cr.curve_to(60, 590, -60, 590, -160, 560); cr.line_to(-160, 270); cr.curve_to(-130, 250, -90, 220, -84, 120); cr.close_path(); B.fill_stroke(cr, H(cor), lw=11); rrect(cr, -90, 380, 180, 120, 16, cla(H(cor), .3), lw=8); texto(cr, txt, 0, 270, 84, (1, 1, 1), contorno=B.LINHA, lw=12); cr.restore()


# ================================================================ o bolo pra fora
def tigela(cr, x, y, s=1.0, cor="#F2879B", dentro=None, t=0.0, gira=0.0):
    """tigela gigante de massa; dentro(cr) = o que fica atras da borda da frente."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, -330, 400, 90, esc(H(cor), .3), lw=11); ellipse(cr, 0, -318, 370, 74, H("#FFE3A8"), lw=8)
    for i in range(4): cr.new_path(); cr.save(); cr.translate(0, -318); cr.scale(1, .2); cr.arc(0, 0, 80 + 72 * i, gira + i * .8, gira + i * .8 + 2.2); cr.restore(); cr.set_source_rgb(*H("#F2C97E")); cr.set_line_width(11); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if dentro: dentro(cr)
    cr.new_path(); cr.move_to(-400, -330); cr.curve_to(-390, -120, -260, 0, -140, 0); cr.line_to(140, 0); cr.curve_to(260, 0, 390, -120, 400, -330); cr.curve_to(300, -216, -300, -216, -400, -330); cr.close_path(); B.fill_stroke(cr, H(cor), lw=12); [circ(cr, q, -120 + abs(q) * -.12, 30, (1, 1, 1), stroke=False, alfa=.85) for q in (-220, -75, 75, 220)]; cr.restore()


def pia_bolo(cr, t, d):
    """a cozinha com cara de padaria: prateleira de forma, farinha no ar."""
    papel(cr, "#FBD3DC", "#F6C2CF", "bola", 1360); [rrect(cr, 60, q, 960, 30, 6, H("#C9814A"), lw=8) for q in (520, 800)]
    for i, (c, h) in enumerate((("#C9CED8", 130), ("#4FA3E3", 170), ("#F2C230", 110), ("#C9CED8", 150), ("#7DBB6A", 130))): rrect(cr, 100 + i * 190, 520 - h, 120, h, 16, H(c), lw=8); rrect(cr, 92 + i * 190, 520 - h, 136, 26, 8, cla(H(c), .3), lw=7)
    for i in range(4): cr.save(); cr.translate(180 + i * 240, 800); rrect(cr, -84, -70, 168, 70, 12, H(("#C9CED8", "#E2553F")[i % 2]), lw=8); rrect(cr, -96, -82, 192, 24, 8, H(("#E9EDF2", "#F08A78")[i % 2]), lw=7); cr.restore()
    rrect(cr, -320, 1356, 1740, 700, 6, H("#E9D3BE"), lw=11); [circ(cr, (i * 173) % 1100, 1420 + (i * 67) % 300, 20 + 9 * (i % 4), (1, 1, 1), stroke=False, alfa=.6) for i in range(16)]


def farinha(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-190, 0); cr.curve_to(-220, -200, -200, -380, -180, -470); cr.line_to(180, -470); cr.curve_to(200, -380, 220, -200, 190, 0); cr.close_path(); B.fill_stroke(cr, H("#FFF9EC"), lw=12); rrect(cr, -184, -350, 368, 170, 4, H("#4FA3E3"), lw=9); texto(cr, "FARINHA", 0, -240, 84, (1, 1, 1)); ellipse(cr, 0, -470, 180, 34, H("#E9DDC4"), lw=10); ellipse(cr, 0, -466, 150, 22, (1, 1, 1), stroke=False); cr.restore()


def forno(abre):
    """fogao de frente com o forno aceso; abre(t) 0..1 baixa a tampa."""
    def f(cr, t, d):
        pia_bolo(cr, t, d); rrect(cr, 90, 700, 900, 1000, 20, H("#F4F7FA"), lw=12); rrect(cr, 90, 700, 900, 110, 20, H("#C9CED8"), lw=10); [circ(cr, 220 + i * 160, 756, 32, H("#3C3A45"), lw=8) for i in range(5)]; k = abre(t); rrect(cr, 170, 870, 740, 620, 24, H("#4A1F1A"), lw=12); X._grad(cr, 540, 1420, 40, 480, (1, .55, .15), .85, 0); [linha(cr, [(180, 1300 - q), (900, 1300 - q)], H("#8A5A48"), 11) for q in (0, 260)]; [linha(cr, [(220 + i * 80, 1470), (240 + i * 80, 1440 + 10 * sen(tg(t) * 20 + i))], H("#FFB238"), 20) for i in range(9)]
        if k < .99: rrect(cr, 170, 870 + 620 * k, 740, 620 * (1 - k) + 10, 24, H("#6E4A44"), lw=12); (rrect(cr, 260, 940 + 560 * k, 560, 400 * (1 - k), 16, H("#FFB65A"), lw=9) if k < .8 else None)
        if k > 0: rrect(cr, 130, 1480, 820, 60 + 60 * k, 18, H("#DDE2EA"), lw=12); rrect(cr, 330, 1506 + 40 * k, 420, 34, 16, H("#8A93A6"), lw=8)
    return f


def janela_bolo(cr, t, d):
    """a janela da casa 12 virou lojinha: toldo, placa e balcao."""
    ceu_(cr, "#FFD479", "#FFD479"); [linha(cr, [(-300, 200 + i * 170), (1400, 200 + i * 170)], H("#F2C262"), 9) for i in range(9)]; rrect(cr, 130, 560, 820, 640, 10, (1, 1, 1), lw=12); rrect(cr, 170, 600, 740, 600, 4, H("#B9E0D6"), lw=9); [rrect(cr, 190, q, 700, 20, 4, H("#C9814A"), lw=7) for q in (800,)]; [bolo_festa(cr, x, 796, .28, 0) for x in (300, 780)]
    for i in range(8): cr.new_path(); x0 = 70 + i * 117.5; cr.move_to(x0 + 14, 400); cr.line_to(x0 + 103.5, 400); cr.line_to(x0 + 117.5, 590); cr.curve_to(x0 + 110, 650, x0 + 8, 650, x0, 590); cr.close_path(); B.fill_stroke(cr, H("#E2553F" if i % 2 else "#FFFFFF"), lw=9)
    rrect(cr, 190, 262, 700, 140, 22, H("#7A3E9E"), lw=11); texto(cr, "BOLO DO PAI", 540, 362, 106, (1, 1, 1)); rrect(cr, 90, 1190, 900, 70, 14, H("#C9814A"), lw=11); rrect(cr, 130, 1250, 820, 500, 4, H("#F2C262"), lw=9)


# ================================================================ a rua sem entender, a janta, o escorregador
def muro_viz(cr, t, d):
    """calcada dos vizinhos: muro baixo, casa amarela 12 la atras."""
    ceu_(cr, "#7FC9EE", "#E6F6F2"); nuvens(230, 3)(cr, t, d); casinha(cr, 250, 1180, 580, 480, "#FFD479", "#C9603C", "#2F8F7E", 12); arvore(cr, 60, 1200, 1.3); arvore(cr, 1010, 1200, 1.5, "#58A06A"); rrect(cr, -320, 1130, 1740, 340, 4, H("#E9B08E"), lw=9); rrect(cr, -340, 1100, 1780, 46, 10, H("#FFF1D0"), lw=9)
    for i in range(10): rrect(cr, -300 + i * 180 + 90 * 0, 1210, 150, 70, 8, H("#DB9C78"), lw=6); rrect(cr, -210 + i * 180, 1310, 150, 70, 8, H("#DB9C78"), lw=6)
    faixa(cr, 1470, "#EADCC4"); faixa(cr, 1600, "#CDBFA9")


def porquinho(cr, x, y, s=1.0, rot=0.0):
    c = H("#F29BB0"); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [rrect(cr, q, -50, 60, 60, 14, esc(c, .1), lw=9) for q in (-130, 70)]; ellipse(cr, 0, -140, 200, 140, c, lw=12); poly(cr, [(90, -250), (150, -320), (170, -220)], c, lw=9); ellipse(cr, 196, -140, 46, 58, cla(c, .25), lw=10); [ellipse(cr, 190 + q, -140, 7, 13, B.LINHA, stroke=False) for q in (-6, 22)]; circ(cr, 120, -186, 13, B.LINHA, stroke=False); rrect(cr, -50, -286, 100, 18, 8, esc(c, .5), lw=6); cr.new_path(); cr.arc(-206, -170, 30, .5, 5.2); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); cr.restore()


def janta12(cr, t, d):
    papel(cr, "#F7D48A", "#F2C672", "flor", 1470); tabuas(cr, 1470, "#A8683C"); rodape(cr, 1476); quadro(cr, 230, 640, 260, 300, "#CFE6F8", des=lambda c: (circ(c, 0, 90, 100, H("#7DBB6A"), lw=6), circ(c, 40, -60, 34, H("#FFE58A"), lw=5))); janela(cr, 720, 470, 290, 340, "#1E2A5E", cort="#E2703A"); circ(cr, 880, 570, 32, H("#FFF3C9"), stroke=False); lustre(cr, 540, -20, .03 * sen(tg(t) * 1.6), 1.5)


def mesa12(cr, y=1330):
    ellipse(cr, 540, y, 470, 74, H("#C9814A"), lw=11); rrect(cr, 480, y + 60, 120, 330, 8, H("#A8683C"), lw=9); ellipse(cr, 540, y + 396, 210, 36, H("#A8683C"), lw=9); ellipse(cr, 540, y - 6, 440, 62, H("#DD9A60"), stroke=False)


def grafico(cr, t, d):
    """o dinheiro caindo num grafico gigante: vira escorregador."""
    ceu_(cr, "#FFFDF4", "#F4EEDC"); [linha(cr, [(-300, 260 + i * 130), (1400, 260 + i * 130)], H("#CFE0EA"), 6) for i in range(13)]; [linha(cr, [(-160 + i * 130, 0), (-160 + i * 130, 1900)], H("#CFE0EA"), 6) for i in range(12)]; linha(cr, [(110, 220), (110, 1660), (1060, 1660)], B.LINHA, 18); poly(cr, [(110, 170), (76, 236), (144, 236)], B.LINHA, lw=4); texto(cr, "R$", 200, 280, 100, H("#2E8B57"))


GRAF = [(170, 520), (330, 600), (430, 780), (620, 850), (720, 1080), (880, 1180), (1010, 1440)]                                                                                                # pontos da linha que desce


def ponto_graf(u):
    """ponto e angulo da linha que desce, u = 0..1."""
    u = min(.999, max(0, u)) * (len(GRAF) - 1); i = int(u); a, b = GRAF[i], GRAF[i + 1]; k = u - i; return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, math.atan2(b[1] - a[1], b[0] - a[0])


# ================================================================ o final: predio cortado, casas esquisitas, carta, tv
def predio(quem):
    """predio de brinquedo cortado ao meio: 2 x 2 apartamentos; quem(cr, i, x0, y0, w, h) desenha dentro de cada um."""
    def f(cr, t, d):
        ceu_(cr, "#7FC9EE", "#E6F6F2"); nuvens(180, 3)(cr, t, d); poly(cr, [(40, 330), (540, 130), (1040, 330)], H("#C9603C"), lw=12); rrect(cr, 60, 320, 960, 1130, 4, H("#FFF6E4"), lw=12)
        for i in range(4):
            x0, y0 = 90 + 462 * (i % 2), 356 + 544 * (i // 2); cr.save(); cr.rectangle(x0, y0, 438, 510); cr.clip(); cr.set_source_rgb(*H(("#F7B48A", "#BFE6DC", "#C9B8E8", "#F7E08A")[i])); cr.paint()
            for q in range(6): rrect(cr, x0 + q * 84, y0, 36, 520, 0, H(("#F2A373", "#A6D9CC", "#BBA7E0", "#F2D46E")[i]), stroke=False)
            rrect(cr, x0 - 10, y0 + 440, 470, 90, 0, H(("#A8683C", "#C08A5A", "#9A6A44", "#B5794A")[i]), lw=7); quem(cr, i, x0, y0, 438, 510, t); cr.restore(); cr.new_path(); cr.rectangle(x0, y0, 438, 510); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke()
        faixa(cr, 1450, "#A9C77A"); faixa(cr, 1560, "#8FB562")
    return f


def janela_reg(dentro, parede="#F2A0A8", noite=False):
    """janela grande de uma casa qualquer: dentro(cr, t) acontece la dentro."""
    def f(cr, t, d):
        ceu_(cr, parede, parede)
        for j in range(12):
            for i in range(8): rrect(cr, -240 + i * 210 + 105 * (j % 2), 40 + j * 160, 200, 150, 8, esc(H(parede), .06), lw=5)
        rrect(cr, 110, 330, 860, 960, 14, (1, 1, 1), lw=13); rrect(cr, 156, 376, 768, 868, 6, H("#FFF1C9"), lw=9); cr.save(); cr.rectangle(160, 380, 760, 860); cr.clip(); dentro(cr, t); cr.restore(); cr.new_path(); cr.rectangle(158, 378, 764, 864); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke(); rrect(cr, 70, 1270, 940, 60, 14, H("#FFF6E4"), lw=12); rrect(cr, 150, 1330, 780, 100, 14, H("#B5683C"), lw=11); [circ(cr, 200 + i * 97, 1316 - 16 * (i % 2), 44, H(("#E2553F", "#F7C948", "#F2879B")[i % 3]), lw=8) for i in range(8)]
    return f


def carta(cr, x, y, s=1.0, rot=0.0, cor="#FFFDF4", selo="#E2553F", txt=None):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -170, -110, 340, 220, 12, H(cor), lw=10); cr.new_path(); cr.move_to(-164, -104); cr.line_to(0, 26); cr.line_to(164, -104); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    circ(cr, 0, 22, 30, H(selo), lw=8)
    if txt: texto(cr, txt, 0, 92, 46, B.LINHA)
    cr.restore()


def porta_carta(cr, t, d):
    """a porta de casa por dentro, com a fenda de carta e o capacho."""
    papel(cr, "#F7B48A", "#F2A373", "listra", 1560); tabuas(cr, 1560, "#A8683C"); rrect(cr, 190, 60, 700, 1510, 12, H("#FFF6E4"), lw=11); rrect(cr, 236, 110, 608, 1454, 6, H("#4E9C8E"), lw=10); [rrect(cr, 300, y, 480, h, 12, esc(H("#4E9C8E"), .14), lw=8) for y, h in ((180, 420), (1080, 400))]; circ(cr, 770, 860, 40, H("#F7C948"), lw=9); rrect(cr, 330, 760, 340, 110, 14, H("#E8B23C"), lw=10); rrect(cr, 362, 800, 276, 34, 8, H("#3A2230"), lw=7)


def tv12(tela):
    """a tv da sala de noite; tela(cr) desenha em (-330..330, -230..230)."""
    def f(cr, t, d):
        ceu_(cr, "#3A2C66", "#54408A"); [rrect(cr, -320 + i * 150, -300, 70, 1800, 0, H("#443474"), stroke=False) for i in range(12)]; tabuas(cr, 1470, "#5A3E62"); X._grad(cr, 540, 760, 120, 820, (.75, .9, 1), .5, 0); rrect(cr, 130, 1180, 820, 300, 14, H("#8A5238"), lw=11); [rrect(cr, 170 + i * 380, 1230, 340, 200, 10, H("#6E4028"), lw=8) for i in range(2)]
        [linha(cr, [(540, 420), (540 + q, 250)], B.LINHA, 13) for q in (-110, 110)]; [circ(cr, 540 + q, 246, 18, H("#E2553F"), lw=7) for q in (-110, 110)]; rrect(cr, 140, 420, 800, 720, 60, H("#E2703A"), lw=13); rrect(cr, 190, 480, 700, 500, 50, H("#23283A"), lw=11); cr.save(); cr.new_path(); B.rrect_path(cr, 204, 494, 672, 472, 42); cr.clip(); cr.translate(540, 730); tela(cr, t); cr.restore(); [circ(cr, 660 + i * 90, 1056, 30, H("#FFF1D0"), lw=9) for i in range(3)]; [linha(cr, [(230 + i * 34, 1020), (230 + i * 34, 1096)], B.LINHA, 9) for i in range(9)]; [rrect(cr, q, 1140, 60, 44, 8, H("#3C3A45"), lw=8) for q in (240, 780)]
    return f
