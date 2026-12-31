"""N76 no estilo novo: 'O peso que ninguem me contou'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen76.py. Coisas que voltam: a plaquinha de metal com o peso, a caixa vermelha do pai, o piano velho na esquina (aparece desde a primeira cena), o lugar vazio do violao na oficina."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen69 as C9, cen76 as C76
from ajuda_v import *
from cen76 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
from encena2 import pers
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N76V3-o-peso-que-ninguem-me-contou.ep"
C0 = (540, 960, 1.0)
LN = "#5A5070"
RUA, RUS, LAD, CAL, VEB, ACA, VIT, OFI, ESQ, RVE, PRA = (cen(q, LN, .74) for q in (rua76, lambda cr, t, d: rua76(cr, t, d, False), ladeira76, calcadao76, vet76, academia76, vitrine76, oficina76, esquina76, rua_velha76, praca76))
NOVO = pessoa(3)                                                                  # o menino novo: ruivo, de oculos
VETE = dict(pessoa(5, True), camisa=hexc("#F4F8FC"), cor2=hexc("#D3DAE6"), oculos=True)  # o veterinario, de jaleco
VOVO = pers("VOVO")
CIMA = dict(be=158, bd=158, ae=-10, ad=-10)                                       # as duas maos segurando a carga em cima da cabeca
ROSA = "#F2679B"


def maos_(L, s, dx, dy, **k):
    """as duas maos na frente do corpo, em (+-dx, dy) contados dos pes."""
    a, b = alcance(L, s, -dx, dy, -1, 1, **k), alcance(L, s, dx, dy, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True))


def uma_(L, s, x, y, lado=1, frente=True, **k):
    """uma mao so em (x, y) contado dos pes."""
    a = alcance(L, s, x, y, lado, 1, **k); return dict(bd=a[0], ad=a[1], frente=(False, frente)) if lado == 1 else dict(be=a[0], ae=a[1], frente=(frente, False))


def duas_(L, s, x0, y0, x1, y1, frente=(True, True), **k):
    a, b = alcance(L, s, x0, y0, -1, 1, **k), alcance(L, s, x1, y1, 1, 1, **k); return dict(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=frente)


def apt_(ang, lado=1, **k):
    """braco esticado apontando: 90 = horizontal, 140 = pra cima."""
    q = dict(be=ang, ae=0, bd=18, ad=0) if lado == -1 else dict(bd=ang, ad=0, be=18, ae=0); q.update(k); return q


def grito76(cr, a, t, d, k=1.0):
    """boca escancarada; em quem tem barba, o fundo em volta da boca e barba."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; y += 62 * s; circ(cr, x, y, 40 * s, a.L["barba"] or a.L["pele"], stroke=False); ellipse(cr, x, y + 4 * s, 46 * s, 38 * s * k, hexc("#5A1B2A"), lw=8); ellipse(cr, x, y + 22 * s * k, 26 * s, 15 * s * k, hexc("#E2607A"), stroke=False); rrect(cr, x - 27 * s, y - 28 * s * k, 54 * s, 13 * s * k, 5, (1, 1, 1), stroke=False)


def alc_boca2(L, s):
    """mao na frente da boca da crianca, pra pedir silencio."""
    a = alcance(L, s, 26 * s, -328 * s, 1, 1); return dict(bd=a[0], ad=a[1], frente=(False, True))


def dedo_boca2(cr, L, v, t, d):
    s = v.s(t, d) if callable(v.s) else v.s; x, y = mao(cr, 1); [linha(cr, [(x, y), (x - 14 * s, y - 56 * s)], c, w * s) for c, w in ((B.LINHA, 36), (L["pele"], 19))]


def dedo_(cr, L, lado=1, s=1.0, ang=-1.47):
    """dedo indicador levantado na mao do ultimo boneco."""
    x, y = mao(cr, lado); a, b = x + 62 * s * math.cos(ang), y + 62 * s * sen(ang); linha(cr, [(x, y), (a, b)], B.LINHA, 42 * s); linha(cr, [(x, y), (a, b)], L["pele"], 23 * s)


def alto76(v, t, d, dy=0.0):
    """o ponto em cima da cabeca de v, contando o pulo e a agachada."""
    p = v.estado(t, d); x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; return x, y - (118 if v.L["adulto"] else 128) * s - p.get("pulo", 0) + p.get("agacha", 0) * s + dy * s


def letras76(cr, txt, x, y, tam, cor=(1, 1, 1), t=0.0, rot=0.0, k=1.0, esp=.72, borda=.17):
    """palavra que estala na tela, letra por letra, com contorno grosso (k = pulo de entrada)."""
    if k < .02: return
    n = len(txt); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(k, k)
    for i, l in enumerate(txt):
        cr.save(); cr.translate((i - (n - 1) / 2) * tam * esp, 0); cr.rotate(.09 * sen(t * 9 + i * 1.7))
        for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)): texto(cr, l, a * tam * borda * .5, b * tam * borda * .5, tam, B.LINHA)
        texto(cr, l, 0, 0, tam, cor); cr.restore()
    cr.restore()


def fuscao(cr, x, y, s, t, rot=0.0, fita=0.0, placa=True):
    """o fusca cor-de-rosa da Lara, com a plaquinha na porta. (x, y) = embaixo das rodas."""
    cr.save(); cr.translate(x, y - 14 * s); cr.rotate(rot); cr.scale(s, s); desenha_fusca(cr, 0, ROSA); placa and kg76(cr, -14, -78, .52, "700", -.04, fita); cr.restore()


def banho(cr, x, y, s, t, d, sem=3.0):
    """a banheira com o seu Valdo tomando banho dentro, escovando as costas. (x, y) = fundo."""
    v = V(VD, x, y + 92 * s, .70 * s, lambda t: P(**apt_(150 + 16 * sen(t * 17), 1), expr="riso", olhar=(.3, -.5), cab=6 * sen(t * 9)), sem=sem, anda=False, sombra=False); cr.save(); cr.rectangle(x - 500 * s, y - 1100 * s, 1000 * s, 1070 * s); cr.clip(); v.desenhar(cr, t, d); a, b = mao(cr, 1)
    [linha(cr, [(a, b), (a - 70 * s, b + 150 * s)], c, w * s) for c, w in ((B.LINHA, 34), (hexc("#C98A4E"), 16))]; rrect(cr, a - 110 * s, b + 120 * s, 70 * s, 50 * s, 12 * s, hexc("#4FA3E3"), lw=9 * s); circ(cr, a, b, 28 * s, VD["pele"], lw=9 * s); cr.restore(); banheira76(cr, x, y, s, t)


def sofa_(cr, x, y, s, t, d):
    """sofa com o vo dormindo. (x, y) = embaixo dos pezinhos."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [rrect(cr, q, -40, 34, 40, 6, hexc("#6A3A22"), lw=9) for q in (-270, 236)]; rrect(cr, -300, -300, 600, 230, 50, hexc("#3FA796"), lw=14); rrect(cr, -250, -170, 500, 90, 26, cla(hexc("#3FA796"), .25), lw=11); [rrect(cr, l * 300 - 46, -220, 92, 190, 40, hexc("#3FA796"), lw=13) for l in (-1, 1)]; cr.restore()
    V(VOVO, x + 230 * s, y - 196 * s, .62 * s, P(be=20, bd=60, ae=-60, ad=-90, frente=(True, True), expr="sono"), inclina=-88, sombra=False, sem=5.0, anda=False, idle=.8).desenhar(cr, t, d); rrect(cr, x - 300 * s, y - 126 * s, 600 * s, 66 * s, 26 * s, esc(hexc("#3FA796"), .06), lw=12 * s); [letras76(cr, "Z", x - 250 * s + i * 62 * s + 14 * sen(t * 5 + i), y - (350 + 86 * i + 60 * ((t * 1.5) % 1)) * s, (60 + 22 * i) * s, hexc("#CFE6FF"), t) for i in range(3)]


def suor(v, n=3, cor="#9FDCF5"):
    """gotas de suor voando dos dois lados da cabeca de v, sem parar."""
    def f(cr, t, d):
        x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; p = v.estado(t, d); y += p.get("agacha", 0) * s - p.get("pulo", 0); x += 610 * s * sen(math.radians(p.get("inclina", 0))) * (.76 if not v.L["adulto"] else 1)
        for l in (-1, 1):
            for i in range(n): u = (t * 2.4 + i / n + .2 * (l > 0)) % 1; a, b = x + l * (150 + 120 * u) * s, y + (-110 + 46 * i - 90 * u + 200 * u * u) * s; r = 19 * s * min(1, u * 6) * (1 - .4 * u); r > 3 and (cr.save(), cr.translate(a, b), cr.rotate(-l * .95), poly(cr, [(-r * .8, 0), (0, -r * 2.1), (r * .8, 0)], hexc(cor), lw=7), circ(cr, 0, 0, r, hexc(cor), lw=7), poly(cr, [(-r * .6, -r * .2), (0, -r * 1.5), (r * .6, -r * .2)], hexc(cor), stroke=False), cr.restore())
    return f


def leva_(v, fn, dy=0.0):
    """v com alguma coisa em cima da cabeca: fn(cr, x, y, t, d)."""
    def f(cr, t, d): v.desenhar(cr, t, d); x, y = alto76(v, t, d, dy); fn(cr, x, y, t, d)
    return f


# ==================================================================== 1. Na minha rua, e proibido contar quanto pesa o que a pessoa ta carregando
@pl(0.000, "manha_rua:-32@0.03~0.9", "passos:-29@0.06~0.85", "boing:-26@0.18~0.2", "boing:-28@0.49~0.2", "ov_sopro:-29@0.47~0.2", cortes=[(.50, (640, 905, 1.60))])
def rua_():                                                                     # a menina passa saltitando com um fusca na cabeca; atras, a banheira com o vizinho no banho e o menino com a arvore; corte: a plaquinha de 700 KG na porta
    l = V(LARA, ate(250, 780, 0, 1.0), 1650, 1.3, lambda t: P(**CIMA, alcance=1.8, expr="riso", pulo=80 * abs(sen(t * 8.2)), olhar=(.3, 0)), sem=1.0)
    z = V(ZE, ate(890, 780, 0, 1.0), 1356, .80, lambda t: P(**CIMA, alcance=1.25, expr="feliz", vira=-1), sem=2.0); r = V(RAFA, ate(560, 700, 0, 1.0), 1356, .90, lambda t: P(**CIMA, alcance=1.6, expr="riso", pulo=30 * abs(sen(t * 9 + 1))), sem=3.0)
    return plano(RUA, [leva_(r, lambda cr, x, y, t, d: arvorezinha76(cr, x, y + 14, 1.05, t * 1.6, "#4FA85A")), leva_(z, lambda cr, x, y, t, d: banho(cr, x, y + 12, .72, t, d)), leva_(l, lambda cr, x, y, t, d: fuscao(cr, x, y + 20, 1.22, t, .06 * sen(t * 8.2)))], cam=C0, livre=True)


@pl(0.910, "ov_corte:-25@0.910~0.2", "impacto:-22@1.03~0.3", "carimbo:-25@1.03", "ov_pisca:-29@1.19~0.2")
def placa_():                                                                   # a placa da regra crava no chao: boca de ziper e um peso; o Nino e o Rafa de dedo na boca
    bg = raios("#FF7F5E", "#FF9C7E", 540, 740, .5); n = V(N, 92, 1810, 1.10, lambda t: P(**alc_boca2(N, 1.16), expr="serio", olhar=(.7 * sen(t * 9), -.5)), sem=0.910, anda=False); r = V(RAFA, 988, 1810, 1.10, lambda t: P(**alc_boca2(RAFA, 1.16), expr="serio", olhar=(.7 * sen(t * 9 + 1), -.5), vira=-1), sem=2.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); u = ek(t, 0.91, 1.03); q = max(0, t - T(1.03)); sinal76(cr, 540, 770 - 1100 * (1 - u), 1.04, .16 * math.exp(-q * 7) * sen(q * 40), 1 + .10 * math.exp(-q * 14), t); riscos(540, 760, T(1.03), .2, 16, 470, 640, (1, 1, 1), 17)(cr, t, d)
        n.desenhar(cr, t, d); dedo_boca2(cr, N, n, t, d); r.desenhar(cr, t, d); dedo_boca2(cr, RAFA, r, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(1.572, "plic:-27@1.61", "adesivo_plec:-24@1.77", "toc_balao:-24@1.82", "grito_abafado:-28@1.84~0.2")
def boca_():                                                                    # o Leo ia falar o numero: tres maos tapam a boca dele e o balao estoura
    bg = raios("#6A5AD0", "#7F70DE", 540, 900, .5); l = V(LEO, 540, 1880, 2.05, lambda t: P(**apt_(112, -1), expr="feliz", olhar=(-.4, -.5), cab=4 * sen(t * 20)) if t < T(1.77) else P(be=126, bd=126, ae=30, ad=30, expr="surpreso", olhar=(.8 * sen(t * 40), 0), cab=6 * sen(t * 34)), sem=2.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); l.desenhar(cr, t, d); k = pop_(t, 1.572) if t < T(1.81) else 0; balao(cr, 760, 420, 250, 150, "700...", (640, 700), k, 130); t >= T(1.81) and (estouro(760, 420, T(1.81), .3, 260, n=16)(cr, t, d))
        for i, (x0, y0, x, y, L) in enumerate(((-80, 1240, 480, 1052, RAFA), (1160, 1200, 612, 1042, PRI), (760, 2000, 556, 1106, LARA))): u = ek(t, 1.70 + .025 * i, 1.78 + .025 * i); braco_entra(cr, x0, y0, x0 + (x - x0) * u, y0 + (y - y0) * u, L["camisa"], L["pele"], 104)
        riscos(546, 1060, T(1.78), .16, 12, 210, 320, (1, 1, 1), 15)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


def farmacia76(cr, t, d):
    """farmacia antiga: prateleira de vidrinho, cruz verde e piso xadrez."""
    papel(cr, "#D3EFE4", "#C2E5D7", "flor", 1500); [(rrect(cr, x, y, 250, 26, 6, hexc("#3FA796"), lw=10), [(rrect(cr, x + 16 + i * 58, y - h, 44, h, 10, hexc(c), lw=9), rrect(cr, x + 26 + i * 58, y - h - 20, 24, 24, 5, hexc("#8A5238"), lw=7)) for i, (h, c) in enumerate(((96, "#F2A03D"), (120, "#4FA3E3"), (84, "#F2679B"), (108, "#8E7CC9")))]) for x in (-40, 870) for y in (560, 800, 1040)]
    piso(cr, 1500, "#8FC7B6", "#E9F6F0", 170, 120); rodape(cr, 1500, "#3FA796"); cr.save(); cr.translate(960, 330); cr.scale(1 + .06 * sen(t * 9), 1 + .06 * sen(t * 9)); rrect(cr, -30, -86, 60, 172, 8, hexc("#3FBF6B"), lw=11); rrect(cr, -86, -30, 172, 60, 8, hexc("#3FBF6B"), lw=11); rrect(cr, -24, -40, 48, 80, 0, hexc("#3FBF6B"), stroke=False); cr.restore()


@pl(2.030, "plic:-26@2.06", "ov_corrida:-28@2.09~0.4", "relogio_tique:-28@2.41~0.25", "linha_puxao:-24@2.63~0.2", "ov_sopro:-25@2.69~0.2", cortes=[(2.29, (540, 762, 1.72)), (2.65, (540, 960, 1.0))])
def balanca_():                                                                 # na balanca da farmacia o ponteiro dispara; antes de parar, os vizinhos jogam um lencol por cima e disfarcam
    l = V(LARA, 540, 1584, 1.0, lambda t: P(**CIMA, alcance=1.8, expr="feliz" if t < T(2.74) else "surpreso", olhar=(0, -.8)), sem=1.0, anda=False)
    v = V(VD, 150, 1790, 1.08, lambda t: P(**apt_(150, 1, be=24), expr="surpreso", olhar=(.8, -.4)) if t < T(2.84) else P(**apt_(150, 1, be=24), expr="feliz", olhar=(-.9, -.6)), sem=2.0, anda=False); c = V(CD, 930, 1790, 1.08, lambda t: P(**apt_(150, -1, bd=24), expr="surpreso", olhar=(-.8, -.4)) if t < T(2.84) else P(**apt_(150, -1, bd=24), expr="feliz", olhar=(.9, -.6)), sem=3.0, anda=False)
    def f(cr, t, d):
        balanca76(cr, 540, 1704, 1.25, 17 * k01(t, 2.06, 2.71) ** .8, t, ek(t, 2.66, 2.77)); l.desenhar(cr, t, d); x, y = alto76(l, t, d); fuscao(cr, x, y + 14, .80, t, .04 * sen(t * 9)); t > T(2.60) and (v.desenhar(cr, t, d), c.desenhar(cr, t, d)); t > T(2.84) and [notas(q, 700, 3, "#5A4A7E", 160, 260)(cr, t, d) for q in (200, 900)]
    return plano(cen(farmacia76, LN, .74), [f], cam=C0, livre=True)


@pl(2.890, "respingo:-26@2.91~0.3", "chuveiro:-31@2.91~0.4", "ronco:-26@3.24~0.4", "passos:-28@3.67~0.45", "ov_corte:-28@3.22~0.15", "ov_corte:-28@3.65~0.15")
def banheira_():                                                                # quem carrega: o Ze com a banheira (e o banho), a professora com o sofa (e o avo dormindo); depois todo mundo em fila atravessando a rua, feliz
    z = V(ZE, 540, 2110, 1.56, lambda t: P(**CIMA, alcance=1.3, expr="feliz", andar=t * 2.4 + .01, giro=0, olhar=(.4 * sen(t * 6), .1)), sem=2.0); p = V(PR, ate(330, 640, 3.22, 3.65), 1800, 1.24, lambda t: P(**CIMA, alcance=1.3, expr="feliz", olhar=(.3, 0)), sem=4.0)
    fila = [(LARA, .82, 1.8, 0, lambda cr, x, y, t, d: fuscao(cr, x, y + 12, .74, t, .05 * sen(t * 9))), (ZE, .78, 1.25, 300, lambda cr, x, y, t, d: banho(cr, x, y + 10, .62, t, d)), (PR, .78, 1.25, 610, lambda cr, x, y, t, d: sofa_(cr, x, y + 10, .52, t, d)), (RAFA, .82, 1.6, 880, lambda cr, x, y, t, d: arvorezinha76(cr, x, y + 12, .95, t * 1.6, "#4FA85A"))]
    fv = [leva_(V(L, ate(60 + dx, 330 + dx, 3.65, 4.14), 1640, s, lambda t, a=a, i=i: P(**CIMA, alcance=a, expr="riso", pulo=46 * abs(sen(t * 9 + i * .5))), sem=1.0 + i), fn) for i, (L, s, a, dx, fn) in enumerate(fila)]; b1 = raios("#4FB3DE", "#66C2E8", 540, 700, .4); b2 = raios("#F7B267", "#F9C182", 540, 700, .4)
    def f(cr, t, d):
        if t < T(3.22) - 1e-3: b1(cr, t, d); z.desenhar(cr, t, d); x, y = alto76(z, t, d); banho(cr, x, y + 14, 1.18, t, d); [gotas(x + l * 330, y - 200, T(2.91 + .06 * (l > 0)), 7, 480, .5, "#9FDCF5", 17, .1)(cr, t, d) for l in (-1, 1)]; kg76(cr, 540, y - 90, .66, "300", .05 * sen(t * 11)); return
        if t < T(3.65) - 1e-3: b2(cr, t, d); p.desenhar(cr, t, d); x, y = alto76(p, t, d); sofa_(cr, x, y + 12, 1.12, t, d); return
        RUA(cr, t, d); [rrect(cr, -60 + 170 * i, 1440, 100, 330, 4, (1, 1, 1), stroke=False) for i in range(8)]; [q(cr, t, d) for q in fv]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 2. Porque enquanto ela nao sabe, ela aguenta
@pl(4.140, "fita_adesiva:-23@4.20~0.3", "adesivo_plec:-26@4.33", "fita_adesiva:-27@4.46~0.2", cortes=())
def fita_():                                                                    # enquanto ela espera o sinal, o Pri sobe na escada e tapa o numero com fita
    b = chapado("#F2679B", "#E9558B"); l = V(LARA, 440, 1650, 1.16, lambda t: P(**CIMA, alcance=1.8, expr="surpreso", olhar=(-.7, -.3), cab=4 * sen(t * 9)), sem=1.0, anda=False); p = V(PRI, 700, 1206, 1.0, lambda t: P(**uma_(PRI, 1.0, -150, -372 + 14 * sen(t * 22), -1), bd=130, ad=20, expr="serio", olhar=(-.9, .1), vira=1), sem=2.0, anda=False, sombra=False); n = V(N, 900, 1690, 1.12, lambda t: P(**uma_(N, 1.12, -112, -330, -1), bd=112, ad=70, expr="feliz", olhar=(-.6, -.7)), sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(4.38) - 1e-3:
            b(cr, t, d); rrect(cr, -80, 300, 1240, 1500, 90, hexc("#F2679B"), lw=16); rrect(cr, 90, 1240, 190, 50, 22, hexc("#E9EDF4"), lw=12); [linha(cr, [(q, 420), (q - 150, 760)], hexc("#FF9FC2"), 34) for q in (900, 980)]; u = k01(t, 4.18, 4.33); kg76(cr, 540, 860, 2.3, "700", .02 * sen(t * 30) * (u < 1), u); x = 540 - 420 + 860 * u; braco_entra(cr, 1200, 1500, x + 30, 800 + 30 * u, PRI["camisa"], PRI["pele"], 130); circ(cr, x + 6, 780 + 30 * u, 62, hexc("#F7EFD9"), lw=12); circ(cr, x + 6, 780 + 30 * u, 26, hexc("#E6D9B8"), lw=9); u >= 1 and riscos(540, 860, T(4.33), .16, 14, 470, 620, (1, 1, 1), 17)(cr, t, d); return
        RUS(cr, t, d); l.desenhar(cr, t, d); x, y = alto76(l, t, d); fuscao(cr, x, y + 16, 1.16, t, .02 * sen(t * 6), 1.0); notas(230, 900, 3, "#5A4A7E", 160, 300)(cr, t, d)
        [linha(cr, [(q0, 1700), (q1, 1196)], c, w) for q0, q1 in ((610, 660), (790, 740)) for c, w in ((B.LINHA, 34), (hexc("#F7C948"), 17))]; [linha(cr, [(618 + 10 * i, 1640 - 110 * i), (782 - 10 * i, 1640 - 110 * i)], c, w) for i in range(5) for c, w in ((B.LINHA, 28), (hexc("#F7C948"), 13))]; p.desenhar(cr, t, d); n.desenhar(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(4.700, "assobio_mao:-30@4.71~0.25", "plic:-26@4.84", "boing:-25@5.00~0.25", "pop:-26@4.98", cortes=[(4.98, (540, 1010, 1.24))])
def naosabe_():                                                                 # ela olha pra cima, nao entende, e da de ombros com as duas maos; o fusca continua parado na cabeca
    bg = raios("#5FC2B0", "#76CFBF", 540, 900, .45); l = V(LARA, 540, 1960, 2.0, lambda t: P(**CIMA, alcance=1.7, expr="pensativo", olhar=(.5 * sen(t * 7), -1)) if t < T(4.98) else P(be=66, bd=66, ae=70 + 10 * sen(t * 16), ad=70 + 10 * sen(t * 16), expr="riso", olhar=(0, 0), cab=8 * sen(t * 8), pulo=26 * abs(sen(t * 10))), sem=1.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); l.desenhar(cr, t, d); x, y = alto76(l, t, d); fuscao(cr, x, y + 28, 1.82, t, .05 * sen(t * 8), 1.0); t < T(4.98) and [letras76(cr, "?", 540 + l_ * 400, 1010, 220, hexc("#FFD75A"), t, .2 * l_, pop_(t, 4.77 + .08 * i)) for i, l_ in enumerate((-1, 1))]
    return plano(None, [f], cam=C0, livre=True)


@pl(5.620, "ov_sopro:-25@5.63~0.35", "apito_juiz:-34@5.66~0.1", "palmas:-29@5.75~0.3")
def gira_():                                                                    # gira o fusca na ponta do dedo, que nem bola de basquete
    bg = raios("#F7C948", "#FAD86E", 640, 700, .5); l = V(LARA, 236, 1830, 1.45, lambda t: P(be=46, ae=-112, bd=20, expr="riso", olhar=(.7, -.8), cab=5 * sen(t * 11)), sem=1.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); l.desenhar(cr, t, d); maozona(cr, 630, 1290, 1.30, 3.14, LARA["pele"], LARA["camisa"], (1.45, .08, .05, .05), .5, 1, 900, (0, .02, .05, .10)); a = t * 15; k = math.cos(a); cr.save(); cr.translate(756, 912); cr.rotate(.10 * sen(t * 13)); cr.scale((.18 + .82 * abs(k)) * (1 if k > 0 else -1), 1); fuscao(cr, 0, 0, 1.42, t, 0, 0, False); cr.restore()
        for i in range(3): q = t * 15 + i * 2.1; cr.new_path(); cr.save(); cr.translate(756, 720 + 70 * i - 40); cr.scale(1, .20); cr.arc(0, 0, 400, q, q + 1.1); cr.restore(); cr.set_source_rgba(1, 1, 1, .85); cr.set_line_width(15); cr.stroke()
    return plano(None, [f], cam=C0, livre=True)


@pl(6.030, "grito_abafado:-26@6.04~0.35", "rachadura:-30@6.07~0.2")
def academia_():                                                                # quem sabe o peso nao levanta nada: dois fortoes nao tiram do chao um halter de 2 quilos
    a, b = (V(dict(pessoa(i, True), largo=1.5, camisa=hexc(c)), x, 1640, 1.16, lambda t, l=l: P(**duas_(dict(pessoa(5, True), largo=1.5), 1.16, l * 128 - 34, -214, l * 128 + 34, -214, agacha=88, inclina=-l * 6), inclina=-l * (6 + 4 * sen(t * 26)), agacha=88, expr="bravo", olhar=(l * .6, .9)), sem=1.0 + i, anda=False, corar=.9) for i, x, l, c in ((5, 262, 1, "#E2553F"), (1, 818, -1, "#4FA3E3")))
    return plano(ACA, [a, b, lambda cr, t, d: haltere76(cr, 540 + 4 * sen(t * 60), 1426, 1.45, 0, "2"), lambda cr, t, d: kg76(cr, 540, 660, 1.25, "2", .05 * sen(t * 12), 0, "#F2C24B", .5, t), suor(a), suor(b)], cam=(540, 1050, 1.02), livre=True)


# ==================================================================== 3. O seu Jair sobe a ladeira com uma geladeira nas costas. Ele acha que e a mochila
def jairzao(t0, t1, x0, x1, s=1.0):
    """seu Jair subindo a ladeira com a geladeira nas costas."""
    x = ate(x0, x1, t0, t1); v = V(J, x, lambda t, d: YL(x(t, d)) + 46, s, lambda t: P(be=40, bd=40, ae=-120, ad=-120, frente=(True, True), inclina=11, expr="feliz", olhar=(.6, -.2)), sem=2.0)
    def f(cr, t, d):
        X_, Y_ = x(t, d), YL(x(t, d)) + 46; q = .035 * sen(t * 13); geladeira76(cr, X_ - 118 * s, Y_ - 520 * s + 8 * abs(sen(t * 13)), .92 * s, .19 + q, max(0, sen(t * 6.5)) * .5, t); v.desenhar(cr, t, d); [linha(cr, [(X_ + a * s, Y_ - b * s), (X_ + a1 * s, Y_ - b1 * s)], c, w * s) for a, b, a1, b1 in ((6, 470, 78, 292),) for c, w in ((B.LINHA, 38), (hexc("#C8553D"), 21))]
    f.v, f.x = v, x; return f


@pl(6.360, "assobio_mao:-30@6.41~0.3", "passos:-26@7.05~0.35", "manha_rua:-34@6.41~0.8", cortes=[(7.08, (440, 1520, 2.6))])
def jair_():                                                                    # a cara contente do seu Jair, assobiando, com a alca no ombro; corte: o sapato subindo o asfalto em pe
    j = jairzao(6.375, 7.41, 250, 470); return plano(LAD, [j, lambda cr, t, d: notas(560, 820, 4, "#5A4A7E", 200, 260)(cr, t, d)], cam=(360, 1010, 1.72), livre=True)


@pl(7.410, "saco_arrasta:-28@7.43~0.5", "passos:-28@7.43~0.7", "vizinhos_oh:-31@7.65~0.4")
def ladeira_():                                                                 # a ladeira inteira: ele la no meio, menor que a geladeira; os vizinhos olham da janela e fecham a cortina
    j = jairzao(7.410, 8.02, 300, 560, .92); r = V(RAFA, 860, YL(860) + 60, .86, lambda t: P(be=126, bd=126, ae=26, ad=26, expr="surpreso", olhar=(-.8, .1), pulo=26 * abs(sen(t * 11))), sem=4.0, anda=False, vira=-1); return plano(LAD, [r, j], cam=lambda t, d: (520, 1000, .98) if t < T(7.78) - 1e-3 else (500, 1190, 1.62), livre=True)


@pl(8.020, "porta_abre:-25@8.11~0.25", "colher_panela:-29@8.18~0.2", "bola_quica" if False else "boing:-25@8.69~0.2", "boing:-27@8.85~0.2", "boing:-28@8.99~0.2", "bate_porta:-28@8.50~0.2", "risadinha:-28@9.19~0.25", cortes=[(8.63, (330, 1290, 1.16)), (9.11, (260, 1400, 1.75))])
def gela_():                                                                    # de costas so se ve a geladeira de pernas: a porta abre no balanco e cai uma laranja; a laranja desce a ladeira pulando e o Rafa pega la embaixo
    j = V(J, 540, 1830, 1.34, lambda t: P(costas=True, andar=t * 2.1 + .01, fundo_z=True, be=14, bd=14), sem=2.0, anda=False); r = V(RAFA, 150, 1700, 1.16, lambda t: P(be=66, bd=66, ae=52, ad=52, expr="surpreso", olhar=(.7, -.5), agacha=16, cab=4 * sen(t * 20)) if t < T(9.10) else P(**uma_(RAFA, 1.16, 90, -330, 1), be=140, ae=30, expr="riso", olhar=(.2, 0), pulo=40 * abs(sen(t * 10))), sem=4.0, anda=False); b1 = raios("#63BFEF", "#7CCBF2", 540, 900, .4)
    def f(cr, t, d):
        if t < T(8.63) - 1e-3: b1(cr, t, d); cr.save(); cr.translate(0, -150); j.desenhar(cr, t, d); q = sen(t * 13); geladeira76(cr, 540, 1080 + 10 * abs(q), 1.42, .05 * q, ek(t, 8.08, 8.23) * (1 - ek(t, 8.47, 8.57)), t); [(circ(cr, 700 + 300 * u + 60 * i, 1000 - 260 * u + 1100 * u * u, 48, hexc("#F2A03D"), lw=11), circ(cr, 690 + 300 * u + 60 * i, 986 - 260 * u + 1100 * u * u, 12, (1, .9, .7), stroke=False)) for i in range(2) for u in [k01(t, 8.20 + .1 * i, 8.71 + .1 * i)] if 0 < u < 1]; cr.restore(); return
        LAD(cr, t, d); r.desenhar(cr, t, d); u = k01(t, 8.63, 9.10); x = 980 - 790 * u; y = YL(x) + 40 - 260 * abs(sen(u * 9.42)) * (1 - .35 * u)
        if u < 1: circ(cr, x, y, 46, hexc("#F2A03D"), lw=11); circ(cr, x - 12, y - 14, 11, (1, .9, .7), stroke=False)
        else: a, b = mao(cr, 1); circ(cr, a, b - 30, 46, hexc("#F2A03D"), lw=11); circ(cr, a, b, 30, RAFA["pele"], lw=9); riscos(a, b - 30, T(9.10), .16, 10, 80, 150, (1, 1, 1), 11)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(9.469, "plic:-27@9.58", "pop:-24@9.92", "brilho:-29@9.93~0.3", cortes=())
def acha_():                                                                    # ele bate no ombro orgulhoso da alca; o pensamento mostra uma mochila
    bg = raios("#7DC46E", "#93D084", 540, 900, .45); j = V(J, 480, 1990, 1.62, lambda t: P(**uma_(J, 1.62, 90, -650 + 40 * abs(sen(t * 14)), 1), be=46 + 20 * sen(t * 12), pulo=30 * abs(sen(t * 9)), expr="riso", olhar=(.4, -.1) if t < T(9.91) else (.5, -.9), cab=4 * sen(t * 7)), sem=2.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); q = 30 * abs(sen(t * 9)); geladeira76(cr, 480, 1010 - q, 1.52, .05 * sen(t * 9), 0, t, False); j.desenhar(cr, t, d); cr.save(); cr.translate(0, -q); alcas76(cr, j, t, d); cr.restore(); notas(840, 1240, 3, "#FFFFFF", 180, 300)(cr, t, d); circ(cr, *mao(cr, 1), 48, J["pele"], lw=11); k = pop_(t, 9.92)
        if k > .03: cr.save(); cr.translate(806, 520); cr.scale(k, k); B._bolhas(cr, [(-120, 30, 110), (-40, -80, 130), (90, -60, 130), (150, 50, 110), (30, 90, 130), (-60, 90, 110)], (1, 1, 1)); mochila76(cr, 10, 20, .80 + .04 * sen(t * 14)); cr.restore(); [circ(cr, *q, r, (1, 1, 1), lw=10) for *q, r in ((690, 760, 34), (640, 850, 20))]
    return plano(None, [f], cam=lambda t, d: (470, 1010, 1.4) if t < T(9.82) - 1e-3 else C0, livre=True)


@pl(10.025, "sinal_escola:-31@10.03~0.4", "escola_amb:-32@10.06~0.6", "risadinha:-28@10.37~0.25", cortes=())
def mochila_():                                                                 # na fila da escola: tres criancas de mochila e ele de geladeira, todos no mesmo passo; de frente, ele segura as alcas que nem as criancas
    ks = ((RAFA, 130, "#4FA3E3", .98), (PRI, 390, "#F2A03D", .98), (LARA, 960, "#8E7CC9", .98)); cs = [V(L, x, 1650, s, lambda t, i=i: P(costas=True, andar=t * 2.4 + .01 + i * .2, fundo_z=True, be=10, bd=10), sem=1.0 + i, anda=False) for i, (L, x, c, s) in enumerate(ks)]; jc = V(J, 690, 1650, .98, lambda t: P(costas=True, andar=t * 2.4 + .3, fundo_z=True, be=10, bd=10), sem=5.0, anda=False)
    fr = [V(L, x, y, s, lambda t, i=i: P(**maos_(L_, s_, 62 * s_, -258 * s_), expr="riso" if i != 1 else "feliz", olhar=((.8, -.5), (0, 0), (-.8, -.5))[i], pulo=24 * abs(sen(t * 10 + i))) if i != 1 else P(**maos_(J, 1.42, 84 * 1.42, -330 * 1.42), expr="feliz", olhar=(0, 0), cab=5 * sen(t * 8)), sem=2.0 + i, anda=False) for i, (L, x, y, s, L_, s_) in enumerate(((RAFA, 170, 1800, 1.3, RAFA, 1.3), (J, 540, 1880, 1.42, J, 1.42), (LARA, 930, 1800, 1.3, LARA, 1.3)))]; b = raios("#F2A0B8", "#F5B2C6", 540, 900, .45)
    def escola(cr, t, d): ceu_(cr, "#7FD0F2", "#FFF3DC", 1200); nuvens(170, 4, 74, 1.1)(cr, t, d); rrect(cr, -60, 560, 1200, 820, 8, hexc("#F2C96B"), lw=13); rrect(cr, -90, 510, 1260, 70, 10, hexc("#C8553D"), lw=12); [rrect(cr, q, 680, 170, 200, 8, hexc("#CFEAF5"), lw=11) for q in (40, 270, 640, 870)]; rrect(cr, 330, 960, 420, 420, 10, hexc("#6A5AA8"), lw=13); linha(cr, [(540, 970), (540, 1370)], B.LINHA, 10); rrect(cr, 330, 600, 420, 100, 12, (1, 1, 1), lw=12); texto(cr, "ESCOLA", 540, 678, 82, hexc("#C8553D")); faixa(cr, 1380, "#DDD3E4"); [linha(cr, [(q, 1390), (q * 1.5 - 270, 1920)], hexc("#CBBFD6"), 7) for q in range(-200, 1400, 170)]
    def f(cr, t, d):
        if t < T(10.32) - 1e-3: cen(escola, LN, .74)(cr, t, d); [(v.desenhar(cr, t, d), mochila76(cr, x, 1650 - 236 * s + 8 * sen(t * 15 + i), .72, c)) for i, (v, (L, x, c, s)) in enumerate(zip(cs, ks))]; jc.desenhar(cr, t, d); geladeira76(cr, 690, 1650 - 470 + 8 * sen(t * 15), .98, .03 * sen(t * 15), 0, t, False); return
        b(cr, t, d); geladeira76(cr, 540, 1010, 1.40, .03 * sen(t * 10), 0, t, False); [(v.desenhar(cr, t, d), alcas76(cr, v, t, d, ("#4FA3E3", "#C8553D", "#8E7CC9")[i])) for i, v in ((0, fr[0]), (2, fr[2]), (1, fr[1]))]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 4. A dona Cida passeia com um cavalo no colo. Ninguem teve coragem de falar que nao e um gato
def coracoes(x, y, n=4, larg=300, alt=420, tam=46, per=1.1):
    """coracoes subindo."""
    def cora(cr, a, b, r, c): cr.new_path(); cr.move_to(a, b + r); cr.curve_to(a - 1.7 * r, b - .1 * r, a - .8 * r, b - 1.3 * r, a, b - .35 * r); cr.curve_to(a + .8 * r, b - 1.3 * r, a + 1.7 * r, b - .1 * r, a, b + r); cr.close_path(); B.fill_stroke(cr, hexc(c), lw=9)
    def f(cr, t, d):
        for i in range(n): u = (t / per + i / n) % 1; k = min(1, u * 6) * (1 - max(0, (u - .8) / .2)); k > .05 and cora(cr, x + larg * (sorte(i) - .5) + 26 * sen(t * 5 + i), y - alt * u, tam * k * (.8 + .5 * sorte(i, 2)), ("#F2679B", "#E2453B", "#FF9FC2")[i % 3])
    return f


@pl(10.650, "cochicho:-28@10.72~0.5", "letra_plin:-29@10.89~0.2", "boing:-24@11.60~0.25", "plic:-27@11.67", "manha_rua:-34@10.67~1.0", cortes=())
def cida_():                                                                    # a dona Cida faz voz de nenem pra alguma coisa embrulhada na manta de lacinho; corte: do lado do sapato dela balanca um rabo de cavalo
    c = V(CD, 540, 2360, 2.3, lambda t: P(**maos_(CD, 2.3, 190, -640), expr="riso" if (t * 3) % 1 < .5 else "feliz", olhar=(.1 * sen(t * 9), .9), cab=9 * sen(t * 7), inclina=2.5 * sen(t * 7)), sem=3.0, anda=False); 
    def f(cr, t, d):
        if 1:
            CAL(cr, t, d); c.desenhar(cr, t, d); q = 16 * sen(t * 7); u = pop_(t, 11.60) if t > T(11.53) else 0; u > .02 and [([linha(cr, [(X_ + q, 1600), (X_ + q + 26 * sen(t * 12 + i), 1600 + 200 * u), (X_ + q + 60 * sen(t * 12 + i), 1600 + 350 * u)], c_, w) for c_, w in ((B.LINHA, 112), (hexc(CAV), 84))], linha(cr, [(X_ + q + 48 * sen(t * 12 + i), 1600 + 290 * u), (X_ + q + 60 * sen(t * 12 + i), 1600 + 350 * u)], (1, 1, 1), 84), rrect(cr, X_ + q + 60 * sen(t * 12 + i) - 62, 1600 + 350 * u, 124, 80, 20, hexc("#4A3528"), lw=14)) for i, X_ in enumerate((330, 470, 640, 780))]; u > .02 and [linha(cr, [(850 + q, 1540), (980 + q + 40 * sen(t * 14), 1600), (960 + 14 * j + q + 90 * sen(t * 14 + .4 * j), 1890 - 14 * abs(j))], c_, w) for c_, w in ((B.LINHA, 44), (hexc(CRI), 26)) for j in (-2, -1, 0, 1, 2)]; [ellipse(cr, 540 + q + a, 1560 + b, r, r * .62, hexc(k), lw=14) for a, b, r, k in ((-230, 40, 250, "#F28FB8"), (230, 30, 260, "#F28FB8"), (0, 10, 330, "#F2A9C8"))]; [poly(cr, [(300 + q, 1420), (300 + q + l * 120, 1350 + 20 * sen(t * 11)), (300 + q + l * 120, 1490)], hexc("#E2453B"), lw=13) for l in (-1, 1)]; circ(cr, 300 + q, 1420, 34, hexc("#F2605A"), lw=12); [circ(cr, *mao(cr, l), 66, CD["pele"], lw=13) for l in (-1, 1)]; coracoes(540, 700, 5, 900, 560, 60)(cr, t, d); return
        q = 0; x = 0; a = x + 220; cr.new_path(); cr.move_to(a - 26, 1100); cr.curve_to(a - 90 + 30 * q, 1300, a - 110 + 110 * q, 1460, a - 20 + 190 * q, 1650); cr.curve_to(a + 60 + 150 * q, 1560, a + 110 + 90 * q, 1380, a + 26, 1100); cr.close_path(); B.fill_stroke(cr, hexc(CRI), lw=13); [(cr.new_path(), cr.move_to(a + z * .4, 1140), cr.curve_to(a + z + 20 * q, 1300, a + z * 1.3 + 90 * q, 1440, a - 10 + z * .5 + 165 * q, 1590), cr.set_source_rgb(*cla(hexc(CRI), .22)), cr.set_line_width(8), cr.stroke()) for z in (-34, 6, 44)]
    return plano(None, [f], cam=lambda t, d: C0 if t < T(11.08) - 1e-3 else (540, 900, 1.28) if t < T(11.53) - 1e-3 else (560, 1500, 1.18), livre=True)


@pl(12.091, "ov_sopro:-25@12.10~0.2", "cavalo:-22@12.18~0.7", "latido:-29@12.74~0.2", "beijo" if False else "pop:-27@12.89", "brilho:-29@13.03~0.3", cortes=())
def cavalo_():                                                                  # aparece inteiro: um cavalo de barriga pra cima no colo dela; corte: a cara dele, apaixonado, ganhando carinho no queixo
    c = V(CD, ate(470, 660, 12.091, 12.70), 1790, 1.32, lambda t: P(**maos_(CD, 1.32, 130, -262), expr="riso", olhar=(-.3, .5), giro=.3), sem=3.0); bg = raios("#F7A1C4", "#FAB7D2", 540, 860, .5)
    def f(cr, t, d):
        if t < T(12.70) - 1e-3: CAL(cr, t, d); c.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]; x = c.pos(t, d)[0]; cavalo_colo76(cr, x + 40, 1462 + 8 * sen(t * 13), .98, t * 1.6, .5 * (sen(t * 9) > 0), (.5, -.3)); [(linha(cr, [(a + l * 60, b + 96), (a, b + 60)], B.LINHA, 74), linha(cr, [(a + l * 60, b + 96), (a, b + 60)], CD["pele"], 52), circ(cr, a, b + 56, 40, CD["pele"], lw=10)) for l, (a, b) in zip((-1, 1), h)]; return
        bg(cr, t, d); cara_cavalo76(cr, 540, 760, 2.15, .10 * sen(t * 8), t, .35 + .3 * sen(t * 12), (.2 * sen(t * 6), -.2), (t * 2.2) % 1 < .32); q = 26 * sen(t * 20); braco_entra(cr, 1240, 1700, 700 + q, 1400, CD["camisa"], CD["pele"], 130); [circ(cr, 640 + q - 40 * i, 1392 - 12 * i, 36, CD["pele"], lw=11) for i in range(3)]; [coracoes(z, 1080, 4, 180, 820, 62, .9)(cr, t, d) for z in (130, 960)]
    return plano(None, [f], cam=C0, livre=True)


@pl(13.470, "ov_pisca:-29@13.51~0.2", "grito_abafado:-29@13.59~0.2", "encaixe:-24@13.94", "encaixe:-25@14.01", "encaixe:-26@14.06", cortes=[(13.92, (540, 1010, 1.62))])
def ninguem_():                                                                 # os vizinhos levantam o dedo, abrem a boca pra falar... e fecham, um por um
    vs = [V(L, x, 1700, 1.12, lambda t, i=i, L=L: P(**uma_(L, 1.12, 104, -372 + 16 * sen(t * 20 + i), 1), be=20, expr="surpreso", olhar=(.1, -.1), cab=-4 + 4 * sen(t * 14 + i)) if t < T(13.94 + .07 * i) else P(be=10, bd=10, expr="serio", olhar=(.2 * (1 if (t * 4 + i * .3) % 1 < .5 else -1), -.8), agacha=8, cab=5 * sen(t * 12 + i)), sem=1.0 + i, anda=False) for i, (L, x) in enumerate(((J, 210), (PR, 540), (ZE, 880)))]
    def f(cr, t, d):
        CAL(cr, t, d)
        for i, v in enumerate(vs):
            v.desenhar(cr, t, d); a = T(13.94 + .07 * i)
            if t < a: dedo_(cr, v.L, 1, 1.12)
            else: x, y = v.cabeca(t, d)[:2]; u = min(1, (t - a) / .06); y += 76 + 9; rrect(cr, x - 62, y - 14, 124, 30, 10, hexc("#C9CED8"), lw=8); linha(cr, [(x - 54, y + 1), (x + 54, y + 1)], B.LINHA, 5); [linha(cr, [(q, y - 8), (q, y + 10)], B.LINHA, 5) for q in range(int(x) - 48, int(x) + 50, 16)]; rrect(cr, x - 58 + 108 * u, y - 10, 24, 44, 6, hexc("#E2453B"), lw=7)
    return plano(None, [f], cam=C0, livre=True)


@pl(14.160, "coracao:-27@14.18~0.35", "risco_caneta:-24@14.60~0.3", "carimbo:-25@14.80", cortes=())
def vet_():                                                                     # o veterinario treme, sua, olha pros lados... e escreve GATO na ficha
    v = V(VETE, 540, 2130, 1.95, lambda t: P(**maos_(VETE, 1.95, 80, -520 + 8 * sen(t * 50)), expr="medo", olhar=(.9 * (1 if sen(t * 14) > 0 else -1), .1), treme=0, cab=3 * sen(t * 40)), sem=5.0, anda=False); bg = raios("#7FD0C0", "#93DCCD", 540, 900, .45)
    def f(cr, t, d):
        if t < T(14.57) - 1e-3: VEB(cr, t, d); v.desenhar(cr, t, d); x, y = v.cabeca(t, d)[:2]; suor(v)(cr, t, d); return
        bg(cr, t, d); u = k01(t, 14.59, 14.79); ficha76(cr, 540, 760, 1.28, -.03, u * .97 if t < T(14.80) else 1.0); a, b = 540 - 230 + 460 * u, 940 + 40 * sen(t * 60) * (u < 1); t < T(14.84) and braco_entra(cr, 1200, 1760, a + 90, b + 70, VETE["camisa"], VETE["pele"], 120); t < T(14.84) and [linha(cr, [(a, b), (a + 110, b + 84)], c, w) for c, w in ((B.LINHA, 38), (hexc("#4FA3E3"), 20))]; riscos(836, 1090, T(14.80), .14, 12, 90, 190, (1, 1, 1), 14)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(14.930, "gato:-26@14.94~0.25", "pop:-24@15.19", "gato:-22@15.21~0.35", "vizinhos_oh:-28@15.50~0.35", "brilho:-29@15.53~0.3", cortes=())
def gato_():                                                                    # na mesa do veterinario, o cavalo tenta miar; a dona Cida se derrete
    c = V(CD, 130, 1700, 1.12, lambda t: P(**MAOSC, expr="riso", olhar=(.8, -.2), cab=6 * sen(t * 8)), sem=3.0, anda=False); MAOSC = maos_(CD, 1.12, 60, -500); v = V(VETE, 936, 1700, 1.12, lambda t: P(**apt_(24, 1), expr="medo", olhar=(-.8, -.2), cab=3 * sen(t * 40)), sem=5.0, anda=False); bg = raios("#F2C14E", "#F6CE6C", 540, 900, .5)
    a = V(CD, 700, 2010, 1.7, lambda t: P(**duas_(CD, 1.7, -330, -560, -230, -760), expr="riso", olhar=(-.5, 0), cab=-8 + 3 * sen(t * 12)), sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(15.16) - 1e-3: VEB(cr, t, d); mesa_vet76(cr); c.desenhar(cr, t, d); v.desenhar(cr, t, d); cavalo_senta76(cr, 540, 1420, .92, t, 0, (.9 * sen(t * 10), 0), False); return
        if t < T(15.50) - 1e-3: bg(cr, t, d); cara_cavalo76(cr, 500, 900, 2.0, .06 * sen(t * 11), t, 1.0 * abs(sen(t * 11)), (0, -.5), False); balao(cr, 730, 400, 240, 146, "MIAU?", (690, 660), pop_(t, 15.18), 112); return
        VEB(cr, t, d); cara_cavalo76(cr, 330, 900, 1.45, .14 + .04 * sen(t * 12), t, 0, (.4, .1), True); a.desenhar(cr, t, d); coracoes(480, 760, 7, 1000, 560, 64)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 5. E eu carrego a caixa de ferramentas do meu pai faz cinco anos. Com uma mao so. Todo mundo para pra olhar. Eu achava que era o meu cabelo
def com_caixa(v, s=.55, lado=1, giro=.10, fr=8.0, r=30, placa=0.0):
    """quem segura a caixa vermelha: desenha a pessoa, a caixa pendurada na mao e a mao por cima da alca."""
    def f(cr, t, d): v.desenhar(cr, t, d); a, b = mao(cr, lado); caixa76(cr, a, b, s, giro * sen(t * fr), t, "PAI", placa); circ(cr, a, b, r, v.L["pele"], lw=10)
    f.v = v; return f


@pl(15.849, "passos:-26@15.88~0.7", "rachadura:-26@16.36~0.2", "rachadura:-26@16.50~0.2", "impacto:-30@16.17~0.2", cortes=[(16.31, (560, 1020, 1.0))])
def eu_():                                                                      # o Nino vem andando contente com a caixa vermelha; corte aberto: o asfalto racha a cada passo dele, e ele nem repara
    n = com_caixa(V(N, ate(170, 700, 15.849, 16.65), 1600, 1.25, lambda t: P(be=26 + 12 * sen(t * 13), bd=14, ad=0, expr="feliz", olhar=(.3, -.2)), sem=1.0), .58)
    def racha(cr, t, d): x = n.v.pos(t, d)[0]; [cratera76(cr, q, 1608 + 14 * (i % 2), .26, min(1, (x - q) / 40)) for i, q in enumerate((250, 350, 450, 550, 650)) if x > q]; [fumaca(q, 1590, T(15.849 + .76 * (q - 170) / 530), .3, 60, "#C9C2DC", 5, 40)(cr, t, d) for q in (250, 350, 450, 550, 650)]
    return plano(RUA, [racha, n], cam=(330, 1190, 1.75), livre=True)


def martelo_(cr, x, y, s, rot): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -18, -40, 36, 300, 10, hexc("#C98A4E"), lw=11); rrect(cr, -90, -110, 180, 80, 14, hexc("#8A8496"), lw=12); cr.restore()


def chave_(cr, x, y, s, rot): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -24, -20, 48, 280, 14, hexc("#C9CED8"), lw=11); circ(cr, 0, -60, 70, hexc("#C9CED8"), lw=12); circ(cr, 0, -60, 34, hexc("#5A5470"), lw=11); linha(cr, [(-8, 40), (-8, 200)], (1, 1, 1), 8); cr.restore()


def bigorna_(cr, x, y, s, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-190, -110), (170, -110), (170, -40), (70, -30), (56, 40), (120, 90), (-120, 90), (-56, 40), (-70, -20), (-150, -50)], hexc("#5A5470"), lw=13); linha(cr, [(-130, -90), (60, -90)], cla(hexc("#5A5470"), .4), 11); cr.restore()


def serrote_(cr, x, y, s, rot): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-46, 60), (-34, -260), (30, -240), (60, 60)] , hexc("#D9DDE8"), lw=11); [linha(cr, [(-46 + .04 * q, 40 - q), (-64 + .04 * q, 26 - q)], B.LINHA, 7) for q in range(0, 280, 32)]; rrect(cr, -60, 50, 130, 110, 26, hexc("#3FA796"), lw=12); cr.restore()


@pl(16.650, "gaveta_fecha:-28@16.67~0.2", "ov_liga:-27@17.02~0.2", "colher_panela:-26@17.07~0.3", "impacto:-25@17.25~0.3", "chaves:-27@17.13~0.4", cortes=())
def caixa_():                                                                   # a caixa de perto, com PAI escrito; abre e pula de tudo: martelo, serrote, chave... e uma bigorna
    b1 = raios("#FFD061", "#FFDB82", 540, 900, .45); b2 = raios("#4F9FDC", "#66AEE4", 540, 1100, .5)
    def f(cr, t, d):
        if t < T(17.01) - 1e-3: b1(cr, t, d); q = .11 * sen(t * 9); braco_entra(cr, 620, -220, 540, 560, N["camisa"], N["pele"], 150); caixa76(cr, 540, 560, 1.72, q, t); circ(cr, 540, 560, 84, N["pele"], lw=15); [circ(cr, 540 + a, 604, 32, N["pele"], lw=11) for a in (-52, -4, 44)]; return
        b2(cr, t, d); cr.save(); cr.translate(0, -150); c = hexc(CXV)
        for i, (fn, x, s, r, a, h) in enumerate(((serrote_, 330, 1.12, -.30, 17.04, 640), (martelo_, 470, 1.20, .10, 17.09, 760), (chave_, 640, 1.15, -.06, 17.14, 700), (bigorna_, 780, 1.10, .16, 17.22, 420))): u = pop_(t, a); u > .02 and fn(cr, x + (x - 540) * .25 * u, 1240 - h * u * .82 + 12 * sen(t * 11 + i), s, r + .10 * sen(t * 9 + i))
        poly(cr, [(110, 1190), (970, 1190), (920, 1050), (160, 1050)], esc(c, .38), lw=17); rrect(cr, 96, 1180, 888, 520, 34, c, lw=20); rrect(cr, 96, 1180, 888, 96, 24, cla(c, .22), lw=14); rrect(cr, 380, 1352, 320, 170, 10, hexc("#F7EFD9"), lw=13); texto(cr, "PAI", 540, 1482, 132, B.LINHA); riscos(540, 1100, T(17.02), .2, 14, 420, 640, (1, 1, 1), 17)(cr, t, d); cr.restore()
    return plano(None, [f], cam=C0, livre=True)


@pl(17.600, "saco_arrasta:-28@17.62~0.3", "suspiro:-28@17.72~0.3", "plic:-25@17.91", "brilho:-29@17.94~0.25")
def pai_():                                                                     # cinco anos antes: o pai treme, sua, entrega a caixa; o Nino pequenininho pega com uma mao
    u = lambda t: ek(t, 17.86, 17.94); p = V(PAI, 330, 1700, 1.16, lambda t: P(**duas_(PAI, 1.16, 90, -300, 250, -300, inclina=8), inclina=8, agacha=26, expr="bravo", corar=.9, olhar=(.5, .6), cab=4 * sen(t * 44)) if t < T(17.90) else P(be=30, bd=112, ae=-60, ad=80, expr="cansado", olhar=(.6, .4), agacha=14), sem=2.0, anda=False); n = V(N, 800, 1700, .80, lambda t: P(**duas_(N, .80, -110, -330, 100, -330), expr="surpreso", olhar=(-.7, -.6)) if t < T(17.90) else P(**uma_(N, .80, -152, -290, -1), bd=60, ad=60, expr="riso", olhar=(-.3, 0), pulo=30 * abs(sen(t * 11))), sem=1.0, anda=False)
    def f(cr, t, d):
        n.desenhar(cr, t, d); a, b = mao(cr, -1); p.desenhar(cr, t, d); k = u(t); x0, y0 = 330 + 176, 1700 - 330 + 6 * sen(t * 50); x, y = x0 + (a - x0) * k, y0 + (b - y0) * k; caixa76(cr, x, y, .52, .03 * sen(t * 40) * (1 - k), t); t > T(17.94) and circ(cr, a, b, 26, N["pele"], lw=9); t < T(17.88) and [circ(cr, x + q, y, 30, PAI["pele"], lw=10) for q in (-36, 30)]; t < T(17.90) and suor(p)(cr, t, d); t > T(17.94) and pisca([(x - 90, y - 60), (x + 120, y - 10)], T(17.94), .3, 44)(cr, t, d)
    return plano(OFI, [f], cam=(560, 1235, 1.12), livre=True)


@pl(18.123, "plic:-25@18.14", "plic:-25@18.39", "plic:-25@18.65", "plic:-25@18.91", "carimbo:-24@19.17", "passos:-31@18.15~1.0")
def cinco_():                                                                   # cinco anos em cinco cortes: o Nino cresce, a roupa muda, a caixa e a mesma
    cs = (("#F28E6A", "#F5A083"), ("#5FB3E6", "#79C0EB"), ("#7DC46E", "#93D084"), ("#A98BE0", "#B89DE7"), ("#F7C948", "#FAD66E")); rs = ("#F2C230", "#E2553F", "#3FA796", "#4FA3E3", None); bg = [raios(a, b, 540, 900, .6) for a, b in cs]
    ns = [com_caixa(V(dict(N, camisa=hexc(rs[i])) if rs[i] else N, 425, 1345, .84 + .13 * i, lambda t: P(be=26 * sen(t * 16), bd=12, ad=0, andar=t * 2.6 + .01, giro=.5, expr="riso", olhar=(.3, 0)), sem=1.0, anda=False), .52, 1, .12, 12, 24 + 2 * i) for i in range(5)]
    def f(cr, t, d): i = max(0, min(4, int((t + 1e-3) / .26))); bg[i](cr, t, d); letras76(cr, str(i + 1), 820, 560, 420, (1, 1, 1), t, .08, 1 + .25 * math.exp(-((t % .26) if i < 4 else t - 1.04) * 30)); ns[i](cr, t, d); letras76(cr, "ANO" if i == 0 else "ANOS", 820, 700, 110, hexc("#FFE27A"), t, .08)
    return plano(None, [f], cam=C0, livre=True)


def sorvete_(cr, x, y, s=1.0, rot=0.0):
    """casquinha. (x, y) = onde a mao segura."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-44, -60), (44, -60), (0, 70)], hexc("#E0A45A"), lw=10); circ(cr, 0, -96, 56, hexc("#FF9FC2"), lw=10); circ(cr, 0, -160, 44, hexc("#FFF1D0"), lw=10); circ(cr, 4, -210, 14, hexc("#E2453B"), lw=6); cr.restore()


@pl(19.500, "ov_pisca:-29@19.52~0.2", "encaixe:-26@19.77", "ov_sopro:-26@20.16~0.2", "boing:-27@20.26~0.2", cortes=())
def mao_():                                                                     # uma mao na caixa, a outra no sorvete; a mao pequena na alca; e ele ainda coca a cabeca com a mao da caixa
    n = com_caixa(V(N, 470, 1790, 1.45, lambda t: P(**uma_(N, 1.45, -262, -470 + 20 * sen(t * 12), -1), bd=14, ad=0, expr="riso", olhar=(-.6, .1), cab=-5 + 3 * sen(t * 9)), sem=1.0, anda=False), .74, 1, .14, 9, 40); b2 = raios("#E98BB4", "#EF9FC2", 540, 900, .5); c = V(N, 520, 1730, 1.5, lambda t: P(be=20, bd=128, ad=36 + 12 * sen(t * 26), expr="pensativo", olhar=(.2, -.3), cab=-7, alcance=1.5), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(19.75) - 1e-3: RUS(cr, t, d); n(cr, t, d); a, b = mao(cr, -1); sorvete_(cr, a, b, 1.15, -.16); circ(cr, a, b, 40, N["pele"], lw=11); return
        if t < T(20.15) - 1e-3: b2(cr, t, d); q = .10 * sen(t * 12); caixa76(cr, 540, 800, 2.3, q, t); braco_entra(cr, 700, -300, 552, 760, N["camisa"], N["pele"], 170); circ(cr, 540, 790, 104, N["pele"], lw=17); [rrect(cr, 540 + a - 26, 790, 52, 104, 26, N["pele"], lw=13) for a in (-66, -12, 42)]; riscos(540, 800, T(19.77), .16, 12, 190, 300, (1, 1, 1), 16)(cr, t, d); return
        RUS(cr, t, d); c.desenhar(cr, t, d); a, b = mao(cr, 1); caixa76(cr, a + 30, b - 6, .80, -.2 + .16 * sen(t * 26), t); circ(cr, a, b, 42, N["pele"], lw=11)
    return plano(None, [f], cam=C0, livre=True)


@pl(20.485, "disco_risca:-26@20.52~0.3", "passos:-29@20.52~0.5", "vizinhos_oh:-28@20.90~0.3", cortes=[(20.87, (720, 860, 1.75))])
def mundo_():                                                                   # todo mundo congela no meio do que fazia, com a carga na cabeca, e so os olhos acompanham o Nino passar
    x = ate(60, 560, 20.485, 21.18); n = com_caixa(V(N, x, 1760, 1.2, lambda t: P(be=26 * sen(t * 13), bd=14, ad=0, expr="feliz", olhar=(.2, -.2)), sem=1.0), .56); o = lambda t, q: max(-1, min(1, (x(t, 1) - q) / 260))
    vs = [V(L, q, 1420, s, lambda t, q=q, a=a: P(**CIMA, alcance=a, expr="surpreso", olhar=(o(t, q), .5)), sem=2.0 + i, anda=False, idle=0) for i, (L, q, s, a) in enumerate(((LARA, 190, 1.0, 1.8), (ZE, 540, .95, 1.25), (PR, 880, .95, 1.25)))]
    return plano(RUA, [leva_(vs[0], lambda cr, x, y, t, d: fuscao(cr, x, y + 14, .84, t, 0, 1.0)), leva_(vs[1], lambda cr, x, y, t, d: banho(cr, x, y + 10, .62, 0, d)), leva_(vs[2], lambda cr, x, y, t, d: sofa_(cr, x, y + 10, .52, t, d)), n], cam=C0, livre=True)


@pl(21.180, "saco_arrasta:-24@21.20~0.3", "ov_corte:-28@21.38~0.2", "vizinhos_oh:-28@21.43~0.2")
def freio_():                                                                   # ate o onibus freia; os passageiros grudam a cara no vidro
    x = lambda t: 540 + 700 * (1 - ek(t, 21.15, 21.38)); caras = [lambda cr, L=L, i=i: V(L, 0, (330 if L["adulto"] else 236), .62, lambda t: P(**maos_(L, .62, 60, (-440 if L["adulto"] else -300) * .62), expr="surpreso", olhar=(-.2, 1)), sem=1.0 + i, anda=False, sombra=False).desenhar(cr, B.K.get("tg", 0), 1) for i, L in enumerate((pessoa(0, True), VOVO, pessoa(4), pessoa(1, True), CD))]
    def f(cr, t, d): RUS(cr, t, d); b = 26 * math.exp(-max(0, t - T(21.38)) * 9) * sen((t - T(21.38)) * 34) if t > T(21.38) else 0; fumaca(x(t) + 380, 1660, T(21.19), .4, 130, "#E9E4F2", 9, 60)(cr, t, d); onibus76(cr, x(t), 1690 + b, 1.24, "#F2C230", caras, t); [linha(cr, [(x(t) + 660 + 30 * i, 1200 + 110 * i), (x(t) + 860 + 30 * i, 1200 + 110 * i)], (1, 1, 1), 14) for i in range(4) if t < T(21.36)]
    return plano(None, [f], cam=C0, livre=True)


@pl(21.540, "relogio_tique:-27@21.56~0.45", "ov_pisca:-29@21.71~0.2")
def olhos_():                                                                   # cinco fileiras de olhos virando juntas, da esquerda pra direita
    bg = raios("#5A4FB8", "#6E63C8", 540, 900, .5); ls = ((VD, 190, 1.12, 940), (CD, 560, 1.12, 940), (J, 910, 1.12, 940), (RAFA, 170, 1.32, 1510), (LARA, 540, 1.32, 1510), (LEO, 910, 1.32, 1510)); vs = [V(L, x, y, s, lambda t: P(expr="surpreso", olhar=(-1 + 2 * ek(t, 21.59, 21.85), .4)), sem=1.0 + i, anda=False, idle=.2) for i, (L, x, s, y) in enumerate(ls)]
    return plano(bg, vs, cam=(540, 760, 1.0), livre=True)


def reflexo_(v, a=.42):
    """a pessoa refletida no vidro da vitrine."""
    def f(cr, t, d): cr.save(); cr.rectangle(158, 428, 764, 804); cr.clip(); cr.push_group(); v(cr, t, d) if not hasattr(v, "desenhar") else v.desenhar(cr, t, d); cr.pop_group_to_source(); cr.paint_with_alpha(1 - a * .5); cr.set_source_rgba(.75, .90, .97, a); cr.rectangle(158, 428, 764, 804); cr.fill(); cr.restore()
    return f


@pl(21.938, "ov_sopro:-28@22.00~0.2", "assobio_mao:-30@22.12~0.3", "brilho:-26@22.45~0.4", "ventilador:-31@22.45~0.5", "camera:-26@22.68~0.2", "plic:-26@22.97", cortes=())
def cabelo_():                                                                  # na vitrine do salao ele ajeita o cacho e pisca; propaganda de xampu; corte: ta todo mundo olhando a caixa, ninguem olha o cabelo
    n = V(N, 540, 1500, 1.30, lambda t: P(be=20, bd=126 + 10 * sen(t * 17), ad=74, expr="riso" if t > T(22.23) else "feliz", olhar=(.1, -.3), cab=7 * sen(t * 6)), sem=1.0, anda=False); k = V(N, 470, 1960, 1.40, lambda t: P(costas=True, be=20, bd=126 + 10 * sen(t * 17), ad=74), sem=1.0, anda=False)
    b2 = raios("#F2679B", "#F584AE", 540, 900, .5); g = V(N, 540, 1960, 2.15, lambda t: P(be=134, ae=70, bd=20, expr="calmo" if t < T(22.53) else "riso", cab=-12 + 24 * ek(t, 22.47, 22.57), olhar=(.4, 0)), sem=1.0, anda=False); b3 = raios("#6A5AD0", "#8070DE", 540, 900, .5); h = V(N, 540, 2060, 2.2, lambda t: P(**CINTURA_, expr="riso", olhar=(0, 0), cab=10), sem=1.0, anda=False); CINTURA_ = dict(be=46, bd=46, ae=-112, ad=-112)
    m = com_caixa(V(N, 540, 1690, 1.25, lambda t: P(be=134, ae=70, bd=16, ad=0, expr="riso", olhar=(-.2, -.4), cab=8 * sen(t * 9)), sem=1.0, anda=False), .60); vs = [V(L, x, y, s, lambda t, l=l: P(expr="surpreso", olhar=(l, .8), curva=6 * l), sem=2.0 + i, anda=False, idle=.3) for i, (L, x, y, s, l) in enumerate(((VD, 150, 1560, .95, .9), (J, 330, 1500, .92, .8), (PR, 760, 1500, .92, -.5), (CD, 950, 1560, .95, -.8)))]
    def f(cr, t, d):
        if t < T(22.44) - 1e-3: VIT(cr, t, d); reflexo_(n)(cr, t, d); k.desenhar(cr, t, d); t > T(22.23) and pisca([(700, 700), (400, 640)], T(22.23), .3, 60)(cr, t, d); return
        if t < T(22.65) - 1e-3: b2(cr, t, d); [linha(cr, [(-60 + 200 * i + 1300 * ((t * 1.7 + i * .2) % 1) - 200, 460 + 150 * i), (120 + 200 * i + 1300 * ((t * 1.7 + i * .2) % 1) - 200, 440 + 150 * i)], (1, 1, 1), 12) for i in range(5)]; g.desenhar(cr, t, d); pisca([(280, 640), (820, 600), (540, 470), (900, 900), (180, 960)], T(22.46), .26, 90)(cr, t, d); return
        if t < T(22.95) - 1e-3: b3(cr, t, d); h.desenhar(cr, t, d); u = t - T(22.68); 0 <= u < .10 and (cr.set_source_rgba(1, 1, 1, .85 * (1 - u / .10)), cr.paint()); pisca([(250, 560), (840, 560)], T(22.69), .24, 100)(cr, t, d); letras76(cr, "CABELO", 540, 330, 190, hexc("#FFE27A"), t, -.05, pop_(t, 22.67)); return
        RUA(cr, t, d); [v.desenhar(cr, t, d) for v in vs]; m(cr, t, d); a, b = mao(cr, 1); [linha(cr, [(a + 200 * math.cos(q), b + 140 + 150 * sen(q)), (a + (250 + 20 * sen(t * 20)) * math.cos(q), b + 140 + (195 + 20 * sen(t * 20)) * sen(q))], (1, .97, .7), 13) for q in [i * .63 + t for i in range(10)]]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 6. Ai chegou um menino novo. Ele nao sabia da regra
def caixote(cr, x, y, s=1.0, k=0.0, c="#D9A05A", txt=None):
    """caixa de papelao de frente; k 0..1 = abas abertas. (x, y) = chao."""
    cr.save(); cr.translate(x, y); cr.scale(s, s); [poly(cr, [(l * 200, -330), (l * 20, -330), (l * (20 + 250 * k), -330 - 150 * k), (l * (200 + 130 * k), -330 - 120 * k)], cla(hexc(c), .18), lw=12) for l in (-1, 1)] if k > .02 else None; rrect(cr, -210, -340, 420, 340, 10, hexc(c), lw=14); rrect(cr, -36, -340, 72, 340, 0, hexc("#F7EFD9"), lw=8); txt and texto(cr, txt, 0, -120, 74, hexc("#8A5238")); cr.restore()


@pl(23.220, "caminhao:-25@23.25~0.6", "saco_arrasta:-28@23.41~0.2", "portao_range:-27@23.54~0.3", "pop:-23@23.79", "boing:-26@23.81~0.2", cortes=())
def mudanca_():                                                                 # chega o caminhao da mudanca e a porta sobe; de uma caixa pula um menino de cabelo vermelho e oculos
    v = V(NOVO, 540, lambda t, d: 1560 - 140 * pop_(t, 23.79), 1.6, lambda t: P(be=134, bd=134, ae=10, ad=10, expr="riso", olhar=(.5 * sen(t * 7), 0), cab=6 * sen(t * 10)), sem=9.0, anda=False, sombra=False); bg = raios("#4F6FC0", "#6381CC", 540, 900, .5)
    def f(cr, t, d):
        if t < T(23.75) - 1e-3: RUA(cr, t, d); u = ek(t, 23.227, 23.49); q = max(0, t - T(23.49)); caminhao76(cr, 540, 1000 + 640 * u - 26 * math.exp(-q * 9) * abs(sen(q * 26)), .42 + .72 * u, ek(t, 23.52, 23.70), t); t > T(23.41) and [fumaca(l, 1620, T(23.44), .4, 120, "#E9E4F2", 8, 60)(cr, t, d) for l in (150, 930)]; return
        bg(cr, t, d); [caixote(cr, q, w, z, 0, c) for q, w, z, c in ((120, 1650, 1.1, "#C98A4E"), (960, 1640, 1.0, "#B97A44"), (930, 1300, .72, "#D9A05A"), (130, 1276, .80, "#C98A4E"))]; k = pop_(t, 23.76); [poly(cr, [(540 + l * 300, 1230), (540 + l * 30, 1230), (540 + l * (30 + 380 * k), 1230 - 230 * k), (540 + l * (300 + 200 * k), 1230 - 180 * k)], cla(hexc("#D9A05A"), .05), lw=13) for l in (-1, 1)]
        cr.save(); cr.rectangle(-400, -400, 1880, 1660); cr.clip(); v.desenhar(cr, t, d); cr.restore(); rrect(cr, 220, 1226, 640, 600, 14, hexc("#D9A05A"), lw=16); rrect(cr, 490, 1226, 100, 600, 0, hexc("#F7EFD9"), lw=10); [poly(cr, [(540 + l * 310, 1236), (540 + l * 40, 1236), (540 + l * (40 + 30 * k), 1236 + 90 * k), (540 + l * (310 + 60 * k), 1236 + 80 * k)], cla(hexc("#D9A05A"), .22), lw=13) for l in (-1, 1)]; papelada(540, 1200, T(23.79), 22, 1000, ("#F7EFD9", "#FFFFFF", "#E9D2A8"), 24, 1.2)(cr, t, d); riscos(540, 1000, T(23.79), .2, 14, 420, 640, (1, 1, 1), 16)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(24.114, "boing:-26@24.14~0.2", "passos:-29@24.35~0.2", "letra_plin:-27@24.56~0.25")
def novo_():                                                                    # ele cai em pe na rua, ajeita os oculos e da oi
    y = lambda t, d: 1640 - 520 * max(0, 1 - ek(t, 24.114, 24.28)); v = V(NOVO, 560, y, 1.55, lambda t: P(be=128, bd=128, ae=14, ad=14, expr="surpreso", olhar=(0, .5)) if t < T(24.28) else P(be=26, bd=126 + 24 * sen(t * 21), ad=30, expr="riso", olhar=(0, 0), agacha=30 * max(0, 1 - (t - T(24.28)) * 9), cab=6 * sen(t * 9)), sem=9.0, anda=False)
    return plano(RUS, [lambda cr, t, d: [caixote(cr, q, w, z, 0, c) for q, w, z, c in ((130, 1420, .80, "#C98A4E"), (990, 1430, .86, "#D9A05A"), (980, 1140, .60, "#B97A44"))], v, fumaca(560, 1640, T(24.28), .4, 150, "#E9E4F2", 9, 50), lambda cr, t, d: t > T(24.56) and brilho4(cr, 632, 880, 90 * abs(sen((t - T(24.56)) * 12)), (1, 1, 1), 1, t * 2)], cam=(540, 1040, 1.08), livre=True)


@pl(24.715, "passos:-28@24.74~0.4", "ov_pisca:-29@25.08~0.2", "vaia:-32@25.12~0.4", "assobio_mao:-30@25.52~0.2", cortes=())
def naosabia_():                                                                # a placa da regra ficou escondida atras das caixas; os vizinhos fazem que nao com a mao e a cabeca; ele acha que e tchau e responde
    v = V(NOVO, ate(130, 520, 24.715, 25.06), 1680, 1.2, P(expr="feliz", olhar=(.6, -.2)), sem=9.0); vs = [V(L, x, 1640, 1.1, lambda t, i=i, L=L: P(**uma_(L, 1.1, 96 + 34 * sen(t * 23 + i), -386, 1), be=16, expr="medo", olhar=(0, .1), giro=.55 * sen(t * 20 + i), cab=0), sem=1.0 + i, anda=False) for i, (L, x) in enumerate(((CD, 190), (VD, 540), (PR, 890)))]
    b2 = raios("#E2654F", "#EA7C68", 540, 900, .5); b3 = raios("#5FC2B0", "#78D0C0", 540, 900, .5); w = V(NOVO, 540, 1830, 1.9, lambda t: P(be=132 + 26 * sen(t * 23), bd=132 + 26 * sen(t * 23 + .6), ae=14, ad=14, expr="riso", olhar=(0, 0), pulo=36 * abs(sen(t * 11)), cab=6 * sen(t * 11)), sem=9.0, anda=False)
    def f(cr, t, d):
        if t < T(25.06) - 1e-3: RUS(cr, t, d); sinal76(cr, 820, 760, .84, .03 * sen(t * 9), 1, t); [caixote(cr, q, w_, z, 0, c, tx) for q, w_, z, c, tx in ((690, 1500, .98, "#C98A4E", None), (980, 1500, .98, "#D9A05A", None), (740, 1176, .90, "#D9A05A", None), (980, 1176, .84, "#B97A44", None))]; v.desenhar(cr, t, d); return
        if t < T(25.48) - 1e-3: b2(cr, t, d); [(q.desenhar(cr, t, d), dedo_(cr, q.L, 1, 1.1, -1.57 + .55 * sen(t * 23 + i))) for i, q in enumerate(vs)]; [letras76(cr, "NÃO", 540 + a, b, 130, (1, 1, 1), t, r, pop_(t, 25.08 + .05 * i)) for i, (a, b, r) in enumerate(((-280, 620, -.16), (0, 520, 0), (290, 640, .14)))]; return
        b3(cr, t, d); w.desenhar(cr, t, d); balao(cr, 800, 380, 200, 130, "OI!", (680, 640), pop_(t, 25.51), 130)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 7. Olhou embaixo da caixa e gritou: Quinhentos quilos!
@pl(25.970, "ov_sopro:-28@26.01~0.2", "plic:-26@26.16", "ov_liga:-28@26.27~0.2", cortes=())
def olhou_():                                                                   # ele chega perto e se abaixa pra olhar; visto de baixo, a cara dele aparece na beirada
    n = com_caixa(V(N, 230, 1660, 1.3, lambda t: P(be=20, bd=141 + 6 * sen(t * 18), ad=0, alcance=2.2, expr="riso" if t < T(26.14) else "feliz", olhar=(.6, -.2)), sem=1.0, anda=False), .66, 1, .10, 18, 36); v = V(NOVO, 840, 1680, 1.2, lambda t: P(be=30, bd=30, ae=-90, ad=-90, frente=(True, True), agacha=96 * ek(t, 26.01, 26.14), inclina=-12 * ek(t, 26.01, 26.14), expr="surpreso", olhar=(-.2, -1)), sem=9.0, anda=False)
    def rosto(cr): u = B.K.get("tgq", 0); V(NOVO, 540, 2760 - 660 * u, 2.05, lambda t: P(expr="surpreso", olhar=(.3 * sen(t * 13), -1)), sem=9.0, anda=False, sombra=False).desenhar(cr, B.K.get("tg", 0), 1)
    def f(cr, t, d):
        if t < T(26.25) - 1e-3: RUA(cr, t, d); v.desenhar(cr, t, d); n(cr, t, d); return
        B.K["tgq"] = ek(t, 26.27, 26.38); fundo_caixa76(cr, t, d, rosto, .5 * k01(t, 26.36, 26.45), 1 + .02 * sen(t * 9))
    return plano(None, [f], cam=C0, livre=True)


@pl(26.770, "rachadura:-30@26.79~0.15", "coracao:-27@26.88~0.4", cortes=[(27.01, (540, 850, 1.45))])
def placa500_():                                                                # o numero refletido nas duas lentes; a boca vai abrindo
    bg = raios("#E2453B", "#EA5E54", 540, 820, .5); v = V(NOVO, 540, 2120, 2.75, lambda t: P(expr="surpreso", olhar=(0, 0), cab=2 * sen(t * 34)), sem=9.0, anda=False)
    def f(cr, t, d):
        bg(cr, t, d); v.desenhar(cr, t, d); x, y = v.cabeca(t, d)[:2]
        for l in (-1, 1): a, b = x + l * 122, y + 20; k = pop_(t, 26.79); ellipse(cr, a, b, 128, 128, hexc("#DFF1FA"), lw=19); cr.save(); cr.new_path(); cr.save(); cr.translate(a, b); cr.scale(119, 119); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.clip(); kg76(cr, a, b, .60 * k * (1 + .05 * sen(t * 20)), "500", .05 * sen(t * 17)); poly(cr, [(a - 90, b + 40), (a + 10, b - 110), (a + 44, b - 110), (a - 70, b + 80)], (1, 1, 1), stroke=False, alfa=.35); cr.restore()
        linha(cr, [(x - 8, y + 14), (x + 8, y + 14)], B.LINHA, 20)
    return plano(None, [f], cam=C0, livre=True)


@pl(27.280, "ov_sopro:-24@27.30~0.3", "grito_abafado:-25@27.34~0.3", "ov_corrida:-27@27.63~0.35", cortes=())
def nao_():                                                                     # os vizinhos se jogam pra impedir; ele enche o peito de ar
    vs = [(CD, 130, 560, 80), (ZE, 0, 960, 82)]; ps = [V(L, 0, 0, 1.22, lambda t, i=i: P(be=166 + 8 * sen(t * 26 + i), bd=166 - 8 * sen(t * 26 + i), ae=0, ad=0, alcance=1.75, expr="medo", olhar=(.1, -.8)), sem=1.0 + i, anda=False, sombra=False, inclina=a, pernas_x=(-46, 40)) for i, (L, x, y, a) in enumerate(vs)]; bg = raios("#3E63B8", "#5277C6", 1080, 960, .3)
    b2 = raios("#F28E3C", "#F5A25E", 540, 860, .5); v = V(NOVO, 540, 1960, 2.0, lambda t: P(be=40 + 30 * k01(t, 27.61, 28.00), bd=40 + 30 * k01(t, 27.61, 28.00), ae=-60, ad=-60, peito=2.4 * ek(t, 27.63, 27.96), expr="surpreso", olhar=(0, -.7), cab=-10 * ek(t, 27.63, 27.96), agacha=-14 * ek(t, 27.63, 27.96)), sem=9.0, anda=False)
    def f(cr, t, d):
        if t < T(27.61) - 1e-3:
            bg(cr, t, d); [linha(cr, [(1300 * ((sorte(i) - (t * 2.6)) % 1) - 100, 120 + 92 * i), (1300 * ((sorte(i) - (t * 2.6)) % 1) + 160, 120 + 92 * i)], (1, 1, 1), 8) for i in range(17)]
            for i, ((L, x, y, a), p) in enumerate(zip(vs, ps)): u = k01(t, 27.26, 27.65); cr.save(); cr.translate(x - 420 + 400 * u, y + 120 * (1 - u) * (1 - u)); p.desenhar(cr, t, d); cr.restore()
            letras76(cr, "NÃÃÃO!", 540, 1330, 210, (1, 1, 1), t, -.05, pop_(t, 27.32)); return
        b2(cr, t, d); v.desenhar(cr, t, d); x, y = v.cabeca(t, d)[:2]
        for i in range(9): a = i * .7 + 1.2; r = 620 * (1 - ((t * 3.2 + sorte(i)) % 1)); r > 150 and linha(cr, [(x + r * math.cos(a), y + 124 + r * sen(a)), (x + (r + 90) * math.cos(a), y + 124 + (r + 90) * sen(a))], (1, 1, 1), 13)
    return plano(None, [f], cam=C0, livre=True)


@pl(28.020, "grito_abafado:-21@28.05~0.35", "trovao:-27@28.10~0.6", "vaso:-23@28.51~0.35", "asas_passaro:-25@28.78~0.35", "ov_desliga" if False else "disco_risca:-26@29.19~0.25", cortes=())
def quinhentos_():                                                              # o grito: 500 voa da boca; o vidro do salao quebra; os passaros fogem; o sorriso do Nino congela e ele olha pra propria mao
    b1 = raios("#C2263A", "#D63F50", 540, 1060, .5); v = V(NOVO, 540, 2020, 1.95, lambda t: P(be=60, bd=60, ae=40, ad=40, expr="bravo", olhar=(0, -.4), cab=4 * sen(t * 50), agacha=6 * sen(t * 40)), sem=9.0, anda=False); n = V(N, 540, 1960, 2.1, lambda t: P(be=14, bd=14, expr="surpreso", olhar=(0, 0) if t < T(29.41) else (.5, 1), cab=2 * sen(t * 40)), sem=1.0, anda=False, idle=.1); b4 = raios("#4A5A8E", "#5A6A9E", 540, 900, .4)
    cacos = [(150 + 780 * sorte(i), 440 + 760 * sorte(i, 2), 1.6 * (sorte(i, 5) - .5), 40 + 50 * sorte(i, 7)) for i in range(26)]
    def f(cr, t, d):
        if t < T(28.47) - 1e-3: b1(cr, t, d); v.desenhar(cr, t, d); grito76(cr, v, t, d, .9 + .2 * sen(t * 44)); u = pop_(t, 28.05); letras76(cr, "500", 540, 560, 420, hexc("#FFE27A"), t, -.04, u * (1 + .05 * sen(t * 40)), .66); [[cr.new_path(), cr.arc(540, 1240, r, 3.6 + .1, 5.7), cr.set_source_rgba(1, 1, 1, .8), cr.set_line_width(14), cr.stroke()] for i in range(4) for r in [260 + 900 * ((t * 2.4 + i / 4) % 1)]]; return
        if t < T(28.78) - 1e-3:
            VIT(cr, t, d); u = t - T(28.50); letras76(cr, "QUILOS!", 540 , 880 , 196, hexc("#FFE27A"), t, -.10, 1 + .12 * sen(t * 40), .66)
            if u > 0: rrect(cr, 150, 420, 780, 820, 10, hexc("#6A4A8A"), lw=12); [poly(cr, [(q + (q - 540) * 2.6 * u + a, w + (w - 860) * 2.2 * u + 900 * u * u + b) for a, b in ((-z, z * .5), (z * .3, -z), (z, z * .8))], hexc("#DDF3FC"), lw=8) for q, w, r, z in cacos]; letras76(cr, "QUILOS!", 540, 880, 196, hexc("#FFE27A"), t, -.10, 1 + .12 * sen(t * 40), .66)
            return
        if t < T(29.17) - 1e-3: RUA(cr, t, d); [passaros(1000 - 90 * i - 1500 * (t - T(28.78)) * (.6 + .1 * i), 3, 900 + 160 * i, .2 * i, 2.3 + .15 * i, (-1) ** i)(cr, t - T(28.78) + .35, d) for i in range(6)]; [linha(cr, [(q, 300 + 80 * i), (q + (q - 540) * .2, 240 + 80 * i)], (1, 1, 1), 12) for i, q in enumerate((160, 300, 780, 920))]; letras76(cr, "KG!", 540, 1180, 300, hexc("#FFE27A"), t, .06, 1 + .10 * sen(t * 40)); return
        b4(cr, t, d); n.desenhar(cr, t, d); suor(n, 3)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 8. Ela caiu na hora. E eu nao levantei mais. Nem com a rua inteira puxando
@pl(29.550, "ov_corrida:-26@29.56~0.2", "impacto:-17@29.82~0.6", "trovao:-24@29.82~0.8", "rachadura:-24@29.85~0.3", "pedras_caem:-25@29.97~0.5", "alarme" if False else "latido:-30@30.39~0.3", cortes=())
def caiu_():                                                                    # o braco estica, a caixa despenca; buraco no asfalto e a rua inteira pula; a poeira baixa e ela ta la, afundada
    n = V(N, 420, 1560, 1.35, lambda t: P(be=60, ae=40, bd=6, ad=0, alcance=1.0, expr="medo", olhar=(.5, 1), inclina=8 + 10 * k01(t, 29.60, 29.74), agacha=30 * k01(t, 29.54, 29.74)), sem=1.0, anda=False); bs = ((LARA, 150, 1.0), (ZE, 380, .95), (PR, 700, .95), (RAFA, 940, 1.0))
    vs = [V(L, x, 1430, s, lambda t, i=i: P(be=136, bd=136, ae=16, ad=16, expr="surpreso", olhar=(0, .6), pulo=210 * max(0, sen(min(3.14, max(0, (t - T(29.82 + .02 * i)) * 9.4)))), pernas_x=(-40, 40)), sem=2.0 + i, anda=False) for i, (L, x, s) in enumerate(bs)]; m = V(N, 270, 1500, 1.2, lambda t: P(be=20, bd=76, ad=40, expr="medo", olhar=(.7, .6), cab=4 * sen(t * 30)), sem=1.0, anda=False)
    def f(cr, t, d):
        if t < T(29.80) - 1e-3: RUA(cr, t, d); n.desenhar(cr, t, d); a, b = mao(cr, 1); u = k01(t, 29.59, 29.78) ** 2; caixa76(cr, a + 20, b + 130 * u + 16, .74, .05 * sen(t * 40), t); [linha(cr, [(a - 130 + 90 * i, b - 40), (a - 130 + 90 * i, b + 60 * u)], (1, 1, 1), 12) for i in range(4) if u > .1]; return
        if t < T(30.29) - 1e-3:
            RUS(cr, t, d); [q.desenhar(cr, t, d) for q in vs]; cratera76(cr, 540, 1640, 1.25, ek(t, 29.80, 29.86)); caixa76(cr, 540, 1360, .90, -.12, t); u = t - T(29.82); [poly(cr, [(540 + a * 900 * u + z, 1620 - b * 1900 * u + 3400 * u * u), (540 + a * 900 * u + 1.9 * z, 1580 - b * 1900 * u + 3400 * u * u), (540 + a * 900 * u + 2.4 * z, 1650 - b * 1900 * u + 3400 * u * u)], hexc("#A29CC0"), lw=9) for i in range(12) for a, b, z in [(2 * sorte(i) - 1, .5 + .6 * sorte(i, 3), 34 + 20 * sorte(i, 6))] if 0 < u]; riscos(540, 1500, T(29.81), .2, 18, 420, 720, (1, 1, 1), 20)(cr, t, d); [fumaca(q, 1650, T(29.83), .5, 190, "#D8D2E8", 9, 90)(cr, t, d) for q in (200, 880)]; return
        RUA(cr, t, d); cratera76(cr, 660, 1560, 1.15, 1); caixa76(cr, 660, 1290, .84, -.10, t); m.desenhar(cr, t, d); [vapor(q, 1500, T(30.21), 2, 80, 300, 26, (.85, .82, .92))(cr, t, d) for q in (470, 860)]
    return plano(None, [f], cam=C0, livre=True)


@pl(30.829, "grito_abafado:-26@30.87~0.3", "saco_arrasta:-29@30.94~0.2", "rachadura:-23@31.36~0.2", "boing:-26@31.39~0.25", "noite_grilos:-28@31.56~0.45", "gato:-29@31.69~0.2", cortes=())
def puxa_():                                                                    # ele puxa com as duas maos e o pe; usa a vassoura de alavanca e ela quebra; de noite dorme sentado do lado, com o gato em cima da caixa
    n = V(N, 540, 1610, 1.45, lambda t: P(**duas_(N, 1.45, -44, -236, 44, -236, agacha=70), agacha=70 + 8 * sen(t * 30), expr="bravo", corar=1.0, olhar=(.3 * sen(t * 30), .8), cab=5 * sen(t * 26), pernas_x=(-70, 70)), sem=1.0, anda=False); b1 = raios("#E98B4A", "#EFA066", 540, 1100, .5)
    q2 = V(N, lambda t, d: 800 - 60 * k01(t, 31.37, 31.46), lambda t, d: 1560 - 0 * t, 1.25, lambda t: P(**duas_(N, 1.25, -205, -330, -160, -392), expr="bravo", olhar=(-.6, .4), corar=.9, pulo=26 * abs(sen(t * 16))) if t < T(31.37) else P(be=140, bd=140, ae=20, ad=20, expr="surpreso", olhar=(0, -.8), pulo=130 * sen(min(3.14, (t - T(31.37)) * 14)), inclina=24), sem=1.0, anda=False)
    dn = V(N, 300, 1660, 1.2, P(agacha=122, be=20, bd=60, ae=-60, ad=-100, frente=(True, True), expr="sono", cab=16), sem=1.0, anda=False, inclina=4); NOI = cen(lambda cr, t, d: (rua76(cr, t, d, True), cr.set_source_rgba(.05, .07, .30, .58), cr.paint(), estrelas69(cr, 26, 20, 520), circ(cr, 850, 250, 80, (1, .98, .86), lw=9)), LN, .74)
    def f(cr, t, d):
        if t < T(31.16) - 1e-3: b1(cr, t, d); cratera76(cr, 540, 1690, 1.4, 1); n.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]; a, b = (h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2; caixa76(cr, 540 + 3 * sen(t * 60), 1330, 1.0, 0, t); [circ(cr, 540 + l * 40, 1334, 36, N["pele"], lw=11) for l in (-1, 1)]; suor(n, 3)(cr, t, d); return
        if t < T(31.52) - 1e-3:
            RUS(cr, t, d); cratera76(cr, 330, 1600, 1.15, 1); caixa76(cr, 330, 1330, .86, -.10, t); z = t < T(31.37); q2.desenhar(cr, t, d); a, b = mao(cr, -1)
            if z: k = 40 * sen(k01(t, 31.17, 31.37) * 1.57); pts = [(440, 1590), (540, 1370 + k), (668, 1108 + k)]; [linha(cr, pts, c, w) for c, w in ((B.LINHA, 44), (hexc("#D9A05A"), 25))]; [poly(cr, [(410, 1530), (476, 1560), (440, 1700), (330, 1650)], hexc("#F2C230"), lw=11), [circ(cr, *mao(cr, l), 34, N["pele"], lw=10) for l in (-1, 1)]]
            else: u = t - T(31.37); [(cr.save(), cr.translate(x0 + vx * u, y0 - 1500 * u + 4200 * u * u), cr.rotate(w0 * u + r0), [linha(cr, [(-110, 0), (110, 0)], c, w) for c, w in ((B.LINHA, 44), (hexc("#D9A05A"), 25))], cr.restore()) for x0, y0, vx, w0, r0 in ((470, 1460, -500, -14, -1.0), (690, 1100, 420, 12, -1.0))]; riscos(590, 1290, T(31.37), .16, 14, 120, 280, (1, 1, 1), 16)(cr, t, d)
            return
        NOI(cr, t, d); cratera76(cr, 690, 1590, 1.1, 1); luar_(lambda cr, t, d: caixa76(cr, 690, 1330, .84, -.10, t), .30)(cr, t, d); luar_(dn, .30)(cr, t, d); gato_senta(cr, 690, 1386, 1.0, t); [letras76(cr, "Z", 380 + 60 * i + 16 * sen(t * 5 + i), 1080 - 100 * i - 60 * ((t * 1.5) % 1), 80 + 28 * i, hexc("#CFE6FF"), t) for i in range(3)]; C9.clarao(850, 250, 260, .5)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


def gato_senta(cr, x, y, s, t, cor="#F2A03D"):
    """gato sentado de frente, balancando o rabo. (x, y) = onde senta."""
    c = hexc(cor); cr.save(); cr.translate(x, y); cr.scale(s, s); q = 40 * sen(t * 6); [linha(cr, [(60, -14), (130, -40), (150 + q, -110)], k, w) for k, w in ((B.LINHA, 44), (c, 25))]; ellipse(cr, 0, -70, 78, 84, c, lw=11); [poly(cr, [(l * 24, -200), (l * 70, -250), (l * 74, -176)], c, lw=10) for l in (-1, 1)]; ellipse(cr, 0, -164, 82, 66, c, lw=11); [linha(cr, [(l * 46, -168), (l * 32, -160), (l * 18, -168)], B.LINHA, 8) for l in (-1, 1)]; linha(cr, [(-9, -146), (0, -140), (9, -146)], B.LINHA, 7); [ellipse(cr, l * 26, -4, 24, 16, c, lw=9) for l in (-1, 1)]; cr.restore()


def luar_(q, a=.34):
    """a pessoa na luz da lua: a mesma cor, puxada pro azul."""
    def f(cr, t, d): cr.push_group(); (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d); g = cr.pop_group(); cr.set_source(g); cr.paint(); cr.set_source_rgba(.07, .09, .36, a); cr.mask(g)
    return f


@pl(32.124, "linha_puxao:-24@32.16~0.25", "saco_arrasta:-27@32.44~0.2", "grito_abafado:-25@32.66~0.5", "cavalo:-24@33.31~0.4", "linha_puxao:-22@33.57~0.2", "impacto:-24@33.68~0.3", "vizinhos_oh:-27@33.66~0.3", cortes=())
def corda_():                                                                   # amarram uma corda na alca; a rua inteira puxa, com geladeira nas costas e tudo; o cavalo puxa no dente; a corda arrebenta e cai todo mundo que nem domino
    b1 = raios("#F7C948", "#FAD66E", 540, 900, .5); fila = ((LARA, 330, 1.02), (ZE, 500, .96), (PR, 670, .96), (J, 850, .96), (CD, 1010, .96)); tr = lambda t: 12 * sen(t * 26)
    vs = [V(L, lambda t, d, x=x: x + tr(t), 1600, s, lambda t, L=L, s=s, i=i: P(**duas_(L, s, -120 * s, (-330 if L["adulto"] else -262) * s, -40 * s, (-330 if L["adulto"] else -262) * s, inclina=14), inclina=14 + 3 * sen(t * 26 + i * .4), expr="bravo", corar=.8, olhar=(-.7, .1), pernas_x=(-60, 50)), sem=2.0 + i, anda=False, vira=1) for i, (L, x, s) in enumerate(fila)]
    b3 = raios("#8E7CC9", "#A08FD5", 640, 900, .5); ca = [V(L, 0, 0, s, lambda t: P(be=130, bd=130, ae=20, ad=20, expr="tonto", pernas_x=(-50, 50)), sem=2.0 + i, anda=False, sombra=False) for i, (L, x, s) in enumerate(fila)]
    def corda_r(cr, x0, y0, x1, y1, w=26): [linha(cr, [(x0, y0), (x1, y1)], c, z) for c, z in ((B.LINHA, w + 20), (hexc("#D9B27A"), w))]; n_ = max(2, int(abs(x1 - x0) / 46)); [linha(cr, [(x0 + (x1 - x0) * (i + .3) / n_, y0 + (y1 - y0) * (i + .3) / n_ - w * .4), (x0 + (x1 - x0) * (i + .7) / n_, y0 + (y1 - y0) * (i + .7) / n_ + w * .4)], hexc("#A87A44"), 7) for i in range(n_)]
    def f(cr, t, d):
        if t < T(32.62) - 1e-3:
            b1(cr, t, d); u = ek(t, 32.13, 32.40); q = 5 * sen(t * 44) * (u >= 1); caixa76(cr, 500, 760 + q, 1.75, 0, t); corda_r(cr, 560 + 700 * (1 - u), 740 + q, 1240, 560 + q, 46); u >= 1 and ([ellipse(cr, 540 + a, 752 + q, 34, 66, hexc("#D9B27A"), lw=13) for a in (-44, 0, 44)], riscos(540, 750, T(32.40), .16, 12, 150, 280, (1, 1, 1), 16)(cr, t, d)); return
        if t < T(33.28) - 1e-3:
            RUS(cr, t, d); cratera76(cr, 110, 1650, 1.05, 1); caixa76(cr, 110 + 3 * sen(t * 50), 1392, .80, .10, t); corda_r(cr, 120, 1376, 1200, 1262, 22); geladeira76(cr, 850 + 110 + tr(t), 1040, .72, .24, max(0, sen(t * 8)) * .4, t)
            for (L, x, s), v in zip(fila, vs): v.desenhar(cr, t, d); [circ(cr, *mao(cr, l), 28 * s, L["pele"], lw=9) for l in (-1, 1)]; suor(v, 2)(cr, t, d)
            return
        if t < T(33.55) - 1e-3: b3(cr, t, d); q = 10 * sen(t * 40); cara_cavalo76(cr, 640 + q, 700, 1.9, .16 + .03 * sen(t * 30), t, .9, (-.7, .5)); corda_r(cr, -100, 1330, 700 + q, 1204, 48); [rrect(cr, 470 + q + 36 * i, 1150 + 5 * i, 36, 46, 5, (1, 1, 1), lw=8) for i in range(6)]; [linha(cr, [(1000 + 26 * i, 560 + 90 * i), (1060 + 26 * i, 530 + 90 * i)], (1, 1, 1), 13) for i in range(4)]; return
        RUS(cr, t, d); cratera76(cr, 110, 1650, 1.05, 1); caixa76(cr, 110, 1392, .80, .10, t); u = t - T(33.55); [linha(cr, [(130, 1390), (200 + 60 * sen(t * 30), 1330), (270, 1400 + 60 * u)], c, z) for c, z in ((B.LINHA, 42), (hexc("#D9B27A"), 22))]
        for i, (v, (L, x, s)) in reversed(list(enumerate(zip(ca, fila)))): k = ek(t, 33.57 + .05 * i, 33.69 + .05 * i); cr.save(); cr.translate(x + 40 * k + 14 * i, 1600 - 30 * k); cr.rotate(1.30 * k); v.desenhar(cr, t, d); cr.restore()
        riscos(230, 1380, T(33.55), .18, 14, 120, 300, (1, 1, 1), 16)(cr, t, d); [fumaca(q, 1640, T(33.68 + .06 * i), .4, 130, "#D8D2E8", 7, 50)(cr, t, d) for i, q in enumerate((520, 800, 1040))]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 9. Fui brigar com o meu pai. Por que voce nunca me contou?
def fachada_of(cr, t, d, k=0.0):
    """a oficina por fora; k 0..1 = porta escancarada."""
    ceu_(cr, "#6FC8F0", "#FFF1D6", 1000); nuvens(120, 4, 74, 1.1)(cr, t, d); rrect(cr, -40, 420, 1160, 1080, 8, hexc("#E08A4E"), lw=14); rrect(cr, -70, 370, 1220, 76, 12, hexc("#8A5238"), lw=13); [rrect(cr, -20 + 190 * i + 90 * (j % 2), 480 + 120 * j, 150, 70, 6, hexc("#D67C40"), lw=6) for i in range(7) for j in range(8)]; rrect(cr, 180, 480, 720, 170, 18, hexc("#FFF6E4"), lw=14); texto(cr, "OFICINA", 540, 606, 124, hexc("#C23A32")); rrect(cr, 250, 720, 580, 780, 8, hexc("#3A2A3E"), lw=15); clarao(540, 1050, 360, .7 * k)(cr, t, d)
    for l in (-1, 1): w = 290 * (1 - .82 * k); x0 = 540 + l * 290; poly(cr, [(x0, 724), (x0 - l * w, 724 - 40 * k), (x0 - l * w, 1500 + 50 * k), (x0, 1500)], hexc("#3FA796"), lw=14); [linha(cr, [(x0 - l * w * q, 740 - 40 * k * q), (x0 - l * w * q, 1490 + 50 * k * q)], esc(hexc("#3FA796"), .2), 8) for q in (.33, .66)]; circ(cr, x0 - l * w * .82, 1130, 20, hexc("#F7C948"), lw=9)
    faixa(cr, 1500, "#E9DFEA"); [linha(cr, [(q, 1510), (q - 70, 1720)], hexc("#D3C6DA"), 7) for q in range(-200, 1400, 170)]; faixa(cr, 1720, "#8A84A8")


def fumeta(v):
    """vapor saindo dos ouvidos de quem ta bravo."""
    def f(cr, t, d):
        x, y = v.cabeca(t, d)[:2]; s = v.s(t, d) if callable(v.s) else v.s; y -= v.estado(t, d).get("pulo", 0)
        for l in (-1, 1):
            for i in range(3): u = (t * 2.6 + i / 3) % 1; r = (22 + 46 * u) * s; k = 1 - max(0, (u - .7) / .3); circ(cr, x + l * (150 + 150 * u) * s, y - (10 + 110 * u) * s, r * k, (1, 1, 1), lw=9) if k > .1 else None
    return f


@pl(33.890, "passos:-24@33.92~0.4", "vapor" if False else "ov_sopro:-26@33.95~0.3", "impacto:-22@34.40~0.3", "bate_porta:-22@34.40~0.3", "ov_corte:-29@34.32~0.15", cortes=())
def fui_():                                                                     # marcha de punho fechado, soltando vapor pelo ouvido; chuta a porta da oficina
    b = raios("#E2453B", "#EC6257", 540, 800, .5); n = V(N, 540, 1900, 1.85, lambda t: P(be=30 + 40 * sen(t * 20), bd=30 - 40 * sen(t * 20), ae=-70, ad=-70, expr="bravo", andar=t * 3.0 + .01, giro=0, olhar=(0, .1), pulo=22 * abs(sen(t * 20))), sem=1.0, anda=False); c = V(N, ate(-60, 330, 34.32, 34.40), 1740, 1.25, lambda t: P(expr="bravo", olhar=(.6, 0), chuta=(1, 150 * k01(t, 34.38, 34.41), -210 * k01(t, 34.38, 34.41)) if T(34.37) < t < T(34.46) else None, be=70, bd=70, ae=-50, ad=-50), sem=1.0)
    def f(cr, t, d):
        if t < T(34.32) - 1e-3: b(cr, t, d); fumeta(n)(cr, t, d); n.desenhar(cr, t, d); return
        cen(lambda cr, t, d: fachada_of(cr, t, d, pop_(t, 34.40) if t > T(34.40) else 0), LN, .74)(cr, t, d); c.desenhar(cr, t, d); riscos(540, 1140, T(34.40), .2, 16, 330, 560, (1, 1, 1), 18)(cr, t, d); t > T(34.40) and [fumaca(q, 1510, T(34.40), .4, 110, "#E9DFEA", 7, 60)(cr, t, d) for q in (260, 820)]
    return plano(None, [f], cam=C0, livre=True)


@pl(34.543, "ov_pisca:-29@34.56~0.15", "impacto:-31@34.57~0.15", "encaixe:-26@34.80", "vizinhos_oh:-32@34.83~0.2", cortes=[(34.80, (490, 1010, 1.30))])
def oficina_():                                                                 # o pai martelando na bancada; o Nino entra e aponta pra ele; o martelo para no ar
    p = V(PAI, 700, 1680, 1.18, lambda t: P(**uma_(PAI, 1.18, -250, -390 - 110 * abs(sen(t * 14)), -1), bd=24, expr="serio", olhar=(-.6, .5)) if t < T(34.79) else P(**uma_(PAI, 1.18, -250, -440, -1), bd=24, expr="surpreso", olhar=(-.7, .5), cab=3), sem=2.0, anda=False); n = V(N, ate(-120, 250, 34.543, 34.77), 1760, 1.2, lambda t: P(**apt_(112, 1), expr="bravo", olhar=(.7, -.6), cab=4 * sen(t * 24)), sem=1.0)
    def f(cr, t, d): OFI(cr, t, d); p.desenhar(cr, t, d); a, b = mao(cr, -1); martelo_(cr, a, b - 60, .62, -.5 - .5 * abs(sen(t * 14)) * (t < T(34.79))); circ(cr, a, b, 34, PAI["pele"], lw=10); n.desenhar(cr, t, d); t > T(34.77) and dedo_(cr, N, 1, 1.2, -.38)
    return plano(None, [f], cam=C0, livre=True)


@pl(35.077, "ov_sopro:-28@35.10~0.2", "coracao:-28@35.40~0.4", cortes=())
def porque_():                                                                  # o Nino fala com os olhos cheios; do lado, ele mostra com os bracos o tamanho do peso; o pai encolhe
    b = raios("#5A6FC0", "#6E82CC", 540, 860, .45); n = V(N, 540, 1960, 2.05, lambda t: P(be=50 + 20 * sen(t * 13), bd=50 + 20 * sen(t * 13 + 1), ae=66, ad=66, expr="triste", olhar=(.1 * sen(t * 7), -.4), fala=1.0, cab=6 * sen(t * 8)), sem=1.0, anda=False); m = V(N, 270, 1740, 1.3, lambda t: P(be=104 + 12 * sen(t * 15), bd=104 + 12 * sen(t * 15), ae=20, ad=20, expr="bravo", olhar=(.6, -.6), fala=1.0, pulo=26 * abs(sen(t * 13))), sem=1.0, anda=False); p = V(PAI, 800, 1740, 1.18, lambda t: P(be=10, bd=10, expr="triste", olhar=(-.6, .6), agacha=18, inclina=5, cab=5), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(35.34) - 1e-3: b(cr, t, d); n.desenhar(cr, t, d); return
        OFI(cr, t, d); p.desenhar(cr, t, d); m.desenhar(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(35.880, "suspiro:-26@35.92~0.5", "encaixe:-30@36.12", cortes=[(36.17, (640, 830, 1.62))])
def contou_():                                                                  # o pai abaixa o martelo e os olhos; atras dele, o lugar vazio do violao
    p = V(PAI, 400, 1720, 1.30, lambda t: P(be=16, bd=16, expr="triste" if t > T(36.04) else "cansado", olhar=(.1, .9), cab=7 * ek(t, 35.89, 36.11), agacha=16 * ek(t, 35.89, 36.11)), sem=2.0, anda=False)
    def f(cr, t, d): OFI(cr, t, d); C9.clarao(760, 780, 330, .5 + .35 * sen(t * 6))(cr, t, d); p.desenhar(cr, t, d); a, b = mao(cr, -1); martelo_(cr, a, b + 40, .60, 3.14 + .10 * sen(t * 7)); circ(cr, a, b, 36, PAI["pele"], lw=10); poeira_luz(cr, t, 14)
    return plano(None, [f], cam=C0, livre=True)


def poeira_luz(cr, t, n=12, cor=(1, .97, .80)):
    """po dourado subindo devagar na luz."""
    for i in range(n): u = (t * (.16 + .10 * sorte(i, 4)) + sorte(i)) % 1; x = 1080 * sorte(i, 2) + 40 * sen(t * 1.4 + i); y = 1500 - 1300 * u; circ(cr, x, y, 7 + 5 * sorte(i, 6), cor, stroke=False)


# ==================================================================== 10. Ele olhou pro piano velho da esquina. Porque um dia me contaram
@pl(36.600, "ov_sopro:-30@36.64~0.2", "plic:-29@36.89", cortes=())
def olhou2_():                                                                  # ele vira pra janela; dentro do olho dele, o piano
    p = V(PAI, 420, 1980, 1.75, lambda t: P(be=14, bd=14, expr="triste", olhar=(-.2 + 1.1 * ek(t, 36.66, 36.80), -.1), cab=3 * sen(t * 5)), sem=2.0, anda=False); ol = olhao(PAI, lambda t: (.10 * sen(t * 9), .05 * sen(t * 7)), 1.0, .4, lambda cr, t: (rrect(cr, -200, -200, 400, 400, 0, hexc("#9FD8F0"), stroke=False), rrect(cr, -200, 84, 400, 200, 0, hexc("#E9DFEA"), stroke=False), piano76(cr, 0, 118, .46, 0, 1, 0, t)))
    def jan(cr, t, d): OFI(cr, t, d); rrect(cr, 660, 520, 460, 620, 12, (1, 1, 1), lw=15); cr.save(); cr.rectangle(690, 550, 400, 560); cr.clip(); cr.save(); cr.translate(700, 560); cr.scale(.52, .52); rua76(cr, t, d, False); cr.restore(); piano76(cr, 900, 1108, .52, velho=1, t=t); cr.restore(); linha(cr, [(890, 550), (890, 1110)], (1, 1, 1), 12); C9.clarao(900, 800, 420, .4)(cr, t, d)
    def f(cr, t, d):
        if t < T(36.89) - 1e-3: jan(cr, t, d); p.desenhar(cr, t, d); return
        ol(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(37.110, "vento:-28@37.13~0.8", "pombo:-27@37.46~0.3", "dedo_vidro" if False else "violao_desafinado:-27@37.61~0.4", "vento:-31@37.81~0.6", "letra_plin:-29@37.83~0.2", cortes=())
def piano_():                                                                   # o piano velho, com mato e teia; um pombo pisa numa tecla e ela toca torto; a placa da esquina e o peso escrito
    pb = lambda t: 1500 - 560 * k01(t, 37.42, 37.59)
    def f(cr, t, d):
        esquina76_ = cen(lambda cr, t, d: esquina76(cr, t, d, "poente", True, 1.0, 1.0), LN, .80); esquina76_(cr, t, d); t < T(37.77) - 1e-3 and folhas(8, 0, 1080, 700, 1600)(cr, t, d)
        if T(37.39) - 1e-3 <= t < T(37.77) - 1e-3: pombo(430 + 70, 1500 - 300 * 1.12 - 12 * abs(sen(t * 20)), .95, None, 1.0)(cr, t, d); notas(560, 1020, 2, "#5A4A7E", 160, 220)(cr, t, d); riscos(500, 1170, T(37.61), .16, 9, 60, 130, (1, 1, 1), 10)(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (500, 1010, 1.0) if t < T(37.39) - 1e-3 else (490, 1230, 2.1) if t < T(37.77) - 1e-3 else (640, 1390, 2.3) if t < T(38.09) - 1e-3 else (830, 860, 1.6), livre=True)


@pl(38.366, "suspiro:-29@38.39~0.3", "ov_abre" if False else "plic:-28@38.79", "violao_acorde:-27@38.83~0.6", cortes=())
def contaram_():                                                                # o pai fala baixo; abre a mao: uma palheta velha; e fecha de novo
    b = raios("#4A5A9A", "#5A6BAA", 540, 860, .4); p = V(PAI, 540, 2060, 2.05, lambda t: P(**uma_(PAI, 2.05, 60, -760, 1), be=14, expr="triste", olhar=(0, .4), fala=1.0, cab=4 * sen(t * 6)), sem=2.0, anda=False); q = V(PAI, 540, 2060, 2.05, lambda t: P(be=14, bd=14, expr="cansado", olhar=(.1, .8), cab=5, fala=1.0), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(38.74) - 1e-3: b(cr, t, d); poeira_luz(cr, t, 14); p.desenhar(cr, t, d); return
        if t < T(39.29) - 1e-3:
            raios("#7A5A9E", "#8B6BB0", 540, 900, .45)(cr, t, d); k = ek(t, 38.77, 38.91); C9.clarao(540, 860, 520, .6 * k)(cr, t, d); maozona(cr, 540, 1240, 1.9, 3.14, PAI["pele"], PAI["camisa"], (.12 + .88 * k,) * 4, 1, 1, 1000, .02 + .08 * k); k > .3 and (palheta76(cr, 540, 1080 + 10 * sen(t * 6), 1.5 * k, .12 * sen(t * 5)), brilho4(cr, 610, 990, 70 * abs(sen(t * 7)), (1, 1, 1), 1, t)); return
        b(cr, t, d); poeira_luz(cr, t, 14); q.desenhar(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 11. Quando ele era menino, levava aquele piano nas costas pra tocar na praca. Achava que era um violao
PM = dict(RAFA, camisa=PAI["camisa"], cor2=PAI["cor2"], estampa=PAI["estampa"], cabelo=PAI["cabelo"], pele=PAI["pele"])           # o pai quando era menino
PJ = dict(PAI, barba=None)                                                       # o pai moco
MM = dict(LARA, camisa=MAE["camisa"], cor2=MAE["cor2"], cabelo=MAE["cabelo"], pele=MAE["pele"])                             # a mae quando era menina


def com_piano(x, y, s, pose, ps=1.0, toca=1.0, sem=2.0, costas=False, L=None, **k):
    """o menino com o piano pendurado nas costas por uma correia de violao."""
    v = V(L or PM, x, y, s, pose, sem=sem, **k)
    def f(cr, t, d):
        X_, Y_ = v.pos(t, d)[:2]; q = sen(t * 11); px = lambda: piano76(cr, X_ + (0 if costas else -20 * s), Y_ - 118 * s + 9 * abs(q), ps * s, .035 * q, 0, toca, t)
        if costas: v.desenhar(cr, t, d); px()
        else: px(); v.desenhar(cr, t, d); correia76(cr, v, t, d)
    f.v = v; return f


@pl(39.700, "relogio_tique:-28@39.73~0.3", "magia_sobe:-27@39.80~0.5", "pop:-25@40.06", "canarinho:-31@40.12~0.6", clima="poente", cortes=())
def menino_():                                                                  # o relogio volta: a barba cai, ele encolhe... e vira o menino da camisa xadrez, na rua de terra
    b = raios("#E0A45A", "#EAB676", 540, 900, .5); a = lambda t: k01(t, 39.81, 40.03); p = V(PAI, 540, 1840, lambda t, d: 1.66 - .42 * a(t), lambda t: P(be=20 + 60 * a(t), bd=20 + 60 * a(t), ae=40 * a(t), ad=40 * a(t), expr="surpreso", olhar=(0, .5 * a(t)), cab=10 * sen(t * 16) * a(t)), sem=2.0, anda=False); p2 = V(PJ, 540, 1840, lambda t, d: 1.66 - .42 * a(t), lambda t: P(be=20 + 60 * a(t), bd=20 + 60 * a(t), ae=40 * a(t), ad=40 * a(t), expr="surpreso", olhar=(0, .5 * a(t)), cab=10 * sen(t * 16) * a(t)), sem=2.0, anda=False)
    m = V(PM, 540, 1700, 1.5, lambda t: P(be=126, bd=126, ae=16, ad=16, expr="riso", olhar=(.2, -.2), pulo=70 * abs(sen(t * 10)), cab=6 * sen(t * 10)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(40.05) - 1e-3:
            b(cr, t, d); [(cr.new_path(), cr.save(), cr.translate(540, 900), cr.arc(0, 0, 300 + 110 * i, -t * 7 + i, -t * 7 + i + 4.2), cr.restore(), cr.set_source_rgba(1, .95, .8, .75), cr.set_line_width(20), cr.stroke()) for i in range(4)]; (p if a(t) < .45 else p2).desenhar(cr, t, d); u = k01(t, 39.92, 40.04); u > 0 and [circ(cr, 540 + 60 * i, 1090 + 900 * u * u + 20 * abs(i), 34, PAI["barba"], lw=9) for i in range(-2, 3)]; return
        RVE(cr, t, d); m.desenhar(cr, t, d); fumaca(540, 1690, T(40.05), .4, 170, "#F7E6C0", 9, 70)(cr, t, d); borboleta(820, 900, "#F2A03D", 1.5)(cr, t, d); riscos(540, 1010, T(40.05), .18, 14, 300, 470, (1, 1, 1), 15)(cr, t, d)
    return plano(None, [f], cam=lambda t, d: C0 if t < T(40.39) - 1e-3 else (540, 1010, 1.55), livre=True)


@pl(40.730, "passos:-27@40.75~1.4", "violao_acorde:-26@41.21~0.5", "risadas_criancas:-31@41.28~0.6", clima="poente", cortes=())
def levava_():                                                                  # de frente so se ve a correia no peito e ele feliz; a camera abre: tem um piano inteiro nas costas; por tras, um piano de perninhas
    c = V(PM, 540, 2060, 2.15, lambda t: P(**maos_(PM, 2.15, 120, -560), expr="riso" if (t * 2) % 1 < .6 else "feliz", olhar=(.4 * sen(t * 6), -.2), andar=t * 2.4 + .01, giro=0, cab=6 * sen(t * 11)), sem=2.0, anda=False); w = com_piano(ate(280, 760, 41.20, 41.73), 1660, 1.24, lambda t: P(**maos_(PM, 1.24, 70, -300), expr="riso", olhar=(.4, -.1)), 1.05); k = com_piano(lambda t, d: 540, 1640, 1.42, lambda t: P(costas=True, andar=t * 2.3 + .01, fundo_z=True, be=12, bd=12), 1.06, 1.0, 2.0, True, None, anda=False)
    b = raios("#F2B866", "#F6C680", 540, 900, .5)
    def f(cr, t, d):
        if t < T(41.20) - 1e-3: b(cr, t, d); rrect(cr, -80, 330, 1240, 2000, 30, hexc("#A8552E"), lw=17); rrect(cr, 40, 420, 1000, 330, 18, cla(hexc("#A8552E"), .14), lw=13); rrect(cr, -110, 280, 1300, 96, 18, cla(hexc("#A8552E"), .22), lw=16); c.desenhar(cr, t, d); correia76(cr, c, t, d); notas(860, 900, 4, "#FFF1D0", 260, 420)(cr, t, d); return
        RVE(cr, t, d)
        if t < T(41.73) - 1e-3: w(cr, t, d); notas(w.v.pos(t, d)[0], 900, 6, "#8A4A2E", 640, 420)(cr, t, d); return
        k(cr, t, d); notas(540, 760, 6, "#8A4A2E", 760, 400)(cr, t, d); pombo(180, 1500, 1.1, None, 2.0)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(42.230, "violao_acorde:-24@42.30~0.5", "festa_amb:-29@42.30~0.9", "palmas:-28@42.73~0.5", clima="poente", cortes=())
def praca_():                                                                   # os dedos nas teclas; no coreto ele toca e a praca inteira danca
    def teclas(cr, t, d):
        rrect(cr, -80, 200, 1240, 700, 20, hexc("#A8552E"), lw=17); rrect(cr, 300, 300, 480, 420, 8, (1, 1, .96), lw=13); [linha(cr, [(330, 380 + 44 * i), (750, 380 + 44 * i)], hexc("#B9AFC6"), 6) for i in range(7)]; [circ(cr, 370 + 60 * i, 400 + 44 * ((i * 3) % 6), 17, B.LINHA, stroke=False) for i in range(7)]; rrect(cr, -80, 860, 1240, 520, 0, hexc("#7A3A22"), lw=14); w = 135
        for i in range(9): u = 26 * (max(0, sen(t * 21 + i * 2.2)) > .6); rrect(cr, -60 + i * w, 900, w - 4, 440 + u, 12, hexc("#FFE58A") if u else (1, 1, .98), lw=11)
        [rrect(cr, -60 + i * w + w - 44, 900, 84, 250, 10, hexc("#2E2A3E"), lw=10) for i in range(9) if i % 7 not in (2, 6)]; rrect(cr, -80, 1380, 1240, 700, 0, hexc("#8E4726"), lw=15)
        for l, x in ((-1, 250), (1, 800)): X_ = x + 90 * sen(t * 13 + l); Y_ = 1220 - 60 * abs(sen(t * 21 + l)); braco_entra(cr, 540 + l * 700, 2050, X_, Y_, PM["camisa"], PM["pele"], 130); circ(cr, X_, Y_, 88, PM["pele"], lw=15); [rrect(cr, X_ - 74 + 40 * i, Y_ - 130 - 14 * sen(t * 21 + i * 1.9), 34, 100, 17, PM["pele"], lw=10) for i in range(4)]
    m = V(PM, 600, 1238, .82, lambda t: P(**duas_(PM, .82, -150, -250 - 20 * abs(sen(t * 21)), -90, -250 - 20 * abs(sen(t * 21 + 1.5))), expr="riso", olhar=(-.3, -.2), cab=9 * sen(t * 10)), sem=2.0, anda=False); ds = [V(L, x, y, s, lambda t, i=i: P(be=8 if i == 3 else 52 + 34 * sen(t * 10 + i), bd=8 if i == 0 else 52 - 34 * sen(t * 10 + i), ae=0 if i == 3 else 40, ad=0 if i == 0 else 40, expr="riso", pulo=70 * abs(sen(t * 10 + i * .8)), cab=8 * sen(t * 10 + i)), sem=3.0 + i, anda=False) for i, (L, x, y, s) in enumerate(((pessoa(0, True), 120, 1590, .92), (pessoa(5), 372, 1700, 1.0), (MM, 700, 1700, 1.0), (pessoa(1, True), 985, 1600, .92)))]
    def f(cr, t, d):
        if t < T(42.58) - 1e-3: teclas(cr, t, d); notas(540, 760, 6, "#FFE58A", 900, 560)(cr, t, d); return
        PRA(cr, t, d); piano76(cr, 420, 1238, .74, .02 * sen(t * 20), 0, 1.0, t); m.desenhar(cr, t, d); notas(480, 800, 7, "#FFE58A", 760, 420)(cr, t, d); [v.desenhar(cr, t, d) for v in ds]
    return plano(None, [f], cam=lambda t, d: C0 if t < T(42.92) - 1e-3 else (560, 1130, 1.55), livre=True)


@pl(43.308, "violao_acorde:-24@43.35~0.5", "pop:-26@43.73", "coro_anjo:-30@43.88~0.6", "brilho:-28@43.91~0.4", clima="poente", cortes=())
def violao_():                                                                  # ele abraca o piano e dedilha que nem violao; no pensamento tem um violao; e na cabeca dele era assim: um violao mesmo
    b = raios("#8E6CC0", "#9F7FCE", 540, 900, .5); b2 = raios("#F7C04E", "#FAD070", 540, 1000, .5); v = V(PM, 540, 1720, 1.62, lambda t: P(**duas_(PM, 1.62, -190, -330 + 20 * sen(t * 6), 130, -250 + 60 * sen(t * 22)), expr="riso", olhar=(.3, .3) if t < T(43.72) else (.5, -.8), cab=8 * sen(t * 9)), sem=2.0, anda=False)
    w = V(PM, 540, 1720, 1.62, lambda t: P(**duas_(PM, 1.62, -190, -400, 60, -270 + 60 * sen(t * 22)), expr="riso", olhar=(0, 0), cab=9 * sen(t * 9), pulo=30 * abs(sen(t * 11))), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(43.86) - 1e-3:
            b(cr, t, d); v.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]; piano76(cr, 540, 1640, .86, -.16 + .02 * sen(t * 22), 0, 1.0, t); [circ(cr, *q, 46, PM["pele"], lw=11) for q in h]; notas(820, 1080, 4, "#FFE58A", 240, 420)(cr, t, d); k = pop_(t, 43.72)
            if k > .03: cr.save(); cr.translate(776, 480); cr.scale(.92 * k, .92 * k); B._bolhas(cr, [(-120, 30, 110), (-40, -90, 130), (90, -70, 130), (150, 50, 110), (30, 100, 130), (-60, 100, 110)], (1, 1, 1)); violao76(cr, 10, 40, .50, .3 + .08 * sen(t * 12)); cr.restore(); [circ(cr, *q, r, (1, 1, 1), lw=10) for *q, r in ((690, 720, 32), (640, 800, 20))]
            return
        b2(cr, t, d); p = [(150, 560), (900, 520), (930, 1100), (160, 1150)]; pisca(p, T(43.87), .3, 70)(cr, t, d); w.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]; violao76(cr, 600, 1400 - 30 * abs(sen(t * 11)), 1.10, -1.25 + .04 * sen(t * 22)); [circ(cr, *q, 46, PM["pele"], lw=11) for q in h]; notas(840, 1000, 5, "#8A4A2E", 260, 480)(cr, t, d)
    return plano(None, [f], cam=lambda t, d: (540, 1180, 1.3) if t < T(43.68) - 1e-3 else C0 if t < T(44.17) - 1e-3 else (560, 1130, 1.35), livre=True)


# ==================================================================== 12. Ai alguem falou o peso. E ele nunca mais tocou
@pl(44.480, "disco_risca:-27@44.51~0.25", "cochicho:-26@44.79~0.3", "ov_corrida:-28@45.05~0.3", cortes=())
def alguem_():                                                                  # uma sombra grande aponta o dedo; o numero entra andando pelo ouvido dele
    s_ = V(pessoa(1, True), 860, 1760, 1.75, lambda t: P(**apt_(96 + 3 * sen(t * 9), -1, bd=20)), sem=4.0, anda=False); m = V(PM, 250, 1700, 1.15, lambda t: P(**maos_(PM, 1.15, 70, -240), expr="surpreso", olhar=(.8, -.5)), sem=2.0, anda=False); b = raios("#5A3A6E", "#6B4A80", 540, 900, .5); g = V(PM, 420, 2020, 2.2, lambda t: P(be=14, bd=14, expr="surpreso", olhar=(.9, .1), cab=3 * sen(t * 40)), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(45.04) - 1e-3: PRA(cr, t, d); cr.set_source_rgba(.12, .05, .25, .35); cr.paint(); piano76(cr, 236, 1560, .95, .02 * sen(t * 8), 0, 0, t); m.desenhar(cr, t, d); silhueta(s_, "#24143A")(cr, t, d); [linha(cr, [(400 + 24 * i, 880 + 50 * i), (330 + 24 * i, 900 + 50 * i)], (1, .9, .6), 12) for i in range(3) if (t * 6) % 1 < .6]; return
        b(cr, t, d); g.desenhar(cr, t, d); x, y = g.cabeca(t, d)[:2]; u = k01(t, 45.04, 45.32)
        for i, l in enumerate("400 QUILOS"):
            u = ek(t, 45.15 + .014 * i, 45.27 + .014 * i); x0, y0 = (60, 152, 246, 0, 420, 532, 622, 700, 806, 914)[i] + 26, 470; a, e = x0 + (x + 262 - x0) * u + 260 * sen(3.14 * u), y0 + (y + 20 - y0) * u; k = pop_(t, 45.03) * (1 - .88 * u); u < .99 and l != " " and (cr.save(), cr.translate(a, e), cr.rotate(3 * u), letras76(cr, l, 0, 60 * k, 158 * k, hexc("#FF8A6B"), t, 0, 1, .72, .13), cr.restore())
    return plano(None, [f], cam=C0, livre=True)


@pl(45.320, "impacto:-18@45.42~0.5", "violao_desafinado:-23@45.46~0.6", "pedras_caem:-28@45.57~0.3")
def peso_():                                                                    # na mesma hora o piano pesa: a correia arrebenta e ele cai do lado do menino; ele pula de susto e fica triste
    TQ = 45.43; q_ = lambda t: ek(t, 45.33, TQ); k_ = lambda t: ek(t, 45.68, 45.76)
    m = V(PM, 236, 1690, 1.18, lambda t: P(**maos_(PM, 1.18, 84, -262), expr="medo", olhar=(.6, -.7), agacha=30) if t < T(TQ) else P(be=150, bd=128, ae=22, ad=30, expr="surpreso", olhar=(.9, .1), pulo=120 * math.exp(-(t - T(TQ)) * 9) * abs(sen((t - T(TQ)) * 15)), cab=8 * math.exp(-(t - T(TQ)) * 5) * sen(t * 40)) if t < T(45.70) else P(be=12, bd=12, expr="triste", olhar=(.8, .3), cab=7), sem=2.0, anda=False)
    def f(cr, t, d):
        PRA(cr, t, d); q = q_(t); z = t - T(TQ); h = 26 * math.exp(-max(0, z) * 10) * sen(z * 50) if z > 0 else 0; x = 300 + 446 * q; y = 1470 - 230 * sen(3.14 * q) + 190 * q + h; cratera76(cr, 746, 1700, .92, q)
        if q < 1: piano76(cr, x, y, 1.08, -.05 + .5 * sen(3.14 * q), 0, 0, t); m.desenhar(cr, t, d)
        else: piano76(cr, x, y, 1.08, .07, 0, 0, t); m.desenhar(cr, t, d)
        if z > 0:
            a = m.pos(t, d); [linha(cr, [(236 + l * 60, a[1] - 385), (236 + l * 96 + 26 * sen(t * 26 + l), a[1] - 300), (236 + l * 74 + 40 * sen(t * 26 + l), a[1] - 214)], c, w) for l in (-1, 1) for c, w in ((B.LINHA, 34), (hexc("#8A4B2A"), 17))]
            riscos(746, 1600, T(TQ), .2, 18, 330, 560, (1, 1, 1), 18)(cr, t, d); [fumaca(g_, 1700, T(TQ), .5, 140, "#E9CFA0", 9, 80)(cr, t, d) for g_ in (430, 1040)]
            [rrect(cr, 746 + 560 * (sorte(i) - .5) * (.6 + 2.2 * z), 1230 - 1500 * z * (.5 + sorte(i, 3)) + 3200 * z * z, 38, 104, 6, (1, 1, .97), lw=9) for i in range(7)]
    return plano(None, [f], cam=C0, livre=True)


def guarda_chuva(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); [linha(cr, [(0, 0), (0, -330)], c, w) for c, w in ((B.LINHA, 24), (hexc("#8A8496"), 10))]; cr.new_path(); cr.arc(0, -300, 210, 3.14, 6.28); [cr.curve_to(210 - i * 105 - 20, -340, 210 - i * 105 - 85, -340, 210 - (i + 1) * 105, -300) for i in range(4)]; cr.close_path(); B.fill_stroke(cr, hexc("#E2553F"), lw=12); [linha(cr, [(0, -508), (q, -304)], esc(hexc("#E2553F"), .2), 7) for q in (-105, 0, 105)]; cr.restore()


@pl(45.960, "passos:-29@46.00~1.3", "canarinho:-32@46.00~0.25", "chuva:-28@46.24~0.3", "noite_grilos:-29@46.72~0.3", "folhas" if False else "vento:-29@47.06~0.25", "manha_rua:-32@47.26~0.25", cortes=())
def nunca_():                                                                   # a mesma esquina, cinco vezes: ele passa menino, moco na chuva, de noite, de barba, e com o Nino pela mao; nunca olha pro piano, que vai ficando velho
    et = ((45.960, "dia", 0, PM, 1.15), (46.20, "chuva", 0, PJ, 1.0), (46.69, "noite", 1, PJ, 1.0), (47.04, "poente", 1, PAI, 1.0), (47.26, "dia", 1, PAI, 1.0))
    ps = [V(L, ate(330 + 40 * i, 760 + 40 * i, a, a + .30), 1720, s, lambda t, i=i: P(expr="triste", olhar=(.5, .8), cab=9, **({"be": 9, "bd": 9} if i != 1 else dict(bd=40, ad=100))), sem=2.0) for i, (a, q, vl, L, s) in enumerate(et)]; nn = V(N, ate(700, 1110, 47.26, 47.49), 1720, .80, lambda t: P(expr="feliz", olhar=(-.8, -.6), be=60), sem=1.0); fd = [cen(lambda cr, t, d, q=q, vl=vl: esquina76(cr, t, d, q, True, 1.0, 0, vl), LN, .74) for a, q, vl, L, s in et]
    def f(cr, t, d):
        i = max(j for j, e in enumerate(et) if t >= T(e[0]) - 1e-3) if t > 0 else 0; fd[i](cr, t, d); p = luar_(ps[i], .34) if i == 2 else ps[i]; i == 4 and nn.desenhar(cr, t, d); (p.desenhar if hasattr(p, "desenhar") else p)(cr, t, d); i == 1 and guarda_chuva(cr, mao(cr, 1)[0], mao(cr, 1)[1] + 20, 1.1); i == 3 and folhas(9, 0, 1080, 500, 1650)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 13. Nessa hora passou a minha mae. Com a feira, o meu irmao, a roupa e a casa inteira nas costas
def CEU(cr, t, d): ceu_(cr, "#6FC8F0", "#D9F1FB", 1900); nuvens(180, 4, 74, 1.2)(cr, t, d); faixa(cr, 1330, "#E4DAE8"); faixa(cr, 1490, "#8F88AC")


def coracao_(cr, x, y, s=1.0, cor="#F2476B", rot=0.0):
    """adesivo de coracao."""
    if s < .02: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(0, 70); cr.curve_to(-112, -4, -88, -86, -40, -78); cr.curve_to(-14, -74, 0, -54, 0, -40); cr.curve_to(0, -54, 14, -74, 40, -78); cr.curve_to(88, -86, 112, -4, 0, 70); cr.close_path(); B.fill_stroke(cr, hexc(cor), lw=12); ellipse(cr, -38, -44, 15, 11, (1, 1, 1), stroke=False, alfa=.7); cr.restore()


def janela_vo(cr, t, d, modo=0):
    """a avo na janela da casa, com o cafe. (0, 0) = peitoril. modo 1 = de boca aberta olhando pra baixo."""
    g = sen(t * 5); V(VO, 16, 178, .44, lambda t: P(be=16, bd=16, expr="feliz" if not modo else "surpreso", olhar=(.2, .4 if not modo else .9), cab=4 * g), sem=5.0, sombra=False, anda=False).desenhar(cr, t, d)
    y = -52 - 12 * max(0, g); rrect(cr, -92, y, 50, 46, 9, (1, 1, 1), lw=7); circ(cr, -40, y + 22, 13, VO["pele"], lw=6); [linha(cr, [(-80 + 18 * i, y - 10), (-84 + 18 * i + 8 * sen(t * 9 + i), y - 34 - 10 * sen(t * 6 + i))], (1, 1, 1), 6) for i in range(2)]


def mae_(x, y, s, pose, leva="frbc", sem=3.0, ri=None, jm=0, placa=0.0, ip=(0, 0), **k):
    """a mae com a carga toda. leva: f feira, b bebe, r roupa, c casa, x caixa vermelha (mao esquerda), p piano (mao direita)."""
    v = V(MAE, x, y, s, pose, sem=sem, **k)
    def f(cr, t, d):
        X_, Y_ = v.pos(t, d)[:2]; z = v.s(t, d) if callable(v.s) else v.s; e = v.estado(t, d); Y_ += e.get("agacha", 0) * z - e.get("pulo", 0); q = abs(sen(t * 9)); alto = "x" in leva or "p" in leva
        if "c" in leva: casa_costas76(cr, X_ - 34 * z, Y_ - 384 * z + 14 * q * z, 1.04 * z, t, lambda c: janela_vo(c, t, d, jm), 0, .022 * sen(t * 9))
        v.desenhar(cr, t, d); h = [mao(cr, l) for l in (-1, 1)]
        if "c" in leva: x_, y_ = X_, Y_; [linha(cr, [(x_ + l * 62 * z, y_ - 462 * z), (x_ + l * 74 * z, y_ - 370 * z), (x_ + l * 88 * z, y_ - 276 * z)], c_, w * z) for l in (-1, 1) for c_, w in ((B.LINHA, 42), (hexc("#C8553D"), 24))]
        if "b" in leva: [linha(cr, [(X_ - 72 * z, Y_ - 452 * z), (X_ + 84 * z, Y_ - 296 * z)], c_, w * z) for c_, w in ((B.LINHA, 58), (hexc("#F7C948"), 40))]; bebe76(cr, X_ + 6 * z, Y_ - 338 * z + 7 * q * z, .80 * z, t, (sen(t * 6) > .2) if ri is None else ri, .06 * sen(t * 9)); [linha(cr, [(X_ - 66 * z, Y_ - 300 * z), (X_ + 6 * z, Y_ - 262 * z + 7 * q * z), (X_ + 84 * z, Y_ - 300 * z)], c_, w * z) for c_, w in ((B.LINHA, 74), (hexc("#F7C948"), 54))]
        if "r" in leva: a, b = alto76(v, t, d, 18); roupa76(cr, a, b - 6 * q * z, .78 * z, t)
        if "f" in leva:
            for l, (a, b) in zip((-1, 1), h):
                if alto: a, b = X_ + l * 178 * z, Y_ - 512 * z
                feira76(cr, a, b, (.66 if not alto else .50) * z, .08 * sen(t * 9 + l), t, int(l > 0)); alto or circ(cr, a, b, 32 * z, MAE["pele"], lw=10)
        if "x" in leva: a, b = h[0]; caixa76(cr, a, b, .56 * z, .07 * sen(t * 9), t, "PAI", placa); circ(cr, a, b, 32 * z, MAE["pele"], lw=10)
        if "p" in leva: a, b = h[1]; piano76(cr, a + ip[0], b - 16 * z + ip[1], .70 * z, .03 * sen(t * 9), 1, 0, t, placa); circ(cr, a, b, 32 * z, MAE["pele"], lw=10)
    f.v = v; return f


def buraco_(cr, t, x=230, y=1600, s=.82, com=True):
    """o buraco no asfalto com a caixa do pai dentro."""
    cratera76(cr, x, y, 1.1 * s, 1); com and caixa76(cr, x, y - 316 * s, s, -.10, t)


SM = lambda dx=0: (lambda t: P(**maos_(MAE, 1.12, 226, -396), expr="feliz", olhar=(.1 * sen(t * 6) + dx, 0), cab=4 * sen(t * 9)))      # a mae andando tranquila, sacola nas duas maos


@pl(47.450, "suspiro:-30@47.49~0.3", "impacto:-26@47.70~0.3", "pedras_caem:-30@47.74~0.3", "impacto:-22@48.20~0.4", "vizinhos_oh:-29@48.26~0.3", cortes=())
def nessa_():                                                                   # os dois sentados do lado do buraco, tristes; o chao treme e as pedrinhas pulam; uma sombra gigante cobre os dois
    sm = lambda t: k01(t, 48.10, 48.30); w = lambda t, d=0: 1 if t > T(48.18) else 0
    n = V(N, 560, 1640, 1.10, lambda t: P(agacha=76, be=20, bd=20, expr="triste" if t < T(47.72) else "surpreso", olhar=(0, .9) if t < T(47.72) else (-.2, -.9), cab=10 if t < T(47.72) else -4, pulo=26 * abs(sen((t - T(47.70)) * 26)) * (T(47.70) < t < T(47.83))), sem=1.0, anda=False); p = V(PAI, 860, 1640, 1.02, lambda t: P(agacha=76, be=20, bd=20, expr="triste" if t < T(47.76) else "surpreso", olhar=(0, .9) if t < T(47.76) else (-.2, -.9), cab=-8 if t < T(47.76) else 3, pulo=20 * abs(sen((t - T(47.70)) * 26)) * (T(47.70) < t < T(47.83))), sem=2.0, anda=False)
    def f(cr, t, d):
        RUA(cr, t, d); buraco_(cr, t, 230, 1590, .80); [q.desenhar(cr, t, d) for q in (n, p)]
        for i in range(12): a = 60 + 960 * sorte(i, 3); u = max(0, t - T(47.70)) if t < T(48.20) else t - T(48.20); y = 1720 + 90 * sorte(i, 5); h = 150 * abs(sen(min(3.14, u * 14))) * (.5 + sorte(i, 7)) if t > T(47.70) else 0; r = 13 + 11 * sorte(i); poly(cr, [(a + r * 1.3 * math.cos(q + h * .03), y - h + r * sen(q + h * .03)) for q in (0, 1.1, 2.3, 3.3, 4.6, 5.5)], hexc(("#EFE9F6", "#D9CFE6")[i % 2]), lw=6)
        k = sm(t)
        if k > 0: x = -1500 + 1420 * k; cr.new_path(); [cr.line_to(x + a, b) for a, b in ((-200, 2000), (-200, 760), (-320, 760), (60, 380), (300, 380), (300, 240), (400, 240), (400, 380), (820, 380), (1200, 760), (1080, 760), (1080, 1150), (1240, 1300), (1260, 2000))]; cr.close_path(); cr.set_source_rgba(.10, .05, .24, .46); cr.fill()
    return plano(None, [f], cam=lambda t, d: C0 if t < T(48.18) - 1e-3 else (700, 1170, 1.45), livre=True)


@pl(48.470, "chinelo:-22@48.49~0.2", "rachadura:-25@48.51~0.25", "assobio_mao" if False else "canarinho:-31@48.67~0.4", cortes=())
def mae1_():                                                                    # um chinelo pisa e o asfalto racha; corte: a cara dela, calma, cantarolando
    jean = MAE.get("calca", hexc("#4F6FA8")); b = raios("#3FB6A8", "#5CC6B9", 540, 900, .5); m = V(MAE, 540, 2590, 2.9, lambda t: P(be=8, bd=8, expr="feliz", olhar=(.18 * sen(t * 5), -.1), cab=5 * sen(t * 9), pulo=22 * abs(sen(t * 9))), sem=3.0, anda=False)
    def pe_(cr, x, y, l):
        [linha(cr, [(x, -80), (x - 10 * l, y - 150)], c, w) for c, w in ((B.LINHA, 210), (jean, 182))]; [linha(cr, [(x - 10 * l, y - 170), (x - 6 * l, y - 50)], c, w) for c, w in ((B.LINHA, 122), (MAE["pele"], 96))]; rrect(cr, x - 130 - 40 * (l < 0), y - 6, 330, 52, 24, hexc("#F2679B"), lw=14); u = 1 if l > 0 else -1; ellipse(cr, x + 30 * u, y - 44, 150, 56, MAE["pele"], lw=13); [circ(cr, x + u * (150 + 0 * i) - u * 6, y - 40 + 0 * i, 0.1, MAE["pele"], stroke=False) for i in range(1)]; [circ(cr, x + u * (176 - 26 * i), y - 30 - 13 * i, 27 - 3 * i, MAE["pele"], lw=9) for i in range(4)]; [linha(cr, [(x + u * 126, y - 62), (x + u * 40, y - 96), (x - u * 60, y - 14)], c, w) for c, w in ((B.LINHA, 34), (hexc("#C93A74"), 19))]
    def f(cr, t, d):
        if t < T(48.64) - 1e-3:
            chapado("#A49DBE", "#8A84A8")(cr, t, d); [linha(cr, [(-60, q), (1140, q + 30)], hexc("#7C769A"), 9) for q in (420, 860)]; k = k01(t, 48.48, 48.51); y = 1290 - 620 * (1 - k)
            if k >= 1: [linha(cr, [(700 + a * r0, 1330 + e * r0 * .3) for r0 in (120, 260, 400, 560)], B.LINHA, 15) for a, e in ((-1, .3), (-.8, 1.2), (-.2, 1.6), (.5, 1.4), (.9, .5), (1, -.3), (-1, -.5))]; fumaca(540, 1340, T(48.51), .4, 130, "#E9E2F2", 8, 40)(cr, t, d); fumaca(960, 1340, T(48.51), .4, 130, "#E9E2F2", 8, 40)(cr, t, d)
            pe_(cr, 330, 1180 - 260 * k01(t, 48.52, 48.64), -1); pe_(cr, 720, y, 1); riscos(720, 1330, T(48.51), .16, 14, 240, 430, (1, 1, 1), 15)(cr, t, d); return
        b(cr, t, d); m.desenhar(cr, t, d); notas(1000, 620, 3, "#FFF3C4", 80, 460)(cr, t, d); notas(80, 620, 3, "#FFF3C4", 80, 460)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(49.073, "ov_sopro:-28@49.09~0.2", "saco_arrasta:-30@49.13~0.3", "passos:-28@49.48~0.4", cortes=())
def feira_():                                                                   # as sacolas da feira: de perto, a mao dela com tres; corte: ela andando com as sacolas
    b = raios("#7CC576", "#93D28D", 540, 900, .5); m = mae_(ate(430, 610, 49.44, 49.90), 1700, 1.12, SM(), "f", ri=1)
    def f(cr, t, d):
        if t < T(49.44) - 1e-3:
            b(cr, t, d); q = .09 * sen(t * 11); [linha(cr, [(700, -120), (548, 440)], c, w) for c, w in ((B.LINHA, 226), (MAE["pele"], 196))]; feira76(cr, 440, 500, 1.55, .20 + q, t, 1); feira76(cr, 640, 500, 1.55, -.20 + q, t, 1); feira76(cr, 540, 500, 1.95, q, t, 0); circ(cr, 540, 500, 118, MAE["pele"], lw=16); [rrect(cr, 440 + 52 * i, 470, 48, 104, 23, MAE["pele"], lw=12) for i in range(4)]; return
        RUS(cr, t, d); m(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(49.904, "risadinha:-25@49.94~0.4", "boing:-27@49.96~0.2", "passos:-28@50.34~0.4", cortes=())
def irmao_():                                                                   # o irmaozinho pendurado no pano, rindo; corte: ela com as sacolas e ele
    m = mae_(ate(610, 430, 50.31, 50.74), 1700, 1.12, SM(-.1), "fb"); az = MAE["camisa"]
    def f(cr, t, d):
        if t < T(50.31) - 1e-3:
            cr.set_source_rgb(*az); cr.paint(); [linha(cr, [(q, -40), (q - 120, 2000)], cla(az, .10), 26) for q in range(-100, 1500, 210)]; am = hexc("#F7C948"); [linha(cr, [(60, -80), (980, 1240)], c, w) for c, w in ((B.LINHA, 330), (am, 296))]; y = 850 + 26 * abs(sen(t * 11)); bebe76(cr, 540, y, 3.1, t, sen(t * 13) > -.2, .07 * sen(t * 11)); cr.new_path(); cr.move_to(-80, 1000); cr.curve_to(220, 1250, 860, 1250, 1160, 1000); cr.line_to(1160, 2100); cr.line_to(-80, 2100); cr.close_path(); B.fill_stroke(cr, am, lw=18); [(cr.new_path(), cr.move_to(-80, 1110 + 130 * i), cr.curve_to(220, 1360 + 130 * i, 860, 1360 + 130 * i, 1160, 1110 + 130 * i), cr.set_source_rgb(*esc(am, .14)), cr.set_line_width(12), cr.stroke()) for i in range(4)]; return
        RUS(cr, t, d); m(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(50.742, "pop:-27@50.78", "asas_passaro:-28@50.81~0.25", "passos:-28@51.18~0.3", cortes=())
def roupa_():                                                                   # a bacia de roupa equilibrada na cabeca, sem mao nenhuma, e um passarinho pousado; corte: ela com tudo isso
    b = raios("#5AA9E6", "#76B9EC", 540, 800, .5); v = mae_(540, 2096, 1.9, lambda t: P(**maos_(MAE, 1.9, 417, -760), expr="feliz", olhar=(.12 * sen(t * 7), -.8), cab=0, pulo=16 * abs(sen(t * 11))), "fb", anda=False); m = mae_(ate(430, 610, 51.14, 51.51), 1700, 1.12, SM(), "fbr")
    def f(cr, t, d):
        if t < T(51.14) - 1e-3: b(cr, t, d); v(cr, t, d); a, y = alto76(v.v, t, d, 22); roupa76(cr, a + 10 * sen(t * 9), y, 1.62, t); pombo(a - 60, y - 436, 1.0, None, 2.0)(cr, t, d); return
        RUS(cr, t, d); m(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(51.509, "ov_corrida:-29@51.54~0.2", "impacto:-20@52.03~0.45", "coro_anjo:-29@52.08~0.5", "respingo" if False else "colher_panela:-29@52.75~0.2", "suspiro:-31@52.99~0.2", cortes=())
def casa_():                                                                    # os dois vao olhando cada vez mais pra cima; corte: a casa inteira nas costas dela, com a avo na janela; corte: a avo tomando cafe e dando tchau
    bg = raios("#F2A24A", "#F6B566", 540, 1400, .5); a = lambda t: ek(t, 51.53, 51.82); n = V(N, 290, 1960, 1.75, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.1, .2 - 1.2 * a(t)), cab=-5 * a(t), inclina=-7 * a(t)), sem=1.0, anda=False); p = V(PAI, 800, 2030, 1.65, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(-.1, .2 - 1.2 * a(t)), cab=5 * a(t), inclina=7 * a(t)), sem=2.0, anda=False); m = mae_(ate(500, 590, 52.02, 52.67), 1640, .98, lambda t: P(**maos_(MAE, .98, 226, -396), expr="feliz", olhar=(0, 0), cab=4 * sen(t * 9)), "fbrc")
    def f(cr, t, d):
        if t < T(52.02) - 1e-3: bg(cr, t, d); [q.desenhar(cr, t, d) for q in (n, p)]; k = k01(t, 51.73, 52.01); cr.set_source_rgba(.10, .05, .24, .46 * k); cr.paint(); return
        if t < T(52.67) - 1e-3: RUS(cr, t, d); m(cr, t, d); riscos(560, 860, T(52.02), .2, 18, 470, 640, (1, 1, 1), 16)(cr, t, d); return
        am = hexc("#F7D36B"); cr.set_source_rgb(*am); cr.paint(); [linha(cr, [(q, -40), (q, 2000)], esc(am, .08), 9) for q in range(40, 1100, 150)]; g = 5 * sen(t * 9); cr.save(); cr.translate(0, g); rrect(cr, 90, 330, 900, 900, 24, (1, 1, 1), lw=20); rrect(cr, 150, 390, 780, 780, 10, hexc("#9FD8F0"), lw=16); cr.save(); cr.rectangle(158, 398, 764, 764); cr.clip(); cr.save(); cr.translate(560, 1180); cr.scale(4.1, 4.1); janela_vo(cr, t, d); cr.restore(); cr.restore(); [(cr.new_path(), cr.move_to(540 + l * 390, 390), cr.curve_to(540 + l * 380, 640, 540 + l * 330 + 16 * sen(t * 5), 800, 540 + l * 386, 1000), cr.line_to(540 + l * 392, 390), cr.close_path(), B.fill_stroke(cr, hexc("#F2679B"), lw=13)) for l in (-1, 1)]; rrect(cr, 40, 1160, 1000, 80, 14, (1, 1, 1), lw=18); [(rrect(cr, q, 1070, 120, 100, 12, hexc("#C8553D"), lw=13), [linha(cr, [(q + 60, 1072), (q + 60 + 44 * j, 990 + 14 * abs(j) + 8 * sen(t * 6 + j))], hexc("#5A9E44"), 17) for j in (-1, 0, 1)], circ(cr, q + 60, 980 + 8 * sen(t * 6), 30, hexc("#F2679B"), lw=10)) for q in (780,)]; cr.restore()
    return plano(None, [f], cam=lambda t, d: C0 if t < T(52.99) - 1e-3 else (560, 850, 1.35), livre=True)


# ==================================================================== 14. Ela leu o numero da caixa. Leu o numero do piano. E levantou os dois
@pl(53.280, "ov_sopro:-30@53.31~0.2", "plic:-27@53.76", "ov_pisca:-29@54.18~0.15", cortes=())
def leu1_():                                                                    # ela se abaixa na frente do buraco, com tudo nas costas; de baixo: ela, o bebe e a avo lendo a placa; ela levanta a sobrancelha
    m = mae_(650, lambda t, d: 1600, .92, lambda t: P(**maos_(MAE, .92, 226, -396), agacha=46 * ek(t, 53.31, 53.52), expr="feliz" if t < T(53.44) else "serio", olhar=(-.7, .8)), "fbrc", anda=False); ol = lambda t, a, b: -.7 + 1.4 * k01(t, a, b)
    f1 = V(MAE, 540, 1640, 1.75, lambda t: P(expr="serio", olhar=(ol(t, 53.79, 54.13), .9), be=10, bd=10), sem=3.0, sombra=False, anda=False); f2 = V(VO, 910, 1420, 1.25, lambda t: P(expr="surpreso", olhar=(ol(t, 53.82, 54.16), .9), be=10, bd=10, cab=-8), sem=5.0, sombra=False, anda=False)
    b = raios("#8E6CC0", "#A07FD0", 540, 900, .5); c = mae_(560, 2230, 2.25, lambda t: P(**maos_(MAE, 2.25, 480, -900), expr="serio" if t < T(54.35) else "feliz", olhar=(0, .6) if t < T(54.35) else (0, 0), cab=6 * sen(t * 13) * (t > T(54.35))), "fbrc", anda=False)
    def f(cr, t, d):
        if t < T(53.73) - 1e-3: RUS(cr, t, d); buraco_(cr, t, 200, 1610, .78); m(cr, t, d); return
        if t < T(54.18) - 1e-3: ceu_(cr, "#6FC8F0", "#D9F1FB", 1900); nuvens(180, 4, 74, 1.2)(cr, t, d); f2.desenhar(cr, t, d); bebe76(cr, 170, 800, 1.7, t, 0, .12); f1.desenhar(cr, t, d); roupa76(cr, 540, 392, .98, t); cr.save(); cr.translate(0, 1000); rrect(cr, -80, 40, 1240, 1000, 30, hexc("#D8443A"), lw=18); rrect(cr, -80, 40, 1240, 110, 30, cla(hexc("#D8443A"), .2), lw=14); cr.restore(); kg76(cr, 540, 1215, 1.55, "500", .02 * sen(t * 9), 0, "#F2C24B", .5, t); return
        CEU(cr, t, d); c(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(54.682, "vassoura:-27@54.72~0.4", "brilho:-26@55.05~0.3", "dedo_vidro" if False else "letra_plin:-22@55.26~0.4", "suspiro:-31@55.55~0.25", cortes=())
def leu2_():                                                                    # ela limpa com o pano a placa empoeirada do piano; aperta uma tecla, que ainda toca; o pai levanta a cabeca
    md = hexc("#8A6A5A"); xp = lambda t: 540 + 330 * sen((t - T(54.70)) * 15)
    b = raios("#5A6FC0", "#7385D2", 540, 860, .5); p = V(PAI, 540, 2060, 2.05, lambda t: P(be=14, bd=14, expr="triste" if t < T(55.60) else "feliz", olhar=(-.2, .6) if t < T(55.60) else (-.2, -.1), cab=8 if t < T(55.60) else 0, pulo=30 * sen(min(3.14, max(0, t - T(55.60)) * 16))), sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(55.16) - 1e-3:
            cr.set_source_rgb(*md); cr.paint(); [linha(cr, [(-40, q), (1120, q + 12 * sen(q))], esc(md, .12), 10) for q in range(120, 1900, 150)]; rrect(cr, 60, 360, 960, 1000, 24, cla(md, .10), lw=16); k = 1 - k01(t, 54.76, 55.07); kg76(cr, 540, 820, 2.35, "400", 0, 0, "#F2C24B", .7 * (1 - k), t); [ellipse(cr, 540 + 340 * (sorte(i) - .5) * 2, 820 + 190 * (sorte(i, 3) - .5) * 2, 120, 74, hexc("#CFC4BC"), stroke=False, alfa=.85 * max(0, min(1, k * 1.6 - .6 * sorte(i, 5)))) for i in range(26)] if k > .02 else None; x = xp(t); y = 830 + 60 * sen(t * 29); [circ(cr, x + 190 * sen(i * 2.4 + t * 5), y - 150 - 60 * ((t * 3 + i * .3) % 1), 26 * (1 - ((t * 3 + i * .3) % 1)), hexc("#E4DAD2"), lw=7) for i in range(5)]; poly(cr, [(x - 150, y - 60), (x + 130, y - 90), (x + 170, y + 70), (x + 30, y + 120), (x - 130, y + 90)], hexc("#7FC4E8"), lw=14); braco_entra(cr, 1240, 1900, x + 20, y + 20, MAE["camisa"], MAE["pele"], 150); [rrect(cr, x - 70 + 44 * i, y - 60, 38, 100, 19, MAE["pele"], lw=11) for i in range(4)]; t > T(55.04) and pisca([(230, 640), (850, 660), (840, 1010)], T(55.04), .3, 80)(cr, t, d); return
        if t < T(55.55) - 1e-3:
            ap = T(55.25) < t < T(55.47); cr.set_source_rgb(*md); cr.paint(); rrect(cr, -80, 240, 1240, 560, 20, cla(md, .10), lw=16); [linha(cr, [(1100, 246), (1100 - 440 * math.cos(q), 246 + 440 * sen(q))], (1, 1, 1), 8) for q in (.06, .42, .80, 1.18, 1.52)]; [(cr.new_path(), cr.arc(1100, 246, r, 1.60, 3.10), cr.set_source_rgb(1, 1, 1), cr.set_line_width(7), cr.stroke()) for r in (130, 235, 340)]; rrect(cr, -80, 800, 1240, 90, 0, esc(md, .14), lw=14); w = 175
            for i in range(7): u = 40 if (i == 3 and ap) else 0; rrect(cr, -70 + i * w, 890, w - 5, 500 + u, 14, hexc("#FFE58A") if i == 3 and ap else hexc("#EFE6CF"), lw=13)
            [rrect(cr, -70 + i * w + w - 56, 890, 108, 290, 12, hexc("#2E2A3E"), lw=12) for i in range(6) if i != 2]; rrect(cr, -80, 1400, 1240, 700, 0, esc(md, .06), lw=16); y = 1210 + 46 * ap - 90 * (t < T(55.23)); braco_entra(cr, 1180, 2060, 700, y + 190, MAE["camisa"], MAE["pele"], 170); [linha(cr, [(690, y + 170), (556, y)], c, w_) for c, w_ in ((B.LINHA, 92), (MAE["pele"], 66))]; circ(cr, 700, y + 190, 96, MAE["pele"], stroke=False); ap and (riscos(545, 1180, T(55.25), .2, 14, 130, 260, (1, 1, 1), 15)(cr, t, d), C9.clarao(540, 1100, 330, .6)(cr, t, d)); t > T(55.25) and notas(540, 760, 4, "#FFE58A", 420, 480)(cr, t, d); return
        b(cr, t, d); p.desenhar(cr, t, d); notas(230, 820, 3, "#FFE58A", 220, 420)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(55.882, "ov_sopro:-24@55.91~0.2", "pedras_caem:-26@55.97~0.3", "linha_puxao:-25@56.22~0.25", "impacto:-20@56.54~0.4", "vizinhos_oh:-24@56.58~0.45", cortes=())
def levantou_():                                                                # um dedo engancha a caixa e ela sobe que nem pena; a outra mao levanta o piano, com mato e tudo; aberto: ela com o mundo inteiro, sorrindo, e a rua de boca aberta
    b1 = raios("#F29A4A", "#F6B067", 540, 1200, .5); b2 = raios("#4FB0D8", "#6CC0E2", 540, 1200, .5); up = lambda t: ek(t, 55.95, 56.17); u2 = lambda t: ek(t, 56.24, 56.50); m = mae_(500, 1610, .90, lambda t: P(be=126 + 3 * sen(t * 9), bd=126 + 3 * sen(t * 9 + 1), ae=0, ad=0, alcance=1.42, expr="feliz", olhar=(0, 0), cab=4 * sen(t * 7), pulo=40 * sen(min(3.14, max(0, t - T(56.54)) * 18))), "frbcxp", jm=1, placa=1.0, anda=False)
    gs = [V(L, x, y, s, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.5 * l, -.9)), sem=7.0 + x, anda=False) for L, x, y, s, l in ((N, 150, 1770, .92, 1), (PAI, 930, 1800, .84, -1))]
    def f(cr, t, d):
        if t < T(56.20) - 1e-3:
            b1(cr, t, d); cratera76(cr, 540, 1560, 1.5, 1); y = 1020 - 420 * up(t); caixa76(cr, 540, y, 1.25, .10 * sen(t * 12) * up(t), t, "PAI", 0); [circ(cr, 540 + 300 * (sorte(i) - .5) * 2, y + 480 + 900 * ((t * 1.5 + sorte(i, 3)) % 1), 12 + 12 * sorte(i, 5), hexc("#A29CC0"), lw=8) for i in range(9) if up(t) > .1]; [linha(cr, [(900, -160), (640, y - 130)], c, w) for c, w in ((B.LINHA, 210), (MAE["pele"], 182))]; circ(cr, 610, y - 90, 112, MAE["pele"], lw=15); [linha(cr, [(566, y - 60), (520, y - 18), (548, y + 26)], c, w) for c, w in ((B.LINHA, 74), (MAE["pele"], 50))]; up(t) > .05 and up(t) < 1 and [linha(cr, [(q, 1400), (q, 1180)], (1, 1, 1), 15) for q in (130, 240, 850, 960)]; return
        if t < T(56.53) - 1e-3:
            b2(cr, t, d); y = 1520 - 330 * u2(t); [circ(cr, 540 + 380 * (sorte(i) - .5) * 2, y + 40 + 700 * ((t * 1.7 + sorte(i, 3)) % 1), 9 + 12 * sorte(i, 5), hexc("#8A5A3A"), lw=8) for i in range(12)]; [linha(cr, [(q, y - 10), (q + 14 * sen(t * 16 + q), y + 90)], hexc("#6B4A36"), 11) for q in range(230, 880, 90)]; piano76(cr, 540, y, 1.30, .05 * sen(t * 14) * u2(t), 1, 0, t, 1.0); [linha(cr, [(560, 2060), (540, y + 96)], c, w) for c, w in ((B.LINHA, 190), (MAE["pele"], 162))]; rrect(cr, 400, y + 6, 280, 96, 46, MAE["pele"], lw=15); [linha(cr, [(q, y + 14), (q, y + 60)], B.LINHA, 9) for q in (470, 540, 610)]; return
        RUS(cr, t, d); C9.clarao(500, 900, 700, .45)(cr, t, d); m(cr, t, d); [q.desenhar(cr, t, d) for q in gs]; riscos(500, 900, T(56.55), .22, 20, 520, 720, (1, 1, 1), 16)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 15. Eu falei: Mae, voce nao viu quanto pesa?
@pl(57.040, "ov_corrida:-25@57.07~0.3", "ov_corte:-28@57.34~0.15", cortes=())
def falei_():                                                                   # o Nino corre atras dela e para na frente, de bracos abertos
    b = raios("#F7C04E", "#FAD070", 540, 1000, .5); n = V(N, 540, 1760, 1.6, lambda t: P(corre=1.0, andar=t * 3.4 + .01, expr="surpreso", olhar=(.5, -.4), pulo=30 * abs(sen(t * 21))), sem=1.0, anda=False); m = mae_(ate(250, 400, 57.34, 57.69), 1600, .84, lambda t: P(be=126, bd=126, ae=0, ad=0, alcance=1.42, expr="feliz", olhar=(.5, .6)), "frbcxp", placa=1.0); n2 = V(N, ate(1180, 880, 57.34, 57.45), 1720, 1.0, lambda t: P(be=96, bd=96, ae=6, ad=6, expr="surpreso", olhar=(-.6, -.8), pulo=30 * abs(sen(t * 14))), sem=1.0)
    def f(cr, t, d):
        if t < T(57.34) - 1e-3: b(cr, t, d); [linha(cr, [(x, y), (x + 230, y)], (1, 1, 1), 13) for x, y in ((40 + 700 * ((t * 3) % 1), 700), (60 + 800 * ((t * 3 + .4) % 1), 1250), (0 + 800 * ((t * 3 + .7) % 1), 420))]; n.desenhar(cr, t, d); return
        RUS(cr, t, d); m(cr, t, d); n2.desenhar(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


@pl(57.715, "ov_pisca:-30@58.26~0.15", "coracao:-29@57.78~0.4", cortes=())
def mae2_():                                                                    # ele fala olhando pra cima; e aponta com os dois dedos pros proprios olhos: voce nao viu?
    b = raios("#5A6FC0", "#6E82CC", 540, 860, .5); n = V(N, 540, 1980, 2.05, lambda t: P(be=46 + 16 * sen(t * 12), bd=46 + 16 * sen(t * 12 + 1), ae=70, ad=70, expr="surpreso", olhar=(0, -.8), fala=1.0, cab=6 * sen(t * 8)), sem=1.0, anda=False); c = V(N, 540, 1980, 2.05, lambda t: P(**maos_(N, 2.05, 340 + 14 * sen(t * 22), -900), expr="surpreso", olhar=(0, -.3), fala=1.0, cab=0), sem=1.0, anda=False)
    def f(cr, t, d):
        b(cr, t, d)
        if t < T(58.25) - 1e-3: n.desenhar(cr, t, d); return
        c.desenhar(cr, t, d); dedo_(cr, N, -1, 2.05, 0); dedo_(cr, N, 1, 2.05, 3.14)
    return plano(None, [f], cam=C0, livre=True)


@pl(58.619, "pop:-24@58.65", "pop:-24@58.80", "pop:-24@58.92", "pop:-24@59.01", "pop:-22@59.10", "carimbo" if False else "impacto:-27@59.21~0.2", cortes=[(59.20, (530, 880, 1.25))])
def pesa_():                                                                    # as placas de peso pulam uma por uma em cima de cada coisa que ela carrega
    m = mae_(500, 1610, .90, lambda t: P(be=126 + 3 * sen(t * 9), bd=126 + 3 * sen(t * 9 + 1), ae=0, ad=0, alcance=1.42, expr="feliz", olhar=(0, 0), cab=4 * sen(t * 7)), "frbcxp", anda=False); pl_ = ((300, 1200, .52, "30", 58.63), (560, 1370, .40, "9", 58.77), (520, 720, .52, "25", 58.90), (860, 960, .60, "400", 58.99), (190, 1390, .60, "500", 59.04), (330, 560, .92, "9000", 59.12))
    def f(cr, t, d): RUS(cr, t, d); m(cr, t, d); [kg76(cr, x, y, s * pop_(t, a), txt, .06 * sen(t * 8 + x), 0, "#F2C24B", .4, t) for x, y, s, txt, a in pl_ if t > T(a)]
    return plano(None, [f], cam=C0, livre=True)


# ==================================================================== 16. Ela falou: Eu sempre soube
@pl(59.770, "ov_sopro:-29@59.80~0.2", "encaixe:-29@59.88", "ov_sopro:-27@60.19~0.2", cortes=())
def para_():                                                                    # ela para; a carga balanca e assenta; ela olha pra ele e sopra a mecha do rosto
    g = lambda t: math.exp(-max(0, t - T(59.83)) * 7) * sen(max(0, t - T(59.83)) * 26); m = mae_(560, 1610, .90, lambda t: P(be=126 + 14 * g(t), bd=126 - 14 * g(t), ae=0, ad=0, alcance=1.42, expr="feliz", olhar=(-.5, .7)), "frbcxp", placa=1.0, anda=False); n = V(N, 170, 1740, .92, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.5, -.9)), sem=1.0, anda=False)
    b = raios("#F2A24A", "#F6B566", 540, 900, .45); c = mae_(560, 2230, 2.25, lambda t: P(be=126, bd=126, ae=0, ad=0, alcance=1.42, expr="feliz", olhar=(-.15, .5), cab=-3), "brc", anda=False)
    def f(cr, t, d):
        if t < T(60.15) - 1e-3: RUS(cr, t, d); m(cr, t, d); n.desenhar(cr, t, d); return
        CEU(cr, t, d); c(cr, t, d); u = k01(t, 60.19, 60.30); x, y = c.v.cabeca(t, d)[:2]; w = 60 * sen(t * 30) * (T(60.19) < t < T(60.35)); cr.new_path(); cr.move_to(x + 40, y - 215); cr.curve_to(x + 60 + w, y - 120 - 60 * u, x + 20 + 160 * u, y - 60 - 80 * u, x + 60 + 190 * u, y + 30 - 170 * u); [(cr.set_source_rgb(*c_), cr.set_line_width(w_), cr.stroke_preserve()) for c_, w_ in ((B.LINHA, 26), (MAE["cabelo"], 13))]; cr.new_path()
    return plano(None, [f], cam=C0, livre=True)


@pl(60.514, "pad" if False else "coracao:-28@60.59~0.6", "encaixe:-27@60.88", "brilho:-27@60.94~0.3", cortes=())
def soube_():                                                                   # ela fala de perto, com um sorriso cansado; vira a plaquinha gasta que leva no peito: TUDO; ela carrega o numero junto desde sempre
    b = raios("#F2B25A", "#F6C374", 540, 900, .45); c = mae_(560, 2230, 2.25, lambda t: P(be=126, bd=126, ae=0, ad=0, alcance=1.42, expr="sorri_cansado", olhar=(-.12, .3), fala=1.0, cab=3 * sen(t * 5)), "brc", anda=False); az = MAE["camisa"]
    def f(cr, t, d):
        if t < T(60.85) - 1e-3: CEU(cr, t, d); c(cr, t, d); suor(c.v, 2)(cr, t, d); return
        cr.set_source_rgb(*az); cr.paint(); [linha(cr, [(q, -40), (q - 90, 2000)], cla(az, .10), 24) for q in range(-60, 1500, 210)]; k = ek(t, 60.86, 60.94); w = abs(math.cos(3.14 * k)); [linha(cr, [(540 + l * 420, -60), (540 + l * 150, 700)], c_, w_) for l in (-1, 1) for c_, w_ in ((B.LINHA, 30), (hexc("#D9A05A"), 15))]; cr.save(); cr.translate(540, 860); cr.scale(max(.05, w), 1); rrect(cr, -330, -200, 660, 400, 44, hexc("#D9B25A"), lw=18); rrect(cr, -290, -160, 580, 320, 28, cla(hexc("#D9B25A"), .30), lw=10)
        if k > .5: texto(cr, "TUDO", 0, -20, 150, B.LINHA); texto(cr, "9.964 KG", 0, 112, 124, hexc("#C23A32")); [linha(cr, p, esc(hexc("#D9B25A"), .25), 8) for p in ([(-280, -150), (-220, -110)], [(230, 130), (284, 96)], [(-270, 150), (-230, 120)])]
        cr.restore(); k > .5 and coracao_(cr, 826, 676, 1.25 * pop_(t, 61.23), "#F2476B", .2); braco_entra(cr, 1240, 1900, 870, 1170, MAE["camisa"], MAE["pele"], 160); [linha(cr, [(860, 1150), (812, 1050)], c_, w_) for c_, w_ in ((B.LINHA, 96), (MAE["pele"], 68))]; circ(cr, 870, 1170, 88, MAE["pele"], stroke=False)
    return plano(None, [f], cam=C0, livre=True)


@pl(61.380, "passos:-26@61.40~0.45", "violao_acorde:-24@61.40~0.45")
def juntos_():                                                                  # os tres andando juntos: o Nino com a caixa numa mao so, o pai com o piano nas costas que nem violao, e ela com a casa
    m = mae_(ate(560, 600, 61.380, 61.74), 1600, .80, lambda t: P(**maos_(MAE, .80, 226, -396), expr="riso", olhar=(0, 0), cab=4 * sen(t * 9)), "frbc"); n = com_caixa(V(N, ate(130, 180, 61.380, 61.74), 1730, 1.0, lambda t: P(be=30, bd=24, expr="riso", olhar=(.5, -.4), cab=5 * sen(t * 9)), sem=1.0), .52, 1, .08, 9, 28); p = com_piano(ate(880, 930, 61.380, 61.74), 1720, .86, lambda t: P(**maos_(PAI, .86, 60, -400), expr="riso", olhar=(-.4, -.2)), .74, 1.0, L=PAI)
    def f(cr, t, d): RUS(cr, t, d); m(cr, t, d); p(cr, t, d); n(cr, t, d); notas(900, 900, 4, "#8A4A2E", 260, 380)(cr, t, d)
    return plano(None, [f], cam=C0, livre=True)


def gera():
    PA.grava("vivo76", "N76-o-peso-que-ninguem-me-contou.base.ep", Path(EP).name, [], "/mnt/project-files/producao/N76V/tempos.json", "N76V3")
