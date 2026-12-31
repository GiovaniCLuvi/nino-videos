"""Pecas do N73 "A etiqueta que eu nao tenho" (29/12/2026): etiqueta de papel pendurada no pescoco.
Todas f(cr, t[, arg]) desenhadas em volta da origem (~260 px de largura). Entram com um pop curto."""
import math
import bonecos_e as B
from bonecos_e import circ, linha, hexc, rrect, texto

PAPEL = hexc("#FFF4D6"); PAPEL_E = hexc("#E9D7A8"); BARBANTE = hexc("#B07650")
VERM = hexc("#E2553F"); OURO = hexc("#F7C948"); BRANCO = (1, 1, 1)


def _entra(t, dur=0.25):
    if t >= dur:
        return 1.0
    k = t / dur
    return 0.6 + 0.55 * math.sin(k * math.pi / 2) - 0.15 * k


def _tag(cr, txt, larg=280, alt=112, fio=True, tam=None):
    if txt and len(txt) > 12:
        larg = max(larg, int(len(txt) * 24 + 70))
    if fio:
        linha(cr, [(-60, -alt / 2 - 70), (0, -alt / 2 - 4), (60, -alt / 2 - 70)], BARBANTE, lw=6)
    rrect(cr, -larg / 2, -alt / 2, larg, alt, 18, PAPEL, lw=6)
    circ(cr, 0, -alt / 2 + 16, 8, PAPEL_E, lw=4)
    if txt:
        n = len(txt)
        tam = tam or (52 if n <= 7 else 44 if n <= 10 else 38)
        texto(cr, txt, 0, 22, tam, B.LINHA)


def etiqueta(cr, t=0.0, txt="CHORÃO"):
    """etiqueta inteira com texto (use pop=etiqueta.etiqueta:TEIMOSO@x,y,s,ini)."""
    s = _entra(t)
    cr.save(); cr.scale(s, s)
    _tag(cr, txt.replace("_", " "))
    cr.restore()


def sem_etiqueta(cr, t=0.0):
    """pescoco sem etiqueta: so o contorno tracejado e um ponto de interrogacao."""
    s = _entra(t)
    cr.save(); cr.scale(s, s)
    cr.set_dash([18, 14]); cr.set_line_width(6); cr.set_source_rgb(*B.LINHA)
    B.rrect_path(cr, -140, -56, 280, 112, 18); cr.stroke(); cr.set_dash([])
    texto(cr, "?", 0, 26, 70, VERM)
    cr.restore()


def etiqueta_amassada(cr, t=0.0, txt="TEIMOSO"):
    """papelzinho amassado que vai abrindo (de 0 a 1 s) e mostra o texto."""
    k = min(1.0, max(0.0, t / 1.0))
    cr.save()
    cr.rotate(-0.12 * (1 - k))
    cr.scale(0.45 + 0.55 * k, 0.35 + 0.65 * k)
    _tag(cr, txt.replace("_", " ") if k > 0.6 else "", fio=False)
    for i in range(5):                       # vincos do amassado
        a = (1 - k) * 0.9 + 0.12
        x = -110 + i * 55
        linha(cr, [(x, -50), (x + 25, 0), (x - 10, 50)], PAPEL_E, lw=4, alfa=a)
    cr.restore()


def etiqueta_rasga(cr, t=0.0, txt="TEIMOSO"):
    """etiqueta que se parte ao meio e as metades caem (0 a 0.9 s)."""
    u = min(0.9, max(0.0, t - 0.15))
    for lado in (-1, 1):
        cr.save()
        cr.translate(lado * (6 + 70 * u), 220 * u * u)
        cr.rotate(lado * 0.5 * u)
        cr.rectangle(-150 if lado < 0 else 0, -200, 150, 400); cr.clip()
        _tag(cr, txt.replace("_", " "), fio=u < 0.05)
        cr.restore()


def etiquetas_rua(cr, t=0.0):
    """tres etiquetas lado a lado, entrando uma depois da outra."""
    for i, (x, txt) in enumerate(((-300, "CHORÃO"), (0, "MANDONA"), (300, "ESPERTO"))):
        u = t - i * 0.18
        if u < 0:
            continue
        cr.save(); cr.translate(x, 0); cr.scale(0.85, 0.85)
        etiqueta(cr, u, txt)
        cr.restore()
