"""Cenarios e objetos feitos SO para 'A promessa amarrada no pe' (N67): a corda, a esteira, o violao, a sala de ingles que anda, a praia da vo, a caixinha, a pipa, o campinho.
Cada cenario e f(cr, t, d) e pinta a tela inteira (folga de 300 px pros lados). Chao dos atores perto de y=1700."""
from palco import *
from cen70 import ceu_, faixa, janela, porta, casa, arvore, H
from cen61 import papel, tabuas, piso, rodape, quadro, tg, poste
from vivo70 import PR
import cen61 as S1, cen70 as S70
COR_C = "#D9A55B"                                                                # a corda da promessa: sempre a mesma cor


# ================================================================ a corda
def _suave(pts, n=9):
    P_ = [pts[0]] + list(pts) + [pts[-1]]; R = []
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1:i + 3]
        for j in range(n): u = j / n; R.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u * u + (3 * b - a - 3 * c + e) * u ** 3) for a, b, c, e in zip(p0, p1, p2, p3)))
    return R + [pts[-1]]


def corda_(cr, pts, lw=24, cor=COR_C):
    """corda grossa trancada passando pelos pontos."""
    p = _suave(pts) if len(pts) > 2 else list(pts)
    for w, c in ((lw + 11, B.LINHA), (lw, H(cor))): cr.new_path(); [cr.line_to(*q) for q in p]; cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    ac, passo = 0.0, lw * 1.05; e = esc(H(cor), .30); cr.new_path()
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        L_ = math.hypot(x1 - x0, y1 - y0)
        if L_ < 1e-6: continue
        ux, uy = (x1 - x0) / L_, (y1 - y0) / L_; q = passo - ac
        while q < L_: X_, Y_ = x0 + ux * q, y0 + uy * q; a, b = lw * .30, lw * .26; cr.move_to(X_ - ux * b - uy * a, Y_ - uy * b + ux * a); cr.line_to(X_ + ux * b + uy * a, Y_ + uy * b - ux * a); q += passo
        ac = (ac + L_) % passo
    cr.set_source_rgb(*e); cr.set_line_width(max(3, lw * .20)); cr.stroke()


def folga(x0, y0, x1, y1, h=60, n=8, onda=0.0, t=0.0):
    """pontos de uma corda bamba (h = quanto ela cai no meio)."""
    return [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + 4 * h * (i / n) * (1 - i / n) + onda * sen(i * 1.7 + t * 9)) for i in range(n + 1)]


def laco(cr, x, y, s=1.0, vira=1, cor=COR_C, larg=92, n=3, pontas=True):
    """a corda enrolada no tornozelo, com no; (x, y) = meio do tornozelo. a corda comprida sai do lado -vira."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); w = larg / 2
    for i in (1, 0, -1)[:n]: cr.save(); cr.translate(0, i * 20); cr.rotate(-.10 * vira); rrect(cr, -w, -12, larg, 24, 12, H(cor), lw=7); [linha(cr, [(q, -7), (q + 9, 7)], esc(H(cor), .3), 4) for q in range(int(-w + 14), int(w - 12), 17)]; cr.restore()
    if not pontas: cr.restore(); return
    B._tubo(cr, [(-vira * w, -4), (-vira * (w + 26), 34)], 15, H(cor)); B._tubo(cr, [(-vira * w, -4), (-vira * (w + 6), 46)], 15, H(cor)); circ(cr, -vira * w, -4, 21, H(cor), lw=7); linha(cr, [(-vira * w - 9, -10), (-vira * w + 9, 4)], esc(H(cor), .3), 5); cr.restore()


def etiqueta(cr, x, y, txt, s=1.0, rot=0.0, cor="#FFF6DC", tinta=None):
    """plaquinha pendurada na corda, dizendo que promessa e."""
    w = 60 + 44 * len(txt); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); linha(cr, [(0, 0), (0, 40)], B.LINHA, 9); rrect(cr, -w / 2, 34, w, 96, 14, H(cor), lw=10); circ(cr, 0, 54, 9, B.LINHA, stroke=False); texto(cr, txt, 0, 112, 66, tinta or B.LINHA); cr.restore()


# ================================================================ as promessas
def esteira(cr, x, y, s=1.0, rot=0.0, t=0.0, liga=0.0, visor="0 KM", roupa=False, teia=0.0):
    """esteira de academia de lado; (x, y) = meio da base; quem corre olha pra direita. a corda prende em (300, -60)*s."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    [rrect(cr, q, -30, 58, 30, 8, H("#3C3A45"), lw=7) for q in (-300, 226)]; rrect(cr, -340, -84, 640, 60, 24, H("#59607A"), lw=11); rrect(cr, -322, -112, 540, 42, 18, H("#2B2D3A"), lw=10)
    for i in range(8): k = ((i / 8) + t * liga * 1.7) % 1; xx = 200 - 490 * k; linha(cr, [(xx, -104), (xx - 18, -78)], H("#565A70"), 9)
    B._tubo(cr, [(236, -120), (282, -560)], 36, H("#C9CED8"), brilho=.3); B._tubo(cr, [(262, -486), (96, -452)], 28, H("#3C3A45"))
    cr.new_path(); cr.move_to(150, -72); cr.line_to(302, -72); cr.line_to(302, -128); cr.curve_to(290, -176, 200, -176, 172, -128); cr.close_path(); B.fill_stroke(cr, H("#E2553F"), lw=10); linha(cr, [(196, -110), (272, -110)], (1, 1, 1), 9)
    cr.save(); cr.translate(272, -606); cr.rotate(-.16); rrect(cr, -112, -88, 224, 156, 24, H("#3C3A45"), lw=11); rrect(cr, -88, -66, 176, 82, 12, H("#9CEBB0"), lw=7); texto(cr, visor, 0, -4, 58 if len(visor) < 6 else 46, H("#1F4F36")); [circ(cr, -44 + 44 * i, 42, 11, H(("#E2553F", "#F2C230", "#7DBB6A")[i]), lw=5) for i in range(3)]; cr.restore()
    if roupa:                                                                       # virou cabide
        cr.save(); cr.translate(166, -466); cr.rotate(-.10); poly(cr, [(-104, 0), (-40, -26), (40, -26), (104, 0), (128, 80), (84, 92), (76, 60), (72, 210), (-72, 210), (-76, 60), (-84, 92), (-128, 80)], H("#F2C230"), lw=9); cr.new_path(); cr.arc(0, -26, 30, 0, 3.14); cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke(); cr.restore()
        cr.save(); cr.translate(300, -690); cr.rotate(.22); poly(cr, [(-80, 0), (80, 0), (92, 210), (18, 210), (0, 80), (-18, 210), (-92, 210)], H("#4FA3E3"), lw=9); linha(cr, [(-78, 26), (78, 26)], B.LINHA, 7); cr.restore()
        S1.meia(cr, 40, -400, .1, "#F2879B", "#FFFFFF", .62); S1.meia(cr, -170, -150, 1.4, "#7DBB6A", "#FFF1D0", .60)
    if teia: _teia(cr, 250, -500, 130, teia)
    cr.restore()


def _teia(cr, x, y, r, a=1.0, fase=-2.7):
    """teia de aranha de canto."""
    cr.save(); cr.translate(x, y); cr.set_source_rgba(1, 1, 1, .92 * a); cr.set_line_width(5); q = [(math.cos(fase + i * .36), sen(fase + i * .36)) for i in range(5)]
    for c, s_ in q: cr.new_path(); cr.move_to(0, 0); cr.line_to(r * c, r * s_); cr.stroke()
    for k in (.38, .66, .94):
        cr.new_path(); [cr.line_to(r * k * c, r * k * s_) if i == 0 else cr.curve_to(*[z for p in ((r * k * .90 * (q[i - 1][0] + c) / 2, r * k * .90 * (q[i - 1][1] + s_) / 2),) * 2 for z in p], r * k * c, r * k * s_) for i, (c, s_) in enumerate(q)]; cr.stroke()
    cr.restore()


def violao(cr, x, y, s=1.0, rot=0.0, t=0.0, vibra=0.0, teia=1.0, preco=False):
    """violao que ninguem toca; (x, y) = meio do bojo, braco pra cima."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, -23, -520, 46, 360, 6, H("#7A4A2E"), lw=9); [linha(cr, [(-20, -200 - i * 46), (20, -200 - i * 46)], H("#D8C08A"), 6) for i in range(7)]; rrect(cr, -40, -628, 80, 118, 14, H("#5E3722"), lw=9); [circ(cr, l * 52, -606 + i * 36, 13, H("#F4F1EA"), lw=6) for l in (-1, 1) for i in range(3)]
    cr.new_path(); cr.move_to(0, -196); cr.curve_to(112, -196, 122, -84, 78, -40); cr.curve_to(168, -10, 176, 190, 0, 190); cr.curve_to(-176, 190, -168, -10, -78, -40); cr.curve_to(-122, -84, -112, -196, 0, -196); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H("#E09A4A"), lw=12); cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*H("#B06A2C")); cr.set_line_width(42); cr.stroke(); cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke()
    circ(cr, 0, -24, 56, H("#F6D9A8"), lw=7); circ(cr, 0, -24, 43, H("#3A2118"), lw=6); rrect(cr, -62, 96, 124, 26, 8, H("#5E3722"), lw=8)
    for i in range(4): q = (i - 1.5) * 13; v = vibra * 11 * sen(t * 90 + i * 1.3); cr.new_path(); cr.move_to(q, -516); cr.curve_to(q + v, -300, q + v, -60, q, 104); cr.set_source_rgb(*H("#FFF6DC")); cr.set_line_width(4.5); cr.stroke()
    if teia: _teia(cr, 0, -24, 60, teia, -.7); _teia(cr, 24, -190, 90, teia, -2.0 + 3.1); circ(cr, 6, 40, 13, B.LINHA, stroke=False); linha(cr, [(6, -10), (6, 30)], (1, 1, 1), 3); [linha(cr, [(6 + l * 8, 38 + j * 7), (6 + l * 26, 30 + j * 16)], B.LINHA, 4) for l in (-1, 1) for j in range(3)]
    if preco: cr.save(); cr.translate(-42, -500); cr.rotate(.35 + .2 * sen(t * 9)); linha(cr, [(0, 0), (-30, 60)], B.LINHA, 5); rrect(cr, -110, 56, 150, 86, 10, H("#FFF6DC"), lw=8); texto(cr, "NOVO", -35, 118, 52, H("#C0432F")); cr.restore()
    cr.restore()


def aula(cr, x, y, s=1.0, t=0.0, gente=True, base=True):
    """o curso de ingles INTEIRO em cima de um estrado de rodinha: lousa, professora, carteiras e alunos. (x, y) = meio da base; a corda prende em (560, -40)*s."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if base: [(circ(cr, q, -6, 34, H("#3C3A45"), lw=9), circ(cr, q, -6, 12, H("#C9CED8"), stroke=False)) for q in (-430, -140, 150, 440)]; rrect(cr, -560, -78, 1120, 50, 10, H("#B5794A"), lw=11); [linha(cr, [(q, -76), (q, -30)], esc(H("#B5794A"), .25), 6) for q in range(-420, 560, 140)]
    [linha(cr, [(q, -80), (q, -640)], H("#8A5238"), 26) for q in (-500, -40)]; rrect(cr, -540, -680, 540, 390, 16, H("#8A5238"), lw=11); rrect(cr, -512, -652, 484, 334, 6, H("#3E8E6E"), lw=8); [texto(cr, w, -270, -530 + i * 92, 74, (1, 1, 1)) for i, w in enumerate(("THE BOOK", "IS ON", "THE TABLE"))]
    if gente:
        cen(lambda c, a, b: V(PR, 86, -78, .78, lambda t: P(be=92, ae=20 + 16 * sen(t * 9), bd=40, ad=-80, frente=(False, True), expr="riso", olhar=(.6, .1)), vira=1, sombra=False, anda=False, sem=1.0).desenhar(c, t, 1), "#241E38", 1.0)(cr, t, 1)
        for i, q in enumerate((300, 470)):
            cen(lambda c, a, b: V(pessoa(i * 3 + 4), q, -130, .62, lambda t: P(be=160 if i else 20, ae=0, bd=150 if not i else 20, expr="riso"), vira=-1, so_busto=True, sombra=False, anda=False, sem=2.0 + i).desenhar(c, t, 1), "#241E38", 1.0)(cr, t, 1)
            rrect(cr, q - 82, -232, 164, 30, 8, H("#E9C98A"), lw=8); [linha(cr, [(q + k, -204), (q + k, -84)], H("#6C7488"), 14) for k in (-60, 60)]; rrect(cr, q - 40, -256, 66, 24, 4, H("#E2553F"), lw=6)
    cr.restore()


def salada(cr, x, y, s=1.0, t=0.0, bandeira=True):
    """uma dieta inteira: a tigela de salada do tamanho de uma piscina. (x, y) = meio da base; corda em (190, -60)*s."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for a, b, r, c in ((-190, -250, 78, "#6DB05C"), (-90, -300, 92, "#8CCB6E"), (40, -312, 96, "#6DB05C"), (160, -270, 84, "#8CCB6E"), (225, -220, 62, "#6DB05C"), (-240, -205, 58, "#8CCB6E")):
        B._bolhas(cr, [(a + r * .62 * math.cos(i * 1.047), b + r * .52 * sen(i * 1.047), r * .52) for i in range(6)] + [(a, b, r * .7)], H(c)); linha(cr, [(a, b + r * .7), (a, b - r * .6)], cla(H(c), .4), 7)
    for a, b, r in ((-140, -230, 46), (96, -226, 50)): circ(cr, a, b, r, H("#E2553F"), lw=9); circ(cr, a, b, r * .68, H("#F28A78"), stroke=False); [circ(cr, a + r * .4 * math.cos(q * 2.09), b + r * .4 * sen(q * 2.09), 7, H("#FFE3A8"), stroke=False) for q in range(3)]
    for a, b in ((-28, -232), (186, -196)): circ(cr, a, b, 40, H("#5FA64E"), lw=8); circ(cr, a, b, 30, H("#DDF3C4"), stroke=False); [circ(cr, a + 13 * math.cos(q * 1.57), b + 13 * sen(q * 1.57), 4, H("#8CCB6E"), stroke=False) for q in range(4)]
    cr.new_path(); cr.move_to(-290, -200); cr.line_to(290, -200); cr.curve_to(280, -60, 170, 0, 110, 0); cr.line_to(-110, 0); cr.curve_to(-170, 0, -280, -60, -290, -200); cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H("#F7F4EC"), lw=12); cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); rrect(cr, -300, -152, 600, 40, 0, H("#4FA3E3"), stroke=False); cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); rrect(cr, -306, -218, 612, 34, 16, H("#FFFFFF"), lw=10)
    if bandeira: q = 8 * sen(t * 8); linha(cr, [(20, -340), (20, -620)], H("#8A5238"), 18); poly(cr, [(30, -620), (310, -600 + q), (310, -480 + q), (30, -490)], H("#F2C230"), lw=10); texto(cr, "DIETA", 168, -516 + q * .6, 86, B.LINHA)
    cr.restore()


def praia(cr, x, y, s=1.0, t=0.0):
    """um pedaco de praia inteiro: areia, coqueiro, guarda-sol, mar com onda e siri. (x, y) = meio da base; corda em (560, -70)*s."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -560, -110, 1120, 110, 34, H("#C08A4A"), lw=12)
    on = [(-560 + i * 30, -190 - 26 * sen(i * .8 - t * 7) - 60 * math.exp(-((i - 8) / 3.0) ** 2) * (.6 + .4 * sen(t * 5))) for i in range(17)]                                       # o mar
    cr.new_path(); cr.move_to(-560, -90); [cr.line_to(*p) for p in on]; cr.line_to(-60, -90); cr.close_path(); B.fill_stroke(cr, H("#3FA9D9"), lw=11); cr.new_path(); [cr.line_to(a, b) for a, b in on]; cr.set_source_rgb(1, 1, 1); cr.set_line_width(20); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.new_path(); cr.move_to(-150, -84); cr.curve_to(-90, -190, 60, -170, 200, -176); cr.curve_to(360, -186, 520, -170, 560, -120); cr.line_to(560, -84); cr.close_path(); B.fill_stroke(cr, H("#F9E0A2"), lw=11); [circ(cr, a, b, 5, H("#D9B36A"), stroke=False) for a, b in ((60, -130), (150, -120), (260, -138), (380, -118), (470, -136))]
    b_ = 7 * sen(t * 2.4); B._tubo(cr, [(110, -160), (90, -330), (130 + b_, -520)], 40, H("#B5794A")); [linha(cr, [(84 + i * 6, -230 - i * 66), (124 + i * 7, -238 - i * 66)], esc(H("#B5794A"), .3), 7) for i in range(5)]
    for a in (-2.7, -2.1, -1.2, -.6, .1, 3.0): cx, cy = 130 + b_, -520; ex, ey = cx + 210 * math.cos(a), cy + 150 * sen(a) + 60; cr.new_path(); cr.move_to(cx, cy); cr.curve_to(cx + 90 * math.cos(a), cy + 120 * sen(a) - 60, ex, ey - 90, ex, ey); cr.curve_to(ex - 40 * math.cos(a), ey - 40, cx + 60 * math.cos(a), cy + 40, cx, cy + 14); cr.close_path(); B.fill_stroke(cr, H("#5FB56B"), lw=9)
    [circ(cr, 130 + b_ + a, -496 + b, 22, H("#8A5238"), lw=7) for a, b in ((-20, 6), (22, 10))]
    linha(cr, [(390, -160), (420, -560)], H("#F4F1EA"), 18)                                                                                                                   # guarda-sol
    cr.save(); cr.translate(420, -540); cr.rotate(.08); [(cr.new_path(), cr.move_to(0, -150), cr.line_to(-210 + i * 84, 0), cr.line_to(-126 + i * 84, 0), cr.close_path(), B.fill_stroke(cr, H("#E2553F" if i % 2 == 0 else "#FFFFFF"), lw=8)) for i in range(5)]; cr.restore()
    cx, cy = 260 + 26 * sen(t * 6), -190; [linha(cr, [(cx + l * 40, cy + 6 + j * 9), (cx + l * 72, cy + 20 + j * 10 + 6 * sen(t * 20 + j))], H("#C0432F"), 8) for l in (-1, 1) for j in range(2)]; ellipse(cr, cx, cy, 50, 32, H("#F0705A"), lw=8); [(linha(cr, [(cx + l * 16, cy - 26), (cx + l * 18, cy - 48)], B.LINHA, 6), circ(cr, cx + l * 18, cy - 52, 9, B.LINHA, stroke=False), circ(cr, cx + l * 74, cy - 26 - 10 * abs(sen(t * 9)), 20, H("#F0705A"), lw=7)) for l in (-1, 1)]; cr.restore()


def caixinha(cr, x, y, s=1.0, abre=0.0, rot=0.0, argola=True):
    """a menor de todas; (x, y) = meio da base, 150 de largura em s=1."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if abre: cr.save(); cr.translate(-70, -92); cr.rotate(-2.0 * abre); rrect(cr, 0, -28, 156, 30, 8, H("#DD9A60"), lw=8); cr.restore(); rrect(cr, -72, -98, 144, 20, 6, H("#4A2A1E"), lw=7)
    rrect(cr, -76, -90, 152, 90, 10, H("#C98350"), lw=9); [linha(cr, [(-72, q), (72, q)], esc(H("#C98350"), .22), 6) for q in (-60, -30)]; [circ(cr, l * 60, q, 6, H("#F2C230"), lw=4) for l in (-1, 1) for q in (-74, -14)]
    if not abre: rrect(cr, -84, -116, 168, 32, 10, H("#DD9A60"), lw=9)
    if argola: cr.new_path(); cr.arc(92, -44, 18, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(17); cr.stroke(); cr.new_path(); cr.arc(92, -44, 18, 0, 6.3); cr.set_source_rgb(*H("#C9CED8")); cr.set_line_width(8); cr.stroke()
    cr.restore()


def pipa(cr, x, y, s=1.0, rot=0.0, t=0.0, gasta=0.0, rabo=6, larg=1.0):
    """a pipa colorida que nunca voou; (x, y) = meio. gasta 0..1 = desbotada."""
    m = lambda c: tuple(a + (b - a) * gasta * .55 for a, b in zip(H(c), H("#C9B79A"))); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    px, py = 0, 186; rb = [(px, py)]
    for i in range(1, rabo * 3 + 1): px = 34 * sen(i * .75 - t * 8) * min(1, i / 4) + i * 5 * sen(t * 2.2); rb.append((px, 186 + i * 27))
    if rabo:
        cr.new_path(); [cr.line_to(*p) for p in rb]; cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke()
        for j in range(rabo): a, b = rb[2 + j * 3] if 2 + j * 3 < len(rb) else rb[-1]; c = m(("#E2553F", "#F2C230", "#4FA3E3", "#7DBB6A")[j % 4]); poly(cr, [(a, b), (a - 36, b - 18), (a - 36, b + 18)], c, lw=7); poly(cr, [(a, b), (a + 36, b - 18), (a + 36, b + 18)], c, lw=7)
    w = 136 * larg
    for q, c in (([(0, -186), (w, -30), (0, -30)], "#E2553F"), ([(0, -186), (-w, -30), (0, -30)], "#F2C230"), ([(0, 190), (w, -30), (0, -30)], "#7DBB6A"), ([(0, 190), (-w, -30), (0, -30)], "#4FA3E3")): poly(cr, q, m(c), lw=6)
    cr.new_path(); [cr.line_to(*p) for p in ((0, -186), (w, -30), (0, 190), (-w, -30))]; cr.close_path(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(13); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke(); linha(cr, [(0, -180), (0, 184)], H("#8A5238"), 9); linha(cr, [(-w + 6, -30), (w - 6, -30)], H("#8A5238"), 9); cr.restore()


def bilhete(cr, x, y, s=1.0, rot=0.0, n=3, desenho=1.0):
    """o papel da caixinha, com a letra do pai e um desenho de crianca. n = quantas linhas ja apareceram."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -330 + 14, -390 + 20, 660, 780, 10, (.1, .05, .1), stroke=False, alfa=.22); poly(cr, [(-330, -390), (330, -390), (330, 320), (250, 390), (-330, 390)], H("#FFF6DC"), lw=12); poly(cr, [(330, 320), (250, 320), (250, 390)], H("#E9D8B0"), lw=9); [linha(cr, [(-296, -262 + i * 88), (296, -262 + i * 88)], H("#BFD3E6"), 6) for i in range(7)]; linha(cr, [(-330, 0), (330, 0)], H("#EADCC0"), 7)
    for i, (w, q, k) in enumerate((("SOLTAR", -276, 122), ("COM O NINO.", -170, 90), ("DOMINGO.", -60, 112))):
        if i < n: texto(cr, w, 0, q, k, H("#2E4FA3"))
    if desenho > 0:                                                                 # pai, Nino e pipa de palitinho
        cr.save(); cr.rectangle(-330, 0, 660 * desenho, 390); cr.clip()
        for px, h, c in ((-150, 1.0, "#2E8B57"), (-40, .66, "#3A2E55")): r = 34 * h; b = 350; circ(cr, px, b - 230 * h, r, H("#FFF6DC"), stroke=False); cr.new_path(); cr.arc(px, b - 230 * h, r, 0, 6.3); cr.set_source_rgb(*H(c)); cr.set_line_width(11); cr.stroke(); [linha(cr, p, H(c), 11) for p in ([(px, b - 196 * h), (px, b - 90 * h)], [(px, b - 90 * h), (px - 34 * h, b)], [(px, b - 90 * h), (px + 34 * h, b)], [(px - 54 * h, b - 150 * h), (px + 54 * h, b - 150 * h)])]
        linha(cr, [(-4, 252), (150, 130)], H("#8A5238"), 6); poly(cr, [(190, 60), (240, 112), (190, 178), (146, 112)], H("#F28A78"), lw=8); cr.restore()
    cr.restore()


def tesoura(cr, x, y, s=1.0, abre=.5, rot=0.0, torta=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    for l in (-1, 1):
        cr.save(); cr.rotate(l * abre); cr.new_path(); cr.move_to(-20, 20); cr.line_to(20, 20); cr.line_to(14 + l * 0, -200); cr.curve_to(10, -270, l * -70 * torta, -300, l * -130 * torta, -360 + 90 * torta); cr.line_to(l * -130 * torta - 16, -340 + 90 * torta); cr.curve_to(-20, -280, -18, -250, -18, -200); cr.close_path(); B.fill_stroke(cr, H("#D8DDE6"), lw=10); B._tubo(cr, [(0, 10), (l * -30, 120)], 34, H("#4FA3E3")); cr.new_path(); cr.arc(l * -46, 190, 66, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(48); cr.stroke(); cr.new_path(); cr.arc(l * -46, 190, 66, 0, 6.3); cr.set_source_rgb(*H("#4FA3E3")); cr.set_line_width(28); cr.stroke(); cr.restore()
    circ(cr, 0, 0, 17, H("#8A93A6"), lw=8); cr.restore()


def serrote(cr, x, y, s=1.0, rot=0.0, dentes=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-420, -40); cr.line_to(180, -110); cr.line_to(180, 60)
    for i in range(20): a = 180 - 30 * i; cr.line_to(a - 15, 60 + (26 if i / 20 < dentes else 3)); cr.line_to(a - 30, 60)
    cr.line_to(-420, 30); cr.close_path(); B.fill_stroke(cr, H("#D8DDE6"), lw=10); rrect(cr, 160, -130, 170, 220, 46, H("#C9723A"), lw=11); rrect(cr, 206, -80, 78, 120, 36, H("#3A2230"), lw=8); cr.restore()


def balanca(cr, x, y, s=1.0, k=0.0, baixo=0.0, num=True):
    """balanca de armazem; k = volta do ponteiro (1 = 100 quilos em cima); baixo = quanto o prato afunda. topo do prato em y - 560*s."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-210, 0), (210, 0), (150, -110), (-150, -110)], H("#C0432F"), lw=12); rrect(cr, -70, -520 + baixo, 140, 420 - baixo, 14, H("#8A93A6"), lw=11); circ(cr, 0, -270, 206, H("#E2553F"), lw=13); circ(cr, 0, -270, 172, H("#FFFDF4"), lw=9)
    for i in range(20): a = -1.571 + i * .3142; r = 128 if i % 5 == 0 else 146; linha(cr, [(r * math.cos(a), -270 + r * sen(a)), (162 * math.cos(a), -270 + 162 * sen(a))], B.LINHA, 10 if i % 5 == 0 else 6)
    if num: [texto(cr, w, a, -270 + b, 46, B.LINHA) for w, a, b in (("0", 0, -82), ("50", 88, 16), ("100", 0, 118), ("150", -82, 16))]
    a = -1.571 + 3.1416 * k; linha(cr, [(-34 * math.cos(a), -270 - 34 * sen(a)), (124 * math.cos(a), -270 + 124 * sen(a))], H("#D93A33"), 17); circ(cr, 0, -270, 19, B.LINHA, stroke=False); rrect(cr, -400, -562 + baixo, 800, 54, 20, H("#C9CED8"), lw=12); cr.restore()


def relogio(cr, x, y, r=300, h=6, m=0.0, cor="#4FA3E3"):
    """relogio de parede grande."""
    circ(cr, x, y, r, H(cor), lw=15); circ(cr, x, y, r * .84, H("#FFFDF4"), lw=10)
    for i in range(12): a = i * .5236 - 1.571; linha(cr, [(x + r * .70 * math.cos(a), y + r * .70 * sen(a)), (x + r * (.78) * math.cos(a), y + r * .78 * sen(a))], B.LINHA, r * (.05 if i % 3 == 0 else .025))
    [texto(cr, w, x + a * r, y + b * r + r * .08, r * .22, B.LINHA) for w, a, b in (("12", 0, -.54), ("3", .54, 0), ("6", 0, .54), ("9", -.54, 0))]
    for a, L_, w, c in (((h % 12 + m / 60) * .5236 - 1.571, .40, .075, B.LINHA), (m * .10472 - 1.571, .62, .05, H("#E2553F"))): linha(cr, [(x, y), (x + r * L_ * math.cos(a), y + r * L_ * sen(a))], c, r * w)
    circ(cr, x, y, r * .06, B.LINHA, stroke=False)


def fogos(x, y, ini=0.0, cor="#F7C948", r=230, dur=.8, n=14):
    """um fogo de artificio que abre e cai."""
    def f(cr, t, d):
        u = (t - ini) / dur
        if u < 0: k = max(0, 1 + (t - ini) / .22); k and linha(cr, [(x, y + 620 * (1 - k)), (x, y + 620 * (1 - k) + 70)], H(cor), 11); return
        if u >= 1: return
        k = 1 - (1 - u) ** 3; cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(n):
            a = i * 6.2832 / n + x; q = .78 + .22 * abs(sen(i * 2.1)); x1, y1 = x + r * k * q * math.cos(a), y + r * k * q * sen(a) + 130 * u * u; x0, y0 = x + r * k * q * .55 * math.cos(a), y + r * k * q * .55 * sen(a) + 60 * u * u
            cr.new_path(); cr.move_to(x0, y0); cr.line_to(x1, y1); c = H(cor) if i % 2 else (1, 1, 1); cr.set_source_rgba(*c, 1 - u ** 3); cr.set_line_width(15 * (1 - u * .6)); cr.stroke(); cr.new_path(); cr.arc(x1, y1, 11 * (1 - u * .5), 0, 6.3); cr.set_source_rgba(*c, 1 - u ** 3); cr.fill()
    return f


# ================================================================ lugares
def bandeirinhas(cr, y, n=11, t=0.0, x0=-120, x1=1200, cores=("#E2553F", "#F2C230", "#4FA3E3", "#7DBB6A", "#F2879B")):
    """fio de bandeirinha do ano-novo."""
    q = lambda u: y + 90 * 4 * u * (1 - u) * .5; cr.new_path(); [cr.line_to(x0 + (x1 - x0) * i / 20, q(i / 20)) for i in range(21)]; cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
    for i in range(n): u = (i + .5) / n; x = x0 + (x1 - x0) * u; cr.save(); cr.translate(x, q(u)); cr.rotate(.10 * sen(t * 4 + i)); poly(cr, [(-44, 0), (44, 0), (0, 86)], H(cores[i % len(cores)]), lw=7); cr.restore()


def rua67(cr, t, d, noite=False, band=True, cedo=False):
    """a rua na manha do dia primeiro: sobrados, bandeirinha e papel picado no chao."""
    if noite: ceu_(cr, "#1B1F52", "#5A4E9A"); [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1500 - 200, 40 + (sen(i * 47.3) * 24634.6 % 1) * 620, 8 + 4 * (i % 3), H("#C9D3F5")) for i in range(22)]
    elif cedo: ceu_(cr, "#F7B27A", "#FFE9BF"); circ(cr, 540, 900, 150, H("#FFF3C4"), stroke=False)
    else: ceu_(cr, "#86CFF0", "#EAF7F0"); circ(cr, 900, 250, 84, H("#FFE58A"), lw=6); nuvens(230, 3)(cr, t, d)
    L_ = "#FFDF8A" if noite else None
    casa(cr, -250, 1450, 400, 720, "#F6C98E", "#A8573F", "#3E7FB8", dois=True, luz=L_); casa(cr, 190, 1450, 430, 820, "#B9DDF0", "#C9603C", "#D9614C", dois=True, luz=L_, num=12); casa(cr, 660, 1450, 400, 700, "#F4B6C0", "#9A5B4A", "#2F8F7E", dois=True, luz=L_, num=14); casa(cr, 1100, 1450, 380, 780, "#CFE3B4", "#B5583C", "#8E6BC9", dois=True, luz=L_)
    faixa(cr, 1450, "#EADCC4" if not noite else "#7C84B8"); [linha(cr, [(-300 + i * 170, 1452), (-330 + i * 170, 1556)], esc(H("#EADCC4" if not noite else "#7C84B8"), .18), 5) for i in range(11)]; faixa(cr, 1560, "#C9BCA8" if not noite else "#5C6499")
    for i in range(16): cr.save(); cr.translate((i * 197) % 1500 - 200, 1590 + (i * 71) % 300); cr.rotate(i); rrect(cr, -11, -7, 22, 14, 3, H(("#E2553F", "#F2C230", "#4FA3E3", "#7DBB6A")[i % 4]), stroke=False); cr.restore()
    if band: bandeirinhas(cr, 470, 11, t); bandeirinhas(cr, 560, 9, t + 1, -300, 1300)


def reveillon(ano, idx=0, faixa_=True):
    """a virada na sala: faixa com o ano, janela com fogos, mesa. ano = texto ou f(t)."""
    def f(cr, t, d):
        an = ano(t) if callable(ano) else ano; i = idx(t) if callable(idx) else idx; co = (("#5B4A9E", "#6A58AE"), ("#3E6E9E", "#4A7DAE"), ("#8E4A7E", "#9E588E"), ("#3E7E6E", "#4A8E7E"))[i % 4]
        papel(cr, *co, "bola", 1500); tabuas(cr, 1500, "#7A4C3A"); rrect(cr, 640, 560, 380, 440, 12, (1, 1, 1), lw=11); rrect(cr, 672, 592, 316, 376, 6, H("#141A4A"), lw=8); cr.save(); cr.rectangle(676, 596, 308, 368); cr.clip(); [fogos(740 + 80 * j, 720 + 70 * (j % 2), .12 * j + .5 * int(t / .5), ("#F7C948", "#FF9FB8", "#8FF0D8")[(j + i) % 3], 110, .5)(cr, t, d) for j in range(3)]; cr.restore(); linha(cr, [(830, 592), (830, 968)], (1, 1, 1), 14)
        if faixa_: rrect(cr, 120, 270, 840, 210, 26, H("#F2C230"), lw=13); texto(cr, an, 540, 436, 184, B.LINHA); [circ(cr, a, 294 + b * 162, 13, H("#FFF6DC"), lw=5) for a in range(170, 940, 92) for b in (0, 1)]
        [(ellipse(cr, a, b + 10 * sen(t * 3 + a), 58, 74, H(c), lw=9), linha(cr, [(a, b + 74), (a + 8 * sen(t * 2), b + 230)], B.LINHA, 5)) for a, b, c in ((90, 760, "#F2879B"), (200, 640, "#F7F1C8"))]
    return f


def arco_2027(k=lambda t: 0.0, brilho=lambda t: 1.0, parte=0):
    """a porta do ano novo, de frente: arco com 2027 em lampadas; k = quanto os lados racham."""
    def f(cr, t, d):
        q = k(t)
        if parte != 2: tras(cr)
        if parte != 1: frente(cr, t, q)
    def tras(cr):
        ceu_(cr, "#2A2358", "#6A4A9E"); [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1500 - 200, 30 + (sen(i * 47.3) * 24634.6 % 1) * 900, 8 + 4 * (i % 3), H("#C9D3F5")) for i in range(20)]
        rrect(cr, 250, 640, 580, 960, 4, H("#FFE9A8"), stroke=False); X._grad(cr, 540, 1100, 40, 620, (1, 1, .9), .9, 0)                                                 # o ano que vem, claro, do lado de la
        faixa(cr, 1560, "#8E5FB0"); poly(cr, [(330, 1562), (750, 1562), (1080, 2100), (0, 2100)], H("#D9434E"), lw=10)
    def frente(cr, t, q):
        for l in (-1, 1): rrect(cr, 540 + l * 380 - 130 + l * 14 * q, 560, 260, 1010, 12, H("#7A4FB0"), lw=13); rrect(cr, 540 + l * 380 - 92 + l * 14 * q, 610, 184, 900, 10, H("#8E63C4"), lw=9); q and [linha(cr, [(540 + l * (250 + 14 * q), 1200 + j * 120), (540 + l * (320 + 26 * j), 1170 + j * 150)], B.LINHA, 9) for j in range(3)]
        rrect(cr, 20, 330, 1040, 290, 40, H("#F2C230"), lw=15); a = brilho(t); texto(cr, "2027", 540, 562, 270, (1, 1, 1) if a else H("#FFE9A8"), contorno=B.LINHA, lw=26)
        for i in range(11): on = a and (i + int(t * 8)) % 2; [circ(cr, 70 + i * 94, y, 17, H("#FFFFFF" if on else "#E09A2E"), lw=6) for y in (362, 592)]
    return f


def geladeira(feitos=lambda t: 0):
    """a lista de promessas na porta da geladeira, nenhuma riscada."""
    def f(cr, t, d):
        ceu_(cr, "#E9F1F6", "#CFDDE8", 1900); linha(cr, [(-300, 330), (1400, 330)], B.LINHA, 17); rrect(cr, 930, 120, 54, 160, 24, H("#A9B6C9"), lw=11); rrect(cr, 930, 430, 54, 520, 24, H("#A9B6C9"), lw=11)
        cr.save(); cr.translate(480, 960); cr.rotate(-.03); rrect(cr, -360 + 14, -500 + 20, 720, 980, 10, (.1, .1, .2), stroke=False, alfa=.18); rrect(cr, -360, -500, 720, 980, 10, H("#FFF6DC"), lw=13); texto(cr, "PROMESSAS", 0, -360, 112, H("#C0432F"))
        for i, w in enumerate(("ACADEMIA", "VIOLÃO", "INGLÊS")): y = -190 + i * 180; rrect(cr, -300, y - 60, 100, 100, 14, (1, 1, 1), lw=12); texto(cr, w, 78, y + 26, 82, B.LINHA); k = min(1, max(0, (t - .12 - i * .14) / .10)); k and cen(lambda c, a, b: [linha(c, [(-282, y - 42), (-282 + 64 * k, y - 42 + 64 * k)], H("#D93A33"), 21), k == 1 and linha(c, [(-218, y - 42), (-282, y + 22)], H("#D93A33"), 21)], "#241E38", 1.0)(cr, t, d)
        cr.restore(); circ(cr, 480, 480, 44, H("#4FA3E3"), lw=11); circ(cr, 468, 468, 12, (1, 1, 1), stroke=False, alfa=.8)
    return f


def lote(cr, t, d, dia=True, facho=False):
    """o fim da corda: um terreno baldio com muro de bloco e mato alto."""
    m1, m2, g1, g2, g3 = ("#E6A07A", "#D58C66", "#A9CB74", "#8DB85C", "#9CC46A") if dia else ("#5A4A78", "#4A3C68", "#6E8A5A", "#5E7E4C", "#7A9A5E")
    if dia: ceu_(cr, "#86CFF0", "#F4F9E8", 1300); circ(cr, 200, 330, 84, H("#FFE58A"), lw=6); nuvens(300, 3)(cr, t, d)
    else: ceu_(cr, "#3E3A78", "#B06A8E", 1500); [estrela(cr, (i * 173) % 1300 - 100, 80 + (i * 97) % 500, 8, H("#E9D8F5")) for i in range(12)]
    rrect(cr, -320, 900, 1740, 640, 4, H(m1), lw=9)
    for j in range(6): linha(cr, [(-320, 1000 + j * 100), (1420, 1000 + j * 100)], H(m2), 7); [linha(cr, [(-260 + i * 210 + 105 * (j % 2), 1000 + j * 100), (-260 + i * 210 + 105 * (j % 2), 900 + j * 100)], H(m2), 7) for i in range(9)]
    faixa(cr, 1500, g1)
    for i in range(26): x = -300 + i * 66; h = 130 + 70 * abs(sen(i * 2.7)); b = 14 * sen(t * 2.4 + i); [poly(cr, [(x + q - 13, 1520), (x + q + 13, 1520), (x + q * 1.8 + b, 1520 - h)], H(g2 if i % 2 else g3), lw=6) for q in (-20, 0, 20)]
    if facho: poly(cr, [(470, -300), (650, -300), (850, 1740), (230, 1740)], (1, .95, .70), stroke=False, alfa=.34); ellipse(cr, 540, 1740, 330, 74, (1, .95, .70), stroke=False, alfa=.40)


def colinas(hora="dia"):
    """a corda vai longe: estrada, morros e a corda sumindo no horizonte."""
    a = {"dia": ("#86CFF0", "#EAF7F0", "#9CCB74", "#7DB55E"), "tarde": ("#F28A5E", "#FFD9A0", "#B08A5A", "#8E6E4A"), "noite": ("#2A2A6A", "#8A5A9E", "#4E5A78", "#3E4868")}[hora]
    def f(cr, t, d):
        ceu_(cr, a[0], a[1], 1200); circ(cr, 800, {"dia": 300, "tarde": 760, "noite": 330}[hora], 110, H({"dia": "#FFE58A", "tarde": "#FFF0B8", "noite": "#FFF3C9"}[hora]), lw=7)
        for i, (x, y, r) in enumerate(((-60, 1330, 460), (900, 1360, 520), (420, 1420, 480))): ellipse(cr, x, y, r, 330, H(a[2 + i % 2]), lw=9)
        cr.new_path(); cr.move_to(-320, 1230); cr.curve_to(100, 1130, 700, 1300, 1420, 1180); cr.line_to(1420, 2200); cr.line_to(-320, 2200); cr.close_path(); B.fill_stroke(cr, H(a[2]), lw=10)
        for x, y, s in ((130, 1290, .42), (960, 1270, .46), (780, 1230, .30)): arvore(cr, x, y, s, a[3])
    return f


def cozinha_pia(cr, t, d):
    """a pia da cozinha, com pilha de louca."""
    papel(cr, "#F6D08A", "#F0C474", "bola", 1180)
    for i in range(12):
        for j in range(3): rrect(cr, -300 + i * 150, 820 + j * 122, 142, 114, 10, H("#FFFFFF" if (i + j) % 2 else "#D9EEF2"), lw=6)
    janela(cr, 90, 300, 360, 400, "#BFE6F7", cort="#E2553F"); rrect(cr, -320, 1186, 1740, 76, 10, H("#F4F1EA"), lw=11); rrect(cr, -320, 1258, 1740, 900, 4, H("#4E9C8E"), lw=9); [rrect(cr, -260 + i * 330, 1320, 290, 420, 14, cla(H("#4E9C8E"), .14), lw=8) for i in range(5)]; tabuas(cr, 1790, "#A8683C", 2)
    for w, c in ((46, B.LINHA), (30, H("#C9CED8"))): cr.new_path(); cr.move_to(880, 1190); cr.line_to(880, 940); cr.curve_to(880, 850, 740, 850, 740, 940); cr.line_to(740, 990); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    rrect(cr, 846, 1130, 68, 60, 10, H("#AEB8C6"), lw=9); rrect(cr, 900, 1000, 70, 26, 12, H("#E2553F"), lw=7)


def hall(hora=lambda t: 0.0):
    """a entrada da casa quatro anos atras: janela por onde o dia passa, porta e cabideiro."""
    def f(cr, t, d):
        h = hora(t); mix = lambda a, b, k: tuple(q + (w - q) * k for q, w in zip(H(a), H(b))); papel(cr, "#F2C9A0", "#ECBB8C", "listra", 1500); tabuas(cr, 1500, "#A8683C"); rodape(cr, 1506)
        ce = mix("#9FD8F5", "#F7A86A", min(1, h * 2)) if h < .5 else mix("#F7A86A", "#232A5E", (h - .5) * 2); rrect(cr, 70, 500, 380, 460, 14, (1, 1, 1), lw=11); rrect(cr, 104, 534, 312, 392, 8, ce, lw=8); cr.save(); cr.rectangle(108, 538, 304, 384); cr.clip(); circ(cr, 150 + 230 * h, 830 - 900 * h * (1 - h), 46, H("#FFF0B8"), lw=7); cr.restore(); linha(cr, [(260, 534), (260, 926)], (1, 1, 1), 15); linha(cr, [(104, 730), (416, 730)], (1, 1, 1), 15)
        rrect(cr, 610, 640, 400, 870, 12, (1, 1, 1), lw=11); rrect(cr, 640, 670, 340, 836, 6, H("#2F8F7E"), lw=10); [rrect(cr, 684, y, 252, q, 8, esc(H("#2F8F7E"), .16), lw=7) for y, q in ((720, 270), (1090, 350))]; circ(cr, 676, 1090, 22, H("#F7C948"), lw=8)
        h > .5 and (cr.set_source_rgba(.10, .10, .34, .55 * (h - .5) * 2), cr.rectangle(-300, -300, 1700, 2600), cr.fill())
    return f


def campinho(cr, t, d, sol=1.0):
    """o campinho no fim da tarde: grama, trave, cerca e arvore."""
    ceu_(cr, "#F7A86A", "#FFE9BF", 1300); circ(cr, 820, 820, 150, H("#FFF6CF"), stroke=False); X._grad(cr, 820, 820, 120, 620, (1, .95, .7), .6, 0); nuvens(330, 3)(cr, t, d)
    for i, (x, h) in enumerate(((-240, 250), (-40, 330), (170, 270), (380, 350), (980, 300), (1200, 260))): rrect(cr, x, 1290 - h, 190, h, 4, H(("#D98A6A", "#C97B66")[i % 2]), stroke=False); poly(cr, [(x - 14, 1292 - h), (x + 95, 1220 - h), (x + 204, 1292 - h)], H("#B0604E"), stroke=False)
    faixa(cr, 1280, "#8CC46A", lw=9); [poly(cr, [(-320 + i * 420, 1284), (-110 + i * 420, 1284), (-230 + i * 560 - 240, 2200), (-520 + i * 560 - 240, 2200)], H("#7DB55E"), stroke=False) for i in range(5)]
    arvore(cr, 60, 1330, .9, "#5FA64E"); w = (1, 1, 1)
    for x in (560, 1010): rrect(cr, x - 14, 960, 28, 380, 6, w, lw=8)
    rrect(cr, 546, 946, 478, 30, 6, w, lw=8); [linha(cr, [(574 + i * 53, 978), (574 + i * 53, 1330)], (1, 1, 1), 4, alfa=.65) for i in range(9)]; [linha(cr, [(574, 1020 + i * 60), (998, 1020 + i * 60)], (1, 1, 1), 4, alfa=.65) for i in range(6)]


def ceu_alto(cr, t, d, y=0.0):
    """so ceu, visto de baixo, com telhados la embaixo."""
    ceu_(cr, "#5FB4E8", "#FFE3B8", 1900); X._grad(cr, 860, 1500, 60, 900, (1, .92, .66), .7, 0); nuvens(300, 3)(cr, t, d); nuvens(820, 2, 40)(cr, t + 3, d); nuvens(1250, 3, 20)(cr, t + 7, d)
    for i in range(7): x = -260 + i * 240; poly(cr, [(x, 1960), (x + 130, 1800 - 40 * (i % 2)), (x + 260, 1960)], H("#C9603C" if i % 2 else "#A8573F"), lw=10)


def pov_pes(cr, t, d, no=1.0, tensa=0.0, txt="?", calca="#4E5A7E", tenis="#F4F1EA", vem=0.0, bate=0.0):
    """os pes de quem esta assistindo, vistos de cima, com a corda amarrada num deles. vem = 0..1 a corda chega sozinha pelo chao; bate = quanto os pes batem no chao."""
    rrect(cr, -320, -320, 1740, 2600, 0, H("#E3D3BC"), stroke=False)
    for i in range(9):
        for j in range(13): rrect(cr, -300 + i * 190, -200 + j * 190, 182, 182, 12, H("#EADCC8" if (i + j) % 2 else "#DCC9AE"), lw=6)
    for l in (-1, 1):
        x = 540 + l * 175; cr.save(); cr.translate(x, 1130 - 26 * tensa * (l > 0)); cr.rotate(l * .10 + .05 * tensa * sen(t * 30) * (l > 0) + .06 * bate * sen(t * 15 + l))
        cr.new_path(); cr.move_to(-112, 330); cr.curve_to(-128, 60, -118, -190, 0, -210); cr.curve_to(118, -190, 128, 60, 112, 330); cr.close_path(); B.fill_stroke(cr, H(tenis), lw=14); cr.new_path(); cr.move_to(-100, -70); cr.curve_to(-94, -186, 94, -186, 100, -70); cr.curve_to(50, -40, -50, -40, -100, -70); B.fill_stroke(cr, H("#E2553F"), lw=11); [linha(cr, [(-52, 0 + i * 48), (52, 0 + i * 48)], H("#4FA3E3"), 17) for i in range(4)]; rrect(cr, -132, 210, 264, 700, 40, H(calca), lw=14); linha(cr, [(-124, 262), (124, 262)], esc(H(calca), .25), 9); cr.restore()
    if no <= 0 and vem > 0:
        q = [(820, -260), (900, 40), (820, 420), (930, 800), (960, 1120), (775, 1308)]; m = max(2, int(60 * vem)); pts = []
        for i in range(m): k = i / 59 * (len(q) - 1); j = min(int(k), len(q) - 2); w = k - j; w = w * w * (3 - 2 * w); pts.append((q[j][0] + (q[j + 1][0] - q[j][0]) * w + 26 * sen(t * 20 + i * .35) * (1 - i / m * .3), q[j][1] + (q[j + 1][1] - q[j][1]) * (k - j)))
        corda_(cr, pts, 40)
    if no > 0:
        x, y = 715, 1318 - 26 * tensa
        corda_(cr, [(x + 60, y - 10), (x + 210, y - 150), (900 + 40 * sen(t * 6) * (1 - tensa), 800), (820, 420), (900, 40), (820, -260)], 40)
        cr.save(); cr.translate(x, y); cr.scale(no, no); [rrect(cr, -158, i * 40 - 22, 316, 44, 22, H(COR_C), lw=12) for i in (1, 0, -1)]; [linha(cr, [(q, i * 40 - 13), (q + 17, i * 40 + 13)], esc(H(COR_C), .3), 7) for q in range(-130, 140, 34) for i in (-1, 0, 1)]; circ(cr, 60, -8, 42, H(COR_C), lw=12); cr.restore()
        if txt: cr.save(); cr.translate(862, 640); cr.rotate(-.12 + .10 * sen(t * 7)); rrect(cr, -110, -90, 220, 220, 24, H("#FFF6DC"), lw=13); circ(cr, 0, -58, 13, B.LINHA, stroke=False); texto(cr, txt, 0, 96, 190, H("#C0432F")); cr.restore()


# ================================================================ o resto das promessas e das cenas
def bicicleta(cr, x, y, s=1.0, giro=0.0, cor="#E2553F"):
    """bicicleta parada desde que chegou; (x, y) = meio, no chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q in (-210, 210): cr.new_path(); cr.arc(q, -130, 118, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(34); cr.stroke(); cr.new_path(); cr.arc(q, -130, 118, 0, 6.3); cr.set_source_rgb(*H("#59607A")); cr.set_line_width(16); cr.stroke(); [linha(cr, [(q, -130), (q + 104 * math.cos(giro + i * .785), -130 + 104 * sen(giro + i * .785))], H("#C9CED8"), 5) for i in range(8)]; circ(cr, q, -130, 16, H("#C9CED8"), lw=6)
    for a, b in (((-210, -130), (-70, -330)), ((-70, -330), (130, -340)), ((130, -340), (0, -130)), ((0, -130), (-210, -130)), ((-90, -380), (0, -130)), ((120, -390), (210, -130))): B._tubo(cr, [a, b], 24, H(cor))
    rrect(cr, -150, -412, 120, 36, 16, H("#3C3A45"), lw=9); B._tubo(cr, [(120, -390), (110, -450), (176, -462)], 22, H("#3C3A45")); circ(cr, 0, -130, 34, H("#C9CED8"), lw=8); cr.restore()


def livros(cr, x, y, s=1.0, n=6, t=0.0):
    """pilha de livro que ninguem abriu; (x, y) = base."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i in range(n): q = 14 * sen(i * 2.3); rrect(cr, -150 + q, -58 * (i + 1), 300, 56, 8, H(("#4FA3E3", "#E2553F", "#7DBB6A", "#F2C230", "#8E6BC9", "#F2879B")[i % 6]), lw=9); rrect(cr, 96 + q, -58 * (i + 1) + 9, 50, 38, 3, H("#FFF6DC"), lw=5); linha(cr, [(-120 + q, -58 * i - 30), (20 + q, -58 * i - 30)], (1, 1, 1), 8)
    cr.restore()


def latas(cr, x, y, s=1.0):
    """tinta pra pintar a casa, fechada."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for a, b, c in ((-110, 0, "#7DBB6A"), (110, 0, "#4FA3E3"), (0, -196, "#F2879B")):
        rrect(cr, a - 98, b - 190, 196, 190, 10, H("#C9CED8"), lw=10); rrect(cr, a - 98, b - 146, 196, 104, 4, H(c), lw=8); ellipse(cr, a, b - 190, 98, 22, H("#E9ECF2"), lw=9); texto(cr, "TINTA", a, b - 74, 56, (1, 1, 1))
    cr.save(); cr.translate(236, -40); cr.rotate(.35); rrect(cr, -16, -230, 32, 130, 12, H("#C9723A"), lw=8); rrect(cr, -70, -110, 140, 90, 18, H("#FFFDF4"), lw=9); cr.restore(); cr.restore()


def cartao(cr, x, y, s=1.0, rot=0.0, t=0.0):
    """a carteirinha da academia, com zero visitas."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -430 + 16, -290 + 24, 860, 580, 44, (.1, .1, .2), stroke=False, alfa=.22); rrect(cr, -430, -290, 860, 580, 44, H("#2F4F7F"), lw=14); rrect(cr, -430, -290, 860, 150, 44, H("#F2C230"), lw=11); texto(cr, "ACADEMIA", 62, -186, 96, B.LINHA)
    [rrect(cr, -372 + q, -250 + (0 if q in (0, 88) else 12), 30, 74 if q in (0, 88) else 50, 8, B.LINHA, stroke=False) for q in (0, 88)]; linha(cr, [(-356, -214), (-268, -214)], B.LINHA, 16)
    rrect(cr, -380, -104, 270, 340, 20, H("#BFE0EE"), lw=10); cr.save(); cr.rectangle(-376, -100, 262, 332); cr.clip(); cen(lambda c, a, b: V(S1.PAI_, -245, 590, .86, P(expr="riso", be=20, bd=20), so_busto=True, sombra=False, idle=.1, anda=False, sem=1.0).desenhar(c, t, 1), "#241E38", 1.0)(cr, t, 1); cr.restore()
    texto(cr, "VISITAS", 160, -10, 92, (1, 1, 1)); texto(cr, "0", 160, 210, 250, H("#F2C230"), contorno=B.LINHA, lw=20); _teia(cr, 428, 288, 170, 1, -2.87); cr.restore()


def dia1(rasga):
    """folhinha de parede: 31 de dezembro sai, 1 de janeiro fica. rasga = segundo do plano."""
    def pag(cr, mes, n, cor): rrect(cr, -330, -400, 660, 860, 18, H("#FFFDF4"), lw=13); rrect(cr, -330, -400, 660, 170, 18, H(cor), lw=11); texto(cr, mes, 0, -276, 112, (1, 1, 1)); texto(cr, n, 0, 290, 470, B.LINHA)
    def f(cr, t, d):
        papel(cr, "#8FC9B8", "#83BDAC", "bola", 2200); cr.save(); cr.translate(540, 850); rrect(cr, -330 + 18, -400 + 26, 660, 860, 18, (.1, .1, .2), stroke=False, alfa=.2); u = t - rasga; k = 1 + .10 * math.exp(-max(0, u - .1) * 10) * math.cos(max(0, u - .1) * 26) if u > .1 else 1; cr.save(); cr.scale(k, k); pag(cr, "JANEIRO", "1", "#3FAE7C"); cr.restore()
        if u < .55: v = max(0, u); cr.save(); cr.translate(520 * v + 900 * v * v, -120 * v + 2600 * v * v); cr.rotate(.9 * v); pag(cr, "DEZEMBRO", "31", "#E2553F"); cr.restore()
        [(circ(cr, q, -400, 26, H("#C9CED8"), lw=9), rrect(cr, q - 9, -452, 18, 70, 9, H("#8A93A6"), lw=6)) for q in (-200, 0, 200)]; cr.restore()
    return f


def despertador(cr, x, y, s=1.0, t=0.0, toca=1.0):
    """despertador de dois sinos marcando seis horas em ponto."""
    q = toca * sen(t * 70); cr.save(); cr.translate(x + 10 * q, y - 26 * toca * abs(sen(t * 24))); cr.rotate(.05 * q); cr.scale(s, s); [B._tubo(cr, [(l * 150, 210), (l * 210, 290)], 46, H("#3C3A45")) for l in (-1, 1)]
    for l in (-1, 1): cr.save(); cr.translate(l * 165, -262); cr.rotate(l * .62); cr.new_path(); cr.arc(0, 0, 110, 3.1416, 6.2832); cr.close_path(); B.fill_stroke(cr, H("#F2C230"), lw=12); circ(cr, 0, -118, 20, H("#F2C230"), lw=8); cr.restore()
    B._tubo(cr, [(0, -270), (44 * q, -372)], 24, H("#3C3A45")); circ(cr, 44 * q, -380, 34, H("#3C3A45"), lw=9); relogio(cr, 0, 0, 290, 6, 0, "#E2553F"); cr.restore()


def beira(cr, t, d):
    """criado-mudo do pai, de madrugada."""
    papel(cr, "#5A5FA8", "#656AB4", "listra", 1300); rrect(cr, 640, 260, 330, 470, 10, (1, 1, 1), lw=10); rrect(cr, 672, 292, 266, 406, 4, H("#F5A26A"), lw=7); circ(cr, 805, 700, 90, H("#FFE58A"), lw=7); linha(cr, [(805, 292), (805, 698)], (1, 1, 1), 13); rrect(cr, -320, 1240, 1740, 80, 12, H("#B5794A"), lw=11); rrect(cr, -320, 1316, 1740, 1000, 4, H("#96592E"), lw=9); rrect(cr, 120, 1400, 840, 340, 18, H("#A8683A"), lw=9); circ(cr, 540, 1570, 36, H("#F2C230"), lw=9)


def largada(cr, t, d):
    """a rua com faixa de largada."""
    rua67(cr, t, d, cedo=True, band=False); [linha(cr, [(q, 420), (q, 1600)], H("#8A5238"), 30) for q in (40, 1040)]; rrect(cr, -20, 380, 1120, 190, 22, H("#E2553F"), lw=13); texto(cr, "LARGADA", 540, 528, 170, (1, 1, 1), contorno=B.LINHA, lw=20); [rrect(cr, -320 + i * 60, 1790 + j * 34, 60, 34, 0, (1, 1, 1) if (i + j) % 2 else H("#3C3A45"), stroke=False) for i in range(29) for j in range(2)]


def dentro_caixa(abre, quem):
    """de dentro da caixinha olhando pra cima: a tampa abre e as caras aparecem. quem(cr, t, d) desenha as caras (fica recortado na abertura)."""
    def f(cr, t, d):
        k = abre(t); rrect(cr, -320, -320, 1740, 2600, 0, H("#5E3722"), stroke=False); m = 150; x0, y0, x1, y1 = m, 330, 1080 - m, 1330
        for a, b in ((((-320, -320), (1400, -320), (x1, y0), (x0, y0)), "#8A5238"), (((-320, 2280), (1400, 2280), (x1, y1), (x0, y1)), "#A8683C"), (((-320, -320), (x0, y0), (x0, y1), (-320, 2280)), "#96592E"), (((1400, -320), (x1, y0), (x1, y1), (1400, 2280)), "#96592E")): poly(cr, a, H(b), lw=11)
        cr.save(); cr.rectangle(x0, y0, x1 - x0, y1 - y0); cr.clip(); ceu_(cr, "#BFE6F7", "#FFF6DC", 1300); circ(cr, 540, 760, 330, (1, 1, .9), stroke=False, alfa=.6); quem(cr, t, d); h = (y1 - y0) * (1 - k)
        if h > 1: rrect(cr, x0, y0 - 20, x1 - x0, h + 20, 0, H("#4A2A1E"), lw=11); [linha(cr, [(x0, y0 + q * h), (x1, y0 + q * h)], H("#3A2018"), 8) for q in (.33, .66)]
        cr.restore(); rrect(cr, x0, y0, x1 - x0, y1 - y0, 4, (0, 0, 0), stroke=False, alfa=0); cr.new_path(); cr.rectangle(x0, y0, x1 - x0, y1 - y0); cr.set_source_rgb(*B.LINHA); cr.set_line_width(13); cr.stroke(); cr.set_source_rgba(.10, .05, .12, .62 * (1 - k)); cr.rectangle(-320, -320, 1740, 2600); cr.fill()
    return f


def marcas(cr, t, d, vistas=4):
    """o batente da porta com a altura do Nino em cada ano."""
    papel(cr, "#9FCFE8", "#93C3DC", "listra", 1500); tabuas(cr, 1500, "#A8683C"); rodape(cr, 1506); rrect(cr, 600, 300, 420, 1210, 8, (1, 1, 1), lw=11); rrect(cr, 700, 380, 700, 1130, 4, H("#F2D9A0"), lw=8)


def fundo_aula(cr, t, d):
    """parede de curso de ingles (chao em 1640)."""
    papel(cr, "#F2D28A", "#ECC87A", "listra", 2300); [(rrect(cr, 20 + i * 180, 300 + 26 * (i % 2), 150, 170, 14, H(("#E2553F", "#4FA3E3", "#7DBB6A", "#8E6BC9", "#F2879B", "#F08A3C")[i % 6]), lw=9), texto(cr, "ABCDEF"[i], 95 + i * 180, 432 + 26 * (i % 2), 130, (1, 1, 1))) for i in range(6)]; tabuas(cr, 1600, "#B5794A"); rodape(cr, 1606)


def pastel(cr, x, y, s=1.0, rot=0.0, mordida=0):
    """pastel de feira; mordida 0..3."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.push_group(); cr.new_path(); cr.move_to(-170, 60); cr.curve_to(-170, -110, 170, -110, 170, 60); cr.close_path(); B.fill_stroke(cr, H("#EDB24E"), lw=11); [linha(cr, [(-150 + i * 33, 54), (-150 + i * 33, 32)], H("#B5752A"), 7) for i in range(10)]; [ellipse(cr, a, b, 17, 11, H("#F9D58A"), stroke=False) for a, b in ((-70, -20), (10, -44), (80, -10))]
    cr.set_operator(cairo.OPERATOR_CLEAR)
    for i in range(mordida): [(cr.new_path(), cr.arc(160 - i * 62 + 10 * (j % 2), -56 + j * 44, 40, 0, 6.3), cr.fill()) for j in range(4)]
    cr.set_operator(cairo.OPERATOR_OVER); cr.pop_group_to_source(); cr.paint(); cr.restore()


def feira(cr, t, d):
    """barraca de pastel."""
    ceu_(cr, "#8FD3F2", "#EAF7F0"); nuvens(230, 2)(cr, t, d); casa(cr, -260, 1450, 420, 700, "#F6C98E", "#A8573F", "#3E7FB8", dois=True); casa(cr, 900, 1450, 420, 720, "#F4B6C0", "#9A5B4A", "#2F8F7E", dois=True); faixa(cr, 1450, "#EADCC4"); faixa(cr, 1580, "#C9BCA8"); [linha(cr, [(q, 700), (q, 1500)], H("#8A5238"), 24) for q in (150, 930)]
    rrect(cr, 100, 1130, 880, 380, 10, H("#E2553F"), lw=11); rrect(cr, 70, 1090, 940, 56, 12, H("#FFF1D0"), lw=10); [linha(cr, [(140 + i * 114, 1160), (140 + i * 114, 1500)], H("#C9402E"), 9) for i in range(8)]
    for i in range(8): c = H("#F2C230" if i % 2 else "#FFFFFF"); cr.new_path(); cr.move_to(70 + i * 118, 560); cr.line_to(188 + i * 118, 560); cr.line_to(188 + i * 118, 720); cr.arc(129 + i * 118, 720, 59, 0, 3.1416); cr.close_path(); B.fill_stroke(cr, c, lw=9)
    [linha(cr, [(q, 440), (q, 560)], H("#8A5238"), 18) for q in (330, 750)]; rrect(cr, 230, 330, 620, 200, 22, H("#FFF1D0"), lw=11); texto(cr, "PASTEL", 540, 480, 138, H("#C0432F"))


def chapeu_praia(cr, x, y, s=1.0):
    """chapelao de palha; (x, y) = topo da cabeca."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 26, 220, 46, H("#F2D08A"), lw=11); cr.new_path(); cr.move_to(-112, 22); cr.curve_to(-108, -120, 108, -120, 112, 22); cr.close_path(); B.fill_stroke(cr, H("#F2D08A"), lw=11); rrect(cr, -112, -16, 224, 36, 6, H("#E2553F"), lw=8); cr.restore()


def oculos_sol(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(-40, 0), (40, 0)], B.LINHA, 14); [rrect(cr, l * 58 - 46, -34, 92, 70, 28, H("#23283A"), lw=9) for l in (-1, 1)]; [linha(cr, [(l * 58 - 20, -10), (l * 58 + 4, -22)], (1, 1, 1), 8) for l in (-1, 1)]; cr.restore()


def placa(cr, x, y, txt, s=1.0, rot=0.0, cor="#FFF6DC", tinta=None, pau=True):
    w = 90 + 76 * len(txt); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); pau and linha(cr, [(0, 0), (0, 260)], H("#8A5238"), 26); rrect(cr, -w / 2, -90, w, 180, 18, H(cor), lw=12); texto(cr, txt, 0, 42, 118, tinta or B.LINHA); cr.restore()


def ladeira(cr, t, d):
    """a rua que sobe pro campinho."""
    ceu_(cr, "#F7B27A", "#FFE9BF"); circ(cr, 880, 420, 100, H("#FFF3C4"), lw=6); nuvens(260, 2)(cr, t, d)
    for i, (x, c, te) in enumerate(((-120, "#F6C98E", "#A8573F"), (250, "#B9DDF0", "#C9603C"), (620, "#F4B6C0", "#9A5B4A"), (990, "#CFE3B4", "#B5583C"))): casa(cr, x, 1500 - i * 118, 330, 560, c, te, "#3E7FB8", dois=True)
    cr.new_path(); cr.move_to(-320, 1640); cr.line_to(1420, 1060); cr.line_to(1420, 2300); cr.line_to(-320, 2300); cr.close_path(); B.fill_stroke(cr, H("#EADCC4"), lw=10); cr.new_path(); cr.move_to(-320, 1730); cr.line_to(1420, 1150); cr.line_to(1420, 2300); cr.line_to(-320, 2300); cr.close_path(); B.fill_stroke(cr, H("#C9BCA8"), lw=9)


ANG_L = -math.atan2(580, 1740)                                                    # inclinacao da ladeira
def chao_l(x): return 1800 - (x + 320) * 580 / 1740                               # altura do asfalto da ladeira em x


def armazem(cr, t, d):
    """galpao com caixas empilhadas, onde fica a balanca (chao em 1560)."""
    papel(cr, "#8FA9C9", "#849FC0", "listra", 1560); [rrect(cr, q, 230, 210, 150, 8, H("#D6ECF7"), lw=9) for q in (60, 435, 810)]
    for x, y, w, h, c in ((-250, 1560, 330, 300, "#D9A566"), (-230, 1260, 270, 230, "#C98350"), (1010, 1560, 330, 360, "#C98350"), (1040, 1200, 250, 210, "#D9A566")): rrect(cr, x, y - h, w, h, 8, H(c), lw=9); linha(cr, [(x, y - h * .5), (x + w, y - h * .5)], esc(H(c), .25), 8); linha(cr, [(x + w * .5, y - h), (x + w * .5, y)], esc(H(c), .25), 8)
    faixa(cr, 1560, "#6C7488", lw=10); [linha(cr, [(-320 + i * 240, 1562), (-520 + i * 280, 2300)], H("#5E667A"), 7) for i in range(9)]


def corda_longe(cr, y0=2100, y1=1236, curva=170, fase=0.0):
    """a corda no chao, indo embora ate o horizonte (fica fina la longe). devolve f(u) -> (x, y), u = 0 perto .. 1 longe."""
    def q(u): u = min(1, u); v = 1 - (1 - u) ** 2.2; return 560 + curva * (1 - v) * sen(u * 8 + fase) + 60 * v, y0 + (y1 - y0) * v
    for i in range(60): u = i / 60; lw = 46 * (1 - (1 - (1 - u) ** 2.2)) + 4; a, b = q(u), q(u + 1 / 60 + .002); linha(cr, [a, b], B.LINHA, lw + 9 * (1 - u) + 3)
    for i in range(60): u = i / 60; lw = 46 * (1 - (1 - (1 - u) ** 2.2)) + 4; a, b = q(u), q(u + 1 / 60 + .002); linha(cr, [a, b], H(COR_C if i % 2 else "#C48F48"), lw)
    return q


def caderno(cr, x, y, s=1.0, rot=0.0, linhas=0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -110, -150, 220, 290, 12, H("#E2553F"), lw=10); rrect(cr, -90, -134, 180, 258, 6, H("#FFFDF4"), lw=7); [linha(cr, [(-60, -84 + i * 44), (20 + 34 * ((i * 7) % 3) / 2, -84 + i * 44)], H("#4FA3E3"), 11) for i in range(linhas)]; [circ(cr, -110, -120 + i * 48, 8, H("#C9CED8"), lw=5) for i in range(6)]; cr.restore()


def bandeira_xadrez(cr, x, y, s=1.0, rot=0.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); linha(cr, [(0, 40), (0, -300)], H("#8A5238"), 18); rrect(cr, 6, -300, 240, 160, 4, (1, 1, 1), lw=10); [rrect(cr, 10 + i * 39, -296 + j * 38, 39, 38, 0, B.LINHA, stroke=False) for i in range(6) for j in range(4) if (i + j) % 2]; cr.restore()


def mola(cr, x, y, h, larg=46, n=6, rot=0.0):
    """mola que pula pra fora."""
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    for w, c in ((22, B.LINHA), (11, H("#C9CED8"))): cr.new_path(); cr.move_to(0, 0); [cr.line_to(larg * (1 if i % 2 else -1), -h * (i + 1) / (n + 1)) for i in range(n)]; cr.line_to(0, -h); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()


def carretel(cr, x, y, s=1.0, giro=0.0):
    """carretel de linha da pipa."""
    cr.save(); cr.translate(x, y); cr.rotate(giro); cr.scale(s, s); rrect(cr, -60, -26, 120, 52, 10, H("#F4F1EA"), lw=8); [linha(cr, [(-40 + i * 20, -22), (-34 + i * 20, 22)], H("#B9C2D0"), 5) for i in range(5)]; [rrect(cr, l * 64 - 12, -42, 24, 84, 8, H("#C9723A"), lw=8) for l in (-1, 1)]; cr.restore()
