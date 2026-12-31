"""N61 no estilo novo: 'Quem ganha mais cresce'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen61.py, ferramentas em palco.py. Objetos que voltam: a regua da parede, a caneca do pai, o dinheiro, o sofa."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, vivo70 as Z
from cen61 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO, PIJ_
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N61V3-quem-ganha-mais-cresce.ep"
C0 = (540, 960, 1.0)
CHEFE = dict(J, camisa=H("#4A5578"), estampa=None, cor2=H("#4A5578"), calca=H("#39415F"))
FEST = "#E2553F"
UNHA = H("#E0566B")
ROXOH, VERDEH = H(ROXO), H(VERDE)


def fininho(q, k=.4):
    """boneco gigante: sem isto o traco engorda junto."""
    return cen(lambda cr, t, d: q.desenhar(cr, t, d), "#241E38", k)


def escreve(cr, x, y, L=None):
    """a mao segurando o lapis; ponta em (x, y)."""
    L = L or N; braco_entra(cr, x + 760, y + 900, x + 118, y - 92, L["camisa"], L["pele"], 150, .55); S.lapis(cr, x, y, .5, 2.6); [B._tubo(cr, [(x + 132, y - 62 + q * 46), (x + 74 + q * 16, y - 96 + q * 44)], 46, L["pele"]) for q in (0, 1)]


def degraus(*ks, dur=.10):
    """tamanho que muda em pulinhos: (segundo, tamanho)... com esticada curta em cada um."""
    def f(t, d):
        s = ks[0][1]
        for a, q in ks[1:]:
            u = t - T(a)
            if u >= 0: s = s + (q - s) * (1 if u > dur else ease(u / dur)); s *= 1 + .06 * math.exp(-u * 9) * math.cos(u * 30)
        return s
    return f


def chapeu(cr, x, y, s=1.0, rot=0.0, cor="#4FA3E3"):
    """chapeuzinho de festa; (x, y) = meio da base."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-62, 0), (62, 0), (0, -140)], H(cor), lw=8); [circ(cr, a, b, 9, H("#FFFFFF"), stroke=False) for a, b in ((-24, -24), (14, -44), (0, -84), (30, -16))]; circ(cr, 0, -142, 19, H("#F2C230"), lw=7); cr.restore()


def topo(a, t, d, dy=0.0):
    """topo da cabeca de um V parado (para por chapeu)."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; return x, y - (118 if a.L["adulto"] else 128) * s + dy * s


def saco(cr, x, y, s=1.0, rot=0.0, txt="$"):
    """saco de dinheiro; (x, y) = base."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-46, -190); cr.curve_to(-170, -110, -150, 0, -70, 0); cr.line_to(70, 0); cr.curve_to(150, 0, 170, -110, 46, -190); cr.close_path(); B.fill_stroke(cr, H("#E9C58A"), lw=10); poly(cr, [(-46, -196), (46, -196), (78, -250), (30, -232), (0, -256), (-30, -232), (-78, -250)], H("#E9C58A"), lw=9); rrect(cr, -54, -206, 108, 28, 10, H("#C0432F"), lw=8); texto(cr, txt, 0, -52, 116, H("#2E8B57")); cr.restore()


def envelope(cr, x, y, s, nome, cor, gordo=0.0, rot=0.0):
    """envelope de salario: gordo = notas saindo."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if gordo: [nota_(cr, -120 + i * 60, -200 - 26 * gordo * (1 - abs(i - 2) * .3), .95, -.35 + i * .17) for i in range(5)]
    b = 34 * gordo; cr.new_path(); cr.move_to(-240, -150); cr.line_to(240, -150); cr.curve_to(240 + b, -60, 240 + b, 60, 240, 150); cr.line_to(-240, 150); cr.curve_to(-240 - b, 60, -240 - b, -60, -240, -150); cr.close_path(); B.fill_stroke(cr, H("#FFF6DC"), lw=12); linha(cr, [(-236, -146), (0, -10 + b), (236, -146)], B.LINHA, 10); w = max(300, 40 + 62 * len(nome)); rrect(cr, -w / 2, 10, w, 110, 16, H(cor), lw=9); texto(cr, nome, 0, 96, 92 if len(nome) < 6 else 84, (1, 1, 1)); cr.restore()


def moedas(x, y0, y1, a, b, n=9, larg=260, r=34):
    """moedas caindo do alto entre os segundos a e b."""
    def f(cr, t, d):
        for i in range(n):
            t0 = T(a) + (b - a) * i / n; u = t - t0
            if u < 0: continue
            yy = y0 + 1500 * u * u + 260 * u
            if yy < y1: moeda(cr, x + larg * (sen(i * 91.7) * .5), yy, r, u * 11 + i)
    return f


# ==================================================================== 1. Na minha rua, quem ganha mais dinheiro em casa fica mais alto
@pl(0.0, "impacto:-17@0.14", "vaso:-30@0.18", "pombo:-32@0.2~0.4")
def pisao():                                                                   # o sapato da mae cai do lado do Nino e tudo pula
    h = .14; y = lambda t, d: 1735 - 900 * (1 - min(1, t / h)) ** 1.6
    m = V(MAE, 1010, y, 5.2, P(), idle=0, anda=False, sombra=False); pul = lambda t, d: 250 * sen(min(1, max(0, (t - h) / .36)) * 3.1416)
    n = V(N, 310, 1730, 1.12, at((0, P(expr="feliz", olhar=(.6, -.8))), (.12, SUSTO, .07)), vira=1, pulo=pul)
    def lixo(cr, t, d):
        u = max(0, t - h); q = 170 * sen(min(1, u / .34) * 3.1416); cr.save(); cr.translate(90, 1640 - q); cr.rotate(.35 * sen(min(1, u / .34) * 3.1416)); rrect(cr, -70, -170, 140, 170, 14, H("#8FA0B8"), lw=9); cr.translate(0, -180 - q * .5); cr.rotate(-.4 * sen(min(1, u / .3) * 3.14)); rrect(cr, -84, -30, 168, 34, 12, H("#A9B6C9"), lw=9); rrect(cr, -24, -50, 48, 24, 8, H("#A9B6C9"), lw=7); cr.restore()
    return plano(cen(S.rua12, "#5E5372", .72), [lixo, pombo(520, 1760, 1.2, foge=.16), fininho(m), riscos(760, 1700, T(h), .30, 12, 300, 560, (1, 1, 1), 22), poeira_pe(760, 1760, T(h), 10, 3.2), n], cam=(540, 1230, 1.16))


@pl(0.50, "ov_sopro:-30@0.52", "asas_passaro:-30@0.62~0.5", cortes=[(.86, (590, 640, 1.62))])
def mae_rua():                                                                 # a mae e mais alta que as casas: da tchau por cima do telhado
    m = V(MAE, 590, 1780, 2.0, at((.5, P(bd=120, ad=10, expr="riso", olhar=(-.3, .8))), (.62, P(bd=150, ad=28, expr="riso", olhar=(-.3, .8)), .12), (.78, P(bd=150, ad=-16, expr="riso", olhar=(-.3, .8)), .12), (.94, P(bd=150, ad=28, expr="riso", olhar=(-.3, .8)), .12)), sombra=False)
    g = [V(N, 330, 1700, .74, at((.5, P(be=140, ae=-20, expr="riso")), (.7, P(be=140, ae=30, expr="riso"), .12), (.86, P(be=140, ae=-20, expr="riso"), .12)), vira=1, olhar=(.3, -.9)), V(LARA, 150, 1690, .70, SUSTO2, vira=1, olhar=(.4, -.9)), V(PRI, 900, 1700, .72, SUSTO2, vira=-1, olhar=(.3, -.9))]
    return plano(cen(lambda cr, t, d: S.rua12(cr, t, d, meio=lambda c, a, b: fininho(m, .8)(c, a, b)), "#5E5372", .72), [cen(S.fios(), "#5E5372", .72), passaros(330, 3, 520, ini=-.1, s=1.3)] + g, cam=C0)


@pl(1.18, "papel_amassa:-24@1.2", "impacto:-21@1.54", "registro:-24@1.56", clima="dentro")
def envelopes():                                                               # quem ganha mais: o salario magro do pai e o gordo da mae
    def f(cr, t, d):
        a, b = T(1.18), T(1.52); u, v = t - a, t - b; tr = 26 * math.exp(-max(0, v) * 9) * abs(sen(v * 24)) if v > 0 else 0
        texto(cr, "SALÁRIO", 540, 420, 120, (1, 1, 1), contorno=B.LINHA, lw=24); k = min(1, max(0, u + .05) / .12)
        envelope(cr, 540, 670 - 700 * (1 - ease(k)) - tr * 2.4, 1.0, "PAI", VERDE, 0, -.05 + .02 * tr)
        if v > -.1: q = min(1, max(0, v + .10) / .10); envelope(cr, 540, 1140 - 1100 * (1 - q * q), 1.22, "MÃE", ROXO, 1.0, .04)
        if v > 0: [moeda(cr, 540 + (i - 4.5) * 105, 1330 + 60 * abs(sen(i * 2.1)) - 420 * v * (1.2 + sen(i * 5.1)) + 1500 * v * v, 40, v * 14 + i) for i in range(10)]
    return plano(raios("#F7C948", "#FFE08A"), [f, riscos(540, 1150, T(1.52), .28, 14, 380, 620, (1, 1, 1), 22)], cam=C0)


@pl(1.90, "registro:-26@1.92", "magia_sobe:-31@1.94~0.7", "ov_pisca:-30@2.18", "ov_pisca:-28@2.42", clima="dentro", cortes=[(2.40, (600, 720, 1.40))])
def cresce():                                                                  # caiu dinheiro, ela sobe um tanto na regua da parede
    m = V(MAE, 610, 1705, degraus((1.9, .98), (1.94, 1.16), (2.18, 1.38), (2.42, 1.62)), at((1.9, P(be=40, bd=40, expr="feliz")), (1.95, P(be=70, bd=70, ae=20, ad=20, expr="surpreso"), .1), (2.42, P(be=60, bd=60, expr="riso", olhar=(0, .9)), .12)))
    n = V(N, 915, 1760, .92, at((1.9, P(expr="feliz")), (1.96, SUSTO2, .12), (2.44, P(bd=140, ad=10, expr="surpreso"), .14)), vira=-1, olhar=(.7, -.9))
    return plano(cen(regua([(1.72, "", ROXO, None), (2.05, "", ROXO, 1.98), (2.46, "", ROXO, 2.22), (2.88, "MÃE", ROXO, 2.44)]), "#8A6A3E", .74), [moedas(610, -60, 640, 1.80, 2.5, 13, 420, 38), m, n], cam=C0)


@pl(2.64, "ov_pisca:-29@2.68", "ov_pisca:-28@2.98", "brilho:-28@3.3~0.4", "risadinha:-33@3.4~0.4")
def vizinhos():                                                                # vale pra rua inteira: o tamanho e o do saco de dinheiro
    a = V(ZE, 200, 1690, degraus((2.64, .80), (2.68, .72)), at((2.64, P(expr="triste", olhar=(.8, -.6))),), vira=1)
    b = V(CD, 545, 1690, degraus((2.64, .80), (2.98, 1.12)), at((2.64, P(expr="feliz")), (2.98, P(be=60, bd=60, expr="riso"), .12)))
    c = V(LEO, 890, 1690, degraus((2.64, .92), (3.30, 2.02)), at((2.64, P(bd=60, ad=-110, expr="feliz", olhar=(.2, .6))), (3.30, P(bd=70, ad=-120, be=46, ae=-112, expr="riso", olhar=(-.5, .7)), .12)), vira=-1, mao_d=lambda cr, hx, hy: rrect(cr, hx - 24, hy - 62, 48, 84, 10, H("#23283A"), lw=7))
    def sacos(cr, t, d): saco(cr, 200, 1800, .50); t > T(2.92) and saco(cr, 545, 1800, .86 * pop_(t, 2.92)); t > T(3.22) and saco(cr, 890, 1810, 1.28 * pop_(t, 3.22))
    return plano(cen(S.rua12, "#5E5372", .72), [a, b, c, sacos], cam=(540, 1100, 1.0))


def pop_(t, a, k=.18): u = max(0, t - T(a)); return 1 - math.exp(-u * 16) * math.cos(u * 28)


# ==================================================================== 2. A minha mae bate no teto. O meu pai cabe na gaveta
@pl(3.76, "passos:-24@3.80~0.4", "pop:-28@4.24", clima="dentro")
def pernas():                                                                  # do tamanho do Nino, a mae e so um par de pernas; ela faz carinho com um dedo
    m = V(MAE, ate(-420, 270, 3.66, 4.06, True), 1750, 3.7, P(be=150, bd=150), idle=.2)
    b = lambda t: max(0, sen(k01(t, 4.22, 4.46) * 6.2832 * 1.5)) if t > T(4.22) else 0
    n = V(N, 770, 1750, 1.14, at((3.76, P(expr="feliz", olhar=(-.5, -.9))), (4.24, P(be=20, bd=20, expr="riso", olhar=(0, -.9)), .1)), vira=-1, amassa=lambda t, d: .14 * b(t))
    def dedo(cr, t, d): k = ek(t, 4.00, 4.22); maozona(cr, 892, -330 + 990 * k + 30 * b(t), 1.35, 0, MAE["pele"], MAE["camisa"], dedos=(1.45, .08, .05, .05), pol=.35, leque=(0, .02, .05, .10), unha=UNHA)
    return plano(cen(S.cozinha12, "#4E7A72", .74), [fininho(m, .5), n, cen(dedo, "#241E38", 1.0)], cam=(540, 1130, 1.10))


@pl(4.50, "passos:-26@4.52~0.4", "impacto:-20@5.06", "racao:-28@5.1~0.4", clima="dentro", cortes=[(5.10, (540, 520, 1.55))])
def teto():                                                                    # ela levanta e BUM: a cabeca no teto
    h = 5.06; e = lambda t: k01(t, 4.90, h) ** 2
    m = V(MAE, ate(330, 540, 4.46, 4.86), 1735, 1.80, at((4.5, P(curva=16, cab=10, be=20, bd=20, expr="feliz", olhar=(.3, .6))), (4.88, P(curva=16, cab=8, expr="feliz"), .1), (5.02, P(curva=0, be=30, bd=30, expr="feliz"), .10), (5.08, P(be=120, bd=120, ae=78, ad=78, expr="tonto"), .08)), agacha=lambda t, d: 120 * (1 - e(t)), amassa=lambda t, d: .09 * math.exp(-(t - T(h)) * 7) if t > T(h) else 0, anda=False)
    def fundo(cr, t, d): S.sala12(cr, t, d, racha=k01(t, h, h + .07), treme=max(0, t - T(h)) + .001 if t > T(h) else 0)
    def po(cr, t, d):
        u = t - T(h)
        if u > 0: [circ(cr, 330 + i * 47 + 30 * sen(i * 7), 360 + 900 * u * u * (1 + .5 * sen(i * 3)) + 40 * abs(sen(i * 5)), 15 - 6 * (i % 3) * .8, H("#FFF6E4"), lw=5) for i in range(10)]
    return plano(cen(fundo, "#8A5A3E", .74), [lambda cr, t, d: lustre(cr, 870, 330, .55 * sen(max(0, t - T(h)) * 13) * math.exp(-max(0, t - T(h)) * 2.2), .8), m, po, riscos(540, 350, T(h), .26, 13, 210, 430, (1, 1, 1), 22), estrelas_tonto(lambda t, d: (540, 470), T(5.16), 9, 210, 5)], cam=C0)


@pl(5.42, "pedras_caem:-26@5.44~0.3", "pombo:-30@5.46~0.4")
def telhado():                                                                 # do lado de fora: o coque dela levanta as telhas
    def f(cr, t, d):
        k = pop_(t, 5.44); y = 330 - 150 * k; [circ(cr, 540 + a, y + b, r, MAE["cabelo"], lw=11) for a, b, r in ((0, 60, 150), (0, -96, 78))]; cr.new_path(); cr.arc(506, y - 116, 40, 3.6, 5.2); cr.set_source_rgb(*cla(MAE["cabelo"], .3)); cr.set_line_width(11); cr.stroke()
        for i, (x, r) in enumerate(((330, -.5), (420, -.25), (660, .25), (750, .5))): u = max(0, t - T(5.44)); cr.save(); cr.translate(x + (x - 540) * 1.5 * u, 330 - 520 * u + 1500 * u * u); cr.rotate(r + r * 9 * u); cr.new_path(); cr.arc(0, 0, 44, 0, 3.1416); cr.close_path(); B.fill_stroke(cr, H("#C9603C"), lw=9); cr.restore()
    def frente(cr, t, d): cr.save(); cr.rectangle(-300, 334, 1700, 2000); cr.clip(); S.frente12(0, False)(cr, t, d); cr.restore()
    def ceu(cr, t, d): ceu_(cr, "#7FC9EE", "#E6F6F2"); nuvens(120, 3)(cr, t, d)
    return plano(cen(ceu, "#7A5A4E", .74), [cen(f, "#241E38", .9), cen(frente, "#7A5A4E", .74), pombo(860, 330, 1.1, foge=.05), V(N, 800, 1690, .90, P(be=150, bd=150, expr="surpreso"), vira=-1, olhar=(.4, -.9))], cam=(540, 860, 1.05))


@pl(5.78, "chinelo:-32@5.84", "gaveta_fecha:-27@6.10", clima="dentro")
def abre_gaveta():                                                             # o Nino chega e abre a gaveta da comoda
    a = lambda t: ek(t, 6.06, 6.34); x = lambda t: -70 + 242 * ek(t, 5.74, 5.98)
    def p(t):
        if t < T(5.98): return P(bd=60, ad=-30, be=30, expr="feliz", olhar=(.7, .35))
        L_ = alcance(N, 1.35, 440 - 172, 1405 + 66 * a(t) - 1775, 1, 1); return P(bd=L_[0], ad=L_[1], be=16 + 60 * a(t), expr="feliz" if t < T(6.12) else "riso", olhar=(.7, .35), curva=4 - 8 * a(t))
    return plano(cen(lambda cr, t, d: S.comoda(cr, t, d, a(t) + .10 * sen(max(0, t - T(6.34)) * 34) * math.exp(-max(0, t - T(6.34)) * 12), qual=2), "#6E4E7A", .74), [V(N, lambda t, d: x(t), 1775, 1.35, p, idle=.2, anda=False, pulo=lambda t, d: 26 * abs(sen(k01(t, 5.76, 5.98) * 6.2832)))], cam=(506, 1110, 1.02))


@pl(6.48, "gaveta_fecha:-24@6.5", "pop:-26@6.98", "risadinha:-31@7.1~0.4", clima="dentro", cortes=[(7.02, (540, 830, 1.62))])
def na_gaveta():                                                               # la dentro, o pai: a cama dele e uma caixa de fosforo
    def cama_(cr, t, d):
        cr.save(); cr.translate(540, 840); cr.rotate(-.04); rrect(cr, -212 + 14, -330 + 20, 424, 700, 14, (.2, .08, .1), stroke=False, alfa=.22); rrect(cr, -212, -330, 424, 700, 14, H("#D9C29A"), lw=12); rrect(cr, -180, -300, 360, 640, 8, H("#FFF9EC"), lw=9); rrect(cr, -150, -276, 300, 150, 44, (1, 1, 1), lw=9)
        cen(lambda c, a, b: V(PAI, 0, 330, .74, at((6.48, P(expr="calmo")), (6.94, P(expr="feliz", bd=150, ad=20), .14), (7.12, P(expr="riso", bd=150, ad=-24), .12), (7.28, P(expr="riso", bd=150, ad=24), .12), (7.44, P(expr="riso", bd=150, ad=-24), .12)), so_busto=True, sombra=False, anda=False, sem=1.0, pulo=lambda t, d: 34 * ek(t, 6.90, 7.02) + 16 * abs(sen(max(0, t - T(7.0)) * 11))).desenhar(c, a, b), "#241E38", 1.0)(cr, t, d)
        y_ = 26 * ek(t, 6.90, 7.02) + 10 * abs(sen(max(0, t - T(7.0)) * 11)); rrect(cr, -186, 62 + y_, 372, 290 - y_, 20, H("#E2553F"), lw=11); [rrect(cr, -182, 96 + y_ + i * (78 - y_ * .3), 364, 34, 4, (1, 1, 1), stroke=False) for i in range(3)]; rrect(cr, -192, 40 + y_, 384, 60, 24, H("#F08A78"), lw=10); cr.restore()
        cr.save(); cr.translate(836, 720); cr.rotate(.2); rrect(cr, -10, -170, 20, 300, 6, H("#E9C98A"), lw=7); ellipse(cr, 0, -180, 20, 30, H("#C0432F"), lw=7); cr.restore()
    return plano(cen(S.gaveta12(lambda t: .30 + .70 * ek(t, 6.44, 6.80), cama_), "#8A5A3E", .8), [], cam=C0)


# ==================================================================== 3. Nao foi sempre assim. Em marco, o meu pai perdeu o emprego. E foi encolhendo
def _par(cr, t, d, danca=True):
    """pai e mae do mesmo tamanho, dancando juntos na sala."""
    S.sala12(cr, t, d, sofa=False)


@pl(7.68, "ov_sopro:-27@7.8", "brilho:-32@8.0~0.5", clima="dentro")
def poeira_foto():                                                             # passa a mao no porta-retrato empoeirado
    def f(cr, t, d):
        k = ek(t, 7.78, 8.24); rrect(cr, 190, 420, 700, 880, 20, H("#F2C230"), lw=13); rrect(cr, 236, 466, 608, 788, 8, H("#FFE3AE"), lw=10); cr.save(); cr.rectangle(240, 470, 600, 780); cr.clip(); ellipse(cr, 540, 1270, 520, 150, H("#A9C77A"), lw=8); circ(cr, 700, 600, 60, H("#FFF3C0"), lw=7)
        [cen(lambda c, a, b, q=q: q.desenhar(c, .2, 1), "#241E38", 1.0)(cr, t, d) for q in (V(PAI, 420, 1330, .98, P(bd=66, ad=-10, expr="riso"), sombra=False, sem=1.0), V(MAE, 660, 1330, .98, P(be=66, ae=-10, expr="riso"), sombra=False, sem=2.0), V(N, 540, 1370, .78, P(be=150, bd=150, expr="riso"), sombra=False, sem=3.0))]
        if k < 1: cr.save(); cr.rectangle(240 + 640 * k, 470, 640, 780); cr.clip(); cr.set_source_rgba(.62, .56, .50, .80); cr.paint(); [circ(cr, 260 + (i * 137) % 580, 490 + (i * 211) % 750, 9 + 5 * (i % 3), (.8, .76, .7), stroke=False, alfa=.7) for i in range(34)]; cr.restore()
        cr.restore()
        x = 200 + 680 * k; [circ(cr, x + 60 + 90 * ((t * 3 + i * .3) % 1), 700 + i * 130 - 80 * ((t * 3 + i * .3) % 1), 16, (.85, .8, .74), stroke=False, alfa=.6) for i in range(4) if 0 < k < 1]; braco_entra(cr, 1200, 1500, x + 30 + 700 * (1 if k >= 1 and t > T(8.28) else 0), 880 + 60 * sen(k * 9), N["camisa"], N["pele"], 150, .5)
    return plano(cen(lambda cr, t, d: (papel(cr, "#C9B8E8", "#BBA7E0", "flor", 1300), rrect(cr, -320, 1290, 1740, 900, 6, H("#DD9A60"), lw=11)), "#6E4E7A", .74), [f], cam=C0)


@pl(8.34, "violao_acorde:-30@8.36~0.7", clima="sepia")
def antes():                                                                   # antes: os dois do mesmo tamanho, dancando
    g = lambda t: sen((t - T(8.34)) * 9)
    p = V(PAI, lambda t, d: 400 + 16 * g(t), 1690, 1.22, lambda t: P(bd=82, ad=-8, be=60, ae=-70, expr="riso", olhar=(.7, 0), inclina=5 * g(t)), vira=1, idle=.2, pulo=lambda t, d: 22 * abs(g(t)), anda=False)
    m = V(MAE, lambda t, d: 690 + 16 * g(t), 1690, 1.22, lambda t: P(be=20, bd=82, ad=-8, ae=-40, expr="riso", olhar=(.7, 0), inclina=-5 * g(t)), vira=-1, idle=.2, pulo=lambda t, d: 22 * abs(g(t)), anda=False)
    n = V(N, 935, 1770, .86, lambda t: P(be=96 + 26 * g(t), bd=96 + 26 * g(t), ae=-70, ad=-70, frente=(True, True), expr="riso"), vira=-1)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [p, m, n, notas(540, 720, 5, "#FFFFFF", 760, 330)], cam=(560, 1060, 1.04))


@pl(9.00, "pagina:-21@9.3", "papel_amassa:-29@9.34")
def marco():                                                                   # a folhinha: fevereiro vai embora, chega marco
    fo = S.folhinha(.30)
    def mao_(cr, t, d):
        u = max(0, t - .30); x, y = 760 + 60 * u + 900 * u * u, 1190 + 120 * u + 2600 * u * u; braco_entra(cr, 1300, y + 260, x, y, N["camisa"], N["pele"], 130, .5)
    return plano(cen(fo, "#3E5E78", .8), [mao_], cam=C0)


@pl(9.86, "carimbo:-16@10.30", clima="frio", cortes=[(10.26, (540, 1010, 1.0))])
def demitido():                                                                # o chefe carimba o cracha do pai
    h = 10.30
    c = V(CHEFE, 740, 1420, 1.05, at((9.86, P(bd=130, ad=20, expr="bravo", olhar=(-.7, .3))), (10.16, P(bd=150, ad=10, expr="bravo", olhar=(-.7, .3)), .1), (10.26, P(bd=60, ad=-20, expr="bravo", curva=10), .06)), vira=-1, sombra=False)
    p = V(PAI, 250, 1760, 1.12, at((9.86, P(be=20, bd=20, expr="feliz", olhar=(.7, -.1))), (10.1, P(be=40, bd=40, expr="medo", olhar=(.7, -.1)), .12)), vira=1)
    def carimbo_(cr, t, d): x, y = mao(cr, 1); cr.save(); cr.translate(x, y); rrect(cr, -18, -10, 36, 80, 12, H("#8A5A34"), lw=8); rrect(cr, -66, 62, 132, 38, 10, H("#6A4226"), lw=8); cr.restore()
    def perto(cr, t, d):                                                       # close do cracha
        raios("#8FA0B8", "#A9B6C9")(cr, t, d); u = t - T(h); q = 14 * math.exp(-max(0, u) * 14) if u > 0 else 0; cr.save(); cr.translate(540, 830 + q); cr.rotate(-.04); [linha(cr, [(x, -900), (x * .4, -420)], H("#3E7FB8"), 26) for x in (-160, 160)]; rrect(cr, -330 + 18, -420 + 24, 660, 860, 40, (.1, .1, .2), stroke=False, alfa=.25); rrect(cr, -330, -420, 660, 860, 40, H("#FFFDF4"), lw=13); rrect(cr, -330, -420, 660, 150, 40, H("#2F4F6F"), lw=11); texto(cr, "FÁBRICA", 0, -308, 110, (1, 1, 1)); rrect(cr, -210, -230, 420, 440, 20, H("#BFE0EE"), lw=10); cr.save(); cr.rectangle(-206, -226, 412, 432); cr.clip()
        cen(lambda c_, a, b: V(PAI, 0, 700, 1.20, P(expr="feliz" if u < 0 else "triste"), so_busto=True, sombra=False, idle=.1, sem=1.0).desenhar(c_, t, d), "#241E38", 1.0)(cr, t, d); cr.restore(); texto(cr, "PAI DO NINO", 0, 330, 92, B.LINHA)
        if u >= 0: cr.save(); cr.translate(0, 60); cr.rotate(-.18); co = H("#D6312B"); rrect(cr, -330, -92, 660, 184, 24, (1, 1, 1), stroke=False, alfa=.72); cr.new_path(); B.rrect_path(cr, -330, -92, 660, 184, 24); cr.set_source_rgb(*co); cr.set_line_width(19); cr.stroke(); texto(cr, "DEMITIDO", 0, 46, 132, co); cr.restore()
        cr.restore(); k = min(1, max(0, (t - T(10.24)) / .06)); y = 830 - 900 * (1 - k) if u < 0 else 830 - 5200 * max(0, u - .05)
        if y > -900: cr.save(); cr.translate(560, y + 40); B._tubo(cr, [(560, -900), (0, -250)], 190, CHEFE["camisa"]); circ(cr, 0, -240, 116, CHEFE["pele"], lw=12); rrect(cr, -44, -220, 88, 150, 26, H("#8A5A34"), lw=11); rrect(cr, -290, -90, 580, 96, 22, H("#6A4226"), lw=12); cr.restore()
    def tudo(cr, t, d):
        if t >= T(10.24): perto(cr, t, d)
        else: cen(S.escritorio, "#5E6B4E", .74)(cr, t, d); c.desenhar(cr, t, d); carimbo_(cr, t, d); cen(S.mesa_chefe, "#5A3A24", .9)(cr, t, d); p.desenhar(cr, t, d)
    return plano(None, [tudo], cam=(540, 1090, 1.10))


@pl(10.70, "portao:-20@10.74~0.4", "impacto:-24@10.98", clima="frio", cortes=[(11.02, (500, 1330, 1.72))])
def portao_fecha():                                                            # o portao fecha nas costas dele: caixa na mao, e ele ja um pouco menor
    s = degraus((10.7, 1.10), (11.12, .90)); L_ = P(be=40, bd=40, ae=-96, ad=-96, frente=(True, True), expr="triste", olhar=(0, .7))
    p = V(PAI, 480, 1745, s, at((10.7, dict(L_, expr="medo", olhar=(.4, -.3))), (10.98, dict(L_, pulo=26, expr="surpreso"), .06), (11.06, L_, .1)))
    def cx(cr, t, d): S.caixa_treco(cr, 480, 1745 - 330 * s(t, d), .98)
    return plano(cen(S.fabrica(lambda t: ek(t, 10.72, 10.98)), "#4E4A5E", .74), [p, cx], cam=(540, 1180, 1.08))


@pl(11.40, "ov_pisca:-27@11.42", "ov_pisca:-27@11.76", "ov_pisca:-26@12.10", "ov_pisca:-25@12.44", clima="dentro", cortes=[(12.42, (470, 1330, 1.75))])
def encolhe():                                                                 # semana 1, 2, 3, 4: cada vez menor na regua
    q = [(11.40, .82), (11.74, .66), (12.08, .52), (12.42, .38)]; i_ = lambda t: max(i for i, (a, _) in enumerate(q) if t >= T(a) - 1e-6)
    s = degraus((11.3, .96), *[(a, b) for a, b in q])
    ps = [P(be=30, bd=30, expr="surpreso", olhar=(0, .8)), P(bd=112, ad=98, be=20, frente=(False, True), cab=9, expr="pensativo"), P(be=104, bd=104, ae=-148, ad=-148, frente=(True, True), expr="medo"), P(be=58, bd=58, ae=64, ad=64, expr="triste", olhar=(.6, -.8))]
    p = V(PAI, 560, 1705, s, lambda t: ps[i_(t)], sem=1.0)
    def y_(t): return S.alt_y(769 * q[i_(t)][1] / 432)
    def pn(t): L_ = alcance(N, 1.0, -160, y_(t) - 1770, -1, -1); return P(be=L_[0], ae=L_[1], expr="medo", olhar=(.8, .2))
    n = V(N, 905, 1770, 1.0, P(be=22, bd=22, expr="medo"), vira=-1, olhar=lambda t, d: (.8, -.1 + .2 * i_(t)))
    def sem_(cr, t, d):
        i = i_(t); u = t - T(q[i][0]); cr.save(); cr.translate(700, 330); rrect(cr, -190, -130, 380, 250, 16, H("#FFFDF4"), lw=11); rrect(cr, -190, -130, 380, 70, 16, H("#E2553F"), lw=10); texto(cr, "SEMANA", 0, -74, 58, (1, 1, 1)); texto(cr, str(i + 1), 0, 92, 170 * (1 + .25 * math.exp(-u * 12)), B.LINHA); cr.restore()
    return plano(cen(regua([(1.71, "PAI", VERDE, None)] + [(769 * b / 432, "", VERDE, a) for a, b in q]), "#8A6A3E", .74), [sem_, p, n], cam=C0)


@pl(12.84, "ov_sopro:-28@12.86", "chinelo:-27@13.02", "pop:-32@13.2", clima="dentro")
def no_tenis():                                                                # ele cai dentro do proprio tenis
    h = 13.02
    a_ = [0.0]
    def den(cr): k = pop_(a_[0], 13.18) if a_[0] > T(13.18) else 0; cr.save(); cr.rectangle(-900, -1200, 1800, 1200 - 96); cr.clip(); k and cen(lambda c, a, b: V(PAI, -160, 170 - 285 * k, .52, P(be=140, bd=140, ae=-40, ad=-40, expr="surpreso", olhar=(0, -.5)), sombra=False, sem=1.0, anda=False).desenhar(c, a_[0], 1), "#241E38", 1.0)(cr, a_[0], 1); cr.restore()
    def f(cr, t, d):
        a_[0] = t; u = t - T(h); q = .08 * math.exp(-max(0, u) * 9) * math.cos(max(0, u) * 34) if u > 0 else 0
        if t < T(h): k = k01(t, 12.78, h); cen(lambda c, a, b: V(PAI, 342, 560 + 1060 * k * k, .62, SUSTO2, sombra=False, sem=1.0, expr="medo").desenhar(c, t, d), "#241E38", 1.0)(cr, t, d)
        cr.save(); cr.translate(540, 1690); cr.scale(1 + q, 1 - q); cen(lambda c, a, b: S.tenis(c, 0, 0, 1.24, frente=den if u > 0 else None), "#241E38", 1.0)(cr, t, d); cr.restore()
    return plano(cen(S.entrada, "#8A6A3E", .74), [f, poeira_pe(540, 1700, T(h), 8, 2.4)], cam=(540, 1180, 1.12))


# ==================================================================== 4. Primeiro, ele parou de alcancar o armario. Depois, a macaneta
def cane(cr, x, y, s=1.0, rot=0.0, **k): cen(lambda c, a, b: S.caneca(c, x, y, s, rot, **k), "#241E38", 1.0)(cr, 0, 1)


@pl(13.48, "ov_sopro:-29@13.66", "chinelo:-29@13.96", "ov_sopro:-29@14.08", "chinelo:-28@14.38", clima="dentro")
def pula_armario():                                                            # a caneca dele la no alto, e ele pulando
    pu = lambda t, d: 300 * sen(k01(t, 13.64, 13.96) * 3.1416) + 380 * sen(k01(t, 14.06, 14.38) * 3.1416)
    p = V(PAI, 440, 1710, .66, at((13.48, P(be=20, bd=20, expr="feliz", olhar=(0, -.9))), (13.54, dict(PREPARA, olhar=(0, -.9)), .1), (13.64, P(be=170, bd=170, ae=0, ad=0, expr="bravo", olhar=(0, -.9)), .08), (13.96, dict(PREPARA, expr="bravo", olhar=(0, -.9)), .06), (14.06, P(be=172, bd=172, ae=0, ad=0, expr="bravo", olhar=(0, -.9)), .06), (14.38, dict(PREPARA, expr="triste", olhar=(0, -.8)), .06)), pulo=pu)
    return plano(cen(S.armario_alto(), "#5E7A72", .74), [lambda cr, t, d: cane(cr, 385, 636, .72), p, riscos(440, 1720, T(13.96), .2, 7, 60, 130), poeira_pe(440, 1712, T(14.38), 6, 1.0)], cam=C0)


@pl(14.48, "passos:-32@14.52~0.3", "ov_pisca:-32@15.0", "cano_quebra:-22@15.62", clima="dentro", cortes=[(15.04, (540, 690, 2.0)), (15.56, None)])
def torre():                                                                   # cadeira, panela e livros: o dedo quase chega na alca
    b = lambda t: .022 * sen(t * 9) if t < T(15.52) else .022 * sen(T(15.52) * 9) + 1.4 * k01(t, 15.52, 15.92) ** 2
    def f(cr, t, d):
        cen(lambda c, a, e: S.banco_torre(c, 690, 1710, b(t), 6), "#5A3A34", .9)(cr, t, d); cr.save(); cr.translate(690, 1710); cr.rotate(b(t)); u = k01(t, 15.56, 15.92); e = .5 + .5 * sen(t * 11)
        L1 = alcance(PAI, .66, -190 + 26 * e, -336 - 8 * e, -1, 1); q = P(be=L1[0], ae=L1[1], bd=60, ad=30, expr="serio", olhar=(-.9, -.1), dedo=(True, False)); m = P(be=120, bd=120, ae=40, ad=40, expr="medo")
        V(PAI, 20 + 60 * u, -712 + 260 * u * u, .66, m if t > T(15.5) else q, sombra=False, anda=False, sem=1.0, idle=.2).desenhar(cr, t, d); cr.restore()
    def cn(cr, t, d): u = max(0, t - T(15.60)); cane(cr, 385 + 60 * u, 636 + 1500 * u * u, .72, 5.6 * u)
    return plano(cen(S.armario_alto(), "#5E7A72", .74), [cn, f], cam=C0)


@pl(15.88, "vaso:-27@15.92", "pop:-29@16.2", clima="dentro")
def debaixo_caneca():                                                          # a caneca cai em cima dele
    def f(cr, t, d):
        u = t - T(15.92); q = .10 * math.exp(-max(0, u) * 10) * math.cos(max(0, u) * 36) if u > 0 else 0; y = 1640 - 1500 * max(0, -u) * 6 * .16 if u < 0 else 1640
        cr.save(); cr.translate(540, y); cr.scale(1 + q, 1 - q); [rrect(cr, l * 118 - 62, -46, 124, 62, 30, PAI["sapato"], lw=10) for l in (-1, 1)]; cane(cr, 0, -14, 2.5, 0, vira=True); cr.restore()
    return plano(cen(lambda cr, t, d: (S.armario_alto(longe=True)(cr, t, d)), "#5E7A72", .74), [f, riscos(540, 1620, T(15.92), .26, 12, 260, 460, (1, 1, 1), 20), estrelas_tonto(lambda t, d: (540, 1150), T(16.0), 9, 230, 5)], cam=(540, 1290, 1.25))


@pl(16.30, "passos:-32@16.32~0.3", "ov_sopro:-28@16.6", "chinelo:-28@16.9", clima="dentro")
def pula_macaneta():                                                           # agora nem a macaneta
    pu = lambda t, d: 420 * sen(k01(t, 16.58, 16.90) * 3.1416)
    p = V(PAI, ate(90, 690, 16.24, 16.62), 1640, .40, at((16.3, P(expr="serio", olhar=(.6, -.8), corre=.6)), (16.58, P(be=170, bd=170, ae=0, ad=0, expr="bravo", olhar=(.3, -.9)), .07), (16.9, dict(PREPARA, expr="triste"), .06)), pulo=pu)
    return plano(cen(S.porta_gigante, "#5E6A5E", .74), [cen(lambda c, a, b: (S.portinhola(c), S.macaneta(c)), "#5E6A5E", .8), p, poeira_pe(690, 1645, T(16.9), 6, .9)], cam=(540, 1130, 1.0), livre=True)


@pl(16.94, "porta_abre:-28@16.98~0.3", "gato:-23@17.4", clima="dentro", cortes=[(17.32, (566, 1340, 1.62))])
def entra_gato():                                                              # pendurado na macaneta; o gato entra pela portinha e olha pra ele
    def pend(cr, t, d):
        k = k01(t, 17.24, 17.42) ** 2; x, y = 765, 612 + 252 + 20 + 640 * k; cr.save(); cr.translate(765, 632); cr.rotate(.30 * sen((t - T(16.94)) * 13) * (1 - k)); cr.translate(-765, -632)
        V(PAI, 765, y + 14, .40, P(be=170, bd=170, ae=0, ad=0, expr="medo" if t < T(17.4) else "vergonha", olhar=(0, -.7)) if t < T(17.42) else P(be=20, bd=112, ad=98, frente=(False, True), expr="vergonha", olhar=(-.8, 0)), sombra=False, anda=False, sem=1.0, pernas_x=None).desenhar(cr, t, d) if 0 else V(PAI, 765 + 40 * ek(t, 17.50, 17.58), y + 14, .40, P(be=170, bd=170, ae=0, ad=0, expr="medo", olhar=(0, -.7)) if t < T(17.42) else P(be=30, bd=30, expr="serio", olhar=(-.8, .1)) if t < T(17.50) else P(be=130, bd=130, ae=50, ad=50, expr="medo", olhar=(-.9, .1)), sombra=False, anda=False, sem=1.0, pulo=lambda t, d: 150 * sen(k01(t, 17.50, 17.74) * 3.1416)).desenhar(cr, t, d); cr.restore()
    def gatao(cr, t, d):
        k = ek(t, 17.30, 17.44); cr.save(); cr.rectangle(332, 1100, 700, 470); cr.clip(); cr.save(); cr.translate(495, 1450 + 260 * (1 - k)); cr.scale(1.25, 1.25); c = H("#F2A03D"); es = esc(c, .24)
        [(poly(cr, [(l * 98, -26), (l * 104, -128), (l * 26, -84)], c, lw=9), poly(cr, [(l * 82, -50), (l * 90, -100), (l * 46, -80)], H("#F7B7A0"), stroke=False)) for l in (-1, 1)]; ellipse(cr, 0, 0, 114, 94, c, lw=9); [linha(cr, [(q, -88), (q * .8, -52)], es, 13) for q in (-30, 0, 30)]; ellipse(cr, 0, 40, 52, 36, H("#FFE3B8"), stroke=False)
        for l in (-1, 1): circ(cr, l * 48, -10, 32, H("#E4F58A"), lw=8); ellipse(cr, l * 48 + 12, -10, 9, 22, B.LINHA, stroke=False); linha(cr, [(l * 48 - 34, -34), (l * 48 + 34, -34)], B.LINHA, 13); [linha(cr, [(l * 72, 34 + j * 9), (l * 150, 26 + j * 22)], B.LINHA, 5) for j in (-1, 1)]
        bo = ek(t, 17.47, 17.54) * (1 - ek(t, 17.74, 17.79)); poly(cr, [(-13, 18), (13, 18), (0, 32)], H("#E5745F"), lw=5); (ellipse(cr, 0, 46 + 18 * bo, 26 + 8 * bo, 6 + 26 * bo, H("#7A2436"), lw=7), ellipse(cr, 0, 56 + 26 * bo, 17, 13 * bo, H("#F08A8A"), stroke=False)) if bo > .05 else linha(cr, [(-20, 48), (20, 48)], B.LINHA, 7); cr.restore(); cr.restore()
    return plano(cen(S.porta_gigante, "#5E6A5E", .74), [gatao, cen(lambda c, a, b: (S.portinhola(c, 1.35 * ek(a, 17.28, 17.42)), S.macaneta(c)), "#5E6A5E", .8), pend], cam=C0)


# ==================================================================== 5. A minha mae pegou dois empregos. E foi subindo
def vaga(cr, x, y, l1, l2, cor, rot=0.0, s=1.0, ondas=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -130 + 8, -160 + 12, 260, 320, 6, (.2, .1, .1), stroke=False, alfa=.2); rrect(cr, -130, -160, 260, 320, 6, H("#FFFDF4"), lw=9); rrect(cr, -130, -160, 260, 76, 6, H(cor), lw=8); texto(cr, "VAGA", 0, -104, 60, (1, 1, 1)); texto(cr, l1, 0, -14, 52 if len(l1) < 8 else 42, B.LINHA); l2 and texto(cr, l2, 0, 46, 46, B.LINHA); [linha(cr, [(-90, 90 + i * 32), (90 - 50 * i, 90 + i * 32)], H("#C9CED8"), 10) for i in range(2)]; circ(cr, 0, -164, 15, H("#D93A33"), lw=6); cr.restore()


@pl(17.79, "papel_amassa:-22@18.42", "papel_amassa:-21@18.82")
def vagas():                                                                   # ela arranca duas vagas do mural, uma com cada mao
    h1, h2 = 18.40, 18.80
    def fundo(cr, t, d):
        papel(cr, "#A6D8C4", "#98CDB8", "listra", 1470); faixa(cr, 1470, "#EADCC4"); faixa(cr, 1590, "#CDBFA9"); rrect(cr, 60, 300, 960, 780, 16, H("#8A5238"), lw=11); rrect(cr, 96, 336, 888, 708, 6, H("#D9A566"), lw=8); rrect(cr, 350, 240, 380, 130, 18, H("#2F4F6F"), lw=10); texto(cr, "VAGAS", 540, 338, 104, (1, 1, 1))
        for x, y, a, b_, c, r in ((540, 560, "GARÇOM", "", "#7DBB6A", .04), (250, 900, "PINTOR", "", "#8E6BC9", -.05), (840, 900, "JARDIM", "", "#F2A03D", .06)): cr.save(); cr.translate(x, y - 164); cr.rotate(.05 * sen(t * 9 + x)); vaga(cr, 0, 164, a, b_, c, r); cr.restore()
    def v1(cr, t, d):
        x, y, r = 250 + 9 * sen(t * 11), 560, -.05 + .05 * sen(t * 11)
        if t > T(h1): x, y = mao(cr, -1); y -= 90; r = .1 * sen(t * 20)
        vaga(cr, x, y, "CAIXA", "MERCADO", "#E2553F", r)
    def v2(cr, t, d):
        x, y, r = 840 + 9 * sen(t * 11 + 2), 560, .05 + .05 * sen(t * 11 + 2)
        if t > T(h2): x, y = mao(cr, 1); y -= 90; r = .1 * sen(t * 20 + 2)
        vaga(cr, x, y, "COZINHA", "24 HORAS", "#E85F8E", r)
    L1, L2 = alcance(MAE, 1.25, -290, -1080, -1, 1), alcance(MAE, 1.25, 300, -1080, 1, 1)
    m = V(MAE, 540, 1740, 1.25, at((17.79, P(be=24, bd=24, expr="serio", olhar=(-.4, -.6))), (18.26, P(be=L1[0], ae=L1[1], bd=24, expr="serio", olhar=(-.7, -.5)), .12), (18.44, P(be=120, ae=10, bd=24, expr="serio", olhar=(.6, -.5)), .12), (18.66, P(be=118, ae=12, bd=L2[0], ad=L2[1], expr="serio", olhar=(.7, -.5)), .12), (18.84, P(be=118, ae=12, bd=118, ad=12, expr="bravo", peito=.4), .12)), idle=.2, sem=1.0)
    return plano(cen(fundo, "#6E5A4E", .8), [m, v1, v2], cam=C0)


def _uniforme(L, cor): return dict(L, camisa=H(cor))


@pl(19.03, "registro:-27@19.05", "fritura:-30@19.05~0.9", "campainha:-32@19.5~0.3")
def dois_empregos():                                                           # de dia o caixa do mercado, de noite a lanchonete
    def dia(cr, t, d):
        cen(S.mercado, "#8A6A4E", .74)(cr, t, d); q = sen(t * 15); V(_uniforme(MAE, "#E2553F"), 540, 1560, 1.20, lambda t: P(be=66 + 16 * q, ae=-80, bd=66 - 16 * q, ad=-80, frente=(True, True), expr="feliz", olhar=(.3 * q, .7)), sombra=False, sem=1.0, idle=.3).desenhar(cr, t, d); cen(lambda c, a, b: S.esteira(c, a, b, 620), "#5A3A34", .9)(cr, t, d)
    def noite(cr, t, d):
        cen(S.lanchonete(), "#1E1640", .74)(cr, t, d); q = sen(t * 13); u = (t * 1.9) % 1; V(_uniforme(MAE, "#E85F8E"), 540, 1560, 1.20, lambda t: P(be=20, bd=104, ad=-30, expr="sono" if t < T(19.4) else "surpreso", olhar=(.4, -.5), cab=4 * q), sombra=False, sem=2.0, idle=.3).desenhar(cr, t, d); x, y = mao(cr, 1); linha(cr, [(x, y), (x + 80, y - 6)], B.LINHA, 22); ellipse(cr, x + 150, y - 10, 84, 20, H("#3C3A45"), lw=8); S.lanche(cr, x + 150, y - 40 - 520 * u * (1 - u), .62, 6.283 * u); cen(S.balcao24, "#4A1A3A", .9)(cr, t, d); [S.lanche(cr, 180 + i * 700, 1190, .8) for i in range(2)]
    return plano(None, [divide(dia, noite, off=430)], cam=C0)


@pl(19.92, "ov_pisca:-28@19.98", "ov_pisca:-27@20.30", "ov_pisca:-26@20.62", clima="dentro", cortes=[(20.60, (600, 690, 1.36))])
def sobe():                                                                    # abril, maio, junho: a mae subindo na mesma regua
    q = [(19.98, 1.18, "ABRIL"), (20.30, 1.42, "MAIO"), (20.62, 1.66, "JUNHO")]; i_ = lambda t: max([i for i, z in enumerate(q) if t >= T(z[0]) - 1e-6] or [0])
    m = V(MAE, 590, 1705, degraus((19.9, 1.0), *[z[:2] for z in q]), at((19.92, P(be=30, bd=30, expr="feliz")), (19.98, P(be=60, bd=60, ae=20, ad=20, expr="surpreso"), .1), (20.62, P(be=70, bd=70, ae=40, ad=40, expr="medo", olhar=(0, .9)), .1)), sem=1.0)
    def folh(cr, t, d): i = i_(t); u = t - T(q[i][0]); cr.save(); cr.translate(800, 262); rrect(cr, -170, -120, 340, 220, 16, H("#FFFDF4"), lw=11); rrect(cr, -170, -120, 340, 70, 16, H("#E2553F"), lw=10); texto(cr, q[i][2], 0, 56, (104 if len(q[i][2]) < 5 else 84) * (1 + .16 * math.exp(-max(0, u) * 12)), B.LINHA); cr.restore()
    n = V(N, 900, 1770, .96, P(be=40, bd=40, expr="surpreso", olhar=(.6, -.9)), vira=-1); p = V(PAI, 735, 1800, .30, P(be=60, bd=60, expr="surpreso", olhar=(-.4, -.9)), vira=-1, sem=2.0)
    return plano(cen(regua([(1.71, "", ROXO, None)] + [(769 * z[1] / 432, "MÃE" if i == 2 else "", ROXO, z[0]) for i, z in enumerate(q)]), "#8A6A3E", .74), [folh, moedas(590, -60, 520, 19.9, 20.7, 12, 380, 38), m, n, p], cam=C0)


# ==================================================================== 6. Ela tinha que entrar em casa abaixada. E nao conseguia mais abracar a gente
@pl(20.99, "passos:-26@21.02~0.4", "ov_sopro:-30@21.4")
def porta_pequena():                                                           # a porta de casa bate no joelho dela
    m = V(MAE, ate(1080, 700, 20.95, 21.32), 1710, 2.05, at((20.99, P(bd=20, expr="feliz", olhar=(.5, .5))), (21.36, P(be=20, bd=112, ad=98, frente=(False, True), cab=10, expr="pensativo", olhar=(.7, .9)), .12)), vira=-1, idle=.3)
    n = V(N, 340, 1690, .86, P(be=150, ae=-20, expr="surpreso", olhar=(.5, -.9)), vira=1)
    return plano(cen(S.frente12(1), "#7A5A4E", .74), [fininho(m, .75), n], cam=(540, 960, 1.0))


@pl(21.55, "grito_abafado:-28@21.6~0.3", "boing:-24@21.98", clima="dentro")
def entala():                                                                  # por dentro: ela entra de joelho e entala na porta
    h = 21.98; u = lambda t: ease(k01(t, h, h + .13)); e = lambda t: .05 * sen(t * 40) * (1 - u(t))
    def f(cr, t, d):
        papel(cr, "#F2C46D", "#EDB653", "flor", 1560); tabuas(cr, 1560, "#B5794A"); rrect(cr, 250, 470, 580, 1100, 14, (1, 1, 1), lw=11); rrect(cr, 296, 514, 488, 1056, 4, H("#F2A35E"), lw=9); quadro(cr, 110, 700, 180, 220, "#CFE6F8", rot=.10 * (u(t) + sen(t * 30) * .3)); quadro(cr, 970, 760, 180, 220, "#FBD3DC", rot=-.12 * (u(t) + sen(t * 33) * .3))
    def m(cr, t, d):
        k = u(t); cr.save(); cr.translate(540, 1610 + 130 * k); cr.scale((1 - .16 * (1 - k)) * (1 + e(t)), (1 + .06 * (1 - k)) * (1 - e(t))); q = 1.62 + .22 * k
        fininho(V(MAE, 0, 0, q, P(be=112, bd=112, ae=50 - 20 * k, ad=50 - 20 * k, expr="tonto" if k > .5 else "bravo", olhar=(0, .4)), agacha=165, sombra=k > .5, anda=False, sem=1.0, idle=.1), .8)(cr, t, d); cr.restore()
    return plano(cen(f, "#8A6A3E", .74), [m, riscos(540, 960, T(h), .24, 14, 380, 640, (1, 1, 1), 22), poeira_pe(540, 1740, T(h), 8, 2.2)], cam=C0)


@pl(22.24, "passos:-27@22.3~0.6", "linha_puxao:-34@22.4", clima="dentro")
def corredor():                                                                # anda agachada, com a lampada na cabeca; o Nino guia
    m = V(MAE, lambda t, d: 540 + 26 * sen(t * 7), lambda t, d: 1640 + 150 * k01(t, 22.24, 23.0), lambda t, d: 1.62 + .26 * k01(t, 22.24, 23.0), lambda t: P(be=74, bd=74, ae=-104, ad=-104, expr="vergonha", olhar=(0, .8), inclina=3 * sen(t * 7), cab=12 + 3 * sen(t * 7)), agacha=165, anda=False, sem=1.0, idle=.2)
    def lamp(cr, t, d): x, y = m.cabeca(t, d)[:2]; s = m.s(t, d); lustre(cr, x + 60 * s, y - 300 * s, .30 * sen(t * 9), .95 * s)
    n = V(N, lambda t, d: 300 + 20 * sen(t * 8), lambda t, d: 1700 + 120 * k01(t, 22.24, 23.0), 1.0, P(be=40, bd=130, ad=20, expr="riso", olhar=(.5, -.5)), vira=1, fundo_z=True, cad=2.6)
    return plano(cen(S.corredor12, "#8A6A3E", .74), [lamp, fininho(m, .8), n], cam=C0)


@pl(22.96, "ov_sopro:-31@23.0", "suspiro:-29@23.3", clima="dentro")
def canela():                                                                  # o abraco agora so chega na canela
    m = V(MAE, 640, 1760, 3.4, P(be=150, bd=150), idle=.1, sombra=False, anda=False)
    n = V(N, ate(60, 268, 22.9, 23.10), 1775, 1.22, at((22.96, P(be=60, bd=80, expr="feliz", olhar=(.6, -.6))), (23.10, P(be=62, ae=-30, bd=88, ad=2, frente=(True, True), expr="calmo", curva=9, cab=7), .12), (23.46, P(be=62, ae=-30, bd=88, ad=2, frente=(True, True), expr="triste", curva=7, olhar=(.6, -.95)), .14)), vira=1, anda=False)
    p = V(PAI, ate(1120, 962, 22.9, 23.14), 1795, .62, at((22.96, P(expr="feliz")), (23.16, P(be=88, ae=2, bd=62, ad=-30, frente=(True, True), expr="triste", olhar=(-.6, -.9), curva=-7), .14)), vira=1, sem=2.0, anda=False)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [fininho(m, .5), n, p], cam=(590, 1290, 1.16))


@pl(23.76, "ov_sopro:-26@23.8", "vaso:-24@24.06", clima="dentro")
def maos_gigantes():                                                           # ela tenta: as maos enormes derrubam tudo
    h = 24.02; k = lambda t: ease(k01(t, 23.78, h))
    def ap(cr, t, d):
        for x in (150, 930): rrect(cr, x - 64, 1300, 128, 300, 8, H("#8A5238"), lw=9); rrect(cr, x - 90, 1270, 180, 40, 8, H("#A8683C"), lw=8)
        u = max(0, t - T(h)); cr.save(); cr.translate(150 + 460 * u, 1272 + 1900 * u * u - 620 * u); cr.rotate(5 * u); S70.vaso(cr, 0, 0, 1.0); cr.restore(); cr.save(); cr.translate(930 - 330 * u, 1272 + 1900 * u * u - 760 * u); cr.rotate(-4 * u); rrect(cr, -12, -170, 24, 170, 6, H("#C9A44A"), lw=7); poly(cr, [(-88, -150), (88, -150), (54, -300), (-54, -300)], H("#FFE9B0"), lw=9); cr.restore()
    def maos(cr, t, d):
        for l in (-1, 1): q = k(t); x = 540 + l * (740 - 320 * q) + l * 12 * sen(t * 26) * (t > T(h)); maozona(cr, x, 900 + 90 * q, 1.24, l * (.34 - .16 * q), MAE["pele"], MAE["camisa"], pol=.45, vira=l, unha=UNHA, leque=.03)
    n = V(N, 470, 1750, 1.05, at((23.76, P(be=60, bd=60, expr="feliz", olhar=(0, -.8))), (23.96, dict(SUSTO2, agacha=60), .10), (24.12, P(be=140, bd=140, ae=80, ad=80, agacha=80, expr="medo"), .1)), sem=3.0)
    p = V(PAI, 662, 1775, .44, at((23.76, P(be=60, bd=60, expr="feliz", olhar=(0, -.8))), (23.96, dict(SUSTO2, agacha=50), .10)), sem=2.0)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [ap, n, p, cen(maos, "#241E38", 1.0), papelada(200, 1300, T(h + .1), 12, 700, ("#4FA3E3", "#BFE0EE", "#7DBB6A"), 30, .7)], cam=(540, 1100, 1.10))


@pl(24.47, "ov_sopro:-32@24.5", "tchibum:-24@24.84", clima="dentro")
def abraca_dedo():                                                             # entao eles abracam um dedo so. e cai uma lagrima do tamanho deles
    h = 24.82
    def dedo(cr, t, d): cen(lambda c, a, b: maozona(c, 762, 790 + 8 * sen(t * 5), 2.05, .02 * sen(t * 4), MAE["pele"], MAE["camisa"], dedos=(2.15, .10, .05, .05), pol=.35, leque=(0, .02, .05, .10), unha=UNHA), "#241E38", 1.0)(cr, t, d)
    n = V(N, 342, 1775, 1.14, P(be=62, ae=-30, bd=88, ad=4, frente=(True, True), expr="calmo", curva=9, cab=7), vira=1, sem=3.0, idle=.8); p = V(PAI, 742, 1672, .56, P(be=86, ae=8, bd=60, ad=-60, frente=(True, True), expr="calmo", curva=-8), sem=2.0, idle=.8, sombra=False)
    def banco(cr, t, d): [rrect(cr, q, 1690, 26, 112, 6, H("#8A5238"), lw=9) for q in (676, 806)]; rrect(cr, 648, 1668, 212, 40, 10, H("#C98350"), lw=10)
    def lagr(cr, t, d):
        u = k01(t, 24.50, h); y = -200 + 1820 * u * u
        if t < T(h): cr.new_path(); cr.move_to(170, y - 190); cr.curve_to(270, y - 20, 260, y + 90, 170, y + 90); cr.curve_to(80, y + 90, 70, y - 20, 170, y - 190); cr.close_path(); B.fill_stroke(cr, H("#8FD0F5"), lw=11); ellipse(cr, 138, y + 6, 18, 34, (1, 1, 1), stroke=False, alfa=.8)
        else: ellipse(cr, 170, 1780, 200 * min(1, (t - T(h)) * 9), 38, H("#8FD0F5"), lw=8)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [dedo, n, banco, p, lagr, gotas(170, 1740, T(h), 12, 760, .6, "#8FD0F5", 24)], cam=(540, 1110, 1.12))


# ==================================================================== 7. No meu aniversario, ela deu os parabens la de cima. Que nem aviso de aeroporto
def _turma(ch=1.0, **k):
    """Nino, Lara e o primo de chapeuzinho atras da mesa."""
    def f(cr, t, d):
        for L, x, s, co, sm in ((LARA, 215, 1.06, "#7DBB6A", 1.0), (PRI, 870, 1.06, "#E2553F", 2.0), (N, 540, 1.34, "#4FA3E3", 3.0)):
            q = {a: (b(t, d) if callable(b) else b) for a, b in k.items()}; v = V(L, x, 1600, s, P(be=150, bd=150, expr="riso") if not q.get("pose") else q["pose"], sombra=False, sem=sm, pulo=26 * abs(sen(t * 8 + sm)) if q.get("pula", 1) else 0, olhar=q.get("olhar", (0, 0))); v.desenhar(cr, t, d)
            if ch: tx, ty = topo(v, t, d); chapeu(cr, tx, ty + 22 - (26 * abs(sen(t * 8 + sm)) if q.get("pula", 1) else 0), .92 * s, 0, co)
    return f


@pl(25.01, "festa_amb:-34@25.05~1.0", "palmas:-34@25.1~0.9", clima="dentro", cortes=[(25.72, (540, 1040, 1.45))])
def aniversario():                                                             # a festa, com o pai de chapeuzinho do lado do bolo
    p = V(PAI, 800, 1364, .30, lambda t: P(be=140 + 16 * sen(t * 12), bd=140 - 16 * sen(t * 12), expr="riso"), sombra=False, sem=2.0)
    return plano(cen(S.festa, "#4E6E8A", .74), [_turma(), cen(S.mesa_festa, "#5A3A4E", .85), cen(lambda c, a, b: S.bolo_festa(c, 540, 1364, .72, 5, 1, a), "#5A3A4E", .9), p, lambda cr, t, d: chapeu(cr, 800, 1364 - 221, .28, 0, "#F2C230"), papelada(540, 500, 0, 30, 900, dur=1.3, leque=6.28)], cam=C0)


@pl(26.14, "caminhao:-34@26.2~0.3", "ov_sopro:-24@26.3")
def tira_telhado():                                                            # la fora, ela levanta o telhado que nem tampa de caixa
    k = lambda t: ek(t, 26.2, 26.46)
    m = V(MAE, 640, 1760, 2.05, at((26.14, P(bd=60, ad=20, be=40, expr="feliz", olhar=(-.4, .8))), (26.2, P(bd=140, ad=10, be=40, expr="riso", olhar=(-.4, .8)), .26)), sombra=False, sem=1.0, idle=.2)
    def tampa(cr, t, d): cr.save(); cr.translate(540, 640 - 470 * k(t)); cr.rotate(.32 * k(t)); cr.translate(-540, -640); cr.save(); cr.rectangle(-300, 0, 1700, 652); cr.clip(); _telha(cr); cr.restore(); cr.restore()
    def corpo(cr, t, d): cr.save(); cr.rectangle(-300, 636, 1700, 1500); cr.clip(); S.frente12(0, tarde=False)(cr, t, d); cr.restore(); poly(cr, [(40, 640), (1040, 640), (980, 700), (100, 700)], H("#8A5A48"), lw=9)
    def ceu(cr, t, d): ceu_(cr, "#7FC9EE", "#E6F6F2"); nuvens(200, 3)(cr, t, d)
    def hat(cr, t, d): x, y = topo(m, t, d); chapeu(cr, x, y - 40, 1.9, .1, "#F2C230")
    return plano(cen(ceu, "#7A5A4E", .74), [fininho(m, .75), hat, cen(corpo, "#7A5A4E", .74), cen(tampa, "#7A3E2E", .9)], cam=(540, 860, 1.0))


def _telha(cr):
    cr.new_path(); cr.move_to(-60, 640); cr.line_to(120, 330); cr.line_to(960, 330); cr.line_to(1140, 640); cr.close_path(); p = cr.copy_path(); te = H("#C9603C"); B.fill_stroke(cr, te, lw=10); cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    for j in range(5):
        for i in range(17): cr.new_path(); cr.arc(-80 + i * 76 + 38 * (j % 2), 330 + j * 70, 38, 0, 3.1416); cr.set_source_rgb(*esc(te, .25)); cr.set_line_width(7); cr.stroke()
    cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke()


@pl(26.68, "vento:-22@26.72~0.8", "ov_corte:-26@27.0")
def parabens():                                                                # a cara dela no lugar do teto: as letras descem num vento so
    h = 27.0
    m = V(MAE, 540, 460 + 610 * 1.5, 1.5, P(be=96, bd=96, ae=-60, ad=-60, expr="riso", olhar=(0, .9)), so_busto=True, sombra=False, anda=False, sem=1.0)
    def letras(cr, t, d):
        for i, ch in enumerate("PARABÉNS!"):
            u = min(1, max(0, (t - T(26.72) - i * .025) / .26)); 
            if u > 0: x, y = 540 + (i - 4) * 111, 700 + 262 * ease(u) + 20 * sen(t * 9 + i); cr.save(); cr.translate(x, y); cr.rotate(.16 * sen(t * 8 + i * 1.3)); cr.scale(.3 + .7 * u, .3 + .7 * u); texto(cr, ch, 0, 50, 174, H(("#F2C230", "#F2879B", "#FFFFFF", "#8FF0D8")[i % 4]), contorno=B.LINHA, lw=30); cr.restore()
    def gente(cr, t, d):
        u = max(0, t - T(h)); 
        for L, x, sm, co in ((LARA, 240, 1.0, "#7DBB6A"), (N, 540, 3.0, "#4FA3E3"), (PRI, 840, 2.0, "#E2553F")): v = V(L, x, 1752, 1.10, P(be=30 + 90 * min(1, u * 6), bd=30 + 90 * min(1, u * 6), expr="surpreso", olhar=(0, -.9), agacha=30 * min(1, u * 6)), sombra=False, sem=sm, anda=False); v.desenhar(cr, t, d); tx, ty = topo(v, t, d); chapeu(cr, tx + 500 * u * (1 if x > 500 else -1), ty + 24 - 900 * u + 1300 * u * u, 1.0, 6 * u, co)
    def rajada(cr, t, d):
        for i in range(12): k = (t * 2.6 + i * .37) % 1; x = 60 + (i * 173) % 980; y = 560 + 900 * k; linha(cr, [(x, y), (x + 8 * sen(i), y + 130)], (1, 1, 1), 9 * (1 - k) + 1)
    return plano(cen(S.sem_telhado, "#4E6E8A", .74), [lambda cr, t, d: (cr.save(), cr.rectangle(-300, -300, 1700, 1090), cr.clip(), fininho(m, .9)(cr, t, d), chapeu(cr, 540, 460 - 205, 1.5, .08, "#F2C230"), cr.restore()), gente, rajada, letras], cam=C0)


@pl(27.55, "sopro_velas:-27@27.57", clima="dentro")
def chantili():                                                                # o vento da voz dela apagou as velas e levou os chapeus: todo mundo olhando pra cima
    f = _turma(0, pose=lambda t, d: P(be=26, bd=26, expr="serio" if t > T(27.72) else "surpreso"), pula=0, olhar=lambda t, d: (0, -.95))
    p = V(PAI, 800, 1364, .30, P(be=60, bd=60, expr="surpreso", olhar=(0, -.9)), sombra=False, sem=2.0)
    voa = lambda cr, t, d: [chapeu(cr, x0 + vx * (u := t + .10), y0 - 900 * u + 700 * u * u, .9, u * r, co) for x0, y0, vx, r, co in ((225, 960, -420, -7, "#7DBB6A"), (560, 860, 300, 6, "#4FA3E3"), (860, 960, 620, 9, "#E2553F"))]
    return plano(cen(lambda cr, t, d: S.festa(cr, t, d), "#4E6E8A", .74), [f, cen(S.mesa_festa, "#5A3A4E", .85), cen(lambda c, a, b: S.bolo_festa(c, 540, 1364, .72, 5, 0, a), "#5A3A4E", .9), p, voa, papelada(540, 560, -.05, 26, 1100, dur=1.0, leque=6.28)], cam=(540, 1060, 1.30))


@pl(28.16, "campainha:-24@28.18", "campainha:-27@28.38", cortes=[])
def aviso():                                                                   # plim plom: o alto-falante do aeroporto
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#A9B8D0", "#E9EDF2"), [linha(cr, [(q, 0), (q, 1900)], H("#C3CCDC"), 9) for q in range(-100, 1200, 200)], S.alto_falante(cr, 640, 980, 1.6, t)), "#3E465E", 1.0), [lambda cr, t, d: [(cr.save(), cr.translate(x, y), cr.rotate(r), cr.scale(*[pop_(t, a)] * 2), texto(cr, w, 0, 0, 170, (1, 1, 1), contorno=B.LINHA, lw=28), cr.restore()) for w, x, y, r, a in (("PLIM", 330, 440, -.10, 28.18), ("PLOM", 720, 600, .08, 28.36)) if t >= T(a)]], cam=C0)


@pl(28.55, "pagina:-25@28.57", "pagina:-27@28.7", "pagina:-29@28.8")
def painel_():                                                                 # o painel de voos vira: PARABENS NINO
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#5B6B8E", "#A9B8D0"), [linha(cr, [(q, 0), (q, 470)], B.LINHA, 13) for q in (220, 860)], cr.save(), cr.translate(540, 760), S.painel([("PARABÉNS", "#FFFFFF"), ("NINO", "#F2C230"), ("PORTÃO 12", "#8FF0D8")], t, .10)(cr), cr.restore(), [ellipse(cr, 80 + i * 230, 1700, 110, 130, H("#4B5575"), stroke=False) for i in range(5)], [circ(cr, 80 + i * 230, 1530, 74, H("#4B5575"), stroke=False) for i in range(5)]), "#23283A", 1.0), [], cam=C0)


@pl(29.02, "suspiro:-28@29.3", "ov_sopro:-30@29.05~0.6")
def saguao():                                                                  # e ele la, sozinho na mala que rola, com o pedaco de bolo
    X_ = lambda t: 700 - 300 * k01(t, 29.02, 29.82); tr = lambda t: 5 * abs(sen(t * 26))
    n = V(N, lambda t, d: X_(t), lambda t, d: 1660 - tr(t), 1.24, at((29.02, P(be=40, bd=60, ad=-90, expr="triste", olhar=(-.7, -.6))), (29.4, P(be=40, bd=60, ad=-90, expr="triste", olhar=(0, .5)), .16)), agacha=62, sombra=False, anda=False, sem=3.0, inclina=lambda t, d: 5 - 3 * sen(t * 9), mao_d=lambda cr, hx, hy: (ellipse(cr, hx + 10, hy - 6, 70, 15, (1, 1, 1), lw=7), poly(cr, [(hx - 40, hy - 14), (hx + 60, hy - 14), (hx + 60, hy - 74), (hx - 40, hy - 50)], H("#F2A0B4"), lw=8), linha(cr, [(hx - 34, hy - 36), (hx + 56, hy - 40)], (1, 1, 1), 9)))
    return plano(cen(S.aeroporto, "#5A6478", .74), [cen(lambda c, a, b: S.mala(c, X_(a), 1760 - tr(a) * .6, 1.15), "#6A3A24", .95), n, lambda cr, t, d: chapeu(cr, *(lambda q: (q[0], q[1] + 24))(topo(n, t, d)), 1.12, -.06 + .10 * sen(t * 13), "#4FA3E3")], cam=(560, 1130, 1.08))


# ==================================================================== 8. E o meu pai passava o dia escondido, com vergonha do tamanho
@pl(29.82, "passos:-31@29.86~1.2", "relogio_tique:-34@29.9~1.2", cortes=[(30.28, None), (30.74, None)])
def caneca_anda():                                                             # o dia passa na janela e a caneca anda sozinha pela pia
    qs = [(29.82, .08, 120, 420, "cereal"), (30.28, .50, 420, 700, "colher"), (30.74, .92, 700, 960, "cereal2")]; i_ = lambda t: max(i for i, z in enumerate(qs) if t >= T(z[0]) - 1e-6)
    def f(cr, t, d):
        i = i_(t); a, h, x0, x1, o = qs[i]; u = (t - T(a)) / .46; x = x0 + (x1 - x0) * u
        cen(lambda c, p, q: (S.cereal(c, 800, 1384, .95) if i == 0 else S.colher_(c, 180, 1330, 1.1, -1.3) if i == 1 else S.cereal(c, 240, 1384, .95)), "#5A3A34", .9)(cr, t, d); cen(lambda c, p, q: S.caneca(c, x, 1384, 1.5, 0, vira=True, pes=1, t=t), "#241E38", 1.0)(cr, t, d)
    return plano(cen(S.bancada(lambda t: qs[i_(t)][1]), "#4E6A6E", .74), [f], cam=(540, 1050, 1.18))


@pl(31.20, "ov_sopro:-30@31.22", "pop:-29@31.36", clima="dentro")
def espia():                                                                   # levanta a borda: dois olhos assustados
    k = lambda t: ek(t, 31.24, 31.42) - .55 * ek(t, 31.86, 31.98)
    def f(cr, t, d):
        y = 1384 - 330 * k(t); cr.save(); cr.rectangle(-300, y - 60, 1700, 1384 - y + 60); cr.clip(); V(PAI, 540, 1384 - 40 + 610 * 1.75 - 150, 1.75, P(expr="medo", olhar=(.8 * (1 if (t - T(31.42)) % .5 < .25 else -1), 0)), so_busto=True, sombra=False, anda=False, sem=1.0).desenhar(cr, t, d); cr.restore()
        cen(lambda c, a, b: S.caneca(c, 540, y, 3.6, .05 * sen(t * 12) * k(t), vira=True), "#241E38", 1.0)(cr, t, d)
    return plano(cen(S.bancada(lambda t: .30), "#4E6A6E", .74), [f, cen(lambda cr, t, d: (rrect(cr, -320, 1360, 1740, 90, 10, H("#F6E6C8"), lw=11), rrect(cr, -320, 1440, 1740, 600, 4, H("#4E9C8E"), lw=9)), "#4E6A6E", .74)], cam=C0)


@pl(32.10, "suspiro:-28@32.2", clima="dentro")
def vergonha():                                                                # do lado da regua da escola, tapando a cara; o Nino so olha
    n = V(N, 800, 1360 + 465 * 2.1 - 520, 2.1, at((32.1, P(expr="pensativo", olhar=(-.8, .5))), (32.5, P(expr="triste", olhar=(-.8, .5)), .16)), so_busto=True, sombra=False, anda=False, sem=3.0)
    p = V(PAI, 400, 1530, .62, at((32.1, P(be=20, bd=20, expr="vergonha", olhar=(0, .8))), (32.26, dict(MAOS_ROSTO, curva=6), .16)), sem=2.0)
    return plano(cen(lambda cr, t, d: papel(cr, "#7FB7D8", "#74ACD0", "flor", 1360), "#3E5E78", .74), [fininho(n, .7), cen(lambda cr, t, d: (rrect(cr, -320, 1356, 1740, 700, 6, H("#D9A05E"), lw=11), [linha(cr, [(-320, 1440 + j * 110), (1420, 1440 + j * 110)], H("#C08A4A"), 7) for j in range(5)], S.regua15(cr, 110, 1540, 960, 150)), "#6A4A2E", .85), p], cam=C0)


@pl(32.90, "ov_sopro:-31@32.94", "ov_sopro:-32@33.16", "ov_corte:-32@33.42", clima="dentro")
def heroi_():                                                                  # ate o boneco e maior: ele pula duas vezes pra alcancar e desiste
    al = P(be=158, bd=158, ae=8, ad=8, expr="bravo", olhar=(.5, -.8)); q = lambda t: k01(t, 32.96, 33.38)
    p = V(PAI, 330, 1540, .56, at((32.9, dict(PREPARA, expr="bravo", olhar=(.5, -.8))), (32.97, al, .05), (33.40, P(be=4, bd=4, curva=9, agacha=10, expr="triste", olhar=(0, .8)), .14)), pulo=lambda t, d: 250 * abs(sen(q(t) * 6.2832)), sem=2.0, anda=False)
    return plano(cen(S.mesa_nino, "#3E5E78", .74), [cen(lambda cr, t, d: S.heroi(cr, 700, 1540, 1.12), "#2E2A48", .95), poeira_pe(330, 1540, T(33.17), 6, .8), p, poeira_pe(330, 1540, T(33.38), 6, .8)], cam=(520, 1130, 1.12))


# ==================================================================== 9. Ate que, numa noite, eu ouvi a minha mae ligando pro chefe
@pl(33.61, "noite_grilos:-30@33.65~0.8", "vento:-33@33.62~0.8", "suspiro:-29@33.95", clima="frio")
def noite_fora():                                                              # de noite ela fica do lado de fora, abracando o joelho, com frio
    fr = lambda t: 7 * sen(t * 46) * (1 if (t - T(33.61)) % .42 < .26 else 0)
    m = V(MAE, lambda t, d: 520 + fr(t), 1735, 2.0, at((33.61, P(be=34, bd=34, ae=-92, ad=-92, frente=(True, True), expr="triste", olhar=(.6, -.6))), (34.0, P(be=34, bd=34, ae=-92, ad=-92, frente=(True, True), expr="triste", olhar=(-.3, .5), curva=4), .2)), agacha=lambda t, d: 165 + 12 * sen(t * 6), anda=False, sem=1.0, idle=.3)
    def vento_(cr, t, d):
        for i in range(9): k = (t * 1.25 + i * .137) % 1; x = -160 + 1500 * k; y = 420 + (i * 211) % 1150 + 70 * sen(k * 9 + i); cr.save(); cr.translate(x, y); cr.rotate(t * 9 + i); cr.new_path(); cr.move_to(-24, 0); cr.curve_to(-8, -20, 12, -18, 28, 0); cr.curve_to(12, 18, -8, 20, -24, 0); cr.close_path(); B.fill_stroke(cr, H(("#7DB957", "#F2A03D", "#E2653F")[i % 3]), lw=6); cr.restore()
        for i in range(5): k = (t * 1.7 + i * .23) % 1; x = -500 + 1900 * k; y = 520 + i * 230; cr.new_path(); cr.move_to(x, y); cr.curve_to(x + 120, y - 26, x + 240, y + 26, x + 360, y); cr.set_source_rgba(1, 1, 1, .42 * sen(k * 3.1416)); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    return plano(cen(lambda cr, t, d: S.rua12(cr, t, d, noite=True), "#1E1B44", .74), [cen(vento_, "#1E1B44", .8), fininho(m, .75)], cam=(540, 1050, 1.06))


@pl(34.45, "noite_grilos:-32@34.5~0.7", "porta_abre:-33@34.5~0.3", "pop:-30@34.76", clima="frio")
def acorda():                                                                  # o Nino acorda no meio da noite e senta na cama
    k = lambda t: ek(t, 34.72, 34.92)
    def quem(cr): t = tt[0]; q = k(t); cr.save(); cr.translate(-90, -116); cr.rotate(-1.18 * (1 - q)); cen(lambda c, a, b: V(N, 0, 190 * .98, .98, P(be=10, bd=10, expr="sono" if t < T(34.74) else "surpreso", olhar=(.8, -.2)), so_busto=True, sombra=False, anda=False, sem=3.0, idle=.1).desenhar(c, t, b), "#241E38", 1.0)(cr, t, 1); cr.restore()
    tt = [0.0]
    def f(cr, t, d): tt[0] = t; cen(lambda c, a, b: S.cama(c, 600, 1640, 1.12, "#E2703A", quem, t), "#2A2650", .95)(cr, t, d)
    def zz(cr, t, d):
        if t < T(34.74): [texto(cr, "Z", 330 + i * 76, 1170 - i * 96 - 40 * ((t * 1.5 + i * .3) % 1), 90 + 26 * i, (1, 1, 1), contorno=B.LINHA, lw=16) for i in range(3)]
    return plano(cen(lambda cr, t, d: S.quarto12(.10 + .55 * ek(t, 34.50, 34.86))(cr, t, d), "#232A5E", .74), [f, zz], cam=(520, 1160, 1.18))


@pl(35.28, "cochicho:-26@35.34~0.5", clima="frio")
def ouve():                                                                    # orelha colada na porta
    n = V(N, 392, 1830, 1.72, at((35.28, P(bd=40, be=30, expr="serio", olhar=(.9, 0))), (35.42, P(be=30, bd=112, ad=104, frente=(False, True), expr="surpreso", olhar=(.9, 0), curva=7, cab=8), .12)), vira=1, anda=False, sem=3.0, idle=.2)
    def f(cr, t, d): papel(cr, "#4B5C9E", "#5567AC", "bola", 1560); tabuas(cr, 1560, "#5A4A72"); rrect(cr, 690, -80, 900, 1700, 10, H("#C9D3F5"), lw=11); rrect(cr, 740, -80, 800, 1690, 6, H("#6E7FC4"), lw=10); rrect(cr, 800, 180, 600, 520, 14, esc(H("#6E7FC4"), .14), lw=8); rrect(cr, 800, 1080, 600, 420, 14, esc(H("#6E7FC4"), .14), lw=8); circ(cr, 800, 900, 44, H("#F7C948"), lw=9)
    def onda(cr, t, d):
        for i in range(3): k = ((t * 2.2 + i / 3) % 1); cr.new_path(); cr.arc(1010, 1040, 420 - 300 * (1 - k), 2.6, 3.68); cr.set_source_rgba(1, 1, 1, .9 * sen(k * 3.1416)); cr.set_line_width(17); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    return plano(cen(f, "#232A5E", .74), [fininho(n, .85), onda], cam=C0)


@pl(35.80, "ov_pisca:-30@35.86", clima="frio")
def olho_ouve():                                                               # o olho arregala: e a voz da mae
    def r(cr, t): cr.set_source_rgb(*H("#2C3A78")); cr.paint(); X._grad(cr, 60, -10, 10, 170, (.75, .92, 1), .8, 0); cr.save(); cr.translate(0, 60); cr.scale(.30, .30); cen(lambda c, a, b: silhueta(V(MAE, 0, 420, 1.0, P(be=10, bd=118, ad=112, frente=(False, True)), sombra=False, sem=1.0), "#141433")(c, t, 1), "#141433", 1.0)(cr, t, 1); cr.restore()
    return plano(olhao(N, lambda t: (.10, 0), abre=lambda t: .72 + .30 * ek(t, 35.84, 35.98), reflexo=r), [], cam=C0)


@pl(36.05, "campainha:-30@36.1~0.3", "plic:-26@36.34", clima="frio", cortes=[(36.30, (560, 1130, 1.75))])
def liga():                                                                    # o celular ficou minusculo: ela liga com um palito
    m = V(MAE, 540, 1960, 2.15, P(be=26, bd=26, alcance=.45, expr="pensativo", olhar=(0, .9)), so_busto=True, sombra=False, anda=False, sem=1.0, idle=.2)
    def f(cr, t, d):
        k = ek(t, 36.20, 36.34); cen(lambda c, a, b: S.celular(c, 520, 1130, .40, -.06, "CHEFE", "ligando...", t=t), "#241E38", .9)(cr, t, d)
        cen(lambda c, a, b: maozona(c, 300, 1330, 1.05, -2.10, MAE["pele"], MAE["camisa"], dedos=(1.0, .1, .1, .1), pol=.55, vira=-1, unha=UNHA), "#241E38", 1.0)(cr, t, d)
        x, y = 536 + 150 * (1 - k), 1226 + 80 * (1 - k); linha(cr, [(x, y), (x + 250, y + 130)], B.LINHA, 21); linha(cr, [(x, y), (x + 250, y + 130)], H("#E9C98A"), 11); cen(lambda c, a, b: maozona(c, x + 360, y + 190, 1.05, 2.02, MAE["pele"], MAE["camisa"], dedos=(.55, .1, .1, .1), pol=.45, vira=1, unha=UNHA), "#241E38", 1.0)(cr, t, d)
        if t > T(36.34): u = (t - T(36.34)) / .3; cr.new_path(); cr.arc(520, 1218, 40 + 90 * u, 0, 6.3); cr.set_source_rgba(1, 1, 1, max(0, 1 - u)); cr.set_line_width(14); cr.stroke()
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#1E2A5E", "#4E5AA0"), circ(cr, 900, 330, 90, H("#FFF3C9"), lw=6), [estrela(cr, (i * 173) % 1080, 90 + (i * 97) % 640, 9 + 5 * (i % 3), H("#C9D3F5")) for i in range(16)]), "#1E1B44", .74), [fininho(m, .8), f], cam=C0)


def touca(cr, x, y, s=1.0, rot=0.0, bal=0.0):
    """touca de dormir; (x, y) = meio da barra."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cr.new_path(); cr.move_to(-128, 0); cr.curve_to(-110, -120, -20, -190, 90, -170); cr.curve_to(180, -150, 210 + bal, -80, 200 + bal, -20); cr.curve_to(150, -70, 128, -40, 128, 0); cr.close_path(); B.fill_stroke(cr, H("#4FA3E3"), lw=9); [linha(cr, [(-60 + i * 62, -14), (-34 + i * 62, -112 - 16 * (i % 2))], (1, 1, 1), 15) for i in range(3)]; rrect(cr, -140, -22, 280, 46, 22, (1, 1, 1), lw=9); circ(cr, 200 + bal, -4, 32, (1, 1, 1), lw=9); cr.restore()


PIJC = dict(CHEFE, camisa=H("#8FB7E8"), cor2=H("#8FB7E8"))
PIJC2 = dict(PIJC, calca=H("#7AA3D8"), sapato=H("#C0432F"))


@pl(36.62, "telefone:-24@36.64~0.4", clima="frio")
def chefe_cama():                                                              # o chefe, de touca, acorda com o telefone tocando
    tt = [0.0]
    def quem(cr):
        t = tt[0]; v = V(PIJC, -150, 210, .96, at((36.62, P(be=16, bd=20, expr="sono")), (36.84, P(be=16, bd=118, ad=112, frente=(False, True), expr="surpreso", olhar=(.5, -.3)), .10)), so_busto=True, sombra=False, anda=False, sem=1.0, idle=.2); cen(lambda c, a, b: v.desenhar(c, t, b), "#241E38", 1.0)(cr, t, 1); x, y = -150, 210 - 610 * .96 - 62; touca(cr, x, y - (30 * sen(k01(t, 36.84, 36.98) * 3.14)), .92, -.05, 14 * sen(t * 12))
    def f(cr, t, d):
        tt[0] = t; cen(lambda c, a, b: S.cama(c, 520, 1640, 1.14, "#7A3E9E", quem, t), "#2A1E40", .95)(cr, t, d)
        if t < T(36.86): cr.save(); cr.translate(165, 985 + 12 * sen(t * 60)); cr.rotate(.12 * sen(t * 70)); cen(lambda c, a, b: S.celular(c, 0, 0, .24, 0, "MÃE", "ligando...", t=t), "#241E38", 1.2)(cr, t, d); cr.restore(); riscos(165, 985, T(36.62), .24, 8, 90, 150, (1, 1, 1), 12)(cr, t, d)
    return plano(cen(S.quarto_chefe, "#2A1E40", .74), [f], cam=(400, 1120, 1.48))


# ==================================================================== 10. Ela queria ganhar menos. Largou um dos empregos. E desceu um palmo
@pl(37.15, "saco_arrasta:-24@37.5~0.4", "ov_sopro:-31@37.2", clima="dentro")
def devolve():                                                                 # ela empurra o envelope gordo de volta
    ex = lambda t: 520 - 330 * ek(t, 37.50, 37.92)
    def p(t): L_ = alcance(MAE, 1.7, ex(t) + 170 - 700, 1160 - 1690, -1, 1); return P(be=L_[0], ae=L_[1], bd=14, frente=(True, False), expr="serio", olhar=(-.5, .6), cab=7 * sen((t - T(37.15)) * 14) * (1 - k01(t, 37.45, 37.6)))
    m = V(MAE, 700, 1690, 1.7, p, sombra=False, anda=False, sem=1.0, idle=.2)
    def f(cr, t, d): papel(cr, "#BFE6DC", "#AEDACF", "bola", 1100); janela(cr, 90, 260, 320, 420, "#1E2A5E", cort="#E2703A"); circ(cr, 300, 380, 36, H("#FFF3C9"), stroke=False)
    return plano(cen(f, "#4E6A6E", .74), [fininho(m, .85), cen(lambda cr, t, d: (rrect(cr, -320, 1120, 1740, 900, 6, H("#DD9A60"), lw=12), [linha(cr, [(-320, 1230 + i * 130), (1400, 1230 + i * 130)], H("#C9814A"), 7) for i in range(6)]), "#6A3E1E", .85), lambda cr, t, d: envelope(cr, ex(t), 1270, .84, "SALÁRIO", "#8E6BC9", 1.3, -.05), lambda cr, t, d: _antebraco(cr, m, t, d, MAE)], cam=C0)


def _antebraco(cr, m, t, d, L):
    """a mao que empurra passa por cima da mesa."""
    x, y = mao(cr, -1); circ(cr, x, y, 54, L["pele"], lw=9)


@pl(38.08, "boing:-26@38.14", "ov_buzz:-34@38.1~0.3")
def menos():                                                                   # MENOS?! o chefe da um pulo de pijama
    u = lambda t: max(0, t - T(38.12)); pul = lambda t, d=0: 170 * sen(min(1, u(t) / .36) * 3.1416); S_ = 1.32; Y_ = 1770
    v = V(PIJC2, 540, Y_, S_, at((38.08, P(be=10, bd=118, ad=112, frente=(False, True), expr="sono")), (38.14, P(be=126, bd=118, ad=112, ae=30, frente=(False, True), expr="surpreso"), .07)), anda=False, sem=1.0, idle=.2, pulo=pul, pernas_x=None)
    def tx(cr, t, d): k = pop_(t, 38.16) if t > T(38.16) else 0; k and (cr.save(), cr.translate(540, 430), cr.rotate(-.05), cr.scale(k, k), texto(cr, "MENOS?!", 0, 0, 196, (1, 1, 1), contorno=B.LINHA, lw=34), cr.restore())
    return plano(raios("#7A4CA8", "#8C5CBC", y=1000), [fininho(v, .9), lambda cr, t, d: touca(cr, 540, Y_ - 610 * S_ - 108 * S_ / 1.75 * 1.0 - 34 - pul(t) * 1.25, S_, .05 + .4 * sen(min(1, u(t) / .36) * 3.14), 16 * sen(t * 12)), tx, poeira_pe(540, Y_, T(38.48), 8, 1.5)], cam=C0)


@pl(38.69, "ov_sopro:-28@38.72", "encaixe:-24@38.84", clima="dentro")
def larga():                                                                   # pendura o avental da lanchonete e larga
    h = 38.84; k = lambda t: ek(t, 38.66, h)
    def f(cr, t, d):
        u = max(0, t - T(h)); y = 664 - 330 * (1 - k(t)); S.avental(cr, 540, y, 1.30, .34 * math.exp(-u * 3.2) * sen(u * 12) if u else -.10 * (1 - k(t))); yy = y - 96 - 1500 * max(0, u - .10) ** 1.4
        cen(lambda c, a, b: maozona(c, 552, yy - 60, 1.12, 0, MAE["pele"], MAE["camisa"], dedos=(.35, .35, .2, .1) if u < .06 else (1, 1, 1, 1), pol=.7, leque=.03 if u < .06 else .16, unha=UNHA), "#241E38", 1.0)(cr, t, d)
    return plano(cen(S.vestiario, "#2E1E4E", .74), [f], cam=(540, 940, 1.05))


@pl(39.45, "ov_buzz:-28@39.47~0.2", "desliga:-22@39.68")
def apaga_24h():                                                               # o letreiro 24 horas apaga atras dela
    h = 39.68; on = lambda t: t < T(39.52) or (T(39.58) < t < T(39.62)) or (T(39.65) < t < T(h))
    def f(cr, t, d):
        a = on(t); ceu_(cr, "#1B1740", "#3E3470"); [estrela(cr, (i * 173) % 1080, 60 + (i * 83) % 420, 8 + 4 * (i % 3), H("#C9D3F5")) for i in range(14)]; rrect(cr, 60, 860, 960, 760, 8, H("#C23B6B" if a else "#5E3560"), lw=11); rrect(cr, 30, 800, 1020, 90, 14, H("#F4F1EA" if a else "#8A83A6"), lw=11); S.neon(cr, 540, 700, "24 HORAS", "#FF5FA2", 1.0, a); rrect(cr, 130, 990, 520, 330, 12, H("#FFE58A" if a else "#2E2850"), lw=11); a and [S.lanche(cr, 240 + i * 150, 1300, .62) for i in range(3)]; rrect(cr, 730, 990, 220, 630, 8, H("#8FF0D8" if a else "#3A3560"), lw=11); linha(cr, [(130, 1130), (650, 1130)], B.LINHA, 7); faixa(cr, 1610, "#6C74A8"); faixa(cr, 1720, "#5C6499")
    m = V(MAE, ate(640, 330, 39.40, 40.2), 1830, 1.32, lambda t: P(be=30, bd=150, ad=20 * sen(t * 16), expr="riso", olhar=(-.5, -.2)), vira=-1, sem=1.0)
    return plano(cen(f, "#181434", .8), [fininho(m, .85)], cam=(540, 1000, 1.05))


def _familia(cr, t, d, sm, sp): pass


@pl(40.20, "ov_sopro:-27@40.26", "boing:-25@40.36", clima="dentro")
def desce():                                                                   # na regua, a mae desce um palmo
    h = 40.34; m = V(MAE, 590, 1705, degraus((40.1, 1.66), (h, 1.44)), at((40.2, P(be=30, bd=30, expr="serio", olhar=(0, .7))), (h, P(be=110, bd=110, ae=20, ad=20, expr="surpreso", olhar=(0, .7)), .08), (40.62, P(be=60, bd=60, ae=-90, ad=-90, frente=(True, True), expr="riso"), .14)), sem=1.0)
    n = V(N, 905, 1770, .96, at((40.2, P(be=40, bd=40, expr="surpreso", olhar=(-.6, -.9))), (40.5, P(be=165, bd=165, expr="riso"), .12)), vira=1, pulo=lambda t, d: 60 * abs(sen(max(0, t - T(40.5)) * 9)))
    def seta(cr, t, d): k = ek(t, 40.36, 40.56); y0, y1 = S.alt_y(2.955), S.alt_y(2.56); y = y0 + (y1 - y0) * k; k > 0 and (linha(cr, [(290, y0 + 16), (290, y)], B.LINHA, 38), linha(cr, [(290, y0 + 16), (290, y)], ROXOH, 22), poly(cr, [(236, y - 14), (344, y - 14), (290, y + 56)], ROXOH, lw=9))
    return plano(cen(regua([(2.955, "MÃE", ROXO, None)]), "#8A6A3E", .74), [seta, m, n], cam=C0)


def _palmo(lado, cor, y0, y1, extra=()):
    """close da parede: a mao aberta do Nino cabe certinho entre as duas marcas."""
    def f(cr, t, d):
        k = ek(t, _I[0] + .02, _I[0] + .16) if 0 else ease(min(1, t / .14)); q = pop_(t, _I[0]) if 0 else 1
        for y, a in ((y0, 0), (y1, 0)): linha(cr, [(-40, y), (1120, y)], H(cor), 24)
        x = 540 - lado * (1000 * (1 - k) + 40); cen(lambda c, a, b: maozona(c, x, (y0 + y1) / 2, 1.12, -lado * 1.5708, N["pele"], N["camisa"], dedos=(1.05, 1.12, 1.08, 1.10), pol=1.15, leque=(-.30, -.05, .22, .68), pol_ang=1.35, vira=lado, braco=1500), "#241E38", 1.0)(cr, t, d)
        if t > .16: u = min(1, (t - .16) / .12); X_ = 540 + lado * 400; linha(cr, [(X_, y0 + 40), (X_, y1 - 40)], B.LINHA, 13); [poly(cr, [(X_ - 30, y + e * 60), (X_ + 30, y + e * 60), (X_, y + e * 16)], B.LINHA, lw=4) for y, e in ((y0, 1), (y1, -1))]
        if t > .20: e = 1 + .25 * math.exp(-(t - .20) * 14); cr.save(); cr.translate(540, y0 - 130); cr.rotate(-.04); cr.scale(e, e); texto(cr, "1 PALMO", 0, 0, 200, (1, 1, 1), contorno=B.LINHA, lw=32); cr.restore()
    return f


@pl(40.98, "encaixe:-25@41.12", "ov_pisca:-29@41.2", clima="dentro")
def palmo_mae():                                                               # quanto e um palmo: a mao do Nino entre as duas marcas
    return plano(cen(lambda cr, t, d: papel(cr, "#F2C46D", "#EDB653", "flor", 2300), "#8A6A3E", .74), [_palmo(1, ROXO, 640, 1230)], cam=C0)


# ==================================================================== 11. E o meu pai comecou a fazer bolo pra fora. Subiu um palmo
def toque(cr, x, y, s=1.0, rot=0.0):
    """chapeu de cozinheiro; (x, y) = meio da faixa."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); [circ(cr, a, b, r, (1, 1, 1), lw=9) for a, b, r in ((-78, -120, 66), (78, -120, 66), (0, -160, 82))]; rrect(cr, -104, -110, 208, 110, 14, (1, 1, 1), lw=9); rrect(cr, -84, -150, 168, 100, 40, (1, 1, 1), stroke=False); [linha(cr, [(q, -70), (q, -20)], H("#D8DDE6"), 7) for q in (-50, 0, 50)]; cr.restore()


def _toque(a, k=1.0):
    def f(cr, t, d): x, y = topo(a, t, d); s = a.s(t, d) if callable(a.s) else a.s; toque(cr, x, y + 34 * s, 1.06 * s * k, 0)
    return f


@pl(41.483, "pop:-24@41.62", "puf_penas:-28@41.64", clima="dentro")
def sai_farinha():                                                             # ele sai do saco de farinha, de chapeu de cozinheiro
    k = lambda t: pop_(t, 41.60) if t > T(41.60) else 0
    def f(cr, t, d):
        cen(lambda c, a, b: S.farinha(c, 540, 1660, 1.42, .03 * sen(t * 30) * (t < T(41.62))), "#5A3A44", .95)(cr, t, d); q = k(t)
        if q > 0:
            v = V(PAI, 540, 1000 + 330 - 0 + 560 * (1 - q), 1.0, P(be=128, bd=128, ae=10, ad=10, expr="riso"), so_busto=True, sombra=False, anda=False, sem=1.0); cr.save(); cr.rectangle(-300, -300, 1700, 1290); cr.clip(); cen(lambda c, a, b: (v.desenhar(c, t, d), _toque(v)(c, t, d)), "#241E38", 1.0)(cr, t, d); [circ(cr, 540 + a, 1000 + 330 + 560 * (1 - q) - 610 + b, r, (1, 1, 1), stroke=False, alfa=.95) for a, b, r in ((-66, 10, 20), (70, 26, 24))]; cr.restore()
    return plano(cen(S.pia_bolo, "#8A5A66", .74), [fumaca(540, 900, T(41.60), .62, 330, "#FFFFFF", 13, 160), f, papelada(540, 985, T(41.60), 22, 1000, ("#FFFFFF", "#FFF6E6"), 30, .7)], cam=(540, 1000, 1.06))


@pl(42.12, "colher_panela:-24@42.2~0.6", clima="dentro")
def bate_massa():                                                              # bate a massa montado na colher
    def den(cr):
        t = tt[0]; a = t * 6.5; x, y = 230 * math.cos(a), -330 + 44 * sen(a); hx, hy = x * .55, -760
        for w, c in ((58, B.LINHA), (40, H("#C98350"))): linha(cr, [(x, y), (hx, hy)], c, w)
        v = V(PAI, (x + hx) / 2 + 26, (y + hy) / 2 + 250, .62, P(be=96, bd=70, ae=-20, ad=-96, frente=(True, True), expr="riso", inclina=9 * math.cos(a)), sombra=False, anda=False, sem=1.0, pernas_x=None); cen(lambda c, p, q: (v.desenhar(c, t, 1), _toque(v)(c, t, 1)), "#241E38", 1.0)(cr, t, 1)
    tt = [0.0]
    def f(cr, t, d): tt[0] = t; cen(lambda c, a, b: S.tigela(c, 540, 1640, 1.18, "#F2879B", den, t, t * 6.5), "#241E38", 1.0)(cr, t, d)
    def pingo(cr, t, d): [circ(cr, 540 + 330 * sen(i * 2.1) * (1 + k), 1240 - 520 * k + 760 * k * k, 17 + 6 * (i % 3), H("#FFE3A8"), lw=7) for i in range(6) for k in [(t * 1.7 + i * .19) % 1]]
    return plano(cen(S.pia_bolo, "#8A5A66", .74), [f, pingo], cam=C0)


@pl(42.86, "ov_fosforo:-28@42.88", clima="dentro")
def sai_forno():                                                               # o bolo sai do forno
    return plano(cen(S.forno(lambda t: ek(t, 42.84, 42.98)), "#5A3A44", .8), [lambda cr, t, d: cen(lambda c, a, b: S.bolo_festa(c, 540, 1470 + 30 * ek(t, 42.92, 43.06), 1.05 + .12 * ek(t, 42.92, 43.06), 0), "#241E38", .95)(cr, t, d), vapor(540, 1140, T(42.94), 3, 150, 330)], cam=(540, 1130, 1.10))


@pl(43.16, "registro:-24@43.62", "campainha:-32@43.2~0.3", cortes=[(43.60, (560, 930, 1.42))])
def vende():                                                                   # a janela virou lojinha: o bolo vai, o dinheiro vem
    h = 43.60; v = V(PAI, 400, 1196, .66, at((43.16, P(be=150, bd=60, ad=30, expr="riso")), (43.5, P(be=60, bd=92, ad=8, expr="riso", olhar=(.7, 0)), .14), (43.86, P(be=150, bd=110, ad=20, expr="riso"), .10)), sombra=False, sem=1.0)
    def troca_(cr, t, d):
        hx, hy = mao(cr, 1); k = ek(t, 43.30, 43.52); g = ek(t, 43.62, 43.78); xb = 600 + 330 * g; braco_entra(cr, 1300, 1260, 860 - 130 * k + 210 * g, 1090 + 70 * g, ZE["camisa"], ZE["pele"], 120, .5); S.nota_(cr, (800 - 130 * k) * (1 - g) + (hx + 40) * g, 1070 * (1 - g) + (hy - 34) * g, 1.25 - .35 * g, -.15 - .2 * g); cen(lambda c, a, b: S.bolo_festa(c, xb, 1196, .42, 0), "#241E38", 1.0)(cr, t, d)
    cl = [V(CD, 150, 1960, 1.12, P(be=20, bd=20), costas=True, sem=4.0), V(PR, 930, 1990, 1.16, P(be=20, bd=20), costas=True, sem=5.0)]
    return plano(cen(S.janela_bolo, "#7A5A3E", .74), [v, _toque(v), troca_, *cl], cam=C0)


@pl(44.08, "ov_pisca:-26@44.14", "ov_pisca:-25@44.34", clima="dentro")
def pai_sobe():                                                                # na regua, o pai sobe um palmo
    p = V(PAI, 560, 1705, degraus((44.0, .38), (44.14, .52), (44.34, .66)), at((44.08, P(be=20, bd=20, expr="feliz")), (44.14, P(be=60, bd=60, expr="surpreso", olhar=(0, .8)), .08), (44.40, P(be=165, bd=165, expr="riso"), .12)), sem=1.0)
    n = V(N, 800, 1770, .96, at((44.08, P(be=30, bd=30, expr="feliz", olhar=(-.6, .2))), (44.40, P(be=165, bd=165, expr="riso"), .12)), vira=1, pulo=lambda t, d: 50 * abs(sen(max(0, t - T(44.4)) * 9)))
    def seta(cr, t, d): k = ek(t, 44.12, 44.40); y0, y1 = S.alt_y(.68), S.alt_y(1.16); y = y0 + (y1 - y0) * k; k > 0 and (linha(cr, [(290, y0 - 16), (290, y)], B.LINHA, 38), linha(cr, [(290, y0 - 16), (290, y)], VERDEH, 22), poly(cr, [(236, y + 14), (344, y + 14), (290, y - 56)], VERDEH, lw=9))
    return plano(cen(regua([(.68, "PAI", VERDE, None)]), "#8A6A3E", .74), [seta, p, _toque(p), n], cam=(560, 1270, 1.42))


@pl(44.72, "encaixe:-25@44.86", "ov_pisca:-29@44.92", clima="dentro")
def palmo_pai():                                                               # um palmo tambem
    return plano(cen(lambda cr, t, d: papel(cr, "#F2C46D", "#EDB653", "flor", 2300), "#8A6A3E", .74), [_palmo(-1, VERDE, 700, 1290)], cam=C0)


# ==================================================================== 12. Ninguem na rua entendia. La em casa todo mundo tava ganhando menos
def duvida(cr, x, y, t, a, s=1.0):
    k = pop_(t, a) if t > T(a) else 0; k and (cr.save(), cr.translate(x, y), cr.rotate(.10 * sen(t * 7 + x)), cr.scale(k * s, k * s), texto(cr, "?", 0, 60, 210, H("#F2C230"), contorno=B.LINHA, lw=30), cr.restore())


@pl(45.233, "vizinhos_oh:-26@45.3~0.6", "ov_pisca:-29@45.42")
def muro():                                                                    # os vizinhos coçam a cabeca olhando a casa 12
    co = lambda t: P(be=14, bd=126, ad=88 + 16 * sen(t * 17), frente=(False, True), expr="pensativo", olhar=(.1, -.7), cab=6)
    a = V(ZE, 210, 1770, 1.16, co, sem=1.0); b = V(CD, 540, 1790, 1.16, lambda t: P(be=110, bd=110, ae=-120, ad=-120, frente=(True, True), expr="surpreso", olhar=(0, -.3)), sem=2.0); c = V(J, 870, 1770, 1.16, co, vira=-1, sem=3.0)
    return plano(cen(S.muro_viz, "#6A6A7E", .74), [a, b, c, lambda cr, t, d: (duvida(cr, 230, 760, t, 45.40), duvida(cr, 560, 690, t, 45.56), duvida(cr, 850, 760, t, 45.72))], cam=C0)


@pl(46.02, "ov_sopro:-28@46.05", "pombo:-32@46.3~0.4")
def rico_espia():                                                              # ate o vizinho rico, gigante, abaixa pra tentar entender
    q = 2.35; y = lambda t, d: 1960 + 610 * q - 1290 + 520 * (1 - ek(t, 46.0, 46.22))
    def meio(cr, t, d): fininho(V(RICO, 480, y, q, lambda t: P(be=14, bd=124, ad=90 + 14 * sen(t * 17), frente=(False, True), expr="pensativo", olhar=(.2, .9), cab=7), sombra=False, anda=False, sem=1.0, idle=.2), .7)(cr, t, d); cartola(cr, 480 + 40, y(t, d) - 610 * q - 104 * q, 2.0, .10)
    return plano(cen(lambda cr, t, d: S.rua12(cr, t, d, meio=lambda c, a, b: cen(meio, "#241E38", 1.0)(c, a, b)), "#5E5372", .72), [S.fios(), lambda cr, t, d: duvida(cr, 850, 420, t, 46.30, 1.25)], cam=(540, 860, 1.10))


def cartola(cr, x, y, s=1.0, rot=0.0): cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -84, -170, 168, 176, 16, H("#2E2A48"), lw=9); rrect(cr, -84, -46, 168, 34, 4, H("#C0432F"), lw=7); rrect(cr, -134, -14, 268, 30, 14, H("#2E2A48"), lw=9); cr.restore()


RICO = dict(VD, camisa=H("#6E3E8E"), cor2=H("#6E3E8E"))


@pl(46.82, "registro:-32@46.86~0.2", "plic:-20@47.20", clima="dentro")
def cofrinho():                                                                # sacode o porquinho: cai uma moeda so
    h = 47.20; r = lambda t: .30 * sen(t * 34) * (t < T(47.08))
    def pn(t): return P(be=150, bd=150, ae=16, ad=16, expr="serio" if t < T(h) else "riso", olhar=(0, -.8) if t < T(h) else (.2, .7))
    n = V(N, 560, 1770, 1.26, pn, sem=3.0, idle=.2); m = V(MAE, 178, 1700, 1.30, at((46.82, P(be=20, bd=20, expr="feliz", olhar=(.7, .1))), (47.26, P(be=30, bd=112, ad=98, frente=(False, True), expr="riso", olhar=(.6, .6)), .12)), sem=1.0); p = V(PAI, 890, 1720, .72, at((46.82, P(be=20, bd=20, expr="feliz", olhar=(-.7, -.2))), (47.26, P(be=70, bd=70, ae=-110, ad=-110, frente=(True, True), expr="riso", olhar=(-.6, .3)), .12)), sem=2.0)
    def por(cr, t, d): cen(lambda c, a, b: S.porquinho(c, 560, 900 + 26 * abs(sen(t * 34)) * (t < T(47.08)), .80, 3.1416 + r(t)), "#241E38", 1.0)(cr, t, d)
    def mo(cr, t, d): u = t - T(47.10); u > 0 and S.moeda(cr, 600 + 180 * u, min(1745, 960 + 2600 * u * u) if u < .55 else 1745, 46, u * 14 if u < .5 else 1.2)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [m, p, n, por, mo], cam=C0)


@pl(47.55, "ov_corte:-26@47.72", "ov_corte:-26@47.86", "risadinha:-30@48.0~0.4", clima="dentro", cortes=[(47.98, (540, 1020, 1.0))])
def um_ovo():                                                                  # um ovo dividido em tres, e todo mundo rindo
    def prato(cr, t, d):
        s = 1.9; cr.save(); cr.translate(540, 1000); cr.scale(s, s); ellipse(cr, 0, 40, 300, 190, (1, 1, 1), lw=8); ellipse(cr, 0, 34, 240, 146, H("#EEF1F6"), lw=5); u = ek(t, 47.84, 47.98); so = t < T(47.84)
        def fatia(a, b, R, ky, cor, lw):
            cr.new_path(); so or cr.move_to(0, 0)
            for j in range(31): q = a + (b - a) * j / 30; r = R * (1 + (.07 * sen(q * 5 + .6) if R > 100 else 0)); cr.line_to(r * math.cos(q), r * ky * sen(q))
            cr.close_path(); B.fill_stroke(cr, cor, lw=lw)
        for a in ((-1.57,) if so else (-1.57, .52, 2.62)):
            w = 6.2832 if so else 2.0944; cr.save(); cr.translate(30 * u * math.cos(a + 1.05), 28 + 22 * u * sen(a + 1.05)); fatia(a, a + w, 164, .62, (1, 1, 1), 6); fatia(a, a + w, 72, .66, H("#FFC23E"), 5); cr.restore()
        if so: ellipse(cr, -24, 8, 16, 9, (1, 1, 1), stroke=False, alfa=.8)
        cr.restore()
        k = (t - T(47.62)) / .34
        if 0 < k < 1: x = 540 + 260 * sen(k * 9); y = 900 + 260 * k; cr.save(); cr.translate(x, y); cr.rotate(.6 + .5 * sen(k * 9)); rrect(cr, -26, -560, 52, 430, 14, H("#D8DDE6"), lw=9); rrect(cr, -30, -820, 60, 280, 20, H("#C0432F"), lw=9); cr.restore()
    def mesa_(cr, t, d):
        S.janta12(cr, t, d)
    m = V(MAE, 205, 1690, 1.16, at((47.98, P(be=70, ae=50, bd=30, ad=-70, expr="riso", olhar=(.6, .3)))), sem=1.0, sombra=False); n = V(N, 545, 1660, 1.16, P(be=30, bd=30, ae=-60, ad=-60, expr="riso"), sem=3.0, sombra=False); p = V(PAI, 885, 1580, .98, P(bd=70, ad=50, be=30, ae=-70, expr="riso", olhar=(-.6, .3)), sem=2.0, sombra=False)
    def tudo(cr, t, d):
        if t < T(47.98): cen(lambda c, a, b: (ceu_(c, "#DD9A60", "#DD9A60"), [linha(c, [(-320, 100 + i * 210), (1400, 100 + i * 210)], H("#C9814A"), 8) for i in range(10)]), "#6A3E1E", .8)(cr, t, d); cen(prato, "#241E38", 1.0)(cr, t, d)
        else:
            cen(mesa_, "#6A4A2E", .74)(cr, t, d); [v.desenhar(cr, t, d) for v in (m, n, p)]; cen(lambda c, a, b: S.mesa12(c, 1400), "#4A2A1E", .9)(cr, t, d)
            for x in (300, 540, 780): ellipse(cr, x, 1392, 86, 22, (1, 1, 1), lw=8); cr.new_path(); cr.move_to(x, 1384); cr.save(); cr.translate(x, 1386); cr.scale(50, 15); cr.arc(0, 0, 1, .4, 2.6); cr.restore(); cr.close_path(); B.fill_stroke(cr, H("#FFC23E"), lw=6)
    return plano(None, [tudo], cam=C0)


@pl(48.33, "apito_triste:-28@48.36~0.8", "risadas_criancas:-31@48.4~0.8", cortes=[(48.80, (770, 1150, 1.36))])
def escorrega():                                                               # o grafico do dinheiro cai e vira escorregador
    def f(cr, t, d):
        linha(cr, [*S.GRAF], B.LINHA, 58); linha(cr, [*S.GRAF], H("#E2553F"), 36); a, b = S.GRAF[-2], S.GRAF[-1]; poly(cr, [(980, 1392), (1064, 1470), (1000, 1520)], H("#E2553F"), lw=10)
        for L, s, dt, sm in ((PAI, .50, .30, 2.0), (N, .62, .16, 3.0), (MAE, .62, 0.0, 1.0)):
            u = (t - T(48.30)) * .74 + dt; x, y, an = S.ponto_graf(u); cr.save(); cr.translate(x, y - 24); cr.rotate(an * .55); V(L, 0, 0, s, P(be=158, bd=158, expr="riso"), agacha=70, sombra=False, anda=False, sem=sm, idle=.3).desenhar(cr, t, d); cr.restore()
    return plano(cen(S.grafico, "#4A5A6E", .8), [f], cam=C0, livre=True)


# ==================================================================== 13. Mas, pela primeira vez, os dois tinham o mesmo tamanho
@pl(49.253, "ov_pisca:-27@49.5", "ov_pisca:-26@49.74", "ov_pisca:-25@49.98", clima="dentro")
def igualam():                                                                 # as duas marcas se encontram: ela desce, ele sobe
    qm, qp = [(49.2, 1.42), (49.50, 1.28), (49.74, 1.14), (49.98, 1.0)], [(49.2, .66), (49.50, .78), (49.74, .89), (49.98, 1.0)]
    sm, sp = degraus(*qm), degraus(*qp); m = V(MAE, 860, 1720, sm, lambda t: P(be=26, bd=26, expr="surpreso" if t < T(49.98) else "riso", olhar=(-.7, .3 - .3 * k01(t, 49.5, 50))), sem=1.0); p = V(PAI, 590, 1720, sp, lambda t: P(be=26, bd=26, expr="surpreso" if t < T(49.98) else "riso", olhar=(.7, -.5 + .5 * k01(t, 49.5, 50))), sem=2.0)
    def marcas(cr, t, d):
        for s, tx, co in ((sm, "MÃE", ROXO), (sp, "PAI", VERDE)):
            y = S.alt_y(769 * s(t, d) / 432 * (1 if tx == "PAI" else 1.0)); linha(cr, [(160, y), (430, y)], H(co), 18); w = 170; dy = (-37 if tx == "MÃE" else 37) * k01(t, 49.98, 50.0); rrect(cr, 24 - 20, y - 36 + dy, w, 72, 14, H(co), lw=8); texto(cr, tx, 24 - 20 + w / 2, y + 20 + dy, 58, (1, 1, 1))
    return plano(cen(regua(), "#8A6A3E", .74), [marcas, p, m, pisca([(735, 420), (735, 560)], T(50.0), .3, 40)], cam=(520, 1050, 1.0))


@pl(50.17, "ov_sopro:-30@50.2", "brilho:-26@50.52~0.6", clima="dentro")
def olho_no_olho():                                                            # os olhos dos dois chegam na mesma altura
    k = lambda t: ek(t, 50.22, 50.52)
    def lado(L, s, x, vi, dy, co): 
        v = V(L, x, lambda t, d: 900 + 610 * s + dy * (1 - k(t)), s, lambda t: P(expr="surpreso" if t < T(50.55) else "feliz" if t < T(50.80) else "riso", olhar=(.9 * vi, -dy / 420 * (1 - k(t))), cab=vi * 7 * ek(t, 50.78, 50.90)), so_busto=True, sombra=False, anda=False, sem=1.5 + vi, idle=.2, pulo=lambda t, d: 26 * abs(sen(max(0, t - T(50.80)) * 12)))
        return lambda cr, t, d: (cen(lambda c, a, b: papel(c, *co, "bola", 2300), "#6E4E7A", .8)(cr, t, d), fininho(v, .8)(cr, t, d))
    a, b = lado(PAI, 2.0, 540, 1, 330, ("#A9D8B4", "#9ACBA6")), lado(MAE, 2.0, 540, -1, -330, ("#C9B8E8", "#BBA7E0"))
    def nivel_(cr, t, d): q = k01(t, 50.52, 50.66); q > 0 and ([linha(cr, [(540 - 520 * q + i * 74, 880), (540 - 520 * q + i * 74 + 40, 880)], (1, 1, 1), 13) for i in range(int(1 + 14 * q))])
    return plano(None, [divide(a, b, vertical=True, off=0), nivel_, pisca([(540, 640), (540, 1120)], T(50.6), .4, 44)], cam=C0)


@pl(51.20, "ov_sopro:-31@51.24", "plic:-27@51.5", "plim:-22@52.33" if 0 else "letra_plin:-22@52.33", clima="dentro", cortes=[(52.0, (540, 760, 1.55))])
def nivel():                                                                   # nivel de pedreiro na cabeca dos dois: a bolha para no meio
    s = 1.42; Y = 1810; top_ = Y - 610 * s - 104 * s
    f = V(PAI, 372, Y, s, P(be=8, bd=8, expr="serio", olhar=(-.55, -.7)), sem=2.0, idle=.1); m = V(MAE, 708, Y, s, P(be=8, bd=8, expr="serio", olhar=(.55, -.7)), sem=1.0, idle=.1)
    bo = lambda t: 118 * math.exp(-max(0, t - T(51.45)) * 3.0) * math.cos(max(0, t - T(51.45)) * 11)
    n = V(N, 540, top_ + 250, .98, lambda t: P(be=70, bd=70, ae=-60, ad=-60, frente=(True, True), expr="serio" if t < T(52.33) else "riso", olhar=(0, .9)), so_busto=True, sombra=False, anda=False, sem=3.0, idle=.2)
    def tab(cr, t, d):
        cr.save(); cr.translate(540, top_ - 6); cr.rotate(bo(t) / 118 * .035); rrect(cr, -470, -92, 940, 96, 14, H("#F2C230"), lw=11); [rrect(cr, q - 34, -72, 68, 56, 10, H("#D9A21E"), lw=7) for q in (-370, 370)]; rrect(cr, -190, -80, 380, 70, 34, H("#C9F06A"), lw=10); [linha(cr, [(q, -78), (q, -12)], B.LINHA, 8) for q in (-56, 56)]; ellipse(cr, max(-130, min(130, bo(t))), -46, 46, 25, H("#F4FFD0"), lw=7); cr.restore()
        if t > T(52.33): u = t - T(52.33); cr.new_path(); cr.save(); cr.translate(540, top_ - 50); cr.scale(1, .6); cr.arc(0, 0, 90 + 500 * u, 0, 6.3); cr.restore(); cr.set_source_rgba(1, 1, 1, max(0, 1 - u * 5)); cr.set_line_width(16); cr.stroke()
    return plano(cen(lambda cr, t, d: papel(cr, "#F7B48A", "#F2A373", "listra", 2300), "#8A5A3E", .74), [n, f, m, cen(tab, "#241E38", 1.0), pisca([(300, 470), (780, 470), (540, 1010)], T(52.33), .3, 40)], cam=(540, 1000, 1.08))


@pl(52.53, "risco_caneta:-24@52.55~0.4", "letra_plin:-26@52.96", clima="dentro")
def um_risco():                                                                # o Nino risca uma marca so: MAE = PAI
    ps = ((52.55, "MÃE", 268, ROXO), (52.70, "=", 556, "#3A2E55"), (52.82, "PAI", 812, VERDE))
    def f(cr, t, d):
        k = k01(t, 52.53, 52.96); linha(cr, [(-60, 1010), (-60 + 1200 * k, 1010)], B.LINHA, 34); linha(cr, [(-60, 1010), (-60 + 1200 * k, 1010)], H("#F2703A"), 18)
        for a, w, x, co in ps:
            if t >= T(a): e = pop_(t, a); cr.save(); cr.translate(x, 860); cr.scale(e, e); texto(cr, w, 0, 0, 205, H(co), contorno=(1, 1, 1), lw=32); cr.restore()
        if k < 1: escreve(cr, -60 + 1200 * k, 1010)
    return plano(cen(lambda cr, t, d: papel(cr, "#F2C46D", "#EDB653", "flor", 2300), "#8A6A3E", .74), [f, estouro(540, 860, T(52.96), .5, 420)], cam=C0)


# ==================================================================== 14. E cabiam os dois no sofa. Comigo no meio
SX, SY, SS = 185, 1650, .93                                                     # o sofa de sempre
def sala_s(cr, t, d): S.sala12(cr, t, d, sofa=False)


def sofa_(ass=lambda t: (0, 0, 0)): return lambda cr, t, d: cen(lambda c, a, b: S.sofa12(c, SX, SY, SS, "#4E8FC9", 0, ass(t)), "#241E50", .9)(cr, t, d)


@pl(53.213, "passos:-28@53.3~0.5", "ov_sopro:-28@53.95", clima="dentro")
def correm():                                                                  # eles olham o sofa e correm pra ele
    g = lambda t: k01(t, 53.95, 54.30); pu = lambda t, d: 330 * sen(g(t) * 3.1416 * .92)
    m = V(MAE, lambda t, d: 215 + 165 * ek(t, 53.85, 54.28), 1745, 1.02, at((53.213, P(be=20, bd=20, expr="surpreso", olhar=(.8, .3))), (53.55, P(be=30, bd=30, expr="riso", olhar=(.8, 0)), .12), (53.84, dict(PREPARA, expr="riso"), .1), (53.98, P(be=150, bd=150, expr="riso"), .08)), vira=1, anda=False, pulo=pu, sem=1.0)
    p = V(PAI, lambda t, d: 865 - 165 * ek(t, 53.85, 54.28), 1745, 1.02, at((53.213, P(be=20, bd=20, expr="surpreso", olhar=(-.8, .3))), (53.65, P(be=30, bd=30, expr="riso", olhar=(-.8, 0)), .12), (53.84, dict(PREPARA, expr="riso"), .1), (53.98, P(be=150, bd=150, expr="riso"), .08)), vira=1, anda=False, pulo=pu, sem=2.0)
    return plano(cen(sala_s, "#8A5A3E", .74), [sofa_(), m, p], cam=(540, 1180, 1.12))


def _sentado(L, x, s, pose, sm, y=1705, ag=74, **k): return V(L, x, y, s, pose, agacha=ag, sombra=False, anda=False, sem=sm, **k)


@pl(54.30, "chinelo:-21@54.32", "boing:-26@54.36", clima="dentro")
def cabem():                                                                   # pof: os dois cabem no sofa
    h = 54.32; am = lambda t, d: .30 * math.exp(-max(0, t - T(h)) * 8) * math.cos(max(0, t - T(h)) * 26)
    m = _sentado(MAE, 372, 1.0, at((54.30, P(be=110, bd=60, expr="surpreso")), (54.55, P(be=70, bd=40, ae=40, expr="riso", olhar=(.7, 0)), .14)), 1.0, amassa=am, vira=1); p = _sentado(PAI, 708, 1.0, at((54.30, P(be=60, bd=110, expr="surpreso")), (54.55, P(be=40, bd=70, ad=40, expr="riso", olhar=(-.7, 0)), .14)), 2.0, amassa=am, vira=1)
    return plano(cen(sala_s, "#8A5A3E", .74), [sofa_(lambda t: (26 + 30 * am(t, 1), 0, 26 + 30 * am(t, 1))), m, p, poeira_pe(300, 1640, T(h), 7, 2.0), poeira_pe(780, 1640, T(h), 7, 2.0), papelada(540, 1300, T(h), 14, 760, ("#FFFFFF", "#CFE6F8"), 18, .8)], cam=(540, 1230, 1.30))


@pl(55.08, "ov_sopro:-28@55.1", "boing:-23@55.42", clima="dentro")
def no_meio():                                                                 # o Nino cai bem no meio
    h = 55.40; am = lambda t, d: .28 * math.exp(-max(0, t - T(h)) * 8) * math.cos(max(0, t - T(h)) * 26) * (t > T(h)); q = lambda t, d: 60 * sen(k01(t, h, h + .26) * 3.1416)
    m = _sentado(MAE, 330, 1.0, at((55.08, P(be=20, bd=20, expr="surpreso", olhar=(.5, -.9))), (55.42, P(be=60, bd=60, expr="riso", olhar=(.7, .2)), .1)), 1.0, vira=1, pulo=q); p = _sentado(PAI, 750, 1.0, at((55.08, P(be=20, bd=20, expr="surpreso", olhar=(-.5, -.9))), (55.42, P(be=60, bd=60, expr="riso", olhar=(-.7, .2)), .1)), 2.0, vira=1, pulo=q)
    n = V(N, 540, lambda t, d: 1690 - 1250 * (1 - k01(t, 55.06, h) ** 1.7), 1.04, P(be=150, bd=150, expr="riso"), agacha=60, sombra=False, anda=False, sem=3.0, amassa=am)
    return plano(cen(sala_s, "#8A5A3E", .74), [sofa_(lambda t: (24, 40 * (t > T(h)), 24)), m, p, n, riscos(540, 1500, T(h), .22, 12, 260, 460, (1, 1, 1), 18)], cam=(540, 1190, 1.16))


@pl(55.62, "coracao:-24@55.66", "violao_acorde:-26@55.64~0.5", clima="dentro")
def abraco3():                                                                 # abraco de tres, do mesmo tamanho
    m = _sentado(MAE, 352, 1.0, P(be=20, bd=78, ad=20, frente=(False, True), expr="calmo", curva=6, cab=9), 1.0, vira=1, idle=.8); p = _sentado(PAI, 728, 1.0, P(be=78, ae=20, bd=20, frente=(True, False), expr="calmo", curva=-6, cab=-9), 2.0, vira=1, idle=.8); n = V(N, 540, 1695, 1.04, P(be=30, bd=30, expr="riso"), agacha=60, sombra=False, anda=False, sem=3.0, idle=.6)
    def cor_(cr, t, d):
        for i in range(5): k = (t * 1.6 + i * .21) % 1; x = 540 + (i - 2) * 190 + 26 * sen(k * 7 + i); y = 980 - 420 * k; cr.save(); cr.translate(x, y); cr.scale(.5 + .5 * k, .5 + .5 * k); cr.new_path(); cr.move_to(0, 44); cr.curve_to(-88, -14, -52, -84, 0, -36); cr.curve_to(52, -84, 88, -14, 0, 44); cr.close_path(); B.fill_stroke(cr, H("#F2607A"), lw=9); cr.restore()
    return plano(cen(sala_s, "#8A5A3E", .74), [sofa_(lambda t: (24, 40, 24)), m, p, n, cor_], cam=(540, 1190, 1.62))


# ==================================================================== 15. Na sua casa, quem ia bater no teto?
@pl(56.023, "ov_sopro:-31@56.06", clima="dentro", cortes=[(56.52, (540, 1010, 1.34))])
def pergunta():                                                                # o Nino vira pra camera e pergunta
    m = _sentado(MAE, 190, 1.0, P(be=20, bd=40, expr="feliz", olhar=(.5, 0)), 1.0, vira=1); p = _sentado(PAI, 890, 1.0, P(be=40, bd=20, expr="feliz", olhar=(-.5, 0)), 2.0, vira=1)
    n = V(N, 540, 1900, 1.62, at((56.02, P(be=20, bd=20, expr="feliz")), (56.2, P(be=20, bd=78, ad=70, frente=(False, True), dedo=(False, True), expr="feliz"), .14), (56.62, P(be=70, ae=-60, bd=70, ad=-60, frente=(True, True), expr="feliz", cab=5), .14)), fala=True, sem=3.0, idle=.4, sombra=False)
    return plano(cen(sala_s, "#8A5A3E", .74), [lambda cr, t, d: cen(lambda c, a, b: S.sofa12(c, 66, 1650, 1.25, "#4E8FC9", 0, (24, 0, 24)), "#241E50", .9)(cr, t, d), m, p, fininho(n, .9)], cam=(540, 1060, 1.04))


@pl(56.98, "impacto:-26@57.06", "impacto:-24@57.36", "impacto:-24@57.62", "impacto:-22@57.86", "vizinhos_oh:-32@57.9~0.4")
def quem_bate():                                                               # um predio cortado: em cada casa uma pessoa bate no teto
    ca = ((PAI, 57.06, .625, 1.0), (VO, 57.36, .625, 2.0), (LARA, 57.62, .775, 3.0), (BEBE, 57.86, .775, 4.0))
    def quem(cr, i, x0, y0, w, h, t):
        L, a, s1, sm = ca[i]; u = t - T(a - .16); s0 = .36 if L["adulto"] else .42; s = s0 if u < 0 else s0 + (s1 - s0) * ease(min(1, u / .16)); fl = y0 + 470; b = t >= T(a); alt = (724 if L["adulto"] else 596) * s; esm = min(1, 430 / alt) if alt else 1
        cen(lambda c, p, q: V(L, x0 + w * .46, fl, s, P(be=20, bd=20, expr="feliz") if u < 0 else (P(be=60, bd=60, expr="surpreso", olhar=(0, -.8)) if not b else P(be=112, bd=112, ae=84, ad=84, cab=9, expr="tonto")), sombra=False, anda=False, sem=sm, idle=.3, amassa=.10 * math.exp(-max(0, t - T(a)) * 7) if b else 0).desenhar(c, t, 1), "#241E38", .9)(cr, t, 1)
        if b: e = t - T(a); [linha(cr, [(x0 + w * .46, y0 + 6), (x0 + w * .46 + q * 60, y0 + 26 + 14 * abs(q)), (x0 + w * .46 + q * 130, y0 + 14)], B.LINHA, 7) for q in (-1, 1)]; [rrect(cr, x0 + w * .46 + q * 90 + 60 * q * e, y0 + 20 + 1500 * e * e, 22, 16, 3, (1, 1, 1), lw=5) for q in (-1.4, -.6, .7, 1.5)]
    def ex(cr, t, d):
        for i, (L, a, s1, sm) in enumerate(ca):
            if t >= T(a): k = pop_(t, a); x, y = 90 + 462 * (i % 2) + 366, 356 + 544 * (i // 2) + 130; cr.save(); cr.translate(x, y); cr.scale(k, k); cr.rotate(.08); texto(cr, "!", 0, 50, 170, H("#F2C230"), contorno=B.LINHA, lw=26); cr.restore()
    return plano(cen(S.predio(quem), "#5E4A5E", .85), [ex], cam=(540, 860, 1.06))


BEBE = dict(PRI, camisa=H("#8FD0F5"), cor2=H("#8FD0F5"))


# ==================================================================== 16. Me conta a regra mais estranha da sua casa
@pl(58.423, "pagina:-28@58.44", clima="dentro")
def anota():                                                                   # o Nino de caderno na mao, pronto pra anotar
    n = V(N, 560, 1890, 1.72, at((58.42, P(be=62, ae=-84, bd=66, ad=-70, frente=(True, True), expr="feliz", olhar=(0, 0))), (58.86, P(be=62, ae=-84, bd=104, ad=30, frente=(True, True), expr="riso", olhar=(0, 0), cab=5), .14)), fala=True, sem=3.0, idle=.4, sombra=False)
    def cad(cr, t, d): x, y = mao(cr, -1); cr.save(); cr.translate(x + 60, y - 60); cr.rotate(-.12); rrect(cr, -130, -170, 280, 350, 14, H("#E2553F"), lw=11); rrect(cr, -110, -150, 246, 318, 6, H("#FFFDF4"), lw=8); texto(cr, "REGRAS", 12, -84, 60, B.LINHA); [linha(cr, [(-84, -40 + i * 44), (104 - 40 * (i % 2), -40 + i * 44)], H("#B9C2D6"), 10) for i in range(5)]; [circ(cr, -110, -130 + i * 56, 9, H("#C9CED8"), lw=5) for i in range(6)]; cr.restore(); x, y = mao(cr, 1); S.lapis(cr, x - 70, y + 60, .8, 1.5)
    return plano(cen(S.mesa_nino, "#3E5E78", .74), [fininho(n, .9), cad], cam=C0)


@pl(59.26, "bate_porta:-34@59.3" if 0 else "colher_panela:-28@59.3~0.3")
def regra_panela():                                                            # numa casa, so come quem ta de panela na cabeca
    def den(cr, t):
        for L, x, y, s, c, sm in ((J, 330, 1330, .92, "#C9CED8", 1.0), (LARA, 560, 1290, .98, "#E2553F", 2.0), (CD, 770, 1330, .92, "#4FA3E3", 3.0)):
            v = V(L, x, y, s, lambda t: P(be=50, bd=70 + 20 * sen(t * 14 + x), ad=50, expr="riso"), sombra=False, anda=False, sem=sm); v.desenhar(cr, t, 1); tx, ty = v.cabeca(t, 1)[:2]; h = (96 if L["adulto"] else 104) * s; cr.save(); cr.translate(tx, ty - h * .62); cr.rotate(.06 * sen(t * 9 + x)); rrect(cr, -128 * s, -120 * s, 256 * s, 128 * s, 26, H(c), lw=9); rrect(cr, -146 * s, -14 * s, 292 * s, 30 * s, 12, cla(H(c), .3), lw=8); rrect(cr, 120 * s, -84 * s, 130 * s, 28 * s, 10, H("#3C3A45"), lw=7); cr.restore()
        cen(lambda c, a, b: (rrect(c, 120, 1130, 860, 60, 14, (1, 1, 1), lw=10), rrect(c, 120, 1180, 860, 300, 4, H("#E2703A"), lw=9)), "#241E38", .9)(cr, t, 1); [ellipse(cr, x, 1126, 78, 18, H("#CFE6F8"), lw=8) for x in (330, 560, 770)]
    return plano(cen(S.janela_reg(den, "#8FC4B8"), "#5E4A5E", .85), [], cam=(540, 860, 1.10))


@pl(59.64, "gato:-24@59.68")
def regra_gato():                                                              # noutra, quem manda e o gato
    def den(cr, t):
        cen(lambda c, a, b: (rrect(c, 330, 560, 420, 640, 40, H("#C0432F"), lw=11), rrect(c, 300, 960, 480, 90, 24, H("#E2703A"), lw=10), [circ(c, q, 560, 34, H("#F2C230"), lw=8) for q in (340, 740)], rrect(c, 300, 1040, 480, 260, 6, H("#8A5238"), lw=10)), "#241E38", .9)(cr, t, 1)
        cr.save(); cr.translate(540, 960); cr.scale(1.5, 1.5); c = H("#F2A03D"); ellipse(cr, 0, -80, 92, 96, c, lw=8); [poly(cr, [(l * 88, -196), (l * 96, -290), (l * 26, -250)], c, lw=8) for l in (-1, 1)]; ellipse(cr, 0, -180, 104, 86, c, lw=8); [(circ(cr, l * 42, -188, 27, H("#E4F58A"), lw=7), ellipse(cr, l * 42 + 5 * sen(t * 5), -188, 8, 19, B.LINHA, stroke=False), linha(cr, [(l * 70, -212), (l * 16, -204)], B.LINHA, 9)) for l in (-1, 1)]; poly(cr, [(-11, -158), (11, -158), (0, -146)], H("#E5745F"), lw=5); [linha(cr, [(l * 40, -146 + j * 8), (l * 118, -152 + j * 20)], B.LINHA, 4) for l in (-1, 1) for j in (0, 1)]; poly(cr, [(-60, -254), (-66, -330), (-30, -292), (0, -344), (30, -292), (66, -330), (60, -254)], H("#F2C230"), lw=8); cr.restore()
        for l, L, sm in ((-1, ZE, 1.0), (1, PR, 2.0)): cen(lambda c, a, b: V(L, 540 + l * 262, 1370, .78, lambda t: P(be=150 + 14 * sen(t * 10 + l), bd=150 + 14 * sen(t * 10 + l), expr="calmo", curva=0), agacha=110 + 22 * sen(t * 9), sombra=False, anda=False, sem=sm).desenhar(c, a, b), "#241E38", 1.0)(cr, t, 1)
    return plano(cen(S.janela_reg(den, "#B79AD6"), "#5E4A5E", .85), [], cam=(540, 860, 1.10))


@pl(60.00, "adesivo_plec:-26@60.06", "papel_amassa:-28@60.4~0.5", clima="dentro")
def cartas():                                                                  # as regras chegando pela fenda da porta
    def f(cr, t, d):
        for i in range(16):
            t0 = .04 + (i * .22 if i < 3 else .50 + (i - 3) * .036); u = t - t0
            if u < 0: continue
            vx = -260 + (i * 197) % 560; x = 500 + vx * u * 1.5; y = 820 - 200 * u + 1500 * u * u; fl = 1740 - (i % 4) * 34
            if y > fl: y = fl; x = 500 + vx * .9
            S.carta(cr, x, y, .72, (i * 1.3 % 1 - .5) * 2.2 + (5 * u if y < fl else 0), ("#FFFDF4", "#CFE6F8", "#FBD3DC", "#E6F5D0")[i % 4], ("#E2553F", "#4FA3E3", "#8E6BC9")[i % 3])
    n = V(N, 205, 1800, 1.10, at((60.0, P(be=20, bd=60, expr="surpreso", olhar=(.7, -.4))), (60.45, P(be=150, bd=150, expr="riso", olhar=(.6, -.2)), .12)), sem=3.0)
    return plano(cen(S.porta_carta, "#6A4A3E", .74), [n, f], cam=(540, 1080, 1.08))


# ==================================================================== 17. As melhores viram episodio, com o seu nome
@pl(61.10, "queda_folhas:-28@61.1~0.5" if 0 else "papel_amassa:-28@61.12~0.4", "pop:-25@61.38", "brilho:-28@61.46~0.4", clima="dentro")
def pilha():                                                                   # ele sai da montanha de cartas com a melhor na mao
    k = lambda t: pop_(t, 61.34) if t > T(61.34) else 0
    def monte(cr, t, d, n0, n1):
        for i in range(n0, n1): a = (i * .618) % 1; b = (i * .377) % 1; h = 620 * (1 - abs(a - .5) * 1.9) * b; S.carta(cr, 40 + 1000 * a, 1800 - h, .80, (i * 1.7 % 1 - .5) * 2.4 + .05 * sen(t * 9 + i) * (t < T(61.4)), ("#FFFDF4", "#CFE6F8", "#FBD3DC", "#E6F5D0")[i % 4], ("#E2553F", "#4FA3E3", "#8E6BC9")[i % 3])
    def nn(cr, t, d):
        q = k(t)
        if q > 0:
            v = V(N, 440, 1130 + 465 * 1.3 + 700 * (1 - q), 1.3, P(be=60, bd=138, ad=10, expr="riso", olhar=(.6, -.7)), sombra=False, anda=False, sem=3.0); v.desenhar(cr, t, d); x, y = mao(cr, 1); x += 130; X._grad(cr, x, y - 120, 20, 360, (1, .93, .55), .75, 0); S.carta(cr, x, y - 130, 1.05, .10 * sen(t * 7), "#FFE58A", "#E2553F"); pisca([(x - 190, y - 230), (x + 190, y - 240), (x + 180, y + 10)], 0, .4, 34)(cr, t, d)
    return plano(cen(lambda cr, t, d: (papel(cr, "#F7B48A", "#F2A373", "listra", 1560), tabuas(cr, 1560, "#A8683C")), "#8A5A3E", .74), [lambda cr, t, d: monte(cr, t, d, 0, 40), nn, lambda cr, t, d: monte(cr, t, d, 40, 74)], cam=C0)


@pl(61.84, "ov_liga:-26@61.86", "palmas:-30@62.1~0.7", cortes=[(62.36, (540, 760, 1.36))])
def na_tv():                                                                   # a carta virou episodio na tv
    def tela(cr, t):
        if t < T(61.92): ceu_(cr, "#FFFFFF", "#CFE6F8"); return
        a = t * .5; [poly(cr, [(0, 0), (700 * math.cos(a + i * .5236), 700 * sen(a + i * .5236)), (700 * math.cos(a + i * .5236 + .2618), 700 * sen(a + i * .5236 + .2618))], H("#F2A03D"), stroke=False) for i in range(12)] if cr.set_source_rgb(*H("#F7C948")) or cr.paint() or 1 else 0
        cr.save(); cr.translate(0, 120); cr.scale(.62, .62); c = H("#F2A03D"); V(ZE, -260, 260, .72, lambda t: P(be=150 + 14 * sen(t * 10), bd=150 + 14 * sen(t * 10), expr="calmo"), agacha=110 + 22 * sen(t * 9), sombra=False, anda=False, sem=1.0).desenhar(cr, t, 1); V(PR, 260, 260, .72, lambda t: P(be=150 + 14 * sen(t * 10 + 1), bd=150 + 14 * sen(t * 10 + 1), expr="calmo"), agacha=110 + 22 * sen(t * 9), sombra=False, anda=False, sem=2.0).desenhar(cr, t, 1); cr.restore()
        k = pop_(t, 62.02) if t > T(62.02) else 0; k and (cr.save(), cr.translate(0, -70), cr.rotate(-.05), cr.scale(k, k), texto(cr, "EPISÓDIO", 0, 0, 122, (1, 1, 1), contorno=B.LINHA, lw=26), texto(cr, "NOVO", 0, -104, 74, H("#FFE58A"), contorno=B.LINHA, lw=20), cr.restore())
    fam = [V(MAE, 215, 2230, 1.12, P(be=20, bd=20), costas=True, sombra=False, sem=1.0), V(N, 540, 2120, 1.18, P(be=20, bd=20), costas=True, sombra=False, sem=3.0), V(PAI, 865, 2230, 1.12, P(be=20, bd=20), costas=True, sombra=False, sem=2.0)]
    return plano(cen(S.tv12(tela), "#241A44", .8), fam, cam=C0)


@pl(62.84, "risco_caneta:-24@62.88~0.5", "letra_plin:-27@63.34", clima="dentro")
def seu_nome():                                                                # na regua, uma marca nova: SEU NOME
    k = lambda t: k01(t, 62.88, 63.30)
    def f(cr, t, d):
        q = k(t); linha(cr, [(-60, 1010), (-60 + 1200 * q, 1010)], B.LINHA, 34); linha(cr, [(-60, 1010), (-60 + 1200 * q, 1010)], H("#4FA3E3"), 18); rrect(cr, 150, 640, 780, 270, 26, H("#FFFDF4"), lw=13); cr.save(); cr.rectangle(0, 600, max(1, -60 + 1200 * q), 340); cr.clip(); texto(cr, "SEU NOME", 540, 826, 146, H("#2F7FC4")); cr.restore(); [circ(cr, x, 670, 12, H("#C9CED8"), lw=6) for x in (184, 896)]
        if q < 1: escreve(cr, -60 + 1200 * q, 1010)
    return plano(cen(lambda cr, t, d: papel(cr, "#F2C46D", "#EDB653", "flor", 2300), "#8A6A3E", .74), [f, estouro(540, 780, T(63.32), .4, 420)], cam=C0)


@pl(63.42, "ov_sopro:-24@63.5")
def sombra_final():                                                            # na rua de novo: a sombra do sapato cresce em cima dele (volta pro comeco)
    n = V(N, 310, 1730, 1.12, at((63.42, P(expr="riso", olhar=(.2, 0))), (63.62, P(expr="feliz", olhar=(.6, -.8)), .1)), vira=1)
    def lixo(cr, t, d): cr.save(); cr.translate(90, 1640); rrect(cr, -70, -170, 140, 170, 14, H("#8FA0B8"), lw=9); cr.translate(0, -180); rrect(cr, -84, -30, 168, 34, 12, H("#A9B6C9"), lw=9); rrect(cr, -24, -50, 48, 24, 8, H("#A9B6C9"), lw=7); cr.restore()
    def so(cr, t, d): k = k01(t, 63.5, 63.86); ellipse(cr, 780, 1750, 120 + 360 * k, 24 + 50 * k, (.12, .08, .22), stroke=False, alfa=.18 + .32 * k)
    m = V(MAE, 1010, lambda t, d: 1735 - 900 - 1500 * (1 - k01(t, 63.6, 63.86)), 5.2, P(), idle=0, anda=False, sombra=False)
    return plano(cen(S.rua12, "#5E5372", .72), [lixo, pombo(520, 1760, 1.2, foge=9), so, fininho(m), n], cam=(540, 1230, 1.16))


def gera():
    PA.grava("vivo61", "N61-quem-ganha-mais-cresce.ep", Path(EP).name, [("id: N61\n", "id: N61V\n"), ("saida: N61-", "saida: N61V3-"), ("pecas: natal,linha", "pecas: natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 58\n", "regra: 58\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N61/tempos.json", "N61V3")


if __name__ == "__main__": gera()
