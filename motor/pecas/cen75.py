"""Cenarios e objetos feitos SO para 'Quem levanta a parede' (N75): tijolo, parede que cresce fiada por fiada, a marca da mao de quem levantou (lilas com flor = vo; laranja = pai; verde = Nino),
casa cortada ao meio, obra subindo, geladeira que nao abre, sofa que derruba, chuveiro de cinco minutos, portao da casa com a janela da vo em cima, mural do portao, planta, quintal, parede que cai, carro amassado,
madrugada, sombra na parede, quartinho pronto, nascer do sol, janela da vo. Cenario = f(cr, t, d), folga de 300 px."""
from palco import *
import cen70 as S70, cen61 as S, cen69 as C9
from cen70 import ceu_, faixa, janela, arvore
from cen61 import papel, tabuas, rodape, piso, quadro
from cen69 import mix, clarao, estrelas69
H = hexc; val = lambda q, t: q(t) if callable(q) else q
TIJ, MASSA, LILAS, LARANJA, VERDE = "#DB7048", "#D8D0C8", "#A673E0", "#F2853A", "#4FBF6B"
hx = lambda c: "#" + "".join(f"{int(round(min(1, max(0, q)) * 255)):02X}" for q in c)
sorte = lambda i, j=0.0: sen(i * 12.9898 + j * 78.233) * 43758.5453 % 1


# ================================================================ tijolo, massa e ferramenta
def tijolo75(cr, x, y, s=1.0, rot=0.0, cor=TIJ, lw=10):
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-94, -34), (-70, -64), (112, -64), (90, -34)], cla(c, .30), lw=lw); poly(cr, [(90, -34), (112, -64), (112, 18), (90, 48)], esc(c, .24), lw=lw); rrect(cr, -94, -36, 184, 86, 8, c, lw=lw)
    [rrect(cr, -68 + i * 48, -10, 32, 34, 9, esc(c, .36), lw=lw * .55) for i in range(3)]; linha(cr, [(-78, -24), (-34, -24)], cla(c, .5), 7); cr.restore()


def fiadas75(nx, ny, tw=132, th=66):
    """lista (x, y, largura) dos tijolos, de baixo pra cima, com meia peca nas pontas das fiadas impares. (0, 0) = canto de baixo a esquerda."""
    r = []
    for j in range(ny):
        ws = [tw] * nx if j % 2 == 0 else [tw / 2] + [tw] * (nx - 1) + [tw / 2]; x = 0
        for w in ws: r.append((x, -(j + 1) * th, w)); x += w
    return r


def parede75(cr, x, y, nx, ny, k=1.0, tw=132, th=66, cor=TIJ, torto=0.0, vao=None, lw=7, massa=MASSA):
    """parede de tijolo; k 0..1 = quanto ja subiu. torto = cada fiada escorrega. vao = (x0, x1, y0, y1) sem tijolo, em px a partir do canto. Devolve (x, y) do proximo tijolo."""
    fs = fiadas75(nx, ny, tw, th); n = int(len(fs) * min(1, max(0, k)) + 1e-6); c = H(cor)
    for q, (a, b, w) in enumerate(fs[:n]):
        j = int(-b / th) - 1; X_ = x + a + torto * (j * j * .45 + 5 * sen(j * 2.1)); Y_ = y + b
        if vao and a + w > vao[0] + 4 and a < vao[1] - 4 and b + th > vao[2] + 4 and b < vao[3] - 4: continue
        rrect(cr, X_, Y_, w, th, 3, H(massa), lw=lw); cc = cla(c, .12) if (q * 7 + j * 3) % 5 == 0 else esc(c, .08) if (q * 5 + j) % 4 == 0 else c; rrect(cr, X_ + 7, Y_ + 6, w - 14, th - 12, 7, cc, lw=lw * .6); w > tw * .7 and linha(cr, [(X_ + 20, Y_ + 17), (X_ + w * .42, Y_ + 17)], cla(cc, .35), 5)
    if n < len(fs): a, b, w = fs[n]; j = int(-b / th) - 1; return x + a + w / 2 + torto * (j * j * .45 + 5 * sen(j * 2.1)), y + b + th / 2
    return x + nx * tw / 2, y - ny * th


def pilha75(cr, x, y, n=9, s=.62):
    """monte de tijolo arrumado."""
    q = 0
    for j, m in enumerate((4, 3, 2, 1)):
        for i in range(m):
            if q < n: tijolo75(cr, x + (i - (m - 1) / 2) * 196 * s + 6 * sen(q * 2), y - 48 * s - j * 86 * s, s, .03 * sen(q * 1.7)); q += 1


def colher75(cr, x, y, s=1.0, rot=0.0, massa=True, cabo="#C98A4E"):
    """colher de pedreiro. (x, y) = a mao no cabo; a lamina aponta pra direita."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(20, 0), (74, -4), (96, 26)], c, w) for c, w in ((B.LINHA, 26), (H("#C9CED8"), 11))]; poly(cr, [(84, 22), (176, -26), (300, 28), (176, 74)], H("#D5DAE4"), lw=11); linha(cr, [(120, 20), (250, 26)], (1, 1, 1), 8)
    if massa: cr.new_path(); cr.move_to(110, 6); cr.curve_to(130, -70, 230, -74, 268, 14); cr.curve_to(240, 34, 140, 32, 110, 6); cr.close_path(); B.fill_stroke(cr, H(MASSA), lw=9)
    rrect(cr, -70, -20, 112, 40, 18, H(cabo), lw=10); cr.restore()


def saco75(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-104, 0); cr.curve_to(-122, -70, -112, -170, -96, -226); cr.line_to(96, -226); cr.curve_to(112, -170, 122, -70, 104, 0); cr.close_path(); B.fill_stroke(cr, H("#CFC6BE"), lw=11); poly(cr, [(-96, -226), (-80, -262), (80, -262), (96, -226)], H("#E6DED6"), lw=10); rrect(cr, -104, -158, 208, 74, 4, H("#3E7FB8"), lw=8); texto(cr, "CIMENTO", 0, -108, 38, (1, 1, 1)); cr.restore()


def carrinho75(cr, x, y, s=1.0, cheio=True, vira=1):
    cr.save(); cr.translate(x, y); cr.scale(s * vira, s); cheio and [tijolo75(cr, -70 + (q % 3) * 92 + 14 * (q // 3), -236 - 56 * (q // 3), .5, .2 * sen(q * 3)) for q in range(5)]; [linha(cr, p, c, w) for c, w in ((B.LINHA, 34), (H("#5A5470"), 17)) for p in ([(-300, -196), (-150, -130), (150, -60)], [(-90, -70), (-110, -10)], [(-150, -10), (-70, -10)])]; poly(cr, [(-160, -212), (190, -212), (124, -78), (-94, -78)], H("#3FA796"), lw=12); linha(cr, [(-130, -188), (160, -188)], cla(H("#3FA796"), .4), 9); circ(cr, 160, -44, 48, H("#3B3650"), lw=11); circ(cr, 160, -44, 19, H("#C9CED8"), lw=7); cr.restore()


def capacete75(cr, v, t, d, cor=LARANJA, dy=0.0, a=1.0):
    """capacete de obra na cabeca de v."""
    x, y = v.cabeca(t, d)[:2]; s = (v.s(t, d) if callable(v.s) else v.s); capa_xy75(cr, x, y - (64 + dy) * s, s * a, cor)


def capacete_incl75(cr, v, t, d, x, y, graus, cor=LARANJA):
    """o capacete quando o corpo todo esta inclinado: gira junto, pelo pe (x, y)."""
    cr.save(); cr.translate(x, y); cr.rotate(math.radians(graus)); cr.translate(-x, -y); capacete75(cr, v, t, d, cor); cr.restore()


def capa_xy75(cr, x, y, s=1.0, cor=LARANJA, rot=0.0):
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.new_path(); cr.move_to(-138, 12); cr.curve_to(-140, -112, -70, -152, 0, -152); cr.curve_to(70, -152, 140, -112, 138, 12); cr.close_path(); B.fill_stroke(cr, c, lw=11 / 1); cr.new_path(); cr.move_to(-30, 6); cr.curve_to(-34, -100, -26, -146, 0, -152); cr.curve_to(26, -146, 34, -100, 30, 6); cr.close_path(); B.fill_stroke(cr, cla(c, .28), lw=9); rrect(cr, -164, -6, 328, 36, 18, esc(c, .10), lw=11); cr.restore()


def mao75(cr, x, y, s=1.0, cor=LILAS, rot=0.0, flor=False, luz=0.0, a=1.0, t=0.0, peq=False):
    """a marca da mao de quem levantou a parede. flor = a mao da vo. luz 0..1 = acende."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if luz > .01:
        g = cairo.RadialGradient(0, -20, 0, 0, -20, 360); g.add_color_stop_rgba(0, *cla(c, .55), .85 * luz); g.add_color_stop_rgba(.4, *cla(c, .35), .45 * luz); g.add_color_stop_rgba(1, *c, 0); cr.set_source(g); cr.arc(0, -20, 360, 0, 6.3); cr.fill()
        for i in range(12): q = i * .5236 + t * .5; r = 190 + 16 * sen(t * 11 + i * 2); linha(cr, [(r * math.cos(q), -20 + r * sen(q)), ((r + 58) * math.cos(q), -20 + (r + 58) * sen(q))], cla(c, .6), 13)
    cr.push_group(); cr.set_line_cap(cairo.LINE_CAP_ROUND); k = .86 if peq else 1
    for lw, q in ((13, B.LINHA), (0, cla(c, .22 * luz))):
        cr.set_source_rgb(*q)
        for (a0, b0), (a1, b1), w in (((-40, 6), (-62, -78 * k), 30), ((-14, -4), (-22, -118 * k), 32), ((16, -4), (22, -122 * k), 32), ((44, 8), (60, -84 * k), 29), ((44, 56), (104, -2), 33)): cr.new_path(); cr.move_to(a0, b0); cr.line_to(a1, b1); cr.set_line_width(w + 2 * lw); cr.stroke()
        cr.new_path(); cr.save(); cr.translate(2, 42); cr.scale(66 + lw, 62 + lw); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.fill()
    if flor: [circ(cr, 2 + 23 * math.cos(q), 44 + 23 * sen(q), 16, (1, .97, .86), stroke=False) for q in [i * 1.2566 - 1.57 for i in range(5)]]; circ(cr, 2, 44, 13, H("#F7C948"), stroke=False)
    cr.pop_group_to_source(); cr.paint_with_alpha(a); cr.restore()


def letras75(cr, txt, x, y, tam, cor=(1, 1, 1), t=0.0, pernas=False, rot=0.0, esp=.72, borda=.17, salta=0.0):
    """palavra que sai da boca, letra por letra, com contorno grosso. pernas = letrinha com perninha, andando."""
    n = len(txt); cr.save(); cr.translate(x, y); cr.rotate(rot)
    for i, l in enumerate(txt):
        X_ = (i - (n - 1) / 2) * tam * esp; Y_ = -salta * abs(sen(t * 9 + i * .9))
        if pernas: [linha(cr, [(X_ + z * tam * .15, Y_ - 4), (X_ + z * tam * .15 + tam * .13 * sen(t * 17 + i + (z > 0) * 3.14), tam * .30)], B.LINHA, tam * .09) for z in (-1, 1)]
        cr.save(); cr.translate(X_, Y_); cr.rotate(.10 * sen(t * 7 + i * 1.7))
        for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)): texto(cr, l, a * tam * borda * .5, b * tam * borda * .5, tam, B.LINHA)
        texto(cr, l, 0, 0, tam, cor); cr.restore()
    cr.restore()


# ================================================================ a rua com as casas cortadas ao meio
def _abajur(cr, x, y, s, liga, cor="#F7C948", rot=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 0, 70, 16, H("#5A4A6A"), lw=9); [linha(cr, [(0, -6), (0, -330)], c, w) for c, w in ((B.LINHA, 26), (H("#C98A4E"), 12))]; cr.translate(0, -330); cr.rotate(rot); liga > .05 and clarao(0, 30, 330, liga)(cr, 0, 1); poly(cr, [(-60, -110), (60, -110), (106, 24), (-106, 24)], H(cor) if liga > .3 else esc(H(cor), .35), lw=11); linha(cr, [(-70, -40), (-88, 8)], cla(H(cor), .4), 8); cr.restore()


def poltrona75(cr, x, y, s=1.0, cor="#3FA796", vira=1):
    """poltrona de frente. (x, y) = chao no meio."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s * vira, s); [rrect(cr, q, -40, 34, 40, 8, H("#8A5238"), lw=9) for q in (-150, 116)]; rrect(cr, -150, -420, 300, 330, 70, c, lw=12); rrect(cr, -130, -206, 260, 120, 26, cla(c, .2), lw=10); [rrect(cr, q, -262, 84, 226, 38, esc(c, .08), lw=12) for q in (-206, 122)]; rrect(cr, -128, -98, 256, 62, 12, esc(c, .14), lw=10); cr.restore()


def comodo75(cr, x, y, w, h, parede, chao, dentro=None, tipo="flor"):
    """um comodo visto de fora, com a parede da frente cortada. dentro = f(cr) com (0, 0) = meio do chao."""
    cr.save(); cr.rectangle(x, y, w, h); cr.clip(); rrect(cr, x, y, w, h, 0, H(parede), stroke=False); p = cla(H(parede), .22)
    if tipo == "listra": [rrect(cr, x + q, y, 34, h, 0, p, stroke=False) for q in range(0, int(w), 76)]
    else: [circ(cr, x + 40 + i * 92 + 46 * (j % 2), y + 44 + j * 84, 11, p, stroke=False) for j in range(int(h / 84) + 1) for i in range(int(w / 92) + 1)]
    rrect(cr, x, y + h - 74, w, 80, 0, H(chao), lw=8); [linha(cr, [(x + q, y + h - 70), (x + q - 24, y + h)], esc(H(chao), .2), 5) for q in range(60, int(w) + 60, 110)]
    if dentro: cr.save(); cr.translate(x + w / 2, y + h - 34); dentro(cr); cr.restore()
    cr.restore(); rrect(cr, x, y, w, h, 0, None, lw=22, stroke=True) if False else [linha(cr, p_, B.LINHA, 20) for p_ in ([(x, y), (x + w, y)], [(x, y + h), (x + w, y + h)], [(x, y), (x, y + h)], [(x + w, y), (x + w, y + h)])]; [linha(cr, p_, H("#F4EADB"), 9) for p_ in ([(x, y), (x + w, y)], [(x, y + h), (x + w, y + h)], [(x, y), (x, y + h)], [(x + w, y), (x + w, y + h)])]


def rua_corte75(cr, t, d, quem=(None,) * 4):
    """dois sobrados cortados ao meio, quatro comodos, cada dono mandando no seu."""
    ceu_(cr, "#7FCDF0", "#FFF1D6", 1500); nuvens(120, 4, 90, 1.2)(cr, t, d); faixa(cr, 1700, "#8E88AE"); faixa(cr, 1660, "#D9D2E4", 60); [linha(cr, [(q, 1840), (q + 110, 1840)], H("#F4E3A8"), 15) for q in range(-300, 1400, 230)]
    for x, tel in ((-6, "#C8553D"), (548, "#4E6A9A")): poly(cr, [(x - 40, 452), (x + 60, 300), (x + 480, 300), (x + 580, 452)], H(tel), lw=12); [linha(cr, [(x - 10 + q * 22, 400 - q * 46), (x + 550 - q * 22, 400 - q * 46)], esc(H(tel), .2), 7) for q in range(2)]; rrect(cr, x + 360, 236, 64, 110, 4, H("#B98A6A"), lw=9)
    for i, (x, y, p, c, tp) in enumerate(((-6, 452, "#F2A6B8", "#A8583A", "flor"), (548, 452, "#8FD0C4", "#8A5238", "listra"), (-6, 1056, "#9AB8EC", "#B87A4A", "listra"), (548, 1056, "#F4C76A", "#7A4A5E", "flor"))): comodo75(cr, x, y, 538, 604, p, c, quem[i] and (lambda cr, i=i: quem[i](cr, t, d)), tp)


def sala_jair75(cr, t, d, luz=1.0, cort=1.0):
    """a sala que o seu Jair levantou: lustre, cortina e janela obedecem."""
    papel(cr, "#6FB7A6", "#7DC4B3", "listra", 1420); tabuas(cr, 1420, "#A8623E"); rodape(cr, 1420, "#FFF6E4"); x0 = 700
    rrect(cr, x0, 520, 300, 420, 8, (1, 1, 1), lw=11); rrect(cr, x0 + 24, 544, 252, 372, 4, H("#9BD8F4"), lw=8); circ(cr, x0 + 200, 640, 46, H("#FFE58A"), stroke=False); linha(cr, [(x0 + 150, 544), (x0 + 150, 916)], (1, 1, 1), 12)
    [linha(cr, [(x0 - 60, 500), (x0 + 360, 500)], c, w) for c, w in ((B.LINHA, 30), (H("#C98A4E"), 15))]; w = 176 - 100 * cort
    for l in (0, 1): a = x0 - 20 if l == 0 else x0 + 320 - w; rrect(cr, a, 500, w, 470, 10, H("#E2553F"), lw=11); [linha(cr, [(a + q * w / 4, 520), (a + q * w / 4, 950)], esc(H("#E2553F"), .2), 6) for q in (1, 2, 3)]
    [linha(cr, [(300, -300), (300, 330)], c, w_) for c, w_ in ((B.LINHA, 16), (H("#C9CED8"), 6))]; luz > .05 and clarao(300, 440, 560, .8 * luz)(cr, t, d); poly(cr, [(250, 330), (350, 330), (440, 450), (160, 450)], H("#F7C948"), lw=12); ellipse(cr, 300, 452, 70, 26, (1, 1, .85) if luz > .3 else H("#6A6480"), lw=9); quadro(cr, 130, 760, 170, 210, "#FFF1D0", "#8A5238", lambda cr: (circ(cr, 0, -10, 46, H("#EDBB97"), lw=7), rrect(cr, -56, 44, 112, 90, 20, H("#2E8B57"), lw=7)))


# ================================================================ a obra da vo: a casa subindo
def obra75(cr, t, d, k=1.0, andaime=True, maos=0.0, sol=None):
    """a casa inteira subindo tijolo por tijolo; k 0..1. maos 0..1 = as marcas lilas aparecem."""
    ceu_(cr, "#FFC79A", "#FFF0CF", 1500); [(cr.new_path(), cr.move_to(860, sol), cr.line_to(860 + 2300 * math.cos(q), sol + 2300 * sen(q)), cr.line_to(860 + 2300 * math.cos(q + .22), sol + 2300 * sen(q + .22)), cr.close_path(), cr.set_source_rgba(1, .97, .74, .55), cr.fill()) for i in range(14) for q in [i * .4488 + t * .5] if sol is not None]; circ(cr, 860, 470 if sol is None else sol, 120, H("#FFE58A"), stroke=False); [arvore(cr, q, 1540, s, c) for q, s, c in ((-90, 1.5, "#7CB46A"), (1170, 1.6, "#6DA85E"))]; faixa(cr, 1540, "#C9A27A"); faixa(cr, 1700, "#B98E66"); [ellipse(cr, q, 1620 + 40 * sen(q), 60, 12, H("#AD8159"), stroke=False) for q in range(-200, 1300, 190)]
    vs = [(110, 300, -470, -170), (450, 670, -560, 10), (110, 300, -1000, -720), (490, 680, -1000, -720)]
    x, y, nx, ny, tw, th = 150, 1560, 6, 16, 130, 66; fs = fiadas75(nx, ny, tw, th); n = int(len(fs) * min(1, k * 1.0001)); c = H("#F0A35E")
    if n: alt = -fs[min(n, len(fs)) - 1][1]; rrect(cr, x, y - alt, nx * tw, alt, 3, H("#C9917A"), lw=9)
    for q, (a, b, w) in enumerate(fs[:n]):
        if any(a + w > v[0] + 10 and a < v[1] - 10 and b + th > v[2] + 10 and b < v[3] - 10 for v in vs): continue
        j = int(-b / th) - 1; cc = H(TIJ) if (q * 7 + j * 3) % 5 else cla(H(TIJ), .14); rrect(cr, x + a, y + b, w, th, 3, H(MASSA), lw=6); rrect(cr, x + a + 6, y + b + 6, w - 12, th - 12, 6, cc, lw=4)
    topo_ = -fs[min(n, len(fs) - 1)][1] if n < len(fs) else ny * th + 40
    for i, (a, b, c0, d0) in enumerate(vs):
        if topo_ >= -c0: rrect(cr, x + a - 8, y + c0 - 8, b - a + 16, d0 - c0 + 16 if i != 1 else -c0 - 0, 6, H("#7A3E2E") if i == 1 else H("#BFE6F5"), lw=11); i != 1 and (linha(cr, [(x + (a + b) / 2, y + c0), (x + (a + b) / 2, y + d0)], (1, 1, 1), 10), linha(cr, [(x + a, y + (c0 + d0) / 2), (x + b, y + (c0 + d0) / 2)], (1, 1, 1), 10)); i == 1 and circ(cr, x + b - 30, y - 250, 13, H("#F7C948"), lw=6)
    if k >= .999: poly(cr, [(70, y - ny * th + 6), (200, y - ny * th - 190), (880, y - ny * th - 190), (1010, y - ny * th + 6)], H("#C8553D"), lw=13); [linha(cr, [(100 + q * 38, y - ny * th - 34 - q * 52), (980 - q * 38, y - ny * th - 34 - q * 52)], esc(H("#C8553D"), .2), 8) for q in range(3)]
    if andaime:
        for a, b in ((60, 150), (930, 1020)): [linha(cr, [(q, 1560), (q, y - topo_ - 130)], c_, w_) for q in (a, b) for c_, w_ in ((B.LINHA, 20), (H("#D9A05A"), 9))]; [linha(cr, [(a, 1500 - 180 * i), (b, 1410 - 180 * i)], H("#C98A4E"), 9) for i in range(int((topo_ + 60) / 180))]
        yb = y - topo_ + 40; rrect(cr, 30, yb, 1020, 26, 6, H("#D9A05A"), lw=9)
    if maos > 0: [(mao75(cr, x + a, y + b, .72 * min(1, max(0, maos * 9 - i)) * 1.0, LILAS, .3 * sen(i * 3), True, 0, 1, t), maos * 9 - i < 2.6 and [linha(cr, [(x + a + (76 + 30 * (maos * 9 - i)) * math.cos(z * .785), y + b + (76 + 30 * (maos * 9 - i)) * sen(z * .785)), (x + a + (104 + 42 * (maos * 9 - i)) * math.cos(z * .785), y + b + (104 + 42 * (maos * 9 - i)) * sen(z * .785))], (1, 1, 1), 12) for z in range(8)]) for i, (a, b) in enumerate(((390, -620), (60, -640), (735, -330), (400, -900), (60, -1090 + 40), (735, -860), (390, -130), (56, -90), (740, -640))) if maos * 9 - i > .05]


# ================================================================ geladeira
def pudim75(cr, x, y, s=1.0, t=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); q = 5 * sen(t * 14); ellipse(cr, 0, 4, 130, 22, (1, 1, 1), lw=9); cr.new_path(); cr.move_to(-96, 0); cr.line_to(-70 + q, -96); cr.curve_to(-40 + q, -112, 40 + q, -112, 70 + q, -96); cr.line_to(96, 0); cr.close_path(); B.fill_stroke(cr, H("#F2C25A"), lw=10); cr.new_path(); cr.move_to(-72 + q, -92); cr.curve_to(-40 + q, -114, 40 + q, -114, 72 + q, -92); cr.curve_to(70 + q, -60, 52 + q, -74, 40 + q, -58); cr.curve_to(20 + q, -40, 4 + q, -76, -14 + q, -60); cr.curve_to(-40 + q, -36, -56 + q, -70, -72 + q, -92); cr.close_path(); B.fill_stroke(cr, H("#A85A2A"), lw=9); cr.restore()


def geladeira75(cr, x, y, s=1.0, abre=0.0, t=0.0, treme=0.0, cor="#52BDB6", pudim=True):
    """geladeira antiga, de canto redondo; a porta abre pra direita. (x, y) = chao no meio."""
    c = H(cor); cr.save(); cr.translate(x + treme * 7 * sen(t * 47), y); cr.scale(s, s); [rrect(cr, q, -30, 50, 32, 8, H("#3B3650"), lw=9) for q in (-170, 120)]; rrect(cr, -210, -900, 420, 880, 70, esc(c, .10), lw=14)
    if abre > .02:
        rrect(cr, -176, -640, 352, 590, 26, H("#FFF6CE"), lw=11); clarao(0, -360, 460, .9 * min(1, abre * 1.5))(cr, t, 1); [linha(cr, [(-170, q), (170, q)], H("#BFD9DC"), 13) for q in (-440, -250)]; pudim and pudim75(cr, -30, -262, .92, t); rrect(cr, 70, -350, 60, 92, 10, H("#E2553F"), lw=8); rrect(cr, -130, -556, 56, 110, 14, H("#FFFFFF"), lw=8); [circ(cr, -20 + q * 54, -478, 28, H(("#E2553F", "#7DB957", "#F2A03D")[q]), lw=8) for q in range(3)]; rrect(cr, -140, -180, 280, 110, 14, H("#CFEAF0"), lw=8); [circ(cr, -90 + q * 60, -118, 26, H(("#7DB957", "#F2853A")[q % 2]), lw=7) for q in range(4)]
    rrect(cr, -196, -886, 392, 210, 54, c, lw=12); rrect(cr, 120, -800, 26, 84, 12, H("#E6EBF2"), lw=8); linha(cr, [(-150, -840), (-60, -840)], cla(c, .5), 12)
    w = 392 * (1 - .999 * abre) if abre < 1 else 0
    if abre <= .02: rrect(cr, -196, -664, 392, 630, 44, c, lw=12); rrect(cr, 120, -600, 28, 190, 13, H("#E6EBF2"), lw=9); linha(cr, [(-160, -620), (-160, -470)], cla(c, .5), 13); rrect(cr, -96, -430, 130, 160, 4, (1, 1, 1), lw=7, ); arvore(cr, -30, -290, .34, "#7DB957"); circ(cr, -30, -430, 13, H("#E2553F"), lw=6); mao75(cr, 60, -160, .62, LILAS, .1, True)
    else: a = abre * 1.75; ww = 392 * math.cos(a); bx = 196; k = 70 * sen(a); poly(cr, [(bx, -664), (bx - ww, -664 - k), (bx - ww, -34 + k), (bx, -34)], esc(c, .06), lw=12); ww < 0 and [rrect(cr, bx - ww - 150 * abs(ww) / 392 - 60, q, 150 * abs(ww) / 392, 60, 8, H("#EAF6F6"), lw=8) for q in (-520, -330, -160)]
    cr.restore()


def cozinha75(cr, t, d):
    papel(cr, "#F2917E", "#F5A08E", "bola" if False else "flor", 1000); rrect(cr, -320, 1000, 1740, 470, 0, H("#FFF1DC"), lw=8); [linha(cr, [(q, 1004), (q, 1466)], H("#EAD8BE"), 7) for q in range(-300, 1420, 110)]; piso(cr, 1470, "#4E6A9A", "#5D7BAE", 170, 120); rrect(cr, -320, 984, 1740, 34, 6, H("#8A5238"), lw=9)
    janela(cr, 40, 420, 250, 330, "#BDE8FA", cort="#FFF1D0"); quadro(cr, 930, 560, 190, 240, "#FFF6E4", "#8A5238", lambda cr: (circ(cr, -20, 10, 44, H("#F2A03D"), lw=7), circ(cr, 34, 34, 36, H("#7DB957"), lw=7))); rrect(cr, 820, 1120, 300, 40, 8, H("#C98A4E"), lw=10); rrect(cr, 850, 1160, 30, 330, 6, H("#A86A3A"), lw=9); [circ(cr, 900 + i * 62, 1092 - 26 * (i == 1), 36, H(("#E2553F", "#F2C230", "#7DB957")[i]), lw=8) for i in range(3)]


# ================================================================ sofa que derruba
def sofa75(cr, x, y, s=1.0, rot=0.0, cor="#F08A3C", coice=0.0):
    """(x, y) = chao no meio. rot gira em volta do pe de tras; coice 0..1 = os pes chutam."""
    c = H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); cr.translate(-250, 0); cr.rotate(rot); cr.translate(250, 0)
    for q, z in ((-290, 0), (262, 1)): cr.save(); cr.translate(q + 16, -70); cr.rotate(-.9 * coice * (1 if z else -1)); rrect(cr, -18, -10, 36, 84, 10, H("#7A4632"), lw=10); cr.restore()
    rrect(cr, -330, -470, 660, 330, 80, c, lw=14); [rrect(cr, q, -430, 300, 220, 46, cla(c, .14), lw=11) for q in (-306, 6)]; rrect(cr, -330, -210, 660, 140, 30, esc(c, .10), lw=13); [rrect(cr, q, -262, 296, 100, 34, cla(c, .26), lw=11) for q in (-302, 6)]; [rrect(cr, q, -330, 110, 260, 48, esc(c, .04), lw=13) for q in (-396, 286)]; [linha(cr, [(q, -300), (q + 40, -300)], cla(c, .5), 10) for q in (-370, 312)]
    cr.restore()


def sala75(cr, t, d):
    """sala de casa: parede azul, estante, tapete; a marca da mao da vo na parede."""
    papel(cr, "#3F7FA8", "#4A8CB6", "listra", 1360); tabuas(cr, 1360, "#8E5A3E"); rodape(cr, 1360, "#F4EBDD"); ellipse(cr, 540, 1600, 560, 130, H("#F2C230"), lw=11); ellipse(cr, 540, 1600, 470, 100, H("#F7D45E"), stroke=False)
    mao75(cr, 880, 620, .95, LILAS, .12, True); quadro(cr, 190, 560, 230, 290, "#FFF1D0", "#C98A4E", lambda cr: (rrect(cr, -90, 20, 180, 100, 0, H("#7DB957"), stroke=False), poly(cr, [(-60, 40), (0, -30), (60, 40)], H("#C8553D"), lw=7), rrect(cr, -46, 40, 92, 60, 0, H("#F6C65B"), lw=7))); [linha(cr, [(520, 430), (790, 430)], c, w) for c, w in ((B.LINHA, 34), (H("#C98A4E"), 18))]; [rrect(cr, 540 + i * 34, 414 - h, 28, h, 3, H(c), lw=6) for i, (h, c) in enumerate(((110, "#E2553F"), (90, "#F7C948"), (120, "#7DB957"), (96, "#F2879B"), (112, "#8E7CC9"), (84, "#F4EBDD")))]


# ================================================================ chuveiro de cinco minutos
def registro75(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); circ(cr, 0, 0, 34, H("#AEB6C6"), lw=10); cr.rotate(rot); [(cr.save(), cr.rotate(q * 1.5708), rrect(cr, -17, -96, 34, 96, 16, H("#DDE2EA"), lw=10), cr.restore()) for q in range(4)]; circ(cr, 0, 0, 30, H("#E2553F"), lw=9); cr.restore()


def relogio5_75(cr, x, y, s, seg, t=0.0):
    """marcador digital do banho. seg = segundos que faltam."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -190, -100, 380, 200, 30, H("#2E2A44"), lw=13); rrect(cr, -166, -76, 332, 152, 16, H("#171428"), lw=7); on = seg > .5 or int(t * 9) % 2 == 0; texto(cr, f"{int(seg) // 60}:{int(seg) % 60:02d}", 0, 46, 132, H("#6BE39A") if seg > 10 else H("#FF6A5A") if on else H("#5A2A3A")); cr.restore()


def banheiro75(cr, t, d, agua=1.0, rot=0.0, seg=300.0):
    """box de azulejo claro, chuveiro, registro que gira sozinho, relogio de cinco minutos, bilhete da vo."""
    rrect(cr, -320, -320, 1740, 2300, 0, H("#CDEAF2"), stroke=False)
    for j in range(-2, 13): [rrect(cr, -300 + i * 150, -10 + j * 130, 142, 122, 8, H("#DDF3F8") if (i + j) % 4 else H("#A9D8E8"), lw=5) for i in range(12)]
    faixa(cr, 1610, "#8FB6D0"); [linha(cr, [(q, 1614), (540 + (q - 540) * 1.8, 2100)], H("#7DA6C2"), 7) for q in range(-300, 1500, 150)]; [linha(cr, p, c, w) for c, w in ((B.LINHA, 38), (H("#C9CED8"), 20)) for p in ([(540, -300), (540, 330)],)]; poly(cr, [(470, 330), (610, 330), (690, 410), (390, 410)], H("#C9CED8"), lw=12); ellipse(cr, 540, 412, 150, 22, H("#9AA3B4"), lw=9)
    if agua > .02:
        for i in range(15):
            q = 408 + i * 19; f = ((t * 3.1 + sorte(i)) % 1); [linha(cr, [(q + (q - 540) * .55 * u / 1100, 430 + u), (q + (q - 540) * .55 * (u + 120) / 1100, 430 + min(1190, u + 120))], (.62, .85, .98) if i % 2 else (1, 1, 1), 12) for u in [((f + z / 5) % 1) * 1190 for z in range(5)] if sorte(i, 3) < agua + .3]
    elif int(t * 2.2) % 2 == 0 or True: u = (t * 1.6) % 1; cr.save(); ellipse(cr, 540, 436 + 700 * u * u, 13, 20, H("#7CC4F2"), lw=6); cr.restore()
    relogio5_75(cr, 850, 760, .86, seg, t); registro75(cr, 220, 900, .95, rot); mao75(cr, 220, 640, .74, LILAS, -.1, True)


# ================================================================ a sala que nao obedece o pai
def rebelde75(cr, t, d, vira=0.0, fecha=0.0, foge=0.0):
    """corredor verde: o abajur vira as costas, a cortina fecha na cara dele, a cadeira vai embora."""
    papel(cr, "#8E7CC9", "#9A89D2", "flor", 1400); tabuas(cr, 1400, "#B87A4A"); rodape(cr, 1400, "#F4EBDD"); x0 = 60; rrect(cr, x0, 480, 300, 400, 8, (1, 1, 1), lw=11); rrect(cr, x0 + 22, 502, 256, 356, 4, H("#BDE8FA"), lw=8); arvore(cr, x0 + 90, 856, .7); [linha(cr, [(x0 - 50, 462), (x0 + 350, 462)], c, w) for c, w in ((B.LINHA, 28), (H("#C98A4E"), 14))]; w = 70 + 116 * fecha
    for l in (0, 1): a = x0 - 20 if l == 0 else x0 + 320 - w; b = 30 * sen(t * 5.2 + l); poly(cr, [(a, 462), (a + w, 462), (a + w + b, 912), (a + b, 912)], H("#F2C230"), lw=11); [linha(cr, [(a + q * w / 3, 480), (a + q * w / 3 + b * .95, 890)], esc(H("#F2C230"), .18), 6) for q in (1, 2)]
    _abajur(cr, 900, 1520, 1.35, 1 - min(1, vira * 1.4), "#F2679B", .62 * vira); cr.save(); cr.translate(250 - 520 * foge, 1560); [linha(cr, [(z, -150), (z + 26 * sen(t * 26 + z) * (foge > 0) * (foge < 1), 0)], c, w_) for z in (-80, 80) for c, w_ in ((B.LINHA, 34), (H("#C98A4E"), 18))]; rrect(cr, -110, -186, 220, 46, 12, H("#C98A4E"), lw=11); rrect(cr, -104, -420, 208, 60, 14, H("#C98A4E"), lw=11); [linha(cr, [(z, -366), (z, -186)], c, w_) for z in (-80, 0, 80) for c, w_ in ((B.LINHA, 30), (H("#D9A05A"), 14))]; cr.restore()


# ================================================================ a frente da casa: o portao do pai e, em cima, a janela da vo
def vo_janela75(cr, x, y, w, h, k=1.0, quem=None, noite=0.0, aceso=0.0, cort="#FFFFFF"):
    """janela da vo: veneziana lilas, cortina de renda, vaso. quem = f(cr) com (0, 0) no peitoril. k = cortina aberta."""
    for l in (0, 1): a = x - w * .36 if l == 0 else x + w * 1.02; rrect(cr, a, y - 6, w * .34, h + 12, 8, H("#A98BD8"), lw=10); [linha(cr, [(a + 14, y + 26 + q * h / 8), (a + w * .34 - 14, y + 26 + q * h / 8)], H("#8E6FC4"), 8) for q in range(8)]
    rrect(cr, x - 14, y - 14, w + 28, h + 28, 8, (1, 1, 1), lw=11); rrect(cr, x + 6, y + 6, w - 12, h - 12, 4, mix(H("#6A5A8E"), H("#FFE9A0"), aceso) if noite > .4 or aceso > 0 else H("#7E6CA8"), lw=8); cr.save(); cr.rectangle(x + 8, y + 8, w - 16, h - 16); cr.clip()
    if quem: cr.save(); cr.translate(x + w / 2, y + h); quem(cr); cr.restore()
    ww = w * (.54 - .30 * k); TG = B.K.get("tg", 0.0)
    for l in (0, 1):
        a = x if l == 0 else x + w - ww; b = .075 * w * sen(TG * 4.4 + l * .9); e0, o0 = (a + ww, a) if l == 0 else (a, a + ww); z_ = lambda v: b * (1 - math.cos(3.14 * min(1, v / .8))) / 2
        cr.new_path(); cr.move_to(o0, y); [cr.line_to(e0 + z_(q / 10), y + h * q / 10) for q in range(11)]; cr.line_to(o0, y + h); cr.close_path(); cr.set_source_rgba(*H(cort), .93); cr.fill(); [linha(cr, [(o0 + (e0 - o0) * q / 4 + z_(v) * q / 4, y + h * v) for v in (0, .25, .5, .75, 1)], H("#D9D0EC"), 5) for q in range(5)]; [circ(cr, e0 + z_((18 + q * 30) / h), y + 18 + q * 30, 11, H(cort), lw=5) for q in range(int(h / 30))]
    cr.restore(); rrect(cr, x - 40, y + h + 8, w + 80, 34, 8, (1, 1, 1), lw=10)
    for q in range(5): X_ = x + 10 + q * (w - 20) / 4; [ellipse(cr, X_ + z, y + h - 16 - 8 * (z == 0), 15, 24, H("#5DAA62"), lw=6) for z in (-14, 14, 0)]; v_ = 7 * sen(TG * 5 + q * 1.2); circ(cr, X_ + v_, y + h - 44, 20, H(("#F2679B", "#F7C948", "#E2553F")[q % 3]), lw=7); circ(cr, X_ + v_, y + h - 44, 7, (1, 1, .9), stroke=False)


def carro_garagem75(cr, x, y, s, t, cor="#4FA3E3"): cr.save(); cr.translate(x, y); cr.scale(s, s); desenha_fusca(cr, t * 0, cor); cr.restore()


def casa75(cr, t, d, abre=0.0, noite=0.0, cor="#F6C65B", portao="#3E7FB8", telha="#C8553D", marca=LARANJA, marca_a=1.0, marca_luz=0.0, vo=None, vo_k=.35, aceso=0.0, poente=0.0, dentro=None, hera=True, baixo=0.0):
    """a nossa casa vista da rua: portao de correr a esquerda, pilar com a marca laranja, janela da vo em cima do portao. baixo 0..1 = a marca lilas que estava por baixo da tinta."""
    n = lambda c, z="#1E2350", q=.62: mix(H(c), H(z), q * noite); [ceu_(cr, *q, 1300) for q in ((("#141A48", "#3E4A8E") if noite > .5 else ("#F49A6E", "#FFE3A8") if poente > .5 else ("#7FCDF0", "#FFF3DC")),)]; noite > .5 and (estrelas69(cr, 34, 20, 560), circ(cr, 190, 200, 74, (1, .98, .86), lw=8), circ(cr, 222, 184, 60, H("#1B2154"), stroke=False)); noite <= .5 and nuvens(90, 4, 74, 1.15)(cr, t, d)
    [balanca75(cr, q, 1540, .06 * sen(t * 3.1 + q), lambda q=q, s_=s_, c=c: arvore(cr, q, 1540, s_, hx(n(c)))) for q, s_, c in ((-90, 2.1, "#6DB56B"), (1180, 2.0, "#5FA65E"))]; rrect(cr, 30, 330, 1020, 1210, 6, n(cor), lw=13); [rrect(cr, 60 + 190 * i + 60 * (j % 2), 420 + j * 150, 74, 26, 6, esc(n(cor), .08), stroke=False) for j in range(7) for i in range(5)]
    poly(cr, [(-30, 350), (90, 170), (990, 170), (1110, 350)], n(telha), lw=14); [linha(cr, [(-4 + q * 40, 310 - q * 48), (1084 - q * 40, 310 - q * 48)], esc(n(telha), .2), 8) for q in range(3)]; [linha(cr, [(110 + i * 88 + 20 * (q % 2), 330 - q * 48), (116 + i * 86 + 20 * (q % 2), 290 - q * 48)], esc(n(telha), .2), 7) for i in range(10) for q in range(3)]
    vo_janela75(cr, 390, 450, 300, 300, vo_k, vo, noite, aceso); rrect(cr, 60, 850, 960, 60, 8, cla(n(cor), .3), lw=11); rrect(cr, 90, 910, 640, 630, 4, H("#3A3355"), lw=12); cr.save(); cr.rectangle(96, 916, 628, 618); cr.clip()
    rrect(cr, 96, 916, 628, 618, 0, n("#B9A8D6"), stroke=False); [linha(cr, [(q, 916), (q, 1540)], n("#A998C8"), 7) for q in range(130, 740, 84)]; rrect(cr, 96, 1440, 628, 100, 0, n("#8A83A6"), lw=8); rrect(cr, 520, 980, 190, 18, 4, n("#C98A4E"), lw=7); [rrect(cr, 540 + i * 54, 930, 40, 50, 5, n(c), lw=6) for i, c in enumerate(("#E2553F", "#F7C948", "#7DB957"))]; dentro and dentro(cr)
    dx = -640 * abre; rrect(cr, 94 + dx, 914, 636, 640, 4, n(portao), lw=11); [linha(cr, [(94 + dx + 44 + i * 61, 926), (94 + dx + 44 + i * 61, 1540)], esc(n(portao), .2), 9) for i in range(10)]; [rrect(cr, 94 + dx, q, 636, 34, 4, cla(n(portao), .2), lw=9) for q in (980, 1300)]; circ(cr, 94 + dx + 590, 1180, 18, n("#F7C948"), lw=8); cr.restore()
    rrect(cr, 730, 900, 170, 640, 6, cla(n(cor), .16), lw=13); rrect(cr, 712, 880, 206, 44, 8, cla(n(cor), .4), lw=11); baixo > 0 and mao75(cr, 815, 1130, .84, LILAS, 0, True, baixo, 1, t); marca_a > .01 and mao75(cr, 815, 1130, .84, marca, 0, False, marca_luz, marca_a, t); rrect(cr, 940, 1010, 84, 100, 8, n("#E2553F"), lw=9); texto(cr, "27", 982, 1080, 52, (1, 1, 1))
    if hera: linha(cr, [(770 + 40 * sen(q * .8), 1540 - q * 28) for q in range(9)], n("#4A8A50"), 9); [ellipse(cr, 758 + 114 * (i % 2) + 14 * sen(i * 3) + 10 * sen(t * 5 + i * 1.4), 1500 - i * 40 + 6 * sen(t * 6 + i), 30, 22, n("#5DAA62" if i % 3 else "#7DB957"), lw=7) for i in range(6)]
    faixa(cr, 1540, hx(n("#E4DCEA"))); [linha(cr, [(q, 1544), (q - 60, 1690)], n("#CFC4DA"), 7) for q in range(-300, 1500, 180)]; faixa(cr, 1690, hx(n("#8A83A6"))); [linha(cr, [(q, 1830), (q + 110, 1830)], n("#F4E3A8"), 15) for q in range(-300, 1400, 230)]
    if poente > .5: cr.set_source_rgba(1, .55, .25, .12); cr.paint()


# ================================================================ o orgulho da vida dele
def mural75(cr, t, d, foto=None, foto2=None):
    """parede dos retratos: a familia bem pequena, o portao enorme."""
    papel(cr, "#C95B74", "#D26A82", "listra", 1500); tabuas(cr, 1500, "#7A4632"); rodape(cr, 1500, "#F4EBDD"); quadro(cr, 540, 760, 760, 860, "#BDE8FA", "#D9A032", foto); quadro(cr, 170, 1330, 150, 120, "#FFF1D0", "#8A5238", foto2, -.09); rrect(cr, 330, 1330, 300, 30, 6, H("#8A5238"), lw=10); taca75(cr, 480, 1330, .60)
    [circ(cr, q, 316, 15, H("#C9CED8"), lw=6) for q in (540,)]


def taca75(cr, x, y, s=1.0, txt="PORTÃO"):
    cr.save(); cr.translate(x, y); cr.scale(s, s); o = H("#F7C948"); rrect(cr, -110, -90, 220, 90, 8, H("#7A4632"), lw=11); texto(cr, txt, 0, -32, 44, H("#FFE9A0")); rrect(cr, -26, -160, 52, 76, 8, o, lw=10); [(cr.new_path(), cr.arc(l * 104, -300, 52, 0, 6.3), cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke()) for l in (-1, 1) for c, w in ((B.LINHA, 38), (o, 18))]; cr.new_path(); cr.move_to(-114, -390); cr.line_to(114, -390); cr.curve_to(110, -230, 60, -150, 0, -150); cr.curve_to(-60, -150, -110, -230, -114, -390); cr.close_path(); B.fill_stroke(cr, o, lw=12); linha(cr, [(-80, -350), (-66, -270)], (1, 1, .85), 14); brilho4(cr, 60, -330, 34, (1, 1, 1), .9); cr.restore()


# ================================================================ a ideia e a planta
def planta75(cr, t, d, k=1.0, carimbo=0.0):
    """papel azul com o desenho do quartinho feito a mao. k 0..1 = quanto ja riscou."""
    rrect(cr, -320, -320, 1740, 2600, 0, H("#C98A4E"), stroke=False); [linha(cr, [(-320, q), (1420, q)], H("#B87A40"), 8) for q in range(-200, 2100, 190)]; cr.save(); cr.translate(540, 850); cr.rotate(-.03); rrect(cr, -450, -620, 900, 1160, 8, H("#2F6FB8"), lw=14); [linha(cr, [(-440, q), (440, q)], H("#3C7CC4"), 4) for q in range(-560, 540, 70)]; [linha(cr, [(q, -610), (q, 530)], H("#3C7CC4"), 4) for q in range(-420, 450, 70)]; W = (1, 1, 1)
    ps = [[(-250, 330), (-250, -180), (250, -180), (250, 330), (-250, 330)], [(-310, -170), (0, -400), (310, -170)], [(-150, 330), (-150, 40), (20, 40), (20, 330)], [(90, -30), (200, -30), (200, 90), (90, 90), (90, -30)], [(145, -30), (145, 90)], [(90, 30), (200, 30)]]; tot = len(ps)
    for i, p in enumerate(ps):
        u = min(1, max(0, k * tot - i)); n = max(1, len(p) - 1); m = u * n; q = p[:int(m) + 1]
        if u > 0 and int(m) < n: a, b = p[int(m)], p[int(m) + 1]; z = m - int(m); q = q + [(a[0] + (b[0] - a[0]) * z, a[1] + (b[1] - a[1]) * z)]
        len(q) > 1 and linha(cr, q, W, 15)
    PT = (0, 0)
    for i, p in enumerate(ps):
        u = min(1, max(0, k * tot - i)); n = max(1, len(p) - 1)
        if u > 0: m = min(n - 1e-6, u * n); a, b = p[int(m)], p[int(m) + 1]; z = m - int(m); PT = (a[0] + (b[0] - a[0]) * z, a[1] + (b[1] - a[1]) * z)
    k > .9 and (poly(cr, [(-60, -420), (-86, -510), (-34, -466), (0, -530), (34, -466), (86, -510), (60, -420)], H("#F7C948"), lw=11), circ(cr, 0, 200, 0, W)); texto(cr, "MEU QUARTINHO", 0, 452, 92, W)
    if carimbo > 0: cr.save(); cr.translate(150, -300); cr.rotate(.24); cr.scale(carimbo, carimbo); rrect(cr, -210, -70, 420, 140, 20, H("#FFF6E4"), lw=12); texto(cr, "SÓ EU MANDO", 0, 20, 52, H("#E2453B")); cr.restore()
    cr.restore(); [circ(cr, *q, 24, H("#E2553F"), lw=9) for q in ((130, 260), (950, 230))]; return 540 + PT[0] + .03 * PT[1], 850 + PT[1] - .03 * PT[0]


# ================================================================ o quintal da obra
# ================================================================ vento, bicho e luz: nada fica parado
def balanca75(cr, x, y, k, fn):
    """o vento: a base fica no chao e a copa vai e volta."""
    cr.save(); cr.translate(x, y); cr.transform(cairo.Matrix(1, 0, -k, 1, 0, 0)); cr.translate(-x, -y); fn(); cr.restore()


def vagalumes75(cr, t, n=12, y0=560, y1=1560):
    """vaga-lumes passeando e piscando."""
    for i in range(n):
        a, b = sorte(i, 31), sorte(i, 47); x = -60 + 1200 * a + 140 * sen(t * (1.6 + a) + i * 2.1); y = y0 + (y1 - y0) * b + 100 * sen(t * (2.1 + b) + i); k = .3 + .7 * abs(sen(t * 3.4 + i * 1.7))
        g = cairo.RadialGradient(x, y, 0, x, y, 70); g.add_color_stop_rgba(0, 1, 1, .62, .95 * k); g.add_color_stop_rgba(.35, .95, 1, .45, .5 * k); g.add_color_stop_rgba(1, .8, 1, .3, 0); cr.set_source(g); cr.arc(x, y, 70, 0, 6.3); cr.fill(); circ(cr, x, y, 9, (1, 1, .85), stroke=False)


def catavento75(cr, x, y, s, t):
    """cata-vento de papel na ponta do telhado."""
    [linha(cr, [(x, y), (x, y - 150 * s)], c, w * s) for c, w in ((B.LINHA, 24), ((1, 1, 1), 9))]; cr.save(); cr.translate(x, y - 150 * s); cr.rotate(t * 7.5); cr.scale(s, s)
    for i, c in enumerate(("#E2453B", "#F7C948", "#4FA3E3", "#7DB957")): cr.save(); cr.rotate(i * 1.5708); poly(cr, [(0, 0), (0, -100), (66, -64)], H(c), lw=10); cr.restore()
    circ(cr, 0, 0, 16, (1, 1, 1), lw=8); cr.restore()


def roupa75(cr, q, y, c, tp, t, i=0, s=1.0):
    """uma peca no varal, batendo no vento. tp 0 = camiseta, 1 = toalha. c = cor ja pronta."""
    f = sen(t * 4.6 + i * 1.3); w = 30 * f; cr.save(); cr.translate(q, y); cr.scale(s, s); cr.rotate(.10 * sen(t * 4.6 + i * 1.3 + .5)); poly(cr, [(-66, 0), (66, 0), (62 + w, 170), (-62 + w, 170)] if tp else [(-52, 0), (52, 0), (92, 56), (60, 86), (50, 66), (52 + w, 180), (-52 + w, 180), (-50, 66), (-60, 86), (-92, 56)], c, lw=9)
    if tp: [linha(cr, [(z, 24), (z + w * .86, 146)], cla(c, .42), 13) for z in (-36, 0, 36)]
    else: circ(cr, w * .5, 96, 27, cla(c, .45), stroke=False)
    [rrect(cr, z, -16, 14, 40, 5, H("#D9A05A"), lw=5) for z in (-46, 32)]; cr.restore()


def muro75(cr, y0, y1, cor="#D9CDE8", n=lambda c: H(c)):
    rrect(cr, -320, y0, 1740, y1 - y0, 0, n(cor), lw=11); rrect(cr, -330, y0 - 26, 1760, 44, 8, cla(n(cor), .35), lw=10); [rrect(cr, -260 + 210 * i + 80 * (j % 2), y0 + 60 + j * 110, 90, 30, 6, esc(n(cor), .07), stroke=False) for j in range(int((y1 - y0) / 120)) for i in range(8)]


def quintal75(cr, t, d, noite=0.0, poente=0.0, varal=True, coisas=True, marca=True):
    """quintal: casas do morro atras, muro, varal, terra batida, tijolo e saco de cimento."""
    n = lambda c, z="#1A2050", q=.60: mix(H(c), H(z), q * noite); ceu_(cr, *(("#10163F", "#38448A") if noite > .5 else ("#F28E6A", "#FFE0A0") if poente > .5 else ("#7FCDF0", "#FDF5DC")), 1200)
    if noite > .5: estrelas69(cr, 36, 20, 640); circ(cr, 860, 230, 84, (1, .98, .86), lw=9); circ(cr, 898, 210, 70, H("#131A48"), stroke=False)
    else: nuvens(170, 4, 74, 1.25)(cr, t, d); passaros(450, 3, 430, 0, 1.3)(cr, B.K.get("tg", t) % 4.6, d)
    for i in range(9): h = 150 + 110 * sorte(i, 2); q = -300 + i * 196; c = ("#F2A0A8", "#8EC9E8", "#F7CF6B", "#A9D8B0", "#D9A2D6")[i * 3 % 5]; rrect(cr, q, 1000 - h, 170, h + 60, 4, n(c), lw=8); poly(cr, [(q - 16, 1004 - h), (q + 85, 940 - h), (q + 186, 1004 - h)], n("#C8553D"), lw=8); rrect(cr, q + 56, 1030 - h, 54, 60, 4, H("#FFE27A") if noite > .5 and i % 3 == 0 else n("#CFEAF5"), lw=6)
    muro75(cr, 980, 1400, "#CDB9E6", n); marca and mao75(cr, 262, 1160, .74, LILAS if noite < .5 else hx(n(LILAS)), .15, True); [balanca75(cr, q, 1420, .075 * sen(t * 3.1 + q), lambda q=q, s_=s_, c=c: arvore(cr, q, 1420, s_, hx(n(c)))) for q, s_, c in ((-60, 1.9, "#6DB56B"), (1150, 1.7, "#5FA65E"))]
    if varal:
        corda(cr, -120, 700, 1200, 700, 60, "#F4F1FA", 8)
        for i, (q, c, tp) in enumerate(((150, "#E2553F", 0), (330, "#F7C948", 1), (760, "#4FA3E3", 0), (930, "#7DB957", 1))):
            roupa75(cr, q, 700 + 60 * 4 * ((q + 120) / 1320) * (1 - (q + 120) / 1320), n(c), tp, t, i)
    faixa(cr, 1400, hx(n("#8CC66E"))); [linha(cr, [(q + z, 1406 + 40 * sorte(q)), (q + z * 1.6 + 9 * sen(t * 5 + q), 1378 + 40 * sorte(q))], n("#6DAE55"), 7) for q in range(-280, 1400, 130) for z in (-12, 0, 12)]; ellipse(cr, 540, 1640, 640, 190, n("#C99A6A"), lw=11); ellipse(cr, 540, 1630, 560, 150, n("#D6A97A"), stroke=False); [ellipse(cr, 200 + 90 * i, 1600 + 70 * sen(i * 2.7), 22, 9, n("#B98852"), stroke=False) for i in range(9)]
    if coisas: pilha75(cr, 60, 1560, 9, .52) if noite < .5 else None; saco75(cr, 950, 1560, .74, .05) if noite < .5 else None
    if noite > .5: vagalumes75(cr, t)


def entulho75(cr, x, y, s=1.0, t=0.0, n=17):
    """monte de tijolo quebrado. (x, y) = chao no meio."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-430, 0); cr.curve_to(-380, -90, -260, -110, -200, -190); cr.curve_to(-120, -270, 110, -280, 190, -190); cr.curve_to(260, -110, 390, -90, 430, 0); cr.close_path(); B.fill_stroke(cr, H("#B9AEB0"), lw=12)
    for i in range(n): u = i / (n - 1) * 2 - 1; h = 230 * (1 - u * u) * sorte(i, 1) ** .6; tijolo75(cr, u * 350 + 20 * sen(i), -24 - h, .44 + .12 * sorte(i, 5), 2.2 * (sorte(i, 7) - .5), TIJ if i % 4 else "#C65A3A", 11)
    cr.restore()


def janela_vazada75(cr, x, y, w, h, k, cor=TIJ):
    """a parede com janela caindo na direcao da tela (Buster Keaton): k 1 = de pe, 0 = deitada no ar, -1 = no chao. (x, y) = base no meio."""
    f = max(-1, min(1, k)); H_ = h * abs(f); ab = 1 + .34 * (1 - f) / 2 if f >= 0 else 1.17 + .22 * abs(f); cr.save(); cr.translate(x, y); sg = -1 if f >= 0 else .52
    P_ = lambda u, v: ((u * w / 2) * (1 + (ab - 1) * v), sg * H_ * v); n, m = 6, 9; vw, v0, v1 = .32, .40, .82; cr.push_group()
    poly(cr, [P_(-1, 0), P_(1, 0), P_(1, 1), P_(-1, 1)], H(MASSA), lw=13); c = H(cor)
    for j in range(m):
        for i in range(n + (j % 2)):
            a = -1 + (2 * i - (j % 2)) / n; b = a + 2 / n; a, b = max(-1, a), min(1, b); q0, q1 = j / m, (j + 1) / m
            poly(cr, [P_(a + .02, q0 + .012), P_(b - .02, q0 + .012), P_(b - .02, q1 - .012), P_(a + .02, q1 - .012)], cla(c, .12) if (i * 3 + j * 5) % 4 == 0 else c, lw=5)
    vz = [P_(-vw, v0), P_(vw, v0), P_(vw, v1), P_(-vw, v1)]; cr.set_operator(cairo.OPERATOR_CLEAR); cr.new_path(); [cr.line_to(*q) for q in vz]; cr.close_path(); cr.fill(); cr.set_operator(cairo.OPERATOR_OVER); cr.pop_group_to_source(); cr.paint()
    [linha(cr, vz + vz[:2], c_, w_) for c_, w_ in ((B.LINHA, 40), ((1, 1, 1), 20))]; cr.restore()


def amassado75(cr, x, y, s=1.0, k=1.0, t=0.0, cor="#4FA3E3"):
    """o carro debaixo da parede. k 0..1 = quanto amassou."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.save(); cr.scale(1 + .12 * k, 1 - .50 * k); desenha_fusca(cr, 0, cor); cr.restore()
    if k > .02: b = -250 * (1 - .50 * k); cr.save(); cr.translate(0, b); cr.rotate(-.05); parede75(cr, -330, 36, 5, 2, 1, 132, 60, TIJ, 0, None, 9); cr.restore(); [tijolo75(cr, q, -14, .42, r) for q, r in ((-330, .4), (300, -.5), (368, .2))]
    cr.restore()


# ================================================================ de madrugada
def quarto75(cr, t, d, janela_=0.0, hora="03:00"):
    """quarto do Nino de noite: cama, janela com lua, criado-mudo com copo d'agua."""
    papel(cr, "#2E3A78", "#364488", "flor", 1360); tabuas(cr, 1360, "#3E2F55"); rodape(cr, 1360, "#5A5C9A"); janela(cr, 600, 330, 360, 430, "#141B4C", "#9AA0D8", "#1A2258"); circ(cr, 850, 440, 44, (1, .98, .86), stroke=False); [poly(cr, [(780 + l * 214, 318), (780 + l * 112, 318), (780 + l * 126 + 34 * sen(t * 4.6 + l), 800), (780 + l * 214 + 14 * sen(t * 4.6 + l), 800)], H("#6A5CB0"), lw=10) for l in (-1, 1)]; quadro(cr, 200, 540, 200, 250, "#4A5CA8", "#7A6AA8", lambda cr: (poly(cr, [(0, -70), (54, 0), (0, 70), (-54, 0)], H("#5DBB63"), lw=8), linha(cr, [(0, 70), (30, 110)], (1, 1, 1), 7)), .04)
    rrect(cr, 800, 1130, 260, 300, 12, H("#7A5A8E"), lw=12); rrect(cr, 826, 1200, 208, 80, 8, H("#8E6CA4"), lw=9); circ(cr, 930, 1240, 13, H("#F7C948"), lw=7); rrect(cr, 818, 1036, 150, 96, 14, H("#171428"), lw=10); texto(cr, hora, 893, 1102, 54, H("#FF7A5A"))


def copo75(cr, x, y, s=1.0, t=0.0, onda=0.0):
    """copo d'agua com aneis de tremor. (x, y) = fundo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-150, -470), (150, -470), (120, 0), (-120, 0)], (.80, .90, 1), lw=14, alfa=.55); poly(cr, [(-138, -330), (138, -330), (116, -14), (-116, -14)], H("#7CC4F2"), stroke=False, alfa=.85); ellipse(cr, 0, -330, 138, 34, H("#A9DCF8"), lw=9)
    for i in range(3): r = ((onda * 1.5 + i / 3) % 1); onda > 0 and (cr.save(), cr.translate(0, -330), cr.scale(1, .25), cr.new_path(), cr.arc(0, 0, 128 * r, 0, 6.3), cr.restore(), cr.set_source_rgba(1, 1, 1, .95 * (1 - r)), cr.set_line_width(11), cr.stroke())
    linha(cr, [(-112, -430), (-92, -60)], (1, 1, 1), 15); ellipse(cr, 0, -470, 150, 36, (.9, .96, 1), lw=11, alfa=.5); cr.restore()


def facho75(cr, x, y, ang, comp=900, abre=.30, a=.55, cor=(1, .94, .62)):
    """facho de luz de lanterna saindo de (x, y)."""
    g = cairo.RadialGradient(x, y, 10, x, y, comp); g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(.7, *cor, a * .45); g.add_color_stop_rgba(1, *cor, 0); cr.set_source(g); cr.new_path(); cr.move_to(x, y); [cr.line_to(x + comp * math.cos(ang + abre * (q / 8 - 1)), y + comp * sen(ang + abre * (q / 8 - 1))) for q in range(17)]; cr.close_path(); cr.fill()


def lanterna75(cr, v, t, d, liga=1.0, dy=0.0):
    """lanterna amarrada na testa de v; devolve (x, y) da lampada."""
    x, y = v.cabeca(t, d)[:2]; y += dy; s = (v.s(t, d) if callable(v.s) else v.s); cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-126, -58); cr.curve_to(-60, -92, 60, -92, 126, -58); [(cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke_preserve()) for c, w in ((B.LINHA, 46), (H("#E2553F"), 27))]; cr.new_path(); rrect(cr, -48, -128, 96, 84, 20, H("#3B3650"), lw=10); circ(cr, 0, -86, 36, H("#FFF6C0") if liga > .3 else H("#8A86A6"), lw=9)
    if liga > .02: g = cairo.RadialGradient(0, -86, 0, 0, -86, 250); g.add_color_stop_rgba(0, 1, .98, .8, .95 * liga); g.add_color_stop_rgba(.3, 1, .93, .6, .5 * liga); g.add_color_stop_rgba(1, 1, .9, .5, 0); cr.set_source(g); cr.arc(0, -86, 250, 0, 6.3); cr.fill()
    cr.restore(); return x, y - 86 * s


def escuro75(cr, t, d, olhos=((330, 900, 1.5), (760, 800, 1.8)), abre=1.0, olhar=(0, 0)):
    """breu: so os olhos."""
    rrect(cr, -400, -400, 1900, 2800, 0, H("#0C1030"), stroke=False); estrelas69(cr, 16, 60, 520)
    for x, y, s in olhos:
        for l in (-1, 1): cr.save(); cr.translate(x + l * 54 * s, y); cr.scale(s, s * max(.04, abre)); circ(cr, 0, 0, 44, (1, 1, 1), stroke=False); circ(cr, 16 * olhar[0], 14 * olhar[1], 23, H("#3A2418"), stroke=False); circ(cr, 16 * olhar[0] - 8, 14 * olhar[1] - 9, 8, (1, 1, 1), stroke=False); cr.restore()


# ================================================================ o quartinho
def quartinho75(cr, x, y, s=1.0, abre=0.0, t=0.0, luz=0.0, dentro=None, falta=False, marca_=1.0, janela_=None, teto=1.0, pinta=1.0):
    """o quartinho pronto. (x, y) = chao no meio. abre 0..1 porta. luz = a marca verde do ultimo tijolo acende. janela_ = f(cr) dentro da janelinha com (0, 0) no peitoril."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); parede75(cr, -396, 0, 6, 12, 1, 132, 70, "#E8825A", 0, None, 8)
    if teto > 0: cr.save(); cr.translate(0, -900 * (1 - teto)); poly(cr, [(-470, -826), (-330, -1050), (330, -1050), (470, -826)], H("#3FA796"), lw=14); [linha(cr, [(-440 + q * 42, -868 - q * 62), (440 - q * 42, -868 - q * 62)], esc(H("#3FA796"), .2), 9) for q in range(3)]; [linha(cr, [(-380 + i * 94 + 40 * (q % 2), -838 - q * 62), (-376 + i * 92 + 40 * (q % 2), -886 - q * 62)], esc(H("#3FA796"), .2), 8) for i in range(9) for q in range(3)]; rrect(cr, -484, -846, 968, 40, 12, cla(H("#3FA796"), .25), lw=12); cr.restore()
    teto > .98 and catavento75(cr, 262, -1046, 1.35, t)
    rrect(cr, -330, -676, 330, 676, 6, H("#FFF1DC"), lw=13); rrect(cr, -300, -646, 270, 646, 4, H("#FFE9A0") if abre > .02 else H("#4A3A5E"), lw=10)
    if abre > .02: cr.save(); cr.rectangle(-296, -642, 262, 642); cr.clip(); clarao(-165, -330, 420, .9 * abre)(cr, t, 1); dentro and dentro(cr); cr.restore()
    w = 270 * (1 - .82 * abre); poly(cr, [(-300, -646), (-300 + w, -646 - 34 * abre), (-300 + w, 34 * abre), (-300, 0)], H("#E2453B"), lw=12); [poly(cr, [(-300 + w * .16, q), (-300 + w * .84, q - 20 * abre), (-300 + w * .84, q + 220 - 4 * abre), (-300 + w * .16, q + 220)], esc(H("#E2453B"), .14), lw=9) for q in (-596, -306)]; circ(cr, -300 + w * .86, -300, 17, H("#F7C948"), lw=8)
    rrect(cr, 84, -616, 250, 270, 8, (1, 1, 1), lw=12); rrect(cr, 104, -596, 210, 230, 4, H("#BDE8FA"), lw=9); cr.save(); cr.rectangle(108, -592, 202, 222); cr.clip(); janela_ and (cr.save(), cr.translate(209, -366), janela_(cr), cr.restore()); [poly(cr, [(209 + l * 104, -596), (209 + l * 40, -596), (209 + l * 76, -480), (209 + l * 104, -430)], H("#F7C948"), lw=8) for l in (-1, 1)]; cr.restore(); rrect(cr, 66, -350, 286, 34, 8, (1, 1, 1), lw=11); [circ(cr, 100 + q * 54, -372, 21, H(("#F2679B", "#F7C948", "#E2553F")[q % 3]), lw=7) for q in range(5)]
    X_, Y_ = 198, -175
    if falta: rrect(cr, X_ - 66, Y_ - 35, 132, 70, 4, H("#3A2A3E"), lw=10)
    else: rrect(cr, X_ - 66, Y_ - 35, 132, 70, 4, H(MASSA), lw=8); rrect(cr, X_ - 59, Y_ - 29, 118, 58, 7, H("#F29A6E"), lw=5); marca_ > 0 and mao75(cr, X_, Y_ - 6, .40, VERDE, .06, False, luz, marca_, t, True)
    cr.restore()


def galo75(cr, x, y, s=1.0, canta=0.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = canta; [linha(cr, [(q, -40), (q, 0), (q + 26, 4)], B.LINHA, 12) for q in (-14, 20)]
    for i, c in enumerate(("#3FA796", "#E2553F", "#F2A03D")): cr.new_path(); cr.move_to(-60, -100); cr.curve_to(-150 - i * 16, -150 - i * 30, -190 + i * 12, -240 - i * 26, -120 + i * 20, -260 - i * 22); cr.curve_to(-130 + i * 14, -190, -100, -140, -40, -80); cr.close_path(); B.fill_stroke(cr, H(c), lw=9)
    cr.new_path(); cr.move_to(-90, -110); cr.curve_to(-80, -10, 70, -10, 84, -110); cr.curve_to(96, -170, 80, -240, 62 + 20 * b, -270 - 20 * b); cr.line_to(6 + 14 * b, -262 - 16 * b); cr.curve_to(0, -200, -30, -170, -90, -110); cr.close_path(); B.fill_stroke(cr, H("#FFF6E4"), lw=11); ellipse(cr, -10, -100, 46, 30, H("#F2C27A"), lw=8); hxx, hy = 36 + 20 * b, -284 - 22 * b
    [circ(cr, hxx - 26 + q * 24, hy - 46 - 10 * (q == 1), 19, H("#E2453B"), lw=8) for q in range(3)]; circ(cr, hxx, hy, 44, H("#FFF6E4"), lw=10); ab = 26 * b; poly(cr, [(hxx + 36, hy - 14), (hxx + 92, hy - 8 - ab), (hxx + 40, hy + 4)], H("#F2A03D"), lw=8); poly(cr, [(hxx + 36, hy + 4), (hxx + 84, hy + 8 + ab), (hxx + 32, hy + 18)], H("#E08A2A"), lw=8); ellipse(cr, hxx + 34, hy + 40, 14, 22, H("#E2453B"), lw=7); (linha(cr, [(hxx + 2, hy - 8), (hxx + 24, hy - 4)], B.LINHA, 8) if b > .3 else circ(cr, hxx + 12, hy - 6, 9, B.LINHA, stroke=False)); cr.restore()


def amanhecer75(cr, t, d, k=1.0, galo=0.0):
    """o sol sobe atras dos telhados; galo no muro."""
    ceu_(cr, "#F9A76B", "#FFF0C0", 1500); y = 1150 - 420 * k; cr.save(); cr.translate(540, y)
    for i in range(16): cr.save(); cr.rotate(i * .3927 + t * .7); poly(cr, [(-34, -300), (34, -300), (110, -1700), (-110, -1700)], (1, .95, .70), stroke=False, alfa=.35); cr.restore()
    cr.restore(); circ(cr, 540, y, 230, H("#FFD45A"), lw=12); circ(cr, 470, y - 80, 50, (1, .97, .8), stroke=False, alfa=.6)
    for i in range(8): h = 190 + 130 * sorte(i, 4); q = -290 + i * 220; c = ("#C96A8E", "#7E6CC0", "#D98A5A", "#6A8EC0")[i % 4]; rrect(cr, q, 1240 - h, 196, h + 300, 4, H(c), lw=10); poly(cr, [(q - 20, 1244 - h), (q + 98, 1160 - h), (q + 216, 1244 - h)], esc(H(c), .22), lw=10); [rrect(cr, q + 30 + 80 * z, 1290 - h, 50, 60, 4, H("#FFE27A") if (i + z) % 3 else esc(H(c), .3), lw=7) for z in (0, 1)]
    muro75(cr, 1300, 1980, "#B893D6"); galo75(cr, 770, 1282, 1.25, galo, t)


# ================================================================ o rei
def _capa_velha(cr, L, tw=0, ty=0, tth=0, t=0.0, **k):
    cr.save(); w = 12 * sen(t * 5); c = H("#D9304A"); cr.new_path(); cr.move_to(-tw * .46, -tth * .50); cr.line_to(tw * .46, -tth * .50); cr.curve_to(tw * .9 + w, tth * .4, tw * 1.0 + w, tth * 1.3, tw * 1.06 + w, tth * 2.0); cr.line_to(-tw * 1.06 + w, tth * 2.0); cr.curve_to(-tw * 1.0 + w, tth * 1.3, -tw * .9 + w, tth * .4, -tw * .46, -tth * .50); cr.close_path(); B.fill_stroke(cr, c, lw=10); cr.restore()


def coroa75(cr, v, t, d, dy=0.0, s2=1.0):
    """balde de obra virado coroa: recortado em pontas."""
    x, y = v.cabeca(t, d)[:2]; s = (v.s(t, d) if callable(v.s) else v.s) * s2; cr.save(); cr.translate(x, y - (84 + dy) * s); cr.rotate(.05); cr.scale(s, s); o = H("#F7C948"); poly(cr, [(-104, 10), (-128, -120), (-66, -66), (0, -150), (66, -66), (128, -120), (104, 10)], o, lw=11); rrect(cr, -110, -16, 220, 38, 10, cla(o, .25), lw=10); [circ(cr, *q, 15, H(c), lw=7) for q, c in (((-128, -122), "#E2453B"), ((0, -154), "#4FA3E3"), ((128, -122), "#E2453B"))]; [circ(cr, q, 3, 11, H(c), lw=5) for q, c in ((-60, "#E2453B"), (0, "#5DBB63"), (60, "#4FA3E3"))]; cr.restore()


def tapete75(cr, y0, y1, k=1.0, x=540, w0=250, w1=560, cor="#D9304A"):
    """tapete vermelho indo da porta ate a frente da tela. k 0..1 desenrola."""
    yy = y0 + (y1 - y0) * k; w = w0 + (w1 - w0) * k; poly(cr, [(x - w0 / 2, y0), (x + w0 / 2, y0), (x + w / 2, yy), (x - w / 2, yy)], H(cor), lw=11); [linha(cr, [(x + l * (w0 / 2 - 16), y0 + 6), (x + l * (w / 2 - 30), yy - 6)], H("#F7C948"), 10) for l in (-1, 1)]; k < .98 and ellipse(cr, x, yy, w / 2 + 12, 34, esc(H(cor), .12), lw=11)


# ================================================================ o segredo do portao
def pilar75(cr, t, d, cai=0.0, luz=0.0):
    """close do pilar: a tinta laranja descasca e aparece a mao lilas por baixo."""
    rrect(cr, -320, -320, 1740, 2600, 0, H("#3E7FB8"), stroke=False); [linha(cr, [(q, -320), (q, 2300)], esc(H("#3E7FB8"), .2), 16) for q in range(-280, 220, 120)]; rrect(cr, 210, -340, 700, 2700, 0, H("#F9DA8C"), lw=16); rrect(cr, 910, -340, 560, 2700, 0, H("#F6C65B"), lw=14); [rrect(cr, 950 + 60 * (j % 2), 120 + j * 260, 130, 46, 8, esc(H("#F6C65B"), .08), stroke=False) for j in range(7)]; [linha(cr, p, esc(H("#F9DA8C"), .12), 8) for p in ([(300, 160), (340, 240), (318, 320)], [(820, 1330), (790, 1420)])]
    mao75(cr, 556, 800, 2.6, LILAS, 0, True, luz, 1, t); a = 1 - min(1, cai * 1.25)
    if a > 0: mao75(cr, 556, 800 + 60 * cai, 2.6, LARANJA, .05 * cai, False, 0, a, t)
    if 0 < cai < 1:
        for i in range(16): u = max(0, cai * 1.5 - .5 * sorte(i, 2)); q = 556 + 440 * (sorte(i) - .5); y = 560 + 500 * sorte(i, 1) + 900 * u * u; cr.save(); cr.translate(q + 30 * sen(u * 9 + i), y); cr.rotate(u * 7 + i); poly(cr, [(-34, -18), (22, -30), (36, 14), (-12, 28)], H(LARANJA), lw=8); cr.restore()


def janela_grande75(cr, t, d, quem=None, k=1.0, noite=0.0):
    """a janela da vo de perto, vista da rua."""
    rrect(cr, -320, -320, 1740, 2600, 0, H("#F6C65B"), stroke=False); [rrect(cr, -240 + 250 * i + 90 * (j % 2), 60 + j * 210, 120, 42, 8, esc(H("#F6C65B"), .08), stroke=False) for j in range(10) for i in range(7)]; vo_janela75(cr, 200, 460, 680, 780, k, quem, noite, 1.0 if quem else 0)


def folhinha75(cr, x, y, s, ano, rot=0.0, cor="#E2453B"):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -210, -170, 420, 380, 18, H("#FFFDF4"), lw=13); rrect(cr, -210, -170, 420, 110, 18, H(cor), lw=12); [circ(cr, q, -172, 17, H("#C9CED8"), lw=7) for q in (-110, 110)]; texto(cr, str(ano), 0, 130, 170, B.LINHA); cr.restore()


def trono75(cr, x, y, s=1.0):
    """a cadeira de plastico do quintal, com almofada de rei."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); W = H("#F4F1FA"); [linha(cr, [(q, -210), (q * 1.12, 0)], c, w) for q in (-150, 150) for c, w in ((B.LINHA, 44), (W, 24))]; rrect(cr, -190, -640, 380, 430, 60, W, lw=14); [rrect(cr, q, -590, 34, 300, 14, H("#C9C2DC"), lw=9) for q in (-120, -50, 20, 90)]; rrect(cr, -196, -262, 392, 70, 24, W, lw=13); rrect(cr, -160, -300, 320, 62, 26, H("#D9304A"), lw=11); [(linha(cr, [(l * 196, -250), (l * 206, -400), (l * 150, -410)], c, w)) for l in (-1, 1) for c, w in ((B.LINHA, 46), (W, 26))]; poly(cr, [(-90, -640), (-110, -740), (-46, -690), (0, -770), (46, -690), (110, -740), (90, -640)], H("#F7C948"), lw=12); cr.restore()


# ================================================================ miudezas
def espuma75(cr, pts, t=0.0, cor="#FFFFFF"):
    """monte de espuma de xampu: pts = (x, y, r)."""
    for lw, c in ((9, B.LINHA), (0, H(cor))): cr.set_source_rgb(*c); [(cr.new_path(), cr.arc(x + 3 * sen(t * 5 + i), y + 3 * sen(t * 4 + i * 2), r + lw, 0, 6.3), cr.fill()) for i, (x, y, r) in enumerate(pts)]
    [ellipse(cr, x - r * .3, y - r * .35, r * .26, r * .18, (.80, .90, 1), stroke=False) for x, y, r in pts]


def vassoura75(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(rot); [linha(cr, [(0, -90), (0, -480)], c, w) for c, w in ((B.LINHA, 26), (H("#C98A4E"), 12))]; poly(cr, [(-46, -110), (46, -110), (84, 0), (-84, 0)], H("#F2C230"), lw=10); [linha(cr, [(q * .6, -96), (q, -6)], H("#C99A20"), 6) for q in (-52, -18, 18, 52)]; rrect(cr, -50, -128, 100, 30, 8, H("#E2553F"), lw=8); cr.restore()


def perna75(cr, x0, y0, x, y, pele, sapato, larg=96, rot=0.0):
    """perna que entra pela borda, com meia e sapato; (x, y) = meio da sola."""
    [linha(cr, [(x0, y0), (x - 30, y - 90)], c, w) for c, w in ((B.LINHA, larg + 24), (pele, larg))]; cr.save(); cr.translate(x, y); cr.rotate(rot); rrect(cr, -84, -190, 110, 120, 20, (1, 1, 1), lw=12); cr.new_path(); cr.move_to(-100, -4); cr.curve_to(-112, -120, -60, -128, 20, -120); cr.curve_to(80, -116, 180, -84, 176, -4); cr.close_path(); B.fill_stroke(cr, sapato, lw=13); rrect(cr, -106, -16, 288, 26, 12, (1, 1, 1), lw=11); cr.restore()


def placa75(cr, x, y, txt, s=1.0, rot=0.0, cor="#FFF6E4"):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); w = 44 + 62 * len(txt); rrect(cr, -w / 2, -60, w, 120, 16, H(cor), lw=12); texto(cr, txt, 0, 34, 92, B.LINHA); [circ(cr, q, -40, 7, H("#8A86A6"), lw=4) for q in (-w / 2 + 18, w / 2 - 18)]; cr.restore()


def coracao75(cr, x, y, s=1.0, cor="#F2679B", rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(0, 70); cr.curve_to(-110, 0, -86, -84, -40, -76); cr.curve_to(-14, -72, 0, -52, 0, -38); cr.curve_to(0, -52, 14, -72, 40, -76); cr.curve_to(86, -84, 110, 0, 0, 70); cr.close_path(); B.fill_stroke(cr, H(cor), lw=11); ellipse(cr, -38, -44, 15, 10, cla(H(cor), .6), stroke=False); cr.restore()


def xicara75(cr, x, y, s=1.0, rot=0.0, cor="#4FA3E3", t=0.0, quente=True): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [(cr.new_path(), cr.arc(62, -46, 28, 0, 6.3), cr.set_line_width(w), cr.set_source_rgb(*c), cr.stroke()) for c, w in ((B.LINHA, 32), (H(cor), 14))]; rrect(cr, -58, -96, 116, 96, 20, H(cor), lw=11); ellipse(cr, 0, -94, 58, 14, H("#6A3A22"), lw=9); quente and vapor(0, -112, 0, 2, 50, 110, 12)(cr, t, 9); cr.restore()


def mixh75(a, b, u): return hx(mix(H(a), H(b), u))


def gotona75(cr, x, y, s=1.0): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(0, -34); cr.curve_to(6, -16, 20, -4, 20, 10); cr.curve_to(20, 34, -20, 34, -20, 10); cr.curve_to(-20, -4, -6, -16, 0, -34); cr.close_path(); B.fill_stroke(cr, H("#7CC4F2"), lw=7); ellipse(cr, -7, 8, 4, 8, (1, 1, 1), stroke=False); cr.restore()


def vozinha_(cr):
    """a vo pequenininha atras da cortina, na janela em cima do portao. (0, 0) = peitoril."""
    from vivo70 import VO
    t = B.K.get("tg", 0.0); B.boneco(cr, 0, 190, .62, t, VO, **dict(X.P(expr="feliz", olhar=(-.2, .7), be=16, bd=16), semente=1.0))


# ================================================================ a madrugada
def cama75(cr, x, y, s=1.0, cor="#E2553F"):
    """cama vista de frente, parte de tras: cabeceira e travesseiro. (x, y) = meio do travesseiro."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -400, -330, 800, 900, 60, H("#8A5238"), lw=14); rrect(cr, -350, -280, 700, 500, 40, H("#A86A3A"), lw=9); [circ(cr, q, -330, 34, H("#C98A4E"), lw=11) for q in (-370, 370)]; rrect(cr, -290, -150, 580, 330, 90, H("#EEF2FF"), lw=13); [linha(cr, [(-250, 60 + q), (-190, 74 + q)], H("#C9D2F0"), 9) for q in (0, 34)]; cr.restore()


def coberta75(cr, x, y, s=1.0, cor="#E2553F", mex=0.0):
    """a coberta por cima do corpo. (x, y) = meio da dobra de cima."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-430, 0); cr.curve_to(-300, -50 - 20 * mex, 300, -50 + 20 * mex, 430, 0); cr.line_to(480, 1100); cr.line_to(-480, 1100); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); [circ(cr, -330 + 165 * (i % 5) + 80 * (i // 5 % 2), 180 + 140 * (i // 5), 26, cla(H(cor), .25), stroke=False) for i in range(20)]; cr.new_path(); cr.move_to(-436, -8); cr.curve_to(-300, -62 - 20 * mex, 300, -62 + 20 * mex, 436, -8); cr.line_to(440, 74); cr.curve_to(300, 30, -300, 30, -440, 74); cr.close_path(); B.fill_stroke(cr, H("#EEF2FF"), lw=12); cr.restore()


def corda_lencol75(cr, x0, y0, comp, bal=0.0):
    """lencois amarrados pendurados na janela."""
    cr.save(); cr.translate(x0, y0); cr.rotate(bal); n = int(comp / 130)
    for i in range(n):
        y = i * 130; c = H(("#F4F1FA", "#F2A0B8", "#BDE0FA")[i % 3]); poly(cr, [(-18, y), (18, y), (34, y + 40), (30, y + 92), (16, y + 130), (-16, y + 130), (-30, y + 92), (-34, y + 40)], c, lw=10); [linha(cr, [(q, y + 34), (q * .8, y + 100)], esc(c, .12), 6) for q in (-12, 12)]; i and circ(cr, 0, y, 27, c, lw=10)
    cr.restore()


def despertador75(cr, x, y, s, txt, treme=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(treme); cr.scale(s, s); [rrect(cr, q, 120, 70, 40, 10, H("#2A2544"), lw=11) for q in (-250, 180)]; rrect(cr, -330, -150, 660, 290, 46, H("#5A4A8E"), lw=15); rrect(cr, -290, -112, 580, 214, 22, H("#171428"), lw=10); texto(cr, txt, 0, 62, 200, H("#FF7A5A")); linha(cr, [(-290, -128), (120, -128)], cla(H("#5A4A8E"), .3), 11); cr.restore()


def janela_fora75(cr, t, d, quem=None, noite=1.0, luz=0.0):
    """a janela do quarto do Nino vista de fora, de noite. quem = f(cr) com (0, 0) no meio do peitoril."""
    n = lambda c: mix(H(c), H("#1E2350"), .58 * noite); rrect(cr, -320, -320, 1740, 2600, 0, n("#F6C65B"), stroke=False); [rrect(cr, -240 + 250 * i + 90 * (j % 2), 60 + j * 210, 120, 42, 8, esc(n("#F6C65B"), .08), stroke=False) for j in range(10) for i in range(7)]; [ellipse(cr, -40 + 40 * sen(i * 2) + 18 * sen(t * 4.4 + i), 300 + i * 90, 100, 60, n("#4A8A50"), lw=9) for i in range(20)]
    rrect(cr, 150, 380, 780, 840, 16, n("#FFFFFF"), lw=15); rrect(cr, 190, 420, 700, 760, 6, H("#10163F"), lw=11); cr.save(); cr.rectangle(196, 426, 688, 748); cr.clip(); quem and (cr.save(), cr.translate(540, 1180), quem(cr), cr.restore()); [poly(cr, [(540 + l * 350, 420), (540 + l * 200, 420), (540 + l * 276 + 40 * sen(t * 5 + l), 820), (540 + l * 330 + 30 * sen(t * 5 + l), 1050), (540 + l * 350, 1050)], n("#7CC4F2"), lw=10) for l in (-1, 1)]; cr.restore(); rrect(cr, 110, 1190, 860, 64, 12, n("#FFFFFF"), lw=14)


def planta_mini75(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -150, -190, 300, 380, 6, H("#2F6FB8"), lw=11); W = (1, 1, 1); linha(cr, [(-90, 90), (-90, -50), (90, -50), (90, 90), (-90, 90)], W, 9); linha(cr, [(-112, -46), (0, -130), (112, -46)], W, 9); linha(cr, [(-50, 90), (-50, 10), (0, 10), (0, 90)], W, 8); texto(cr, "MEU QUARTINHO", 0, 146, 32, W); [circ(cr, q, -168, 13, H("#E2553F"), lw=7) for q in (-126, 126)]; cr.restore()


def lencol75(cr, x, y, w, h, t, cor="#EEF2FF"):
    """lencol no varal, grande, na frente."""
    v = lambda i: 42 * sen(t * 5.0 + i * 1.1); cr.new_path(); cr.move_to(x, y); cr.line_to(x + w, y); cr.curve_to(x + w + v(0), y + h * .4, x + w + v(1), y + h * .7, x + w + v(2), y + h)
    for i in range(5): q = x + w - (i + 1) * w / 5; cr.curve_to(q + w / 7, y + h + 34, q + w / 14, y + h - 30, q + v(2) * (1 - i / 5), y + h)
    cr.line_to(x, y); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); [linha(cr, [(x + w * q, y + 30), (x + w * q + v(i) * .7, y + h - 60)], esc(H(cor), .10), 9) for i, q in enumerate((.2, .42, .66, .86))]; [rrect(cr, x + w * q - 11, y - 34, 22, 72, 7, H("#D9A05A"), lw=8) for q in (.06, .5, .94)]


# ================================================================ dentro do quartinho
def dentro75(cr, t, d, porta=1.0, luz=1.0):
    """la dentro: tijolo a vista, porta aberta a esquerda, janelinha, prateleira, radio, lampada."""
    parede75(cr, -330, 1470, 14, 27, 1, 132, 68, "#EFA07A", 0, None, 6, "#D9B59A"); piso(cr, 1470, "#C9786A", "#D98A7A", 170, 120); rodape(cr, 1470, "#8A5238")
    rrect(cr, 90, 640, 400, 832, 6, H("#FFF1DC"), lw=14); rrect(cr, 124, 676, 332, 796, 4, H("#BDE8FA"), lw=10); cr.save(); cr.rectangle(128, 680, 324, 788); cr.clip(); rrect(cr, 100, 1080, 380, 230, 0, H("#CDB9E6"), lw=9); rrect(cr, 100, 1300, 380, 200, 0, H("#8CC66E"), lw=9); circ(cr, 380, 790, 54, H("#FFE27A"), stroke=False); circ(cr, 200, 1080, 80, H("#6DB56B"), lw=9); cr.restore()
    poly(cr, [(124, 676), (40, 640), (40, 1520), (124, 1472)], H("#E2453B"), lw=12); cr.new_path(); cr.move_to(128, 1474); cr.line_to(456, 1474); cr.line_to(760, 1960); cr.line_to(-60, 1960); cr.close_path(); cr.set_source_rgba(1, .97, .78, .42); cr.fill()
    rrect(cr, 660, 620, 340, 26, 6, H("#8A5238"), lw=10); taca75(cr, 900, 620, .56, "REI" if False else "PORTÃO"); rrect(cr, 690, 520, 130, 98, 12, H("#3FA796"), lw=10); circ(cr, 726, 570, 26, H("#FFF6E4"), lw=8); [linha(cr, [(766, 548 + q * 18), (806, 548 + q * 18)], H("#1E5A50"), 7) for q in range(3)]; linha(cr, [(804, 520), (846, 440)], B.LINHA, 8)
    cr.save(); cr.translate(560, -320); cr.rotate(.085 * sen(t * 3.8)); cr.translate(-560, 320); linha(cr, [(560, -320), (560, 330)], B.LINHA, 10); circ(cr, 560, 370, 44, H("#FFF3B0") if luz > .3 else H("#D9D4C0"), lw=10); rrect(cr, 536, 312, 48, 34, 6, H("#8A8496"), lw=8); clarao(560, 370, 420, .55 * luz)(cr, t, d); cr.restore()


def fontes75(cr, x, y, s, t, k=1.0):
    """choro de chafariz: dois jatos em arco saindo dos olhos."""
    for l in (-1, 1):
        cr.new_path(); cr.move_to(x + l * 52 * s, y); cr.curve_to(x + l * 150 * s, y - 210 * s * k, x + l * 330 * s * k, y - 150 * s * k, x + l * 350 * s * k, y + 560 * s)
        for c, w, ds in ((B.LINHA, 46, 0), (H("#7CC4F2"), 30, 0), ((.92, .98, 1), 10, 1)): cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_width(w * s); cr.set_source_rgb(*c); ds and cr.set_dash([46 * s, 70 * s], -t * 900); cr.stroke_preserve(); cr.set_dash([])
        cr.new_path(); [circ(cr, x + l * (350 * k + 34 * math.cos(q)) * s, y + (560 + 26 * sen(q)) * s - 60 * s * ((t * 3 + q) % 1), 13 * s, H("#BFE4FA"), lw=6) for q in (0, 1.2, 2.4, 3.6, 5)]


PEITO = [0.0, 1]


def _peito(cr, L, tw=0, ty=0, tth=0, t=0.0, **k):
    """peito estufado; o botao de cima salta fora."""
    q, bt = PEITO
    if q > .02:
        w, h, y = tw * (.48 + .22 * q), tth * (.42 + .10 * q), ty + tth * (.40 - .05 * q); ellipse(cr, 0, y, w, h, L["camisa"], lw=11); cr.save(); cr.new_path(); cr.save(); cr.translate(0, y); cr.scale(w - 6, h - 6); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.clip()
        for i in range(-3, 4): cr.new_path(); cr.move_to(i * w * .16, y - h); cr.curve_to(i * w * .36, y - h * .4, i * w * .36, y + h * .4, i * w * .16, y + h); cr.set_source_rgb(*(L["cor2"] or (1, 1, 1))); cr.set_line_width(11); cr.stroke()
        cr.restore()
    [circ(cr, 0, ty + tth * z, 12, (1, 1, 1), lw=7) for z in ((.30, .62) if bt else (.62,))]


B.EXTRAS["peito75"] = {"tronco": _peito}


def grilo75(cr, x, y, s, t):
    cr.save(); cr.translate(x, y - 40 * s * abs(sen(t * 5))); cr.scale(s, s); [linha(cr, [(-20, -10), (-60, -56), (-86, 0)], c, w) for c, w in ((B.LINHA, 20), (H("#4A9A4E"), 9))]; ellipse(cr, 0, -20, 62, 26, H("#7DC957"), lw=9); circ(cr, 62, -36, 27, H("#7DC957"), lw=9); circ(cr, 70, -42, 8, B.LINHA, stroke=False); [linha(cr, [(70, -58), (100 + 20 * i, -110 + 14 * i)], B.LINHA, 6) for i in (0, 1)]; cr.restore()


def capa_rei75(cr, x, y, s, t, sobe=0.0):
    """capa vermelha atras do corpo (desenhar ANTES do boneco). (x, y) = pes."""
    w = 14 * sen(t * 5); o = y - (459 - sobe) * s; f = y - 96 * s; a = lambda q: x + q * s; cr.new_path(); cr.move_to(a(-92), o - 12 * s); cr.line_to(a(92), o - 12 * s); cr.curve_to(a(190), o + 60 * s, a(210) + w, f - 120 * s, a(236) + w, f); cr.curve_to(a(120) + w, f + 26 * s, a(-120) + w, f + 26 * s, a(-236) + w, f); cr.curve_to(a(-210) + w, f - 120 * s, a(-190), o + 60 * s, a(-92), o - 12 * s); cr.close_path(); B.fill_stroke(cr, H("#D9304A"), lw=12); [linha(cr, [(a(-226) + w + i * 41 * s, f - 14 * s), (a(-226) + w + i * 41 * s, f + 12 * s)], (1, 1, 1), 24 * s) for i in range(12)]
