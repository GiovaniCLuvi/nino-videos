"""Cenarios e objetos feitos SO para 'O nome inteiro' (N68): gelo, letras de pedra, rua do gol, janela da mae, as coisas que ele aprontou.
Cada cenario e f(cr, t, d) e pinta a tela inteira (com folga de 300 px pros lados)."""
from palco import *
from palco import CAB, CAM, PEL
import cen70 as S70, cen61 as S
from cen70 import ceu_, faixa, janela, porta, casa, arvore
from cen61 import papel, tabuas, rodape, quadro
from cen67 import mola
H = hexc


# ================================================================ o gelo
_BL = [(-.50, 0), (-.535, -.30), (-.475, -.60), (-.505, -.88), (-.42, -.985), (-.10, -1.0), (.22, -.975), (.44, -.995), (.505, -.87), (.465, -.56), (.53, -.27), (.50, 0)]
def bloco(cr, x, y, w, h, k=1.0, neve=0.0, racha=0.0, poca=0.0, forte=1.0):
    """bloco de gelo por CIMA de quem ja foi desenhado. (x, y) = meio da base. k = quanto ja subiu (0..1). neve = altura da touca branca. racha 0..1. poca = agua no chao."""
    P_ = [(x + a * w, y + b * h) for a, b in _BL]
    if poca > 0: ellipse(cr, x, y + 6, w * (.52 + .25 * poca), 26 + 20 * poca, H("#9AD4F2"), lw=6, alfa=.85)
    cr.save()
    if k < 1: cr.rectangle(x - w, y - h * 1.05 * k, 2 * w, h * 1.3); cr.clip()
    g = cairo.LinearGradient(x - w * .5, y - h, x + w * .5, y)
    for q, c, a in ((0, (.93, .99, 1), .48), (.45, (.66, .88, .99), .34), (1, (.38, .68, .93), .52)): g.add_color_stop_rgba(q, *c, a * forte)
    cr.new_path(); [cr.line_to(*p) for p in P_]; cr.close_path(); cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(*H("#2F6FA8")); cr.set_line_width(12); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    cr.new_path(); [cr.line_to(*p) for p in P_]; cr.close_path(); cr.clip()
    for a, b, c, al in ((-.44, -.95, .13, .55), (-.26, -.95, .05, .42), (.20, -.95, .10, .30)): poly(cr, [(x + a * w, y + b * h), (x + (a + c) * w, y + b * h), (x + (a + c - .16) * w, y - .10 * h), (x + (a - .16) * w, y - .10 * h)], (1, 1, 1), stroke=False, alfa=al * forte)
    for a in ([(.30, -1), (.36, -.70), (.52, -.55)], [(-.52, -.22), (-.34, -.14), (-.30, 0)], [(.52, -.18), (.34, -.12), (.24, 0)]): linha(cr, [(x + p * w, y + q * h) for p, q in a], (1, 1, 1), 7)
    if racha > 0:
        for a in ([(0, -1), (.05, -.78), (-.06, -.60), (.04, -.42), (-.03, -.2)], [(.05, -.78), (.24, -.66), (.30, -.46), (.48, -.36)], [(-.06, -.60), (-.26, -.50), (-.32, -.30), (-.5, -.22)], [(.04, -.42), (.20, -.26), (.22, 0)]):
            n = max(2, int(len(a) * racha + .999)); linha(cr, [(x + p * w, y + q * h) for p, q in a[:n]], H("#2F6FA8"), 12); linha(cr, [(x + p * w, y + q * h) for p, q in a[:n]], (1, 1, 1), 5)
    cr.restore()
    if k < 1: linha(cr, [(x - w * .5 + i * w * .125, y - h * 1.05 * k + (16 if i % 2 else -10)) for i in range(9)], (1, 1, 1), 15)
    if neve > 0 and k >= 1: touca(cr, x, y - h * .985, w * 1.06, neve)
    if k >= 1 and neve > 0:
        for a, l in ((-.47, 60), (-.38, 34), (.40, 46), (.48, 70)): poly(cr, [(x + a * w - 15, y - h * .93), (x + a * w + 15, y - h * .93), (x + a * w, y - h * .93 + l)], H("#DDF4FF"), lw=7)


def touca(cr, x, y, w, h):
    """neve em cima de alguma coisa."""
    cr.new_path(); cr.move_to(x - w / 2, y + 12); cr.curve_to(x - w * .55, y - h * .5, x - w * .38, y - h, x - w * .22, y - h * .86); cr.curve_to(x - w * .10, y - h * 1.35, x + w * .12, y - h * 1.3, x + w * .20, y - h * .9); cr.curve_to(x + w * .36, y - h * 1.1, x + w * .56, y - h * .5, x + w / 2, y + 12)
    for i in range(6): a = x + w / 2 - (i + 1) * w / 6; cr.curve_to(a + w / 6 * .8, y + 44, a + w / 6 * .2, y + 44, a, y + 12)
    cr.close_path(); B.fill_stroke(cr, (1, 1, 1), lw=9)


def frio68(cr, x, y, w, h, t):
    """o frio saindo do gelo: nevoa que escorre no pe do bloco e floquinhos caindo da touca. da vida ao que esta parado."""
    q = w / 690
    for i in range(16):
        g = (sen(i * 91.7) * 43758.5) % 1; r = (sen(i * 47.3) * 24634.6) % 1; u = (g + t * (.30 + .22 * r)) % 1
        ellipse(cr, x + (r - .5) * w * 1.16 + 24 * q * sen(t * 2.6 + i * 1.7), y - h * (1.0 - u), (9 + 7 * g) * q, (9 + 7 * g) * q, (1, 1, 1), stroke=False, alfa=.95 * min(1, (1 - u) * 6))
    for i in range(12):
        l = 1 if i % 2 else -1; u = (i * .37 + t * .62) % 1
        ellipse(cr, x + l * (w * .22 + w * .42 * u), y - 4 * q - (26 + 16 * (i % 3)) * u * q, (70 + 76 * u) * q, (24 + 20 * u) * q, (1, 1, 1), stroke=False, alfa=.50 * (1 - u) * min(1, u * 6))


def gelado(q, x, y, w, h, **k):
    """q = ator ou f(cr, t, d); desenha e poe dentro do gelo. cada coisa de k pode ser f(t)."""
    def f(cr, t, d):
        v = {a: (b(t) if callable(b) else b) for a, b in k.items()}; X_, Y_, W_, H_ = [a(t) if callable(a) else a for a in (x, y, w, h)]; ellipse(cr, X_, Y_ + 8, W_ * .56, 26, (.1, .06, .2), stroke=False, alfa=.18); (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d); v.get("k", 1) > 0 and bloco(cr, X_, Y_, W_, H_, **v); v.get("k", 1) >= 1 and frio68(cr, X_, Y_, W_, H_, t)
    return f


def borda_gelada(k, cor=(.93, .985, 1)):
    """a tela de quem assiste vai congelando pelas beiradas. k(t) 0..1."""
    def f(cr, t, d):
        u = k(t)
        if u <= 0: return
        cr.save(); g = cairo.RadialGradient(540, 960, max(1, 900 * (1 - u) + 160), 540, 960, 1250); g.add_color_stop_rgba(0, .8, .95, 1, 0); g.add_color_stop_rgba(.35, .82, .95, 1, .55 * min(1, u * 1.6)); g.add_color_stop_rgba(1, .95, .99, 1, .95); cr.set_source(g); cr.paint(); cr.restore()
        for i in range(34):
            a = i * .1848 + .06 * sen(i * 7.7); R = 1250; L_ = (230 + 230 * abs(sen(i * 2.9))) * min(1, u * 1.25); c, s_ = math.cos(a), sen(a); q = min(abs(600 / (c or 1e-6)), abs(1020 / (s_ or 1e-6))); x0, y0 = 540 + c * q, 960 + s_ * q; x1, y1 = x0 - c * L_, y0 - s_ * L_
            nx, ny = -s_, c; pts = [(x0 + nx * 62, y0 + ny * 62), (x1, y1), (x0 - nx * 62, y0 - ny * 62)]; poly(cr, pts, cor, stroke=False, alfa=.94); linha(cr, pts, H("#8FCBEA"), 7)
            for j in (.35, .6): mx, my = x0 + (x1 - x0) * j, y0 + (y1 - y0) * j; [linha(cr, [(mx, my), (mx + nx * l * 70 * (1 - j) * u - c * 60 * u, my + ny * l * 70 * (1 - j) * u - s_ * 60 * u)], (1, 1, 1), 8) for l in (-1, 1)]
    return f


def floco(cr, x, y, r, rot=0.0, cor=(1, 1, 1), lw=9):
    for i in range(6):
        a = rot + i * 1.0472; c, s_ = math.cos(a), sen(a); linha(cr, [(x, y), (x + r * c, y + r * s_)], cor, lw)
        for l in (-1, 1): b = a + l * .7; linha(cr, [(x + r * .58 * c, y + r * .58 * s_), (x + r * .58 * c + r * .34 * math.cos(b), y + r * .58 * s_ + r * .34 * sen(b))], cor, lw)


def poca(cr, x, y, w, t=0.0):
    ellipse(cr, x, y, w, w * .13, H("#8CCBEF"), lw=8); ellipse(cr, x - w * .2, y - w * .03, w * .42, w * .035, (1, 1, 1), stroke=False, alfa=.6)


# ================================================================ letras que pesam
def letrao(cr, txt, x, y, k=300, rot=0.0, cor="#FFD84D", fundo="#B4552A", prof=26, s=1.0, dirx=1.0):
    """palavra em bloco, com lado de pedra: e o nome voando pela rua."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for i in range(prof, 0, -3): texto(cr, txt, i * .7 * dirx, i, k, H(fundo), contorno=B.LINHA, lw=18) if i == prof else texto(cr, txt, i * .7 * dirx, i, k, H(fundo))
    texto(cr, txt, 0, 0, k, H(cor), contorno=B.LINHA, lw=14); cr.restore()


# ================================================================ a rua do gol
def trave(cr, x, y, s=1.0, frente=True):
    """golzinho de rua com rede; (x, y) = meio da base."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i in range(9): linha(cr, [(-230 + i * 57, -330), (-250 + i * 62, 0)], (1, 1, 1), 5)
    for j in range(6): linha(cr, [(-236, -300 + j * 58), (236, -300 + j * 58)], (1, 1, 1), 5)
    for w, c in ((38, B.LINHA), (22, H("#F4F1EA"))): cr.new_path(); cr.move_to(-250, 0); cr.line_to(-250, -340); cr.line_to(250, -340); cr.line_to(250, 0); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()


def rua68(cr, t, d, tarde=0.0, gol=815, muro=True, cal=True):
    """a rua do jogo: casa amarela da mae (12), muro com 'PROIBIDO JOGAR BOLA' e o gol bem na frente. tarde 0..1."""
    mis = lambda a, b: "#" + "".join(f"{int(round((q * (1 - tarde) + r * tarde) * 255)):02X}" for q, r in zip(H(a), H(b)))
    ceu_(cr, mis("#7CCBF0", "#F28C5E"), mis("#E6F6EE", "#FFE3A6"), 1300); circ(cr, 900, 300 + 520 * tarde, 92, H(mis("#FFF0A8", "#FFD37A")), stroke=False); nuvens(300, 3)(cr, t, d); luz = "#FFE9A8" if tarde > .6 else None
    casa(cr, -290, 1490, 330, 780, mis("#F2A0A8", "#D9808E"), "#9A5B4A", "#7A5AA8", luz=luz, num=10); casa(cr, 60, 1490, 400, 860, mis("#F7D070", "#E8AE5A"), "#B0563C", "#3E7FB8", luz=luz, num=12)
    if muro:
        arvore(cr, 590, 1040, .9, mis("#7CC07A", "#8FA85E")); arvore(cr, 960, 1040, 1.1, mis("#6DB56B", "#7F9C55")); rrect(cr, 470, 1020, 960, 470, 4, H(mis("#8FC7B0", "#7BA596")), lw=8); rrect(cr, 455, 996, 990, 42, 6, H(mis("#CFE8DC", "#B9CFC2")), lw=7)
        for i, w in enumerate(("PROIBIDO", "JOGAR BOLA")): texto(cr, w, 775, 1134 + i * 88, 84, H(mis("#3E7A66", "#3A6455")))
    faixa(cr, 1490, mis("#E3DACB", "#D6B99E")); faixa(cr, 1560, mis("#A9AFBC", "#9C8E98"))
    if cal: [linha(cr, [(-320, 1690), (1420, 1690)], (1, 1, 1), 9), linha(cr, [(300, 1562), (180, 2300)], (1, 1, 1), 9)]
    if gol: trave(cr, gol, 1600, 1.0)


def bola(cr, x, y, r=54, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); circ(cr, 0, 0, r, (1, 1, 1), lw=9); poly(cr, [(r * .36 * math.cos(i * 1.2566 - 1.571), r * .36 * sen(i * 1.2566 - 1.571)) for i in range(5)], B.LINHA, stroke=False)
    for i in range(5): a = i * 1.2566 - 1.571; linha(cr, [(r * .36 * math.cos(a), r * .36 * sen(a)), (r * .82 * math.cos(a), r * .82 * sen(a))], B.LINHA, 6); b = a + .628; poly(cr, [(r * .94 * math.cos(b - .22), r * .94 * sen(b - .22)), (r * .94 * math.cos(b + .22), r * .94 * sen(b + .22)), (r * .66 * math.cos(b), r * .66 * sen(b))], B.LINHA, stroke=False)
    cr.restore()


def atras_do_gol(quem, tarde=0.0):
    """camera atras da rede: quem(cr, t, d) aparece la na frente, a rede fica por cima."""
    def f(cr, t, d):
        rua68(cr, t, d, tarde, gol=None); quem(cr, t, d)
        for i in range(-3, 14): linha(cr, [(i * 120 - 60, -200), (i * 120 - 60 + 40 * sen(i), 2100)], (1, 1, 1), 7)
        for j in range(20): linha(cr, [(-300, j * 118 - 60), (1400, j * 118 - 60 + 26 * sen(j))], (1, 1, 1), 7)
    return f


# ================================================================ a janela da mae
def janela_mae(abre, quem=None, cor="#F7D070", ven="#3E7FB8"):
    """fachada amarela de perto: a janela da mae escancara. abre(t) 0..1. quem(cr, t, d) aparece dentro."""
    def f(cr, t, d):
        k = abre(t); ceu_(cr, cor, cor); [linha(cr, [(-320, 170 + j * 150), (1420, 170 + j * 150)], esc(H(cor), .10), 7) for j in range(13)]
        rrect(cr, 200, 470, 680, 800, 14, (1, 1, 1), lw=12); rrect(cr, 240, 510, 600, 720, 6, H("#5A3E62"), lw=9); rrect(cr, 300, 600, 180, 220, 8, H("#7A5880"), stroke=False); rrect(cr, 330, 630, 120, 160, 4, H("#F2C230"), stroke=False)
        if quem: cr.save(); cr.rectangle(-320, -320, 1740, 1552); cr.clip(); quem(cr, t, d); cr.restore()
        for l in (-1, 1):
            w = 300 * (1 - k) + 70 * k if k < 1 else 70; X0 = 540 + l * 300 if k > .02 else 540 + l * 300; x_ = X0 - w if l > 0 else X0
            if k > .5: w = 60 + 230 * (k - .5) * 2; x_ = X0 if l > 0 else X0 - w
            rrect(cr, x_, 500, w, 740, 6, H(ven), lw=11); [linha(cr, [(x_ + 14, 548 + j * 46), (x_ + w - 14, 548 + j * 46)], esc(H(ven), .22), 9) for j in range(15)]
        rrect(cr, 160, 1232, 760, 64, 10, (1, 1, 1), lw=11); rrect(cr, 210, 1270, 660, 150, 14, H("#C9723A"), lw=11)
        for i in range(9): x = 246 + i * 74; circ(cr, x, 1262 - 14 * (i % 2), 44, H("#6DB56B"), lw=7); [circ(cr, x + 20 * math.cos(a), 1240 - 14 * (i % 2) + 20 * sen(a), 15, H("#E2553F" if i % 3 else "#F2879B"), lw=5) for a in (0, 1.57, 3.14, 4.71)]; circ(cr, x, 1240 - 14 * (i % 2), 11, H("#F7C948"), lw=4)
    return f


def predio68(abertas, quem=None):
    """predio de janelas; abertas(t, i) 0..1; quem(cr, t, i, x, y) desenha o vizinho (peito na beirada x, y)."""
    def f(cr, t, d):
        ceu_(cr, "#8FD3F2", "#8FD3F2"); rrect(cr, -320, -320, 1740, 2600, 0, H("#D98F74"), stroke=False); [linha(cr, [(-320, -40 + j * 70), (1420, -40 + j * 70)], H("#CC8066"), 6) for j in range(34)]
        for i in range(6):
            x, y = 300 + 480 * (i % 2), 610 + 560 * (i // 2); k = abertas(t, i); rrect(cr, x - 190, y - 400, 380, 420, 12, (1, 1, 1), lw=11); rrect(cr, x - 160, y - 370, 320, 370, 4, H("#4A3E6E" if i % 2 else "#5E4A44"), lw=9)
            if k > .3 and quem: cr.save(); cr.rectangle(x - 400, y - 900, 800, 902); cr.clip(); quem(cr, t, i, x, y); cr.restore()
            if k < 1: rrect(cr, x - 160, y - 370, 320, 370 * (1 - k), 4, H("#F3E7D2"), lw=8); [linha(cr, [(x - 150, y - 350 + q * 40), (x + 150, y - 350 + q * 40)], H("#DCCBAE"), 6) for q in range(int(9 * (1 - k)))]
            rrect(cr, x - 214, y, 428, 40, 8, (1, 1, 1), lw=10); rrect(cr, x - 150, y - 44 if i % 3 == 1 else y + 40, 300 if i % 3 == 1 else 0, 0, 2, (1, 1, 1), stroke=False)
    return f


# ================================================================ dentro da cabeca / as coisas que ele aprontou
def arquivo(cr, t, d, abre=0.0):
    """dentro da cabeca do Nino: um arquivo com tudo que ele aprontou."""
    ceu_(cr, "#5B4BA0", "#8C6BC9"); [circ(cr, (i * 257) % 1500 - 200, (i * 181) % 1500, 40 + i % 4 * 26, H("#6A59B0"), stroke=False) for i in range(16)]; faixa(cr, 1560, "#4A3C86")
    for c in range(2):
        x = 110 + c * 440; rrect(cr, x, 330, 420, 1240, 14, H("#8FA3B8"), lw=12)
        for r in range(4):
            i = c * 4 + r; k = max(0, min(1, abre * 3.2 - ((i * 5) % 8) * .28)); y = 356 + r * 302; o = 70 * k; rrect(cr, x + 22, y, 376, 280, 10, H("#6E8198"), lw=9)
            if k > 0:
                for q in range(5): cr.save(); cr.translate(x + 70 + q * 70, y + 40 - 70 * k + 10 * sen(t * 20 + q + i)); cr.rotate(.25 * sen(q * 2.7 + i)); rrect(cr, -44, -40, 88, 130, 6, H(("#FFF6DC", "#FFFFFF", "#F7E3A8")[q % 3]), lw=7); cr.restore()
            rrect(cr, x + 22 - o * .3, y + 60 * k, 376 + o * .6, 220 + 60 * (1 - k), 10, H("#B9C8D8"), lw=11); rrect(cr, x + 110, y + 120 + 20 * k, 200, 66, 6, (1, 1, 1), lw=8); texto(cr, ("PUDIM", "VASO", "PROVA", "BOLA", "CONTROLE", "TINTA", "CHUVEIRO", "???")[i], x + 210, y + (168 if i not in (4, 6) else 165) + 20 * k, 42 if i not in (4, 6) else 32, B.LINHA); rrect(cr, x + 160, y + 214 + 20 * k, 100, 26, 12, H("#5E6B7E"), lw=7)


def foto_(cr, x, y, des, rot=0.0, s=1.0, leg=None):
    """foto de instantanea com alfinete; des(cr) desenha em volta de (0, 0), cabe em 250 x 230."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -150 + 10, -150 + 14, 300, 360, 8, (.1, .05, .1), stroke=False, alfa=.25); rrect(cr, -150, -150, 300, 360, 8, (1, 1, 1), lw=10); rrect(cr, -126, -126, 252, 246, 4, H("#BFE3F2"), lw=7); cr.save(); cr.rectangle(-122, -122, 244, 238); cr.clip(); des(cr); cr.restore()
    if leg: texto(cr, leg, 0, 184, 54 if len(leg) < 7 else 42, B.LINHA)
    circ(cr, 0, -146, 17, H("#E2553F"), lw=7); cr.restore()


def cortica(cr, t, d): ceu_(cr, "#8A5238", "#8A5238"); rrect(cr, -40, 130, 1160, 1560, 20, H("#D9A566"), lw=14); [ellipse(cr, (i * 211) % 1080, 170 + (i * 337) % 1480, 12, 7, H("#C48F48"), stroke=False) for i in range(70)]


def pudim(cr, x, y, s=1.0, come=0.0, t=0.0):
    """pudim no prato; come 0 inteiro .. 1 so a calda."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 0, 200, 38, (1, 1, 1), lw=11); ellipse(cr, 0, -6, 150, 24, H("#B5652A"), lw=7)
    if come < 1:
        cr.save(); cr.rectangle(-260, -400, 420 - 330 * come, 420); cr.clip(); q = 5 * sen(t * 9); cr.new_path(); cr.move_to(-136, -8); cr.curve_to(-126, -60, -112 + q, -120, -96 + q, -160); cr.line_to(96 + q, -160); cr.curve_to(112 + q, -120, 126, -60, 136, -8); cr.close_path(); B.fill_stroke(cr, H("#F7CE72"), lw=11); cr.new_path(); cr.move_to(-98 + q, -164); cr.curve_to(-112, -120, -104, -104, -84, -112); cr.curve_to(-70, -84, -50, -84, -42, -114); cr.curve_to(-20, -70, 8, -72, 14, -112); cr.curve_to(34, -88, 52, -88, 60, -114); cr.curve_to(84, -100, 108, -112, 98 + q, -164); cr.close_path(); B.fill_stroke(cr, H("#A8521E"), lw=9); ellipse(cr, q, -164, 98, 20, H("#C0692F"), lw=8); cr.restore()
    cr.restore()


def vaso68(cr, x, y, s=1.0, rot=0.0, colado=False, quebra=0.0, flor=True):
    """o vaso da mae. (x, y) = base. colado = remendado com chiclete, torto. quebra 0..1 = cacos voando."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    def corpo():
        cr.new_path(); cr.move_to(-70, 0); cr.curve_to(-190, -90, -180, -280, -70, -330); cr.line_to(-86, -400); cr.line_to(86, -400); cr.line_to(70, -330); cr.curve_to(180, -280, 190, -90, 70, 0); cr.close_path()
    if quebra <= 0:
        if flor:
            for a, h, c in ((-.42, 250, "#F2C230"), (0, 310, "#E2553F"), (.42, 240, "#F2879B")): x1, y1 = h * sen(a), -390 - h * math.cos(a) + 40; linha(cr, [(0, -380), (x1, y1)], B.LINHA, 20); linha(cr, [(0, -380), (x1, y1)], H("#5BA05A"), 11); [circ(cr, x1 + 34 * math.cos(b), y1 + 34 * sen(b), 27, H(c), lw=7) for b in (0, 1.257, 2.513, 3.77, 5.027)]; circ(cr, x1, y1, 21, H("#FFE58A"), lw=6)
        corpo(); B.fill_stroke(cr, H("#4FA3E3"), lw=12); cr.save(); corpo(); cr.clip(); rrect(cr, -220, -240, 440, 60, 0, (1, 1, 1), stroke=False); rrect(cr, -220, -150, 440, 26, 0, (1, 1, 1), stroke=False); [circ(cr, -150 + i * 60, -210, 16, H("#E2553F"), stroke=False) for i in range(6)]; cr.restore(); corpo(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke()
        if colado:
            for p in ([(-150, -270), (-70, -210), (-90, -120), (10, -80), (0, 0)], [(-70, -210), (50, -240), (90, -330)], [(10, -80), (100, -130), (166, -190)], [(50, -240), (100, -130)]): linha(cr, p, B.LINHA, 34); linha(cr, p, H("#F78FB8"), 22)
            for a, b, r in ((-70, -210, 30), (10, -80, 34), (50, -240, 27), (100, -130, 24)): circ(cr, a, b, r, H("#F78FB8"), lw=8); circ(cr, a - 8, b - 9, r * .3, (1, 1, 1), stroke=False, alfa=.8)
    else:
        for i, (px, py, r) in enumerate(((-90, -90, 74), (80, -80, 70), (-110, -220, 78), (100, -230, 74), (0, -160, 82), (-50, -340, 56), (60, -350, 60), (0, -20, 60))):
            u = quebra; a = i * 2.4; cr.save(); cr.translate(px * (1 + 2.4 * u) + 40 * sen(a) * u, py - 330 * u * (1 - u) * (1 + .5 * sen(a * 1.7)) + (0 - py) * u * u); cr.rotate(3.2 * u * sen(a)); poly(cr, [(r * math.cos(b), r * sen(b)) for b in (.2 + a, 1.6 + a, 2.9 + a, 4.6 + a)], H("#4FA3E3" if i % 3 else "#FFFFFF"), lw=10); cr.restore()
        for i, c in enumerate(("#F2C230", "#E2553F", "#F2879B")): u = quebra; cr.save(); cr.translate((i - 1) * 260 * u, -560 + 520 * u * u - 200 * u); cr.rotate(u * (4 - 3 * i)); linha(cr, [(0, 0), (0, 150)], H("#5BA05A"), 13); [circ(cr, 34 * math.cos(b), 34 * sen(b), 27, H(c), lw=7) for b in (0, 1.257, 2.513, 3.77, 5.027)]; circ(cr, 0, 0, 21, H("#FFE58A"), lw=6); cr.restore()
    cr.restore()


def prova(cr, x, y, s=1.0, rot=0.0, nota="2,0", xs=4):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -210, -270, 420, 540, 8, (1, 1, 1), lw=12); texto(cr, "MATEMÁTICA", -88, -200, 32, B.LINHA)
    for i, w in enumerate(("7 x 8 = 54", "9 + 6 = 13", "12 - 5 = 8", "6 x 6 = 66")): texto(cr, w, -40, -110 + i * 86, 56, H("#4A6FA8")); i < xs and [linha(cr, [(140, -148 + i * 86), (184, -104 + i * 86)], H("#E2453B"), 13), linha(cr, [(184, -148 + i * 86), (140, -104 + i * 86)], H("#E2453B"), 13)]
    cr.save(); cr.translate(146, -212); cr.rotate(.14); texto(cr, nota, 0, 20, 104, H("#E2453B")); cr.restore(); cr.restore()


def controle(cr, x, y, s=1.0, rot=0.0, derrete=0.0):
    """controle remoto; derrete 0..1 escorre."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if derrete > 0:
        cr.new_path(); cr.move_to(-62, -170); cr.line_to(62, -170); cr.curve_to(74, 0, 50, 90, 74 + 40 * derrete, 170); cr.curve_to(60, 210 + 160 * derrete, 40, 150, 24, 180); cr.curve_to(10, 230 + 220 * derrete, -14, 220, -20, 180); cr.curve_to(-40, 150 + 90 * derrete, -70, 260 * derrete + 120, -74 - 24 * derrete, 170); cr.curve_to(-50, 60, -72, 0, -62, -170); cr.close_path(); B.fill_stroke(cr, H("#3C3A45"), lw=11)
    else: rrect(cr, -62, -180, 124, 360, 28, H("#3C3A45"), lw=11)
    circ(cr, 0, -136, 18, H("#E2453B"), lw=6)
    for i in range(9): a, b = -34 + 34 * (i % 3), -80 + 46 * (i // 3) + 26 * derrete * abs(sen(i * 1.7)); circ(cr, a, b, 12, H("#C9CED8"), stroke=False)
    if derrete <= 0: circ(cr, 0, 96, 34, H("#6E7488"), lw=6); rrect(cr, -30, 142, 60, 18, 8, H("#C9CED8"), stroke=False)
    cr.restore()


def bucket(cr, x, y, s=1.0, rot=0.0, cheia=1.0):
    """balde de pipoca; (x, y) = base."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if cheia > 0: [circ(cr, -96 + (i * 47) % 200, -236 - 26 * abs(sen(i * 1.9)) - (i % 3) * 16, 32, H("#FFF3C8" if i % 3 else "#FFE08A"), lw=6) for i in range(14)]
    poly(cr, [(-130, -230), (130, -230), (96, 0), (-96, 0)], (1, 1, 1), lw=11)
    for i in range(4): a, b = -130 + i * 74, -130 + i * 74 + 37; k = lambda q: q * 96 / 130; poly(cr, [(a, -224), (b, -224), (k(b), -6), (k(a), -6)], H("#E2453B"), stroke=False)
    cr.new_path(); cr.move_to(-130, -230); cr.line_to(130, -230); cr.line_to(96, 0); cr.line_to(-96, 0); cr.close_path(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke(); cr.restore()


def diploma(cr, x, y, s=1.0, rot=0.0, costas=False, k=3):
    """k = quantas linhas ja apareceram."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -380 + 12, -270 + 18, 760, 540, 10, (.1, .05, .1), stroke=False, alfa=.22); rrect(cr, -380, -270, 760, 540, 10, H("#FFF6DC"), lw=13)
    if not costas:
        cr.new_path(); B.rrect_path(cr, -350, -240, 700, 480, 8); cr.set_source_rgb(*H("#D9A441")); cr.set_line_width(12); cr.stroke(); cr.new_path(); B.rrect_path(cr, -330, -220, 660, 440, 4); cr.set_source_rgb(*H("#D9A441")); cr.set_line_width(5); cr.stroke()
        if k > 0: texto(cr, "1º LUGAR", 0, -108, 122, H("#C0432F"))
        if k > 1: texto(cr, "CONCURSO DE REDAÇÃO", 0, -24, 49, B.LINHA)
        if k > 2: texto(cr, "Nino Augusto Ferreira da Silva", 0, 62, 40, H("#3E5FA8")); linha(cr, [(-280, 84), (280, 84)], H("#B9A67E"), 5)
        poly(cr, [(196, 150), (170, 250), (206, 226), (236, 256), (244, 150)], H("#E2453B"), lw=8); circ(cr, 218, 130, 54, H("#F2C230"), lw=9); circ(cr, 218, 130, 36, H("#FFDD6E"), stroke=False); B.estrela and estrela(cr, 218, 130, 24, H("#E2453B")) if hasattr(B, "estrela") else None
        [linha(cr, [(-250 + i * 170, 170), (-130 + i * 170, 170)], B.LINHA, 5) for i in range(2)]
    cr.restore()


def podio(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for a, h, n, c in ((-330, 190, "2", "#C9CED8"), (110, 150, "3", "#D99A5E"), (-110, 320, "1", "#F2C230")): rrect(cr, a, -h, 220, h, 8, H(c), lw=12); texto(cr, n, a + 110, -h + 130, 130, (1, 1, 1), contorno=B.LINHA, lw=16)
    cr.restore()


# ================================================================ lugares das confissoes
def cozinha_noite(abre):
    """cozinha apagada; a porta da geladeira abre e a luz sai. abre(t) 0..1"""
    def f(cr, t, d):
        k = abre(t); papel(cr, "#33406E", "#3B4A7C", "bola", 1500); faixa(cr, 1500, "#2A3358"); [rrect(cr, -320 + i * 180, 1504 + j * 120, 180, 120, 0, H("#323D68"), stroke=False) for i in range(10) for j in range(7) if (i + j) % 2]; janela(cr, 60, 430, 300, 360, vidro="#1E2A55"); circ(cr, 270, 520, 40, H("#F4F1D0"), stroke=False)
        rrect(cr, -320, 1130, 560, 380, 8, H("#3E4E86"), lw=9); rrect(cr, -340, 1096, 600, 48, 8, H("#6E7FB5"), lw=9)
        rrect(cr, 560, 480, 460, 1040, 30, H("#A9B8DA"), lw=12)
        if k > .02:
            rrect(cr, 590, 510, 400, 980, 12, H("#FFF9DC"), lw=9); [rrect(cr, 596, 760 + i * 230, 388, 16, 2, H("#C9D6E6"), lw=5) for i in range(3)]; rrect(cr, 620, 660, 60, 100, 8, H("#E2553F"), lw=7); rrect(cr, 700, 620, 70, 140, 10, H("#7DBB6A"), lw=7); [circ(cr, 640 + i * 60, 962, 28, H("#F2A03D"), lw=7) for i in range(3)]; rrect(cr, 830, 880, 110, 110, 10, H("#4FA3E3"), lw=7)
            poly(cr, [(590, 520), (1000, 520), (700, 1900), (-240, 1900)], (1, .97, .75), stroke=False, alfa=.30 * k)
        w = 460 * (1 - k); x0 = 1020 - w if k < .5 else 1020
        if k < 1: rrect(cr, 560 + (460 - w) if k < .98 else 1020, 480, max(26, w), 1040, 26, H("#C7D3EC"), lw=12)
        if k >= .98: rrect(cr, 1014, 470, 330, 1060, 26, H("#C7D3EC"), lw=12); [rrect(cr, 1050, 560 + i * 280, 270, 60, 6, H("#E9EEF8"), lw=8) for i in range(3)]
        else: rrect(cr, 590 + (460 - w), 850, 24, 200, 10, H("#7F8FBE"), lw=7)
    return f


def sala68(cr, t, d, vidro=True):
    """sala com a mesinha do vaso (tampo em y = 1290, x 380..700)."""
    papel(cr, "#9CCFC4", "#8FC3B8", "flor", 1500); tabuas(cr, 1500, "#A8683C"); rodape(cr, 1506); janela(cr, 730, 420, 330, 420, cort="#F2C230"); quadro(cr, 190, 640, 260, 300, "#FFF1D0", des=lambda c: (circ(c, 0, 20, 62, H("#EDBB97"), lw=7), poly(c, [(-70, 0), (0, -90), (70, 0)], H("#4A3226"), lw=7), circ(c, -22, 20, 7, B.LINHA, stroke=False), circ(c, 22, 20, 7, B.LINHA, stroke=False)))
    rrect(cr, 380, 1284, 320, 34, 8, H("#C9814A"), lw=10); [rrect(cr, q, 1316, 30, 300, 5, H("#A8683C"), lw=8) for q in (404, 646)]; ellipse(cr, 540, 1288, 110, 14, (1, 1, 1), lw=6)


def quarto_colchao(lev):
    """a cama do Nino de lado e bem de perto: o colchao levanta e aparece tudo que mora embaixo. lev(t) 0..1"""
    def f(cr, t, d):
        k = lev(t); papel(cr, "#7FA6D9", "#7299CF", "listra", 1500); tabuas(cr, 1560, "#8A5A3E"); janela(cr, 80, 330, 300, 360, cort="#E2553F"); quadro(cr, 820, 480, 260, 220, "#2F4F6F", des=lambda c: (circ(c, 0, 0, 50, H("#F2C230"), lw=6), circ(c, 60, -40, 20, H("#E2553F"), lw=5)))
        rrect(cr, -100, 1000, 90, 700, 10, H("#A8683C"), lw=11); rrect(cr, 1070, 1160, 90, 540, 10, H("#A8683C"), lw=11); rrect(cr, -60, 1470, 1180, 130, 8, H("#C9814A"), lw=11)
        if k > .05:
            for i, (x, c) in enumerate(((150, "#E2553F"), (840, "#7DBB6A"))): S.meia(cr, x, 1456, 1.4 + i, c, "#FFFFFF", .8)
            ellipse(cr, 960, 1462, 90, 18, (1, 1, 1), lw=8); circ(cr, 990, 1444, 22, H("#C0692F"), lw=6)
            [rrect(cr, 640 + 10 * i, 1440 - i * 20, 150, 22, 4, H(c), lw=7) for i, c in enumerate(("#4FA3E3", "#F2C230"))]
        cr.save(); cr.translate(1130, 1470); cr.rotate(.30 * k); rrect(cr, -1200, -220, 1200, 220, 40, H("#F4F1EA"), lw=12); [linha(cr, [(-1160 + i * 90, -210), (-1160 + i * 90, -10)], H("#C9D6E6"), 9) for i in range(13)]; rrect(cr, -1210, -260, 900, 120, 40, H("#E2703A"), lw=12); [circ(cr, -1130 + i * 130, -200, 24, H("#F2A05A"), stroke=False) for i in range(6)]; cr.restore()
    return f


def microondas(cr, x, y, s=1.0, liga=False, t=0.0, dentro=None, aberta=False, relogio_="02:00"):
    """micro-ondas de frente; (x, y) = meio da base. dentro(cr) em volta de (0, 0) = meio do prato."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); q = (5 * sen(t * 50) if liga else 0); cr.translate(q, 0); rrect(cr, -420, -470, 840, 470, 24, H("#D8DEE8"), lw=13); [rrect(cr, a, -8, 70, 30, 6, H("#5E6B7E"), lw=8) for a in (-360, 290)]
    rrect(cr, -380, -430, 560, 390, 14, H("#FFE58A") if liga else H("#3A3F55"), lw=11); ellipse(cr, -100, -90, 200, 34, H("#CFE3EE"), lw=8)
    if dentro: cr.save(); cr.rectangle(-374, -424, 548, 378); cr.clip(); cr.translate(-100, -110); dentro(cr); cr.restore()
    if not aberta: rrect(cr, -380, -430, 560, 390, 14, H("#2A2F45"), stroke=False, alfa=.28); [linha(cr, [(-340 + i * 60, -400), (-370 + i * 60, -60)], (1, 1, 1), 5) for i in range(0)]; poly(cr, [(-330, -420), (-230, -420), (-330, -50), (-372, -50), (-372, -300)], (1, 1, 1), stroke=False, alfa=.25); rrect(cr, 130, -380, 26, 290, 12, H("#AEB9C9"), lw=8)
    else: rrect(cr, -640, -450, 250, 430, 14, H("#C2CAD8"), lw=12); rrect(cr, -610, -410, 190, 350, 10, H("#8A94A8"), lw=8)
    rrect(cr, 210, -420, 180, 84, 10, H("#23303A"), lw=8); texto(cr, relogio_, 300, -358, 60, H("#7CF29A"))
    for i in range(9): rrect(cr, 212 + 62 * (i % 3), -310 + 62 * (i // 3), 50, 48, 8, (1, 1, 1), lw=6)
    rrect(cr, 212, -110, 174, 60, 12, H("#E2553F" if liga else "#7DBB6A"), lw=8); cr.restore()


def cozinha_mo(cr, t, d):
    """bancada da cozinha de perto (tampo em y = 1420)."""
    papel(cr, "#F7C9A0", "#F2BC90", "bola", 1420); rrect(cr, -320, 330, 1740, 60, 6, H("#A8683C"), lw=10); [rrect(cr, 40 + i * 150, 210 - 20 * (i % 2), 90, 120 + 20 * (i % 2), 12, H(c), lw=8) for i, c in enumerate(("#E2553F", "#FFFFFF", "#4FA3E3", "#7DBB6A", "#F2C230", "#FFFFFF", "#F2879B"))]; [rrect(cr, -320 + i * 150, 1130 + j * 145, 142, 138, 6, H("#FFFFFF" if (i + j) % 2 else "#FBE6D2"), lw=5) for i in range(12) for j in range(2)]
    rrect(cr, -340, 1420, 1780, 70, 8, H("#FFF1D0"), lw=11); rrect(cr, -320, 1490, 1740, 900, 0, H("#4E9C8E"), lw=9); [rrect(cr, -260 + i * 420, 1550, 370, 700, 12, H("#3F8678"), lw=9) for i in range(4)]


def sala_revirada(cr, t, d):
    """a sala depois que o pai procurou o controle."""
    papel(cr, "#C9A6D9", "#BE99CF", "listra", 1500); tabuas(cr, 1500, "#8A5A3E"); rodape(cr, 1506); quadro(cr, 230, 560, 280, 220, "#BFE3F2", des=lambda c: poly(c, [(-100, 60), (-30, -50), (20, 20), (60, -20), (110, 60)], H("#7DBB6A"), lw=6), rot=.22)
    rrect(cr, 580, 700, 460, 300, 16, H("#3C3A45"), lw=12); rrect(cr, 608, 728, 404, 244, 8, H("#5E6B8E"), lw=8); [rrect(cr, 616 + (int(t * 24) * 53 + i * 71) % 330, 740 + i * 22, 60, 8, 0, (1, 1, 1), stroke=False, alfa=.6) for i in range(10)]; rrect(cr, 550, 1100, 520, 420, 10, H("#A8683C"), lw=11); [rrect(cr, 580 + i * 236 + (0 if i else -16), 1140 + (0 if i else 26), 218, 150, 8, H("#C08254" if i else "#5E3A26"), lw=9) for i in (0, 1)]; [rrect(cr, 580 + i * 236, 1320, 218, 170, 8, H("#C08254"), lw=9) for i in (0, 1)]; [circ(cr, a, b, 13, H("#F2C230"), lw=6) for a, b in ((925, 1215), (690, 1405), (925, 1405))]; cr.save(); cr.translate(660, 1330); cr.rotate(.16); rrect(cr, -120, -60, 220, 130, 8, H("#C08254"), lw=9); circ(cr, -10, 8, 13, H("#F2C230"), lw=6); cr.restore()
    linha(cr, [(810, 1000), (810, 1100)], B.LINHA, 30)
    for i, (x, y, r, c) in enumerate(((80, 1610, .3, "#4E8FC9"), (980, 1700, -.5, "#4E8FC9"), (520, 1800, 1.1, "#F2C230"))): cr.save(); cr.translate(x, y); cr.rotate(r); rrect(cr, -110, -46, 220, 92, 24, H(c), lw=10); cr.restore()


def procura(cr, t, d, s=1.0):
    """cartaz no poste: PROCURA-SE o controle."""
    rua68(cr, t, d, gol=None, muro=True, cal=False); rrect(cr, 490, -320, 100, 2700, 6, H("#9A7A5E"), lw=12); [linha(cr, [(520 + 20 * (i % 3), -200 + i * 170), (524 + 20 * (i % 3), -110 + i * 170)], H("#7A5E46"), 7) for i in range(16)]
    cr.save(); cr.translate(540, 830); cr.rotate(-.03); cr.scale(s, s); rrect(cr, -300, -400, 600, 800, 8, H("#FFF6DC"), lw=13); texto(cr, "PROCURA-SE", 0, -290, 84, H("#C0432F")); rrect(cr, -210, -250, 420, 430, 6, H("#BFE3F2"), lw=9); controle(cr, 0, -36, 1.0, .35); texto(cr, "SUMIU DO SOFÁ", 0, 258, 62, B.LINHA); texto(cr, "RECOMPENSA: R$ 5", 0, 340, 52, B.LINHA); [circ(cr, a, b, 17, H("#E2553F"), lw=7) for a, b in ((-270, -370), (270, -370), (-270, 370), (270, 370))]; cr.restore()


def portao_vo(cr, t, d):
    """a casa da avo: portao baixo aberto, jardim, casa rosa."""
    ceu_(cr, "#8FD3F2", "#F3F8E6", 1300); nuvens(280, 3)(cr, t, d); arvore(cr, 60, 1500, 1.9, "#7CC07A"); casa(cr, 250, 1500, 640, 900, "#F2B6C0", "#8A4A50", "#7A5AA8", num=8); arvore(cr, 1120, 1500, 1.6, "#6DB56B"); faixa(cr, 1500, "#A9D68E"); poly(cr, [(330, 1504), (560, 1504), (820, 2300), (60, 2300)], H("#E9DCC6"), lw=9)
    [(circ(cr, x, y, 18, H(c), lw=5), circ(cr, x, y, 7, H("#FFE58A"), stroke=False)) for x, y, c in ((-40, 1560, "#E2553F"), (120, 1620, "#F2C230"), (760, 1570, "#F2879B"), (900, 1650, "#E2553F"), (1040, 1580, "#8E7CC9"))]


def grade_portao(cr, x, y, w=300, h=420, cor="#3E6E5E", abre=0.0):
    """uma folha do portaozinho; (x, y) = pe da dobradica."""
    k = 1 - .75 * abre; rrect(cr, x - 22, y - h - 60, 44, h + 60, 6, H("#C9A27E"), lw=10); circ(cr, x, y - h - 78, 32, H("#C9A27E"), lw=9); l = 1 if w > 0 else -1; W_ = abs(w) * k
    x0 = x if l > 0 else x - W_; [rrect(cr, x0, b, W_, 24, 4, H(cor), lw=8) for b in (y - h, y - 90)]
    n = 6; [(rrect(cr, x0 + (i + .5) * W_ / n - 9, y - h - 40, 18, h + 30, 4, H(cor), lw=7), circ(cr, x0 + (i + .5) * W_ / n, y - h - 46, 12, H(cor), lw=6)) for i in range(n)]


def lista_cida(cr, x, y, s=1.0, n=4, comp=900, t=0.0):
    """a lista comprida da dona Cida; (x, y) = topo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); q = [14 * sen(t * 4 + i * .8) * i / 8 for i in range(12)]; m = int(comp / 100); cr.new_path(); cr.move_to(-170, 0); cr.line_to(170, 0); [cr.line_to(170 + q[min(11, i)], i * 100) for i in range(1, m + 1)]; [cr.line_to(-170 + q[min(11, i)], i * 100) for i in range(m, 0, -1)]; cr.close_path(); B.fill_stroke(cr, H("#FFFDF4"), lw=11)
    for i, w in enumerate(("PUDIM", "VASO", "PROVA", "CONTROLE", "TINTA", "CHUVEIRO", "BOLA")):
        if i < n and (i + 1) * 118 < comp: j = i * 112 + (80 if i > 4 else 0); texto(cr, w, 22 + q[min(11, i + 1)], 96 + j, 60 if len(w) < 7 else 48, B.LINHA); circ(cr, -140 + q[min(11, i + 1)], 76 + j, 13, H("#E2553F"), stroke=False)
    cr.restore()


def raspadinha(cr, x, y, s=1.0, k=1.0, cor="#E2453B"):
    """copinho de raspadinha; k = quanto de xarope ja desceu."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); circ(cr, 0, -190, 112, (1, 1, 1), lw=11); cr.save(); cr.new_path(); cr.arc(0, -190, 106, 0, 6.3); cr.clip(); k > 0 and (rrect(cr, -140, -320, 280, 200 * k, 0, H(cor), stroke=False), [ellipse(cr, -84 + i * 42, -320 + 200 * k, 22, 34, H(cor), stroke=False) for i in range(5)]); [circ(cr, -70 + (i * 37) % 150, -270 + (i * 53) % 150, 11, (1, 1, 1), stroke=False, alfa=.55) for i in range(12)]; cr.restore(); poly(cr, [(-120, -170), (120, -170), (76, 0), (-76, 0)], H("#7CC4F2"), lw=11); [linha(cr, [(-80 + i * 54, -160), (-56 + i * 38, -10)], (1, 1, 1), 9) for i in range(4)]; linha(cr, [(60, -260), (120, -400)], B.LINHA, 30); linha(cr, [(60, -260), (120, -400)], H("#F2C230"), 17); cr.restore()


def secador(cr, x, y, s=1.0, rot=0.0, cor="#E85F8E"):
    """secador apontado pra esquerda; (x, y) = cabo."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -34, -60, 68, 190, 22, esc(H(cor), .12), lw=10); rrect(cr, -150, -190, 280, 150, 60, H(cor), lw=11); rrect(cr, -216, -168, 80, 106, 10, H("#3C3A45"), lw=10); [linha(cr, [(70 + i * 18, -150), (70 + i * 18, -80)], B.LINHA, 8) for i in range(3)]; cr.restore()


def vento_quente(x, y, n=5, dx=-1):
    def f(cr, t, d):
        for i in range(n): u = (t * 2.2 + i / n) % 1; yy = y - 60 + i * 30; linha(cr, [(x + dx * (300 * u + q * 9), yy + 12 * sen(q * .9 + t * 20)) for q in range(9)], H("#F28A5E"), 11 * (1 - u) + 3)
    return f


def dentro_janela(cr, t, d):
    """a sala da mae por dentro: a janela aberta da pra rua la embaixo (vao 300..900 x 420..1130)."""
    papel(cr, "#F2A87E", "#EA9C70", "flor", 1500); tabuas(cr, 1500, "#A8683C"); rodape(cr, 1506); rrect(cr, 330, 400, 640, 760, 10, (1, 1, 1), lw=12); rrect(cr, 366, 436, 568, 688, 4, H("#8FD6F5"), lw=9)
    cr.save(); cr.rectangle(370, 440, 560, 680); cr.clip(); nuvens(520, 2)(cr, t, d); [(rrect(cr, 380 + i * 150, 840 - 40 * (i % 2), 140, 400, 2, H(c), lw=7), poly(cr, [(366 + i * 150, 844 - 40 * (i % 2)), (450 + i * 150, 760 - 40 * (i % 2)), (534 + i * 150, 844 - 40 * (i % 2))], H("#9A5B4A"), lw=7)) for i, c in enumerate(("#F2B6C0", "#BFE3D6", "#F7D070", "#C9B4E8"))]; rrect(cr, 360, 1030, 600, 120, 0, H("#A9AFBC"), lw=7); cr.restore()
    for l in (-1, 1): x = 650 + l * 330; poly(cr, [(x - 60, 380), (x + 60, 380), (x + 40 + 14 * sen(t * 2), 1230), (x - 74 + 14 * sen(t * 2), 1230)], H("#E2553F"), lw=10)
    rrect(cr, 260, 356, 780, 34, 14, H("#8A5238"), lw=9); S.comoda and rrect(cr, -320, 1210, 470, 400, 10, H("#8A5238"), lw=11); vaso68(cr, 10, 1214, .62, -.06, colado=True)


def plateia_fundo(cr, t, d, tarde=0.0): rua68(cr, t, d, tarde)


def cadeira(cr, x, y, s=1.0, cor="#F2C230"):
    """cadeira de praia vista de tras."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(l * 90, -260), (l * 100, 0)], B.LINHA, 26) for l in (-1, 1)]; [linha(cr, [(l * 90, -260), (l * 100, 0)], H("#C9CED8"), 14) for l in (-1, 1)]; rrect(cr, -92, -270, 184, 170, 14, H(cor), lw=9); [linha(cr, [(-46 + i * 46, -262), (-46 + i * 46, -108)], (1, 1, 1), 14) for i in range(3)]; cr.restore()


def calendario_ontem(cr, x, y, s=1.0): cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -170, -190, 340, 380, 14, (1, 1, 1), lw=12); rrect(cr, -170, -190, 340, 100, 14, H("#E2553F"), lw=11); texto(cr, "ONTEM", 0, 60, 70, B.LINHA); cr.restore()


def lata_tinta(cr, x, y, s=1.0):
    """lata de tinta tombada, com a poca."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 90, 96, 170, 40, H("#4FA3E3"), lw=10); cr.save(); cr.rotate(1.2); rrect(cr, -80, -100, 160, 190, 14, H("#D8DEE8"), lw=11); rrect(cr, -80, -40, 160, 80, 0, H("#4FA3E3"), lw=9); ellipse(cr, 0, -100, 80, 24, H("#4FA3E3"), lw=10); cr.restore(); cr.restore()


def chuveiro(cr, x, y, s=1.0, t=0.0):
    """chuveiro pingando na meia molhada."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(-150, -150), (0, -150), (0, -90)], B.LINHA, 36); linha(cr, [(-150, -150), (0, -150), (0, -90)], H("#C9CED8"), 20); poly(cr, [(-50, -96), (50, -96), (96, -30), (-96, -30)], H("#C9CED8"), lw=11); [linha(cr, [(-70 + i * 35, 0 + 26 * ((t * 5 + i * .37) % 1)), (-74 + i * 35, 60 + 26 * ((t * 5 + i * .37) % 1))], H("#4FA3E3"), 11) for i in range(5)]; cr.restore()


def folha_escola(cr, x, y, s=1.0, rot=0.0):
    """as costas do papel: so da pra ver o carimbo da escola."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -368, -252, 760, 540, 10, (.1, .05, .1), stroke=False, alfa=.22); rrect(cr, -380, -270, 760, 540, 10, H("#FFF6DC"), lw=13); poly(cr, [(-90, -70), (0, -150), (90, -70)], H("#E2553F"), lw=9); rrect(cr, -76, -70, 152, 90, 4, H("#F2C230"), lw=9); rrect(cr, -20, -36, 40, 56, 4, H("#8A5238"), lw=7); texto(cr, "ESCOLA", 0, 130, 128, H("#3E5FA8")); texto(cr, "URGENTE", 0, 214, 60, H("#C0432F")); cr.restore()
