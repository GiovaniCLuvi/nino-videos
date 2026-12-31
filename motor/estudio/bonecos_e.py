#!/usr/bin/env python3
"""Biblioteca de animacao de recorte por codigo (pycairo): boneco generico com expressoes,
aderecos, cenarios chapados e camera. Usada pelos videos em fabrica/video_*.py. Custo zero por video."""
import math
from contextlib import contextmanager
import cairo

W, H, FPS = 1080, 1920, 30
LINHA = (0.23, 0.14, 0.17)
LW = 4.5
AZUL = (0.30, 0.66, 0.98)   # cor da "onda de pensamento"
# botoes de estilo (versoes de 30s): 1.0 = igual ao video 03
K = dict(cab=1.0, olho=1.0, corpo=1.0, mola=0.0, pupila=1.0, brilho_olho=1.0)


def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def lin(t, a, b):
    """0..1 entre a e b (com clamp)."""
    return max(0.0, min(1.0, (t - a) / (b - a))) if b != a else float(t >= b)


def pop(t, a, dur=0.3):
    """Escala com estouro (0 -> 1.15 -> 1) a partir do instante a."""
    k = (t - a) / dur
    if k <= 0:
        return 0.0
    if k >= 1:
        return 1.0
    return 1 + 0.25 * math.sin(k * math.pi) * (1 - k) - (1 - k) ** 3


# ------------------------------------------------------------ primitivas
_TR = [(LINHA, LW)]


@contextmanager
def traco(cor=None, lw=None):
    """Troca a cor/espessura do contorno das primitivas (cenario usa um traco mais suave que o dos bonecos)."""
    _TR.append((cor or _TR[-1][0], lw or _TR[-1][1]))
    try:
        yield
    finally:
        _TR.pop()


def fill_stroke(cr, cor, lw=None, stroke=True, alfa=1.0):
    cr.set_source_rgba(*cor[:3], alfa)
    if stroke:
        c, w = _TR[-1]
        cr.fill_preserve(); cr.set_source_rgba(*c, alfa); cr.set_line_width(lw or w); cr.stroke()
    else:
        cr.fill()


def rrect_path(cr, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2))
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def rrect(cr, x, y, w, h, r, cor, stroke=True, alfa=1.0, lw=None):
    cr.new_path(); rrect_path(cr, x, y, w, h, r); fill_stroke(cr, cor, stroke=stroke, alfa=alfa, lw=lw)


def ret(cr, x, y, w, h, cor, alfa=1.0):
    cr.set_source_rgba(*cor[:3], alfa); cr.rectangle(x, y, w, h); cr.fill()


def circ(cr, x, y, r, cor, stroke=True, alfa=1.0, lw=None):
    cr.new_path(); cr.arc(x, y, max(0.1, r), 0, 2 * math.pi); fill_stroke(cr, cor, stroke=stroke, alfa=alfa, lw=lw)


def ellipse(cr, x, y, rx, ry, cor, stroke=True, alfa=1.0, lw=None):
    cr.save(); cr.translate(x, y); cr.scale(max(0.1, rx), max(0.1, ry)); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi)
    cr.restore(); fill_stroke(cr, cor, stroke=stroke, alfa=alfa, lw=lw)


def poly(cr, pts, cor, stroke=True, alfa=1.0, lw=None):
    cr.new_path(); cr.move_to(*pts[0])
    for p in pts[1:]:
        cr.line_to(*p)
    cr.close_path(); fill_stroke(cr, cor, stroke=stroke, alfa=alfa, lw=lw)


def linha(cr, pts, cor=None, lw=None, alfa=1.0):
    cor = cor or _TR[-1][0]; lw = lw or _TR[-1][1]
    cr.new_path(); cr.set_source_rgba(*cor[:3], alfa); cr.set_line_width(lw); cr.move_to(*pts[0])
    for p in pts[1:]:
        cr.line_to(*p)
    cr.stroke()


def capsula(cr, x, y, comp, larg, ang_rad, cor):
    cr.save(); cr.translate(x, y); cr.rotate(ang_rad)
    rrect(cr, -larg / 2, -larg / 2, larg, comp + larg, larg / 2, cor)
    cr.restore()


def estrela(cr, x, y, r, cor, stroke=False, rot=0, alfa=1.0):
    pts = []
    for i in range(10):
        a = math.radians(rot - 90 + i * 36); rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    poly(cr, pts, cor, stroke, alfa=alfa)


def coracao(cr, x, y, r, cor=(0.93, 0.33, 0.38), stroke=True, alfa=1.0):
    cr.new_path(); cr.move_to(x, y + r * 0.9)
    cr.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.8, y - r * 1.3, x, y - r * 0.45)
    cr.curve_to(x + r * 0.8, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9)
    cr.close_path(); fill_stroke(cr, cor, stroke=stroke, alfa=alfa)


def grad_v(cr, y0, y1, c0, c1, x=0, w=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    cr.set_source(g); cr.rectangle(x, y0, w, y1 - y0); cr.fill()


def com_alfa(cr, alfa, fn):
    """Desenha fn(cr) com transparencia global."""
    if alfa <= 0.003:
        return
    if alfa >= 0.997:
        fn(cr); return
    cr.push_group(); fn(cr); cr.pop_group_to_source(); cr.paint_with_alpha(alfa)


def texto(cr, s, x, y, tam, cor=LINHA, fonte="Fredoka One", centro=True, alfa=1.0, bold=False, contorno=None, lw=10):
    cr.select_font_face(fonte, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(tam)
    ext = cr.text_extents(s)
    px = x - ext.width / 2 - ext.x_bearing if centro else x
    if contorno:
        cr.new_path(); cr.move_to(px, y); cr.text_path(s); cr.set_source_rgba(*contorno, alfa); cr.set_line_width(lw)
        cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    cr.new_path(); cr.move_to(px, y); cr.set_source_rgba(*cor[:3], alfa); cr.show_text(s); cr.new_path()
    return ext.width


def camera(cr, cx=W / 2, cy=H / 2, z=1.0, rot=0.0):
    cr.translate(W / 2, H / 2); cr.scale(z, z)
    if rot:
        cr.rotate(math.radians(rot))
    cr.translate(-cx, -cy)


# ------------------------------------------------------------ boneco generico (v2: traco grosso, olho grande, sombra)
def look(**k):
    base = dict(pele="#E2A074", cabelo="#4B2E22", tipo="curto", camisa="#E2553F", manga="curta", calca="#5B8DC9",
                perna="curta", sapato="#FFFFFF", estampa=None, cor2="#FFFFFF", adulto=False, oculos=False,
                bigode=None, barba=None, sardas=False, vestido=False, largo=1.0, bochecha="#E58C7A",
                iris="#6E4127", sobr=None, corrente=False, sola="#F4F1EA", extras=(), manga_cor=None)
    base.update(k)
    return {a: (hexc(b) if isinstance(b, str) and b.startswith("#") else b) for a, b in base.items()}


def esc(c, k=0.2):
    """Tom de sombra (puxa para um roxo escuro, nao para o preto)."""
    return mix(c, (0.13, 0.08, 0.20), k)


def cla(c, k=0.2):
    return mix(c, (1, 1, 1), k)


def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


EXPR = {  # sobrancelha (dentro, fora), olho, pupila, boca
    "neutro": (0, 0, "normal", 1.0, "leve"),
    "feliz": (5, 5, "normal", 1.0, "sorriso"),
    "riso": (8, 8, "riso", 1.0, "sorrisao"),
    "triste": (15, -5, "palpebra", 1.0, "triste"),
    "choro": (17, -5, "palpebra", 1.0, "tremida"),
    "medo": (17, 2, "normal", 0.66, "tremida"),
    "surpreso": (15, 15, "normal", 0.66, "o"),
    "bravo": (-13, 7, "normal", 1.0, "triste"),
    "pensativo": (9, 0, "normal", 1.0, "lado"),
    "vergonha": (12, -2, "normal", 1.0, "tremida"),
    "calmo": (4, 4, "fechado", 1.0, "leve"),
    "sono": (0, 0, "fechado", 1.0, "reta"),
    "serio": (-4, 2, "normal", 1.0, "reta"),
    "aliviado": (10, 2, "normal", 1.0, "sorriso"),
}


def _piscar(t, semente=0.0):
    return ((t + semente * 1.37) % 3.4) > 3.25


def _olhos(cr, L, t, esp, r, ey, olhar, modo, pup, semente, verm):
    pisca = modo in ("normal", "palpebra") and _piscar(t, semente)
    for sx in (-1, 1):
        x = sx * esp
        if modo == "riso":
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 3)
            cr.arc(x, ey + r * 0.55, r * 0.8, math.radians(200), math.radians(340)); cr.stroke(); continue
        if modo == "fechado" or pisca:
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 3)
            cr.arc(x, ey - r * 0.5, r * 0.82, math.radians(25), math.radians(155)); cr.stroke(); continue
        branco = (1.0, 0.86, 0.86) if verm else (1, 1, 1)
        if verm:
            ellipse(cr, x, ey + r * 0.62, r * 1.22, r * 0.7, (0.93, 0.5, 0.5), stroke=False, alfa=0.5)
        ellipse(cr, x, ey, r * 1.1, r, branco, lw=LW - 1)
        cr.save(); cr.translate(x, ey); cr.scale(r * 1.1 - 2, r - 2); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi)
        cr.restore(); cr.save(); cr.clip()
        ir = r * 0.75 * pup
        px, py = x + olhar[0] * r * 0.3, ey + olhar[1] * r * 0.22 + r * 0.02
        circ(cr, px, py, ir, L["iris"], stroke=False)
        cr.new_path(); cr.arc(px, py, ir - 1.5, 0, 2 * math.pi); cr.set_source_rgb(*esc(L["iris"], 0.6)); cr.set_line_width(4)
        cr.stroke()
        circ(cr, px, py + ir * 0.18, ir * 0.62, cla(L["iris"], 0.16), stroke=False, alfa=0.55)       # brilho de baixo da iris
        circ(cr, px, py, ir * 0.5, (0.09, 0.06, 0.10), stroke=False)
        circ(cr, px + ir * 0.36, py - ir * 0.42, ir * 0.31, (1, 1, 1), stroke=False)
        circ(cr, px - ir * 0.40, py + ir * 0.44, ir * 0.14, (1, 1, 1), stroke=False)
        cr.restore()
        if modo == "palpebra":
            cr.save(); cr.translate(x, ey); cr.scale(r * 1.1, r); cr.new_path()
            a = math.radians(8)
            cr.arc(0, 0, 1, math.pi + a, 2 * math.pi - a); cr.close_path(); cr.restore()
            fill_stroke(cr, mix(esc(L["pele"], 0.1), (0.85, 0.5, 0.5), 0.3 if verm else 0.0))
        cr.save(); cr.translate(x, ey); cr.scale(r * 1.1, r); cr.new_path()
        cr.arc(0, 0, 1, math.radians(188), math.radians(352)); cr.restore()
        cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 3); cr.stroke()


def _boca_aberta(cr, y, w, h, dentes=0.4, lingua=True):
    cr.new_path(); cr.move_to(-w, y - h * 0.12)
    cr.curve_to(-w * 0.4, y + h * 0.1, w * 0.4, y + h * 0.1, w, y - h * 0.12)
    cr.curve_to(w * 0.92, y + h * 0.72, w * 0.4, y + h, 0, y + h)
    cr.curve_to(-w * 0.4, y + h, -w * 0.92, y + h * 0.72, -w, y - h * 0.12)
    cr.close_path(); p = cr.copy_path()
    cr.set_source_rgb(0.42, 0.11, 0.16); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    if lingua:
        ellipse(cr, 0, y + h * 1.02, w * 0.6, h * 0.42, (0.95, 0.5, 0.52), stroke=False)
    if dentes:
        ret(cr, -w, y - h * 0.4, 2 * w, h * (0.4 + dentes), (1, 1, 1))
    cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()


def _boca(cr, tipo, y, larg, t, fala):
    cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 1.5)
    if fala:
        ab = abs(math.sin(t * 10.5)) * (0.55 + 0.45 * abs(math.sin(t * 3.1)))
        if ab < 0.18:
            cr.move_to(-larg * 0.4, y); cr.curve_to(-larg * 0.15, y + 5, larg * 0.15, y + 5, larg * 0.4, y); cr.stroke()
        else:
            _boca_aberta(cr, y - 4, larg * (0.42 + 0.1 * ab), 10 + 26 * ab, dentes=0.36)
        return
    if tipo == "sorriso":                                   # sorriso aberto com dentes
        w, h = larg * 0.78, larg * 0.62
        cr.move_to(-w, y - h * 0.42)
        cr.curve_to(-w * 0.45, y + h * 0.0, w * 0.45, y + h * 0.0, w, y - h * 0.42)
        cr.curve_to(w * 0.8, y + h * 0.78, -w * 0.8, y + h * 0.78, -w, y - h * 0.42)
        cr.close_path(); fill_stroke(cr, (1, 1, 1))
    elif tipo == "leve":
        cr.move_to(-larg * 0.46, y - 4); cr.curve_to(-larg * 0.2, y + 9, larg * 0.2, y + 9, larg * 0.46, y - 4); cr.stroke()
    elif tipo == "sorrisao":
        _boca_aberta(cr, y - 8, larg * 0.72, larg * 0.82, dentes=0.34)
    elif tipo == "o":
        ellipse(cr, 0, y + 4, larg * 0.3, larg * 0.4, (0.42, 0.11, 0.16))
    elif tipo == "triste":
        cr.arc(0, y + 26, larg * 0.56, math.radians(212), math.radians(328)); cr.stroke()
    elif tipo == "tremida":
        n = 16
        for i in range(n + 1):
            xx = -larg * 0.5 + larg * i / n
            yy = y + 5 + math.sin(i * 1.5 + t * 14) * 4 - math.sin(i / n * math.pi) * 6
            cr.line_to(xx, yy) if i else cr.move_to(xx, yy)
        cr.stroke()
    elif tipo == "lado":
        cr.move_to(-larg * 0.15, y + 2); cr.curve_to(larg * 0.1, y + 8, larg * 0.3, y, larg * 0.5, y - 8); cr.stroke()
    else:
        cr.move_to(-larg * 0.4, y + 2); cr.line_to(larg * 0.4, y + 2); cr.stroke()


def _cabeca_path(cr, rx, ry):
    cr.new_path(); cr.move_to(-rx, -ry * 0.12)
    cr.curve_to(-rx, -ry * 0.72, -rx * 0.62, -ry, 0, -ry)
    cr.curve_to(rx * 0.62, -ry, rx, -ry * 0.72, rx, -ry * 0.12)
    cr.curve_to(rx, ry * 0.48, rx * 0.5, ry, 0, ry)
    cr.curve_to(-rx * 0.5, ry, -rx, ry * 0.48, -rx, -ry * 0.12)
    cr.close_path()


def _bolhas(cr, pts, cor, contorno=True):
    """Varias bolas fundidas num contorno so (contorno por fora, recheio por dentro)."""
    if contorno:
        cr.set_source_rgb(*LINHA)
        for x, y, r in pts:
            cr.new_path(); cr.arc(x, y, r + LW * 0.5, 0, 2 * math.pi); cr.fill()
    cr.set_source_rgb(*cor)
    for x, y, r in pts:
        cr.new_path(); cr.arc(x, y, max(0.5, r - LW * 0.5), 0, 2 * math.pi); cr.fill()


def _cachinhos(cr, pts, cor, k0=0):
    """Risquinhos de cacho (linha escura em gancho) e um brilho por cima das bolas de cabelo."""
    claro = lum(cor) > 0.6
    c_esc, c_cla = (esc(cor, 0.45), cla(cor, 0.6)) if claro else (mix(cor, LINHA, 0.8), cla(cor, 0.22))
    for i, (x, y, r) in enumerate(pts):
        a0 = (i + k0) * 2.3
        cr.new_path(); cr.set_source_rgb(*c_esc); cr.set_line_width(4.6)
        cr.arc(x + r * 0.05, y + r * 0.08, r * 0.5, a0, a0 + 3.3)
        cr.arc_negative(x + r * 0.05 + math.cos(a0 + 3.3) * r * 0.25, y + r * 0.08 + math.sin(a0 + 3.3) * r * 0.25, r * 0.25,
                        a0 + 3.3, a0 + 1.2)
        cr.stroke()
        if i % 2 == 0:
            cr.new_path(); cr.set_source_rgba(*c_cla, 0.95); cr.set_line_width(5)
            cr.arc(x, y, r * 0.74, math.radians(208), math.radians(258)); cr.stroke()


_CACHO_TRAS = ((-1.04, -0.14, 0.3), (-1.0, -0.5, 0.36), (-0.8, -0.86, 0.36), (-0.42, -1.1, 0.4), (0.02, -1.2, 0.36),
               (0.44, -1.1, 0.4), (0.82, -0.85, 0.36), (1.02, -0.48, 0.36), (1.05, -0.12, 0.3), (-0.3, -0.7, 0.5),
               (0.3, -0.7, 0.5), (-1.02, 0.17, 0.2), (1.03, 0.19, 0.2),
               (-1.26, -0.34, 0.12), (-1.06, -0.92, 0.13), (-0.2, -1.5, 0.12), (0.72, -1.25, 0.13), (1.3, -0.3, 0.12),
               (-0.68, -1.25, 0.12), (1.22, -0.74, 0.12))
_CACHO_FRENTE = ((-0.86, -0.56, 0.24), (-0.6, -0.82, 0.27), (-0.22, -0.9, 0.27), (0.16, -0.88, 0.27), (0.54, -0.84, 0.27),
                 (0.84, -0.58, 0.24), (0.3, -0.68, 0.18), (-0.4, -0.72, 0.16), (0.02, -0.7, 0.13))


def _cabelo_tras(cr, L, rx, ry):
    tp, cor = L["tipo"], L["cabelo"]
    if tp == "cacheado":
        pts = [(a * rx, b * ry, c * ry) for a, b, c in _CACHO_TRAS]
        _bolhas(cr, pts, cor); _cachinhos(cr, pts[:9], cor)
    elif tp == "coque":
        pts = [(0, -ry - 34, ry * 0.36), (-ry * 0.2, -ry - 20, ry * 0.26), (ry * 0.2, -ry - 20, ry * 0.26)]
        _bolhas(cr, pts, cor); _cachinhos(cr, pts[:1], cor)
    elif tp == "marias":
        for sx in (-1, 1):
            pts = [(sx * (rx + 36), -ry * 0.42, ry * 0.36), (sx * (rx + 50), -ry * 0.1, ry * 0.3)]
            _bolhas(cr, pts, cor); _cachinhos(cr, pts, cor)
            circ(cr, sx * (rx + 6), -ry * 0.55, 13, L["cor2"])
    elif tp == "longo":
        rrect(cr, -rx - 14, -ry * 0.7, 2 * rx + 28, ry * 2.45, 46, cor)
        for sx in (-1, 1):
            linha(cr, [(sx * (rx - 4), ry * 0.9), (sx * (rx - 2), ry * 1.6)], esc(cor, 0.3), 4.5)
    elif tp == "rabo":
        ellipse(cr, rx * 0.95, -ry * 0.1, ry * 0.3, ry * 0.75, cor)


def _calota(cr, rx, ry, y_lado, pts_franja, cor, fios=True):
    """Cabelo de cima: arco pelo topo da cabeca e franja por pontos (da direita p/ esquerda)."""
    cr.new_path(); cr.save(); cr.scale(rx + 9, ry + 12)
    a = math.asin(max(-1, min(1, y_lado / (ry + 12))))
    cr.arc(0, 0, 1, math.pi - a, 2 * math.pi + a); cr.restore()
    for p in pts_franja:
        cr.line_to(*p)
    cr.close_path(); p = cr.copy_path(); fill_stroke(cr, cor)
    if fios:
        claro = lum(cor) > 0.6
        cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
        cr.set_source_rgba(*(cla(cor, 0.6) if claro else cla(cor, 0.2)), 0.9); cr.set_line_width(0.01)
        cr.new_path(); cr.save(); cr.scale(rx * 0.72, ry * 0.78); cr.arc(0, 0, 1, math.radians(200), math.radians(262))
        cr.restore(); cr.stroke()
        cr.set_source_rgb(*(esc(cor, 0.28) if claro else esc(cor, 0.5))); cr.set_line_width(4.5)
        for fx, fy in pts_franja[1:-1]:
            cr.new_path(); cr.move_to(fx, fy); cr.curve_to(fx * 0.9, fy - ry * 0.25, fx * 0.6, -ry * 0.8, fx * 0.35, -ry * 0.98)
            cr.stroke()
        cr.restore()


def _cabelo_frente(cr, L, rx, ry):
    tp, cor = L["tipo"], L["cabelo"]
    if tp == "cacheado":
        # tampa o contorno do cranio e desenha os cachos da franja (contorno so por cima do rosto)
        cr.save(); cr.new_path(); cr.rectangle(-2 * rx, -2 * ry, 4 * rx, 2 * ry - ry * 0.42); cr.clip()
        _cabeca_path(cr, rx + LW, ry + LW); cr.set_source_rgb(*cor); cr.fill(); cr.restore()
        pts = [(a * rx, b * ry, c * ry) for a, b, c in _CACHO_FRENTE]
        cr.save(); _cabeca_path(cr, rx - 1, ry - 1); cr.clip()
        cr.set_source_rgb(*LINHA)
        for x, y, r in pts:
            cr.new_path(); cr.arc(x, y, r + LW * 0.5, 0, 2 * math.pi); cr.fill()
        cr.restore()
        _bolhas(cr, pts, cor, contorno=False); _cachinhos(cr, pts, cor, 3)
    elif tp == "liso":
        _calota(cr, rx, ry, 4, [(rx * 0.86, -ry * 0.12), (rx * 0.5, -ry * 0.4), (rx * 0.2, -ry * 0.16),
                                (-rx * 0.14, -ry * 0.4), (-rx * 0.46, -ry * 0.13), (-rx * 0.84, -ry * 0.34)], cor)
    elif tp in ("curto", "coque", "marias", "rabo"):
        _calota(cr, rx, ry, -ry * 0.22, [(rx * 0.78, -ry * 0.5), (rx * 0.4, -ry * 0.72), (0, -ry * 0.6),
                                         (-rx * 0.45, -ry * 0.74), (-rx * 0.8, -ry * 0.5)], cor)
    elif tp == "longo":
        _calota(cr, rx, ry, 14, [(rx * 0.8, -ry * 0.3), (rx * 0.25, -ry * 0.64), (-rx * 0.45, -ry * 0.5),
                                 (-rx * 0.86, -ry * 0.06)], cor)
    elif tp == "espetado":
        pts = [(-rx * 1.0, -ry * 0.3)]
        for i in range(6):
            xx = -rx * 1.0 + (i + 0.5) * rx * 2.0 / 6
            pts += [(xx - rx * 0.05, -ry * (1.34 + 0.13 * (i % 2))), (xx + rx * 0.17, -ry * 0.78)]
        pts += [(rx * 1.0, -ry * 0.3), (rx * 0.55, -ry * 0.58), (0, -ry * 0.68), (-rx * 0.55, -ry * 0.58)]
        poly(cr, pts, cor)
        for i in range(5):
            xx = -rx * 0.7 + i * rx * 0.35
            linha(cr, [(xx, -ry * 0.74), (xx - rx * 0.04, -ry * 1.02)], esc(cor, 0.4), 4.5)
    elif tp == "bone":
        _calota(cr, rx, ry, -ry * 0.26, [(rx * 0.7, -ry * 0.46), (-rx * 0.7, -ry * 0.46)], cor, fios=False)
        ellipse(cr, rx * 0.5, -ry * 0.4, rx * 0.8, ry * 0.15, esc(cor, 0.25))
        circ(cr, 0, -ry - 10, 9, esc(cor, 0.25), lw=4)
    elif tp == "careca":
        for sx in (-1, 1):
            pts = [(sx * rx * 0.98, -ry * 0.2, ry * 0.2), (sx * rx * 1.0, ry * 0.06, ry * 0.17)]
            _bolhas(cr, pts, cor)
        cr.new_path(); cr.set_source_rgba(1, 1, 1, 0.35); cr.set_line_width(9)
        cr.save(); cr.scale(rx * 0.7, ry * 0.76); cr.arc(0, 0, 1, math.radians(215), math.radians(255)); cr.restore(); cr.stroke()


def _sapato(cr, cx, cy, w, L, lado):
    """Tenis visto de frente, apontando um pouco para fora."""
    cor = L["sapato"]
    cr.save(); cr.translate(cx, cy); cr.scale(lado, 1)
    cr.new_path(); cr.move_to(-w * 0.52, w * 0.38)
    cr.curve_to(-w * 0.6, -w * 0.1, -w * 0.4, -w * 0.5, 0, -w * 0.46)
    cr.curve_to(w * 0.5, -w * 0.42, w * 1.02, -w * 0.2, w * 1.0, w * 0.16)
    cr.curve_to(w * 1.0, w * 0.32, w * 0.9, w * 0.38, w * 0.8, w * 0.38)
    cr.close_path(); p = cr.copy_path()
    cr.set_source_rgb(*cor); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    ret(cr, -w, w * 0.2, 2.2 * w, w * 0.3, L["sola"])
    linha(cr, [(-w, w * 0.2), (w * 1.2, w * 0.2)], lw=4)
    cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(4)                      # biqueira
    cr.arc(w * 1.08, w * 0.1, w * 0.42, math.radians(120), math.radians(250)); cr.stroke()
    cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    cl = cla(cor, 0.6) if lum(cor) < 0.6 else esc(cor, 0.35)
    for i in range(2):                                                                   # cadarco
        linha(cr, [(w * (0.08 + i * 0.2), -w * 0.3 + i * 4), (w * (0.2 + i * 0.2), -w * 0.06 + i * 4)], cl, 4)
    cr.restore()


# ------------------------------------------------------------ estilo v3 (construcao simples: chapado, traco fino, olho redondo)
def _olhos(cr, L, t, esp, r, ey, olhar, modo, pup, semente, verm):
    pisca = modo in ("normal", "palpebra") and _piscar(t, semente)
    for sx in (-1, 1):
        x = sx * esp
        if modo == "riso":
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(7)
            cr.arc(x, ey + r * 0.5, r * 0.8, math.radians(205), math.radians(335)); cr.stroke(); continue
        if modo == "fechado" or pisca:
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(7)
            cr.arc(x, ey - r * 0.5, r * 0.8, math.radians(25), math.radians(155)); cr.stroke(); continue
        circ(cr, x, ey, r, (1.0, 0.88, 0.88) if verm else (1, 1, 1))
        cr.save(); cr.new_path(); cr.arc(x, ey, r - LW / 2, 0, 2 * math.pi); cr.clip()
        ir = r * 0.62 * pup * K["pupila"]
        px, py = x - sx * r * 0.08 + olhar[0] * r * 0.34, ey + olhar[1] * r * 0.3
        circ(cr, px, py, ir, L["iris"], stroke=False)
        circ(cr, px, py, ir * 0.58, (0.10, 0.07, 0.10), stroke=False)
        circ(cr, px + ir * 0.36, py - ir * 0.4, ir * 0.3, (1, 1, 1), stroke=False)
        if modo == "palpebra":
            ret(cr, x - r - 4, ey - r - 4, 2 * r + 8, r * 0.8 + 4, L["pele"])
            linha(cr, [(x - r, ey - r * 0.2), (x + r, ey - r * 0.2)], lw=LW)
        cr.restore()
        cr.new_path(); cr.arc(x, ey, r, 0, 2 * math.pi); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()


def _boca_aberta(cr, y, w, h, dentes=0.4, lingua=True):
    cr.new_path(); cr.move_to(-w, y)
    cr.curve_to(-w * 0.4, y + h * 0.06, w * 0.4, y + h * 0.06, w, y)
    cr.curve_to(w * 0.95, y + h * 0.75, w * 0.45, y + h, 0, y + h)
    cr.curve_to(-w * 0.45, y + h, -w * 0.95, y + h * 0.75, -w, y)
    cr.close_path(); p = cr.copy_path()
    cr.set_source_rgb(0.78, 0.20, 0.22); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    if lingua:
        ellipse(cr, 0, y + h * 1.0, w * 0.62, h * 0.4, (0.96, 0.52, 0.5), stroke=False)
    if dentes:
        ret(cr, -w, y - h * 0.2, 2 * w, h * (0.2 + dentes * 0.75), (1, 1, 1))
    cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()


def _boca(cr, tipo, y, larg, t, fala):
    cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 1.5)
    if fala:
        ab = abs(math.sin(t * 10.5)) * (0.55 + 0.45 * abs(math.sin(t * 3.1)))
        if ab < 0.18:
            cr.move_to(-larg * 0.4, y); cr.curve_to(-larg * 0.15, y + 6, larg * 0.15, y + 6, larg * 0.4, y); cr.stroke()
        else:
            _boca_aberta(cr, y - 6, larg * (0.5 + 0.1 * ab), 12 + 30 * ab, dentes=0.36)
        return
    if tipo == "sorriso":
        _boca_aberta(cr, y - 10, larg * 0.7, larg * 0.62, dentes=0.4)
    elif tipo == "leve":
        cr.move_to(-larg * 0.5, y - 5); cr.curve_to(-larg * 0.2, y + 11, larg * 0.2, y + 11, larg * 0.5, y - 5); cr.stroke()
    elif tipo == "sorrisao":
        _boca_aberta(cr, y - 14, larg * 0.86, larg * 0.95, dentes=0.34)
    elif tipo == "o":
        ellipse(cr, 0, y + 4, larg * 0.3, larg * 0.4, (0.78, 0.20, 0.22))
    elif tipo == "triste":
        cr.arc(0, y + 28, larg * 0.56, math.radians(212), math.radians(328)); cr.stroke()
    elif tipo == "tremida":
        n = 16
        for i in range(n + 1):
            xx = -larg * 0.5 + larg * i / n
            yy = y + 5 + math.sin(i * 1.5 + t * 14) * 4 - math.sin(i / n * math.pi) * 6
            cr.line_to(xx, yy) if i else cr.move_to(xx, yy)
        cr.stroke()
    elif tipo == "lado":
        cr.move_to(-larg * 0.15, y + 2); cr.curve_to(larg * 0.1, y + 8, larg * 0.3, y, larg * 0.5, y - 8); cr.stroke()
    else:
        cr.move_to(-larg * 0.4, y + 2); cr.line_to(larg * 0.4, y + 2); cr.stroke()


def _cabeca_path(cr, rx, ry):
    cr.new_path(); cr.save(); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.close_path()


def _cachinhos(cr, pts, cor, k0=0):
    """Um risquinho claro em gancho por cacho (bem discreto)."""
    cr.set_source_rgb(*cla(cor, 0.2)); cr.set_line_width(4)
    for i, (x, y, r) in enumerate(pts):
        a0 = (i + k0) * 2.3
        cr.new_path(); cr.arc(x, y, r * 0.45, a0, a0 + 2.6); cr.stroke()


def _anel(n, a0, a1, kx, ky, r):
    return tuple((math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))) * kx, math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))) * ky, r)
                 for i in range(n))


_CACHO_TRAS = _anel(13, 172, 368, 1.0, 0.98, 0.25) + _anel(7, 200, 340, 0.6, 0.6, 0.42) + ((0, -0.2, 0.5),)
_CACHO_FRENTE = ((-0.8, -0.5, 0.2), (-0.52, -0.7, 0.22), (-0.18, -0.78, 0.22), (0.18, -0.78, 0.22), (0.52, -0.7, 0.22), (0.8, -0.5, 0.2))


def _sapato(cr, cx, cy, w, L, lado):
    """Sapato simples: meia-lua apontando um pouco para fora, com sola."""
    cr.save(); cr.translate(cx, cy); cr.scale(lado, 1)
    cr.new_path(); cr.move_to(-w * 0.62, w * 0.36)
    cr.curve_to(-w * 0.66, -w * 0.42, w * 0.2, -w * 0.5, w * 0.6, -w * 0.2)
    cr.curve_to(w * 1.0, -w * 0.02, w * 1.04, w * 0.36, w * 0.9, w * 0.36)
    cr.close_path(); p = cr.copy_path()
    cr.set_source_rgb(*L["sapato"]); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip(); ret(cr, -w, w * 0.18, 2.2 * w, w * 0.3, L["sola"]); cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    cr.restore()


_GRAO = None


def textura(cr, alfa=0.045):
    """Granulado leve de papel por cima do quadro inteiro."""
    global _GRAO
    if _GRAO is None:
        import numpy as np
        rng = np.random.default_rng(7)
        g = rng.integers(0, 256, (H // 2, W // 2), dtype=np.uint8)
        buf = np.dstack([g, g, g, np.full_like(g, 255)]).copy()
        _GRAO = (cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_RGB24, W // 2, H // 2, W // 2 * 4), buf)
    cr.save(); cr.identity_matrix(); cr.scale(2, 2); cr.set_source_surface(_GRAO[0], 0, 0)
    cr.paint_with_alpha(alfa * 1.6); cr.restore()




def _cabeca_tf(cr, hy0, hry, hrot):
    kc = K["cab"]; pc = hy0 + hry * 0.85
    cr.translate(0, pc - (pc - hy0) * kc); cr.rotate(hrot); cr.scale(kc, kc)


EXTRAS = {}   # nome -> {camada: fn(cr, L, **geo)}


def _extra(cr, L, camada, **geo):
    for nome in L.get("extras", ()):
        fn = EXTRAS.get(nome, {}).get(camada)
        if fn:
            cr.save(); fn(cr, L, **geo); cr.restore()


def _boneco(cr, x, y, s, t, L, andar=0.0, be=8, bd=8, ae=0, ad=0, olhar=(0, 0), expr="neutro", fala=False,
           cab=0.0, pulo=0.0, inclina=0.0, vira=1, sentado=False, frente=(False, False), semente=0.0,
           lagrima=False, verm=False, sombra=True, mao_e=None, mao_d=None, treme=0.0, corar=0.0, so_busto=False, costas=False):
    """(x,y) = ponto entre os pes. be/bd = elevacao dos bracos p/ fora (0 = caido, 90 = horizontal, 170 = p/ cima);
    ae/ad = dobra do cotovelo (positivo continua o giro, negativo dobra p/ dentro). mao_e/mao_d = fn(cr, hx, hy)."""
    ad_ = L["adulto"]
    hip, leg, legw = (290, 250, 50) if ad_ else (190, 150, 46)
    tw, th = (186, 250) if ad_ else (150, 190)
    arm, armw = (200, 38) if ad_ else (132, 35)
    hrx, hry = (124, 114) if ad_ else (130, 117)
    er, esp = (31, 40) if ad_ else (38, 45)
    er, esp = er * K["olho"], esp * (1 + (K["olho"] - 1) * 0.8)
    _kc = K["corpo"] if not ad_ else (1 + (K["corpo"] - 1) * 0.5)
    hip, leg, th, arm = hip * _kc, leg * _kc, th * _kc, arm * _kc
    tw *= L["largo"]
    if sentado:
        hip, leg = hip - 90, leg - 90
    pele, camisa, calca = L["pele"], L["camisa"], L["calca"]
    cr.save()
    cr.translate(x + (math.sin(t * 47) * treme if treme else 0), y - pulo); cr.scale(s * vira, s)
    if sombra and not so_busto:
        cr.save(); cr.set_source_rgba(0.1, 0.06, 0.2, 0.2); cr.translate(0, 8); cr.scale(tw * 0.78, 20)
        cr.arc(0, 0, 1, 0, 2 * math.pi); cr.fill(); cr.restore()
    if K["mola"] and not so_busto:
        _m = math.sin(t * 5.2 + semente * 3.1)
        cr.scale(1 - 0.035 * K["mola"] * _m, 1 + 0.045 * K["mola"] * _m)
    if inclina:
        cr.rotate(math.radians(inclina))
    fase = andar * 2 * math.pi
    bob = abs(math.sin(fase)) * 11 if andar else math.sin(t * 2.2 + semente) * 2.2
    pa, pb = (math.sin(fase) * 24, -math.sin(fase) * 24) if andar else (2, -2)
    if pulo > 8 and not andar:
        kk = min(1.0, pulo / 50); pa, pb = 2 + 20 * kk, -2 - 20 * kk
    if andar:
        be, bd = be + math.sin(fase) * 20, bd - math.sin(fase) * 20
    topo = -(hip + th - 22) - bob            # linha do queixo / topo do tronco antigo
    ty = topo + (28 if ad_ else 22)          # topo do tronco (sobra um pescocinho)
    tth = -hip - bob + 22 - ty               # altura do tronco
    longa_p = L["perna"] != "curta" and not L["vestido"]
    # ---- pernas
    if not so_busto:
        for lado, ang in ((-1, pa), (1, pb)):
            cr.save(); cr.translate(lado * tw * 0.2, -hip - bob); cr.rotate(math.radians(ang))
            if longa_p:
                rrect(cr, -legw / 2, -legw / 2, legw, leg + legw * 0.6, legw / 2, calca)
            else:
                rrect(cr, -legw * 0.32, 0, legw * 0.64, leg + 8, legw * 0.3, pele)
                if not L["vestido"]:
                    rrect(cr, -legw / 2 - 3, -legw / 2, legw + 6, leg * 0.5, 14, calca)
            _sapato(cr, 0, leg + legw * 0.4, legw, L, lado)
            cr.restore()
        if L["vestido"]:
            poly(cr, [(-tw * 0.5, -hip - 40 - bob), (tw * 0.5, -hip - 40 - bob), (tw * 0.7, -hip + leg * 0.45 - bob),
                      (-tw * 0.7, -hip + leg * 0.45 - bob)], camisa)
            for i in (-1, 0, 1):
                linha(cr, [(i * tw * 0.2, -hip - bob), (i * tw * 0.3, -hip + leg * 0.43 - bob)], esc(camisa, 0.22), 4.5)
        else:
            rrect(cr, -tw * 0.2 - legw / 2, -hip - bob - legw * 0.55, tw * 0.4 + legw, legw * 0.9, 14, calca)
            ret(cr, -tw * 0.2 - legw / 2 + LW / 2, -hip - bob, tw * 0.4 + legw - LW, legw * 0.4, calca)
            linha(cr, [(0, -hip - bob - 6), (0, -hip - bob + legw * 0.36)], lw=4.5)

    if not so_busto:
        _extra(cr, L, "pernas", tw=tw, ty=ty, tth=tth, hip=hip, bob=bob, leg=leg, t=t)
    # ---- bracos
    def braco(lado, ang, cot, mao):
        sx, sy = lado * (tw * 0.5 - 13), ty + 27
        a1 = math.radians(ang) * (-lado)
        c1 = arm * 0.5
        ex, ey = sx - math.sin(a1) * c1, sy + math.cos(a1) * c1
        a2 = a1 + math.radians(cot) * (-lado)
        hx, hy = ex - math.sin(a2) * c1, ey + math.cos(a2) * c1
        longa = L["manga"] == "longa"
        cant = (L.get("manga_cor") or camisa) if longa else pele
        lb = armw * (1.06 if longa else 0.9)
        for (qx, qy, qc, qa, qcor) in ((ex, ey, c1, a2, cant), (sx, sy, c1, a1, L.get("manga_cor") or camisa)):
            cr.save(); cr.translate(qx, qy); cr.rotate(qa)
            cr.new_path(); rrect_path(cr, -lb / 2, -lb / 2, lb, qc + lb, lb / 2); fill_stroke(cr, qcor)
            cr.restore()
        circ(cr, hx, hy, armw * 0.66, pele)
        if mao:
            mao(cr, hx, hy)

    hy0 = topo - (98 if not ad_ else 96)
    hrot = math.radians(cab + math.sin(t * 1.3 + semente * 2.1) * 1.3)
    cr.save(); _cabeca_tf(cr, hy0, hry, hrot); _cabelo_tras(cr, L, hrx, hry); cr.restore()
    if not frente[0]:
        braco(-1, be, ae, mao_e)
    if not frente[1]:
        braco(1, bd, ad, mao_d)
    # ---- pescoco
    rrect(cr, -24, topo - 22, 48, ty - topo + 44, 12, pele)
    ret(cr, -24 + LW / 2, topo - 4, 48 - LW, 16, esc(pele, 0.2))
    # ---- tronco
    if L["estampa"] == "capuz":
        ellipse(cr, 0, ty + 6, tw * 0.47, 50, esc(camisa, 0.14))
    cr.new_path(); r1, r2 = 46, 20
    cr.arc(tw / 2 - r1, ty + r1, r1, -math.pi / 2, 0); cr.arc(tw / 2 - r2 - 3, ty + tth - r2, r2, 0, math.pi / 2)
    cr.arc(-tw / 2 + r2 + 3, ty + tth - r2, r2, math.pi / 2, math.pi); cr.arc(-tw / 2 + r1, ty + r1, r1, math.pi, 3 * math.pi / 2)
    cr.close_path(); tp = cr.copy_path()
    cr.set_source_rgb(*camisa); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(tp); cr.clip()
    est = L["estampa"]
    if est == "estrela":
        estrela(cr, 0, ty + tth * 0.52, tth * 0.22, L["cor2"])
    elif est == "listras":
        for i in range(5):
            ret(cr, -tw / 2, ty + 22 + i * 40, tw, 18, L["cor2"])
    elif est == "listras_v":
        for i in range(4):
            ret(cr, -tw / 2 + 20 + i * (tw / 4), ty, 13, tth, L["cor2"])
    elif est == "xadrez":
        for i in range(6):
            ret(cr, -tw / 2 + i * (tw / 5) - 8, ty, 12, tth, L["cor2"], 0.55)
            ret(cr, -tw / 2, ty + i * (tth / 5) - 8, tw, 12, L["cor2"], 0.55)
    elif est == "avental":
        rrect(cr, -tw * 0.36, ty + 40, tw * 0.72, tth, 16, L["cor2"])
        rrect(cr, -tw * 0.2, ty + tth * 0.55, tw * 0.4, tth * 0.26, 10, esc(L["cor2"], 0.1), lw=4.5)
    elif est == "capuz":
        rrect(cr, -tw * 0.28, ty + tth * 0.56, tw * 0.56, tth * 0.3, 18, esc(camisa, 0.12), lw=4.5)
        linha(cr, [(-16, ty + 20), (-20, ty + 78)], (0.96, 0.96, 0.98), 5); linha(cr, [(16, ty + 20), (20, ty + 78)], (0.96, 0.96, 0.98), 5)
    elif est == "bolinhas":
        for i in range(4):
            for j in range(4):
                circ(cr, -tw / 2 + 28 + i * tw / 4 + (j % 2) * 16, ty + 28 + j * tth / 4, 8.5, L["cor2"], stroke=False)
    elif est == "coracao":
        coracao(cr, 0, ty + tth * 0.5, tth * 0.16, L["cor2"], stroke=False)
    elif est == "gravata":
        poly(cr, [(-14, ty + 16), (14, ty + 16), (20, ty + tth * 0.6), (0, ty + tth * 0.72), (-20, ty + tth * 0.6)], L["cor2"])
    # sombra chapada: lado direito e embaixo do queixo; brilho fino na esquerda
    if est != "capuz":                                             # gola
        ellipse(cr, 0, ty - 2, 31, 17, pele); ret(cr, -26, ty - 12, 52, 12, esc(pele, 0.2))
        ellipse(cr, 0, ty - 2, 31, 17, (0, 0, 0), stroke=True, alfa=0.0)
    cr.restore()
    cr.new_path(); cr.append_path(tp); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    if not costas:
        _extra(cr, L, "tronco", tw=tw, ty=ty, tth=tth, t=t)
    if L["corrente"]:
        for cor_c, lw_c in ((LINHA, 7.5), ((0.86, 0.88, 0.93), 4)):
            cr.new_path(); cr.move_to(-25, ty + 1); cr.curve_to(-20, ty + 34, 20, ty + 34, 25, ty + 1)
            cr.set_source_rgb(*cor_c); cr.set_line_width(lw_c)
            if lw_c < 5:
                cr.set_dash([5, 3.5])
            cr.stroke(); cr.set_dash([])
    # ---- cabeca
    cr.save(); _cabeca_tf(cr, hy0, hry, hrot)
    if L["tipo"] in ("cacheado", "coque", "marias"):               # volume que fica acima dos ombros: redesenha por cima
        _cabelo_tras(cr, L, hrx, hry)
    for sx in (-1, 1):                                             # orelhas
        ellipse(cr, sx * (hrx + 2), hry * 0.2, hry * 0.17, hry * 0.2, pele)
        cr.new_path(); cr.set_source_rgb(*esc(pele, 0.38)); cr.set_line_width(4.5)
        cr.arc(sx * (hrx + 5), hry * 0.2, hry * 0.1, math.radians(60 if sx > 0 else 120) - 1.6, math.radians(60 if sx > 0 else 120) + 1.6)
        cr.stroke()
    _cabeca_path(cr, hrx, hry); hp = cr.copy_path()
    cr.set_source_rgb(*pele); cr.fill()
    if costas:                                                     # visto de costas: so cabelo
        cr.new_path(); cr.append_path(hp)
        if L["tipo"] == "careca":
            fill_stroke(cr, pele)
            cr.save(); cr.new_path(); cr.append_path(hp); cr.clip(); ret(cr, -hrx - 10, hry * 0.1, 2 * hrx + 20, hry, L["cabelo"]); cr.restore()
        else:
            fill_stroke(cr, L["cabelo"])
            for i in range(-2, 3):
                linha(cr, [(i * hrx * 0.3, -hry * 0.7), (i * hrx * 0.36, hry * 0.5)], esc(L["cabelo"], 0.25), 4)
        cr.restore()
        if frente[0]:
            braco(-1, be, ae, mao_e)
        if frente[1]:
            braco(1, bd, ad, mao_d)
        cr.restore()
        return
    cr.save(); cr.new_path(); cr.append_path(hp); cr.clip()
    bi, bo, modo, pup, bc = EXPR[expr]
    ey = 12
    for sx in (-1, 1):
        ellipse(cr, sx * hrx * 0.7, ey + er + 14, 21 + 8 * corar, 14 + 5 * corar, mix(pele, (0.95, 0.35, 0.35), 0.45 + 0.4 * min(1, corar)),
                stroke=False, alfa=min(1.0, 0.75 + 0.25 * corar))
    if L["barba"]:
        cr.new_path(); cr.move_to(-hrx - 6, hry * 0.0); cr.curve_to(-hrx * 0.62, hry * 0.3, -hrx * 0.4, hry * 0.36, 0, hry * 0.34)
        cr.curve_to(hrx * 0.4, hry * 0.36, hrx * 0.62, hry * 0.3, hrx + 6, hry * 0.0)
        cr.line_to(hrx + 6, hry + 6); cr.line_to(-hrx - 6, hry + 6); cr.close_path(); fill_stroke(cr, L["barba"])
        for i in (-2, -1, 1, 2):
            linha(cr, [(i * hrx * 0.24, hry * 0.62), (i * hrx * 0.22, hry * 0.8)], cla(L["barba"], 0.25), 4)
    cr.restore()
    cr.new_path(); cr.append_path(hp); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    if L["sardas"]:
        for sx in (-1, 1):
            for dx, dy in ((-10, 0), (5, -7), (14, 5)):
                circ(cr, sx * hrx * 0.6 + dx, ey + er + 14 + dy, 3.2, esc(pele, 0.45), stroke=False)
    _olhos(cr, L, t, esp, er, ey, olhar, modo, pup, semente, verm or expr == "choro")
    if L["oculos"]:
        for sx in (-1, 1):
            cr.new_path(); cr.arc(sx * esp, ey, er + 8, 0, 2 * math.pi)
            cr.set_source_rgba(1, 1, 1, 0.16); cr.fill_preserve(); cr.set_source_rgb(*LINHA); cr.set_line_width(5.5); cr.stroke()
        linha(cr, [(-esp + er + 8, ey - 4), (esp - er - 8, ey - 4)], lw=5.5)
    # sobrancelhas (grossas, cor do cabelo escurecida)
    cs = L["sobr"] or (esc(L["cabelo"], 0.55) if lum(L["cabelo"]) < 0.6 else esc(L["cabelo"], 0.3))
    by = ey - er - 13
    cr.set_source_rgb(*cs); cr.set_line_width(8)
    for sx in (-1, 1):
        bi2 = bi + (8 if (expr == "pensativo" and sx == 1) else 0)
        x0, y0, x1, y1 = sx * (esp - er * 0.82), by - bi2, sx * (esp + er * 0.9), by - bo
        cr.new_path(); cr.move_to(x0, y0); cr.curve_to(x0 + (x1 - x0) * 0.35, y0 - 7, x0 + (x1 - x0) * 0.7, y1 - 7, x1, y1)
        cr.stroke()
    # nariz
    cr.new_path(); cr.set_source_rgb(*esc(pele, 0.62)); cr.set_line_width(5)
    ny = ey + er * 0.95
    cr.move_to(-7, ny - 2); cr.curve_to(-4, ny + 7, 4, ny + 7, 7, ny - 2); cr.stroke()
    _cabelo_frente(cr, L, hrx, hry)
    _extra(cr, L, "cabeca", hrx=hrx, hry=hry, t=t)
    _boca(cr, bc, hry * 0.6, 46 if not ad_ else 42, t, fala)
    if L["bigode"]:
        my = hry * 0.5
        cr.new_path(); cr.move_to(0, my - 12)
        cr.curve_to(22, my - 26, 52, my - 10, 62, my + 10); cr.curve_to(40, my + 14, 18, my + 10, 0, my + 2)
        cr.curve_to(-18, my + 10, -40, my + 14, -62, my + 10); cr.curve_to(-52, my - 10, -22, my - 26, 0, my - 12)
        cr.close_path(); fill_stroke(cr, L["bigode"])
    if lagrima or expr == "choro":
        for sx in (-1, 1):
            k = ((t * 0.9 + (0.5 if sx > 0 else 0)) % 1)
            gx, gy = sx * (esp + 4), ey + er + 6 + k * 80
            cr.new_path(); cr.move_to(gx, gy - 17); cr.curve_to(gx + 14, gy + 2, gx + 10, gy + 15, gx, gy + 15)
            cr.curve_to(gx - 10, gy + 15, gx - 14, gy + 2, gx, gy - 17)
            fill_stroke(cr, (0.6, 0.84, 1.0), lw=4, alfa=1 - k * 0.7)
    cr.restore()
    if frente[0]:
        braco(-1, be, ae, mao_e)
    if frente[1]:
        braco(1, bd, ad, mao_d)
    cr.restore()


def _boneco_volume(cr, x, y, s, *a, **k):
    """Boneco com volume: luz suave vindo de cima/esquerda, sombra embaixo/direita e um filete de luz na borda."""
    cr.push_group(); _boneco(cr, x, y, s, *a, **k); pat = cr.pop_group()
    cr.set_source(pat); cr.paint()
    alto = (800 if a[1].get("adulto") else 680) * s
    g = cairo.LinearGradient(x - 260 * s, y - alto, x + 260 * s, y)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.4); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.0)
    g.add_color_stop_rgba(0.62, 0.2, 0.12, 0.35, 0.0); g.add_color_stop_rgba(1, 0.2, 0.12, 0.35, 0.5)
    cr.set_source(g); cr.mask(pat)
    cr.push_group()
    cr.set_source_rgba(1, 0.96, 0.85, 0.85); cr.mask(pat)
    cr.save(); cr.set_operator(cairo.OPERATOR_DEST_OUT); cr.translate(7 * s, 6 * s); cr.set_source_rgba(0, 0, 0, 1); cr.mask(pat); cr.restore()
    rim = cr.pop_group(); cr.set_source(rim); cr.paint()


def boneco(cr, *a, **k):
    """Com K['recorte'] = (dx, dy, alfa): desenha o boneco como papel recortado, com sombra deslocada embaixo."""
    rc = K.get("recorte")
    if K.get("oculto"):
        return
    if K.get("volume"):
        return _boneco_volume(cr, *a, **k)
    if not rc:
        return _boneco(cr, *a, **k)
    k["sombra"] = False
    cr.push_group(); _boneco(cr, *a, **k); pat = cr.pop_group()
    b = K.get("borda", 0)
    offs = [(0, 0)] + ([(b * math.cos(j * math.pi / 6), b * math.sin(j * math.pi / 6)) for j in range(12)] if b else [])
    for dx, dy in offs:
        cr.save(); cr.translate(rc[0] + dx, rc[1] + dy); cr.set_source_rgba(0.12, 0.06, 0.1, rc[2] / (1 + len(offs) * 0.25)); cr.mask(pat); cr.restore()
    for dx, dy in offs[1:]:
        cr.save(); cr.translate(dx, dy); cr.set_source_rgb(0.99, 0.97, 0.92); cr.mask(pat); cr.restore()
    cr.set_source(pat); cr.paint()


def altura_cabeca(L, s, sentado=False):
    """Distancia do chao ate o centro da cabeca (para ligar ondas e baloes)."""
    ad_ = L["adulto"]
    hip, th, sobe = (290, 250, 96) if ad_ else (190, 190, 98)
    _kc = K["corpo"] if not ad_ else (1 + (K["corpo"] - 1) * 0.5)
    hip, th = hip * _kc, th * _kc
    if sentado:
        hip -= 90
    hry = 114 if ad_ else 117
    return (hip + th - 22 + sobe + 0.85 * hry * (K["cab"] - 1)) * s


# ------------------------------------------------------------ elenco
NINO = look(pele="#E5A57A", cabelo="#5A3A2C", tipo="cacheado", camisa="#33323A", calca="#5A5C6B", perna="longa",
            sapato="#3B3338", sola="#6B5A50", iris="#70432A", corrente=True)
NINO_PIJ = look(pele="#E3A277", cabelo="#4B2E22", tipo="cacheado", camisa="#8FB8E8", cor2="#5E8CC9", estampa="listras_v",
                manga="longa", calca="#5E8CC9", perna="longa", sapato="#8FB8E8", sola="#8FB8E8", iris="#70432A")
CAIO = look(pele="#F4CDAE", cabelo="#6B4630", tipo="liso", camisa="#9AA4B4", manga="longa", estampa="capuz",
            calca="#4E5A7E", perna="longa", sapato="#D5D9E0", sardas=True, largo=1.06, iris="#5E7FA3")
CAIO_PIJ = look(pele="#F4CDAE", cabelo="#6B4630", tipo="liso", camisa="#B9DDB0", cor2="#FFFFFF", estampa="bolinhas",
                manga="longa", calca="#8FC48A", perna="longa", sapato="#B9DDB0", sola="#B9DDB0", sardas=True, iris="#5E7FA3")
CIDA = look(adulto=True, pele="#8D5B3F", cabelo="#E9E6E0", tipo="coque", camisa="#F2A7A0", estampa="avental",
            calca="#7A5C8E", perna="longa", sapato="#5B4A6A", oculos=True, iris="#3E2A20")
JORGE = look(adulto=True, pele="#EDBB97", cabelo="#F4F1EA", tipo="careca", camisa="#9CC9D8", manga="longa",
             calca="#7B8794", perna="longa", sapato="#6B4A32", sola="#3E2C22", bigode="#F4F1EA", iris="#5E7FA3")
NEIDE = look(adulto=True, pele="#E8B090", cabelo="#DAD3E6", tipo="cacheado", camisa="#B79AD9", cor2="#FFFFFF",
             estampa="bolinhas", vestido=True, sapato="#7A5C8E", sola="#5B4A6A", oculos=True, iris="#5B7A52")
PAI = look(adulto=True, pele="#D9966B", cabelo="#3A241C", tipo="curto", camisa="#7DB57A", cor2="#4E8A57",
           estampa="xadrez", calca="#6F7A8A", perna="longa", sapato="#3C3A45", sola="#DAD3C8", barba="#3A241C", iris="#70432A")
COLEGAS = [
    look(pele="#F0C09A", cabelo="#C8632C", tipo="espetado", camisa="#6FBF73", calca="#3F4E6B", iris="#4E7A4A"),
    look(pele="#8D5B3F", cabelo="#2A1D1A", tipo="marias", camisa="#F7C948", cor2="#E2553F", calca="#D56A9A", iris="#3E2A20"),
    look(pele="#6E4630", cabelo="#3B6FD4", tipo="bone", camisa="#4FA3E3", estampa="listras", calca="#3C3A45", iris="#2E1E18"),
    look(pele="#F6D2B6", cabelo="#E8C26A", tipo="longo", camisa="#EE8FB4", estampa="coracao", calca="#7C6BC9", iris="#5E7FA3"),
    look(pele="#D9966B", cabelo="#2A242E", tipo="curto", camisa="#F28C38", calca="#4E5A7E", oculos=True, iris="#3E2A20"),
]


# ------------------------------------------------------------ onda de pensamento, baloes, efeitos
def onda(cr, x1, y1, x2, y2, t, cor=AZUL, alfa=1.0, amp=20, larg=13, prog=1.0, vel=2.6, flat=0.0):
    """Fita ondulada que viaja de (x1,y1) para (x2,y2). prog = quanto do caminho ja apareceu. flat = 1 vira reta."""
    if alfa <= 0.01 or prog <= 0.01:
        return
    dx, dy = x2 - x1, y2 - y1
    comp = math.hypot(dx, dy) or 1
    nx, ny = -dy / comp, dx / comp
    n = max(12, int(comp / 14))
    pts = []
    for i in range(int(n * prog) + 1):
        k = i / n
        env = math.sin(k * math.pi) ** 0.6
        o = math.sin(k * comp / 46 - t * vel * 2.4) * amp * env * (1 - flat)
        arco = -math.sin(k * math.pi) * comp * 0.12
        pts.append((x1 + dx * k + nx * o, y1 + dy * k + ny * o + arco))
    if len(pts) < 2:
        return
    linha(cr, pts, cor, larg * 2.8, alfa * 0.2)
    linha(cr, pts, mix(cor, (0, 0, 0.2), 0.25), larg + 5, alfa * 0.9)
    linha(cr, pts, cor, larg, alfa)
    linha(cr, pts, mix(cor, (1, 1, 1), 0.75), larg * 0.34, alfa * 0.95)
    for j in range(3):
        k = ((t * 0.55 * vel / 2.6 + j / 3) % 1)
        if k < prog:
            p = pts[min(len(pts) - 1, int(k * n))]
            circ(cr, p[0], p[1], larg * 0.9, (1, 1, 1), stroke=False, alfa=alfa * 0.95 * (1 - flat))


def sinal(cr, x, y, t, cor=AZUL, alfa=1.0, s=1.0):
    """Arquinhos de 'recebendo' ao lado da cabeca."""
    for i in range(3):
        k = ((t * 1.3 + i / 3) % 1)
        cr.new_path(); cr.set_source_rgba(*cor, alfa * (1 - k)); cr.set_line_width(9 * s)
        cr.arc(x, y, (30 + k * 70) * s, math.radians(-150), math.radians(-30)); cr.stroke()


def balao_pensa(cr, x, y, w, h, t, rabo=(0, 0), cor=(1, 1, 1), alfa=1.0, esc=1.0):
    """Nuvem de pensamento centrada em (x,y). rabo = ponto de onde saem as bolinhas."""
    def d(c):
        c.save(); c.translate(x, y); c.scale(esc, esc); c.translate(-x, -y)
        n = 9
        for i in range(n):
            a = i / n * 2 * math.pi
            circ(c, x + math.cos(a) * w * 0.4, y + math.sin(a) * h * 0.36, min(w, h) * 0.27 + math.sin(t * 2 + i) * 3, cor)
        ellipse(c, x, y, w * 0.47, h * 0.42, cor, stroke=False)
        for i in range(n):
            a = i / n * 2 * math.pi
            circ(c, x + math.cos(a) * w * 0.4, y + math.sin(a) * h * 0.36, min(w, h) * 0.27 - LW + math.sin(t * 2 + i) * 3,
                 cor, stroke=False)
        c.restore()
        if rabo != (0, 0):
            for i, k in enumerate((0.55, 0.8)):
                bx = x + (rabo[0] - x) * k; by2 = y + h * 0.4 + (rabo[1] - y - h * 0.4) * k
                circ(c, bx, by2, 26 - i * 10, cor)
    com_alfa(cr, alfa, d)


def balao_fala(cr, x, y, w, h, ponta=(0, 0), cor=(1, 1, 1), esc=1.0):
    cr.save(); cr.translate(x, y); cr.scale(esc, esc); cr.translate(-x, -y)
    if ponta != (0, 0):
        poly(cr, [(x - 30, y + h * 0.3), (x + 30, y + h * 0.3), ponta], cor)
    rrect(cr, x - w / 2, y - h / 2, w, h, min(w, h) * 0.4, cor)
    if ponta != (0, 0):
        poly(cr, [(x - 24, y + h * 0.3), (x + 24, y + h * 0.3), (x + (ponta[0] - x) * 0.6, y + (ponta[1] - y) * 0.6)], cor,
             stroke=False)
    cr.restore()


def manuscrito(cr, linhas, x, y, tam, t, ini=0.0, vel=26, cor=(0.13, 0.33, 0.62), fundo=True, alfa=1.0, borda=AZUL):
    """Frase de pensamento escrita a mao (aparece letra por letra), numa plaquinha clara."""
    if isinstance(linhas, str):
        linhas = [linhas]
    total = sum(len(a) for a in linhas)
    k = int(max(0, (t - ini)) * vel)
    if t < ini:
        return
    cr.select_font_face("Amatic SC", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(tam)
    larg = max(cr.text_extents(a).x_advance for a in linhas)
    alt = tam * 1.02 * len(linhas)
    esc = pop(t, ini, 0.28)
    cr.save(); cr.translate(x, y); cr.scale(esc, esc); cr.translate(-x, -y)
    if fundo:
        rrect(cr, x - larg / 2 - 46, y - alt / 2 - 30, larg + 92, alt + 60, 44, (0.94, 0.98, 1.0), alfa=alfa * 0.96, lw=7)
        cr.new_path(); rrect_path(cr, x - larg / 2 - 46, y - alt / 2 - 30, larg + 92, alt + 60, 44)
        cr.set_source_rgba(*borda, alfa); cr.set_line_width(8); cr.stroke()
    rest = k
    for i, a in enumerate(linhas):
        mostra = a[:max(0, rest)]; rest -= len(a)
        wl = cr.text_extents(a).x_advance
        cr.select_font_face("Amatic SC", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(tam)
        cr.new_path(); cr.move_to(x - wl / 2, y - alt / 2 + tam * 0.82 + i * tam * 1.02)
        cr.set_source_rgba(*cor, alfa); cr.show_text(mostra)
    cr.restore(); cr.new_path()
    return k >= total


def puff(cr, x, y, prog, cor=(1, 1, 1), r=34, dist=140):
    if prog <= 0 or prog >= 1:
        return
    for i in range(8):
        a = i / 8 * 2 * math.pi
        d = dist * (0.3 + prog)
        cr.new_path(); cr.set_source_rgba(*cor, 1 - prog)
        cr.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.7, r * (1 - prog * 0.5), 0, 2 * math.pi); cr.fill()


def impacto(cr, x, y, prog, cor=(1, 0.85, 0.2), r=120):
    """Estrelinha de batida."""
    if prog <= 0 or prog >= 1:
        return
    for i in range(8):
        a = i / 8 * 2 * math.pi + 0.3
        r0, r1 = r * (0.35 + prog * 0.5), r * (0.6 + prog * 0.9)
        linha(cr, [(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], cor, 12,
              1 - prog)


def simbolo(cr, s, x, y, tam, t, ini=0.0, cor=LINHA, fundo=(1, 1, 1), balanca=True):
    """Bolinha com '?' ou '!' que estoura na tela."""
    e = pop(t, ini)
    if e <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(e, e)
    if balanca:
        cr.rotate(math.sin(t * 5) * 0.12)
    circ(cr, 0, 0, tam * 0.72, fundo)
    texto(cr, s, 0, tam * 0.36, tam, cor)
    cr.restore()


def confete(cr, t, n=40, y0=0, y1=H, alfa=1.0):
    cores = [hexc(c) for c in ("#F7C948", "#EE8FB4", "#4FA3E3", "#6FBF73", "#E2553F")]
    for i in range(n):
        x = (i * 173.3) % W + math.sin(t * 2 + i) * 30
        y = y0 + ((i * 97.1 + t * (160 + (i % 5) * 40)) % (y1 - y0))
        cr.save(); cr.translate(x, y); cr.rotate(t * 3 + i); ret(cr, -12, -6, 24, 12, cores[i % 5], alfa); cr.restore()


def vinheta(cr, forca=0.35, cor=(0.05, 0.05, 0.15)):
    g = cairo.RadialGradient(W / 2, H * 0.45, H * 0.3, W / 2, H * 0.45, H * 0.75)
    g.add_color_stop_rgba(0, *cor, 0); g.add_color_stop_rgba(1, *cor, forca)
    cr.set_source(g); cr.paint()


def tinta(cr, cor, alfa):
    if alfa > 0.003:
        cr.set_source_rgba(*cor, alfa); cr.paint()


# ------------------------------------------------------------ pecas de cenario
def nuvem(cr, x, y, s=1.0, cor=(1, 1, 1), alfa=1.0):
    for dx, dy, r in ((-60, 8, 46), (-10, -14, 64), (50, 4, 50), (95, 16, 34)):
        circ(cr, x + dx * s, y + dy * s, r * s, cor, stroke=False, alfa=alfa)
    cr.new_path(); rrect_path(cr, x - 100 * s, y + 10 * s, 225 * s, 42 * s, 21 * s); cr.set_source_rgba(*cor, alfa); cr.fill()


def arvore(cr, x, y, s=1.0, copa=(0.48, 0.74, 0.45), t=0.0):
    rrect(cr, x - 22 * s, y - 230 * s, 44 * s, 240 * s, 10 * s, hexc("#9A6B45"))
    b = math.sin(t * 1.4 + x) * 5 * s
    for dx, dy, r in ((-80, -280, 85), (70, -290, 90), (0, -380, 110), (-10, -260, 80)):
        circ(cr, x + dx * s + b, y + dy * s, r * s, copa)
    for dx, dy, r in ((-80, -280, 80), (70, -290, 85), (0, -380, 104), (-10, -260, 80)):
        circ(cr, x + dx * s + b, y + dy * s, r * s - 2, copa, stroke=False)


def casa(cr, x, y, w, h, cor, telhado=hexc("#C8574A"), luz=True, porta=hexc("#B07A4F"), chamine=True):
    """(x,y) = canto de baixo-esquerda."""
    jc = hexc("#FFE9A3") if luz else hexc("#56608F")
    if chamine:
        rrect(cr, x + w * 0.68, y - h - w * 0.36, w * 0.13, w * 0.3, 4, mix(telhado, (0, 0, 0), 0.15))
    rrect(cr, x, y - h, w, h, 6, cor)
    poly(cr, [(x - 30, y - h + 4), (x + w / 2, y - h - w * 0.42), (x + w + 30, y - h + 4)], telhado)
    for fx in (0.14, 0.6):
        rrect(cr, x + w * fx, y - h * 0.8, w * 0.26, w * 0.26, 6, jc)
        linha(cr, [(x + w * (fx + 0.13), y - h * 0.8), (x + w * (fx + 0.13), y - h * 0.8 + w * 0.26)], lw=4)
        linha(cr, [(x + w * fx, y - h * 0.8 + w * 0.13), (x + w * (fx + 0.26), y - h * 0.8 + w * 0.13)], lw=4)
    rrect(cr, x + w * 0.39, y - h * 0.44, w * 0.22, h * 0.44, 8, porta)
    circ(cr, x + w * 0.56, y - h * 0.22, 7, hexc("#FFE9A3"), lw=3)


def poste(cr, x, y, aceso=False, t=0.0):
    rrect(cr, x - 9, y - 520, 18, 520, 6, hexc("#5B6170"))
    rrect(cr, x - 46, y - 560, 92, 50, 18, hexc("#FFE9A3") if aceso else hexc("#DDE3EA"))
    if aceso:
        g = cairo.RadialGradient(x, y - 535, 10, x, y - 535, 260)
        g.add_color_stop_rgba(0, 1, 0.93, 0.6, 0.45); g.add_color_stop_rgba(1, 1, 0.93, 0.6, 0)
        cr.set_source(g); cr.arc(x, y - 535, 260, 0, 2 * math.pi); cr.fill()


def rua(cr, t, hora="tarde", desloc=0.0, chao_y=1330):
    """Rua do bairro. hora: dia, tarde, noite, manha. desloc move as casas (camera lateral)."""
    ceus = dict(dia=("#8FD0F0", "#D8F1FB"), tarde=("#F2A07B", "#FBD9A8"), noite=("#1F2552", "#3B4484"),
                manha=("#F9C9B0", "#CDE9F7"))
    c0, c1 = (hexc(c) for c in ceus[hora])
    grad_v(cr, 0, chao_y, c0, c1)
    if hora == "noite":
        for i in range(34):
            a = 0.45 + 0.55 * math.sin(t * 2.4 + i * 1.7)
            circ(cr, (i * 137.5) % W, (i * 89.3) % 760 + 60, 4 + (i % 3), (1, 1, 0.88), stroke=False, alfa=a)
        circ(cr, 850, 300, 84, hexc("#FFF1B8"), stroke=False); circ(cr, 884, 276, 72, c0, stroke=False)
    else:
        sol = dict(dia=(860, 260, "#FFE27A"), tarde=(820, 620, "#FFD08A"), manha=(220, 600, "#FFE9A8"))[hora]
        circ(cr, sol[0], sol[1], 150, hexc(sol[2]), stroke=False, alfa=0.35)
        circ(cr, sol[0], sol[1], 96, hexc(sol[2]), stroke=False)
        nc = (1, 1, 1) if hora != "tarde" else (1, 0.93, 0.88)
        nuvem(cr, (180 + t * 14) % (W + 300) - 150, 300, 1.1, nc, 0.95)
        nuvem(cr, (700 + t * 9) % (W + 300) - 150, 470, 0.8, nc, 0.85)
    morro = mix(c1, hexc("#6FA06B") if hora != "noite" else hexc("#20294F"), 0.6)
    ellipse(cr, 240 - desloc * 0.2, chao_y + 60, 520, 330, morro, stroke=False)
    ellipse(cr, 900 - desloc * 0.2, chao_y + 80, 560, 280, mix(morro, (0, 0, 0), 0.06), stroke=False)
    luz = hora in ("tarde", "noite")
    esc = 0.0 if hora != "noite" else 0.38
    cores = ["#F2A7A0", "#A7C7E7", "#F7D488", "#B9E0A5", "#D9B8E8", "#F2A7A0", "#A7C7E7"]
    for i, cc in enumerate(cores):
        hx = -260 + i * 300 - desloc
        if -400 < hx < W + 100:
            if i % 3 == 1:
                arvore(cr, hx - 30, chao_y + 4, 0.95, mix(hexc("#7CC47A"), (0.1, 0.15, 0.3), esc), t)
            casa(cr, hx, chao_y + 6, 250, 360 + (i % 2) * 70, mix(hexc(cc), (0.12, 0.15, 0.35), esc), luz=luz,
                 telhado=mix(hexc("#C8574A") if i % 2 else hexc("#8E6BB0"), (0.1, 0.1, 0.3), esc))
    # cerca, calcada, rua
    for i in range(-1, 14):
        fx = i * 90 - (desloc % 90)
        rrect(cr, fx, chao_y - 70, 62, 84, 10, mix(hexc("#F4E7CF"), (0.15, 0.18, 0.4), esc), lw=4)
    ret(cr, 0, chao_y, W, 150, mix(hexc("#E3D3B5"), (0.15, 0.18, 0.4), esc))
    linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    for i in range(-1, 8):
        linha(cr, [(i * 180 - (desloc % 180), chao_y), (i * 180 - (desloc % 180) - 40, chao_y + 150)], lw=3, alfa=0.35)
    ret(cr, 0, chao_y + 150, W, H - chao_y - 150, mix(hexc("#8E95A3"), (0.1, 0.12, 0.3), esc))
    linha(cr, [(0, chao_y + 150), (W, chao_y + 150)], lw=5)
    for i in range(-1, 6):
        rrect(cr, i * 260 - (desloc * 1.3 % 260), chao_y + 330, 150, 24, 8, (1, 1, 1), stroke=False, alfa=0.9)
    for px in (140, 760):
        poste(cr, px - (desloc % 1400) + (0 if px - desloc % 1400 > -100 else 1400), chao_y + 30, aceso=luz, t=t)


def parede(cr, cor, cor2=None, chao=hexc("#C89B6A"), chao_y=1380, padrao=None, rodape=True):
    grad_v(cr, 0, chao_y, cor, cor2 or mix(cor, (1, 1, 1), 0.18))
    if padrao == "bolinhas":
        for i in range(8):
            for j in range(11):
                circ(cr, 70 + i * 140 + (j % 2) * 70, 60 + j * 125, 10, mix(cor, (1, 1, 1), 0.35), stroke=False)
    elif padrao == "listras":
        for i in range(9):
            ret(cr, i * 130, 0, 60, chao_y, mix(cor, (1, 1, 1), 0.16))
    elif padrao == "estrelas":
        for i in range(7):
            for j in range(9):
                estrela(cr, 80 + i * 160 + (j % 2) * 80, 80 + j * 150, 16, mix(cor, (1, 1, 1), 0.3))
    ret(cr, 0, chao_y, W, H - chao_y, chao)
    for i in range(1, 6):
        linha(cr, [(0, chao_y + i * i * 22 + 30), (W, chao_y + i * i * 22 + 30)], lw=3, alfa=0.25)
    if rodape:
        ret(cr, 0, chao_y - 44, W, 44, mix(chao, (1, 1, 1), 0.35))
        linha(cr, [(0, chao_y - 44), (W, chao_y - 44)], lw=4); linha(cr, [(0, chao_y), (W, chao_y)], lw=5)


def janela(cr, x, y, w, h, t=0.0, noite=False, cortina=hexc("#F2A7A0")):
    ceu = hexc("#27306B") if noite else hexc("#BFE6F7")
    rrect(cr, x - 14, y - 14, w + 28, h + 28, 12, hexc("#F6F0E4"))
    rrect(cr, x, y, w, h, 6, ceu)
    cr.save(); cr.new_path(); cr.rectangle(x, y, w, h); cr.clip()
    if noite:
        circ(cr, x + w * 0.7, y + h * 0.3, w * 0.14, hexc("#FFF1B8"), stroke=False)
        for i in range(8):
            circ(cr, x + (i * 71) % w, y + (i * 53) % h, 4, (1, 1, 0.9), stroke=False,
                 alfa=0.5 + 0.5 * math.sin(t * 3 + i))
    else:
        circ(cr, x + w * 0.75, y + h * 0.25, w * 0.13, hexc("#FFE27A"), stroke=False)
        nuvem(cr, x + (w * 0.3 + t * 8) % (w + 200) - 100, y + h * 0.5, 0.5)
        ellipse(cr, x + w * 0.4, y + h * 1.05, w * 0.7, h * 0.3, hexc("#8FCB86"), stroke=False)
    cr.restore()
    linha(cr, [(x + w / 2, y), (x + w / 2, y + h)], lw=5); linha(cr, [(x, y + h / 2), (x + w, y + h / 2)], lw=5)
    if cortina:
        for sx, xx in ((1, x - 14), (-1, x + w + 14)):
            poly(cr, [(xx, y - 30), (xx + sx * w * 0.3, y - 30), (xx + sx * w * 0.18, y + h * 0.55), (xx + sx * w * 0.1, y + h + 24),
                      (xx, y + h + 24)], cortina)
        rrect(cr, x - 40, y - 46, w + 80, 22, 10, hexc("#9A6B45"))


def quadro(cr, x, y, w, h, cor=hexc("#BFE6F7"), tipo="morro"):
    rrect(cr, x, y, w, h, 8, hexc("#F6F0E4")); rrect(cr, x + 14, y + 14, w - 28, h - 28, 4, cor)
    cr.save(); cr.new_path(); cr.rectangle(x + 14, y + 14, w - 28, h - 28); cr.clip()
    if tipo == "morro":
        ellipse(cr, x + w * 0.35, y + h, w * 0.4, h * 0.45, hexc("#8FCB86"), stroke=False)
        circ(cr, x + w * 0.7, y + h * 0.35, w * 0.1, hexc("#FFE27A"), stroke=False)
    elif tipo == "coracao":
        coracao(cr, x + w / 2, y + h / 2, w * 0.2, stroke=False)
    elif tipo == "foguete":
        poly(cr, [(x + w * 0.5, y + h * 0.2), (x + w * 0.62, y + h * 0.65), (x + w * 0.38, y + h * 0.65)], hexc("#E2553F"),
             lw=4)
        estrela(cr, x + w * 0.25, y + h * 0.3, 12, hexc("#FFE27A")); estrela(cr, x + w * 0.75, y + h * 0.75, 10, hexc("#FFE27A"))
    cr.restore()


def cama_tras(cr, x, y, w=620, cor=hexc("#8E6BB0")):
    """(x,y) = canto de baixo-esquerda do pe da cama. Desenhar boneco e depois cama_frente."""
    rrect(cr, x - 20, y - 430, 60, 440, 16, mix(cor, (0, 0, 0), 0.2))          # cabeceira
    rrect(cr, x, y - 230, w, 120, 26, hexc("#FBF7EE"))                           # colchao
    rrect(cr, x + 26, y - 320, 210, 110, 44, hexc("#FFFFFF"))                    # travesseiro


def cama_frente(cr, x, y, w=620, cor=hexc("#8E6BB0"), dobra=hexc("#FFFFFF"), t=0.0, puxado=0.0):
    yy = y - 250 - puxado
    rrect(cr, x + 150, yy, w - 150, 260 + puxado, 34, cor)
    rrect(cr, x + 150, yy, w - 150, 54, 26, dobra)
    cr.save(); cr.new_path(); rrect_path(cr, x + 150, yy + 56, w - 150, 200 + puxado, 30); cr.clip()
    for i in range(5):
        for j in range(4):
            estrela(cr, x + 210 + i * 110 + (j % 2) * 50, yy + 100 + j * 60, 13, mix(cor, (1, 1, 1), 0.45))
    cr.restore()
    rrect(cr, x + w - 20, y - 300, 50, 310, 14, mix(cor, (0, 0, 0), 0.2))        # pe da cama
    for px in (x - 6, x + w - 10):
        rrect(cr, px, y - 10, 34, 50, 8, hexc("#7A5237"))


def abajur(cr, x, y, aceso=True):
    rrect(cr, x - 80, y - 120, 160, 120, 10, hexc("#B07A4F"))
    rrect(cr, x - 60, y - 96, 120, 34, 6, hexc("#9A6B45"))
    rrect(cr, x - 8, y - 210, 16, 92, 4, hexc("#5B6170"))
    poly(cr, [(x - 40, y - 290), (x + 40, y - 290), (x + 66, y - 200), (x - 66, y - 200)],
         hexc("#FFE27A") if aceso else hexc("#C9CED6"))
    if aceso:
        g = cairo.RadialGradient(x, y - 240, 10, x, y - 240, 330)
        g.add_color_stop_rgba(0, 1, 0.92, 0.55, 0.42); g.add_color_stop_rgba(1, 1, 0.92, 0.55, 0)
        cr.set_source(g); cr.arc(x, y - 240, 330, 0, 2 * math.pi); cr.fill()


def carteira(cr, x, y, s=1.0, cor=hexc("#E8B878")):
    """Carteira escolar vista de frente. (x,y) = centro do tampo."""
    for sx in (-1, 1):
        rrect(cr, x + sx * 105 * s - 9 * s, y, 18 * s, 190 * s, 6 * s, hexc("#7B8794"), lw=4)
    rrect(cr, x - 135 * s, y - 16 * s, 270 * s, 150 * s, 12 * s, mix(cor, (0, 0, 0), 0.14), lw=5)
    rrect(cr, x - 150 * s, y - 40 * s, 300 * s, 44 * s, 14 * s, cor, lw=5)


def lousa(cr, x, y, w, h, t=0.0, escrito=True):
    rrect(cr, x - 18, y - 18, w + 36, h + 36, 12, hexc("#B07A4F")); rrect(cr, x, y, w, h, 6, hexc("#3F7D62"))
    if escrito:
        for i in range(3):
            linha(cr, [(x + 50, y + 70 + i * 70), (x + w * (0.55 + 0.12 * ((i * 7) % 3)), y + 70 + i * 70)], (1, 1, 1), 7, 0.75)
        texto(cr, "2+2=4", x + w * 0.78, y + h * 0.8, 62, (1, 1, 1), fonte="Amatic SC", bold=True, alfa=0.85)
    rrect(cr, x + w * 0.3, y + h + 18, w * 0.4, 18, 6, hexc("#9A6B45"), lw=4)


def bola(cr, x, y, r, rot=0.0):
    circ(cr, x, y, r, (1, 1, 1))
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    pts = [(math.cos(math.radians(a * 72 - 90)) * r * 0.36, math.sin(math.radians(a * 72 - 90)) * r * 0.36) for a in range(5)]
    poly(cr, pts, LINHA, stroke=False)
    for p in pts:
        linha(cr, [p, (p[0] * 2.5, p[1] * 2.5)], lw=4)
    cr.restore()


def sacola(cr, x, y, s=1.0, cor=(0.96, 0.96, 0.98)):
    """Sacola de mercado; (x,y) = centro do fundo."""
    for sx in (-1, 1):
        cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW)
        cr.arc(x + sx * 30 * s, y - 150 * s, 26 * s, math.pi, 2 * math.pi); cr.stroke()
    poly(cr, [(x - 62 * s, y - 150 * s), (x + 62 * s, y - 150 * s), (x + 78 * s, y), (x - 78 * s, y)], cor)
    rrect(cr, x - 40 * s, y - 100 * s, 80 * s, 46 * s, 8 * s, hexc("#6FBF73"), lw=4)


def lancheira(cr, x, y, s=1.0, cor=hexc("#EE8FB4")):
    cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.arc(x, y - 96 * s, 36 * s, math.pi, 2 * math.pi)
    cr.stroke()
    rrect(cr, x - 80 * s, y - 100 * s, 160 * s, 100 * s, 20 * s, cor)
    rrect(cr, x - 16 * s, y - 66 * s, 32 * s, 24 * s, 6 * s, (1, 1, 1), lw=4)


def papel(cr, x, y, w, h, rot=0.0, cor=(1, 1, 1), linhas=3):
    cr.save(); cr.translate(x, y); cr.rotate(rot); rrect(cr, -w / 2, -h / 2, w, h, 6, cor, lw=5)
    for i in range(linhas):
        linha(cr, [(-w * 0.32, -h * 0.25 + i * h * 0.24), (w * 0.32 - (i % 2) * w * 0.2, -h * 0.25 + i * h * 0.24)],
              (0.55, 0.6, 0.7), 5)
    cr.restore()


def bolo(cr, x, y, s=1.0, t=0.0, vela="9", aceso=True):
    rrect(cr, x - 190 * s, y - 20 * s, 380 * s, 34 * s, 14 * s, hexc("#F6F0E4"))
    rrect(cr, x - 150 * s, y - 170 * s, 300 * s, 156 * s, 24 * s, hexc("#F4B6C8"))
    cr.save(); cr.new_path(); rrect_path(cr, x - 150 * s, y - 170 * s, 300 * s, 156 * s, 24 * s); cr.clip()
    for i in range(6):
        circ(cr, x - 150 * s + i * 60 * s, y - 160 * s, 44 * s, (1, 1, 1))
    ret(cr, x - 150 * s, y - 200 * s, 300 * s, 44 * s, (1, 1, 1))
    cr.restore()
    for i in range(5):
        circ(cr, x - 110 * s + i * 55 * s, y - 60 * s, 12 * s, hexc(["#F7C948", "#4FA3E3", "#6FBF73", "#E2553F", "#8E6BB0"][i]), lw=3)
    rrect(cr, x - 30 * s, y - 290 * s, 60 * s, 120 * s, 16 * s, hexc("#FFE27A"))
    texto(cr, vela, x, y - 200 * s, 92 * s, hexc("#E2553F"))
    if aceso:
        k = 1 + 0.12 * math.sin(t * 17)
        ellipse(cr, x, y - 318 * s, 16 * s * k, 30 * s * k, hexc("#FFB341"), lw=4)
        ellipse(cr, x, y - 310 * s, 7 * s, 14 * s, hexc("#FFF1B8"), stroke=False)


def balao_festa(cr, x, y, r, cor, t=0.0):
    yy = y + math.sin(t * 1.6 + x) * 12
    linha(cr, [(x, yy + r), (x + math.sin(t + x) * 10, yy + r + 180)], lw=4)
    ellipse(cr, x, yy, r * 0.86, r, cor)
    ellipse(cr, x - r * 0.3, yy - r * 0.35, r * 0.16, r * 0.26, (1, 1, 1), stroke=False, alfa=0.6)


def bandeirinhas(cr, y, t=0.0, n=9):
    cores = [hexc(c) for c in ("#F7C948", "#EE8FB4", "#4FA3E3", "#6FBF73", "#E2553F")]
    pts = [(i * W / (n - 1), y + math.sin(i / (n - 1) * math.pi) * 70) for i in range(n)]
    linha(cr, pts, lw=5)
    for i in range(n - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        poly(cr, [(xa + 14, ya + 6), (xb - 14, yb + 6), ((xa + xb) / 2, (ya + yb) / 2 + 110 + math.sin(t * 3 + i) * 6)],
             cores[i % 5])


def sofa(cr, x, y, w=760, cor=hexc("#7FB3A6")):
    """(x,y) = canto de baixo-esquerda."""
    esc = mix(cor, (0, 0, 0), 0.14)
    rrect(cr, x + 40, y - 520, w - 80, 380, 60, esc)
    for sx in (x, x + w - 120):
        rrect(cr, sx, y - 360, 120, 340, 50, cor)
    rrect(cr, x + 90, y - 250, w - 180, 150, 36, cor)
    linha(cr, [(x + w / 2, y - 246), (x + w / 2, y - 106)], lw=4, alfa=0.5)
    rrect(cr, x + 60, y - 110, w - 120, 90, 20, esc)
    for px in (x + 80, x + w - 120):
        rrect(cr, px, y - 24, 40, 44, 8, hexc("#7A5237"))


def banco(cr, x, y, w=720):
    for px in (x + 50, x + w - 90):
        rrect(cr, px, y - 150, 40, 150, 8, hexc("#5B6170"))
    for i in range(2):
        rrect(cr, x, y - 330 + i * 70, w, 52, 14, hexc("#C89B6A"))
    rrect(cr, x - 20, y - 180, w + 40, 56, 16, hexc("#D9A870"))


def porta_casa(cr, x, y, w, h, aberta=0.0, cor=hexc("#3F8F86"), dentro=hexc("#3A2F45")):
    """Porta vista de frente; aberta 0..1 (a folha gira para dentro, pela esquerda)."""
    rrect(cr, x - 26, y - h - 26, w + 52, h + 30, 14, hexc("#F6F0E4"))
    rrect(cr, x, y - h, w, h, 6, dentro)
    if aberta > 0.02:
        g = cairo.LinearGradient(x, 0, x + w, 0)
        g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.0); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0.55 * aberta)
        cr.set_source(g); cr.rectangle(x + 4, y - h + 4, w - 8, h - 8); cr.fill()
    fw = w * (1 - 0.82 * aberta)
    if fw > 6:
        rrect(cr, x, y - h, fw, h, 6, mix(cor, (0, 0, 0), 0.25 * aberta))
        if fw > w * 0.4:
            k = fw / w
            for j in range(2):
                rrect(cr, x + 40 * k, y - h + 50 + j * (h * 0.47), fw - 80 * k, h * 0.38, 10, mix(cor, (1, 1, 1), 0.14), lw=4)
            circ(cr, x + fw - 44 * k, y - h * 0.47, 15, hexc("#FFE27A"), lw=4)


def fachada(cr, t, aberta=0.0, noite=False, chao_y=1500, px=330, pw=420, ph=860):
    """Frente da casa do Caio, de perto."""
    cor = hexc("#E9DCC3") if not noite else hexc("#7C7FA6")
    grad_v(cr, 0, chao_y, mix(cor, (1, 1, 1), 0.1), cor)
    for i in range(12):
        linha(cr, [(0, 110 + i * 120), (W, 110 + i * 120)], lw=3, alfa=0.22)
    janela(cr, 800, 620, 230, 300, t, noite=noite, cortina=hexc("#C9CED6"))
    porta_casa(cr, px, chao_y, pw, ph, aberta)
    rrect(cr, px + pw / 2 - 60, chao_y - ph - 150, 120, 84, 14, hexc("#F6F0E4")); texto(cr, "27", px + pw / 2, chao_y - ph - 90, 60)
    rrect(cr, 150, chao_y - ph * 0.72, 70, 110, 14, hexc("#FFE27A") if noite else hexc("#F6F0E4"))
    ret(cr, 0, chao_y, W, H - chao_y, hexc("#B9B4AC")); linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    rrect(cr, px - 40, chao_y + 14, pw + 80, 70, 18, hexc("#B5704A"))
    rrect(cr, 60, chao_y - 150, 150, 150, 20, hexc("#C8674A"))
    for dx, dy, r in ((-40, -230, 60), (40, -250, 66), (0, -320, 70)):
        circ(cr, 135 + dx + math.sin(t * 1.5) * 3, chao_y + dy, r, hexc("#6FBF73"))


def gol(cr, x, y, w=420, h=300):
    cr.save(); cr.new_path(); cr.rectangle(x, y - h, w, h); cr.clip()
    for i in range(0, w + h, 36):
        linha(cr, [(x + i, y - h), (x + i - h, y)], (1, 1, 1), 3, 0.7); linha(cr, [(x + i - h, y - h), (x + i, y)], (1, 1, 1), 3, 0.7)
    cr.restore()
    linha(cr, [(x, y), (x, y - h), (x + w, y - h), (x + w, y)], (1, 1, 1), 18)
    linha(cr, [(x, y), (x, y - h), (x + w, y - h), (x + w, y)], LINHA, 4, 0.0)


def campo(cr, t, chao_y=1250):
    grad_v(cr, 0, chao_y, hexc("#8FD0F0"), hexc("#D8F1FB"))
    circ(cr, 880, 250, 90, hexc("#FFE27A"), stroke=False)
    nuvem(cr, (200 + t * 12) % (W + 300) - 150, 330, 1.0); nuvem(cr, (760 + t * 8) % (W + 300) - 150, 520, 0.7)
    rrect(cr, -20, chao_y - 420, W + 40, 430, 6, hexc("#F3D9A6"))
    ret(cr, -20, chao_y - 420, W + 40, 60, hexc("#E2553F")); linha(cr, [(0, chao_y - 360), (W, chao_y - 360)], lw=4)
    for i in range(5):
        rrect(cr, 60 + i * 215, chao_y - 300, 120, 140, 8, hexc("#BFE6F7"), lw=4)
    for xx in (40, 1010):
        arvore(cr, xx, chao_y + 10, 0.9, hexc("#7CC47A"), t)
    for i in range(8):
        ret(cr, 0, chao_y + i * 90, W, 90, hexc("#8FCB6B") if i % 2 == 0 else hexc("#9ED67A"))
    linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    linha(cr, [(0, chao_y + 130), (W, chao_y + 130)], (1, 1, 1), 10, 0.85)
    cr.new_path(); cr.set_source_rgba(1, 1, 1, 0.85); cr.set_line_width(10)
    cr.save(); cr.translate(W / 2, chao_y + 420); cr.scale(1, 0.42); cr.arc(0, 0, 250, 0, 2 * math.pi); cr.restore(); cr.stroke()


def sala_aula(cr, t, chao_y=1150, tom=0.0):
    """Fundo da sala (parede, janelas, mural). As carteiras e alunos sao desenhados pela cena."""
    cor = mix(hexc("#F6E7C8"), hexc("#AEB6C9"), tom)
    grad_v(cr, 0, chao_y, mix(cor, (1, 1, 1), 0.2), cor)
    janela(cr, 80, 330, 260, 330, t, cortina=None); janela(cr, 740, 330, 260, 330, t, cortina=None)
    rrect(cr, 420, 300, 240, 300, 10, hexc("#D9A870"))
    for i, cc in enumerate(("#F7C948", "#EE8FB4", "#4FA3E3", "#6FBF73")):
        papel(cr, 480 + (i % 2) * 120, 380 + (i // 2) * 140, 90, 110, (i - 1.5) * 0.06, hexc(cc), 2)
    circ(cr, 540, 190, 60, (1, 1, 1)); linha(cr, [(540, 190), (540, 150)], lw=5)
    linha(cr, [(540, 190), (540 + math.cos(t * 0.5) * 34, 190 + math.sin(t * 0.5) * 34)], hexc("#E2553F"), 5)
    ret(cr, 0, chao_y, W, H - chao_y, mix(hexc("#D8C2A0"), hexc("#9AA0B0"), tom))
    ret(cr, 0, chao_y - 40, W, 40, mix(hexc("#B58F68"), hexc("#7F8496"), tom))
    linha(cr, [(0, chao_y - 40), (W, chao_y - 40)], lw=4); linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    for i in range(1, 7):
        linha(cr, [(0, chao_y + i * i * 18 + 20), (W, chao_y + i * i * 18 + 20)], lw=3, alfa=0.18)


def corredor_escola(cr, t, chao_y=1400, desloc=0.0):
    grad_v(cr, 0, chao_y, hexc("#DDEBF0"), hexc("#C6DCE4"))
    cores = ["#4FA3E3", "#F7C948", "#EE8FB4", "#6FBF73"]
    for i in range(-1, 9):
        ax = i * 170 - (desloc % 680)
        rrect(cr, ax, 420, 160, chao_y - 440, 10, hexc(cores[i % 4]))
        for j in range(3):
            linha(cr, [(ax + 40, 480 + j * 26), (ax + 120, 480 + j * 26)], lw=4, alfa=0.6)
        circ(cr, ax + 132, 860, 11, hexc("#F6F0E4"), lw=3)
    ret(cr, 0, 300, W, 90, hexc("#F6F0E4")); linha(cr, [(0, 390), (W, 390)], lw=4); linha(cr, [(0, 300), (W, 300)], lw=4)
    ret(cr, 0, chao_y, W, H - chao_y, hexc("#E7E2D6")); linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    for i in range(-2, 10):
        linha(cr, [(i * 160 - (desloc % 160) + 80, chao_y), (i * 240 - (desloc * 1.5 % 240) - 120, H)], lw=3, alfa=0.2)
    for j in range(1, 4):
        linha(cr, [(0, chao_y + j * j * 40), (W, chao_y + j * j * 40)], lw=3, alfa=0.2)


def patio(cr, t, chao_y=1380):
    grad_v(cr, 0, chao_y, hexc("#8FD0F0"), hexc("#D8F1FB"))
    circ(cr, 200, 260, 90, hexc("#FFE27A"), stroke=False)
    nuvem(cr, (520 + t * 12) % (W + 300) - 150, 300, 1.0); nuvem(cr, (60 + t * 8) % (W + 300) - 150, 520, 0.7)
    rrect(cr, 120, chao_y - 640, 860, 650, 8, hexc("#F3D9A6"))
    poly(cr, [(90, chao_y - 630), (550, chao_y - 820), (1010, chao_y - 630)], hexc("#C8574A"))
    rrect(cr, 430, chao_y - 760, 240, 90, 16, hexc("#F6F0E4")); texto(cr, "ESCOLA", 550, chao_y - 694, 62)
    for i in range(4):
        if i != 1:
            rrect(cr, 170 + i * 205, chao_y - 520, 140, 170, 8, hexc("#BFE6F7"), lw=4)
    rrect(cr, 350, chao_y - 330, 190, 334, 10, hexc("#3F8F86"))
    arvore(cr, 960, chao_y + 10, 1.25, hexc("#7CC47A"), t)
    ret(cr, 0, chao_y, W, H - chao_y, hexc("#D9C9A8")); linha(cr, [(0, chao_y), (W, chao_y)], lw=5)
    for i in range(6):
        ellipse(cr, (i * 211) % W, chao_y + 120 + (i * 97) % 400, 40, 9, hexc("#C9B692"), stroke=False)


def padaria(cr, t, chao_y=1500):
    grad_v(cr, 0, chao_y, hexc("#FBE3B5"), hexc("#F6D095"))
    for i in range(7):
        poly(cr, [(i * 160 - 20, 0), (i * 160 + 140, 0), (i * 160 + 140, 190), (i * 160 + 60, 250), (i * 160 - 20, 190)],
             hexc("#E2553F") if i % 2 == 0 else (1, 1, 1))
    rrect(cr, 250, 300, 580, 130, 30, hexc("#7A5237")); texto(cr, "PADARIA", 540, 395, 96, hexc("#FFE9A3"))
    for j in range(2):
        yy = 600 + j * 230
        rrect(cr, 60, yy, 960, 26, 8, hexc("#B07A4F"))
        for i in range(6):
            bx = 130 + i * 165
            if (i + j) % 3 == 0:
                rrect(cr, bx - 60, yy - 70, 120, 70, 30, hexc("#D9A05B"))
                for k in range(3):
                    linha(cr, [(bx - 30 + k * 30, yy - 62), (bx - 40 + k * 30, yy - 36)], lw=4, alfa=0.6)
            elif (i + j) % 3 == 1:
                circ(cr, bx, yy - 48, 50, hexc("#C98A4B")); circ(cr, bx, yy - 48, 16, hexc("#F6D095"), lw=4)
            else:
                ellipse(cr, bx, yy - 40, 66, 40, hexc("#E8B878"))
                linha(cr, [(bx - 30, yy - 54), (bx + 30, yy - 54)], lw=4, alfa=0.6)
    ret(cr, 0, chao_y, W, H - chao_y, hexc("#D9B88F"))


def balcao(cr, y=1300, t=0.0):
    """Balcao da padaria (desenhar depois do boneco que fica atras)."""
    rrect(cr, -20, y, W + 40, H - y + 20, 10, hexc("#B07A4F"))
    rrect(cr, -20, y - 40, W + 40, 60, 16, hexc("#E8C9A0"))
    rrect(cr, 600, y - 250, 400, 220, 24, hexc("#DDF0F7"), alfa=0.75)
    for i in range(3):
        circ(cr, 680 + i * 120, y - 96, 46, hexc(["#F4B6C8", "#F7C948", "#C98A4B"][i]))
        circ(cr, 680 + i * 120, y - 140, 12, hexc("#E2553F"), lw=3)
    for i in range(4):
        rrect(cr, 60 + i * 250, y + 90, 200, 330, 16, hexc("#9A6B45"), lw=4)


def sala_estar(cr, t, chao_y=1420, cor=hexc("#F3C9A5")):
    parede(cr, cor, chao=hexc("#B5855A"), chao_y=chao_y, padrao="listras")
    quadro(cr, 120, 330, 250, 210, hexc("#BFE6F7"), "morro"); quadro(cr, 700, 300, 230, 260, hexc("#FBE3E3"), "coracao")
    ellipse(cr, W / 2, chao_y + 300, 470, 120, hexc("#E7A9A0"))
    ellipse(cr, W / 2, chao_y + 300, 380, 86, hexc("#F3C4BC"), stroke=False)


def fundo_liso(cr, cor, cor2=None, t=0.0, bolhas=True):
    g = cairo.RadialGradient(W / 2, H * 0.42, 80, W / 2, H * 0.42, H * 0.8)
    g.add_color_stop_rgb(0, *(cor2 or mix(cor, (1, 1, 1), 0.3))); g.add_color_stop_rgb(1, *cor)
    cr.set_source(g); cr.paint()
    if bolhas:
        for i in range(9):
            x = (i * 263.1) % W; y = (i * 431.7 + t * (14 + i * 3)) % (H + 200) - 100
            circ(cr, x, y, 40 + (i % 4) * 26, (1, 1, 1), stroke=False, alfa=0.07)


def raios(cr, x, y, t, cor=(1, 1, 1), alfa=0.16, n=14):
    for i in range(n):
        a = i / n * 2 * math.pi + t * 0.25
        cr.new_path(); cr.move_to(x, y); cr.line_to(x + math.cos(a) * 2400, y + math.sin(a) * 2400)
        cr.line_to(x + math.cos(a + math.pi / n) * 2400, y + math.sin(a + math.pi / n) * 2400); cr.close_path()
        cr.set_source_rgba(*cor, alfa); cr.fill()


def estilo(linha=None, lw=None, **kw):
    """Troca o traco geral e os botoes K antes de desenhar."""
    global LINHA, LW
    if linha is not None:
        LINHA = linha
    if lw is not None:
        LW = lw
    _TR[0] = (LINHA, LW)
    K.update(kw)
