"""Cenarios e objetos feitos SO para 'A etiqueta que eu nao tenho' (N73): etiqueta de mala pendurada no pescoco (faz parte do boneco: com_tag), bercario, rua das lojas, carrinho de sorvete que boia,
diretoria, carro de som, roleta que le etiqueta, sala com fila de bagunceiro e fila de quieto, cigana, quartinho dos fundos, gaveta de foto, a bolsa da mae por dentro. Cenario = f(cr, t, d), folga de 300 px."""
from palco import *
import cen70 as S70, cen61 as S, cen67 as S67, cen68 as C8, cen69 as C9, cen72 as S72
from cen70 import ceu_, faixa, janela, porta, casa, arvore
from cen61 import papel, tabuas, rodape, quadro
from cen69 import mix, clarao, estrelas69
H = hexc; val = lambda q, t: q(t) if callable(q) else q
PAPEL, CORDAO = "#F9DFA6", "#E2553F"


# ================================================================ a etiqueta
def _desvira(cr): m = cr.get_matrix(); (m.xx * m.yy - m.xy * m.yx) < 0 and cr.scale(-1, 1)            # boneco virado: o texto continua certo


def tag73(cr, x, y, txt, s=1.0, rot=0.0, cor=PAPEL, tinta="#3A2A3A", k=1.0, verso=False, w=None, fantasma=False, dobra=0.0):
    """etiqueta de mala. (x, y) = o furo. '|' quebra a linha. verso = o lado sem nada; fantasma = so o tracejado de onde ela devia estar."""
    if k <= .02: return
    ls = txt.split("|"); tam = 78 if len(ls) == 1 else 60; w = w or max(190, 64 + .70 * tam * max(len(q) for q in ls)); h = 62 + tam * 1.06 * len(ls)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * k, s * k); pts = [(-w / 2, 34), (-w / 2 + 40, -20), (w / 2 - 40, -20), (w / 2, 34), (w / 2, h), (-w / 2, h)]
    if fantasma:
        for c, lw in ((B.LINHA, 17), ((1, 1, 1), 9)): cr.new_path(); [cr.line_to(*p) for p in pts]; cr.close_path(); cr.set_dash([34, 24]); cr.set_line_width(lw); cr.set_source_rgb(*c); cr.stroke(); cr.set_dash([])
        cr.restore(); return
    poly(cr, [(a + 9, b + 12) for a, b in pts], (.13, .07, .26), stroke=False, alfa=.18); poly(cr, pts, H(cor), lw=11); poly(cr, [(w / 2 - 34, h - 5), (w / 2 - 5, h - 34), (w / 2 - 5, h - 5)], esc(H(cor), .22), stroke=False)
    linha(cr, [(-w / 2 + 20, h - 16), (w / 2 - 44, h - 16)], esc(H(cor), .22), 5); circ(cr, 0, 6, 17, H("#FFFDF4"), lw=7); circ(cr, 0, 6, 6, B.LINHA, stroke=False)
    if verso: [linha(cr, [(-w * .30, 52 + i * 26), (w * (.30 - .1 * (i % 2)), 52 + i * 26)], esc(H(cor), .20), 7) for i in range(3)]
    else: [texto(cr, q, 0, 28 + tam * .92 + i * tam * 1.02, tam, H(tinta)) for i, q in enumerate(ls)]
    cr.restore()


def _tag_corpo(cr, L, tw=150, ty=0, tth=170, t=0.0):
    g = L.get("tag")
    if not g: return
    k = val(g["k"], t); hy = ty + 40; q = val(g["rot"], t) + .05 * sen(t * 7 + g["sem"])
    if not g["fantasma"]:
        for c, lw in ((B.LINHA, 12), (H(g["cordao"]), 5)): linha(cr, [(-25, ty - 4), (0, hy + 4), (25, ty - 4)], c, lw)
    if g.get("sob"): cr.save(); cr.translate(0, hy); _desvira(cr); tag73(cr, 0, 0, val(g["txt"], t), g["s"], q, val(g["cor"], t), g["tinta"], k, bool(val(g["verso"], t)), None, g["fantasma"]); cr.restore()
    else: _PEND.append((cr.get_matrix(), hy, g, k, q, t))


_PEND = []
B.EXTRAS["tag73"] = {"tronco": _tag_corpo}


class V(V):
    """o ator de sempre, so que a etiqueta e desenhada por cima dos bracos (senao a manga tampa o que esta escrito)."""
    def desenhar(self, cr, t, d):
        _PEND.clear(); super().desenhar(cr, t, d)
        for m, hy, g, k, q, u in _PEND: cr.save(); cr.set_matrix(m); cr.translate(0, hy); _desvira(cr); tag73(cr, 0, 0, val(g["txt"], u), g["s"], q, val(g["cor"], u), g["tinta"], k, bool(val(g["verso"], u)), None, g["fantasma"]); cr.restore()
        _PEND.clear()


def com_tag(L, txt, cor=PAPEL, s=.60, k=1.0, rot=0.0, verso=False, fantasma=False, tinta="#3A2A3A", cordao=CORDAO, sem=0.0, sob=False):
    """o mesmo boneco com a etiqueta no pescoco (anda junto com o corpo). txt, k, rot, cor e verso podem ser f(t do plano)."""
    return dict(L, extras=tuple(q for q in L.get("extras", ()) if q != "tag73") + ("tag73",), tag=dict(txt=txt, cor=cor, s=s, k=k, rot=rot, verso=verso, fantasma=fantasma, tinta=tinta, cordao=cordao, sem=sem, sob=sob))


# ================================================================ bebe enrolado na manta
def bebe73(cr, x, y, s, t, humor="riso", pele="#E3A277", cab="#4B2E22", manta="#BFE3F2", tag=None, k=1.0, olhar=(0, 0), rot=0.0, cachos=False, bracos=False, tag_s=.92, tag_rot=0.0, cor_tag=PAPEL, sem=0.0, corpo=True):
    """(x, y) = meio da cabeca. humor: riso, choro, bravo, sono, serio, surpreso. corpo = charutinho de manta."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); p, m = H(pele), H(manta)
    if corpo:
        cr.new_path(); cr.move_to(-92, 74); cr.curve_to(-150, 170, -128, 330, -56, 392); cr.curve_to(-24, 414, 24, 414, 56, 392); cr.curve_to(128, 330, 150, 170, 92, 74); cr.close_path(); B.fill_stroke(cr, m, lw=11)
        linha(cr, [(-104, 130), (-20, 214), (92, 150)], esc(m, .20), 8); linha(cr, [(-20, 214), (30, 384)], esc(m, .20), 8); [circ(cr, a, b, 9, cla(m, .55), stroke=False) for a, b in ((-70, 236), (-36, 316), (60, 226), (76, 296), (14, 270))]
    if bracos:
        for l in (-1, 1): a = 24 * sen(t * 13 + l + sem); B._tubo(cr, [(l * 96, 132), (l * 172, 82 + a)], 46, p); circ(cr, l * 176, 74 + a, 30, p, lw=9)
    [ellipse(cr, l * 116, 14, 24, 28, p, lw=9) for l in (-1, 1)]; ellipse(cr, 0, 0, 118, 108, p, lw=11)
    if cachos: [circ(cr, a, b, r, H(cab), lw=9) for a, b, r in ((-52, -92, 30), (52, -92, 30), (0, -108, 36))]; [circ(cr, a, b, r - 5, H(cab), stroke=False) for a, b, r in ((-52, -92, 30), (52, -92, 30), (0, -108, 36))]
    else: [(cr.new_path(), cr.move_to(q, -98), cr.curve_to(q - 14, -146, q + 34, -166, q + 30, -128), cr.set_source_rgb(*H(cab)), cr.set_line_width(13), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke()) for q in (-14, 12)]
    ch = {"choro": 1, "bravo": 1}.get(humor, 0)
    for l in (-1, 1):
        ellipse(cr, l * 74, 38, 22, 14, H("#F08A7A"), stroke=False, alfa=.55)
        if humor == "choro": linha(cr, [(l * 66, -20), (l * 30, 0), (l * 66, 14)], B.LINHA, 11)
        elif humor in ("riso", "sono"): v = 1 if humor == "riso" else -1; cr.new_path(); (cr.arc(l * 46, 10, 24, 3.5, 5.92) if v > 0 else cr.arc(l * 46, -14, 24, .36, 2.78)); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        else: ellipse(cr, l * 46, -4, 32, 38, (1, 1, 1), lw=8); circ(cr, l * 46 + 11 * olhar[0], -4 + 13 * olhar[1], 19, H("#5A3622"), stroke=False); circ(cr, l * 46 + 11 * olhar[0] - 6, -11 + 13 * olhar[1], 7, (1, 1, 1), stroke=False); humor == "bravo" and linha(cr, [(l * 80, -62), (l * 18, -34)], B.LINHA, 13)
    if humor == "choro": q = 1 + .10 * sen(t * 31 + sem); ellipse(cr, 0, 58, 40 * q, 32 * q, H("#7A1E2C"), lw=9); ellipse(cr, 0, 74, 22, 12, H("#F07878"), stroke=False)
    elif humor == "riso": cr.new_path(); cr.move_to(-34, 40); cr.curve_to(-26, 84, 26, 84, 34, 40); cr.close_path(); B.fill_stroke(cr, H("#7A1E2C"), lw=8)
    elif humor == "surpreso": ellipse(cr, 0, 56, 14, 19, H("#7A1E2C"), lw=8)
    elif humor == "bravo": linha(cr, [(-26, 62), (-10, 50), (10, 50), (26, 62)], B.LINHA, 11)
    else: q = 1 if humor == "serio" else .5; linha(cr, [(-16, 52), (0, 52 + 5 * q), (16, 52)], B.LINHA, 9)
    if tag:
        for c, lw in ((B.LINHA, 14), (H(CORDAO), 6)): linha(cr, [(-62, 92), (0, 138), (62, 92)], c, lw)
        tag73(cr, 0, 132, tag, tag_s, tag_rot + .05 * sen(t * 8 + sem), cor_tag, k=k)
    cr.restore()


def bercinho73(cr, x, y, s, t, humor, tag, manta, pele, cab, sem=0.0, k=1.0):
    """bercinho de maternidade, de acrilico, com o bebe dentro e a etiqueta pra fora. y = rodas."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(l * 96, -20), (l * 96, -260)], H("#C9D3E0"), 17) for l in (-1, 1)]; linha(cr, [(-96, -90), (96, -90)], H("#C9D3E0"), 14); [circ(cr, l * 96, -14, 19, H("#5A5E72"), lw=8) for l in (-1, 1)]
    bebe73(cr, 0, -408 + 6 * sen(t * 5 + sem), .92, t, humor, pele, cab, manta, None, sem=sem, bracos=humor in ("choro", "bravo", "riso")); cr.save(); rrect(cr, -146, -330, 292, 200, 26, H("#DDF1F8"), lw=11, alfa=1); cr.restore(); rrect(cr, -126, -314, 252, 60, 14, H(manta), stroke=False); rrect(cr, -156, -344, 312, 34, 15, (1, 1, 1), lw=9)
    for c, lw in ((B.LINHA, 13), (H(CORDAO), 5)): linha(cr, [(-40, -330), (0, -272), (40, -330)], c, lw)
    tag73(cr, 0, -276, tag, .78, .06 * sen(t * 6 + sem), k=k); cr.restore()


def bercario73(cr, t, d):
    """bercario cor de pessego: parede de nuvem, janelao e letreiro."""
    ceu_(cr, "#FFD9C2", "#FFEBD9"); [(circ(cr, a + q, b - 14 * (q == 0), 40 + 10 * (q == 0), H("#FFF4E8"), stroke=False)) for a, b in ((60, 330), (420, 220), (900, 350), (240, 640), (760, 690), (1080, 560), (-120, 560)) for q in (-44, 0, 44)]
    rrect(cr, 190, 130, 700, 150, 30, H("#7FC4B8"), lw=10); texto(cr, "BERÇÁRIO", 540, 236, 104, (1, 1, 1)); [linha(cr, [(q, -40), (q, 130)], H("#7A6A86"), 8) for q in (300, 780)]
    rrect(cr, -320, 1180, 1740, 60, 4, H("#F7B79C"), lw=9); rrect(cr, -320, 1240, 1740, 420, 2, H("#FFE3CF"), stroke=False); S.piso(cr, 1520, "#CDE7E1", "#B4D8D0", 190, 130, 5); rrect(cr, -320, 1492, 1740, 40, 6, (1, 1, 1), lw=8)


def ninho73(cr, t, d):
    """galho com ninho, folhas e ceu verde agua."""
    ceu_(cr, "#A6DDE8", "#DFF3DC"); [circ(cr, a, b, r, H("#8CCB8A"), lw=8) for a, b, r in ((60, 210, 190), (300, 90, 200), (980, 160, 220), (760, 40, 170), (1120, 420, 170))]; [circ(cr, a, b, r - 8, H("#8CCB8A"), stroke=False) for a, b, r in ((60, 210, 190), (300, 90, 200), (980, 160, 220), (760, 40, 170))]
    cr.new_path(); cr.move_to(-320, 1500); cr.curve_to(200, 1420, 700, 1470, 1420, 1330); cr.line_to(1420, 1440); cr.curve_to(700, 1580, 200, 1530, -320, 1620); cr.close_path(); B.fill_stroke(cr, H("#9A6A44"), lw=12)
    [(cr.save(), cr.translate(a, b), cr.rotate(r), ellipse(cr, 0, 0, 74, 34, H("#7DBB6A"), lw=9), linha(cr, [(-60, 0), (60, 0)], H("#4F8F4A"), 6), cr.restore()) for a, b, r in ((90, 1430, -.7), (980, 1330, -2.3), (1040, 1520, .6), (0, 1600, .9))]


def ninho_frente73(cr, x=540, y=1450):
    cr.new_path(); cr.move_to(x - 330, y - 110); cr.curve_to(x - 300, y + 130, x + 300, y + 130, x + 330, y - 110); cr.curve_to(x + 180, y - 40, x - 180, y - 40, x - 330, y - 110); cr.close_path(); B.fill_stroke(cr, H("#C99A5B"), lw=12)
    for i in range(22): a = -310 + i * 29; linha(cr, [(x + a, y - 84 + 40 * sen(i * 2.1)), (x + a * .86 + 46 * sen(i * 1.7), y + 46 + 30 * sen(i * 3.1))], esc(H("#C99A5B"), .26 if i % 2 else -.0 + .12), 8)


def pintinho73(cr, x, y, s, t, k=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); a = .5 * sen(t * 26); [(cr.save(), cr.translate(l * 104, 10), cr.rotate(l * (.5 + a)), ellipse(cr, l * 26, 0, 50, 26, H("#F2B632"), lw=9), cr.restore()) for l in (-1, 1)]
    ellipse(cr, 0, 40, 118, 110, H("#FFD84D"), lw=11); circ(cr, 0, -56, 96, H("#FFD84D"), lw=11); ellipse(cr, 0, 26, 80, 40, H("#FFD84D"), stroke=False); [linha(cr, [(q, -148), (q * 2.2, -184)], H("#F2B632"), 11) for q in (-12, 0, 12)]
    [(circ(cr, l * 38, -64, 24, (1, 1, 1), lw=7), circ(cr, l * 38 + 4, -62, 13, B.LINHA, stroke=False), circ(cr, l * 38 - 2, -68, 5, (1, 1, 1), stroke=False), ellipse(cr, l * 66, -34, 15, 10, H("#F28A5A"), stroke=False, alfa=.6)) for l in (-1, 1)]; q = 6 + 12 * abs(sen(t * 14)); poly(cr, [(-22, -38), (22, -38), (0, -38 + q + 12)], H("#D9742E"), lw=7); poly(cr, [(-24, -40), (24, -40), (0, -62)], H("#F2913D"), lw=7); cr.restore()


# ================================================================ rua das lojas
def _loja(cr, x, w, cor, toldo, nome, vit, alt=760):
    """fachada de loja; chao em 1470."""
    rrect(cr, x, 1470 - alt, w, alt, 4, H(cor), lw=9); rrect(cr, x - 12, 1470 - alt - 34, w + 24, 48, 8, esc(H(cor), .22), lw=8)
    [janela(cr, x + w * q, 1470 - alt + 60, w * .26, 170, cort="#FFFFFF") for q in (.14, .60)]
    rrect(cr, x + 26, 1470 - 436, w - 52, 74, 12, H("#FFF6E4"), lw=8); texto(cr, nome, x + w / 2, 1470 - 380, min(58, 1.44 * (w - 80) / max(1, len(nome))), H(toldo))
    n = 6; q = (w + 20) / n
    for i in range(n): cr.new_path(); X = x - 10 + i * q; cr.move_to(X, 1470 - 350); cr.line_to(X + q, 1470 - 350); cr.line_to(X + q, 1470 - 290); cr.arc(X + q / 2, 1470 - 290, q / 2, 0, 3.1416); cr.close_path(); B.fill_stroke(cr, H(toldo) if i % 2 else (1, 1, 1), lw=7)
    rrect(cr, x + 34, 1470 - 236, w * .50, 200, 8, H("#CFEAF5"), lw=8); vit and vit(cr, x + 34 + w * .25, 1470 - 40); rrect(cr, x + w * .66, 1470 - 246, w * .26, 246, 6, esc(H(cor), .34), lw=8); circ(cr, x + w * .88, 1470 - 120, 9, H("#F7C948"), lw=5)


def rua73(cr, t, d, noite=False):
    ceu_(cr, *(("#2A2F6B", "#4C4A8C") if noite else ("#8FD0F0", "#E6F4EA"))); X.nuvens(230, 3, 22)(cr, t, d)
    pao = lambda cr, x, y: [ellipse(cr, x + q, y - 34, 34, 20, H("#D9954E"), lw=6) for q in (-50, 10, 62)]
    flor = lambda cr, x, y: [(linha(cr, [(x + q, y - 10), (x + q, y - 80)], H("#4F9F52"), 7), circ(cr, x + q, y - 96, 24, H(c), lw=6), circ(cr, x + q, y - 96, 9, H("#FFD84D"), stroke=False)) for q, c in ((-52, "#E85F8E"), (6, "#8E7CC9"), (62, "#F2913D"))]
    chav = lambda cr, x, y: [C9.chave_(cr, x + q, y - 70, .42, 1.57, c) for q, c in ((-50, "#F7C948"), (30, "#C9CED8"))]
    _loja(cr, -300, 330, "#F2A0A8", "#C0436A", "CHAVES", chav, 700); _loja(cr, 40, 400, "#7FC4B8", "#2E7F78", "BARBEARIA", lambda cr, x, y: [rrect(cr, x - 22, y - 160 , 44, 130, 14, (1, 1, 1), lw=7)] + [poly(cr, [(x - 22, y - 60 - i * 40), (x + 22, y - 84 - i * 40), (x + 22, y - 66 - i * 40), (x - 22, y - 42 - i * 40)], H("#E2553F" if i % 2 else "#4FA3E3"), stroke=False) for i in range(3)], 820)
    _loja(cr, 456, 380, "#F7CF6B", "#E2703A", "FLORES", flor, 730); _loja(cr, 852, 400, "#A9A0E0", "#5A4FA8", "PADOCA", pao, 800)
    rrect(cr, -320, 1470, 1740, 90, 2, H("#E9DDCB"), lw=9); [linha(cr, [(q, 1474), (q - 26, 1556)], H("#CDBFAA"), 6) for q in range(-300, 1420, 170)]; rrect(cr, -320, 1560, 1740, 700, 2, H("#7E7C94"), lw=9); [rrect(cr, q, 1712, 190, 26, 6, H("#F4E9C4"), stroke=False) for q in range(-280, 1420, 330)]


# ================================================================ sorvete
def casquinha73(cr, x, y, s=1.0, n=3, t=0.0, derrete=0.0, rot=0.0):
    """(x, y) = a mao que segura a casquinha."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-62, -110), (62, -110), (0, 86)], H("#E5A75B"), lw=11); [linha(cr, p, esc(H("#E5A75B"), .24), 6) for p in ([(-44, -104), (18, 34)], [(-4, -104), (32, -22)], [(44, -104), (-18, 34)], [(4, -104), (-32, -22)])]
    for i in range(n):
        c = H(("#F28FB0", "#FFF1C4", "#8FD3B8", "#B58A62")[i % 4]); a = .05 * sen(t * 7 + i); q = -150 - i * 96; circ(cr, 10 * sen(i * 2 + t * 5), q, 78 - 6 * i, c, lw=11)
        derrete > 0 and [rrect(cr, 10 * sen(i * 2) + p, q + 40, 24, 40 + 60 * derrete * (.6 + .4 * sen(j * 3 + i)), 12, c, stroke=False) for j, p in enumerate((-46, 24))]; circ(cr, -24, q - 26, 15, cla(c, .5), stroke=False)
    circ(cr, 0, -150 - n * 96 + 28, 26, H("#D9293E"), lw=9); linha(cr, [(4, -150 - n * 96 + 4), (24, -150 - n * 96 - 34)], H("#4F7F3A"), 8); cr.restore()


def carrinho73(cr, x, y, s=1.0, t=0.0, boia=0.0):
    """carrinho de sorvete com guarda-sol; y = chao (rodas)."""
    cr.save(); cr.translate(x, y); cr.rotate(boia * .05 * sen(t * 5)); cr.scale(s, s); cr.save(); cr.translate(0, -230); linha(cr, [(0, -70), (0, -720)], H("#F2F2F2"), 20)
    for i in range(6): a0, a1 = math.pi + i * math.pi / 6, math.pi + (i + 1) * math.pi / 6; cr.new_path(); cr.move_to(0, -700); cr.line_to(330 * math.cos(a0), -690 + 190 * sen(a0)); cr.arc(0, -690, 10, 0, .01); cr.new_path(); cr.move_to(0, -880); cr.line_to(330 * math.cos(a0) , -690 + 0 * a0); cr.line_to(330 * math.cos(a1), -690); cr.close_path(); B.fill_stroke(cr, H("#4FC3C9") if i % 2 else (1, 1, 1), lw=9)
    circ(cr, 0, -888, 17, H("#E2553F"), lw=7); cr.restore(); rrect(cr, -250, -330, 500, 250, 26, H("#FFF6E4"), lw=12); rrect(cr, -250, -330, 500, 76, 22, H("#F28FB0"), lw=10); texto(cr, "SORVETE", 0, -142, 88, H("#C0436A")); [ellipse(cr, q, -336, 58, 22, H("#C9D3E0"), lw=9) for q in (-140, 0, 140)]
    [(circ(cr, l * 160, -56, 58, H("#5A5E72"), lw=11), circ(cr, l * 160, -56, 20, H("#F7C948"), lw=7)) for l in (-1, 1)]; cr.restore()


def orla73(cr, t, d, agua=0.0):
    """calcadao da pracinha com carrinho; agua = quanto a poca de lagrima subiu (0..1)."""
    ceu_(cr, "#BFE9F5", "#FFF3D6"); X.nuvens(260, 3, 20)(cr, t, d); [arvore(cr, a, 1400, q, c) for a, q, c in ((60, 1.5, "#7DC58A"), (1010, 1.7, "#6DB56B"), (-180, 1.3, "#6DB56B"))]
    rrect(cr, -320, 1330, 1740, 240, 2, H("#A9DB8E"), lw=9); [circ(cr, (i * 211) % 1500 - 200, 1380 + (i * 67) % 120, 9, H(("#FFFFFF", "#F7C948", "#F28FB0")[i % 3]), lw=4) for i in range(16)]
    rrect(cr, -320, 1520, 1740, 800, 2, H("#F3E3CC"), lw=9)
    for i in range(12): cr.new_path(); q = -320 + i * 150; cr.move_to(q, 1560); cr.curve_to(q + 50, 1620, q - 50, 1700, q, 1780); cr.curve_to(q + 50, 1860, q - 50, 1930, q, 2000); cr.set_source_rgb(*H("#D9C3A4")); cr.set_line_width(30); cr.stroke()


def poca73(cr, t, k, y=1760, cor="#7CC4F2"):
    """agua das lagrimas subindo na frente de tudo."""
    if k <= .01: return
    Y = y - 330 * k; cr.new_path(); cr.move_to(-320, 2300); [cr.line_to(q, Y + 14 * sen(q * .014 + t * 9)) for q in range(-320, 1421, 30)]; cr.line_to(1420, 2300); cr.close_path(); cr.set_source_rgba(*H(cor), .84); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke()
    [ellipse(cr, (i * 263 + 60 * t * (1 + i % 2)) % 1300 - 100, Y + 70 + (i * 91) % 300, 60, 8, (1, 1, 1), stroke=False, alfa=.55) for i in range(8)]


# ================================================================ a fila da Lara, a diretoria
def ursinho73(cr, x, y, s=1.0, cor="#C98A4E", t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H(cor); [circ(cr, l * 54, -300, 30, c, lw=9) for l in (-1, 1)]; [ellipse(cr, l * 52, -26, 40, 30, c, lw=9) for l in (-1, 1)]; ellipse(cr, 0, -110, 86, 96, c, lw=11); ellipse(cr, 0, -100, 50, 58, cla(c, .4), stroke=False); [ellipse(cr, l * 88, -140, 24, 46, c, lw=9) for l in (-1, 1)]
    circ(cr, 0, -244, 76, c, lw=11); ellipse(cr, 0, -222, 34, 26, cla(c, .5), stroke=False); ellipse(cr, 0, -234, 13, 9, B.LINHA, stroke=False); [circ(cr, l * 30, -258, 9, B.LINHA, stroke=False) for l in (-1, 1)]; cr.restore()


def robo73(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); [rrect(cr, l * 40 - 20, -70, 40, 70, 8, H("#8892A6"), lw=9) for l in (-1, 1)]; rrect(cr, -84, -230, 168, 170, 16, H("#4FA3E3"), lw=11); [rrect(cr, l * 104 - 18, -216, 36, 120, 14, H("#8892A6"), lw=9) for l in (-1, 1)]; [circ(cr, -36 + i * 36, -140, 12, H(("#E2553F", "#F7C948", "#7DBB6A")[i]), lw=6) for i in range(3)]
    rrect(cr, -66, -350, 132, 112, 18, H("#C9D3E0"), lw=11); [circ(cr, l * 28, -296, 16, H("#FFF1B8"), lw=7) for l in (-1, 1)]; linha(cr, [(0, -350), (0, -392)], B.LINHA, 9); circ(cr, 0, -400, 15, H("#E2553F" if int(t * 5) % 2 else "#FFB3A6"), lw=7); cr.restore()


def boneca73(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(l * 24, -100), (l * 24, -14)], H("#F6D2B6"), 24) for l in (-1, 1)]; poly(cr, [(-40, -220), (40, -220), (96, -84), (-96, -84)], H("#E85F8E"), lw=11); [linha(cr, [(l * 44, -206), (l * 80, -130)], H("#F6D2B6"), 24) for l in (-1, 1)]
    circ(cr, 0, -286, 70, H("#F6D2B6"), lw=11); [circ(cr, l * 76, -290, 34, H("#F2913D"), lw=9) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -290, 72, 3.3, 6.12); cr.close_path(); B.fill_stroke(cr, H("#F2913D"), lw=9); [circ(cr, l * 24, -272, 8, B.LINHA, stroke=False) for l in (-1, 1)]; cr.new_path(); cr.arc(0, -262, 20, .4, 2.74); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke(); cr.restore()


def quarto_lara73(cr, t, d):
    """quarto lilas com listras largas, bandeirinha e cartaz de regras."""
    ceu_(cr, "#CDB7EE", "#E9DCF8"); [rrect(cr, -320 + i * 240, 0, 120, 1240, 0, H("#C3AAEA"), stroke=False) for i in range(8)]; rrect(cr, -320, 1200, 1740, 280, 2, H("#F7F0FF"), lw=9); [linha(cr, [(q, 1214), (q, 1470)], H("#DCCDF2"), 6) for q in range(-300, 1420, 110)]
    S.bandeirinhas(cr, 210, 9, 70); janela(cr, 690, 420, 300, 380, cort="#F28FB0"); cr.save(); cr.translate(250, 620); cr.rotate(-.04); rrect(cr, -190, -230, 380, 450, 12, H("#FFFDF4"), lw=10); texto(cr, "REGRAS", 0, -140, 78, H("#C0436A")); texto(cr, "DA LARA", 0, -68, 62, H("#C0436A")); [texto(cr, q, 0, 6 + i * 74, 48, H("#5A4F7A")) for i, q in enumerate(("1. EU MANDO", "2. EU MANDO", "3. VER A 1"))]; cr.restore()
    tabuas(cr, 1480, "#D9A06B", 4); rodape(cr, 1480, "#FFFFFF"); ellipse(cr, 540, 1720, 620, 120, H("#F7B3CB"), lw=10); ellipse(cr, 540, 1720, 520, 92, H("#FBD0DE"), stroke=False)


def diretoria73(cr, t, d, lousa=1.0, frase="NÃO VOU GRITAR"):
    """sala da diretora: madeira escura, verde garrafa, lousa de castigo e a mesa com plaquinha."""
    ceu_(cr, "#4F8A78", "#6FA68F"); [rrect(cr, -320 + i * 150, 0, 6, 1200, 0, H("#467F6E"), stroke=False) for i in range(13)]; rrect(cr, -320, 1130, 1740, 350, 2, H("#8A5238"), lw=10); [rrect(cr, -290 + i * 290, 1180, 240, 240, 8, H("#9A6044"), lw=8) for i in range(6)]
    rrect(cr, 60, 250, 640, 560, 14, H("#B9774A"), lw=11); rrect(cr, 92, 282, 576, 496, 6, H("#2F5E50"), lw=8)
    n = int(lousa * 6 + .01); [texto(cr, frase, 380, 354 + i * 78, 54, (.94, .97, .94)) for i in range(min(6, n))]
    rrect(cr, 780, 300, 230, 290, 10, H("#FFF6E4"), lw=10); texto(cr, "SILÊNCIO", 895, 400, 44, H("#C0432F")); circ(cr, 895, 490, 46, H("#F7C948"), lw=8); linha(cr, [(895, 474), (895, 520)], B.LINHA, 12); S.piso(cr, 1480, "#C9B08A", "#B99C74", 180, 120, 6)


def mesa_dir73(cr, x=540, y=1660, placa="DIRETORA"):
    rrect(cr, x - 380, y - 300, 760, 56, 14, H("#A4643E"), lw=11); rrect(cr, x - 340, y - 244, 680, 250, 8, H("#8A5238"), lw=11); [rrect(cr, x + q, y - 210, 190, 170, 8, H("#9A6044"), lw=8) for q in (-310, 120)]
    if placa: poly(cr, [(x - 170, y - 300), (x + 170, y - 300), (x + 150, y - 372), (x - 150, y - 372)], H("#F2C230"), lw=10); texto(cr, placa, x, y - 316, 50, B.LINHA)


# ================================================================ o esperto
def noite73(cr, t, d, facho=1.0, txt="ESPERTO"):
    """cidade de noite com o holofote do primo na nuvem."""
    ceu_(cr, "#141A4A", "#3E3F86"); estrelas69(cr, 34, 60, 900); circ(cr, 910, 240, 84, H("#FFF1C4"), lw=9); circ(cr, 946, 214, 70, H("#1D235A"), stroke=False)
    if facho > .02: cr.new_path(); cr.move_to(300, 1560); cr.line_to(190, 760); cr.line_to(890, 700); cr.line_to(380, 1560); cr.close_path(); cr.set_source_rgba(1, .95, .62, .34 * facho); cr.fill()
    [circ(cr, a, b, r, H("#8C8FC4" if facho < .5 else "#F7E6A0"), lw=9) for a, b, r in ((250, 640, 120), (420, 560, 150), (620, 560, 160), (800, 640, 130))]; [circ(cr, a, b, r - 6, H("#8C8FC4" if facho < .5 else "#F7E6A0"), stroke=False) for a, b, r in ((250, 640, 120), (420, 560, 150), (620, 560, 160), (800, 640, 130))]; rrect(cr, 160, 620, 750, 142, 66, H("#8C8FC4" if facho < .5 else "#F7E6A0"), stroke=False)
    if facho > .5: tag73(cr, 530, 520, txt, 1.25, .03 * sen(t * 5), "#2A2140", "#FFE58A")
    for i in range(9): h = 300 + (i * 137) % 260; q = -260 + i * 180; rrect(cr, q, 1560 - h, 172, h + 60, 4, H(("#2A2F66", "#343A78", "#242858")[i % 3]), lw=8); [rrect(cr, q + 26 + 66 * a, 1600 - h + 74 * b, 42, 44, 4, H("#FFE08A" if (i * 7 + a * 3 + b) % 3 else "#4A5096"), lw=5) for a in range(2) for b in range(int((h - 60) / 74))]
    rrect(cr, -320, 1560, 1740, 760, 2, H("#5A5480"), lw=10); rrect(cr, -320, 1600, 1740, 30, 0, H("#6E679A"), stroke=False)


def holofote73(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -90, -40, 180, 40, 10, H("#3A3454"), lw=10); cr.translate(0, -120); cr.rotate(-.32); rrect(cr, -74, -110, 148, 200, 30, H("#8892A6"), lw=11); ellipse(cr, 0, -112, 86, 30, H("#FFF1B8"), lw=10); cr.restore()


def carro_som73(cr, x, y, s=1.0, t=0.0):
    """carro de som de bairro: perua com quatro cornetas no teto e o cartaz. y = chao."""
    cr.save(); cr.translate(x, y + 5 * sen(t * 22)); cr.scale(s, s); q = 1 + .10 * abs(sen(t * 16)); rrect(cr, -250, -560, 500, 40, 8, H("#5A5E72"), lw=10)
    for i in range(4): X = -190 + i * 127; cr.save(); cr.translate(X, -620); cr.scale(q, q); rrect(cr, -56, -56, 112, 112, 14, H("#3A3454"), lw=10); circ(cr, 0, 0, 42, H("#6E6A8C"), lw=8); circ(cr, 0, 0, 16, H("#F7C948"), lw=6); cr.restore()
    cr.new_path(); cr.move_to(-330, -120); cr.line_to(-330, -300); cr.curve_to(-320, -470, -270, -520, -200, -520); cr.line_to(170, -520); cr.curve_to(240, -520, 280, -420, 300, -320); cr.line_to(380, -290); cr.line_to(390, -120); cr.close_path(); B.fill_stroke(cr, H("#F2C230"), lw=13)
    rrect(cr, -290, -470, 200, 150, 14, H("#CFEAF5"), lw=10); poly(cr, [(90, -470), (170, -470), (246, -326), (90, -326)], H("#CFEAF5"), lw=10); rrect(cr, -330, -170, 720, 56, 10, H("#C0432F"), lw=9); circ(cr, 350, -226, 24, H("#FFF6D0"), lw=8)
    [(circ(cr, a, -90, 78, H("#2F2B3E"), lw=11), circ(cr, a, -90, 32, H("#D9DEE8"), lw=8)) for a in (-200, 236)]; cr.restore()


# ================================================================ o Nino sem etiqueta
def hospital73(cr, t, d):
    """sala de parto: azulejo azul claro, foco redondo, aparelho com onda."""
    ceu_(cr, "#BFE3EE", "#E3F4F5"); [linha(cr, [(q, 700), (q, 1500)], H("#A5D3E0"), 6) for q in range(-300, 1420, 120)]; [linha(cr, [(-320, q), (1420, q)], H("#A5D3E0"), 6) for q in range(700, 1500, 120)]; rrect(cr, -320, 660, 1740, 44, 4, H("#6FB6C9"), lw=9)
    linha(cr, [(540, -20), (540, 120)], H("#8892A6"), 22); ellipse(cr, 540, 190, 300, 84, H("#F4F7FA"), lw=11); [circ(cr, 540 + q, 204, 34, H("#FFF6C4"), lw=8) for q in (-170, -58, 58, 170)]
    rrect(cr, 800, 840, 220, 190, 16, H("#4A5878"), lw=10); rrect(cr, 822, 862, 176, 118, 8, H("#16324A"), lw=7); o = (t * 260) % 176; linha(cr, [(826, 920), (870, 920), (884, 884), (904, 960), (922, 920), (994, 920)], H("#7CFFB0"), 7); circ(cr, 826 + o, 920, 8, (1, 1, 1), stroke=False); rrect(cr, 890, 1030, 40, 470, 6, H("#C9D3E0"), lw=8)
    S.piso(cr, 1500, "#D3ECEB", "#BCDFE2", 190, 130, 5); rrect(cr, -320, 1480, 1740, 34, 4, (1, 1, 1), lw=8)


def corredor_esp73(cr, t, d, no=None):
    """hall com papel de folha e um espelho de corpo inteiro (no = o que aparece dentro)."""
    ceu_(cr, "#F2D7A8", "#F8E7C8"); [(cr.save(), cr.translate(a, b), cr.rotate(.7), ellipse(cr, 0, 0, 30, 13, H("#E6C48A"), stroke=False), cr.rotate(-1.4), ellipse(cr, 26, -10, 30, 13, H("#E6C48A"), stroke=False), cr.restore()) for i, a in enumerate(range(-280, 1400, 170)) for b in range(120 + 90 * (i % 2), 1460, 190)]
    tabuas(cr, 1500, "#B9774A", 4); rodape(cr, 1500, "#FFFFFF"); rrect(cr, 250, 330, 580, 1210, 60, H("#C98A4E"), lw=13); rrect(cr, 292, 372, 496, 1126, 40, H("#CFE9F2"), lw=9)
    cr.save(); cr.new_path(); rrect(cr, 292, 372, 496, 1126, 40, H("#CFE9F2"), stroke=False); cr.rectangle(296, 376, 488, 1118); cr.clip(); no and no(cr, t, d); poly(cr, [(300, 900), (560, 372), (640, 372), (300, 1070)], (1, 1, 1), stroke=False, alfa=.30); cr.restore()


def calcada73(cr, t, d):
    """calcada da esquina: muro de tijolinho pintado, poste, hidrante."""
    ceu_(cr, "#FFD9A0", "#FFEFD0"); X.nuvens(240, 2, 18)(cr, t, d); rrect(cr, -320, 640, 1740, 840, 2, H("#E58A6B"), lw=11); [rrect(cr, -330 + i * 150 + 75 * (j % 2), 660 + j * 74, 138, 62, 6, H("#D97B5C" if (i * 3 + j) % 4 else "#EFA083"), stroke=False) for j in range(11) for i in range(13)]; rrect(cr, -330, 606, 1760, 56, 8, H("#F7EBD8"), lw=10)
    rrect(cr, -320, 1480, 1740, 150, 2, H("#E3DACB"), lw=10); [linha(cr, [(q, 1484), (q - 30, 1626)], H("#C9BCA6"), 7) for q in range(-280, 1420, 210)]; rrect(cr, -320, 1630, 1740, 44, 2, H("#C9BCA6"), lw=9); rrect(cr, -320, 1674, 1740, 700, 2, H("#7E7C94"), lw=9)
    x = 150; rrect(cr, x - 46, 1330, 92, 180, 20, H("#D9433B"), lw=11); rrect(cr, x - 64, 1310, 128, 40, 14, H("#D9433B"), lw=10); circ(cr, x, 1296, 40, H("#D9433B"), lw=10); [circ(cr, x + l * 62, 1410, 24, H("#F7C948"), lw=8) for l in (-1, 1)]; rrect(cr, x - 62, 1496, 124, 30, 8, H("#B8352E"), lw=9)


def cachorro73(cr, x, y, s=1.0, t=0.0, tag="BONZINHO", pata=0.0, olha=0.0, vira=1, feliz=1.0):
    """vira-lata caramelo sentado, de lingua pra fora e rabo abanando. y = chao; pata 0..1 = levanta a da frente."""
    cr.save(); cr.translate(x, y); cr.scale(s * vira, s); c, c2 = H("#D9954E"), H("#F6E2C0"); a = .6 * sen(t * 19) * feliz; cr.save(); cr.translate(-120, -60); cr.rotate(-1.0 + a); B._tubo(cr, [(0, 0), (-60, -36), (-104, -96)], 34, c); cr.restore()
    ellipse(cr, -20, -120, 128, 140, c, lw=12); ellipse(cr, 40, -110, 62, 96, c2, stroke=False); ellipse(cr, -84, -28, 74, 40, c, lw=11)
    rrect(cr, 30, -150, 46, 150, 22, c, lw=10); ellipse(cr, 56, -10, 40, 22, c2, lw=9)
    if pata > .02: B._tubo(cr, [(86, -150), (150, -150 - 40 * pata), (190, -170 - 90 * pata)], 44, c); circ(cr, 196, -178 - 90 * pata, 27, c2, lw=9)
    else: rrect(cr, 84, -150, 46, 150, 22, c, lw=10); ellipse(cr, 112, -10, 40, 22, c2, lw=9)
    hx, hy = 46, -320 + 5 * sen(t * 9); [(cr.save(), cr.translate(hx + l * 92, hy - 50), cr.rotate(l * .35 + .05 * sen(t * 9 + l)), ellipse(cr, l * 8, 46, 36, 74, H("#A8683C"), lw=11), cr.restore()) for l in (-1, 1)]; ellipse(cr, hx, hy, 112, 104, c, lw=12); ellipse(cr, hx, hy + 44, 66, 50, c2, lw=9); ellipse(cr, hx, hy + 14, 26, 18, B.LINHA, stroke=False)
    [(ellipse(cr, hx + l * 46, hy - 28, 26, 30, (1, 1, 1), lw=8), circ(cr, hx + l * 46 + 10 * olha, hy - 24, 15, H("#3A2418"), stroke=False), circ(cr, hx + l * 46 + 10 * olha - 5, hy - 30, 5, (1, 1, 1), stroke=False)) for l in (-1, 1)]; linha(cr, [(hx - 30, hy + 52), (hx, hy + 64), (hx + 30, hy + 52)], B.LINHA, 9); feliz > .5 and (ellipse(cr, hx + 6, hy + 88 + 4 * sen(t * 17), 19, 28, H("#F07E92"), lw=8))
    if tag: [linha(cr, [(hx - 74, hy + 84), (hx, hy + 128), (hx + 74, hy + 84)], q, lw) for q, lw in ((B.LINHA, 14), (H(CORDAO), 6))]; cr.save(); cr.translate(hx, hy + 122); _desvira(cr); tag73(cr, 0, 0, tag, .74, .07 * sen(t * 8)); cr.restore()
    cr.restore()


# ================================================================ escola
def portao73(cr, t, d, luz=None, txt="", abre=0.0):
    """entrada da escola com portico que le etiqueta. luz: None, 'ok' ou 'erro'."""
    ceu_(cr, "#8FD8E8", "#E3F6F2"); X.nuvens(240, 2, 20)(cr, t, d); rrect(cr, -320, 420, 1740, 1080, 2, H("#F4C95D"), lw=11); [rrect(cr, -320, q, 1740, 26, 0, H("#EAB944"), stroke=False) for q in range(520, 1480, 150)]; rrect(cr, 150, 470, 780, 124, 16, H("#3E6EA8"), lw=11); texto(cr, "ESCOLA", 540, 566, 104, (1, 1, 1)); [janela(cr, q, 690, 170, 250) for q in (-170, 30, 880, 1080)]
    rrect(cr, 270, 700, 540, 800, 10, H("#2F4F6A"), lw=11); rrect(cr, 296, 726, 488, 774, 6, H("#8FB3C9"), stroke=False); poly(cr, [(296, 1500), (784, 1500), (690, 1240), (390, 1240)], H("#DDE7EC"), stroke=False)
    c = {"ok": "#5FD06B", "erro": "#EE4B3E"}.get(luz, "#AEB8C6"); [rrect(cr, q, 760, 74, 760, 16, H("#F4F7FA"), lw=11) for q in (226, 780)]; rrect(cr, 212, 690, 656, 124, 24, H("#F4F7FA"), lw=11); rrect(cr, 330, 712, 420, 80, 12, H("#1E2A3E"), lw=8); txt and texto(cr, txt, 540, 772, 60, H(c)); [circ(cr, q, 752, 27, H(c), lw=8) for q in (276, 804)]; [circ(cr, q, 960 + i * 120, 14, H(c), lw=6) for q in (263, 817) for i in range(4)]
    rrect(cr, -320, 1500, 1740, 800, 2, H("#D9CDB8"), lw=10); [linha(cr, [(540 + q * 60, 1500), (540 + q * 190, 2300)], H("#C4B59B"), 7) for q in range(-6, 7)]


def feixe73(cr, t, x0=290, x1=790, y0=900, y1=1400, cor=(1, .2, .2)):
    y = y0 + (y1 - y0) * (.5 + .5 * sen(t * 13)); cr.set_source_rgba(*cor, .22); cr.rectangle(x0, y - 60, x1 - x0, 120); cr.fill(); linha(cr, [(x0, y), (x1, y)], cor, 11)


def carteira73(cr, x, y, s=1.0, cor="#F2A54A"):
    """carteira vista de frente; y = chao; o tampo fica em y - 250*s."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(l * 104, -240), (l * 118, 0)], H("#5A6A8C"), 17) for l in (-1, 1)]; rrect(cr, -150, -270, 300, 44, 12, H(cor), lw=11); rrect(cr, -124, -228, 248, 50, 6, esc(H(cor), .28), lw=9); cr.restore()


def aula73(cr, t, d, lousa=None):
    """sala azul com lousa verde, relogio, alfabeto e chao de taco."""
    ceu_(cr, "#9CCBE8", "#CFE8F2"); rrect(cr, -320, 1120, 1740, 360, 2, H("#F7EAD0"), lw=10); rrect(cr, 110, 330, 860, 520, 16, H("#C98A4E"), lw=12); rrect(cr, 142, 362, 796, 456, 6, H("#3F7F6A"), lw=9); lousa and lousa(cr, t, d); rrect(cr, 420, 836, 240, 26, 8, H("#E5B070"), lw=8)
    [(rrect(cr, -150 + i * 116, 170, 96, 96, 12, H(("#F28FB0", "#F7C948", "#8FD3B8", "#F2913D", "#B79AE8")[i % 5]), lw=8), texto(cr, "ABCDEFGHIJKL"[i], -102 + i * 116, 246, 74, (1, 1, 1))) for i in range(12)]; tabuas(cr, 1480, "#C98A4E", 4); rodape(cr, 1480, "#FFFFFF")


def corredor73(cr, t, d, dentro=None):
    """corredor da escola com armarios e a janelinha da sala."""
    ceu_(cr, "#B9E0C9", "#DDF1E3"); [(rrect(cr, -310 + i * 150, 640, 142, 840, 8, H(("#4FA3E3", "#3E8CC9")[i % 2]), lw=9), [linha(cr, [(-280 + i * 150, 700 + j * 24), (-206 + i * 150, 700 + j * 24)], H("#2E6EA8"), 7) for j in range(4)], circ(cr, -196 + i * 150, 1080, 10, H("#F7C948"), lw=5)) for i in range(4)]
    rrect(cr, 330, 420, 460, 1070, 8, H("#C98A4E"), lw=12); rrect(cr, 366, 456, 388, 1034, 6, H("#B0703E"), lw=9); rrect(cr, 420, 540, 280, 330, 12, H("#CFEAF5"), lw=11); cr.save(); cr.rectangle(426, 546, 268, 318); cr.clip(); dentro and dentro(cr, t, d); cr.restore(); circ(cr, 720, 1010, 17, H("#F7C948"), lw=8); rrect(cr, 850, 560, 240, 170, 10, H("#FFF6E4"), lw=9); texto(cr, "SALA 5", 970, 668, 66, H("#C0432F"))
    S.piso(cr, 1490, "#E9E2D2", "#D6CBB4", 180, 120, 6); rrect(cr, -320, 1474, 1740, 30, 4, (1, 1, 1), lw=8)


def cadeirinha73(cr, x, y, s=1.0, cor="#E2553F", rot=0.0):
    """cadeira de escola de frente; y = chao."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [linha(cr, [(l * 74, -170), (l * 86, 0)], H("#8892A6"), 17) for l in (-1, 1)]; [linha(cr, [(l * 66, -170), (l * 66, -330)], H("#8892A6"), 15) for l in (-1, 1)]; rrect(cr, -92, -400, 184, 110, 24, H(cor), lw=11); rrect(cr, -100, -196, 200, 48, 18, H(cor), lw=11); cr.restore()


# ================================================================ cigana
def tenda73(cr, t, d):
    ceu_(cr, "#3A1F5E", "#6B3A8C"); [poly(cr, [(540, -260), (-420 + i * 214, 1500), (-313 + i * 214, 1500)], H("#5A2F7E"), stroke=False) for i in range(10)]; [estrela(cr, a, b, r * (1 + .15 * sen(t * 6 + a)), H("#F7C948"), stroke=False) for a, b, r in ((150, 260, 26), (330, 470, 18), (900, 300, 28), (760, 540, 16), (990, 640, 20), (90, 640, 18))]
    for l in (-1, 1): cr.new_path(); cr.move_to(540 + l * 900, -100); cr.line_to(540 + l * 330, -100); cr.curve_to(540 + l * 380, 500, 540 + l * 560, 900, 540 + l * 520, 1560); cr.line_to(540 + l * 900, 1560); cr.close_path(); B.fill_stroke(cr, H("#C0436A"), lw=13); [linha(cr, [(540 + l * (420 + q), -60), (540 + l * (560 + q * .5), 1500)], H("#9C2F55"), 8) for q in (60, 150)]
    rrect(cr, -320, 1520, 1740, 800, 2, H("#4A2A5E"), lw=10); ellipse(cr, 540, 1720, 620, 130, H("#8E3F6E"), lw=10)


def bola73(cr, x, y, r, t, dentro=None, chia=0.0):
    """bola de cristal; dentro = f(cr, t) desenhada com a origem no meio; chia 0..1 = chuvisco de TV sem sinal."""
    rrect(cr, x - r * .62, y + r * .80, r * 1.24, r * .42, 18, H("#F2C230"), lw=11); circ(cr, x, y, r, H("#BFE9F2"), lw=13); cr.save(); cr.new_path(); cr.arc(x, y, r - 7, 0, 6.3); cr.clip()
    if dentro: cr.save(); cr.translate(x, y); dentro(cr, t); cr.restore()
    if chia > .02: [(cr.set_source_rgba(*((1, 1, 1) if (i * 7 + int(t * 24) * 3) % 5 > 2 else (.2, .2, .3)), .75 * chia), cr.rectangle(x - r + (i * 97 + int(t * 24) * 53) % int(2 * r), y - r + (i * 61 + int(t * 24) * 31) % int(2 * r), 44, 13), cr.fill()) for i in range(120)]
    cr.set_source_rgba(1, 1, 1, .5); cr.new_path(); cr.arc(x, y, r * .78, 3.6, 4.6); cr.set_line_width(r * .09); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.restore()


# ================================================================ a procura
def quartinho73(cr, t, d, luz=None):
    """quartinho dos fundos: teto torto, caixas, bicicleta velha, teia. luz = (x, y, r) do facho da lanterna."""
    ceu_(cr, "#6B5A7E", "#8A7390"); poly(cr, [(-320, -300), (1420, -300), (1420, 340), (540, 90), (-320, 340)], H("#4E3F62"), lw=11); [poly(cr, [(540 + q * 60, 80 + abs(q) * 17), (540 + q * 60 + 34, 80 + abs(q) * 17), (540 + q * 250 + 34, -300), (540 + q * 250, -300)], H("#5E4C74"), lw=8) for q in (-6, -3, 0, 3, 6)]
    [linha(cr, [(-320, q), (1420, q)], H("#5E4E72"), 6) for q in range(460, 1480, 120)]; tabuas(cr, 1480, "#7A5A5E", 4)
    for x, y, w, h, c, tx in ((-120, 1490, 300, 240, "#B98A5A", "NATAL"), (-90, 1250, 240, 200, "#C99A68", "FIOS"), (860, 1490, 330, 280, "#B98A5A", "FRÁGIL"), (900, 1210, 250, 190, "#C99A68", "???")): rrect(cr, x, y - h, w, h, 6, H(c), lw=10); rrect(cr, x + w * .42, y - h, w * .16, h, 0, H("#E5CFA0"), stroke=False); texto(cr, tx, x + w / 2, y - h * .30, 50, H("#5A3A2C"))
    [linha(cr, [(1080, 380), (1080 - 260 * math.cos(a), 380 + 260 * sen(a))], H("#B7A9C6"), 4) for a in (.1, .5, .9, 1.3)]; [linha(cr, [(1080 - r * math.cos(a), 380 + r * sen(a)) for a in (.1, .5, .9, 1.3)], H("#B7A9C6"), 4) for r in (80, 150, 220)]


def berco73(cr, x, y, s=1.0, cor="#F6F1E6", velho=False, frente=True, t=0.0):
    """berco de madeira visto de frente; y = chao. frente = as grades da frente (chame 2 vezes para por alguem dentro)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H(cor)
    if not frente: rrect(cr, -330, -620, 660, 470, 40, esc(c, .12), lw=12); [rrect(cr, -286 + i * 82, -560, 26, 330, 10, esc(c, .22), lw=8) for i in range(8)]; rrect(cr, -310, -330, 620, 150, 26, H("#BFE3F2" if not velho else "#C9BBA6"), lw=10)
    else:
        [rrect(cr, l * 330 - 26, -650, 52, 650, 20, c, lw=12) for l in (-1, 1)]; [circ(cr, l * 330, -664, 34, c, lw=11) for l in (-1, 1)]; rrect(cr, -330, -390, 660, 48, 16, c, lw=11); rrect(cr, -330, -150, 660, 60, 16, c, lw=11); [rrect(cr, -282 + i * 78, -350, 26, 210, 8, c, lw=9) for i in range(8)]
        if velho: [linha(cr, p, H("#B7A9C6"), 5) for p in ([(-330, -640), (-190, -390)], [(-330, -560), (-230, -390)], [(-304, -600), (-240, -500), (-210, -420)])]; poly(cr, [(120, -372), (190, -380), (170, -350)], H("#C9BBA6"), stroke=False)
    cr.restore()


def mobile73(cr, x, y, s=1.0, t=0.0):
    """mobile de berco: lua, estrela, nuvem e aviaozinho girando."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(0, -500), (0, 0)], B.LINHA, 8); ellipse(cr, 0, 0, 230, 40, H("#F28FB0"), lw=10)
    for i in range(4):
        a = i * 1.5708 + t * .9; X, z = 210 * math.cos(a), sen(a); Y = 30 * z; h = 130 + 20 * (i % 2); linha(cr, [(X, Y), (X, Y + h)], B.LINHA, 5); q = .86 + .16 * z
        if i == 0: circ(cr, X, Y + h + 30, 42 * q, H("#F7C948"), lw=8)
        elif i == 1: estrela(cr, X, Y + h + 30, 50 * q, H("#8E7CC9"), stroke=True)
        elif i == 2: [circ(cr, X + u, Y + h + 30, 30 * q, (1, 1, 1), lw=7) for u in (-28, 28)]; circ(cr, X, Y + h + 18, 36 * q, (1, 1, 1), lw=7); ellipse(cr, X, Y + h + 32, 46 * q, 20, (1, 1, 1), stroke=False)
        else: circ(cr, X, Y + h + 30, 40 * q, H("#6BC2B4"), lw=8)
    cr.restore()


def embaixo73(cr, t, d, rosto=None):
    """o ponto de vista de baixo da cama: estrado em cima, colcha pendurada, bagunca no escuro e a luz do quarto la fora."""
    ceu_(cr, "#FFE3B8", "#FFF1D6"); rrect(cr, -320, 1180, 1740, 1200, 0, H("#D9A06B"), stroke=False); [linha(cr, [(540 + q * 90, 1180), (540 + q * 330, 2200)], H("#B97F4C"), 8) for q in range(-6, 7)]; rosto and rosto(cr, t, d)
    rrect(cr, -320, -300, 1740, 760, 2, H("#4A3A5E"), lw=12); [rrect(cr, -320 + i * 210, 330, 120, 150, 8, H("#6B5478"), lw=10) for i in range(9)]; cr.new_path(); cr.move_to(-320, 470); [cr.curve_to(-320 + i * 145 + 40, 470 + 110, -320 + i * 145 + 105, 470 + 110, -320 + (i + 1) * 145, 470) for i in range(12)]; cr.line_to(1420, 440); cr.line_to(-320, 440); cr.close_path(); B.fill_stroke(cr, H("#E26A6A"), lw=11)
    cr.set_source_rgba(.10, .06, .22, .34); cr.rectangle(-320, 1300, 1740, 1200); cr.fill()


def poeirinha73(cr, x, y, s, t, sem=0.0):
    """bolota de poeira com olhos."""
    cr.save(); cr.translate(x, y - 6 * abs(sen(t * 9 + sem))); cr.scale(s, s); [linha(cr, [(0, 0), (92 * math.cos(a), 78 * sen(a))], H("#8C8498"), 9) for a in [i * .42 for i in range(15)]]; circ(cr, 0, 0, 66, H("#A79FB3"), lw=9); [(circ(cr, l * 24, -8, 18, (1, 1, 1), lw=6), circ(cr, l * 24 + 5 * sen(t * 3 + sem), -6, 9, B.LINHA, stroke=False)) for l in (-1, 1)]; cr.restore()


def mini73(cr, x, y, s, rot, i, t=0.0, tag=None):
    """fotinho polaroid de familia (i = o que tem nela)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -120, -140, 240, 290, 8, H("#FFFDF4"), lw=11); c = ("#BFE3F2", "#FFE08A", "#F9B8C8", "#CFE8B8", "#D9CCF2")[i % 5]; rrect(cr, -100, -120, 200, 200, 4, H(c), lw=8); k = i % 5; cr.save(); cr.rectangle(-97, -117, 194, 194); cr.clip()
    if k == 0: circ(cr, 40, -70, 26, H("#FFD84D"), lw=6); rrect(cr, -100, 20, 200, 80, 0, H("#4FA3E3"), lw=6)
    elif k == 1: rrect(cr, -60, -10, 120, 70, 8, H("#F28FB0"), lw=7); [rrect(cr, q, -40, 12, 32, 3, H("#4FA3E3"), lw=5) for q in (-34, -4, 26)]
    elif k == 2: ellipse(cr, 0, 20, 52, 46, H("#D9954E"), lw=7); [circ(cr, q, 8, 6, B.LINHA, stroke=False) for q in (-16, 16)]; ellipse(cr, 0, 26, 9, 6, B.LINHA, stroke=False)
    elif k == 3: [(circ(cr, q, -14, 28, H(p), lw=7), rrect(cr, q - 32, 14, 64, 90, 18, H(c_), lw=7)) for q, p, c_ in ((-44, "#E3A277", "#3E9E98"), (44, "#C98E66", "#7DBB6A"))]
    else: circ(cr, 0, 0, 46, H("#E3A277"), lw=8); circ(cr, 0, -38, 24, H("#4B2E22"), lw=7); [circ(cr, q, 2, 6, B.LINHA, stroke=False) for q in (-15, 15)]
    cr.restore(); cr.restore()


def gaveta73(cr, t, d, abre=1.0):
    """gaveta vista de cima, abarrotada de foto: a comoda fica no alto e a gaveta vem pra baixo."""
    y = 330 + 1250 * abre; ceu_(cr, "#E8C79A", "#D9B07C"); [linha(cr, [(q, 0), (q + 30, 2300)], H("#CFA670"), 7) for q in range(-300, 1420, 150)]
    rrect(cr, 24, -300, 1032, y + 340, 14, H("#6E3F2A"), lw=11); cr.save(); cr.rectangle(30, -300, 1020, y + 320); cr.clip(); [mini73(cr, 90 + (i * 283) % 940, y - 150 - (i * 197) % 1500, 1.25, .5 * sen(i * 3.7), i, t) for i in range(28)]; cr.restore()
    [rrect(cr, q, -300, 40, y + 340, 8, H("#8A5238"), lw=11) for q in (0, 1040)]; rrect(cr, -30, y - 10, 1140, 96, 22, H("#B9774A"), lw=13); rrect(cr, 400, y + 56, 280, 50, 24, H("#F2C230"), lw=12); rrect(cr, -320, -400, 1740, 560, 4, H("#C98A4E"), lw=13); rrect(cr, -320, 130, 1740, 56, 8, H("#A8683C"), lw=11)


def escuro73(cr, x, y, r, a=.78):
    """breu com um furo de luz macio em (x, y)."""
    cr.push_group(); cr.set_source_rgba(.06, .04, .17, a); cr.paint(); cr.set_operator(cairo.OPERATOR_DEST_OUT); g = cairo.RadialGradient(x, y, r * .72, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0); cr.set_source(g); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER); cr.pop_group_to_source(); cr.paint()


def verso_foto73(cr, x, y, w, h, rot, txt): cr.save(); cr.translate(x, y); cr.rotate(rot); rrect(cr, -w / 2, -h / 2, w, h, 14, H("#FFFDF4"), lw=13); texto(cr, txt, 0, 40, w * .27, H("#5A4F7A")); linha(cr, [(-w * .34, 70), (w * .34, 66)], H("#C0432F"), 9); cr.restore()


def chupeta73(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.arc(0, 54, 40, 0, 6.3); cr.set_line_width(26); cr.set_source_rgb(*B.LINHA); cr.stroke(); cr.new_path(); cr.arc(0, 54, 40, 0, 6.3); cr.set_line_width(12); cr.set_source_rgb(*H("#F7C948")); cr.stroke(); ellipse(cr, 0, 0, 62, 30, H("#4FA3E3"), lw=10); ellipse(cr, 0, -48, 24, 34, H("#F2C27A"), lw=9); cr.restore()


def mamadeira73(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -40, -70, 80, 150, 20, (1, 1, 1), lw=10); rrect(cr, -34, 0, 68, 74, 16, H("#CFE9F2"), stroke=False); rrect(cr, -46, -98, 92, 34, 10, H("#F28FB0"), lw=9); ellipse(cr, 0, -116, 17, 24, H("#F2C27A"), lw=8); cr.restore()


def meia73(cr, x, y, s=1.0, rot=0.0, cor="#E2553F"): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-34, -90); cr.line_to(34, -90); cr.line_to(34, 10); cr.curve_to(100, 20, 110, 74, 60, 78); cr.line_to(-10, 78); cr.curve_to(-40, 74, -34, 30, -34, -90); cr.close_path(); B.fill_stroke(cr, H(cor), lw=10); rrect(cr, -40, -106, 80, 32, 8, (1, 1, 1), lw=8); cr.restore()


# ================================================================ a foto do dia em que ele nasceu
def quarto_mat73(cr, t, d):
    """quarto de maternidade (o que se ve dentro da foto): rosa claro, cortina, balao 'E MENINO'."""
    ceu_(cr, "#F7C9CF", "#FCE3DD"); [rrect(cr, -320 + i * 200, 0, 100, 1500, 0, H("#F5BEC6"), stroke=False) for i in range(9)]; janela(cr, 640, 330, 330, 420, cort="#7FC4B8"); linha(cr, [(230, 760), (190, 1300)], B.LINHA, 5); ellipse(cr, 230, 600, 140, 160, H("#4FA3E3"), lw=11); texto(cr, "É", 230, 590, 78, (1, 1, 1)); texto(cr, "MENINO", 230, 652, 54, (1, 1, 1)); ellipse(cr, 186, 530, 24, 36, (1, 1, 1), stroke=False, alfa=.45); rrect(cr, -320, 1480, 1740, 800, 2, H("#EBD8C4"), lw=10)


def cama_mat73(cr, x, y, s=1.0):
    """cama de hospital de lado para a frente: cabeceira + colcha; y = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -330, -760, 660, 430, 40, H("#E9EEF4"), lw=12); rrect(cr, -270, -700, 540, 250, 60, (1, 1, 1), lw=10); cr.restore()


def colcha73(cr, x, y, s=1.0, cor="#8FD3C8"): cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-350, -390); cr.curve_to(-200, -440, 200, -440, 350, -390); cr.line_to(390, 0); cr.line_to(-390, 0); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); rrect(cr, -366, -404, 732, 74, 30, (1, 1, 1), lw=11); [linha(cr, [(q, -300), (q * 1.1, -20)], esc(H(cor), .16), 7) for q in (-220, -80, 80, 220)]; cr.restore()


def polaroid73(cr, x, y, w, h, rot, dentro, t=0.0, leg=None, s=1.0):
    """foto grande; dentro(cr, t) desenha no sistema do video (o recorte cuida do resto)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -w / 2 - 44, -h / 2 - 44, w + 88, h + 200, 16, H("#FFFDF4"), lw=14); cr.save(); cr.rectangle(-w / 2, -h / 2, w, h); cr.clip(); k = max(w / 1080, h / 1920); cr.scale(k, k); cr.translate(-540, -960); dentro(cr, t); cr.restore(); cr.new_path(); cr.rectangle(-w / 2, -h / 2, w, h); cr.set_source_rgb(*B.LINHA); cr.set_line_width(11); cr.stroke(); leg and texto(cr, leg, 0, h / 2 + 108, 78, H("#5A4F7A")); cr.restore()


# ================================================================ sala, bolsa
def sala73(cr, t, d):
    """sala mostarda com estante de planta, tabua de passar e tapete."""
    ceu_(cr, "#F2B75A", "#F8D48E"); [circ(cr, -260 + i * 150 + 75 * (j % 2), 160 + j * 150, 15, H("#EBA944"), stroke=False) for j in range(8) for i in range(12)]; janela(cr, 640, 330, 350, 440, cort="#C0432F")
    [rrect(cr, 40, q, 430, 34, 8, H("#8A5238"), lw=10) for q in (520, 800)]; [(rrect(cr, 70 + i * 52, 520 - h, 44, h, 5, H(c), lw=8)) for i, (h, c) in enumerate(((150, "#4FA3E3"), (180, "#E2553F"), (130, "#7DBB6A"), (166, "#8E7CC9")))]; [(poly(cr, [(q - 52, 730), (q + 52, 730), (q + 38, 800), (q - 38, 800)], H(c), lw=9), [(cr.save(), cr.translate(q, 730), cr.rotate(a), ellipse(cr, 0, -62, 20, 62, H("#5FAE62"), lw=8), cr.restore()) for a in (-.8, -.3, .3, .8)]) for q, c in ((140, "#E2703A"), (360, "#F7F0E2"))]; circ(cr, 372, 440, 70, H("#F7F0E2"), lw=9); linha(cr, [(372, 440), (372, 396)], B.LINHA, 9); linha(cr, [(372, 440), (404, 456)], B.LINHA, 9)
    tabuas(cr, 1480, "#9A5F3E", 4); rodape(cr, 1480, "#FFF6E4"); ellipse(cr, 540, 1740, 620, 120, H("#3E9E98"), lw=11); ellipse(cr, 540, 1740, 510, 90, H("#5FB8B0"), stroke=False)


def bolsa73(cr, x, y, s=1.0, abre=0.0, cor="#C0436A", t=0.0, luz=0.0):
    """a bolsa da mae: alca, ziper dourado, chaveiro. (x, y) = meio do fundo. abre 0..1."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); c = H(cor); g = 90 * abre
    for q, lw in ((B.LINHA, 58), (esc(c, .22), 32)): cr.new_path(); cr.move_to(-150, -430); cr.curve_to(-170, -780, 170, -780, 150, -430); cr.set_source_rgb(*q); cr.set_line_width(lw); cr.stroke()
    if abre > .05: ellipse(cr, 0, -440, 250, 26 + g, H("#3A1F3E"), lw=12); luz > .05 and [poly(cr, [(q * .3, -440), (q - 46, -1300), (q + 46, -1300)], (1, .93, .6), stroke=False, alfa=.30 * luz) for q in (-330, -120, 110, 320)]
    cr.new_path(); cr.move_to(-250, -440); cr.curve_to(-250, -440 + g * 1.2, 250, -440 + g * 1.2, 250, -440); cr.curve_to(300, -240, 316, -90, 290, -30); cr.curve_to(276, 4, -276, 4, -290, -30); cr.curve_to(-316, -90, -300, -240, -250, -440); cr.close_path(); B.fill_stroke(cr, c, lw=14)
    n = 15; [rrect(cr, -236 + i * 472 / n, -432 + g * 1.0 * (1 - ((i - 7) / 7.6) ** 2) * .82, 22, 18, 4, H("#F2C230"), lw=5) for i in range(n)]; rrect(cr, -120, -250, 240, 150, 22, esc(c, .16), lw=10); circ(cr, 0, -250, 17, H("#F2C230"), lw=8); poly(cr, [(-210, 40 * abre - 420), (-250, -340 + 40 * abre), (-190, -340 + 40 * abre)], H("#F7C948"), lw=8) if abre < .9 else None; [linha(cr, [(-250 + i * 40, -60), (-228 + i * 40, -60)], cla(c, .35), 7) for i in range(13)]; cr.restore()


def dentro_bolsa73(cr, t, d, desce=0.0):
    """a bolsa por dentro, que nem caverna: forro de bolinha, chave pendurada, batom, camadas de papel por ano. desce = px que ja desceu."""
    ceu_(cr, "#5A2445", "#7A3560"); cr.save(); cr.translate(0, -desce); [circ(cr, -280 + i * 150 + 75 * (j % 2), -200 + j * 150, 22, H("#8E4470"), stroke=False) for j in range(34) for i in range(12)]
    for l in (-1, 1): cr.new_path(); cr.move_to(540 + l * 900, -400); cr.line_to(540 + l * 400, -400); [cr.curve_to(540 + l * (360 + 70 * (j % 2)), -300 + j * 260, 540 + l * (470 - 60 * (j % 2)), -200 + j * 260, 540 + l * 410, -140 + j * 260) for j in range(20)]; cr.line_to(540 + l * 900, 5200); cr.close_path(); B.fill_stroke(cr, H("#A84E7E"), lw=13)
    cr.restore()


def camada73(cr, y, ano, cor, t=0.0, itens=()):
    """camada de notinhas de um ano, como terra em corte."""
    cr.new_path(); cr.move_to(-320, y + 1300); cr.line_to(-320, y); [cr.line_to(-320 + i * 60, y + 22 * sen(i * 1.9 + y) + (16 if i % 2 else -10)) for i in range(30)]; cr.line_to(1420, y + 1300); cr.close_path(); B.fill_stroke(cr, H(cor), lw=12); [(cr.save(), cr.translate(60 + (i * 251) % 1000, y + 130 + (i * 113) % 210 + 300 * (i // 7)), cr.rotate(.5 * sen(i * 2.3 + y)), rrect(cr, -56, -72, 112, 144, 4, H("#FFFDF4"), lw=8), [linha(cr, [(-34, -40 + q * 26), (30 - 14 * (q % 2), -40 + q * 26)], H("#B9B2C4"), 6) for q in range(4)], cr.restore()) for i in range(18)]; rrect(cr, 60, y + 40, 270, 120, 16, H("#3A1F3E"), lw=10); texto(cr, ano, 195, y + 132, 92, H("#FFE58A"))


def batom73(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -44, -30, 88, 200, 10, H("#2A2140"), lw=10); rrect(cr, -36, -84, 72, 70, 6, H("#F2C230"), lw=9); cr.new_path(); cr.move_to(-28, -84); cr.line_to(-28, -170); cr.line_to(28, -210); cr.line_to(28, -84); cr.close_path(); B.fill_stroke(cr, H("#D9293E"), lw=10); cr.restore()


def etiq_amassada73(cr, x, y, s=1.0, k=0.0, txt="", rot=0.0, t=0.0, rasgo=True, verso=False, w=None):
    """a etiqueta velha: k 0 = bolinha amassada, 1 = aberta (com vinco e cordao arrebentado)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if k < .5:
        q = 1 - .3 * k; pts = [(110 * q * (1 + .18 * sen(i * 2.7)) * math.cos(i * .628), 92 * q * (1 + .16 * sen(i * 4.1 + 1)) * sen(i * .628)) for i in range(10)]; poly(cr, pts, H(PAPEL), lw=11); [linha(cr, p, esc(H(PAPEL), .30), 7) for p in ([(-60, -30), (0, 6), (56, -26)], [(0, 6), (-18, 56)], [(-70, 26), (-18, 56), (44, 40)], [(20, -60), (0, 6)])]; linha(cr, [(-80, -50), (-140, -92), (-120, -140)], H(CORDAO), 9)
    else:
        cr.scale(1, .2 + .8 * min(1, (k - .5) * 2.2)); [linha(cr, p, c, lw) for p in ([(-14, -26), (-70, -110), (-40, -170)], [(14, -26), (64, -96), (110, -84)]) for c, lw in ((B.LINHA, 15), (H(CORDAO), 7))] if rasgo else None; tag73(cr, 0, 0, txt, 1.0, 0, "#F2D592", w=w, verso=verso)
        w = w or 64 + .70 * 60 * max(len(q) for q in txt.split("|")); [linha(cr, p, esc(H("#F2D592"), .20), 5) for p in ([(-w * .46, 60), (-w * .1, 34), (w * .2, 70), (w * .46, 40)], [(-w * .2, 6), (-w * .1, 34), (-w * .16, 160)], [(w * .2, 70), (w * .16, 176)])]
    cr.restore()


# ================================================================ igual ao pai, a vo, o irmao
def loja_puxe73(cr, t, d):
    """vitrine com porta de vidro onde esta escrito PUXE."""
    ceu_(cr, "#7FC4DA", "#BFE6EE"); rrect(cr, -320, 240, 1740, 1250, 2, H("#5A6FA8"), lw=12); rrect(cr, -320, 160, 1740, 110, 8, H("#3E4F82"), lw=11); texto(cr, "FERRAGENS", 540, 246, 96, H("#F7C948"))
    [rrect(cr, q, 420, 330, 1060, 8, H("#CFEAF5"), lw=12) for q in (-160, 910)]; rrect(cr, 210, 380, 660, 1110, 8, H("#3E4F82"), lw=13); rrect(cr, 262, 432, 556, 1010, 8, H("#D9F0F7"), lw=11); rrect(cr, 330, 640, 420, 170, 14, H("#E2453B"), lw=11); texto(cr, "PUXE", 540, 768, 140, (1, 1, 1)); rrect(cr, 760, 900, 34, 240, 14, H("#F2C230"), lw=9); rrect(cr, -320, 1490, 1740, 800, 2, H("#D9CDB8"), lw=10)


def antiga73(cr, t, d):
    """quarto antigo: papel de losango, lampada, cama de ferro e penteadeira (a cena vai em sepia)."""
    ceu_(cr, "#C9A878", "#DCC39A"); [poly(cr, [(a, b - 46), (a + 30, b), (a, b + 46), (a - 30, b)], H("#BC9864"), stroke=False) for j, b in enumerate(range(120, 1480, 120)) for a in range(-290 + 65 * (j % 2), 1420, 130)]; linha(cr, [(560, -20), (560, 210)], H("#6E4A3A"), 8); poly(cr, [(470, 290), (650, 290), (610, 200), (510, 200)], H("#8A5238"), lw=10); circ(cr, 560, 310, 34, H("#FFF1B8"), lw=8)
    rrect(cr, 700, 940, 420, 560, 10, H("#8A5238"), lw=12); ellipse(cr, 910, 760, 150, 190, H("#EADFC4"), lw=14); [circ(cr, q, 1130, 14, H("#D9B45A"), lw=7) for q in (820, 1000)]; tabuas(cr, 1500, "#8A6242", 4)


def quarto_bebe73(cr, t, d):
    """quartinho do irmao: verde menta, lua na parede, girafa, varal de roupinha."""
    ceu_(cr, "#A9DCCB", "#D8F1E4"); [(circ(cr, a, b, 13, H("#94CDB9"), stroke=False)) for i, a in enumerate(range(-280, 1420, 130)) for b in range(150 + 60 * (i % 2), 1460, 120)]; circ(cr, 190, 420, 120, H("#FFF1B8"), lw=10); circ(cr, 244, 384, 100, H("#B4E1D1"), stroke=False); janela(cr, 720, 380, 290, 380, cort="#F2913D")
    x = 960; B._tubo(cr, [(x, 1500), (x + 6, 1010)], 70, H("#F7C948")); ellipse(cr, x - 30, 960, 84, 54, H("#F7C948"), lw=10); [(linha(cr, [(x - 6 + q, 910), (x - 6 + q, 856)], H("#C98A3A"), 11), circ(cr, x - 6 + q, 850, 13, H("#C98A3A"), lw=6)) for q in (0, 40)]; circ(cr, x - 46, 946, 9, B.LINHA, stroke=False); [circ(cr, x + a, b, r, H("#C98A3A"), stroke=False) for a, b, r in ((-10, 1100, 16), (14, 1180, 20), (-8, 1270, 18), (12, 1360, 21))]
    tabuas(cr, 1500, "#D9A877", 4); rodape(cr, 1500, "#FFFFFF"); ellipse(cr, 540, 1740, 600, 110, H("#F7E3A8"), lw=11)


def rolo_tag73(cr, pts, larg, txts, t=0.0, tam=62):
    """etiqueta comprida demais, que desenrola pelo caminho pts (faixa de papel com as palavras)."""
    B._tubo(cr, pts, larg, H(PAPEL))


# ================================================================ miudezas
def tagao73(cr, x, y, txt, s, t, t0, dur=.20, cor=PAPEL, rot=0.0, tinta="#3A2A3A"):
    """etiqueta grande que vira de frente em t0 (segundos do plano): antes disso so se ve o verso."""
    u = min(1, max(0, (t - t0) / dur)); c = max(.05, abs(math.cos(u * 3.1416))); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(c, 1); tag73(cr, 0, 0, txt, s, 0, cor, tinta, 1.0, u < .5); cr.restore()


def ovo73(cr, x, y, s=1.0, k=0.0, rachado=True):
    """ovo de passarinho; k 0..1 = a tampa subindo; rachado=False = inteiro."""
    if not rachado: cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(-128, 10); cr.curve_to(-120, -130, -60, -196, 0, -196); cr.curve_to(60, -196, 120, -130, 128, 10); cr.curve_to(132, 110, 70, 160, 0, 160); cr.curve_to(-70, 160, -132, 110, -128, 10); cr.close_path(); B.fill_stroke(cr, H("#FFF6E0"), lw=11); [circ(cr, a, b, r, H("#F2C27A"), stroke=False) for a, b, r in ((-50, -100, 13), (30, -140, 10), (54, -60, 15), (-60, 50, 14), (40, 80, 16))]; cr.restore(); return
    cr.save(); cr.translate(x, y); cr.scale(s, s); z = [(-128, 0), (-86, -40), (-44, 4), (0, -38), (44, 4), (86, -40), (128, 0)]; c = H("#FFF6E0")
    if k < .98: cr.save(); cr.translate(150 * k, -420 * k); cr.rotate(1.2 * k); cr.new_path(); cr.move_to(*z[0]); [cr.line_to(*q) for q in z[1:]]; cr.curve_to(120, -130, 60, -196, 0, -196); cr.curve_to(-60, -196, -120, -130, -128, 0); cr.close_path(); B.fill_stroke(cr, c, lw=11); [circ(cr, a, b, r, H("#F2C27A"), stroke=False) for a, b, r in ((-50, -100, 13), (30, -140, 10), (54, -80, 15))]; cr.restore()
    cr.new_path(); cr.move_to(*z[0]); [cr.line_to(*q) for q in z[1:]]; cr.curve_to(132, 110, 70, 160, 0, 160); cr.curve_to(-70, 160, -132, 110, -128, 0); cr.close_path(); B.fill_stroke(cr, c, lw=11); [circ(cr, a, b, r, H("#F2C27A"), stroke=False) for a, b, r in ((-60, 60, 14), (40, 80, 16), (-6, 116, 10))]; cr.restore()


def guarda73(cr, x, y, s=1.0, cor="#4FA3E3", rot=0.0, abre=1.0):
    """guarda-chuva; (x, y) = a mao no cabo."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); linha(cr, [(0, 40), (0, -330)], B.LINHA, 20); linha(cr, [(0, 40), (0, -330)], H("#C98A4E"), 9); w = 60 + 210 * abre
    for i in range(4): a, b = -w + i * w / 2, -w + (i + 1) * w / 2; cr.new_path(); cr.move_to(0, -360); cr.curve_to(a * .7, -350, a, -260, a, -190 + 40 * (1 - abre)); cr.curve_to(a + w * .16, -226, b - w * .16, -226, b, -190 + 40 * (1 - abre)); cr.curve_to(b, -260, b * .7, -350, 0, -360); cr.close_path(); B.fill_stroke(cr, H(cor) if i % 2 else cla(H(cor), .35), lw=10)
    circ(cr, 0, -366, 11, B.LINHA, stroke=False); cr.restore()


def lupa73(cr, x, y, r, z, desenha, foco=None, cabo=1.0, cor="#C98A4E", clareia=.10):
    """lupa: redesenha a cena maior dentro do vidro. foco = o ponto da cena que cai no meio do vidro (padrao = embaixo dela)."""
    fx, fy = foco or (x, y); cr.save(); cr.new_path(); cr.arc(x, y, r, 0, 6.3); cr.clip(); cr.save(); cr.translate(x, y); cr.scale(z, z); cr.translate(-fx, -fy); desenha(cr); cr.restore(); cr.set_source_rgba(1, 1, 1, clareia); cr.paint(); cr.restore()
    for a, w in ((B.LINHA, 74), (H(cor), 52)): cr.new_path(); cr.move_to(x + r * .74, y + r * .74); cr.line_to(x + r * .74 + 300 * cabo, y + r * .74 + 300 * cabo); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_width(w); cr.set_source_rgb(*a); cr.stroke()
    for a, w in ((B.LINHA, 46), (H("#F2C230"), 26)): cr.new_path(); cr.arc(x, y, r, 0, 6.3); cr.set_line_width(w); cr.set_source_rgb(*a); cr.stroke()
    cr.new_path(); cr.arc(x, y, r * .80, 3.5, 4.4); cr.set_source_rgba(1, 1, 1, .7); cr.set_line_width(r * .07); cr.stroke()


def cadeirao73(cr, x, y, s=1.0, cor="#7A2E3A"):
    """cadeirao de couro de chefe, de frente; y = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -210, -760, 420, 620, 90, H(cor), lw=13); [circ(cr, a, b, 11, H("#F2C230"), lw=6) for a in (-110, 0, 110) for b in (-660, -540, -420)]; [rrect(cr, l * 236 - 40, -380, 80, 240, 30, esc(H(cor), .16), lw=12) for l in (-1, 1)]; cr.restore()


def boia73(cr, x, y, s=1.0, frente=True):
    """boia de braco: metade de tras ou da frente (chame as duas, com o boneco no meio)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); a0, a1 = (0, 3.1416) if frente else (3.1416, 6.2832)
    for c, w in ((B.LINHA, 74), (H("#E2553F"), 52)): cr.save(); cr.scale(1, .34); cr.new_path(); cr.arc(0, 0, 150, a0, a1); cr.restore(); cr.set_line_width(w); cr.set_source_rgb(*c); cr.set_line_cap(cairo.LINE_CAP_BUTT); cr.stroke()
    for i in range(3 if frente else 2): a = a0 + (i + .5) * (a1 - a0) / (3 if frente else 2); cr.save(); cr.scale(1, .34); cr.new_path(); cr.arc(0, 0, 150, a - .2, a + .2); cr.restore(); cr.set_line_width(52); cr.set_source_rgb(1, 1, 1); cr.stroke()
    cr.restore()


def lanterna73(cr, t, k=1.0):
    """lanterna de cabeca (no referencial da testa): faixa e luz."""
    rrect(cr, -112, -74, 224, 30, 10, H("#E2553F"), lw=8); rrect(cr, -42, -96, 84, 70, 18, H("#3A3454"), lw=9); circ(cr, 0, -61, 25, H("#FFF6C4") if val(k, t) > .5 else H("#8A86A0"), lw=8)


def fachada73(cr, t, d):
    """a casa do Nino por fora, de noite, com a janela do quarto aberta."""
    ceu_(cr, "#20265E", "#464A92"); estrelas69(cr, 24, 60, 420); rrect(cr, -320, 330, 1740, 1190, 2, H("#6E6BB0"), lw=11); [linha(cr, [(-320, q), (1420, q)], H("#625FA2"), 7) for q in range(430, 1520, 92)]; rrect(cr, -340, 270, 1780, 84, 6, H("#4A3F7A"), lw=11)
    rrect(cr, 250, 480, 580, 520, 10, H("#F7E6A0"), lw=14); rrect(cr, 280, 510, 520, 460, 6, H("#FFD98A"), stroke=False); [rrect(cr, q, 470, 170, 540, 8, H("#3F9E8E"), lw=12) for q in (70, 840)]; [linha(cr, [(q + 26, 510 + j * 46), (q + 144, 510 + j * 46)], H("#2E7F72"), 8) for q in (70, 840) for j in range(11)]


def peitoril73(cr): rrect(cr, 220, 980, 640, 50, 10, H("#FFF6E4"), lw=12); rrect(cr, -320, 1520, 1740, 800, 2, H("#4A4672"), lw=10); [rrect(cr, q, 1750, 190, 26, 6, H("#8E8AB8"), stroke=False) for q in range(-280, 1420, 330)]


def janelao73(cr, t, d, gente=()):
    """vidro do bercario com a parentada do outro lado."""
    rrect(cr, 120, 400, 840, 560, 14, H("#7A6A86"), lw=12); rrect(cr, 150, 430, 780, 500, 6, H("#BFE0EA"), lw=9); cr.save(); cr.rectangle(155, 435, 770, 490); cr.clip(); [q.desenhar(cr, t, d) for q in gente]; [poly(cr, [(a, 940), (a + 200, 420), (a + 260, 420), (a + 60, 940)], (1, 1, 1), stroke=False, alfa=.20) for a in (180, 560)]; cr.restore(); rrect(cr, 100, 940, 880, 44, 10, (1, 1, 1), lw=10)


def jato73(cr, x, y, q, s, t, larg=1.0, alt=1.0):
    """esguicho de lagrima: sai do olho, faz um arco e cai. q = lado (-1 ou 1)."""
    pts = [(x + q * s * (46 + 300 * larg * u), y + s * alt * (-14 - 430 * u + 860 * u * u)) for u in [i / 18 for i in range(19)]]
    for c, w in ((B.LINHA, 40), (H("#7CC4F2"), 24)): cr.new_path(); [cr.line_to(*p) for p in pts]; cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(w * s); cr.set_source_rgb(*c); cr.stroke()
    cr.new_path(); [cr.line_to(a, b - 4 * s) for a, b in pts]; cr.set_dash([26 * s, 46 * s], -t * 900 * s); cr.set_line_width(7 * s); cr.set_source_rgba(1, 1, 1, .9); cr.stroke(); cr.set_dash([])
    X_, Y_ = pts[-1]; [ellipse(cr, X_ + s * 70 * math.cos(a) * u, Y_ - s * (90 * u - 150 * u * u) - 6, 12 * s, 15 * s, H("#7CC4F2"), lw=5) for i, a in enumerate((.3, 1.1, 2.0, 2.8)) for u in [(t * 2.6 + i * .27) % 1]]


def travesseiro73(cr, x, y, s=1.0, t=0.0, cor="#FFF6E4"):
    """travesseiro apertado nos dois ouvidos (desenhar atras da cabeca e as pontas na frente)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); q = 1 + .05 * sen(t * 30); cr.scale(q, 1)
    cr.new_path(); cr.move_to(-250, 120); cr.curve_to(-300, -40, -270, -200, -190, -230); cr.curve_to(-90, -290, 90, -290, 190, -230); cr.curve_to(270, -200, 300, -40, 250, 120); cr.curve_to(180, 160, 130, 90, 120, 0); cr.curve_to(90, -110, -90, -110, -120, 0); cr.curve_to(-130, 90, -180, 160, -250, 120); cr.close_path(); B.fill_stroke(cr, H(cor), lw=13); [linha(cr, p, esc(H(cor), .16), 7) for p in ([(-210, -120), (-170, -60)], [(210, -120), (170, -60)], [(-60, -232), (-40, -180)], [(70, -232), (50, -180)])]; cr.restore()


def mapa73(cr, x, y, s, rot, t, solto=None):
    """mapa da sala na mao da professora: coluna dos bagunceiros, coluna dos quietos e um adesivo que nao tem lugar."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -430, -560, 860, 1120, 16, H("#FFFDF4"), lw=13)
    for l, nome, c in ((-1, "BAGUNCEIROS", "#E2553F"), (1, "QUIETOS", "#4FA3E3")):
        rrect(cr, l * 212 - 190, -520, 380, 1040, 14, cla(H(c), .74), lw=8); rrect(cr, l * 212 - 190, -520, 380, 96, 14, H(c), lw=8); texto(cr, nome, l * 212, -454, 48 if l < 0 else 62, (1, 1, 1))
        for i in range(8): a, b = l * 212 + (-86 if i % 2 == 0 else 86), -326 + (i // 2) * 232; L = pessoa(i * 2 + (0 if l < 0 else 5)); rrect(cr, a - 74, b - 84, 148, 184, 12, (1, 1, 1), lw=7); circ(cr, a, b, 54, L["pele"], lw=8); cr.new_path(); cr.arc(a, b - 4, 56, 3.3, 6.12); cr.close_path(); B.fill_stroke(cr, L["cabelo"], lw=7); [circ(cr, a + q * 20, b + 10, 7, B.LINHA, stroke=False) for q in (-1, 1)]; linha(cr, [(a - 16, b + 32), (a, b + (40 if l < 0 else 32)), (a + 16, b + 32)], B.LINHA, 6)
    cr.restore()


def adesivo_nino73(cr, x, y, s, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -90, -100, 180, 220, 14, H("#FFE58A"), lw=10); circ(cr, 0, 0, 62, H("#E3A277"), lw=9); [circ(cr, a, b, 26, H("#4B2E22"), lw=7) for a, b in ((-46, -38), (-16, -58), (20, -58), (48, -36))]; [circ(cr, a, b, 21, H("#4B2E22"), stroke=False) for a, b in ((-46, -38), (-16, -58), (20, -58), (48, -36))]; [circ(cr, q * 22, 8, 8, B.LINHA, stroke=False) for q in (-1, 1)]; linha(cr, [(-14, 34), (14, 34)], B.LINHA, 6); cr.restore()


def aviaozinho73(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-90, -20), (90, 0), (-60, 46), (-40, 8)], (1, 1, 1), lw=9); poly(cr, [(-90, -20), (90, 0), (-40, 8)], H("#E4E8F2"), lw=8); cr.restore()


def bolinha73(cr, x, y, r=30, cor="#FFFFFF"): poly(cr, [(x + r * (1 + .2 * sen(i * 2.7)) * math.cos(i * .7), y + r * (1 + .2 * sen(i * 3.9)) * sen(i * .7)) for i in range(9)], H(cor), lw=8); linha(cr, [(x - r * .4, y - r * .2), (x + r * .1, y + r * .1), (x + r * .4, y - r * .3)], H("#B9B2C4"), 5)


def teia73(cr, x, y, r, a0=0.0, a1=1.57, cor="#FFFFFF"):
    """canto de teia de aranha entre dois angulos."""
    n = 4; [linha(cr, [(x, y), (x + r * math.cos(a0 + (a1 - a0) * i / n), y + r * sen(a0 + (a1 - a0) * i / n))], H(cor), 4) for i in range(n + 1)]; [linha(cr, [(x + r * q * math.cos(a0 + (a1 - a0) * i / n), y + r * q * sen(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], H(cor), 4) for q in (.3, .55, .8)]


def aranha73(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); linha(cr, [(0, -1400), (0, -40)], (1, 1, 1), 5); [linha(cr, [(0, 0), (l * 58, -34 + i * 26 + 5 * sen(t * 15 + i)), (l * 84, 8 + i * 28 + 7 * sen(t * 15 + i))], B.LINHA, 8) for l in (-1, 1) for i in range(4)]; circ(cr, 0, 6, 44, H("#4A3F7A"), lw=9); [(circ(cr, l * 15, 0, 13, (1, 1, 1), lw=5), circ(cr, l * 15, 3, 6, B.LINHA, stroke=False)) for l in (-1, 1)]; cr.restore()


def mesa_cig73(cr, x=540, y=1500):
    """mesa redonda com toalha de franja, da cigana."""
    cr.new_path(); cr.move_to(x - 420, y); cr.curve_to(x - 470, y + 260, x - 460, y + 420, x - 440, y + 600); cr.line_to(x + 440, y + 600); cr.curve_to(x + 460, y + 420, x + 470, y + 260, x + 420, y); cr.close_path(); B.fill_stroke(cr, H("#2F7F86"), lw=13); [linha(cr, [(x + q, y + 40), (x + q * 1.08, y + 560)], H("#236970"), 8) for q in (-300, -150, 0, 150, 300)]; ellipse(cr, x, y, 420, 74, H("#3E9EA6"), lw=12); [circ(cr, x - 390 + i * 65, y + 74 * math.sqrt(max(0, 1 - ((i * 65 - 390) / 420) ** 2)) + 16, 13, H("#F7C948"), lw=6) for i in range(13)]


def lenco73(cr, t):
    """lenco da cigana (no referencial da testa), com moedinhas."""
    cr.new_path(); cr.move_to(-128, -30); cr.curve_to(-140, -170, 140, -170, 128, -30); cr.curve_to(60, -72, -60, -72, -128, -30); cr.close_path(); B.fill_stroke(cr, H("#E2553F"), lw=10); [circ(cr, -96 + i * 32, -44 - 12 * (1 - abs(i - 3) / 3) + 2 * sen(t * 9 + i), 12, H("#F7C948"), lw=6) for i in range(7)]


def astronauta73(cr, t):
    """o que a bola mostra antes de sair do ar: um Nino de capacete."""
    cr.save(); cr.translate(0, -20 + 14 * sen(t * 6)); cr.scale(1.5, 1.5); rrect(cr, -120, 90, 240, 260, 60, (1, 1, 1), lw=11); circ(cr, 0, 0, 150, (1, 1, 1), lw=12); circ(cr, 0, 6, 116, H("#7FB6DB"), lw=9); circ(cr, 0, 24, 74, H("#E3A277"), lw=8); [circ(cr, a, b, 24, H("#4B2E22"), lw=6) for a, b in ((-44, -36), (0, -50), (44, -36))]; [circ(cr, q * 24, 26, 8, B.LINHA, stroke=False) for q in (-1, 1)]; cr.restore()


def brilho73(cr, x, y, r, a=.7, cor=(1, .96, .72)):
    """halo macio de luz."""
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(.35, *cor, a * .5); g.add_color_stop_rgba(1, *cor, 0); cr.set_source(g); cr.new_path(); cr.arc(x, y, r, 0, 6.3); cr.fill()


def letra_crianca73(cr, txt, x, y, tam, cor="#3A5FB0", k=1.0, passo=.74):
    """letra de crianca: cada uma torta do seu jeito. k 0..1 = quanto ja foi escrito. devolve a ponta do lapis."""
    ls = txt.split("|"); tot = sum(len(q) for q in ls); n = k * tot; c = 0; ponta = (x, y)
    for j, q in enumerate(ls):
        x0 = x - (len(q) - 1) * tam * passo / 2
        for i, w in enumerate(q):
            if c < n: a, b = x0 + i * tam * passo, y + j * tam * 1.10 + 9 * sen(c * 2.3); cr.save(); cr.translate(a, b); cr.rotate(.16 * sen(c * 3.1 + 1)); z = 1 + .14 * sen(c * 1.7); cr.scale(z, z); texto(cr, w, 0, tam * .35, tam, H(cor)); cr.restore(); ponta = (a + tam * .3, b + tam * .3)
            c += 1
    return ponta


def lapis73(cr, x, y, s=1.0, rot=.6):
    """lapis com a ponta em (x, y)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(0, 0), (-26, -64), (26, -64)], H("#F4D9B0"), lw=9); poly(cr, [(0, 0), (-9, -22), (9, -22)], B.LINHA, stroke=False); rrect(cr, -26, -330, 52, 268, 2, H("#F2C230"), lw=10); linha(cr, [(-8, -326), (-8, -68)], H("#D9A420"), 7); rrect(cr, -28, -352, 56, 30, 4, H("#C9CED8"), lw=8); rrect(cr, -26, -396, 52, 46, 12, H("#F28FB0"), lw=9); cr.restore()


def xicara73(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.arc(52, 4, 27, 0, 6.3); cr.set_line_width(26); cr.set_source_rgb(*B.LINHA); cr.stroke(); cr.new_path(); cr.arc(52, 4, 27, 0, 6.3); cr.set_line_width(11); cr.set_source_rgb(1, 1, 1); cr.stroke(); rrect(cr, -52, -46, 104, 98, 24, (1, 1, 1), lw=10); ellipse(cr, 0, -44, 50, 14, H("#7A4A2C"), lw=8); cr.restore()


def poltroninha73(cr, x, y, s=1.0, cor="#7A5C8E"): cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -190, -560, 380, 500, 80, H(cor), lw=13); [rrect(cr, l * 206 - 44, -330, 88, 300, 40, esc(H(cor), .14), lw=12) for l in (-1, 1)]; rrect(cr, -170, -190, 340, 130, 34, cla(H(cor), .18), lw=11); cr.restore()


def fita73(cr, pts, cor=PAPEL):
    """tira de papel comprida em perspectiva: pts = [(x, y, meia largura)...]."""
    cr.new_path(); cr.move_to(pts[0][0] - pts[0][2], pts[0][1]); [cr.line_to(a - w, b) for a, b, w in pts[1:]]; [cr.line_to(a + w, b) for a, b, w in reversed(pts)]; cr.close_path(); B.fill_stroke(cr, H(cor), lw=12)


def rolinho73(cr, x, y, w, r, t, cor=PAPEL):
    """a ponta enrolada, de frente (cilindro deitado)."""
    rrect(cr, x - w, y - r, 2 * w, 2 * r, r * .5, esc(H(cor), .06), lw=12); [linha(cr, [(x - w + 14, y - r + 2 * r * ((q + t * 2.2) % 1)), (x + w - 14, y - r + 2 * r * ((q + t * 2.2) % 1))], esc(H(cor), .22), 6) for q in (0, .33, .66)]
