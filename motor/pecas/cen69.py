"""Cenarios e objetos feitos SO para 'A bateria da mae' (N69): bateria da testa, cozinha lilas a noite, casa cortada ao meio, sala da vo, gaveta de cabos.
Cada cenario e f(cr, t, d) e pinta a tela inteira (com folga de 300 px pros lados)."""
from palco import *
from palco import CAB, CAM, PEL
import cen70 as S70, cen61 as S, cen67 as S67, cen68 as S68
from cen70 import ceu_, faixa, janela, porta, casa, arvore
from cen61 import papel, tabuas, rodape, quadro, meia, lapis, colher_
from cen68 import letrao
H = hexc; mix = B.mix if hasattr(B, "mix") else __import__("bonecos_e").mix


# ================================================================ a bateria
def cor_bat(p): return "#4FBF63" if p > 50 else "#F7C948" if p > 19 else "#EE4B3E"


def bateria(cr, x, y, s=1.0, p=4, t=0.0, rot=0.0, teia=False, brilho=None):
    """bateria deitada, 114 x 56 em s=1. p = 0..100; vermelha pisca; 0 = apagada."""
    c = H(cor_bat(p)); acesa = p > 0 and (p > 9 or sen(t * 15) > -.35); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    g = brilho if brilho is not None else (.38 if acesa and p <= 9 else 0)
    if g > 0:
        q = cairo.RadialGradient(0, 0, 20, 0, 0, 150); q.add_color_stop_rgba(0, *c, g); q.add_color_stop_rgba(1, *c, 0); cr.set_source(q); cr.new_path(); cr.arc(0, 0, 150, 0, 6.2832); cr.fill()
    rrect(cr, 48, -13, 18, 26, 6, H("#F4F7FA"), lw=7); rrect(cr, -56, -28, 108, 56, 14, H("#F4F7FA"), lw=8); rrect(cr, -45, -18, 86, 36, 7, H("#3A3450") if p > 0 or teia else H("#6E6A80"), stroke=False)
    if acesa: rrect(cr, -45, -18, max(13, 86 * min(100, p) / 100), 36, 7, c, stroke=False); rrect(cr, -41, -14, max(5, 86 * min(100, p) / 100 - 8), 8, 4, (1, 1, 1), stroke=False, alfa=.45)
    if p <= 0: linha(cr, [(-14, -10), (8, 10)], H("#EE4B3E"), 7); linha(cr, [(8, -10), (-14, 10)], H("#EE4B3E"), 7)
    if teia: [linha(cr, [(-56, -28), (-56 + 70 * math.cos(a), -28 + 60 * sen(a))], (1, 1, 1), 3, .8) for a in (.1, .5, .9, 1.35)]; [linha(cr, [(-56 + r * math.cos(a), -28 + r * .86 * sen(a)) for a in (.1, .5, .9, 1.35)], (1, 1, 1), 3, .8) for r in (22, 42, 60)]; [ellipse(cr, q, -30, 15, 7, H("#C9BFB0"), stroke=False, alfa=.85) for q in (-10, 16, 36)]
    cr.restore()


def com_bat(L, p, **k):
    """o boneco com a bateria na testa. p = numero ou f(t do plano)."""
    return dict(L, testa=lambda cr, t: bateria(cr, 0, 2, .84, p(t) if callable(p) else p, t, **k))


def raio_(cr, x, y, s=1.0, cor="#F7C948", rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(14, -70), (-42, 12), (-6, 12), (-18, 70), (42, -18), (6, -18)], H(cor), lw=9); cr.restore()


def tomada69(cr, x, y, s=1.0, rot=0.0, cor="#F4F7FA"):
    """plugue gigante de carregador; os pinos apontam pra direita."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [rrect(cr, 70, q, 74, 22, 7, H("#C9CED8"), lw=8) for q in (-46, 24)]; rrect(cr, -96, -84, 176, 168, 34, H(cor), lw=11); rrect(cr, -78, -68, 40, 136, 16, (1, 1, 1), stroke=False, alfa=.7); raio_(cr, 6, 0, .72); rrect(cr, -136, -30, 46, 60, 12, H("#AEB8C6"), lw=8); cr.restore()


def cabo69(cr, pts, cor="#F4F7FA", lw=22):
    """cabo de carregador, curva macia pelos pontos."""
    q = S67._suave(pts); linha(cr, q, B.LINHA, lw + 14); linha(cr, q, H(cor), lw)


def pop_bat(cr, x, y, s=1.0, p=4, aperta=0.0, titulo="BATERIA FRACA"):
    """aviso de celular: bateria fraca."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -364, -226, 740, 476, 48, (.1, .05, .15), stroke=False, alfa=.25); rrect(cr, -370, -240, 740, 476, 48, H("#FBFAFF"), lw=13); texto(cr, titulo, 0, -148, 74, B.LINHA); bateria(cr, -120, -44, 1.15, p, 0); texto(cr, f"{p}%", 88, -14, 108, H("#EE4B3E"))
    linha(cr, [(-370, 78), (370, 78)], H("#CFCBE0"), 6); k = 1 - .06 * aperta; cr.save(); cr.translate(0, 158); cr.scale(k, k); rrect(cr, -330, -56, 660, 112, 34, mix(H("#DCEBFF"), H("#8FBFF5"), aperta), stroke=False); texto(cr, "FECHAR", 0, 26, 74, H("#2F78D0")); cr.restore(); cr.restore()


def escuro(k, luzes=(), cor=(.055, .06, .19)):
    """apaga a tela por cima de tudo. k = 0..1 ou f(t); luzes = [(x, y, raio, forca)] ou f(t)."""
    def f(cr, t, d):
        a = k(t) if callable(k) else k
        if a <= .01: return
        cr.push_group(); cr.set_source_rgba(*cor, a); cr.paint(); cr.set_operator(cairo.OPERATOR_DEST_OUT)
        for x, y, r, q in (luzes(t) if callable(luzes) else luzes):
            g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, q); g.add_color_stop_rgba(.5, 0, 0, 0, q * .72); g.add_color_stop_rgba(1, 0, 0, 0, 0); cr.set_source(g); cr.paint()
        cr.pop_group_to_source(); cr.paint()
    return f


def clarao(x, y, r, k, cor=(1, .93, .62)):
    """luz quente saindo da testa. tudo pode ser f(t)."""
    def f(cr, t, d):
        a = k(t) if callable(k) else k; X_, Y_, R = [q(t) if callable(q) else q for q in (x, y, r)]
        if a <= .01: return
        g = cairo.RadialGradient(X_, Y_, 0, X_, Y_, R); g.add_color_stop_rgba(0, *cor, .85 * a); g.add_color_stop_rgba(.35, *cor, .42 * a); g.add_color_stop_rgba(1, *cor, 0); cr.set_source(g); cr.paint()
    return f


# ================================================================ a rua das baterias
def estrelas69(cr, n=30, y0=90, y1=700):
    """ceu estrelado sem fazer desenho de coluna."""
    for i in range(n): a, b = sen(i * 12.9 + 1) * 43758.5 % 1, sen(i * 78.2 + 2) * 24634.6 % 1; circ(cr, -60 + 1200 * a, y0 + (y1 - y0) * b, 3 + 4 * ((i * 7) % 5) / 5, (1, 1, .9), stroke=False)


_R69 = ((-330, 350, 760, "#F2879B", "#9A4A5A", "#3E7FB8", 10), (30, 340, 900, "#F7C948", "#B0563C", "#2E8B7A", 12), (380, 330, 700, "#8EC9E8", "#4E6A9A", "#E2553F", 14), (720, 380, 830, "#9AD0A0", "#4E8A5A", "#8E7CC9", 16), (1110, 330, 720, "#F2A46A", "#8A5238", "#4FA3E3", 18))
def rua69(cr, t, d, tarde=0.0, noite=False, farol=0.0):
    """quatro casas coladas, fio com passarinhos, calcada com canteiro. noite = janelas apagadas; farol 0..1 = luz da cozinha da 12."""
    mis = lambda a, b, c: H(c) if noite else mix(H(a), H(b), tarde); hx = lambda c: "#" + "".join(f"{int(round(q * 255)):02X}" for q in c); n_ = lambda c: hx(mix(H(c), H("#2A2E66"), .62)) if noite else hx(mix(H(c), H("#E88A5A"), .20 * tarde))
    ceu_(cr, hx(mis("#86D0F0", "#F0906A", "#171B45")), hx(mis("#EAF7EC", "#FFE0A0", "#3C3F86")), 1300)
    if noite: estrelas69(cr, 30, 90, 680); circ(cr, 880, 280, 78, H("#F6F1CF"), stroke=False); circ(cr, 848, 262, 70, H("#1C2150"), stroke=False)
    else: circ(cr, 160, 300 + 480 * tarde, 84, H("#FFF0A8" if tarde < .5 else "#FFD37A"), stroke=False); nuvens(280, 3)(cr, t, d)
    for x, w, h, c, te, pt, n in _R69: casa(cr, x, 1440, w, h, n_(c), n_(te), n_(pt), luz=("#FFE58A" if (n == 12 and farol > 0) else "#4A4F8E") if noite else ("#FFE9A8" if tarde > .6 else None), num=n)
    if farol > 0:
        for q in range(3): a = .55 + .42 * sen(t * 1.5) + (q - 1) * 1.15; poly(cr, [(272, 1200), (272 + 2000 * math.cos(a - .15), 1200 + 2000 * sen(a - .15)), (272 + 2000 * math.cos(a + .15), 1200 + 2000 * sen(a + .15))], (1, .93, .62), stroke=False, alfa=.36 * farol)
        clarao(272, 1200, 620, farol)(cr, t, d); clarao(200, 720, 420, .8 * farol)(cr, t, d)
    if not noite: S.fios(t)
    faixa(cr, 1440, hx(mis("#E9DFCF", "#D9BC9E", "#4A4A86"))); [(rrect(cr, q, 1416, 150, 46, 10, H(n_("#A8683C")), lw=8), [circ(cr, q + 24 + i * 34, 1406, 19, H(n_(("#E2553F", "#F2C230", "#F2879B")[i % 3])), lw=6) for i in range(4)]) for q in (-90, 312, 690, 1040)]; faixa(cr, 1540, hx(mis("#A7ADBB", "#A08F9A", "#33376E"))); [rrect(cr, -300 + i * 330 , 1770, 180, 20, 4, (1, 1, 1), stroke=False, alfa=.25 if noite else .8) for i in range(6)]


def escola69(cr, t, d):
    """portao da escola na hora da entrada."""
    ceu_(cr, "#8FD3F2", "#F2F8E4", 1200); nuvens(230, 3)(cr, t, d); rrect(cr, 60, 420, 960, 1080, 8, H("#F2A46A"), lw=11); poly(cr, [(0, 430), (540, 210), (1080, 430)], H("#B0563C"), lw=11); circ(cr, 540, 356, 52, (1, 1, 1), lw=9); linha(cr, [(540, 356), (540, 320)], B.LINHA, 8); linha(cr, [(540, 356), (566, 364)], B.LINHA, 8)
    rrect(cr, 270, 470, 540, 120, 14, H("#3E7FB8"), lw=10); texto(cr, "ESCOLA", 540, 562, 100, (1, 1, 1)); [janela(cr, x, y, 170, 190) for x in (120, 790) for y in (660, 960)]; rrect(cr, 350, 760, 380, 740, 10, H("#6E4A3A"), lw=10); faixa(cr, 1480, "#E3D6C2")
    [rrect(cr, x, 1080, 22, 440, 6, H("#2E8B7A"), lw=7) for x in list(range(-300, 340, 74)) + list(range(760, 1420, 74))]; [rrect(cr, a, y, 640, 24, 6, H("#2E8B7A"), lw=7) for a in (-310, 750) for y in (1130, 1440)]; faixa(cr, 1560, "#A7ADBB")


def ponto69(bus):
    """ponto de onibus na avenida; bus(t) = x do onibus."""
    def f(cr, t, d):
        ceu_(cr, "#F2B88A", "#FFF0C8", 1200); circ(cr, 760, 560, 120, H("#FFE39A"), stroke=False); [rrect(cr, -300 + i * 190, 1440 - h, 176, h, 4, H(c), lw=8) for i, (h, c) in enumerate(((620, "#8E7CC9"), (860, "#7A9AD0"), (540, "#C98AA8"), (980, "#8E7CC9"), (700, "#7A9AD0"), (840, "#C98AA8"), (560, "#8E7CC9"), (760, "#7A9AD0"), (900, "#C98AA8")))]
        [rrect(cr, -270 + i * 190 + 50 * (j % 3), 1440 - 480 + 100 * (j // 3), 30, 48, 3, H("#FFF0B8"), stroke=False) for i in range(9) for j in range(12)]; faixa(cr, 1440, "#E3D6C2"); X_ = bus(t); rrect(cr, X_, 900, 1180, 640, 60, H("#E2553F"), lw=13); rrect(cr, X_ + 40, 1240, 1100, 40, 6, H("#FFF1D0"), lw=8); [rrect(cr, X_ + 60 + i * 210, 980, 180, 210, 18, H("#CFEAF5"), lw=9) for i in range(5)]; [(circ(cr, X_ + q, 1540, 86, H("#3A3648"), lw=11), circ(cr, X_ + q, 1540, 36, H("#C9CED8"), lw=8)) for q in (240, 940)]; rrect(cr, X_ + 300, 920, 560, 46, 8, H("#2A2440"), lw=7); texto(cr, "CENTRO", X_ + 580, 958, 44, H("#F7C948"))
        faixa(cr, 1580, "#A7ADBB"); rrect(cr, 84, 760, 26, 860, 6, H("#6C7488"), lw=8); rrect(cr, 10, 640, 176, 176, 24, H("#3E7FB8"), lw=10); texto(cr, "PONTO", 98, 746, 50, (1, 1, 1))
    return f


# ================================================================ a cozinha lilas
def panela(cr, x, y, s=1.0, cor="#E2553F", t=0.0, ferve=1.0, fase=0.0, tampa=True, cabo=1):
    """panela no fogo; (x, y) = meio do fundo. a tampa pula quando ferve."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); h = ferve * 20 * abs(sen(t * 17 + fase)); a = ferve * .10 * sen(t * 23 + fase)
    linha(cr, [(cabo * 90, -84), (cabo * 176, -98)], B.LINHA, 34); linha(cr, [(cabo * 90, -84), (cabo * 176, -98)], H("#4A3A3A"), 20); rrect(cr, -104, -124, 208, 124, 22, H(cor), lw=10); rrect(cr, -86, -108, 30, 86, 14, (1, 1, 1), stroke=False, alfa=.35)
    if tampa: cr.save(); cr.translate(0, -128 - h); cr.rotate(a); rrect(cr, -112, -20, 224, 30, 14, cla(H(cor), .18), lw=9); circ(cr, 0, -30, 17, H("#3A3648"), lw=7); cr.restore()
    for i in range(3 if ferve > 0 else 0): k = (t * 1.3 + i / 3 + fase) % 1; circ(cr, -50 + i * 50 + 18 * sen(k * 6 + i), -150 - 190 * k, 14 + 26 * k, (1, 1, 1), stroke=False, alfa=.66 * (1 - k))
    cr.restore()


def fogao69(cr, x, y, s=1.0, t=0.0, ferve=1.0, panelas=2):
    """fogao de frente; (x, y) = canto de baixo, esquerda."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, 0, -400, 440, 400, 20, H("#F4F7FA"), lw=11); rrect(cr, 44, -270, 352, 220, 18, H("#3A3648"), lw=9); rrect(cr, 74, -244, 292, 150, 12, H("#F2A03D" if ferve else "#565266"), stroke=False); rrect(cr, 60, -300, 320, 18, 8, H("#AEB8C6"), lw=6); [circ(cr, 70 + i * 100, -344, 24, H("#E2553F"), lw=8) for i in range(4)]; rrect(cr, -14, -424, 468, 40, 12, H("#3A3648"), lw=9)
    for i in range(panelas):
        px = (120, 324)[i]; [poly(cr, [(px - 60 + j * 40, -426), (px - 48 + j * 40, -454 - 12 * abs(sen(t * 20 + j))), (px - 34 + j * 40, -426)], H("#4FA3E3"), lw=5) for j in range(4)] if ferve else None; panela(cr, px, -444, .84, ("#E2553F", "#3E7FB8")[i], t, ferve, i * 1.7, cabo=(-1, 1)[i])
    cr.restore()


def cozinha69(cr, t, d, ferve=1.0, dia=False, prato=0, lampada=True):
    """a cozinha da casa 12, de noite: parede lilas, armario mostarda, pia a esquerda, fogao a direita."""
    papel(cr, "#CDBDE8", "#BFADE0", "flor", 1130); [rrect(cr, -320 + i * 122, 900 + j * 122, 116, 116, 10, H("#FFFFFF" if (i + j) % 2 else "#EFE6FA"), lw=5) for i in range(15) for j in range(2)]; [rrect(cr, -320 + i * 180, 1500 + j * 120, 180, 120, 0, H("#FBE9D0" if (i + j) % 2 else "#EBC79E"), stroke=False) for i in range(10) for j in range(8)]; linha(cr, [(-320, 1500), (1420, 1500)], B.LINHA, 8)
    janela(cr, 40, 420, 340, 400, vidro="#BFE6F7" if dia else "#232A60", cort="#E2553F")
    if not dia: circ(cr, 300, 520, 34, H("#F6F1CF"), stroke=False); [circ(cr, a, b, 5, (1, 1, .9), stroke=False) for a, b in ((110, 520), (180, 640), (270, 700))]
    rrect(cr, 470, 380, 520, 250, 12, H("#E9AE45"), lw=11); [(rrect(cr, 490 + i * 164, 402, 148, 206, 10, H("#F3C063"), lw=8), circ(cr, 516 + i * 164 + 96 * (i % 2 == 0), 560, 9, B.LINHA, stroke=False)) for i in range(3)]
    rrect(cr, -320, 1130, 1740, 372, 0, H("#6E4A3A"), stroke=False); rrect(cr, -320, 1130, 860, 400, 8, H("#E9AE45"), lw=11); [(rrect(cr, -290 + i * 208, 1186, 188, 300, 10, H("#F3C063"), lw=8), circ(cr, -124 + i * 208, 1330, 10, B.LINHA, stroke=False)) for i in range(4)]; rrect(cr, -340, 1090, 900, 54, 12, H("#FFF6E4"), lw=11)
    for w, c in ((40, B.LINHA), (24, H("#C9CED8"))): cr.new_path(); cr.move_to(300, 1090); cr.line_to(300, 960); cr.curve_to(300, 890, 200, 890, 200, 960); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if prato: pilha_louca(cr, 120, 1092, prato, .62, t)
    fogao69(cr, 590, 1530, 1.0, t, ferve); rrect(cr, 1060, 1130, 400, 400, 8, H("#E9AE45"), lw=11)
    if lampada: linha(cr, [(540, -300), (540, 150)], B.LINHA, 9); poly(cr, [(450, 250), (500, 140), (580, 140), (630, 250)], H("#E2553F"), lw=11); circ(cr, 540, 262, 30, H("#FFF3B0"), lw=8)


def chao_cozinha(cr, t, d):
    """sentados no chao: as portas do armario viram parede. chao em y = 1500."""
    ceu_(cr, "#CDBDE8", "#CDBDE8"); rrect(cr, -340, 330, 1780, 90, 14, H("#FFF6E4"), lw=13); rrect(cr, -320, 416, 1740, 1000, 0, H("#E9AE45"), lw=11); [(rrect(cr, -250 + i * 440, 480, 400, 860, 18, H("#F3C063"), lw=11), rrect(cr, -210 + i * 440, 524, 320, 772, 14, H("#EDB653"), lw=7), circ(cr, 112 + i * 440 if i % 2 == 0 else -206 + i * 440, 900, 22, H("#8A5238"), lw=8)) for i in range(4)]
    rrect(cr, -320, 1390, 1740, 60, 0, H("#8A5238"), lw=9); [rrect(cr, -320 + i * 240, 1450 + j * 170, 240, 170, 0, H("#FBE9D0" if (i + j) % 2 else "#EBC79E"), stroke=False) for i in range(8) for j in range(5)]; linha(cr, [(-320, 1450), (1420, 1450)], B.LINHA, 9)
    rrect(cr, 690, 440, 190, 330, 8, H("#F2879B"), lw=9); [linha(cr, [(700 + i * 42, 446), (700 + i * 42, 764)], (1, 1, 1), 9) for i in range(5)]; rrect(cr, 672, 428, 226, 26, 12, H("#AEB8C6"), lw=8)     # pano de prato pendurado


_LOU = (("prato", "#FFFFFF"), ("tigela", "#4FA3E3"), ("prato", "#F2C230"), ("panela", "#E2553F"), ("prato", "#FFFFFF"), ("copo", "#9AD4F2"), ("tigela", "#7DBB6A"), ("prato", "#F2879B"), ("panela", "#6C7488"), ("prato", "#FFFFFF"), ("tigela", "#F2A03D"), ("copo", "#F2C230"), ("prato", "#8E7CC9"), ("tigela", "#E2553F"), ("prato", "#FFFFFF"), ("copo", "#F2879B"))
def pilha_louca(cr, x, y, n, s=1.0, t=0.0, bamba=1.0, limpa=False):
    """torre de louca suja; n = quantas pecas (pode ser quebrado). (x, y) = base."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); yy = 0
    for i in range(int(n + .999)):
        k, c = _LOU[i % len(_LOU)]; dx = 14 * sen(i * 2.7) + bamba * i * 2.6 * sen(t * 5 + i * .16); w = 150 - 26 * (i % 3 == 1); al = H(c)
        if k == "prato": ellipse(cr, dx, yy - 14, w, 22, al, lw=9); ellipse(cr, dx, yy - 18, w * .62, 11, esc(al, .08), stroke=False); not limpa and ellipse(cr, dx + 30, yy - 18, 26, 7, H("#A8683C"), stroke=False); yy -= 20
        elif k == "tigela": cr.new_path(); cr.move_to(dx - 104, yy - 76); cr.curve_to(dx - 90, yy + 32, dx + 90, yy + 32, dx + 104, yy - 76); cr.close_path(); B.fill_stroke(cr, al, lw=9); ellipse(cr, dx, yy - 76, 104, 17, cla(al, .3), lw=8); yy -= 82
        elif k == "panela": linha(cr, [(dx + 90, yy - 60), (dx + 178, yy - 78)], B.LINHA, 30); linha(cr, [(dx + 90, yy - 60), (dx + 178, yy - 78)], H("#4A3A3A"), 16); rrect(cr, dx - 100, yy - 100, 200, 98, 18, al, lw=9); not limpa and (ellipse(cr, dx - 40, yy - 100, 40, 14, H("#D9803A"), lw=6), rrect(cr, dx - 58, yy - 100, 20, 52, 9, H("#D9803A"), stroke=False)); yy -= 104
        else: rrect(cr, dx - 88, yy - 92, 66, 90, 12, al, lw=8, alfa=.95); rrect(cr, dx - 10, yy - 78, 76, 76, 14, cla(al, .25), lw=8); yy -= 88
    if not limpa: [circ(cr, 60 * sen(t * 3 + i * 2.1), yy - 60 - 26 * i + 14 * sen(t * 7 + i), 6, B.LINHA, stroke=False) for i in range(3)]
    cr.restore(); return y + yy * s


def pia_alta(n, limpa=False, agua=0.0):
    """a pia de frente, tampo em y = 1290, com a torre de louca. n, agua = numero ou f(t)."""
    def f(cr, t, d):
        v = n(t) if callable(n) else n; a = agua(t) if callable(agua) else agua; papel(cr, "#CDBDE8", "#BFADE0", "flor", 1300); [rrect(cr, -320 + i * 150, 830 + j * 150, 142, 142, 12, H("#FFFFFF" if (i + j) % 2 else "#EFE6FA"), lw=6) for i in range(12) for j in range(3)]; janela(cr, 640, 250, 380, 430, vidro="#232A60", cort="#E2553F"); circ(cr, 930, 350, 36, H("#F6F1CF"), stroke=False)
        for w, c in ((54, B.LINHA), (36, H("#C9CED8"))): cr.new_path(); cr.move_to(880, 1290); cr.line_to(880, 1010); cr.curve_to(880, 910, 730, 910, 730, 1010); cr.line_to(730, 1050); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        if a > 0: rrect(cr, 712, 1060, 36, 220, 14, H("#8CCBEF"), lw=7)
        rrect(cr, -340, 1290, 1780, 74, 14, H("#FFF6E4"), lw=13); rrect(cr, -320, 1364, 1740, 900, 0, H("#E9AE45"), lw=11); [rrect(cr, -250 + i * 440, 1420, 400, 700, 18, H("#F3C063"), lw=11) for i in range(4)]
        if v > 0: pilha_louca(cr, 370, 1292, v, 1.18, t, limpa=limpa)
    return f


def fogao_cima(cr, t, d):
    """o fogao de perto: quatro panelas fervendo ao mesmo tempo."""
    papel(cr, "#CDBDE8", "#BFADE0", "flor", 1000); [rrect(cr, -320 + i * 150, 500 + j * 150, 142, 142, 12, H("#FFFFFF" if (i + j) % 2 else "#EFE6FA"), lw=6) for i in range(12) for j in range(3)]; rrect(cr, -100, 860, 1280, 1300, 40, H("#F4F7FA"), lw=14); rrect(cr, -60, 900, 1200, 560, 30, H("#4A4660"), lw=11)
    for x, y in ((300, 1010), (790, 1010), (300, 1330), (790, 1330)): ellipse(cr, x, y + 6, 190, 44, H("#2A2740"), lw=9); [poly(cr, [(x - 150 + j * 50, y + 6), (x - 128 + j * 50, y - 34 - 20 * abs(sen(t * 20 + j + x))), (x - 104 + j * 50, y + 6)], H("#4FA3E3"), lw=6) for j in range(6)]
    for i, (x, y, c) in enumerate(((300, 1000, "#7DBB6A"), (790, 1000, "#F2A03D"), (300, 1330, "#E2553F"), (790, 1330, "#3E7FB8"))): panela(cr, x, y, 1.62, c, t, 1.0, i * 1.3, cabo=(-1, 1, -1, 1)[i])
    [(circ(cr, 160 + i * 250, 1560, 50, H("#E2553F"), lw=11), linha(cr, [(160 + i * 250, 1560), (160 + i * 250 + 26 * sen(i), 1530)], (1, 1, 1), 10)) for i in range(4)]


# ================================================================ a casa inteira em silencio
def corte_casa(quartos, tel="#B0563C", luz=1.0):
    """a casa 12 cortada ao meio, tipo casa de boneca: dois andares, quatro comodos. quartos = 4 f(cr, t, d), cada um com o chao em (0, 0) no meio do comodo (480 x 470)."""
    def f(cr, t, d):
        ceu_(cr, "#171B45", "#3C3F86", 1500); estrelas69(cr, 30, 60, 560); faixa(cr, 1500, "#3E6E5E"); poly(cr, [(-30, 420), (150, 190), (930, 190), (1110, 420)], H(tel), lw=13); [linha(cr, [(40 + 26 * j, 372 - 58 * j), (1040 - 26 * j, 372 - 58 * j)], esc(H(tel), .25), 7) for j in range(3)]; rrect(cr, 780, 110, 90, 150, 6, H("#8A5238"), lw=9); rrect(cr, 20, 410, 1040, 1100, 6, H("#FFF1D0"), lw=14)
        for i, (x, y, c, p) in enumerate(((60, 450, "#8EC9E8", "#7DBBDD"), (560, 450, "#F2B6C0", "#EBA3B0"), (60, 980, "#F2A46A", "#EC965A"), (560, 980, "#CDBDE8", "#BFADE0"))):
            cr.save(); cr.rectangle(x, y, 460, 490); cr.clip(); rrect(cr, x, y, 460, 490, 0, H(c), stroke=False); [circ(cr, x + 30 + 80 * (j % 6) + 40 * ((j // 6) % 2), y + 40 + 76 * (j // 6), 8, H(p), stroke=False) for j in range(30)]; rrect(cr, x - 10, y + 440, 480, 60, 0, H(("#8A5238", "#A8683C", "#8A5238", "#EBC79E")[i]), lw=8); cr.translate(x + 230, y + 460); quartos[i](cr, t, d); cr.restore(); rrect(cr, x, y, 460, 490, 4, (1, 1, 1), lw=11, alfa=0) if False else None
            cr.new_path(); cr.rectangle(x, y, 460, 490); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke()
    return f


def gaveta_cabos(cr, t, d, mexe=0.0):
    """a gaveta dos carregadores, vista de cima: um no so."""
    ceu_(cr, "#8A5A3A", "#7A4C30", 1900); [linha(cr, [(-300, 480 + j * 160), (1400, 480 + j * 160)], esc(H("#8A5A3A"), .16), 7) for j in range(10)]; rrect(cr, 50, 190, 980, 1330, 14, H("#D98F55"), lw=12); rrect(cr, 96, 220, 888, 1230, 10, H("#F3E3C4"), lw=9); cr.save(); cr.rectangle(100, 224, 880, 1220); cr.clip()
    for i in range(13):
        c = ("#3A3648", "#F4F7FA", "#E2553F", "#4FA3E3", "#F2C230", "#7DBB6A", "#8E7CC9")[i % 7]; cx, cy = 540 + 270 * sen(i * 2.1), 800 + 390 * sen(i * 1.37 + 1); pts = [(cx + (170 + 60 * sen(i + j)) * math.cos(j * 1.25 + i) + mexe * 14 * sen(t * 11 + i + j), cy + (150 + 70 * sen(i * 2 + j)) * sen(j * 1.25 + i)) for j in range(7)]; cabo69(cr, pts, c, 20)
        x, y = pts[-1]; cr.save(); cr.translate(x, y); cr.rotate(i * 1.3); rrect(cr, -34, -30, 80, 60, 12, H(c), lw=9); [rrect(cr, 46, q, 30, 12, 4, H("#C9CED8"), lw=6) for q in ((-18, 6) if i % 3 else (-6,))]; cr.restore()
    cr.restore(); rrect(cr, 10, 1450, 1060, 170, 24, H("#E09C62"), lw=13); [circ(cr, q, 1534, 38, H("#F7C948"), lw=10) for q in (330, 750)]; rrect(cr, -340, -300, 1760, 520, 10, H("#C9814A"), lw=12)


def armario69(abre, cai=None):
    """o armario de cima abrindo; cai(cr, t, d) e o que despenca dele."""
    def f(cr, t, d):
        k = abre(t) if callable(abre) else abre; papel(cr, "#CDBDE8", "#BFADE0", "flor", 1500); [rrect(cr, -320 + i * 180, 1500 + j * 120, 180, 120, 0, H("#FBE9D0" if (i + j) % 2 else "#EBC79E"), stroke=False) for i in range(10) for j in range(5)]; linha(cr, [(-320, 1500), (1420, 1500)], B.LINHA, 9)
        rrect(cr, 150, 230, 780, 520, 14, H("#E9AE45"), lw=13); rrect(cr, 180, 260, 720, 460, 8, H("#8A6A3A"), lw=9); linha(cr, [(180, 500), (900, 500)], H("#E9AE45"), 26)
        if k < .5: [(rrect(cr, 186 + i * 356, 268, 346, 444, 14, H("#F3C063"), lw=10), circ(cr, 500 + i * 80, 500, 16, H("#8A5238"), lw=7)) for i in range(2)]
        else:
            for l in (-1, 1): X_ = 180 if l < 0 else 900; poly(cr, [(X_, 262), (X_ + l * 210, 200), (X_ + l * 210, 790), (X_, 718)], H("#F3C063"), lw=11)
        if cai: cai(cr, t, d)
    return f


# ================================================================ Lara, vo e o resto
def quarto_lara(cr, t, d):
    """quarto rosa da Lara com varal de desenhos."""
    papel(cr, "#F7BFD0", "#F2AEC2", "bola", 1500); tabuas(cr, 1500, "#C98A62", 5); rodape(cr, 1500); linha(cr, [(-300, 420), (200, 480), (560, 490), (900, 470), (1400, 400)], B.LINHA, 7)
    for i, x in enumerate((60, 300, 560, 810, 1040)): cr.save(); cr.translate(x, 470 + 10 * sen(i * 1.7)); cr.rotate(.05 * sen(t * 2 + i)); rrect(cr, -80, 0, 160, 190, 6, (1, 1, 1), lw=8); [(lambda: circ(cr, 0, 90, 44, H("#F7C948"), lw=7)), (lambda: poly(cr, [(-50, 130), (0, 60), (50, 130)], H("#E2553F"), lw=7)), (lambda: ellipse(cr, 0, 100, 54, 32, H("#4FA3E3"), lw=7)), (lambda: poly(cr, [(0, 140), (-50, 84), (-24, 54), (0, 74), (24, 54), (50, 84)], H("#E8457A"), lw=7)), (lambda: circ(cr, 0, 96, 40, H("#7DBB6A"), lw=7))][i](); rrect(cr, -12, -18, 24, 40, 5, H("#F2A03D"), lw=6); cr.restore()
    rrect(cr, 760, 1000, 420, 520, 14, H("#FFF6E4"), lw=10); [(rrect(cr, 790, 1030 + j * 156, 360, 130, 10, H("#F2879B"), lw=8), circ(cr, 970, 1096 + j * 156, 13, H("#FFF6E4"), lw=6)) for j in range(3)]


def desenho_mae(cr, x, y, s=1.0, rot=0.0, k=1.0):
    """desenho de crianca: a mamae de capa, com a bateria cheia. k = quanto ja foi desenhado."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -300, -390, 620, 800, 10, (.1, .05, .15), stroke=False, alfa=.2); rrect(cr, -310, -400, 620, 800, 10, (1, 1, 1), lw=13); q = lambda i: k * 7 > i
    if q(0): circ(cr, 210, -300, 54, H("#F7C948"), lw=9); [linha(cr, [(210 + 66 * math.cos(a), -300 + 66 * sen(a)), (210 + 96 * math.cos(a), -300 + 96 * sen(a))], H("#F7C948"), 11) for a in (1.4, 2.1, 2.8, 3.5)]
    if q(1): poly(cr, [(-50, -90), (50, -90), (190, 220), (-190, 220)], H("#E2553F"), lw=10)
    if q(2): poly(cr, [(-52, -92), (52, -92), (96, 180), (-96, 180)], H("#3FA3A0"), lw=10); [linha(cr, [(l * 40, 180), (l * 46, 290), (l * 82, 296)], B.LINHA, 13) for l in (-1, 1)]
    if q(3): circ(cr, 0, -170, 92, H("#E5A57A"), lw=10); circ(cr, 0, -276, 42, H("#4A2E22"), lw=9); cr.new_path(); cr.arc(0, -178, 92, 3.3, 6.12); cr.close_path(); B.fill_stroke(cr, H("#4A2E22"), lw=9)
    if q(4): [circ(cr, l * 34, -150, 11, B.LINHA, stroke=False) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -140, 44, .3, 2.84); cr.set_source_rgb(*H("#C0432F")); cr.set_line_width(11); cr.stroke(); linha(cr, [(-60, -60), (-200, -170)], B.LINHA, 13); linha(cr, [(60, -60), (200, -20)], B.LINHA, 13)
    if q(5): bateria(cr, 0, -212, .74, 100, 0)
    if q(6): texto(cr, "MAMÃE", 0, 376, 92, H("#E8457A"))
    cr.restore()


def sala_vo69(cr, t, d, noite=True):
    """a sala da vo: parede verde de rosinhas, retratos, abajur e cortina de renda."""
    papel(cr, "#9CC7A8", "#8DBB9B", "flor", 1470); tabuas(cr, 1470, "#9A5F3C", 5); rodape(cr, 1470, "#FFF6E4"); janela(cr, 690, 400, 320, 430, vidro="#232A60" if noite else "#BFE6F7", cort="#FFFFFF"); circ(cr, 900, 520, 30, H("#F6F1CF"), stroke=False)
    for x, y, w, h, c in ((70, 420, 190, 230, "#F2C98A"), (300, 380, 150, 180, "#CFE0F0"), (480, 450, 160, 200, "#F2B6C0"), (300, 600, 150, 180, "#E8D9A8")): rrect(cr, x, y, w, h, 8, H("#8A5238"), lw=9); rrect(cr, x + 20, y + 20, w - 40, h - 40, 4, H(c), lw=7); circ(cr, x + w / 2, y + h * .46, w * .17, H("#D9966B"), lw=6); cr.new_path(); cr.arc(x + w / 2, y + h - 22, w * .27, 3.14, 6.28); cr.close_path(); B.fill_stroke(cr, H("#6C7488"), lw=6)
    ellipse(cr, 540, 1690, 620, 90, H("#C0584A"), lw=10); ellipse(cr, 540, 1690, 500, 66, H("#E2806A"), lw=7)


def poltrona(cr, x, y, s=1.0, cor="#D9694E"):
    """poltrona florida da vo; (x, y) = meio no chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [rrect(cr, q, -40, 34, 60, 8, H("#6E4A3A"), lw=8) for q in (-220, 186)]; rrect(cr, -230, -640, 460, 560, 110, H(cor), lw=13); [(circ(cr, a, b, 22, H("#F7C9A0"), lw=6), circ(cr, a, b, 8, H("#F2C230"), stroke=False)) for a, b in ((-140, -540), (0, -580), (140, -530), (-90, -430), (90, -430))]; rrect(cr, -84, -652, 168, 120, 20, (1, 1, 1), lw=8); [circ(cr, -70 + i * 35, -530, 12, (1, 1, 1), lw=6) for i in range(5)]; rrect(cr, -210, -260, 420, 220, 40, cla(H(cor), .12), lw=12); [rrect(cr, q, -370, 100, 330, 46, H(cor), lw=13) for q in (-290, 190)]; cr.restore()


def telefone69(cr, x, y, s=1.0, fora=False, toca=0.0, t=0.0):
    """telefone fixo de disco em cima do croche."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); a = .07 * toca * sen(t * 60); [circ(cr, -170 + i * 42, 6, 22, (1, 1, 1), lw=6) for i in range(9)]; rrect(cr, -180, -14, 360, 22, 6, (1, 1, 1), lw=7); cr.rotate(a); poly(cr, [(-150, -16), (-96, -130), (96, -130), (150, -16)], H("#C0432F"), lw=11); circ(cr, 0, -66, 46, H("#FFF6E4"), lw=9); [circ(cr, 30 * math.cos(i * .9), -66 + 30 * sen(i * .9), 7, B.LINHA, stroke=False) for i in range(7)]
    if not fora: cr.save(); cr.translate(0, -148 - 16 * toca * abs(sen(t * 30))); rrect(cr, -150, -26, 300, 36, 18, H("#C0432F"), lw=10); [rrect(cr, q, -34, 80, 64, 24, H("#C0432F"), lw=10) for q in (-168, 88)]; cr.restore()
    cr.restore()


def fone69(cr, x, y, s=1.0, rot=0.0, cor="#C0432F"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -26, -120, 52, 240, 24, H(cor), lw=10); [rrect(cr, -58, q, 76, 72, 24, H(cor), lw=10) for q in (-140, 68)]; cr.restore()


def croche(cr, x, y, w, h, t=0.0, linhas=5):
    """manta de croche em listras, caindo no colo."""
    for j in range(linhas): c = H(("#E2553F", "#FFF1D0", "#3FA3A0", "#F2C230", "#E8857A")[j % 5]); yy = y + j * h / linhas; rrect(cr, x - w / 2, yy, w, h / linhas + 6, 10, c, lw=7); [circ(cr, x - w / 2 + 16 + i * 30, yy + h / linhas / 2, 8, esc(c, .14), stroke=False) for i in range(int(w / 30))]
    [circ(cr, x - w / 2 + 12 + i * 30, y + h + 8, 13, H("#FFF6E4"), lw=6) for i in range(int(w / 30))]


def novelo(cr, x, y, r, rot=0.0, cor="#E8857A"): circ(cr, x, y, r, H(cor), lw=9); cr.save(); cr.translate(x, y); cr.rotate(rot); [(cr.new_path(), cr.arc(q * r * .4, 0, r * .82, -1.0 + 0, 1.0), cr.set_source_rgb(*esc(H(cor), .28)), cr.set_line_width(6), cr.stroke()) for q in (-1.6, -.9, -.2)]; cr.restore()


def retrato_epoca(quem, ano, cor="#E8D9B8", mold="#6E4A3A"):
    """porta-retrato gigante de uma epoca; quem(cr, t, d) desenha com o chao em y = 1330."""
    def f(cr, t, d):
        papel(cr, "#9CC7A8", "#8DBB9B", "flor", 2300); rrect(cr, 90, 260, 900, 1150, 24, H(mold), lw=15); rrect(cr, 130, 300, 820, 1070, 14, H("#F2C98A"), lw=9); cr.save(); cr.rectangle(170, 340, 740, 990); cr.clip(); ceu_(cr, cor, cor); quem(cr, t, d); cr.restore(); cr.new_path(); cr.rectangle(170, 340, 740, 990); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke()
        rrect(cr, 390, 1340, 300, 104, 14, H("#F7C948"), lw=10); texto(cr, str(ano), 540, 1420, 84, B.LINHA)
    return f


def sob_cama(cr, t, d, tarde=False):
    """debaixo da cama da Lara, visto de dentro: estrado em cima, poeira no chao."""
    ceu_(cr, "#3A2E4E", "#5A4668", 1200); rrect(cr, 60, 560, 960, 700, 0, H("#F7BFD0"), lw=9); [circ(cr, 120 + (i * 173) % 860, 610 + (i * 97) % 560, 10, H("#F2AEC2"), stroke=False) for i in range(26)]; rrect(cr, 60, 1200, 960, 70, 0, H("#FFF6E4"), lw=8)
    for i in range(8): rrect(cr, -320 + i * 230, 1270, 226, 1000, 0, H("#A8714E" if i % 2 else "#B57C57"), lw=8)
    rrect(cr, -340, -300, 1760, 760, 0, H("#F4F1EA"), lw=13); [linha(cr, [(-300 + i * 170, -100), (-300 + i * 170, 440)], H("#CFC8E0"), 9) for i in range(11)]; [rrect(cr, -340, 420 + j * 0, 1760, 70, 6, H("#C9814A"), lw=11) for j in range(1)]; [rrect(cr, q, 440, 90, 1010, 8, H("#C9814A"), lw=12) for q in (-60, 1050)]
    [(ellipse(cr, x, y, 46 * s, 26 * s, H("#B9AFC4"), stroke=False), [linha(cr, [(x - 40 * s + j * 16 * s, y - 14 * s), (x - 48 * s + j * 18 * s, y - 34 * s)], H("#B9AFC4"), 5) for j in range(6)]) for x, y, s in ((170, 1560, 1.0), (860, 1640, 1.3), (640, 1500, .8))]


# ================================================================ o dia dela em figurinhas
def fig_dia(cr, i, t=0.0):
    """cada coisa que aconteceu no dia da mae, em (0, 0), ~170 px."""
    i = i % 12
    if i == 0: S67.despertador(cr, 0, 10, .42, t, 1.0)
    elif i == 1: rrect(cr, -84, -50, 168, 92, 18, H("#E2553F"), lw=8); [rrect(cr, -70 + j * 50, -36, 40, 36, 6, H("#CFEAF5"), lw=6) for j in range(3)]; [circ(cr, q, 44, 18, H("#3A3648"), lw=6) for q in (-46, 46)]
    elif i == 2: [rrect(cr, -60 + 5 * sen(j * 2), 40 - j * 18, 120, 16, 3, (1, 1, 1), lw=6) for j in range(7)]
    elif i == 3: poly(cr, [(-60, -30), (60, -30), (74, 70), (-74, 70)], H("#7DBB6A"), lw=8); cr.new_path(); cr.arc(0, -30, 32, 3.14, 6.28); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke(); rrect(cr, 14, -84, 26, 60, 10, H("#E9B872"), lw=6); circ(cr, -24, -44, 22, H("#E2553F"), lw=6)
    elif i == 4: panela(cr, -8, 66, .72, "#3E7FB8", t, 1.0)
    elif i == 5: linha(cr, [(-90, -60), (90, -60)], B.LINHA, 7); poly(cr, [(-50, -56), (50, -56), (78, -16), (48, 0), (44, 74), (-44, 74), (-48, 0), (-78, -16)], H("#4FA3E3"), lw=8); [rrect(cr, q, -72, 12, 26, 3, H("#F2A03D"), lw=5) for q in (-36, 24)]
    elif i == 6: rrect(cr, -56, -78, 112, 156, 6, (1, 1, 1), lw=8); texto(cr, "CONTA", 0, -40, 32, B.LINHA); [linha(cr, [(-38, -16 + j * 24), (38, -16 + j * 24)], H("#AEB8C6"), 7) for j in range(3)]; texto(cr, "R$", 0, 68, 40, H("#E2453B"))
    elif i == 7: poly(cr, [(-76, 50), (-70, 0), (-20, -10), (40, -50), (76, -50), (76, 0), (20, 40), (10, 56)], H("#E2553F"), lw=8); linha(cr, [(66, 6), (84, 70)], B.LINHA, 14); raio_(cr, 40, 40, .36)
    elif i == 8: cr.new_path(); cr.arc(0, 0, 80, 3.14, 6.28); cr.close_path(); B.fill_stroke(cr, H("#8E7CC9"), lw=8); linha(cr, [(0, 0), (0, 66), (18, 74)], B.LINHA, 9); [linha(cr, [(-70 + j * 46, -100 + 8 * (j % 2)), (-78 + j * 46, -84 + 8 * (j % 2))], H("#4FA3E3"), 8) for j in range(4)]
    elif i == 9: rrect(cr, -56, -56, 112, 126, 26, H("#F2A03D"), lw=8); rrect(cr, -38, 6, 76, 50, 12, H("#F7C06A"), lw=7); cr.new_path(); cr.arc(0, -56, 24, 3.14, 6.28); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke()
    elif i == 10: S.caneca(cr, 0, 0, .56, 0, False, "#E2553F", "", 0, t) if False else (rrect(cr, -50, -40, 90, 100, 16, H("#FFF6E4"), lw=8), linha(cr, [(40, -10), (70, 0), (40, 34)], B.LINHA, 10), ellipse(cr, -5, -38, 42, 10, H("#6E4A3A"), lw=6))
    else: S67.relogio(cr, 0, 0, 78, 11, 30, "#4FA3E3")


def calendario69(cr, x, y, s=1.0, rot=0.0, dia="DOMINGO"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -330, -320, 660, 680, 26, (1, 1, 1), lw=14); rrect(cr, -330, -320, 660, 190, 26, H("#E2553F"), lw=13); texto(cr, dia, 0, -196, 112, (1, 1, 1)); circ(cr, 0, 110, 150, H("#FFE39A"), lw=11); [linha(cr, [(178 * math.cos(a), 110 + 178 * sen(a)), (214 * math.cos(a), 110 + 214 * sen(a))], H("#F2A03D"), 15) for a in [i * .7854 for i in range(8)]]; [rrect(cr, q, -364, 30, 84, 12, H("#AEB8C6"), lw=8) for q in (-200, 170)]; cr.restore()


def recorde69(cr, x, y, s=1.0, p=71, rot=0.0, t=0.0):
    """placa do recorde da rua."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -330, -210, 660, 420, 34, H("#2A2440"), lw=14); [circ(cr, *q, 15, H("#FFE58A" if (i + int(t * 8)) % 2 else "#F2A03D"), lw=5) for i, q in enumerate([(-300 + j * 75, -182) for j in range(9)] + [(-300 + j * 75, 182) for j in range(9)] + [(l * 304, -110 + j * 74) for l in (-1, 1) for j in range(4)])]; texto(cr, "RECORDE DA RUA", 0, -84, 74, (1, 1, 1)); texto(cr, f"{p}%", 0, 124, 210, H("#6BE07E")); cr.restore()


def carro_frente(quem, vel=1.0):
    """a familia vista pelo para-brisa; quem(cr, t, d) desenha todo mundo dentro."""
    def f(cr, t, d):
        ceu_(cr, "#8FD3F2", "#F2F8E4", 900); nuvens(200, 3, 60)(cr, t, d); faixa(cr, 1080, "#A6D98C"); [arvore(cr, 540 + l * (330 + 620 * u), 1080 + 260 * u, .5 + 1.3 * u) for l in (-1, 1) for u in sorted((i / 4 + 1 - (t * .5 * vel) % 1 * .25 - .25) % 1 for i in range(4))]
        rrect(cr, 60, 560, 960, 640, 120, H("#E2703A"), lw=15); rrect(cr, 110, 610, 860, 560, 90, H("#5A5078"), lw=11); cr.save(); cr.new_path(); cr.rectangle(116, 616, 848, 548); cr.clip(); quem(cr, t, d); cr.restore()
        poly(cr, [(300, 616), (420, 616), (220, 1164), (116, 1164), (116, 1100)], (1, 1, 1), stroke=False, alfa=.16); rrect(cr, 450, 620, 180, 56, 20, H("#3A3648"), lw=9); rrect(cr, -20, 1160, 1120, 420, 90, H("#E2703A"), lw=15); [(circ(cr, q, 1330, 92, H("#FFF3B0"), lw=13), circ(cr, q - 20, 1306, 26, (1, 1, 1), stroke=False)) for q in (150, 930)]; rrect(cr, 330, 1270, 420, 130, 30, H("#3A3648"), lw=11); [linha(cr, [(360, 1300 + j * 34), (720, 1300 + j * 34)], H("#8E8AA0"), 9) for j in range(3)]; rrect(cr, -40, 1500, 1160, 100, 40, H("#C9CED8"), lw=13); [rrect(cr, q, 1590, 190, 160, 30, H("#3A3648"), lw=12) for q in (40, 850)]
    return f


def porta_vo69(abre, quem=None):
    """a porta roxa da casa rosa da vo, de perto. abre(t) 0..1; quem aparece no vao com o chao em y = 1560."""
    def f(cr, t, d):
        k = abre(t) if callable(abre) else abre; ceu_(cr, "#F2B6C0", "#F2B6C0"); [linha(cr, [(-320, 200 + j * 130), (1420, 200 + j * 130)], H("#E8A3B0"), 7) for j in range(12)]; faixa(cr, 1560, "#E3D6C2"); rrect(cr, 290, 420, 500, 1150, 14, (1, 1, 1), lw=13); rrect(cr, 330, 460, 420, 1104, 6, H("#5A3E5E"), lw=10); rrect(cr, 486, 316, 108, 80, 12, (1, 1, 1), lw=9); texto(cr, "8", 540, 378, 70, B.LINHA)
        cr.save(); cr.rectangle(334, 464, 412, 1200); cr.clip(); rrect(cr, 330, 460, 420, 1104, 0, mix(H("#5A3E5E"), H("#FFE39A"), k), stroke=False)
        if quem and k > .1: quem(cr, t, d)
        cr.restore(); w = 420 * (1 - .82 * k); rrect(cr, 330, 460, w, 1104, 6, H("#7A5AA8"), lw=11); [rrect(cr, 330 + w * .14, y, w * .72, 380, 10, H("#8F6EC0"), lw=8) for y in (520, 1000)]; circ(cr, 330 + w * .88, 1010, 20, H("#F7C948"), lw=8)
        rrect(cr, 260, 1600, 560, 90, 14, H("#A8683C"), lw=10); texto(cr, "BEM-VINDO", 540, 1668, 66, H("#FFF1D0")); [(rrect(cr, q, 1440, 130, 130, 14, H("#C9622E"), lw=9), [circ(cr, q + 20 + j * 30, 1420 - 24 * (j % 2), 27, H(("#E2553F", "#F2C230", "#FFFFFF", "#F2879B")[j]), lw=7) for j in range(4)]) for q in (90, 870)]; rrect(cr, 60, 700, 170, 210, 8, H("#CFEAF5"), lw=11) if False else None
    return f


def tela_mae(cr, x, y, s=1.0, rot=0.0, t=0.0, liga=0.0, p=4):
    """celular aberto no contato MAE. liga 0..1 = botao apertado."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -300, -600, 600, 1200, 84, H("#23283A"), lw=16); rrect(cr, -262, -548, 524, 1096, 48, H("#F7BFD0" if liga < .5 else "#8ED9A0"), lw=9); rrect(cr, -80, -540, 160, 34, 17, H("#23283A"), stroke=False)
    circ(cr, 0, -270, 158, H("#FFF6E4"), lw=12); cr.save(); cr.new_path(); cr.arc(0, -270, 152, 0, 6.2832); cr.clip(); circ(cr, 0, -400, 42, H("#4A2E22"), stroke=False); circ(cr, 0, -276, 86, H("#4A2E22"), stroke=False); circ(cr, 0, -258, 78, H("#E5A57A"), stroke=False); cr.new_path(); cr.arc(0, -290, 84, 3.25, 6.17); cr.close_path(); cr.set_source_rgb(*H("#4A2E22")); cr.fill(); [circ(cr, l * 28, -250, 9, B.LINHA, stroke=False) for l in (-1, 1)]; [linha(cr, [(l * (34 + i * 5), -258 + i * 6), (l * (45 + i * 7), -268 + i * 9)], B.LINHA, 5) for l in (-1, 1) for i in range(2)]; [circ(cr, l * 79, -222, 10, H("#F2C230"), lw=5) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -238, 26, .3, 2.84); cr.set_source_rgb(*H("#C0432F")); cr.set_line_width(8); cr.stroke(); cr.new_path(); cr.arc(0, -70, 120, 3.14, 6.28); cr.close_path(); cr.set_source_rgb(*H("#3FA3A0")); cr.fill(); cr.restore()
    texto(cr, "MÃE", 0, 40, 150, B.LINHA); bateria(cr, -90, 116, 1.05, p, t); texto(cr, f"{p}%" if liga < .5 else "...", 72, 146, 92, H("#EE4B3E" if p < 20 else "#2E8B4A"))
    k = 1 + .07 * sen(t * 12) * (liga < .5) - .12 * (0 < liga < .5); cr.save(); cr.translate(0, 360); cr.scale(k, k); circ(cr, 0, 0, 104, H("#3FBF6B"), lw=13); cr.rotate(-.7); [rrect(cr, q, -30, 46, 60, 16, (1, 1, 1), stroke=False) for q in (-66, 20)]; rrect(cr, -58, -30, 116, 26, 12, (1, 1, 1), stroke=False); cr.restore(); cr.restore()


def prato_feito(cr, x, y, s=1.0, t=0.0):
    """arroz, feijao, ovo e salada."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 10, 190, 60, (1, 1, 1), lw=11); ellipse(cr, 0, 4, 150, 42, H("#EFE6FA"), stroke=False); ellipse(cr, -62, -14, 74, 40, (1, 1, 1), lw=8); ellipse(cr, 46, -8, 82, 36, H("#7A3E2E"), lw=8); [ellipse(cr, 10 + i * 24, -14 + 10 * (i % 2), 10, 7, H("#4E2419"), stroke=False) for i in range(5)]; ellipse(cr, -40, -44, 62, 24, (1, 1, 1), lw=8); circ(cr, -40, -50, 19, H("#F7B32B"), lw=7); [ellipse(cr, 112 + i * 14, -24 + i * 12, 26, 15, H("#6DBB5A"), lw=6) for i in range(3)]; cr.restore()


def pao_saco(cr, x, y, s=1.0, rot=0.0, cheio=False):
    """saco de pao (vazio por padrao)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-90, -130), (-60, -112), (-30, -134), (0, -112), (30, -134), (60, -112), (90, -130), (104, 130), (-104, 130)], H("#D9A566"), lw=10); texto(cr, "PÃO", 0, 34, 78, H("#6E4A3A")); [rrect(cr, -60 + i * 44, -196, 36, 96, 16, H("#E9B872"), lw=8) for i in range(3)] if cheio else None; cr.restore()


def chave_(cr, x, y, s=1.0, rot=0.0, cor="#F7C948"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -10, -14, 130, 28, 8, H(cor), lw=8); [rrect(cr, q, 8, 20, 34, 5, H(cor), lw=7) for q in (66, 98)]; circ(cr, -44, 0, 46, H(cor), lw=9); circ(cr, -44, 0, 18, (1, 1, 1), lw=8); cr.restore()
