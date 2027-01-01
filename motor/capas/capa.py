"""Capa de Reel do Nino (1080x1920), desenhada com os mesmos bonecos do video.
Uso: python3 capa.py N61 saida.jpg   (a cena de cada capa fica em CENAS, no arquivo cenas_capa.py)
Regra: tudo que importa entre y=250 e y=1670 (o perfil do Instagram corta em 3:4) e titulo grande embaixo, sempre no mesmo lugar."""
import sys
M = "/mnt/project-files/fabrica/estudio/motor"; sys.path[:0] = [M + "/capas", M, M + "/pecas", M + "/.."]
import motor, base, cairo
from palco import *
from cen61 import H, lustre
from PIL import Image, ImageEnhance
AMARELO, BRANCO, ESC = H("#FFD23F"), (1, 1, 1), H("#241E38")


def larg(cr, s, tam): cr.select_font_face("Fredoka One"); cr.set_font_size(tam); return cr.text_extents(s).x_advance


def letreiro(cr, s, x, y, tam, cor, lw=34, esp=0):
    """letra gorda com contorno e sombra dura; tam pode ser lista (um tamanho por letra). x = meio."""
    ts = tam if isinstance(tam, (list, tuple)) else [tam] * len(s); ws = [larg(cr, c, k) + esp for c, k in zip(s, ts)]; x0 = x - (sum(ws) - esp) / 2; pos = []
    for c, k, w in zip(s, ts, ws): pos.append((c, k, x0)); x0 += w
    for dy, l, co in ((16, lw, ESC), (0, lw, ESC), (0, 0, cor)):
        for c, k, a in pos:
            cr.select_font_face("Fredoka One"); cr.set_font_size(k); cr.new_path(); cr.move_to(a, y + dy); cr.text_path(c); cr.set_source_rgb(*co[:3])
            if l: cr.set_line_width(l); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
            cr.fill()
    return pos


def etiqueta(cr, n, x=540, y=1745):
    s = f"REGRA Nº {n}"; w = larg(cr, s, 62) + 64; cr.save(); cr.translate(x, y); rrect(cr, -w / 2, -46, w, 92, 22, AMARELO, lw=10); texto(cr, s, 0, 22, 62, ESC); cr.restore()


def degrade(cr, y0=1180, a=.62, cor=(.10, .05, .20)):
    g = cairo.LinearGradient(0, y0, 0, 1560); g.add_color_stop_rgba(0, *cor, 0); g.add_color_stop_rgba(1, *cor, a); cr.set_source(g); cr.paint()


_V = {}


def quadro(cr, ep, t, cx=540, cy=900, z=1.0, dx=540, dy=740):
    """desenha o instante t (segundos do video) do episodio, sem legenda nem placa; o ponto (cx, cy) do quadro cai em (dx, dy) da capa."""
    import glob, importlib
    if ep not in _V:
        mod = {"N70": "vivo70c"}.get(ep, "vivo" + ep[1:]); Z = importlib.import_module(mod)
        if hasattr(Z, "gera"): Z.gera()
        _V[ep] = motor.video(Z.EP)[2]; _V[ep].extras_quadro = None
    cr.save(); cr.translate(dx, dy); cr.scale(z, z); cr.translate(-cx, -cy); _V[ep].quadro(cr, t); cr.restore()


def capa(ep, regra, t, l1, l2, tam2, cx=540, cy=900, z=1.0, tam1=102, cor=AMARELO, sobe=0, **k):
    def cabe(cr, s, k, m=960):                                                 # letra encolhe ate caber na largura
        return min(k, k * m / larg(cr, s, k))
    def f(cr):
        quadro(cr, ep, t, cx, cy, z, **k); degrade(cr, 1130, .80)
        b = cabe(cr, l2, tam2); letreiro(cr, l1, 540, 1610 - b * .74 - 62 - sobe, cabe(cr, l1, tam1), BRANCO, 30); letreiro(cr, l2, 540, 1610, b, cor, 36); etiqueta(cr, regra)
    return f   # sobe = empurra a linha de cima (quando a de baixo tem acento)


def faz(f, saida):
    s, cr = base.novo_cr(); f(cr); s.flush()
    im = Image.frombuffer("RGBA", (1080, 1920), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    ImageEnhance.Color(im).enhance(1.25).save(saida, quality=95, subsampling=0)


if __name__ == "__main__":
    import cenas_capa; faz(cenas_capa.CENAS[sys.argv[1]], sys.argv[2])
