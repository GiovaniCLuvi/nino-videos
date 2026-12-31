"""N75 no estilo novo: 'Quem levanta a parede manda no comodo'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen75.py. Coisas que voltam: a marca da mao de quem levantou (lilas com flor = a vo; laranja = o pai; verde = o Nino), o portao com a janela da vo em cima, o capacete, a palavra ABRE que sai andando da boca."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen69 as C9, cen75 as C75
from ajuda_v import *
from cen75 import *
from vivo70 import N, VO, LARA, ZE, CD, J, VD, PRI
from encena2 import pers
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N75V3-quem-levanta-a-parede.ep"
C0 = (540, 960, 1.0)
LN = "#5A5070"
PIJ = dict(PAI, camisa=hexc("#8FB8E8"), cor2=hexc("#5E8CC9"), estampa="listras_v", calca=hexc("#7FA9DC"), sapato=hexc("#E2553F"))            # o pai de pijama
PR0 = dict(pers("PRIMA"), vestido=True, perna="curta", camisa=hexc("#3FA796"), cilios=True, brinco=hexc("#FFD766"))
RUAC, SJ, COZ, SAL, BAN, REB, CASA, MUR, QUI, QUN, QUP = (cen(q, LN, .74) for q in (rua_corte75, sala_jair75, cozinha75, sala75, banheiro75, rebelde75, casa75, mural75, quintal75, lambda cr, t, d: quintal75(cr, t, d, 1.0), lambda cr, t, d: quintal75(cr, t, d, 0, 1.0)))
NB = dict(N, camisa=N["pele"], calca=N["pele"], sapato=N["pele"], corrente=False)                                      # no banho: a espuma cobre do pescoco pra baixo
AZJ = "#3E8FE0"                                                                   # a mao do seu Jair


def maos_(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


def uma_(L, s, x, y, lado=1, frente=True, **k):
    """uma mao so em (x, y) contado dos pes."""
    a = alcance(L, s, x, y, lado, 1, **k); return dict(bd=a[0], ad=a[1], frente=(False, frente)) if lado == 1 else dict(be=a[0], ae=a[1], frente=(frente, False))


def apt_(ang, lado=1, **k):
    """braco esticado apontando: 90 = horizontal, 140 = pra cima."""
    q = dict(be=ang, ae=0, bd=18, ad=0) if lado == -1 else dict(bd=ang, ad=0, be=18, ae=0); q.update(k); return q


def grito75(cr, a, t, d, k=1.0):
    """boca escancarada; em quem tem barba, o fundo em volta da boca e barba."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; y += 62 * s; circ(cr, x, y, 40 * s, a.L["barba"] or a.L["pele"], stroke=False); ellipse(cr, x, y + 4 * s, 46 * s, 38 * s * k, hexc("#5A1B2A"), lw=8); ellipse(cr, x, y + 22 * s * k, 26 * s, 15 * s * k, hexc("#E2607A"), stroke=False); rrect(cr, x - 27 * s, y - 28 * s * k, 54 * s, 13 * s * k, 5, (1, 1, 1), stroke=False)


def alc_boca(L, s):
    """mao na frente da boca, pra pedir silencio."""
    a = alcance(L, s, 30 * s, -486 * s, 1, 1); return dict(bd=a[0], ad=a[1], frente=(False, True))


def dedo_boca(cr, L, v, t, d, lado=1):
    """o dedo em pe na frente dos labios."""
    s = v.s(t, d) if callable(v.s) else v.s; x, y = mao(cr, lado); linha(cr, [(x, y), (x - 12 * s, y - 54 * s)], B.LINHA, 38 * s); linha(cr, [(x, y), (x - 12 * s, y - 54 * s)], L["pele"], 20 * s)


def alc_boca2(L, s):
    """o mesmo, pra crianca."""
    a = alcance(L, s, 26 * s, -328 * s, 1, 1); return dict(bd=a[0], ad=a[1], frente=(False, True))


def dedo_boca2(cr, L, v, t, d):
    s = v.s(t, d) if callable(v.s) else v.s; x, y = mao(cr, 1); [linha(cr, [(x, y), (x - 14 * s, y - 56 * s)], c, w * s) for c, w in ((B.LINHA, 36), (L["pele"], 19))]


def dedo_(cr, L, lado=1, s=1.0, ang=-1.47):
    """dedo indicador levantado na mao do ultimo boneco."""
    x, y = mao(cr, lado); a, b = x + 62 * s * math.cos(ang), y + 62 * s * sen(ang); linha(cr, [(x, y), (a, b)], B.LINHA, 42 * s); linha(cr, [(x, y), (a, b)], L["pele"], 23 * s)


def duas_(L, s, x0, y0, x1, y1, frente=(True, True), **k):
    a, b = alcance(L, s, x0, y0, -1, 1, **k), alcance(L, s, x1, y1, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=frente)


# ==================================================================== 1. Na minha rua, quem levanta a parede manda no comodo
@pl(0.0, "palmas:-28@0.05~0.35", "saco_arrasta:-28@0.12~0.3", "encaixe:-27@0.42", "vizinhos_oh:-32@0.05~0.5", cortes=[(.52, (817, 830, 1.95))])
def rua_():                                                                     # os sobrados cortados ao meio: cada dono manda e o comodo obedece; corte no seu Jair, a poltrona corre pra baixo dele
    c = V(CD, -110, 0, .62, lambda t: P(**maos_(CD, .62, 10 + 34 * abs(sen(t * 11)), -270), expr="feliz", olhar=(.7, 0)), sem=1.0, anda=False)
    j = V(J, 20, 0, .62, lambda t: P(**uma_(J, .62, -120, -300, -1), expr="feliz", olhar=(-.7, .3)) if t < T(.34) else P(be=30, bd=30, ae=-40, ad=-40, agacha=74, expr="riso", pulo=16 * max(0, 1 - abs(t - .42) * 12)), sem=2.0, anda=False)
    v = V(VD, 0, 0, .62, lambda t: P(be=108 + 26 * sen(t * 9), bd=108 - 26 * sen(t * 9), ae=-24, ad=-24, expr="feliz", olhar=(0, -.8)), sem=3.0, anda=False); p = V(PR0, 120, 0, .62, lambda t: P(**uma_(PR0, .62, -150, -330, -1), expr="feliz", olhar=(-.8, 0)), sem=4.0, anda=False)
    def q0(cr, t, d): on = sen(t * 22) > -.2; C75._abajur(cr, 130, 0, .92, 1.0 if on else 0.0); on or (cr.set_source_rgba(.12, .06, .30, .42), cr.rectangle(-270, -580, 540, 640), cr.fill()); c.desenhar(cr, t, d)
    def q1(cr, t, d): x = 420 - 400 * ek(t, .08, .34); poltrona75(cr, x, 6, .76, "#E2553F"); j.desenhar(cr, t, d); t > T(.5) and ([rrect(cr, 20 + l * (56 + 210 * (1 - ek(t, .54 + .07 * (l > 0), .70 + .07 * (l > 0)))) - 40, -22, 80, 34, 15, hexc("#4FA3E3"), lw=8) for l in (-1, 1)], quadro(cr, -170, -430, 100, 120, "#FFF1D0", "#8A5238", None, .34 * sen(t * 16) * (1 - k01(t, .6, .95))), rrect(cr, -150 + 60 * k01(t, .5, .66) - 60, -60, 110, 66, 20, hexc("#F2C230"), lw=8), xicara75(cr, 170 - 60 * ek(t, .62, .74), -250, .66, 0, "#4FA3E3", t))
    def q2(cr, t, d): [quadro(cr, -170 + i * 170, -440, 110, 130, ("#FFF1D0", "#CFEAF5", "#FFE0EC")[i], "#8A5238", None, (.5 - .28 * i) * (1 - ek(t, .06 + i * .12, .18 + i * .12))) for i in range(3)]; v.desenhar(cr, t, d)
    def q3(cr, t, d): q = sen(t * 9); vassoura75(cr, -90 + 80 * q, 4, .74, .26 * q); p.desenhar(cr, t, d)
    return plano(None, [cen(lambda cr, t, d: rua_corte75(cr, t, d, (q0, q1, q2, q3)), LN, .8)], cam=C0, livre=True)


@pl(1.0, "encaixe:-24@1.05", "encaixe:-24@1.16", "encaixe:-24@1.27", "encaixe:-26@1.40", "encaixe:-26@1.52", cortes=[(1.33, C0)])
def levanta_():                                                                 # tijolo em cima de tijolo; a parede sobe na frente do seu Jair ate o queixo
    bg = raios("#4FA8C8", "#64B6D4", 540, 900, .4); j = V(J, 540, 2010, 1.95, lambda t: P(**uma_(J, 1.95, 250 + 110 * sen(t * 20), min(-660, -80 - 104 * 9 * (.30 + .42 * k01(t, 1.33, 1.60))), 1), be=20, expr="feliz", olhar=(.2 * sen(t * 9), .8), cab=3 * sen(t * 8)), sem=2.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d)
        if t < T(1.33) - 1e-3:
            i = min(2, int((t + .0) / .11)); u = min(1, ((t) % .11) / .055) if t < .33 else 1; k = (11 + i) / 31.0; n = 11 + i + (1 if u >= 1 else 0); px, py = parede75(cr, -60, 1560, 4, 7, (11 + i) / 31 + 1e-4, 300, 150, TIJ, 0, None, 12); x, y = px + 40 * (1 - u), py - 330 * (1 - u); rrect(cr, x - 150, y - 75, 300, 150, 6, hexc(MASSA), lw=12); rrect(cr, x - 138, y - 66, 276, 132, 14, hexc(TIJ), lw=7); linha(cr, [(x - 110, y - 40), (x - 20, y - 40)], cla(hexc(TIJ), .4), 9); braco_entra(cr, 1180, 300, x + 60, y - 70, J["camisa"], J["pele"], 104); u >= 1 and riscos(x, y, i * .11 + .055, .1, 8, 190, 260, (1, 1, 1), 12)(cr, t, d); return
        j.desenhar(cr, t, d); hm = [mao(cr, 1)]; parede75(cr, -90, 1960, 6, 9, .30 + .42 * k01(t, 1.33, 1.60), 210, 104, TIJ, 0, None, 11); hx_, hy = mao(cr, 1); colher75(cr, *hm[0], 1.0, .1, True); circ(cr, *hm[0], 44, J["pele"], lw=11)
    return plano(None, [f], cam=C0, livre=True)


@pl(1.63, "carimbo:-22@1.72", "respingo:-29@1.73~0.2", "brilho:-30@1.88~0.2", cortes=[(1.87, (540, 900, 1.22))])
def parede_():                                                                  # a mao na massa ainda mole: fica a marca de quem levantou
    def f(cr, t, d):
        rrect(cr, -320, -320, 1740, 2600, 0, hexc("#D3CBD6"), stroke=False); [linha(cr, [(120 + 700 * sorte(i), 120 + 1500 * sorte(i, 2)), (120 + 700 * sorte(i) + 160, 104 + 1500 * sorte(i, 2))], (1, 1, 1), 12) for i in range(16)]; [linha(cr, [(q, -200), (q + 40, 2200)], hexc("#C2B8C8"), 6) for q in (-60, 1130)]; u = k01(t, 1.63, 1.72); s = k01(t, 1.76, 1.88)
        if t >= T(1.72): mao75(cr, 540, 860, 3.4, AZJ, 0, False, 1.0 * k01(t, 1.86, 1.94), 1, t); riscos(540, 830, T(1.72), .2, 14, 420, 600, (1, 1, 1), 18)(cr, t, d)
        if s < 1: maozona(cr, 540 + 30 * (1 - u), 1000 + 900 * (1 - u) + 1300 * s, 1.75, 3.14, J["pele"], J["camisa"], (1.0, 1.0, 1.0, 1.0), 1, 1, 1100, .14)
    return plano(None, [f], cam=C0, livre=True)


@pl(2.08, "palmas:-26@2.10~0.12", "ov_interruptor:-23@2.13", "linha_puxao:-27@2.28~0.25", "assobio_mao:-30@2.48~0.15", "saco_arrasta:-25@2.52~0.25", "puf_penas:-26@2.68~0.3", "encaixe:-26@2.90", cortes=[(2.50, (470, 1230, 1.42))])
def manda_():                                                                   # ele aponta e o comodo obedece: lustre acende, cortina abre, poltrona corre pra baixo dele, a xicara vem na mao
    j = V(J, 470, 1720, 1.16, lambda t: P(**apt_(146, -1), expr="feliz", olhar=(-.4, -.9)) if t < T(2.26) else P(**apt_(104, 1), expr="feliz", olhar=(.9, -.3)) if t < T(2.52) else P(be=24, bd=24, expr="surpreso", olhar=(0, 0)) if t < T(2.64) else P(**uma_(J, 1.16, 190, -420, 1, agacha=74), agacha=74 + 14 * max(0, 1 - abs(t - T(2.70)) * 14), expr="riso", olhar=(.3, 0)), sem=2.0, anda=False)
    def f(cr, t, d):
        cen(lambda cr, t, d: sala_jair75(cr, t, d, 1.0 if t > T(2.13) else 0.0, ek(t, 2.28, 2.44)), LN, .74)(cr, t, d)
        if t > T(2.48): poltrona75(cr, 1420 - 950 * ek(t, 2.50, 2.64), 1740, 1.38, "#E2553F"); T(2.62) < t < T(3.0) and [linha(cr, [(700 + 30 * i, 1500 + 60 * i), (860 + 30 * i, 1500 + 60 * i)], (1, 1, 1), 10) for i in range(3) if t < T(2.72)]
        j.desenhar(cr, t, d); u = ek(t, 2.76, 2.90)
        if t > T(2.72): hx_, hy = mao(cr, 1); xicara75(cr, hx_ + 420 * (1 - u) - 6, hy + 30 - 240 * (1 - u) * u * 2, .92, 0, "#4FA3E3", t); u >= 1 and circ(cr, hx_ + 40, hy, 36, J["pele"], lw=9)
    return plano(None, [f], cam=(520, 1040, 1.02), livre=True)


# ==================================================================== 2. E quem levantou a nossa casa inteira foi a minha vo
def _alt75(k): fs = fiadas75(6, 16, 130, 66); n = int(len(fs) * min(1, k)); return -fs[max(0, min(n, len(fs)) - 1)][1]


@pl(3.16, "encaixe:-28@3.20", "encaixe:-28@3.30", "encaixe:-27@3.42", "ov_corrida:-29@3.25~0.6", "encaixe:-27@3.62", "encaixe:-27@3.76", cortes=[(3.56, (600, 700, 1.62))])
def obra_():                                                                    # contra o sol, alguem de capacete sobe a casa inteira, tijolo por tijolo; ainda nao da pra ver quem e
    k = lambda t: .16 + .80 * k01(t, 3.16, 3.96); y = lambda t, d: 1560 - _alt75(k(t)) + 40; v = V(VO, lambda t, d: 560 + 210 * sen(t * 7), y, .66, lambda t: P(be=60 + 60 * abs(sen(t * 24)), bd=60 + 60 * abs(sen(t * 24 + 1.5)), ae=-50, ad=-50, frente=(True, True)), sem=1.0, anda=False)
    def q(cr, t, d): v.desenhar(cr, t, d); capacete75(cr, v, t, d, LILAS)
    def f(cr, t, d): cen(lambda cr, t, d: obra75(cr, t, d, k(t), True, 0, 900 - 420 * k01(t, 3.16, 3.96)), LN, .74)(cr, t, d); silhueta(q, "#4A2E5A")(cr, t, d); [tijolo75(cr, 1000 - 420 * u + 40 * i, y(t, d) - 60 - 420 * math.sin(u * 3.0), .5, u * 7) for i in range(3) for u in [((t * 3.2 + i / 3) % 1)]]
    return plano(None, [f], cam=(540, 900, .96), livre=True)


@pl(3.98, "porta_abre:-30@4.0~0.3", "adesivo_plec:-25@4.08", "adesivo_plec:-25@4.20", "adesivo_plec:-25@4.32", "adesivo_plec:-25@4.46", "adesivo_plec:-26@4.60", "adesivo_plec:-26@4.74", "brilho:-29@4.62~0.4", cortes=[(4.52, (520, 760, 1.66))])
def casa_():                                                                    # a casa inteira de pe; em cada parede estala a marca da mesma mao
    v = V(VO, 540, 326, .46, lambda t: P(be=128 + 34 * sen(t * 15), bd=128 - 34 * sen(t * 15), ae=-14, ad=-14, expr="riso", pulo=40 * abs(sen(t * 9))), sem=1.0, anda=False, sombra=False)
    def q(cr, t, d): v.desenhar(cr, t, d); capacete75(cr, v, t, d, LILAS)
    return plano(None, [cen(lambda cr, t, d: obra75(cr, t, d, 1.0, False, k01(t, 4.02, 4.86), 420), LN, .78), silhueta(q, "#4A2E5A"), lambda cr, t, d: t > T(4.52) and pisca([(300, 560), (760, 900), (520, 1040)], T(4.55), .3, 46)(cr, t, d)], cam=(540, 920, .92), livre=True)


@pl(5.02, "ov_sopro:-27@5.06~0.2", "pop:-24@5.30", "coro_anjo:-28@5.32~0.7", "brilho:-27@5.60~0.35", cortes=[(5.58, (590, 1000, 1.24))])
def vo_():                                                                      # o capacete sobe e aparece quem era: a vo
    bg = raios("#A673E0", "#B98DE8", 540, 900, .4); v = V(VO, 540, 1960, 1.72, lambda t: P(**duas_(VO, 1.72, -170, -500, 176, -1130 if t < T(5.24) else -1130 - 190 * ek(t, 5.24, 5.36), (True, True)), expr="riso" if t > T(5.30) else "feliz", olhar=(0, 0), cab=5 * sen(t * 7) * (t > T(5.3))) if t < T(5.56) else P(**uma_(VO, 1.72, 322, -1010, 1), be=34, ae=-96, expr="riso", olhar=(0, 0), cab=4 * sen(t * 8)), sem=1.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); t > T(5.3) and pisca([(170, 560), (900, 520), (180, 1180), (920, 1100)], T(5.32), .32, 60)(cr, t, d); v.desenhar(cr, t, d); hx_, hy = mao(cr, 1)
        if t < T(5.56): x, y = v.cabeca(t, d)[:2]; u = ek(t, 5.24, 5.36); capa_xy75(cr, x + (hx_ - x) * .5 * u, y - 40 - (y - 40 - hy + 0) * u * 1.0 + 10 * u, 1.72 * (1.06 - .06 * u), LILAS, .22 * u); circ(cr, *mao(cr, 1), 52, VO["pele"], lw=11)
        else: colher75(cr, hx_, hy, 1.15, -1.1 + .1 * sen(t * 12), True); circ(cr, hx_, hy, 52, VO["pele"], lw=11)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 3. Entao a geladeira so abre pra ela. O sofa derruba quem poe o pe. E o chuveiro desliga em cinco minutos
@pl(6.03, "grito_abafado:-29@6.1~0.4", "rachadura:-31@6.2~0.2", "grito_abafado:-28@6.5~0.4", cortes=[(6.47, (815, 1080, 1.72))])
def gela_():                                                                    # o pai puxa a porta com as duas maos e o pe: nem treme
    p = V(PAI, 850, 1740, 1.2, lambda t: P(**duas_(PAI, 1.2, 606 - 850 + 0, 1070 - 1740, 620 - 850, 1130 - 1740, inclina=13 + 3 * sen(t * 26)), inclina=13 + 3 * sen(t * 26), expr="bravo", olhar=(-.9, 0), pernas_x=(-70, 60)), sem=2.0, anda=False)
    return plano(COZ, [lambda cr, t, d: geladeira75(cr, 440, 1660, 1.18, 0, t, .5), p, gotas(850, 960, T(6.1), 9, 420, .6, "#8FD0F5", 17, .2), gotas(850, 960, T(6.55), 9, 420, .6, "#8FD0F5", 17, .2), lambda cr, t, d: [linha(cr, [(560 + 14 * sen(t * 40), 960 - 50 * i), (590 + 14 * sen(t * 40), 930 - 50 * i)], (1, 1, 1), 9) for i in range(3)]], cam=(650, 1080, 1.0), livre=True)


@pl(6.98, "plic:-25@7.10", "porta_abre:-24@7.14~0.3", "impacto:-24@7.30~0.3", "magia_sobe:-29@7.18~0.5", "brilho:-28@7.62~0.35", cortes=[(7.53, (330, 1110, 1.56))])
def so_abre_():                                                                 # a vo so levanta um dedo e a porta voa, e o pai vai junto, amassado atras dela; o pudim vem na mao
    v = V(VO, 170, 1740, 1.12, lambda t: P(**uma_(VO, 1.12, 186, -650, 1), be=24, expr="feliz", olhar=(.7, 0)) if t < T(7.50) else P(**duas_(VO, 1.12, 50, -412, 236, -412), expr="riso", olhar=(.5, .3)), sem=1.0, anda=False, giro=.35)
    a = lambda t: ek(t, 7.13, 7.29); p = V(PAI, lambda t, d: 850 + 70 * a(t), 1740, 1.2, lambda t: P(**duas_(PAI, 1.2, -244, -670, -230, -610, inclina=13), inclina=13, expr="bravo", olhar=(-.9, 0)) if t < T(7.20) else P(be=100, bd=100, ae=30, ad=30, expr="medo", amassa=.25), sem=2.0, anda=False)
    def f(cr, t, d):
        COZ(cr, t, d); p.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]; geladeira75(cr, 440, 1660, 1.18, a(t), t, 0, "#52BDB6", t < T(7.53) - 1e-3)
        if t > T(7.24): [circ(cr, 690 + 260 * i, 1040 + 60 * i, 40, PAI["pele"], lw=10) for i in (0, 1)]; estrelas_tonto(lambda t, d: (860, 850), T(7.32), r=110)(cr, t, d); riscos(860, 1100, T(7.29), .2, 12, 260, 380, (1, 1, 1), 15)(cr, t, d)
        v.desenhar(cr, t, d); t > T(7.5) and pudim75(cr, 420 - 105 * ek(t, 7.53, 7.70), 1330 - 90 * ek(t, 7.53, 7.70) - 10 * abs(sen(t * 9)), 1.0, t)
        if t > T(7.5): [circ(cr, 170 + q, 1334, 34, VO["pele"], lw=9) for q in (50, 236)]
        else: hx_, hy = mao(cr, 1); dedo_(cr, VO, 1, 1.0); T(7.08) < t < T(7.24) and riscos(hx_ + 6, hy - 90, T(7.09), .14, 8, 50, 100, (1, .95, .6), 11)(cr, t, d)
    return plano(None, [f], cam=(530, 1080, 1.0), livre=True)


@pl(8.03, "cavalo:-30@8.06~0.4", "boing:-25@8.12", "boing:-25@8.28", "boing:-22@8.43", "ov_sopro:-26@8.46~0.3", cortes=[(8.42, (540, 1000, 1.0))])
def sofa_():                                                                    # o sofa pula feito touro de rodeio com o pai em cima, e joga ele longe
    r = lambda t: .17 * sen(t * 24); p = V(PAI, lambda t, d: 540 + 330 * r(t), lambda t, d: 1560 - 70 * abs(sen(t * 24)), 1.15, lambda t: P(be=150 + 20 * sen(t * 20), ae=-20, **{k: v for k, v in uma_(PAI, 1.15, 120, -330, 1, agacha=76).items() if k in ("bd", "ad")}, agacha=76, expr="medo", olhar=(0, .6), inclina=-140 * r(t) * .5, frente=(False, True)), sem=2.0, anda=False, sombra=False); q = V(PAI, lambda t, d: 560 + 220 * k01(t, 8.42, 8.82), lambda t, d: 1330 - 860 * math.sin(1.57 * k01(t, 8.42, 8.66)), .98, lambda t: P(be=128 + 24 * sen(t * 26), bd=128 - 24 * sen(t * 26), ae=8, ad=8, expr="medo", inclina=205 * ek(t, 8.42, 8.62)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        SAL(cr, t, d)
        if t < T(8.42) - 1e-3: sofa75(cr, 540, 1640 - 60 * abs(sen(t * 24)), 1.26, r(t), "#F08A3C", abs(sen(t * 24))); p.desenhar(cr, t, d); [fumaca(x, 1640, T(a), .35, 70, "#F4EBDD", 6, 30)(cr, t, d) for x, a in ((240, 8.08), (840, 8.2), (240, 8.3))]; return
        u = ek(t, 8.42, 8.52); sofa75(cr, 540, 1640, 1.26, -.34 * u + .10 * k01(t, 8.6, 8.8), "#F08A3C", 1 - k01(t, 8.5, 8.8)); q(cr, t, d) if callable(q) else q.desenhar(cr, t, d); fumaca(250, 1640, T(8.44), .4, 120, "#F4EBDD", 8, 40)(cr, t, d); riscos(560, 1240, T(8.43), .22, 12, 200, 420, (1, 1, 1), 15)(cr, t, d)
    return plano(None, [f], cam=(540, 1130, 1.10), livre=True)


@pl(8.82, "chinelo:-28@8.9~0.2", "latido:-31@9.24~0.25", "linha_puxao:-27@9.36~0.2", cortes=[(9.32, (560, 1090, 1.62))])
def poe_pe_():                                                                  # o pe da Lara chega perto do assento; o sofa fecha a cara e rosna; o pe foge
    u = lambda t: ek(t, 8.84, 9.18) - 1.5 * ek(t, 9.34, 9.46); brava = lambda t: ek(t, 9.12, 9.22)
    def f(cr, t, d):
        SAL(cr, t, d); b = brava(t); z = 9 * sen(t * 60) * b; cr.save(); cr.translate(z, 0); sofa75(cr, 540, 1720, 1.9, 0, mixh75("#F08A3C", "#D9502E", b), 0)
        for l in (-1, 1): x, y = 540 + l * 170, 1080; circ(cr, x, y, 62, (1, 1, 1), lw=12); circ(cr, x - 20 * (1 - b * .2), y + 14, 28, B.LINHA, stroke=False); b > .05 and (poly(cr, [(x - 90, y - 80), (x + 90, y - 80), (x + 90, y - 30 + (26 * b if l < 0 else -34 * b)), (x - 90, y - 30 + (-34 * b if l < 0 else 26 * b))], hexc(mixh75("#F5A25E", "#E8754A", b)), stroke=False), linha(cr, [(x - 78, y - 30 - (34 if l < 0 else -26) * b), (x + 78, y - 30 + (26 if l < 0 else -34) * b)], B.LINHA, 20))
        cr.restore(); k = u(t); perna75(cr, -260 + 60 * k, 420, 10 + 180 * k, 890 + 330 * k, LARA["pele"], LARA["sapato"], 100, .06 * sen(t * 26)); b > .5 and [linha(cr, [(930 + 40 * i, 900 + 60 * i), (1000 + 40 * i, 860 + 60 * i)], (1, 1, 1), 14) for i in range(2)]
    return plano(None, [f], cam=(540, 1010, 1.0), livre=True)


ESP = [(0, -40, 96), (-86, 10, 70), (84, 14, 72), (-40, -100, 66), (50, -106, 62), (6, -150, 48)]


@pl(9.75, "chuveiro:-29@9.76~0.62", "registro:-24@10.41~0.3", "desliga:-26@10.60", cortes=[(10.40, (150, 880, 2.1))])
def chuv_():                                                                    # banho bom, cheio de espuma; o registro gira sozinho e fecha
    n = V(NB, 540, 1760, 1.55, lambda t: P(**duas_(N, 1.55, -96, -900, 96, -900), expr="riso", olhar=(0, 0), cab=6 * sen(t * 9)), sem=3.0, anda=False); ag = lambda t: 1.0 if t < T(10.58) else 0.0
    def f(cr, t, d):
        cen(lambda cr, t, d: banheiro75(cr, t, d, ag(t), 6.8 * ek(t, 10.42, 10.60), max(0, 4 - int((t) * 4))), LN, .74)(cr, t, d); n.desenhar(cr, t, d); x, y = n.cabeca(t, d)[:2]; espuma75(cr, [(x + a * 1.35, y - 120 + b * 1.1, r * 1.25) for a, b, r in ESP], t); [circ(cr, *mao(cr, l), 46, N["pele"], lw=10) for l in (-1, 1)]; espuma75(cr, [(540 + q * (.62 + .07 * j), 1276 + 74 * j + 26 * abs(q) / 200, 92) for j in range(6) for q in (-200, 200, -70, 70)], t); [circ(cr, 300 + 130 * i, 1000 - 260 * ((t * .7 + i * .29) % 1), 20 + 5 * (i % 3), (.85, .95, 1), lw=6) for i in range(5)]
        ag(t) > 0 and [linha(cr, [(x + q, y - 330 - 40 * ((t * 9 + i * .37) % 1)), (x + q * 1.2, y - 270)], (.72, .9, 1), 12) for i, q in enumerate(range(-150, 180, 60))]
    return plano(None, [f], cam=(540, 1000, 1.02), livre=True)


@pl(10.80, "despertador:-28@10.82~0.4", "relogio_tique:-28@10.86~0.2", "plic:-24@11.40", "plic:-25@11.62", cortes=[(11.22, C0)])
def cinco_():                                                                   # o marcador zera; ele fica ensaboado, no seco, com uma gota pingando
    n = V(NB, 540, 1800, 1.75, lambda t: P(**duas_(N, 1.75, -330, -640, 330, -640), expr="serio" if t < T(11.5) else "triste", olhar=(.9 * sen(t * 5), -.6)), sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(11.22) - 1e-3: cen(lambda cr, t, d: banheiro75(cr, t, d, 0), LN, .74)(cr, t, d); cr.set_source_rgba(.1, .1, .3, .25); cr.paint(); z = 1 + .05 * sen(t * 50); relogio5_75(cr, 540, 860, 2.35 * z, max(0, 3 - int((t) / .10)), t); riscos(540, 860, T(11.10), .2, 14, 470, 620, (1, .6, .5), 18)(cr, t, d); return
        cen(lambda cr, t, d: banheiro75(cr, t, d, 0, 0, 0), LN, .74)(cr, t, d); n.desenhar(cr, t, d); x, y = n.cabeca(t, d)[:2]; espuma75(cr, [(x + a * 1.5, y - 140 + b * 1.2, r * 1.4) for a, b, r in ESP] + [(x - 150, y + 60, 44), (x + 156, y + 70, 40)], t); espuma75(cr, [(540 + q * (.62 + .07 * j), 1286 + 80 * j + 26 * abs(q) / 200, 100) for j in range(6) for q in (-220, 220, -76, 76)], t); u = ((t - T(11.22)) % .24) / .2; u < 1 and gotona75(cr, x, 440 + (y - 340 - 440) * u * u, 1.5); [linha(cr, [(x + l * 30, y - 330), (x + l * 80, y - 370)], (1, 1, 1), 12) for l in (-1, 1) if u >= 1]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 4. O meu pai so manda no portao. Ele fala: "Abre." E o portao abre. E o orgulho da vida dele
@pl(11.92, "ov_interruptor:-24@12.06", "linha_puxao:-25@12.28~0.2", "saco_arrasta:-28@12.32~0.2", cortes=[(12.24, (350, 1080, 1.30))])
def pai_():                                                                     # dentro de casa ninguem obedece ele: o abajur vira a cara, a cortina fecha, a cadeira vai embora
    p = V(PAI, 560, 1720, 1.16, lambda t: P(**apt_(92, 1), expr="bravo", olhar=(.9, 0)) if t < T(12.24) else P(**apt_(108, -1), expr="bravo" if t < T(12.36) else "triste", olhar=(-.9, -.2)), sem=2.0, anda=False)
    return plano(cen(lambda cr, t, d: rebelde75(cr, t, d, ek(t, 12.03, 12.14), ek(t, 12.27, 12.37), ek(t, 12.30, 12.62)), LN, .74), [p], cam=(690, 1130, 1.16), livre=True)


@pl(12.53, "ov_corte:-29@12.55~0.2", "carimbo:-24@13.20", "brilho:-29@13.24~0.3", cortes=[(12.97, (585, 1120, 1.50))])
def portao_():                                                                  # o portao da casa: ali sim; ele bate a mao na marca laranja do pilar
    p = V(PAI, 420, 1680, 1.02, lambda t: P(**dict(CINTURA, expr="feliz", peito=.9, olhar=(0, 0), pulo=22 * abs(sen(t * 12)), cab=6 * sen(t * 12))) if t < T(12.97) else P(**uma_(PAI, 1.02, 300 if t < T(13.12) else 370, -560, 1), be=40, ae=-90, expr="riso", olhar=(.7, 0), peito=.7), sem=2.0, anda=False)
    return plano(cen(lambda cr, t, d: casa75(cr, t, d, 0, vo=vozinha_, vo_k=1.0), LN, .74), [p, lambda cr, t, d: (riscos(815, 1120, T(13.19), .22, 12, 110, 190, (1, .95, .7), 11)(cr, t, d), [(cr.save(), cr.translate(740 + 26 * i + 70 * sen(i * 2) * u, 1290 + 46 * (i % 4) + 330 * u * u), cr.rotate(5 * u + i), ellipse(cr, 0, 0, 27, 15, hexc(("#5DAA62", "#7DB957")[i % 2]), lw=7), cr.restore()) for i in range(9) for u in [k01(t, 13.20 + .012 * i, 13.62)] if 0 < u < 1])], cam=(540, 1010, 1.0), livre=True)


@pl(13.63, "chinelo:-30@13.66~0.2", "suspiro:-28@14.05~0.3", cortes=[(14.06, (540, 1010, 1.34))])
def fala_():                                                                    # ele se prepara: estala os dedos, enche o peito
    bg = raios("#3E7FB8", "#4C8DC6", 540, 900, .3); p = V(PAI, 540, 2010, 1.9, lambda t: P(**maos_(PAI, 1.9, 60 + 40 * abs(sen(t * 14)), -560), expr="feliz", olhar=(0, .5)) if t < T(14.06) else P(be=34, bd=34, expr="serio", olhar=(0, 0), peito=2.6 * ek(t, 14.08, 14.36), cab=-5 * ek(t, 14.08, 14.36)), sem=2.0, anda=False)
    return plano(None, [bg, p, lambda cr, t, d: t > T(14.06) and [linha(cr, [(540 + l * (420 - 260 * u), 640 + 70 * i), (540 + l * (520 - 260 * u), 620 + 74 * i)], (1, 1, 1), 12) for l in (-1, 1) for i in range(3) for u in [((t - T(14.06)) * 3 + i * .3) % 1]]], cam=C0, livre=True)


def abre_grande75(cr, t, d, v, a, cor=(1, .82, .30), y=420, tam=300):
    """ele berra ABRE e a palavra cresce na direcao da tela."""
    v.desenhar(cr, t, d); u = k01(t, a, a + .16); q = t - T(a); q > -.02 and grito75(cr, v, t, d, max(.25, (1.1 if q < .26 else .55) + .12 * sen(t * 40))); q > 0 and letras75(cr, "ABRE", 540, y + 220 * (1 - ease(u)), tam * (.35 + .65 * pop_(t, a)), cor, t, False, -.04, .70)


@pl(14.43, "torcida:-33@14.45~0.3", "impacto:-24@14.45~0.3")
def abre_():                                                                    # "ABRE."
    bg = raios("#F2853A", "#F79A52", 540, 1100, .8); p = V(PAI, 540, 2470, 2.5, P(be=30, bd=30, expr="bravo", olhar=(0, 0), cab=-4), sem=2.0, anda=False); return plano(None, [bg, lambda cr, t, d: abre_grande75(cr, t, d, p, 14.43)], cam=C0, livre=True)


def fusca_(cr): carro_garagem75(cr, 410, 1470, 1.12, 0)


@pl(15.0, "portao_range:-25@15.10~0.6", "portao:-26@15.12~0.5", "coro_anjo:-30@15.4~0.7", "brilho:-29@15.62~0.3", cortes=[(15.53, (440, 1170, 1.62))])
def portao_abre_():                                                             # o portao corre pro lado; ele rege feito maestro
    p = V(PAI, 420, 1700, 1.02, lambda t: P(be=60 + 86 * ek(t, 15.05, 15.45), bd=60 + 86 * ek(t, 15.05, 15.45), ae=-10, ad=-10, expr="riso", olhar=(0, 0), pulo=14 * abs(sen(t * 11)) * (t > T(15.5))), sem=2.0, anda=False)
    def dentro(cr): fusca_(cr); clarao(410, 1200, 520, .55)(cr, 0, 1)
    return plano(cen(lambda cr, t, d: casa75(cr, t, d, ek(t, 15.08, 15.50), marca_luz=.9 * ek(t, 15.04, 15.14), vo=vozinha_, vo_k=1.0, dentro=dentro), LN, .74), [p, lambda cr, t, d: t > T(15.53) and pisca([(210, 1060), (640, 1010), (690, 1320)], T(15.56), .3, 34)(cr, t, d)], cam=(540, 1010, 1.0), livre=True)


def foto_portao(cr, t=0.0):
    rrect(cr, -400, -450, 800, 900, 0, hexc("#BDE8FA"), stroke=False); rrect(cr, -400, 250, 800, 200, 0, hexc("#E4DCEA"), lw=8); rrect(cr, -330, -330, 660, 620, 6, hexc("#3E7FB8"), lw=12); [linha(cr, [(-290 + i * 65, -316), (-290 + i * 65, 280)], esc(hexc("#3E7FB8"), .2), 9) for i in range(10)]; [rrect(cr, -330, q, 660, 36, 4, cla(hexc("#3E7FB8"), .2), lw=9) for q in (-250, 90)]
    V(PAI, 40, 410, 1.0, P(be=96, bd=96, ae=8, ad=8, expr="calmo", cab=14, inclina=4), sem=2.0, anda=False, sombra=False).desenhar(cr, .3, 1); [coracao75(cr, x, y, s, "#E2453B") for x, y, s in ((-220, -170, .9), (240, -230, .7), (200, -60, .5))]


@pl(16.12, "vassoura:-29@16.16~0.5", "brilho:-29@16.5~0.3", cortes=[(16.48, (420, 830, 1.36))])
def orgulho_():                                                                 # na parede: a familia num retratinho torto; o portao, num retrato enorme, que ele lustra
    def fam(cr): [circ(cr, x, y, 22, c, lw=6) for x, y, c in ((-36, 6, N["pele"]), (0, -12, MAE["pele"]), (36, 6, LARA["pele"]))]
    p = V(PAI, 830, 1830, 1.16, lambda t: P(**uma_(PAI, 1.16, -190 + 130 * sen(t * 17), -740 + 50 * sen(t * 34), -1), bd=20, expr="calmo"), costas=True, sem=2.0, anda=False)
    def f(cr, t, d): cen(lambda cr, t, d: mural75(cr, t, d, lambda cr: foto_portao(cr, t), fam), LN, .8)(cr, t, d); cr.save(); cr.rectangle(170, 340, 740, 840); cr.clip(); [(cr.new_path(), cr.move_to(z, 340), cr.line_to(z + w, 340), cr.line_to(z + w - 420, 1180), cr.line_to(z - 420, 1180), cr.close_path(), cr.set_source_rgba(1, 1, 1, .42), cr.fill()) for i, w in ((0, 130), (1, 46)) for z in [100 + ((t * 1500 + 190 * i) % 1500)]]; cr.restore(); p.desenhar(cr, t, d); hx_, hy = mao(cr, -1); poly(cr, [(hx_ - 60, hy - 44), (hx_ + 40, hy - 52), (hx_ + 56, hy + 40), (hx_ - 46, hy + 50)], hexc("#F7D45E"), lw=10); circ(cr, hx_, hy, 34, PAI["pele"], lw=9); pisca([(300, 520), (760, 640), (420, 980)], T(16.3), .34, 52)(cr, t, d)
    return plano(None, [f], cam=(540, 960, .98), livre=True)


@pl(16.82, "suspiro:-26@16.86~0.4", "coracao:-27@17.0~0.3", "janela_fecha:-28@17.32~0.2", cortes=[(17.24, (540, 830, 1.12))])
def vida_():                                                                    # ele abraca o portao; la em cima a cortina da vo mexe
    p = V(PAI, 330, 1690, 1.06, P(be=104, bd=104, ae=6, ad=6, expr="calmo", cab=12, inclina=3), sem=2.0, anda=False); k = lambda t: 1.0 - .95 * ek(t, 17.32, 17.44)
    return plano(cen(lambda cr, t, d: casa75(cr, t, d, 0, vo=vozinha_, vo_k=k(t)), LN, .74), [p, lambda cr, t, d: [coracao75(cr, 330 + 150 * sen(i * 2.1), 880 - 300 * ((t * .9 + i * .25) % 1), .55 + .2 * (i % 2), "#E2553F" if i % 2 else "#F2679B", .2 * sen(t * 5 + i)) for i in range(5)]], cam=(400, 1150, 1.72), livre=True)


# ==================================================================== 5. Ai ele resolveu levantar um quartinho no quintal. So pra ele mandar
@pl(17.65, "pensativo" if False else "ov_liga:-24@17.92", "ov_interruptor:-22@18.26", cortes=[(18.22, (660, 1060, 1.56))])
def ideia_():                                                                   # a ideia acende o abajur; o abajur apaga na hora: nem na ideia dele a casa obedece
    p = V(PAI, 480, 1720, 1.26, lambda t: P(**uma_(PAI, 1.26, -70, -560, -1), bd=20, expr="pensativo", olhar=(.2, -.8)) if t < T(17.90) else P(**uma_(PAI, 1.26, 196, -760, 1), be=24, expr="riso", olhar=(0, -.5)) if t < T(18.28) else P(**uma_(PAI, 1.26, 196, -760, 1), be=24, expr="serio", olhar=(.95, .1)), sem=2.0, anda=False)
    def f(cr, t, d): on = T(17.92) <= t < T(18.26); cen(lambda cr, t, d: rebelde75(cr, t, d, 0 if on else .75, 0, 1.6), LN, .74)(cr, t, d); on and (raios_(T(17.92), "#FFE58A", 900, 1010, .5, .5)(cr, t, d), riscos(900, 1010, T(17.92), .24, 14, 190, 320, (1, .95, .6), 15)(cr, t, d)); p.desenhar(cr, t, d); t > T(17.9) and dedo_(cr, PAI, 1, 1.1); k = pop_(t, 17.94) * (1 - ek(t, 18.27, 18.33)); k > .03 and (cr.save(), cr.translate(392, 560), cr.scale(k, k), B._bolhas(cr, [(-130, 20, 90), (-50, -60, 110), (70, -56, 112), (140, 24, 90), (40, 74, 100), (-60, 70, 96)], (1, 1, 1)), quartinho75(cr, 0, 118, .23, 0, t), poly(cr, [(-46, -128), (-58, -186), (-24, -160), (0, -200), (24, -160), (58, -186), (46, -128)], hexc("#F7C948"), lw=9), cr.restore(), [circ(cr, *q, r, (1, 1, 1), lw=9) for *q, r in ((470, 742, 26), (486, 806, 16))])
    return plano(None, [f], cam=(600, 1100, 1.10), livre=True)


@pl(18.54, "risco_caneta:-25@18.58~0.6", "pop:-25@19.18", "carimbo:-23@19.36", cortes=[(19.12, (540, 985, 1.12))])
def planta_():                                                                  # ele desenha o quartinho no papel azul: porta, janela, telhado e uma coroa
    def f(cr, t, d): x, y = cen(lambda cr, t, d: None)(cr, t, d) or (0, 0); q = [0]; cen(lambda cr, t, d: q.__setitem__(0, planta75(cr, t, d, .05 + .94 * k01(t, 18.54, 19.12), bate_(t, 19.36, .9, 18) if t > T(19.36) else 0)), LN, .8)(cr, t, d); x, y = q[0]; u = k01(t, 19.12, 19.30); x, y = x + 500 * u, y + 700 * u; braco_entra(cr, 1240, 1980, x + 120, y + 210, PAI["camisa"], PAI["pele"], 120); [linha(cr, [(x + 4, y + 6), (x + 150, y + 262)], c, w) for c, w in ((B.LINHA, 44), (hexc("#F7C948"), 26))]; poly(cr, [(x, y), (x + 34, y + 28), (x + 6, y + 44)], hexc("#F4D9B0"), lw=8); circ(cr, x + 112, y + 200, 58, PAI["pele"], lw=11); riscos(700, 560, T(19.38), .26, 14, 250, 400, (1, 1, 1), 16)(cr, t, d); t > T(19.12) and pisca([(230, 470), (860, 720), (300, 1180), (540, 330)], T(19.14), .3, 40, (1, 1, .8))(cr, t, d)
    return plano(None, [f], cam=(540, 900, 1.0), livre=True)


@pl(19.59, "saco_arrasta:-27@19.62~0.35", "encaixe:-25@19.98", "brilho:-28@20.02~0.35", cortes=[(19.97, (560, 1130, 1.30))])
def quintal_():                                                                 # chega no quintal com o carrinho cheio; pose de mestre de obra em cima dos tijolos
    x = lambda t, d: 960 - 480 * k01(t, 19.59, 19.97); a = V(PAI, x, 1700, 1.10, lambda t: P(**duas_(PAI, 1.10, -190, -330, -170, -330), expr="feliz", olhar=(-.8, 0), inclina=-6), sem=2.0, cad=2.4)
    b = V(PAI, 560, 1500, 1.10, lambda t: P(**uma_(PAI, 1.10, 190, -880, 1), be=40, ae=-92, expr="riso", olhar=(.2, -.3), peito=.8), sem=2.0, anda=False)
    def f(cr, t, d):
        QUI(cr, t, d)
        if t < T(19.97) - 1e-3: a.desenhar(cr, t, d); capacete_incl75(cr, a, t, d, x(t, d), 1700, -6); X_ = x(t, d) - 330; carrinho75(cr, X_, 1720 + 4 * sen(t * 40), 1.05, True, -1); [circ(cr, *mao(cr, l), 34, PAI["pele"], lw=9) for l in (-1, 1)] if False else None; poeira_pe(X_ + 300, 1720, T(19.65), 6, 1.0)(cr, t, d); return
        pilha75(cr, 560, 1680, 10, .92); b.desenhar(cr, t, d); hx_, hy = mao(cr, 1); capacete75(cr, b, t, d); colher75(cr, hx_, hy, .95, -1.0, True); circ(cr, hx_, hy, 36, PAI["pele"], lw=9); pisca([(300, 700), (860, 640), (900, 980)], T(20.0), .3, 48)(cr, t, d)
    return plano(None, [f], cam=(540, 1080, 1.0), livre=True)


@pl(20.43, "magia_sobe:-28@20.45~0.5", "palmas:-30@20.95~0.4", "coro_anjo:-29@20.5~0.7", cortes=[(20.94, (500, 960, 1.42))])
def mandar_():                                                                  # o sonho: ele no trono de plastico, e o abajur, a cortina e a geladeira fazendo reverencia
    bg = raios("#F28FB4", "#F7A4C4", 540, 900, .3); p = V(dict(PAI, extras=("capa75",)), 540, 1660, 1.16, lambda t: P(**uma_(PAI, 1.16, -236, -560, -1, agacha=76), bd=30, ad=-60, agacha=76, expr="riso", olhar=(.3 * sen(t * 4), 0), cab=4 * sen(t * 6)), sem=2.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); q = .5 + .5 * sen(t * 10); ellipse(cr, 540, 1690, 620, 120, hexc("#F9C9DC"), lw=11); trono75(cr, 540, 1660, 1.32); p.desenhar(cr, t, d); hx_, hy = mao(cr, -1); coroa75(cr, p, t, d); colher75(cr, hx_, hy, .8, -1.7, False, "#F7C948"); circ(cr, hx_, hy, 36, PAI["pele"], lw=9); C75._abajur(cr, 96, 1690, 1.0, 1, "#8E7CC9", .55 * q)
        cr.save(); cr.translate(945, 1660); cr.rotate(-.16 * q); geladeira75(cr, 0, 0, .72, .55 * q, t); cr.restore(); [espuma75(cr, [(x + a, y + b, r) for a, b, r in ((0, 0, 90), (100, 20, 74), (-96, 24, 70), (30, 60, 80))], t * .4) for x, y in ((60, 330), (980, 300), (40, 1830), (1020, 1840), (540, 1880), (300, 1870), (780, 1880))]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 6. A primeira parede caiu. A segunda caiu. A terceira caiu em cima do carro
def _deitando(cr, bx, by, a, fn):
    cr.save(); cr.translate(bx, by); cr.rotate(a); cr.translate(-bx, -by); fn(cr); cr.restore()


@pl(21.59, "assobio_mao:-31@21.62~0.3", "rachadura:-25@22.20~0.3", "pedras_caem:-30@22.34~0.2", cortes=[(22.16, (374, 1130, 1.46))])
def um_():                                                                      # primeira parede, torta que so ela; ele encosta de bracos cruzados, todo orgulhoso; ela racha
    a = lambda t: .02 + .05 * k01(t, 21.8, 22.54) + .008 * sen(t * 20); p = V(PAI, 150, 1720, 1.14, lambda t: P(**dict(CRUZA, expr="feliz" if t < T(22.2) else "surpreso", inclina=9 + 40 * (a(t) - .02), olhar=(0, 0) if t < T(22.2) else (.95, -.3))), sem=2.0, anda=False)
    def par(cr): parede75(cr, 270, 1590, 5, 10, 1, 124, 64, TIJ, 1.5); placa75(cr, 590, 1230, "1ª", 1.0, .03)
    def f(cr, t, d):
        QUI(cr, t, d); _deitando(cr, 890, 1590, a(t), par); u = k01(t, 22.2, 22.5); [linha(cr, [(470 + 130 * i, 1000 + 40 * i), (440 + 130 * i, 1000 + 40 * i + 90 * u), (490 + 130 * i, 1000 + 40 * i + 170 * u), (450 + 130 * i, 1000 + 40 * i + 260 * u)], B.LINHA, 11) for i in range(3) if u > .02]; [tijolo75(cr, 330 + 230 * i, 950 + 900 * v * v, .5, 3 * v) for i in range(3) for v in [k01(t, 22.26 + .06 * i, 22.60 + .06 * i)] if 0 < v < 1]; p.desenhar(cr, t, d); capacete_incl75(cr, p, t, d, 150, 1720, 9 + 40 * (a(t) - .02))
    return plano(None, [f], cam=(480, 1110, 1.0), livre=True)


def pernas_cima75(cr, x, y, s, t, calca, sapato):
    """so as pernas pra cima, saindo do entulho."""
    for l in (-1, 1): q = .24 * l + .22 * sen(t * 15 + l); cr.save(); cr.translate(x + l * 46 * s, y); cr.rotate(q); [linha(cr, [(0, 40), (0, -250 * s)], c, w * s) for c, w in ((B.LINHA, 88), (calca, 66))]; rrect(cr, -44 * s, -300 * s, 120 * s, 62 * s, 26 * s, sapato, lw=11); rrect(cr, -46 * s, -312 * s, 126 * s, 20 * s, 8, (1, 1, 1), lw=8); cr.restore()


@pl(22.54, "impacto:-21@22.74~0.4", "pedras_caem:-24@22.76~0.4", "puf_penas:-27@22.78~0.3", "chaves:-31@22.95~0.2", cortes=[(22.80, (560, 1330, 1.42))])
def caiu1_():                                                                   # cai, e leva ele junto; sobram as pernas pra cima e o capacete rodando
    a = lambda t: .07 + 1.45 * k01(t, 22.54, 22.74) ** 2; p = V(PAI, lambda t, d: 150 + 40 * k01(t, 22.56, 22.74), 1720, 1.14, lambda t: P(be=110, bd=110, ae=20, ad=20, expr="medo", inclina=12 + 74 * k01(t, 22.54, 22.74) ** 2), sem=2.0, anda=False, sombra=False)
    def par(cr): parede75(cr, 270, 1590, 5, 10, 1, 124, 64, TIJ, 1.5)
    def f(cr, t, d):
        QUI(cr, t, d)
        if t < T(22.75): _deitando(cr, 890, 1590, a(t), par); p.desenhar(cr, t, d); capacete_incl75(cr, p, t, d, 150 + 40 * k01(t, 22.56, 22.74), 1720, 12 + 74 * k01(t, 22.54, 22.74) ** 2); return
        pernas_cima75(cr, 560, 1530, 1.25, t, PAI["calca"], PAI["sapato"]); entulho75(cr, 560, 1720, 1.1, t); fumaca(300, 1640, T(22.75), .55, 170, "#EADCCB", 10, 90)(cr, t, d); fumaca(820, 1640, T(22.77), .55, 170, "#EADCCB", 10, 90)(cr, t, d); u = k01(t, 22.78, 23.13); capa_xy75(cr, 700 + 170 * u, 1690 - 90 * abs(math.sin(u * 7)), 1.0, LARANJA, 5 * u); [tijolo75(cr, 560 + (i - 3) * 340 * v, 1500 - 700 * v * (1 - v) * 2, .45, 6 * v + i) for i in range(7) for v in [k01(t, 22.75, 23.12)] if v < 1]
    return plano(None, [f], cam=(560, 1150, 1.0), livre=True)


@pl(23.13, "encaixe:-27@23.16", "palmas:-31@23.2~0.15", "asas_passaro:-31@23.42~0.2", "rachadura:-26@23.54~0.1", cortes=[(23.40, (540, 860, 1.75))])
def dois_():                                                                    # segunda parede, agora com janela, retinha; uma borboleta pousa em cima
    p = V(PAI, 540, 1840, 1.2, lambda t: P(**maos_(PAI, 1.2, 40 + 50 * abs(sen(t * 16)), -470), expr="riso", olhar=(0, 0)), sem=2.0, anda=False)
    def f(cr, t, d): QUI(cr, t, d); janela_vazada75(cr, 540, 1590, 860, 900, 1 - .02 * k01(t, 23.52, 23.62)); placa75(cr, 250, 1330, "2ª", 1.0, -.03); u = ek(t, 23.30, 23.52); borboleta(540 + 160 * (1 - u), 654 - 200 * (1 - u), "#F2679B", 1.5, 1.0)(cr, t, d); t > T(23.52) and [linha(cr, [(540 + l * 60, 640), (540 + l * 110, 600)], (1, 1, 1), 10) for l in (-1, 1)]; t < T(23.4) and (p.desenhar(cr, t, d), capacete75(cr, p, t, d))
    return plano(None, [f], cam=(540, 1160, 1.0), livre=True)


@pl(23.62, "ov_sopro:-24@23.64~0.2", "impacto:-20@23.84~0.4", "pedras_caem:-27@23.86~0.3", cortes=[(23.97, (540, 1130, 1.66))])
def caiu2_():                                                                   # a parede inteira cai em cima dele, e a janela passa certinho em volta
    k = lambda t: math.cos(math.pi * k01(t, 23.62, 23.84) ** 1.7); p = V(PAI, 540, 1840, 1.2, lambda t: P(be=16, bd=16, expr="riso" if t < T(23.80) else "surpreso", olhar=(0, 0), pulo=20 * max(0, 1 - abs(t - T(23.88)) * 16)), sem=2.0, anda=False)
    def f(cr, t, d):
        QUI(cr, t, d); q = k(t); janela_vazada75(cr, 540, 1590, 860, 900, q); p.desenhar(cr, t, d); capacete75(cr, p, t, d)
        if t > T(23.82): [fumaca(x, 1780, T(23.83), .6, 190, "#EADCCB", 10, 110)(cr, t, d) for x in (170, 910)]; t > T(23.97) and [(ellipse(cr, 540 + a, 1108 + b, r, r * .6, hexc("#C9B6A4"), stroke=False, alfa=.6)) for a, b, r in ((-86, 30, 26), (80, -40, 22), (60, 70, 20))]
    return plano(None, [f], cam=(540, 1160, 1.0), livre=True)


@pl(24.21, "cochicho:-29@24.25~0.25", "linha_puxao:-26@24.52~0.15", "faisca:-29@24.60~0.15", cortes=[(24.48, (330, 1130, 2.0))])
def tres_():                                                                    # terceira: amarrada, escorada, com fita; ele sai na ponta do pe pra ela nao cair; a corda arrebenta fio por fio
    p = V(PAI, lambda t, d: 800 + 160 * k01(t, 24.21, 24.6), 1760, 1.12, lambda t: P(**alc_boca(PAI, 1.12), be=30, expr="medo", olhar=(-.9, 0)), sem=2.0, cad=1.2)
    def f(cr, t, d):
        QUI(cr, t, d); u = k01(t, 24.52, 24.72); parede75(cr, 220, 1590, 4, 10, 1, 124, 64, TIJ, .5); placa75(cr, 470, 1250, "3ª", 1.0, .02)
        for y in (1040, 1400): [linha(cr, [(206, y), (730, y + 10)], c, w) for c, w in ((B.LINHA, 34), (hexc("#E8C98A"), 18))]; [linha(cr, [(230 + i * 60, y - 8), (250 + i * 60, y + 16)], hexc("#B98E52"), 6) for i in range(8)]
        [linha(cr, [(a, 1620), (b, 1130)], c, w) for a, b in ((60, 240), (890, 716)) for c, w in ((B.LINHA, 46), (hexc("#C98A4E"), 26))]; [(cr.save(), cr.translate(x, y), cr.rotate(r), rrect(cr, -90, -20, 180, 40, 4, hexc("#BFD9F2"), lw=7, alfa=.9), cr.restore()) for x, y, r in ((590, 1080, .7), (590, 1080, -.7), (340, 1480, .5))]
        if t > T(24.48): x, y = 262, 1044; circ(cr, x, y, 34, hexc("#E8C98A"), lw=11); [linha(cr, [(x, y), (x + (70 + 60 * u) * math.cos(q), y + (70 + 60 * u) * sen(q))], hexc("#B98E52"), 9) for q in (-2.3, -1.6, -.9, 2.2, .8)[:1 + int(u * 5)]]; riscos(x, y, T(24.56), .2, 9, 60, 130, (1, 1, 1), 9)(cr, t, d)
        p.desenhar(cr, t, d); capacete75(cr, p, t, d); dedo_boca(cr, PAI, p, t, d)
    return plano(None, [f], cam=(540, 1130, 1.0), livre=True)


@pl(24.74, "ov_sopro:-26@24.80~0.4", "campainha:-31@25.12~0.15", cortes=[(25.10, (760, 1440, 1.72))])
def caiu3_():                                                                   # do outro lado, o carro quietinho; a sombra da parede cresce em cima dele
    def f(cr, t, d):
        u = k01(t, 24.76, 25.36); QUI(cr, t, d); carro_garagem75(cr, 560, 1690, 1.62, t); cr.save(); cr.new_path(); cr.move_to(-300, 962); cr.line_to(142 + 1100 * u, 962); cr.line_to(300 + 1100 * u, 2400); cr.line_to(-300, 2400); cr.close_path(); cr.set_source_rgba(.14, .08, .30, .50); cr.fill(); cr.restore(); int(t * 14) % 2 == 0 and t > T(25.0) and clarao(884, 1530, 210, .9)(cr, t, d); t > T(25.1) and [linha(cr, [(950 + 20 * i, 1470 + 50 * i), (1030 + 24 * i, 1440 + 56 * i)], (1, 1, 1), 12) for i in range(3)]
        _deitando(cr, -30, 1700, .02 + .98 * u ** 1.6, lambda cr: parede75(cr, -80, 1700, 1, 14, 1, 130, 66, TIJ, 0))
    return plano(None, [f], cam=(540, 1230, 1.0), livre=True)


@pl(25.38, "impacto:-19@25.39~0.5", "cano_quebra:-25@25.40~0.4", "despertador:-29@25.55~0.6", cortes=[(25.70, (600, 1080, 1.30))])
def carro_():                                                                   # amassou; o alarme toca; ele poe a mao na cabeca
    p = V(PAI, 800, 1560, 1.10, lambda t: P(**duas_(PAI, 1.10, -130, -790, 130, -790, (False, False)), expr="medo", olhar=(-.4, .8), pulo=16 * abs(sen(t * 14))), sem=2.0, anda=False)
    def f(cr, t, d):
        QUI(cr, t, d); t > T(25.5) and (p.desenhar(cr, t, d), capacete75(cr, p, t, d)); amassado75(cr, 480, 1720, 1.62, k01(t, 25.36, 25.44), t); [fumaca(x, 1690, T(25.40), .5, 190, "#EADCCB", 10, 100)(cr, t, d) for x in (110, 870)]; on = int(t * 9) % 2 == 0; on and [clarao(x, 1610, 170, .9, (1, .7, .3))(cr, t, d) for x in (170, 830)]; on and [linha(cr, [(480 + 420 * math.cos(q), 1420 + 330 * sen(q)), (480 + 500 * math.cos(q), 1420 + 400 * sen(q))], (1, .95, .6), 14) for q in (-2.8, -2.45, -2.1, -1.75)]
    return plano(None, [f], cam=(520, 1230, 1.0), livre=True)


# ==================================================================== 7. Ele sentou no entulho, e falou: "Eu nao mando nem em tijolo."
@pl(26.11, "puf_penas:-26@26.42~0.3", "pedras_caem:-29@26.44~0.3", "suspiro:-27@26.9~0.4", "encaixe:-29@26.60", cortes=[(26.80, (540, 1080, 1.70)), (27.20, (540, 1190, 1.22))])
def sentou_():                                                                  # fim de tarde; senta no monte de tijolo quebrado, o capacete escorrega no olho
    ag = lambda t: 80 * ek(t, 26.26, 26.42); p = V(PAI, 540, 1730, 1.18, lambda t: P(**maos_(PAI, 1.18, 60, -330, agacha=ag(t)) if t > T(26.42) else dict(be=20, bd=20), agacha=ag(t) + 14 * max(0, 1 - abs(t - T(26.46)) * 14), expr="triste", olhar=(0, .7), curva=6), sem=2.0, anda=False); dy = lambda t: 0 if t < T(26.56) else -62 * ek(t, 26.56, 26.64) + (62 * ek(t, 26.96, 27.12) if t > T(26.9) else 0)
    def f(cr, t, d): QUP(cr, t, d); entulho75(cr, 540, 1700, 1.25, t); p.desenhar(cr, t, d); cr.save(); cr.translate(0, ag(t) * 1.18); capacete75(cr, p, t, d, LARANJA, dy(t)); cr.restore(); [fumaca(x, 1560, T(26.43), .55, 150, "#EADCCB", 9, 80)(cr, t, d) for x in (330, 750)]; [ellipse(cr, 300 + 500 * sorte(i), 700 + 800 * ((t * .16 + sorte(i, 2)) % 1), 7, 7, (1, .95, .85), stroke=False, alfa=.7) for i in range(16)]
    return plano(None, [f], cam=(540, 1130, 1.0), livre=True)


@pl(27.59, "encaixe:-29@27.62", "papel_amassa" if False else "pedras_caem:-32@27.7~0.2", cortes=[(27.94, C0)])
def fala2_():                                                                   # pega um tijolo e olha pra ele, olho no olho
    p = V(PAI, 440, 2000, 1.8, lambda t: P(**uma_(PAI, 1.8, 330, -790, 1), be=20, expr="triste", olhar=(.9, .1)), sem=2.0, anda=False); bg = lambda cr, t, d: (ceu_(cr, "#F28E6A", "#FFE0A0", 1700), circ(cr, 860, 1180, 210, hexc("#FFD45A"), stroke=False), [rrect(cr, -290 + i * 196, 1500 - 200 * sorte(i, 2), 170, 700, 4, hexc(("#C9786A", "#B96A7E")[i % 2]), lw=9) for i in range(8)])
    def f(cr, t, d):
        cen(bg, LN, .74)(cr, t, d)
        if t < T(27.94) - 1e-3: p.desenhar(cr, t, d); hx_, hy = mao(cr, 1); capacete75(cr, p, t, d); tijolo75(cr, hx_ + 20, hy - 96, 1.35, .10 * sen(t * 10)); circ(cr, hx_, hy, 54, PAI["pele"], lw=11); return
        raios("#F0835E", "#FFC08A", 540, 900, .5)(cr, t, d); z = 1 + .03 * sen(t * 9); tijolo75(cr, 540, 860, 3.6 * z, .06 * sen(t * 11), TIJ, 7); braco_entra(cr, -120, 1700, 190, 960, PAI["camisa"], PAI["pele"], 150); braco_entra(cr, 1200, 1700, 900, 960, PAI["camisa"], PAI["pele"], 150)
    return plano(None, [f], cam=C0, livre=True)


@pl(28.31, "ov_buzz:-30@28.92~0.15", "saco_arrasta:-28@28.98~0.2", "impacto:-22@29.32~0.3", "gato" if False else "grito_abafado:-27@29.36~0.3", cortes=[(28.88, (626, 1190, 1.42)), (29.18, (500, 1410, 1.45))])
def tijolo_():                                                                  # manda o tijolo ficar; o tijolo escorrega, vira as costas e cai no pe dele
    p = V(PAI, 540, 1730, 1.18, lambda t: P(**duas_(PAI, 1.18, -215, -350 - 130 * abs(sen(t * 8)), 215, -350 - 130 * abs(sen(t * 8)), agacha=80), agacha=80, expr="triste", olhar=(0, 0), fala=1.0, cab=5 * sen(t * 8)) if t < T(28.88) else P(**apt_(66, 1, be=20, ae=-40), agacha=80, expr="bravo", olhar=(.8, .5), fala=1.0) if t < T(29.18) else P(**duas_(PAI, 1.18, -120, -760, 120, -760, (False, False), agacha=80), agacha=80, expr="medo"), sem=2.0, anda=False)
    def f(cr, t, d):
        QUP(cr, t, d); entulho75(cr, 540, 1700, 1.25, t); u = k01(t, 29.18, 29.32) ** 2; k = k01(t, 28.92, 29.16)
        if t < T(28.88): p.desenhar(cr, t, d)
        else: p.desenhar(cr, t, d); (tijolo75(cr, 800 + 70 * k, 1440 + 10 * k, .95, .25 * k) if t < T(29.18) else tijolo75(cr, 470 - 30 * (1 - u), 1200 + 470 * u, .95, 2.4 * u))
        cr.save(); cr.translate(0, 80 * 1.18); capacete75(cr, p, t, d); cr.restore(); t > T(29.32) and (riscos(470, 1650, T(29.32), .25, 12, 90, 190, (1, .9, .5), 11)(cr, t, d), estrelas_tonto(lambda t, d: (470, 1540), T(29.36), r=80)(cr, t, d)); T(28.9) < t < T(29.18) and [linha(cr, [(910 + 26 * i, 1390 + 30 * i), (960 + 26 * i, 1370 + 30 * i)], (1, 1, 1), 10) for i in range(3)]
    return plano(None, [f], cam=(540, 1130, 1.18), livre=True)


# ==================================================================== 8. De madrugada, eu ouvi um barulho la fora. Toc. Toc. Toc.
NP = dict(N, camisa=hexc("#7CC4F2"), cor2=hexc("#FFFFFF"), estampa="listras_v", corrente=False, calca=hexc("#5E9FD8"), sapato=hexc("#8E7CC9"))            # o Nino de pijama


def luar_(q, a=.34):
    """a pessoa na luz da lua: a mesma cor, puxada pro azul."""
    def f(cr, t, d): cr.push_group(); (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d); g = cr.pop_group(); cr.set_source(g); cr.paint(); cr.set_source_rgba(.07, .09, .36, a); cr.mask(g)
    return f


def solta_(cr, txt, x, y, tam, cor, k, rot=0.0, t=0.0):
    """palavra que pula na tela (k = 0..1 do pulo)."""
    if k > .02: cr.save(); cr.translate(x, y); cr.scale(k, k); letras75(cr, txt, 0, 0, tam, cor, t, rot=rot); cr.restore()


CASN = cen(lambda cr, t, d: casa75(cr, t, d, 0, 1.0, vo_k=.95), LN, .74)


@pl(29.85, "noite_grilos:-30@29.87~0.9", "linha_puxao:-31@30.0~0.2", "plic:-26@30.62", clima="noite")
def madrugada_():                                                               # a casa dormindo... e uma corda de lencol pendurada na janela da vo; tres da manha
    def f(cr, t, d):
        if t < T(30.35) - 1e-3: CASN(cr, t, d); corda_lencol75(cr, 540, 772, 790, .13 * sen(t * 8)); gato_muro(1544, 620, 120, 1, 1.25, "#6A5C9E")(cr, t, d); return
        raios("#1B2154", "#303B8A", 540, 900, .5)(cr, t, d); rrect(cr, -50, 1160, 1180, 900, 20, hexc("#7A5A8E"), lw=15); rrect(cr, 60, 1300, 960, 300, 14, hexc("#8E6CA4"), lw=11); circ(cr, 540, 1450, 34, hexc("#F7C948"), lw=11); v = t > T(30.62); clarao(540, 960, 520, .35, (1, .5, .35))(cr, t, d); despertador75(cr, 540, 1000, 1.25 + (.10 * max(0, 1 - (t - T(30.62)) * 6) if v else 0), "03:00" if v else "02:59", .07 * sen(t * 62) if v else 0); v and riscos(540, 990, T(30.62), .24, 16, 470, 640, (1, .75, .6), 17)(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (540, 985, 1.0) if t < T(30.35) - 1e-3 else C0, livre=True)


@pl(30.86, "ov_buzz:-34@30.9~0.1", "relogio_tique:-31@31.05~0.3", "copo" if False else "encaixe:-28@31.40", "encaixe:-29@31.62", clima="noite")
def ouvi_():                                                                    # abre o olho na cama; a agua do copo treme em aneis
    n = V(NP, 540, 1760, 1.4, lambda t: P(expr="cansado" if t < T(31.02) else "surpreso", olhar=(0, .2) if t < T(31.02) else (.9 * sen((t - T(31.02)) * 17), -.1), pulo=34 * max(0, 1 - abs(t - T(31.06)) * 16)), sem=1.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(31.37) - 1e-3: cen(quarto75, "#39407A", .74)(cr, t, d); cama75(cr, 540, 1130, 1.0); n.desenhar(cr, t, d); coberta75(cr, 540, 1290, 1.0, "#E2553F", 2.2 * sen(t * 9)); [circ(cr, x, 1278 - 14 * k01(t, 31.02, 31.08), 36, NP["pele"], lw=10) for x in (390, 690)]; return
        raios("#232C72", "#3E4CAA", 540, 900, .34)(cr, t, d); rrect(cr, -50, 1250, 1180, 900, 20, hexc("#7A5A8E"), lw=15); circ(cr, 540, 1500, 34, hexc("#F7C948"), lw=11); q = t - T(31.40); cr.save(); cr.translate(3 * sen(t * 60) * max(0, 1 - (q % .22) * 6), 0); copo75(cr, 540, 1262, 1.55, t, max(.01, q)); cr.restore()
    return plano(None, [f], cam=C0, livre=True)


@pl(31.77, "janela_fecha:-32@31.80~0.12", "noite_grilos:-31@31.9~0.6", "vento:-34@32.1~0.4", clima="noite")
def fora_():                                                                    # olha pela janela; no quintal, uma luz se mexe atras do muro que ninguem levantou
    n = V(NP, 0, lambda t, d: 340 + 460 * (1 - ek(t, 31.78, 31.92)), 1.5, lambda t: P(expr="surpreso", olhar=(-.95, .3) if t < T(31.94) else (.95, .4)), sem=1.0, anda=False, sombra=False)
    def quem(cr): t = B.K.get("t75", 0); n.desenhar(cr, t, 1)
    def f(cr, t, d):
        B.K["t75"] = t
        if t < T(32.10) - 1e-3: janela_fora75(cr, t, d, luar_(lambda cr, t_, d_: n.desenhar(cr, t, d)).__get__(None) if False else (lambda cr: luar_(n)(cr, t, d))); [circ(cr, q, 1192, 44, mix(NP["pele"], hexc("#1A2050"), .3), lw=11) for q in (330, 750)]; return
        QUN(cr, t, d); x = 810 + 190 * sen(t * 10); clarao(x, 1210, 420, .95)(cr, t, d); [tijolo75(cr, 610 + 120 * i, 1330 - 520 * math.sin(3.14 * u), .52, 7 * u + i, "#D9705A") for i in range(4) for u in [(t * 2.4 + i * .27) % 1]]; parede75(cr, 560, 1590, 4, 6, 1, 124, 64, "#9A5468", 0, None, 7, "#8A7A98"); [linha(cr, [(x + 130 * math.cos(q), 1190 + 130 * sen(q)), (x + 330 * math.cos(q), 1190 + 330 * sen(q))], (1, .96, .7), 12) for q0_ in (-2.5, -2.0, -1.57, -1.1, -.6) for q in [q0_ + .16 * sen(t * 14)]]
    return plano(None, [f], cam=lambda t, d: C0 if t < T(32.10) - 1e-3 else (640, 1150, 1.15), livre=True)


@pl(32.49, "encaixe:-20@32.56", clima="noite")
def toc1_():                                                                    # TOC: um cabo de colher bate num tijolo; so se ve o braco no escuro
    def f(cr, t, d):
        raios("#1B2154", "#303B8A", 540, 1000, .34)(cr, t, d); u = max(0, 1 - abs(t - T(32.56)) * 9) if t < T(32.56) else max(0, 1 - (t - T(32.56)) * 3.2); tijolo75(cr, 470, 1130 + 12 * u, 3.1, -.02); y = 900 - 190 * (1 - u); cr.save(); cr.translate(660, y); cr.rotate(3.14 + .35); colher75(cr, 0, 0, 2.3, 0, False, "#6A4A6E"); cr.restore(); braco_entra(cr, 1250, 900, 700, y - 60, hexc("#3A2F6E"), hexc("#4A3F86"), 150); t > T(32.55) and (riscos(640, 960, T(32.56), .25, 12, 90, 240, (1, .95, .6), 13)(cr, t, d)); solta_(cr, "TOC", 420, 440, 300, (1, .88, .35), pop_(t, T(32.56)), -.10, t)
    return plano(None, [f], cam=C0, livre=True)


@pl(33.01, "encaixe:-19@33.08", "vento:-33@33.02~0.4", clima="noite")
def toc2_():                                                                    # TOC: a sombra gigante no muro, de cabelo enrolado e colher levantada
    v = V(VO, 440, 1990, 1.9, lambda t: P(be=20, bd=174 - 26 * ek(t, 33.03, 33.09) + 16 * ek(t, 33.16, 33.4), ad=4, expr="feliz"), sem=2.0, anda=False, sombra=False)
    def fig(cr, t, d): v.desenhar(cr, t, d); x, y = mao(cr, 1); colher75(cr, x, y, 1.6, .5 - .9 * ek(t, 33.03, 33.09) + .5 * ek(t, 33.16, 33.4), False); parede75(cr, 742, 1700, 3, 9, .52 + .16 * ek(t, 33.05, 33.12) + .16 * ek(t, 33.30, 33.38), 124, 78, TIJ, 0, None, 7)
    def f(cr, t, d): cen(lambda cr, t, d: (rrect(cr, -320, -320, 1740, 2700, 0, hexc("#5A4C96"), stroke=False), [rrect(cr, -260 + 250 * i + 100 * (j % 2), 60 + j * 190, 130, 44, 8, hexc("#4E4088"), stroke=False) for j in range(11) for i in range(7)]), "#3A2F6E", .74)(cr, t, d); z = 1 + .035 * sen(t * 13); ellipse(cr, 560, 960, 560 * z, 800 * z, hexc("#C9B2F0"), stroke=False, alfa=.9); ellipse(cr, 560, 960, 500 * z, 740 * z, hexc("#E4D6FA"), stroke=False, alfa=.9); silhueta(fig, "#241A52")(cr, t, d); x, y = v.cabeca(t, d)[:2]; circ(cr, x, y - 150, 44, (1, .97, .75), stroke=False); clarao(x, y - 150, 230, .8)(cr, t, d); solta_(cr, "TOC", 300, 360, 240, (1, .88, .35), pop_(t, T(33.08)), -.12, t)
    return plano(None, [f], cam=C0, livre=True)


@pl(33.53, "encaixe:-22@33.60", "chinelo:-29@33.75~0.2", clima="noite")
def toc3_():                                                                    # TOC: ele atras do lencol, de chinelo na mao, tremendo
    n = V(NP, lambda t, d: 700 + 5 * sen(t * 47), 1740, 1.42, lambda t: P(**apt_(122, 1), expr="medo", olhar=(.9, 0)), sem=1.0, anda=False)
    def f(cr, t, d):
        QUN(cr, t, d); linha(cr, [(-100, 560), (1200, 590)], (.9, .92, 1), 10); luar_(n, .20)(cr, t, d); x, y = mao(cr, 1); cr.save(); cr.translate(x, y - 20); cr.rotate(.25 + .05 * sen(t * 40)); rrect(cr, -46, -190, 92, 220, 44, hexc("#E2553F"), lw=12); [linha(cr, [(q * 34, -70), (0, -130)], (1, .95, .8), 14) for q in (-1, 1)]; cr.restore(); circ(cr, x, y, 46, NP["pele"], lw=11); lencol75(cr, 60, 575, 520, 1010, t, "#C9D2F4"); solta_(cr, "TOC", 860, 520, 150, (1, .88, .35), pop_(t, T(33.60)), .10, t)
    return plano(None, [f], cam=(560, 1060, 1.06), livre=True)


# ==================================================================== 9. Era a minha vo, de lanterna na cabeca, levantando a parede dele. Escondida
def vo_lamp(cr, v, t, d, liga=1.0): v.desenhar(cr, t, d); return lanterna75(cr, v, t, d, liga)


@pl(34.03, "ov_liga:-25@34.05~0.2", "brilho:-29@34.44", "risadinha:-31@34.6~0.3", clima="noite", cortes=[(34.70, (540, 1060, 1.52))])
def era_():                                                                     # a luz vem na cara de quem olha; ela vira a luz pra cima: e a vo, de colher de pedreiro na mao
    v = V(VO, 540, 1770, 1.24, lambda t: P(**uma_(VO, 1.24, 262, -700, 1), be=34, ae=-96, expr="riso", olhar=(0, 0), cab=4 * sen(t * 8)), sem=2.0, anda=False)
    def f(cr, t, d):
        QUN(cr, t, d)
        if t < T(34.40) - 1e-3: silhueta(v, "#1A1446")(cr, t, d); k = 1 + .08 * sen(t * 30); clarao(540, 900, 980 * k, 1.0)(cr, t, d); [linha(cr, [(540 + 200 * math.cos(q + t * 1.3), 900 + 200 * sen(q + t * 1.3)), (540 + 900 * math.cos(q + t * 1.3), 900 + 900 * sen(q + t * 1.3))], (1, .97, .8), 26) for q in [i * .628 for i in range(10)]]; circ(cr, 540, 900, 170 * k, (1, 1, .95), stroke=False); return
        parede75(cr, 640, 1590, 4, 8, 1, 124, 64, "#C96A5A", 0, None, 7, "#B9AEC0"); vo_lamp(cr, v, t, d); x, y = mao(cr, 1); colher75(cr, x, y, .95, .25, True); circ(cr, x, y, 40, VO["pele"], lw=10)
    return plano(None, [f], cam=(540, 1130, 1.0), livre=True)


@pl(35.19, "ov_interruptor:-24@35.28", "ov_interruptor:-24@35.60", "ov_liga:-28@35.89~0.2", clima="noite", cortes=[(35.88, C0)])
def lanterna_():                                                                # a lanterna: apaga, acende; o facho bate na cara dele, e o chinelo cai
    v = V(VO, 540, 2330, 2.25, lambda t: P(**uma_(VO, 2.25, 330, -1430, 1), be=20, expr="feliz", olhar=(0, -.9) if t < T(35.62) else (0, 0)), sem=2.0, anda=False); n = V(NP, 580, 1830, 1.6, lambda t: P(**uma_(NP, 1.6, -150, -800, -1), bd=70, ad=20, expr="surpreso", olhar=(-.5, -.3), cab=-4), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(35.88) - 1e-3: on = 0 if T(35.28) < t < T(35.60) else 1; raios("#28286F", "#4444A8", 540, 760, .5)(cr, t, d) if on else chapado("#141842")(cr, t, d); (v.desenhar(cr, t, d) if on else luar_(v, .55)(cr, t, d)); lanterna75(cr, v, t, d, on); dedo_(cr, VO, 1, 2.0, -2.5); on and [linha(cr, [(540 + 190 * math.cos(q), 770 + 190 * sen(q)), (540 + 330 * math.cos(q), 770 + 330 * sen(q))], (1, .95, .6), 17) for q in (-2.7, -2.15, -1.57, -1.0, -.45)]; return
        QUN(cr, t, d); n.desenhar(cr, t, d); facho75(cr, -120, 420, .52 + .05 * sen(t * 17), 1500, .30, .85); q = t - T(35.9); cr.save(); cr.translate(850, 1200 + 900 * q * q); cr.rotate(3 * q); rrect(cr, -46, -110, 92, 220, 44, hexc("#E2553F"), lw=12); [linha(cr, [(z * 34, 0), (0, -60)], (1, .95, .8), 14) for z in (-1, 1)]; cr.restore()
    return plano(None, [f], cam=C0, livre=True)


@pl(36.58, "encaixe:-27@36.72", "encaixe:-26@36.90", "encaixe:-25@37.08", "papel_amassa:-31@37.26~0.2", "ronco:-28@37.62~0.5", clima="noite")
def levantando_():                                                              # os tijolos voam pra parede com a colher dela de maestro; a planta dele pregada do lado; e ele roncando abracado no capacete
    v = V(VO, 260, 1740, 1.12, lambda t: P(**apt_(118 + 26 * sen(t * 17), 1), expr="feliz", olhar=(.9, -.2)), sem=2.0, anda=False); w = V(VO, 300, 1960, 1.6, lambda t: P(**uma_(VO, 1.6, 330, -760, 1), be=20, expr="feliz", olhar=(.9, -.1), cab=3 * sen(t * 9)), sem=2.0, anda=False); p = V(PIJ, 540, 1880, 1.28, lambda t: P(expr="sono", cab=8 + 3 * sen(t * 6)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(37.22) - 1e-3:
            QUN(cr, t, d); u = .30 + .62 * k01(t, 36.60, 37.2); x, y = parede75(cr, 520, 1590, 4, 11, u, 124, 64, "#D9705A", 0, None, 7, "#C9BED0")[:2]
            for i in range(6): z = ((t - T(36.6)) * 2.6 + i / 6) % 1; tijolo75(cr, 40 + (x - 40) * z, 1500 + (y - 1500) * z - 560 * z * (1 - z) * 2, .70, 6 * z + i)
            vo_lamp(cr, v, t, d); a, b = mao(cr, 1); colher75(cr, a, b, .85, .35 + .3 * sen(t * 17), True); facho75(cr, *[q for q in (v.cabeca(t, d)[0] + 40, v.cabeca(t, d)[1] - 96)], .12, 900, .24, .42)
        elif t < T(37.58) - 1e-3: QUN(cr, t, d); parede75(cr, 420, 2000, 6, 20, 1, 150, 78, "#D9705A", 0, None, 8, "#C9BED0"); planta_mini75(cr, 800, 900, 1.35, .04 + .07 * sen(t * 13)); vo_lamp(cr, w, t, d); a, b = mao(cr, 1); dedo_(cr, VO, 1, 1.5, -.25); facho75(cr, 330, 860, .05 + .10 * sen(t * 11), 1000, .30, .5)
        else: cen(quarto75, "#39407A", .74)(cr, t, d); cama75(cr, 540, 1120, 1.12); p.desenhar(cr, t, d); coberta75(cr, 540, 1322 + 14 * sen(t * 7), 1.1, "#3FA796", 2.2 * sen(t * 7)); capa_xy75(cr, 760, 1250, 1.0, LARANJA, .30 + .03 * sen(t * 6)); [circ(cr, *q, 42, PIJ["pele"], lw=11) for q in ((640, 1290), (870, 1330))]; [letras75(cr, "Z", 640 + 90 * i + 26 * sen(t * 6 + i), 800 - 130 * i - 90 * ((t * 1.8) % 1), 100 + 40 * i, (.75, .85, 1), t) for i in range(3)]
    return plano(None, [f], cam=lambda t, d: (540, 1130, 1.0) if t < T(37.22) - 1e-3 else C0, livre=True)


@pl(38.17, "ov_interruptor:-23@38.18", "noite_grilos:-31@38.2~0.7", "ov_interruptor:-26@38.55", clima="noite")
def escondida_():                                                               # apaga: so os quatro olhos; acende baixinho: dedo na boca
    v = V(VO, 500, 2140, 1.9, lambda t: P(**alc_boca(VO, 1.9), be=20, expr="feliz", olhar=(.9 * sen(t * 11), 0)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(38.55) - 1e-3: escuro75(cr, t, d, ((330, 800, 1.7), (760, 1010, 1.45)), 1.0, (sen((t - T(38.17)) * 18), 0)); vagalumes75(cr, t, 14, 300, 1700); return
        raios("#1C2259", "#343E94", 500, 760, .34)(cr, t, d); v.desenhar(cr, t, d); lanterna75(cr, v, t, d, .5); dedo_boca(cr, VO, v, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 10. Eu falei: "Vo, mas assim quem manda e a senhora."
def par_noite(cr, t, d, k=1.0): QUN(cr, t, d); parede75(cr, 330, 1580, 4, 12, k, 124, 64, "#D9705A", 0, None, 7, "#C9BED0")


@pl(38.96, "suspiro:-32@39.05~0.3", "letra_plin:-31@39.36", clima="noite", cortes=[(39.40, (760, 1240, 1.75))])
def falei_():                                                                   # ele olha pra parede, olha pra vo, faz as contas e levanta o dedo
    v = V(VO, 300, 1740, 1.14, lambda t: P(**uma_(VO, 1.14, 226, -520 + 40 * sen(t * 13), 1), be=30, ae=-90, expr="feliz", olhar=(.9, .2)), sem=2.0, anda=False); n = V(NP, 790, 1740, 1.12, lambda t: P(be=20, bd=20, expr="pensativo", olhar=(-.9, -.5)) if t < T(39.40) else P(**uma_(NP, 1.12, 186, -520, 1), be=20, expr="surpreso", olhar=(-.8, -.1)), sem=1.0, anda=False)
    def f(cr, t, d): par_noite(cr, t, d); vo_lamp(cr, v, t, d); a, b = mao(cr, 1); colher75(cr, a, b, .8, .4, True); facho75(cr, 330, 960, .22, 900, .26, .40); n.desenhar(cr, t, d); t > T(39.40) and dedo_(cr, NP, 1, .95)
    return plano(None, [f], cam=(545, 1140, 1.0), livre=True)


@pl(39.78, "pop:-31@40.30", clima="noite", cortes=[(40.28, (540, 960, 1.0))])
def vo_mas_():                                                                  # "Vo, mas assim..."; ela so levanta a sobrancelha, com a colher pingando
    n = V(NP, 540, 1870, 1.8, lambda t: P(**duas_(NP, 1.8, -260, -500 - 60 * abs(sen(t * 9)), 260, -500 - 60 * abs(sen(t * 9 + .8)), (False, False)), expr="surpreso", olhar=(-.6, -.4), fala=1.0, cab=5 * sen(t * 7)), sem=1.0, anda=False); v = V(VO, 400, 2160, 1.85, lambda t: P(**uma_(VO, 1.85, 350, -760, 1), be=30, ae=-92, expr="feliz" if t < T(40.5) else "riso", olhar=(.7, .3), cab=5 * ek(t, 40.3, 40.45)), sem=2.0, anda=False)
    def f(cr, t, d):
        QUN(cr, t, d) if t < T(40.28) - 1e-3 else raios("#352E88", "#5049B8", 540, 900, .34)(cr, t, d)
        if t < T(40.28) - 1e-3: n.desenhar(cr, t, d)
        else: vo_lamp(cr, v, t, d); a, b = mao(cr, 1); colher75(cr, a, b, 1.35, .3, True); circ(cr, a, b, 62, VO["pele"], lw=12); q = (t * 2.2) % 1; ellipse(cr, a + 60, b - 130 + 500 * q * q, 13, 20, hexc(MASSA), lw=7)
    return plano(None, [f], cam=C0, livre=True)


@pl(40.74, "magia_sobe:-26@40.78~0.4", "plic:-28@41.12", "plic:-28@41.22", "plic:-28@41.32", "brilho:-28@41.46", clima="noite", cortes=[(41.02, (540, 1290, 1.0)), (41.56, (540, 1290, 1.24))])
def quem_manda_():                                                              # a mao lilas acende na parede nova, e os tijolos soltos fazem fila e se curvam pra ela
    v = V(VO, 540, 1720, 1.16, lambda t: P(**dict(CINTURA, expr="riso", olhar=(0, 0), pulo=10 * abs(sen(t * 8)))), sem=2.0, anda=False)
    def f(cr, t, d):
        par_noite(cr, t, d) if t < T(41.02) - 1e-3 else (QUN(cr, t, d), parede75(cr, 290, 1580, 4, 14, 1, 126, 66, "#D9705A", 0, None, 7, "#C9BED0")); mao75(cr, 540, 830 if t >= T(41.02) - 1e-3 else 1130, .95 if t >= T(41.02) - 1e-3 else 1.25, LILAS, 0, True, ek(t, 40.78, 40.95), 1, t)
        if t >= T(41.02) - 1e-3:
            vo_lamp(cr, v, t, d, .6)
            for l in (-1, 1):
                for i in range(3): u = ek(t, 41.06 + .08 * i, 41.20 + .08 * i); x = 540 + l * (225 + 122 * i); cur = .55 * ek(t, 41.36, 41.50); cr.save(); cr.translate(x + l * 500 * (1 - u), 1740 + 36 * i * 0 - 60 * abs(math.sin(3.14 * u)) * (u < 1)); cr.rotate(-l * cur); [linha(cr, [(z, -20), (z, 24)], B.LINHA, 15) for z in (-26, 26)]; cr.translate(0, -100); cr.rotate(1.57); tijolo75(cr, 0, 0, .80); cr.restore()
    return plano(None, [f], cam=(540, 1140, 1.42), livre=True)


# ==================================================================== 11. Ela me deu o ultimo tijolo. "Entao poe voce."
@pl(42.13, "sopro_velas:-32@42.2~0.2", "brilho:-29@42.80", "pop:-30@43.42", clima="noite")
def ultimo_():                                                                  # ela sopra a poeira do ultimo tijolo e entrega; as duas maos; a cara dele
    v = V(VO, 320, 1740, 1.14, lambda t: P(**duas_(VO, 1.14, 120, -470 - 60 * (1 - ek(t, 42.42, 42.56)), 210, -470 - 60 * (1 - ek(t, 42.42, 42.56))), expr="feliz", olhar=(.9, .3)), sem=2.0, anda=False); n = V(NP, 800, 1740, 1.12, lambda t: P(be=26, bd=26, expr="surpreso", olhar=(-.9, .2)), sem=1.0, anda=False); m = V(NP, 540, 1800, 1.8, lambda t: P(**maos_(NP, 1.8, 165, -510), expr="feliz", olhar=(0, .9) if t < T(43.6) else (0, 0), pulo=16 * abs(sen(t * 9))), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(42.79) - 1e-3: par_noite(cr, t, d, .985); vo_lamp(cr, v, t, d); q = ek(t, 42.42, 42.56); x = 320 + 165 + 60 * q; tijolo75(cr, x, 1740 - 470 * 1 - 60 * (1 - q) - 40, .62, .04); t < T(42.42) and [circ(cr, x + 40 + 220 * ((t * 2 + i / 6) % 1), 1200 - 40 * i % 90 - 60 * ((t * 2 + i / 6) % 1), 9, (.95, .85, .8), stroke=False, alfa=.8) for i in range(6)]; [circ(cr, *mao(cr, l), 36, VO["pele"], lw=10) for l in (-1, 1)] if False else None; n.desenhar(cr, t, d); facho75(cr, 350, 960, .25, 900, .26, .38)
        elif t < T(43.38) - 1e-3:
            u = ek(t, 42.82, 43.12); raios("#352E88", "#5049B8", 540, 960, .34)(cr, t, d); clarao(540, 960, 620, .6)(cr, t, d); x = 400 + 170 * u; braco_entra(cr, -200, 1500, x - 210, 1010, VO["camisa"], VO["pele"], 170); braco_entra(cr, 1300, 1560, 1010 - 160 * u, 1040, NP["camisa"], NP["pele"], 150); tijolo75(cr, x + 40, 950, 2.5, .03 * sen(t * 6)); circ(cr, x - 190, 1000, 74, VO["pele"], lw=13); t > T(43.05) and circ(cr, 835, 1010, 66, NP["pele"], lw=13); pisca([(300, 640), (800, 700), (560, 560)], T(42.85), .4, 34, (1, 1, .8))(cr, t, d)
        else: raios("#352E88", "#5049B8", 540, 900, .34)(cr, t, d); m.desenhar(cr, t, d); tijolo75(cr, 540, 1296 - 16 * abs(sen(t * 9)), 1.12, .03 * sen(t * 7)); [circ(cr, *mao(cr, l), 56, NP["pele"], lw=12) for l in (-1, 1)]
    return plano(None, [f], cam=lambda t, d: (550, 1140, 1.0) if t < T(42.79) - 1e-3 else C0, livre=True)


@pl(43.83, "saco_arrasta:-27@44.32~0.2", "encaixe:-21@44.52", "magia_sobe:-26@44.54~0.35", clima="noite", cortes=[(44.29, C0)])
def poe_():                                                                     # "Entao poe voce."; ele empurra o tijolo no buraco, e a marca verde acende
    v = V(VO, 540, 2140, 1.8, lambda t: P(**uma_(VO, 1.8, 300, -640, 1), be=30, ae=-92, expr="riso", olhar=(.5, .3), fala=1.0, cab=5 * sen(t * 7)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(44.29) - 1e-3: raios("#352E88", "#5049B8", 540, 900, .34)(cr, t, d); vo_lamp(cr, v, t, d); return
        parede75(cr, -230, 2100, 6, 14, 1, 260, 150, "#D9705A", 0, None, 13, "#C9BED0"); u = ek(t, 44.32, 44.52); X_, Y_ = 540, 975; rrect(cr, X_ - 150, Y_ - 82, 300, 164, 8, hexc("#2A1E3E"), lw=14); s_ = 1.55 - .43 * u; cr.save(); cr.translate(X_ + 60 * (1 - u), Y_ + 40 * (1 - u)); cr.scale(s_, s_); rrect(cr, -124, -66, 248, 132, 12, hexc("#F29A6E"), lw=12); cr.restore()
        if t < T(44.54): braco_entra(cr, 1200, 1800, 700 - 60 * u, 1080 - 70 * u, NP["camisa"], NP["pele"], 170, dedos=False)
        else: raios_(T(44.54) if False else 44.54, "#A6F2B4", X_, Y_, .34, .7)(cr, t, d); mao75(cr, X_, Y_ - 8, .92, VERDE, .06, False, ek(t, 44.54, 44.66), 1, t, True); braco_entra(cr, 1300, 1900, 960, 1300, NP["camisa"], NP["pele"], 170)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 12. De manha, o quartinho tava de pe. O meu pai ate chorou
@pl(44.86, "passaros" if False else "canarinho:-31@44.9~0.5", "galo" if False else "papagaio:-60@44.9~0.05", "manha_rua:-32@44.9~0.8", clima="dia", cortes=[(45.28, (800, 1000, 2.1))])
def manha_():                                                                   # o sol sobe atras dos telhados, e o galo canta no muro
    return plano(None, [lambda cr, t, d: amanhecer75(cr, t, d, ek(t, 44.86, 45.5), ek(t, 45.05, 45.14) * (.6 + .4 * abs(sen(t * 14)))), lambda cr, t, d: t > T(45.05) and [linha(cr, [(930 + 40 * math.cos(q), 880 + 60 * sen(q)), (1010 + 60 * math.cos(q), 870 + 110 * sen(q))], (1, 1, 1), 11) for q in (-.7, 0, .7)]], cam=(560, 960, 1.0), livre=True)


@pl(45.70, "brilho:-27@45.80", "coro_anjo:-32@45.82~0.6", "vaso:-23@46.52~0.4", "vizinhos_oh:-31@46.7~0.4", cortes=[(46.27, (230, 1130, 1.65)), (46.65, (540, 1070, 1.12))])
def pronto_():                                                                  # o quartinho em pe; ele chega de pijama com o cafe, e a xicara cai
    p = V(PIJ, lambda t, d: -120 + 330 * k01(t, 45.70, 46.10), 1760, 1.10, lambda t: P(**uma_(PIJ, 1.10, 130, -470, 1), be=16, expr="cansado", olhar=(.5, .2)) if t < T(46.10) else P(**uma_(PIJ, 1.10, 130, -470, 1), be=16, expr="surpreso", olhar=(.95, -.4)) if t < T(46.65) else P(**duas_(PIJ, 1.10, -132, -640, 132, -640), expr="surpreso", olhar=(.95, -.4)), sem=2.0, cad=1.2)
    def f(cr, t, d): QUI(cr, t, d); quartinho75(cr, 660, 1580, .84, 0, t); pisca([(400, 760), (930, 860), (660, 640), (520, 1180)], T(45.75), .45, 34, (1, 1, 1))(cr, t, d); p.desenhar(cr, t, d); q = max(0, t - T(46.40)); x, y = 210 + 130, 1760 - 470; (xicara75(cr, (mao(cr, 1)[0] if q == 0 else x), (mao(cr, 1)[1] + 30 if q == 0 else y + 30 + 5200 * q * q), .8, 4 * q, "#4FA3E3", t, q == 0) if 5200 * q * q < 440 else [poly(cr, [(x + a * min(1, (q - .29) * 6), 1740 - 60 * max(0, 1 - abs(q - .36) * 12)), (x + a * min(1, (q - .29) * 6) + 26, 1722), (x + a * min(1, (q - .29) * 6) + 34, 1752)], hexc("#4FA3E3"), lw=8) for a in (-90, -40, 30, 80)]); q > .29 and ellipse(cr, x, 1760, 90, 16, hexc("#6A3A22"), lw=8)
    return plano(None, [f], cam=(540, 1090, 1.0), livre=True)


@pl(47.13, "respingo:-26@47.22~0.5", "choro_crianca:-32@47.25~0.4", "respingo:-27@48.02~0.4", cortes=[(47.98, (450, 1180, 1.35))])
def chorou_():                                                                  # chafariz dos dois olhos; o quartinho refletido no olho; ele abraca a parede
    p = V(PIJ, 540, 1760, 1.25, lambda t: P(**duas_(PIJ, 1.25, -90, -470, 90, -470), expr="choro", olhar=(0, -.2), pulo=10 * abs(sen(t * 13))), sem=2.0, anda=False); a = V(PIJ, 330, 1740, 1.12, lambda t: P(**duas_(PIJ, 1.12, -84, -650 + 20 * sen(t * 12), 214, -540), expr="choro", olhar=(.3, -.2), cab=3 * sen(t * 12)), sem=2.0, anda=False)
    def refl(cr, t): cr.save(); cr.scale(.27, .27); rrect(cr, -800, -900, 1600, 1800, 0, hexc("#BDE8FA"), stroke=False); rrect(cr, -800, 380, 1600, 700, 0, hexc("#8CC66E"), stroke=False); quartinho75(cr, 0, 470, .95, 0, t); cr.restore()
    ol = olhao(PAI, lambda t: (.08 * sen(t * 5), -.05), 1.0, .5, refl, .35)
    def f(cr, t, d):
        if t < T(47.55) - 1e-3: QUI(cr, t, d); quartinho75(cr, 700, 1580, .80, 0, t); p.desenhar(cr, t, d); x, y = p.cabeca(t, d)[:2]; fontes75(cr, x, y - 6, 1.05, t, .75 + .3 * k01(t, 47.15, 47.3)); return
        if t < T(47.98) - 1e-3: ol(cr, t - T(47.55) + .1, d); return
        QUI(cr, t, d); quartinho75(cr, 760, 1580, .88, 0, t); ellipse(cr, 330, 1764, 260 + 60 * k01(t, 48, 48.4), 34, hexc("#A9DCF8"), lw=10); a.desenhar(cr, t, d); x, y = a.cabeca(t, d)[:2]; [ellipse(cr, x + 16 + l * 46, y + 40 + 90 * ((t * 2.4 + i / 3 + (l > 0) * .2) % 1), 11, 17, hexc("#7CC4F2"), lw=6) for l in (-1, 1) for i in range(3)]
    return plano(None, [f], cam=lambda t, d: (540, 1120, 1.0) if t < T(47.55) - 1e-3 else C0, livre=True)


# ==================================================================== 13. Ele estufou o peito, parou na frente da porta, e falou: Abre.
PQ = dict(PIJ, extras=("peito75",)); REI = PIJ


def quarti_(cr, t, **k): quartinho75(cr, 600, 1560, 1.0, k.pop("abre", 0), t, **k)


def quartim_(cr, t, **k): quartinho75(cr, 640, 1560, .84, k.pop("abre", 0), t, **k)


def vizinhos_(cr, t, d, y=980, expr="surpreso", olhar=(0, .5), k=1.0):
    """as cabecas dos vizinhos por cima do muro."""
    for i, (L, x, s_) in enumerate(((LARA, 60, .84), (J, 222, .84), (ZE, 1046, .84))):
        h = 610 if L["adulto"] else 465; z = min(1, max(0, k * 1.6 - i * .3)); V(L, x, y + (h - 60) * s_ + 190 * (1 - z), s_, lambda t, i=i: P(expr=expr, olhar=olhar, pulo=5 * sen(t * 6 + i)), sem=2.0 + i, anda=False, sombra=False).desenhar(cr, t, d)


def quintal_viz(cr, t, d, **k):
    """o quintal, com os vizinhos olhando por cima do muro."""
    cr.save(); QUI(cr, t, d); cr.restore(); cr.save(); cr.rectangle(-320, 300, 1740, 655); cr.clip(); vizinhos_(cr, t, d, **k); cr.restore()


@pl(48.42, "linha_puxao:-28@48.70~0.35", "pop:-23@49.18", "assobio_mao:-31@49.20~0.15", "encaixe:-24@49.38", cortes=[(49.30, C0)])
def peito_():                                                                   # o peito enche, o botao do pijama salta e vai parar na testa do seu Jair, no muro
    p = V(PQ, 540, 1900, 1.6, lambda t: P(**dict(CINTURA, expr="feliz" if t < T(48.7) else "bravo", olhar=(0, 0), pulo=20 * ek(t, 48.69, 49.1), peito=2.6 * ek(t, 48.69, 49.1), cab=-5 * ek(t, 48.69, 49.1))), sem=2.0, anda=False); j = V(J, 540, 2030, 1.8, lambda t: P(be=20, bd=20, expr="surpreso" if t < T(49.38) else "tonto", olhar=(-.5, .2), cab=0 if t < T(49.38) else 10 * max(0, 1 - (t - T(49.38)) * 3)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        C75.PEITO[0] = ek(t, 48.69, 49.12) * (1 if t < T(49.18) else .9); C75.PEITO[1] = 1 if t < T(49.18) else 0
        if t < T(49.30) - 1e-3:
            QUI(cr, t, d); p.desenhar(cr, t, d); C75.PEITO[0] = 0.0
            if t > T(49.18): u = k01(t, 49.18, 49.30); x, y, r = 540 + 420 * u, 1130 - 520 * u, 24 + 50 * u; circ(cr, x, y, r, (1, 1, 1), lw=11); [circ(cr, x + l * r * .3, y, r * .13, B.LINHA, stroke=False) for l in (-1, 1)]; riscos(540, 1130, T(49.18), .2, 10, 60, 150, (1, 1, 1), 11)(cr, t, d)
            return
        C75.PEITO[0] = 0.0; ceu_(cr, "#7FCDF0", "#FDF5DC", 1500); nuvens(260, 4, 90, 1.5)(cr, t, d); [balanca75(cr, x, 1500, .06 * sen(t * 3.4 + x), lambda x=x, c=c: arvore(cr, x, 1500, 2.4, c)) for x, c in ((60, "#6DB56B"), (1040, "#5FA65E"))]; j.desenhar(cr, t, d); muro75(cr, 1190, 2300, "#CDB9E6"); [circ(cr, x, 1186, 52, J["pele"], lw=12) for x in (300, 780)]; q = t - T(49.38)
        if q < 0: u = 1 + q / .08; circ(cr, 1000 - 460 * u, 1200 - 420 * u, 40, (1, 1, 1), lw=11)
        else: x, y = 540 + 330 * q * 2, 780 - 500 * q + 2600 * q * q; circ(cr, x, y, 30, (1, 1, 1), lw=10); [circ(cr, x + l * 9, y, 4, B.LINHA, stroke=False) for l in (-1, 1)]; circ(cr, 540, 772, 26, (.95, .45, .42), stroke=False, alfa=.8); riscos(540, 772, T(49.38), .22, 11, 60, 150, (1, .9, .5), 12)(cr, t, d); estrelas_tonto(lambda t, d: (540, 640), T(49.44), r=130)(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (540, 1080, 1.0) if t < T(49.0) else (540, 1080, 1.0), livre=True)


@pl(49.83, "chinelo:-24@49.90~0.15", "chinelo:-24@50.08~0.15", "vizinhos_oh:-32@50.3~0.3", cortes=[])
def parou_():                                                                   # os chinelos param no tapetinho; ele de costas, a porta na frente e a vizinhanca inteira olhando; cara a cara com a macaneta
    p = V(PIJ, 500, 1850, 1.0, lambda t: P(**dict(CINTURA, expr="feliz")), sem=2.0, anda=False, costas=True); q_ = V(PIJ, lambda t, d: 250 + 90 * ek(t, 50.78, 51.1), 1990, 1.7, lambda t: P(be=16, bd=16, expr="bravo", olhar=(.95, .1), cab=-3 + 3 * sen(t * 12)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(50.25) - 1e-3:
            rrect(cr, -320, -320, 1740, 2700, 0, hexc("#D6A97A"), stroke=False); [ellipse(cr, 60 + 170 * i, 300 + 260 * (i % 3), 40, 15, hexc("#B98852"), stroke=False) for i in range(7)]; rrect(cr, -320, -320, 1740, 760, 0, hexc("#FFF1DC"), lw=13); rrect(cr, 120, -320, 840, 730, 4, hexc("#E2453B"), lw=14); rrect(cr, 210, -320, 660, 610, 8, esc(hexc("#E2453B"), .12), lw=11); rrect(cr, 130, 800, 820, 420, 26, hexc("#7DB957"), lw=14); rrect(cr, 170, 840, 740, 340, 16, hexc("#8CC66E"), lw=9); texto(cr, "BEM-VINDO", 540, 1046, 112, (1, 1, 1))
            for l, a in ((-1, 49.84), (1, 50.0)): u = ek(t, a, a + .10); y = 1330 - 210 * u - 60 * math.sin(3.14 * u); [linha(cr, [(540 + l * 150, 2300), (540 + l * 150, y + 90)], c, w) for c, w in ((B.LINHA, 190), (PIJ["calca"], 160))]; rrect(cr, 540 + l * 150 - 92, y - 130, 184, 290, 88, PIJ["sapato"], lw=14); rrect(cr, 540 + l * 150 - 78, y + 14, 156, 100, 46, cla(PIJ["sapato"], .22), lw=11)
        elif t < T(50.71) - 1e-3: quintal_viz(cr, t, d, k=k01(t, 50.2, 50.45)); quartim_(cr, t); p.desenhar(cr, t, d)
        else: parede75(cr, 640, 2100, 5, 26, 1, 160, 84, "#E8825A", 0, None, 9); rrect(cr, -320, -320, 960, 2700, 0, hexc("#9BD6EF"), stroke=False); cr.save(); cr.rectangle(-320, -320, 950, 1580); cr.clip(); nuvens(230, 4, 90, 1.5)(cr, t, d); corda(cr, -200, 560, 760, 560, 60, "#F4F1FA", 9); [roupa75(cr, q, 612, hexc(c), tp, t, i, 1.7) for i, (q, c, tp) in enumerate(((70, "#F7C948", 1), (330, "#4FA3E3", 0), (560, "#E2553F", 1)))]; cr.restore(); rrect(cr, -320, 1250, 960, 900, 0, hexc("#CDB9E6"), lw=11); rrect(cr, 640, 330, 520, 1900, 6, hexc("#FFF1DC"), lw=14); rrect(cr, 700, 390, 520, 1900, 4, hexc("#E2453B"), lw=13); circ(cr, 790, 1060, 48, hexc("#F7C948"), lw=13); circ(cr, 776, 1044, 13, (1, 1, .9), stroke=False); q_.desenhar(cr, t, d); hx_, hy = q_.cabeca(t, d)[:2]; [ellipse(cr, hx_ + 120 + 190 * u, hy + 62 - 26 * u, 24 + 50 * u, 18 + 40 * u, (1, 1, 1), lw=9, alfa=1 - u * .6) for i in range(2) for u in [((t - T(50.74)) * 2.3 + i * .5) % 1] if t > T(50.80) + .2 * i]; brilho4(cr, 822, 1024, 40 + 16 * sen(t * 13), (1, 1, .9), .95, t * 3)
    return plano(None, [f], cam=lambda t, d: C0 if t < T(50.25) - 1e-3 or t > T(50.71) - 1e-3 else (560, 1130, 1.0), livre=True)


@pl(51.36, "ov_sopro:-24@51.42~0.5", cortes=[(51.76, (540, 900, 1.35))])
def e_falou_():                                                                 # puxa todo o ar: as folhas vem voando, a bochecha enche
    p = V(PIJ, 540, 1880, 1.6, lambda t: P(be=20 + 40 * ek(t, 51.4, 51.9), bd=20 + 40 * ek(t, 51.4, 51.9), ae=-20, ad=-20, expr="surpreso" if t < T(51.80) else "bravo", olhar=(0, 0), pulo=26 * ek(t, 51.4, 51.9), cab=-5 * ek(t, 51.4, 51.9)), sem=2.0, anda=False)
    def f(cr, t, d):
        QUI(cr, t, d); p.desenhar(cr, t, d); x, y = p.cabeca(t, d)[:2]; y += 99
        for i in range(12):
            u = ((t * 1.9 + i / 12) % 1); a = i * .5236; r = 760 * (1 - u) + 60
            if r < 330: continue
            cr.save(); cr.translate(x + r * math.cos(a), y + r * sen(a) * .8); cr.rotate(6 * u + i); cr.scale(1 - .5 * u, 1 - .5 * u); ellipse(cr, 0, 0, 34, 15, hexc(("#7DB957", "#F2A03D", "#5DAA62")[i % 3]), lw=8); cr.restore()
        [linha(cr, [(x + r * math.cos(a), y + r * sen(a) * .8), (x + (r + 150) * math.cos(a), y + (r + 150) * sen(a) * .8)], (1, 1, 1), 11) for i in range(8) for a in [i * .785 + .3] for r in [700 - 330 * ((t * 2.4 + i / 8) % 1)]]
        if t > T(51.80): bb = PIJ["barba"] or PIJ["pele"]; [circ(cr, x + l * 150, y + 2, 84, bb, lw=12) for l in (-1, 1)]; ellipse(cr, x, y + 10, 190, 78, bb, stroke=False); circ(cr, x, y + 4, 22, hexc("#E2607A"), lw=10); [ellipse(cr, x + l * 168, y - 26, 30, 13, (1, 1, 1), stroke=False, alfa=.25) for l in (-1, 1)]
    return plano(None, [f], cam=(540, 1080, 1.0), livre=True)


@pl(52.08, "ov_sopro:-22@52.10~0.25", "impacto:-20@52.42~0.3", cortes=[])
def abre2_():                                                                   # ABRE: as letras enormes voam da boca dele pra porta
    p = V(PIJ, 905, 2100, 1.42, lambda t: P(be=60, bd=60, ae=10, ad=10, expr="bravo"), sem=2.0, anda=False, costas=True)
    def f(cr, t, d): quintal_viz(cr, t, d); quartim_(cr, t); u = ek(t, 52.10, 52.42); tr = 7 * sen(t * 70) * (1 if T(52.42) < t < T(52.52) else 0); letras75(cr, "ABRE", 700 - 198 * u + tr, 1100 + 170 * u, 300 - 200 * u, (1, .88, .35), t, rot=-.10 * (1 - u)); [linha(cr, [(820 - 250 * u + 60 * i, 1010 + 70 * i), (900 - 200 * u + 70 * i, 1000 + 76 * i)], (1, 1, 1), 12) for i in range(3) if u < .98]; riscos(502, 1250, T(52.42), .2, 14, 170, 280, (1, .95, .6), 14)(cr, t, d); p.desenhar(cr, t, d)
    return plano(None, [f], cam=(560, 1130, 1.0), livre=True)


# ==================================================================== 14. A porta nem se mexeu
@pl(52.65, "linha_puxao:-29@52.75~0.3", "encaixe:-27@53.05", "encaixe:-28@53.13", "formiga" if False else "noite_grilos:-27@53.35~0.6", cortes=[])
def nem_():                                                                     # as letras escorregam pela porta e caem no tapetinho; ele sem graca; o grilo passa
    p = V(PIJ, 540, 1880, 1.6, lambda t: P(**dict(COCA, expr="vergonha" if t < T(53.62) else "serio", olhar=(-.8, -.2) if t < T(53.62) else (.8, .5))), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(53.26) - 1e-3:
            QUI(cr, t, d); quarti_(cr, t); rrect(cr, 270, 1556, 330, 40, 12, hexc("#7DB957"), lw=11)
            for i, l in enumerate("ABRE"): u = k01(t, 52.72 + .05 * i, 53.02 + .05 * i); yy = 1190 + 340 * u * u; xx = 335 + 66 * i + (i - 1.5) * 16 * u; letras75(cr, l, xx, yy, 112, (1, .88, .35), t, rot=(.30, -.25, .35, -.30)[i] * u); u < 1 and linha(cr, [(xx, 1100), (xx, yy - 90)], (1, .95, .7), 8)
            return
        quintal_viz(cr, t, d, expr="serio", olhar=(.9, 0) if t < T(53.62) else (-.9, 0)); x = 40 + 960 * k01(t, 53.3, 54.0); C75.grilo75(cr, x, 1600, 1.5, t); [linha(cr, [(x + 110 + 26 * i, 1500 - 12 * i), (x + 160 + 40 * i, 1460 - 30 * i)], (1, 1, 1), 10) for i in range(2) if int(t * 9) % 2]; p.desenhar(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (445, 1310, 1.62) if t < T(53.26) - 1e-3 else (540, 1240, 1.0), livre=True)


# ==================================================================== 15. Ai eu falei baixinho, atras dele: Abre. E ela abriu
@pl(54.0, "cochicho:-30@54.70~0.4", "passos:-33@54.05~0.3", cortes=[(54.36, (640, 1180, 1.55)), (54.98, (760, 1090, 1.9))])
def baixinho_():                                                                # ele chega por tras das pernas do pai, olha pros lados e poe a mao do lado da boca
    n = V(N, lambda t, d: 980 - 230 * k01(t, 54.0, 54.3), 1700, 1.12, lambda t: P(be=20, bd=20, expr="feliz", olhar=(-.9, -.4)) if t < T(54.36) else P(be=20, bd=20, expr="serio", olhar=(.9 if t < T(54.52) else -.9, 0)) if t < T(54.65) else P(**uma_(N, 1.12, 92, -396, 1), be=20, expr="feliz", olhar=(-.9, -.5)), sem=1.0, cad=1.2); p = V(PIJ, 410, 1730, 1.42, lambda t: P(**dict(CINTURA, expr="bravo", cab=2 * sen(t * 6))), sem=2.0, anda=False, costas=True)
    def f(cr, t, d):
        QUI(cr, t, d); quartinho75(cr, 220, 1560, .84, 0, t)
        p.desenhar(cr, t, d); n.desenhar(cr, t, d)
    return plano(None, [f], cam=(560, 1130, 1.0), livre=True)


@pl(55.43, "cochicho:-31@55.75~0.3", cortes=[(55.73, (650, 1100, 1.46))])
def atras_():                                                                   # visto da porta: o pai enorme na frente, de braco cruzado; o Nino so a cabeca do lado
    n = V(N, 800, 1650, 1.12, lambda t: P(**uma_(N, 1.12, 100, -400, 1), be=20, expr="feliz", olhar=(-.2, 0) if t < T(55.95) else (-.9, -.5), inclina=6), sem=1.0, anda=False); p = V(PIJ, 480, 1800, 1.36, lambda t: P(**dict(CRUZA, expr="bravo", olhar=(0, 0), cab=3 * sen(t * 6))), sem=2.0, anda=False)
    def f(cr, t, d): quintal_viz(cr, t, d, olhar=(0, .6)); n.desenhar(cr, t, d); p.desenhar(cr, t, d); q = ((t - T(55.43)) * 1.5) % 1; C75.gotona75(cr, 480 - 128, 890 + 130 * q, 1.0)
    return plano(None, [f], cam=(560, 1120, 1.0), livre=True)


@pl(56.32, "plic:-29@56.40", "plic:-29@56.52", "plic:-29@56.64", "plic:-29@56.76", cortes=[(56.60, (540, 1000, 1.45))])
def abrinho_():                                                                 # abre, bem pequenininho, de perninha, passando no meio dos chinelos do pai
    def f(cr, t, d):
        rrect(cr, -320, -320, 1740, 2700, 0, hexc("#D6A97A"), stroke=False); [ellipse(cr, 40 + 190 * i, 1060 + 260 * (i % 3), 46, 17, hexc("#B98852"), stroke=False) for i in range(7)]; rrect(cr, -320, -320, 1740, 900, 0, hexc("#E8825A"), lw=12); [rrect(cr, -300 + 190 * i + 90 * (j % 2), -290 + 98 * j, 172, 82, 8, cla(hexc("#E8825A"), .12 * (sorte(i, j) - .3)), lw=8) for j in range(9) for i in range(10)]; rrect(cr, 330, -320, 420, 894, 4, hexc("#FFF1DC"), lw=13); rrect(cr, 366, -320, 348, 890, 4, hexc("#E2453B"), lw=12); circ(cr, 672, 160, 26, hexc("#F7C948"), lw=10); rrect(cr, 340, 584, 400, 60, 14, hexc("#7DB957"), lw=11)
        u = k01(t, 56.32, 56.92); letras75(cr, "abre", 540, 1240 - 560 * u, 150 - 40 * u, (.55, .95, .62), t, pernas=True, salta=16)
        for l in (-1, 1): x = 540 + l * 400; [linha(cr, [(x + l * 30, 2400), (x, 1330)], c, w) for c, w in ((B.LINHA, 300), (PIJ["calca"], 266))]; [linha(cr, [(x + l * 30 + q, 2400), (x + q, 1330)], PIJ["cor2"], 14) for q in (-70, 0, 70)]; rrect(cr, x - 160, 900, 320, 470, 150, PIJ["sapato"], lw=16); rrect(cr, x - 138, 1130, 276, 170, 80, cla(PIJ["sapato"], .22), lw=13)
    return plano(None, [f], cam=C0, livre=True)


@pl(56.91, "magia_sobe:-25@56.96~0.3", "porta_abre:-24@57.18~0.4", "festa_amb" if False else "coro_anjo:-29@57.24~0.6", "estouro" if False else "pop:-25@57.24", cortes=[(56.93, (798, 1370, 2.3)), (57.18, (560, 1130, 1.0)), (57.52, (860, 1050, 1.62))])
def abriu_():                                                                   # a marca verde acende, a porta abre, confete; o pai acha que foi ele
    p = V(PIJ, 880, 1800, 1.12, lambda t: P(**dict(BRACOS_CIMA, expr="riso", olhar=(-.8, -.2), pulo=60 * abs(sen(t * 9)))), sem=2.0, anda=False); n = V(N, 160, 1790, 1.04, lambda t: P(**uma_(N, 1.04, 26, -430, 1), be=20, expr="riso", olhar=(0, 0)), sem=1.0, anda=False)
    def f(cr, t, d): a = ek(t, 57.18, 57.36); quintal_viz(cr, t, d, expr="riso"); quarti_(cr, t, abre=a, luz=ek(t, 56.95, 57.08)); a > 0 and (p.desenhar(cr, t, d), n.desenhar(cr, t, d), papelada(435, 1180, T(57.22), 30, 1000)(cr, t, d))
    return plano(None, [f], cam=(560, 1130, 1.0), livre=True)


# ==================================================================== 16. Ele entrou feito um rei. Deu ate tchau pra gente
@pl(57.82, "passos:-29@57.9~0.5", "coro_anjo:-31@58.2~0.5", "palmas:-30@58.86~0.4", cortes=[(58.43, (640, 1090, 1.0)), (58.85, (680, 1010, 1.55))])
def rei_():                                                                     # entra de capa e balde virado coroa no tapete vermelho; senta no trono de plastico, colher de cetro
    p = V(REI, lambda t, d: 300 + 130 * k01(t, 57.82, 58.43), lambda t, d: 1640 + 120 * k01(t, 57.82, 58.43), lambda t, d: .92 + .20 * k01(t, 57.82, 58.43), lambda t: P(be=26, bd=26, expr="riso", olhar=(0, 0), andar=t * 2.2, cab=4 * sen(t * 7)), sem=2.0, cad=1.3); r = V(REI, 690, 1700, 1.12, lambda t: P(**uma_(REI, 1.12, -232, -540 - 24 * abs(sen(t * 8)), -1, agacha=74), bd=30, ad=-60, agacha=74, expr="feliz" if t < T(58.85) else "riso", olhar=(0, 0), cab=4 * sen(t * 5)), sem=2.0, anda=False)
    def f(cr, t, d):
        cen(dentro75, LN, .74)(cr, t, d); tapete75(cr, 1474, 1980, ek(t, 57.84, 58.1), 300, 250, 620)
        if t < T(58.43) - 1e-3: u = k01(t, 57.82, 58.43); C75.capa_rei75(cr, 300 + 130 * u, 1640 + 120 * u, .92 + .20 * u, t); p.desenhar(cr, t, d); coroa75(cr, p, t, d, -62); return
        C75.capa_rei75(cr, 690, 1790, 1.12, t, 0); trono75(cr, 690, 1700, 1.12); r.desenhar(cr, t, d); cr.save(); cr.translate(0, 74 * 1.12); coroa75(cr, r, t, d, -62); cr.restore(); x, y = mao(cr, -1); colher75(cr, x, y, .8, -1.65, False, "#F7C948"); circ(cr, x, y, 36, PIJ["pele"], lw=10); t > T(58.85) and pisca([(430, 640), (930, 760), (900, 1180), (470, 1090)], T(58.88), .4, 36, (1, 1, .85))(cr, t, d); papelada(690, 760, T(58.44), 40, 820, tam=24, dur=1.7)(cr, t, d)
    return plano(None, [f], cam=(520, 1100, 1.0), livre=True)


@pl(59.37, "porta_abre:-31@59.40~0.15", "risadinha:-30@60.05~0.3", cortes=[(59.72, (540, 850, 1.36)), (60.02, C0), (60.48, (330, 1010, 1.75))])
def tchau_():                                                                   # tchauzinho de rei na janelinha; a familia responde; a vo e o Nino trocam um olhar
    r = V(REI, 500, 1600, 1.22, lambda t: P(**uma_(REI, 1.22, 270 + 44 * sen(t * 9), -760, 1), be=20, expr="riso", olhar=(0, 0), cab=5 * sen(t * 5)), sem=2.0, anda=False, sombra=False)
    m = V(MAE, 800, 1760, 1.12, lambda t: P(**apt_(138 + 30 * sen(t * 13), 1), expr="riso", olhar=(0, -.2)), sem=2.0, anda=False); v = V(VO, 270, 1760, 1.08, lambda t: P(**apt_(136 + 30 * sen(t * 11), -1), expr="riso" if t < T(60.48) else "feliz", olhar=(0, -.2) if t < T(60.48) else (.9, .4)), sem=2.0, anda=False); n = V(N, 540, 1770, 1.06, lambda t: P(**apt_(140 + 28 * sen(t * 15), 1), expr="riso" if t < T(60.48) else "feliz", olhar=(0, -.2) if t < T(60.48) else (-.9, -.4)), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(60.02) - 1e-3:
            parede75(cr, -300, 2130, 8, 20, 1, 220, 124, "#E8825A", 0, None, 10); rrect(cr, 170, 400, 740, 840, 14, (1, 1, 1), lw=15); rrect(cr, 212, 442, 656, 756, 6, hexc("#FFE9A0"), lw=12); cr.save(); cr.rectangle(218, 448, 644, 744); cr.clip(); [linha(cr, [(218, 520 + q * 90), (862, 520 + q * 90)], hexc("#F2D27C"), 8) for q in range(8)]; C75.capa_rei75(cr, 500, 1600, 1.22, t); r.desenhar(cr, t, d); coroa75(cr, r, t, d, -62); [poly(cr, [(540 + l * 330, 440), (540 + l * 190, 440), (540 + l * 262 + 30 * sen(t * 5 + l), 760), (540 + l * 330, 900)], hexc("#F7C948"), lw=12) for l in (-1, 1)]; cr.restore()
            rrect(cr, 120, 1206, 840, 70, 14, (1, 1, 1), lw=14); [(linha(cr, [(q, 1210), (q, 1160)], hexc("#5DAA62"), 14), circ(cr, q + 12 * sen(t * 6 + i), 1146, 42, hexc(("#F2679B", "#F7C948", "#E2553F")[i % 3]), lw=11), circ(cr, q + 12 * sen(t * 6 + i), 1146, 14, (1, 1, .9), stroke=False)) for i, q in enumerate((210, 330, 750, 870))]; [linha(cr, [(872 + 30 * i, 700 - 40 * i), (930 + 40 * i, 670 - 50 * i)], (1, 1, 1), 0.1) for i in range(1)]; return
        QUI(cr, t, d)
        [q.desenhar(cr, t, d) for q in (m, v, n)]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 17. E foi ai que eu olhei pro portao. E depois, pra janela da minha vo
@pl(60.80, "desliga:-31@61.50", "relogio_tique:-31@61.0~0.4", cortes=[(61.30, (540, 900, 1.42))])
def olhei_():                                                                   # o tchau vai parando no ar; o sorriso some; o olho corre pro lado
    n = V(N, 540, 1850, 1.7, lambda t: P(**apt_(122 + 14 * sen(t * 13) * (1 - k01(t, 60.85, 61.2)) - 24 * ek(t, 61.3, 61.6), 1), expr="riso" if t < T(61.05) else "feliz" if t < T(61.30) else "pensativo", olhar=(0, -.1) if t < T(61.46) else (.95, 0)), sem=1.0, anda=False)
    def f(cr, t, d): QUI(cr, t, d); n.desenhar(cr, t, d); t > T(61.30) and [linha(cr, [(488 + 52 * i, 806 - 24 * (i == 1)), (488 + 52 * i + (i - 1) * 18, 746 - 34 * (i == 1))], (1, 1, 1), 13) for i in range(3)]
    return plano(None, [f], cam=C0, livre=True)


@pl(61.88, "papel_amassa:-28@62.16~0.4", "magia_sobe:-26@62.40~0.35", cortes=[(62.12, C0)])
def pro_portao_():                                                              # o portao, a mao laranja do pai; a tinta descasca, e por baixo e lilas, com florzinha
    pc = lambda cr, t, d: pilar75(cr, t, d, k01(t, 62.16, 62.56), ek(t, 62.42, 62.6))
    def f(cr, t, d): (CASA if t < T(62.12) - 1e-3 else pc)(cr, t, d); t > T(62.44) and (raios_(62.44, "#E3CFFF", 556, 800, .34, .6)(cr, t, d), mao75(cr, 556, 800, 2.6, LILAS, 0, True, .4, 1, t))
    return plano(None, [f], cam=(760, 1120, 1.75), livre=True)


@pl(62.72, "ov_pisca:-29@63.12", "suspiro:-31@62.8~0.3", cortes=[(63.12, (540, 900, 1.3))])
def depois_():                                                                  # a mao lilas no olho dele; e o olho sobe
    def refl(cr, t): rrect(cr, -200, -200, 400, 400, 0, hexc("#F9DA8C"), stroke=False); mao75(cr, 0, 10, 1.05, LILAS, 0, True, .9, 1, t)
    ol = olhao(N, lambda t: (.20 * sen(t * 11), .06 + .10 * sen(t * 7)), 1.0, 0, refl); n = V(N, 540, 1800, 1.75, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.5, .1) if t < T(63.2) else (.45, -.95), cab=0 if t < T(63.2) else -6), sem=1.0, anda=False); bg = cen(lambda cr, t, d: (ceu_(cr, "#7FCDF0", "#FDF5DC", 1500), nuvens(300, 4, 90, 1.5)(cr, t, d), muro75(cr, 1250, 2300, "#CDB9E6")), LN, .74)
    def f(cr, t, d): (ol(cr, t + .1, d) if t < T(63.12) - 1e-3 else (bg(cr, t, d), n.desenhar(cr, t, d)))
    return plano(None, [f], cam=C0, livre=True)


@pl(63.49, "gaveta_fecha:-33@63.62~0.2", "brilho:-28@64.20", "plic:-29@64.62", cortes=[(64.20, (540, 880, 1.42))])
def janela_vo_():                                                               # a cortina abre: a vo na janela, em cima do portao; pisca um olho; dedo na boca
    v = V(VO, 0, 566, 1.42, lambda t: P(**apt_(132 + 32 * sen(t * 14), 1), expr="feliz", olhar=(0, .2)) if t < T(64.20) else P(**alc_boca(VO, 1.42), be=20, expr="feliz", olhar=(0, .1), cab=4), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        def q(cr): v.desenhar(cr, t, d); t > T(64.20) and dedo_boca(cr, VO, v, t, d)
        cen(lambda cr, t, d: janela_grande75(cr, t, d, q, .1 + .85 * ek(t, 63.55, 63.80)), LN, .9)(cr, t, d)
        if T(64.62) < t < T(64.80): x, y = 540 + 46 * 1.42, 1240 + 566 - 610 * 1.42 + 4; circ(cr, x, y, 40, VO["pele"], stroke=False); linha(cr, [(x - 30, y), (x, y + 13), (x + 30, y)], B.LINHA, 12)
        t > T(64.62) and brilho4(cr, 720, 860, 60 * max(0, 1 - (t - T(64.62)) * 3.4), (1, 1, .8), 1, t * 2)
    return plano(None, [f], cam=(540, 860, 1.0), livre=True)


# ==================================================================== 18. Faz quinze anos que ela fala baixinho tambem
P12 = dict(PAI, barba=None, camisa=hexc("#E2553F"), cor2=hexc("#B8402E"), estampa=None); P19 = dict(PAI, camisa=hexc("#4FA3E3"), cor2=hexc("#3C86C4"), estampa=None)


@pl(64.90, "flip_celular" if False else "pagina:-26@64.92~0.15", "pagina:-26@65.20~0.15", "pagina:-26@65.47~0.15", cortes=[])
def quinze_():                                                                  # 2012, 2019, 2027: o mesmo portao, o mesmo ABRE; e a vo sempre na janela
    ps = [V(L, 330, 1700, 1.0, lambda t: P(be=70, bd=70, ae=20, ad=20, expr="bravo", olhar=(.4, -.1), pulo=14 * abs(sen(t * 16))), sem=2.0, anda=False) for L in (P12, P19, PAI)]
    def f(cr, t, d):
        i = 0 if t < T(65.20) - 1e-3 else 1 if t < T(65.47) - 1e-3 else 2; cs = (("#BFE0D0", "#A86A3A", "#7A5A9E"), ("#F2A9B8", "#5DAA62", "#C8553D"), ("#F6C65B", "#3E7FB8", "#C8553D"))[i]; cen(lambda cr, t, d: casa75(cr, t, d, 0, 0, *cs, vo=vozinha_, vo_k=.9, hera=i == 2), LN, .74)(cr, t, d); ps[i].desenhar(cr, t, d); grito75(cr, ps[i], t, d, .9); letras75(cr, "ABRE", 330, 945, 128, (1, .88, .35), t, rot=-.08); k = 1 + .25 * max(0, 1 - (t - T((64.90, 65.20, 65.47)[i])) * 9); folhinha75(cr, 860, 660, .92 * k, (2012, 2019, 2027)[i], .06, ("#8E7CC9", "#3FA796", "#E2453B")[i])
    return plano(None, [f], cam=(545, 1060, 1.0), livre=True)


@pl(65.74, "cochicho:-28@66.10~0.35", "plic:-29@66.42", "plic:-29@66.54", cortes=[(66.36, (770, 1090, 2.1))])
def ela_fala_():                                                                # ela cochicha la de cima; o "abre" pequenininho desce pela parede e bate na marca
    def f(cr, t, d):
        CAV(cr, t, d); u = k01(t, 65.95, 66.74); x = 560 + 250 * ease(min(1, u * 1.5)); y = 800 + 60 * u * 1.5 if u < .30 else 827 + (1015 - 827) * min(1, (u - .30) / .5); u > 0 and (letras75(cr, "abre", x, y, 74, (.80, .66, 1), t, pernas=True, salta=15), [brilho4(cr, x - 60 + 60 * i, y - 74 - 26 * abs(sen(t * 7 + i)), 22, (1, 1, .85), .9, t * 4 + i) for i in range(3)])
    return plano(None, [f], cam=(560, 760, 1.55), livre=True)


CAV = cen(lambda cr, t, d: casa75(cr, t, d, 0, 0, vo=vozinha_, vo_k=.9), LN, .74)


@pl(66.72, "portao_range:-27@66.80~0.5", "brilho:-28@67.05", "pop:-30@67.32", cortes=[(67.24, (690, 1330, 1.5))])
def tambem_():                                                                  # o portao abre; o pai todo orgulhoso; a vo na janela; e o Nino de dedo na boca pra quem ta vendo
    p = V(PAI, 300, 1720, 1.0, lambda t: P(**dict(BRACOS_CIMA, expr="riso", olhar=(0, 0), pulo=26 * abs(sen(t * 9)))), sem=2.0, anda=False); n = V(N, 760, 1850, 1.22, lambda t: P(**alc_boca2(N, 1.22), be=20, expr="feliz", olhar=(0, 0) if t > T(67.0) else (-.6, -.8), cab=4), sem=1.0, anda=False)
    def f(cr, t, d): cen(lambda cr, t, d: casa75(cr, t, d, ek(t, 66.76, 67.1), 0, vo=vozinha_, vo_k=.95, marca_luz=ek(t, 66.72, 66.8), dentro=lambda cr: carro_garagem75(cr, 330, 1500, 1.2, t)), LN, .74)(cr, t, d); p.desenhar(cr, t, d); n.desenhar(cr, t, d); dedo_boca2(cr, N, n, t, d)
    return plano(None, [f], cam=(545, 1070, 1.0), livre=True)


def gera(): PA.grava("vivo75", "N75-quem-levanta-a-parede.base.ep", Path(EP).name, [], "/mnt/project-files/producao/N75V/tempos.json", "N75V3")
