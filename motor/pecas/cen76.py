"""Cenarios e objetos feitos SO para 'O peso que ninguem me contou' (N76): plaquinha de peso, rua com o piano velho na esquina, placa da regra, balanca de farmacia, ladeira, geladeira com alca, cavalo no colo, calcadao, veterinario,
caixa de ferramentas, vitrine do salao, caminhao de mudanca, fundo da caixa, buraco no asfalto, oficina com a silhueta vazia do violao, piano novo e velho, praca com coreto, esquina no tempo, casa inteira nas costas. Cenario = f(cr, t, d)."""
from palco import *
import cen70 as S70, cen61 as S, cen69 as C9
from cen70 import ceu_, faixa, janela, arvore
from cen61 import papel, tabuas, rodape, piso, quadro
from cen69 import mix, clarao, estrelas69
H = hexc
hx = lambda c: "#" + "".join(f"{int(round(min(1, max(0, q)) * 255)):02X}" for q in c)
sorte = lambda i, j=0.0: sen(i * 12.9898 + j * 78.233) * 43758.5453 % 1


# ================================================================ vento e bicho: nada fica parado
TG = lambda t: B.K.get("tg", t)


def balanca_v76(cr, x, y, k, fn):
    """vento: a base fica no chao, a copa vai e volta."""
    cr.save(); cr.translate(x, y); cr.transform(cairo.Matrix(1, 0, -k, 1, 0, 0)); cr.translate(-x, -y); fn(); cr.restore()


def bando76(cr, t, d, y=430, per=4.4, vel=430, n=3, s=1.3, ini=0.0): passaros(y, n, vel, 0, s)(cr, (TG(t) + ini) % per, d)


def arvorezinha76(cr, x, y, s, t, cor="#6DB56B"): balanca_v76(cr, x, y, .10 * sen(t * 3.3 + x), lambda: arvore(cr, x, y, s, cor))


# ================================================================ a plaquinha do peso
def kg76(cr, x, y, s=1.0, txt="500", rot=0.0, fita=0.0, cor="#F2C24B", luz=0.0, t=0.0):
    """plaquinha de metal com o peso. fita 0..1 = fita crepe tapando o numero."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if luz > .01: clarao(0, 0, 330, luz)(cr, t, 1); [linha(cr, [(230 * math.cos(q), 150 * sen(q)), (320 * math.cos(q), 220 * sen(q))], (1, .97, .7), 13) for q in [i * .628 + t * .5 for i in range(10)]]
    rrect(cr, -170, -92, 340, 184, 26, H(cor), lw=13); rrect(cr, -146, -68, 292, 136, 16, cla(H(cor), .34), lw=7); [(circ(cr, a, b, 11, esc(H(cor), .28), lw=5), linha(cr, [(a - 5, b - 5), (a + 5, b + 5)], B.LINHA, 4)) for a in (-150, 150) for b in (-74, 74)]; texto(cr, txt, -34 if len(txt) < 4 else -44, 36 if len(txt) < 4 else 30, 104 if len(txt) < 4 else 80, B.LINHA); texto(cr, "KG", 100, 36, 56, H("#B5452E"))
    if fita > .01: w = 380 * fita; [(cr.save(), cr.rotate(r), rrect(cr, -190, z, w, 74, 5, H("#F7EFD9"), lw=9), [linha(cr, [(-170 + q * 30, z + 8), (-176 + q * 30, z + 66)], H("#E6D9B8"), 4) for q in range(int(w / 30))], cr.restore()) for r, z in ((-.06, -70), (.05, -6))]
    cr.restore()


def fusca76(cr, x, y, s, t, cor="#F2679B", rot=0.0, placa=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); desenha_fusca(cr, t * 0, cor); cr.restore()


# ================================================================ a rua, com o piano velho na esquina
def predio76(cr, x, y, w, h, cor, topo="#FFFFFF", jan=2, toldo=None, porta="#7A5A9E", n=lambda c: H(c)):
    rrect(cr, x, y - h, w, h, 4, n(cor), lw=11); rrect(cr, x - 14, y - h - 26, w + 28, 38, 8, cla(n(cor), .45), lw=10); m = max(1, int((h - 260) / 210))
    for j in range(m):
        for i in range(jan): a = x + w * (i + .5) / jan - 44; b = y - h + 56 + j * 210; rrect(cr, a, b, 88, 120, 6, n("#CFEAF5"), lw=9); linha(cr, [(a + 44, b), (a + 44, b + 120)], (1, 1, 1), 8); rrect(cr, a - 14, b + 118, 116, 20, 5, cla(n(cor), .5), lw=8)
    rrect(cr, x + w * .5 - 62, y - 218, 124, 218, 6, n(porta), lw=10); circ(cr, x + w * .5 + 40, y - 108, 9, n("#F7C948"), lw=5)
    if toldo:
        z = w / 8
        for i in range(8): c = n(toldo) if i % 2 else n("#FFFFFF"); cr.new_path(); cr.move_to(x + i * z, y - 300); cr.line_to(x + (i + 1) * z, y - 300); v = 9 * sen(B.K.get('tg', 0) * 5 + i * .8); cr.line_to(x + (i + 1) * z + (i - 3) * 4, y - 236 + v); cr.arc(x + (i + .5) * z + (i - 3.5) * 4, y - 236 + v, z / 2, 0, 3.14); cr.line_to(x + i * z + (i - 4) * 4, y - 236 + v); cr.close_path(); B.fill_stroke(cr, c, lw=8)


def rua76(cr, t, d, piano=True, folga=True):
    """a rua da historia: predinhos coloridos, calcada, asfalto e, na esquina, o piano velho."""
    ceu_(cr, "#6FC8F0", "#FFF1D6", 1200); nuvens(150, 4, 74, 1.2)(cr, t, d); bando76(cr, t, d, 330)
    for x, w, h, c, tl, p in ((-330, 250, 620, "#8EC9E8", None, "#E2553F"), (-80, 270, 760, "#F7B267", "#E2553F", "#4E6A9A"), (190, 250, 560, "#F2A0B8", None, "#3FA796"), (440, 280, 820, "#8FD0B0", "#4FA3E3", "#A6553A"), (720, 250, 640, "#C7A6E8", None, "#F2C230"), (970, 300, 760, "#F7D36B", "#5DAA62", "#7A5A9E"), (1270, 260, 600, "#F2917E", None, "#4E6A9A")): predio76(cr, x, 1240, w, h, c, toldo=tl, porta=p)
    faixa(cr, 1240, "#E9DFEA"); [linha(cr, [(q, 1246), (q - 40, 1350)], H("#D3C6DA"), 6) for q in range(-300, 1500, 150)]; rrect(cr, -320, 1350, 1740, 26, 4, H("#C9BCD2"), lw=8); faixa(cr, 1376, "#8A84A8"); [linha(cr, [(q, 1600), (q + 130, 1600)], H("#F7E6A6"), 17) for q in range(-300, 1400, 260)]
    [(rrect(cr, q - 46, 1296, 92, 54, 8, H("#C98A4E"), lw=9), arvorezinha76(cr, q, 1300, .92, t, c)) for q, c in ((60, "#6DB56B"), (420, "#7DC05E"))]
    if piano: piano76(cr, 930, 1345, .62, velho=1, t=t)


def poste76(cr, x, y, h=900): rrect(cr, x - 14, y - h, 28, h, 6, H("#5A5470"), lw=10); rrect(cr, x - 34, y - 40, 68, 44, 8, H("#5A5470"), lw=10)


def sinal76(cr, x, y, s=1.0, rot=0.0, k=1.0, t=0.0):
    """a placa da regra: boca de ziper e um peso. (x, y) = meio do losango."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * k, s * k); rrect(cr, -20, 250, 40, 900, 6, H("#8A8496"), lw=11); cr.save(); cr.rotate(.7854); rrect(cr, -230, -230, 460, 460, 44, H("#F7C230"), lw=15); rrect(cr, -200, -200, 400, 400, 32, H("#FFD75A"), lw=9); cr.restore()
    circ(cr, 0, -96, 122, H("#FFF0B8"), lw=13); [(ellipse(cr, l * 44, -132, 21, 28, (1, 1, 1), lw=8), circ(cr, l * 44 + 5, -128, 11, B.LINHA, stroke=False)) for l in (-1, 1)]; rrect(cr, -84, -84, 168, 36, 12, H("#C9CED8"), lw=10); linha(cr, [(-78, -66), (78, -66)], B.LINHA, 7); [linha(cr, [(q, -78), (q, -54)], B.LINHA, 6) for q in range(-66, 67, 22)]; rrect(cr, 70, -98, 34, 62, 8, H("#E2453B"), lw=9)
    poly(cr, [(-104, 176), (-70, 66), (70, 66), (104, 176)], H("#3B3650"), lw=11); circ(cr, 0, 48, 25, H("#FFD75A"), lw=17); texto(cr, "KG", 0, 150, 62, (1, 1, 1))
    rrect(cr, -290, 300, 580, 150, 16, (1, 1, 1), lw=13); texto(cr, "NÃO CONTE", 0, 402, 88, H("#C23A32")); cr.restore()


def balanca76(cr, x, y, s=1.0, ang=0.0, t=0.0, pano=0.0):
    """balanca de farmacia. ang = ponteiro (0..6.28). pano 0..1 = lencol caindo por cima."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -210, -70, 420, 70, 14, H("#4E8FC9"), lw=13); rrect(cr, -170, -96, 340, 34, 8, H("#2E2A44"), lw=10); rrect(cr, -60, -760, 120, 670, 20, H("#5FA6DE"), lw=13); circ(cr, 0, -900, 250, H("#4E8FC9"), lw=15); circ(cr, 0, -900, 208, (1, 1, .97), lw=10)
    for i in range(24): q = i * .2618; r = 176 if i % 2 else 160; linha(cr, [(r * math.cos(q), -900 + r * sen(q)), (194 * math.cos(q), -900 + 194 * sen(q))], B.LINHA, 6 if i % 2 else 10)
    texto(cr, "KG", 0, -800, 66, H("#C23A32")); a = ang - 1.57; linha(cr, [(-40 * math.cos(a), -900 - 40 * sen(a)), (168 * math.cos(a), -900 + 168 * sen(a))], H("#E2453B"), 17); circ(cr, 0, -900, 22, H("#E2453B"), lw=9)
    if pano > .01:
        y1 = -1190 + 900 * pano; cr.new_path(); cr.move_to(-270, -1040 + 0 * pano); cr.curve_to(-250, -1210, 250, -1210, 270, -1040); cr.line_to(300 + 10 * sen(t * 7), y1); [cr.curve_to(300 - i * 120 - 30, y1 + 44, 300 - i * 120 - 80, y1 + 44, 300 - (i + 1) * 120, y1) for i in range(5)]; cr.close_path(); B.fill_stroke(cr, H("#F4F1FA"), lw=13); [linha(cr, [(q, -1060), (q * 1.1, y1 - 20)], H("#D9D3EA"), 10) for q in (-180, -60, 70, 190) if y1 > -1000]
    cr.restore()


def banheira76(cr, x, y, s, t):
    """banheira cheia de espuma. (x, y) = fundo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [circ(cr, -170 + i * 58, -196 + 12 * sen(t * 4 + i), 50, (1, 1, 1), lw=9) for i in range(7)]; [circ(cr, -170 + i * 58, -180, 46, (1, 1, 1), stroke=False) for i in range(7)]; [ellipse(cr, q, -30, 24, 34, H("#F7C948"), lw=9) for q in (-170, 170)]; cr.new_path(); cr.move_to(-260, -190); cr.curve_to(-250, 30, -160, 0, 0, 0); cr.curve_to(160, 0, 250, 30, 260, -190); cr.close_path(); B.fill_stroke(cr, H("#F4F7FA"), lw=13); rrect(cr, -284, -208, 568, 40, 20, (1, 1, 1), lw=12); linha(cr, [(-190, -120), (-150, -50)], (.8, .86, .95), 14); cr.restore()


def haltere76(cr, x, y, s=1.0, rot=0.0, txt="2"):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); linha(cr, [(-110, 0), (110, 0)], B.LINHA, 40); linha(cr, [(-110, 0), (110, 0)], H("#C9CED8"), 20); [(rrect(cr, l * 110 - 34, -70, 68, 140, 14, H("#3B3650"), lw=11), texto(cr, txt, l * 110, 22, 58, (1, 1, 1))) for l in (-1, 1)]; cr.restore()


def academia76(cr, t, d):
    papel(cr, "#3B3F6E", "#454A80", "listra" if False else "flor", 1380); rrect(cr, 60, 480, 960, 640, 10, H("#A9D4EE"), lw=14); [linha(cr, [(q, 490), (q - 120, 1110)], (1, 1, 1), 16) for q in (300, 340, 760)]; piso(cr, 1380, "#5A5F7E", "#666C8E", 180, 130); rodape(cr, 1380, "#F2C230"); [(linha(cr, [(-60, 1180 + 90 * i), (240, 1180 + 90 * i)], H("#C9CED8"), 16), [circ(cr, -30 + q * 70, 1160 + 90 * i, 34, H(("#E2553F", "#4FA3E3", "#7DB957")[(q + i) % 3]), lw=9) for q in range(4)]) for i in range(2)]


# ================================================================ a ladeira
YL = lambda x: 1700 - .34 * x                                                   # altura do chao da ladeira em x


def ladeira76(cr, t, d):
    """rua ingreme: casas em degrau, a cidade la embaixo."""
    ceu_(cr, "#63BFEF", "#FFF3DC", 1300); nuvens(200, 4, 74, 1.2)(cr, t, d); bando76(cr, t, d, 420, ini=1.0); [rrect(cr, -320 + i * 90, 1290 - 90 * sorte(i, 3), 84, 700, 4, H(("#B9C9E6", "#A9BCE0", "#C6D2EC")[i % 3]), lw=6) for i in range(9)]
    for i in range(7):
        x = -300 + i * 250; y = YL(x + 120) + 30; c = ("#F2917E", "#F7D36B", "#8FD0B0", "#C7A6E8", "#F7B267", "#8EC9E8", "#F2A0B8")[i]; rrect(cr, x, y - 560 - 60 * (i % 2), 236, 900, 4, H(c), lw=11); poly(cr, [(x - 20, y - 556 - 60 * (i % 2)), (x + 118, y - 690 - 60 * (i % 2)), (x + 256, y - 556 - 60 * (i % 2))], H("#C8553D"), lw=11); rrect(cr, x + 70, y - 470 - 60 * (i % 2), 96, 116, 6, H("#CFEAF5"), lw=9); rrect(cr, x + 54, y - 358 - 60 * (i % 2), 128, 22, 5, (1, 1, 1), lw=8); rrect(cr, x + 60, y - 240, 116, 300, 6, H(("#4E6A9A", "#E2553F", "#7A5A9E", "#3FA796")[i % 4]), lw=10)
    poly(cr, [(-320, YL(-320)), (1420, YL(1420)), (1420, 2400), (-320, 2400)], H("#E4DAE8"), lw=11); poly(cr, [(-320, YL(-320) + 70), (1420, YL(1420) + 70), (1420, 2400), (-320, 2400)], H("#8F88AC"), lw=10); [linha(cr, [(q, YL(q) + 230), (q + 120, YL(q + 120) + 230)], H("#F7E6A6"), 16) for q in range(-300, 1400, 240)]
    [linha(cr, [(q, YL(q) + 4), (q - 24, YL(q) + 66)], H("#CFC2D6"), 6) for q in range(-300, 1400, 130)]; [arvorezinha76(cr, q, YL(q) + 14, 1.0, t, c) for q, c in ((-60, "#6DB56B"), (690, "#7DC05E"))]


def geladeira76(cr, x, y, s=1.0, rot=0.0, abre=0.0, t=0.0, placa=True, alca=False):
    """a geladeira que o seu Jair leva nas costas. (x, y) = meio."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); W = H("#F4EFE2"); [rrect(cr, q, 360, 60, 40, 8, H("#6A6478"), lw=10) for q in (-190, 130)]; rrect(cr, -230, -390, 460, 760, 52, W, lw=15); rrect(cr, -206, -366, 412, 214, 34, cla(W, .4), lw=10)
    if abre > .02: rrect(cr, -206, -136, 412, 480, 30, H("#CDEBF7"), lw=10); [linha(cr, [(-200, q), (200, q)], (1, 1, 1), 13) for q in (20, 170)]; [circ(cr, -130 + i * 80, -10, 34, H(("#E2553F", "#F2A03D", "#7DB957")[i % 3]), lw=9) for i in range(4)]; rrect(cr, -150, 60, 80, 108, 12, H("#FFFFFF"), lw=9); rrect(cr, -40, 90, 130, 78, 12, H("#F7C948"), lw=9); rrect(cr, -160, 210, 300, 110, 14, H("#A9D98F"), lw=9); w = 412 * (1 - .8 * abre); poly(cr, [(206, -136), (206 + 130 * abre, -190), (206 + 130 * abre, 392), (206, 344)], esc(W, .08), lw=11)
    else: rrect(cr, -206, -136, 412, 480, 34, cla(W, .4), lw=10); [rrect(cr, 150, q, 26, h, 10, H("#8A8496"), lw=9) for q, h in ((-250, 80), (-100, 150))]; circ(cr, -120, -40, 30, H("#E2553F"), lw=8); poly(cr, [(-60, 40), (-20, -20), (20, 40)], H("#4FA3E3"), lw=8); rrect(cr, -150, 60, 90, 110, 6, H("#FFF6B0"), rot=0, lw=8) if False else rrect(cr, -150, 60, 90, 110, 6, H("#FFF6B0"), lw=8); [linha(cr, [(-136, 84 + q * 24), (-76, 84 + q * 24)], H("#8A8496"), 5) for q in range(3)]
    placa and kg76(cr, 0, 268, .56, "120"); cr.restore()


def alcas76(cr, v, t, d, cor="#C8553D"):
    """as duas alcas por cima dos ombros de v (desenhar DEPOIS do boneco)."""
    x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; y += 610 * s if v.L["adulto"] else 465 * s; h = (459, 250) if v.L["adulto"] else (330, 176)
    for l in (-1, 1): [linha(cr, [(x + l * 62 * s, y - h[0] * s), (x + l * 72 * s, y - (h[0] - 90) * s), (x + l * 84 * s, y - (h[1] + 20) * s)], c, w * s) for c, w in ((B.LINHA, 40), (H(cor), 22))]


def mochila76(cr, x, y, s=1.0, cor="#4FA3E3"):
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H(cor); cr.new_path(); cr.arc(0, -190, 44, 3.14, 6.28); cr.set_line_width(38); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(18); cr.set_source_rgb(*esc(c, .2)); cr.stroke(); rrect(cr, -140, -190, 280, 350, 80, c, lw=13); rrect(cr, -106, -10, 212, 136, 30, cla(c, .25), lw=10); linha(cr, [(-100, -70), (100, -70)], B.LINHA, 10); circ(cr, 66, -58, 13, H("#F7C948"), lw=6); linha(cr, [(-70, 40), (70, 40)], B.LINHA, 8); cr.restore()


# ================================================================ a dona Cida e o "gato"
CAV = "#B9784A"; CRI = "#5A3524"


def cara_cavalo76(cr, x, y, s=1.0, rot=0.0, t=0.0, boca=0.0, olhar=(0, 0), pisca=False, laco=True):
    """cara de frente. (x, y) = meio da testa."""
    c = H(CAV); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for l in (-1, 1): poly(cr, [(l * 40, -110), (l * 62, -220), (l * 116, -130)], c, lw=11); poly(cr, [(l * 58, -130), (l * 68, -186), (l * 96, -136)], H("#F2B8A0"), lw=6)
    cr.new_path(); cr.move_to(-118, -90); cr.curve_to(-140, 40, -104, 120, -96, 210); cr.curve_to(-90, 300, 90, 300, 96, 210); cr.curve_to(104, 120, 140, 40, 118, -90); cr.curve_to(70, -150, -70, -150, -118, -90); cr.close_path(); B.fill_stroke(cr, c, lw=12); poly(cr, [(-26, -118), (26, -118), (34, 120), (-34, 120)], H("#FFF6E4"), stroke=False)
    ellipse(cr, 0, 214, 112, 84, H("#E9C4A6"), lw=11); [ellipse(cr, l * 44, 190, 13, 19, H("#6A3A2A"), stroke=False) for l in (-1, 1)]
    if boca > .05: ellipse(cr, 0, 262, 46, 34 * boca, H("#5A1B2A"), lw=9); ellipse(cr, 0, 262 + 14 * boca, 28, 14 * boca, H("#E2607A"), stroke=False); [rrect(cr, q, 262 - 32 * boca, 26, 20 * boca, 4, (1, 1, 1), lw=5) for q in (-28, 2)]
    else: linha(cr, [(-44, 250), (-14, 266), (0, 250), (14, 266), (44, 250)], B.LINHA, 9)
    for l in (-1, 1):
        if pisca: linha(cr, [(l * 100, -6), (l * 74, 8), (l * 46, -4)], B.LINHA, 12)
        else: ellipse(cr, l * 72, -10, 46, 52, (1, 1, 1), lw=10); circ(cr, l * 72 + 18 * olhar[0], -4 + 18 * olhar[1], 25, H("#3A2418"), stroke=False); circ(cr, l * 72 + 18 * olhar[0] - 8, -14 + 18 * olhar[1], 9, (1, 1, 1), stroke=False)
    B._bolhas(cr, [(-60 + i * 30, -140 - 18 * (1 - abs(i - 2) / 2) + 4 * sen(t * 6 + i), 30) for i in range(5)] + [(0, -96, 28)], H(CRI))
    laco and (poly(cr, [(96, -170), (40, -204), (40, -136)], H("#F2679B"), lw=9), poly(cr, [(96, -170), (152, -204), (152, -136)], H("#F2679B"), lw=9), circ(cr, 96, -170, 18, H("#F28FB8"), lw=8)); cr.restore()


def cavalo_colo76(cr, x, y, s=1.0, t=0.0, boca=0.0, olhar=(0, 0)):
    """o cavalo deitado no colo, de barriga pra cima, feliz. (x, y) = meio da barriga."""
    c = H(CAV); cr.save(); cr.translate(x, y); cr.scale(s, s); q = 10 * sen(t * 5); [linha(cr, p, k, w) for k, w in ((B.LINHA, 56), (H(CRI), 34)) for p in ([(300, 20), (380, 60 + q), (400, 170 + q), (370, 240 + q)],) for p in (p[:3],)]
    for i, (a, b) in enumerate(((-150, -70), (-50, -96), (110, -96), (210, -70))): z = 10 * sen(t * 6 + i * 1.7); [linha(cr, [(a, b + 40), (a + (-30 if i < 2 else 30), b - 90 + z), (a + (20 if i < 2 else -20), b - 176 + z)], k, w) for k, w in ((B.LINHA, 78), (c, 54))]; rrect(cr, a + (20 if i < 2 else -20) - 38, b - 226 + z, 76, 56, 14, H("#4A3528"), lw=10)
    ellipse(cr, 40, 0, 300, 132, c, lw=13); ellipse(cr, 40, -44, 220, 66, H("#E9C4A6"), stroke=False); [linha(cr, [(-170, 20), (-300, -60)], k, w) for k, w in ((B.LINHA, 160), (c, 134))]; cr.restore(); cara_cavalo76(cr, x - 350 * s, y - 130 * s, s * .92, -.20, t, boca, olhar)


def cavalo_senta76(cr, x, y, s=1.0, t=0.0, boca=0.0, olhar=(0, 0), pisca=False):
    """sentado que nem gato, na caminha. (x, y) = chao."""
    c = H(CAV); cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, -20, 330, 74, H("#F2679B"), lw=13); ellipse(cr, 0, -44, 270, 48, H("#FFD0E0"), lw=9); [linha(cr, [(190, -90), (330, -130), (350 + 16 * sen(t * 5), -260)], k, w) for k, w in ((B.LINHA, 60), (H(CRI), 38))]
    cr.new_path(); cr.move_to(-190, -50); cr.curve_to(-250, -260, -130, -420, 0, -430); cr.curve_to(130, -420, 250, -260, 190, -50); cr.close_path(); B.fill_stroke(cr, c, lw=13); ellipse(cr, 0, -210, 104, 160, H("#E9C4A6"), stroke=False)
    for l in (-1, 1): [linha(cr, [(l * 74, -260), (l * 66, -80)], k, w) for k, w in ((B.LINHA, 78), (c, 54))]; rrect(cr, l * 66 - 42, -92, 84, 60, 16, H("#4A3528"), lw=10)
    rrect(cr, -90, -424, 180, 40, 16, H("#E2453B"), lw=9); circ(cr, 0, -374, 24, H("#F7C948"), lw=8); cr.restore(); cara_cavalo76(cr, x, y - 580 * s, s, 0, t, boca, olhar, pisca)


def calcadao76(cr, t, d):
    """calcadao de ondinha, com lagoa, coqueiro e carrinho de coco."""
    ceu_(cr, "#5FC4F2", "#FFF4DE", 1000); nuvens(210, 4, 74, 1.2)(cr, t, d); bando76(cr, t, d, 520, ini=2.0); [ellipse(cr, 100 + i * 330, 1010, 300, 170 - 40 * (i % 2), H(("#7CC68A", "#8FD09A")[i % 2]), lw=9) for i in range(4)]; rrect(cr, -320, 1000, 1740, 300, 0, H("#4FB3DE"), lw=9); [linha(cr, [(q + 60 * sen(t * 3.2 + q), 1050 + 60 * (i % 4)), (q + 110 + 60 * sen(t * 3.2 + q), 1050 + 60 * (i % 4))], (1, 1, 1), 9) for i, q in enumerate(range(-280, 1400, 130))]
    rrect(cr, -320, 1280, 1740, 40, 6, (1, 1, 1), lw=10); rrect(cr, -320, 1320, 1740, 900, 0, H("#F4EEE2"), lw=10)
    for j in range(5):
        y = 1390 + j * 118; cr.new_path(); cr.move_to(-320, y)
        for i in range(9): cr.curve_to(-320 + i * 200 + 60, y - 70, -320 + i * 200 + 140, y + 70, -320 + (i + 1) * 200, y)
        cr.line_to(1480, y + 50)
        for i in range(9): cr.curve_to(1480 - i * 200 - 60, y + 120, 1480 - i * 200 - 140, y - 20, 1480 - (i + 1) * 200, y + 50)
        cr.close_path(); cr.set_source_rgb(*H("#5A5468")); cr.fill()
    for x, k in ((90, 1.0), (1010, .86)): [linha(cr, [(x, 1330), (x + 20, 1000), (x - 16 + 60 * k, 700)], c, w) for c, w in ((B.LINHA, 58), (H("#C08A5A"), 38))]; [(cr.save(), cr.translate(x + 44, 700), cr.rotate(q + .15 * sen(t * 3.4 + q)), cr.new_path(), cr.move_to(0, 0), cr.curve_to(80, -70, 190, -40, 240, 50), cr.curve_to(160, 0, 80, 10, 0, 0), cr.close_path(), B.fill_stroke(cr, H("#4FA85A"), lw=9), cr.restore()) for q in (-2.9, -2.2, -1.2, -.4, .3, 2.8)]; [circ(cr, x + 30 + q * 34, 728, 22, H("#8A5A3A"), lw=8) for q in (0, 1)]


def vet76(cr, t, d):
    """consultorio: cartaz de gato, prateleira, mesa de metal."""
    papel(cr, "#BFE6DA", "#CDEEE4", "flor", 1360); piso(cr, 1360, "#8FC7B6", "#A3D6C6", 180, 130); rodape(cr, 1360, "#FFFFFF"); quadro(cr, 210, 620, 300, 380, "#FFF6E4", "#3FA796", lambda cr: (circ(cr, 0, 0, 74, H("#F2A03D"), lw=10), poly(cr, [(-70, -40), (-60, -120), (-14, -74)], H("#F2A03D"), lw=9), poly(cr, [(70, -40), (60, -120), (14, -74)], H("#F2A03D"), lw=9), [circ(cr, l * 28, -8, 11, B.LINHA, stroke=False) for l in (-1, 1)], [linha(cr, [(l * 30, 24 + q * 12), (l * 100, 14 + q * 22)], B.LINHA, 6) for l in (-1, 1) for q in (0, 1)], texto(cr, "GATO", 0, 146, 62, B.LINHA)))
    rrect(cr, 640, 560, 390, 30, 6, H("#3FA796"), lw=10); [rrect(cr, 662 + i * 74, 560 - h, 56, h, 10, H(c), lw=9) for i, (h, c) in enumerate(((120, "#F2679B"), (90, "#F7C948")))]; circ(cr, 920, 478, 88, (.86, .95, 1), lw=11); cr.save(); cr.new_path(); cr.arc(920, 478, 80, 0, 6.3); cr.clip(); rrect(cr, 830, 450, 180, 120, 0, H("#6FC3EA"), stroke=False); q_ = sen(t * 4.2); poly(cr, [(920 + 44 * q_ - 34 * (1 if math.cos(t * 4.2) > 0 else -1), 494), (920 + 44 * q_ - 64 * (1 if math.cos(t * 4.2) > 0 else -1), 472), (920 + 44 * q_ - 64 * (1 if math.cos(t * 4.2) > 0 else -1), 516)], H("#F2803D"), lw=7); ellipse(cr, 920 + 44 * q_, 494, 38, 24, H("#F2A03D"), lw=8); circ(cr, 920 + 44 * q_ + 18 * (1 if math.cos(t * 4.2) > 0 else -1), 488, 5, B.LINHA, stroke=False); [circ(cr, 960 - 14 * i, 540 - 90 * ((t * 1.3 + i * .4) % 1), 7, (1, 1, 1), lw=4) for i in range(2)]; cr.restore(); janela(cr, 660, 700, 330, 340, "#BDE8FA", cort="#FFFFFF")


def mesa_vet76(cr): rrect(cr, -40, 1410, 1160, 56, 14, H("#D3DAE6"), lw=13); rrect(cr, 60, 1466, 60, 600, 8, H("#A9B4C6"), lw=11); rrect(cr, 960, 1466, 60, 600, 8, H("#A9B4C6"), lw=11); rrect(cr, 60, 1560, 960, 500, 6, H("#C6CFDE"), lw=11)


def ficha76(cr, x, y, s=1.0, rot=0.0, k=1.0):
    """ficha do veterinario: BICHO: GATO (com o certinho)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -320, -400, 640, 800, 26, H("#A86A3A"), lw=14); rrect(cr, -280, -330, 560, 690, 8, (1, 1, .98), lw=9); rrect(cr, -110, -440, 220, 90, 18, H("#C9CED8"), lw=12); texto(cr, "NOME", -150, -230, 62, H("#8A8496")); texto(cr, "MIMI", 0, -120, 124, B.LINHA); linha(cr, [(-230, -84), (230, -84)], H("#C9CED8"), 7); texto(cr, "BICHO", -140, 10, 62, H("#8A8496")); k > .05 and texto(cr, "GATO"[:max(1, int(k * 4.99))], -30, 140, 138, B.LINHA); linha(cr, [(-230, 178), (230, 178)], H("#C9CED8"), 7)
    k > .98 and (linha(cr, [(176, 270), (212, 310), (276, 206)], B.LINHA, 44), linha(cr, [(176, 270), (212, 310), (276, 206)], H("#4FBF6B"), 24)); [linha(cr, [(-220, 250 + q * 44), (120 + 60 * q, 250 + q * 44)], H("#D9DDE8"), 13) for q in range(2)]; cr.restore()


# ================================================================ a caixa de ferramentas do pai
CXV = "#E2453B"


def caixa76(cr, x, y, s=1.0, rot=0.0, t=0.0, txt="PAI", placa=0.0):
    """caixa de ferramentas pendurada. (x, y) = onde a mao segura a alca."""
    c = H(CXV); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(-104, 84), (-84, 0), (84, 0), (104, 84)], k, w) for k, w in ((B.LINHA, 46), (H("#5A5470"), 26))]; linha(cr, [(-52, 0), (52, 0)], B.LINHA, 62); linha(cr, [(-52, 0), (52, 0)], H("#F7C948"), 40)
    poly(cr, [(-250, 150), (-206, 78), (206, 78), (250, 150)], cla(c, .20), lw=14); rrect(cr, -258, 146, 516, 236, 20, c, lw=15); rrect(cr, -258, 146, 516, 52, 14, cla(c, .22), lw=11); [(rrect(cr, q - 30, 160, 60, 74, 10, H("#C9CED8"), lw=10), circ(cr, q, 210, 9, B.LINHA, stroke=False)) for q in (-160, 160)]; rrect(cr, -92, 240, 184, 94, 6, H("#F7EFD9"), lw=9); texto(cr, txt, 0, 312, 76, B.LINHA)
    [linha(cr, p, esc(c, .28), 9) for p in ([(-224, 300), (-190, 320), (-150, 312)], [(190, 330), (226, 300)])]; [circ(cr, a, b, 10, esc(c, .3), lw=5) for a in (-232, 232) for b in (222, 358)]; linha(cr, [(-226, 170), (-196, 170)], (1, 1, 1), 10); placa > .02 and kg76(cr, 0, 420, .62 * placa, "500"); cr.restore()


def fundo_caixa76(cr, t, d, rosto=None, luz=0.0, k=1.0):
    """visto de baixo: o fundo da caixa enorme, com a plaquinha de 500 KG. rosto = f(cr) espiando pela borda de baixo."""
    ceu_(cr, "#6FC8F0", "#D9F1FB", 1900); [poly(cr, [(q, -300), (q + w, -300), (540 + (q + w - 540) * .55, 420), (540 + (q - 540) * .55, 420)], H(c), lw=11) for q, w, c in ((-700, 420, "#F7B267"), (1360, 420, "#8FD0B0"))]; c = H("#C23A32"); cr.save(); cr.translate(540, 630); cr.scale(k, k)
    poly(cr, [(-470, -520), (470, -520), (560, 420), (-560, 420)], c, lw=20); poly(cr, [(-410, -460), (410, -460), (486, 356), (-486, 356)], esc(c, .10), lw=12); [linha(cr, [(-430 - 22 * i, -380 + 230 * i), (430 + 22 * i, -380 + 230 * i)], esc(c, .24), 12) for i in range(4)]; [(circ(cr, a, b, 30, H("#8A8496"), lw=12), linha(cr, [(a - 14, b - 14), (a + 14, b + 14)], B.LINHA, 9)) for a, b in ((-400, -440), (400, -440), (-480, 340), (480, 340))]; kg76(cr, 0, -30, 2.1, "500", -.02, 0, "#F2C24B", luz, t); cr.restore(); rosto and rosto(cr)


def vitrine76(cr, t, d):
    """a vitrine do salao: vidro que reflete, toldo cor-de-rosa."""
    rrect(cr, -320, -320, 1740, 2700, 0, H("#F7B8CE"), stroke=False); [rrect(cr, -260 + 260 * i + 90 * (j % 2), 1300 + j * 120, 200, 90, 8, H("#EFA3BE"), lw=8) for j in range(5) for i in range(7)]; rrect(cr, 110, 380, 860, 900, 20, (1, 1, 1), lw=16); rrect(cr, 150, 420, 780, 820, 10, H("#BFE6F5"), lw=12); [poly(cr, [(q, 430), (q + 90, 430), (q - 190, 1230), (q - 280, 1230)], (1, 1, 1), stroke=False, alfa=.35) for q in (300 + (TG(t) * 300) % 1100, 700 + (TG(t) * 300) % 1100) if q < 1010]
    for i in range(8): z = 145; c = H("#F2679B") if i % 2 else (1, 1, 1); cr.new_path(); cr.move_to(-40 + i * z, 150); cr.line_to(-40 + (i + 1) * z, 150); v = 13 * sen(TG(t) * 5 + i * .8); cr.line_to(-40 + (i + 1) * z, 330 + v); cr.arc(-40 + (i + .5) * z, 330 + v, z / 2, 0, 3.14); cr.close_path(); B.fill_stroke(cr, c, lw=12)
    rrect(cr, 250, 20, 580, 140, 24, H("#7A4FB0"), lw=14); texto(cr, "SALÃO", 540, 126, 112, (1, 1, 1))


def onibus76(cr, x, y, s=1.0, cor="#F2C230", caras=(), t=0.0):
    """onibus de lado, com gente nas janelas: caras = lista f(cr) com (0, 0) no peitoril. (x, y) = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -640, -560, 1280, 500, 60, H(cor), lw=16); rrect(cr, -640, -210, 1280, 60, 0, H("#E2553F"), lw=11)
    for i in range(5): a = -590 + i * 214; rrect(cr, a, -500, 190, 220, 20, H("#CFEAF5"), lw=12); cr.save(); cr.rectangle(a + 6, -494, 178, 208); cr.clip(); i < len(caras) and caras[i] and (cr.save(), cr.translate(a + 95, -286), caras[i](cr), cr.restore()); cr.restore()
    rrect(cr, 490, -500, 120, 420, 14, H("#CFEAF5"), lw=12); [(circ(cr, q, -50, 84, H("#2E2A44"), lw=14), circ(cr, q, -50, 38, H("#C9CED8"), lw=10)) for q in (-380, 340)]; cr.restore()


def caminhao76(cr, x, y, s=1.0, abre=0.0, t=0.0):
    """caminhao de mudanca, visto de tras, com a tralha. (x, y) = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [rrect(cr, q, -130, 120, 130, 20, H("#2E2A44"), lw=13) for q in (-330, 210)]; rrect(cr, -400, -960, 800, 860, 24, H("#5FB3E6"), lw=17); rrect(cr, -350, -910, 700, 770, 10, H("#2E3A5E"), lw=13)
    [rrect(cr, *q, 8, H(c), lw=11) for q, c in (((-320, -340, 220, 200), "#D9A05A"), ((-90, -300, 180, 160), "#C98A4E"), ((110, -380, 210, 240), "#D9A05A"), ((-260, -520, 190, 180), "#C98A4E"), ((120, -560, 170, 180), "#B97A44"))]; [linha(cr, [(a, b), (a + w, b)], H("#F7EFD9"), 14) for a, b, w in ((-320, -250, 220), (110, -270, 210), (-260, -440, 190))]; ellipse(cr, 20, -400, 70, 100, H("#7DB957"), lw=11); rrect(cr, -30, -330, 100, 50, 10, H("#C8553D"), lw=10)
    if abre < .98: h = 770 * (1 - abre); rrect(cr, -350, -910, 700, h, 6, H("#E9EEF6"), lw=12); [linha(cr, [(-344, -910 + q), (344, -910 + q)], H("#C3CCDC"), 9) for q in range(60, int(h), 74)]
    rrect(cr, -400, -1060, 800, 120, 20, H("#E2553F"), lw=14); texto(cr, "MUDANÇA", 0, -972, 92, (1, 1, 1)); [circ(cr, q, -112, 26, H("#FF7A5A"), lw=9) for q in (-360, 360)]; cr.restore()


# ================================================================ o buraco
def cratera76(cr, x, y, s=1.0, k=1.0):
    """asfalto rachado com buraco. (x, y) = meio."""
    if k < .02: return
    cr.save(); cr.translate(x, y); cr.scale(s * k, s * k); [linha(cr, [(a * 250, b * 70), (a * 340 + 24, b * 104), (a * 440, b * 128), (a * 540 + 16, b * 176)], B.LINHA, 13) for a, b in ((-1, -.5), (-1, .4), (-.6, 1), (.2, 1.1), (.8, .9), (1, .1), (1, -.6), (.3, -1))]; ellipse(cr, 0, 0, 330, 96, H("#6A6488"), lw=15); ellipse(cr, 0, 14, 270, 70, H("#3A3454"), lw=11)
    [poly(cr, [(q - 60, z), (q - 20, z - 70 - 20 * sorte(i)), (q + 50, z - 50), (q + 66, z + 16)], H(("#A29CC0", "#8F88AC")[i % 2]), lw=11) for i, (q, z) in enumerate(((-320, -20), (-230, 50), (240, 56), (330, -16), (60, 92), (-70, 90)))]; cr.restore()


# ================================================================ a oficina do pai: na parede, o lugar vazio do violao
def silh_violao(cr, x, y, s, cor, lw=0):
    cr.save(); cr.translate(x, y); cr.rotate(.12); cr.scale(s, s); [(ellipse(cr, 0, 90, 118 + e, 104 + e, c, stroke=False), ellipse(cr, 0, -50, 88 + e, 80 + e, c, stroke=False), rrect(cr, -22 - e, -350 - e, 44 + 2 * e, 260 + e, 6, c, stroke=False), rrect(cr, -36 - e, -420 - e, 72 + 2 * e, 84 + 2 * e, 10, c, stroke=False)) for c, e in (((B.LINHA, lw), (cor, 0)) if lw else ((cor, 0),))]; cr.restore()


def violao76(cr, x, y, s=1.0, rot=0.0, cor="#D98A3E"):
    cr.save(); cr.translate(x, y); cr.rotate(rot); silh_violao(cr, 0, 0, s, H(cor), 12); cr.rotate(.12); cr.scale(s, s); circ(cr, 0, 6, 36, H("#4A2A1E"), lw=8); rrect(cr, -40, 100, 80, 20, 6, H("#6A3A22"), lw=7); rrect(cr, -20, -346, 40, 330, 4, H("#6A3A22"), lw=8); [linha(cr, [(q, -346), (q, 110)], (.95, .95, .9), 3) for q in (-10, 0, 10)]; cr.restore()


def oficina76(cr, t, d, fora=False):
    """a oficina do pai: painel de ferramentas com o contorno de cada uma. O contorno do violao esta vazio."""
    rrect(cr, -320, -320, 1740, 1720, 0, H("#F2B96A"), stroke=False); [linha(cr, [(q, -320), (q, 1390)], H("#E6A958"), 7) for q in range(-300, 1420, 120)]; rrect(cr, 60, 380, 960, 640, 12, H("#C98A4E"), lw=15); [circ(cr, 96 + 52 * i, 420 + 52 * j, 5, H("#A86A3A"), stroke=False) for i in range(18) for j in range(12)]
    [linha(cr, p, k, w) for p, w0, c in (([(150, 460), (150, 640)], 30, "#4FA3E3"), ([(230, 470), (230, 620)], 26, "#E2553F")) for k, w in ((B.LINHA, w0 + 22), (H(c), w0))]; poly(cr, [(120, 640), (180, 640), (186, 720), (114, 720)], H("#C9CED8"), lw=10); poly(cr, [(212, 620), (248, 620), (240, 740), (220, 740)], H("#C9CED8"), lw=9); rrect(cr, 300, 470, 150, 60, 10, H("#8A8496"), lw=10); linha(cr, [(375, 530), (375, 740)], B.LINHA, 44); linha(cr, [(375, 530), (375, 740)], H("#A86A3A"), 24); poly(cr, [(120, 820), (420, 800), (420, 860), (150, 900)], H("#C9CED8"), lw=10); rrect(cr, 410, 780, 80, 110, 20, H("#7DB957"), lw=10)
    silh_violao(cr, 760, 780, 1.0, H("#F7EFD9"), 0); silh_violao(cr, 760, 780, .93, H("#C98A4E"), 0); circ(cr, 812, 366 + 24, 14, H("#8A8496"), lw=8); rrect(cr, 640, 930, 240, 62, 8, H("#FFF6E4"), lw=9); texto(cr, "VIOLÃO", 760, 978, 52, H("#A86A3A")); piso(cr, 1390, "#A9A3BC", "#B9B3CA", 190, 130); rodape(cr, 1390, "#8A5238")
    cr.save(); cr.translate(560, -320); cr.rotate(.07 * sen(t * 3.6)); linha(cr, [(0, 0), (0, 560)], B.LINHA, 10); clarao(0, 600, 520, .55)(cr, t, d); poly(cr, [(-40, 540), (40, 540), (96, 610), (-96, 610)], H("#3FA796"), lw=11); circ(cr, 0, 624, 30, H("#FFF3B0"), lw=9); cr.restore()
    rrect(cr, -60, 1130, 420, 44, 8, H("#8A5238"), lw=12); rrect(cr, -20, 1174, 40, 260, 6, H("#A86A3A"), lw=10); rrect(cr, 290, 1174, 40, 260, 6, H("#A86A3A"), lw=10); [circ(cr, 60 + i * 70, 1104, 26, H(("#8A8496", "#F7C948", "#C9CED8")[i % 3]), lw=8) for i in range(4)]


# ================================================================ o piano
def piano76(cr, x, y, s=1.0, rot=0.0, velho=0, toca=0.0, t=0.0, placa=0.0, cor=None):
    """piano de armario visto de frente. (x, y) = chao no meio. velho = teia, mato, tecla faltando, pombo."""
    c = H(cor or ("#8A6A5A" if velho else "#A8552E")); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [circ(cr, q, -8, 24, H("#5A5470"), lw=10) for q in (-250, 250)]; rrect(cr, -290, -500, 580, 482, 14, c, lw=15); rrect(cr, -316, -530, 632, 48, 12, cla(c, .20), lw=13); rrect(cr, -236, -454, 472, 130, 10, cla(c, .12), lw=10); rrect(cr, -110, -440, 220, 104, 4, (1, 1, .96) if not velho else H("#D9CBB0"), lw=8); [linha(cr, [(-92, -420 + q * 20), (92, -420 + q * 20)], H("#8A8496"), 4) for q in range(4)]
    rrect(cr, -256, -200, 512, 156, 10, cla(c, .12), lw=10); [rrect(cr, q, -34, 26, 22, 5, H("#F7C948"), lw=7) for q in (-36, 10)]; rrect(cr, -330, -300, 660, 92, 14, esc(c, .10), lw=13); rrect(cr, -304, -292, 608, 62, 4, (1, 1, .97) if not velho else H("#E9DFC6"), lw=9); w = 608 / 16
    for i in range(16):
        a = -304 + i * w; b = max(0, sen(t * 13 + i * 2.1)) * toca; (velho and i in (3, 9, 10)) and rrect(cr, a, -292, w, 62, 0, H("#3A2A30"), lw=5); b > .5 and rrect(cr, a + 3, -286, w - 6, 54, 3, H("#FFD75A"), lw=5); linha(cr, [(a, -290), (a, -232)], B.LINHA, 5)
    [rrect(cr, -304 + i * w - 9, -292, 19, 38, 3, H("#2E2A3E"), lw=4) for i in range(1, 16) if i % 7 not in (0, 3)]; [rrect(cr, l * 304 - 22, -212, 44, 200, 8, c, lw=11) for l in (-1, 1)]
    if velho:
        [linha(cr, p, esc(c, .25), 9) for p in ([(-250, -470), (-200, -400), (-230, -350)], [(150, -180), (200, -120)])]; [linha(cr, [(290, -500), (290 - 120 * math.cos(q), -500 + 120 * sen(q))], (1, 1, 1), 5) for q in (.1, .55, 1.0, 1.45)]; [(cr.new_path(), cr.arc(290, -500, r, 1.62, 3.08), cr.set_source_rgb(1, 1, 1), cr.set_line_width(5), cr.stroke()) for r in (50, 90)]
        for i in range(9): q = -340 + i * 84; [linha(cr, [(q, 4), (q + z + 20 * sen(t * 4.4 + i * .7), -70 - 50 * sorte(i))], k, w) for z in (-22, 10, 34) for k, w in ((B.LINHA, 18), (H("#6DAE55"), 9))]
    placa > .02 and kg76(cr, 170, -120, .60 * placa, "400"); cr.restore()


def esquina76(cr, t, d, tempo="dia", piano=True, k=1.0, placa=0.0, velho=1):
    """a esquina do piano. tempo: dia | chuva | noite | poente."""
    cs = {"dia": ("#7FD0F2", "#FFF3DC"), "chuva": ("#6A7A9E", "#A9B6CC"), "noite": ("#141A48", "#3E4A8E"), "poente": ("#F28E6A", "#FFE0A0")}[tempo]; n = lambda c: mix(H(c), H({"noite": "#1A2050", "chuva": "#5A6A8E"}.get(tempo, "#FFFFFF")), {"noite": .55, "chuva": .35}.get(tempo, 0)); ceu_(cr, *cs, 1300); tempo == "noite" and (estrelas69(cr, 30, 20, 600), circ(cr, 850, 260, 70, (1, .98, .86), lw=8)); tempo in ("dia", "poente") and (nuvens(180, 4, 74, 1.2)(cr, t, d), bando76(cr, t, d, 360, ini=.6))
    predio76(cr, -330, 1400, 300, 760, "#8EC9E8", porta="#E2553F", n=n); rrect(cr, 60, 520, 760, 880, 6, n("#E58A6A"), lw=14); rrect(cr, 30, 486, 820, 56, 10, n("#FFF1DC"), lw=12); poly(cr, [(820, 520), (1420, 640), (1420, 1330), (820, 1400)], n("#C96F54"), lw=13); [rrect(cr, 150 + i * 330, 620, 190, 240, 8, n("#CFEAF5") if tempo != "noite" else H("#FFE27A" if i else "#3A4680"), lw=12) for i in range(2)]; [rrect(cr, 120 + i * 330, 860, 250, 30, 6, n("#FFF1DC"), lw=10) for i in range(2)]; [rrect(cr, 100 + 230 * i + 70 * (j % 2), 940 + 90 * j, 120, 34, 6, n("#D97C5E"), stroke=False) for i in range(3) for j in range(5)]
    rrect(cr, 850, 560, 26, 860, 6, n("#5A5470"), lw=11); rrect(cr, 800, 540, 260, 76, 10, n("#2F6FB8"), lw=11); texto(cr, "ESQUINA", 930, 594, 48, (1, 1, 1)); faixa(cr, 1400, hx(n("#E4DAE8"))); [linha(cr, [(q, 1408), (q - 50, 1560)], n("#CFC2D6"), 7) for q in range(-300, 1500, 170)]; faixa(cr, 1570, hx(n("#8F88AC")))
    if piano: piano76(cr, 430, 1500, 1.12 * k, velho=velho, t=t, placa=placa)
    if tempo == "chuva": [linha(cr, [(q, y), (q - 26, y + 90)], (.85, .92, 1), 8) for i in range(46) for q, y in [(-60 + 1260 * sorte(i), (2100 * sorte(i, 4) + t * 2300) % 2100 - 100)]]


# ================================================================ o tempo em que ele era menino
def rua_velha76(cr, t, d):
    """a mesma rua, trinta anos antes."""
    ceu_(cr, "#F2C98A", "#FFF1CE", 1200); circ(cr, 850, 420, 110, H("#FFE9A0"), stroke=False); nuvens(230, 4, 74, 1.1)(cr, t, d); bando76(cr, t, d, 480, ini=3.0)
    for x, w, h, c in ((-330, 330, 420, "#D9A877"), (0, 300, 480, "#C98F6E"), (300, 330, 400, "#E0BE86"), (630, 300, 500, "#BF8E74"), (930, 340, 430, "#D9B07A"), (1270, 300, 460, "#C98F6E")): rrect(cr, x, 1240 - h, w, h, 4, H(c), lw=11); poly(cr, [(x - 20, 1244 - h), (x + w / 2, 1150 - h), (x + w + 20, 1244 - h)], H("#9A5A3E"), lw=11); rrect(cr, x + 50, 1290 - h, 90, 110, 6, H("#F7E6C0"), lw=9); rrect(cr, x + w - 150, 1240 - 230, 100, 230, 6, H("#7A4A34"), lw=10)
    faixa(cr, 1240, "#E9CFA0"); [ellipse(cr, 30 + 150 * i, 1400 + 130 * (i % 3), 46, 17, H("#D3B27E"), stroke=False) for i in range(8)]


def praca76(cr, t, d, luz=1.0, piano=False):
    """a praca do coreto, no fim da tarde, com cordao de luz."""
    ceu_(cr, "#7A5AA8", "#FFC98A", 1300); [ellipse(cr, 80 + i * 240 + 16 * sen(t * 3 + i), 1130, 210, 190, H(("#7A8A5A", "#6A7A50")[i % 2]), lw=10) for i in range(6)]; faixa(cr, 1240, "#D9B98A"); ellipse(cr, 540, 1520, 560, 190, H("#E9CFA0"), lw=11)
    ellipse(cr, 540, 1330, 420, 90, H("#B98A5E"), lw=13); rrect(cr, 120, 1230, 840, 100, 10, H("#F4E6C8"), lw=13); [rrect(cr, 150 + i * 96, 1130, 26, 110, 6, (1, .97, .88), lw=9) for i in range(9) if not 3 <= i <= 5]; [rrect(cr, 140 + l * 520, 1118, 280, 24, 8, (1, .97, .88), lw=9) for l in (0, 1)]; [rrect(cr, q, 640, 40, 600, 8, (1, .97, .88), lw=11) for q in (140, 330, 710, 900)]
    cr.new_path(); cr.move_to(70, 650); cr.curve_to(140, 430, 400, 330, 540, 300); cr.curve_to(680, 330, 940, 430, 1010, 650); cr.close_path(); B.fill_stroke(cr, H("#C8553D"), lw=14); [linha(cr, [(540, 310), (540 + q * 210, 640)], H("#A8432E"), 9) for q in (-1.4, -.5, .5, 1.4)]; rrect(cr, 60, 634, 960, 40, 10, H("#F4E6C8"), lw=11); circ(cr, 540, 286, 26, H("#F7C948"), lw=10)
    for a, b, y in ((-80, 160, 500), (920, 1180, 500)): corda(cr, a, y, b, y + 140, 60, "#24143A", 6)
    [clarao(q + 14 * sen(t * 4 + i), z, 130, .9 * luz * (.6 + .4 * sen(t * 8 + i * 2)))(cr, t, d) or circ(cr, q + 14 * sen(t * 4 + i), z, 19, H("#FFE58A" if sen(t * 8 + i * 2) > -.3 else "#F2A03D"), lw=7) for i, (q, z) in enumerate(((-20, 590), (70, 620), (980, 590), (1060, 640), (240, 700), (440, 700), (640, 700), (840, 700)))]


# ================================================================ a mae, com tudo
def bebe76(cr, x, y, s=1.0, t=0.0, ri=0.0, rot=0.0):
    """o irmaozinho, de chupeta. (x, y) = meio do corpo."""
    p = H("#E3A77C"); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(l * 40, 50), (l * 74, 100 + 8 * sen(t * 7 + l))], k, w) for l in (-1, 1) for k, w in ((B.LINHA, 56), (H("#8FD0F0"), 34))]; rrect(cr, -74, -40, 148, 136, 60, H("#8FD0F0"), lw=11); [linha(cr, [(l * 60, -10), (l * 108, 20 - 40 * abs(sen(t * 6 + l)))], k, w) for l in (-1, 1) for k, w in ((B.LINHA, 48), (H("#8FD0F0"), 28))]; [circ(cr, l * 92, -112, 22, p, lw=9) for l in (-1, 1)]; ellipse(cr, 0, -116, 96, 86, p, lw=12)
    [(circ(cr, l * 36, -118, 25, (1, 1, 1), lw=8), circ(cr, l * 36 + 5, -114, 13, H("#3A2418"), stroke=False), circ(cr, l * 36, -120, 5, (1, 1, 1), stroke=False)) for l in (-1, 1)] if ri < .5 else [linha(cr, [(l * 54, -112), (l * 36, -126), (l * 18, -112)], B.LINHA, 10) for l in (-1, 1)]; [linha(cr, [(q, -196), (q + 10, -226)], H("#5A3A2C"), 13) for q in (-10, 8)]; ellipse(cr, 0, -72, 34, 22, H("#F2679B"), lw=9); circ(cr, 0, -72, 13, H("#FFD0E0"), lw=6); [ellipse(cr, l * 66, -86, 15, 9, (.95, .5, .5), stroke=False, alfa=.5) for l in (-1, 1)]; cr.restore()


def feira76(cr, x, y, s=1.0, rot=0.0, t=0.0, q_=0):
    """sacola da feira. (x, y) = onde a mao segura."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, p, k, w) for p in ([(-60, 110), (-40, 0), (40, 0), (60, 110)],) for k, w in ((B.LINHA, 30), (H("#F2A03D"), 13))]
    if q_ == 0: [linha(cr, [(-60 + 12 * i, 120), (-120 + 26 * i, -30 + 14 * (i % 2))], k, w) for i in range(4) for k, w in ((B.LINHA, 32), (H("#6DAE55"), 16))]; ellipse(cr, 60, 80, 44, 60, H("#E2553F"), lw=10); cr.new_path(); cr.arc(10, 40, 90, .5, 2.4); cr.set_line_width(46); cr.set_source_rgb(*B.LINHA); cr.stroke_preserve(); cr.set_line_width(26); cr.set_source_rgb(*H("#F7D23E")); cr.stroke()
    else: poly(cr, [(-90, 110), (-140, -40), (-30, 20), (0, 110)], H("#8FC7E8"), lw=10); circ(cr, -92, 0, 9, B.LINHA, stroke=False); circ(cr, 50, 70, 54, H("#7DB957"), lw=10); circ(cr, 96, 96, 40, H("#F2A03D"), lw=10)
    poly(cr, [(-130, 100), (130, 100), (108, 330), (-108, 330)], H("#F7EFD9"), lw=12); [linha(cr, [(-124 + 6 * i, 130 + 50 * i), (124 - 6 * i, 130 + 50 * i)], H(("#E2553F", "#4FA3E3")[i % 2]), 15) for i in range(4)]; cr.restore()


def roupa76(cr, x, y, s=1.0, t=0.0):
    """bacia de roupa na cabeca. (x, y) = fundo da bacia."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [ellipse(cr, *q, H(c), lw=11) for q, c in (((-110, -150, 100, 70), "#E2553F"), ((90, -160, 110, 76), "#F7C948"), ((-20, -210, 110, 70), "#8E7CC9"), ((0, -140, 130, 60), "#7CC98A"))]; w = 12 * sen(t * 6); poly(cr, [(150, -140), (230, -120), (250 + w, 40), (180 + w, 30)], (1, 1, 1), lw=10); poly(cr, [(-150, -130), (-226, -110), (-240 + w, 20), (-190 + w, 30), (-180 + w, -20)], H("#F2A0B8"), lw=10); poly(cr, [(-210, -110), (210, -110), (150, 0), (-150, 0)], H("#5FA6DE"), lw=13); rrect(cr, -232, -128, 464, 40, 18, cla(H("#5FA6DE"), .25), lw=12); cr.restore()


def casa_costas76(cr, x, y, s=1.0, t=0.0, quem=None, luz=0.0, rot=0.0):
    """a casa inteira, arrancada do chao, com terra e raiz embaixo. (x, y) = meio de baixo. quem = f(cr) na janela, (0, 0) no peitoril."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-420, -60); [cr.line_to(-420 + i * 70, (26 if i % 2 else -10) + 10 * sorte(i)) for i in range(13)]; cr.line_to(420, -60); cr.close_path(); B.fill_stroke(cr, H("#8A5A3A"), lw=13); [linha(cr, [(q, 0), (q + 14 * sen(t * 3 + q), 60 + 24 * sorte(q))], H("#5A3A28"), 9) for q in (-330, -190, 120, 300)]; rrect(cr, -430, -92, 860, 48, 14, H("#7DC05E"), lw=12); [linha(cr, [(q, -90), (q + 8, -122)], H("#5A9E44"), 8) for q in range(-400, 420, 60)]
    rrect(cr, 210, -790, 80, 170, 6, H("#C96F54"), lw=12); vapor(250, -800, 0, 3, 60, 220, 22)(cr, t, 9); rrect(cr, -360, -500, 720, 420, 8, H("#F7D36B"), lw=15); poly(cr, [(-430, -486), (-260, -720), (260, -720), (430, -486)], H("#E2553F"), lw=15); [linha(cr, [(-400 + q * 46, -540 - q * 62), (400 - q * 46, -540 - q * 62)], H("#C23F30"), 9) for q in range(3)]; linha(cr, [(-210, -720), (-210, -860)], B.LINHA, 12); [linha(cr, [(-270, -850 + q * 34), (-150, -850 + q * 34)], B.LINHA, 9) for q in range(3)]
    rrect(cr, -280, -420, 280, 230, 10, (1, 1, 1), lw=12); rrect(cr, -260, -400, 240, 190, 6, H("#9FD8F0"), lw=10); cr.save(); cr.rectangle(-256, -396, 232, 182); cr.clip(); quem and (cr.save(), cr.translate(-140, -210), quem(cr), cr.restore()); cr.restore(); rrect(cr, -300, -206, 320, 34, 8, (1, 1, 1), lw=11); rrect(cr, 100, -380, 170, 290, 8, H("#3FA796"), lw=13); circ(cr, 240, -230, 13, H("#F7C948"), lw=7); rrect(cr, 100, -440, 90, 44, 8, H("#2F6FB8"), lw=8); texto(cr, "27", 145, -406, 38, (1, 1, 1)); [(linha(cr, [(q, -500), (q, -70)], B.LINHA, 46), linha(cr, [(q, -500), (q, -70)], H("#C8553D"), 28), rrect(cr, q - 30, -330, 60, 50, 8, H("#F7C948"), lw=9)) for q in (-332, 60)]; cr.restore()


def correia76(cr, v, t, d, cor="#8A5238"):
    """tira de couro atravessada no peito, que nem de violao (desenhar DEPOIS do boneco)."""
    x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; ad = v.L["adulto"]; y += (610 if ad else 465) * s; a, b = (450, 270) if ad else (322, 186); [linha(cr, [(x - 70 * s, y - a * s), (x + 74 * s, y - b * s)], k, w * s) for k, w in ((B.LINHA, 42), (H(cor), 24))]; [circ(cr, x + (-70 + 144 * u) * s, y - (a + (b - a) * u) * s, 5 * s, H("#F7C948"), stroke=False) for u in (.25, .5, .75)]


def palheta76(cr, x, y, s=1.0, rot=0.0, cor="#E2553F"):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-60, -50); cr.curve_to(-30, -76, 30, -76, 60, -50); cr.curve_to(74, -20, 20, 60, 0, 70); cr.curve_to(-20, 60, -74, -20, -60, -50); cr.close_path(); B.fill_stroke(cr, H(cor), lw=11); linha(cr, [(-34, -40), (-10, -50)], (1, 1, 1), 9); cr.restore()
