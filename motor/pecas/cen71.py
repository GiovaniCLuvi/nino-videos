"""Cenarios e objetos feitos SO para 'O filho que brilha' (N71): quarto dos dois irmaos de noite, janelas acesas de crianca, cozinha da vo com farinha, cama dos cinco filhos, termometro.
Luz do episodio: verde-limao de estrelinha que brilha no escuro. Cenario = f(cr, t, d), tela inteira com folga de 300 px pros lados."""
from palco import *
import cen70 as S70, cen61 as S, cen67 as S67, cen68 as S68
from cen70 import ceu_, faixa, janela, porta, casa, arvore
from cen61 import papel, tabuas, rodape, quadro, meia, lapis
from cen68 import letrao
from cen69 import escuro
from cen69 import clarao, estrelas69, mix, panela
H = hexc; NEON = "#EEFF9A"; val = lambda q, t: q(t) if callable(q) else q
hx = lambda c: c if isinstance(c, str) else "#%02X%02X%02X" % tuple(int(round(255 * min(1, max(0, q)))) for q in c[:3])


# ================================================================ a luz que sai da crianca
def halo(cr, x, y, r, k=1.0, cor=NEON):
    if k <= .01: return
    c = H(cor); g = cairo.RadialGradient(x, y, 0, x, y, r); [g.add_color_stop_rgba(a, *c, b * k) for a, b in ((0, .95), (.22, .62), (.5, .26), (.78, .08), (1, 0))]; cr.set_source(g); cr.paint()


_VOLTA = [(q * math.cos(i * .6283 + q), q * sen(i * .6283 + q)) for q, n in ((26, 10), (12, 10)) for i in range(n)]
def _lavar(cr, p, q, cor, tinta, caixa=None, k=1.0):
    """p = desenho pronto; pinta um contorno de luz colado nele, o desenho, e um banho leve por cima."""
    c = H(cor)
    if q > .01:
        cr.save(); caixa and (cr.new_path(), cr.rectangle(*caixa), cr.clip())
        for i, (dx, dy) in enumerate(_VOLTA): cr.save(); cr.translate(dx * k, dy * k); cr.set_source_rgba(*c, (.16 if i < 10 else .60) * q); cr.mask(p); cr.restore()
        cr.restore()
    cr.set_source(p); cr.paint()
    if q > .01: cr.save(); cr.set_operator(cairo.OPERATOR_SCREEN); cr.set_source_rgba(*c, tinta * q); cr.mask(p); cr.restore()


def brilha(v, k=1.0, r=620, tinta=.20, cor=NEON, dy=None, raios=False):
    """o boneco aceso: clarao atras, contorno de neon e o corpo com um banho de luz. v = V(...); k = 0..1 ou f(t)."""
    def f(cr, t, d):
        q = val(k, t); x, y = v.pos(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; yy = y - ((400 if v.L["adulto"] else 320) if dy is None else dy) * s; m = 1 + .035 * sen(t * 6)
        if q > .01:
            halo(cr, x, yy, r * m, q, cor)
            if raios: [(cr.new_path(), cr.move_to(x, yy), cr.line_to(x + r * 1.5 * math.cos(a), yy + r * 1.5 * sen(a)), cr.line_to(x + r * 1.5 * math.cos(a + .13), yy + r * 1.5 * sen(a + .13)), cr.close_path(), cr.set_source_rgba(*H(cor), .20 * q), cr.fill()) for a in [i * .5236 + t * .35 for i in range(12)]]
        cr.push_group(); v.desenhar(cr, t, d); p = cr.pop_group(); _lavar(cr, p, q, cor, tinta, (x - 330 * s, y - 1000 * s, 660 * s, 1060 * s), min(1.25, max(.4, s)))
    return f


def aceso(des, k=1.0, cor=NEON, tinta=.22):
    """qualquer desenho f(cr, t, d) aceso (mao, pe, cachorro)."""
    def f(cr, t, d): cr.push_group(); des(cr, t, d); p = cr.pop_group(); _lavar(cr, p, val(k, t), cor, tinta)
    return f


def iluminado(des, k=1.0, cor=NEON, tinta=.26):
    """quem so RECEBE a luz: banho sem contorno."""
    def f(cr, t, d):
        q = val(k, t); cr.push_group(); des(cr, t, d); p = cr.pop_group(); cr.set_source(p); cr.paint()
        if q > .01: cr.save(); cr.set_operator(cairo.OPERATOR_SCREEN); cr.set_source_rgba(*H(cor), tinta * q); cr.mask(p); cr.restore()
    return f


def olhos71(cr, x, y, s=1.0, t=0.0, olhar=(0, 0), sem=0.0, triste=0.0, fecha=0.0, cilios=False):
    """so os olhos no breu. triste 0..1 = palpebra caida pros lados de fora."""
    u = (t + sem * 1.3) % 2.1; pk = max(0, 1 - abs(u - .09) / .08) if u < .18 and t > .3 else 0; ab = max(.07, 1 - max(pk, fecha)); ox, oy = olhar[0] + .20 * sen(t * 7.3 + sem), olhar[1] + .14 * sen(t * 5.1 + sem * 2); y += 7 * s * sen(t * 4.2 + sem)          # olho vivo: treme um tiquinho e respira
    for l in (-1, 1):
        cx = x + l * 58 * s; cr.save()
        if triste > .02: yi, ye = y - (50 - 14 * triste) * s, y - (50 - 62 * triste) * s; cr.new_path(); cr.move_to(cx - l * 70 * s, yi); cr.line_to(cx + l * 70 * s, ye); cr.line_to(cx + l * 70 * s, y + 90 * s); cr.line_to(cx - l * 70 * s, y + 90 * s); cr.close_path(); cr.clip()
        cr.save(); cr.translate(cx, y); cr.scale(1, ab); circ(cr, 0, 0, 50 * s, (1, 1, 1), lw=6 * s); cr.restore()
        if ab > .4: circ(cr, cx + ox * 19 * s, y + oy * 19 * s, 24 * s, (.09, .06, .13), stroke=False); circ(cr, cx + ox * 19 * s + 8 * s, y + oy * 19 * s - 9 * s, 8 * s, (1, 1, 1), stroke=False)
        cr.restore()
        if cilios: [linha(cr, [(cx + l * (20 + 14 * i) * s, y - (48 - 12 * i) * s * ab), (cx + l * (32 + 20 * i) * s, y - (68 - 14 * i) * s * ab)], (1, 1, 1), 6 * s) for i in range(3)]


def breu(k=.90, cor=(.045, .05, .15)): return escuro(k, (), cor)


def mariposa(cr, x, y, s, t, sem=0.0):
    a = .35 + .65 * abs(sen(t * 26 + sem)); cr.save(); cr.translate(x, y); cr.rotate(.4 * sen(t * 3 + sem)); cr.scale(s, s)
    for l in (-1, 1): cr.save(); cr.scale(l * a, 1); poly(cr, [(3, -4), (40, -30), (48, -2), (26, 9)], H("#F4E9CF"), lw=4); poly(cr, [(3, 2), (30, 9), (24, 28), (6, 15)], H("#DCCBA6"), lw=4); circ(cr, 34, -12, 5, H("#A8906E"), stroke=False); cr.restore()
    rrect(cr, -4, -12, 8, 28, 4, H("#8A7458"), lw=3.5); [linha(cr, [(0, -11), (l * 8, -23)], B.LINHA, 3) for l in (-1, 1)]; cr.restore()


def mariposas(xy, n=4, rx=250, ry=70, s=1.0):
    """bichinhos de luz rodando em volta de quem brilha: passam por cima da cabeca, nunca na frente do rosto. xy = (x, y) do rosto ou f(t)."""
    def f(cr, t, d):
        x, y = val(xy, t)
        for i in range(n): a = t * (2.3 + .25 * i) + i * 2.1; mariposa(cr, x + rx * (1 + .12 * sen(i * 2.1)) * math.cos(a), y - ry * 2.2 - ry * (1.1 * abs(sen(a)) - .5 + .35 * sen(t * 7 + i)), s * (.8 + .12 * (i % 3)), t, i * 1.3)
    return f


def estrela_(cr, x, y, r, cor="#EEFF9A", rot=0.0, lw=7):
    poly(cr, [(x + r * (1 if i % 2 == 0 else .46) * math.cos(-1.571 + i * .6283 + rot), y + r * (1 if i % 2 == 0 else .46) * sen(-1.571 + i * .6283 + rot)) for i in range(10)], H(cor), lw=lw)


# ================================================================ o quarto dos dois
def _adesivos(cr, t, k=1.0): [(halo(cr, x, y, 46, .55 * k), estrela_(cr, x, y, r, "#DDF08A" if k > .3 else "#C9CFA8", i * .4, 4)) for i, (x, y, r) in enumerate(((120, 190, 20), (300, 120, 26), (470, 230, 16), (760, 130, 24), (930, 230, 18), (1040, 110, 22), (620, 90, 15), (-120, 160, 22), (1200, 220, 20)))]


def quarto71(cr, t, d, dia=False, luz=0.0, lado=0):
    """quarto da Lara e do Nino, de frente: janela no meio, prateleira, tapete. dia = sol entrando; luz = quanto a parede esta clareada."""
    a, b = ("#A9C9F2", "#98BBEA") if dia else ("#252B66", "#2B3273"); papel(cr, a, b, "bola", 1470); tabuas(cr, 1470, "#C08A5E" if dia else "#41345E"); rodape(cr, 1476, "#FFFFFF" if dia else "#5A659E"); _adesivos(cr, t, 0 if dia else 1)
    janela(cr, 390, 420, 300, 400, vidro="#CFEFFB" if dia else "#1D2456", cort="#F2C230" if dia else "#51468C")
    if dia: circ(cr, 560, 540, 46, H("#FFE58A"), stroke=False)
    else: circ(cr, 600, 540, 40, H("#F6F1CF"), stroke=False); circ(cr, 584, 530, 36, H("#1D2456"), stroke=False); [circ(cr, *q, 5, (1, 1, .9), stroke=False) for q in ((450, 520), (500, 640), (620, 690))]
    rrect(cr, 800, 560, 240, 26, 6, H("#A8683C" if dia else "#4C3A62"), lw=9); [rrect(cr, 816 + i * 34, 560 - h, 28, h, 3, H(c) if dia else mix(H(c), H("#2A2E66"), .62), lw=6) for i, (h, c) in enumerate(((96, "#E2553F"), (80, "#4FA3E3"), (104, "#F2C230"), (72, "#7DBB6A")))]; circ(cr, 994, 520, 36, H("#E2553F" if dia else "#7A3E62"), lw=7); linha(cr, [(960, 520), (1028, 520)], (1, 1, 1) if dia else (.6, .6, .75), 8)
    ellipse(cr, 540, 1660, 520, 90, H("#F2879B" if dia else "#593A6C"), lw=10); ellipse(cr, 540, 1660, 410, 64, H("#F7AEBE" if dia else "#69467C"), lw=7)


def cama71(cr, x, y, s=1.0, cor="#F2879B", quem=None, t=0.0, coberta=1.0, noite=False, mad="#C98A4E"):
    """cama vista dos pes, de frente. (x, y) = meio, no chao. quem(cr) = desenha o corpo entre o travesseiro e a coberta (cabeca perto de y - 560*s). coberta 1 = ate o peito."""
    m = (lambda c: mix(H(c), H("#23275E"), .52)) if noite else H; cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -250, -800, 500, 640, 70, m(mad), lw=12); rrect(cr, -206, -756, 412, 300, 46, cla(m(mad), .16), lw=8); circ(cr, -250, -800, 34, m(mad), lw=9); circ(cr, 250, -800, 34, m(mad), lw=9)
    rrect(cr, -240, -470, 480, 330, 40, m("#F7F2FF"), lw=11); rrect(cr, -190, -650, 380, 190, 70, m("#FFFFFF"), lw=11); cr.restore()
    if quem: quem(cr)
    cr.save(); cr.translate(x, y); cr.scale(s, s); yy = -430 * coberta - 60 * (1 - coberta); cr.new_path(); cr.move_to(-262, yy + 20); cr.curve_to(-160, yy - 26, 160, yy - 26, 262, yy + 20); cr.line_to(276, -60); cr.line_to(-276, -60); cr.close_path(); B.fill_stroke(cr, m(cor), lw=12); cr.new_path(); cr.move_to(-262, yy + 20); cr.curve_to(-160, yy - 26, 160, yy - 26, 262, yy + 20); cr.line_to(266, yy + 84); cr.curve_to(160, yy + 40, -160, yy + 40, -266, yy + 84); cr.close_path(); B.fill_stroke(cr, cla(m(cor), .42), lw=10)
    [estrela_(cr, a, b, 24, "#FFFFFF" if not noite else "#B9BCE0", a, 5) for a, b in ((-170, -240), (10, -280), (180, -220), (-80, -140), (110, -130)) if b > yy + 100]; rrect(cr, -290, -110, 580, 92, 22, m(mad), lw=12); [rrect(cr, q, -26, 44, 34, 6, esc(m(mad), .2), lw=8) for q in (-262, 218)]; cr.restore()


def abajur71(cr, x, y, s=1.0, k=0.0, teia=True, cupula=True, t=0.0):
    """abajur aposentado (com teia). (x, y) = base."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); k > 0 and halo(cr, 0, -200, 320, k, "#FFE9A8"); ellipse(cr, 0, -8, 70, 18, H("#C98A4E"), lw=9); rrect(cr, -9, -170, 18, 164, 6, H("#C98A4E"), lw=8); circ(cr, 0, -190, 26, H("#FFF6DC"), lw=7)
    if cupula: poly(cr, [(-60, -290), (60, -290), (112, -150), (-112, -150)], H("#F2A03D"), lw=10); [linha(cr, [(q * .55, -286), (q, -154)], H("#D9862A"), 6) for q in (-60, 0, 60)]
    if teia: [linha(cr, [(-112, -150), (-112 + 90 * math.cos(a), -150 + 90 * sen(a))], (1, 1, 1), 4, .85) for a in (-.1, .35, .8, 1.3)]; [linha(cr, [(-112 + r * math.cos(a), -150 + r * sen(a)) for a in (-.1, .35, .8, 1.3)], (1, 1, 1), 4, .85) for r in (34, 62, 86)]
    cr.restore()


def cupula71(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-60, -140), (60, -140), (112, 0), (-112, 0)], H("#F2A03D"), lw=10); [linha(cr, [(q * .55, -136), (q, -4)], H("#D9862A"), 6) for q in (-60, 0, 60)]; cr.restore()


# ================================================================ a rua de noite, uma janela por crianca
def janelao(cr, x, y, w, h, quem=None, k=0.0, t=0.0, cor="#F4F1EA"):
    """janela grande da casa; quem(cr) aparece dentro com o chao em (x + w/2, y + h + 40). k = brilho que vaza pra rua."""
    k > 0 and halo(cr, x + w / 2, y + h / 2, w * 1.5, .75 * k); rrect(cr, x - 14, y - 14, w + 28, h + 28, 14, H(cor), lw=10); cr.save(); cr.rectangle(x, y, w, h); cr.clip(); ceu_(cr, "#171B45", "#1E2354"); k > 0 and (rrect(cr, x, y, w, h, 0, H("#F3FBA0"), stroke=False, alfa=.80 * k), halo(cr, x + w / 2, y + h * .5, w * .8, k, "#FFFFE0"))
    if quem: quem(cr)
    cr.restore(); cr.new_path(); cr.rectangle(x, y, w, h); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke(); linha(cr, [(x + w / 2, y), (x + w / 2, y + h)], H(cor), 12); rrect(cr, x - 26, y + h + 6, w + 52, 26, 8, H(cor), lw=8)


def rua71(cr, t, d, quem=(None,) * 5, ks=(0,) * 5):
    """fachadas de noite, bem de perto: cinco janelas grandes. quem = 5 f(cr) com o chao em (0, 0); ks = 5 brilhos."""
    ceu_(cr, "#12163C", "#2E3478", 1300); estrelas69(cr, 26, 40, 420); circ(cr, 880, 210, 66, H("#F6F1CF"), stroke=False); circ(cr, 852, 196, 60, H("#141941"), stroke=False)
    for x, w, h, c, te in ((-60, 380, 1000, "#5A3E72", "#3A2A52"), (320, 420, 1130, "#3E5A8E", "#2A3E68"), (740, 420, 960, "#6A4A6A", "#4A2E4A")): rrect(cr, x, 1560 - h, w, h, 4, H(c), lw=11); poly(cr, [(x - 24, 1560 - h), (x + w / 2, 1560 - h - 170), (x + w + 24, 1560 - h)], H(te), lw=11)
    for i, (x, y, w, h) in enumerate(((20, 700, 230, 280), (420, 560, 230, 280), (840, 740, 220, 270), (20, 1120, 230, 290), (840, 1130, 220, 290))):
        def q(cr, i=i, x=x, y=y, w=w, h=h):
            if quem[i]: cr.save(); cr.translate(x + w / 2, y + h + 40); quem[i](cr); cr.restore()
        janelao(cr, x, y, w, h, q, val(ks[i], t), t)
    porta(cr, 455, 1140, 170, 420, "#2E6B6A", num=12) if False else (rrect(cr, 440, 1080, 200, 480, 8, H("#C9C2D6"), lw=10), rrect(cr, 460, 1100, 160, 460, 6, H("#2E6B6A"), lw=9), rrect(cr, 482, 1130, 116, 170, 6, H("#3E8583"), lw=7), circ(cr, 600, 1350, 12, H("#F7C948"), lw=6), rrect(cr, 496, 1012, 88, 58, 10, (1, 1, 1), lw=8), texto(cr, "12", 540, 1056, 50, B.LINHA))
    faixa(cr, 1560, "#4A4A86"); faixa(cr, 1680, "#2E3268"); [rrect(cr, -300 + i * 330, 1840, 180, 18, 4, (1, 1, 1), stroke=False, alfa=.22) for i in range(6)]


def cidade71(k):
    """a cidade apagando quarteirao por quarteirao. k(t) = 0 tudo aceso .. 1 tudo apagado (da esquerda pra direita)."""
    def f(cr, t, d):
        v = val(k, t); ceu_(cr, "#151A46", "#4A3E86", 1500); estrelas69(cr, 30, 40, 640)
        for cam_, (y0, c, n, w) in enumerate(((1180, "#2E3270", 9, 160), (1500, "#23275E", 7, 210))):
            for i in range(n):
                x = -140 + i * w + 30 * cam_; h = 360 + 330 * abs(sen(i * 2.3 + cam_ * 1.7)); rrect(cr, x, y0 - h, w - 14, h + 400, 6, H(c), lw=9); on = v < (x + w) / 1300
                for a in range(int((w - 40) // 44)):
                    for b in range(int(h // 74)):
                        if sen(i * 5.1 + a * 3.3 + b * 7.7) > -.45: rrect(cr, x + 20 + a * 46, y0 - h + 30 + b * 74, 28, 40, 3, H("#FFE28A") if on else H("#171B45"), stroke=False)
        faixa(cr, 1720, "#1B1E4A"); [linha(cr, [(-300, 1240 + 26 * j), (260, 1300 + 26 * j), (820, 1240 + 26 * j), (1400, 1300 + 26 * j)], B.LINHA, 7) for j in range(2)]
    return f


def lampada71(cr, x, y, s=1.0, k=1.0, t=0.0, quebra=False):
    """lampada pendurada no fio; k = brilho."""
    linha(cr, [(x, -300), (x, y - 150 * s)], B.LINHA, 12); k > 0 and halo(cr, x, y, 760 * s, .9 * k, "#FFE9A8"); rrect(cr, x - 46 * s, y - 170 * s, 92 * s, 90 * s, 12, H("#6C7488"), lw=10); circ(cr, x, y, 104 * s, mix(H("#5A5A78"), H("#FFF3B0"), k), lw=13); cr.new_path(); [cr.line_to(x + q * s, y + w * s) for q, w in ((-30, -78), (-34, -10), (-14, 16), (0, -10), (14, 16), (34, -10), (30, -78))]; cr.set_source_rgb(*(H("#F2A03D") if k > .1 else H("#2A2740"))); cr.set_line_width(8 * s); cr.stroke(); ellipse(cr, x - 44 * s, y - 40 * s, 14 * s, 26 * s, (1, 1, 1), stroke=False, alfa=.7)


# ================================================================ a casa do Leo
def sala_leo(cr, t, d, noite=True):
    """sala do Leo: parede laranja, sofa verde, tv velha, vasinho. Na outra ponta, o trono do cachorro."""
    papel(cr, "#7A4A5E" if noite else "#F2B27A", "#86546A" if noite else "#EBA468", "listra", 1470); tabuas(cr, 1470, "#4E3A5A" if noite else "#A8683C"); rodape(cr, 1476, "#9A86A8" if noite else "#FFF6E4"); m = (lambda c: mix(H(c), H("#2A2456"), .45)) if noite else H
    rrect(cr, 90, 480, 230, 280, 10, m("#8A5238"), lw=10); rrect(cr, 116, 506, 178, 228, 6, m("#CFE0F0"), lw=7); poly(cr, [(126, 726), (190, 610), (240, 680), (270, 640), (288, 726)], m("#7DBB6A"), lw=6); circ(cr, 254, 560, 20, m("#F2C230"), lw=5)
    rrect(cr, 760, 900, 260, 200, 20, m("#6E4A3A"), lw=11); rrect(cr, 786, 922, 170, 156, 24, H("#1D1B33"), lw=8); [circ(cr, 988, 950 + 44 * i, 13, m("#F2C230"), lw=5) for i in range(2)]; [linha(cr, [(890, 900), (890 + q, 800)], B.LINHA, 7) for q in (-60, 60)]; rrect(cr, 740, 1100, 300, 380, 8, m("#A8683C"), lw=10); [rrect(cr, 764, 1130 + j * 116, 252, 94, 8, m("#C98A4E"), lw=7) for j in range(3)]


def trono_cao(cr, x, y, s=1.0):
    """almofadao com franja dourada."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -300, -40, 600, 150, 60, H("#C0432F"), lw=13); rrect(cr, -270, -84, 540, 120, 56, H("#E2553F"), lw=12); [(circ(cr, -290 + i * 58, 112, 15, H("#F2C230"), lw=6)) for i in range(11)]; [circ(cr, l * 296, -10, 26, H("#F2C230"), lw=8) for l in (-1, 1)]; cr.restore()


def cone_cao(cr, x, y, s=1.0):
    """colar de veterinario (o cone), atras e na frente da cabeca."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-60, 70); cr.line_to(-170, -96); cr.curve_to(-120, -160, 120, -160, 170, -96); cr.line_to(60, 70); cr.close_path(); cr.set_source_rgba(.86, .95, 1, .62); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke(); cr.new_path(); cr.save(); cr.scale(170, 40); cr.arc(0, -2.4, 1, 0, 6.2832); cr.restore(); cr.set_source_rgba(1, 1, 1, .35); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke(); cr.restore()


# ================================================================ tentei de tudo
def lista71(cr, x, y, s=1.0, rot=0.0, feito=0, x_=0):
    """a lista COMO BRILHAR. feito = quantos itens ja escritos; x_ = quantos riscados."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -400, -440, 820, 860, 14, (.1, .05, .15), stroke=False, alfa=.2); rrect(cr, -410, -450, 820, 860, 14, H("#FFF9E8"), lw=13); [linha(cr, [(-380, -232 + i * 180), (380, -232 + i * 180)], H("#BFD3EA"), 6) for i in range(4)]; texto(cr, "COMO BRILHAR", 0, -300, 100, H("#E2553F")); [rrect(cr, q, -478, 34, 70, 10, H("#AEB8C6"), lw=8) for q in (-240, 200)]
    for i, (w, tm, cx) in enumerate((("TIRAR 10", 92, -56), ("LAVAR O QUINTAL", 66, 62), ("DORMIR CEDO", 84, 30))):
        yy = -110 + i * 180; rrect(cr, -350, yy - 66, 76, 76, 12, (1, 1, 1), lw=9)
        if feito > i: texto(cr, w, cx, yy, tm, B.LINHA)
        if x_ > i: [linha(cr, [(-366, a), (-256, b)], H("#EE4B3E"), 20) for a, b in ((yy - 82, yy + 26), (yy + 26, yy - 82))]
    cr.restore()


def luminaria(cr, x, y, s=1.0, rot=0.0, cor="#4FA3E3", k=1.0):
    """luminaria de mesa apontada; facho pra direita antes de girar."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if k > 0: g = cairo.LinearGradient(60, 0, 760, 0); g.add_color_stop_rgba(0, 1, .95, .65, .75 * k); g.add_color_stop_rgba(1, 1, .95, .65, 0); cr.new_path(); cr.move_to(60, -60); cr.line_to(760, -230); cr.line_to(760, 230); cr.line_to(60, 60); cr.close_path(); cr.set_source(g); cr.fill()
    poly(cr, [(-70, -34), (64, -84), (64, 84), (-70, 34)], H(cor), lw=11); circ(cr, 60, 0, 44, H("#FFF3B0"), lw=8); rrect(cr, -108, -22, 46, 44, 12, H("#6C7488"), lw=9); cr.restore()


def sala_aula71(cr, t, d):
    """sala de aula de frente: lousa verde, letras na parede, mesa da professora."""
    ceu_(cr, "#F7E3B0", "#F2D79A"); [rrect(cr, -300 + i * 118, 110, 106, 120, 10, H(("#E2553F", "#4FA3E3", "#F2C230", "#7DBB6A", "#8E7CC9")[i % 5]), lw=8) for i in range(14)]; [texto(cr, w, -247 + i * 118, 200, 84, (1, 1, 1)) for i, w in enumerate("XYABCDEFGHIJKL")]
    rrect(cr, 60, 330, 960, 640, 16, H("#B5703F"), lw=13); rrect(cr, 94, 364, 892, 572, 8, H("#2F7A5E"), lw=9); [linha(cr, [(150, 440 + j * 90), (150 + 260 + 60 * sen(j), 440 + j * 90)], (1, 1, 1), 9, .5) for j in range(4)]; rrect(cr, 100, 950, 880, 34, 8, H("#C98A4E"), lw=9); [rrect(cr, 300 + i * 90, 938, 56, 16, 5, H(c), lw=5) for i, c in enumerate(("#FFFFFF", "#F2C230", "#F2879B"))]; tabuas(cr, 1400, "#C98A62", 5); rodape(cr, 1404)


def prova71(cr, x, y, s=1.0, rot=0.0, nota="10", k=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -250, -330, 500, 660, 8, (1, 1, 1), lw=12); texto(cr, "PROVA", 10, -240, 84, B.LINHA); [linha(cr, [(-200, -170 + j * 62), (200 - 80 * (j % 3), -170 + j * 62)], H("#B9C4D6"), 9) for j in range(8)]
    if k > .02: cr.save(); cr.translate(70, 60); cr.rotate(-.12); cr.scale(k, k); texto(cr, nota, 0, 90, 300, H("#E2453B")); cr.restore()
    cr.restore()


def quintal71(cr, t, d, limpo=0.0):
    """quintal de casa: muro de tijolo, varal, tanque, cimento. limpo 0..1 = quanto o chao ja brilha."""
    ceu_(cr, "#8FD3F2", "#EAF7EC", 900); nuvens(200, 3)(cr, t, d); circ(cr, 900, 210, 80, H("#FFE58A"), stroke=False); rrect(cr, -320, 640, 1740, 560, 0, H("#D98A5E"), lw=11); [rrect(cr, -320 + j * 150 + 75 * (i % 2), 660 + i * 68, 140, 58, 6, H("#C9744A" if (i + j) % 3 else "#E09A70"), lw=5) for i in range(8) for j in range(13)]; rrect(cr, -330, 610, 1760, 44, 8, H("#F3E3C4"), lw=10)
    linha(cr, [(-60, 520), (400, 590), (860, 560), (1200, 500)], B.LINHA, 8); [(poly(cr, [(x - 60, y), (x + 60, y), (x + 66 + 10 * sen(t * 5 + x), y + 170), (x - 54 + 10 * sen(t * 5 + x), y + 170)], H(c), lw=9), [rrect(cr, x + q, y - 18, 14, 34, 4, H("#F2A03D"), lw=5) for q in (-46, 34)]) for x, y, c in ((150, 556, "#FFFFFF"), (330, 580, "#F2C230"), (640, 578, "#4FA3E3"))]
    rrect(cr, 760, 960, 300, 300, 14, H("#E8E4EE"), lw=11); rrect(cr, 740, 930, 340, 60, 12, H("#F7F4FB"), lw=10); [linha(cr, [(800 + i * 44, 1010), (800 + i * 44, 1210)], H("#CFC8E0"), 8) for i in range(6)]; linha(cr, [(910, 930), (910, 860), (860, 860), (860, 884)], B.LINHA, 28); linha(cr, [(910, 930), (910, 860), (860, 860), (860, 884)], H("#C9CED8"), 15)
    faixa(cr, 1200, "#%02X%02X%02X" % tuple(int(round(q * 255)) for q in mix(H("#A89A8E"), H("#DDEAF2"), limpo))); [linha(cr, [(-320 + i * 260 - 160, 1920), (-320 + i * 260 + 120, 1204)], H("#8E8278") if limpo < .5 else H("#B9CDD9"), 7) for i in range(8)]
    if limpo < 1: [ellipse(cr, 120 + (i * 331) % 960, 1330 + (i * 173) % 420, (70 + 20 * (i % 3)) * (1 - limpo), (24 + 6 * (i % 3)) * (1 - limpo), H("#6E5A48"), stroke=False, alfa=.8) for i in range(9)]


# ================================================================ a cozinha da vo
def cozinha_vo71(cr, t, d):
    """cozinha da vo de dia: azulejo azul e branco, fogao a lenha, prateleira de latas, mesa enfarinhada na frente (tampo em y = 1330)."""
    papel(cr, "#F7E9C8", "#F2DFB4", "flor", 760); [(rrect(cr, -320 + i * 124, 700 + j * 124, 118, 118, 8, (1, 1, 1), lw=5), poly(cr, [(-261 + i * 124, 716 + j * 124), (-219 + i * 124, 759 + j * 124), (-261 + i * 124, 802 + j * 124), (-303 + i * 124, 759 + j * 124)], H("#4FA3E3" if (i + j) % 2 else "#7FBDEB"), lw=4)) for i in range(15) for j in range(7)]
    janela(cr, 380, 250, 330, 370, vidro="#CFEFFB", cort="#E2553F"); circ(cr, 600, 350, 34, H("#FFE58A"), stroke=False); rrect(cr, 40, 470, 270, 24, 6, H("#8A5238"), lw=9); [(rrect(cr, 60 + i * 80, 470 - h, 64, h, 10, H(c), lw=8), ellipse(cr, 92 + i * 80, 470 - h, 32, 9, cla(H(c), .3), lw=6)) for i, (h, c) in enumerate(((120, "#E2553F"), (94, "#3FA3A0"), (74, "#F2C230")))]
    rrect(cr, 780, 820, 420, 640, 14, H("#C9744A"), lw=12); [rrect(cr, 796 + 100 * i + 50 * (j % 2), 1010 + j * 70, 92, 62, 6, H("#D98A5E"), lw=5) for i in range(4) for j in range(6)]; rrect(cr, 750, 780, 480, 60, 10, H("#3A3648"), lw=11); rrect(cr, 860, 1100, 220, 230, 100, H("#2A2030"), lw=10); [poly(cr, [(900 + i * 44, 1330), (920 + i * 44, 1240 - 40 * abs(sen(t * 11 + i * 1.4))), (946 + i * 44, 1330)], H("#F2A03D" if i % 2 else "#E2553F"), lw=6) for i in range(4)]; panela(cr, 900, 782, 1.0, "#3E7FB8", t, 1.0); rrect(cr, 1040, 560, 120, 230, 8, H("#8A8496"), lw=9)
    tabuas(cr, 1460, "#C98A62", 5)


def mesa_farinha(cr, x=540, y=1330, w=900, t=0.0):
    rrect(cr, x - w / 2, y, w, 62, 14, H("#D9A066"), lw=12); [rrect(cr, x + q * (w / 2 - 70), y + 62, 50, 460, 8, H("#B5703F"), lw=10) for q in (-1, .86)]; ellipse(cr, x - 40, y + 16, w * .30, 12, (1, 1, 1), stroke=False, alfa=.95)


def bolo71(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 0, 170, 26, (1, 1, 1), lw=9); rrect(cr, -130, -130, 260, 126, 26, H("#C98A4E"), lw=11); cr.new_path(); cr.move_to(-134, -110); cr.curve_to(-130, -160, 130, -160, 134, -110); cr.curve_to(120, -60, 96, -100, 74, -64); cr.curve_to(50, -30, 30, -96, 0, -66); cr.curve_to(-30, -40, -50, -96, -80, -60); cr.curve_to(-104, -40, -130, -70, -134, -110); cr.close_path(); B.fill_stroke(cr, H("#5A3426"), lw=9); cr.restore()


def album71(cr, x, y, s=1.0, fotos=(None,) * 4, abre=1.0, t=0.0):
    """album de foto aberto. fotos = 4 f(cr) com o chao em (0, 0) numa janelinha 230 x 260."""
    cr.save(); cr.translate(x, y); cr.scale(s * max(.05, abre), s); rrect(cr, -500, -390, 1000, 800, 20, H("#8A3E3E"), lw=14); [rrect(cr, q, -360, 470, 740, 10, H("#F2E3C4"), lw=9) for q in (-476, 6)]; linha(cr, [(0, -360), (0, 380)], esc(H("#F2E3C4"), .3), 14)
    for i, (a, b, r) in enumerate(((-356, -330, -.03), (-356, 30, .03), (126, -330, .04), (126, 30, -.03))):
        cr.save(); cr.translate(a + 115, b + 150); cr.rotate(r); rrect(cr, -130, -150, 260, 320, 6, (1, 1, 1), lw=9); cr.rectangle(-112, -132, 224, 240); cr.clip(); ceu_(cr, ("#E8D2A0", "#D9C9A8", "#DCC79A", "#E3CFA6")[i], "#C9B48A"); cr.translate(0, 100)
        if fotos[i]: fotos[i](cr)
        cr.restore()
    cr.restore()


def quarto_cinco(cr, t, d, luz=0.0):
    """quarto antigo com UMA cama comprida para cinco filhos; parede de madeira, lampiao, santinho."""
    ceu_(cr, "#5A4668", "#4A3858"); [rrect(cr, -320 + i * 130, -300, 122, 1760, 0, H("#6A5072" if i % 2 else "#725878"), lw=5) for i in range(15)]; rrect(cr, 420, 300, 240, 300, 8, H("#3E2E46"), lw=10); rrect(cr, 446, 326, 188, 248, 4, H("#1D2456"), lw=7); circ(cr, 560, 420, 30, H("#F6F1CF"), stroke=False); linha(cr, [(540, 326), (540, 574)], H("#3E2E46"), 10); linha(cr, [(446, 450), (634, 450)], H("#3E2E46"), 10)
    tabuas(cr, 1460, "#4E3A4E", 5); rrect(cr, 40, 420, 150, 190, 8, H("#8A6A3A"), lw=9); rrect(cr, 60, 440, 110, 150, 4, H("#D9C9A8"), lw=6); circ(cr, 115, 500, 26, H("#C98A6A"), lw=6); rrect(cr, 84, 530, 62, 50, 14, H("#7A8AA8"), lw=6)


def cama_cinco(cr, y=1500):
    """a coberta de retalho comprida que cobre os cinco (desenhar depois das cabecas)."""
    for i in range(12):
        for j in range(4): rrect(cr, -120 + i * 112, y - 300 + j * 92, 112, 92, 0, H(("#C0584A", "#E2B04A", "#4E8A8A", "#8A6AA8", "#D98A5E", "#6E8E5A")[(i * 2 + j * 3) % 6]), lw=6)
    rrect(cr, -140, y - 330, 1360, 54, 24, H("#F2E3C4"), lw=11); rrect(cr, -160, y + 60, 1400, 70, 10, H("#6E4A3A"), lw=11)


# ================================================================ febre
def termometro71(cr, x, y, s=1.0, temp=36.5, rot=0.0, t=0.0, estoura=0.0):
    """termometro gigante em pe; 35 a 41 graus. (x, y) = bulbo."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); q = min(1, max(0, (temp - 35) / 5.6)); quente = temp >= 38; quente and halo(cr, 0, -300, 620, .5, "#FF8A5A"); rrect(cr, -74, -960, 148, 960, 74, H("#F4F7FA"), lw=14); circ(cr, 0, 40, 122, H("#F4F7FA"), lw=14); rrect(cr, -26, -900, 52, 900, 26, H("#DDE3EE"), lw=8); h = 40 + 840 * q; rrect(cr, -26, -h, 52, h + 30, 24, H("#E2453B"), stroke=False); circ(cr, 0, 40, 92, H("#E2453B"), lw=9); ellipse(cr, -34, 10, 18, 30, (1, 1, 1), stroke=False, alfa=.7)
    for i in range(6): yy = -40 - 150 * i; linha(cr, [(74, yy), (118, yy)], B.LINHA, 10); texto(cr, str(35 + i), 178, yy + 24, 74, H("#E2453B") if 35 + i >= 38 else B.LINHA, contorno=(1, 1, 1), lw=14)
    cr.restore()


def ovo71(cr, x, y, s=1.0, t=0.0): cr.save(); cr.translate(x, y); cr.scale(s, s); B._bolhas(cr, [(-70, 8, 34), (-30, 14, 40), (20, 12, 42), (66, 6, 34), (0, -6, 40)], (1, 1, 1)); ellipse(cr, 0, -14, 34, 24, H("#F7B32B"), lw=8); ellipse(cr, -10, -22, 9, 6, (1, 1, 1), stroke=False); [circ(cr, -90 + i * 45, 20 - 46 * ((t * 2.2 + i * .23) % 1), 6, (1, 1, 1), lw=4) for i in range(5)]; cr.restore()


def radio71(cr, x, y, s=1.0, hora="3:00", t=0.0):
    """radio-relogio com numero vermelho."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -290, -170, 580, 300, 44, H("#3A3648"), lw=14); rrect(cr, -250, -134, 500, 200, 20, H("#150F20"), lw=8); halo(cr, 0, -30, 260, .35, "#FF5A4A"); texto(cr, hora, 0, 34, 190, H("#FF5A4A")); [rrect(cr, -230 + i * 98, 84, 70, 22, 8, H("#6C7488"), lw=6) for i in range(5)]; [rrect(cr, q, 124, 60, 24, 6, H("#23202E"), lw=8) for q in (-230, 170)]; cr.restore()


def bacia71(cr, x, y, s=1.0): cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-130, -60), (130, -60), (96, 40), (-96, 40)], H("#4FA3E3"), lw=11); ellipse(cr, 0, -60, 130, 26, H("#BFE6F7"), lw=9); rrect(cr, 40, -90, 70, 90, 12, (1, 1, 1), lw=8); cr.restore()


def cabideiro(cr, x, y, s=1.0, luz=0.0, t=0.0):
    """o monstro do quarto: na luz, e so o cabideiro com casaco e chapeu."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = (lambda q: mix(H("#0E1030"), H(q), luz)); linha(cr, [(0, 0), (0, -820)], B.LINHA, 40); linha(cr, [(0, 0), (0, -820)], c("#A8683C"), 22); [linha(cr, [(0, -10), (l * 120, 20)], B.LINHA, 34) for l in (-1, 1)]; [linha(cr, [(0, -10), (l * 120, 20)], c("#A8683C"), 18) for l in (-1, 1)]
    poly(cr, [(-120, -690), (120, -690), (250, -330), (190, -300), (130, -470), (160, -110), (-160, -110), (-130, -470), (-190, -300), (-250, -330)], c("#6E5A8A"), lw=13); [circ(cr, 0, -600 + i * 120, 14, c("#F2C230"), lw=6) for i in range(4)]; ellipse(cr, 0, -770, 190, 34, c("#3A3648"), lw=12); rrect(cr, -110, -900, 220, 140, 40, c("#3A3648"), lw=12)
    if luz < .5: [(ellipse(cr, l * 52, -720 + 40, 34, 22, H("#FF6A4A"), lw=7), circ(cr, l * 52, -680, 9, B.LINHA, stroke=False)) for l in (-1, 1)]; poly(cr, [(-80 + i * 20, -610 + (26 if i % 2 else 0)) for i in range(9)] + [(80, -580), (-80, -580)], (1, 1, 1), lw=6)
    cr.restore()


def podio71(cr, x, y, s=1.0, k=0.0):
    """podio que desce ate ficar tudo da mesma altura. k = 0 podio .. 1 plano."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [(rrect(cr, q - 150, -h, 300, h + 40, 10, H(c), lw=13), texto(cr, n if k < .5 else "=", q, -h / 2 + 50, 150, (1, 1, 1), contorno=B.LINHA, lw=20)) for q, h0, c, n in ((-300, 210, "#4FA3E3", "2"), (300, 150, "#F2879B", "3"), (0, 340, "#F2C230", "1")) for h in (h0 + (190 - h0) * k,)]; cr.restore()


def corredor71(abre=0.0, cor_porta="#7A5AA8", dentro=None):
    """corredor escuro da casa; a ultima porta entreaberta vaza luz. abre = 0..1 ou f(t); dentro(cr, t, d) = o que tem la (chao em y = 1330)."""
    def f(cr, t, d):
        k = val(abre, t); ceu_(cr, "#1D1F4E", "#23265A"); poly(cr, [(-320, -300), (320, 480), (320, 1360), (-320, 2300)], H("#2E3270"), lw=11); poly(cr, [(1400, -300), (760, 480), (760, 1360), (1400, 2300)], H("#2A2E68"), lw=11); poly(cr, [(-320, 2300), (320, 1360), (760, 1360), (1400, 2300)], H("#3A2E52"), lw=11); rrect(cr, 320, 480, 440, 880, 0, H("#343880"), lw=11)
        for l, x0, x1 in ((-1, -120, 60), (1, 1200, 1020)): poly(cr, [(x0, 240), (x1, 420), (x1, 1560), (x0, 1960)], H("#4A3E78"), lw=11); circ(cr, x1 - l * -30, 1000, 15, H("#C9A84A"), lw=6)
        halo(cr, 540, 960, 900, .30 + .55 * k); rrect(cr, 388, 560, 304, 800, 6, H(NEON), lw=11); cr.save(); cr.rectangle(394, 566, 292, 790); cr.clip(); halo(cr, 540, 1000, 420, 1)
        if dentro and k > .05: dentro(cr, t, d)
        cr.restore(); w = 292 * (1 - .84 * k); rrect(cr, 394, 566, w, 790, 4, H(cor_porta), lw=10); [rrect(cr, 394 + w * .16, y, w * .68, 280, 8, cla(H(cor_porta), .12), lw=7) for y in (610, 960)]; circ(cr, 394 + w * .86, 970, 13, H("#F7C948"), lw=6); poly(cr, [(394 + w, 1356), (686, 1356), (900 + 300 * k, 1920), (394 + w - 60, 1920)], H(NEON), stroke=False, alfa=.42)
    return f


def album_kid(L, s=.36, ex="riso", sem=1.0, **k): return lambda cr: V(L, 0, 0, s, P(be=20, bd=20, expr=ex, **k), sem=sem, anda=False, sombra=False, idle=.1).desenhar(cr, .5, 1)


# ================================================================ gente na cama, vista dos pes
def na_cama(L, x, y, s, pose, c=1.0, **k):
    """boneco deitado de barriga pra cima na cama71 (x, y, s). a cabeca cai no meio do travesseiro. c = tamanho da pessoa (1 = crianca de sempre)."""
    a = L["adulto"]; z = s * c * (.92 if a else 1.0); k = dict(dict(sem=2.0, anda=False, sombra=False, idle=.3), **k); return V(L, x, y - 545 * s + (610 if a else 465) * z, z, pose, **k)


def leito(v, x, y, s=1.0, cor="#F2879B", k=0.0, r=620, noite=True, coberta=1.0, maos=True, sobre=None, dy=0.0):
    """cama com o boneco v dentro. k = brilho dele (0..1 ou f(t)); coberta 1 = ate o peito, 0 = mais baixa; maos = segura a beirada da coberta."""
    b = brilha(v, k, r, dy=dy or (610 if v.L["adulto"] else 465))
    def f(cr, t, d):
        q = val(k, t); cb = val(coberta, t); nt = noite and q < .5; cama71(cr, x, y, s, cor, lambda cr: b(cr, t, d), t, cb, noite); q > .01 and (cr.save(), cr.new_path(), cr.rectangle(x - 300 * s, y - (404 * cb + 60 * (1 - cb)) * s, 600 * s, 700 * s), cr.clip(), halo(cr, x, y - 470 * s, 560 * s, .42 * q), cr.restore())
        if maos: yy = y - (430 * cb + 60 * (1 - cb)) * s; pl = v.L["pele"]; pl = mix(pl, H(NEON), .42 * q) if q > .02 else (mix(pl, H("#2A2E66"), .25) if nt else pl); [(rrect(cr, x + l * 118 * s - 34 * s, yy - 26 * s, 68 * s, 64 * s, 30 * s, pl, lw=9 * s), [linha(cr, [(x + (l * 118 + i * 17) * s, yy + 12 * s), (x + (l * 118 + i * 17) * s, yy + 32 * s)], esc(pl, .3), 5 * s) for i in (-.5, .5)]) for l in (-1, 1)]
        if sobre: sobre(cr, t, d)
    return f


def olhos_de(cr, v, t, d, **k):
    """os olhos de um boneco que esta no breu, no lugar certo."""
    x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; olhos71(cr, x, y + 4 * s, s * .94, t, **k)


def oculos_sol(cr, v, t, d, dy=0.0):
    x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; w = 1.0 if v.L["adulto"] else 1.05; y += 12 * s + dy; linha(cr, [(x - 118 * s * w, y - 14 * s), (x + 118 * s * w, y - 14 * s)], B.LINHA, 13 * s)
    for l in (-1, 1): rrect(cr, x + (l * 56 - 46) * s * w, y - 34 * s, 92 * s * w, 66 * s, 24 * s, H("#23202E"), lw=8); linha(cr, [(x + (l * 56 - 20) * s, y - 18 * s), (x + (l * 56 + 4) * s, y - 18 * s)], (1, 1, 1), 8 * s, .75)


def travesseiro(cr, x, y, s=1.0, rot=0.0, noite=False):
    c = mix(H("#FFFFFF"), H("#2A2E66"), .35) if noite else (1, 1, 1); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-190, -96); cr.curve_to(-90, -126, 90, -126, 190, -96); cr.curve_to(216, -40, 216, 40, 190, 96); cr.curve_to(90, 126, -90, 126, -190, 96); cr.curve_to(-216, 40, -216, -40, -190, -96); cr.close_path(); B.fill_stroke(cr, c, lw=11); [linha(cr, [(l * 188, q * 92), (l * 150, q * 66)], esc(c, .22), 7) for l in (-1, 1) for q in (-1, 1)]; cr.restore()


def livro_aberto(cr, x, y, s=1.0, vira=0.0, cor="#E2553F"):
    """livro aberto de frente pra quem le: a gente ve a capa. vira 0..1 = folha passando."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [poly(cr, [(0, -120), (l * 190, -150), (l * 190, 110), (0, 140)], H(cor), lw=11) for l in (-1, 1)]; rrect(cr, -14, -126, 28, 268, 8, esc(H(cor), .2), lw=8); estrela_(cr, 98, -20, 54, "#F2C230"); [linha(cr, [(-150, q), (-50, q + 14)], (1, 1, 1), 12, .9) for q in (-60, -20, 20)]
    if 0 < vira < 1: w = 190 * math.cos(vira * 3.14); poly(cr, [(0, -130), (w, -160 - 60 * sen(vira * 3.14)), (w, 60 - 60 * sen(vira * 3.14)), (0, 60)], (1, 1, 1), lw=8)
    cr.restore()


def febrometro(cr, x, y, s=1.0, rot=-.5):
    """termometro pequeno na boca; (x, y) = ponta."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, 0, -13, 150, 26, 13, (1, 1, 1), lw=8); rrect(cr, 20, -5, 96, 10, 5, H("#E2453B"), stroke=False); circ(cr, 0, 0, 13, H("#AEB8C6"), lw=6); cr.restore()


def paninho(cr, v, t, d, cor="#BFE6F7", dy=0.0):
    """pano molhado na testa."""
    x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; cr.save(); cr.translate(x, y - 74 * s + dy); cr.scale(s, s); rrect(cr, -84, -30, 168, 60, 14, H(cor), lw=9); [linha(cr, [(q, -22), (q, 22)], (1, 1, 1), 7) for q in (-50, 50)]; cr.restore()


def cadeira_mad(cr, x, y, s=1.0, cor="#A8683C", noite=True):
    c = mix(H(cor), H("#2A2E66"), .35) if noite else H(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); [rrect(cr, l * 130 - 17, -720, 34, 720, 10, c, lw=10) for l in (-1, 1)]; [rrect(cr, -130, q, 260, 46, 12, cla(c, .1), lw=9) for q in (-690, -600, -510)]; rrect(cr, -160, -330, 320, 50, 14, cla(c, .14), lw=10); [rrect(cr, l * 130 - 20, -284, 40, 290, 8, c, lw=10) for l in (-1, 1)]; cr.restore()


def vagalume(cr, x, y, s, t, k=1.0):
    halo(cr, x, y, 200 * s, .95 * k); a = .4 + .6 * abs(sen(t * 40)); cr.save(); cr.translate(x, y); cr.scale(s, s); [(cr.save(), cr.scale(l * a, 1), ellipse(cr, 26, -22, 24, 12, (1, 1, 1), lw=4, alfa=.85), cr.restore()) for l in (-1, 1)]; ellipse(cr, 0, 14, 15, 20, H(NEON), lw=5); circ(cr, 0, -10, 13, H("#3A3040"), lw=5); [circ(cr, l * 5, -12, 4, (1, 1, 1), stroke=False) for l in (-1, 1)]; cr.restore()


def dedos_cruzados(cr, x, y, s=1.0, pele=None, manga=None, rot=0.0, t=0.0):
    """mao fechada nas costas com o indicador e o medio cruzados. (x, y) = punho; dedos pra cima."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); B._tubo(cr, [(0, 760), (0, 90)], 150, pele); B._tubo(cr, [(0, 760), (0, 250)], 214, manga, brilho=.2); rrect(cr, -116, 196, 232, 62, 24, cla(manga, .14), lw=9); w = .04 * sen(t * 16)
    B._tubo(cr, [(-34, -60), (52 + 30 * w, -330)], 70, pele); B._tubo(cr, [(44, -60), (-46 - 30 * w, -326)], 70, pele); rrect(cr, -126, -92, 252, 216, 78, pele, lw=11); [rrect(cr, -4 + i * 66, -88, 64, 118, 30, pele, lw=9) for i in (0, 1)]; B._tubo(cr, [(-104, 30), (28, 6)], 62, pele); cr.restore()


def cao71(cr, x, y, s, t, k=1.0, vira=1, cone=False, **q):
    """o cachorro do Leo, sentado, com a patinha enfaixada; aceso por k."""
    from elenco import cachorro
    k > .01 and halo(cr, x, y - 170 * s, 620 * s, k)
    def des(cr, t, d):
        cachorro(cr, x, y, s, t, sentado=True, vira=vira, **q); cr.save(); cr.translate(x, y); cr.scale(s * vira, s); rrect(cr, 72, -66, 62, 62, 20, (1, 1, 1), lw=8); [linha(cr, [(76, -52 + i * 18), (130, -46 + i * 18)], H("#C9CEDC"), 5) for i in range(3)]; linha(cr, [(94, -34), (112, -34)], H("#E2453B"), 8); linha(cr, [(103, -43), (103, -25)], H("#E2453B"), 8); cr.restore()
    aceso(des, k, tinta=.34)(cr, t, 1)


def fresta71(cr, k, x=540, y=820, w=480, h=500): w, h = w * k, h * k; cr.new_path(); cr.move_to(x - w, y); cr.curve_to(x - w * .9, y - h * 1.1, x + w * .9, y - h * 1.1, x + w, y); cr.curve_to(x + w * .8, y + h * .74, x - w * .8, y + h * .74, x - w, y); cr.close_path()
def ventre_coberta(cr, t, abre=1.0, cor="#4FA3E3"):
    """por dentro da coberta azul de estrelinha: pano escuro, dobras saindo da fresta de luz. abre 0..1 = tamanho da fresta."""
    k = .22 + .30 * abre; c = mix(H("#0B1030"), H(cor), k); ceu_(cr, hx(c), hx(esc(c, .45)))
    for i in range(16): a = i * .3927 + .18; w = .05 + .02 * (i % 3); poly(cr, [(540 + 420 * math.cos(a), 820 + 400 * sen(a)), (540 + 1500 * math.cos(a - w), 820 + 1500 * sen(a - w)), (540 + 1500 * math.cos(a + w), 820 + 1500 * sen(a + w))], esc(c, .28), stroke=False)
    [estrela_(cr, x, y, 34, "#%02X%02X%02X" % tuple(int(255 * q) for q in cla(c, .30)), x, 0.01) for x, y in ((90, 260), (980, 300), (130, 1400), (960, 1500), (520, 1640), (330, 110), (760, 90), (70, 820), (1015, 900))]
    if abre > .02: fresta71(cr, abre); B.fill_stroke(cr, H("#FFF3C9"), lw=16)


def rosto_breu(cr, x, y, s, t, feliz=1.0, sem=0.0, olhar=(0, 0)):
    """no breu: so os olhos fechadinhos de alegria e o sorriso."""
    for l in (-1, 1): cr.new_path(); cr.arc(x + l * 58 * s, y + 12 * s, 40 * s, 3.5, 5.92); cr.set_source_rgb(1, 1, 1); cr.set_line_width(17 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    a = .8 + .2 * abs(sen(t * 9 + sem)); cr.new_path(); cr.arc(x, y + 58 * s, 62 * s, .08, 3.06); cr.close_path(); cr.set_source_rgb(1, 1, 1); cr.fill(); [linha(cr, [(x + i * 22 * s, y + 60 * s), (x + i * 22 * s, y + (116 - 8 * abs(i)) * s)], (.75, .78, .9), 4 * s) for i in (-1, 0, 1)]


def raios_luz(x, y, k=1.0, cor=NEON, n=12, r=1700, larg=.13, gira=.5):
    """fachos girando que saem de um ponto (atras de quem brilha)."""
    def f(cr, t, d):
        q = val(k, t); X_, Y_ = val(x, t), val(y, t)
        if q > .01: [(cr.new_path(), cr.move_to(X_, Y_), cr.line_to(X_ + r * math.cos(a), Y_ + r * sen(a)), cr.line_to(X_ + r * math.cos(a + larg), Y_ + r * sen(a + larg)), cr.close_path(), cr.set_source_rgba(*H(cor), .26 * q), cr.fill()) for a in [i * 6.2832 / n + t * gira for i in range(n)]]
    return f


# ================================================================ segunda metade
def massa(cr, x, y, s=1.0, am=0.0): ellipse(cr, x, y - 40 * s * (1 - am * .45), (150 + 46 * am) * s, (62 - 26 * am) * s, H("#F6E3BE"), lw=11); ellipse(cr, x - 46 * s, y - 62 * s * (1 - am * .4), 40 * s, 10 * s, (1, 1, 1), stroke=False, alfa=.7)


def foto71(cr, x, y, s, rot, quem, k=0.0, t=0.0):
    """foto antiga na mao: o pai quando era crianca. k = o quanto a gente imagina ele brilhando."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -210, -250, 420, 520, 8, (1, 1, 1), lw=12); cr.save(); cr.rectangle(-180, -222, 360, 390); cr.clip(); ceu_(cr, "#EBD7A8", "#D2B680", 300); rrect(cr, -200, 90, 400, 200, 0, H("#B99A62"), lw=7); halo(cr, 0, -40, 300, k); quem(cr); cr.restore(); [rrect(cr, q, -280, 120, 44, 4, H("#F2D37A"), lw=6) for q in (-60,)]; texto(cr, "PAI", 60, 250, 74, B.LINHA); cr.restore()


def bebe_colo(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(-.3 + .06 * sen(t * 8)); cr.scale(s, s); rrect(cr, -70, -40, 200, 116, 56, H("#CFE0F0"), lw=10); circ(cr, -64, 0, 56, H("#E9B48C"), lw=9); [circ(cr, -64 + l * 20, -6, 7, B.LINHA, stroke=False) for l in (-1, 1)]; circ(cr, -64, 20, 14, H("#F2647A"), lw=5); cr.new_path(); cr.arc(-64, -54, 16, 1.2, 5.2); cr.set_source_rgb(*H("#5A3A2C")); cr.set_line_width(7); cr.stroke(); cr.restore()


def quintal_antigo(cr, t, d):
    """quintal de antigamente: casa de madeira, cerca, arvore, galinha."""
    ceu_(cr, "#F2DDB0", "#E8C98C", 1300); circ(cr, 190, 300, 90, H("#FFF1C4"), stroke=False); rrect(cr, 380, 560, 900, 900, 0, H("#B98A5A"), lw=11); [linha(cr, [(380, 640 + i * 90), (1280, 640 + i * 90)], H("#9A6E42"), 7) for i in range(10)]; poly(cr, [(320, 570), (480, 330), (1300, 330), (1300, 570)], H("#8A4E3A"), lw=11); janela(cr, 640, 700, 260, 280, vidro="#F7E6B8", cort="#C9704A"); arvore(cr, 90, 1460, 1.3) if True else 0; faixa(cr, 1440, "#C9A25E"); [ellipse(cr, 120 + (i * 291) % 1000, 1560 + (i * 137) % 260, 40, 9, H("#B08A4A"), stroke=False) for i in range(9)]


def raio71(cr, x, y, s=1.0): poly(cr, [(x, y), (x + 60 * s, y), (x + 20 * s, y + 90 * s), (x + 74 * s, y + 90 * s), (x - 30 * s, y + 240 * s), (x + 6 * s, y + 130 * s), (x - 44 * s, y + 130 * s)], H("#FFF3A0"), lw=8)


def urso71(cr, x, y, s=1.0, rot=0.0):
    c = H("#B5794A"); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [circ(cr, l * 52, -128, 28, c, lw=9) for l in (-1, 1)]; [ellipse(cr, l * 62, 60, 30, 40, c, lw=9) for l in (-1, 1)]; ellipse(cr, 0, 20, 72, 78, c, lw=10); [ellipse(cr, l * 78, -6, 24, 40, c, lw=9) for l in (-1, 1)]; circ(cr, 0, -76, 70, c, lw=10); ellipse(cr, 0, -56, 34, 26, cla(c, .4), lw=7); [circ(cr, l * 26, -90, 8, B.LINHA, stroke=False) for l in (-1, 1)]; ellipse(cr, 0, -66, 12, 8, B.LINHA, stroke=False); cr.restore()


def casa_dias(cr, fase, luz, feitos):
    """a casa 12 com o sol e a lua dando a volta. fase = voltas; luz = forca do brilho na janela; feitos = dias ja riscados."""
    k = .5 + .5 * math.cos(fase * 6.2832); c = lambda dia, noite: mix(H(noite), H(dia), k); ceu_(cr, hx(c("#8FD3F2", "#12163C")), hx(c("#EAF7EC", "#2E3478")), 1400); k < .4 and estrelas69(cr, 24, 330, 760)
    for q, ang in ((1, 0), (0, math.pi)):
        a = fase * 6.2832 + ang; x, y = 540 + 560 * sen(a), 1160 - 640 * math.cos(a)
        if y < 1300: circ(cr, x, y, 92, H("#FFD65A") if q else H("#F6F1CF"), lw=0.01 + 9 * q); q or circ(cr, x - 34, y - 18, 78, c("#8FD3F2", "#1A1F4E"), stroke=False)
    rrect(cr, 250, 760, 580, 800, 4, c("#7FB0E0", "#3E5A8E"), lw=12); poly(cr, [(200, 770), (540, 500), (880, 770)], c("#C0583E", "#5A3048"), lw=12); vid = H("#BFE6F7") if k > .5 else H("#171B45"); rrect(cr, 396, 850, 288, 280, 12, H("#F4F1EA"), lw=11); rrect(cr, 420, 874, 240, 232, 4, vid, lw=8)
    n = (1 - k) * luz; n > .05 and (rrect(cr, 424, 878, 232, 224, 2, H("#F3FBA0"), stroke=False, alfa=min(1, n * 1.2)), halo(cr, 540, 990, 620, n)); linha(cr, [(540, 874), (540, 1106)], H("#F4F1EA"), 13); linha(cr, [(420, 990), (660, 990)], H("#F4F1EA"), 13); rrect(cr, 440, 1210, 200, 350, 8, c("#2E8B7A", "#1F4F52"), lw=11); rrect(cr, 496, 1150, 88, 54, 8, (1, 1, 1), lw=8); texto(cr, "12", 540, 1192, 48, B.LINHA); faixa(cr, 1560, "#%02X%02X%02X" % tuple(int(255 * q) for q in c("#B9BCD0", "#3A3E72")))
    for i, w in enumerate(("SEG", "TER", "QUA", "QUI", "SEX")): x = 124 + i * 208; rrect(cr, x - 92, 236, 184, 150, 18, (1, 1, 1) if i >= feitos else H("#FFE58A"), lw=11); texto(cr, w, x, 338, 76, H("#E2553F") if i < feitos else H("#8A90A8"))


def folhinha71(cr, x, y, s, txt="SEXTA", rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -190, -150, 380, 320, 18, (1, 1, 1), lw=12); rrect(cr, -190, -150, 380, 96, 18, H("#E2553F"), lw=10); [rrect(cr, q, -184, 26, 66, 10, H("#AEB8C6"), lw=8) for q in (-120, 94)]; texto(cr, txt, 0, 80, 118 * min(1, 4.0 / max(1, len(txt))), B.LINHA); cr.restore()


def pezao(cr, x, y, s, t, pele=None):
    """sola do pe saindo da coberta; dedinhos mexendo."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [ellipse(cr, q, -262 - h + 16 * sen(t * 15 + i * .9), r, r * 1.12, pele, lw=11) for i, (q, h, r) in enumerate(((-96, 0, 54), (-14, 34, 40), (50, 26, 35), (104, 4, 31), (148, -30, 27)))]; cr.new_path(); cr.move_to(-150, -190); cr.curve_to(-90, -270, 130, -260, 166, -160); cr.curve_to(190, -40, 100, 60, 104, 200); cr.curve_to(100, 330, -110, 330, -112, 200); cr.curve_to(-110, 60, -190, -60, -150, -190); cr.close_path(); B.fill_stroke(cr, pele, lw=13); [ellipse(cr, a, b, r1, r2, esc(pele, .10), stroke=False) for a, b, r1, r2 in ((-60, -140, 60, 44), (80, -130, 56, 44), (0, 220, 70, 54))]; cr.restore()


def coracao71(cr, x, y, s=1.0, cor="#E8457A"): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(0, 70); cr.curve_to(-120, -10, -84, -100, -34, -84); cr.curve_to(-12, -78, 0, -58, 0, -46); cr.curve_to(0, -58, 12, -78, 34, -84); cr.curve_to(84, -100, 120, -10, 0, 70); cr.close_path(); B.fill_stroke(cr, H(cor), lw=11); ellipse(cr, -36, -46, 14, 20, (1, 1, 1), stroke=False, alfa=.7); cr.restore()


def gesso71(cr, x, y, s=1.0):
    """perna engessada esticada (pra direita), com desenhos dos amigos."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -10, -46, 290, 92, 40, (1, 1, 1), lw=11); rrect(cr, 224, -120, 84, 160, 36, (1, 1, 1), lw=11); [circ(cr, 268 + i * 0, -132 + i * 0, 24, H("#E9B48C"), lw=8) for i in (0,)]; coracao71(cr, 70, 0, .30); estrela_(cr, 150, 0, 24, "#F2C230", 0, 5); linha(cr, [(24, -14), (40, 14)], H("#4FA3E3"), 8); cr.restore()


def faixa_texto(cr, x, y, w, txt, cai=0.0, cor="#F2C230"):
    """faixa pendurada por duas cordas. cai 0..1 = a corda da direita arrebenta e a faixa despenca de lado."""
    cr.save(); cr.translate(x - w / 2, y - 60); linha(cr, [(20, 30), (20, -900)], B.LINHA, 9); cai < .02 and linha(cr, [(w - 20, 30), (w - 20, -900)], B.LINHA, 9); cr.rotate(1.35 * cai); rrect(cr, 0, 0, w, 130, 12, H(cor), lw=12); texto(cr, txt, w / 2, 96, 92, B.LINHA); cr.restore()


def facho71(x, y, ang, k=1.0, abre=.15, r=1500, cor=NEON):
    """holofote de luz que sai de uma janela e varre o ceu. ang = rad ou f(t) (0 = pra direita, -1.57 = pra cima)."""
    def f(cr, t, d):
        q = val(k, t); a = val(ang, t)
        if q <= .01: return
        g = cairo.LinearGradient(x, y, x + r * math.cos(a), y + r * sen(a)); g.add_color_stop_rgba(0, *H(cor), .62 * q); g.add_color_stop_rgba(.55, *H(cor), .28 * q); g.add_color_stop_rgba(1, *H(cor), 0); nx, ny = -sen(a) * 46, math.cos(a) * 46
        cr.new_path(); cr.move_to(x + nx, y + ny); cr.line_to(x + r * math.cos(a + abre), y + r * sen(a + abre)); cr.line_to(x + r * math.cos(a - abre), y + r * sen(a - abre)); cr.line_to(x - nx, y - ny); cr.close_path(); cr.set_source(g); cr.fill()
    return f


def penas71(cr, t, ini, x, y, n=9, sem=0, tomba=0.0):
    """peninhas de travesseiro que sobem e descem balancando."""
    u = t - ini
    if u < 0: return
    for i in range(n):
        a = -1.571 + tomba + (i - (n - 1) / 2) * 1.7 / n; v = 760 + 160 * sen(i * 2.7 + sem); px = x + v * math.cos(a) * (1 - math.exp(-3.2 * u)) / 1.9 + 34 * sen(t * 6 + i); py = y + v * sen(a) * (1 - math.exp(-4.5 * u)) / 2.0 + 260 * u * u
        cr.save(); cr.translate(px, py); cr.rotate(.9 * sen(t * 5 + i * 1.7) + i); cr.new_path(); cr.move_to(-34, 0); cr.curve_to(-14, -22, 18, -20, 38, 0); cr.curve_to(18, 18, -14, 16, -34, 0); cr.close_path(); B.fill_stroke(cr, (1, 1, 1), lw=6); linha(cr, [(-48, 2), (22, 0)], H("#AEB8C6"), 5); cr.restore()
