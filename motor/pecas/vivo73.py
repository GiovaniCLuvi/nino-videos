"""N73 no estilo novo: 'A etiqueta que eu nao tenho'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen73.py. Coisas que voltam: a etiqueta no pescoco (com_tag), o tracejado de onde a do Nino devia estar, o cordao vermelho, a lupa, a lanterna de cabeca."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen67 as S67, cen68 as C8, cen69 as C9
from ajuda_v import *
from cen73 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
from encena2 import pers
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N73V3-a-etiqueta-que-eu-nao-tenho.ep"
C0 = (540, 960, 1.0)
LN = "#5A5070"
DOC = dict(pessoa(3, True), camisa=hexc("#F7FAFF"), estampa=None)
RUIVO = dict(pele=hexc("#F2C9A5"), cabelo=hexc("#D9642E"))
BRK = dict(pessoa(3, False), **RUIVO, tipo="espetado", camisa=hexc("#4F8F6A"), estampa=None, oculos=False)            # o mesmo bravo do bercario, com oito anos
BRA = dict(pessoa(1, True), **RUIVO, tipo="curto", bigode=hexc("#D9642E"), camisa=hexc("#4F8F6A"), estampa=None, oculos=False)   # e com quarenta
SORV = dict(pessoa(7, True), camisa=hexc("#FFFFFF"), cor2=hexc("#F28FB0"), estampa=None, oculos=False)
DIR = dict(pessoa(4, True), camisa=hexc("#5A4F8A"), oculos=True, estampa=None)
OURO = "#F7C948"
ORLA, AULA = cen(orla73, LN, .74), cen(aula73, LN, .74)


def _maos(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes, sem multiplicar por s."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


# ==================================================================== 1. Na minha rua, todo mundo nasce com uma etiqueta no pescoco, dizendo o que vai ser
@pl(0.000, "choro_bebe:-24@0.000~0.5", "whoosh:-27@0.03~0.2", "plic:-25@0.15", "choro_bebe:-30@0.50~0.4", cortes=[(.55, (540, 1060, 1.03))])
def nasce_():                                                                   # recem-nascido de cara amarrada, com BRAVO pendurado no pescoco; e a fila de berco, cada um com o seu
    gen = [V(PAI, 300, 1240, .92, lambda t: P(bd=16, be=130 + 20 * sen(t * 20), ae=20, expr="riso"), sem=1.0, anda=False), V(CD, 560, 1250, .90, P(be=100, bd=100, ae=70, ad=70, expr="feliz"), sem=2.0, anda=False), V(J, 800, 1250, .90, lambda t: P(bd=130 + 18 * sen(t * 18), be=16, ad=20, expr="feliz"), sem=3.0, anda=False)]
    f0, f1 = raios("#FFC9A8", "#FFDFC8", 540, 700), cen(lambda cr, t, d: (bercario73(cr, t, d), janelao73(cr, t, d, gen)), LN, .74)
    def f(cr, t, d):
        if t < T(.55):
            f0(cr, t, d); u = 1 - math.exp(-t * 14) * math.cos(t * 30); y = 700 - 60 * u; g = hexc("#8FD3E8")
            bebe73(cr, 540, y, 2.35, t, "bravo", "#F2C9A5", "#D9642E", "#BFE3F2", None, bracos=True); [braco_entra(cr, 540 + l * 760, 1980, 540 + l * 262, y + 760, hexc("#F7FAFF"), g, 170, .62) for l in (-1, 1)]
            for c, lw in ((B.LINHA, 30), (hexc(CORDAO), 13)): linha(cr, [(394, y + 216), (540, y + 318), (686, y + 216)], c, lw)
            tag73(cr, 540, y + 312, "BRAVO", 2.25, .26 * math.exp(-t * 5) * sen(t * 17 + 1.4)); riscos(540, 1090, .02, .26, 12, 420, 560, (1, 1, 1), 16)(cr, t, d); return
        f1(cr, t, d); [bercinho73(cr, x, 1600, 1.0, t, h, tg, m, p, c, sem=i * 1.9) for i, (x, h, tg, m, p, c) in enumerate(((184, "choro", "BRAVO", "#BFE3F2", "#F2C9A5", "#D9642E"), (536, "sono", "CALMA", "#F9C4D6", "#8A5A3C", "#2A1C18"), (892, "riso", "PALHAÇO", "#FFE9A8", "#E3A277", "#4B2E22")))]
        circ(cr, 892, 1202 + 6 * sen(t * 5 + 3.8), 21, hexc("#E2453B"), lw=7)
    return plano(None, [f], cam=C0, livre=True)


@pl(0.910, "rachadura:-29@0.95~0.2", "pop:-25@1.16", "canarinho:-28@1.22~0.5", "plic:-27@1.46", cortes=[(1.46, (540, 1050, 1.46))])
def ninho_():                                                                   # no ninho tambem: o ovo abre e o pintinho ja sai etiquetado
    def f(cr, t, d):
        cen(ninho73, LN, .74)(cr, t, d); k = ek(t, 1.14, 1.44); u = pop_(t, 1.14); treme = 8 * sen(t * 60) * (t < T(1.14)); y = 1220 - 250 * u
        ellipse(cr, 540, 1330, 320, 90, hexc("#8A5A34"), lw=11); ovo73(cr, 240, 1280, .9, 0, False); ovo73(cr, 846, 1290, .86, 0, False)
        if u > .05: pintinho73(cr, 540, y, 1.7, t)
        ovo73(cr, 540 + treme, 1250, 1.5, k, t > T(0.96))
        if t > T(1.36): v = pop_(t, 1.37); [linha(cr, [(440, y + 40), (540, y + 104), (640, y + 40)], c, lw) for c, lw in ((B.LINHA, 20), (hexc(CORDAO), 9))]; tag73(cr, 540, y + 100, "FOFO", 1.5, .10 * sen(t * 11), k=v)
        cen(lambda cr, t, d: ninho_frente73(cr), LN, .74)(cr, t, d); estouro(540, 1180, T(1.14), .4, 260, ("#FFFFFF", "#FFF6E0", "#FFE58A"), 12)(cr, t, d)
    return plano(None, [f], cam=(540, 1010, 1.10), livre=True)


@pl(1.966, "passos:-28@1.99~0.5", "manha_rua:-33@1.98~1.2", "cochicho:-27@2.56~0.5", cortes=[(2.54, (548, 1000, 1.0))])
def pescoco_():                                                                 # na rua, cada um faz o que a etiqueta manda: um corre, um dorme em pe, uma fofoca. corta no pescoco dela
    a = V(com_tag(ZE, "ATRASADO", s=.66), lambda t, d: 1130 - 900 * k01(t, 1.966, 2.58), 1690, 1.12, P(be=60, bd=60, ae=60, ad=60, expr="medo"), vira=-1, corre=True, cad=3.6, inclina=10, sem=1.0)
    b = V(com_tag(J, "SONOLENTO", s=.60), 900, 1560, .98, P(be=16, bd=16, expr="sono", cab=16, curva=8), sem=2.0, anda=False, idle=.4); c = V(com_tag(CD, "FOFOQUEIRA", s=.60), 210, 1570, .98, SUSSURRA, sem=3.0, anda=False)
    g = V(com_tag(CD, "FOFOQUEIRA", s=.62), 292, 1900, 1.62, dict(SUSSURRA, expr="surpreso", olhar=(.9, 0)), sem=3.0, anda=False, idle=1.0); h = V(com_tag(VD, "CURIOSO", s=.62), 856, 1960, 1.66, lambda t: P(be=10, bd=20, expr="surpreso", olhar=(-.9, 0), cab=-6), sem=4.0, anda=False, idle=.6)
    def f(cr, t, d):
        cen(rua73, LN, .74)(cr, t, d)
        if t < T(2.54): c.desenhar(cr, t, d); b.desenhar(cr, t, d); a.desenhar(cr, t, d); poeira_pe(a.pos(t, d)[0] + 120, 1700, 0.0, 6, 1.3)(cr, t, d); return
        h.desenhar(cr, t, d); g.desenhar(cr, t, d); [linha(cr, [(536 + i * 34, 860 + i * 26 * q), (570 + i * 34, 860 + (i * 26 + 14) * q)], (1, 1, 1), 12) for i in range(2) for q in (-1, 1) if (t * 7 + i) % 1.4 < .9]
    return plano(None, [f], cam=(540, 1120, 1.0), livre=True)


@pl(3.270, "ov_batida:-26@3.29", "ov_batida:-25@3.67", "ov_batida:-23@3.91", "ov_sopro:-29@3.95~0.3")
def vira_():                                                                    # o bravo do bercario, a mesma cara e a mesma etiqueta: bebe, menino, homem feito
    k = V(com_tag(BRK, "BRAVO", s=.74), 540, 1720, 1.95, lambda t: P(**dict(CINTURA, expr="bravo", pulo=26 * abs(sen(t * 20)))), sem=2.0, anda=False); a = V(com_tag(BRA, "BRAVO", s=.74), 540, 1980, 2.02, lambda t: P(be=58, bd=58, ae=74 + 14 * sen(t * 30), ad=74 - 14 * sen(t * 30), expr="bravo", corar=.9), sem=3.0, anda=False)
    f0, f1, f2 = raios("#FFC9A8", "#FFDFC8", 540, 800), raios("#F7B24A", "#F9C56E", 540, 900), raios("#E2553F", "#EA7458", 540, 900)
    def f(cr, t, d):
        i = 0 if t < T(3.67) else 1 if t < T(3.91) else 2; (f0, f1, f2)[i](cr, t, d); z = bate_(t, (3.270, 3.67, 3.91)[i], .16, 14); cr.save(); cr.translate(540, 1100); cr.scale(z, z); cr.translate(-540, -1100)
        if i == 0: bebe73(cr, 540, 700, 1.9, t, "bravo", "#F2C9A5", "#D9642E", "#BFE3F2", "BRAVO", bracos=True, tag_s=1.05)
        elif i == 1: k.desenhar(cr, t, d)
        else: a.desenhar(cr, t, d); x, y = a.cabeca(t, d)[:2]; [vapor(x + l * 300, y - 20, T(3.94), 3, 60, 260, 26)(cr, t, d) for l in (-1, 1)]
        cr.restore()
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 2. A do Leo diz: chorao. Ele chora ate quando ganha sorvete
@pl(4.570, "suspiro:-29@4.60~0.4", "flip_celular:-26@5.21", cortes=[(5.16, (540, 1000, 1.0))])
def leo_():                                                                     # o Leo mostra a dele; ela vira de frente
    l = V(com_tag(LEO, "CHORÃO", s=.80, verso=True), 540, 1660, 1.45, lambda t: P(be=14, bd=14 + 60 * ek(t, 4.72, 4.91), ad=-90 * ek(t, 4.72, 4.91), frente=(False, True), expr="triste", olhar=(0, .2), cab=5 * sen(t * 9)), sem=1.0, anda=False); g = V(LEO, 540, 1760, 2.5, lambda t: P(be=8, **dict(zip(("bd", "ad"), alcance(LEO, 2.5, 350, -640, 1, 1))), expr="triste", olhar=(.2, .7), cab=4 * sen(t * 11)), sem=1.0, anda=False, idle=.4)
    def f(cr, t, d):
        if t < T(5.16): l.desenhar(cr, t, d); return
        fininho(g, .5)(cr, t, d); hx, hy = mao(cr, 1); [linha(cr, [(440, 880), (540, 950), (640, 880)], c, lw) for c, lw in ((B.LINHA, 28), (hexc(CORDAO), 12))]; tagao73(cr, 540, 945, "CHORÃO", 1.95, t, T(5.26), .20, rot=.05 * sen(t * 9)); circ(cr, hx, hy, 60, LEO["pele"], lw=11)
    return plano(ORLA, [f], cam=(540, 1130, 1.06), livre=True)


@pl(5.689, "choro_crianca:-26@5.72~0.6", "chuveiro:-29@5.75~0.6", "ov_sopro:-28@5.89~0.2", cortes=[(6.17, (540, 1135, 1.50))])
def chorao_():                                                                  # chora feito esguicho de jardim; quem esta do lado ja anda de guarda-chuva
    l = V(com_tag(LEO, "CHORÃO", s=.76), 540, 1640, 1.30, lambda t: P(be=30, bd=30, ae=20, ad=20, expr="choro", cab=6 * sen(t * 15)), sem=1.0, anda=False); a = lambda t: ek(t, 5.83, 6.02)
    n = V(N, 158, 1660, 1.16, lambda t: P(**dict(_maos(N, 1.16, 40, -330), expr="cansado", olhar=(.8, 0), inclina=-4)), sem=2.0, anda=False, vira=1); r = V(LARA, 930, 1660, 1.12, lambda t: P(**dict(_maos(LARA, 1.12, 40, -320), expr="cansado", olhar=(-.8, 0))), sem=3.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); x, y = mao(cr, 1); guarda73(cr, x - 20, y, 1.0, "#F2913D", .30, a(t)); r.desenhar(cr, t, d); x, y = mao(cr, -1); guarda73(cr, x + 20, y, 1.0, "#8E7CC9", -.30, a(t)); l.desenhar(cr, t, d); x, y = l.cabeca(t, d)[:2]
        [jato73(cr, x, y, q, 1.12, t, .92, .86) for q in (-1, 1)]
    return plano(ORLA, [f, lambda cr, t, d: poca73(cr, t, .10 + .10 * k01(t, 5.72, 6.54), 1770)], cam=(540, 1130, 1.04), livre=True)


@pl(6.603, "chaves:-32@6.66~0.3", "brilho:-26@7.22~0.4", cortes=[(7.18, (640, 1120, 1.45))])
def sorvete_():                                                                 # o carrinho; o moco entrega um sorvete de tres bolas pra ele
    m = V(SORV, 250, 1560, 1.12, lambda t: P(be=20, bd=40 + 46 * ek(t, 6.74, 7.08), ad=6, expr="riso", olhar=(.9, .2)), sem=1.0, anda=False); l = V(com_tag(LEO, "CHORÃO", s=.70), 850, 1660, 1.24, lambda t: P(be=70 + 14 * sen(t * 16), bd=60, ae=10, ad=30, expr="feliz" if t < T(7.20) else "riso", olhar=(-.8, -.2), pulo=34 * abs(sen(t * 11)) * (t < T(7.14))), sem=2.0, anda=False)
    def f(cr, t, d):
        m.desenhar(cr, t, d); cen(lambda cr, t, d: carrinho73(cr, 270, 1680, 1.0, t), LN, .74)(cr, t, d); l.desenhar(cr, t, d); q = ek(t, 6.74, 7.14); casquinha73(cr, 420 + 200 * q, 1160 - 20 * q, .92, 3, t); circ(cr, 420 + 200 * q, 1168 - 20 * q, 30, SORV["pele"], lw=9); pisca([(700, 860), (540, 760), (740, 1010)], T(7.20), .5, 40)(cr, t, d)
    return plano(ORLA, [f], cam=(540, 1130, 1.0), livre=True)


@pl(7.544, "choro_crianca:-25@7.57~0.9", "respingo:-27@7.64~0.5", "rio:-31@7.61~0.9", cortes=[(8.03, (540, 1080, 1.0))])
def chora_sorv_():                                                              # ganhou e chorou: a praca alaga, o carrinho boia, o Nino ja estava de boia
    g = V(com_tag(LEO, "CHORÃO", s=.62), 540, 1810, 2.1, lambda t: P(be=20, bd=96, ad=52, expr="choro", cab=5 * sen(t * 17)), sem=1.0, anda=False, idle=.5); k = lambda t: .1 + 1.55 * ek(t, 7.91, 8.62); Y = lambda t: 1760 - 330 * k(t) + 14 * sen(540 * .014 + t * 9)
    l = V(LEO, 520, 1690, 1.12, lambda t: P(be=30, bd=150, ad=10, expr="choro", cab=6 * sen(t * 17)), sem=1.0, anda=False); n = V(N, 900, lambda t, d: Y(t) + 210, .92, P(be=70, bd=70, ae=-20, ad=-20, expr="cansado", olhar=(-.7, -.1)), sem=2.0, anda=False, sombra=False)
    def lag(cr, x, y, s, t): [jato73(cr, x, y, q, s, t, .62, .72) for q in (-1, 1)]
    def f(cr, t, d):
        if t < T(8.03): fininho(g, .6)(cr, t, d); x, y = mao(cr, 1); casquinha73(cr, x, y, 1.25, 3, t, .4); circ(cr, x, y + 6, 52, LEO["pele"], lw=10); lag(cr, *g.cabeca(t, d)[:2], 1.75, t); return
        cen(lambda cr, t, d: carrinho73(cr, 200, Y(t) + 90, .92, t, 1.6), LN, .74)(cr, t, d); l.desenhar(cr, t, d); x, y = mao(cr, 1); casquinha73(cr, x, y, .74, 3, t, .5); circ(cr, x, y + 4, 28, LEO["pele"], lw=8); lag(cr, *l.cabeca(t, d)[:2], 1.1, t); boia73(cr, 900, Y(t) - 40, .92, False); n.desenhar(cr, t, d); boia73(cr, 900, Y(t) - 40, .92); poca73(cr, t, k(t))
    return plano(ORLA, [f], cam=C0, livre=True)


# ==================================================================== 3. A da Lara diz: mandona. Ela manda ate na diretora
@pl(8.830, "apito_juiz:-28@8.94~0.4", "passos:-28@9.20~0.4", "flip_celular:-26@9.60", cortes=[(9.45, (330, 1150, 1.75))])
def lara_():                                                                    # a Lara apita e o quarto inteiro entra em fila, com o pai no fim dela
    l = V(com_tag(LARA, "MANDONA", s=.72, verso=lambda t: t < T(9.66), k=lambda t: 1 if t < T(9.58) else max(.1, abs(math.cos(k01(t, 9.58, 9.75) * 3.1416)))), 262, 1660, 1.24, lambda t: P(**dict(CINTURA, expr="serio" if t < T(9.45) else "bravo", olhar=(.8, 0) if t < T(9.45) else (0, 0), cab=4 * sen(t * 8))), sem=1.0, anda=False)
    p = V(PAI, 930, 1640, 1.0, lambda t: P(be=6, bd=6, expr="medo", olhar=(-.8, .1), pulo=40 * abs(sen(k01(t, 8.91, 9.20) * 3.14))), sem=2.0, anda=False)
    def f(cr, t, d): u = lambda i: ek(t, 8.91 + i * .05, 9.17 + i * .05); p.desenhar(cr, t, d); [q(cr, x + 90 * (1 - u(i)), 1660 - 50 * abs(sen(k01(t, 8.91 + i * .05, 9.17 + i * .05) * 3.14)), .86) for i, (q, x) in enumerate(((ursinho73, 500), (lambda cr, x, y, s: robo73(cr, x, y, .8, t), 640), (boneca73, 780)))]; l.desenhar(cr, t, d); t < T(9.39) and riscos(330, 1130, T(8.94), .3, 8, 60, 130, (1, 1, 1), 12)(cr, t, d)
    return plano(cen(quarto_lara73, LN, .74), [f], cam=(560, 1130, 1.04), livre=True)


@pl(9.940, "ov_batida:-25@9.97", "apito_juiz:-28@10.38~0.15", "passos:-27@10.03~0.6", cortes=[(10.42, (890, 1190, 1.45))])
def mandona_():                                                                 # aponta, e todo mundo pula junto
    b = lambda t: abs(sen((t - T(9.97)) * 9.4)); l = V(com_tag(LARA, "MANDONA", s=.72), 318, 1700, 1.52, lambda t: P(be=60, ae=-110, bd=92 + 8 * sen(t * 18), ad=2, dedo=(False, True), expr="bravo", olhar=(.8, 0)), sem=1.0, anda=False)
    p = V(PAI, 860, 1640, 1.02, lambda t: P(be=30 + 120 * b(t), bd=30 + 120 * b(t), ae=6, ad=6, expr="medo", olhar=(-.8, .2), pulo=70 * b(t)), sem=2.0, anda=False)
    def f(cr, t, d): p.desenhar(cr, t, d); [q(cr, x, 1690 - 80 * b(t), .74) for q, x in ((ursinho73, 600), (lambda cr, x, y, s: robo73(cr, x, y, .72, t), 1010))]; boneca73(cr, 740, 1700 - 80 * b(t), .66); l.desenhar(cr, t, d)
    return plano(cen(quarto_lara73, LN, .74), [f], cam=(560, 1130, 1.04), livre=True)


@pl(10.903, "porta_abre:-31@10.94~0.3", "encaixe:-28@11.14", "papel_amassa:-32@11.33~0.3", cortes=[(11.42, (800, 1020, 1.62))])
def cadeira_():                                                                 # na escola, quem senta na cadeira da diretora e ela
    l = V(com_tag(LARA, "MANDONA", s=.72), 420, 1530, 1.18, lambda t: P(be=70, ae=-120, bd=88 + 9 * sen(t * 15), ad=8, dedo=(False, True), agacha=20, expr="bravo", olhar=(.9, 0)), sem=1.0, anda=False, sombra=False); m = V(DIR, 890, 1700, 1.14, lambda t: P(**dict(_maos(DIR, 1.14, 40, -330), expr="vergonha", olhar=(-.6, .9), cab=10, curva=8 + 3 * sen(t * 8))), sem=2.0, anda=False, vira=-1)
    def f(cr, t, d): cadeirao73(cr, 420, 1700, 1.05); l.desenhar(cr, t, d); mesa_dir73(cr, 400, 1720); m.desenhar(cr, t, d); gotas(890, 1000, T(11.12), 5, 300, .5, sai=.2)(cr, t, d)
    return plano(cen(lambda cr, t, d: diretoria73(cr, t, d, 0), LN, .74), [f], cam=(540, 1120, 1.04), livre=True)


@pl(11.658, "giz_escreve:-24@11.67~0.7", "relogio_tique:-31@11.74~0.6")
def lousa_():                                                                   # e a diretora que copia no quadro
    m = V(DIR, 700, 1700, 1.34, lambda t: P(be=14, bd=146 + 10 * sen(t * 26), ad=14 + 8 * sen(t * 31), expr="triste"), costas=True, sem=2.0, anda=False); l = V(com_tag(LARA, "MANDONA", s=.72), 250, 1690, 1.24, lambda t: P(**dict(CRUZA, expr="serio", olhar=(.9, -.5), cab=4 * sen(t * 9))), sem=1.0, anda=False)
    def f(cr, t, d): cen(lambda cr, t, d: diretoria73(cr, t, d, .36 + .66 * k01(t, 11.67, 12.43)), LN, .74)(cr, t, d); m.desenhar(cr, t, d); l.desenhar(cr, t, d)
    return plano(None, [f], cam=(500, 1010, 1.06), livre=True)


# ==================================================================== 4. A do meu primo diz: esperto. E ele nao deixa ninguem esquecer
@pl(12.540, "vassoura:-30@12.60~0.9", "brilho:-26@13.37~0.4", cortes=[(13.25, (540, 960, 1.0))])
def primo_():                                                                   # o primo subiu num caixote no meio da rua e lustra a dele, que e dourada
    p = V(com_tag(PRI, "ESPERTO", cor=OURO, s=.70, verso=True), 540, 1520, 1.24, lambda t: P(be=60, ae=-120, bd=34 + 6 * sen(t * 26), ad=-96 + 10 * sen(t * 26), frente=(False, True), expr="riso", olhar=(.2, .5), cab=5 * sen(t * 7)), sem=1.0, anda=False); g = V(PRI, 540, 1800, 2.5, lambda t: P(be=8, bd=8, expr="feliz", olhar=(.3, .8), cab=5 * sen(t * 9)), sem=1.0, anda=False, idle=.4)
    def f(cr, t, d):
        if t < T(13.25): rrect(cr, 330, 1510, 420, 200, 10, hexc("#C98A4E"), lw=12); [linha(cr, [(334, q), (746, q)], hexc("#A8683C"), 8) for q in (1576, 1642)]; p.desenhar(cr, t, d); x, y = mao(cr, 1); poly(cr, [(x - 50, y - 26), (x + 40, y - 36), (x + 56, y + 40), (x - 8, y + 58), (x - 58, y + 30)], hexc("#F28FB0"), lw=9); circ(cr, x + 6, y, 27, PRI["pele"], lw=8); return
        fininho(g, .5)(cr, t, d); [linha(cr, [(440, 912), (540, 980), (640, 912)], c, lw) for c, lw in ((B.LINHA, 28), (hexc(CORDAO), 12))]; tag73(cr, 540, 975, "ESPERTO", 1.85, .04 * sen(t * 9), OURO, verso=True); q = sen((t - T(13.25)) * 17); x, y = 540 + 210 * q, 1130 + 26 * sen((t - T(13.25)) * 34); poly(cr, [(x - 110, y - 60), (x + 90, y - 76), (x + 120, y + 66), (x - 10, y + 104), (x - 130, y + 60)], hexc("#F28FB0"), lw=12); circ(cr, x, y, 66, PRI["pele"], lw=11); pisca([(230, 1040), (850, 1000), (640, 1230)], T(13.37), .30, 66)(cr, t, d)
    return plano(cen(rua73, LN, .74), [f], cam=(540, 1090, 1.10), livre=True)


@pl(13.675, "ov_liga:-25@13.69~0.3", "torcida:-30@13.76~0.6", "ov_pisca:-29@14.02~0.3")
def esperto_():                                                                 # e ela acende que nem letreiro de circo
    p = V(PRI, 540, 1500, 1.9, lambda t: P(**dict(_maos(PRI, 1.9, 330, -470), expr="riso" if int(t * 5) % 3 else "feliz", olhar=(0, .2), cab=7 * sen(t * 11))), sem=1.0, anda=False, sombra=False)
    def f(cr, t, d):
        papelada(540, 900, T(13.69), 34, 1250)(cr, t, d); p.desenhar(cr, t, d); z = bate_(t, 13.68, .30, 14); cr.save(); cr.translate(540, 1020); cr.scale(z, z); tag73(cr, 0, -40, "ESPERTO", 2.25, 0, OURO, "#7A1E2C"); w, h = 64 + .70 * 78 * 7, 62 + 78 * 1.06; pts = [(-w / 2 + w * i / 7, h) for i in range(8)] + [(-w / 2, 34 + (h - 34) * j / 2) for j in (0, 1)] + [(w / 2, 34 + (h - 34) * j / 2) for j in (0, 1)] + [(-w / 2 + 40 + (w - 80) * i / 6, -20) for i in range(7) if i != 3]
        for i, (a, b) in enumerate(pts): on = (i + int(t * 9)) % 2; circ(cr, a * 2.25, -40 + b * 2.25, 27, hexc("#FFF6C4" if on else "#E2703A"), lw=9)
        cr.restore(); [circ(cr, 540 + q * 398, 1010, 58, PRI["pele"], lw=11) for q in (-1, 1)]
    return plano(raios("#F2913D", "#F7B24A", 540, 1020, .5), [f], cam=C0, livre=True)


@pl(14.604, "ov_interruptor:-24@14.68", "maquina:-32@14.71~0.6", "noite_grilos:-34@14.63~0.7", clima="noite")
def holofote_():                                                                # de noite, liga o holofote e escreve na nuvem
    p = V(PRI, 640, 1700, 1.16, lambda t: P(be=70, ae=30, bd=128 if t > T(14.71) else 40, ad=16, expr="riso", olhar=(-.4, -.9)), sem=1.0, anda=False)
    def f(cr, t, d): cen(lambda cr, t, d: noite73(cr, t, d, 0 if t < T(14.69) else .86 + .14 * sen(t * 40)), LN, .74)(cr, t, d); holofote73(cr, 330, 1680, 1.5, t); p.desenhar(cr, t, d); t > T(14.69) and riscos(530, 610, T(14.69), .3, 14, 420, 540, (1, .95, .7), 14)(cr, t, d)
    return plano(None, [f], cam=(540, 1000, 1.0), livre=True)


@pl(15.243, "torcida:-29@15.26~0.9", "ov_buzz:-31@15.29~0.5", "ov_buzz:-29@16.01~0.4", clima="noite", cortes=[(15.76, (540, 800, 1.55)), (16.27, (640, 1290, 1.30))])
def carro_som_():                                                               # e contrata carro de som. o Nino, na janela, tapa os ouvidos com o travesseiro
    n = V(N, 540, 1370, 1.24, lambda t: P(be=150, bd=150, ae=-66, ad=-66, expr="cansado" if t < T(16.01) else "bravo", olhar=(0, .7), cab=5 * sen(t * 26)), sem=2.0, anda=False, sombra=False); X_ = lambda t: 1010 - 560 * k01(t, 15.15, 16.72)
    c = V(PRI, 0, 330, .74, lambda t: P(be=20, bd=60, ad=-110, expr="riso", olhar=(-.4, 0)), sem=1.0, anda=False, sombra=False, vira=-1)
    def f(cr, t, d):
        cen(fachada73, "#241E48", .9)(cr, t, d); x, y = n.cabeca(t, d)[:2]; cr.save(); cr.rectangle(258, 488, 564, 504); cr.clip(); travesseiro73(cr, x, y, 1.06, t); n.desenhar(cr, t, d); [circ(cr, x + q * 196, y + 26, 38, N["pele"], lw=9) for q in (-1, 1)]; cr.restore(); cen(lambda cr, t, d: peitoril73(cr), "#241E48", .9)(cr, t, d)
        cr.save(); cr.translate(X_(t), 1800); cr.scale(-1.12, 1.12); carro_som73(cr, 0, 0, 1.0, t); cr.restore(); cr.save(); cr.translate(X_(t) + 200, 1360); rrect(cr, -104, -84, 208, 156, 12, hexc("#CFEAF5"), lw=9); cr.rectangle(-98, -78, 196, 144); cr.clip(); c.desenhar(cr, t, d); cr.restore()
        [(cr.new_path(), cr.arc(X_(t) + q, 1090, 90 + 70 * u, 4.1, 5.3), cr.set_source_rgba(1, .9, .5, 1 - u), cr.set_line_width(14), cr.stroke()) for q in (-190, 0, 190) for u in [(t * 3 + q * .01) % 1]]; t < T(15.76) and balao(cr, 420, 1010 - 0, 300, 104, "ESPERTO!", (X_(t) - 60, 1190), pop_(t, 15.30), 104, hexc("#FFE58A"))
    return plano(None, [f], cam=(540, 1070, 1.02), livre=True)


# ==================================================================== 5. Eu nasci sem nenhuma. Ate o cachorro da rua tem
@pl(16.740, "monitor:-31@16.76~0.5", "ov_pisca:-29@17.00~0.3")
def nasci_():                                                                   # no dia que o Nino nasceu, o medico procurou de lupa: nada
    m = V(DOC, 250, 1760, 1.44, lambda t: P(be=20, bd=64, ad=22, expr="surpreso", olhar=(.8, .3), cab=6), sem=1.0, anda=False); bb = lambda cr, t: bebe73(cr, 690, 860, 1.42, t, "surpreso", cachos=True, bracos=True, olhar=(-.6 * math.cos(t * 6), .5))
    def f(cr, t, d):
        m.desenhar(cr, t, d); bb(cr, t); [circ(cr, a, b, 44, hexc("#8FD3E8"), lw=10) for a, b in ((540, 1290), (840, 1290))]; x = 690 + 90 * math.cos((t - T(16.722)) * 7); lupa73(cr, x, 1050, 150, 1.5, lambda cr: (cr.set_source_rgb(*hexc("#CFEFF2")), cr.paint(), bb(cr, t), tag73(cr, 690, 1046, "NADA", .62, 0, fantasma=True)), (x, 1070), .8)
        t > T(17.00) and [texto(cr, "?", 250 + q, 700 - abs(q) * .2 - 60 * pop_(t, 17.00 + i * .05), 130, hexc("#E2553F")) for i, q in enumerate((-120, 0, 120))]
    return plano(cen(hospital73, LN, .74), [f], cam=(540, 1030, 1.04), livre=True)


@pl(17.362, "plic:-27@17.43", "suspiro:-30@17.68~0.35")
def nenhuma_():                                                                 # hoje, no espelho: no lugar da etiqueta so o tracejado
    r = V(com_tag(N, "NADA", s=.80, fantasma=True, k=lambda t: 1 if int((t - T(17.38)) * 9) % 3 or t > T(17.82) else 0), 540, 1500, 1.34, lambda t: P(be=8, bd=30, ad=-128, frente=(False, True), expr="triste", olhar=(0, .8), cab=5 * sen(t * 6)), sem=2.0, anda=False, sombra=False); n = V(N, 150, 1900, 1.7, P(be=8, bd=30, ad=-128, cab=4), costas=True, sem=2.0, anda=False)
    return plano(cen(lambda cr, t, d: corredor_esp73(cr, t, d, lambda cr, t, d: r.desenhar(cr, t, d)), LN, .9), [n], cam=(520, 980, 1.10), livre=True)


@pl(18.070, "latido:-25@18.13~0.3", "chaves:-30@18.34~0.3", "manha_rua:-34@18.09~0.9", cortes=[(18.64, (752, 1285, 1.48))])
def cao_():                                                                     # ate o vira-lata tem a dele
    n = V(N, lambda t, d: 60 + 170 * ease(k01(t, 18.07, 18.43)), 1650, 1.16, lambda t: P(be=8, bd=8, expr="surpreso" if t > T(18.43) else "neutro", olhar=(.9, .5), cab=6 * k01(t, 18.43, 18.59)), sem=2.0, cad=2.4)
    def f(cr, t, d): n.desenhar(cr, t, d); cachorro73(cr, 700, 1690, 1.45, t, olha=-1)
    return plano(cen(calcada73, LN, .74), [f], cam=(540, 1150, 1.08), livre=True)


@pl(19.147, "plic:-26@19.31", "grito_abafado:-33@19.37~0.25")
def tem_():                                                                     # e ainda consola o Nino
    n = V(N, 330, 1700, 1.45, lambda t: P(**dict(_maos(N, 1.45, 70, -170), expr="triste", olhar=(.3, .9), cab=8 + 5 * bate_(t, 19.31, .8, 8) - 5, agacha=122)), sem=2.0, anda=False)
    def f(cr, t, d): n.desenhar(cr, t, d); cachorro73(cr, 790, 1700, 1.42, t, pata=ek(t, 19.17, 19.31), vira=-1, olha=.9)
    return plano(cen(calcada73, LN, .74), [f], cam=(560, 1230, 1.22), livre=True)


# ==================================================================== 6. Na escola, a professora nem sabe onde me sentar. Tem a fila dos bagunceiros, a fila dos quietos, e eu
@pl(19.670, "ov_notif:-28@19.73~0.3", "ov_buzz:-24@19.99~0.35", cortes=[(19.95, (540, 1090, 1.30))])
def portao_():                                                                  # o portao da escola le a etiqueta de quem entra: a Lara passa, no Nino da erro
    l = V(LARA, 540, lambda t, d: 1610 - 60 * k01(t, 19.67, 19.95), 1.06, P(be=20, bd=20), costas=True, sem=1.0, cad=2.2); n = V(N, 540, 1620, 1.10, lambda t: P(be=20 + 60 * ek(t, 19.99, 20.05), bd=20 + 60 * ek(t, 19.99, 20.05), ae=20, ad=20, expr="medo", olhar=(0, -.7), cab=4 * sen(t * 40) * (t < T(20.21))), sem=2.0, anda=False)
    def f(cr, t, d):
        k = t >= T(19.95) - 1e-3; cen(lambda cr, t, d: portao73(cr, t, d, ("erro" if int(t * 9) % 2 or t > T(20.21) else None) if k else "ok", "ERRO" if k else "MANDONA"), LN, .8)(cr, t, d)
        (n if k else l).desenhar(cr, t, d); feixe73(cr, t, cor=(1, .2, .16) if k else (.25, .85, .4))
    return plano(None, [f], cam=(540, 1100, 1.06), livre=True)


@pl(20.335, "papel_amassa:-29@20.47~0.4", "pagina:-27@20.90", cortes=[(20.87, (540, 960, 1.0))])
def mapa_():                                                                    # a professora vira o mapa da sala de ponta-cabeca; o adesivo do Nino nao cabe em coluna nenhuma
    m = V(PR, 540, 1700, 1.36, lambda t: P(**dict(_maos(PR, 1.36, 236, -560), expr="surpreso", olhar=(0, .8), cab=16 * sen((t - T(20.335)) * 7))), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(20.87): cen(aula73, LN, .74)(cr, t, d); m.desenhar(cr, t, d); cr.save(); cr.translate(540, 1200); cr.rotate(3.14 * ek(t, 20.47, 20.72) + .05 * sen(t * 9)); rrect(cr, -250, -190, 500, 380, 12, hexc("#FFFDF4"), lw=12); [rrect(cr, a, -150, 210, 300, 10, hexc(c), lw=8) for a, c in ((-226, "#F6C7BE"), (16, "#C4DFF4"))]; [circ(cr, a + 56 + 98 * (i % 2), -96 + (i // 2) * 96, 30, hexc("#FFFFFF"), lw=6) for a in (-226, 16) for i in range(6)]; cr.restore(); [circ(cr, 540 + q * 246, 1200, 38, PR["pele"], lw=9) for q in (-1, 1)]; return
        chapado("#F2A54A", "#F7C27A")(cr, t, d); mapa73(cr, 540, 900, 1.12, .02 * sen(t * 3), t); X_ = 540 + 230 * sen((t - T(20.87)) * 9.2); Y_ = 1000 + 30 * sen(t * 13); braco_entra(cr, X_ + 260, 2000, X_ + 60, Y_ + 130, PR["camisa"], PR["pele"], 130, .5); adesivo_nino73(cr, X_, Y_, 1.5, .12 * sen(t * 9)); circ(cr, X_ + 66, Y_ + 126, 46, PR["pele"], lw=10)
    return plano(None, [f], cam=(540, 1060, 1.10), livre=True)


@pl(21.620, "cochicho:-29@21.63~0.7", "encaixe:-30@21.70", cortes=[(22.02, (540, 1080, 1.55))])
def cadeira_mao_():                                                             # o Nino em pe no meio da sala, abracado na cadeira, com todo mundo olhando
    n = V(N, 540, 1600, 1.26, lambda t: P(**dict(_maos(N, 1.26, 104, -290), expr="vergonha", olhar=(-.9 if t < T(22.02) else .9, 0), cab=-8 if t < T(22.02) else 8, corar=.8)), sem=2.0, anda=False); fr = [V(pessoa(i), x, 2010, 1.34, P(be=8, bd=8, cab=c), costas=True, sem=i, anda=False) for i, x, c in ((2, 150, 12), (5, 930, -12))]; tr = [V(com_tag(pessoa(i), tx, s=.5), x, 1470, .94, P(be=8, bd=8, expr="surpreso", olhar=(o, 0)), sem=i, anda=False) for i, x, o, tx in ((7, 170, .9, "BAGUNCEIRO"), (4, 910, -.9, "QUIETA"))]
    def f(cr, t, d): [q.desenhar(cr, t, d) for q in tr]; [carteira73(cr, q.x if not callable(q.x) else 0, 1530, .9) for q in tr]; n.desenhar(cr, t, d); cadeirinha73(cr, 540, 1540, 1.02, rot=.04 * sen(t * 9)); [circ(cr, 540 + q * 108, 1240, 34, N["pele"], lw=9) for q in (-1, 1)]; [q.desenhar(cr, t, d) for q in fr]
    return plano(AULA, [f], cam=(540, 1080, 1.04), livre=True)


@pl(22.584, "risadas_criancas:-28@22.61~1.4", "boing:-27@22.77~0.3", "ov_corrida:-29@23.16~0.3", "bola_chute:-26@23.64", cortes=[(23.13, (250, 1080, 1.62)), (23.58, (540, 960, 1.0))])
def bagunca_():                                                                 # a fila dos bagunceiros: um danca em cima da mesa, um batuca, um atira bolinha... e acerta o quadro
    A = [V(com_tag(pessoa(i), tx, s=.52), x, y, s, p, sem=i * 1.0, anda=False, **k) for i, tx, x, y, s, p, k in ((1, "BAGUNCEIRO", 200, 1560, 1.0, lambda t: P(be=20, bd=96 + 40 * (t < T(23.25)) * abs(sen(t * 9)), ad=20, expr="riso", olhar=(.7, -.2)), {}), (6, "BAGUNCEIRA", 540, 1290, 1.0, lambda t: P(be=130 + 30 * sen(t * 18), bd=130 - 30 * sen(t * 18), ae=20, ad=20, expr="riso", pulo=50 * abs(sen(t * 11)), curva=9 * sen(t * 11)), {}), (9, "BAGUNCEIRO", 880, 1560, 1.0, lambda t: P(be=60, bd=60, ae=-60 + 50 * sen(t * 34), ad=-60 - 50 * sen(t * 34), frente=(True, True), expr="feliz"), {}))]
    pr = V(PR, 540, 1560, 1.3, lambda t: P(**dict(SUSTO2, olhar=(.2, -.6), agacha=60 * ek(t, 23.60, 23.71))), sem=1.0, anda=False)
    def lousa(cr, t, d): texto(cr, "2 + 2 =", 540, 560, 120, (.94, .97, .94)); [(ellipse(cr, a, b, r, r * .8, hexc("#FFFFFF"), lw=7), bolinha73(cr, a, b, r * .6)) for i, (a, b, r) in enumerate(((820, 470, 40), (260, 650, 36), (700, 700, 44))) if t > T(23.64 + i * .09)]
    def f(cr, t, d):
        if t < T(23.58):
            cen(aula73, LN, .74)(cr, t, d); A[1].desenhar(cr, t, d); carteira73(cr, 540, 1560, 1.0, "#7DC58A"); [(A[i].desenhar(cr, t, d), carteira73(cr, x, 1660, 1.0, c)) for i, x, c in ((0, 200, "#F2A54A"), (2, 880, "#8FB8F0"))]
            [aviaozinho73(cr, x, y, 1.0, r) for q in range(3) for u in [((t - T(22.584)) * .9 + q * .36) % 1] for x, y, r in [(-100 + 1300 * u, 620 + 150 * q - 260 * sen(u * 3.1), -.5 + 1.0 * u)]]; papelada(540, 1100, .1, 16, 800, ("#FFFFFF", "#F4F1E4"), 30)(cr, t, d); u = t - T(23.27); 0 < u < .4 and bolinha73(cr, 330 + 900 * u * 2, 1180 - 900 * u, 40 + 60 * u); return
        cen(lambda cr, t, d: aula73(cr, t, d, lousa), LN, .74)(cr, t, d); pr.desenhar(cr, t, d); [bolinha73(cr, 540 + 700 * math.cos(i * 1.9) * (1 - u), 1500 - 700 * u + i * 60, 60 - 26 * u) for i in range(4) for u in [((t - T(23.58)) * 3.2 + i * .25) % 1]]
    return plano(None, [f], cam=(540, 1100, 1.04), livre=True)


@pl(23.952, "relogio_tique:-28@23.99~1.1", cortes=[(24.45, (540, 1119, 1.72))])
def quietos_():                                                                 # a fila dos quietos: tao parados que a aranha ja fez teia
    A = [V(com_tag(pessoa(i), tx, s=.58, sem=i), x, 1560, 1.0, lambda t, i=i: P(**dict(_maos(pessoa(i), 1.0, 40, -262), expr="serio", olhar=(0, -.8 if i == 8 and t > T(24.52) else 0))), sem=i * 1.0, anda=False, idle=.12) for i, tx, x in ((3, "QUIETO", 200), (8, "QUIETA", 540), (11, "QUIETO", 880))]
    def f(cr, t, d):
        for q, x, c in zip(A, (200, 540, 880), ("#F2A54A", "#7DC58A", "#8FB8F0")): q.desenhar(cr, t, d); carteira73(cr, x, 1660, 1.0, c)
        [teia73(cr, x + 120, 1400, 190, 3.4, 4.6) for x in (200, 880)]; teia73(cr, 330, 990, 150, .2, 1.4); teia73(cr, 660, 1100, 170, -1.2, .1); aranha73(cr, 700, 860 + 120 * ek(t, 24.29, 24.90) + 8 * sen(t * 5), 1.0, t)
    return plano(AULA, [f], cam=(540, 1100, 1.04), livre=True)


@pl(25.238, "porta_abre:-30@25.25~0.2", "suspiro:-29@25.44~0.3")
def eu_():                                                                      # e o Nino: carteira no corredor, sozinho
    n = V(N, 262, 1640, 1.34, lambda t: P(**dict(_maos(N, 1.34, 60, -330), expr="cansado", olhar=(0, .1), cab=6)), sem=2.0, anda=False, idle=.4); z = [V(pessoa(i), 470 + 90 * j, 1000, .56, P(be=130, bd=130, ae=20, ad=20, expr="riso", pulo=0), sem=i, anda=False, sombra=False, pulo=lambda t, d, j=j: 26 * abs(sen(t * 12 + j))) for j, i in enumerate((1, 6, 9))]
    def f(cr, t, d): n.desenhar(cr, t, d); carteira73(cr, 262, 1740, 1.36, "#F2A54A")
    return plano(cen(lambda cr, t, d: corredor73(cr, t, d, lambda cr, t, d: (cr.set_source_rgb(*hexc("#9CCBE8")), cr.paint(), [q.desenhar(cr, t, d) for q in z])), LN, .74), [f], cam=(470, 1080, 1.10), livre=True)


# ==================================================================== 7. Porque sem etiqueta, ninguem sabe o que voce vai ser. Nem voce
CIG = dict(pessoa(2, True), camisa=hexc("#7A3FA0"), estampa=None, oculos=False, brinco=hexc("#F7C948"), testa=lambda cr, t: lenco73(cr, t))
TENDA = cen(tenda73, "#2E1A48", .8)


@pl(25.830, "magia_sobe:-29@25.90~0.8", "brilho:-28@26.34~0.4", cortes=[(26.53, (590, 1060, 1.42))])
def cigana_():                                                                  # nem a cigana: passa a mao na bola, a bola acende
    c = V(CIG, 640, 1640, 1.44, lambda t: P(**dict(_maos(CIG, 1.44, 190 + 30 * sen(t * 9), -520 + 24 * sen(t * 13)), expr="surpreso" if t > T(26.34) else "serio", olhar=(-.1, .9))), sem=1.0, anda=False); n = V(N, 176, 1840, 1.24, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.9, -.2), cab=-6, pulo=16 * abs(sen(t * 9))), sem=2.0, anda=False, vira=1)
    def f(cr, t, d): c.desenhar(cr, t, d); mesa_cig73(cr, 600, 1430); k = ek(t, 26.28, 26.46); k > 0 and [poly(cr, [(640, 1220), (640 + 900 * math.cos(a), 1220 + 900 * sen(a)), (640 + 900 * math.cos(a + .2), 1220 + 900 * sen(a + .2))], (1, .92, .6), stroke=False, alfa=.24 * k) for a in [i * .52 + t * .8 for i in range(12)]]; bola73(cr, 640, 1220, 168, t); [circ(cr, 640 + q * (190 + 30 * sen(t * 9)), 1120 + 24 * sen(t * 13), 40, CIG["pele"], lw=9) for q in (-1, 1)]; n.desenhar(cr, t, d); k > .5 and pisca([(520, 1000), (780, 1040), (640, 960)], T(26.34), .4, 40)(cr, t, d)
    return plano(TENDA, [f], cam=(540, 1090, 1.08), livre=True)


@pl(26.954, "orbe:-30@26.97~0.35", "tomada:-29@27.50~0.2", "ov_batida:-23@27.86", "ov_batida:-24@28.06", cortes=[(27.84, (540, 960, 1.0)), (28.24, (540, 850, 1.45))])
def sem_sinal_():                                                               # aparece um Nino astronauta... e sai do ar. ela bate na bola que nem TV velha
    def f(cr, t, d):
        mesa_cig73(cr, 540, 1330); a = (1 if t < T(27.43) else .5 if int(t * 22) % 3 == 0 and t < T(27.70) else 0); q = .10 * math.exp(-max(0, t - T(27.86)) * 9) * sen(max(0, t - T(27.86)) * 50) + .10 * math.exp(-max(0, t - T(28.06)) * 9) * sen(max(0, t - T(28.06)) * 50) * (t > T(28.06)); cr.save(); cr.translate(540, 1300); cr.rotate(q); cr.translate(-540, -1300)
        def dentro(cr, t):
            if a: cr.set_source_rgb(*hexc("#2A2F6B")); cr.paint(); [circ(cr, 380 * sen(i * 7.1), 380 * sen(i * 3.3), 7, (1, 1, 1), stroke=False) for i in range(16)]; astronauta73(cr, t)
            else: cr.set_source_rgb(*hexc("#5A5E72")); cr.paint()
        bola73(cr, 540, 830, 420, t, dentro, 0 if a == 1 else .8 if t < T(28.29) else .5)
        if not a and t > T(27.59): rrect(cr, 210, 760, 660, 150, 18, hexc("#1E2A3E"), lw=12); texto(cr, "SEM SINAL", 540, 870, 104, (1, 1, 1))
        cr.restore(); u = max(k01(t, 27.81, 27.86) * (1 - k01(t, 27.89, 27.98)), k01(t, 28.00, 28.06) * (1 - k01(t, 28.11, 28.29))); t > T(27.78) and maozona(cr, 1180 - 250 * u, 620, 1.05, 1.57, CIG["pele"], CIG["camisa"], (1, 1, 1, 1), .8, 1, 900, .03, hexc("#E2453B")); [riscos(900, 640, T(q_), .16, 9, 90, 200, (1, 1, .7), 16)(cr, t, d) for q_ in (27.86, 28.06) if t > T(q_)]
    return plano(TENDA, [f], cam=(540, 930, 1.12), livre=True)


@pl(28.738, "pop:-28@28.78", "boing:-31@28.97~0.25")
def nem_voce_():                                                                # so sobra o proprio Nino na bola, e nem ele sabe
    n = V(N, 0, 560, 1.36, lambda t: P(**dict(OMBROS, expr="triste" if t < T(28.92) else "vergonha", olhar=(0, 0), cab=10 * ek(t, 28.90, 29.04), pulo=16 * sen(min(1, max(0, (t - T(28.90)) / .22)) * 3.14))), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d): mesa_cig73(cr, 540, 1370); bola73(cr, 540, 860, 440, t, lambda cr, t: (cr.set_source_rgb(*hexc("#8FD0D8")), cr.paint(), n.desenhar(cr, t, d))); k = pop_(t, 28.92); [k > .02 and texto(cr, "?", 540 + q * 300, 520 + abs(q) * 40, 170 * k, hexc("#F7C948")) for q in (-1, 1)]
    return plano(TENDA, [f], cam=(540, 930, 1.05), livre=True)


# ==================================================================== 8. Entao eu fui procurar a minha. No berco velho. Embaixo da cama. Na gaveta das fotos
NL = dict(N, testa=lambda cr, t: lanterna73(cr, t))
ESC = cen(quartinho73, "#2E2244", .8)


@pl(29.510, "fita_adesiva:-31@29.55~0.2", "ov_interruptor:-23@29.91", "ov_liga:-31@29.93~0.3", cortes=[(29.91, (540, 860, 1.22))])
def lanterna_():                                                                # o Nino ajeita a lanterna na testa e acende
    n = V(dict(N, testa=lambda cr, t: lanterna73(cr, t, 0 if t < T(29.91) else 1)), 540, 1900, 2.2, lambda t: P(**(dict(be=150, bd=150, ae=-64, ad=-64) if t < T(29.97) else dict(CINTURA)), expr="serio") if t < T(29.97) else dict(CINTURA, expr="bravo", olhar=(0, -.1)), sem=2.0, anda=False, idle=.4)
    def f(cr, t, d):
        fininho(n, .55)(cr, t, d); x, y = n.cabeca(t, d)[:2]
        if t > T(29.91): k = .8 + .2 * sen(t * 50) * (t < T(30.05)); [poly(cr, [(x, y - 290), (x + 1600 * math.cos(a), y - 290 + 1600 * sen(a)), (x + 1600 * math.cos(a + .16), y - 290 + 1600 * sen(a + .16))], (1, .96, .72), stroke=False, alfa=.22 * k) for a in [i * .449 + t * .5 for i in range(14)]]; brilho73(cr, x, y - 290, 520, .85 * k)
    return plano(ESC, [f, lambda cr, t, d: escuro73(cr, 540, 760, 900 if t > T(29.91) else 760, .30 if t > T(29.91) else .62)], cam=C0, livre=True)


@pl(30.336, "passos:-29@30.36~0.5", "noite_grilos:-35@30.35~0.7")
def quartinho_():                                                               # entra no quartinho dos fundos, a luz varre as caixas
    n = V(NL, lambda t, d: 470 + 110 * k01(t, 30.336, 30.98), 1830, 1.50, lambda t: P(be=30, bd=40, ae=20, ad=20, cab=-9 + 18 * ek(t, 30.50, 30.80)), costas=True, sem=2.0, cad=2.6)
    def fx(cr, t, d): x, y = n.cabeca(t, d)[:2]; rrect(cr, x - 186, y - 222, 372, 46, 14, hexc("#E2553F"), lw=10)
    return plano(ESC, [n, fx, lambda cr, t, d: escuro73(cr, 60 + 900 * ek(t, 30.41, 30.89), 1120 + 60 * sen(t * 5), 470, .74)], cam=(540, 1010, 1.06), livre=True)


@pl(30.953, "whoosh:-29@31.02~0.2", "whoosh:-29@31.36~0.2", "racao:-30@30.98~0.9", cortes=[(31.37, (540, 1060, 1.40))])
def berco_():                                                                   # mergulha no berco velho e vai jogando tudo pra fora
    n = V(NL, 540, 1650, 1.36, lambda t: P(be=70 + 50 * sen(t * 19), bd=70 - 50 * sen(t * 19), ae=30, ad=30, expr="bravo", olhar=(.6 * sen(t * 9.5), .9), cab=8 * sen(t * 19), agacha=26 + 22 * sen(t * 19)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        berco73(cr, 540, 1740, 1.28, "#D9CDB8", True, False); n.desenhar(cr, t, d); berco73(cr, 540, 1740, 1.28, "#D9CDB8", True)
        for i, (q, l, a) in enumerate(((lambda x, y, r: ursinho73(cr, x, y, .62), -1, 30.98), (lambda x, y, r: chupeta73(cr, x, y, 1.25, r), 1, 31.08), (lambda x, y, r: meia73(cr, x, y, 1.1, r), -1, 31.26), (lambda x, y, r: mamadeira73(cr, x, y, 1.25, r), 1, 31.42), (lambda x, y, r: meia73(cr, x, y, 1.1, r, "#4FA3E3"), 1, 31.58), (lambda x, y, r: chupeta73(cr, x, y, 1.2, r), -1, 31.68))):
            u = (t - T(a)) * 1.7
            if 0 < u < 1.4: q(540 + l * (120 + 560 * u), 1130 - 1150 * u + 1350 * u * u, l * 5 * u)
        x, y = n.cabeca(t, d)[:2]; brilho73(cr, x, y - 180, 300, .75)
    return plano(ESC, [f, lambda cr, t, d: escuro73(cr, 540, 1000, 980, .46)], cam=(540, 1100, 1.0), livre=True)


@pl(31.980, "saco_arrasta:-31@32.00~0.4", "pop:-28@32.37", "boing:-31@32.67~0.2", cortes=[(32.51, (700, 1150, 1.55))])
def cama_():                                                                    # la embaixo da cama: a cara dele de ponta-cabeca, e duas bolas de poeira assustadas com a luz
    n = V(NL, 420, lambda t, d: 60 + 160 * ek(t, 32.03, 32.23), 1.62, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.7 * k01(t, 32.23, 32.42), -.6)), inclina=180, sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        cen(lambda cr, t, d: embaixo73(cr, t, d, lambda cr, t, d: n.desenhar(cr, t, d)), "#3A2A4E", .9)(cr, t, d); q = 60 * ek(t, 32.63, 32.76); poeirinha73(cr, 700 + q, 1290 - 60 * abs(sen(k01(t, 32.63, 32.76) * 3.14)), 1.25, t, 0); poeirinha73(cr, 930 + q, 1300 - 60 * abs(sen(k01(t, 32.67, 32.80) * 3.14)), 1.0, t, 2); meia73(cr, 170, 1330, .9, 1.2, "#7DBB6A")
    return plano(None, [f, lambda cr, t, d: escuro73(cr, 420 + 330 * ek(t, 32.23, 32.48), 900 + 330 * ek(t, 32.23, 32.48), 640, .56)], cam=(540, 1000, 1.06), livre=True)


@pl(33.138, "gaveta_fecha:-26@33.21", "papel_amassa:-29@33.56~0.4", "pagina:-26@33.84", cortes=[(33.82, (540, 920, 1.16))])
def gaveta_():                                                                  # abre a gaveta das fotos e pesca uma: atras esta escrito DIA 1
    def f(cr, t, d):
        k = .16 + .84 * ek(t, 33.19, 33.49); gaveta73(cr, t, d, k); y = 330 + 1250 * k; u = pop_(t, 33.80)
        if t < T(33.82): [braco_entra(cr, 540 + l * 260, 2350, 540 + l * 92, y + 74, N["camisa"], N["pele"], 116, .4) for l in (-1, 1)]
        else: x, Y = 540, 1240 - 380 * u; braco_entra(cr, 900, 2100, x + 260, Y + 330, N["camisa"], N["pele"], 130, .5); verso_foto73(cr, x, Y, 700, 800, -.10 + .05 * sen(t * 8), "DIA 1"); circ(cr, x + 262, Y + 320, 62, N["pele"], lw=11)
    return plano(None, [f, lambda cr, t, d: escuro73(cr, 540, 860, 1050, .40)], cam=C0, livre=True)


# ==================================================================== 9. E na foto do dia em que eu nasci, ela tava la. No meu pescoco
_M1 = V(MAE, 430, 1610, 1.35, lambda t: P(**dict(_maos(MAE, 1.35, 116, -316), expr="feliz", olhar=(0, .8), cab=4 * sen(t * 3))), sem=1.0, anda=False, sombra=False)
_M2 = V(MAE, 430, 1610, 1.35, lambda t: P(**dict(_maos(MAE, 1.35, 116, -316), bd=62, ad=-34, expr="neutro", olhar=(-1.0, -.5), cab=-6)), sem=1.0, anda=False, sombra=False)
_P1 = V(PAI, 868, 1600, 1.30, lambda t: P(**dict(MAOS_ROSTO, expr="choro", cab=6 * sen(t * 15))), sem=2.0, anda=False, sombra=False)
_P2 = V(PAI, 868, 1620, 1.30, P(be=8, bd=8, expr="sono", cab=14, curva=6), sem=2.0, anda=False, sombra=False)


def cena_foto(cr, t, dia=1, brilha=0.0):
    """o que esta na foto. dia 1: a etiqueta esta no pescoco do bebe. dia 2: sumiu, o pai dorme, a mae olha pro lado com um papelzinho no punho."""
    cen(quarto_mat73, LN, .8)(cr, t, 1.0); (_P1 if dia == 1 else _P2).desenhar(cr, t, 1.0); cama_mat73(cr, 400, 1720, 1.06); m = _M1 if dia == 1 else _M2; m.desenhar(cr, t, 1.0); L = MAE["pele"]
    colcha73(cr, 400, 1800, 1.04); a, b = mao(cr, -1); q = mao(cr, 1); bebe73(cr, 410, 1128, .92, t, "riso" if dia == 1 else "surpreso", cachos=True, olhar=(0, 0)); circ(cr, a, b, 40, L, lw=9); dia == 1 and circ(cr, q[0], q[1], 40, L, lw=9)
    if dia == 1: [linha(cr, [(353, 1212), (410, 1254), (467, 1212)], c, lw) for c, lw in ((B.LINHA, 14), (hexc(CORDAO), 6))]; tag73(cr, 410, 1250, "QUALQUER", .78, .04 * sen(t * 7), verso=True)
    else: etiq_amassada73(cr, q[0] + 4, q[1] - 44, .60, 0); circ(cr, q[0], q[1] + 6, 40, L, lw=9); [linha(cr, [(q[0] + e, q[1] - 10), (q[0] + e, q[1] + 24)], esc(L, .35), 6) for e in (-14, 4, 20)]


def foto_mao(cr, t, dia, x=540, y=850, rot=-.03, s=1.0, dedos=True):
    """a foto grande, com os dois polegares do Nino segurando."""
    dedos and [braco_entra(cr, x + l * 640, 2150, x + l * 470 * s, y + 380 * s, N["camisa"], N["pele"], 124, .5) for l in (-1, 1)]; polaroid73(cr, x, y, 820, 900, rot, lambda cr, _t: cena_foto(cr, .8, dia), t, f"DIA {dia}", s); dedos and [circ(cr, x + l * 452 * s, y + 372 * s, 58, N["pele"], lw=11) for l in (-1, 1)]


@pl(34.460, "pagina:-27@34.49", "brilho:-29@34.72~0.4", cortes=[(35.07, (500, 930, 1.34))])
def foto_():                                                                    # a foto do dia 1: mae, pai e ele
    return plano(ESC, [lambda cr, t, d: escuro73(cr, 540, 860, 1100, .40), lambda cr, t, d: (brilho73(cr, 540, 860, 900, .42), foto_mao(cr, t, 1, 540, 850 + 500 * (1 - pop_(t, 34.47)), -.03 + .02 * sen(t * 5)))], cam=(540, 1014, 1.06), livre=True)


@pl(35.360, "camera:-23@35.43", "choro_bebe:-30@35.68~0.3")
def dentro_foto_():                                                             # dentro da foto: a hora do clique
    return plano(None, [lambda cr, t, d: (cena_foto(cr, t, 1), (cr.set_source_rgba(1, 1, 1, .95 * math.exp(-max(0, t - T(35.43)) * 9)), cr.paint()) if t > T(35.42) else None)], cam=(540, 1020, 1.06), livre=True)


def _lupa_foto(cr, t, dia, x, y, r=250, z=2.0, foco=None, extra=None):
    cr.save(); foto_mao(cr, t, dia); cr.restore(); lupa73(cr, x, y, r, z, lambda cr: (polaroid73(cr, 540, 850, 820, 900, -.03, lambda cr, _t: cena_foto(cr, .8, dia), t, None), extra(cr) if extra else None), foco, 1.0)


@pl(35.992, "whoosh:-30@36.02~0.2", "brilho:-26@36.43~0.4", cortes=[(36.37, (480, 1000, 1.55))])
def lupa_():                                                                    # na lupa: a etiqueta no pescoco do bebe. so que o brilho da foto tampa o que esta escrito
    def f(cr, t, d):
        u = ek(t, 36.01, 36.25); x, y = 900 - 430 * u, 420 + 640 * u; _lupa_foto(cr, t, 1, x, y); k = pop_(t, 36.40)
        if k > .05: cr.save(); cr.new_path(); cr.arc(x, y, 236, 0, 6.3); cr.clip(); poly(cr, [(x - 330, y + 170), (x + 190, y - 130), (x + 330, y - 40), (x - 190, y + 270)], (1, 1, 1), stroke=False, alfa=.86 * min(1, k)); cr.restore(); brilho4(cr, x - 10, y + 40, 190 * k, rot=.3 * sen(t * 5))
    return plano(ESC, [lambda cr, t, d: escuro73(cr, 540, 860, 1100, .40), f], cam=(540, 1014, 1.06), livre=True)


@pl(36.783, "plic:-27@36.94", "ov_batida:-27@37.07", cortes=[(37.06, (540, 1190, 1.60)), (37.48, (560, 1120, 2.10))])
def meu_pescoco_():                                                             # o Nino leva a mao no proprio pescoco: nada
    n = V(dict(com_tag(N, "NADA", s=.82, fantasma=True, k=lambda t: 1 if t > T(36.96) and (int((t - T(36.96)) * 8) % 3 or t > T(37.41)) else 0), testa=lambda cr, t: lanterna73(cr, t)), 540, 1780, 1.72, lambda t: P(be=8, bd=30 * ek(t, 36.83, 36.96), ad=-128 * ek(t, 36.83, 36.96), frente=(False, True), expr="surpreso" if t < T(37.35) else "triste", olhar=(0, .9)), sem=2.0, anda=False, idle=.4)
    def f(cr, t, d): n.desenhar(cr, t, d); x, y = n.cabeca(t, d)[:2]; brilho73(cr, x, y - 225, 330, .7); X_, Y_ = mao(cr, -1); polaroid73(cr, X_ - 70, Y_ - 20, 820, 900, -.16, lambda cr, _t: cena_foto(cr, .8, 1), t, None, .22); circ(cr, X_, Y_, 46, N["pele"], lw=9)
    return plano(ESC, [f, lambda cr, t, d: escuro73(cr, 540, 1100, 1000, .36)], cam=(540, 1050, 1.0), livre=True)


# ==================================================================== 10. Na foto seguinte, sumiu. E a minha mae tava com um papelzinho amassado na mao
@pl(37.930, "pagina:-25@38.11", cortes=[(38.57, (500, 930, 1.34))])
def seguinte_():                                                                # a foto do dia 2 entra por cima
    return plano(ESC, [lambda cr, t, d: escuro73(cr, 540, 860, 1100, .40), lambda cr, t, d: (brilho73(cr, 540, 860, 900, .42), foto_mao(cr, t, 1, 540, 850, -.03), foto_mao(cr, t, 2, 540 + 1200 * (1 - ek(t, 38.08, 38.26)), 850, -.03 + .30 * (1 - ek(t, 38.08, 38.29)), dedos=t > T(38.24)), t > T(38.59) and _lupa_foto(cr, t, 2, 1130 - 660 * ek(t, 38.59, 38.93), 1240 - 180 * ek(t, 38.59, 38.93)))], cam=(540, 1014, 1.06), livre=True)


@pl(38.952, "puf_penas:-26@39.05~0.3", "pop:-25@39.05")
def sumiu_():                                                                   # na lupa: o pescoco do bebe sem nada, so o tracejado que faz puf
    def f(cr, t, d):
        x, y = 470, 1060; u = t - T(39.05); _lupa_foto(cr, t, 2, x, y, extra=lambda cr: u < .30 and tag73(cr, 445, 1074, "NADA", .62 * (1 + .5 * max(0, u)), 0, fantasma=True)); cr.save(); cr.new_path(); cr.arc(x, y, 236, 0, 6.3); cr.clip(); u > 0 and fumaca(x, y + 60, T(39.05), .45, 150, "#FFFFFF", 9, 40)(cr, t, d); cr.restore()
    return plano(ESC, [lambda cr, t, d: escuro73(cr, 540, 860, 1100, .40), f], cam=(500, 1060, 1.20), livre=True)


@pl(39.716, "assobio_mao:-31@39.92~0.7", "whoosh:-31@39.73~0.2", cortes=[(40.16, (480, 760, 1.62))])
def mae_lado_():                                                                # sobe a lupa: a mae disfarca, olhando pro lado e assobiando
    def f(cr, t, d): u = ek(t, 39.73, 39.90); x, y = 470, 1060 - 350 * u; _lupa_foto(cr, t, 2, x, y, 290, 2.1); t > T(39.89) and notas(x + 210, y - 190, 4, "#FFE58A", 260, 300)(cr, t, d)
    return plano(ESC, [lambda cr, t, d: escuro73(cr, 540, 860, 1100, .40), f], cam=(520, 858, 1.10), livre=True)


@pl(40.542, "papel_amassa:-25@40.60~0.5", "ov_batida:-26@41.07", "boing:-30@41.65~0.25", cortes=[(41.62, (540, 960, 1.0))])
def papelzinho_():                                                              # desce a lupa ate o punho: um papelzinho amassado com o cordao vermelho. o olho do Nino atras da lente
    n = V(NL, 540, 1900, 2.2, P(be=8, bd=8, expr="surpreso", olhar=(0, .1)), sem=2.0, anda=False, idle=.3)
    def f(cr, t, d):
        if t < T(41.07): escuro73(cr, 540, 860, 1100, .40); u = ek(t, 40.55, 40.79); _lupa_foto(cr, t, 2, 470 + 190 * u, 710 + 300 * u, 270, 2.4); return
        if t < T(41.62): cen(quarto_mat73, LN, .5)(cr, t, d); z = bate_(t, 41.07, .16, 14); cr.save(); cr.translate(540, 760); cr.scale(z, z); etiq_amassada73(cr, -20, 330, 2.0, 0, rot=.05 * sen(t * 13)); [linha(cr, p, c, lw) for p in ([(80, 380), (150, 500 + 8 * sen(t * 15)), (110, 600)], [(-120, 400), (-190, 520), (-150, 620 + 8 * sen(t * 13))]) for c, lw in ((B.LINHA, 30), (hexc(CORDAO), 14))]; maozona(cr, 0, 60, 1.62, .06 * sen(t * 11), MAE["pele"], MAE["camisa"], (.10, .10, .10, .10), .25, 1, 900, .0, hexc("#E85F8E")); cr.restore(); return
        fininho(n, .55)(cr, t, d); x, y = n.cabeca(t, d)[:2]; lupa73(cr, x - 110, y + 10, 270, 2.0 + .10 * bate_(t, 41.64, 1, 9), lambda cr: (cr.set_source_rgb(*N["pele"]), cr.paint(), fininho(n, .55)(cr, t, d)), (x - 104, y - 10), 1.0, clareia=.04)
    return plano(ESC, [f], cam=lambda t, d: (540, 1014, 1.06) if t < T(41.07) - 1e-3 else C0, livre=True)


# ==================================================================== 11. Eu perguntei. Ela ficou vermelha, e abriu a bolsa
SALA = cen(sala73, LN, .74)


@pl(42.200, "passos:-29@42.23~0.25", "vaso:-30@42.71~0.3", cortes=[(42.67, (380, 960, 1.62))])
def perguntei_():                                                               # o Nino mostra a foto; a mae para com a xicara no meio do caminho
    m = V(MAE, 360, 1680, 1.24, lambda t: P(be=10, bd=30, ad=-130 + 20 * ek(t, 42.65, 42.80), frente=(False, True), expr="feliz" if t < T(42.65) else "surpreso", olhar=(.1, 0) if t < T(42.48) else (.8, .5)), sem=1.0, anda=False); n = V(N, lambda t, d: 1000 - 160 * ek(t, 42.199, 42.38), 1690, 1.22, lambda t: P(**dict(_maos(N, 1.22, 74, -560 + 20 * sen(t * 9)), expr="serio", olhar=(-.8, -.5))), vira=-1, sem=2.0, cad=2.2)
    def f(cr, t, d):
        m.desenhar(cr, t, d); x, y = mao(cr, 1); r = .5 * ek(t, 42.67, 42.80); xicara73(cr, x + 26, y - 26, 1.0, r); circ(cr, x, y, 32, MAE["pele"], lw=9); t > T(42.71) and [ellipse(cr, x + 70 + 4 * i, y + 20 + (620 * ((t * 2.4 + i * .33) % 1) ** 2), 11, 17, hexc("#7A4A2C"), lw=6) for i in range(3)]
        n.desenhar(cr, t, d); a, b = n.pos(t, d)[:2]; polaroid73(cr, a, b - 690, 820, 900, .05 * sen(t * 7), lambda cr, _t: cena_foto(cr, .8, 2), t, None, .27); [circ(cr, a + q * 88, b - 590, 32, N["pele"], lw=9) for q in (-1, 1)]
    return plano(SALA, [f], cam=(560, 1110, 1.06), livre=True)


@pl(43.169, "ov_sopro:-30@43.27~0.3", "vento:-27@43.57~0.5", "apito_juiz:-31@43.59~0.4", cortes=[(43.54, (540, 900, 1.16))])
def vermelha_():                                                                # o vermelho sobe do pescoco ate o coque, e sai fumaca pelas orelhas
    def f(cr, t, d):
        k = ek(t, 43.28, 43.57); L = dict(MAE, pele=mix(MAE["pele"], hexc("#E8382E"), .82 * k)); a = V(L, 540, 2300, 2.55, lambda t: P(be=8, bd=8, expr="surpreso" if t < T(43.33) else "vergonha", olhar=(.8 if int(t * 3) % 2 else -.8, .2), cab=5 * sen(t * 30) * (t > T(43.55))), sem=1.0, anda=False, idle=.5); fininho(a, .5)(cr, t, d); x, y = a.cabeca(t, d)[:2]
        if t > T(43.55): [vapor(x + l * 380, y - 40, T(43.55), 4, 120, 420, 34)(cr, t, d) for l in (-1, 1)]; [fumaca(x + l * 350, y + 10, T(43.55), .4, 120, "#FFFFFF", 7, 60)(cr, t, d) for l in (-1, 1)]; gotas(x, y - 300, T(43.64), 7, 560, .6, sai=.2)(cr, t, d)
    return plano(troca_((0, SALA), (43.54, raios("#F7B24A", "#F9C56E", 540, 800))), [f], cam=C0, livre=True)


@pl(44.242, "gaveta_fecha:-29@44.27~0.2", "fita_adesiva:-25@44.41~0.35", "magia_sobe:-30@44.62~0.5", cortes=[(44.62, (560, 860, 1.40))])
def bolsa_():                                                                   # a bolsa em cima da mesa; o ziper corre e sai luz de dentro
    n = V(N, 150, 1690, 1.40, lambda t: P(be=20, bd=60, ad=40, expr="surpreso", olhar=(.9, .1), cab=5), sem=2.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); a = ek(t, 44.39, 44.63); rrect(cr, -60, 1330, 1300, 70, 14, hexc("#B9774A"), lw=12); [rrect(cr, q, 1400, 54, 620, 6, hexc("#9A5F3E"), lw=11) for q in (330, 960)]; bolsa73(cr, 640, 1330, 1.36, a, t=t, luz=ek(t, 44.60, 44.70)); zx = 640 - 1.36 * 236 + 1.36 * 472 * min(1, a * 1.02); zy = 1330 - 1.36 * 424 + 1.36 * 60 * a * (1 - ((zx - 640) / 330) ** 2)
        braco_entra(cr, 1300, 480, zx + 20, zy - 6, MAE["camisa"], MAE["pele"], 110, .4); t > T(44.62) and brilho73(cr, 640, 780, 420, .55 * ek(t, 44.60, 44.79))
    return plano(SALA, [f], cam=(560, 1010, 1.04), livre=True)


# ==================================================================== 12. La no fundo, guardada faz onze anos, tava a minha etiqueta
def cai_papel(ini, y=1190): return papelada(540, y, T(ini), 22, 900, ("#FFFDF4", "#F4F1E4", "#FFE9A8"), 34)


@pl(45.200, "saco_arrasta:-31@45.25~0.6", "chaves:-29@45.69~0.4", cortes=[(45.77, (540, 990, 1.62))])
def desce_():                                                                   # a bolsa e tao funda que ele desce de corda
    n = V(NL, lambda t, d: 540 + 40 * sen(t * 5), lambda t, d: 1080 + 300 * k01(t, 45.204, 46.15), 1.12, lambda t: P(be=96 + 22 * sen(t * 14), bd=96 - 22 * sen(t * 14), ae=24, ad=24, expr="medo", olhar=(.5 * sen(t * 7), .9), cab=6 * sen(t * 5)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        k = 760 * k01(t, 45.16, 46.15); cen(lambda cr, t, d: dentro_bolsa73(cr, t, d, k), "#3A1430", .8)(cr, t, d); batom73(cr, 190, 1500 - k, 1.7, -.3); C9.chave_(cr, 880, 1330 - k, 1.5, 1.3 + .15 * sen(t * 6), "#F7C948"); batom73(cr, 930, 2150 - k, 1.4, .4); C9.chave_(cr, 170, 2240 - k, 1.4, 1.8 + .15 * sen(t * 6), "#C9CED8")
        X_ = n.pos(t, d)[0]; [linha(cr, [(540, -400), (X_, n.pos(t, d)[1] - 262)], c, lw) for c, lw in ((B.LINHA, 26), (hexc("#E0B878"), 13))]; n.desenhar(cr, t, d); Y_ = n.pos(t, d)[1] - 262; [linha(cr, [(X_ - 84, Y_ - 4), (X_, Y_ + 12), (X_ + 84, Y_ - 4)], c, lw) for c, lw in ((B.LINHA, 40), (hexc("#E0B878"), 24))]; circ(cr, X_, Y_ + 12, 25, hexc("#E0B878"), lw=9); x, y = n.cabeca(t, d)[:2]; brilho73(cr, x, y - 145, 420, .7)
    return plano(None, [f], cam=(540, 960, 1.04), livre=True)


@pl(46.144, "papel_amassa:-27@46.19~0.3", "papel_amassa:-26@46.65~0.3", "ov_batida:-25@47.29", "relogio_tique:-31@46.24~1.2")
def camadas_():                                                                 # cada camada de nota fiscal e um ano: 2026, 2021, 2016
    A = ((46.144, "2026", "#F2A0A8", "#D9808C"), (46.57, "2021", "#F7CF6B", "#F2A0A8"), (47.24, "2016", "#7FC4B8", "#F7CF6B"))
    def f(cr, t, d):
        i = 0 if t < T(46.57) else 1 if t < T(47.24) else 2; a, ano, cor, cima = A[i]; u = min(1, (t - T(a)) / .13); cen(lambda cr, t, d: dentro_bolsa73(cr, t, d, 900 + 700 * i), "#3A1430", .8)(cr, t, d)
        i and [poly(cr, [(q, -300), (q + 170, -300), (q + 120, 210 + 60 * abs(sen(q)))], hexc(cima), lw=12) for q in range(-320, 1420, 130) if abs(q + 60 - 540) > 210]
        cen(lambda cr, t, d: camada73(cr, 1190, ano, cor, t), LN, .9)(cr, t, d); n = V(NL, 600, 1250 - 700 * (1 - u) ** 2, 1.10, P(be=140 - 90 * u, bd=140 - 90 * u, ae=20, ad=20, expr="medo" if u < 1 else "surpreso", olhar=(-.5, .8), agacha=40 * math.exp(-max(0, t - T(a) - .13) * 12) * (u >= 1)), sem=2.0, anda=False, sombra=False); n.desenhar(cr, t, d); cai_papel(a + .12, 1200)(cr, t, d); x, y = n.cabeca(t, d)[:2]; brilho73(cr, x, y - 143, 380, .6)
        cr.save(); z = bate_(t, a + .12, .35, 14); cr.translate(210, 1290); cr.scale(z, z); rrect(cr, -170, -76, 340, 152, 20, hexc("#3A1F3E"), lw=12); texto(cr, ano, 0, 44, 122, hexc("#FFE58A")); cr.restore()
    return plano(None, [f], cam=(540, 1010, 1.08), livre=True)


@pl(47.772, "brilho:-27@47.81~0.4", "coro_anjo:-33@47.84~0.9", "papel_amassa:-25@48.32~0.4", cortes=[(48.26, (540, 960, 1.0))])
def achou_():                                                                   # la no fundo, a bolinha de papel; ele desamassa
    n = V(NL, 540, 1500, 1.36, lambda t: P(**dict(_maos(N, 1.36, 96, -230), expr="surpreso", olhar=(0, .9), agacha=96)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(48.26): cen(lambda cr, t, d: (dentro_bolsa73(cr, t, d, 2300), camada73(cr, 1225, "2016", "#7FC4B8", t)), "#3A1430", .8)(cr, t, d); n.desenhar(cr, t, d); brilho73(cr, 540, 1250, 460, .75); etiq_amassada73(cr, 540, 1240, 1.0, 0, rot=.05 * sen(t * 9)); [circ(cr, 540 + q * 110, 1280, 38, N["pele"], lw=9) for q in (-1, 1)]; pisca([(390, 1130), (700, 1110), (560, 1060)], 0, .4, 40)(cr, t, d); return
        raios("#5A2445", "#7A3560", 540, 800, .3)(cr, t, d); u = ek(t, 48.32, 48.72); brilho73(cr, 540, 820, 700, .5); etiq_amassada73(cr, 540, 760, 1.55, 0 if u < .08 else .55 + .45 * u, "TEIMOSO|IGUAL AO PAI", 0, t, True, True, 568); W = 150 + 240 * u; [(braco_entra(cr, 540 + l * 700, 2050, 540 + l * W, 990, N["camisa"], N["pele"], 128, .5), circ(cr, 540 + l * W, 960, 52, N["pele"], lw=11)) for l in (-1, 1)]
    return plano(None, [f], cam=(540, 1000, 1.10), livre=True)


# ==================================================================== 13. "Teimoso igual ao pai."
@pl(49.060, "carimbo:-22@49.11", "carimbo:-22@49.74")
def teimoso_():                                                                 # TEIMOSO (bate) IGUAL AO PAI (bate)
    def f(cr, t, d):
        raios("#5A2445", "#7A3560", 540, 800, .3)(cr, t, d); brilho73(cr, 540, 820, 700, .5); z = bate_(t, 49.11, .22, 14) * (bate_(t, 49.74, .16, 14) if t > T(49.74) else 1); cr.save(); cr.translate(540, 700); cr.scale(1.50 * z, 1.50 * z); [linha(cr, p, c, lw) for p in ([(-14, -26), (-70, -110), (-40, -170)], [(14, -26), (64, -96), (110, -84)]) for c, lw in ((B.LINHA, 15), (hexc(CORDAO), 7))]
        tag73(cr, 0, 0, " | ", 1.0, 0, "#F2D592", w=650); cv = esc(hexc("#F2D592"), .20); [linha(cr, p, cv, 6) for p in ([(-300, 66), (-240, 40), (-200, -6)], [(300, 50), (236, 74), (190, 20), (206, -8)], [(-150, 184), (-120, 168)], [(120, 184), (150, 164)])]
        texto(cr, "TEIMOSO", 0, 102, 96, hexc("#3A2A3A")) if t > T(49.10) else None; t > T(49.73) and texto(cr, "IGUAL AO PAI", 0, 166, 64, hexc("#C0432F")); cr.restore(); [circ(cr, 540 + l * 440, 1000, 58, N["pele"], lw=11) for l in (-1, 1)]
    return plano(None, [f], cam=(540, 1000, 1.06), livre=True)


@pl(49.982, "ov_batida:-27@50.03", "saco_arrasta:-28@50.13~0.5")
def puxe_():                                                                    # o Nino e o pai empurrando de costas, iguaizinhos, a porta em que esta escrito PUXE
    k = dict(anda=False); q = lambda t: 10 * abs(sen((t - T(49.982)) * 14)); a = V(com_tag(PAI, "TEIMOSO", s=.58), 330, 1650, 1.14, lambda t: P(**dict(CRUZA, expr="bravo", corar=.9, agacha=34 + q(t), olhar=(.3, -.1), cab=3 * sen(t * 40))), sem=1.0, pernas_x=(-30, 30), **k); b = V(N, 760, 1650, 1.24, lambda t: P(**dict(CRUZA, expr="bravo", corar=.9, agacha=30 + q(t), olhar=(-.3, -.1), cab=3 * sen(t * 40))), sem=1.0, pernas_x=(-26, 26), **k)
    def f(cr, t, d): a.desenhar(cr, t, d); b.desenhar(cr, t, d); [gotas(x, y, T(50.03), 6, 520, .45, sai=.12)(cr, t, d) for x, y in ((330, 960), (760, 1040))]; [poeira_pe(x, 1660, T(50.08), 6, 1.0)(cr, t, d) for x in (330, 760)]
    return plano(cen(loja_puxe73, LN, .74), [f], cam=(540, 1090, 1.04), livre=True)


# ==================================================================== 14. Ela arrancou no primeiro dia. Falou que quem ia escrever a minha era eu. Com a minha letra
MAT = cen(quarto_mat73, LN, .74)


@pl(50.740, "linha_puxao:-24@50.85~0.3", "rachadura:-25@51.00~0.25", "choro_bebe:-32@51.11~0.3", clima="noite", cortes=[(51.00, (500, 1010, 1.18))])
def arranca_():                                                                 # na maternidade, de noite, a mae puxa a etiqueta e o cordao arrebenta
    k = lambda t: ek(t, 50.78, 50.99); r = lambda t: ek(t, 51.00, 51.09); m = V(MAE, 740, 1680, 1.56, lambda t: P(**dict(zip(("be", "ae"), alcance(MAE, 1.56, -270 + 90 * k(t) + 50 * r(t), -600 - 30 * k(t) - 150 * r(t), -1, 1))), bd=20, expr="bravo", olhar=(-.8, .5), cab=-6), sem=1.0, anda=False)
    def f(cr, t, d):
        bercinho_x = 228; cama_mat73(cr, bercinho_x, 1700, .95); colcha73(cr, bercinho_x, 1760, .92); bebe73(cr, bercinho_x, 1100 + 10 * k(t) * (t < T(51.00)), 1.12, t, "surpreso" if t < T(51.11) else "riso", cachos=True, bracos=True, olhar=(.8, .2)); m.desenhar(cr, t, d); a, b = mao(cr, -1); sol = t > T(51.00)
        ps = [(bercinho_x - 70, 1202), (a - 6, b + 6), (bercinho_x + 70, 1202)] if not sol else [(a - 60 - 40 * sen(t * 30), b + 90), (a - 6, b + 6), (a + 50, b + 110 + 20 * sen(t * 34))]; [linha(cr, ps, c, lw) for c, lw in ((B.LINHA, 19), (hexc(CORDAO), 9))]; cr.save(); cr.translate(a, b); cr.rotate(.30 * sen(t * 17)); tag73(cr, 0, 10, "QUALQUER", .58, 0, "#F2D592", verso=True); cr.restore(); circ(cr, a, b, 44, MAE["pele"], lw=9); sol and (estouro(bercinho_x + 90, 1190, T(51.00), .35, 220, ("#FFFFFF", "#FFE58A", "#E2553F"), 10)(cr, t, d), riscos(a, b, T(51.00), .25, 10, 90, 190, (1, 1, .8), 14)(cr, t, d))
    return plano(MAT, [f], cam=(540, 1060, 1.02), livre=True)


@pl(51.366, "ronco:-29@51.38~0.8", "papel_amassa:-27@51.45~0.35", "gaveta_fecha:-30@51.73~0.2", clima="noite", cortes=[(51.80, (420, 940, 1.72))])
def esconde_():                                                                 # soca na bolsa enquanto o pai ronca, e faz psiu
    p = V(PAI, 846, 1700, 1.20, lambda t: P(be=20, bd=20, expr="sono", cab=16 + 3 * sen(t * 6), agacha=76), sem=2.0, anda=False); m = V(MAE, 400, 1660, 1.34, lambda t: P(be=10, bd=30, ad=-60 - 30 * ek(t, 51.43, 51.71), frente=(False, True), expr="vergonha", olhar=(.9, .1)) if t < T(51.80) else P(be=10, **dict(zip(("bd", "ad"), alcance(MAE, 1.34, 34, -640, 1, 1))), frente=(False, True), dedo=(False, True), expr="serio", olhar=(0, 0), cab=0), sem=1.0, anda=False)
    def f(cr, t, d):
        poltroninha73(cr, 846, 1710, 1.20); p.desenhar(cr, t, d); k = pop_(t, 51.43); [texto(cr, "Z", 960 + 50 * u, 860 - 200 * u, 60 + 60 * u, (1, 1, 1)) for i in range(3) for u in [(t * 1.1 + i / 3) % 1]]; m.desenhar(cr, t, d); u = ek(t, 51.43, 51.68); etiq_amassada73(cr, 470 + 30 * u, 1130 + 150 * u, .74 * (1 - .35 * u), 0, rot=3 * u) if t < T(51.70) else None; bolsa73(cr, 480, 1560 if t < T(51.80) else 1790, .86, 1 - ek(t, 51.68, 51.79), t=t)
    return plano(MAT, [f], cam=(560, 1090, 1.04), livre=True)


@pl(52.340, "passos:-33@52.37~0.2", "brilho:-31@52.64~0.4", cortes=[(52.73, (560, 1080, 1.56))])
def falou_():                                                                   # hoje, ela se ajoelha na altura dele, com as maos nos ombros
    m = V(MAE, 330, 1700, 1.36, lambda t: P(**dict(zip(("bd", "ad"), alcance(MAE, 1.36, 236, -330, 1, 1, agacha=136))), be=26, expr="feliz", olhar=(.9, 0), agacha=136, cab=4 + 3 * sen(t * 6)), sem=1.0, anda=False); n = V(N, 760, 1690, 1.36, lambda t: P(be=14, bd=14, expr="surpreso", olhar=(-.9, 0), cab=-4 + 6 * ek(t, 52.83, 52.97)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): n.desenhar(cr, t, d); m.desenhar(cr, t, d); a, b = mao(cr, 1); circ(cr, a, b, 40, MAE["pele"], lw=9)
    return plano(SALA, [f], cam=(560, 1140, 1.12), livre=True)


@pl(53.040, "pagina:-28@53.06", "risco_caneta:-30@53.55~0.2", "plic:-28@53.91", cortes=[(53.41, (580, 860, 1.28)), (53.91, (540, 960, 1.0))])
def branca_():                                                                  # uma etiqueta em branco e um lapis; o Nino pensa com a lingua de fora
    n = V(N, 540, 1900, 2.2, lambda t: P(be=20, bd=62, ad=-118, frente=(False, True), expr="serio", olhar=(.3 * sen(t * 7), .9), cab=8 * sen(t * 5)), sem=2.0, anda=False, idle=.4)
    def f(cr, t, d):
        if t < T(53.91): chapado("#C98A4E", "#B9774A")(cr, t, d); [linha(cr, [(-60, q), (1140, q + 20)], hexc("#AE6E40"), 8) for q in range(120, 1920, 210)]; u = ek(t, 53.05, 53.25); y = 700 + 900 * (1 - u); [linha(cr, [(540 + l * 40, y - 30), (540 + l * 260, y - 330)], c, lw) for l in (-1, 1) for c, lw in ((B.LINHA, 24), (hexc(CORDAO), 11))]; tag73(cr, 540, y, " | ", 1.6, .03 * sen(t * 6), w=560); t < T(53.48) and (braco_entra(cr, 160, 2050, 270, y + 290, MAE["camisa"], MAE["pele"], 140, .5), circ(cr, 270, y + 270, 58, MAE["pele"], lw=11)); q = ek(t, 53.47, 53.71); X_ = 860 - 180 * q; q > 0 and (braco_entra(cr, 1180, 2050, X_ + 90, 1210 - 260 * q, N["camisa"], N["pele"], 128, .5), lapis73(cr, X_ - 10, 1080 - 260 * q, 1.35, .5), circ(cr, X_ + 92, 1200 - 260 * q - 60, 56, N["pele"], lw=11)); return
        SALA(cr, t, d); fininho(n, .55)(cr, t, d); x, y = n.cabeca(t, d)[:2]; ellipse(cr, x + 62, y + 172 + 8 * sen(t * 16), 32, 44, hexc("#F07E92"), lw=11); a, b = mao(cr, 1); lapis73(cr, a - 40, b + 130, 1.0, .30 + .10 * sen(t * 22)); circ(cr, a, b, 58, N["pele"], lw=11); [texto(cr, "?", 540 + l * 390, 560 + 30 * sen(t * 6 + l), 170, hexc("#FFFFFF")) for l in (-1, 1)]
    return plano(None, [f], cam=C0, livre=True)


@pl(54.580, "risco_caneta:-22@54.62~0.85", "brilho:-28@55.33~0.4", cortes=[(54.94, (528, 870, 1.22)), (55.28, None)])
def letra_():                                                                   # e escreve, torto: AINDA NAO SEI
    def f(cr, t, d):
        chapado("#C98A4E", "#B9774A")(cr, t, d); [linha(cr, [(-60, q), (1140, q + 20)], hexc("#AE6E40"), 8) for q in range(120, 1920, 210)]; [linha(cr, [(540 + l * 40, 570), (540 + l * 260, 270)], c, lw) for l in (-1, 1) for c, lw in ((B.LINHA, 24), (hexc(CORDAO), 11))]; tag73(cr, 540, 600, " | |", 1.72, 0, w=560); k = k01(t, 54.61, 55.26); a, b = letra_crianca73(cr, "AINDA|NÃO SEI", 540, 745, 150, "#2F5FB8", k)
        w = 14 * sen(t * 46) * (k < 1); a += w + 60 * ek(t, 55.28, 55.41); b += 300 * ek(t, 55.28, 55.41); braco_entra(cr, 1180, 2100, a + 130, b + 190, N["camisa"], N["pele"], 128, .5); lapis73(cr, a, b, 1.35, .5); circ(cr, a + 86, b - 120 + 260, 56, N["pele"], lw=11); k >= 1 and pisca([(200, 640), (880, 700), (520, 1060)], T(55.29), .45, 60)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 15. Ai eu olhei pro pescoco dela. Tambem nao tinha nada
NE = com_tag(N, "AINDA|NÃO SEI", s=.62, tinta="#2F5FB8")


@pl(55.550, "pop:-31@55.87", "ov_corrida:-31@56.17~0.2", cortes=[(56.17, (412, 960, 2.25)), (56.60, (440, 960, 1.55))])
def olhei_():                                                                   # com a etiqueta nova no peito, ele olha pra cima: o pescoco da mae
    m = V(MAE, 400, 1690, 1.42, lambda t: P(be=8, bd=10 + 26 * ek(t, 56.60, 56.76), ad=-134 * ek(t, 56.60, 56.76), frente=(False, True), expr="feliz" if t < T(56.58) else "surpreso", olhar=(.7, .5)), sem=1.0, anda=False); n = V(NE, 810, 1690, 1.26, lambda t: P(be=10, bd=10, expr="riso" if t < T(55.83) else "surpreso", olhar=(0, 0) if t < T(55.83) else (-.8, -.8), cab=0 if t < T(55.83) else -8), sem=2.0, anda=False)
    return plano(SALA, [m, n], cam=(560, 1110, 1.06), livre=True)


@pl(57.112, "plic:-27@57.16", "pop:-25@57.50", "suspiro:-31@57.72~0.3", cortes=[(57.67, (540, 1110, 1.06))])
def nada_():                                                                    # o tracejado no pescoco dela tambem faz puf; os dois dao de ombros igualzinho
    m = V(com_tag(MAE, "NADA", s=.72, fantasma=True, k=lambda t: 0 if t > T(57.50) else 1 if int((t - T(57.13)) * 8) % 3 or t > T(57.36) else 0), 380, 1690, 1.42, lambda t: P(**dict(CINTURA, expr="surpreso", olhar=(0, .9))) if t < T(57.67) else P(**dict(OMBROS, expr="feliz", olhar=(.8, .2), cab=9)), sem=1.0, anda=False)
    n = V(NE, 810, 1690, 1.26, lambda t: P(be=10, bd=10, expr="surpreso", olhar=(-.8, -.5), cab=-6) if t < T(57.67) else P(**dict(OMBROS, expr="feliz", olhar=(-.8, -.4), cab=9)), sem=2.0, anda=False)
    def f(cr, t, d): m.desenhar(cr, t, d); n.desenhar(cr, t, d); t > T(57.50) and fumaca(380, 1130, T(57.50), .4, 130, "#FFFFFF", 8, 40)(cr, t, d)
    return plano(SALA, [f], cam=(440, 1020, 1.60), livre=True)


# ==================================================================== 16. A dela, quem arrancou foi a minha vo
VOJ = dict(VO, cabelo=hexc("#5A3A2C"), oculos=False)
ANT = cen(antiga73, "#6E4A3A", .74)


@pl(58.240, "violao_acorde:-31@58.27~0.8", "choro_bebe:-33@58.53~0.4", clima="sepia", cortes=[(58.75, (540, 1130, 1.42))])
def dela_():                                                                    # antigamente: a vo, moca, com a mae bebe no colo. etiqueta: QUIETINHA
    v = V(VOJ, 520, 1690, 1.50, lambda t: P(**dict(_maos(VOJ, 1.50, 92, -252), expr="serio" if t < T(58.75) else "bravo", olhar=(0, .8), cab=5 * sen(t * 5))), sem=1.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); bebe73(cr, 520, 1110, .96, t, "choro" if t < T(58.75) else "surpreso", "#D9A06E", "#3A2A22", "#F9C4D6", "QUIETINHA", tag_s=.98, olhar=(0, -.8)); [circ(cr, 520 + q * 92, 1438, 44, VOJ["pele"], lw=9) for q in (-1, 1)]
    return plano(ANT, [f], cam=(540, 1110, 1.06), livre=True)


@pl(59.047, "linha_puxao:-24@59.08~0.3", "rachadura:-25@59.35~0.25", "whoosh:-27@59.45~0.25", clima="sepia", cortes=[(59.35, (540, 960, 1.0))])
def dente_():                                                                   # arranca no dente e cospe longe
    q = lambda t: sen((t - T(59.047)) * 40) * (t < T(59.35)); v = V(VOJ, 540, 2360, 2.5, lambda t: P(be=8, bd=8, expr="bravo", olhar=(0, .6) if t < T(59.35) else (.7, -.2), cab=(7 * q(t)) if t < T(59.35) else -12 + 20 * ek(t, 59.41, 59.49)), sem=1.0, anda=False, idle=.4)
    def f(cr, t, d):
        fininho(v, .5)(cr, t, d); x, y = v.cabeca(t, d)[:2]; bx, by = x + 6, y + 172; u = max(0, (t - T(59.45)) / .42)
        if t < T(59.35): [linha(cr, [(bx - 30, by), (300 + 20 * q(t), 1700)], c, lw) or linha(cr, [(bx + 30, by), (780 + 20 * q(t), 1700)], c, lw) for c, lw in ((B.LINHA, 28), (hexc(CORDAO), 13))]
        if u < 1: cr.save(); cr.translate(bx + 560 * u, by + 30 - 820 * u + 700 * u * u); cr.rotate(.16 * q(t) + 5 * u); z = 1.25 + 1.0 * u; u <= 0 and [linha(cr, [(l * 24, 0), (l * 90, 150 + 20 * sen(t * 30))], c, lw) for l in (-1, 1) for c, lw in ((B.LINHA, 22), (hexc(CORDAO), 10)) if t >= T(59.35)]; tag73(cr, 0, 0, "QUIETINHA", z, 0, "#F2D592"); cr.restore()
        rrect(cr, bx - 74, by - 34, 148, 40, 14, (1, 1, 1), lw=11) if u <= 0 else None; u <= 0 and [linha(cr, [(bx + e, by - 32), (bx + e, by + 4)], hexc("#C9BBA6"), 6) for e in (-36, 0, 36)]; T(59.35) < t < T(59.54) and riscos(bx, by, T(59.35), .22, 12, 180, 330, (1, 1, .85), 16)(cr, t, d)
    return plano(ANT, [f], cam=(540, 1000, 1.0), livre=True)


@pl(59.826, "plic:-26@59.93")
def vo_pisca_():                                                                # hoje, na mesma sala, de cabelo branco, ela pisca pra gente
    v = V(VO, 500, 1700, 1.72, lambda t: P(**dict(CINTURA, expr="feliz", olhar=(0, 0), cab=8 * ek(t, 59.87, 59.97))), sem=1.0, anda=False)
    def f(cr, t, d):
        v.desenhar(cr, t, d); x, y = v.cabeca(t, d)[:2]
        if t > T(59.92): circ(cr, x + 78, y - 6, 66, VO["pele"], stroke=False); cr.new_path(); cr.arc(x + 78, y + 22, 46, 3.6, 5.82); cr.set_source_rgb(*B.LINHA); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); brilho4(cr, x + 190, y - 90, 80 * pop_(t, 59.92))
    return plano(cen(antiga73, LN, .74), [f], cam=(530, 1040, 1.14), livre=True)


# ==================================================================== 17. Ontem nasceu o meu irmao. A etiqueta dele veio enorme
BEB = cen(quarto_bebe73, LN, .74)
_B = dict(pele="#E3A277", cab="#4B2E22", manta="#FFE08A")


@pl(60.210, "choro_bebe:-28@60.26~0.4", "letra_plin:-31@60.63~0.4", cortes=[(60.70, (540, 1010, 1.24))])
def pov_():                                                                     # do berco, o que o bebe ve: a familia inteira em roda
    g = [(a, V(L, 0, y, s, dict(p, olhar=(0, .9)), sem=i, anda=False, sombra=False)) for i, (a, L, y, s, p) in enumerate(((2.45, PAI, 1172, 1.22, P(be=20, bd=20, expr="riso")), (-2.45, VO, 1166, 1.22, P(be=20, bd=20, expr="feliz")), (.98, NE, 1030, 1.34, P(be=20, bd=120, ad=30, expr="riso")), (-.98, LARA, 1030, 1.34, P(be=120, bd=20, ae=30, expr="riso")), (0, MAE, 1236, 1.34, P(be=30, bd=30, expr="feliz"))))]
    def f(cr, t, d):
        ceu_(cr, "#A9DCCB", "#D8F1E4"); [circ(cr, a, b, 13, hexc("#94CDB9"), stroke=False) for i, a in enumerate(range(-280, 1420, 130)) for b in range(-150 + 60 * (i % 2), 2100, 120)]
        for i, (a, q) in enumerate(g): u = ek(t, 60.219 + i * .05, 60.38 + i * .05); cr.save(); cr.translate(540, 830); cr.rotate(a + .03 * sen(t * 7 + i)); cr.translate(0, 500 * (1 - u)); q.desenhar(cr, t, d); cr.restore()
        cen(lambda cr, t, d: mobile73(cr, 540, 620, .62, t * 2), LN, .9)(cr, t, d)
    return plano(None, [f], cam=(540, 930, 1.0), livre=True)


@pl(61.044, "risadinha:-28@61.11~0.4")
def irmao_():                                                                   # o irmao no berco
    def f(cr, t, d): berco73(cr, 480, 1740, 1.16, frente=False); bebe73(cr, 480, 1110 - 16 * abs(sen(t * 11)), 1.24, t, "riso", tag=None, bracos=True, **_B); [linha(cr, [(402, 1222), (480, 1284), (558, 1222)], c, lw) for c, lw in ((B.LINHA, 19), (hexc(CORDAO), 9))]; berco73(cr, 480, 1740, 1.16); cen(lambda cr, t, d: mobile73(cr, 480, 560, .95, t * 2), LN, .9)(cr, t, d)
    return plano(BEB, [f], cam=(520, 1060, 1.10), livre=True)


ROLO = ("MÉDICO", "CRAQUE", "CANTOR", "JUIZ", "GÊNIO", "RICO", "FELIZ")


@pl(61.660, "fita_adesiva:-26@61.78~0.6", "ov_batida:-27@62.24", "papel_amassa:-28@62.28~0.4", cortes=[(62.18, (540, 1325, 1.36))])
def desenrola_():                                                               # a etiqueta dele cai do berco e desenrola na nossa direcao: medico, craque, cantor, juiz...
    def f(cr, t, d):
        berco73(cr, 540, 1500, 1.0, frente=False); bebe73(cr, 540, 930, 1.22, t, "riso" if t < T(62.18) else "surpreso", tag=None, bracos=True, olhar=(0, .9), **_B); berco73(cr, 540, 1500, 1.0); k = k01(t, 61.70, 62.64); yf = 1030 + 1050 * k; W = lambda y: 118 + max(0, y - 1470) * .42; pts = [(540, y, W(y)) for y in [1030 + (yf - 1030) * i / 12 for i in range(13)]]; [linha(cr, [(464, 1022), (540, 1052), (616, 1022)], c, lw) for c, lw in ((B.LINHA, 17), (hexc(CORDAO), 8))]; fita73(cr, pts)
        y = 1110
        for w in ROLO:
            z = W(y) / 118; tam = 50 * z
            if y + tam * .4 < yf - 30: texto(cr, w, 540, y + tam * .35, tam, hexc("#3A2A3A"))
            y += 80 * z ** 1.2
        rolinho73(cr, 540, yf, W(yf) + 8, 30 + 24 * (1 - k) + 14 * W(yf) / 118, t); circ(cr, 540, 1052, 17, hexc("#FFFDF4"), lw=7)
    return plano(BEB, [f], cam=(540, 1185, 1.10), livre=True)


@pl(62.721, "ov_corrida:-28@62.75~0.4", "passos:-28@62.79~0.5", "vizinhos_oh:-30@62.90~0.4")
def rolo_():                                                                    # e vai pela rua afora, com o Nino correndo atras
    X_ = lambda t: 420 + 620 * k01(t, 62.721, 63.49); n = V(NE, lambda t, d: X_(t) - 330, 1690, 1.10, P(be=70, bd=80, ae=30, ad=30, expr="medo", olhar=(.9, 0)), corre=True, cad=3.8, inclina=12, sem=2.0); c = V(CD, 150, 1500, .94, dict(SUSTO2, olhar=(.9, .4)), sem=3.0, anda=False)
    def f(cr, t, d):
        c.desenhar(cr, t, d); x = X_(t); rrect(cr, -500, 1240, x + 500, 170, 4, hexc(PAPEL), lw=12); [texto(cr, w, 80 + i * 400 - 60, 1360, 88, hexc("#3A2A3A")) for i, w in enumerate(("CRAQUE", "JUIZ", "GÊNIO")) if 80 + i * 400 + 130 < x]; cr.save(); cr.translate(x + 30, 1290); cr.rotate(t * 16); circ(cr, 0, 0, 130, hexc(PAPEL), lw=13); [(cr.new_path(), cr.arc(0, 0, r, a, a + 4.6), cr.set_source_rgb(*esc(hexc(PAPEL), .28)), cr.set_line_width(8), cr.stroke()) for r, a in ((98, 0), (66, 1.5), (34, 3.1))]; cr.restore(); n.desenhar(cr, t, d); poeira_pe(x - 420, 1700, 0.0, 6, 1.3)(cr, t, d)
    return plano(cen(rua73, LN, .74), [f], cam=(560, 1130, 1.04), livre=True)


# ==================================================================== 18. E ela ta meio solta
@pl(63.440, "linha_puxao:-28@63.59~0.25", "plic:-26@63.86")
def solta_():                                                                   # o no do cordao, no pescoco dele, vai desfazendo sozinho
    def f(cr, t, d):
        bebe73(cr, 540, 560, 2.5, t, "riso", tag=None, **_B); u = ek(t, 63.55, 63.96); s_ = lambda a: 10 * sen(t * 21 + a)
        for c, lw in ((B.LINHA, 34), (hexc(CORDAO), 17)): linha(cr, [(380, 780), (470, 870), (526 - 20 * u, 910)], c, lw); linha(cr, [(700, 780), (610, 870), (554 + 20 * u, 910)], c, lw); [linha(cr, [(540 + l * 18 * u, 914), (540 + l * (70 + 40 * u), 1000 + 20 * u), (540 + l * (110 + 20 * u) + s_(l), 1110 + 70 * u)], c, lw) for l in (-1, 1)]
        for l in (-1, 1): k = 1 - u; k > .08 and [(cr.new_path(), cr.save(), cr.translate(540 + l * (16 + 62 * k), 914 - 8 * k), cr.rotate(-l * .35), cr.scale(1, .62), cr.arc(0, 0, 60 * k, 0, 6.3), cr.restore(), cr.set_source_rgb(*c), cr.set_line_width(lw), cr.stroke()) for c, lw in ((B.LINHA, 34), (hexc(CORDAO), 17))]
        circ(cr, 540, 914 + 6 * u, 27 - 8 * u, hexc(CORDAO), lw=9); cr.save(); cr.translate(540, 1080 + 90 * u); cr.rotate(.10 * sen(t * 9) + .14 * u); fita73(cr, [(0, 0, 150), (0, 1200, 190)]); texto(cr, "MÉDICO", 0, 130, 66, hexc("#3A2A3A")); texto(cr, "CRAQUE", 0, 236, 66, hexc("#3A2A3A")); circ(cr, 0, 30, 20, hexc("#FFFDF4"), lw=9); cr.restore()
    return plano(BEB, [f], cam=(540, 1050, 1.0), livre=True)


@pl(64.016, "ov_corte:-31@64.03~0.2", "plic:-27@64.36", "risadinha:-31@64.14~0.3", cortes=[(64.36, (540, 960, 1.0))])
def olhares_():                                                                 # mae, Nino e vo se olham... e a mao do Nino vai chegando no cordao
    a = V(MAE, 250, 1640, 1.44, lambda t: P(be=8, bd=8, expr="feliz", olhar=(.95, .3) if t > T(64.08) else (0, .9), cab=5), sem=1.0, anda=False); b = V(VO, 850, 1640, 1.38, lambda t: P(be=8, bd=8, expr="feliz", olhar=(-.95, .3) if t > T(64.14) else (0, .9), cab=-5), sem=3.0, anda=False); n = V(NE, 550, 1660, 1.44, lambda t: P(be=8, bd=8, expr="riso" if t > T(64.21) else "neutro", olhar=(0, .9) if t < T(64.08) else (-.9, -.3) if t < T(64.21) else (0, 0)), sem=2.0, anda=False)
    f0 = raios("#FFC9A8", "#FFDFC8", 540, 700)
    def f(cr, t, d):
        if t < T(64.36): BEB(cr, t, d); a.desenhar(cr, t, d); b.desenhar(cr, t, d); n.desenhar(cr, t, d); berco73(cr, 540, 1960, 1.30); return
        f0(cr, t, d); u = ek(t, 64.36, 64.60); y = 640; bebe73(cr, 540, y, 2.35, t, "surpreso" if t < T(64.53) else "riso", tag=None, bracos=True, olhar=(.7, .8), **_B); [linha(cr, [(394, y + 216), (540, y + 318), (686, y + 216)], c, lw) for c, lw in ((B.LINHA, 30), (hexc(CORDAO), 13))]; fita73(cr, [(540, y + 330, 300), (540, 2100, 330)]); circ(cr, 540, y + 356, 26, hexc("#FFFDF4"), lw=10); texto(cr, "MÉDICO", 540, y + 520, 130, hexc("#3A2A3A")); texto(cr, "CRAQUE", 540, y + 690, 130, hexc("#3A2A3A"))
        x = 1300 - 500 * u; maozona(cr, x, 960, .92, 1.45, N["pele"], N["camisa"], (1.25, .10, .05, .05), .9, 1, 900, (0, .02, .05, .10))
    return plano(None, [f], cam=(540, 1060, 1.10), livre=True)


def gera(): PA.grava("vivo73", "N73-a-etiqueta-que-eu-nao-tenho.base.ep", Path(EP).name, [], "/mnt/project-files/producao/N73V/tempos.json", "N73V3")
