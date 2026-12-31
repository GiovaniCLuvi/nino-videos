"""Pecas animadas (motor, 21/12/2026): linha da amizade no dedo + icones que se mexem.
Todas f(cr, t) desenhadas em volta da origem, ~200-300 px. Animam sozinhas com t (nao precisam de camera)."""
import math
import bonecos_e as B
from bonecos_e import circ, ellipse, linha, hexc, rrect, poly, estrela, texto

PELE = hexc("#C98E62"); PELE_E = hexc("#B07650")
CINZA = hexc("#9A9AA6"); OURO = hexc("#F7C948"); VERM = hexc("#E2553F"); BRANCO = (1, 1, 1)
AZUL = hexc("#4FA3E3"); MARROM = hexc("#7A4A2A")


def _onda(cr, x0, y0, comp, amp, t, cor, lw, prog=1.0, fase=0.0):
    pts = []
    n = 40
    for i in range(int(n * prog) + 1):
        u = i / n
        x = x0 + comp * u
        y = y0 + amp * math.sin(u * 7 + t * 5 + fase) * min(1, u * 3)
        pts.append((x, y))
    if len(pts) > 1:
        linha(cr, pts, B.LINHA, lw + 8)
        linha(cr, pts, cor, lw)


def _mao(cr, puxada=0.0):
    """Mao fechada com o indicador para cima. puxada desloca o dedo para a direita (puxao)."""
    cr.save(); cr.rotate(puxada * 0.25)
    rrect(cr, -70, -10, 140, 130, 45, PELE)
    for k in range(3):
        rrect(cr, -66 + k * 4, 10 + k * 32, 40, 30, 14, PELE_E)
    rrect(cr, 20, -150, 46, 175, 23, PELE)          # indicador
    ellipse(cr, 43, -128, 13, 10, hexc("#F2D2C0"))   # unha
    cr.restore()


def dedo_linha(cr, t=0.0, cor=CINZA, lw=8, puxada=0.0):
    _mao(cr, puxada)
    ang = puxada * 0.25
    cx, cy = 43 * math.cos(ang) - (-70) * math.sin(ang), 43 * math.sin(ang) + (-70) * math.cos(ang)
    _onda(cr, cx, cy, 420, 26, t, cor, lw)
    ellipse(cr, cx, cy, 30, 12, cor)                 # no no dedo


def dedo_linha_some(cr, t=0.0):
    """Linha cinza piscando, quase sumindo."""
    a = 0.35 + 0.35 * (0.5 + 0.5 * math.sin(t * 9))
    _mao(cr)
    cr.push_group(); _onda(cr, 43, -70, 420, 22, t, CINZA, 6); ellipse(cr, 43, -70, 30, 12, CINZA)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)


def dedo_linha_grossa(cr, t=0.0):
    dedo_linha(cr, t, OURO, 22)
    for j in range(5):
        k = (t * 0.8 + j / 5) % 1
        estrela(cr, 60 + k * 380, -70 - 60 * math.sin(k * 6 + j), 14 * (1 - k) + 4, BRANCO)


def puxa_dedo(cr, t=0.0):
    """Dois puxoes seguidos na linha (repete a cada 1,6 s)."""
    k = t % 1.6
    p = max(0.0, math.sin(min(k, 0.5) / 0.5 * math.pi)) if k < 0.5 else (max(0.0, math.sin((k - 0.7) / 0.5 * math.pi)) if 0.7 < k < 1.2 else 0)
    _mao(cr)
    _onda(cr, 43, -70, 420, 26 * (1 - p), t, CINZA, 8)
    ellipse(cr, 43, -70, 30, 12, CINZA)
    # mao do Nino puxando a ponta
    cr.save(); cr.translate(470 + 60 * p, -70)
    rrect(cr, -40, -40, 90, 80, 30, hexc("#E0A878"))
    cr.restore()
    if p > 0.3:
        for a in (-0.5, 0, 0.5):
            linha(cr, [(560 + 60 * p, -70 + 60 * a), (620 + 60 * p, -70 + 90 * a)], B.LINHA, 8)


def linha_corre(cr, t=0.0):
    """Linha cinza que vai se desenhando pela tela (1,5 s), com brilho correndo na ponta."""
    prog = min(1.0, t / 1.5)
    _onda(cr, -500, 0, 1000, 40, t * 0.6, CINZA, 10, prog)
    x = -500 + 1000 * prog
    y = 40 * math.sin(prog * 7 + t * 3) * min(1, prog * 3)
    estrela(cr, x, y, 26 + 6 * math.sin(t * 20), OURO, stroke=True, rot=t * 4)


def relogio_corre(cr, t=0.0):
    circ(cr, 0, 0, 130, MARROM); circ(cr, 0, 0, 108, hexc("#F7EEDC"))
    for i in range(12):
        a = i * math.pi / 6
        linha(cr, [(math.cos(a) * 86, math.sin(a) * 86), (math.cos(a) * 98, math.sin(a) * 98)], B.LINHA, 6)
    am, ah = t * 9 - math.pi / 2, t * 0.75 - math.pi / 2
    linha(cr, [(0, 0), (math.cos(ah) * 55, math.sin(ah) * 55)], B.LINHA, 13)
    linha(cr, [(0, 0), (math.cos(am) * 82, math.sin(am) * 82)], VERM, 8)
    circ(cr, 0, 0, 10, B.LINHA, stroke=False)
    for s in (-1, 1):                                  # sininhos tremendo
        cr.save(); cr.translate(s * 85, -118); cr.rotate(0.25 * math.sin(t * 30) * s)
        circ(cr, 0, 0, 34, MARROM); cr.restore()


def ampulheta(cr, t=0.0):
    k = (t / 3.0) % 1
    cr.save(); cr.rotate(0.06 * math.sin(t * 2))
    rrect(cr, -110, -175, 220, 30, 12, MARROM); rrect(cr, -110, 145, 220, 30, 12, MARROM)
    poly(cr, [(-85, -145), (85, -145), (12, 0), (85, 145), (-85, 145), (-12, 0)], hexc("#DFF1FB"))
    poly(cr, [(-70 * (1 - k), -130 + 120 * k), (70 * (1 - k), -130 + 120 * k), (8, -4), (-8, -4)], OURO, stroke=False)
    poly(cr, [(-80, 140), (80, 140), (80 * (1 - k * 0.6), 140 - 110 * k), (-80 * (1 - k * 0.6), 140 - 110 * k)], OURO, stroke=False)
    linha(cr, [(0, -4), (0, 140 - 110 * k)], OURO, 6)
    cr.restore()


def interroga(cr, t=0.0):
    cr.save(); cr.rotate(0.15 * math.sin(t * 6)); s = 1 + 0.08 * math.sin(t * 10); cr.scale(s, s)
    texto(cr, "?", 0, 90, 300, OURO, contorno=B.LINHA, lw=18)
    cr.restore()


def exclama(cr, t=0.0):
    cr.save(); cr.translate(3 * math.sin(t * 60), 0)
    texto(cr, "!", 0, 90, 300, VERM, contorno=B.LINHA, lw=18)
    cr.restore()


def coracao_partido(cr, t=0.0):
    sep = 10 + 12 * (0.5 + 0.5 * math.sin(t * 4))
    for s in (-1, 1):
        cr.save(); cr.translate(s * sep, 0); cr.rotate(s * 0.12)
        pts = [(0, -40), (s * 30, -90), (s * 100, -90), (s * 115, -20), (s * 60, 50), (0, 100), (s * 18, 40), (-s * 10, 10), (s * 12, -15)]
        poly(cr, pts, VERM)
        cr.restore()


def nuvem_balanca(cr, t=0.0):
    cr.save(); cr.translate(20 * math.sin(t * 1.5), 0)
    for x, y, r in ((-80, 10, 60), (0, -20, 80), (85, 10, 60), (0, 30, 70)):
        circ(cr, x, y, r, hexc("#6B7290"))
    for i in range(6):
        k = (t * 1.2 + i / 6) % 1
        linha(cr, [(-90 + i * 36, 80 + k * 140), (-98 + i * 36, 110 + k * 140)], AZUL, 7)
    cr.restore()


def zzz_pula(cr, t=0.0):
    for i in range(3):
        k = (t * 0.7 + i / 3) % 1
        texto(cr, "Z", 40 * i + 30 * k, -k * 160, 50 + 30 * i, BRANCO, contorno=B.LINHA, lw=10, alfa=1 - k * 0.8)


def campainha_toca(cr, t=0.0):
    cr.save(); cr.rotate(0.3 * math.sin(t * 35))
    poly(cr, [(-80, 60), (80, 60), (60, -40), (0, -80), (-60, -40)], OURO)
    circ(cr, 0, 75, 20, MARROM); circ(cr, 0, -88, 14, MARROM)
    cr.restore()
    for s in (-1, 1):
        for j in range(3):
            r = 110 + 30 * j + 10 * math.sin(t * 20)
            linha(cr, [(s * r * 0.9, -40 - 15 * j), (s * (r + 30), -60 - 20 * j)], B.LINHA, 7)


def numero_conta(cr, t=0.0, txt="10"):
    """Numero grande que entra pulando (use pop=numero_conta:20@...)."""
    s = 1 + 0.1 * abs(math.sin(t * 7))
    cr.save(); cr.scale(s, s)
    texto(cr, txt, 0, 70, 230, BRANCO, contorno=B.LINHA, lw=18)
    cr.restore()


# ---------------- 21/12 v3: planos de detalhe (insert) com contexto: o braco entra pela borda da tela
MANGAS = {"pai": (hexc("#6FBF73"), hexc("#4E8A57")), "valdir": (hexc("#F28C38"), hexc("#C96A1E")),
          "nino": (hexc("#2A2A2E"), hexc("#3A3A40")), "pij": (hexc("#6A8FD0"), hexc("#4E6FB0"))}


def _braco(cr, quem, rot=0.0, pele=PELE):
    m, m2 = MANGAS.get(quem, MANGAS["pai"])
    cr.save(); cr.rotate(rot)
    rrect(cr, -78, 90, 156, 1100, 30, m)
    if quem == "pai":
        for k in range(6):
            linha(cr, [(-78, 150 + k * 90), (78, 150 + k * 90)], m2, 8)
        for k in range(3):
            linha(cr, [(-40 + k * 40, 100), (-40 + k * 40, 1180)], m2, 8)
    rrect(cr, -86, 80, 172, 46, 18, m2)
    cr.restore()


def insert_dedo(cr, t=0.0, arg="pai"):
    """Plano de detalhe: braco de baixo, dedo com a linha indo para a direita (sai da tela).
    arg = pai|valdir|nino[,some|grossa]"""
    quem, _, modo = arg.partition(",")
    _braco(cr, quem)
    _mao(cr)
    if modo == "some":
        a = 0.3 + 0.4 * (0.5 + 0.5 * math.sin(t * 9))
        cr.push_group(); _onda(cr, 43, -70, 1300, 26, t, CINZA, 6); ellipse(cr, 43, -70, 30, 12, CINZA)
        cr.pop_group_to_source(); cr.paint_with_alpha(a)
    elif modo == "grossa":
        _onda(cr, 43, -70, 1300, 26, t, OURO, 22); ellipse(cr, 43, -70, 34, 16, OURO)
    else:
        _onda(cr, 43, -70, 1300, 26, t, CINZA, 8); ellipse(cr, 43, -70, 30, 12, CINZA)


def dois_dedos(cr, t=0.0, arg="grossa"):
    """Pai (esq) e seu Valdir (dir) ligados pela linha. arg = grossa|cinza."""
    cor, lw = (OURO, 24) if arg == "grossa" else (CINZA, 8)
    for x, quem, vira in ((-300, "pai", 1), (300, "valdir", -1)):
        cr.save(); cr.translate(x, 0); cr.scale(vira, 1); _braco(cr, quem, -0.15); cr.rotate(-0.15); _mao(cr); cr.restore()
    xa, xb = -300 + 43 * math.cos(-0.15) + 70 * math.sin(-0.15), 300 - (43 * math.cos(-0.15) + 70 * math.sin(-0.15))
    pts = [(xa + (xb - xa) * i / 30, -78 + 30 * math.sin(i / 30 * math.pi) * math.sin(t * 3) - 40 * math.sin(i / 30 * math.pi)) for i in range(31)]
    linha(cr, pts, B.LINHA, lw + 8); linha(cr, pts, cor, lw)
    if arg == "grossa":
        for j in range(6):
            k = (t * 0.6 + j / 6) % 1
            estrela(cr, xa + (xb - xa) * k, -120 - 40 * math.sin(k * math.pi) - 20 * math.sin(t * 5 + j), 16 * math.sin(k * math.pi) + 4, BRANCO)


def insert_puxa(cr, t=0.0):
    """Dedo do pai (braco de baixo, esq) e a mao do Nino de pijama entrando pela direita, dando dois puxoes."""
    k = t % 1.6
    p = math.sin(min(k, 0.4) / 0.4 * math.pi) if k < 0.4 else (math.sin((k - 0.6) / 0.4 * math.pi) if 0.6 < k < 1.0 else 0.0)
    cr.save(); cr.translate(-250, 0); _braco(cr, "pai"); cr.rotate(-0.12 * p); _mao(cr); cr.restore()
    fx, fy = -250 + 43, -70
    hx, hy = 300 + 90 * p, -70
    pts = [(fx + (hx - fx) * i / 30, fy + (1 - p) * 35 * math.sin(i / 30 * math.pi) * (0.6 + 0.4 * math.sin(t * 4))) for i in range(31)]
    linha(cr, pts, B.LINHA, 16); linha(cr, pts, CINZA, 8)
    ellipse(cr, fx, fy, 30, 12, CINZA)
    cr.save(); cr.translate(hx, hy); cr.rotate(-math.pi / 2); _braco(cr, "pij"); cr.restore()
    rrect(cr, hx - 60, hy - 60, 130, 120, 45, hexc("#E0A878"))
    for q in range(3):
        rrect(cr, hx - 66, hy - 50 + q * 34, 36, 30, 14, hexc("#C98E62"))
    if p > 0.4:
        texto(cr, "PUXA!", 120, -300, 80, OURO, contorno=B.LINHA, lw=12)
        for a in (-1, 0, 1):
            linha(cr, [(hx + 180, hy + 50 * a), (hx + 250, hy + 80 * a)], B.LINHA, 9)


def zzz_cabeca(cr, t=0.0):
    zzz_pula(cr, t)
