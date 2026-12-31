"""N74 no estilo novo: 'A cor da virada'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen74.py. Coisas que voltam: tinta que cai do fogo de artificio, cada vizinho inteiro da cor que vestiu, a moeda em cima da dona Cida, os coracoes da prima, o pai bege, a camisa dourada, o poco."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen69 as C9, cen74 as C74
from ajuda_v import *
from cen74 import *
from vivo70 import N, VO, LARA, ZE, CD, J, VD
from encena2 import pers
MAE, PAI = S.MAE_, S.PAI_
N = dict(N, sapato=hexc("#7BE04A"))                                                # o tenis verde que o pai deu
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N74V3-a-cor-da-virada.ep"
C0 = (540, 960, 1.0)
LN = "#5A5070"
CI0 = dict(CD, estampa=None, vestido=True, perna="curta", camisa=hexc(AMAR)); CI = tinge(CI0, AMAR)                              # dona Cida antes e depois da tinta
PR0 = dict(pers("PRIMA"), vestido=True, perna="curta", camisa=hexc(VERM), cilios=True, brinco=hexc("#FFD766")); PRV = tinge(PR0, VERM)
JV0, VA0 = dict(J), dict(VD, camisa=hexc(AZUL)); JV, VA = tinge(JV0, VERD), tinge(VA0, AZUL)
PF = dict(PAI, estampa=None, camisa=hexc("#E6D2AE"), calca=hexc("#CDB48A")); PB = tinge(PF, BEGE)                                # o pai na festa e o pai bege
MT = dict(MAE, vestido=True, perna="curta", camisa=hexc(TURQ)); MB = tinge(MT, BEGE); PO, MO = tinge(PF, OURO), tinge(MT, OURO)
PZ = dict(pessoa(5, True), tipo="bone", camisa=hexc("#3E86D0"), estampa=None, oculos=False)
TIO = dict(pers("TIO"), camisa=hexc("#FFFFFF"), calca=hexc("#4A4560"))
LAJE, QUI, QCI, MURO, SALA = (cen(q, LN, .74) for q in (laje74, quintal_cida74, quarto_cida74, muro_bege74, sala74))


def _maos(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes, sem multiplicar por s."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


def tapa_tinta(cr, x, y, r, cor, t, t0, dur=.30, sem=0.0):
    """a mancha que bate na pessoa: abre num estalo e escorre pra fora."""
    u = t - T(t0)
    if u > 0: gotas(x, y, T(t0), 12, 900, .55, cor, 26, sai=.25)(cr, t, 1)
    if -.01 < u < dur: k = min(1, u / .05) * (1 if u < dur * .4 else 1 - (u - dur * .4) / (dur * .6)); borrao74(cr, x, y, r, cor, k, sem)


def coracao_olhos(cr, v, t, d, cor="#FFB3CC"): x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; [coracao74(cr, x + l * 54 * s, y + 6 * s, .56 * s * (1 + .13 * sen(t * 19)), cor, 9) for l in (-1, 1)]


# ==================================================================== 1. Na minha rua, a cor que voce veste na virada pinta o seu ano inteiro
@pl(0.000, "impacto:-25@0.03~0.3", "respingo:-25@0.11~0.4", "vizinhos_oh:-31@0.07~0.5", "respingo:-22@0.56~0.4", "boing:-28@0.60", cortes=[(.50, (540, 960, 1.0))])
def meia_noite_():                                                              # meia-noite na laje: o foguete estoura em tinta, uma cor pra cada um; ela cai na cabeca do seu Jair e ele fica verde inteiro
    vs = [V(L, x, y, s, lambda t, i=i: P(be=164 + 9 * sen(t * 17 + i), bd=164 - 9 * sen(t * 17 + i), ae=4, ad=4, expr="riso", olhar=(0, -1), pulo=26 * abs(sen(t * 11 + i))), sem=1.0 + i, anda=False) for i, (L, x, y, s) in enumerate(((CI0, 128, 1690, .96), (VA0, 952, 1690, .96), (JV0, 396, 1770, 1.02), (PR0, 684, 1770, 1.02)))]
    g0 = V(JV0, 540, 1990, 2.0, P(be=26, bd=26, expr="surpreso", olhar=(0, -1), cab=-4), sem=3.0, anda=False); g1 = V(JV, 540, 1990, 2.0, lambda t: P(be=66, bd=66, ae=60, ad=60, expr="riso", pulo=22 * abs(sen(t * 13))), sem=3.0, anda=False); f1 = raios("#2F2A72", "#403A8C", 540, 700, .4)
    def f(cr, t, d):
        if t < T(.50): LAJE(cr, t, d); [fogo74(x, y, r, c, q, i * 1.7, pinga=210)(cr, t, d) for i, (x, y, r, c, q) in enumerate(((170, 520, 165, AMAR, -.06), (910, 560, 160, AZUL, .02), (400, 690, 150, VERD, .10), (680, 430, 170, VERM, .05)))]; [v.desenhar(cr, t, d) for v in vs]; return
        f1(cr, t, d); u = k01(t, .50, .60); fininho(g0 if t < T(.62) else g1, .6)(cr, t, d); u < 1 and borrao74(cr, 540, -260 + 780 * u * u, 170, VERD, 1, .4, 60); tapa_tinta(cr, 540, 660, 560, VERD, t, .60, .22)
    return plano(None, [f], cam=C0, livre=True)


@pl(0.940, "ov_sopro:-28@0.98~0.2", "plic:-26@1.11", "plic:-26@1.37", "plic:-26@1.67", cortes=[(1.35, None), (1.64, None)])
def veste_():                                                                   # a roupa no cabide, uma cor atras da outra
    it = ((0.940, "vestido", AMAR, "#6E55C4", "#8069D2"), (1.35, "vestido", VERM, "#2FA59C", "#48B7AE"), (1.64, "camisa", VERD, "#E8659A", "#F07FAE"))
    def f(cr, t, d):
        i = 0 if t < T(1.35) - 1e-3 else 1 if t < T(1.64) - 1e-3 else 2; a, tp, c, b0, b1 = it[i]; raios(b0, b1, 540, 900, .6)(cr, t, d); u = pop_(t, a - .05); v = t - T(a); linha(cr, [(-40, 400), (1120, 400)], B.LINHA, 34); linha(cr, [(-40, 400), (1120, 400)], hexc("#DDE2EA"), 17)
        roupa74(cr, 540, 600 - 60 * (1 - u), (1.64, 1.66, 2.0)[i] * (.55 + .45 * u), tp, c, .16 * math.exp(-v * 5) * math.cos(v * 26)); pisca([(230, 720), (850, 860), (300, 1240)], T(a + .04), .30, 58)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(2.000, "relogio_tique:-27@2.02~0.25", "ov_batida:-22@2.30", "brilho:-29@2.33~0.3", cortes=[(2.30, (540, 720, 1.42))])
def relogio_():                                                                 # o ponteiro do relogio da igreja e um pincel: bate meia-noite
    return plano(None, [lambda cr, t, d: cen(lambda cr, t, d: relogio74(cr, t, d, ek(t, 2.01, 2.30)), "#2A2140", .9)(cr, t, d), lambda cr, t, d: riscos(540, 470, T(2.30), .26, 14, 170, 420, (1, .92, .55), 18)(cr, t, d)], cam=(540, 900, 1.06), livre=True)


def _casa_viz(p):
    """o vizinho na frente de casa; p = tudo ja azul."""
    a = lambda c, z: z if p else c; v = V(VA if p else VA0, 330, 1720, 1.36, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.1, .8 if t < T(2.87) else -.4)), sem=4.0, anda=False)
    def f(cr, t, d):
        ceu_(cr, a("#FFD9A0", "#8FC3EE"), a("#FFF3DC", "#D2E8FA"), 1300); arvore(cr, 60, 1450, 1.25, a("#6DB56B", "#3E86D0")); S70.casa(cr, 500, 1470, 640, 860, a("#F4EBDD", AZUL), a("#B0563C", "#2F6FB0"), a("#8A5A6E", "#2F5F9A")); faixa(cr, 1470, a("#E3D6C2", "#A9CDEE")); faixa(cr, 1660, a("#8A83A6", "#6E9CCB"))
        cr.save(); cr.translate(880, 1700); cr.scale(1.5, 1.5); S70.gato(cr, t, "senta" if False else "dorme", a("#F2A03D", "#3E86D0")); cr.restore(); v.desenhar(cr, t, d)
    return f


@pl(2.700, "chuveiro:-27@2.72~0.45", "respingo:-25@2.73~0.4")
def pinta_():                                                                   # a tinta sobe do chao: o vizinho, a casa, a arvore e o gato, tudo azul
    a, b = _casa_viz(False), _casa_viz(True)
    def f(cr, t, d):
        y = 1980 - 2140 * ease(k01(t, 2.72, 3.05)); dois74(cr, a, b, t, d, y, None, 30)
        if y > -120: q = [(z, y + 30 * sen(z * .024 + t * 10)) for z in range(-60, 1160, 24)]; [linha(cr, q, c, w) for c, w in ((B.LINHA, 58), (hexc(AZUL), 38))]
    return plano(None, [cen(f, LN, .8)], cam=C0, livre=True)


@pl(3.280, "respingo:-26@3.31~0.4", "chuveiro:-29@3.29~0.45", "pop:-26@3.84", cortes=[(3.79, (540, 960, 1.0))])
def ano_():                                                                     # a folhinha de 2027: janeiro a dezembro, tudo da mesma cor
    v = V(VA, 540, lambda t, d: 2360 - 420 * pop_(t, 3.79), 1.72, lambda t: P(be=84, bd=84, ae=62, ad=62, expr="riso", cab=5 * sen(t * 12)), sem=4.0, anda=False)
    return plano(None, [lambda cr, t, d: cen(lambda cr, t, d: ano74(cr, t, d, ease(k01(t, 3.29, 3.76)), AZUL), LN, .8)(cr, t, d), lambda cr, t, d: t > T(3.76) and v.desenhar(cr, t, d)], cam=(540, 920, 1.08), livre=True)


# ==================================================================== 2. A dona Cida foi de amarelo. Chove moeda nela desde o dia primeiro
def _escada(cr): [rrect(cr, 38 + i * 26, 1540 - i * 92, 320, 110, 4, hexc("#E9B45A" if i % 2 else "#F2C46D"), lw=7) for i in range(8)][::-1]


@pl(4.290, "festa_amb:-32@4.30~0.9", "passos:-28@4.35~0.5", "brilho:-27@4.95~0.4", cortes=[(4.90, (600, 1060, 1.72))])
def cida_():                                                                    # a dona Cida chega na laje de vestido amarelo, desfilando
    c = V(CI0, lambda t, d: 200 + 420 * ease(k01(t, 4.277, 4.87)), 1700, 1.18, lambda t: P(be=44, ae=-104, bd=60 + 40 * ek(t, 4.78, 5.06), ad=40, expr="feliz" if t < T(4.93) else "riso", cab=6 * sen(t * 9), olhar=(.3, 0)), sem=1.0, cad=2.2)
    a = V(JV0, 960, 1640, .96, lambda t: P(be=70, bd=70, ae=80 + 26 * sen(t * 34), ad=80 + 26 * sen(t * 34), frente=(True, True), expr="riso", olhar=(-.8, 0)), sem=3.0, anda=False)
    return plano(cen(lambda cr, t, d: laje74(cr, t, d, False, _escada, False), LN, .74), [a, c], cam=(540, 1120, 1.08), livre=True)


@pl(5.270, "respingo:-23@5.30~0.4", "torcida:-31@5.36~0.6", cortes=[(5.68, (540, 900, 1.42))])
def amarelo_():                                                                 # a tinta bate e ela fica amarela inteira
    a = V(CI0, 540, 1760, 1.42, P(be=60, bd=60, ae=20, ad=20, expr="riso"), sem=1.0, anda=False); b = V(CI, 540, 1760, 1.42, lambda t: P(be=150 + 10 * sen(t * 16), bd=150 - 10 * sen(t * 16), ae=10, ad=10, expr="riso", pulo=34 * abs(sen(t * 12))), sem=1.0, anda=False)
    def f(cr, t, d): t > T(5.33) and borrao74(cr, 540, 900, 500, "#FFE27A", pop_(t, 5.33), .7, 90); (a if t < T(5.33) else b).desenhar(cr, t, d); tapa_tinta(cr, 540, 960, 520, AMAR, t, 5.29, .28)
    return plano(raios("#6E55C4", "#8069D2", 540, 900, .4), [f], cam=C0, livre=True)


@pl(6.080, "chaves:-27@6.10~0.7", "registro:-29@6.43~0.4", cortes=[(6.51, (590, 900, 1.10))])
def chove_():                                                                   # nuvem particular: chove moeda nela no quintal; ela vira o guarda-chuva e apara
    a = V(CI, 520, 1720, 1.24, lambda t: P(be=150, ae=-30, bd=150 + 6 * sen(t * 14), ad=-30, expr="riso", olhar=(0, -.9)) if t < T(6.51) else P(be=40, ae=-110, bd=160, ad=6, expr="riso", olhar=(.3, -.8), cab=5 * sen(t * 11)), sem=1.0, anda=False)
    def f(cr, t, d):
        k = t >= T(6.51) - 1e-3; nuvem74(cr, 520 if not k else 690, 330 if not k else 230, 1.25, t)
        if not k: chuva74(cr, 520, 440, 860, 330, t, 8, 38); a.desenhar(cr, t, d); chuva74(cr, 520, 900, 1700, 620, t, 7, 36, 2.0); [moeda(cr, 520 + (q * 260 + 90 * q) * u, 830 - 210 * math.sin(3.14 * u) + 330 * u, 34, t * 20) for q in (-1, .5, 1) for u in [(t * 2.6 + q * .4) % 1]]
        else: a.desenhar(cr, t, d); hx_, hy = mao(cr, 1); guarda_vira74(cr, hx_, hy, 1.12, "#E8659A", t); circ(cr, hx_, hy, 40, CI["pele"], lw=10); chuva74(cr, hx_, 330, hy - 470, 330, t, 6, 40)
        pilha74(cr, 200, 1740, 7, 38); pilha74(cr, 880, 1730, 7, 38, 1, 2.0)
    return plano(QUI, [f], cam=(540, 1040, 1.02), livre=True)


@pl(7.080, "registro:-28@7.12~0.3", "ronco:-30@7.12~0.5", "chaves:-29@7.35~0.4", clima="noite")
def goteira_():                                                                 # nem de noite para: a goteira do teto pinga moeda; ela dorme de escorredor na cabeca
    a = V(CI, 540, 1980, 1.22, P(be=10, bd=10, expr="sono", cab=7), sem=1.0, anda=False, sombra=False, idle=.9)
    def f(cr, t, d):
        rrect(cr, 210, 900, 660, 700, 70, hexc("#8E62C9"), lw=13); rrect(cr, 300, 1120, 480, 220, 70, (1, 1, 1), lw=12); a.desenhar(cr, t, d); x, y = a.cabeca(t, d)[:2]; b = 6 * abs(sen(t * 20))
        cr.save(); cr.translate(x, y - 84 - b); cr.rotate(.10); cr.new_path(); cr.arc(0, 0, 176, 3.1416, 0); cr.close_path(); B.fill_stroke(cr, hexc("#DDE2EA"), lw=12); rrect(cr, -204, -16, 408, 32, 14, hexc("#C9CED8"), lw=11); [circ(cr, q * 58, -58 - 44 * (abs(q) < 1) + 0, 11, hexc("#7A7E96"), stroke=False) for q in (-1.9, -1, 0, 1, 1.9)]; cr.restore()
        chuva74(cr, 540, 190, 830, 60, t, 4, 36); [moeda(cr, 540 + q * 300 * u, 850 - 230 * math.sin(3.14 * u) + 420 * u, 32, t * 20) for q in (-1, 1) for u in [(t * 2.4 + q * .25) % 1]]
        cr.new_path(); cr.move_to(150, 1470); cr.curve_to(320, 1420, 760, 1420, 930, 1470); cr.line_to(970, 1900); cr.line_to(110, 1900); cr.close_path(); B.fill_stroke(cr, hexc(AMAR), lw=13); rrect(cr, 144, 1430, 792, 80, 30, cla(hexc(AMAR), .5), lw=11)
        chuva74(cr, 150, 190, 1500, 30, t, 6, 34, 1.0); chuva74(cr, 950, 190, 1540, 30, t, 6, 34, 3.0); balde74(cr, 150, 1760, 1.05, AZUL, "moeda"); panela74(cr, 930, 1770, 1.0)
    return plano(QCI, [f], cam=(540, 1050, 1.04), livre=True)


@pl(7.630, "chuveiro:-30@7.64~0.6", "registro:-27@7.69~0.5", cortes=[(8.06, (540, 780, 1.52))])
def primeiro_():                                                                # e no banho: do chuveiro cai moeda
    a = V(CI, 540, 1606, 1.42, lambda t: P(be=146 + 12 * sen(t * 22), bd=146 - 12 * sen(t * 22), ae=-86, ad=-86, expr="riso" if t > T(8.04) else "surpreso", olhar=(0, -.8), cab=5 * sen(t * 13)), sem=1.0, anda=False, sombra=False)
    def f(cr, t, d):
        a.desenhar(cr, t, d); x, y = a.cabeca(t, d)[:2]; chuva74(cr, 540, 440, y - 150, 190, t, 5, 40); [moeda(cr, 540 + q * 330 * u, y - 170 - 150 * math.sin(3.14 * u) + 520 * u, 36, t * 20) for q in (-1, -.5, .6, 1) for u in [(t * 2.2 + q * .31) % 1]]; cortina74(cr, t)
    return plano(cen(banho_cida74, LN, .74), [f], cam=(540, 900, 1.06), livre=True)


# ==================================================================== 3. A minha prima foi de vermelho. Ja se apaixonou quatro vezes. Hoje
@pl(8.560, "whoosh:-29@8.58~0.3", "festa_amb:-32@8.57~0.9", "brilho:-28@9.08~0.4", cortes=[(9.06, (540, 1040, 1.70))])
def prima_():                                                                   # a prima roda de vestido vermelho no meio da laje
    g = girando(PR0, 540, 1720, 1.24, 8.53, 9.03, 1.0, lambda t: P(be=74, bd=74, ae=8, ad=8, expr="riso", olhar=(0, 0), cab=6 * sen(t * 8)), sem=2.0)
    q = [V(L, x, 1640, .98, lambda t, i=i: P(be=70, bd=70, ae=80 + 26 * sen(t * 34 + i), ad=80 + 26 * sen(t * 34 + i), frente=(True, True), expr="riso", olhar=(.8 if i == 0 else -.8, 0)), sem=3.0 + i, anda=False) for i, (L, x) in enumerate(((CI, 150), (VA, 930)))]
    return plano(LAJE, [lambda cr, t, d: papelada(540, 700, T(8.546), 26, 900, dur=2.0)(cr, t, d), *q, g], cam=(540, 1120, 1.08), livre=True)


def coracoes_(cr, t, ini, x, y, n=9, r=560, cor=VERM):
    u = t - T(ini)
    if u > 0:
        for i in range(n): a = i * 6.2832 / n + .3; k = 1 - math.exp(-u * 7); coracao74(cr, x + r * k * math.cos(a), y + r * k * sen(a) - 90 * u, (.62 + .3 * (i % 3) / 2) * min(1, u / .08), cor if i % 2 else "#FF9FBE", 10, .3 * sen(t * 9 + i))


@pl(9.400, "respingo:-23@9.43~0.4", "coracao:-26@9.56~0.6", cortes=[(9.78, (540, 860, 1.42))])
def vermelho_():                                                                # a tinta bate e ela fica vermelha inteira, soltando coracao
    a = V(PR0, 540, 1760, 1.42, P(be=60, bd=60, ae=20, ad=20, expr="riso"), sem=2.0, anda=False); b = V(PRV, 540, 1760, 1.42, lambda t: P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="feliz", olhar=(0, -.4), cab=8 * sen(t * 10), pulo=20 * abs(sen(t * 10))), sem=2.0, anda=False)
    def f(cr, t, d): coracoes_(cr, t, 9.46, 540, 900); (a if t < T(9.45) else b).desenhar(cr, t, d); tapa_tinta(cr, 540, 960, 520, VERM, t, 9.42, .28, 1.0)
    return plano(raios("#2FA59C", "#48B7AE", 540, 900, .4), [f], cam=C0, livre=True)


@pl(10.150, "campainha:-29@10.16~0.25", "coracao:-24@10.45~0.45", "pop:-25@10.63", cortes=[(10.54, (300, 960, 1.95))])
def apaixona_():                                                                # abre a porta pro moco da pizza e o olho vira coracao
    m = V(PZ, 730, 1520, 1.06, lambda t: P(**dict(_maos(PZ, 1.06, 90, -360), expr="feliz", olhar=(-.7, .2), cab=4 * sen(t * 8))), sem=5.0, anda=False); a = V(PRV, 270, 1740, 1.22, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.9, -.1)) if t < T(10.43) else P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="feliz", cab=8 * sen(t * 12)), sem=2.0, anda=False)
    def f(cr, t, d):
        m.desenhar(cr, t, d); pizza74(cr, 730, 1240, .84); a.desenhar(cr, t, d); t > T(10.43) and coracao_olhos(cr, a, t, d)
        k = pop_(t, 10.59); k > .02 and (coracao74(cr, 470, 790, 1.0 * k, "#FFFFFF", 12), texto(cr, "1", 470, 826, 104 * k, hexc(VERM)))
    return plano(cen(porta_pizza74, LN, .74), [f], cam=(520, 1100, 1.02), livre=True)


def _motorista(cr, t):
    ceu_(cr, "#9ADCF5", "#EAF7EC", 1300); [rrect(cr, q, 300, 40, 900, 0, hexc("#2FB5AE"), lw=10) for q in (170, 870)]; V(dict(PZ, camisa=hexc("#8EC9E8"), cabelo=hexc("#2A3F6B")), 540, 1840, 1.62, P(**dict(_maos(PZ, 1.62, 150, -590), expr="riso", olhar=(0, 0), cab=5 * sen(t * 9))), sem=5.0, anda=False).desenhar(cr, t, 1); volante74(cr, 540, 1240, 170, .3 * sen(t * 8)); [circ(cr, 540 + q * 150, 1210, 42, PZ["pele"], lw=10) for q in (-1, 1)]


def _dentista(cr, t):
    ceu_(cr, "#BFEBE0", "#E6FAF3", 1300); ellipse(cr, 540, 420, 220, 60, hexc("#F4F7FA"), lw=12); [circ(cr, 540 + q * 90, 424, 30, hexc("#FFF3B0"), lw=8) for q in (-1, 0, 1)]; L = dict(pessoa(3, True), camisa=(1, 1, 1), estampa=None, oculos=False); v = V(L, 540, 1840, 1.62, P(be=30, bd=126, ad=20, expr="riso", olhar=(0, 0)), sem=3.0, anda=False); v.desenhar(cr, t, 1)
    x, y = v.cabeca(t, 1)[:2]; [linha(cr, [(x + l * 90, y + 60), (x + l * 160, y + 20)], (1, 1, 1), 9) for l in (-1, 1)]; rrect(cr, x - 118, y + 44, 236, 138, 46, hexc("#8FD3E8"), lw=11); hx_, hy = mao(cr, 1); linha(cr, [(hx_, hy + 60), (hx_, hy - 120)], B.LINHA, 22); linha(cr, [(hx_, hy + 60), (hx_, hy - 120)], hexc("#DDE2EA"), 10); circ(cr, hx_, hy - 150, 40, hexc("#CFEAF5"), lw=11)


def _guarda(cr, t):
    ceu_(cr, "#FFD98A", "#FFF1D6", 1100); faixa(cr, 1000, "#7E7C94"); [poly(cr, [(q, 1010), (q + 90, 1010), (q + 60, 1500), (q - 60, 1500)], (1, 1, 1), stroke=False) for q in range(-100, 1200, 190)]; L = dict(pessoa(9, True), camisa=hexc("#F2C230"), calca=hexc("#3E4A66"), estampa=None, tipo="bone", cabelo=hexc("#23407A"), oculos=False); v = V(L, 540, 1840, 1.62, lambda t: P(be=26, bd=140 + 10 * sen(t * 20), ad=20, expr="neutro", olhar=(0, 0)), sem=3.0, anda=False); v.desenhar(cr, t, 1)
    circ(cr, *mao(cr, 1), 46, (1, 1, 1), lw=11); x, y = v.cabeca(t, 1)[:2]; rrect(cr, x - 14, y + 76, 120, 52, 20, hexc("#E2453B"), lw=9); circ(cr, x + 100, y + 102, 34, hexc("#E2453B"), lw=9)


@pl(10.960, "pop:-24@11.01", "pop:-24@11.39", "pop:-24@11.83", "ov_corrida:-33@10.98~0.8", cortes=[(11.34, None), (11.78, None)])
def quatro_():                                                                  # o motorista do onibus, o dentista, o guarda: 2, 3, 4
    fs = ((10.960, _motorista, "#F7A9C0", "#FFD0DC"), (11.34, _dentista, "#F7B08A", "#FFD2B8"), (11.78, _guarda, "#B79BF0", "#D3C2F7"))
    def f(cr, t, d): i = 0 if t < T(11.34) - 1e-3 else 1 if t < T(11.78) - 1e-3 else 2; a, q, b0, b1 = fs[i]; paixao74(cr, t - T(a), i + 2, q, b0, b1, bate_(t, a, .14, 12))
    return plano(None, [f], cam=C0, livre=True)


@pl(12.240, "relogio_tique:-26@12.27~0.5", "suspiro:-29@12.31~0.4", cortes=[(12.52, (450, 800, 1.36))])
def hoje_():                                                                    # e ainda sao oito e cinco da manha
    a = V(PRV, 640, 1770, 1.30, lambda t: P(**dict(_maos(PRV, 1.30, 90, -470), expr="feliz", olhar=(0, -.5), cab=9 * sen(t * 6))), sem=2.0, anda=False)
    def f(cr, t, d):
        a.desenhar(cr, t, d); coracao_olhos(cr, a, t, d); rrect(cr, -60, 1430, 1200, 70, 16, hexc("#FFF6E4"), lw=12); rrect(cr, -40, 1500, 1160, 500, 6, hexc("#E8659A"), lw=11); poly(cr, [(330, 1330), (570, 1330), (530, 1426), (370, 1426)], hexc("#8E7CC9"), lw=11); ellipse(cr, 450, 1330, 120, 26, hexc("#FFF9E6"), lw=10); [circ(cr, 400 + i * 34, 1326 + 6 * (i % 2), 12, hexc("#F2A03D"), lw=5) for i in range(4)]
        [(coracao74(cr, 250 + i * 190, 800 + 40 * abs(i - 1.5) - 14 * abs(sen(t * 7 + i)), .74, VERM if i % 2 else "#FF7FA6", 10), texto(cr, str(i + 1), 250 + i * 190, 826 + 40 * abs(i - 1.5) - 14 * abs(sen(t * 7 + i)), 76, (1, 1, 1))) for i in range(4)]
    return plano(cen(cozinha_prima74, LN, .74), [f], cam=(540, 1010, 1.04), livre=True)


# ==================================================================== 4. E o meu pai foi de bege
@pl(12.790, "festa_amb:-32@12.81~0.8", "respingo:-27@12.84~0.3", "passos:-29@13.07~0.25", cortes=[(13.43, (540, 1120, 1.62))])
def pai_bege_():                                                                # a laje cheia de cor; eles abrem passagem... e la atras esta o pai, de bege, com um pratinho
    qs = [(V(L, lambda t, d, x0=x0, x1=x1: x0 + (x1 - x0) * ek(t, 13.02, 13.37), y, s, lambda t, i=i: P(be=150 + 12 * sen(t * 15 + i), bd=150 - 12 * sen(t * 15 + i), ae=8, ad=8, expr="riso") if t < T(13.02) else P(be=30, bd=30, expr="surpreso", olhar=(1 if i % 2 == 0 else -1, 0)), sem=1.0 + i, anda=False)) for i, (L, x0, x1, y, s) in enumerate(((CI, 210, 70, 1660, 1.0), (VA, 880, 1010, 1660, 1.0), (PRV, 420, 210, 1750, 1.08), (JV, 660, 880, 1750, 1.08)))]
    p = V(PF, 540, 1640, 1.10, lambda t: P(**dict(_maos(PF, 1.10, 70, -360), expr="feliz", olhar=(0, 0), cab=4 * sen(t * 7))), sem=2.0, anda=False)
    def f(cr, t, d):
        [borrao74(cr, x, y, 130, c, 1, i * 1.7, 120) for i, (x, y, c) in enumerate(((120, 420, AMAR), (380, 330, VERM), (700, 340, VERD), (960, 440, AZUL)))]; p.desenhar(cr, t, d); ellipse(cr, 540, 1262, 120, 22, (1, 1, 1), lw=10); [rrect(cr, 470 + i * 48, 1212, 44, 44, 12, hexc("#D9954E"), lw=8) for i in range(3)]; [q.desenhar(cr, t, d) for q in qs]
    return plano(LAJE, [f], cam=(540, 1060, 1.02), livre=True)


def lingua74(cr, x, y, k, t):
    """lingua de sogra bege: estica, desiste e cai mole. (x, y) = boca."""
    pts = [(x + 60 + 330 * k * u, y + (1 - k) * 330 * u * u + 26 * sen(u * 5 + t * 6) * k) for u in [i / 12 for i in range(13)]]; [linha(cr, pts, c, w) for c, w in ((B.LINHA, 62), (hexc(BEGE_C), 42))]; circ(cr, *pts[-1], 40, hexc(BEGE_E), lw=10); rrect(cr, x - 6, y - 24, 80, 48, 14, hexc(BEGE_E), lw=10)


@pl(13.720, "ov_sopro:-26@13.74~0.25", "apito_triste:-24@13.84~0.45", "noite_grilos:-33@13.77~0.5")
def bege_():                                                                    # no bege nao tem festa: um po de tinta sem graca e a lingua de sogra murcha
    a = V(PB, 480, 1840, 1.62, lambda t: P(be=8, bd=8, expr="neutro" if t < T(14.02) else "cansado", olhar=(.5, .3 if t > T(14.02) else 0)), sem=2.0, anda=False)
    def f(cr, t, d): fumaca(480, 420, T(13.73), .55, 150, BEGE, 9, -160)(cr, t, d); a.desenhar(cr, t, d); x, y = a.cabeca(t, d)[:2]; lingua74(cr, x + 30, y + 92, ek(t, 13.74, 13.89) * (1 - .92 * ek(t, 13.97, 14.17)), t)
    return plano(chapado(BEGE_C, "#E2CFA8"), [f], cam=C0, livre=True)


# ==================================================================== 5. Ele acordou bege. O cafe dele ficou bege. Ate a barba
QM, COZ, BAR = cen(quarto_meio74, LN, .74), cen(cozinha74, LN, .74), cen(barbearia74, LN, .74)


@pl(14.440, "despertador:-29@14.45~0.35", "ov_pisca:-28@14.64", "boing:-27@15.13", cortes=[(15.09, (760, 1170, 1.95))])
def acordou_():                                                                 # metade do quarto ja amanheceu bege: a dele
    m = V(dict(MAE, camisa=hexc(TURQ)), 330, 1880, 1.06, P(be=8, bd=8, expr="sono", cab=-6), sem=1.0, anda=False, sombra=False); p = V(PB, 752, 1880, 1.06, lambda t: P(be=8, bd=8, expr="sono", cab=6) if t < T(14.62) else P(be=70, bd=70, ae=112, ad=112, frente=(True, True), expr="surpreso", olhar=(.9 * sen(t * 7), .5), cab=5 * sen(t * 9)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        cama74(cr); cr.save(); cr.rectangle(-320, -320, 1740, 1830); cr.clip(); m.desenhar(cr, t, d); p.desenhar(cr, t, d); cr.restore(); cama74(cr, True); [texto(cr, "Z", 420 + 40 * i + 14 * sen(t * 4 + i), 1040 - 80 * i - 60 * ((t * .8) % 1), 60 + 16 * i, (1, 1, 1)) for i in range(3)]
        if t > T(14.62): [(B._tubo(cr, [(x0, 1420), (x1, 1330)], 48, PB["camisa"]), circ(cr, x1, 1320 + 8 * sen(t * 16 + x1), 40, PB["pele"], lw=10)) for x0, x1 in ((660, 640), (850, 866))]
    return plano(QM, [f], cam=(540, 1090, 1.04), livre=True)


@pl(15.660, "cafe:-25@15.71~0.8", "plic:-28@16.34", cortes=[(16.34, (560, 900, 1.62))])
def cafe_():                                                                    # o cafe sai preto do bule e vira bege assim que encosta na caneca dele
    def f(cr, t, d):
        k = k01(t, 15.76, 16.56); cen(lambda cr, t, d: cafe74(cr, t, d, k), LN, .9)(cr, t, d); q = ek(t, 15.660, 15.73); x, y = 612, 480
        if t > T(15.71):
            z = 850 - 40 * k; w = 26 + 5 * sen(t * 40); X_ = 556; [linha(cr, [(X_ + 18, y - 26), (X_ + 2, y + 60), (X_, z)], c, w + e) for c, e in ((B.LINHA, 20), (hexc("#3E2418"), 0))]; linha(cr, [(X_, 730), (X_, z)], hexc(BEGE_E), w); linha(cr, [(X_, 690), (X_, 760)], mix(hexc("#3E2418"), hexc(BEGE_E), .5), w)
            gotas(X_, z, T(15.79), 5, 260, .4, BEGE_E, 13, sai=.05)(cr, t, d); gotas(X_, z, T(16.21), 5, 260, .4, BEGE_E, 13, sai=.05)(cr, t, d)
        jarra74(cr, 740 + 60 * (1 - q), 520 - 90 * (1 - q), -.62 - .06 * sen(t * 7), 1.0)
        for i in range(3): vapor(420 + i * 110, 780, T(16.16 + i * .1), 1, 40, 200, 20)(cr, t, d)
    return plano(None, [f], cam=(560, 900, 1.08), livre=True)


@pl(16.670, "plic:-25@16.73", "plic:-25@16.85", "plic:-25@16.98", "plic:-25@17.10", cortes=[(16.95, (700, 1160, 1.42))])
def tudo_bege_():                                                               # tudo que ele encosta vai ficando bege: o suco, o pao, o leite, a fruta
    xs = (755, 300, 535, 970); i_ = lambda t: min(4, max(0, int((t - T(16.70)) / .13) + 1)) if t > T(16.70) else 0
    def pose(t):
        i = max(0, i_(t) - 1); x = xs[i]; r = x > 560; a = alcance(PB, 1.24, max(-250, min(250, (x - 540) * .62)), -300, 1 if r else -1, 1); q = dict(bd=a[0], ad=a[1]) if r else dict(be=a[0], ae=a[1]); return P(**dict(dict(be=10, bd=10), **q, frente=(not r, r), expr="surpreso", olhar=(.9 if r else -.9, .7), inclina=(x - 540) * .02))
    p = V(PB, 540, 1700, 1.24, pose, sem=2.0, anda=False, idle=.4); n = V(N, 92, 1660, 1.04, P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="surpreso", olhar=(.9, .2)), sem=3.0, anda=False); l = V(LARA, 1000, 1660, 1.0, P(be=20, bd=20, expr="surpreso", olhar=(-.9, .2)), sem=4.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); l.desenhar(cr, t, d); p.desenhar(cr, t, d); k = i_(t); mesa_cafe74(cr, k, 1430, t); k and riscos(xs[k - 1], 1320, T(16.70 + (k - 1) * .13), .12, 9, 110, 175, (1, 1, 1), 11)(cr, t, d)
    return plano(COZ, [f], cam=(540, 1110, 1.02), livre=True)


@pl(17.240, "ov_sopro:-30@17.26~0.2", "plic:-24@17.72", "maquina:-33@17.26~0.4", cortes=[(17.66, (452, 1010, 2.15))])
def barba_():                                                                   # o barbeiro compara com a cartela de tinta: ate a barba e BEGE 03
    p = V(PB, 380, 1720, 1.30, P(be=8, bd=8, expr="cansado", olhar=(.6, .3)), sem=2.0, anda=False, idle=.4); LQ = lambda t: (700 - 50 * ek(t, 17.31, 17.59), 1250 - 20 * ek(t, 17.31, 17.59)); b = V(TIO, 890, 1700, 1.30, lambda t: (lambda q: P(be=q[0], ae=q[1], bd=16, frente=(True, False), expr="surpreso", olhar=(-.9, .1), cab=-5 + 3 * sen(t * 7)))(alcance(TIO, 1.30, LQ(t)[0] + 26 - 890, LQ(t)[1] + 22 - 1700, -1, 1)), sem=5.0, anda=False); CS = [(BEGE, "BEGE|03"), (BEGE_C, "BEGE|01"), (BEGE_E, "BEGE|02"), ("#C9B08A", "BEGE|04")]
    def f(cr, t, d):
        b.desenhar(cr, t, d); p.desenhar(cr, t, d); capa74(cr, 380, 1128, 1.14); q = ek(t, 17.31, 17.59); x, y = LQ(t); leque74(cr, x, y, .62, CS, -.22 * q, .17); circ(cr, x + 26, y + 22, 40, TIO["pele"], lw=10); t > T(17.66) and riscos(548, 960, T(17.70), .3, 9, 60, 130, (1, 1, 1), 10)(cr, t, d)
    return plano(BAR, [f], cam=(560, 1110, 1.06), livre=True)


# ==================================================================== 6. E quem e bege, ninguem enxerga
@pl(18.250, "passos:-28@18.28~0.8", "magia_sobe:-31@18.61~0.4", cortes=[(18.85, (790, 1080, 1.62))])
def some_():                                                                    # ele anda na calcada; chegou no muro bege, sumiu: so sobram os olhos
    p = V(PB, lambda t, d: 120 + 690 * k01(t, 18.244, 18.85), 1660, 1.16, lambda t: P(be=20, bd=20, expr="neutro", olhar=(.6, 0) if t < T(18.89) else (0, 0)), sem=2.0, cad=2.0, sombra=False)
    def f(cr, t, d):
        x = p.pos(t, d)[0]
        if x < 560: cr.save(); cr.rectangle(-320, 0, 700, 2100); cr.clip(); p.desenhar(cr, t, d); cr.restore()
        if x > 230: cr.save(); cr.rectangle(380, 0, 1200, 2100); cr.clip(); some74(cr, p, t, d, .13, (.7, 0) if t < T(18.85) else (.9 * sen(t * 6), 0)); cr.restore()
    return plano(MURO, [f], cam=(540, 1110, 1.04), livre=True)


@pl(19.240, "passos:-29@19.26~0.3", "papel_amassa:-27@19.65~0.25", "ov_batida:-25@19.67", "vassoura:-29@19.82~0.35", cortes=[(19.82, (650, 960, 1.62))])
def cartaz_():                                                                  # o moco dos cartazes cola um ALUGA-SE bem em cima dele
    p = V(PB, 640, 1660, 1.16, P(be=8, bd=8), sem=2.0, anda=False, sombra=False); L = dict(pessoa(7, True), camisa=hexc("#3E86D0"), estampa=None, tipo="bone", cabelo=hexc("#E2453B")); m = V(L, lambda t, d: -60 + 280 * ease(k01(t, 19.240, 19.54)), 1690, 1.14, lambda t: P(be=20, bd=(40 + 56 * ek(t, 19.52, 19.65) if t < T(19.70) else 60 + 8 * sen(t * 30)), ad=10 if t < T(19.70) else 0, expr="feliz", olhar=(.8, 0)), sem=5.0, cad=2.4)
    def f(cr, t, d):
        some74(cr, p, t, d, .13, (-.8, .3) if t < T(19.65) else (-.2, 1) if t < T(20.21) else (0, 0), 0 if t < T(19.62) or t > T(19.75) else 1); q = ek(t, 19.52, 19.65); x = -60 + 280 * ease(k01(t, 19.240, 19.54)); X_, Y_ = x + 230 + (640 - x - 230) * q, 1170 + 20 * (1 - q); cartaz74(cr, X_, Y_ + 20, .86 * bate_(t, 19.65, .10, 18), -.05 * (1 - q) - .03); m.desenhar(cr, t, d); t > T(19.65) and riscos(640, 1190, T(19.66), .22, 12, 240, 330, (1, 1, 1), 12)(cr, t, d)
    return plano(MURO, [f], cam=(520, 1110, 1.06), livre=True)


# ==================================================================== 7. A porta do mercado nao abre pra ele. O onibus passa direto
def _merc(ab, olho=1.0, olhar=0.0, dentro=None): return lambda cr, t, d: cen(lambda cr, t, d: mercado74(cr, t, d, val(ab, t), val(olho, t), val(olhar, t), dentro), LN, .74)(cr, t, d)


@pl(20.530, "porta_abre:-28@20.56~0.3", "chaves:-31@20.59~0.4", "ov_notif:-29@21.03~0.2", "asas_passaro:-32@21.07~0.3", cortes=[(21.00, (540, 1180, 1.32))])
def mercado_():                                                                 # a porta abre pra dona Cida; abre ate pra um pombo
    c = V(CI, 540, lambda t, d: 1790 - 210 * k01(t, 20.54, 20.99), lambda t, d: 1.16 - .20 * k01(t, 20.54, 20.99), P(be=16, bd=16), costas=True, sem=1.0, fundo_z=True, cad=2.6, anda=True)
    def f(cr, t, d):
        k = t >= T(21.00) - 1e-3; _merc(lambda t: ek(t, 20.54, 20.76) if t < T(21.00) else ek(t, 21.03, 21.15), 1.0, lambda t: 0 if t < T(21.00) else -.8)(cr, t, d)
        if not k: c.desenhar(cr, t, d); chuva74(cr, 540, 560, 900, 150, t, 4, 30)
        else: u = k01(t, 21.00, 21.48); pombo(330 + 230 * u, 1480 - 40 * u - 16 * abs(sen(t * 22)), 2.3)(cr, t, d)
    return plano(None, [f], cam=(540, 1050, 1.0), livre=True)


@pl(21.480, "ov_batida:-26@21.59", "ov_batida:-26@21.81", "suspiro:-29@22.05~0.3", "dedo_vidro:-30@22.30~0.25", cortes=[(21.94, (540, 560, 2.7)), (22.25, C0)])
def nao_abre_():                                                                # pra ele nao: ele pula e abana, o olho da porta boceja e fecha; ele cola a cara no vidro
    p = V(PB, 540, 1720, 1.14, lambda t: P(be=150 + 24 * sen(t * 24), bd=150 - 24 * sen(t * 24), ae=10, ad=10, expr="medo", pulo=110 * abs(sen((t - T(21.480)) * 7.2))), costas=True, sem=2.0, anda=False); g = V(PB, 540, 2230, 2.35, lambda t: P(be=20, bd=20, expr="triste", olhar=(.8 * sen(t * 8), .1), cab=4 * sen(t * 6)), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(22.25): _merc(0.0, lambda t: 1 - .88 * ek(t, 21.98, 22.17), lambda t: .9 * sen(t * 5) if t < T(21.94) else 0)(cr, t, d); t < T(21.94) and p.desenhar(cr, t, d); return
        ceu_(cr, "#7CC8F0", "#DDF1F0", 1000); faixa(cr, 1300, "#E3D6DE"); faixa(cr, 1500, "#8A83A6"); arvore(cr, 120, 1310, 1.3); arvore(cr, 980, 1310, 1.1); fininho(g, .55)(cr, t, d); [maozona(cr, 540 + l * 400, 1010 + 8 * sen(t * 9 + l), .82, 3.1416 + l * .14, PB["pele"], PB["camisa"], vira=-l, braco=1100, leque=.10) for l in (-1, 1)]
        cr.set_source_rgba(.75, .92, 1, .20); cr.paint(); [poly(cr, [(q, 1960), (q + 520, -40), (q + 640, -40), (q + 120, 1960)], (1, 1, 1), stroke=False, alfa=.22) for q in (-160, 330)]; vapor_ = .5 + .5 * sen(t * 5); ellipse(cr, 540, 960, 120, 60 * vapor_, (1, 1, 1), stroke=False, alfa=.34)
    return plano(None, [f], cam=(540, 1050, 1.0), livre=True)


PON = cen(ponto74, LN, .74)
_gente = [lambda cr, x, y, L=L, i=i: V(L, x, y + 330, .62, P(expr="riso" if i % 2 else "neutro", olhar=(-.6, .2)), sem=float(i), anda=False, sombra=False).desenhar(cr, .5, 1) for i, L in enumerate((PRV, JV, dict(pessoa(2, True)), VA))]


@pl(22.540, "manha_rua:-33@22.56~0.6", "caminhao:-29@22.73~0.5", "assobio_mao:-30@22.69~0.4")
def onibus_():                                                                  # no ponto, ele estica o braco: o onibus vem vindo
    p = V(PB, 640, 1560, 1.14, lambda t: P(be=100 + 16 * sen(t * 17), ae=6, bd=20, expr="feliz", olhar=(-.9, 0), pulo=16 * abs(sen(t * 11))), sem=2.0, anda=False)
    def f(cr, t, d): p.desenhar(cr, t, d); onibus74(cr, -600 + 300 * k01(t, 22.540, 23.18), 1740, .82, t, _gente)
    return plano(PON, [f], cam=(540, 1130, 1.06), livre=True)


@pl(23.180, "caminhao:-24@23.19~0.5", "whoosh:-24@23.21~0.3", "respingo:-23@23.33~0.4", cortes=[(23.49, (640, 1090, 1.50))])
def direto_():                                                                  # e passa direto, levantando a poca inteira nele
    a = V(PB, 640, 1560, 1.14, P(be=100, ae=6, bd=20, expr="surpreso", olhar=(.9, 0)), sem=2.0, anda=False); b = V(PB, 640, 1560, 1.14, lambda t: P(be=44, bd=44, ae=-14, ad=-14, expr="cansado", olhar=(0, 0), cab=4 * sen(t * 5)), sem=2.0, anda=False)
    def f(cr, t, d):
        x = -300 + 2600 * k01(t, 23.180, 23.49); (a if t < T(23.33) else b).desenhar(cr, t, d); ventania74(cr, t, 700, 1500, 9) if t < T(23.53) else None
        t < T(23.53) and onibus74(cr, x, 1740, .92, t, _gente); u = t - T(23.29)
        if u > 0: gotas(640, 1500, T(23.29), 16, 1250, .5, "#7CC4F2", 40, sai=.2)(cr, t, d); x_, y_ = b.cabeca(t, d)[:2]; t > T(23.49) and [linha(cr, [(x_ + q, y_ + 40 + 380 * w), (x_ + q, y_ + 84 + 380 * w)], hexc("#7CC4F2"), 15) for i, q in enumerate((-150, -96, -30, 40, 104, 150)) for w in [(t * 1.7 + i * .29) % 1]]; ellipse(cr, 640, 1590, 210, 26, hexc("#7CC4F2"), lw=9)
    return plano(PON, [f], cam=(540, 1130, 1.06), livre=True)


# ==================================================================== 8. Ontem ele sentou no sofa, que tambem e bege. A gente demorou tres horas pra achar
def _sala(h=0.0, v=0.0): return lambda cr, t, d: cen(lambda cr, t, d: sala74(cr, t, d, val(h, t), val(v, t)), LN, .74)(cr, t, d)
SS = 1.26                                                                       # o pai sentado: tamanho; pes em y = 1660
def _sofa(cr, a=0.0): sofa74(cr, 540, 1640, 1, a); sofa74(cr, 540, 1640, 1, a, True)
def _colo(**k): return P(**dict(dict(_maos(PB, SS, 96, -330, agacha=76), agacha=76), **k))


@pl(23.840, "passos:-29@23.87~0.4", "puf_penas:-25@24.42~0.4", "boing:-29@24.44", "papel_amassa:-30@24.79~0.3", cortes=[(24.73, (540, 1060, 1.62))])
def sofa_():                                                                    # chega com o balde de pipoca, se joga no sofa bege e come
    w = V(PB, lambda t, d: -150 + 690 * ease(k01(t, 23.840, 24.35)), 1700, SS, lambda t: P(**dict(_maos(PB, SS, 96, -430), expr="feliz", olhar=(.7, 0))), sem=2.0, cad=2.4)
    def pose(t):
        if t < T(24.73): u = t - T(24.41); return _colo(expr="riso", olhar=(0, 0), amassa=.16 * math.exp(-max(0, u) * 9) * math.cos(max(0, u) * 30), cab=4 * sen(t * 8))
        u = .5 - .5 * math.cos((t - T(24.73)) * 11); a, b = alcance(PB, SS, -96, -330, -1, 1, agacha=76), alcance(PB, SS, 74 - 40 * u, -400 - 196 * u, 1, 1, agacha=76); return P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), agacha=76, expr="feliz", olhar=(0, .5 * (1 - u)), cab=5 * sen(t * 6))
    s_ = V(PB, 540, lambda t, d: 1660 - 260 * (1 - k01(t, 24.35, 24.42)) ** 2, SS, pose, sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        k = t < T(24.35); u = max(0, t - T(24.41)); _sofa(cr, 1.6 * math.exp(-u * 8) * math.cos(u * 26) if u > 0 else 0)
        if k: w.desenhar(cr, t, d); pipoca74(cr, w.pos(t, d)[0], 1700 - 430 - 10 + 110, 1.0, t, .3)
        else:
            s_.desenhar(cr, t, d); m = mao(cr, 1); y = s_.pos(t, d)[1]; pipoca74(cr, 540, y - 236, 1.0, t, 2.2 * math.exp(-u * 5) if u > 0 else .2); [fumaca(540 + l * 330, 1330, T(24.42), .4, 80, BEGE_C, 5, 30)(cr, t, d) for l in (-1, 1)]
            if t > T(24.73): circ(cr, *m, 40, PB["pele"], lw=10); graos74(cr, m[0], m[1] - 34, .9)
    return plano(_sala(), [f], cam=(540, 1130, 1.04), livre=True)


@pl(25.320, "magia_sobe:-28@25.36~0.5", "plic:-27@26.02", "pop:-28@26.30", cortes=[(25.97, (540, 1050, 1.92))])
def camufla_():                                                                 # o bege do sofa engole o bege dele: sobram os olhos e o balde; a pipoca sobe sozinha pra boca
    p = V(PB, 540, 1660, SS, lambda t: _colo(expr="feliz", olhar=(0, 0)), sem=2.0, anda=False, sombra=False); m = V(PB, 540, 1660, SS, lambda t: _colo(expr="feliz"), sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        _sofa(cr); y = 1760 - 1120 * ek(t, 25.35, 25.92); some = lambda cr, t, d: some74(cr, m, t, d, .10, (0, 0) if t < T(25.97) else (0, .8) if t < T(26.23) else (.3 * sen(t * 5), -.1), 0, 76)
        dois74(cr, p, some, t, d, y, "#FFFFFF", 18) if t < T(25.95) else some(cr, t, d); pipoca74(cr, 540, 1424, 1.0, t, .2); hx_, hy = m.cabeca(t, d)[:2]
        if t < T(25.95): brilho4(cr, 300, y, 60, (1, 1, 1), .9, t * 5); brilho4(cr, 790, y + 60, 44, (1, 1, 1), .9, -t * 5)
        for a in (26.04, 26.32): u = k01(t, a, a + .20); 0 < u < 1 and graos74(cr, 560 + 60 * sen(3.14 * u), 1210 + (hy + 76 * SS + 84 - 1210) * ease(u), 1.0)
    return plano(_sala(), [f], cam=(540, 1100, 1.22), livre=True)


@pl(26.660, "passos:-30@26.69~0.6", "ov_interruptor:-26@26.77", "cochicho:-31@26.83~0.4")
def procura_():                                                                 # a familia procura na frente dele: a mae olha longe, o Nino passa a lanterna, a Lara espia atras do encosto; os olhos acompanham
    p = V(PB, 540, 1660, SS, lambda t: _colo(expr="feliz"), sem=2.0, anda=False, sombra=False); m = V(MAE, 150, 1800, 1.12, lambda t: P(be=16, bd=118, ad=100, frente=(False, True), alcance=1.25, cab=10 * sen(t * 6), olhar=(-.9 if t < T(26.93) else .9, -.2), expr="surpreso"), sem=1.0, anda=False); n = V(N, 930, 1830, 1.12, lambda t: P(be=78 + 14 * sen(t * 7), ae=-10, bd=14, frente=(True, False), expr="pensativo", olhar=(-.9, .1)), sem=3.0, anda=False); l = V(LARA, 760, lambda t, d: 1560 - 205 * pop_(t, 26.78), 1.0, lambda t: P(expr="surpreso", olhar=(-.6 + 1.2 * k01(t, 26.90, 27.19), 0)), sem=4.0, anda=False, sombra=False)
    def f(cr, t, d):
        t > T(26.74) and l.desenhar(cr, t, d); _sofa(cr); some74(cr, p, t, d, .10, (.95 * sen((t - T(26.660)) * 7.5), .1), 0, 76); pipoca74(cr, 540, 1424, 1.0, t); m.desenhar(cr, t, d); hx_, hy = onde(n, t, -1, d); a = 3.1416 + .30 * sen(t * 7); lanterna74(cr, hx_, hy, 1.0, a); n.desenhar(cr, t, d)
    return plano(_sala(.25), [f], cam=(540, 1130, 1.04), livre=True)


@pl(27.350, "relogio_tique:-25@27.38~0.3", "disco_risca:-31@27.42~0.25", "noite_grilos:-32@27.80~0.6", "ov_batida:-25@27.88", cortes=[(27.86, None)])
def tres_horas_():                                                              # o ponteiro dispara, a janela anoitece, a familia corre de um lado pro outro... e ja tem cartaz de PROCURA-SE
    p = V(PB, 540, 1660, SS, lambda t: _colo(expr="feliz"), sem=2.0, anda=False, sombra=False); q = lambda x0, x1: (lambda t, d: x0 + (x1 - x0) * k01(t, 27.350, 27.86)); m = V(MAE, q(60, 980), 1800, 1.12, P(**dict(PEGA, expr="medo")), sem=1.0, corre=True, cad=3.4); n = V(N, q(1000, 120), 1850, 1.12, P(**dict(PEGA, expr="medo")), sem=3.0, corre=True, cad=3.4, vira=-1); bg = chapado("#3E9C94", "#2F837C")
    def f(cr, t, d):
        if t < T(27.86) - 1e-3: u = k01(t, 27.37, 27.83); _sala(u, 3 * u)(cr, t, d); _sofa(cr); some74(cr, p, t, d, .10, (.9 * sen(t * 20), 0), 0, 76); pipoca74(cr, 540, 1424, 1.0, t); m.desenhar(cr, t, d); n.desenhar(cr, t, d); return
        bg(cr, t, d); [poly(cr, [(q, 2000), (q + 420, -80), (q + 560, -80), (q + 140, 2000)], hexc("#4BAAA2"), stroke=False) for q in (-300, 200, 700)]; z = bate_(t, 27.86, .30, 18); procura74(cr, 540, 770, 1.30 * z, -.05, t + .3); riscos(540, 770, T(27.87), .25, 14, 640, 780, (1, 1, 1), 16)(cr, t, d)
    return plano(None, [cen(f, LN, .9)], cam=(540, 1130, 1.04) if False else C0, livre=True)


@pl(28.150, "boing:-24@28.22", "ov_batida:-26@28.22", "grito_abafado:-24@28.25~0.4", "pop:-27@28.26", cortes=[(28.39, (540, 1010, 1.66))])
def achou_():                                                                   # o Nino, cansado, senta no sofa: era o pai
    p = V(PB, 540, 1660, SS, lambda t: P(be=118, bd=118, ae=40, ad=40, agacha=76, expr="surpreso", olhar=(0, .2), cab=4 * sen(t * 30)) if t < T(28.39) else P(be=60, bd=60, ae=60, ad=60, agacha=76, expr="vergonha", olhar=(-.3, .8), cab=6), sem=2.0, anda=False, sombra=False); q = V(PB, 540, 1660, SS, lambda t: _colo(expr="feliz"), sem=2.0, anda=False, sombra=False)
    n = V(N, 540, lambda t, d: 1790 - 420 * (1 - k01(t, 28.150, 28.22)) ** 1.0 + (0 if t < T(28.22) else -150 * math.sin(3.14 * k01(t, 28.23, 28.39))), 1.10, lambda t: P(agacha=74, be=20, bd=20, expr="cansado", olhar=(0, .4)) if t < T(28.23) else P(agacha=74 if t > T(28.39) else 40, be=120, bd=120, ae=30, ad=30, expr="surpreso", olhar=(0, -.9 if t > T(28.39) else 0)), sem=3.0, anda=False, sombra=False)
    def f(cr, t, d):
        _sofa(cr); k = t > T(28.22); k and p.desenhar(cr, t, d); k or some74(cr, q, t, d, .10, (0, -.8), 0, 76); k or pipoca74(cr, 540, 1424, 1.0, t); k and chuva_pipoca74(cr, t, 28.18, 540, 1230); n.desenhar(cr, t, d)
        if k: t < T(28.39) and balao(cr, 830, 560, 200, 150, "AI!", (690, 900), pop_(t, 28.23), 150)
    return plano(_sala(1.0), [f], cam=(540, 1090, 1.06), livre=True)


# ==================================================================== 9. Tentamos pintar. De azul. De roxo. De bolinha. A tinta escorre e ele volta
QT = cen(quintal_tinta74, LN, .74)
PAZ, PRX, PBR = tinge(PF, AZUL), tinge(PF, ROXO), tinge(PF, "#F6F2FC")
CB = (VERM, AMAR, VERD, AZUL, ROXO, "#F2913D")


def _trio(t, lev=0.0):
    """mae de rolo, Nino de balde, Lara de pincel."""
    return (V(MAE, 540, 1860, 1.46, lambda t: P(be=46, ae=-112, bd=146 + 6 * sen(t * 9), ad=10, expr="bravo", olhar=(0, 0), peito=.4), sem=1.0, anda=False), V(N, 200, 1880, 1.36, lambda t: P(**dict(_maos(N, 1.36, 70, -330), expr="bravo", olhar=(0, 0))), sem=3.0, anda=False), V(LARA, 850, 1880, 1.30, lambda t: P(be=46, ae=-112, bd=166 + 5 * sen(t * 11), ad=-8, expr="riso", olhar=(0, 0)), sem=4.0, anda=False))


@pl(28.600, "passos:-29@28.64~0.4", "ov_corte:-26@29.04~0.3", "torcida:-33@29.06~0.5", cortes=[(29.00, C0)])
def pintar_():                                                                  # quintal forrado, familia de chapeu de jornal cercando o pai; corte: os tres pintores em pose
    p = V(PB, 540, 1740, 1.16, lambda t: P(be=26, bd=26, expr="medo", olhar=(.9 * sen(t * 8), .2), cab=4 * sen(t * 12)), sem=2.0, anda=False); m = V(MAE, lambda t, d: -120 + 230 * ease(k01(t, 28.614, 28.86)), 1800, 1.10, lambda t: P(be=16, bd=84 + 8 * sen(t * 10), ad=10, expr="bravo", olhar=(.9, 0)), sem=1.0, cad=2.4); n = V(N, lambda t, d: 1160 - 250 * ease(k01(t, 28.614, 28.86)), 1840, 1.10, lambda t: P(**dict(_maos(N, 1.10, 60, -270), expr="bravo", olhar=(-.9, -.1))), sem=3.0, cad=2.4)
    tr_ = _trio(0); rs = raios("#F2913D", "#F7A85C", 540, 900, .5)
    def f(cr, t, d):
        if t < T(29.00) - 1e-3:
            QT(cr, t, d); p.desenhar(cr, t, d); m.desenhar(cr, t, d); hx_, hy = mao(cr, 1); rolo74(cr, hx_, hy, .9, .3, AZUL); circ(cr, hx_, hy, 36, MAE["pele"], lw=10); chapeu74(cr, m, t, d); n.desenhar(cr, t, d); x = n.pos(t, d)[0]; balde74(cr, x, 1840 - 200, .74, "#E2553F", ROXO, 0, False); chapeu74(cr, n, t, d); [circ(cr, *mao(cr, l), 32, N["pele"], lw=9) for l in ()]; return
        rs(cr, t, d); cr.save(); cr.translate(0, 300 * (1 - min(1.04, pop_(t, 28.97)))); m_, n_, l_ = tr_
        m_.desenhar(cr, t, d); hx_, hy = mao(cr, 1); rolo74(cr, hx_, hy, 1.25, .12, AZUL); circ(cr, hx_, hy, 48, MAE["pele"], lw=11); chapeu74(cr, m_, t, d); l_.desenhar(cr, t, d); hx_, hy = mao(cr, 1); pincel74(cr, hx_, hy, 1.2, .25, VERM); circ(cr, hx_, hy, 40, LARA["pele"], lw=10); chapeu74(cr, l_, t, d); n_.desenhar(cr, t, d); balde74(cr, 200, 1880 - 240, 1.02, "#E2553F", ROXO, 0, False); [circ(cr, 200 + l * 92, 1880 - 330, 40, N["pele"], lw=10) for l in (-1, 1)]; chapeu74(cr, n_, t, d); cr.restore()
        pisca([(780, 420), (300, 640), (1000, 900)], T(29.06), .3, 60)(cr, t, d)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


@pl(29.650, "respingo:-26@29.69~0.3", "vassoura:-27@29.71~0.55")
def azul_():                                                                    # o rolo desce e ele vai ficando azul
    k = lambda t: P(be=8, bd=8, expr="medo" if t < T(30.01) else "surpreso", olhar=(.2 * sen(t * 9), .9 if t > T(29.85) else -.8)); a, b = V(PAZ, 540, 1840, 1.62, k, sem=2.0, anda=False), V(PB, 540, 1840, 1.62, k, sem=2.0, anda=False)
    def f(cr, t, d):
        y = 660 + 1240 * k01(t, 29.69, 30.32); dois74(cr, a, b, t, d, y, AZUL, 14); x = 540 + 170 * sen((t - T(29.650)) * 17); gotas(x, y, T(29.71), 6, 420, .4, AZUL, 18, sai=.1)(cr, t, d); cr.save(); cr.translate(x, y + 330); braco_entra(cr, -900, 420, 0, 60, MAE["camisa"], MAE["pele"], 104, .7); rolo74(cr, 0, 40, 1.55, 0, AZUL); circ(cr, 0, 60, 58, MAE["pele"], lw=11); cr.restore()
    return plano(QT, [f], cam=C0, livre=True)


@pl(30.370, "whoosh:-27@30.39~0.25", "respingo:-22@30.51~0.4", "tchibum:-29@30.51~0.4", "respingo:-29@30.88~0.3", cortes=[(30.75, (560, 860, 1.75))])
def roxo_():                                                                    # o Nino joga o balde: roxo inteiro; ele cospe um esguicho
    a, b = V(PAZ, 640, 1780, 1.36, P(be=14, bd=14, expr="surpreso", olhar=(-.9, 0)), sem=2.0, anda=False), V(PRX, 640, 1780, 1.36, lambda t: P(be=40, bd=40, ae=-10, ad=-10, expr="cansado", olhar=(0, 0), cab=4 * sen(t * 6)), sem=2.0, anda=False); n = V(N, 150, 1840, 1.20, lambda t: P(**dict(_maos(N, 1.20, 60 + 90 * ek(t, 30.38, 30.48), -300 - 40 * ek(t, 30.38, 30.48)), expr="bravo", inclina=10 * ek(t, 30.38, 30.48), olhar=(.9, 0))), sem=3.0, anda=False)
    def f(cr, t, d):
        u = k01(t, 30.39, 30.53); (a if t < T(30.52) else b).desenhar(cr, t, d); n.desenhar(cr, t, d); hx_, hy = mao(cr, 1); balde74(cr, hx_ + 10, hy + 70, .86, "#E2553F", ROXO, 1.15 * ek(t, 30.38, 30.48), False); chapeu74(cr, n, t, d)
        if 0 < u < 1:
            h = min(1, u * 1.6); x0, y0 = hx_ + 60, hy + 20; x1 = x0 + 60 + (700 - x0) * u; q = [(x0, y0 + 60 * h), (x0 + (x1 - x0) * .5, y0 - 110 * h), (x1, y0 - 210 * h), (x1 + 50 * h, y0 - 130 * h), (x1 + 10 * h, y0 - 70 * h), (x1 + 70 * h, y0 + 20 * h), (x1 - 10, y0 + 90 * h), (x0 + (x1 - x0) * .5, y0 + 120 * h)]; C74._suave(cr, q); B.fill_stroke(cr, hexc(ROXO), lw=12); [circ(cr, x1 + 60 + 40 * i, y0 - 150 * h + 90 * i, 20 - 4 * i, hexc(ROXO), lw=8) for i in range(3)]
        tapa_tinta(cr, 640, 1080, 420, ROXO, t, 30.51, .24, .5); v = t - T(30.79)
        if v > 0: x, y = b.cabeca(t, d)[:2]; [ellipse(cr, x + 30 + 330 * w, y + 84 - 300 * w + 520 * w * w, 21, 17, hexc(ROXO), lw=7) for i in range(9) for w in [(v * 3.3 - i * .06)] if 0 < w < 1]; [linha(cr, [(x + q, y + 60 + 420 * w), (x + q, y + 100 + 420 * w)], esc(hexc(ROXO), .1), 17) for i, q in enumerate((-120, -50, 70, 130)) for w in [(t * 1.4 + i * .27) % 1]]
    return plano(QT, [f], cam=(540, 1100, 1.04), livre=True)


def _bolas(cr, x, y, s, n, t=None, a=0.0, cab=None):
    """bolinhas coloridas em cima do corpo; (x, y) = pes. com t, elas brotam uma a uma a partir de a."""
    for i in range(n): k = 1 if t is None else pop_(t, a + i * .013); X_, Y_ = x + (((i * 97) % 430) - 215) * s, y - (30 + (i * 211) % 730) * s; k > .02 and circ(cr, X_, Y_, (27 + 10 * (i % 3)) * s * k, hexc(CB[i % 6]), stroke=False)
    if cab: cr.set_operator(cairo.OPERATOR_CLEAR); [circ(cr, cab[0] + l * 50 * s, cab[1] + 6 * s, 56 * s, (1, 1, 1), stroke=False) for l in (-1, 1)]; ellipse(cr, cab[0], cab[1] + 74 * s, 60 * s, 30 * s, (1, 1, 1), stroke=False); cr.set_operator(cairo.OPERATOR_OVER)      # os olhos e a boca ficam limpos


@pl(31.130, "plic:-24@31.16", "plic:-24@31.22", "plic:-24@31.30", "plic:-24@31.38", "brilho:-29@31.57~0.35", cortes=[(31.55, (540, 900, 1.62))])
def bolinha_():                                                                 # a Lara carimba bolinha de toda cor; ele ate gosta
    p = V(PBR, 500, 1780, 1.30, lambda t: P(be=14, bd=14, expr="surpreso", olhar=(.8, .3)) if t < T(31.55) else P(**dict(CINTURA, expr="feliz", olhar=(0, 0), cab=6 * sen(t * 10))), sem=2.0, anda=False); l = V(LARA, 900, 1830, 1.14, lambda t: P(be=100 + 34 * abs(sen((t - T(31.130)) * 38)), ae=-6, bd=16, frente=(True, False), expr="riso", olhar=(-.9, -.3)), sem=4.0, anda=False)
    def f(cr, t, d):
        p.desenhar(cr, t, d); por_cima74(cr, p, t, d, lambda cr: _bolas(cr, 500, 1780, 1.30, 34, t, 31.14, p.cabeca(t, d))); l.desenhar(cr, t, d); hx_, hy = mao(cr, -1); pincel74(cr, hx_, hy, 1.0, -1.2, VERM); circ(cr, hx_, hy, 34, LARA["pele"], lw=9); chapeu74(cr, l, t, d); t > T(31.55) and pisca([(260, 640), (800, 560), (820, 1080)], T(31.57), .32, 46)(cr, t, d)
    return plano(QT, [f], cam=(560, 1100, 1.04), livre=True)


@pl(31.980, "chuveiro:-26@32.03~0.7", "tchibum:-29@32.57~0.4", cortes=[(32.49, (540, 1560, 1.95))])
def escorre_():                                                                 # a tinta escorre inteira pra poca e o bege aparece por baixo
    q = lambda t: P(be=16, bd=16, expr="surpreso" if t < T(32.31) else "cansado", olhar=(0, .9)); a, b = V(PB, 540, 1740, 1.24, q, sem=2.0, anda=False), V(PBR, 540, 1740, 1.24, q, sem=2.0, anda=False)
    def bol(cr, t, d): b.desenhar(cr, t, d); por_cima74(cr, b, t, d, lambda cr: _bolas(cr, 540, 1740, 1.24, 34, None, 0, b.cabeca(t, d)))
    def f(cr, t, d):
        y = 700 + 1080 * k01(t, 32.02, 32.53) ** 1.2; poca_tinta74(cr, 540, 1756, .30 + .85 * k01(t, 32.16, 33.02), (AZUL, ROXO, VERM, AMAR), t); dois74(cr, a, bol, t, d, y, None, 34)
        if t < T(32.53): por_cima74(cr, a, t, d, lambda cr: [B._tubo(cr, [(x, y - 40), (x, y + 50 + 46 * abs(sen(i * 2.1 + t * 5)))], 52, hexc(CB[i % 6])) for i, x in enumerate(range(330, 770, 54))])
        else: [ellipse(cr, 540 + 300 * sen(i * 2.4) * (.5 + w * .5), 1756 + 40 * sen(i * 1.7) - 70 * math.sin(3.14 * w), 17, 21, hexc(CB[i % 6]), lw=7) for i in range(7) for w in [(t * 2.1 + i * .37) % 1]]; [linha(cr, [(540 + z, 1500 + 200 * w), (540 + z, 1540 + 200 * w)], hexc(CB[(i + 2) % 6]), 17) for i, z in enumerate((-96, -58, 52, 92)) for w in [(t * 1.9 + i * .3) % 1]]
    return plano(QT, [f], cam=(540, 1090, 1.04), livre=True)


def _manchado(cr, v, t, d, sem=0.0):
    """a pessoa respingada da tinta que era pro pai."""
    v.desenhar(cr, t, d); x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; por_cima74(cr, v, t, d, lambda cr: [borrao74(cr, x + a * s, y + b * s, r * s, CB[int(i + sem) % 6], 1, i + sem, 26, 5, False) for i, (a, b, r) in enumerate(((-84, -50, 44), (76, 62, 40), (20, 250, 70), (-70, 330, 56), (60, 440, 50)))]); chapeu74(cr, v, t, d)


@pl(33.060, "ov_corrida:-31@33.08~0.3", "apito_triste:-26@33.23~0.45", "plic:-27@33.56", cortes=[(33.41, C0)])
def volta_():                                                                   # ele: bege de novo. a familia: pintada da cabeca aos pes
    p = V(PB, 540, 1720, 1.20, lambda t: P(**dict(OMBROS, expr="cansado", olhar=(0, 0))), sem=2.0, anda=False); fam = (V(MAE, 170, 1800, 1.12, P(be=10, bd=10, expr="surpreso", olhar=(.9, 0)), sem=1.0, anda=False), V(N, 910, 1830, 1.12, P(be=10, bd=10, expr="surpreso", olhar=(-.9, -.2)), sem=3.0, anda=False))
    c = (V(MAE, 540, 1900, 1.60, lambda t: P(be=8, bd=8, expr="cansado", olhar=(0, 0)), sem=1.0, anda=False), V(N, 190, 1890, 1.46, lambda t: P(be=8, bd=8, expr="cansado", olhar=(0, 0)), sem=3.0, anda=False), V(LARA, 890, 1890, 1.40, lambda t: P(be=8, bd=8, expr="neutro", olhar=(0, 0)), sem=4.0, anda=False)); bg = chapado("#8FD3F2", "#6DB9E0")
    def f(cr, t, d):
        if t < T(33.41) - 1e-3: QT(cr, t, d); poca_tinta74(cr, 540, 1740, 1.15, (AZUL, ROXO, VERM, AMAR), t); p.desenhar(cr, t, d); [_manchado(cr, v, t, d, i * 2) for i, v in enumerate(fam)]; return
        bg(cr, t, d); [_manchado(cr, v, t, d, i * 2) for i, v in enumerate(c)]
        for i, v in enumerate(c): x, y = v.cabeca(t, d)[:2]; w = (t * 1.3 + i * .33) % 1; ellipse(cr, x + 60, y + 170 + 420 * w * w, 15, 21, hexc(CB[i * 2]), lw=6)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


# ==================================================================== 10. A regra e clara: do bege ninguem sai ate a proxima virada
@pl(33.850, "pagina:-26@33.87~0.3", "encaixe:-23@34.44", "chaves:-29@34.51~0.3", cortes=[(34.37, (770, 892, 2.0))])
def regra_():                                                                   # o livro das cores: cada uma traz uma coisa; a do bege nao traz nada e tem cadeado
    bg = raios("#5B4AA8", "#6A58BC", 540, 900, .3)
    def f(cr, t, d):
        bg(cr, t, d); z = bate_(t, 33.854, .10, 14); k = 0 if t < T(34.40) else bate_(t, 34.41, .55, 17); livro74(cr, 540, 860, 1.02 * z, k, t); t > T(34.40) and riscos(785, 800, T(34.42), .22, 12, 170, 250, (1, .92, .55), 13)(cr, t, d)
        if t < T(34.37): q = ek(t, 33.90, 34.13); maozona(cr, 1010 - 60 * q + 5 * sen(t * 20), 1500 - 260 * q, .80, 2.62, JV["pele"], JV["camisa"], (1.45, .08, .05, .05), .3, 1, 900, (0, .02, .05, .10))
    return plano(None, [f], cam=(540, 900, 1.0), livre=True)


POC = cen(poco74, LN, .8)


@pl(34.960, "arrasta" if False else "risco_caneta:-29@35.11~0.3", "risco_caneta:-29@35.57~0.3", "assobio_mao:-31@36.00~0.2", "linha_puxao:-27@35.98~0.25", "impacto:-25@36.22~0.3", "puf_penas:-28@36.24~0.3", cortes=[(35.46, (540, 960, 1.28)), (35.96, (540, 1270, 1.32))])
def poco_():                                                                    # ele escala a parede do poco bege; escorrega e volta pro fundo
    y = lambda t: 1650 - 640 * k01(t, 34.960, 35.91) + 10 * sen(t * 22) if t < T(35.96) else 1010 + 690 * k01(t, 35.98, 36.21) ** 2
    s_ = V(PB, 540, lambda t, d: y(t), .98, lambda t: P(be=132 + 34 * sen(t * 15), bd=132 - 34 * sen(t * 15), ae=20, ad=20, quadril=6 * sen(t * 15), agacha=16 + 14 * sen(t * 15)) if t < T(35.96) else P(be=160, bd=160, ae=10, ad=10, expr="medo"), costas=True, sem=2.0, anda=False, sombra=False); c = V(PB, 540, 1700, .98, lambda t: P(agacha=140, be=30, bd=30, ae=-20, ad=-20, expr="tonto", cab=8 * sen(t * 9)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(35.96): [linha(cr, [(540 + l * 130 + q, 1300 - i * 150), (540 + l * 130 + q - 6, 1370 - i * 150)], (.50, .38, .25), 8) for i in range(6) for l in ((-1, 1)[i % 2],) for q in (-22, 0, 22) if 1300 - i * 150 > y(t) - 620]
        if T(35.96) <= t < T(36.21): [linha(cr, [(540 + l * 130 + q, 300), (540 + l * 130 + q, y(t) - 700)], (.50, .38, .25), 9) for l in (-1, 1) for q in (-24, 0, 24)]
        (s_ if t < T(36.21) else c).desenhar(cr, t, d); [fumaca(540 + l * 190, 1690, T(36.21), .5, 130, BEGE_C, 7, 40)(cr, t, d) for l in (-1, 1)]; t > T(36.24) and estrelas_tonto(lambda t, d: (540, c.cabeca(t, d)[1] - 130), T(36.24), r=120)(cr, t, d)
    return plano(POC, [f], cam=(540, 960, 1.0), livre=True)


@pl(36.560, "canarinho:-31@36.64~0.6", "encaixe:-25@37.38", "suspiro:-27@37.64~0.4", cortes=[(37.33, (540, 682, 1.24)), (37.59, (540, 1400, 1.80))])
def proxima_():                                                                 # a laje de dia, festa murcha; ele senta embaixo do placar e espera: 358... 357
    p = V(PB, 540, 1790, 1.12, lambda t: P(**dict(_maos(PB, 1.12, 90, -330, agacha=140), agacha=140, expr="cansado", olhar=(0, -.9 if t < T(37.59) else 0), cab=3 * sen(t * 4))), sem=2.0, anda=False)
    def f(cr, t, d): u = t - T(37.37); placar74(cr, 540, 790, .98, 358 if u < 0 else 357, t); festa_murcha74(cr, t); p.desenhar(cr, t, d); 0 < u < .25 and riscos(500, 800, T(37.37), .22, 12, 260, 360, (1, .8, .5), 14)(cr, t, d); t > T(37.59) and [rrect(cr, 540 + 190 * sen(i * 2.4 + t), 900 + 520 * ((t * .5 + i * .23) % 1), 24, 14, 3, hexc(CB[i % 6]), stroke=False) for i in range(6)]
    return plano(cen(lambda cr, t, d: laje74(cr, t, d, True), LN, .74), [f], cam=(540, 1090, 1.06), livre=True)


# ==================================================================== 11. Eu perguntei: "Pai, por que voce nao comprou uma roupa nova?" Ele mudou de assunto
LAV = cen(lavanderia74, LN, .74)


def _passando(cr, t, d, p, n, ix, queima=0.0):
    """o pai passa a roupa de todo mundo; o Nino em cima da maquina."""
    maquina74(cr, 180, 1690, 1.0, t); n.desenhar(cr, t, d); p.desenhar(cr, t, d); hx_, hy = mao(cr, 1); tabua74(cr, 770, 1400, .85, "#8E7CC9"); cr.new_path(); cr.move_to(600, 1376); cr.line_to(930, 1376); cr.line_to(944, 1580); cr.line_to(590, 1580); cr.close_path(); B.fill_stroke(cr, hexc(VERM), lw=12); [circ(cr, 767, q, 10, (1, 1, 1), lw=5) for q in (1430, 1490, 1550)]; linha(cr, [(767, 1384), (767, 1576)], esc(hexc(VERM), .2), 7)
    if queima > 0: ellipse(cr, ix, 1384, 110 * queima, 26 * queima, hexc("#5A2A22"), stroke=False)
    ferro74(cr, ix, 1376, .86); circ(cr, hx_, hy, 36, p.L["pele"], lw=10); [rrect(cr, 440, 1660 - i * 48, 150, 46, 14, hexc(c), lw=9) for i, c in enumerate((TURQ, "#F2679B", AMAR, VERD, ROXO))]


@pl(37.870, "maquina:-31@37.90~0.9", "vapor" if False else "ov_sopro:-30@38.01~0.3", "ov_sopro:-30@38.52~0.3", cortes=[(38.40, (250, 1040, 1.90))])
def passa_():                                                                   # ele passa a roupa colorida de todo mundo; o Nino, na maquina de lavar, pensa
    ix = lambda t: 760 + 100 * sen((t - T(37.883)) * 8); p = V(PB, 770, 1700, 1.16, lambda t: (lambda q: P(be=20, bd=q[0], ad=q[1], frente=(False, True), expr="calmo" if False else "feliz", olhar=(-.1, .9), cab=3 * sen(t * 8)))(alcance(PB, 1.16, ix(t) - 770 - 20, 1376 - 128 - 1700, 1, 1)), sem=2.0, anda=False)
    n = V(N, 180, 1376, 1.08, lambda t: P(agacha=74, be=16, bd=70, ad=128, frente=(False, True), expr="pensativo", olhar=(.9, .1), cab=5 * sen(t * 4)), sem=3.0, anda=False, sombra=False)
    def f(cr, t, d): _passando(cr, t, d, p, n, ix(t)); [vapor(ix(t) + 60, 1360, T(a), 2, 90, 230, 20)(cr, t, d) for a in (37.95, 38.46)]
    return plano(LAV, [f], cam=(540, 1090, 1.04), livre=True)


@pl(38.960, "ov_fosforo:-27@39.44~0.4", "fritura:-28@39.47~0.3", cortes=[(39.39, (750, 1130, 1.72))])
def pergunta_():                                                                # o Nino pergunta; o ferro para em cima da camisa e queima
    p = V(PB, 770, 1700, 1.16, lambda t: (lambda q: P(be=20, bd=q[0], ad=q[1], frente=(False, True), expr="surpreso", olhar=(-.9 if t < T(39.39) else 0, 0), cab=0))(alcance(PB, 1.16, 0, 1376 - 128 - 1700, 1, 1)), sem=2.0, anda=False)
    n = V(N, 180, 1376, 1.08, lambda t: P(agacha=74, be=40, ae=-20, bd=60 + 20 * sen(t * 9), ad=30, expr="triste", olhar=(.9, 0), cab=4 * sen(t * 7)), sem=3.0, anda=False, sombra=False, fala=1.0)
    def f(cr, t, d):
        k = k01(t, 39.42, 39.67); _passando(cr, t, d, p, n, 780, k); t > T(39.39) and [fumaca(740 + q, 1340, T(39.40 + i * .08), .7, 90, "#8A8494", 6, 420)(cr, t, d) for i, q in enumerate((0, 60, -40))]
    return plano(LAV, [f], cam=(260, 1010, 2.1), livre=True)


@pl(39.690, "porta_abre:-28@39.71~0.3", "brilho:-30@39.76~0.3", "asas_passaro:-29@40.22~0.4", cortes=[(40.08, (790, 720, 1.80))])
def armario_():                                                                 # o guarda-roupa: o lado de todo mundo nao fecha; o dele tem uma camisa so, remendada, e uma traca
    n = V(N, 540, 1860, 1.06, lambda t: P(be=20, bd=96 + 8 * sen(t * 12), ad=0, dedo=(False, True), olhar=(.9, 0)), costas=True, sem=3.0, anda=False)
    def f(cr, t, d):
        t < T(40.08) and n.desenhar(cr, t, d); u = k01(t, 40.17, 40.63)
        if t > T(40.08): traca74(cr, 850 + 90 * sen(u * 9) - 40 * u, 700 - 260 * u, 1.35, t)
    return plano(cen(roupeiro74, LN, .74), [f], cam=(540, 1010, 1.0), livre=True)


@pl(40.630, "ov_pisca:-27@40.69", "pop:-28@40.67")
def nova_():                                                                    # o olho do Nino aparece pelo buraco da camisa velha
    v = V(N, 540, lambda t, d: 1985 - 70 * (1 - pop_(t, 40.61)), 2.15, lambda t: P(expr="triste", olhar=(.5 * sen(t * 6), -.1), cab=5 * sen(t * 5)), sem=3.0, anda=False, sombra=False); bg = chapado("#8BACE2", "#7A9ED9"); PT = [(540 + (350 + 40 * sen(i * 2.9)) * math.cos(i * .3927), 960 + (360 + 34 * sen(i * 4.3)) * sen(i * .3927)) for i in range(16)]
    def f(cr, t, d):
        bg(cr, t, d); fininho(v, .55)(cr, t, d); cr.save(); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.new_path(); cr.rectangle(-300, -300, 1700, 2600); cr.move_to(*PT[0]); [cr.line_to(*q) for q in PT[1:]]; cr.close_path(); cr.set_source_rgb(*hexc(BEGE)); cr.fill(); cr.restore()
        [linha(cr, [PT[i], (PT[i][0] + 46 * math.cos(i * .3927 + .3), PT[i][1] + 46 * sen(i * .3927 + .3))], esc(hexc(BEGE), .30), 8) for i in range(16)]; cr.new_path(); cr.move_to(*PT[0]); [cr.line_to(*q) for q in PT[1:]]; cr.close_path(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(13); cr.stroke()
        [linha(cr, [(q, -60), (q + 14, 420 if 200 < q < 900 else 2000)], esc(hexc(BEGE), .07), 9) for q in range(-40, 1200, 120)]; linha(cr, [(150, -60), (150, 2000)], esc(hexc(BEGE), .22), 11); [(circ(cr, 84, q, 34, cla(hexc(BEGE), .35), lw=11), [circ(cr, 84 + a, q + b, 5, B.LINHA, stroke=False) for a in (-9, 9) for b in (-9, 9)]) for q in (420, 900, 1380)]
        cr.save(); cr.translate(860, 1420); cr.rotate(-.10); rrect(cr, -110, -96, 220, 192, 8, esc(hexc(BEGE), .20), lw=11); [linha(cr, [(q, y - 20), (q, y + 20)], B.LINHA, 8) for q in (-80, -28, 28, 80) for y in (-96, 96)]; cr.restore()
    return plano(None, [f], cam=C0, livre=True)


@pl(41.230, "flip_celular:-24@41.34", "whoosh:-29@41.33~0.2", "assobio_mao:-28@41.68~0.45", cortes=[(41.63, (450, 1190, 1.40))])
def assunto_():                                                                 # ele vira o balao: o assunto agora e o calor
    n = V(N, 260, 1780, 1.30, lambda t: P(be=30, bd=40 + 14 * sen(t * 10), ad=30, expr="triste", olhar=(.9, -.5)) if t < T(41.63) else P(**dict(CRUZA, expr="cansado", olhar=(0, 0))), sem=3.0, anda=False); p = V(PB, 800, 1740, 1.28, lambda t: P(be=150 - 10 * ek(t, 41.33, 41.45), ae=-10, bd=20, expr="medo", olhar=(-.4, -.9)) if t < T(41.48) else P(be=20, bd=70, ad=120 + 26 * sen(t * 24), frente=(False, True), expr="feliz", olhar=(.8, -.8)), sem=2.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); p.desenhar(cr, t, d); u = ek(t, 41.32, 41.47); z = math.cos(3.1416 * u); k = u < .5; cr.save(); cr.translate(520, 560); cr.scale(max(.03, abs(z)), 1); cr.translate(-520, -560); x, y = (n if k else p).cabeca(t, d)[:2]
        balao(cr, 520, 560, 400, 230, "E A SUA|ROUPA NOVA?" if k else "E ESSE CALOR,|HEIN?", (x + (120 if k else -110), y - 120), 1.0, 90, (1, 1, 1) if k else hexc("#FFE27A")); cr.restore()
        if t > T(41.63): x, y = p.cabeca(t, d)[:2]; notas(x - 150, y - 30, 4, "#5A4F80", 200, 300)(cr, t, d)
    return plano(LAV, [f], cam=(540, 1080, 1.04), livre=True)


# ==================================================================== 12. Ai caiu uma notinha do bolso dele
@pl(42.270, "papel_amassa:-27@42.42~0.25", "queda_folhas:-29@42.72~0.3", "passos:-30@42.63~0.3", cortes=[(42.65, (540, 1090, 1.04))])
def caiu_():                                                                    # do bolso de tras escapa um papel; ele sai andando e nem ve
    p = V(PB, 540, lambda t, d: 1720 if t < T(42.65) else 1720 - 120 * k01(t, 42.65, 42.90), lambda t, d: 1.30 if t < T(42.65) else 1.30 - .14 * k01(t, 42.65, 42.90), P(be=14, bd=14), costas=True, sem=2.0, fundo_z=True, cad=2.2)
    def f(cr, t, d):
        p.desenhar(cr, t, d); s_ = p.s(t, d); y = p.pos(t, d)[1]; bx, by = 540 + 62 * s_, y - 282 * s_
        if t < T(42.65):
            u = ease(k01(t, 42.29, 42.44)); v = k01(t, 42.44, 42.65); bol = lambda: (poly(cr, [(bx - 50, by - 6), (bx + 50, by - 6), (bx + 46, by + 84), (bx, by + 104), (bx - 46, by + 84)], esc(PB["calca"], .06), lw=9), linha(cr, [(bx - 44, by + 14), (bx + 44, by + 14)], esc(PB["calca"], .25), 6)); v > 0 and bol()
            notinha74(cr, bx + 14 * u + 70 * v, by + 30 - 112 * u + 250 * v * v, .74, .10 + .2 * u + 1.2 * v, .3 * sen(t * 9)); v > 0 or bol()
        else: u = k01(t, 42.65, 42.96); notinha74(cr, bx + 120 * sen(u * 6), 1420 + 330 * u, 1.0, .7 * sen(u * 6 + 1), sen(u * 12))
    return plano(LAV, [f], cam=(600, 1350, 2.5), livre=True)


@pl(42.900, "queda_folhas:-28@42.93~0.4", "plic:-27@43.38", cortes=[(43.36, (560, 1180, 1.42))])
def notinha_():                                                                 # a notinha pousa do lado do tenis verde do Nino
    n = V(N, 300, 1300, 2.7, lambda t: P(be=8, bd=8, olhar=(.3, .9)), sem=3.0, anda=False)
    def f(cr, t, d):
        S.piso(cr, 900, "#6FB7C9", "#5FA6B9", 260, 190, 6); fininho(n, .5)(cr, t, d); u = ease(k01(t, 42.900, 43.36)); x, y = 740 + 170 * sen(u * 7) * (1 - u), 260 + 1000 * u; ellipse(cr, 740, 1330, 130 * u + 10, 24 * u + 3, (.13, .07, .26), stroke=False, alfa=.22); notinha74(cr, x, y, 1.9, .5 * sen(u * 7 + 1) * (1 - u) + .12, (1 - u) * sen(u * 14) + .15)
    return plano(chapado("#FDF0C8", "#F6DD9C"), [f], cam=C0, livre=True)


NOTA = [("1 VESTIDO", False), ("1 TÊNIS", False), ("1 LAÇO", False), ("1 CAMISA", True)]
@pl(43.740, "papel_amassa:-26@43.76~0.4", "ov_corrida:-32@43.83~0.3")
def pega_():                                                                    # ele abre a notinha: LOJA DA ESQUINA
    bg = raios("#6E55C4", "#8069D2", 540, 900, .3)
    def f(cr, t, d):
        bg(cr, t, d); k = .22 + .56 * ek(t, 43.76, 44.02); y = 420; nota74(cr, 540, y, 1.35, .02 * sen(t * 6), NOTA, k, 0, t); h = (190 + 118 * 4 + 60) * k * 1.35; rrect(cr, 540 - 420, y + h - 40, 840, 74, 36, hexc("#EFEBDD"), lw=12)
        for l in (-1, 1): braco_entra(cr, 540 + l * 760, 2050, 540 + l * 392, y + h + 10, N["camisa"], N["pele"], 108, .60)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 13. Um vestido pra minha mae. Um tenis pra mim. Um laco pra Lara
LOJ, LOJ2 = cen(loja74, LN, .74), cen(lambda cr, t, d: loja74(cr, t, d, False), LN, .74)
def tira74(cr, t, a, txt, x=540, y=300, s=1.0):
    """a linha da notinha, colada no alto da cena."""
    k = pop_(t, a); cr.save(); cr.translate(x, y - 60 * (1 - min(1, k))); cr.rotate(-.03); cr.scale(s * max(.02, k), s * max(.02, k)); n = 9; w = 330; poly(cr, [(-w + 8, -74 + 12), (w + 8, -74 + 12), (w + 8, 86), (-w + 8, 86)], (.13, .07, .26), stroke=False, alfa=.2); poly(cr, [(-w, -74), (w, -74)] + [(w - i * 2 * w / (2 * n), 74 + (16 if i % 2 else -2)) for i in range(2 * n + 1)], hexc("#FFFEF8"), lw=12); texto(cr, txt, 0, 36, 104, B.LINHA); cr.restore()


@pl(44.170, "chaves:-30@44.21~0.25", "brilho:-27@44.36~0.4", "registro:-29@44.21~0.3")
def vestido_():                                                                 # dia 30, na loja: ele pega o vestido turquesa
    p = V(PAI, 440, 1780, 1.36, lambda t: (lambda q: P(be=30, ae=-90, bd=q[0], ad=q[1], frente=(True, True), expr="riso" if t > T(44.36) else "feliz", olhar=(.9, -.1), cab=5 * sen(t * 8)))(alcance(PAI, 1.36, 232, 920 - 1780, 1, 1)), sem=2.0, anda=False)
    def f(cr, t, d): p.desenhar(cr, t, d); hx_, hy = mao(cr, 1); r = .10 * sen(t * 7); roupa74(cr, hx_ + 8, hy + 104, 1.0, "vestido", TURQ, r); circ(cr, hx_, hy, 42, PAI["pele"], lw=10); pisca([(hx_ + 150, hy + 180), (hx_ - 130, hy + 420), (hx_ + 170, hy + 520)], T(44.34), .3, 56)(cr, t, d); tira74(cr, t, 44.23, "1 VESTIDO")
    return plano(LOJ2, [f], cam=(560, 1060, 1.04), livre=True)


@pl(44.820, "whoosh:-29@44.83~0.3", "palmas:-28@44.86~0.6", "festa_amb:-33@44.83~0.7", cortes=[(45.15, (540, 1020, 1.72))])
def mae_():                                                                     # na festa ela roda; ele, de bege, aplaude atras
    g = girando(MT, 500, 1740, 1.26, 44.80, 45.13, 1.0, lambda t: P(be=72, bd=72, ae=10, ad=10, expr="riso", cab=5 * sen(t * 8)), sem=1.0); p = V(PF, 860, 1650, 1.04, lambda t: P(be=70, bd=70, ae=80 + 26 * sen(t * 34), ad=80 + 26 * sen(t * 34), frente=(True, True), expr="riso", olhar=(-.8, 0)), sem=2.0, anda=False)
    return plano(LAJE, [lambda cr, t, d: papelada(500, 640, T(44.820), 24, 800, dur=2.0)(cr, t, d), p, g], cam=(540, 1110, 1.06), livre=True)


@pl(45.490, "caixa" if False else "tomada:-26@45.55", "pop:-24@45.64", "brilho:-29@45.69~0.3")
def tenis_():                                                                   # a caixa abre e o tenis verde pula
    bg = raios("#F2A72E", "#F7BC55", 540, 1000, .5)
    def f(cr, t, d):
        bg(cr, t, d); u = max(0, t - T(45.59)); k = pop_(t, 45.59); ellipse(cr, 540, 1560, 470, 60, (.13, .07, .26), stroke=False, alfa=.2); poly(cr, [(170, 1180), (910, 1180), (880, 1130), (200, 1130)], hexc("#B34A2E"), lw=13)
        if k > 0: [tenis74(cr, 540 + l * 150, 1180 - 330 * k + 16 * sen(t * 13 + l), 1.35, "#7BE04A", l * .16 - .05, 1 if l > 0 else -1) for l in (-1, 1)]; B._bolhas(cr, [(240 + i * 100, 1180 - 18 * (i % 2), 74) for i in range(7)], hexc("#FBE9F2"))
        rrect(cr, 150, 1180, 780, 380, 16, hexc("#E2553F"), lw=14); rrect(cr, 330, 1290, 420, 150, 20, (1, 1, 1), lw=11); texto(cr, "Nº 34", 540, 1402, 112, B.LINHA); y = 1110 - 900 * u + 900 * u * u if u > 0 else 1110; cr.save(); cr.translate(540 + 420 * u, y - (0 if u else 0)); cr.rotate(1.4 * u); rrect(cr, -410, -40, 820, 110, 14, hexc("#C9432E"), lw=14); cr.restore(); tira74(cr, t, 45.72, "1 TÊNIS")
    return plano(None, [f], cam=(540, 1000, 1.0), livre=True)


@pl(46.190, "boing:-24@46.23", "risadas_criancas:-31@46.26~0.4")
def mim_():                                                                     # o Nino pula com o tenis novo
    n = V(N, 540, 1640, 1.70, lambda t: P(be=150, bd=150, ae=-14, ad=-14, expr="riso", pulo=230 * abs(sen((t - T(46.190)) * 6.6)), cab=6 * sen(t * 9), olhar=(0, .2)), sem=3.0, anda=False, sombra=False)
    def f(cr, t, d): n.desenhar(cr, t, d); q = abs(sen((t - T(46.190)) * 6.6)); [linha(cr, [(540 + a, 1690), (540 + a, 1690 - 150 * q)], hexc("#7BE04A"), 16) for a in (-130, -70, 70, 130)] if q > .2 else None; pisca([(230, 620), (860, 700), (800, 1500)], T(46.24), .3, 56)(cr, t, d)
    return plano(raios("#2FA59C", "#48B7AE", 540, 900, .6), [f], cam=(540, 1020, 1.0), livre=True)


@pl(46.670, "brilho:-29@46.75~0.3", "risadinha:-29@46.98~0.4")
def laco_():                                                                    # ele prova o laco na propria cabeca
    p = V(PAI, 540, 1900, 1.62, lambda t: P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="feliz" if t < T(46.98) else "riso", olhar=(0, -.7), cab=9 * sen(t * 9)), sem=2.0, anda=False)
    def f(cr, t, d): p.desenhar(cr, t, d); x, y = p.cabeca(t, d)[:2]; a = math.radians(9 * sen(t * 9)); laco74(cr, x + 150 * math.sin(a), y - 172 * 1.0 * math.cos(a) - 12, 1.25 * pop_(t, 46.66), "#F2679B", a); tira74(cr, t, 46.82, "1 LAÇO")
    return plano(LOJ2, [f], cam=(540, 1020, 1.0), livre=True)


@pl(47.370, "pop:-25@47.40", "risadas_criancas:-31@47.43~0.4")
def lara_():                                                                    # e a Lara com o laco maior que ela
    l = V(LARA, 540, 1960, 2.10, lambda t: P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="riso", cab=8 * sen(t * 10), pulo=30 * abs(sen(t * 10))), sem=4.0, anda=False)
    def f(cr, t, d): fininho(l, .6)(cr, t, d); x, y = l.cabeca(t, d)[:2]; laco74(cr, x, y - 330, 2.15 * bate_(t, 47.370, .25, 12), "#F2679B", .10 * sen(t * 12)); pisca([(180, 560), (900, 480), (930, 1050)], T(47.43), .3, 56)(cr, t, d)
    return plano(raios("#8E62C9", "#A27BD8", 540, 900, .6), [f], cam=(540, 960, 1.0), livre=True)


# ==================================================================== 14. Ele comprou a roupa de todo mundo. A dele ficou pra depois
def _fotinho(cr, t): [V(L, x, y, z, P(expr="riso", olhar=(0, 0)), sem=float(i), anda=False, sombra=False).desenhar(cr, .5, 1) for i, (L, x, y, z) in enumerate(((MAE, 0, 330, .62), (N, -88, 300, .60), (LARA, 88, 300, .58)))]


@pl(47.920, "registro:-24@47.96~0.35", "registro:-24@48.13~0.35", "chaves:-28@48.47~0.3", "plic:-24@48.59", cortes=[(48.41, C0)])
def caixa_():                                                                   # o dinheiro voa pro caixa; corte: a carteira de ponta-cabeca, cai a ultima moeda
    p = V(PAI, 380, 1820, 1.40, lambda t: P(be=26, bd=92 + 10 * sen(t * 20), ad=20, frente=(False, True), expr="feliz" if t < T(48.16) else "medo", olhar=(.9, .1), cab=4 * sen(t * 9)), sem=2.0, anda=False); bg = chapado("#5B6FC4", "#667ACE")
    vs = ("0,00", "89,90", "149,80", "179,70")
    def f(cr, t, d):
        if t < T(48.41) - 1e-3:
            LOJ(cr, t, d); p.desenhar(cr, t, d); hx_, hy = mao(cr, 1); balcao74(cr, 540, 1640, 1000, vs[min(3, int(max(0, t - T(47.94)) / .14))], t); [sacola74(cr, 170 + i * 150, 1290, .62, c) for i, c in enumerate((TURQ, "#7BE04A", "#F2679B"))]
            for i in range(6):
                u = (t * 2.6 + i / 6) % 1; x, y = hx_ + (850 - hx_) * u, hy + (1130 - hy) * u - 190 * math.sin(3.14 * u); cr.save(); cr.translate(x, y); cr.rotate(5 * u + i); rrect(cr, -52, -26, 104, 52, 6, hexc("#8FD39B"), lw=8); circ(cr, 0, 0, 14, hexc("#5DAF62"), stroke=False); cr.restore()
            return
        bg(cr, t, d); [braco_entra(cr, 540 + l * 620, 1900, 540 + l * 396, 1010, PAI["camisa"], PAI["pele"], 120, .62) for l in (-1, 1)]; carteira_aberta74(cr, 540, 800, 1.0, t, _fotinho); [circ(cr, 540 + l * 396, 1000, 62, PAI["pele"], lw=12) for l in (-1, 1)]; u = max(0, t - T(48.46)); y = 560 - 900 * u + 2300 * u * u
        u > 0 and moeda(cr, 540 + 330 * u, y, 56, u * 16)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


@pl(48.840, "coro_anjo:-27@48.86~0.45", "brilho:-28@48.88~0.4", "suspiro:-27@49.37~0.35", cortes=[(49.24, (540, 1010, 1.62))])
def golden_():                                                                  # a camisa dourada: ele poe na frente do corpo e sorri; ai lembra da carteira vazia
    p = V(PAI, 540, 1800, 1.42, lambda t: P(**dict(_maos(PAI, 1.42, 128, -560), expr="riso", olhar=(0, .5), cab=6 * sen(t * 7))) if t < T(49.24) else P(**dict(_maos(PAI, 1.42, 128, -560), expr="triste", olhar=(0, .9), cab=4)), sem=2.0, anda=False)
    def f(cr, t, d):
        k = t < T(49.24); k and clarao(540, 1200, 620, .8)(cr, t, d); p.desenhar(cr, t, d); m0, m1 = mao(cr, -1), mao(cr, 1); roupa74(cr, 540, 1236, 1.06, "camisa", OURO, .03 * sen(t * 7), False); [circ(cr, *m, 42, PAI["pele"], lw=10) for m in (m0, m1)]; k and pisca([(330, 1180), (760, 1300), (640, 1560), (250, 860)], T(48.88), .26, 60)(cr, t, d)
        if not k: carteira_aberta74(cr, 540, 1330, .52, t, _fotinho); traca74(cr, 540 + 210 * k01(t, 49.31, 49.61), 1190 - 330 * k01(t, 49.31, 49.61), .9, t)
    return plano(LOJ, [f], cam=(540, 1100, 1.04), livre=True)


VIT = lambda luz: (lambda cr, t, d: cen(lambda cr, t, d: vitrine74(cr, t, d, val(luz, t)), LN, .74)(cr, t, d))


@pl(49.620, "passos:-30@49.69~0.5", "ov_interruptor:-23@50.78", "portao:-27@50.80~0.4", "chaves:-31@50.49~0.3", cortes=[(50.41, (380, 1010, 1.62)), (50.76, (540, 1080, 1.04))])
def depois_():                                                                  # sai com as sacolas dos outros; a camisa dele fica na vitrine; a luz apaga
    p = V(PAI, lambda t, d: 800 if t < T(50.12) else 800 + 550 * k01(t, 50.12, 50.86), 1760, 1.14, lambda t: P(be=30, bd=30, expr="triste", olhar=(-.9, -.2)), sem=2.0, cad=1.8)
    def f(cr, t, d):
        if T(50.41) <= t < T(50.76): cr.save(); cr.translate(560, 1180); cr.rotate(.12 + .10 * sen(t * 9)); linha(cr, [(0, -70), (0, -30)], B.LINHA, 7); poly(cr, [(-70, -20), (0, -44), (70, -20), (70, 70), (-70, 70)], (1, 1, 1), lw=10); texto(cr, "R$ 90", 0, 44, 46, B.LINHA); cr.restore(); return
        if t >= T(50.76): enrola74(cr, 60, 600, 640, 860, ek(t, 50.79, 51.21))
        p.desenhar(cr, t, d); [sacola74(cr, mao(cr, l)[0] + z, mao(cr, l)[1] + 200, .62, c) for l, z, c in ((-1, -20, TURQ), (1, -26, "#7BE04A"), (1, 60, "#F2679B"))]
    return plano(VIT(lambda t: 1.0 if t < T(50.78) else 0.0), [f], cam=(540, 1080, 1.04), livre=True)


# ==================================================================== 15. A minha mae leu. Nao falou nada. Entrou no quarto e voltou de bege. Da cabeca aos pes
@pl(51.229, "papel_amassa:-28@51.27~0.3", "ov_corte:-26@51.72~0.3", "risco_caneta:-25@51.79~0.3", cortes=[(51.69, C0)])
def leu_():                                                                     # a mae le a notinha de cima a baixo; na ultima linha, a camisa riscada
    m = V(MAE, 560, 1800, 1.46, lambda t: P(**dict(_maos(MAE, 1.46, 120, -500), expr="serio", olhar=(.7 * sen((t - T(51.229)) * 20), .5 + .4 * k01(t, 51.27, 51.64)))), sem=1.0, anda=False); n = V(N, 170, 1840, 1.14, lambda t: P(be=14, bd=14, expr="pensativo", olhar=(.9, -.5)), sem=3.0, anda=False); bg = raios("#6E55C4", "#8069D2", 540, 900, .3)
    def f(cr, t, d):
        if t < T(51.69) - 1e-3: COZ(cr, t, d); n.desenhar(cr, t, d); m.desenhar(cr, t, d); q = [mao(cr, l) for l in (-1, 1)]; cr.save(); cr.translate(560, 1300); rrect(cr, -128, -60, 256, 330, 6, hexc("#FFFEF8"), lw=11); [linha(cr, [(-90, y), (90 - 30 * (y % 3), y)], hexc("#DAD5E4"), 9) for y in range(0, 240, 44)]; cr.restore(); [circ(cr, *z, 42, MAE["pele"], lw=10) for z in q]; return
        bg(cr, t, d); u = k01(t, 51.77, 52.00); nota74(cr, 540, 130, 1.55, .02 * sen(t * 5), [(a, False) for a, b in NOTA], 1.0, 0, t); cr.save(); cr.translate(540, 130); cr.rotate(.02 * sen(t * 5)); cr.scale(1.55, 1.55); u > 0 and linha(cr, [(-250, 544), (-250 + 500 * u, 538)], hexc("#E2453B"), 17); cr.restore()
        for l in (-1, 1): braco_entra(cr, 540 + l * 760, 1700, 540 + l * 452, 980, MAE["camisa"], MAE["pele"], 112, .60)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


def _reflexo(cr, t):
    circ(cr, 0, 0, 200, hexc("#FDF0C8"), stroke=False); rrect(cr, -200, 90, 400, 200, 0, hexc("#6FB7C9"), stroke=False); V(PB, 0, 176, .42, P(be=10, bd=30, ad=-70, frente=(False, True), expr="feliz", olhar=(.2, .9)), sem=2.0, anda=False, sombra=False).desenhar(cr, t, 1); tabua74(cr, 0, 66, .34, "#8E7CC9"); ferro74(cr, 26 + 34 * sen(t * 8), 58, .34); rrect(cr, -76, 60, 120, 56, 4, hexc(VERM), lw=6)


@pl(52.320, "coracao:-27@52.36~0.8", "maquina:-33@52.74~0.4", cortes=[(52.68, None)])
def nada_():                                                                    # no olho dela, ele passando a roupa dos outros; depois ela olha pra ele, de longe, calada
    o = olhao(MAE, lambda t: (.12 * sen(t * 2.4), .05), 1.0, .35, _reflexo, 1.1, T(52.41)); m = V(MAE, 250, 1990, 1.52, lambda t: P(be=8, bd=8, cab=3 * sen(t * 3)), costas=True, sem=1.0, anda=False); ix = lambda t: 760 + 100 * sen(t * 8); p = V(PB, 770, 1700, 1.16, lambda t: (lambda q: P(be=20, bd=q[0], ad=q[1], frente=(False, True), expr="feliz", olhar=(-.1, .9), cab=3 * sen(t * 8)))(alcance(PB, 1.16, ix(t) - 790, 1376 - 128 - 1700, 1, 1)), sem=2.0, anda=False); z = V(N, 180, 5000, 1.0, P(), sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(52.68) - 1e-3: o(cr, t, d); return
        LAV(cr, t, d); cr.save(); cr.translate(60, -40); _passando(cr, t, d, p, z, ix(t)); cr.restore(); m.desenhar(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


def _corr(ab, luz=1.0): return lambda cr, t, d: cen(lambda cr, t, d: corredor74(cr, t, d, val(ab, t), val(luz, t)), LN, .74)(cr, t, d)


@pl(53.270, "passos:-28@53.29~0.3", "bate_porta:-23@53.59~0.3", "whoosh:-27@53.78~0.2", "puf_penas:-27@53.97~0.25", "whoosh:-28@53.99~0.2", cortes=[(53.66, C0)])
def quarto_():                                                                  # entra, bate a porta; as roupas coloridas saem voando e caem em cima do Nino e da Lara
    m = V(MAE, 540, lambda t, d: 1740 - 200 * k01(t, 53.270, 53.55), lambda t, d: 1.24 - .20 * k01(t, 53.270, 53.55), P(be=16, bd=16), costas=True, sem=1.0, fundo_z=True, cad=2.8); n = V(N, 170, 1800, 1.20, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.9, -.1), agacha=14 * math.exp(-max(0, t - T(53.95)) * 9) if t > T(53.95) else 0), sem=3.0, anda=False); l = V(LARA, 910, 1800, 1.16, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(-.9, -.1), agacha=14 * math.exp(-max(0, t - T(54.11)) * 9) if t > T(54.11) else 0), sem=4.0, anda=False)
    pe_ = ((53.71, 53.94, 170, 1215, "vestido", TURQ, .9), (53.87, 54.10, 910, 1235, "camisa", "#F2679B", .95), (53.76, 54.20, 330, 1760, "short", ROXO, .8), (53.94, 54.29, 760, 1800, "camisa", AMAR, .7))
    def f(cr, t, d):
        if t < T(53.66) - 1e-3: _corr(lambda t: 1 - ek(t, 53.53, 53.61))(cr, t, d); t < T(53.57) and m.desenhar(cr, t, d); t > T(53.60) and riscos(540, 1040, T(53.60), .2, 14, 330, 460, (1, 1, 1), 15)(cr, t, d); return
        _corr(.45)(cr, t, d); n.desenhar(cr, t, d); l.desenhar(cr, t, d)
        for a, b, x, y, tp, c, z in pe_:
            u = k01(t, a, b)
            if u > 0: roupa74(cr, 600 + (x - 600) * u, 1000 + (y - 1000) * u - 330 * math.sin(3.1416 * u) * (u < 1), z * (.5 + .5 * u), tp, c, 5 * (1 - u) * (1 if x < 540 else -1) + (.12 if u >= 1 else 0), False)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


@pl(54.290, "porta_abre:-26@54.33~0.3", "magia_sobe:-28@54.39~0.5", "ov_batida:-24@54.77", "brilho:-28@54.83~0.4", cortes=[(54.75, (540, 1050, 1.16))])
def voltou_():                                                                  # a porta abre, luz atras dela... e ela sai bege
    a = V(MB, 540, 1560, 1.06, P(**dict(CINTURA, expr="feliz")), sem=1.0, anda=False, sombra=False); b = V(MB, 540, 1740, 1.36, lambda t: P(**dict(CINTURA, expr="feliz", olhar=(0, 0), cab=5 * sen(t * 6))), sem=1.0, anda=False); n = V(N, 130, 1840, 1.06, lambda t: P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="surpreso", olhar=(.9, -.2)), sem=3.0, anda=False); l = V(LARA, 960, 1840, 1.02, lambda t: P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="surpreso", olhar=(-.9, -.2)), sem=4.0, anda=False); sl = silhueta(a, "#5A4632")
    def f(cr, t, d):
        k = t < T(54.75) - 1e-3; _corr(lambda t: ek(t, 54.31, 54.53) if k else 1.0, 1.5)(cr, t, d)
        if k: cr.save(); cr.rectangle(400, 560, 340, 1000); cr.clip(); t > T(54.35) and sl(cr, t, d); cr.restore()
        else: fumaca(540, 1400, T(54.75), .45, 260, BEGE_C, 11, 120)(cr, t, d); n.desenhar(cr, t, d); l.desenhar(cr, t, d); b.desenhar(cr, t, d); pisca([(270, 860), (830, 1000), (760, 1420)], T(54.79), .3, 60)(cr, t, d)
    return plano(None, [f], cam=(540, 1050, 1.06), livre=True)


@pl(55.370, "ov_corte:-26@55.39~0.25", "ov_corte:-26@55.81~0.25", "ov_corte:-26@56.18~0.25", "chinelo:-29@56.30~0.3", cortes=[(55.78, (540, 1390, 2.6)), (56.16, (540, 1715, 2.9))])
def pes_():                                                                     # tres cortes: o laco na cabeca, o cinto na cintura, o sapato no pe
    m = V(MB, 540, 1800, 1.30, lambda t: P(**dict(dict(be=20, bd=126, ad=88, frente=(False, True), expr="feliz") if t < T(55.78) else dict(CINTURA, expr="feliz"), cab=6 * sen(t * 8), quadril=7 * sen(t * 10) if t > T(55.78) else 0, pulo=16 * abs(sen(t * 14)) if t > T(56.16) else 0)), sem=1.0, anda=False)
    def f(cr, t, d): m.desenhar(cr, t, d); x, y = m.cabeca(t, d)[:2]; laco74(cr, x - 96, y - 128, .60, BEGE_E, -.35 + .05 * sen(t * 9)); (t < T(55.78)) and pisca([(x + 190, y - 120), (x - 190, y + 40)], T(55.39), .26, 34)(cr, t, d); T(55.78) <= t < T(56.16) and pisca([(380, 1300), (700, 1420)], T(55.81), .26, 34)(cr, t, d); t >= T(56.16) and pisca([(400, 1700), (690, 1760)], T(56.18), .26, 34)(cr, t, d)
    return plano(raios("#2FA59C", "#48B7AE", 540, 1200, .3), [f], cam=(540, 1040, 2.0), livre=True)


# ==================================================================== 16. Porque sair do bege ninguem pode. Mas entrar, ninguem proibiu
@pl(56.689, "passos:-29@56.71~0.3", "porta_abre:-26@56.99~0.25", "ov_batida:-24@57.44", cortes=[(57.37, (600, 1360, 2.0))])
def sair_():                                                                    # no fundo do poco tem uma porta SAIDA... com tijolo atras
    p = V(PB, lambda t, d: 330 + 92 * ease(k01(t, 56.689, 56.92)), 1722, 1.0, lambda t: P(be=14, bd=80, ad=10, expr="feliz" if t < T(57.08) else "triste", olhar=(.9, 0)) if t < T(57.37) else P(be=12, bd=60, ad=60, frente=(False, True), inclina=9 + 3 * abs(sen(t * 12)), expr="triste", olhar=(.9, 0)), sem=2.0, cad=2.4)
    def f(cr, t, d): porta_saida74(cr, 720, 1734, ek(t, 56.95, 57.14), t); p.desenhar(cr, t, d); t > T(57.42) and riscos(622, 1130, T(57.43), .22, 7, 40, 90, (1, 1, 1), 10)(cr, t, d)
    return plano(POC, [f], cam=(540, 1330, 1.28), livre=True)


@pl(57.960, "vento:-32@57.98~0.8", "risco_caneta:-27@58.59~0.2", "risco_caneta:-27@58.80~0.2", cortes=[(58.50, (470, 1420, 2.1))])
def pode_():                                                                    # sozinho no fundo; ele risca os dias na parede
    p = V(PB, 600, 1735, .92, lambda t: P(agacha=140, be=20, bd=20, expr="triste", olhar=(0, -.9)) if t < T(58.50) else P(agacha=140, be=104 + 9 * sen(t * 32), ae=16, bd=20, expr="cansado", olhar=(-.9, 0)), sem=2.0, anda=False)
    def f(cr, t, d):
        n = 9 + (t > T(58.61)) + (t > T(58.82)); [linha(cr, [(280 + (i % 5) * 28 + (i // 5) * 0, 1380 + (i // 5) * 90), (276 + (i % 5) * 28, 1440 + (i // 5) * 90)], hexc("#6E4F34"), 10) for i in range(n) if i % 5 < 4 or True]; p.desenhar(cr, t, d); t < T(58.50) and [ellipse(cr, 540 + 230 * sen(i * 2.1), 420 + 1200 * ((t * .16 + i * .21) % 1), 8, 8, (1, 1, 1), stroke=False, alfa=.6) for i in range(9)]
    return plano(POC, [f], cam=C0, livre=True)


@pl(59.040, "assobio_mao:-28@59.30~0.3", "whoosh:-26@59.46~0.25", "magia_sobe:-30@59.39~0.35", cortes=[(59.50, (540, 1130, 1.10))])
def entrar_():                                                                  # ela tampa o nariz e pula; da borda pra baixo, vira bege
    y = lambda t: 306 if t < T(59.27) else 306 - 900 * (t - T(59.27)) + 5200 * (t - T(59.27)) ** 2
    pose = lambda t: (lambda q: P(be=158 if t > T(59.27) else 30, bd=q[0], ad=q[1], frente=(False, True), expr="calmo" if t > T(59.21) else "feliz", olhar=(0, .8), agacha=30 * k01(t, 59.10, 59.23) if t < T(59.27) else 0))(alcance(MT, .84, 6, -472 + (25 if T(59.10) < t < T(59.27) else 0), 1, 1)); a, b = V(MT, 540, lambda t, d: y(t), .84, pose, sem=1.0, anda=False, sombra=False), V(MB, 540, lambda t, d: y(t), .84, pose, sem=1.0, anda=False, sombra=False)
    p = V(PB, 330, 1735, .92, lambda t: P(agacha=140, be=30, bd=30, expr="surpreso", olhar=(.5, -.9)), sem=2.0, anda=False)
    def f(cr, t, d):
        cr.rectangle(-500, -1200, 2100, 910); cr.set_source_rgb(*hexc("#7CC8F0")); cr.fill(); p.desenhar(cr, t, d); cr.save(); cr.rectangle(-400, -900, 1900, 1196); cr.clip(); a.desenhar(cr, t, d); cr.restore(); cr.save(); cr.rectangle(-400, 296, 1900, 2300); cr.clip(); y(t) > 330 and b.desenhar(cr, t, d); cr.restore(); y(t) > 330 and t < T(59.50) and [brilho4(cr, 540 + q, 300 + 14 * sen(t * 30 + q), 44, (1, 1, 1), .95, t * 6) for q in (-170, 0, 170)]
        t >= T(59.50) and ventania_v74(cr, t, 280, 800)
    return plano(POC, [f], cam=(540, 420, 1.08), livre=True)


@pl(59.850, "impacto:-25@59.87~0.3", "puf_penas:-27@59.88~0.3", "pagina:-27@60.22~0.25", "noite_grilos:-31@60.33~0.5", cortes=[(60.15, C0)])
def proibiu_():                                                                 # ela cai do lado dele; o seu Jair procura no livro: SAIR e proibido, de ENTRAR nao fala nada
    p = V(PB, 345, 1735, 1.0, lambda t: P(agacha=140, be=30, bd=30, expr="surpreso", olhar=(.9, 0)), sem=2.0, anda=False); m = V(MB, 735, 1735, 1.0, lambda t: P(agacha=140, be=30, bd=30, expr="feliz", olhar=(-.9, 0), amassa=.14 * math.exp(-(t - T(59.850)) * 9) * math.cos((t - T(59.850)) * 30)), sem=1.0, anda=False); bg = raios("#5B4AA8", "#6A58BC", 540, 900, .3); j = V(JV, 540, 1990, 1.52, lambda t: P(**dict(OMBROS, expr="surpreso", olhar=(.7 * sen(t * 7), .5))), sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(60.15) - 1e-3: POC(cr, t, d); p.desenhar(cr, t, d); m.desenhar(cr, t, d); [fumaca(735 + l * 170, 1720, T(59.86), .45, 120, BEGE_C, 7, 40)(cr, t, d) for l in (-1, 1)]; return
        bg(cr, t, d); j.desenhar(cr, t, d); regra74(cr, 540, 640, .94 * bate_(t, 60.15, .08, 14), t)
    return plano(None, [f], cam=(540, 1330, 1.30), livre=True)


# ==================================================================== 17. Ai ela pegou na mao dele. E a rua inteira viu uma cor que ninguem conhecia
RUA = lambda o: (lambda cr, t, d: cen(lambda cr, t, d: rua74(cr, t, d, val(o, t)), LN, .74)(cr, t, d))
def _casal(A, B_, pa, pb, xa=285, xb=795, y=1690, s_=1.24): return V(A, xa, y, s_, pa, sem=2.0, anda=False), V(B_, xb, y, s_, pb, sem=1.0, anda=False)
MX, MY = 540, 1290                                                               # onde as maos se encontram
def _mao_dada(k, e0="feliz", e1="feliz", o0=(.8, .2), o1=(-.8, .2)):
    """poses do casal com as maos indo pro meio (k(t) 0..1)."""
    pa = lambda t: (lambda q: P(be=12, bd=q[0], ad=q[1], frente=(False, True), expr=val(e0, t), olhar=val(o0, t), cab=3 * sen(t * 5)))(alcance(PB, 1.24, 140 + 103 * k(t), -330 - 70 * k(t), 1, 1)); pb = lambda t: (lambda q: P(bd=12, be=q[0], ae=q[1], frente=(True, False), expr=val(e1, t), olhar=val(o1, t), cab=-3 * sen(t * 5)))(alcance(MB, 1.24, -140 - 103 * k(t), -330 - 70 * k(t), -1, 1)); return pa, pb


@pl(60.730, "passos:-30@60.76~0.3", "coracao:-26@61.19~0.5", "brilho:-26@61.50~0.4", cortes=[(61.10, (540, 1290, 2.6))])
def mao_():                                                                     # na rua, ela estende a mao; corte nas maos: se encostam e sai faisca
    pa, pb = _mao_dada(lambda t: .25 * ek(t, 60.83, 61.01) if t < T(61.10) else .25 + .75 * ek(t, 61.19, 61.48), lambda t: "surpreso" if t < T(61.10) else "feliz"); a, b = _casal(PB, MB, pa, pb)
    def f(cr, t, d): a.desenhar(cr, t, d); m0 = mao(cr, 1); b.desenhar(cr, t, d); t > T(61.47) and (riscos(MX, MY, T(61.48), .28, 14, 50, 130, hexc("#FFE27A"), 9)(cr, t, d), pisca([(470, 1200), (620, 1210), (560, 1390)], T(61.48), .24, 26, hexc("#FFE27A"))(cr, t, d))
    return plano(RUA(0.0), [f], cam=(540, 1110, 1.12), livre=True)


@pl(61.690, "magia_sobe:-25@61.71~0.55", "orbe:-28@61.74~0.4")
def dada_():                                                                    # do meio das maos sai uma luz que vai dourando os dois
    pa, pb = _mao_dada(lambda t: 1.0, "surpreso", "surpreso", (.8, .8), (-.8, .8)); a, b = _casal(PB, MB, pa, pb); a1, b1 = _casal(PO, MO, pa, pb)
    def f(cr, t, d):
        r = 40 + 520 * ek(t, 61.71, 62.17); a.desenhar(cr, t, d); b.desenhar(cr, t, d); cr.save(); cr.new_path(); cr.arc(MX, MY, r, 0, 6.3); cr.clip(); a1.desenhar(cr, t, d); b1.desenhar(cr, t, d); cr.restore()
        [poly(cr, [(MX, MY), (MX + 1500 * math.cos(q), MY + 1500 * sen(q)), (MX + 1500 * math.cos(q + .17), MY + 1500 * sen(q + .17))], hexc("#FFE98A"), stroke=False, alfa=.40 * ek(t, 61.71, 61.87)) for i in range(12) for q in [i * .5236 + t * 1.2]]; cr.new_path(); cr.arc(MX, MY, r, 0, 6.3); cr.set_source_rgba(1, .96, .70, .9); cr.set_line_width(12); cr.stroke(); brilho4(cr, MX, MY, 120 + 20 * sen(t * 20), (1, 1, .9), 1, t * 2)
    return plano(RUA(lambda t: .55 * ek(t, 61.74, 62.17)), [f], cam=(540, 1110, 1.12), livre=True)


def _queixo(L, i): return lambda cr: _queixo2(cr, L, i)
def _queixo2(cr, L, i):
    t = B.K.get("tg", 0.0); v = V(L, 0, 330, 1.02, P(be=66, bd=66, ae=128, ad=128, frente=(True, True), expr="surpreso", olhar=(.3 * sen(t * 5 + i), .9)), sem=float(i), anda=False, sombra=False); v.desenhar(cr, .6 + i * .1, 1); grito(cr, v, .6 + i * .1, 1, .9 + .1 * sen(t * 22 + i))


@pl(62.200, "janela_fecha:-28@62.22~0.2", "janela_fecha:-29@62.33~0.2", "vizinhos_oh:-26@62.45~0.5", "pop:-24@62.91", cortes=[(62.83, C0)])
def viu_():                                                                     # quatro janelas, quatro queixos no chao; a prima se apaixona pela quinta vez
    js = ((0, -30, CI, AMAR), (540, -30, PRV, VERM), (0, 730, JV, VERD), (540, 730, VA, AZUL)); cs = [V(PO, 405, 1470, 1.14, P(expr="feliz", olhar=(.8, 0)), sem=2.0, anda=False), V(MO, 675, 1470, 1.14, P(expr="feliz", olhar=(-.8, 0)), sem=1.0, anda=False)]
    def dentro(cr, t): ceu_(cr, "#FFE27A", "#FFF6D0", 1400); [q.desenhar(cr, t, 1) for q in cs]
    def f(cr, t, d):
        if t < T(62.83) - 1e-3: [rrect(cr, x, y, 540, 1200, 0, hexc(c), stroke=False) for x, y, _, c in js]; [rrect(cr, x, 1450, 540, 500, 0, hexc(c), lw=11) for x, _, _, c in js[2:]]; [janela_viz74(cr, x, y + 40 * (1 - min(1, pop_(t, 62.17 + i * .05))), 540, 760, c, _queixo(L, i), t) for i, (x, y, L, c) in enumerate(js)]; faixa(cr, 1700, "#8E82B4"); faixa(cr, 1800, "#5A527E"); cr.set_source_rgba(1, .85, .35, .12 + .08 * sen(t * 12)); cr.paint(); return
        paixao74(cr, t - T(62.83), 5, dentro, "#F7A9C0", "#FFD0DC", bate_(t, 62.83, .14, 12))
    return plano(None, [cen(f, LN, .85)], cam=C0, livre=True)


GAMA = (VERM, "#F2913D", AMAR, VERD, TURQ, AZUL, ROXO, "#F2679B", BEGE, "#B4552A")
@pl(63.530, "ov_corrida:-28@63.56~0.6", "papel_amassa:-28@64.32~0.3", "vizinhos_oh" if False else "ov_notif:-28@64.34~0.3", cortes=[(64.25, C0)])
def cor_():                                                                     # o moco da loja de tinta vira o leque todo e nao acha; a etiqueta dela e ???
    m = V(dict(pessoa(5, True), camisa=hexc("#3E86D0"), estampa=None, tipo="bone", cabelo=hexc("#E2453B"), oculos=True), 340, 1790, 1.36, lambda t: (lambda q: P(be=20, bd=q[0], ad=q[1], frente=(False, True), expr="surpreso", olhar=(.9, .2), cab=5 * sen(t * 9)))(alcance(PAI, 1.36, 220, -600, 1, 1)), sem=5.0, anda=False); TT = cen(tintas74, LN, .74); bg = raios("#E9A92E", "#F5BE4A", 540, 900, .5)
    def f(cr, t, d):
        if t < T(64.25) - 1e-3:
            TT(cr, t, d); clarao(960, 900, 700, .8)(cr, t, d); m.desenhar(cr, t, d); hx_, hy = mao(cr, 1); k = int((t - T(63.530)) / .075); leque74(cr, hx_ + 6, hy - 10, .92, [(GAMA[(k + i) % 10], "NÃO|É") for i in range(6)], -.10 - .05 * sen(t * 40), .16); circ(cr, hx_, hy, 44, PAI["pele"], lw=10); return
        bg(cr, t, d); z = bate_(t, 64.25, .16, 13); cr.save(); cr.translate(540, 800); cr.rotate(-.05 + .02 * sen(t * 5)); cr.scale(z, z); rrect(cr, -330, -500, 660, 1000, 30, hexc("#FFFDF6"), lw=15); rrect(cr, -280, -450, 560, 580, 18, hexc(OURO), lw=11); poly(cr, [(-280, -20), (120, -450), (240, -450), (-280, 110)], (1, 1, .85), stroke=False, alfa=.45); texto(cr, "COR: ???", 0, 320, 150, B.LINHA); cr.restore(); pisca([(330, 480), (760, 640), (600, 380), (420, 820)], T(64.28), .26, 70)(cr, t, d)
    return plano(None, [f], cam=(540, 1090, 1.04), livre=True)


# ==================================================================== 18. Bege com bege da dourado
@pl(65.030, "respingo:-27@65.10~0.4", "tchibum:-29@65.22~0.4", "magia_sobe:-26@65.71~0.4", cortes=[(65.58, (540, 1130, 1.30))])
def dourado_():                                                                 # duas latas de bege na mesma bacia; mexe e vira ouro
    bg = raios("#6E55C4", "#8069D2", 540, 1000, .3)
    def f(cr, t, d):
        k = ek(t, 65.66, 66.30); bg(cr, t, d); q = ek(t, 65.04, 65.16); c = hx(mix(hexc(BEGE), hexc(OURO), k)); k > 0 and clarao(540, 1150, 900 * k, .95)(cr, t, d)
        for l in (-1, 1):
            if t > T(65.10): X_ = 540 + l * (190 - 60 * k01(t, 65.10, 65.25)); q0 = [(540 + l * (120 + 142 * (1 - w) ** 2.4), 640 + 490 * w ** 1.15) for w in [i / 14 for i in range(15)]]; [linha(cr, q0, a, w) for a, w in ((B.LINHA, 86), (hexc(BEGE), 64))]
            cr.save(); cr.translate(540 + l * 360, 560); cr.rotate(-l * 1.15 * q); lata74(cr, 0, 90, 1.7, BEGE, False); cr.restore()
        for x, tx in ((215, "BEGE"), (865, "BEGE")): z = pop_(t, 65.04); cr.save(); cr.translate(x, 300); cr.scale(z, z); rrect(cr, -160, -72, 320, 144, 30, hexc(BEGE_C), lw=13); texto(cr, tx, 0, 38, 108, B.LINHA); cr.restore()
        z = pop_(t, 65.22); z > .02 and [linha(cr, [(540 - 56 * z * a, 300 - 56 * z * b), (540 + 56 * z * a, 300 + 56 * z * b)], c_, w) for c_, w in ((B.LINHA, 52), ((1, 1, 1), 28)) for a, b in ((1, 0), (0, 1))]
        bacia74(cr, 540, 1420, 1.0, c, t); k > .2 and pisca([(300, 960), (780, 1000), (540, 860), (420, 1240), (690, 1210)], T(65.81), .22, 66, hexc("#FFF3B0"))(cr, t, d)
    return plano(None, [f], cam=(540, 1000, 1.0), livre=True)


@pl(66.410, "ov_notif:-26@66.42~0.25", "porta_abre:-27@66.44~0.3", "coro_anjo:-26@66.47~0.8", "brilho:-26@66.75~0.45", cortes=[(66.72, (540, 1130, 1.02))])
def porta_abre_():                                                              # a porta que nao abria pra ele abre sozinha pros dois; fecha na familia, tudo dourado
    c = [V(L, x, lambda t, d: 1800 - 150 * k01(t, 66.410, 66.72), lambda t, d: 1.10 - .10 * k01(t, 66.410, 66.72), P(be=22, bd=22), costas=True, sem=float(i), fundo_z=True, cad=2.2) for i, (L, x) in enumerate(((PO, 420), (MO, 660)))]; qa, qb = alcance(PB, 1.24, 210, -450, 1, 1), alcance(MB, 1.24, -210, -450, -1, 1); k0 = _casal(PO, MO, lambda t: P(be=150, ae=-14, bd=qa[0], ad=qa[1], frente=(False, True), expr="riso", pulo=20 * abs(sen(t * 11)), olhar=(0, 0)), lambda t: P(bd=150, ad=-14, be=qb[0], ae=qb[1], frente=(True, False), expr="riso", pulo=20 * abs(sen(t * 11)), olhar=(0, 0)), 330, 750, 1740, 1.24)
    fs = [V(L, x, 1850, 1.10, lambda t, i=i: P(be=150, bd=150, ae=-14, ad=-14, expr="riso", pulo=50 * abs(sen(t * 12 + i))), sem=3.0 + i, anda=False) for i, (L, x) in enumerate(((N, 130), (LARA, 950)))]
    def f(cr, t, d):
        if t < T(66.72) - 1e-3: _merc(lambda t: ek(t, 66.43, 66.53), 1.0, 0.0)(cr, t, d); clarao(540, 1150, 620, .7)(cr, t, d); [q.desenhar(cr, t, d) for q in c]; [brilho4(cr, 300 + i * 160, 1000 + 160 * sen(i * 2.4), 46 * abs(sen(t * 7 + i)), hexc("#FFF3B0"), 1, 0) for i in range(4)]; return
        RUA(1.0)(cr, t, d); [q.desenhar(cr, t, d) for q in (*k0, *fs)]; papelada(540, 700, T(66.72), 34, 1000, ("#FFC72E", "#FFE27A", "#FFF6C4", "#F2A72E"), dur=2.0)(cr, t, d); u = k01(t, 66.94, 67.04); u > 0 and (cr.set_source_rgba(1, .88, .42, u * u), cr.paint())
    return plano(None, [f], cam=(540, 1050, 1.0), livre=True)


def gera(): PA.grava("vivo74", "N74-a-cor-da-virada.base.ep", Path(EP).name, [], "/mnt/project-files/producao/N74V/tempos.json", "N74V3")
