"""Pecas do N66 "A pulseira da mentira" (22/12/2026): pulseira que escurece com a mentira.
Todas f(cr, t[, arg]) desenhadas em volta da origem. Usam o braco e a mao das pecas da linha."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bonecos_e as B
from bonecos_e import circ, ellipse, linha, hexc, rrect, poly, estrela, texto
import linha as L

OURO = (0.97, 0.79, 0.29); CARVAO = (0.16, 0.16, 0.18); CINZA = (0.55, 0.55, 0.6)
BRANCO = (1, 1, 1); VERM = hexc("#E2553F"); ROSA = hexc("#F28CB1")
L.MANGAS.setdefault("mae", (hexc("#F28CB1"), hexc("#D06A92")))


def _cor(n):
    """0 = ouro brilhando, 0.5 = cinza, 1 = carvao."""
    n = max(0.0, min(1.0, n))
    if n < 0.5:
        k = n / 0.5; a, b = OURO, CINZA
    else:
        k = (n - 0.5) / 0.5; a, b = CINZA, CARVAO
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def _nivel(modo, t):
    if modo == "escurece":
        return min(1.0, t / 1.2)
    if modo == "clareia":
        return max(0.0, 1.0 - t / 1.0)
    if modo == "cinzenta":
        return min(0.5, t / 1.0 * 0.5)
    try:
        return float(modo)
    except ValueError:
        return 0.0


def _faixa(cr, t, n, larg=190, alt=58):
    c = _cor(n)
    rrect(cr, -larg / 2, -alt / 2, larg, alt, alt / 2, c)
    for k in range(4):                      # contas da pulseira
        circ(cr, -larg / 2 + 30 + k * (larg - 60) / 3, 0, 12, tuple(min(1, x + 0.15) for x in c))
    if n < 0.25:                            # brilho correndo
        for j in range(4):
            k = (t * 0.9 + j / 4) % 1
            estrela(cr, -larg / 2 + k * larg, -alt / 2 - 30 - 25 * math.sin(k * math.pi + j), 16 * math.sin(k * math.pi) + 5, BRANCO)
    if n > 0.85:                            # fumacinha de carvao
        for j in range(3):
            k = (t * 0.7 + j / 3) % 1
            circ(cr, -40 + j * 40 + 10 * math.sin(t * 3 + j), -alt / 2 - 20 - k * 140, 18 + 14 * k, CINZA, stroke=False, alfa=0.7 * (1 - k))


def insert_pulso(cr, t=0.0, arg="pai,0"):
    """Plano de detalhe: braco vindo de baixo, mao com o indicador pra cima e a pulseira no pulso.
    arg = pai|mae|nino , nivel 0..1 | escurece | clareia | cinzenta"""
    quem, _, modo = arg.partition(",")
    n = _nivel(modo or "0", t)
    L._braco(cr, quem)
    L._mao(cr)
    cr.save(); cr.translate(0, 150)
    _faixa(cr, t, n, 200, 62)
    cr.restore()
    if modo == "escurece" and 0.2 < t < 1.6:
        texto(cr, "TSSS", 230, 60, 70, CINZA, contorno=B.LINHA, lw=10, alfa=min(1, (1.6 - t) * 2))


def pulseira_ic(cr, t=0.0, arg="0"):
    """Pulseira sozinha, girando de leve. arg = nivel ou modo."""
    n = _nivel(arg, t)
    cr.save(); cr.rotate(0.12 * math.sin(t * 2))
    c = _cor(n)
    cr.set_line_width(46 + 16); cr.set_source_rgb(*B.LINHA); cr.arc(0, 0, 120, 0, 2 * math.pi); cr.stroke()
    cr.set_line_width(46); cr.set_source_rgb(*c); cr.arc(0, 0, 120, 0, 2 * math.pi); cr.stroke()
    for k in range(8):
        a = k / 8 * 2 * math.pi + t * 0.5
        circ(cr, 120 * math.cos(a), 120 * math.sin(a), 14, tuple(min(1, x + 0.15) for x in c))
    cr.restore()
    if n < 0.25:
        for j in range(5):
            k = (t * 0.8 + j / 5) % 1
            estrela(cr, 170 * math.cos(j * 1.3), 170 * math.sin(j * 1.3) - k * 60, 18 * math.sin(k * math.pi) + 5, BRANCO)


def tres_pulseiras(cr, t=0.0):
    """Escala: ouro, cinza, carvao, com rotulo embaixo."""
    for x, n, r in ((-300, 0.0, "VERDADE"), (0, 0.5, "MENTIRINHA"), (300, 1.0, "MENTIRA")):
        cr.save(); cr.translate(x, 0); cr.scale(0.62, 0.62); pulseira_ic(cr, t + x, str(n)); cr.restore()
        texto(cr, r, x, 150, 44, BRANCO, contorno=B.LINHA, lw=9)


def duas_pulsos(cr, t=0.0, arg="0,1"):
    """Pulso da mae (esq) e do pai (dir) lado a lado. arg = nivel_mae,nivel_pai."""
    a, _, b = arg.partition(",")
    for x, quem, n, vira in ((-260, "mae", a, 1), (260, "pai", b, -1)):
        cr.save(); cr.translate(x, 0); cr.scale(0.8 * vira, 0.8)
        L._braco(cr, quem); L._mao(cr)
        cr.translate(0, 150); _faixa(cr, t, _nivel(n, t), 200, 62)
        cr.restore()


def sapato_danca(cr, t=0.0):
    """Sapato social preto envernizado brilhando, escondido."""
    poly(cr, [(-150, 40), (-140, -20), (-60, -40), (40, -30), (120, 0), (160, 40), (150, 60), (-150, 60)], hexc("#1E1E24"))
    rrect(cr, -160, 50, 330, 26, 12, hexc("#3A3A44"))
    ellipse(cr, 40, -5, 50, 14, BRANCO, stroke=False, alfa=0.55)
    for j in range(3):
        k = (t * 1.1 + j / 3) % 1
        estrela(cr, -100 + j * 110, -70 - 30 * k, 18 * math.sin(k * math.pi) + 4, BRANCO)


def conta_123(cr, t=0.0):
    """Numeros 1, 2, 3 pulando em sequencia (contagem da valsa)."""
    for i, s in enumerate(("1", "2", "3")):
        k = (t * 1.6 - i * 0.33) % 1
        pulo = max(0.0, math.sin(k * math.pi)) if k < 0.5 else 0.0
        texto(cr, s, -220 + i * 220, 60 - 90 * pulo, 170, OURO if pulo > 0.1 else BRANCO, contorno=B.LINHA, lw=14)


def notas_musica(cr, t=0.0):
    for j in range(4):
        k = (t * 0.6 + j / 4) % 1
        x = -180 + j * 120 + 30 * math.sin(t * 2 + j); y = 80 - k * 260
        cr.save(); cr.translate(x, y); cr.rotate(0.2 * math.sin(t * 3 + j))
        ellipse(cr, 0, 0, 26, 20, B.LINHA, stroke=False, alfa=1 - k * 0.6)
        linha(cr, [(22, -4), (22, -80), (50, -60)], B.LINHA, 9)
        cr.restore()
