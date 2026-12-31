"""Ajudas que todo episodio 'vivo' usa (nasceram no N68). from ajuda_v import *"""
from palco import *
val = lambda q, t: q(t) if callable(q) else q


def fininho(q, k=.4):
    """boneco ou objeto gigante: sem isto o traco engorda junto."""
    return cen(lambda cr, t, d: (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d), "#241E38", k)


def pop_(t, a): u = max(0, t - T(a)); return (1 - math.exp(-u * 16) * math.cos(u * 28)) if u > 0 else 0
def bate_(t, a, k=.3, v=16): u = t - T(a); return 1 + (k * math.exp(-u * v) if u >= 0 else 0)          # carimbo: chega grande e assenta
def topo(a, t, d, dy=0.0):
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; return x, y - (118 if a.L["adulto"] else 128) * s + dy * s


def balao(cr, cx, cy, rx, ry, txt, bico, k=1.0, tam=96, cor=(1, 1, 1), tinta=None):
    """balao de fala; bico = para onde ele aponta. '|' quebra a linha."""
    if k <= .02: return
    cr.save(); cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy); bx, by = bico; a = math.atan2(by - cy, bx - cx); p = lambda q: (cx + rx * math.cos(q), cy + ry * sen(q))
    poly(cr, [p(a - .16), bico, p(a + .16)], cor, lw=12); ellipse(cr, cx, cy, rx, ry, cor, lw=12); q0, q1 = p(a - .15), p(a + .15); poly(cr, [(q0[0] - (bx - cx) * .06, q0[1] - (by - cy) * .06), bico, (q1[0] - (bx - cx) * .06, q1[1] - (by - cy) * .06)], cor, stroke=False)
    ls = txt.split("|"); [texto(cr, w, cx, cy + tam * .35 + (i - (len(ls) - 1) / 2) * tam * 1.02, tam, tinta or B.LINHA) for i, w in enumerate(ls)]; cr.restore()


def grito(cr, a, t, d, k=1.0):
    """boca escancarada de quem berra (o rosto continua o mesmo). k(0..1) = quanto abre; faca pulsar."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; y += 62 * s; circ(cr, x, y, 40 * s, a.L["pele"], stroke=False); ellipse(cr, x, y + 4 * s, 46 * s, 38 * s * k, hexc("#5A1B2A"), lw=8); ellipse(cr, x, y + 22 * s * k, 26 * s, 15 * s * k, hexc("#E2607A"), stroke=False); rrect(cr, x - 27 * s, y - 28 * s * k, 54 * s, 13 * s * k, 5, (1, 1, 1), stroke=False)


def troca_(*ks):
    """fundo que muda no corte: troca_((0, fundo), (2.2, fundo2), ...); segundos do VIDEO."""
    def f(cr, t, d):
        q = ks[0][1]
        for a, b in ks:
            if a == 0 or t >= T(a) - 1e-3: q = b
        q(cr, t, d)
    return f


# expressoes a mais: cansada = olho a meio pau, boca reta; exausta = quase dormindo em pe
B.EXPR["cansado"] = (10, -4, "palpebra", 1.0, "triste"); B.EXPR.setdefault("sorri_cansado", (9, -1, "palpebra", 1.0, "sorriso"))


def raios_(ini, cor="#FFE58A", x=540, y=1000, alfa=.55, dur=.6):
    """raios de alegria atras dos bonecos, por cima do cenario; ini em segundos do VIDEO."""
    def f(cr, t, d):
        u = t - T(ini)
        if not 0 <= u: return
        k = alfa * min(1, u / .08) * (1 if u < dur else max(0, 1 - (u - dur) / .3))
        if k <= .01: return
        for i in range(14): a = i * .4488 + t * .6; cr.new_path(); cr.move_to(x, y); cr.line_to(x + 1700 * math.cos(a), y + 1700 * sen(a)); cr.line_to(x + 1700 * math.cos(a + .21), y + 1700 * sen(a + .21)); cr.close_path(); cr.set_source_rgba(*hexc(cor), k); cr.fill()
    return f
