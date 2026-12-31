"""Pecas novas (motor): flores que nascem na cabeca. Desenho na origem = ponto de apoio (topo da cabeca), crescem com t."""
import math
import bonecos_e as B
from bonecos_e import circ, ellipse, linha, hexc, ease

VERDE = hexc("#5FAE5A")


def _flor(cr, x, y, r, petala, miolo, n=8, k=1.0):
    if k <= 0:
        return
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    for i in range(n):
        a = i * 2 * math.pi / n
        cr.save(); cr.rotate(a); ellipse(cr, 0, -r * 0.62, r * 0.36, r * 0.62, petala); cr.restore()
    circ(cr, 0, 0, r * 0.38, miolo)
    cr.restore()


def _caule(cr, x0, y0, x1, y1, k):
    if k <= 0:
        return
    linha(cr, [(x0, y0), (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)], VERDE, 9)
    if k > 0.6:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ellipse(cr, mx + 16, my, 18, 9, VERDE)


def _cresce(t, ini=0.15, dur=0.45):
    return ease(max(0.0, min(1.0, (t - ini) / dur)))


def margarida_cabeca(cr, t=0.0):
    k = _cresce(t)
    _caule(cr, 0, 0, 10, -90, k)
    _flor(cr, 10 * k, -90 * k, 46, (1, 1, 1), hexc("#F7C948"), 10, k)


def girassol_cabeca(cr, t=0.0):
    k = _cresce(t)
    _caule(cr, 0, 0, -8, -110, k)
    _flor(cr, -8 * k, -110 * k, 60, hexc("#F7C948"), hexc("#7A4A2A"), 12, k)


_BUQ = [(-70, -60, 34, "#F2879B", "#F7C948"), (0, -95, 40, "#FFFFFF", "#F7C948"), (70, -60, 34, "#B79AD9", "#FFFFFF"),
        (-35, -125, 30, "#E2553F", "#F7C948"), (40, -130, 32, "#F7C948", "#7A4A2A"), (-105, -15, 28, "#4FA3E3", "#FFFFFF"),
        (105, -15, 28, "#F28C38", "#FFFFFF"), (0, -40, 30, "#F2879B", "#FFFFFF")]


def buque_cabeca(cr, t=0.0, quantas=8):
    """Varias flores (o 'jardim' na cabeca). A ultima nasce durante a cena."""
    q = int(quantas)
    for i, (x, y, r, p, m) in enumerate(_BUQ[:q]):
        k = _cresce(t) if i == q - 1 else 1.0
        _caule(cr, x * 0.3, 0, x, y, k)
        _flor(cr, x, y, r, hexc(p), hexc(m), 9, k)


def buque9(cr, t=0.0):
    """Jardim cheio sem nada nascendo (todas prontas)."""
    for x, y, r, p, m in _BUQ:
        _caule(cr, x * 0.3, 0, x, y, 1.0)
        _flor(cr, x, y, r, hexc(p), hexc(m), 9, 1.0)
