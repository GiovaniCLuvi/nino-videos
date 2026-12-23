"""Pecas novas (motor, 16/12/2026): Natal + numero na testa + pecas dos eps 55-61."""
import math
import bonecos_e as B
from bonecos_e import circ, ellipse, linha, hexc, ease, rrect, poly, estrela, texto, ret

VERDE = hexc("#3E9B4F"); VERDE2 = hexc("#2F7D3E"); VERM = hexc("#D9433B"); OURO = hexc("#F7C948")
MARROM = hexc("#7A4A2A"); BRANCO = (1, 1, 1)


def arvore_natal(cr, t=0.0):
    ret(cr, -18, 60, 36, 40, MARROM)
    for i, (y, w) in enumerate([(60, 120), (10, 95), (-40, 70)]):
        poly(cr, [(-w, y), (w, y), (0, y - 95)], VERDE if i % 2 == 0 else VERDE2)
    for j, (x, y, c) in enumerate([(-60, 40, VERM), (40, 30, OURO), (-20, -10, hexc("#4FA3E3")), (35, -40, VERM), (-25, -70, OURO), (50, 50, hexc("#F2879B"))]):
        k = 0.7 + 0.3 * math.sin(t * 6 + j)
        circ(cr, x, y, 11 * k + 2, c)
    estrela(cr, 0, -140, 30, OURO, stroke=True, rot=t * 0.5)


def gorro_noel(cr, t=0.0):
    poly(cr, [(-70, 10), (70, 10), (90, -90)], VERM)
    rrect(cr, -82, -6, 164, 36, 18, BRANCO)
    circ(cr, 95, -92, 22, BRANCO)


def treno(cr, t=0.0):
    # treno com rena, de lado (vai para a direita)
    linha(cr, [(-150, 60), (90, 60), (120, 40)], hexc("#C9A227"), 10)
    poly(cr, [(-140, 50), (60, 50), (80, -20), (-120, -20), (-150, -50)], VERM)
    rrect(cr, -110, -60, 60, 50, 10, hexc("#8E6BB0"))  # saco de presentes
    rrect(cr, -70, -50, 50, 40, 8, hexc("#4FA3E3"))
    linha(cr, [(80, 0), (170, -10)], MARROM, 5)
    ellipse(cr, 210, -10, 50, 26, hexc("#A0703F"))
    circ(cr, 255, -40, 20, hexc("#A0703F"))
    circ(cr, 272, -38, 7, VERM)
    for dx in (185, 225):
        linha(cr, [(dx, 10), (dx - 8 + 16 * math.sin(t * 10), 55)], MARROM, 8)
    linha(cr, [(250, -58), (240, -90), (225, -100)], MARROM, 5)
    linha(cr, [(240, -90), (260, -105)], MARROM, 5)


def _num(cr, t, n, cor=OURO):
    """etiqueta na TESTA (23/12: antes ficava em cima do olho)."""
    k = 0.8 + 0.03 * math.sin(t * 7)
    cr.save(); cr.translate(0, 50); cr.scale(k, k)
    for r, a in ((72, 0.25), (56, 0.45)):
        circ(cr, 0, 0, r, cor, stroke=False, alfa=a)
    w = 116 if n > 99 else 88
    B.rrect(cr, -w / 2, -40, w, 78, 30, (1, 1, 1), lw=5)
    texto(cr, str(n), 0, 24, 66 if n < 100 else 50, B.LINHA)
    cr.restore()


def testa_3(cr, t=0.0): _num(cr, t, 3)
def testa_2(cr, t=0.0): _num(cr, t, 2)
def testa_1(cr, t=0.0): _num(cr, t, 1, VERM)
def testa_0(cr, t=0.0): _num(cr, t, 0, VERM)
def testa_4(cr, t=0.0): _num(cr, t, 4, hexc("#7BD389"))
def testa_9(cr, t=0.0): _num(cr, t, 9, hexc("#7BD389"))
def testa_217(cr, t=0.0): _num(cr, t, 217)


def celular_flutua(cr, t=0.0):
    y = 8 * math.sin(t * 3)
    rrect(cr, -40, -70 + y, 80, 140, 14, hexc("#2B2B38"))
    rrect(cr, -32, -58 + y, 64, 112, 8, hexc("#7FC8F8"))
    circ(cr, 0, 62 + y, 5, hexc("#555555"))


def caixa_panetone(cr, t=0.0):
    rrect(cr, -90, -70, 180, 140, 12, hexc("#F7C948"))
    rrect(cr, -90, -70, 180, 30, 10, VERM)
    texto(cr, "PANETONE", 0, 20, 34, VERM)


def contador_briga(cr, t=0.0, txt="0"):
    rrect(cr, -200, -80, 400, 160, 20, hexc("#2B2B38"))
    texto(cr, "DIAS SEM BRIGA", 0, -30, 34, BRANCO)
    texto(cr, txt, 0, 55, 80, hexc("#7BD389"))


def mapa_casa(cr, t=0.0):
    B.papel(cr, -150, -110, 300, 220, rot=0.03)
    for (x, y, w, h) in ((-120, -80, 110, 80), (10, -80, 110, 80), (-120, 15, 240, 70)):
        rrect(cr, x, y, w, h, 4, hexc("#EAF2FB"), lw=3)
    estrela(cr, 60, -40, 16, VERM)
    estrela(cr, -60, 50, 16, VERM)
    texto(cr, "MAPA DA CASA", 0, -118, 30, B.LINHA)
