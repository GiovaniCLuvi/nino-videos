"""N71 no estilo novo: 'O filho que brilha'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen71.py. Coisas que voltam: a luz verde-limao, as mariposas, a mao no escuro, a patinha do cachorro, os olhos no breu, o cabideiro-monstro."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen67 as S67, cen68 as C8
from ajuda_v import *
from cen71 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N71V3-o-filho-que-brilha.ep"
C0 = (540, 960, 1.0)
LN, LNN = "#5A5070", "#4E5A9E"
NOITE, DIA = cen(quarto71, "#23285E", .72), cen(lambda cr, t, d: quarto71(cr, t, d, True), "#5A6A9E", .72)
K2, K4 = dict(pessoa(2, False), cilios=True), dict(pessoa(4, False), cilios=True)
VOJ = dict(VO, cabelo=hexc("#5A3A28"), tipo="coque", camisa=hexc("#E2A33D"))                       # a vo quando era moca
PAIK = dict(N, camisa=PAI["camisa"], cabelo=PAI["cabelo"], tipo="curto", colar=None) if False else dict(PRI, camisa=PAI["camisa"], xadrez=PAI.get("xadrez"), cabelo=PAI["cabelo"], pele=PAI["pele"])
AZUL, ROSA = "#4FA3E3", "#F2879B"


def zzz(x, y, s=1.0, n=3, ini=0.0):
    def f(cr, t, d):
        for i in range(n):
            u = ((t - ini) * .8 + i / n) % 1
            if t > ini: k = sen(u * 3.14); k > .05 and texto(cr, "Z", x + 60 * u * s + 26 * sen(u * 6 + i), y - 230 * u * s, (60 + 70 * u) * s, (1, 1, 1), contorno=B.LINHA, lw=14 * s)
    return f


def _maos(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes, sem multiplicar por s."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


def interroga(cr, x, y, s, k=1.0, cor="#F7C948"):
    if k > .03: cr.save(); cr.translate(x, y); cr.scale(k, k); texto(cr, "?", 0, 0, 220 * s, hexc(cor), contorno=B.LINHA, lw=30 * s); cr.restore()


# ==================================================================== 1. Na minha rua, o filho preferido brilha no escuro. La em casa, quem brilha e a minha irma
@pl(0., "magia_sobe:-30@0.04", "asas_passaro:-35@0.13", "puf_penas:-27@0.30", clima="noite", cortes=[(.50, (812, 1010, 1.72))])
def abre71():                                                                   # a irma acesa que nem abajur; o Nino, na cama do lado, tampa a cara com o travesseiro
    n = na_cama(N, 262, 1540, .90, lambda t: P(expr="bravo", olhar=(.95, -.1), cab=6)); l = na_cama(LARA, 812, 1540, .90, lambda t: P(expr="feliz" if t < T(.56) else "riso", olhar=(-.3, .2), cab=7 * sen(t * 7)), sem=1.0)
    bk = lambda t: .94 + .06 * sen(t * 18); a, b = leito(n, 262, 1540, .90, AZUL), leito(l, 812, 1540, .90, ROSA, bk, 780)
    def trav(cr, t, d):
        u = ek(t, .18, .34)
        if u > 0: x = 262 - 430 * (1 - u); travesseiro(cr, x, 1046, .84, -.10 + .05 * sen(t * 12), True); [circ(cr, x + q * 128, 1056 + 10 * q, 32, mix(N["pele"], hexc("#2A2E66"), .2), lw=8) for q in (-1, 1)]
    return plano(NOITE, [raios_luz(812, 1040, .8), a, b, trav, mariposas((812, 1040), 5, 230, 90, 1.1)], cam=(540, 1000, 1.0), livre=True)


def _tres(t0):
    """os tres irmaos da foto, no mesmo lugar nos dois planos."""
    mk = lambda L, x, i, ol, vi: V(L, x, 1660, 1.19, lambda t: P(be=20, bd=20, expr="feliz" if t < T(1.28) else "surpreso" if t < T(2.06) else "bravo", olhar=(0, 0) if t < T(2.00) else (ol, 0)), vira=vi, sem=i, anda=False)
    return mk(RAFA, 185, 1.0, .9, 1), V(K2, 540, 1660, 1.19, lambda t: P(**dict(CINTURA, expr="feliz")) if t < T(1.92) else P(be=150, bd=150, ae=-20, ad=-20, expr="riso", cab=6 * sen(t * 9)), sem=2.0, anda=False), mk(PRI, 895, 3.0, .9, -1)


SALA_ = cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), LN, .72)


@pl(.81, "camera:-30@.86~0.3", clima="dentro")
def tres71(): a, m, b = _tres(0); return plano(SALA_, [lambda cr, t, d: lampada71(cr, 540, 520, .8, 1.0), a, b, m, lambda cr, t, d: t < T(.98) and (cr.set_source_rgba(1, 1, 1, .8 * (1 - k01(t, .84, .98))), cr.paint())], cam=(540, 1130, 1.0), livre=True)          # tres irmaos na foto


@pl(1.284, "ov_interruptor:-25@1.284", "plic:-31@1.54", "magia_sobe:-28@1.92", clima="noite", cortes=[(1.92, (540, 1210, 1.32))])
def tres_escuro():                                                              # apaga a luz: tres pares de olhos, e so o do meio acende
    a, m, b = _tres(1); g = lambda t: k01(t, 1.92, 2.00) * (.92 + .08 * sen(t * 20)); bm = brilha(m, g, 660, raios=True)
    def f(cr, t, d):
        lampada71(cr, 540, 520, .8, 0); a.desenhar(cr, t, d); b.desenhar(cr, t, d); escuro(.94, [(540, 1240, 800, .84 * g(t))], (.045, .05, .15))(cr, t, d)
        if g(t) > .25: bm(cr, t, d)
        else: [olhos_de(cr, v, t, d, sem=i, olhar=((-.7, .1) if t < T(1.63) else (.7, .1)) if i != 1 else (0, 0)) for i, v in enumerate((a, m, b))]
    return plano(SALA_, [f], cam=(540, 1130, 1.0), livre=True)


def _janelas(ini, forca=1.0, alguem=None):
    """as cinco janelas da rua: quem ja acendeu mostra a crianca, quem nao acendeu so os olhos."""
    vs = [V(L, 0, 0, .54, (lambda i: lambda t: P(be=120 + 30 * sen(t * 13 + i), bd=26, expr="riso", olhar=(0, .2)))(i), sem=i + .5, anda=False, sombra=False) for i, L in enumerate((RAFA, LARA, K4, PRI, K2))]; ks = [(lambda a: (lambda t: 0.0 if a is None else forca * k01(t, a, a + .06)))(a) for a in ini]
    ad = [V(A, 54, 24, .47, (lambda i: lambda t: P(be=74, ae=-40, bd=20, frente=(True, False), expr="feliz", olhar=(-.7, .3), cab=-6 + 3 * sen(t * 4 + i)))(i), sem=i + 9.5, anda=False, sombra=False) for i, A in enumerate((CD, MAE, J, PR, VO))] if alguem else []; cr_ = [V(L, -52, 16, .48, (lambda i: lambda t: P(be=20, bd=20, expr="aliviado", olhar=(.6, -.2), cab=6 + 3 * sen(t * 4 + i)))(i), sem=i + .5, anda=False, sombra=False) for i, L in enumerate((RAFA, LARA, K4, PRI, K2))] if alguem else []
    def fundo(cr, t, d):
        def q(i):
            def g(cr):
                k = ks[i](t)
                if k > .05: brilha(vs[i], k, 230)(cr, t, d)
                else: olhos71(cr, 0, -240, .52, t, (.6 * sen(t * 3 + i), .2), sem=i)
            return g if not alguem else lambda cr: (iluminado(ad[i].desenhar, .3)(cr, t, d), brilha(cr_[i], 1.0, 200)(cr, t, d))
        rua71(cr, t, d, [q(i) for i in range(5)], ks)
    return fundo


@pl(2.257, "noite_grilos:-34@2.27~0.6", "plic:-29@2.29", "plic:-28@2.39", "plic:-27@2.68", clima="noite")
def ruas_brilho():
    k = lambda a: (lambda t: ek(t, a, a + .10) * (.85 + .15 * sen(t * 23)))
    return plano(cen(_janelas((2.29, None, 2.39, None, 2.68)), "#1E2250", .72), [facho71(135, 700, lambda t: -1.25 + .42 * sen((t - T(2.29)) * 5.5), k(2.29)), facho71(950, 740, lambda t: -1.90 + .42 * sen((t - T(2.39)) * 5.0 + 1), k(2.39)), facho71(950, 1130, lambda t: -2.55 + .34 * sen((t - T(2.68)) * 6.0 + 2), k(2.68), .13)], cam=(540, 1010, 1.0), livre=True)          # na rua de noite, um filho aceso por casa


@pl(3.292, "magia_sobe:-28@3.32", "asas_passaro:-36@3.42", clima="noite")
def casa12_():                                                                  # a nossa casa: a janela parece um farol
    fd = _janelas((None, 0.0, None, None, None)); return plano(cen(fd, "#1E2250", .72), [raios_luz(535, 700, lambda t: ek(t, 3.31, 3.43), n=10, larg=.17, gira=.9), cen(lambda cr, t, d: (cr.save(), cr.rectangle(420, 560, 230, 280), cr.clip(), cr.restore()), "#1E2250", .7), mariposas((535, 690), 5, 190, 70, .8)], cam=(535, 800, 1.62), livre=True)


@pl(3.982, "porta_abre:-29@4.04~0.35", "magia_sobe:-28@4.16", clima="noite")
def porta_luz():                                                                # a porta do quarto abre e a luz da na cara dele
    ab = lambda t: .10 + .80 * ek(t, 4.06, 4.22); n = V(N, 300, 1720, 1.28, at((3.982, P(be=20, bd=92, ad=-6, expr="serio", olhar=(.8, -.1))), (4.16, P(**dict(zip(("bd", "ad"), alcance(N, 1.28, 96, -610, 1, 1)), be=34, ae=-20, frente=(False, True), expr="bravo", olhar=(.6, .2), curva=-7, cab=-8)), .12)), vira=1, sem=2.0, anda=False)
    return plano(cen(corredor71(ab), "#1E2250", .74), [iluminado(n.desenhar, lambda t: .15 + .75 * ek(t, 4.06, 4.22))], cam=C0, livre=True)


@pl(4.591, "brilho:-29@4.73", "plic:-27@5.37", "coro_anjo:-33@4.95~0.45", clima="noite", cortes=[(4.95, (690, 960, 1.62)), (5.26, (215, 1110, 1.95))])
def irma_():                                                                    # a Lara se achando; o Nino, de oculos escuros dentro do proprio quarto
    l = na_cama(LARA, 690, 1600, 1.12, lambda t: P(expr="feliz" if t < T(4.95) else "riso", olhar=(-.7, .1), cab=8 * sen(t * 6)), sem=1.0); n = V(N, 205, 1690, 1.22, lambda t: P(**dict(CRUZA, expr="serio", olhar=(.8, -.2) if t < T(5.24) else (0, 0))), vira=1, sem=2.0, anda=False); b = leito(l, 690, 1600, 1.12, ROSA, lambda t: .95 + .05 * sen(t * 15), 800)
    def oc(cr, t, d): u = ek(t, 5.28, 5.38); u > .01 and oculos_sol(cr, n, t, d, -520 * (1 - u))
    return plano(NOITE, [raios_luz(690, 960, .9), b, iluminado(n.desenhar, .6), oc, mariposas((690, 980), 5, 280, 110, 1.1)], cam=C0, livre=True)


# ==================================================================== 2. Todo pai jura que nao tem preferido. Ai acaba a luz
@pl(5.740, "pop:-30@5.77", "gaveta_fecha:-34@6.36", clima="dentro", cortes=[(6.35, (540, 900, 1.62))])
def jura_():                                                                    # o pai de mao levantada, jurando; os dois filhos de braco cruzado
    p = V(PAI, 540, 1650, 1.14, lambda t: P(be=34, ae=-148, bd=128 + 14 * ek(t, 5.74, 5.90), ad=26, frente=(True, False), expr="serio" if t < T(6.35) else "feliz", olhar=(0, -.3), peito=.8, cab=(9 * sen(t * 24) if t > T(6.73) else 0)), sem=1.0, anda=False)
    n, l = V(N, 190, 1770, 1.04, P(**dict(CRUZA, expr="serio", olhar=(.7, -.8))), vira=1, sem=2.0, anda=False), V(LARA, 895, 1770, 1.04, P(**dict(CRUZA, expr="serio", olhar=(.7, -.8))), vira=-1, sem=3.0, anda=False)
    return plano(SALA_, [p, n, l, lambda cr, t, d: t > T(6.73) and gotas(680, 900, T(6.76), 6, 420, .5)(cr, t, d)], cam=(540, 1110, 1.0), livre=True)


@pl(7.016, "encaixe:-28@7.12", "boing:-31@7.44~0.4", clima="dentro")
def dedos_():                                                                   # por tras das costas, os dedos cruzados; o Nino descobre
    p = V(PAI, 560, 1560, 2.35, P(be=10, bd=12), costas=True, sem=1.0, anda=False, sombra=False); n = V(N, lambda t, d: -260 + 440 * ek(t, 7.30, 7.50), 2060, 1.75, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.9, -.6), inclina=8), vira=1, sem=2.0, anda=False, sombra=False)
    return plano(SALA_, [fininho(p, .5), lambda cr, t, d: fininho(lambda cr, t, d: dedos_cruzados(cr, 650, 960 + 300 * (1 - ek(t, 7.03, 7.12)), 1.15, PAI["pele"], PAI["camisa"], -.62, t), .8)(cr, t, d), riscos(480, 640, T(7.13), .25, 9, 120, 240, (1, 1, 1), 16), fininho(n, .6)], cam=C0, livre=True)


@pl(8.074, "desliga:-27@8.18", "desliga:-29@8.37", "desliga:-29@8.52", clima="noite")
def cidade_(): return plano(cen(cidade71(lambda t: .02 + .34 * (t > T(8.18)) + .34 * (t > T(8.37)) + .34 * (t > T(8.52))), "#161A42", .72), [], cam=C0)          # acaba a luz: os predios apagam um pedaco por vez


@pl(8.551, "plic:-31@8.65", "plic:-29@8.94", "assobio_mao:-34@9.04~0.3", clima="noite")
def apagao_():                                                                  # no breu: a Lara acesa no meio e todo mundo olhando pro pai
    p, m = V(PAI, 860, 1640, 1.08, PARADO, sem=1.0, anda=False), V(MAE, 215, 1640, 1.08, PARADO, sem=2.0, anda=False); n = V(N, 400, 1760, 1.0, PARADO, sem=3.0, anda=False); l = V(LARA, 610, 1760, 1.0, lambda t: P(be=20, bd=20, expr="feliz" if t < T(8.91) else "surpreso", olhar=(0, 0) if t < T(8.91) else (.9, -.7)), vira=1, sem=4.0, anda=False)
    def f(cr, t, d):
        v = t > T(8.91); [q.desenhar(cr, t, d) for q in (p, m, n)]; escuro(.93, [(610, 1330, 620, .5)], (.045, .05, .15))(cr, t, d); brilha(l, .95, 560)(cr, t, d)
        olhos_de(cr, m, t, d, sem=1, olhar=(.9, 0) if v else (0, 0), cilios=True); olhos_de(cr, n, t, d, sem=2, olhar=(.9, -.6) if v else (0, 0)); olhos_de(cr, p, t, d, sem=3, olhar=(-.7, .3) if not v else (.5, -.9)); v and gotas(900, 880, T(9.0), 5, 380, .4)(cr, t, d)
    return plano(SALA_, [f], cam=(540, 1110, 1.0), livre=True)


# ==================================================================== 3. Na casa do Leo, quem brilha e o cachorro
@pl(9.400, "noite_grilos:-35@9.41~0.7", "magia_sobe:-31@10.0", clima="noite")
def leo_():                                                                     # o Leo procura luz em si mesmo; a claridade vem do lado
    l = V(LEO, 480, 1640, 1.42, at((9.378, P(**dict(_maos(LEO, 1.42, 96, -430), expr="pensativo", olhar=(-.4, .9), cab=8))), (9.66, P(**dict(_maos(LEO, 1.42, 150, -470), expr="triste", olhar=(.4, .9), cab=-6)), .14), (9.90, P(be=20, bd=20, expr="serio", olhar=(1, 0), cab=0), .14)), vira=1, sem=1.0, anda=False)
    return plano(cen(sala_leo, "#33254A", .72), [escuro(.55, lambda t: [(1100, 1100, 1100, .9 * ek(t, 9.89, 10.12))]), iluminado(l.desenhar, lambda t: .8 * ek(t, 9.89, 10.12)), lambda cr, t, d: halo(cr, 1180, 1200, 760, .9 * ek(t, 9.89, 10.12))], cam=C0, livre=True)


@pl(10.278, "brilho:-30@10.54", "latido:-28@10.93", clima="noite", cortes=[(10.89, (600, 1130, 1.64))])
def cao_():                                                                     # no trono, o cachorro aceso e orgulhoso, de patinha enfaixada
    l = V(LEO, 190, 1690, 1.16, lambda t: P(**dict(CRUZA, expr="bravo", olhar=(.9, .1))), vira=1, sem=1.0, anda=False)
    def f(cr, t, d):
        raios_luz(640, 1160, .8)(cr, t, d); trono_cao(cr, 640, 1500, 1.08); iluminado(l.desenhar, .6)(cr, t, d); cao71(cr, 640, 1430, 1.62, t, .95, -1, expr="feliz", olhar=(0, -.1), latido=T(10.91) < t < T(11.2), cab=6 * sen(t * 6))
    return plano(cen(sala_leo, "#33254A", .72), [escuro(.35), f], cam=C0, livre=True)


# ==================================================================== 4. A Lara nem usa abajur. E eu dormia do lado dela, olhando a minha mao no escuro. Nada. Nem um dedo
@pl(11.740, "pagina:-29@11.96~0.35", "coracao:-33@12.17~0.25", clima="noite")
def le_():                                                                      # ela le com a propria luz, de olho no vulto do canto
    l = na_cama(LARA, 440, 1620, 1.16, lambda t: P(expr="feliz" if t < T(12.14) else "medo", olhar=(0, .8) if t < T(12.14) else (.95, 0), cab=3 * sen(t * 5)), sem=1.0)
    lv = lambda cr, t, d: (lambda y: (livro_aberto(cr, 440, y, 1.05, k01(t, 11.94, 12.11)), [circ(cr, 440 + q * 196, y + 40, 38, mix(LARA["pele"], hexc(NEON), .4), lw=9) for q in (-1, 1)]))(1250 - 120 * ek(t, 12.14, 12.23))
    return plano(NOITE, [lambda cr, t, d: cabideiro(cr, 920, 1500, .92, 0), leito(l, 440, 1620, 1.16, ROSA, .92, 760, maos=False), lv, mariposas((440, 990), 4, 290, 110)], cam=C0, livre=True)


@pl(12.372, "ov_interruptor:-27@12.83", "ov_interruptor:-28@12.93", "adesivo_plec:-31@12.46", clima="noite", cortes=())
def abajur_():                                                                  # o abajur aposentado, com teia; a cupula foi parar na cabeca dela
    k = lambda t: 0.0 if T(12.83) < t < T(12.93) else .95; l = na_cama(LARA, 640, 1700, 1.42, lambda t: P(expr="riso", olhar=(0, 0), cab=6 * sen(t * 8)), sem=1.0)
    def f(cr, t, d):
        if t < T(12.30):
            abajur71(cr, 540, 1420, 3.0, 0, True); y = 1010 + 130 * ek(t, 12.39, 12.62); linha(cr, [(760, 960), (760, y)], (1, 1, 1), 6, .9); [linha(cr, [(760, y + 24), (760 + q * 62, y + 4 + 26 * i + 8 * sen(t * 30 + i))], B.LINHA, 9) for q in (-1, 1) for i in range(3)]; circ(cr, 760, y + 26, 36, hexc("#4A3E5E"), lw=8); [circ(cr, 760 + q * 14, y + 24, 10, (1, 1, 1), lw=4) for q in (-1, 1)]
        else: leito(l, 640, 1700, 1.42, ROSA, k, 900)(cr, t, d); q = 1 - pop_(t, 12.42); x, y = l.cabeca(t, d)[:2]; cupula71(cr, x, y - 62 - 260 * q, 1.75, .04 * sen(t * 8)); linha(cr, [(x + 150, y - 70), (x + 150, y + 30 + 34 * (T(12.80) < t < T(12.94)))], (1, 1, 1), 7); circ(cr, x + 150, y + 36 + 34 * (T(12.80) < t < T(12.94)), 15, hexc("#F2C230"), lw=6)
    return plano(NOITE, [f], cam=(640, 940, 1.0), livre=True)


@pl(13.03, "noite_grilos:-34@13.15~1.2", "ronco:-34@13.61~0.5", clima="noite", cortes=[(14.11, (262, 1030, 2.05))])
def lado_():                                                                    # ela dorme acesa; ele, do lado, de olho arregalado
    n = na_cama(N, 262, 1540, .90, lambda t: P(expr="cansado" if t < T(13.78) else "bravo", olhar=(0, -.7) if t < T(13.78) else (.95, 0) if t < T(14.42) else (-.2, .5), cab=3)); l = na_cama(LARA, 812, 1540, .90, lambda t: P(expr="calmo", cab=8 + 3 * sen(t * 3)), sem=1.0, idle=.1)
    return plano(NOITE, [raios_luz(812, 1040, .5, gira=.25), leito(n, 262, 1540, .90, AZUL), leito(l, 812, 1540, .90, ROSA, lambda t: .84 + .12 * sen(t * 3.2), 760, coberta=lambda t: 1 + .05 * sen(t * 3.2)), zzz(890, 900, .9), mariposas((812, 1040), 4, 230, 90)], cam=(540, 1000, 1.0), livre=True)


def teto71(cr, t, d, k=1.0):
    """o teto do quarto visto da cama: escuro, com estrelinhas coladas e a luminaria apagada."""
    ceu_(cr, "#1A2056", "#2B3478"); [(halo(cr, x, y, 80, .5 * k), estrela_(cr, x, y, r, "#C9DE86", i * .5, 5)) for i, (x, y, r) in enumerate(((150, 260, 30), (420, 150, 22), (760, 230, 34), (980, 420, 24), (90, 620, 22), (930, 760, 30), (180, 980, 26), (560, 420, 18), (1010, 1120, 22), (60, 1300, 24)))]


def _mao_pov(cr, x, y, s, t, k, vira=1.0, rot=3.14, dedos=(1, 1, 1, 1), leque=.09, pol=1.0):
    """a mao dele vista da cama. k = 0 no breu .. 1 acesa; vira 1..-1 = virando."""
    pl_ = N["pele"] if k > .4 else mix(N["pele"], hexc("#1B2050"), .66); mg = N["camisa"] if k > .4 else hexc("#14162E"); v = vira if abs(vira) > .24 else (.24 if vira >= 0 else -.24)
    cr.save(); cr.translate(x, y); cr.scale(abs(v), 1); k > 0 and halo(cr, 0, -120 * s, 900, k); aceso(lambda cr, t, d: maozona(cr, 0, 0, s, rot, pl_, mg, dedos, pol, 1 if v > 0 else -1, 1500, leque), k, tinta=.42)(cr, t, 1); cr.restore()


@pl(14.891, "whoosh:-33@15.25", "chinelo:-31@15.47", clima="noite")
def mao_pov():                                                                  # a mao dele contra o teto: vira, olha as costas, sacode
    v = lambda t: math.cos(3.1416 * ek(t, 15.23, 15.30)); return plano(cen(teto71, "#131741", .72), [lambda cr, t, d: _mao_pov(cr, 540, 1010 + 700 * (1 - ek(t, 14.891, 15.02)), 1.62, t, 0, v(t), 3.14 + (.13 * sen(t * 46) if t > T(15.44) else .04 * sen(t * 4)), leque=.09 + .03 * sen(t * 9))], cam=C0)


@pl(15.649, "plic:-32@15.75", clima="noite")
def olha_mao():                                                                 # so os olhos dele, vesgos de tanto olhar a mao
    n = na_cama(N, 540, 1700, 1.55, P(expr="serio", olhar=(0, .4)), idle=0)
    w = lambda t: ek(t, 15.84, 15.92) * (1 - ek(t, 16.34, 16.42)); z = lambda t: sen(t * 38)                               # sacode a mao igual lanterna sem pilha
    def f(cr, t, d):
        leito(n, 540, 1700, 1.55, AZUL, maos=False)(cr, t, d); escuro(.72, (), (.05, .06, .18))(cr, t, d); x, y = n.cabeca(t, d)[:2]; olhos71(cr, x, y + 6, 1.46, t, (.55 * z(t) * w(t), .5), sem=9); _mao_pov(cr, 540 + 40 * sen(t * 3) + 74 * z(t) * w(t), 1560 - 60 * ek(t, 15.649, 15.72) - 50 * w(t), 1.18, t, 0, 1, 3.14 + .34 * w(t) * sen(t * 38 - .9))
        w(t) > .3 and [linha(cr, [(540 + l * (330 + 22 * z(t)), 1180 + j * 90), (540 + l * (392 + 22 * z(t)), 1160 + j * 96)], (1, 1, 1), 13) for l in (-1, 1) for j in (0, 1)]
    return plano(NOITE, [f], cam=C0, livre=True)


@pl(16.58, "asas_passaro:-34@16.98~0.4", "magia_sobe:-29@17.39", "asas_passaro:-34@17.73~0.4", clima="noite", cortes=[(17.33, (640, 760, 1.45))])
def nada_():                                                                    # nem um dedo: pousa um vagalume na ponta, ele se anima, e o bicho vai embora
    px, py = 758, 640
    def f(cr, t, d):
        a, b = ek(t, 16.74, 17.37), ek(t, 17.73, 18.01); x = -120 + (px + 120) * a + 640 * b + 60 * sen(t * 11) * (1 - a + b); y = 420 + (py - 420) * a - 520 * b + 50 * sen(t * 15) * (1 - a + b); kk = (1 - b) * (a > .96)
        mu = ek(t, 17.74, 17.90); _mao_pov(cr, 540, 1100 + 50 * mu, 1.62, t, 0, 1, 3.14 + .02 * sen(t * 6) + .10 * mu, (1.12 + .05 * sen(t * 18) * (kk > 0) - .74 * mu, .05, .05, .05), .05, .35); halo(cr, x, y + 10, 330, .8); vagalume(cr, x, y - 26, 1.9, t)
    return plano(cen(teto71, "#131741", .72), [f], cam=C0, livre=True)


@pl(18.03, "suspiro:-31@18.11~0.5", clima="noite")
def triste_():                                                                  # no breu, os olhos murcham
    return plano(lambda cr, t, d: ceu_(cr, "#0B0D28", "#12163C"), [lambda cr, t, d: (olhos71(cr, 540, 900 + 26 * ek(t, 18.10, 18.31), 2.2, t, (0, .1 + .7 * ek(t, 18.07, 18.23)), sem=9, triste=ek(t, 18.10, 18.27)), halo(cr, 1080 + 500 * ek(t, 18.03, 18.40), 200, 500, .5 * (1 - ek(t, 18.03, 18.40))))], cam=C0)


# ==================================================================== 5. Eu tentei de tudo. Tirei dez. Lavei o quintal. Fui dormir cedo so pra conferir. Nada
@pl(18.510, "risco_caneta:-28@18.60~0.25", "risco_caneta:-28@18.68~0.25", "risco_caneta:-28@18.78~0.25", clima="dentro")
def lista_():                                                                   # a lista COMO BRILHAR, escrita na hora
    n_ = lambda t: 1 + (t > T(18.67)) + (t > T(18.77)); alvo = lambda t: ((lambda u, i: (330 + 420 * u, 700 + 196 * i))(k01(t, (18.60, 18.67, 18.77)[n_(t) - 1], (18.66, 18.76, 18.87)[n_(t) - 1]), n_(t) - 1))
    def f(cr, t, d): lista71(cr, 530, 820, 1.10, -.015, n_(t)); x, y = alvo(t); y += 10 * sen(t * 60); braco_entra(cr, 1300, 2050, x + 170, y + 152, N["camisa"], N["pele"], 190, .5); S.lapis(cr, x, y, 2.30, 1.35, "#F2C230"); circ(cr, x + 168, y + 150, 62, N["pele"], lw=10); [linha(cr, [(x + 120, y + 116 + 26 * i), (x + 168, y + 130 + 26 * i)], esc(N["pele"], .3), 7) for i in range(2)]
    return plano(cen(lambda cr, t, d: quarto71(cr, t, d, True), "#5A6A9E", .72), [f], cam=C0, livre=True)


@pl(18.91, "ov_liga:-29@18.95", "ov_liga:-28@19.03", "ov_liga:-27@19.11", "desliga:-27@19.34", clima="noite")
def carrega_():                                                                 # ele se carrega na luz que nem brinquedo; apaga, e nada
    on = lambda t: t < T(19.33); n = V(N, 540, 1660, 1.32, lambda t: P(be=96, bd=96, ae=-14, ad=-14, expr="feliz", olhar=(0, -.4), cab=4 * sen(t * 7)), sem=2.0, anda=False)
    def f(cr, t, d):
        L = [(110, 760, .62, "#E2553F", 18.95), (970, 760, 2.52, "#4FA3E3", 19.03), (540, 330, 1.571, "#F2C230", 19.11)]
        if on(t): n.desenhar(cr, t, d); oculos_sol(cr, n, t, d); [luminaria(cr, x, y, 1.35, r, c, 1.0 if t > T(a) else 0) for x, y, r, c, a in L]
        else: n.desenhar(cr, t, d); [luminaria(cr, x, y, 1.35, r, c, 0) for x, y, r, c, a in L]; escuro(.95, (), (.045, .05, .15))(cr, t, d); olhos_de(cr, n, t, d, sem=9, olhar=((-.9, .6) if t < T(19.45) else (.9, .6) if t < T(19.56) else (0, 0)))
    return plano(NOITE, [escuro(.30), f], cam=(540, 1060, 1.0), livre=True)


@pl(19.667, "sinal_escola:-34@19.68~0.4", "carimbo:-24@20.00", "palmas:-33@20.11~0.4", clima="dentro", cortes=[(20.34, (580, 1215, 1.55))])
def dez_():                                                                     # a prova com o dez carimbado; ele confere o braco: nada
    ps = lambda t: _maos(N, 1.36, 168, -330) if t < T(20.36) else dict(_maos(N, 1.36, 168, -330), bd=88, ad=-92)
    n = V(N, 540, 1530, 1.36, lambda t: P(**dict(ps(t), expr="feliz" if t < T(20.36) else "triste", olhar=(0, .1) if t < T(20.36) else (.8, .4), cab=4 * sen(t * 6))), sem=2.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); y = 1262 + 150 * ek(t, 20.33, 20.45); prova71(cr, 540, y, .62, .03 * sen(t * 5) + .22 * ek(t, 20.33, 20.45), "10", bate_(t, 20.00, .9, 18) if t >= T(20.00) else 0); circ(cr, 540 - 158, y - 170, 44, N["pele"], lw=9); t < T(20.36) and circ(cr, 540 + 158, y - 170, 44, N["pele"], lw=9); T(20.00) < t < T(20.36) and papelada(540, 1200, T(20.00), 26, 1000)(cr, t, d)
    return plano(cen(sala_aula71, "#6A5A4E", .72), [f], cam=(540, 1130, 1.72), livre=True)


def vassoura71(cr, x0, y0, x1, y1):
    a = math.atan2(y1 - y0, x1 - x0) - 1.571; linha(cr, [(x0, y0), (x1, y1)], B.LINHA, 32); linha(cr, [(x0, y0), (x1, y1)], hexc("#C98A4E"), 18); cr.save(); cr.translate(x1, y1); cr.rotate(a * .5); poly(cr, [(-46, -20), (46, -20), (100, 100), (-100, 100)], hexc("#F2C230"), lw=11); [linha(cr, [(q * .5, 4), (q, 92)], hexc("#D99A1F"), 6) for q in (-60, -20, 20, 60)]; rrect(cr, -52, -40, 104, 34, 8, hexc("#E2553F"), lw=9); cr.restore()


@pl(20.671, "vassoura:-29@20.68~0.7", "respingo:-29@20.83", "brilho:-29@20.96", "suspiro:-33@21.21~0.4", clima="dia", cortes=[(21.02, (540, 1010, 1.45))])
def quintal_():                                                                 # esfrega tudo; o quintal fica brilhando, ele nao
    lp = lambda t: ek(t, 20.70, 20.93); va = lambda t: sen(t * 17); pt = lambda t, k: (40 + (330 * va(t) - 40) * k, -560 + 590 * k)
    def esf(t): a, b = alcance(N, 1.30, *pt(t, .10), -1, 1), alcance(N, 1.30, *pt(t, .36), 1, 1); return P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), expr="bravo", olhar=(.2, .8))
    n = V(N, 540, 1640, 1.30, lambda t: esf(t) if t < T(21.02) else P(be=20, bd=70, ad=-96, frente=(False, True), expr="cansado" if t < T(21.20) else "triste", olhar=(.5, .8), curva=4), sem=2.0, anda=False)
    def sujo(cr, t, d):
        x, y = n.cabeca(t, d)[:2]; [ellipse(cr, x + a, y + b, r, r * .6, hexc("#7A5A48"), stroke=False, alfa=.75) for a, b, r in ((-86, 40, 26), (70, 66, 20), (30, -60, 22))]; B._bolhas(cr, [(x - 60, y - 166, 26), (x - 20, y - 182, 34), (x + 26, y - 172, 26)], (1, 1, 1))
    def f(cr, t, d):
        n.desenhar(cr, t, d)
        if t < T(21.02) - 1e-3: q = lambda k: (540 + pt(t, k)[0], 1640 + pt(t, k)[1]); vassoura71(cr, *q(-.04), *q(1.0)); [circ(cr, *q(k), 40, N["pele"], lw=9) for k in (.10, .36)]; B._bolhas(cr, [(540 + 330 * va(t) + 56 * i, 1770 - 30 * abs(sen(t * 13 + i)), 34 + 12 * (i % 3)) for i in range(-3, 4)], (1, 1, 1))
        else: sujo(cr, t, d)
    return plano(cen(lambda cr, t, d: quintal71(cr, t, d, lp(t)), "#6A5A5A", .72), [lambda cr, t, d: t > T(20.94) and pisca([(130, 1300), (300, 1500), (860, 1330), (980, 1560), (180, 1700), (760, 1720), (900, 990), (330, 720), (700, 760), (70, 1500), (420, 1760), (1010, 1240)], T(20.92), .36, 110)(cr, t, d), f], cam=(540, 1090, 1.0), livre=True)


@pl(21.518, "risadas_criancas:-33@21.54~1.0", "puf_penas:-26@21.87", "plic:-28@22.10", clima="dia", cortes=[(22.06, C0)])
def cedo_():                                                                    # sol la fora, crianca brincando, e ele se joga na cama: 18:00
    cai = lambda t: 900 * (1 - k01(t, 21.74, 21.87) ** 2); q = lambda t: 1 + .10 * math.exp(-max(0, t - T(21.87)) * 9) * math.cos((t - T(21.87)) * 26) * (t > T(21.87)); n = na_cama(N, 540, 1600, 1.16, lambda t: P(expr="surpreso" if t < T(21.87) else "calmo", cab=0))
    def f(cr, t, d):
        if t < T(22.06) - 1e-3:
            cr.save(); cr.translate(540, 1600); cr.scale(1 / q(t), q(t)); cr.translate(-540, -1600)
            if t < T(21.87): cama71(cr, 540, 1600, 1.16, AZUL, None, t); cr.save(); cr.translate(0, -cai(t)); V(N, 540, 1500, 1.16, P(be=140, bd=140, expr="riso", olhar=(0, .6)), sem=2.0, anda=False, sombra=False).desenhar(cr, t, d); cr.restore()
            else: leito(n, 540, 1600, 1.16, AZUL, noite=False)(cr, t, d); [fumaca(q, 1330, T(21.87), .42, 190)(cr, t, d) for q in (190, 890)]
            cr.restore(); [penas71(cr, t, T(21.87), 540 + q * 270, 1010, 6, q, q * .9) for q in (-1, 1)]
        else: janela(cr, 250, 260, 580, 760, vidro="#CFEFFB", cort="#F2C230"); circ(cr, 540, 620, 120, hexc("#FFD65A"), lw=10); [linha(cr, [(540 + 150 * math.cos(a), 620 + 150 * sen(a)), (540 + 196 * math.cos(a), 620 + 196 * sen(a))], hexc("#FFB52E"), 16) for a in [i * .785 + t * .8 for i in range(8)]]; radio71(cr, 540, 1240, 1.45 * bate_(t, 22.06, .12), "18:00", t)
    return plano(DIA, [f], cam=C0, livre=True)


@pl(22.339, "saco_arrasta:-31@22.37~0.35", "plic:-31@22.99", "plic:-31@23.26", clima="noite")
def confere_():                                                                 # por dentro da coberta: ele espia, entra, e procura luz no proprio corpo
    ab = lambda t: ek(t, 22.35, 22.51) * (1 - ek(t, 22.70, 22.82)); n = V(N, 540, 830 + 465 * 1.7, 1.7, lambda t: P(expr="surpreso", olhar=((-.8, .5) if t < T(22.64) else (.8, .5)), cab=8 * sen(t * 5)), sem=2.0, anda=False, sombra=False, idle=.2)
    def f(cr, t, d):
        k = ab(t); ventre_coberta(cr, t, k)
        if k > .05: cr.save(); fresta71(cr, k); cr.clip(); fininho(n, .6)(cr, t, d); cr.restore()
        if t > T(22.75): olhos71(cr, 540, 860, 2.0, t, (0, .9) if t < T(22.99) else (-.9, .7) if t < T(23.26) else (.9, .7), sem=9)
    return plano(f, [], cam=C0)


@pl(23.579, "apito_triste:-35@23.65~0.6", clima="noite")
def nada2_():                                                                   # breu total; os olhos encaram a gente e desistem
    return plano(lambda cr, t, d: ceu_(cr, "#0B0D28", "#12163C"), [lambda cr, t, d: olhos71(cr, 540, 860 + 40 * ek(t, 23.91, 24.25), 2.6 * bate_(t, 23.579, .12, 14), t, (0, .8 * ek(t, 23.89, 24.13)), sem=9, triste=ek(t, 23.86, 24.13), fecha=.35 * ek(t, 23.91, 24.25))], cam=C0)


# ==================================================================== 6. Entao eu perguntei pra minha vo: "O meu pai brilhava?"
COZV = cen(cozinha_vo71, "#6A5A5A", .72)


def _farinha(cr, x, y, s, n=3): [ellipse(cr, x + a * s, y + b * s, r * s, r * .7 * s, (1, 1, 1), stroke=False, alfa=.92) for a, b, r in ((0, 24, 15), (-78, 40, 17), (66, -40, 13))[:n]]


def _vo_mesa(x, s, pose, **k): return V(VO, x, 1600, s, pose, sem=6.0, anda=False, **k)


@pl(24.560, "passos:-31@24.55~0.45", "chinelo:-31@24.77", "puf_penas:-31@24.95~0.3", clima="dentro")
def vo_chega():                                                                 # a vo sovando pao; ele chega e apoia o queixo na mesa
    am = lambda t: max(0, sen(t * 11)); v = _vo_mesa(660, 1.15, lambda t: P(**dict(_maos(VO, 1.15, 74, -318 + 24 * am(t)), expr="feliz", olhar=(0, .8) if t < T(24.94) else (-.8, .4), agacha=16 * am(t), curva=3)))
    n = V(N, ate(-180, 236, 24.525, 24.85), 1740, 1.14, lambda t: P(be=20, bd=20, expr="feliz" if t < T(24.87) else "pensativo", olhar=(.8, -.5)), vira=1, sem=2.0, cad=2.4)
    def f(cr, t, d): v.desenhar(cr, t, d); mesa_farinha(cr); q = am(t); massa(cr, 660, 1334, 1.0, q); [circ(cr, 660 + l * 78, 1268 + 26 * q, 40, VO["pele"], lw=9) for l in (-1, 1)]; [circ(cr, 560 + 40 * i, 1300 - 50 * q - 12 * (i % 3), 9 + 5 * (i % 2), (1, 1, 1), stroke=False, alfa=.8 * (1 - q)) for i in range(7)]; n.desenhar(cr, t, d)
    return plano(COZV, [f], cam=(500, 1080, 1.26), livre=True)


@pl(25.228, "palmas:-30@25.44~0.25", "puf_penas:-28@25.46~0.3", clima="dentro")
def vo_olha():                                                                  # ela para, de farinha no nariz, e bate as maos
    b = lambda t: 1 - .92 * k01(t, 25.39, 25.45) + .8 * k01(t, 25.47, 25.59); v = V(VO, 540, 890 + 610 * 2.0, 2.0, lambda t: P(**dict(_maos(VO, 2.0, 40 + 190 * b(t), -760), expr="feliz" if t > T(25.44) else "surpreso", olhar=(-.8, .4), cab=-7)), sem=6.0, anda=False, idle=.4, sombra=False)
    def f(cr, t, d): fininho(v, .55)(cr, t, d); _farinha(cr, *v.cabeca(t, d)[:2], 2.0); t > T(25.45) and (fumaca(540, 1330, T(25.45), .5, 230)(cr, t, d), papelada(540, 1300, T(25.45), 18, 900, ("#FFFFFF", "#FFF6E4"), 16, .6)(cr, t, d))
    return plano(COZV, [f], cam=C0, livre=True)


@pl(26.16, "pagina:-30@26.18~0.3", "magia_sobe:-31@26.62", "plic:-29@26.95", clima="dentro", cortes=[(26.56, (815, 1130, 1.95))])
def pergunta_vo():                                                              # ele mostra a foto do pai menino; na foto, o menino pisca que nem lampada
    n = V(N, 370, 1000 + 465 * 1.95, 1.95, lambda t: P(**dict(zip(("bd", "ad"), alcance(N, 1.95, 330, -720, 1, 1)), be=16, expr="pensativo", olhar=(.5, -.5), frente=(False, True))), vira=1, sem=2.0, anda=False, fala=1.0, sombra=False); kb = lambda t: (.95 if int((t - T(26.62)) * 11) % 3 else .1) if t > T(26.62) else 0
    kid = V(PAIK, 0, 300, .80, lambda t: P(be=20, bd=20, expr="feliz" if t < T(26.62) else "surpreso", olhar=(0, 0)), sem=3.0, anda=False, sombra=False, idle=.3)
    def f(cr, t, d): fininho(n, .55)(cr, t, d); u = ek(t, 26.16, 26.22); foto71(cr, 815, 1130 + 500 * (1 - u), .98, .06 + .02 * sen(t * 5), lambda cr: brilha(kid, kb(t), 300)(cr, t, d), kb(t), t); circ(cr, 700, 1330 + 500 * (1 - u), 52, N["pele"], lw=9); t > T(26.93) and interroga(cr, 985, 985, .8, pop_(t, 26.93))
    return plano(COZV, [f], cam=C0, livre=True)


# ==================================================================== 7. Ela riu. "Eu tive cinco filhos. Os cinco brilhavam. Um de cada vez."
@pl(27.490, "risadinha:-30@27.56~0.7", "puf_penas:-31@27.83~0.3", clima="dentro")
def ri_():                                                                      # a gargalhada sacode a farinha toda
    r = lambda t: abs(sen(t * 19)); v = _vo_mesa(560, 1.42, lambda t: P(**dict(_maos(VO, 1.42, 96, -470), expr="riso", olhar=(0, 0), curva=-6 + 5 * r(t), cab=-10 + 8 * r(t), peito=1.2 * r(t))), pulo=lambda t, d: 16 * r(t))
    n = V(N, 160, 1790, 1.16, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.8, -.7)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); _farinha(cr, *v.cabeca(t, d)[:2], 1.42); mesa_farinha(cr); massa(cr, 690, 1334, 1.0, .3 * r(t)); [fumaca(q, 1290 - 60 * r(t), T(a), .6, 170)(cr, t, d) for q, a in ((330, 27.56), (850, 27.67), (420, 27.85))]; n.desenhar(cr, t, d)
    return plano(COZV, [f], cam=(560, 960, 1.18), livre=True)


RF = dict(RAFA, camisa=hexc("#E2553F")); FILHOS = (K2, RF, PAIK, K4)


@pl(28.102, "plic:-28@28.57", "plic:-28@28.71", "plic:-28@28.85", "plic:-28@28.99", "choro_bebe:-34@29.19~0.35", clima="sepia")
def cinco_():                                                                   # antigamente: a vo moca e a escadinha de cinco filhos, contada um por um
    ini = (28.57, 28.71, 28.85, 28.99, 29.19); m = V(VOJ, 170, 1650, 1.16, lambda t: P(be=20, bd=20, expr="feliz", olhar=(.7, .2)) if t < T(29.19) else P(be=62, ae=-96, bd=62, ad=-96, frente=(True, True), expr="surpreso" if t < T(29.35) else "cansado", olhar=(.2, .8), curva=5), vira=1, sem=6.0, anda=False)
    ks = [V(L, x, 1650, s, lambda t: P(be=20, bd=20, expr="riso", olhar=(0, 0)), sem=i + 1.0, anda=False) for i, (L, x, s) in enumerate(zip(FILHOS, (420, 620, 800, 950), (1.24, 1.06, .88, .70)))]
    def f(cr, t, d):
        m.desenhar(cr, t, d)
        for a, v in zip(ini, ks):
            k = pop_(t, a)
            if k > .02: x = v.pos(t, d)[0]; cr.save(); cr.translate(x, 1650); cr.scale(2 - k if k > .5 else k, k); cr.translate(-x, -1650); v.desenhar(cr, t, d); cr.restore()
        k = pop_(t, 29.19); k > .02 and (cr.save(), cr.translate(190, 1230), cr.scale(k, k), bebe_colo(cr, 0, 0, 1.0, t), cr.restore(), circ(cr, 285, 1262, 34, VO["pele"], lw=9), circ(cr, 108, 1262, 34, VO["pele"], lw=9))
        c = sum(t >= T(a) for a in ini); c and (lambda q: (cr.save(), cr.translate(540, 470), cr.scale(q, q), texto(cr, str(c), 0, 100, 360, hexc("#E2553F"), contorno=(1, 1, 1), lw=44), cr.restore()))(bate_(t, ini[c - 1], .45, 18))
    return plano(cen(quintal_antigo, "#7A5A3A", .72), [f], cam=C0, livre=True)


def _cinco_cama(t0=0):
    """cinco cabecas na cama comprida. devolve desenho(cr, t, d, acesos, poses)."""
    xs = (118, 330, 542, 754, 962); Ls = (K2, RF, PAIK, K4, dict(PRI, camisa=hexc("#8E7CC9")))
    def des(cr, t, d, ks, ex, so=None, salto=0):
        rrect(cr, -140, 860, 1360, 340, 40, hexc("#6E4A3A"), lw=12); [rrect(cr, x - 104, 960, 208, 190, 60, hexc("#E9E1F2"), lw=9) for x in xs]
        vs = [V(L, x, 1076 + 465 * .74 - salto * ks[i], .74, (lambda e: lambda t: P(expr=e[0], olhar=e[1], cab=6 * sen(t * 5 + x)))(ex[i]), sem=i + 1.0, anda=False, sombra=False, idle=.2) for i, (x, L) in enumerate(zip(xs, Ls))]
        [(v.desenhar if ks[i] < .05 else brilha(v, ks[i], 420, dy=465))(cr, t, d) for i, v in enumerate(vs)]; cama_cinco(cr, 1500); [ks[i] > .05 and (cr.save(), cr.new_path(), cr.rectangle(-140, 1170, 1400, 420), cr.clip(), halo(cr, x, 1130, 380, .5 * ks[i]), cr.restore()) for i, x in enumerate(xs)]; return vs, xs
    return des


@pl(29.62, "magia_sobe:-31@29.74", "plic:-30@29.90", "plic:-30@30.05", "plic:-30@30.21", "plic:-30@30.40", "plic:-30@30.59", clima="noite", cortes=[(30.15, (540, 1090, 1.16))])
def cama5_():                                                                   # a cama comprida: a luz passa de um pro outro, um por vez
    des = _cinco_cama(); ini = 29.66; i_ = lambda t: -1 if t < T(ini) else int((t - T(ini)) / .19) % 8
    jx = lambda t: (0, 1, 2, 3, 4, 3, 2, 1)[i_(t)] if i_(t) >= 0 else -1; m = V(VOJ, 542, 1330, 1.0, lambda t: P(be=20, bd=20, expr="feliz", olhar=((jx(t) - 2) * .45 if jx(t) >= 0 else 0, .7), cab=(jx(t) - 2) * 3 if jx(t) >= 0 else 0), sem=6.0, anda=False, sombra=False)
    def f(cr, t, d): j = jx(t); j >= 0 and raios_luz((118, 330, 542, 754, 962)[j], 1040, .8, gira=.9)(cr, t, d); m.desenhar(cr, t, d); des(cr, t, d, [1.0 if i == j else 0 for i in range(5)], [("riso" if i == j else "calmo", (0, 0)) for i in range(5)], salto=64)
    return plano(cen(quarto_cinco, "#33254A", .72), [escuro(.25), f], cam=C0, livre=True)


@pl(30.60, "suspiro:-32@30.66~0.3", "trovao:-27@31.03~0.5", "choro_crianca:-30@31.47~0.4", clima="noite", cortes=[(30.60, (430, 1040, 1.32)), (31.02, (860, 1040, 1.32)), (31.45, (300, 1040, 1.32))])
def cada_():                                                                    # um de cada vez: quem brilha e o que ta com febre, com medo do trovao, ou machucado; e a vo esta sempre do lado dele
    des = _cinco_cama(); e = lambda t: 0 if t < T(31.02) - 1e-3 else 1 if t < T(31.45) - 1e-3 else 2; qual, vx, ax = (2, 3, 0), (165, 1125, 500), (300, -270, -290)
    def pz(t): q = e(t); b = alcance(VOJ, 1.20, ax[q], -600, 1, 1 if q == 0 else -1); return P(be=16, bd=b[0], ad=b[1], frente=(False, True), expr=("serio", "aliviado", "calmo")[q], olhar=(.8, .3), inclina=5)
    ini_ = (30.60, 31.02, 31.45); ms = [V(VOJ, (lambda q: lambda t, d: vx[q] + (-1 if q == 0 else 1) * 330 * (1 - ek(t, ini_[q], ini_[q] + .17)))(q), 1760, 1.20, pz, vira=1 if q == 0 else -1, sem=6.0, anda=False, sombra=False) for q in range(3)]
    def f(cr, t, d):
        q = e(t); j = qual[q]; ex = [("calmo", (0, 0))] * 5; ex[j] = (("cansado", (-.7, 0)), ("medo", (.9, -.2)), ("choro", (.9, 0)))[q]; vs, xs = des(cr, t, d, [1.0 if i == j else 0 for i in range(5)], ex); v = vs[j]; x, y = v.cabeca(t, d)[:2]
        if q == 0: paninho(cr, v, t, d); febrometro(cr, x + 14, y + 50, .66, -.45)
        if q == 2: [(cr.save(), cr.translate(x - 30, y - 62), cr.rotate(a), rrect(cr, -38, -12, 76, 24, 9, hexc("#F7D9B0"), lw=6), cr.restore()) for a in (.75, -.75)]
        iluminado(ms[q].desenhar, .5)(cr, t, d)
    def lampejo(cr, t, d):
        if T(31.02) - 1e-3 < t < T(31.22): cr.set_source_rgba(.95, .97, 1, .55 * (int((t - T(31.02)) * 18) % 2 == 0)); cr.paint(); raio71(cr, 540, 445, .95)
    return plano(cen(quarto_cinco, "#33254A", .72), [escuro(.25), lampejo, f], cam=C0, livre=True)


# ==================================================================== 8. Eu nao entendi nada
@pl(31.9, "toc_balao:-29@32.05", "toc_balao:-29@32.12", "toc_balao:-28@32.22", "boing:-29@32.60~0.35", clima="dentro", cortes=[(32.47, (540, 950, 1.42))])
def nada3_():                                                                   # cara de duvida; a vo carimba farinha no nariz dele
    n = V(N, 540, 960 + 465 * 1.9, 1.9, lambda t: P(**dict(COCA, expr="pensativo", olhar=(.6 * sen(t * 5), -.7), cab=10 * sen(t * 4))) if t < T(32.47) else P(be=14, bd=14, expr="surpreso", olhar=(0, .9), cab=-9 * math.exp(-max(0, t - T(32.60)) * 7) * (t > T(32.60))), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        fininho(n, .55)(cr, t, d); x, y = n.cabeca(t, d)[:2]
        if t < T(32.47) - 1e-3: [interroga(cr, 540 + a, b, s_, pop_(t, i) * (1 + .05 * sen(t * 13 + a))) for a, b, s_, i in ((-330, 620, 1.1, 32.05), (330, 560, 1.3, 32.12), (30, 420, 1.0, 32.22))]
        else: u = ek(t, 32.47, 32.60) - .8 * ek(t, 32.78, 32.98); t > T(32.59) and circ(cr, x, y + 42, 34, (1, 1, 1), stroke=False); braco_entra(cr, 1400, 1500, 1160 - 470 * u, 1130 - 60 * u, VO["camisa"], VO["pele"], 130, .5, True); t > T(32.60) and riscos(x, y + 42, T(32.60), .26, 9, 66, 120, (1, 1, 1), 11)(cr, t, d)
    return plano(COZV, [f], cam=C0, livre=True)


# ==================================================================== 9. Naquela semana, a Lara perdeu o medo de escuro. E o brilho dela foi sumindo
@pl(33.340, "relogio_tique:-30@33.33~0.8", "plic:-31@33.52", "plic:-31@33.70", "plic:-31@34.06", clima="noite")
def dias_():                                                                    # sol, lua, sol, lua: a semana passa e a janela brilha menos a cada noite
    fs = lambda t: 2.0 * k01(t, 33.283, 34.41) + .02; return plano(cen(lambda cr, t, d: casa_dias(cr, fs(t), 1.0 - .30 * fs(t), 1 + int(fs(t) * 2)), "#3A4270", .72), [], cam=C0)


@pl(34.407, "coracao:-31@34.50~0.25", "passos:-30@35.08~0.35", "ov_interruptor:-24@35.42", "risadinha:-31@35.51~0.3", clima="noite", cortes=[(35.42, (600, 1080, 1.32))])
def monstro_():                                                                 # ela encara o monstro do canto; acende a luz: era o cabideiro
    luz = lambda t: 1.0 if t >= T(35.42) - 1e-3 else 0.0; ps = lambda t: P(**dict(_maos(LARA, 1.25, 40, -330), expr="medo", olhar=(.9, -.4), cab=3 * sen(t * 40))) if t < T(35.06) else P(be=24, bd=34, expr="bravo", olhar=(.9, -.3)) if t < T(35.39) else P(be=60, ae=-110, bd=108, ad=-60, frente=(True, True), expr="riso", olhar=(.2, -.2), cab=7 * sen(t * 12))
    l = V(LARA, ate(215, 430, 35.06, 35.37), 1700, 1.25, ps, vira=1, sem=1.0, cad=2.6)
    def f(cr, t, d):
        k = luz(t)
        if k: clarao(540, 500, 1500, .75, (1, .93, .70))(cr, t, d)
        cabideiro(cr, 800, 1560, 1.18, k); (brilha(l, .55, 420) if not k else l.desenhar)(cr, t, d)
        if t < T(35.06): x, y = l.pos(t, d)[:2]; urso71(cr, x, y - 372, .80, .05 * sen(t * 40)); [circ(cr, x + q * 46, y - 392, 34, LARA["pele"], lw=8) for q in (-1, 1)]
        if k: x, y = l.cabeca(t, d)[:2]; ellipse(cr, x, y - 104, 176, 30, hexc("#3A3648"), lw=11); rrect(cr, x - 100, y - 226, 200, 128, 36, hexc("#3A3648"), lw=11); rrect(cr, x - 100, y - 132, 200, 26, 6, hexc("#E2553F"), lw=8)
    return plano(lambda cr, t, d: (cen(lambda cr, t, d: quarto71(cr, t, d), "#23285E", .72))(cr, t, d), [f], cam=C0, livre=True)


@pl(36., "asas_passaro:-34@36.39~0.4", "desliga:-27@37.02", clima="noite", cortes=[(36.81, (812, 1000, 1.62))])
def some_():                                                                    # dormindo tranquila, ela pisca e apaga; as mariposas vao embora
    k = lambda t: .80 if t < T(36.29) else 0.0 if t > T(37.02) else (.62 if int((t - T(36.29)) * 13) % 2 else .16); n = na_cama(N, 262, 1540, .90, lambda t: P(expr="surpreso", olhar=(.95, 0))); l = na_cama(LARA, 812, 1540, .90, lambda t: P(expr="calmo", cab=8), sem=1.0, idle=.1)
    fuga = lambda cr, t, d: (lambda u: [mariposa(cr, 812 + 230 * math.cos(i * 1.3 + t * 2) * (1 + 1.6 * u), 850 - 60 * abs(sen(t * 6 + i)) - 620 * u - 40 * i * u, 1.0, t, i) for i in range(5)])(ek(t, 36.95, 37.54))
    return plano(NOITE, [leito(n, 262, 1540, .90, AZUL), leito(l, 812, 1540, .90, ROSA, k, 760, coberta=lambda t: 1 + .05 * sen(t * 3.2)), fuga, lambda cr, t, d: t > T(37.16) and zzz(890, 900, .9, 2)(cr, t, d)], cam=(540, 1000, 1.0), livre=True)


# ==================================================================== 10. E na sexta eu fiquei doente. Quarenta de febre
@pl(37.600, "pagina:-29@37.80~0.3", "carimbo:-28@37.90", "suspiro:-31@38.60~0.4", "fritura:-29@39.12~0.24", clima="dentro", cortes=[(38.43, C0), (38.98, (560, 960, 1.62))])
def doente_():                                                                  # a folhinha vira quinta -> sexta; na cama, ele murcho, termometro na boca; a mao da mae na testa
    n = na_cama(N, 560, 1660, 1.36, lambda t: P(expr="cansado", olhar=(-.2, -.3), cab=4 * sen(t * 3) + 3.2 * sen(t * 46)), corar=1.0); tr_ = lambda t: 7 * sen(t * 52)
    def f(cr, t, d):
        if t < T(38.43) - 1e-3:
            u = ek(t, 37.74, 38.02); w = max(0, t - T(37.90)); cr.save(); cr.translate(540, 500); cr.rotate(.13 * math.exp(-2.2 * w) * sen(w * 15) * (t > T(37.90))); folhinha71(cr, 0, 400, 2.5 * bate_(t, 37.90, .05), "SEXTA", 0); cr.restore()
            if u < 1: cr.save(); cr.translate(540 - 700 * u * u, 900 + 900 * u * u); cr.rotate(-1.3 * u); folhinha71(cr, 0, 0, 2.5, "QUINTA", 0); cr.restore()
            return
        cr.save(); cr.translate(tr_(t), 0); leito(n, 560, 1660, 1.36, AZUL, noite=False)(cr, t, d); cr.restore(); x, y = n.cabeca(t, d)[:2]; x += tr_(t); vapor(x, y - 190, T(38.43) - 1, 3, 230, 230, 22)(cr, t, d); [ellipse(cr, x + q * 92, y + 44, 34, 22, hexc("#EE4B3E"), stroke=False, alfa=.55) for q in (-1, 1)]; febrometro(cr, x + 20, y + 78, 1.15, -.42 + .06 * sen(t * 9)); u = ek(t, 38.99, 39.11) * (1 - .52 * ek(t, 39.21, 39.28)); fumaca(x + 40, y - 120, T(39.12), .34, 120)(cr, t, d)
        u > .01 and braco_entra(cr, 1350, 500, 1350 + (x + 40 - 1350) * u, 500 + (y - 92 - 500) * u, MAE["camisa"], MAE["pele"], 120, .55)
    return plano(DIA, [f], cam=C0, livre=True)


@pl(39.367, "ov_corrida:-29@39.40~0.35", "fritura:-27@39.98~0.55", clima="dentro", cortes=[(39.92, (735, 960, 1.5))])
def quarenta_():                                                                # o termometro dispara; da pra fritar ovo na testa dele
    tp = lambda t: 36.5 + 3.5 * ek(t, 39.39, 39.84); n = V(N, 735, 1110 + 465 * 2.1, 2.1, lambda t: P(be=8, bd=8, expr="tonto", olhar=(-.4, -.8), cab=4 * sen(t * 9)), sem=2.0, anda=False, sombra=False, corar=1.0)
    def f(cr, t, d): fininho(n, .5)(cr, t, d); x, y = n.cabeca(t, d)[:2]; [ellipse(cr, x + q * 180, y + 90, 62, 40, hexc("#EE4B3E"), stroke=False, alfa=.6) for q in (-1, 1)]; k = pop_(t, 39.94); k > .02 and (cr.save(), cr.translate(x, y - 190), cr.scale(k, k), ovo71(cr, 0, 0, 2.1, t), cr.restore(), vapor(x, y - 260, T(40.0), 3, 120, 260, 20)(cr, t, d)); t < T(39.92) - 1e-3 and termometro71(cr, 190, 1300, 1.02 + .02 * sen(t * 40) * (t > T(39.84)), tp(t), 0, t)
    return plano(cen(raios("#F2A08A", "#F7BBA4", 735, 1000), "#8A4A3A", .72), [f], cam=C0, livre=True)


# ==================================================================== 11. De madrugada, eu acordei com uma luz na cara. Falei: "Apaga isso, Lara."
@pl(40.690, "noite_grilos:-34@40.65~0.6", "plic:-28@40.90", clima="noite")
def tres_horas(): return plano(cen(lambda cr, t, d: (quarto71(cr, t, d), rrect(cr, -100, 1180, 1300, 900, 0, hexc("#4C3A62"), lw=12), rrect(cr, -100, 1180, 1300, 60, 0, hexc("#5E4A78"), lw=10)), "#23285E", .72), [escuro(.45, [(540, 960, 700, .7)]), lambda cr, t, d: (lambda v: (cr.save(), cr.translate(540, 1200), cr.rotate(.035 * v * sen(t * 60)), cr.translate(-540, -1200 - 26 * v * abs(sen(t * 30))), radio71(cr, 540, 1000, 1.55 * bate_(t, 40.90, .07), "2:59" if t < T(40.90) else "3:00", t), cr.restore()))(math.exp(-3 * (t - T(40.90))) if t > T(40.90) else 0), mariposas((540, 960), 3, 420, 190, 1.5)], cam=C0)          # 2:59 vira 3:00


def _clarao71(k): return lambda cr, t, d: (cr.set_source_rgba(*hexc("#F6FFC0"), val(k, t)), cr.paint())


@pl(41.474, "magia_sobe:-28@41.63", "whoosh:-31@42.18", clima="noite", cortes=[(42.14, C0)])
def acorda_():                                                                  # as palpebras abrem e so tem luz; ele tapa a cara com o braco
    ab = lambda t: max(.0, ek(t, 41.59, 41.80) * .75 - .6 * ek(t, 41.84, 41.91) + .85 * ek(t, 41.95, 42.04)); n = na_cama(N, 540, 1700, 1.62, lambda t: P(expr="bravo", olhar=(0, .3), cab=5 * sen(t * 5)))
    def f(cr, t, d):
        if t < T(42.14) - 1e-3:
            raios("#F4FFB0", "#FFFFFF", 540, 1000, .9)(cr, t, d); halo(cr, 540, 1000, 900, 1, "#FFFFFF"); h = 1150 * ab(t)
            for q in (-1, 1): cr.new_path(); cr.move_to(-60, 960 + q * 1400); cr.line_to(-60, 960); cr.curve_to(240, 960 + q * h, 840, 960 + q * h, 1140, 960); cr.line_to(1140, 960 + q * 1400); cr.close_path(); B.fill_stroke(cr, esc(N["pele"], .62), lw=22)
        else:
            leito(n, 540, 1700, 1.62, AZUL, .001, maos=False)(cr, t, d); x, y = n.cabeca(t, d)[:2]; u = ek(t, 42.18, 42.40); halo(cr, 540, 1560, 1250, .95); braco_entra(cr, 1010, 1500, 1010 - 410 * u, 1500 - (1500 - y + 14) * u, N["camisa"], N["pele"], 128, .58)
    return plano(NOITE, [f], cam=C0, livre=True)


@pl(43.18, "whoosh:-27@44.28", "puf_penas:-26@44.58~0.35", clima="noite", cortes=[(43.93, (520, 960, 1.35))])
def apaga_isso():                                                               # de olho fechado, ele reclama e joga o travesseiro pro lado da Lara
    n = na_cama(N, 440, 1700, 1.62, lambda t: P(expr="sono", olhar=(0, 0), cab=7 * sen(t * 6) + 9 * ek(t, 44.21, 44.33)), fala=1.0)
    def f(cr, t, d):
        leito(n, 440, 1700, 1.62, AZUL, .001)(cr, t, d); halo(cr, 440, 1620, 1250, .95); u = k01(t, 44.26, 44.54); v = ek(t, 44.05, 44.26)
        if v > 0 and u < 1: travesseiro(cr, 660 + 40 * v + 900 * u, 1180 - 420 * v + 260 * u * u - 160 * u, 1.05, 3.5 * u + .2 * v); u <= 0 and circ(cr, 640 + 40 * v, 1290 - 420 * v, 52, N["pele"], lw=9)
        elif u >= 1: pass
    return plano(NOITE, [f], cam=C0, livre=True)


# ==================================================================== 12. Mas a Lara tava dormindo. Apagada
@pl(44.770, "puf_penas:-29@44.76~0.3", "ronco:-31@45.0~0.6", "plic:-28@46.42", "plic:-28@46.70", clima="noite", cortes=[(45.49, (600, 900, 1.5)), (46.18, (640, 860, 1.62))])
def apagada_():                                                                 # o travesseiro cai na testa dela e ela nem se mexe; o dedo (aceso) cutuca a cara dela que nem interruptor: nada
    l = na_cama(LARA, 600, 1664, 1.60, lambda t: P(expr="calmo", cab=10 - 5 * sum(math.exp(-max(0, t - T(a)) * 14) * (t > T(a)) for a in (46.42, 46.70))), sem=1.0, idle=.1)
    def f(cr, t, d):
        leito(l, 600, 1664, 1.60, ROSA, coberta=lambda t: 1 + .04 * sen(t * 5))(cr, t, d); x, y = l.cabeca(t, d)[:2]; q = math.exp(-max(0, t) * 12); v = ek(t, 45.80, 46.12)
        v < 1 and travesseiro(cr, x - 30 - 60 * q - 420 * v, y - 128 - 90 * q + 420 * v * v, 1.10, -.20 - .5 * q - 1.2 * v, True)
        if t < T(46.18) - 1e-3: zzz(x + 210, y - 60, 1.3, 2, -.6)(cr, t, d); halo(cr, -160, 1300, 640, .62)
        else:
            u = .55 + .45 * (ek(t, 46.24, 46.42) - .55 * ek(t, 46.48, 46.58) + .55 * ek(t, 46.60, 46.70) - .5 * ek(t, 46.76, 46.90)); px, py = x - 120 - 420 * (1 - u) * 2.2, y + 62 + 120 * (1 - u); halo(cr, px, py, 330, .75); aceso(lambda cr, t, d: braco_entra(cr, -200, 1500, px, py, N["camisa"], N["pele"], 118, .5, True), 1.0)(cr, t, d); zzz(x + 200, y - 70, 1.0, 2, -.6)(cr, t, d)
    return plano(NOITE, [f], cam=C0, livre=True)


# ==================================================================== 13. A luz era minha. Do pe ate o cabelo
@pl(47.130, "magia_sobe:-26@47.21", "brilho:-29@47.54", clima="noite", cortes=[(47.52, C0)])
def mao_acesa():                                                                # a mesma mao contra o teto, agora acesa; e o reflexo dela no olho dele
    v = lambda t: math.cos(3.1416 * ek(t, 47.29, 47.42)); ol = olhao(N, lambda t: (.05 * sen(t * 30), -.05), abre=1.0, reflexo=lambda cr, t: (ceu_(cr, "#131741", "#1B2050"), cr.save(), cr.scale(.40, .40), _mao_pov(cr, 0, 190, 1.25, t, 1.0), cr.restore()))
    def f(cr, t, d):
        if t < T(47.52) - 1e-3: cen(teto71, "#131741", .72)(cr, t, d); raios_luz(540, 900, .9)(cr, t, d); _mao_pov(cr, 540, 1040 + 300 * (1 - ek(t, 47.13, 47.28)), 1.62, t, 1.0, v(t), 3.14 + .05 * sen(t * 6), leque=.10 + .03 * sen(t * 12))
        else: ol(cr, t, d)
    return plano(f, [], cam=C0)


@pl(48.174, "pop:-27@48.46", clima="noite")
def pe_aceso():                                                                 # o pe sai da coberta, aceso ate o dedinho
    def f(cr, t, d): u = ek(t, 48.23, 48.44); raios_luz(540, 860, .9)(cr, t, d); halo(cr, 540, 900, 900, .9 * u); aceso(lambda cr, t, d: pezao(cr, 540, 1040 + 620 * (1 - u), 1.55, t, N["pele"]), 1.0)(cr, t, d); c = mix(hexc(AZUL), hexc("#23275E"), .30); cr.new_path(); cr.move_to(-60, 1330); cr.curve_to(260, 1220, 800, 1220, 1140, 1330); cr.line_to(1140, 2000); cr.line_to(-60, 2000); cr.close_path(); B.fill_stroke(cr, c, lw=13); [estrela_(cr, x, y, 34, "#FFFFFF", x, 6) for x, y in ((150, 1500), (420, 1600), (700, 1480), (960, 1620), (560, 1780), (240, 1760))]
    return plano(NOITE, [f], cam=C0, livre=True)


@pl(48.749, "coro_anjo:-32@48.84~0.7", "asas_passaro:-37@49.19~0.4", clima="noite", cortes=[(49.11, (540, 850, 1.72))])
def inteiro_():                                                                 # sentado na cama, ele inteiro brilha; as mariposas agora sao dele
    n = na_cama(N, 540, 1420, 1.22, lambda t: P(**dict(_maos(N, 1.22, 205, -470), expr="surpreso", olhar=((-.8, .6) if t < T(49.00) else (.8, .6)) if t < T(49.11) else (0, -.9))), idle=.3)
    def f(cr, t, d): raios_luz(540, 860, 1.0)(cr, t, d); leito(n, 540, 1600, 1.22, AZUL, lambda t: .94 + .06 * sen(t * 18), 900, coberta=.15, maos=False)(cr, t, d); x, y = n.cabeca(t, d)[:2]; t > T(49.11) and pisca([(x - 130, y - 110), (x - 40, y - 175), (x + 70, y - 160), (x + 150, y - 90), (x + 10, y - 120)], T(49.12), .26, 58, (1, 1, .8))(cr, t, d); mariposas((x, y - 20), 5, 260, 100, 1.1)(cr, t, d)
    return plano(NOITE, [f], cam=C0, livre=True)


# ==================================================================== 14. A minha mae segurava uma mao. O meu pai segurava a outra. Os dois sem dormir
def _vela(L, lado, pose, s=1.10):
    """pai ou mae sentado na cadeira do lado da cama. lado 1 = direita."""
    x = 540 + lado * 395; return x, V(L, x, 1740, s, pose, vira=-lado, sem=1.0 if lado > 0 else 4.0, anda=False, idle=.35)


def _bracinho(cr, lado, t, x0, y0, x1, y1, k=.95): aceso(lambda cr, t, d: (B._tubo(cr, [(x0, y0), (x1, y1)], 62, N["pele"]), B._tubo(cr, [(x0, y0), (x0 + (x1 - x0) * .42, y0 + (y1 - y0) * .42)], 84, N["camisa"], brilho=.2), circ(cr, x1, y1, 40, N["pele"], lw=9)), k)(cr, t, 1)


def _cabeceira(quem, bx, ex, ini, hits):
    """a cama no meio, um adulto na cadeira segurando a mao acesa."""
    lado = 1 if quem is MAE else -1; ax = bx + lado * 430; hx, hy = bx + lado * 235, 1236
    n = na_cama(N, bx, 1600, 1.12, lambda t: P(expr=ex[0], olhar=(lado * .8, .1), cab=lado * 6)); a, b = [alcance(quem, 1.12, (hx - ax) + q * 26, hy - 1740 + 14 * q, q, -lado, agacha=76) for q in (-1, 1)]
    vem = lambda t: lado * 620 * (1 - ek(t, ini, ini + .24)); pu = lambda t: sum(math.exp(-6.5 * (t - T(h))) for h in hits if t >= T(h)); faz = lambda t: 13 * sen(t * 9) * (t > T(ini + .3))
    m = V(quem, lambda t, d: ax + vem(t), 1740, 1.12, lambda t: P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), agacha=76, expr=ex[1], olhar=(.8, .3), cab=5 + 3 * sen(t * 3) + 4 * pu(t)), vira=-lado, sem=1.0, anda=False, idle=.2)
    def f(cr, t, d):
        q_ = pu(t); raios_luz(bx, 990, .55 + .75 * q_, gira=.55)(cr, t, d); cadeira_mad(cr, ax + vem(t), 1740, 1.0); leito(n, bx, 1600, 1.12, AZUL, .86 + .14 * min(1, q_), 820 + 260 * q_, maos=False)(cr, t, d); _bracinho(cr, lado, t, bx + lado * 112, 1122, hx, hy); poeira = fumaca(ax + lado * 60, 1740, T(ini + .20), .34, 110); poeira(cr, t, d); iluminado(m.desenhar, .55)(cr, t, d); pl_ = mix(quem["pele"], hexc(NEON), .22)
        if abs(vem(t)) > 40: return
        cr.save(); cr.translate(faz(t) * lado, faz(t) * .5); B._tubo(cr, [(hx + lado * 30, hy + 30), (hx - lado * 16, hy + 14)], 74, pl_); [linha(cr, [(hx - lado * 34 + 0, hy - 4 + 18 * i), (hx + lado * 8, hy + 2 + 18 * i)], esc(pl_, .3), 6) for i in range(3)]; cr.restore()
    return f


@pl(49.890, "saco_arrasta:-30@49.92~0.22", "coracao:-29@50.48~0.3", "coracao:-29@50.90~0.3", "coracao:-31@51.30~0.18", clima="noite", cortes=[(50.45, (655, 1200, 2.25))])
def mae_mao(): return plano(NOITE, [_cabeceira(MAE, 420, ("cansado", "sorri_cansado"), 49.89, (50.48, 50.90, 51.30))], cam=C0, livre=True)          # a mae sentada do lado, segurando a mao acesa


@pl(51.48, "saco_arrasta:-30@51.51~0.22", "coracao:-29@52.03~0.3", "coracao:-29@52.44~0.3", "coracao:-31@52.84~0.25", clima="noite", cortes=[(51.99, (425, 1200, 2.25))])
def pai_mao(): return plano(NOITE, [_cabeceira(PAI, 660, ("feliz", "sorri_cansado"), 51.48, (52.03, 52.44, 52.84))], cam=C0, livre=True)          # do outro lado, o pai


@pl(53.113, "relogio_tique:-30@53.16~0.7", "plic:-29@54.09", clima="noite", cortes=[(53.81, (165, 1080, 2.0))])
def sem_dormir():                                                               # os dois na cadeira, o relogio correndo, a cabeca do pai despencando de sono
    n = na_cama(N, 540, 1580, .98, P(expr="calmo", cab=4)); cai = lambda t: 26 * ek(t, 53.77, 54.02) * (1 - ek(t, 54.07, 54.15)); hr = lambda t: 1 + 3.9 * k01(t, 53.113, 53.80)
    p = V(PAI, 150, 1740, 1.06, lambda t: P(be=20, bd=66, ad=-20, frente=(False, True), agacha=76, expr="cansado" if t < T(53.79) else "sono" if t < T(54.09) else "surpreso", olhar=(.6, .3), cab=6 + cai(t), curva=cai(t) * .3), vira=1, sem=4.0, anda=False, idle=.2); m = V(MAE, 930, 1740, 1.06, lambda t: P(be=20, bd=66, ad=-20, frente=(False, True), agacha=76, expr="cansado", olhar=(.6, .3), cab=5 + 3 * sen(t * 3)), vira=-1, sem=1.0, anda=False, idle=.2)
    def f(cr, t, d):
        raios_luz(540, 1030, .5, gira=.25)(cr, t, d); [cadeira_mad(cr, x, 1740, 1.0) for x in (150, 930)]; leito(n, 540, 1580, .98, AZUL, .92, 820, maos=False)(cr, t, d); _bracinho(cr, 1, t, 636, 1150, 772, 1250); _bracinho(cr, -1, t, 444, 1150, 308, 1250); iluminado(p.desenhar, .5)(cr, t, d); iluminado(m.desenhar, .5)(cr, t, d); [S.caneca(cr, x, 1800, .62, 0, x > 500, c, "", 0, t) for x, c in ((330, "#E2553F"), (760, "#4FA3E3"))]
    return plano(cen(lambda cr, t, d: (quarto71(cr, t, d), S67.relogio(cr, 800, 420, 130, hr(t), 0, "#E2553F")), "#23285E", .72), [f], cam=C0, livre=True)


# ==================================================================== 15. Ai eu entendi. Nao brilha o mais amado. Brilha quem ta precisando mais
@pl(54.570, "plic:-31@54.67", "plic:-31@54.87", "magia_sobe:-29@54.94", clima="noite", cortes=[(54.93, (540, 1000, 1.0))])
def entendi_():                                                                 # no olho dele, os cinco filhos da vo, um aceso por vez; a ficha cai
    des = _cinco_cama(); j = lambda t: int(max(0, t - T(54.58)) / .13) % 5; ol = olhao(N, lambda t: (.04 * sen(t * 30), -.05), abre=1.0, reflexo=lambda cr, t: (ceu_(cr, "#3A2C4E", "#2E2342"), cr.save(), cr.scale(.33, .33), cr.translate(-540, -1120), des(cr, t, 1, [1.0 if i == j(t) else 0 for i in range(5)], [("calmo", (0, 0))] * 5), cr.restore()))
    n = na_cama(N, 540, 1660, 1.62, lambda t: P(expr="surpreso" if t < T(55.13) else "feliz", olhar=((-.9, 0) if t < T(55.13) else (.9, 0)) if t < T(55.33) else (0, 0), cab=4 * sen(t * 4)))
    def f(cr, t, d):
        if t < T(54.93) - 1e-3: ol(cr, t, d)
        else: NOITE(cr, t, d); raios_luz(540, 780, 1.0)(cr, t, d); leito(n, 540, 1660, 1.62, AZUL, 1.0, 1000)(cr, t, d); mariposas((540, 760), 5, 330, 130, 1.3)(cr, t, d)
    return plano(f, [], cam=C0)


@pl(55.556, "encaixe:-30@55.81", "linha_puxao:-31@56.15", "impacto:-28@56.35", "pop:-29@56.54", clima="noite", cortes=[(56.35, (540, 1130, 1.18))])
def podio_():                                                                   # o podio do MAIS AMADO nao acende ninguem; a faixa cai, o podio desce, fica todo mundo igual
    k = lambda t: ek(t, 56.21, 56.35); h = lambda i, t: (210, 340, 150)[i] + (190 - (210, 340, 150)[i]) * k(t); xs = (240, 540, 840)
    vs = [V(L, x, (lambda i: lambda t, d: 1560 - h(i, t))(i), .98, (lambda i: lambda t: P(**dict(CINTURA, expr="feliz", olhar=(0, 0))) if i == 1 and t < T(55.95) else P(be=20, bd=20, expr=("serio", "surpreso", "serio")[i] if t < T(56.41) else "riso", olhar=((.8, -.4), (0, .6), (-.8, -.4))[i] if t < T(56.41) else (0, 0)))(i), sem=i + 1.0, anda=False) for i, (L, x) in enumerate(zip((N, LARA, RAFA), xs))]
    def f(cr, t, d):
        cai = max(0, t - T(56.15)); t < T(56.35) - 1e-3 and faixa_texto(cr, 540, 470, 760, "O MAIS AMADO", min(1, 5.5 * cai * cai + .0 * cai) if cai > 0 else 0); podio71(cr, 540, 1560, 1.0, k(t)); [v.desenhar(cr, t, d) for v in vs]
        if t > T(56.48): q = pop_(t, 56.51); [coracao71(cr, x, 1560 - h(i, t) - 800 + 12 * sen(t * 8 + i), 1.05 * q) for i, x in enumerate(xs)]
        T(56.35) <= t and [fumaca(x, 1600, T(56.35), .45, 150)(cr, t, d) for x in (90, 990)]
    return plano(cen(raios("#2E3478", "#3C4590", 540, 900), "#1E2250", .72), [f], cam=C0, livre=True)


@pl(57.143, "brilho:-30@57.21", "choro_bebe:-31@57.64~0.35", "latido:-31@58.02~0.3", "magia_sobe:-29@58.39", clima="noite", cortes=[(57.59, C0), (57.90, C0), (58.39, (540, 1010, 1.0))])
def precisa_():                                                                 # quem brilha: o de perna quebrada, o bebe chorando, o cachorro da patinha; e tem alguem do lado de cada um
    z = V(RAFA, 380, 1580, 1.42, lambda t: P(be=20, bd=20, expr="aliviado", olhar=(.7, 0), agacha=96), sem=1.0, anda=False, sombra=False); mz = V(CD, 880, 1690, 1.12, lambda t: P(**dict(_maos(CD, 1.12, 90, -500), expr="feliz", olhar=(.8, .4))), vira=-1, sem=2.0, anda=False)
    pb = V(VD, 540, 1700, 1.38, lambda t: P(be=62, ae=-96, bd=62, ad=-96, frente=(True, True), expr="calmo", cab=8 * sen(t * 8), curva=4), sem=3.0, anda=False); lo = V(LEO, 250, 1690, 1.30, lambda t: P(be=20, bd=86, ad=-20, frente=(False, True), expr="aliviado", olhar=(.8, .2), inclina=10), vira=1, sem=4.0, anda=False)
    rua = _janelas((58.0, 58.0, 58.0, 58.0, 58.0), alguem=True)
    def f(cr, t, d):
        if t < T(57.59) - 1e-3: cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), LN, .72)(cr, t, d); escuro(.62, [(420, 1200, 700, .7)])(cr, t, d); S.sofa12(cr, 60, 1650, 1.02); brilha(z, 1.0, 560, dy=430)(cr, t, d); aceso(lambda cr, t, d: gesso71(cr, 470, 1450, 1.2), .9)(cr, t, d); iluminado(mz.desenhar, .5)(cr, t, d); ellipse(cr, 772, 1130, 86, 26, (1, 1, 1), lw=9); rrect(cr, 700, 1130, 144, 66, 30, hexc("#4FA3E3"), lw=10); vapor(772, 1116, 0, 2, 60, 150, 14)(cr, t, d)
        elif t < T(57.90) - 1e-3: cen(quarto_cinco, "#33254A", .72)(cr, t, d); escuro(.35)(cr, t, d); iluminado(pb.desenhar, .18)(cr, t, d); halo(cr, 540, 1190, 460, .85); aceso(lambda cr, t, d: bebe_colo(cr, 520, 1190, 1.75, t), 1.0)(cr, t, d); [circ(cr, 540 + q * 150, 1262, 46, mix(VD["pele"], hexc(NEON), .25), lw=9) for q in (-1, 1)]; notas(800, 960, 3, "#FFFFFF", 260, 340)(cr, t, d)
        elif t < T(58.39) - 1e-3: cen(sala_leo, "#33254A", .72)(cr, t, d); escuro(.35)(cr, t, d); raios_luz(680, 1160, .8)(cr, t, d); trono_cao(cr, 690, 1520, 1.08); cao71(cr, 690, 1450, 1.62, t, 1.0, -1, expr="triste", olhar=(.4, .3), cab=5 * sen(t * 5)); iluminado(lo.desenhar, .6)(cr, t, d)
        else: cen(rua, "#1E2250", .72)(cr, t, d); raios_luz(535, 700, .5, n=8)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 16. De manha a febre passou, e eu apaguei. Nunca fiquei tao feliz de ficar no escuro
@pl(59.210, "canarinho:-32@59.23~0.6", "ov_corrida:-33@59.96~0.25", clima="dia", cortes=[(59.93, C0)])
def manha_():                                                                   # amanhece com os dois dormindo na cadeira; o termometro desce
    n = na_cama(N, 540, 1580, .98, P(expr="calmo", cab=4)); p = V(PAI, 150, 1740, 1.06, lambda t: P(be=10, bd=30, agacha=76, expr="sono", cab=-16 + 3 * sen(t * 5), curva=-6), vira=1, sem=4.0, anda=False, idle=.3); m = V(MAE, 930, 1740, 1.06, lambda t: P(be=20, bd=60, ad=-30, frente=(False, True), agacha=80, expr="calmo", cab=18 + 2 * sen(t * 4), curva=12), vira=-1, sem=1.0, anda=False, idle=.3); tp = lambda t: 40 - 3.5 * ek(t, 59.96, 60.24)
    g = V(N, 735, 1110 + 465 * 2.1, 2.1, lambda t: P(be=8, bd=8, expr="tonto" if t < T(60.16) else "aliviado", olhar=(-.6, 0), cab=4 * sen(t * 5)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(59.93) - 1e-3: DIA(cr, t, d); [cadeira_mad(cr, x, 1740, 1.0, noite=False) for x in (150, 930)]; leito(n, 540, 1580, .98, AZUL, .55, 600, noite=False)(cr, t, d); p.desenhar(cr, t, d); m.desenhar(cr, t, d); raios_luz(560, 540, .7, "#FFE9A0", 10, 1500, .16)(cr, t, d); zzz(230, 960, 1.0, 2, -1)(cr, t, d); zzz(860, 1010, .8, 2, -.6)(cr, t, d)
        else: cen(raios("#8FD8E8", "#A9E4F0", 735, 1000), "#3A6A7A", .72)(cr, t, d); fininho(brilha(g, .8, 700, dy=465), .5)(cr, t, d); termometro71(cr, 190, 1300, 1.02, tp(t), 0, t)
    return plano(None, [f], cam=C0, livre=True)


@pl(60.842, "desliga:-26@61.05", clima="dia")
def apaguei_():                                                                 # sentado na cama, a luz dele desliga; ele comemora
    k = lambda t: .9 if t < T(60.94) else (.7 if int((t - T(60.94)) * 22) % 2 else .2) if t < T(61.05) else 0.0; n = na_cama(N, 540, 1430, 1.30, lambda t: P(**dict(_maos(N, 1.30, 200, -500), expr="surpreso", olhar=(-.7, .5))) if t < T(61.14) else P(**dict(BRACOS_CIMA, expr="riso")), idle=.3, pulo=lambda t, d: 50 * abs(sen((t - T(61.14)) * 11)) * (t > T(61.14)))
    return plano(DIA, [lambda cr, t, d: t > T(61.14) and papelada(540, 760, T(61.14), 26, 1150)(cr, t, d), leito(n, 540, 1620, 1.30, AZUL, k, 800, noite=False, coberta=.12, maos=False)], cam=C0, livre=True)


@pl(61.817, "risadinha:-31@61.93~0.5", "plic:-30@62.83", "palmas:-26@63.72~0.2", clima="noite", cortes=[(62.83, C0), (63.70, (540, 960, 1.25))])
def feliz_breu():                                                               # no breu, um sorriso pulando; chega o da Lara; toca aqui
    hp = lambda t, f=0: 170 * abs(sen(t * 7.4 + f)); est = lambda cr, t, d: [estrela_(cr, x, y, r * (1 + .22 * sen(t * 6 + i * 1.9)), "#8FA06A" if sen(t * 5 + i * 2.3) > -.2 else "#5C6A5A", i * .5, 5) for i, (x, y, r) in enumerate(((130, 250, 26), (400, 160, 20), (700, 260, 30), (950, 170, 22), (240, 470, 18), (900, 480, 24)))]
    def f(cr, t, d):
        if t < T(62.83) - 1e-3: rosto_breu(cr, 540 + 60 * sen(t * 4), 1010 - hp(t), 2.5, t)
        else:
            u = ek(t, 62.86, 63.16); rosto_breu(cr, 285, 1010 - hp(t) * (t < T(63.59)), 1.7, t); rosto_breu(cr, 800 + 700 * (1 - u), 1010 - hp(t, 1.57) * (t < T(63.59)), 1.7, t, sem=2)
            if t > T(63.59): v = ek(t, 63.61, 63.72); [maozona(cr, 540 + q * (60 + 300 * (1 - v)), 760, .62, 3.14 - q * .22, mix(N["pele"], hexc("#1B2050"), .35), mix(N["camisa"] if q < 0 else LARA["camisa"], hexc("#1B2050"), .5), vira=q, braco=1700) for q in (-1, 1)]; pancada(540, 620, T(63.72), .30, 230)(cr, t, d); riscos(540, 620, T(63.72), .3, 12, 240, 420, (1, 1, .8), 18)(cr, t, d)
    return plano(lambda cr, t, d: (ceu_(cr, "#0B0D28", "#12163C"), est(cr, t, d)), [f], cam=C0, livre=True)


# ==================================================================== 17. Na sua casa, quem ta brilhando agora?
@pl(64.220, "passos:-31@64.22~0.6", "porta_abre:-31@65.18~0.3", clima="noite", cortes=[(64.55, (540, 990, 1.42)), (65.15, (540, 990, 2.0))])
def corredor_():
    def sombra(cr, t, d):                                                      # la dentro alguem passa: a luz da fresta corta duas vezes
        for a in (64.72, 65.22):
            u = k01(t, a, a + .20)
            if 0 < u < 1: w = 60 + 40 * sen(u * 3.14); x = 610 + 170 * u; cr.save(); cr.rectangle(640, 566, 46, 790); cr.clip(); rrect(cr, x - w, 540, w * 1.3, 840, 0, hexc("#2A2E68"), stroke=False); cr.restore(); cr.save(); poly_ = [(640, 1362), (690, 1362), (930, 1920), (600, 1920)]; cr.new_path(); [cr.line_to(*q) for q in poly_]; cr.close_path(); cr.clip(); rrect(cr, x - w + 30 * u, 1362, w * 2.4, 560, 0, hexc("#33294C"), stroke=False); cr.restore()
    return plano(cen(corredor71(lambda t: .06 + .05 * sen(t * 5) ** 2 + .10 * ek(t, 65.15, 65.40)), "#1E2250", .74), [sombra], cam=C0, livre=True)          # o corredor da casa de quem assiste: tem luz embaixo da ultima porta


@pl(65.408, "magia_sobe:-28@65.46", "coracao:-29@65.83~0.25", clima="noite", cortes=[(65.66, C0)])
def quem_():                                                                    # a porta abre: a mae, sozinha na beira da cama, acesa, e ninguem tinha reparado
    ab = lambda t: ek(t, 65.42, 65.55); mm = V(MAE, 560, 1345, .62, P(be=14, bd=14, ae=-30, ad=-30, frente=(True, True), agacha=74, expr="cansado", olhar=(0, .7), cab=7, curva=8), sem=1.0, anda=False, sombra=False); mg = V(MAE, 540, 1800, 1.42, lambda t: P(**dict(_maos(MAE, 1.42, 40, -470), agacha=74, expr="cansado" if t < T(65.89) else "sorri_cansado", olhar=(0, .8) if t < T(65.83) else (0, 0), cab=8 - 7 * ek(t, 65.81, 65.94), curva=7 - 6 * ek(t, 65.81, 65.94))), sem=1.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(65.66) - 1e-3: cr.save(); cr.translate(540, 990); cr.scale(2.0, 2.0); cr.translate(-540, -990); cr.translate(0, 15); cen(corredor71(ab, dentro=lambda cr, t, d: brilha(mm, 1.0, 330, dy=520)(cr, t, d)), "#1E2250", .74)(cr, t, d); cr.restore()
        else: NOITE(cr, t, d); raios_luz(540, 1000, .9)(cr, t, d); rrect(cr, -60, 1420, 1200, 170, 60, mix(hexc("#F7F2FF"), hexc("#23275E"), .4), lw=12); rrect(cr, -80, 1540, 1240, 200, 20, mix(hexc("#C98A4E"), hexc("#23275E"), .5), lw=12); brilha(mg, 1.0, 760, dy=760)(cr, t, d); mariposas((540, 960), 5, 300, 120, 1.2)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== FIM DOS PLANOS
def gera():
    from pathlib import Path
    PA.grava("vivo71", "N71-o-filho-que-brilha.ep", Path(EP).name, [("id: N71\n", "id: N71V\n"), ("saida: N71-", "saida: N71V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 65\n", "regra: 65\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N71V/tempos.json", "N71V3")


if __name__ == "__main__": gera()
