"""N72 no estilo novo: 'O abraco que virou pedra'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen72.py. Coisas que voltam: o abraco aberto, o bolso que arrasta, o NAO que vira pedra com nome, os riscos no chao, a areia amarela."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen67 as S67, cen68 as C8, cen69 as C9
from ajuda_v import *
from cen72 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
from encena2 import pers
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N72V3-o-abraco-que-virou-pedra.ep"
C0 = (540, 960, 1.0)
LN = "#5A5070"
AV = dict(pers("VOVO"), camisa=hexc("#A8485A"), estampa=None)
TIO = dict(pers("TIO"), camisa=hexc("#C0432F"), cor2=hexc("#C0432F"), manga="curta", largo=1.32, estampa=None)
PRIMA = dict(pers("PRIMA"), cilios=True, brinco=hexc("#F2C230"))
DOC = dict(pessoa(3, True), camisa=hexc("#F7FAFF"), estampa=None)
AVJ = dict(AV, cabelo=hexc("#3A2A22"), bigode=hexc("#3A2A22"), tipo="curto", oculos=False)                    # o vo quando era moco
BET = dict(PRI, camisa=TIO["camisa"], cabelo=hexc("#4A3226"), pele=TIO["pele"], iris=TIO["iris"], xadrez=None, estampa=None)     # o tio Beto quando era pequeno
SALA = cen(sala72, LN, .74)
PRACA = cen(praca72, LN, .74)
ABERTO = P(be=84, bd=84, ae=14, ad=14, expr="feliz", peito=.3)
NOM = ((None, None, "PAI"), (None, None, "TIO"))


def _barq(cr, x, y): cr.save(); cr.translate(x, y); cr.scale(.74, .74); c = hexc("#8CCED3"); poly(cr, [(-34, 8), (34, 8), (20, 28), (-20, 28)], c, stroke=False); poly(cr, [(-4, 2), (-4, -40), (-30, 2)], c, stroke=False); poly(cr, [(4, 2), (4, -32), (26, 2)], c, stroke=False); cr.restore()


def parede72(cr, t, d):
    """a mesma sala do vo, so a parede de barquinho (pra pendurar retrato)."""
    ceu_(cr, "#6FBFCB", "#A6DAD6"); [_barq(cr, -250 + i * 190 + 95 * (j % 2), 190 + j * 170) for j in range(7) for i in range(9)]; rrect(cr, -320, 1170, 1740, 304, 2, hexc("#F6EBD2"), lw=9); [linha(cr, [(-300 + i * 116, 1190), (-300 + i * 116, 1460)], esc(hexc("#F6EBD2"), .14), 6) for i in range(15)]; rrect(cr, -320, 1150, 1740, 34, 8, hexc("#FFF8E8"), lw=8); S.tabuas(cr, 1470, "#A8683C", 5); S.rodape(cr, 1470, "#FFF8E8")


def _maos(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes, sem multiplicar por s."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


def coracao(cr, x, y, s, cor="#E8457A"):
    """coracao cheio; cor em hexa ou em (r, g, b)."""
    if s < .03: return
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.move_to(0, 70); cr.curve_to(-120, -10, -70, -90, 0, -36); cr.curve_to(70, -90, 120, -10, 0, 70); cr.close_path(); B.fill_stroke(cr, hexc(cor) if isinstance(cor, str) else cor, lw=min(20, 9 / s)); poly(cr, [(-44, -34), (-26, -44), (-36, -14)], (1, 1, 1), stroke=False, alfa=.6); cr.restore()


def bolsos(a, k=1.0, comp=1.0, dx=118, bal=0.0, nomes=NOM, so=None, cor="#6B6A74", ag=0.0, h=262):
    """os bolsos esticados de quem esta em pe (a = V), por cima das pernas, arrastando no chao."""
    def f(cr, t, d):
        x, y = a.pos(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s
        for l in (-1, 1):
            if so and l != so: continue
            bolso72(cr, x + l * dx * s, y - (h - val(ag, t)) * s, .86 * s, val(k, t), val(comp, t), t + l, cor, val(bal, t), nomes[(l + 1) // 2])
    return f


def sentado(x=540, y=1650, s=1.2, pose=None, sobe=0.0, k=1.0, bal=0.0, nomes=NOM, sem=4.0, bolso=True, olha=None):
    """o vo na poltrona com um bolso de cada lado. sobe(t) = quanto a poltrona sai do chao (os bolsos ficam e esticam)."""
    a = V(AV, x if not callable(x) else (lambda t, d: x(t)), lambda t, d: y - val(sobe, t), s, pose, sem=sem, anda=False, sombra=False)
    def f(cr, t, d):
        dy, X = val(sobe, t), val(x, t); ellipse(cr, X, y + 14, 330 * s, 34 * s, esc(hexc("#7A4A2C"), .15), stroke=False); poltrona72(cr, X, y - dy, s); a.desenhar(cr, t, d); poltrona72(cr, X, y - dy, s, frente=True)
        if bolso: [bolso72(cr, X + l * 242 * s, y - dy - 217 * s, .79 * s, val(k, t), 1 + dy / (300 * .79 * s), t + l, "#6B6A74", val(bal, t), nomes[(l + 1) // 2]) for l in (-1, 1)]
    f.a = a; return f


def lascas(x, y, ini, n=14, v=520, cor="#C98A5A", dire=-1.2, leque=1.4):
    """lasquinhas de madeira que pulam do chao."""
    def f(cr, t, d):
        for i in range(n):
            u = (t - ini) * 1.7 - (i * .381 % 1) * .9; X, Y = val(x, t), val(y, t)
            if u < 0: continue
            u %= 1; a = dire + leque * (sen(i * 7.7) * .5); q = v * (.6 + .5 * abs(sen(i * 3.3))) * .6; cr.save(); cr.translate(X + q * u * math.cos(a), Y + q * u * sen(a) + 520 * u * u); cr.rotate(u * 9 + i); rrect(cr, -17, -6, 34, 12, 3, hexc(cor), lw=5); cr.restore()
    return f


# ==================================================================== 1. Na minha rua, cada abraco que voce nega vira uma pedra no bolso de quem pediu
@pl(0.000, "saco_arrasta:-27@0.02~0.8", "pedras_caem:-30@0.10~0.5", cortes=[(.47, (560, 1100, 1.42))])
def abre72():                                                                   # o vo anda na praca de bracos abertos, os bolsos cheios de pedra arrastando; todo mundo passa reto
    v = V(AV, lambda t, d: 486 + 84 * t, 1680, 1.30, lambda t: P(be=86 + 5 * sen(t * 9), bd=86 - 5 * sen(t * 9), ae=14, ad=14, expr="feliz", olhar=(.2, 0), inclina=3 * sen(t * 7)), vira=1, sem=4.0, cad=1.5, giro=0.0)
    p = [V(pessoa(1, True), lambda t, d: 128 - 230 * t, 1500, .84, P(**dict(SEGURA, expr="neutro", olhar=(.3, .8))), vira=-1, sem=1.0), V(pessoa(4, True), lambda t, d: 940 + 230 * t, 1510, .84, P(be=20, bd=20, expr="neutro", olhar=(.8, 0)), vira=1, sem=2.0)]
    def f(cr, t, d):
        p[0].desenhar(cr, t, d); celular72(cr, *[(a + b) / 2 for a, b in zip(mao(cr, 1), mao(cr, -1))], .6); p[1].desenhar(cr, t, d); poeira_pe(330 + 84 * t, 1690, 0.02, 7, 1.2)(cr, t, d); v.desenhar(cr, t, d); bolsos(v, bal=lambda t: .07 + .05 * sen(t * 14))(cr, t, d)
    return plano(PRACA, [f], cam=(540, 1090, 1.10), livre=True)


@pl(0.905, "passos:-30@0.92~0.6", cortes=[(1.32, (540, 960, 1.5))])
def cada_():                                                                    # uma menina vem correndo pedir um abraco pra VOCE
    l = V(LARA, 540, lambda t, d: 1560 + 170 * ease(k01(t, .92, 1.5)), lambda t, d: 1.0 + .55 * ease(k01(t, .92, 1.5)), lambda t: P(be=92 + 8 * sen(t * 20), bd=92 - 8 * sen(t * 20), ae=16, ad=16, expr="riso", olhar=(0, -.1), pulo=30 * abs(sen(t * 11))), andar=lambda t, d: t * 2.6, fundo_z=True, sem=1.0)
    def f(cr, t, d): poeira_pe(480, 1600, T(1.0), 6, 1.2)(cr, t, d); l.desenhar(cr, t, d); [coracao(cr, 540 + q * 330, 600 - 90 * k01(t, a, a + .5), .9 * pop_(t, a)) for q, a in ((-1, 1.02), (1, 1.14))]
    return plano(PRACA, [f], cam=(540, 1060, 1.10), livre=True)


@pl(1.680, "ov_corte:-29@1.74", "apito_triste:-31@2.08~0.4", cortes=[(2.12, (440, 960, 1.62))])
def nega_():                                                                    # a sua mao, na frente: agora nao. o sorriso dela cai
    l = V(LARA, 430, 1740, 1.55, lambda t: P(be=92 - 78 * ek(t, 2.12, 2.40), bd=92 - 78 * ek(t, 2.12, 2.40), ae=16 - 14 * ek(t, 2.12, 2.40), ad=16 - 14 * ek(t, 2.12, 2.40), expr="riso" if t < T(1.86) else "surpreso" if t < T(2.12) else "triste", olhar=(.5, .1) if t < T(2.2) else (.2, .7), cab=8 * ek(t, 2.2, 2.45), curva=5 * ek(t, 2.2, 2.45), pulo=20 * bate_(t, 1.86, .8, 9) - 20 if t > T(1.86) else 0), vira=1, sem=1.0, anda=False)
    def f(cr, t, d): l.desenhar(cr, t, d); k = ek(t, 1.70, 1.84); maozona(cr, 780, 2050 - 960 * k + 14 * sen(t * 12), .80, 3.14 + .10 + .05 * sen(t * 10), hexc("#D9966B"), hexc("#4E6FA8"), (1, 1, 1, 1), 1.0, 1, 1600, leque=.10)
    return plano(PRACA, [f], cam=C0, livre=True)


@pl(2.550, "magia_sobe:-32@2.58~0.35", "pedras_caem:-26@2.96~0.4", cortes=[(3.12, (540, 1170, 1.75))])
def vira72():                                                                   # ela fecha os bracos no coracao que ia dar... e ele esfria e vira pedra
    l = V(LARA, 540, 1690, 1.55, lambda t: (lambda q: P(**dict(_maos(LARA, 1.55, 236 - 96 * q, -400), agacha=20 * ek(t, 2.96, 3.06), expr="triste" if t < T(2.96) else "surpreso", olhar=(0, .8), cab=4, curva=4)))(ek(t, 2.56, 2.80)), sem=1.0, anda=False, idle=.3)
    def f(cr, t, d):
        l.desenhar(cr, t, d); k = pop_(t, 2.95); y = 1262 + 32 * ek(t, 2.96, 3.06); u = k01(t, 2.62, 2.90)
        if t < T(2.95): coracao(cr, 540 + 7 * sen(t * 70) * (u > .2), 1250, (2.0 + .16 * sen(t * 26)) * (1 - .34 * u), mix(hexc("#E8457A"), hexc("#9C9AB0"), u)); u > .5 and linha(cr, [(520, 1200), (556, 1236), (526, 1262), (548, 1304)], B.LINHA, 9)
        else: riscos(540, 1262, T(2.95), .24, 12, 170, 300, (1, 1, 1), 18)(cr, t, d); [fumaca(540 + q * 190, 1330, T(2.95), .4, 90, "#E4E1F0", 6, 30)(cr, t, d) for q in (-1, 1)]; pedra72(cr, 540, y, 1.16, "NÃO", .05 * sen(t * 40) * (t < T(3.1)), 1.0, k=k)
        [circ(cr, 540 + q * (236 - 96 * ek(t, 2.56, 2.80)), y + 6, 40, LARA["pele"], lw=10) for q in (-1, 1)]
    return plano(PRACA, [f], cam=(540, 1040, 1.08), livre=True)


@pl(3.340, "ov_corrida:-33@3.35~0.15", "impacto:-25@3.47~0.4", "pedras_caem:-29@3.48~0.4")
def bolso_():                                                                   # cai no bolso do vestido dela, e o bolso desce ate o joelho
    q = lambda t: ek(t, 3.46, 3.56) + .22 * sen(k01(t, 3.56, 3.86) * 9.4) * (1 - k01(t, 3.56, 3.86)); l = V(LARA, 500, 1650, 2.5, lambda t: P(be=26, bd=30 + 20 * q(t), ae=20, ad=34, expr="surpreso", olhar=(.5, .9), curva=-7 * q(t), cab=8 * q(t), agacha=14 * q(t)), sem=1.0, anda=False, idle=.3)
    def f(cr, t, d):
        fininho(l, .55)(cr, t, d); x, y = 640 + 14 * q(t), 1090 + 30 * q(t); u = k01(t, 3.34, 3.47)
        if u < 1: pedra72(cr, x + 60 * (1 - u), 120 + 900 * u * u, .82, "NÃO", 1.2 * (1 - u), 1.0)
        bolso72(cr, x, y, 1.18, .10 + .62 * q(t), .34 + .52 * q(t), t, "#D9688C", .10 * q(t), ("NÃO",) if u >= 1 else ()); t > T(3.47) and pancada(x, y - 40, T(3.47), .16, 230)(cr, t, d)
    return plano(PRACA, [f], cam=C0, livre=True)


@pl(3.930, "saco_arrasta:-29@3.95~0.4", "suspiro:-29@4.42~0.4", cortes=[(4.42, (560, 1020, 1.52))])
def pediu_():                                                                   # ela arrasta a dela; o vo, ali do lado, ja tem dois sacos. os dois se olham
    l = V(LARA, lambda t, d: 200 + 130 * ease(k01(t, 3.93, 4.45)), 1660, 1.22, lambda t: P(be=20, bd=12, ae=10, ad=6, expr="triste", olhar=(.9, -.7) if t > T(4.2) else (.4, .6), curva=9, cab=-4 * ek(t, 4.2, 4.4)), vira=1, sem=1.0, cad=1.6, inclina=7); v = V(AV, 760, 1670, 1.24, lambda t: P(be=24, bd=24, ae=8, ad=8, expr="sorri_cansado", olhar=(-.9, .7), cab=5, curva=3 + 3 * ek(t, 4.45, 4.7), agacha=8 * ek(t, 4.45, 4.7)), sem=4.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); bolsos(v, bal=lambda t: .02 * sen(t * 6))(cr, t, d); poeira_pe(300, 1670, T(3.95), 6, 1.0)(cr, t, d); l.desenhar(cr, t, d); x = l.pos(t, d)[0]; bolso72(cr, x + 60, 1400, .84, .66, .92, t, "#D9688C", .22 - .16 * k01(t, 4.3, 4.5), ("NÃO",))
    return plano(PRACA, [f], cam=(540, 1130, 1.12), livre=True)


# ==================================================================== 2. O meu avo nao consegue mais levantar da cadeira
@pl(4.890, "ronco:-34@5.60~0.35", "impacto:-24@6.02~0.4", "canarinho:-31@6.06~0.12", cortes=[(5.50, (540, 1170, 1.62)), (6.00, None)])
def senta_():                                                                   # ele faz forca, sobe um palmo, treme... e despenca de volta. ate o cuco sai pra ver
    ag = lambda t: 76 - 34 * ek(t, 5.48, 5.80) + (2.6 * sen(t * 70) if T(5.7) < t < T(5.98) else 0) + 44 * ek(t, 5.98, 6.04) - 10 * ek(t, 6.06, 6.18); vo = sentado(pose=lambda t: P(**dict(_maos(AV, 1.2, 246, -330 + 30 * ek(t, 5.5, 5.8)), frente=(False, False), agacha=ag(t), expr="feliz" if t < T(5.46) else "bravo" if t < T(5.98) else "tonto" if t < T(6.1) else "cansado", olhar=(0, .3), corar=.7 * ek(t, 5.5, 5.9) * (t < T(6.0)), cab=0)), bal=lambda t: .015 * sen(t * 40) * (T(5.6) < t < T(6.0)))
    def f(cr, t, d): cen(lambda cr, t, d: sala72(cr, t, d, cuco=ek(t, 6.03, 6.08)), LN, .74)(cr, t, d); t > T(6.0) and (fumaca(240, 1640, T(6.02), .4, 120)(cr, t, d), fumaca(850, 1640, T(6.02), .4, 120)(cr, t, d)); cr.save(); cr.translate(0, 0 if t < T(6.02) else -16 * abs(sen((t - T(6.02)) * 30)) * math.exp(-(t - T(6.02)) * 12)); vo(cr, t, d); cr.restore(); T(5.6) < t < T(6.0) and gotas(540, 1010, T(5.62), 7, 520, .5, sai=.28)(cr, t, d)
    return plano(None, [f], cam=(540, 1200, 1.12), livre=True)


@pl(6.220, "maquina:-30@6.26~0.5", "linha_puxao:-27@6.80~0.2", "impacto:-23@6.93~0.5", "rachadura:-27@6.95~0.4", cortes=[(6.93, (540, 1220, 1.15))])
def guincho_():                                                                 # nem guindaste: a poltrona sobe, os bolsos ficam no chao, o cabo arrebenta
    sb = lambda t: (150 * ek(t, 6.30, 6.74) + 5 * sen(t * 60) * (t > T(6.6))) * (1 - ek(t, 6.84, 6.93)); vo = sentado(664, 1660, 1.04, lambda t: P(**dict(_maos(AV, 1.04, 214, -286), frente=(False, False), agacha=76, expr="surpreso" if t < T(6.82) else "medo", olhar=(0, -.8) if t < T(6.8) else (-.4, .4), cab=6 * sen(t * 12))), sb)
    n = V(N, 158, 1700, .98, lambda t: P(**dict(_maos(N, .98, 52, -300), expr="feliz" if t < T(6.82) else "medo", olhar=(.9, -.6 if t < T(6.8) else 0), pulo=60 * sen(min(1, max(0, (t - T(6.93)) / .26)) * 3.14))), vira=1, sem=2.0, anda=False)
    def f(cr, t, d):
        cen(lambda cr, t, d: sala72(cr, t, d, cuco=1.0 * (t > T(6.95))), LN, .74)(cr, t, d); cai = ek(t, 6.80, 6.90); y0 = 1660 - sb(t) - 790
        if t > T(6.93): [linha(cr, [(664 + 40 * math.cos(a), 1690 + 14 * sen(a)), (664 + 190 * math.cos(a + .1), 1690 + 60 * sen(a + .2)), (664 + (300 + 130 * abs(sen(i * 3))) * math.cos(a), 1690 + 120 * sen(a))], hexc("#3E241A"), 14) for i in range(9) for a in [i * .7]]; [fumaca(664 + q * 330, 1670, T(6.93), .45, 170)(cr, t, d) for q in (-1, 1)]
        vo(cr, t, d); gancho72(cr, 664, y0 - 420 * cai, .95, 1600, .5 * cai); t > T(6.80) and [linha(cr, [(664 + q * 14, y0 - 60 - 30 * cai), (664 + q * (40 + 90 * cai), y0 - 150 - 90 * cai)], hexc("#AEB4C4"), 9) for q in (-1, 1)]
        n.desenhar(cr, t, d); a, b = [(p + q) / 2 for p, q in zip(mao(cr, 1), mao(cr, -1))]; rrect(cr, a - 46, b - 60, 92, 110, 14, hexc("#F2C230"), lw=9); circ(cr, a, b - 22, 20, hexc("#E2553F"), lw=7); [circ(cr, a + q * 20, b + 26, 9, hexc("#3A3450"), stroke=False) for q in (-1, 1)]; [circ(cr, a + q * 48, b + 8, 25, N["pele"], lw=8) for q in (-1, 1)]
    return plano(None, [f], cam=(560, 1130, 1.06), livre=True)


# ==================================================================== 3. O bolso dele arrasta no chao. O medico pesou: oitenta quilos de avo, cento e dez de pedra
@pl(7.450, "ronco:-33@7.52~0.5", "linha_puxao:-28@7.72~0.15", "linha_puxao:-28@7.92~0.15")
def bolso_perto():                                                              # o bolso de perto: gordo de pedra, a costura estourando
    vo = sentado(-120, 1290, 2.6, P(be=30, bd=30, agacha=76, expr="cansado"), k=lambda t: 1.0 + .10 * ek(t, 7.70, 7.76) + .12 * ek(t, 7.90, 7.96) + .03 * sen(t * 30), bal=lambda t: .03 * sen(t * 24), nomes=((None, None, "PAI"), ("PRIMA", None, "TIO")))
    def f(cr, t, d): fininho(vo, .42)(cr, t, d); [lascas(509 + q, 800 + e, T(a), 9, 620, "#F4D48E", -1.57, 2.8)(cr, t, d) for a, q, e in ((7.72, -120, 60), (7.92, 130, 90)) if t < T(a) + .5]
    return plano(cen(lambda cr, t, d: (cr.save(), cr.translate(-560, -1180), cr.scale(1.9, 1.9), sala72(cr, t, d), cr.restore()), LN, .5), [f], cam=C0, livre=True)


@pl(8.160, "saco_arrasta:-25@8.18~0.8", "rachadura:-29@8.24~0.4", "rachadura:-28@8.70~0.3", cortes=[(8.66, (400, 1520, 1.80))])
def arrasta_():                                                                 # o Nino puxa a poltrona pela corda; os bolsos vao abrindo dois riscos no assoalho
    X = lambda t: 424 + 190 * k01(t, 8.16, 9.0); vo = sentado(X, 1690, .80, P(be=30, bd=30, agacha=76, expr="medo", olhar=(.6, .5)), bal=lambda t: .10 + .03 * sen(t * 30)); n = V(N, lambda t, d: X(t) + 400, 1716, .95, lambda t: P(**dict(_maos(N, .95, 40, -300), expr="bravo", olhar=(.8, .2), inclina=17, corar=.5)), vira=1, cad=2.4, sem=2.0)
    def f(cr, t, d):
        cen(lambda cr, t, d: sala72(cr, t, d, sulco=(X(t) + 210) / 1500, tapete=False), LN, .74)(cr, t, d); [lascas(lambda t, q=q: X(t) + q, 1650, 0.0, 13, 700, "#C98A5A", -1.9, 1.3)(cr, t, d) for q in (-210, 170)]; vo(cr, t, d); n.desenhar(cr, t, d); a, b = mao(cr, 1); [linha(cr, [(X(t) + 176, 1440), (X(t) + 280, 1424 + 5 * sen(t * 50)), (a, b), (a + 40, b - 10)], c, w) for c, w in ((B.LINHA, 26), (hexc("#E0B878"), 13))]; [circ(cr, a + q, b + 3, 26, N["pele"], lw=8) for q in (-34, 6)]; gotas(X(t) + 540, 1230, T(8.2), 6, 420, .5, sai=.2)(cr, t, d)
    return plano(None, [f], cam=(560, 1230, 1.06), livre=True)


@pl(9.000, "grito_abafado:-31@9.12~0.4", cortes=[(9.27, (560, 1080, 1.75))])
def sulco_():                                                                   # o pai ve o chao da sala: dois trilhos fundos de fora a fora
    m = V(PAI, 560, 1600, 1.16, lambda t: P(**dict(MAOS_ROSTO, expr="surpreso" if t < T(9.27) else "medo", olhar=(-.5 + 1.0 * k01(t, 9.05, 9.3), .9), curva=5, agacha=12 * bate_(t, 9.1, .8, 8), pulo=26 * sen(min(1, max(0, (t - T(9.08)) / .2)) * 3.14))), sem=1.0, anda=False)
    def f(cr, t, d): m.desenhar(cr, t, d); cen(lambda cr, t, d: (cr.save(), cr.rectangle(-300, 1590, 1700, 200), cr.clip(), sala72(cr, t, d, sulco=1.0, tapete=False), cr.restore()), LN, .74)(cr, t, d); lascas(980, 1640, -.4, 10, 520)(cr, t, d); poeira_pe(900, 1720, 0.0, 6, 1.2)(cr, t, d)
    return plano(cen(lambda cr, t, d: sala72(cr, t, d, sulco=1.0, tapete=False), LN, .74), [f], cam=(540, 1200, 1.12), livre=True)


@pl(9.520, "maquina:-31@9.62~0.55", "ov_batida:-27@10.17", "ov_buzz:-31@10.20~0.4", cortes=[(10.14, (690, 960, 1.62))])
def medico_():                                                                  # na balanca do consultorio o numero dispara; o medico deixa cair a prancheta
    v = V(AV, 400, lambda t, d: 1556 + 5 * sen(t * 60) * (t < T(10.2)), 1.02, lambda t: P(be=24, bd=24, ae=8, ad=8, expr="neutro" if t < T(10.15) else "vergonha", olhar=(.8, -.5), cab=4), sem=4.0, anda=False, sombra=False); m = V(DOC, 930, 1700, 1.16, lambda t: P(be=20, **dict(bd=60, ad=-100, frente=(False, True))) if t < T(10.14) else dict(SUSTO2, olhar=(-.6, -.7)), vira=-1, sem=1.0, anda=False)
    def f(cr, t, d):
        q = ek(t, 9.60, 10.16); balanca72(cr, 440, 1560, 1.0, f"{int(190 * q)} kg", 1.0 * (t < T(10.16)) + .5, t); v.desenhar(cr, t, d); bolsos(v, bal=lambda t: .03 * sen(t * 40))(cr, t, d); m.desenhar(cr, t, d); hx, hy = mao(cr, 1); x, y = m.pos(t, d)[:2]
        [linha(cr, [(x + q * 50, y - 540), (x + q * 40, y - 460), (x, y - 420), (x, y - 380)], B.LINHA, 13) for q in (-1, 1)]; circ(cr, x, y - 372, 24, hexc("#C9CED8"), lw=8); u = max(0, t - T(10.14)); py = hy + 40 + 2600 * u * u
        if py < 1960: cr.save(); cr.translate(hx - 60 * u, py); cr.rotate(5 * u); rrect(cr, -66, -86, 132, 176, 10, hexc("#C98A4E"), lw=9); rrect(cr, -52, -64, 104, 142, 4, (1, 1, 1), lw=6); [linha(cr, [(-36, -36 + i * 28), (36, -36 + i * 28)], hexc("#A9B7D6"), 6) for i in range(4)]; cr.restore()
        t > T(10.16) and riscos(698, 760, T(10.16), .3, 14, 230, 340, (1, 1, .8), 16)(cr, t, d)
    return plano(cen(consultorio72, LN, .74), [f], cam=(560, 1130, 1.08), livre=True)


def _oit(t): return -.17 * ek(t, 10.78, 10.92) + .05 * sen(k01(t, 10.92, 11.5) * 12) * (1 - k01(t, 10.92, 11.5))
def _vo_prato(pose, **k): return V(AV, 0, 6, .64, pose, sem=4.0, anda=False, sombra=False, **k)


@pl(10.640, "impacto:-28@10.80~0.25", "ov_notif:-29@11.02~0.3", cortes=[(11.42, (250, 900, 1.85))])
def oitenta_():                                                                 # num prato, so o vo: 80 kg
    v = _vo_prato(lambda t: P(be=30 + 26 * (t < T(10.8)), bd=30 + 100 * ek(t, 11.45, 11.6), ae=20, ad=-14 + 40 * sen(t * 20) * (t > T(11.55)), expr="surpreso" if t < T(10.95) else "feliz", olhar=(.5, .1)))
    def esq(cr): t = _TT[0]; cr.save(); cr.translate(0, -900 * max(0, 1 - k01(t, 10.64, 10.79)) ** 1.0); v.desenhar(cr, t, 1.6); cr.restore(); t > T(10.80) and poeira_pe(0, 10, T(10.80), 6, .8)(cr, t, 1.6)
    def f(cr, t, d): _TT[0] = t; a = _oit(t); pratos72(cr, 540, 640, a, esq, None); k = pop_(t, 11.0); y = 640 - 360 * sen(a) * -1 * -1; cr.save(); cr.translate(540 - 360 * math.cos(a), 640 - 360 * sen(a) + 590); cr.scale(k, k) if k > .02 else None; k > .02 and visor72(cr, 0, 0, "80 kg", .70); cr.restore()
    return plano(cen(consultorio72, LN, .74), [f], cam=(540, 1000, 1.0), livre=True)
_TT = [0.0]


@pl(12.180, "pedras_caem:-25@12.24~0.8", "pedras_caem:-26@12.62~0.5", "boing:-27@13.04~0.3", "impacto:-25@13.08~0.4", "ov_notif:-29@13.22~0.3", cortes=[(12.62, (820, 1010, 1.75)), (13.02, (540, 900, 1.0)), (13.48, (800, 1190, 1.6))])
def cento_():                                                                   # no outro, as pedras dele: 110 kg. o prato desaba e o vo decola
    ang = lambda t: -.17 + .10 * k01(t, 12.35, 12.95) + .50 * ek(t, 13.00, 13.12) + .07 * sen(k01(t, 13.12, 13.8) * 14) * (1 - k01(t, 13.12, 13.8)); sobe = lambda t: 210 * sen(k01(t, 13.06, 13.46) * 3.14)
    v = _vo_prato(lambda t: P(be=24, bd=24, expr="neutro" if t < T(12.5) else "medo", olhar=(.9, .1)) if t < T(13.04) else P(be=150 if t < T(13.46) else 118, bd=150 if t < T(13.46) else 118, ae=-14, ad=-14, expr="surpreso" if t < T(13.46) else "medo", olhar=(.5, .9), agacha=0 if t < T(13.46) else 18, cab=6 * sen(t * 14))); NN = ("PAI", "TIO", "PRIMA", "JAIR", "ZÉ", "CIDA")
    def esq(cr): t = _TT[0]; cr.save(); cr.translate(0, -sobe(t)); v.desenhar(cr, t, 1.8); cr.restore()
    def dire(cr):
        t = _TT[0]; n = sum(t > T(12.36 + .062 * i) for i in range(10)); pilha72(cr, 0, 14, n, .50, NN, t, 4); [pedra72(cr, (i % 4 - 1.5) * 70, -1100 + 1050 * k01(t, 12.20 + .062 * i, 12.36 + .062 * i), .50, NN[i % 6], t * 5 + i, i) for i in range(10) if T(12.20 + .062 * i) < t <= T(12.36 + .062 * i)]
    def f(cr, t, d):
        _TT[0] = t; a = ang(t); pratos72(cr, 540, 640, a, esq, dire); [(cr.save(), cr.translate(540 + q * 360 * math.cos(a), 640 + q * 360 * sen(a) + 590), cr.scale(k, k), visor72(cr, 0, 0, tx, .70, co), cr.restore()) for q, tx, co, k in ((-1, "80 kg", "#7CFFB0", 1.0), (1, "110 kg", "#FF8A7A", max(.01, pop_(t, 13.2)))) if k > .02]; t > T(13.08) and pancada(540 + 340, 1290, T(13.08), .15, 260)(cr, t, d)
    return plano(cen(consultorio72, LN, .74), [f], cam=(540, 1000, 1.0), livre=True)


# ==================================================================== 4. E cada pedra tem um nome escrito. E o nome de quem disse nao
@pl(13.960, "pedras_caem:-31@13.98~0.25", "ov_sopro:-27@14.50~0.45", "brilho:-29@14.92~0.5", cortes=[(14.88, (540, 1150, 2.0))])
def sopra_():                                                                   # o Nino pega uma pedra empoeirada, sopra... e tem um nome gravado
    n = V(N, 540, 1690, 1.55, lambda t: P(**dict(_maos(N, 1.55, 152, -330 * 1.55 + 50), expr="neutro" if t < T(14.40) else "surpreso", olhar=(0, .8), cab=6 * ek(t, 14.36, 14.5), curva=5 * ek(t, 14.36, 14.5), agacha=6)), sem=2.0, anda=False, idle=.4)
    def f(cr, t, d):
        n.desenhar(cr, t, d); y = 1200 + 4 * sen(t * 5); k = k01(t, 14.52, 14.88); pedra72(cr, 540, y, 1.38, "CIDA", .03 * sen(t * 4), 3.0); [circ(cr, 540 + q * 160, y + 24, 44, N["pele"], lw=10) for q in (-1, 1)]
        if k < 1:
            for i in range(26): a, b = sen(i * 12.9) * 43758.5 % 1, sen(i * 78.2) * 24634.6 % 1; u = min(1, max(0, k * 1.5 - .5 * a)); r = (44 + 30 * b) * (1 - .7 * u); x_, y_ = 540 + (a - .5) * 250 + 560 * u * (1 if i % 2 else -1) * (.5 + b), y - 10 + (b - .5) * 150 - 160 * u; circ(cr, x_, y_, r, hexc("#C9B79C" if i % 3 else "#B8A48A"), stroke=u > .02, lw=6)
        else: pisca([(400, 1120), (690, 1160), (560, 1290)], T(14.90), .4, 34)(cr, t, d)
    return plano(SALA, [f], cam=(540, 1080, 1.10), livre=True)


@pl(15.340, "pedras_caem:-28@15.38~0.5", "plic:-28@15.66")
def dentro_():                                                                  # olhando de cima pra dentro do bolso: e um nome em cada uma
    NN = ((None, 250, 720, 1.3, .3), (None, 840, 760, 1.3, -.2), (None, 540, 560, 1.3, .1), ("PAI", 385, 690, 1.34, -.2), ("TIO", 700, 670, 1.40, .15), ("LÉO", 300, 1180, 1.26, -.1), ("CHEFE", 770, 1190, 1.34, .1), ("PRIMA", 300, 930, 1.36, .12), ("JAIR", 780, 920, 1.36, -.14), ("ZÉ", 540, 1150, 1.36, .06), ("CIDA", 540, 905, 1.36, -.05))
    def f(cr, t, d):
        k = ek(t, 15.36, 15.52); chapado("#6B6A74", "#55545E")(cr, t, d); [linha(cr, [(x, 0), (x + 30, 1920)], hexc("#5F5E69"), 9) for x in range(40, 1080, 130)]; rx, ry = 180 + 260 * k, 300 + 190 * k; cr.save(); ellipse(cr, 540, 930, rx, ry, hexc("#24202E"), lw=26); cr.new_path(); cr.save(); cr.translate(540, 930); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.clip()
        [pedra72(cr, x + 7 * sen(t * 26 + i), y + 9 * sen(t * 31 + i * 2) - 26 * abs(sen((t - T(15.38 + .05 * i)) * 9)) * (t > T(15.38 + .05 * i)), s * (.86 + .14 * k), q, r + .05 * sen(t * 22 + i), i + 1.0) for i, (q, x, y, s, r) in enumerate(NN)]; cr.restore(); [linha(cr, [(540 + (rx + 40) * math.cos(a), 930 + (ry + 40) * sen(a)), (540 + (rx + 40) * math.cos(a + .10), 930 + (ry + 40) * sen(a + .10))], hexc("#F4D48E"), 10) for a in [i * .2094 for i in range(30)]]
        [braco_entra(cr, 540 + q * 760, 2000, 540 + q * (rx + 16), 1080, N["camisa"], N["pele"], 180, .5, q > 0) for q in (-1, 1)]
    return plano(None, [f], cam=C0, livre=True)


@pl(16.000, "suspiro:-31@16.30~0.3", "ov_corte:-27@16.97", cortes=[(16.62, (700, 960, 1.6))])
def quem_():                                                                    # a dona Cida no mercado: o vo abre os bracos, ela diz NAO
    v = V(AV, 290, 1680, 1.12, lambda t: P(be=30 + 50 * ek(t, 16.02, 16.25), bd=30 + 58 * ek(t, 16.02, 16.25), ae=14, ad=14, expr="feliz", olhar=(.8, .1)), vira=1, sem=4.0, anda=False); c = V(CD, 770, 1700, 1.14, lambda t: P(be=24, bd=24 + 100 * ek(t, 16.92, 17.02), ae=-20, ad=20, frente=(False, True), expr="neutro" if t < T(16.4) else "bravo", olhar=(-.8, 0) if t < T(16.6) else (.7, -.2), cab=9 * sen((t - T(16.7)) * 24) * (T(16.7) < t < T(17.0))), vira=-1, sem=3.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); bolsos(v)(cr, t, d); c.desenhar(cr, t, d); hx, hy = mao(cr, -1); poly(cr, [(hx - 60, hy), (hx + 60, hy), (hx + 72, hy + 150), (hx - 72, hy + 150)], hexc("#7DBB6A"), lw=9); balao(cr, 560, 620, 170, 104, "NÃO!", (690, 850), pop_(t, 16.96), 110)
    return plano(cen(lambda cr, t, d: S.mercado(cr, t, d), LN, .74), [f], cam=(540, 1130, 1.08), livre=True)


@pl(17.260, "ov_corrida:-33@17.27~0.12", "pedras_caem:-26@17.36~0.4", "impacto:-26@17.40~0.35")
def vira_nome():                                                                # e o NAO dela cai no bolso dele, ja com o nome
    q = lambda t: ek(t, 17.40, 17.48) * (1 - .5 * k01(t, 17.48, 17.75)); v = V(AV, 440, 1500, 2.05, lambda t: P(be=84 - 60 * ek(t, 17.40, 17.55), bd=84 - 60 * ek(t, 17.40, 17.55), ae=14, ad=14, expr="triste", olhar=(.5, .9), curva=-6 * q(t), cab=7 * q(t), agacha=16 * q(t)), sem=4.0, anda=False, idle=.3)
    def f(cr, t, d):
        fininho(v, .6)(cr, t, d); u = k01(t, 17.26, 17.40); x, y = 682, 963 + 30 * q(t)
        if u < 1: (lambda k: (cr.save(), cr.translate(820 - 130 * u, 200 + 720 * u * u), cr.rotate(1.3 * u), cr.scale(1 - .25 * k, 1 - .25 * k), balao(cr, 0, 0, 150, 92, "NÃO!", (-120, 130), 1.0, 96) if u < .5 else pedra72(cr, 0, 0, 1.15, "CIDA", 0, 3.0), cr.restore()))(u)
        bolso72(cr, x, y, 1.76, .92 + .10 * q(t), .9 + .10 * q(t), t, "#6B6A74", .06 * q(t), (None, None, "CIDA" if u >= 1 else "PAI")); t > T(17.40) and pancada(x, y - 60, T(17.40), .16, 270)(cr, t, d)
    return plano(cen(lambda cr, t, d: S.mercado(cr, t, d), LN, .74), [f], cam=C0, livre=True)


# ==================================================================== 5. Eu fui tirando uma por uma. A do meu pai dizia: "Agora nao, to no telefone"
@pl(17.810, "saco_arrasta:-30@17.84~0.6", "pop:-28@18.02", "pop:-28@18.20", "pop:-28@18.38", "pop:-28@18.56")
def tirando_():                                                                 # o Nino mergulha no bolso: so as pernas de fora, pedra voando
    n = V(N, 540, 330, 1.62, P(be=10, bd=10), inclina=180, andar=lambda t, d: t * 3.4, anda=False, sem=2.0, sombra=False)
    def f(cr, t, d):
        y0 = 830 + 6 * sen(t * 40)
        for i in range(7):
            a = 17.84 + i * .115; u = (t - T(a)) / .55
            if 0 < u < 1: pedra72(cr, 540 + (-1) ** i * (90 + 520 * u), 900 - 1500 * u + 1750 * u * u, .84, ("CIDA", "JAIR", "ZÉ", "LÉO")[i % 4], u * 7, i)
        ellipse(cr, 540, y0, 180, 34, hexc("#24202E"), lw=12); cr.save(); cr.rectangle(-200, -200, 1500, y0 + 206); cr.clip(); cr.translate(0, 26 * sen(t * 17)); fininho(n, .7)(cr, t, d); cr.restore(); bolso72(cr, 540, y0, 2.35, .95 + .06 * sen(t * 34), .88, t, "#6B6A74", .03 * sen(t * 30), (), False)
    return plano(SALA, [f], cam=C0, livre=True)


@pl(18.610, "ov_batida:-27@18.70", "ov_batida:-27@18.88", "ov_batida:-27@19.06", "ov_batida:-27@19.24", "ov_batida:-26@19.42", cortes=[(19.06, (590, 960, 1.35))])
def uma_():                                                                     # uma por uma: a torre passa da cabeca dele
    HS = (18.70, 18.88, 19.06, 19.24, 19.42); NN = ("CIDA", "JAIR", "ZÉ", "LÉO", "RAFA"); n = V(N, 300, 1690, 1.12, lambda t: (lambda h: P(be=30, bd=40 + 26 * sum(t > T(a) for a in HS) + 26 * h, ad=6, ae=20, expr="feliz" if t < T(19.1) else "surpreso", olhar=(.6, .5 - .35 * sum(t > T(a) for a in HS)), pulo=60 * h))(max([sen(min(1, max(0, (t - T(a) + .12) / .2)) * 3.14) for a in HS])), vira=1, sem=2.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); w = .02 * sen(t * 9)
        for i, a in enumerate(HS):
            k = ek(t, a - .12, a)
            if t > T(a - .12): y = 1640 - i * 176; pedra72(cr, 730 + (y - 1640) * w * -1 + 16 * sen(i * 4.1) - 230 * (1 - k), y - 200 * (1 - k), 1.06, NN[i], .06 * sen(i * 3.3) + w + (1 - k), i + 2); t > T(a) and poeira_pe(730, y + 90, T(a), 5, .8)(cr, t, d)
    return plano(SALA, [f], cam=(540, 1090, 1.05), livre=True)


@pl(19.600, "pedras_caem:-31@19.64~0.2", "coracao:-30@20.30~0.3", cortes=[(20.18, (560, 960, 1.55))])
def pai_pedra():                                                                # a do pai: ele encosta no ouvido, que nem concha
    q = lambda t: ek(t, 19.72, 19.92); n = V(N, 470, 1720, 1.55, lambda t: (lambda a: P(be=30, ae=-30, bd=a[0], ad=a[1], frente=(False, True), expr="neutro" if t < T(20.2) else "surpreso", olhar=(.8, .3 - .5 * q(t)), cab=7 * q(t)))(alcance(N, 1.55, 200 + 60 * q(t), -430 - 190 * q(t), 1, 1)), vira=1, sem=2.0, anda=False, idle=.4)
    def f(cr, t, d): n.desenhar(cr, t, d); x, y = mao(cr, 1); w = 3 * sen(t * 46) * (t > T(20.3)); pedra72(cr, x + 34 + w, y - 40, .98, "PAI", -.12 + .02 * sen(t * 5), 1.0); circ(cr, x + 4, y + 26, 42, N["pele"], lw=10); t > T(20.3) and [(cr.new_path(), cr.arc(x + 40, y - 40, 150 + i * 44, -.45, .25), cr.set_source_rgb(1, 1, 1), cr.set_line_width(15), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke()) for i in range(3) if (t * 7) % 4 > i]
    return plano(SALA, [f], cam=(540, 1090, 1.06), livre=True)


@pl(20.740, "ov_buzz:-33@20.76~0.3", "gaveta_fecha:-31@20.80~0.2")
def pedra_fala():                                                               # e a pedra fala: agora nao
    def f(cr, t, d): ab = X.voz_em()[0]; [braco_entra(cr, 540 + q * 700, 2050, 540 + q * 330, 1130, N["camisa"], N["pele"], 200, .5, q > 0) for q in (-1, 1)]; pedra72(cr, 540 + 5 * sen(t * 60) * ab, 1010, 3.0, "PAI", .02 * sen(t * 12), 1.0, boca=.12 + .88 * ab); balao(cr, 540, 470, 400, 128, "AGORA NÃO!", (540, 700), pop_(t, 20.82), 104)
    return plano(raios("#8E9AD8", "#A3ADE4", 540, 1000), [f], cam=C0, livre=True)


@pl(21.460, "telefone:-31@21.50~0.5", "apito_triste:-31@22.18~0.4", "pedras_caem:-28@22.34~0.35", cortes=[(22.12, (330, 1080, 1.62))])
def pai_fone():                                                                 # o dia da pedra: o pai com um telefone em cada orelha, de costas pro abraco
    m = V(PAI, lambda t, d: 730 + 60 * k01(t, 21.5, 22.7), 1680, 1.18, lambda t: (lambda a, b: P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), expr="neutro", olhar=(.8, -.2), fala=1.0, cab=5 * sen(t * 7)))(alcance(PAI, 1.18, -150, -640, -1, 1), alcance(PAI, 1.18, 150, -640, 1, 1)), vira=1, sem=1.0, cad=1.4, giro=.5); k = lambda t: ek(t, 22.16, 22.34)
    v = V(AV, 300, 1690, 1.18, lambda t: P(be=84 - 66 * k(t), bd=84 - 66 * k(t), ae=14 - 8 * k(t), ad=14 - 8 * k(t), expr="feliz" if t < T(22.14) else "triste", olhar=(.9, 0) if t < T(22.2) else (.6, .8), curva=6 * k(t), cab=6 * k(t), agacha=14 * ek(t, 22.36, 22.44)), vira=1, sem=4.0, anda=False)
    def f(cr, t, d):
        v.desenhar(cr, t, d); bolsos(v, k=.6, comp=.86, nomes=((None, "CIDA"), (None, "PAI" if t > T(22.36) else "ZÉ")))(cr, t, d); m.desenhar(cr, t, d); [celular72(cr, *mao(cr, l), 1.15, .12 * l) for l in (-1, 1)]; [(celular72(cr, *mao(cr, l), 1.15, .12 * l), circ(cr, mao(cr, l)[0], mao(cr, l)[1] + 14, 36, PAI["pele"], lw=9)) for l in (-1, 1)]; u = k01(t, 22.18, 22.36); 0 < u < 1 and pedra72(cr, 560 - 120 * u, 760 + 620 * u * u, .66, "PAI", 3 * u, 1.0)
    return plano(cen(corredor_pai72, LN, .74), [f], cam=(540, 1130, 1.08), livre=True)


# ==================================================================== 6. A do meu tio era a maior de todas: "Homem nao abraca homem"
@pl(22.760, "linha_puxao:-28@22.80~0.4", "linha_puxao:-27@23.10~0.3", "pop:-23@23.36")
def tio_pedra():                                                                # essa entalou: ele puxa com o pe no bolso
    u = lambda t: .30 * k01(t, 22.80, 23.30) + .10 * abs(sen(t * 14)) * (t < T(23.32)) + 1.5 * ek(t, 23.34, 23.52); n = V(N, lambda t, d: 800 + 110 * ek(t, 23.34, 23.5), 1690, 1.34, lambda t: P(**dict(_maos(N, 1.34, 34, -420), expr="bravo" if t < T(23.34) else "surpreso", olhar=(.8, .1), inclina=-15 - 5 * sen(t * 14) - 16 * ek(t, 23.34, 23.5), corar=.8, andar=.12)), vira=-1, sem=2.0, anda=False)
    def f(cr, t, d):
        q = u(t); x, y = 330 + 130 * q, 900 - 150 * q; w = 6 * sen(t * 44); pedra72(cr, x + 40, y, 2.3, "TIO|BETO", .10 + .5 * max(0, q - .4), 5.0); [linha(cr, [(x + 196, y - 150), (x + 236, y + 46), (x + 190, y + 190)], c, z) for c, z in ((B.LINHA, 26), (hexc("#E0B878"), 13))]; bolso72(cr, 300 + w, 960, 2.0, 1.15, .86, t, "#6B6A74", .06 + .02 * sen(t * 20), (), False); n.desenhar(cr, t, d); a, b = mao(cr, 1); t < T(23.34) and ([linha(cr, [(a + 60, b + 50), (a, b), ((a + x + 236) / 2, (b + y + 46) / 2 + 4 * sen(t * 60)), (x + 236, y + 46)], c, z) for c, z in ((B.LINHA, 26), (hexc("#E0B878"), 13))], [circ(cr, a + e, b + 4, 32, N["pele"], lw=9) for e in (-26, 22)]); t < T(23.34) and gotas(800, 1040, T(22.84), 8, 460, .5, sai=.24)(cr, t, d); t > T(23.34) and riscos(440, 860, T(23.34), .22, 14, 250, 420, (1, 1, 1), 20)(cr, t, d)
    return plano(SALA, [f], cam=(540, 1090, 1.04), livre=True)


@pl(23.540, "impacto:-22@23.62~0.5", "pedras_caem:-28@23.66~0.5", cortes=[(24.08, (560, 1110, 1.26))])
def maior_():                                                                   # a maior de todas: cai no meio da sala, o Nino do tamanho do nome
    n = V(N, 200, 1700, .92, lambda t: P(be=26, bd=26 + 100 * ek(t, 24.1, 24.3), ad=8, expr="surpreso", olhar=(.8, -.8), pulo=120 * sen(min(1, max(0, (t - T(23.63)) / .3)) * 3.14)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d):
        k = k01(t, 23.54, 23.63); y = 1290 - 1380 * (1 - k * k); q = t - T(23.63); am = 1 + (.10 * math.exp(-q * 9) * math.cos(q * 34) if q > 0 else 0)
        [pedra72(cr, a, 1650 - (90 * abs(sen(min(3.14, max(0, q) * 11))) if q > 0 else 0), .52, w, .1 * i, i + 1.0) for i, (a, w) in enumerate(((330, "CIDA"), (450, "ZÉ"), (870, "JAIR"), (990, "LÉO")))]; ellipse(cr, 660, 1670, 400 * max(.2, k), 40, esc(hexc("#7A4A2C"), .15), stroke=False); cr.save(); cr.translate(660, 1650); cr.scale(1 / am, am); pedra72(cr, 0, y - 1650, 3.5, "TIO|BETO", .03, 5.0); cr.restore(); q > 0 and [fumaca(660 + e * 420, 1660, T(23.63), .5, 190)(cr, t, d) for e in (-1, 1)]; n.desenhar(cr, t, d)
    return plano(SALA, [f], cam=(540, 1060, 1.0), livre=True)


@pl(24.780, "ov_corte:-28@24.86", "boing:-31@25.10~0.25", "boing:-31@25.34~0.25", cortes=[(25.18, (470, 1010, 1.5))])
def homem_():                                                                   # o tio segura o vo pela testa: homem nao abraca homem
    v = V(AV, lambda t, d: 236 + 16 * sen(t * 13), 1690, 1.14, lambda t: P(be=86 + 20 * sen(t * 17), bd=86 + 20 * sen(t * 17 + 1.4), ae=10, ad=10, expr="feliz", olhar=(.7, 0), inclina=8), vira=1, sem=4.0, anda=False); m = V(TIO, 750, 1690, 1.2, lambda t: P(bd=127 + 2 * sen(t * 13), ad=0, alcance=1.42, be=128, ae=-30, dedo=(True, False), expr="bravo", olhar=(.8, .2), cab=6 * sen((t - T(24.84)) * 11), fala=1.0), vira=-1, sem=5.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); bolsos(v, k=.8, nomes=((None, None, "CIDA"), (None, None, "PAI")))(cr, t, d); m.desenhar(cr, t, d)
    return plano(cen(bar72(lambda t: 0.0), LN, .74), [f], cam=(540, 1090, 1.04), livre=True)


@pl(25.560, "torcida:-28@25.58~0.8", "apito_juiz:-31@25.60~0.2", cortes=[(25.98, (540, 1000, 1.55))])
def gol_():                                                                     # ...so que no gol ele abraca ate desconhecido
    pu = lambda t, q=0: 90 * abs(sen(t * 11 + q)); m = V(TIO, 540, 1690, 1.12, lambda t: P(be=96, bd=96, ae=-30, ad=-30, expr="riso", pulo=pu(t), cab=6 * sen(t * 11)), sem=5.0, anda=False); a = [V(pessoa(1, True), 270, 1700, 1.04, lambda t: P(be=130, bd=84, ad=-20, expr="riso", pulo=pu(t, .25), cab=8), vira=1, sem=1.0, anda=False), V(pessoa(7, True), 810, 1700, 1.04, lambda t: P(be=130, bd=84, ad=-20, expr="riso", pulo=pu(t, -.25), cab=8), vira=-1, sem=2.0, anda=False)]
    def f(cr, t, d): [q.desenhar(cr, t, d) for q in (*a, m)]; papelada(540, 700, T(25.58), 26, 900, dur=1.2)(cr, t, d)
    return plano(cen(bar72(lambda t: 1.0), LN, .74), [f], cam=(540, 1060, 1.0), livre=True)


@pl(26.380, "impacto:-24@26.50~0.35", "pedras_caem:-28@26.52~0.3")
def cai_tio():                                                                  # e a do vo cai no bolso, desse tamanho
    q = lambda t: ek(t, 26.49, 26.56); v = V(AV, 540, 1640, 1.5, lambda t: P(be=84 - 62 * q(t), bd=84 - 62 * q(t), ae=14, ad=14, expr="surpreso" if t < T(26.5) else "triste", olhar=(.6, -.5) if t < T(26.5) else (.4, .8), curva=-8 * q(t), cab=8 * q(t), agacha=60 * q(t)), sem=4.0, anda=False)
    def f(cr, t, d):
        v.desenhar(cr, t, d); u = k01(t, 26.38, 26.49); x, y = 740, 1240 + 66 * q(t); bolso72(cr, 350, 1240 + 60 * q(t), 1.28, .8, .95 - .14 * q(t), t, "#6B6A74", 0, (None, None, "PAI")); pedra72(cr, x, -260 + (y - 40 + 260) * u * u, 1.75, "TIO|BETO", .3 * (1 - u), 5.0); bolso72(cr, x, y, 1.5, .4 + .75 * q(t), .95 - .12 * q(t), t, "#6B6A74", .05 * q(t), (), False); t > T(26.5) and [fumaca(x + e * 180, 1690, T(26.5), .4, 100)(cr, t, d) for e in (-1, 1)]
    return plano(cen(bar72(lambda t: 1.0), LN, .74), [f], cam=C0, livre=True)


# ==================================================================== 7. Tinha da minha prima. Do vizinho. Ate do carteiro
@pl(26.860, "camera:-27@27.34~0.3", "ov_notif:-29@27.52~0.3", cortes=[])
def prima_():                                                                   # a prima abraca o celular... e o vo la atras esperando o dele
    p = lambda: V(PRIMA, 400, 1690, 1.22, lambda t: P(**dict(_maos(PRIMA, 1.22, 40, -440), expr="feliz" if t < T(27.2) else "riso", olhar=(-.5, -.2), cab=-7 + 3 * sen(t * 9), quadril=14 * sen(t * 7))), sem=1.0, anda=False); a = p(); v = V(AV, lambda t, d: 950 - 130 * ease(k01(t, 26.86, 27.2)), 1660, 1.02, lambda t: P(be=84, bd=84, ae=14, ad=14, expr="feliz", olhar=(.7, 0)), vira=-1, sem=4.0, cad=1.8)
    v2 = V(AV, 760, 1640, .92, lambda t: P(be=84, bd=84, ae=14, ad=14, expr="feliz" if t < T(27.62) else "triste", olhar=(-.4, .1)), sem=4.0, anda=False)
    def cena_(cr, t, d): cen(quarto_prima72, LN, .74)(cr, t, d); v.desenhar(cr, t, d); bolsos(v, k=.8)(cr, t, d); a.desenhar(cr, t, d); anel72(cr, 110, 900, 1.0)
    def f(cr, t, d):
        if t < T(27.40): cena_(cr, t, d); q = 1 - k01(t, 27.32, 27.46); t > T(27.32) and (cr.set_source_rgba(1, 1, 1, q), cr.paint()); return
        chapado("#F2A6D8", "#C48BE8")(cr, t, d); cr.save(); cr.translate(540, 830); cr.rotate(-.04 + .01 * sen(t * 6)); rrect(cr, -350, -640, 700, 1290, 74, hexc("#2A2638"), lw=16); cr.save(); rrect(cr, -306, -580, 612, 1130, 30, hexc("#FFF1D0"), lw=9); cr.new_path(); cr.rectangle(-300, -574, 600, 1118); cr.clip(); cr.translate(-540, -1010); cen(quarto_prima72, LN, .74)(cr, t, d); v2.desenhar(cr, t, d); bolsos(v2, k=.8)(cr, t, d); a.desenhar(cr, t, d); cr.restore()
        [coracao(cr, -230 + i * 66 + 14 * sen(t * 6 + i), 470 - ((t - T(27.44)) * 900 + i * 170) % 900, .62) for i in range(3)]; cr.restore(); k = pop_(t, 27.62); k > .02 and pedra72(cr, 790, 1190, 1.45, "PRIMA", -.12, 2.0, k=k)
    return plano(None, [f], cam=C0, livre=True)


@pl(27.930, "janela_fecha:-25@28.32~0.3", "pedras_caem:-29@28.50~0.25", cortes=[(28.30, (540, 900, 1.12))])
def vizinho_():                                                                 # o vizinho ve o vo de bracos abertos e fecha a janela
    j = V(J, 540, 1560, 1.35, lambda t: P(be=30, bd=30 + 110 * ek(t, 28.12, 28.24), ad=20, expr="feliz" if t < T(28.08) else "medo", olhar=(0, .6)), sem=3.0, anda=False, sombra=False); v = V(AV, 540, 2170, 1.5, lambda t: P(be=96 - 60 * ek(t, 28.42, 28.62), bd=96 - 60 * ek(t, 28.42, 28.62), ae=14, ad=14, cab=5 * sen(t * 5)), costas=True, sem=4.0, anda=False)
    def f(cr, t, d):
        ceu_(cr, "#8FBF6E", "#A6CE82", 1920); [linha(cr, [(-60, 90 + i * 120), (1140, 90 + i * 120)], esc(hexc("#8FBF6E"), .13), 7) for i in range(16)]; rrect(cr, 214, 330, 652, 720, 10, (1, 1, 1), lw=13); rrect(cr, 256, 372, 568, 640, 4, hexc("#FFE3A8"), lw=10); cr.save(); cr.rectangle(256, 372, 568, 640); cr.clip(); quadro(cr, 700, 520, 150, 180, "#CFE6F8"); j.desenhar(cr, t, d); cr.restore(); k = ek(t, 28.24, 28.33)
        [(lambda x0, w: (rrect(cr, x0, 372, w, 640, 4, hexc("#3E7F5A"), lw=11), [rrect(cr, x0 + 18, 408 + i * 74, w - 36, 40, 6, esc(hexc("#3E7F5A"), .16), lw=5) for i in range(8) if w > 60]))(256 - 150 * (1 - k) if e < 0 else 540 + 134 * (1 - k) + 150 * (1 - k), 284 - 134 * (1 - k)) for e in (-1, 1)]; rrect(cr, 180, 1030, 720, 60, 8, (1, 1, 1), lw=12); [(circ(cr, 270 + i * 180, 1010, 34, hexc(("#E2553F", "#F2C230", "#F2879B", "#E2553F")[i]), lw=8), circ(cr, 270 + i * 180, 1010, 12, hexc("#FFF6E4"), stroke=False)) for i in range(4)]; t > T(28.33) and riscos(540, 700, T(28.33), .22, 14, 330, 470, (1, 1, 1), 18)(cr, t, d)
        v.desenhar(cr, t, d); u = k01(t, 28.40, 28.60); u > 0 and pedra72(cr, 540 + 300 * u, 560 + 620 * u * u + (0 if u < 1 else 0), 1.0, "JAIR", 4 * (1 - u), 4.0)
    return plano(None, [f], cam=(540, 960, 1.0), livre=True)


@pl(28.740, "ov_batida:-27@29.02", "risco_caneta:-31@29.24~0.3", "pedras_caem:-27@29.56~0.3", cortes=[(29.34, (400, 1120, 1.42))])
def carteiro_():                                                                # o carteiro ve bracos abertos e... entrega um pacote
    v = V(AV, 330, 1690, 1.16, lambda t: P(be=84 - 44 * ek(t, 29.0, 29.08), bd=84 - 44 * ek(t, 29.0, 29.08), ae=14 - 100 * ek(t, 29.0, 29.08), ad=14 - 100 * ek(t, 29.0, 29.08), frente=(t > T(29.03),) * 2, expr="feliz" if t < T(29.06) else "surpreso" if t < T(29.4) else "triste", olhar=(.7, 0) if t < T(29.4) else (.2, .7), agacha=12 * ek(t, 29.02, 29.08) + 10 * ek(t, 29.58, 29.64)), vira=1, sem=4.0, anda=False)
    z = V(ZE, lambda t, d: 1010 - 270 * ease(k01(t, 28.74, 28.98)) + 420 * k01(t, 29.34, 29.86) ** 1.5, 1690, 1.12, lambda t: (lambda q: P(bd=30 + 60 * q, ad=-16, be=30 + 90 * ek(t, 29.12, 29.22), ae=10, expr="feliz", olhar=(.8, 0)))(ek(t, 28.80, 28.98) * (1 - ek(t, 29.08, 29.2))), vira=lambda t, d: -1 if t < T(29.36) else 1, sem=6.0, cad=2.2)
    def f(cr, t, d):
        v.desenhar(cr, t, d); bolsos(v, k=.8)(cr, t, d); z.desenhar(cr, t, d); q = ek(t, 28.98, 29.06); zx = z.pos(t, d)[0]; bx, by = (zx - 178) * (1 - q) + 334 * q, 1190 + 90 * q + 12 * ek(t, 29.02, 29.08); cr.save(); cr.translate(bx, by); cr.rotate(.02 * sen(t * 6)); rrect(cr, -140, -110, 280, 210, 8, hexc("#D9A566"), lw=11); rrect(cr, -26, -110, 52, 210, 2, cla(hexc("#D9A566"), .22), lw=6); texto(cr, "FRÁGIL", 0, 14, 58, hexc("#C0432F")); cr.restore(); q >= 1 and [circ(cr, bx + e * 128, by + 74, 34, AV["pele"], lw=9) for e in (-1, 1)]
        u = k01(t, 29.42, 29.58); u > 0 and pedra72(cr, 520 + 90 * (1 - u), 500 + 846 * u * u, .84, "CARTEIRO", 1.2 * (1 - u) + .06, 6.0); t > T(29.58) and riscos(520, 1346, T(29.58), .2, 10, 120, 210, (1, 1, 1), 14)(cr, t, d)
    return plano(cen(frente72, LN, .74), [f], cam=(540, 1120, 1.06), livre=True)


# ==================================================================== 8. Eu fiquei com raiva de todo mundo. Ai eu achei uma pedrinha nova. De ontem
NN72 = ("PAI", "TIO", "PRIMA", "JAIR", "ZÉ", "CIDA", "LÉO", "CHEFE")


def braco_72(cr, L, s, x0, y0, xc, yc, x1, y1):
    """um braco so, desenhado por cima de outra pessoa (pro abraco): ombro, cotovelo e mao em pixels do cenario."""
    w = 62 * s if L["adulto"] else 50 * s; B._tubo(cr, [(x0, y0), (xc, yc), (x1, y1)], w * (1.0 if L["manga"] == "longa" else .84), L["camisa"] if L["manga"] == "longa" else L["pele"]); L["manga"] != "longa" and B._tubo(cr, [(x0, y0), (x0 + (xc - x0) * .86, y0 + (yc - y0) * .86)], w * 1.3, L["camisa"]); circ(cr, x1, y1, w * .58, L["pele"], lw=9)


@pl(29.880, "trovao:-30@29.96~0.5", "impacto:-28@30.02~0.2", "impacto:-28@30.18~0.2", "ov_sopro:-26@30.36~0.3", cortes=[(30.32, (540, 760, 1.75))])
def raiva_():                                                                   # de pe em cima do monte de pedras, batendo o pe: a fumaca sai pelas orelhas
    pisa = lambda t: 46 * max(sen(min(1, max(0, (t - T(29.90)) / .12)) * 3.14), sen(min(1, max(0, (t - T(30.06)) / .12)) * 3.14)); n = V(N, 540, 1150, 1.10, lambda t: P(be=36, bd=36, ae=-52, ad=-52, expr="bravo", olhar=(.5 * sen(t * 6), .45), corar=1.0, cab=4 * sen(t * 34), pulo=pisa(t)), sem=2.0, anda=False, idle=.3)
    def f(cr, t, d):
        pilha72(cr, 540, 1740, 20, .98, NN72, t, 6, treme=5 * (T(30.02) < t < T(30.3))); [vapor(540 + l * 186, 650, T(30.34), 1, 10, 230, 40)(cr, t, d) for l in (-1, 1) if t > T(30.34)]; n.desenhar(cr, t, d); [fumaca(540 + l * (170 + 90 * k01(t, a, a + .3)), 640, T(a), .34, 84, "#FFFFFF", 6, 90)(cr, t, d) for a in (30.10, 30.36, 30.52) for l in (-1, 1)]
    return plano(SALA, [f], cam=(540, 1080, 1.04), livre=True)


@pl(30.660, "passos:-32@30.70~0.7", "ov_batida:-26@30.86", "ov_batida:-26@31.14", "ov_batida:-26@31.42", "brilho:-30@31.62~0.35", cortes=[(31.54, (540, 960, 1.0))])
def vira_ret():                                                                 # ele vira de costas o retrato de cada um que disse nao... e lustra o dele
    HS = ((30.86, 200, PAI, "PAI"), (31.14, 540, TIO, "TIO BETO"), (31.42, 880, PRIMA, "PRIMA")); n = V(N, lambda t, d: 60 + 820 * k01(t, 30.70, 31.44), 1720, 1.02, lambda t: (lambda h: P(be=30, bd=40 + 126 * h, ad=6, expr="bravo", olhar=(.3, -.9), pulo=360 * h, agacha=14 * (1 - h)))(max([sen(min(1, max(0, (t - T(a) + .13) / .26)) * 3.14) for a, *_ in HS])), vira=1, sem=2.0, cad=2.4)
    def f(cr, t, d):
        if t < T(31.54) - 1e-3:
            for a, x, L, nm in HS: k = ek(t, a, a + .10); cr.save(); cr.translate(x, 380); cr.rotate(.12 * math.exp(-max(0, t - T(a)) * 6) * sen((t - T(a)) * 26) if t > T(a) else 0); retrato72(cr, 0, 200, L, k, .98, 1.0, t); cr.restore(); rrect(cr, x - 120, 800, 240, 62, 10, hexc("#F2C230"), lw=8); texto(cr, nm, x, 846, 44 if len(nm) > 5 else 50, B.LINHA)
            n.desenhar(cr, t, d); return
        cr.save(); cr.translate(540, 720); cr.rotate(.012 * sen(t * 30)); retrato72(cr, 0, 0, N, 0, 2.35, 2.0, t); cr.restore(); rrect(cr, 330, 1210, 420, 110, 16, hexc("#F2C230"), lw=11); texto(cr, "EU", 540, 1296, 92, B.LINHA); a = 240 * sen((t - T(31.54)) * 17); x, y = 600 + a, 760 - .30 * a; braco_entra(cr, 1240, 1500, x + 40, y + 60, N["camisa"], N["pele"], 170, .5); cr.save(); cr.translate(x, y); cr.rotate(.3 + .1 * sen(t * 17)); poly(cr, [(-130, -84), (20, -120), (140, -70), (120, 74), (-20, 110), (-126, 66)], hexc("#F2D06B"), lw=12); [linha(cr, [(q, -60), (q + 14, 56)], hexc("#D9AE3E"), 8) for q in (-60, 0, 58)]; cr.restore(); circ(cr, x + 40, y + 50, 66, N["pele"], lw=11); pisca([(330, 420), (760, 400), (330, 1010)], T(31.62), .3, 46)(cr, t, d)
    return plano(cen(parede72, LN, .74), [f], cam=C0, livre=True)


@pl(31.980, "saco_arrasta:-28@32.0~0.35", "plic:-22@32.46", "plic:-25@32.60", cortes=[(32.44, (540, 1080, 1.5))])
def achei_():                                                                   # sacode o bolso vazio de cabeca pra baixo e cai uma pedrinha
    def f(cr, t, d):
        q = 20 * sen(t * 38) * (t < T(32.44)); mesinha72(cr, 540, 1240, 1.75); cr.save(); cr.translate(540 + .5 * q, 900 + q); cr.rotate(3.1416 + .05 * sen(t * 30)); bolso72(cr, 0, 0, 2.0, .34 + .1 * abs(sen(t * 19)), .78, t, "#6B6A74", 0, (), False); cr.restore()
        [braco_entra(cr, 540 + l * 760, 120, 540 + l * 128 + .5 * q, 452 + q, N["camisa"], N["pele"], 180, .5) for l in (-1, 1)]; [circ(cr, 540 + 150 * sen(i * 4.1), 940 + ((t * 700 + i * 90) % 330), 8 + 3 * (i % 2), hexc("#C9B79C"), lw=4) for i in range(7) if t < T(32.5)]
        u = k01(t, 32.30, 32.46); v = max(0, t - T(32.46)); y = 910 + 280 * u * u - (210 * abs(sen(min(3.14, v * 13))) * math.exp(-v * 5) if v else 0); t > T(32.30) and pedra72(cr, 560 + 60 * min(1, v * 4), y, .50, None, 7 * u + 4 * v, 9.0); v > 0 and riscos(560, 1200, T(32.46), .22, 12, 110, 210, (1, 1, 1), 15)(cr, t, d)
    return plano(SALA, [f], cam=C0, livre=True)


@pl(32.720, "brilho:-28@32.90~0.6", "ov_sopro:-31@33.30~0.4", cortes=[(33.22, (640, 1090, 1.40))])
def nova_():                                                                    # novinha: ainda sai fumaca, e tem ate etiqueta
    n = V(N, 360, 1960, 2.05, lambda t: P(be=20, bd=20, expr="neutro" if t < T(32.95) else "surpreso", olhar=(.45, .95), cab=8, curva=3), sem=2.0, anda=False, idle=.4)
    def f(cr, t, d):
        fininho(n, .6)(cr, t, d); y = 1160 + 6 * sen(t * 5); braco_entra(cr, 1060, 1800, 610, y + 116, N["camisa"], N["pele"], 180, .5); ellipse(cr, 600, y + 100, 170, 52, N["pele"], lw=12); vapor(600, y - 90, 0.0, 3, 150, 250, 22)(cr, t, d); pedra72(cr, 600, y, 1.02, None, .04 * sen(t * 6), 9.0, cor="#B4B2CC"); a = .16 * sen(t * 8)
        cr.save(); cr.translate(694, y - 30); linha(cr, [(-20, 0), (60, 60)], B.LINHA, 9); cr.translate(60, 60); cr.rotate(a); poly(cr, [(0, -10), (40, -48), (210, -48), (210, 48), (40, 48)], hexc("#FFE58A"), lw=11); circ(cr, 34, 0, 11, (1, 1, 1), lw=7); texto(cr, "NOVA", 128, 24, 66, hexc("#E2553F")); cr.restore(); pisca([(500, 1060), (710, 1040), (550, 1240)], T(32.86), .34, 44)(cr, t, d)
    return plano(SALA, [f], cam=C0, livre=True)


@pl(33.660, "pagina:-26@33.72", "pop:-25@34.02", "plic:-25@34.24")
def ontem_():                                                                   # a folha de hoje voa, e a pedrinha sai de dentro do ONTEM
    def f(cr, t, d):
        k = pop_(t, 34.02); w = .02 * sen(t * 34) * (T(33.86) < t < T(34.04)); cr.save(); cr.translate(540, 760); cr.rotate(w); C8.calendario_ontem(cr, 0, 0, 2.35); cr.restore(); u = k01(t, 33.74, 34.06)
        if u < 1: cr.save(); cr.translate(540 + 760 * u, 760 - 520 * u + 300 * u * u); cr.rotate(1.5 * u); cr.scale(2.35, 2.35); rrect(cr, -170, -190, 340, 380, 14, (1, 1, 1), lw=12); rrect(cr, -170, -190, 340, 100, 14, hexc("#3E7F8B"), lw=11); texto(cr, "HOJE", 0, 60, 88, B.LINHA); cr.restore()
        if k > .02: ellipse(cr, 540, 1040, 118 * k, 86 * k, hexc("#4A4560"), lw=13); [poly(cr, [(540 + 112 * k * math.cos(a), 1040 + 80 * k * sen(a)), (540 + 190 * k * math.cos(a + .2), 1040 + 140 * k * sen(a + .2)), (540 + 112 * k * math.cos(a + .5), 1040 + 80 * k * sen(a + .5))], (1, 1, 1), lw=9) for a in [i * .785 for i in range(8)]]
        q = k01(t, 34.06, 34.24); v = max(0, t - T(34.24)); t > T(34.02) and pedra72(cr, 540 + 150 * q, 1040 - 190 * sen(q * 2.2) + 320 * q * q - 40 * abs(sen(min(3.14, v * 14))) * math.exp(-v * 5), .62 + .36 * q, None, 5 * q, 9.0, cor="#B4B2CC"); rrect(cr, 330, 1300, 700, 44, 10, hexc("#8A5238"), lw=11); t > T(34.24) and vapor(690, 1110, T(34.24), 2, 80, 150, 16)(cr, t, d)
    return plano(raios("#BFE3DA", "#D6F0E6", 540, 900), [f], cam=C0, livre=True)


# ==================================================================== 9. Tava escrito: Nino
def nino_letras(cr, n, s=1.0):
    """NINO gravado, letra por letra (n = quantas ja apareceram), no centro (0, 0)."""
    for i, (a, x) in enumerate((("N", -74), ("I", -26), ("N", 22), ("O", 78))):
        if i < n: texto(cr, a, x * s, 28 * s + 4, 78 * s, cla(hexc("#B4B2CC"), .62)); texto(cr, a, x * s, 28 * s, 78 * s, hexc("#3A3450"))


@pl(34.620, "ov_corrida:-33@34.66~0.15", "risco_caneta:-30@34.98~0.12", "risco_caneta:-30@35.14~0.12", "risco_caneta:-30@35.30~0.12", "impacto:-22@35.52~0.5", cortes=[(35.50, (540, 880, 1.42))])
def escrito_():                                                                 # a lupa chega: tem uma coisa escrita, letra por letra... e o nome dele
    def f(cr, t, d):
        k = ek(t, 34.68, 34.92); x, y = 1180 - 640 * k, 1500 - 620 * k; [braco_entra(cr, 180, 2050, 470, 1090, N["camisa"], N["pele"], 180, .5)]; ellipse(cr, 540, 1010, 190, 58, N["pele"], lw=12); pedra72(cr, 540, 900, .62, None, 0, 9.0, cor="#B4B2CC"); braco_entra(cr, 1300, 2050, x + 250, y + 470, N["camisa"], N["pele"], 180, .5); n = sum(t > T(a) for a in (35.0, 35.16, 35.32, 35.52)); tr = 5 * sen(t * 60) * (t > T(35.52))
        lupa72(cr, x, y, 2.12, -.62)
        cr.save(); cr.new_path(); cr.arc(x, y, 311, 0, 6.3); cr.clip(); chapado("#CFEFFB", "#E8F8FF")(cr, t, d); cr.translate(540 + tr, 880); pedra72(cr, 0, 0, 2.75, None, 0, 9.0, cor="#B4B2CC"); nino_letras(cr, n, 2.45); [circ(cr, (q - 1.5) * 118 + 40 * sen(i * 5.0 + q), 20 + 70 * sen(i * 3.7 + q * 2), 40, hexc("#A3A1BC"), stroke=False) for q in range(4) if q >= n for i in range(5)]; cr.restore(); linha(cr, [(x - 214, y - 110), (x - 130, y - 210)], (1, 1, 1), 30)
        circ(cr, x + 262, y + 478, 74, N["pele"], lw=11); t > T(35.52) and riscos(540, 880, T(35.52), .26, 16, 380, 560, (1, 1, .75), 22)(cr, t, d)
    return plano(SALA, [f], cam=C0, livre=True)


@pl(35.800, "coracao:-24@35.82~0.45")
def olho_():                                                                    # o olho dele, com o proprio nome dentro
    def r(cr, t): ceu_(cr, "#8E9AD8", "#8E9AD8"); pedra72(cr, 0, 6, 1.28, None, .03 * sen(t * 40), 9.0, cor="#B4B2CC"); cr.translate(0, 6); nino_letras(cr, 4, 1.22)
    return plano(olhao(N, lambda t: (.05 * sen(t * 46), .05), abre=lambda t: .80 + .34 * ek(t, 35.82, 35.94), reflexo=r), [], cam=C0)


# ==================================================================== 10. "Agora nao, vo. To jogando."
def _tv_luz(cr, t): cr.set_source_rgba(*((.45, .75, 1) if int(t * 9) % 2 else (.75, .55, 1)), .13); cr.rectangle(-400, -200, 1900, 2400); cr.fill()
def _ontem_sala(cr, t, d): sala72(cr, t, d, tapete=False); rrect(cr, 330, 350, 340, 380, 8, hexc("#8CCED3"), stroke=False); C8.calendario_ontem(cr, 500, 560, .92)
def _nino_joga(t, fala=0.0): return V(N, 280, 1700, 1.12, lambda t: P(**dict(_maos(N, 1.12, 58, -298 + 5 * sen(t * 40)), agacha=70, expr="feliz" if not fala else "neutro", olhar=(.25, .55), cab=3 * sen(t * 13))), sem=2.0, anda=False, fala=fala, sombra=False)


@pl(36.330, "ov_pisca:-33@36.36~0.2", "ov_pisca:-33@36.60~0.2", "ov_pisca:-33@36.92~0.2", cortes=[(36.92, (440, 1120, 1.42))])
def jogando_():                                                                 # ontem: o vo de bracos abertos do lado, e o Nino sem tirar o olho do jogo
    n = _nino_joga(0, 1.0); v = V(AV, lambda t, d: 770 - 30 * ease(k01(t, 36.33, 36.6)), 1690, 1.06, lambda t: P(be=86 + 4 * sen(t * 6), bd=86 - 4 * sen(t * 6), ae=14, ad=14, expr="feliz", olhar=(.9, .5), cab=4, inclina=4), vira=-1, sem=4.0, anda=False)
    def f(cr, t, d): cen(lambda c, a, b: S.sofa12(c, -150, 1700, 1.22, "#8E6FC9", 0, (0, 26, 0)), LN, .8)(cr, t, d); v.desenhar(cr, t, d); bolsos(v, k=.8)(cr, t, d); n.desenhar(cr, t, d); manete72(cr, 280, 1420 + 5 * sen(t * 40), 1.0, .04 * sen(t * 11)); [circ(cr, 280 + l * 84, 1436 + 5 * sen(t * 40 + l), 34, N["pele"], lw=9) for l in (-1, 1)]; _tv_luz(cr, t)
    return plano(cen(_ontem_sala, LN, .74), [f], cam=(540, 1130, 1.06), livre=True, clima="noite")


@pl(37.200, "ov_notif:-27@37.44~0.3")
def tv_():                                                                      # e o jogo dele era... de abraco
    return plano(chapado("#3A3260", "#241E44"), [lambda cr, t, d: tv72(cr, 540, 820, .94, lambda c: jogo72(c, t, ek(t, 37.22, 37.44))), fininho(V(N, 540, 2060 , 1.5, P(be=40, bd=40, ae=-60, ad=-60), costas=True, sem=2.0, anda=False, sombra=False), .8)], cam=C0, livre=True)


@pl(37.660, "pedras_caem:-27@37.86~0.3")
def ontem2_():                                                                  # os bracos do vo descem, e a pedrinha cai no bolso
    k = lambda t: ek(t, 37.68, 37.86); v = V(AV, 640, 1690, 1.5, lambda t: P(be=86 - 66 * k(t), bd=86 - 66 * k(t), ae=14 - 6 * k(t), ad=14 - 6 * k(t), expr="feliz" if t < T(37.7) else "sorri_cansado", olhar=(.8, .5), cab=7 * k(t), curva=6 * k(t)), vira=-1, sem=4.0, anda=False); n = _nino_joga(0)
    def f(cr, t, d): v.desenhar(cr, t, d); bolsos(v, k=.8)(cr, t, d); u = k01(t, 37.72, 37.88); u > 0 and u < 1 and (pedra72(cr, 420 + 60 * u, 860 + 440 * u * u, .60, None, 3 * u, 9.0, cor="#B4B2CC")); t > T(37.88) and pedra72(cr, 470, 1262, .52, "NINO", .1, 9.0, cor="#B4B2CC"); t > T(37.88) and pancada(470, 1290, T(37.88), .10, 150)(cr, t, d); cr.save(); cr.translate(-90, 160); n.desenhar(cr, t, d); manete72(cr, 280, 1420 + 5 * sen(t * 40), 1.0); [circ(cr, 280 + l * 84, 1436, 34, N["pele"], lw=9) for l in (-1, 1)]; cr.restore(); _tv_luz(cr, t)
    return plano(cen(_ontem_sala, LN, .74), [f], cam=(560, 1060, 1.12), livre=True, clima="noite")


# ==================================================================== 11. Eu nem lembrava
@pl(38.090, "ov_sopro:-31@38.14~0.2", "impacto:-22@38.56~0.4", "rachadura:-25@38.60~0.4", cortes=[(38.50, (540, 1290, 1.30))])
def lembrava_():                                                                # na cabeca dele so tinha o jogo; o vo aparece apagadinho... e a pedra pesa
    q = lambda t: ek(t, 38.50, 38.58); n = V(N, 540, 1690, 1.30, lambda t: P(bd=112, ad=98, be=20, frente=(False, True), alcance=1.25, expr="pensativo", olhar=(-.3, -.8), cab=8) if t < T(38.50) - 1e-3 else P(**dict(_maos(N, 1.30, 92, -300 + 290 * q(t), agacha=66), agacha=62 * q(t), frente=(True, True), expr="surpreso", olhar=(0, .9), cab=6, curva=8)), sem=2.0, anda=False, idle=.3)
    def f(cr, t, d):
        if t < T(38.50) - 1e-3:
            k = pop_(t, 38.12); n.desenhar(cr, t, d); [circ(cr, 420 - i * 26, 1010 - i * 62, 16 + 9 * i, (1, 1, 1), lw=9) for i in range(2)]; cr.save(); cr.translate(500, 660); cr.scale(max(.02, k), max(.02, k)); [circ(cr, a, b, r, (1, 1, 1), lw=13) for a, b, r in ((-250, 20, 130), (250, 10, 140), (-110, -110, 150), (110, -120, 150), (0, 110, 170), (-150, 100, 130), (150, 110, 130))]; [circ(cr, a, b, r, (1, 1, 1), stroke=False) for a, b, r in ((-250, 20, 124), (250, 10, 134), (-110, -110, 144), (110, -120, 144), (0, 110, 164), (0, 0, 200), (-150, 100, 124), (150, 110, 124))]
            g = ek(t, 38.34, 38.46); [cr.push_group(), cr.save(), cr.translate(150, 0), cr.scale(.62, .62), V(AV, 0, 300, .62, ABERTO, sem=4.0, anda=False, sombra=False).desenhar(cr, t, 1), cr.restore(), cr.pop_group_to_source(), cr.paint_with_alpha(.75 * g)] if g > .02 else None; manete72(cr, -110 * g, 6 + 8 * sen(t * 12), 1.65 - .5 * g, .1 * sen(t * 9)); cr.restore(); return
        poly(cr, [(330, 1650), (430, 1626), (650, 1626), (752, 1652), (700, 1720), (380, 1720)], hexc("#3E241A"), lw=11) if t > T(38.56) else None; n.desenhar(cr, t, d); y = 1330 + 330 * q(t); pedra72(cr, 540, y, .86, "NINO", .04, 9.0, cor="#B4B2CC"); [circ(cr, 540 + l * 104, y + 6, 40, N["pele"], lw=10) for l in (-1, 1)]; t > T(38.56) and ([poly(cr, [(540 + e * 210, 1670), (540 + e * 330, 1560 - 20 * abs(e)), (540 + e * 300, 1690)], hexc("#C98A5A"), lw=10) for e in (-1, 1)], lascas(540, 1650, T(38.56), 12, 620, "#C98A5A", -1.57, 2.6)(cr, t, d) if t < T(38.9) else None, pancada(540, 1640, T(38.56), .16, 330)(cr, t, d))
    return plano(SALA, [f], cam=(540, 1090, 1.02), livre=True)


# ==================================================================== 12. Perguntei por que ele nunca reclamou. Ele falou: "Pedra, a gente acostuma."
@pl(39.000, "pedras_caem:-30@39.10~0.2", "pedras_caem:-30@39.26~0.2", "ov_pisca:-29@39.52~0.2", cortes=[(39.46, (520, 1020, 1.36))])
def sobe_():                                                                    # ele sobe nas pedras pra ficar da altura do vo, e pergunta
    vo = sentado(760, 1670, 1.06, lambda t: P(be=30, bd=30, agacha=76, expr="neutro" if t < T(39.5) else "surpreso", olhar=(-.8, -.1), cab=4), nomes=((None, None, "PAI"), (None, None, "TIO"))); H1 = lambda t: 112 * ek(t, 39.04, 39.14) + 112 * ek(t, 39.20, 39.30); n = V(N, lambda t, d: 60 + 100 * k01(t, 39.0, 39.14) + 124 * k01(t, 39.18, 39.32), lambda t, d: 1700 - H1(t), 1.02, lambda t: P(be=34, bd=60, expr="triste", olhar=(.9, .1), pulo=60 * max(sen(k01(t, 39.03, 39.15) * 3.14), sen(k01(t, 39.19, 39.32) * 3.14))) if t < T(39.42) else P(**dict(OMBROS, expr="triste", olhar=(.9, .1), cab=-5)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): vo(cr, t, d); [pedra72(cr, x, y, .82, a, r, i) for i, (x, y, a, r) in enumerate(((150, 1660, "ZÉ", .06), (300, 1660, "LÉO", -.08), (296, 1546, "JAIR", .05)))]; n.desenhar(cr, t, d); k = pop_(t, 39.50); k > .02 and (cr.save(), cr.translate(330, 700), cr.scale(k, k), texto(cr, "?", 0, 60, 210, hexc("#F7C948"), contorno=B.LINHA, lw=26), cr.restore())
    return plano(SALA, [f], cam=(540, 1130, 1.04), livre=True)


@pl(39.860, "pagina:-26@39.90~0.4", "ov_sopro:-31@40.04~0.25", "noite_grilos:-33@40.36~0.45", cortes=[(40.38, (690, 1000, 1.85))])
def reclamou_():                                                                # o livro de reclamacoes: em branco, com teia e a aranha dormindo
    n = V(N, 540, 1330, 1.75, lambda t: P(be=30, bd=30, expr="surpreso", olhar=(.5 * sen(t * 9), .95), cab=3 * sen(t * 5)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        fininho(n, .7)(cr, t, d); k = .06 + .94 * ek(t, 39.88, 40.02); cr.save(); cr.translate(540, 960); cr.scale(k, 1); livro72(cr, 0, 0, 1.12, t); aranha72(cr, 300, 170, .86, t); cr.restore(); [circ(cr, 540 + l * 486 * k, 1000, 62, N["pele"], lw=11) for l in (-1, 1)]; t > T(40.0) and [fumaca(540 + q * 500, 1290, T(40.0), .45, 110, "#E9DFCF", 6, 40)(cr, t, d) for q in (-1, 1)]; T(40.02) < t and (cr.save(), cr.translate(160 + 300 * (t - T(40.02)), -620 * (t - T(40.02))), borboleta(540, 760, "#B7A894", 1.5)(cr, t, d), cr.restore())
    return plano(SALA, [f], cam=C0, livre=True)


@pl(40.870, "vassoura:-33@41.0~0.6", cortes=[(41.70, (600, 960, 1.72))])
def falou_():                                                                   # o vo faz carinho na pedra no colo, que nem num gato
    vo = sentado(600, 1660, 1.2, lambda t: (lambda a, b: P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), agacha=76, expr="sorri_cansado" if t < T(41.62) else "feliz", olhar=(0, .7) if t < T(41.55) else (-.6, .1), cab=5 * sen(t * 4), fala=1.0 * (t > T(41.69))))(alcance(AV, 1.2, -140, -330, -1, 1, 76), alcance(AV, 1.2, 60 + 80 * sen(t * 10), -430, 1, 1, 76)), k=.95, nomes=((None, None, "TIO"), (None, None, "PRIMA"))); n = V(N, 150, 1720, 1.0, P(be=20, bd=20, expr="triste", olhar=(.9, -.3), cab=4), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): vo(cr, t, d); a, b = mao(cr, 1); pedra72(cr, 604, 1290 + 3 * sen(t * 10), 1.02, "PAI", .03 * sen(t * 10), 1.0); circ(cr, 600 + 60 + 80 * sen(t * 10) - 60, 1222, 38, AV["pele"], lw=10); circ(cr, 478, 1320, 38, AV["pele"], lw=10); n.desenhar(cr, t, d)
    return plano(SALA, [f], cam=(560, 1110, 1.06), livre=True)


@pl(42.220, "ronco:-28@42.24~0.45")
def dorme_():                                                                   # ele dorme com uma de travesseiro
    r = lambda t: .5 + .5 * sen(t * 7); v = V(AV, 900, 1236, .95, P(be=8, bd=8, expr="sono"), inclina=-76, sem=4.0, anda=False, sombra=False, idle=.2)
    def f(cr, t, d):
        cama72(cr, 130, 1300, .98); pedra72(cr, 300, 1262, 1.45, "PRIMA", .04, 2.0); v.desenhar(cr, t, d); cama72(cr, 130, 1300, .98, True, r(t))
        for i in range(3): u = (t * 1.1 + i * .33) % 1; texto(cr, "Z", 420 + 130 * u, 900 - 300 * u, 70 + 70 * u, (1, 1, 1), contorno=B.LINHA, lw=20)
    return plano(cen(quarto_vo72, LN, .74), [f], cam=(540, 1060, 1.05), livre=True)


@pl(42.700, "dedo_vidro:-29@42.76~0.25")
def cafe_():                                                                    # e toma cafe com outra: faz ate um brinde
    k = lambda t: ek(t, 42.72, 42.86); v = V(AV, 250, 1700, 1.08, lambda t: (lambda b: P(be=24, bd=b[0], ad=b[1], frente=(False, True), agacha=76, expr="feliz", olhar=(.9, .1), cab=5 * k(t)))(alcance(AV, 1.08, 236, -470 - 60 * k(t), 1, 1, 76)), vira=1, sem=4.0, anda=False, sombra=False)
    def f(cr, t, d): cadeira72(cr, 250, 1700, 1.0); cadeira72(cr, 850, 1700, 1.0); pedra72(cr, 850, 1318, 1.62, "TIO|BETO", .03 * sen(t * 5), 5.0); cadeira72(cr, 850, 1700, 1.0, True); cadeira72(cr, 250, 1700, 1.0, True); v.desenhar(cr, t, d); hx, hy = mao(cr, 1); mesinha72(cr, 560, 1390, .92); xicara72(cr, 660, 1384, .9, t, "#F2C230"); xicara72(cr, hx + 34, hy + 34, .9, t); circ(cr, hx, hy, 36, AV["pele"], lw=9)
    return plano(cen(lambda cr, t, d: S.cozinha12(cr, t, d), LN, .74), [f], cam=(596, 1130, 1.05), livre=True)


@pl(43.150, "suspiro:-29@43.26~0.3")
def sorriso_():                                                                 # mas quando o Nino abaixa a cabeca, o sorriso dele cai
    v = V(AV, 560, 2010, 2.0, lambda t: P(be=24, bd=24, expr="feliz" if t < T(43.30) else "triste", olhar=(-.4, .3) if t < T(43.30) else (.2, .9), cab=6 * ek(t, 43.3, 43.45), curva=4 * ek(t, 43.3, 43.45)), sem=4.0, anda=False, idle=.3)
    return plano(SALA, [fininho(v, .6)], cam=(560, 960, 1.34), livre=True)


# ==================================================================== 13. Eu larguei tudo e abracei ele. E a minha pedrinha virou areia. So a minha
@pl(43.580, "pop:-29@43.76", "toc_balao:-28@43.94", "ov_batida:-27@43.98", "pedras_caem:-31@44.00~0.25", "ov_corrida:-29@44.12~0.3", cortes=[(44.10, (470, 1330, 1.45))])
def larguei_():                                                                 # ele larga tudo no chao, ate a pipoca, e corre
    x = lambda t, d: 420 + 1300 * max(0, t - T(44.08)) ** 1.3; n = V(N, x, 1690, 1.28, lambda t: P(**dict(_maos(N, 1.28, 150, -360), expr="triste", olhar=(.8, 0))) if t < T(43.74) else P(be=96, bd=96, ae=20, ad=20, expr="choro", olhar=(.9, 0), pulo=30 * sen(k01(t, 43.74, 43.9) * 3.14), inclina=16 * ek(t, 44.04, 44.12)), vira=1, sem=2.0, cad=3.2)
    ITENS = ((manete72, 420, 1290, 330, 1650, 1.0, 2.6), (pipoca72, 610, 1330, 660, 1610, .95, 1.75), (fones72, 420, 1092, 170, 1640, 1.20, -2.4), (celular72, 262, 1300, 500, 1660, 1.1, 1.5))
    def f(cr, t, d):
        n.desenhar(cr, t, d)
        for i, (g, x0, y0, x1, y1, e, r) in enumerate(ITENS):
            u = k01(t, 43.74 + .02 * i, 43.94 + .02 * i); q = max(0, t - T(43.94 + .02 * i)); y = y0 + (y1 - y0) * u * u - 90 * abs(sen(min(3.14, q * 15))) * math.exp(-q * 5); g(cr, x0 + (x1 - x0) * u, y, e, rot=r * u)
        t > T(43.95) and [circ(cr, 690 + 210 * q * (1 - math.exp(-(t - T(43.95)) * 7)), 1640 + 30 * sen(q * 9) - 130 * abs(sen(min(3.14, (t - T(43.95)) * (9 + 2 * abs(q))))), 22, hexc("#FFF6D8"), lw=7) for q in (-.6, .1, .5, .9, 1.4)]; t > T(44.1) and [fumaca(440 + 160 * i, 1670, T(44.1 + .05 * i), .4, 100)(cr, t, d) for i in range(3)]
    return plano(SALA, [f], cam=(520, 1130, 1.06), livre=True)


def abraco_vo(chega=None, expr=None, x=540, y=1660, s=1.2, bal=0.0, k=1.0, nomes=NOM, quem=None, qs=1.08, qag=0.0, qy=66, sem=2.0):
    """alguem (de costas pra nos; padrao = Nino) abracado no vo sentado; os bracos do vo passam por cima. chega(t) 0..1 = a pessoa chegando pela esquerda. Adulto: qs=.98, qag=118."""
    q = chega or (lambda t: 1.0); L = quem or N; vo = sentado(x, y, s, lambda t: P(be=20 + 62 * (q(t) < 1), bd=20 + 62 * (q(t) < 1), ae=10, ad=10, agacha=76, expr=val(expr, t) if expr else "calmo", olhar=(-.7, .5) if q(t) < 1 else (0, .6), cab=7 * q(t) - 2, curva=2, alcance=.3 if q(t) >= 1 else 1.0), k=k, bal=bal, nomes=nomes, bolso=True)
    n = V(L, lambda t, d: x - 760 * (1 - q(t)), lambda t, d: y + qy - 170 * sen(q(t) * 3.14), qs, lambda t: P(be=150, bd=150, ae=-24, ad=-24, cab=-8, agacha=qag * (q(t) >= .9), inclina=14 * (1 - q(t))), costas=True, sem=sem, anda=False, sombra=False)
    def f(cr, t, d):
        vo(cr, t, d); n.desenhar(cr, t, d)
        if q(t) >= 1: h = 5 * sen(t * 6); [braco_72(cr, AV, s, x + l * 104 * s / 1.2, y - 470, x + l * 236 * s / 1.2, y - 330 + h, x + l * 62, y - 226 - 58 * (l > 0) + h) for l in (-1, 1)]
    f.vo, f.n = vo, n; return f


@pl(44.460, "impacto:-26@44.66~0.3", "suspiro:-30@44.92~0.5", "coracao:-30@45.12~0.4", cortes=[(44.95, (540, 1090, 1.62))])
def abracei_():                                                                 # e pula no colo do vo; a poltrona balanca, e o vo demora um pouco pra acreditar
    a = abraco_vo(lambda t: k01(t, 44.46, 44.66), lambda t: "surpreso" if t < T(45.18) else "calmo")
    def f(cr, t, d): cr.save(); cr.translate(540, 1690); cr.rotate(.05 * math.exp(-max(0, t - T(44.66)) * 6) * sen((t - T(44.66)) * 24) if t > T(44.66) else 0); cr.translate(-540, -1690); a(cr, t, d); cr.restore(); t > T(45.18) and pisca([(300, 960), (790, 900), (240, 1200)], T(45.2), .4, 34)(cr, t, d)
    return plano(SALA, [f], cam=(540, 1150, 1.08), livre=True)


def _areia_mao(cr, x, y, k, t, L=AV):
    """montinho de areia em cima da mao, escorrendo pelos dedos."""
    monte72(cr, x, y, 190 * k, 120 * k); [escorre72(cr, x + q * 104, y + 24, 1980, t, 46 - 8 * abs(q), k, q) for q in (-1, 0, 1)]


@pl(45.700, "rachadura:-28@45.88~0.2", "rachadura:-27@46.12~0.2", "rachadura:-26@46.32~0.2", "ov_batida:-23@46.52", "queda_folhas:-28@46.56~0.6", cortes=[(46.88, (540, 1010, 1.0))])
def areia_():                                                                   # na mao do vo, a pedra NINO racha, acende... e vira areia
    v = V(AV, 730, 1700, 1.35, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(-.4, .9), cab=-6, curva=-3), sem=4.0, anda=False, sombra=False); n = V(N, 330, 1660, 1.35, lambda t: P(be=20, bd=20, expr="riso" if t > T(47.0) else "surpreso", olhar=(.4, .9), cab=6, curva=3), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        r = .30 * (t > T(45.88)) + .35 * (t > T(46.12)) + .35 * (t > T(46.32)); w = 7 * sen(t * 70) * r
        if t < T(46.88) - 1e-3:
            raios("#F2B77A", "#F7CB92", 540, 900)(cr, t, d); braco_entra(cr, 540, 2100, 540, 1230, AV["camisa"], AV["pele"], 230, .6); ellipse(cr, 540, 1130, 300, 88, AV["pele"], lw=14); [B._tubo(cr, [(540 + q * 230, 1150), (540 + q * 330, 1040)], 74, AV["pele"]) for q in (-1, 1)]
            if t < T(46.52): (r > .2) and [linha(cr, [(540 + 330 * math.cos(a), 890 + 300 * sen(a)), (540 + (400 + 60 * r) * math.cos(a), 890 + (370 + 60 * r) * sen(a))], hexc("#FFE9A0"), 20 * r) for a in [i * .52 + t for i in range(12)]]; pedra72(cr, 540 + w, 890 + .4 * w, 2.15, "NINO", .02 * w * .2, 9.0, racha=r, cor="#B4B2CC")
            else: monte72(cr, 540, 1120, 280, 170 * ek(t, 46.52, 46.66)); [escorre72(cr, 540 + q * 215, 1180, 1980, t, 62, ek(t, 46.60, 46.75), q) for q in (-1, 1)]; puff72(cr, 540, 900, t, T(46.52), 230, 26, .34, 90)
            return
        SALA(cr, t, d); v.desenhar(cr, t, d); n.desenhar(cr, t, d); braco_entra(cr, 1010, 1640, 600, 1290, AV["camisa"], AV["pele"], 120, .5); ellipse(cr, 545, 1240, 150, 42, AV["pele"], lw=12); _areia_mao(cr, 545, 1226, .8, t)
    return plano(None, [f], cam=C0, livre=True)


@pl(47.220, "apito_triste:-31@47.62~0.35", cortes=[(47.60, (540, 960, 1.0))])
def so_minha():                                                                 # so a dele: um montinho de areia do lado da montanha de pedra
    n = V(N, 262, 1700, .92, lambda t: P(be=20, bd=60, expr="feliz" if t < T(47.6) else "triste", olhar=(.3, .9) if t < T(47.6) else (.8, -.8), cab=0 if t < T(47.6) else -6), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): pilha72(cr, 830, 1720, 26, 1.02, NN72, t, 7, 2.0); n.desenhar(cr, t, d); monte72(cr, 440, 1712, 120, 84); t < T(47.8) and escorre72(cr, 440, 1440, 1630, t, 18, 1 - .6 * k01(t, 47.6, 47.8))
    return plano(SALA, [f], cam=(400, 1420, 2.0), livre=True)


# ==================================================================== 14. Entao eu peguei o telefone e liguei pra lista inteira
@pl(48.030, "encaixe:-24@48.42", "linha_puxao:-32@48.44~0.2", cortes=[(48.40, (560, 1050, 1.42))])
def telefone_():                                                                # ele arranca o fone do gancho, com cara de quem decidiu
    k = lambda t: ek(t, 48.34, 48.46); n = V(N, 400, 1700, 1.26, lambda t: (lambda a: P(be=40, ae=-60, bd=a[0], ad=a[1], frente=(False, True), expr="serio", olhar=(.8, .4) if t < T(48.42) else (.5, -.1), cab=7 * k(t)))(alcance(N, 1.26, 340 - 170 * k(t), -350 - 250 * k(t), 1, 1)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): mesinha72(cr, 800, 1370, 1.0); C9.telefone69(cr, 800, 1356, 1.02, t > T(48.36), 0, t); n.desenhar(cr, t, d); hx, hy = mao(cr, 1); t > T(48.36) and (corda(cr, 800, 1290, hx + 20, hy + 70, 90, "#C0432F", 11), fone72(cr, hx + 6, hy + 6, 1.35)); circ(cr, hx, hy, 40, N["pele"], lw=10)
    return plano(SALA, [f], cam=(560, 1130, 1.06), livre=True)


@pl(48.720, "relogio_tique:-25@48.78~0.5")
def disco_():                                                                   # o dedo girando o disco
    def f(cr, t, d): a = 2.7 * ek(t, 48.76, 49.02) * (1 - ek(t, 49.06, 49.30)); disco72(cr, 540, 800, 1.10, a); b = -.98 + a; x, y = 540 + 315 * math.cos(b), 800 + 315 * sen(b); maozona(cr, x + 10, y + 296, .92, 3.14 - .32, N["pele"], N["camisa"], (1.5, .1, .05, .05), .3, 1, 1500, (0, .02, .05, .10))
    return plano(raios("#8FD0C4", "#A8DED3", 540, 900), [f], cam=C0, livre=True)


@pl(49.370, "risco_caneta:-27@49.48~0.12", "risco_caneta:-27@49.60~0.12", "risco_caneta:-27@49.72~0.12", "risco_caneta:-27@49.84~0.12", "risco_caneta:-27@49.96~0.12")
def lista_():                                                                   # a lista das pedras: um certinho atras do outro
    HS = (49.48, 49.60, 49.72, 49.84, 49.96)
    def f(cr, t, d): n = sum(t > T(a) for a in HS); cr.save(); cr.translate(540, 250); cr.rotate(-.03 + .012 * sen(t * 26)); lista72(cr, 0, 0, 1.24, 6, n, None, t); cr.restore(); i = min(5, n); y = 250 + (200 + i * 118 - 20) * 1.24; cr.save(); cr.translate(300, y); cr.rotate(.62); rrect(cr, -19, -20, 38, 330, 10, hexc("#3FAE5A"), lw=11); poly(cr, [(-19, -18), (19, -18), (0, -62)], hexc("#F2D9B0"), lw=9); cr.restore(); braco_entra(cr, 420, 2100, 176, y + 190, N["camisa"], N["pele"], 170, .5)
    return plano(raios("#F2C46E", "#F7D48E", 540, 900), [f], cam=C0, livre=True)


def quatro(cr, t, d, qs):
    """a tela em quatro janelas; cada uma = (fundo, desenho(cr, t, d) com o chao em (0, 0), segundo em que acende)."""
    for i, (c, g, a) in enumerate(qs):
        x, y = 540 * (i % 2), 960 * (i // 2); cr.save(); cr.rectangle(x, y, 540, 960); cr.clip(); on = t > T(a); raios(*(c if on else ("#5A5670", "#625E7A")), x + 270, y + 480)(cr, t, d); cr.translate(x + 270, y + 900); k = .8 + .2 * pop_(t, a) if on else .8; cr.scale(k, k); g(cr, t, d); cr.restore()
    [rrect(cr, *q, 0, B.LINHA, stroke=False) for q in ((531, 0, 18, 1920), (0, 951, 1080, 18))]


@pl(50.050, "telefone:-29@50.08~0.35", "pop:-28@50.10", "pop:-28@50.24", "pop:-28@50.38", "telefone:-31@50.56~0.4", cortes=[])
def atendem_():                                                                 # todo mundo atende... menos o tio, que so olha o telefone tocar
    q = lambda L, a, s=1.06, v=1: V(L, 0, 0, s, lambda t: (lambda h: P(be=24 + 90 * (t > T(a + .22)), ae=-20 * (t > T(a + .22)), bd=h[0], ad=h[1], frente=(False, True), expr="neutro" if t < T(a) else "surpreso" if t < T(a + .2) else "riso", olhar=(.5, 0), cab=6))(alcance(L, s, 150, -610 * s, 1, 1)), vira=v, sem=3.0, anda=False, sombra=False); a = [q(PAI, 50.10), q(PRIMA, 50.24), q(ZE, 50.38)]; m = V(TIO, -40, 0, 1.06, lambda t: P(**dict(CRUZA, expr="vergonha", olhar=(.9, .6))), vira=1, sem=5.0, anda=False, sombra=False)
    def lig(v): return lambda cr, t, d: (v.desenhar(cr, t, d), fone72(cr, *mao(cr, 1), 1.0, "#3A3450"), circ(cr, *mao(cr, 1), 32, v.L["pele"], lw=9))
    def tio(cr, t, d): m.desenhar(cr, t, d); rrect(cr, 110, -190, 170, 190, 6, hexc("#8A5238"), lw=10); C9.telefone69(cr, 195, -190, .50, False, 1.0, t); [(cr.new_path(), cr.arc(195, -300, 74 + 26 * i, -2.2, -.9), cr.set_line_width(9), cr.set_source_rgb(1, 1, 1), cr.stroke()) for i in range(2) if int(t * 9) % 3 != i]
    return plano(None, [lambda cr, t, d: quatro(cr, t, d, ((("#F2C46E", "#F7D48E"), lig(a[0]), 50.08), (("#E79AC8", "#F0B0D6"), lig(a[1]), 50.22), (("#8FC9E8", "#A6D8F0"), lig(a[2]), 50.36), (("#9C93B8", "#A8A0C2"), tio, 50.52)))], cam=C0, livre=True)


# ==================================================================== 15. No domingo, tinha fila no portao. O meu pai. A minha prima. O carteiro
@pl(51.020, "pagina:-27@51.04~0.2", "impacto:-25@51.14~0.25", "canarinho:-31@51.30~0.3")
def domingo_():                                                                 # a folha de sabado voa: domingo
    def f(cr, t, d):
        e = bate_(t, 51.14, .16, 14); cr.save(); cr.translate(540, 800); cr.scale(e, e); cr.rotate(.03 * sen(t * 8)); C9.calendario69(cr, 0, 0, 1.18, 0, "DOMINGO"); [circ(cr, l * 48, 100, 13, B.LINHA, stroke=False) for l in (-1, 1)]; cr.new_path(); cr.arc(0, 128, 52, .3, 2.84); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); cr.restore(); u = k01(t, 51.02, 51.30)
        if u < 1: cr.save(); cr.translate(540 - 900 * u, 800 - 500 * u + 200 * u * u); cr.rotate(-1.4 * u); cr.scale(1.18, 1.18); rrect(cr, -330, -320, 660, 680, 26, (1, 1, 1), lw=14); rrect(cr, -330, -320, 660, 190, 26, hexc("#6E77D0"), lw=13); texto(cr, "SÁBADO", 0, -196, 112, (1, 1, 1)); cr.restore()
    return plano(raios("#8AD0F2", "#A6DDF7", 540, 900), [f], cam=C0, livre=True)


FILA = ((PAI, .92), (PRIMA, .90), (ZE, .92), (CD, .90), (J, .92), (LARA, .92), (RAFA, .92))
@pl(51.650, "bar_amb:-33@51.68~1.2", "ov_notif:-26@52.34~0.3", "passos:-31@52.42~0.4", cortes=[(52.28, (760, 900, 1.65)), (52.66, None)])
def fila_():                                                                    # a rua toda em fila no portao, com painel de senha
    an = lambda t: 150 * ease(k01(t, 52.40, 52.72)); gs = [V(L, lambda t, d, i=i: 470 + i * 176 - an(t), 1660 + 16 * (i % 2), s, lambda t, i=i: P(be=16, bd=52, ad=-50, frente=(False, True), expr=("neutro", "feliz", "feliz", "neutro", "feliz", "riso", "feliz")[i], olhar=(-.8, -.2 if t < T(52.3) else -.6), cab=3 * sen(t * 5 + i)), vira=-1, sem=1.0 + i, cad=1.8) for i, (L, s) in enumerate(FILA)]
    return plano(cen(lambda c, a, b: (frente72(c, a, b, porta_=1.0), senha72(c, 760, 640, .92, "01" if a < T(52.34) else "02", a)), LN, .80), [*reversed(gs)], cam=(560, 1090, 1.02), livre=True)


def _sala_areia(k): return cen(lambda cr, t, d: sala72(cr, t, d, areia=val(k, t)), LN, .74)
def _puffs(cr, t, a, y=1560, s=1.0, x=540):
    """a pedra de cima estoura em areia: transborda da boca do bolso e vira um montinho no chao."""
    k = ek(t, a, a + .22)
    for l in (-1, 1):
        X = x + l * 290 * s; k > .02 and monte72(cr, X + l * 34, y + 104, 128 * k, 58 * k, l); t > T(a) and [circ(cr, X + q * (70 + 60 * u), y - 150 + 250 * u, 9 + 3 * (i % 2), hexc(AREIA if i % 2 else AREIA2), lw=5) for i in range(7) for q in (-1, 1) for u in [(t * 2.1 + i * .143 + .07 * q) % 1]]; t > T(a) and puff72(cr, X, y - 120, t, T(a), 90, 12, .4, 60)


@pl(53.030, "encaixe:-27@53.10", "encaixe:-27@53.20", "encaixe:-27@53.30", "impacto:-28@53.52~0.2", "queda_folhas:-31@53.58~0.25", cortes=[])
def pai_():                                                                     # o pai larga os telefones todos numa bandeja, que nem aeroporto... e abraca
    p = V(PAI, 400, 1690, 1.22, lambda t: (lambda a: P(be=24, bd=a[0], ad=a[1], frente=(False, True), expr="vergonha" if t < T(53.3) else "feliz", olhar=(.6, .7), cab=4))(alcance(PAI, 1.22, 260, -470 + 70 * abs(sen((t - T(53.03)) * 31)), 1, 1)), vira=1, sem=1.0, anda=False); a = abraco_vo(lambda t: k01(t, 53.40, 53.52), lambda t: "surpreso" if t < T(53.56) else "riso", quem=PAI, qs=.98, qag=118, qy=70, sem=1.0, k=.9, nomes=((None, None, "ZÉ"), (None, None, "TIO")))
    def f(cr, t, d):
        if t < T(53.42) - 1e-3: n = sum(t > T(q) for q in (53.10, 53.20, 53.30)); p.desenhar(cr, t, d); hx, hy = mao(cr, 1); mesinha72(cr, 760, 1400, 1.0); bandeja72(cr, 760, 1350, 1.18, n, t); n < 3 and celular72(cr, hx + 26, hy + 40, 1.2, .3, ("#2A2638", "#E2553F", "#4FA3E3")[n]); circ(cr, hx, hy, 40, PAI["pele"], lw=10)
        else: a(cr, t, d); _puffs(cr, t, 53.58)
    return plano(_sala_areia(.12), [f], cam=(560, 1130, 1.08), livre=True)


@pl(53.800, "desliga:-27@54.02~0.2", "impacto:-28@54.30~0.2", "queda_folhas:-31@54.36~0.2", cortes=[])
def prima2_():                                                                  # a prima desliga o celular, joga pra tras e abraca
    p = V(PRIMA, 440, 1690, 1.26, lambda t: (lambda u: P(be=24, bd=70 + 60 * u, ad=60 - 90 * u, frente=(False, True), expr="neutro" if t < T(54.0) else "riso", olhar=(.5, -.1) if t < T(54.02) else (.8, 0), cab=-6 + 10 * u))(ek(t, 54.04, 54.14)), vira=1, sem=1.0, anda=False); a = abraco_vo(lambda t: k01(t, 54.20, 54.32), lambda t: "riso", quem=PRIMA, qs=.98, qag=118, qy=70, sem=1.0, k=.75, nomes=((None, None, "ZÉ"), (None, None, "TIO")))
    def f(cr, t, d):
        if t < T(54.20) - 1e-3: p.desenhar(cr, t, d); hx, hy = mao(cr, 1); u = k01(t, 54.10, 54.20); u <= 0 and celular72(cr, hx + 8, hy - 60, 1.7, .1, "#E2553F", t < T(54.02)); u > 0 and celular72(cr, hx - 420 * u, hy - 60 - 500 * u, 1.7, -5 * u, "#E2553F", False); circ(cr, hx, hy, 40, PRIMA["pele"], lw=10)
        else: a(cr, t, d); _puffs(cr, t, 54.36)
    return plano(_sala_areia(.22), [f], cam=(540, 1130, 1.08), livre=True)


@pl(54.560, "adesivo_plec:-26@54.74", "pop:-22@54.82", "papel_amassa:-31@54.84~0.3", cortes=[(54.80, (560, 1090, 1.10))])
def carteiro2_():                                                               # o carteiro se entregou: sai de dentro da caixa de bracos abertos
    z = V(ZE, 0, lambda t, d: 250 - 270 * ek(t, 54.76, 54.86), 1.18, lambda t: P(be=118 + 8 * sen(t * 16), bd=118 - 8 * sen(t * 16), ae=12, ad=12, expr="riso", olhar=(.5, .1)), sem=6.0, anda=False, sombra=False); v = sentado(872, 1670, .94, lambda t: P(be=40 + 60 * ek(t, 54.84, 54.96), bd=40 + 60 * ek(t, 54.84, 54.96), ae=10, ad=10, agacha=76, expr="neutro" if t < T(54.80) else "riso", olhar=(-.8, 0), pulo=22 * bate_(t, 54.82, 1.0, 8) - 22 if t > T(54.82) else 0), k=.7, nomes=((None, None, "ZÉ"), (None, None, "TIO")))
    def f(cr, t, d): v(cr, t, d); w = .03 * sen(t * 60) * (t < T(54.76)); cr.save(); cr.translate(286, 1700); cr.rotate(w); caixa72(cr, 0, 0, 1.02, .62 * ek(t, 54.76, 54.84), lambda c: z.desenhar(c, t, d)); cr.restore(); t > T(54.80) and papelada(286, 1240, T(54.80), 20, 900, dur=1.0)(cr, t, d)
    return plano(_sala_areia(.30), [f], cam=(540, 1130, 1.04), livre=True)


# ==================================================================== 16. A cada abraco, uma pedra virava areia. A sala parecia uma praia
@pl(55.350, "impacto:-29@55.42~0.15", "impacto:-29@55.78~0.15", "impacto:-29@56.12~0.15", "queda_folhas:-29@55.46~0.9", cortes=[(55.72, (540, 1070, 1.50)), (56.07, None)])
def aperta_():                                                                  # um abraco atras do outro, e a areia escorrendo do bolso
    qs = [abraco_vo(lambda t: 1.0, lambda t: "riso", quem=L, qs=e, qag=g, qy=y, sem=i + 1.0, k=k, nomes=((None, None, None), (None, None, "TIO"))) for i, (L, e, g, y, k) in enumerate(((MAE, .98, 156, 92, .72), (RAFA, 1.08, 0, 66, .66), (LARA, 1.08, 0, 66, .60)))]
    def f(cr, t, d): i = (t > T(55.72) - 1e-3) + (t > T(56.07) - 1e-3); a = (55.35, 55.72, 56.07)[i]; e = 1 + .05 * math.exp(-(t - T(a)) * 9) * math.cos((t - T(a)) * 30); cr.save(); cr.translate(540, 1720); cr.scale(2 - e, e); cr.translate(-540, -1720); qs[i](cr, t, d); cr.restore(); _puffs(cr, t, a + .04)
    return plano(_sala_areia(lambda t: .34 + .1 * k01(t, 55.35, 56.4)), [f], cam=(540, 1130, 1.10), livre=True)


@pl(56.420, "ov_batida:-25@56.52", "ov_batida:-25@56.68", "ov_batida:-25@56.84", "ov_batida:-25@57.00")
def viram_():                                                                   # as pedras viram areia uma por uma
    QS = ((56.52, 250, 560, "PAI"), (56.68, 800, 640, "PRIMA"), (56.84, 290, 1010, "ZÉ"), (57.00, 800, 1090, "CIDA"))
    def f(cr, t, d):
        for i, (a, x, y, nm) in enumerate(QS): r = k01(t, a - .16, a); w = 6 * sen(t * 80) * r; t < T(a) and pedra72(cr, x + w, y, 1.75, nm, .1 * sen(i * 3), i + 1.0, racha=r); t >= T(a) and (monte72(cr, x, y + 150, 190, 110 * ek(t, a, a + .12)), puff72(cr, x, y, t, T(a), 170, 16, .36, 70))
    return plano(raios("#8FD0C4", "#A8DED3", 540, 900), [f], cam=C0, livre=True)


@pl(57.100, "racao:-27@57.14~0.7", "canarinho:-35@57.60~0.12")
def sobe_areia():                                                               # a areia sobe pela sala
    k = lambda t: .42 + .58 * ek(t, 57.12, 57.80); n = V(N, 330, lambda t, d: 1700 - 60 * ek(t, 57.2, 57.8), 1.10, lambda t: P(be=90 + 22 * sen(t * 13), bd=90 - 22 * sen(t * 13), ae=16, ad=16, expr="riso", olhar=(.3, .6), cab=6 * sen(t * 13)), sem=2.0, anda=False, sombra=False); vo = sentado(780, 1640, .98, lambda t: P(be=96, bd=96, ae=20, ad=20, agacha=76, expr="riso", olhar=(-.5, .5)), lambda t: 60 * ek(t, 57.2, 57.8), k=.55, nomes=((None, None, None), (None, None, "TIO")))
    def f(cr, t, d):
        cen(lambda c, a, b: sala72(c, a, b, areia=k(a), cuco=ek(a, 57.56, 57.62)), LN, .74)(cr, t, d); vo(cr, t, d); n.desenhar(cr, t, d); q = 1700 - 150 * k(t); [(escorre72(cr, 780 + l * 256, 1430, q + 110, t, 40, 1, l), fumaca(780 + l * 256, q + 70, T(57.12), .7, 90, "#FBE6B4", 7, 40)(cr, t, d)) for l in (-1, 1)]; cr.save(); cr.new_path(); cr.move_to(-300, 2300); cr.line_to(-300, q + 90); [cr.line_to(x, q + 90 + 20 * sen(x * .011 + t * 3)) for x in range(-300, 1421, 40)]; cr.line_to(1420, 2300); cr.close_path(); B.fill_stroke(cr, hexc(AREIA), lw=11); cr.restore(); [circ(cr, (i * 173 + 40) % 1080, q + 150 + (i * 97) % 420, 6, hexc(AREIA2), stroke=False) for i in range(40)]
    return plano(None, [f], cam=(540, 1060, 1.02), livre=True)


@pl(57.950, "rio:-33@58.0~1.5", "asas_passaro:-32@58.30~0.3", "festa_amb:-36@58.0~1.5", cortes=[(58.76, (300, 1230, 1.72))])
def praia_():                                                                   # virou praia: guarda-sol, castelo, caranguejo, gaivota no cuco
    n = V(N, 330, 1650, 1.02, lambda t: P(**dict(_maos(N, 1.02, 40, -300, agacha=138), agacha=138, expr="feliz", olhar=(0, 0), cab=6 * sen(t * 7))), sem=2.0, anda=False); l = V(LARA, 610, 1690, .92, lambda t: P(be=40, bd=60 + 30 * sen(t * 14), ad=-20, frente=(True, True), agacha=138, expr="riso", olhar=(.7, .5)), vira=1, sem=1.0, anda=False); v = V(AV, 860, 1560, .92, lambda t: P(be=100 + 10 * sen(t * 9), bd=100 - 10 * sen(t * 9), ae=30, ad=30, expr="riso", agacha=76, olhar=(-.4, .2)), sem=4.0, anda=False, sombra=False)
    def f(cr, t, d):
        gaivota72(cr, 170, 330 - 40 * abs(sen(t * 5)) * (t < T(58.4)), .8, t); poltrona72(cr, 860, 1560, .92); v.desenhar(cr, t, d); poltrona72(cr, 860, 1560, .92, frente=True); guarda_sol72(cr, 236, 1600, 1.08, -.05, t); castelo72(cr, 800, 1760, .92); l.desenhar(cr, t, d); n.desenhar(cr, t, d); oculos72(cr, n, t, d, 138 * 1.02); hx, hy = [(a + b) / 2 for a, b in zip(mao(cr, 1), mao(cr, -1))]; circ(cr, hx, hy - 14, 58, hexc("#7DB957"), lw=10); ellipse(cr, hx, hy - 60, 40, 13, (1, 1, 1), lw=7); linha(cr, [(hx + 8, hy - 60), (hx + 36, hy - 150)], B.LINHA, 17); linha(cr, [(hx + 8, hy - 60), (hx + 36, hy - 150)], hexc("#E2553F"), 8); [circ(cr, hx + e * 54, hy, 30, N["pele"], lw=8) for e in (-1, 1)]; caranguejo72(cr, 470 + 60 * sen(t * 4), 1790, .74, t)
    return plano(_sala_areia(1.0), [f], cam=(540, 1090, 1.0), livre=True)


# ==================================================================== 17. O ultimo foi o meu tio. Ele parou na porta e nao entrava. O bolso dele tambem arrastava no chao
def _porta_tio(m, **k): return cen(vao72(lambda cr, t, d: m.desenhar(cr, t, d), 1.0, .55, **k), LN, .74)


@pl(59.610, "disco_risca:-28@59.70~0.35", "passos:-31@60.02~0.3", "impacto:-25@60.36~0.5", cortes=[])
def sombra_():                                                                  # uma sombra enorme cobre o castelo, a praia inteira congela... e o tio
    l = V(LARA, 300, 1680, 1.05, lambda t: P(be=40, bd=60, ad=-20, frente=(True, True), agacha=138, expr="riso" if t < T(59.86) else "surpreso", olhar=(.7, .5) if t < T(59.86) else (.6, -.9)), vira=1, sem=1.0, anda=False); m = V(TIO, lambda t, d: 860 - 160 * ease(k01(t, 60.34, 60.62)), 1500, 1.36, P(be=16, bd=16, expr="vergonha", olhar=(-.4, .7), cab=-5, inclina=-3), sem=5.0, sombra=False, cad=1.4)
    def f(cr, t, d):
        if t < T(60.34) - 1e-3:
            _sala_areia(1.0)(cr, t, d); castelo72(cr, 660, 1700, 1.55); caranguejo72(cr, 930, 1760, .9, t if t < T(59.9) else T(59.9)); l.desenhar(cr, t, d); k = ek(t, 59.76, 60.10); cr.save(); cr.set_source_rgba(.16, .10, .30, .46); cr.new_path(); x = 1500 - 900 * k; cr.arc(x, 1190, 190, 0, 6.3); cr.fill(); rrect(cr, x - 270, 1360, 540, 900, 120, (.16, .10, .30), stroke=False, alfa=.46); cr.restore(); return
        _porta_tio(m)(cr, t, d)
    return plano(None, [f], cam=(540, 1120, 1.04), livre=True)


@pl(61.180, "passos:-27@61.30~0.15", "suspiro:-31@61.62~0.3", "passos:-28@61.84~0.15")
def parou_():                                                                   # o pe dele chega na beirada da areia... e volta
    k = lambda t: ek(t, 61.24, 61.38) * (1 - ek(t, 61.72, 61.86)); m = V(TIO, 530, 1330, 2.9, P(be=12, bd=12), vira=-1, sem=5.0, anda=False, sombra=False, chuta=lambda t, d: (1, 74 * k(t), -40 * k(t) + 14 * sen(t * 40) * k(t)))
    def f(cr, t, d):
        ceu_(cr, "#9ED8F4", "#F4F9EA", 1000); casa(cr, -60, 1010, 420, 520, "#FFD479", "#C9603C", "#2F8F7E"); casa(cr, 640, 1010, 420, 470, "#F2A0A8", "#B5583C", "#3E7FB8"); faixa(cr, 1000, "#E0D3C2"); [linha(cr, [(i * 260 - 60, 1004), (i * 300 - 160, 1400)], esc(hexc("#E0D3C2"), .16), 8) for i in range(6)]; [rrect(cr, 640 + q * 90, 1010, 44, 380, 12, hexc("#8A7A6A"), lw=9) for q in (0, 1)]; fininho(m, .42)(cr, t, d); rrect(cr, 900, -100, 700, 1480, 4, hexc("#8CCED3"), lw=11); rrect(cr, 780, -100, 124, 1480, 8, hexc("#FFF8E8"), lw=13); linha(cr, [(818, -60), (818, 1370)], esc(hexc("#FFF8E8"), .12), 9); rrect(cr, -300, 1372, 1700, 60, 6, hexc("#8A5238"), lw=13); chao_areia(cr, t, .2, 1400); caranguejo72(cr, 880, 1600, 1.1, t)
    return plano(cen(lambda cr, t, d: None, LN, .74), [f], cam=C0, livre=True)


@pl(62.150, "noite_grilos:-30@62.2~0.9", cortes=[(62.66, (540, 1150, 1.0))])
def nao_entra():                                                                # agarrado no batente, suando; la dentro, todo mundo parado olhando
    m = V(TIO, 560, 1860, 2.0, lambda t: (lambda a: P(be=a[0], ae=a[1], bd=14, frente=(True, False), expr="vergonha", olhar=(.5 * sen(t * 5), .7), cab=4 * sen(t * 4)))(alcance(TIO, 2.0, -290, -1000 + 4 * sen(t * 50), -1, 1, fora=False)), sem=5.0, anda=False, sombra=False)
    G = [V(PAI, 130, 1560, .92, P(be=20, bd=20, expr="surpreso", olhar=(0, 0)), sem=1.0, anda=False), V(MAE, 300, 1600, .92, P(be=20, bd=20, expr="neutro", olhar=(0, 0)), sem=2.0, anda=False), V(PRIMA, 790, 1600, .92, P(be=20, bd=20, expr="surpreso", olhar=(0, 0)), sem=3.0, anda=False), V(ZE, 960, 1560, .92, P(be=20, bd=20, expr="neutro", olhar=(0, 0)), sem=4.0, anda=False), V(N, 180, 1760, 1.0, P(be=20, bd=20, expr="neutro", olhar=(0, 0)), sem=5.0, anda=False), V(LARA, 900, 1760, .98, P(be=20, bd=20, expr="surpreso", olhar=(0, 0)), sem=6.0, anda=False)]; vo = sentado(545, 1600, .98, lambda t: P(be=30, bd=30, agacha=76, expr="surpreso" if t < T(62.95) else "triste", olhar=(0, 0)), k=.4, nomes=((None, None, None), (None, None, "TIO")))
    def f(cr, t, d):
        if t < T(62.66) - 1e-3: cen(lambda c, a, b: (ceu_(c, "#9ED8F4", "#F4F9EA", 1400), casa(c, 40, 1240, 420, 520, "#FFD479", "#C9603C", "#2F8F7E"), casa(c, 640, 1240, 420, 470, "#F2A0A8", "#B5583C", "#3E7FB8"), faixa(c, 1230, "#E0D3C2")), LN, .74)(cr, t, d); fininho(m, .6)(cr, t, d); [(rrect(cr, x, -100, 170, 2200, 8, hexc("#FFF8E8"), lw=13), linha(cr, [(x + 130 * (x < 0) + 40 * (x > 0), -60), (x + 130 * (x < 0) + 40 * (x > 0), 2000)], esc(hexc("#FFF8E8"), .12), 9)) for x in (60, 960)]; hx, hy = 262, 860; [B._tubo(cr, [(190, 800 + i * 44), (266, 800 + i * 44)], 40, TIO["pele"]) for i in range(4)]; gotas(560, 480, T(62.2), 7, 420, .7, sai=.3)(cr, t, d); return
        _sala_areia(1.0)(cr, t, d); vo(cr, t, d); [g.desenhar(cr, t, d) for g in G]
    return plano(None, [f], cam=C0, livre=True)


@pl(63.250, "saco_arrasta:-28@63.34~0.4", "linha_puxao:-28@63.70~0.15", "saco_arrasta:-26@64.34~0.7", cortes=[])
def bolso_tio():                                                                # a mao dele nao tapa: o bolso dele tambem ta cheio, e veio riscando a calcada inteira
    q = lambda t: ek(t, 63.62, 63.74); m = V(TIO, 390, 1960, 2.3, lambda t: (lambda a: P(be=14, bd=a[0], ad=a[1], frente=(False, True), expr="vergonha", olhar=(.6, .9)))(alcance(TIO, 2.3, 300 - 50 * q(t), -660 - 90 * q(t), 1, 1)), sem=5.0, anda=False, sombra=False)
    g = V(TIO, lambda t, d: 470 - 20 * k01(t, 64.28, 65.2), 1672, .98, lambda t: P(be=16, bd=20, expr="vergonha", olhar=(-.6, .6), curva=8, cab=5, inclina=-6), vira=-1, sem=5.0, cad=1.0)
    def f(cr, t, d):
        if t < T(64.28) - 1e-3: cen(lambda c, a, b: frente72(c, a, b, sulco=.6), LN, .74)(cr, t, d); fininho(m, .5)(cr, t, d); x, y = 690 + 10 * q(t), 1090; bolso72(cr, x, y, 2.05, 1.0 + .22 * q(t), .92, t, "#2F2B3A", .03 * sen(t * 16), (None, None, "PAI" if q(t) > .5 else None)); hx, hy = mao(cr, 1); q(t) < .5 and circ(cr, x - 10, y - 90, 92, TIO["pele"], lw=13); return
        cen(lambda c, a, b: frente72(c, a, b, sulco=1.0, porta_=1.0), LN, .80)(cr, t, d); g.desenhar(cr, t, d); x = g.pos(t, d)[0]; bolso72(cr, x + 96, 1404, .92, 1.1, .98, t, "#2F2B3A", -.12 + .03 * sen(t * 20), (None, None, "PAI")); lascas(x + 150, 1670, T(64.3), 9, 420, "#8A7A6A", -.7, 1.2)(cr, t, d)
    return plano(None, [f], cam=(560, 1120, 1.04), livre=True)


# ==================================================================== 18. Porque um dia ele tambem pediu. E foi o meu avo que disse nao
@pl(65.210, "pagina:-28@65.56~0.3", clima="dia", cortes=[])
def um_dia():                                                                   # o rosto do tio... e a foto dele pequeno, no mesmo enquadramento
    m = V(TIO, 540, 2020, 2.15, P(be=14, bd=14, expr="triste", olhar=(.2, .6), cab=4), sem=5.0, anda=False, sombra=False, idle=.3); b = V(BET, 540, 1390, 1.35, lambda t: P(be=24, bd=24, expr="feliz", olhar=(0, 0)), sem=5.0, anda=False, sombra=False, idle=.3)
    def f(cr, t, d):
        if t < T(65.56) - 1e-3: cen(vao72(None, 1.0, 0.0), LN, .74)(cr, t, d); fininho(m, .55)(cr, t, d); return
        chapado("#C9A878", "#A8845A")(cr, t, d); e = bate_(t, 65.56, .10, 14); cr.save(); cr.translate(540, 830); cr.rotate(-.035); cr.scale(e, e); cr.translate(-540, -830); rrect(cr, 130, 270, 820, 1070, 10, hexc("#FBF3DF"), lw=13); cr.save(); rrect(cr, 184, 326, 712, 820, 4, hexc("#E9D2A6"), lw=10); cr.new_path(); cr.rectangle(188, 330, 704, 812); cr.clip(); cr.save(); cr.translate(-60, -250); antiga72(cr, t, d); cr.restore(); b.desenhar(cr, t, d); cr.set_source_rgba(.72, .50, .24, .22); cr.paint(); cr.restore(); texto(cr, "BETO, 7 ANOS", 540, 1262, 92, hexc("#5A3E2A")); cr.restore()
    return plano(None, [f], cam=C0, livre=True)


def _beto(k=0.0, x=300, y=1690, s=1.12): return V(BET, x, y, s, lambda t: P(be=88 - 68 * val(k, t), bd=88 - 68 * val(k, t), ae=14, ad=14, expr="feliz" if val(k, t) < .3 else "triste", olhar=(.9, -.1) if val(k, t) < .3 else (.3, .9), cab=7 * val(k, t), curva=6 * val(k, t), pulo=16 * abs(sen(t * 9)) * (val(k, t) < .1)), vira=1, sem=5.0, anda=False)
def _avj(desce, nao=lambda t: 0.0, x=760, y=1670, s=1.10):
    v = V(AVJ, x, y, s, lambda t: P(**dict(_maos(AVJ, s, 196, -470 + 190 * val(desce, t), agacha=76), agacha=76, expr="serio", olhar=(-.6, .2), cab=8 * sen(t * 22) * val(nao, t))), sem=4.0, anda=False, sombra=False)
    def f(cr, t, d): poltrona72(cr, x, y, s, "#7A5A3A"); v.desenhar(cr, t, d); poltrona72(cr, x, y, s, "#7A5A3A", frente=True); k = val(desce, t); jornal72(cr, x, y - 470 - 60 + 210 * k, .86, .02 * sen(t * 5)); [circ(cr, x + l * 206, y - 500 + 200 * k, 34, AVJ["pele"], lw=9) for l in (-1, 1)]
    return f


@pl(66.030, "passos:-32@66.06~0.3", clima="sepia", cortes=[(66.72, (330, 1130, 1.62))])
def pediu_beto():                                                               # o Beto pequeno pediu um abraco pro pai dele, que estava lendo jornal
    b = _beto(0.0); a = _avj(0.0)
    return plano(cen(antiga72, LN, .74), [a, b], cam=(540, 1130, 1.06), livre=True, clima="sepia")


@pl(67.440, "pagina:-27@67.52~0.3", "ov_corte:-27@68.46", "pedras_caem:-27@68.70~0.3", "impacto:-26@68.74~0.3", cortes=[(68.42, (400, 1110, 1.22))], clima="sepia")
def disse_nao():                                                                # o jornal abaixa: e o vo, moco. ele balanca a cabeca, e a pedra cai no bolso do menino
    ds = lambda t: ek(t, 67.52, 67.74); k = lambda t: ek(t, 68.50, 68.70); b = _beto(k, 270); a = _avj(ds, lambda t: 1.0 * (T(68.0) < t < T(68.9)))
    def f(cr, t, d): a(cr, t, d); b.desenhar(cr, t, d); balao(cr, 560, 760, 170, 104, "NÃO.", (690, 960), pop_(t, 68.44), 110); u = k01(t, 68.56, 68.74); x, y = 345, 1452; bolso72(cr, x, y - 30, .72, .3 + .6 * ek(t, 68.74, 68.80), .45 + .28 * ek(t, 68.74, 68.80), t, "#6B4630", 0, ("PAI",) if u >= 1 else (), u >= 1); 0 < u < 1 and pedra72(cr, 540 - 190 * u, 800 + 620 * u * u, .62, "PAI", 3 * u, 1.0); t > T(68.74) and riscos(x, y, T(68.74), .2, 10, 90, 170, (1, 1, 1), 13)(cr, t, d)
    return plano(cen(antiga72, LN, .74), [f], cam=(540, 1130, 1.06), livre=True, clima="sepia")


# ==================================================================== 19. Ai o meu avo levantou. Sozinho. E foi ate ele
@pl(69.010, "ronco:-32@69.30~0.35", "coracao:-28@69.80~0.6", "canarinho:-31@70.40~0.12", cortes=[(69.76, (540, 1150, 1.62)), (70.34, None)])
def levanta_():                                                                 # igual ao comeco: ele segura nos bracos da poltrona, treme... e dessa vez sobe
    ag = lambda t: 76 - 22 * ek(t, 69.30, 69.60) + 1.8 * sen(t * 60) * (T(69.4) < t < T(70.2)) - 54 * ek(t, 69.86, 70.36); q = lambda t: ek(t, 70.10, 70.36); vo = V(AV, 540, 1620, 1.2, lambda t: P(**dict(_maos(AV, 1.2, 246 - 70 * q(t), -330 - 30 * ek(t, 69.3, 69.6) - 20 * q(t)), frente=(False, False), agacha=ag(t), expr="serio" if t < T(69.4) else "bravo" if t < T(70.3) else "feliz", olhar=(0, .2) if t < T(70.2) else (.5, 0), corar=.6 * ek(t, 69.5, 69.9) * (t < T(70.3)))), sem=4.0, anda=False, sombra=False)
    G = [V(N, 120, 1720, 1.02, lambda t: P(be=20, bd=20 + 50 * ek(t, 69.5, 69.7), expr="surpreso", olhar=(.8, -.2 - .4 * q(t))), vira=1, sem=2.0, anda=False), V(LARA, 960, 1720, .98, lambda t: P(be=20, bd=20 + 50 * ek(t, 69.6, 69.8), expr="surpreso", olhar=(.8, -.2 - .4 * q(t))), vira=-1, sem=1.0, anda=False)]
    def f(cr, t, d):
        cen(lambda c, a, b: sala72(c, a, b, areia=1.0, cuco=ek(a, 70.36, 70.42)), LN, .74)(cr, t, d); poltrona72(cr, 540, 1620, 1.2); vo.desenhar(cr, t, d) if q(t) < .5 else None; poltrona72(cr, 540, 1620, 1.2, frente=True); vo.desenhar(cr, t, d) if q(t) >= .5 else None; bolsos(vo, k=lambda t: .5 - .3 * q(t), comp=lambda t: .7 - .1 * q(t), nomes=((None, None, None), ("TIO", None, None)), ag=ag)(cr, t, d); (t < T(69.76) - 1e-3 or t >= T(70.34) - 1e-3) and [g.desenhar(cr, t, d) for g in G]
    return plano(None, [f], cam=(540, 1140, 1.08), livre=True)


@pl(70.610, "vizinhos_oh:-32@70.66~0.6", "passos:-28@71.24~0.25", cortes=[(71.10, (600, 1160, 1.5))])
def sozinho_():                                                                 # em pe, sem ninguem segurar: a familia de boca aberta com os bracos prontos
    G = [V(L, x, y, s, lambda t, v=v: P(be=60, bd=74, ae=-10, ad=-10, frente=(False, True), expr=e, olhar=(.9, -.2)), vira=v, sem=i + 1.0, anda=False) for i, (L, x, y, s, v, e) in enumerate(((PAI, 90, 1600, 1.0, 1, "surpreso"), (PRIMA, 990, 1600, .98, -1, "surpreso"), (N, 210, 1750, 1.02, 1, "riso"), (LARA, 880, 1750, .98, -1, "riso")))]; an = lambda t: k01(t, 71.12, 71.55)
    vo = V(AV, lambda t, d: 540 + 130 * an(t), 1690, 1.28, lambda t: P(be=30 + 14 * sen(t * 8), bd=30 - 14 * sen(t * 8), ae=10, ad=10, expr="feliz", olhar=(.4, -.1), peito=.4, inclina=3 * sen(t * 9)), vira=1, sem=4.0, cad=1.5)
    def f(cr, t, d): poltrona72(cr, 540, 1560, 1.0); [g.desenhar(cr, t, d) for g in G[:2]]; vo.desenhar(cr, t, d); bolsos(vo, k=.2, comp=.5, nomes=((None, None, None), ("TIO", None, None)), bal=lambda t: .2 * sen(t * 12))(cr, t, d); t < T(71.10) - 1e-3 and [g.desenhar(cr, t, d) for g in G[2:]]; [ellipse(cr, 500 + 70 * i, 1716 + 20 * (i % 2), 30, 11, hexc(AREIA2), stroke=False) for i in range(3) if an(t) > .25 * i + .1]
    return plano(_sala_areia(1.0), [f], cam=(540, 1110, 1.02), livre=True)


@pl(71.550, "passos:-30@71.60~0.5", "queda_folhas:-31@71.70~0.6")
def ate_ele():                                                                  # e vai ate o tio de bracos abertos: o mesmo quadro do comeco, agora do outro lado
    v = V(AV, lambda t, d: 402 + 84 * (t - T(71.55)), 1680, 1.30, lambda t: P(be=86 + 5 * sen(t * 9), bd=86 - 5 * sen(t * 9), ae=14, ad=14, expr="feliz", olhar=(.2, 0), inclina=3 * sen(t * 7)), vira=1, sem=4.0, cad=1.5, giro=0.0); m = V(TIO, 850, 1500, 1.06, lambda t: P(be=20 + 56 * ek(t, 71.95, 72.35), bd=20 + 56 * ek(t, 71.95, 72.35), ae=8, ad=8, expr="vergonha" if t < T(71.9) else "choro", olhar=(.8, .1)), vira=-1, sem=5.0, anda=False, sombra=False)
    def f(cr, t, d):
        cen(lambda c, a, b: (c.save(), c.translate(310, 0), vao72(lambda c, a, b: (c.save(), c.translate(-310, 0), m.desenhar(c, a, b), c.restore()), 1.0, .55)(c, a, b), c.restore(), c.save(), c.rectangle(-300, -100, 640, 2200), c.clip(), sala72(c, a, b, areia=.55), c.restore()), LN, .74)(cr, t, d); poeira_pe(300 + 84 * t, 1690, 0.02, 7, 1.0)(cr, t, d); v.desenhar(cr, t, d); x = v.pos(t, d)[0]; [bolso72(cr, x + l * 118 * 1.3, 1680 - 262 * 1.3, 1.0, .25, .46, t + l, "#6B6A74", .16 * sen(t * 10 + l), (), False) for l in (-1, 1)]; [circ(cr, x + l * (150 + 52 * sen(i * 2.6 + l)), 1470 + 225 * ((t * 1.7 + i * .37 + .2 * l) % 1), 9 + 3 * (i % 2), hexc(AREIA if i % 2 else AREIA2), lw=5) for l in (-1, 1) for i in range(6)]
    return plano(None, [f], cam=(540, 1090, 1.10), livre=True)


# ==================================================================== FIM DOS PLANOS
def gera():
    from pathlib import Path
    PA.grava("vivo72", "N72-o-abraco-que-virou-pedra.ep", Path(EP).name, [("id: N72\n", "id: N72V\n"), ("saida: N72-", "saida: N72V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 66\n", "regra: 66\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N72V/tempos.json", "N72V3")


if __name__ == "__main__": gera()
