"""N68 no estilo novo: 'O nome inteiro'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen68.py, ferramentas em palco.py. Objetos que voltam: o bloco de gelo, as letras do nome, a janela da mae, o vaso colado, a pipoca, o pastel."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen68 as C8
from cen68 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
from elenco import cachorro
from cen67 import pastel
MAE, PAI = S.MAE_, S.PAI_
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N68V3-o-nome-inteiro.ep"
C0 = (540, 960, 1.0)
R0 = (540, 1290, 1.04)                                                            # camera da rua: o chao (1700) cai logo acima da legenda
RUA, RUASG, TARDE = cen(rua68, "#5E5372", .72), cen(lambda c, t, d: rua68(c, t, d, gol=None), "#5E5372", .72), cen(lambda c, t, d: rua68(c, t, d, tarde=1.0), "#6A4A5E", .72)


def fininho(q, k=.4):
    """boneco gigante: sem isto o traco engorda junto."""
    return cen(lambda cr, t, d: (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d), "#241E38", k)


def pop_(t, a): u = max(0, t - T(a)); return (1 - math.exp(-u * 16) * math.cos(u * 28)) if u > 0 else 0
def bate_(t, a, k=.3, v=16): u = t - T(a); return 1 + (k * math.exp(-u * v) if u >= 0 else 0)          # carimbo: chega grande e assenta
def topo(a, t, d, dy=0.0):
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; return x, y - (118 if a.L["adulto"] else 128) * s + dy * s


def balao(cr, cx, cy, rx, ry, txt, bico, k=1.0, tam=96, cor=(1, 1, 1), tinta=None):
    """balao de fala; bico = para onde ele aponta."""
    if k <= .02: return
    cr.save(); cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy); bx, by = bico; a = math.atan2(by - cy, bx - cx); p = lambda q: (cx + rx * math.cos(q), cy + ry * sen(q))
    poly(cr, [p(a - .16), bico, p(a + .16)], cor, lw=12); ellipse(cr, cx, cy, rx, ry, cor, lw=12); q0, q1 = p(a - .15), p(a + .15); poly(cr, [(q0[0] - (bx - cx) * .06, q0[1] - (by - cy) * .06), bico, (q1[0] - (bx - cx) * .06, q1[1] - (by - cy) * .06)], cor, stroke=False)
    ls = txt.split("|"); [texto(cr, w, cx, cy + tam * .35 + (i - (len(ls) - 1) / 2) * tam * 1.02, tam, tinta or B.LINHA) for i, w in enumerate(ls)]; cr.restore()


val = lambda q, t: q(t) if callable(q) else q


def congelado(x, y=1700, s=1.0, olhar=(0, 0), expr="surpreso", w=690, h=750, dx=62, dentro=None, fora=None, **bl):
    """o Nino no meio do chute, dentro do bloco de gelo. x, olhar, expr e tudo do bloco podem ser f(t). so os olhos dele mexem."""
    X_ = lambda t: val(x, t)
    q = V(N, lambda t, d: X_(t), y - 26 * s, s, lambda t: P(be=122, bd=118, ae=26, ad=22, inclina=-12, expr=val(expr, t), olhar=val(olhar, t)), chuta=(1, 262, -196), sem=1.0, idle=0, anda=False, sombra=False)
    def f(cr, t, d):
        a = X_(t); ellipse(cr, a + dx * s, y + 8, w * s * .56, 26 * s, (.1, .06, .2), stroke=False, alfa=.18); q.desenhar(cr, t, d); dentro and dentro(cr, t, d)
        b_ = {k: val(v, t) for k, v in bl.items()}; W_, H_ = val(w, t) * s, val(h, t) * s; bloco(cr, a + dx * s, y, W_, H_, **b_); b_.get("k", 1) >= 1 and b_.get("racha", 0) < .3 and frio68(cr, a + dx * s, y, W_, H_, t); fora and fora(cr, t, d)
    return f


# ==================================================================== 1. Na minha rua, quando a sua mae fala o seu nome inteiro, voce congela
def empurra(L, bx, y=1700, s=1.0, dist=430, passo=2.6):
    """quem empurra o bloco: corpo jogado pra frente, pe escorregando."""
    return V(L, lambda t, d: bx(t) - dist * s, y, s, P(be=76, bd=82, ae=8, ad=4, expr="bravo", olhar=(.9, 0), inclina=13, curva=5), vira=1, anda=False, andar=lambda t, d: t * passo, sem=1.0)


@pl(0.0, "saco_arrasta:-19@0.0~0.8", "chinelo:-28@0.2", "chinelo:-28@0.5")
def abre68():                                                                   # o Leo empurra um cubo de gelo com o Nino dentro, rua afora
    bx = lambda t: 664 + 84 * t + 14 * sen(t * 13)
    def rastro(cr, t, d): rrect(cr, -340, 1684, bx(t) + 200, 26, 13, H("#CFEAF7"), stroke=False, alfa=.9); [ellipse(cr, 60 + i * 150, 1716 + 8 * (i % 2), 44, 9, H("#CFEAF7"), stroke=False, alfa=.8) for i in range(int((bx(t) - 200) / 150))]
    return plano(RUASG, [rastro, congelado(bx, 1706, .98, olhar=lambda t: (-.9, .15) if t < T(.42) else (.8, .1), neve=26), empurra(LEO, bx, 1716, .92, 566)], cam=R0, livre=True)


@pl(.95, "dedo_vidro:-26@1.04~0.12", "dedo_vidro:-26@1.19~0.12", "dedo_vidro:-26@1.34~0.12")
def toctoc():                                                                   # de perto: so os olhos dele mexem
    k = lambda t: max(math.exp(-abs(t - T(a)) * 26) for a in (1.04, 1.19, 1.34)); q = congelado(440, 2230, 2.5, olhar=lambda t: (-.2, 0) if t < T(1.0) else (1, -.35) if t < T(1.36) else (0, .1))
    def mao_(cr, t, d): u = k(t); braco_entra(cr, 1300, 1010, 962 - 66 * u, 700 - 30 * u, LEO["camisa"], LEO["pele"], 150, .5, True); u > .5 and [linha(cr, [(850 + 60 * math.cos(a), 640 + 60 * sen(a)), (850 + 130 * math.cos(a), 640 + 130 * sen(a))], (1, 1, 1), 16) for a in (2.3, 3.0, 3.7, 4.4)]
    return plano(RUASG, [fininho(q, .5), mao_], cam=(540, 960, 1.0), livre=True)


def mae_na_janela(y0, exprs, s=1.32, **k):
    return V(MAE, 540, y0, s, exprs, sombra=False, anda=False, sem=1.0, **k)


@pl(1.48, "janela_fecha:-24@1.52~0.4", "ov_batida:-27@1.56", "passaro_canto_triste:-60@1.6", cortes=[(2.44, (540, 860, 1.36))])
def escancara():                                                                # a janela da mae abre de uma vez e ela aparece procurando
    m = mae_na_janela(lambda t, d: 1600 + 620 * (1 - ek(t, 1.60, 1.76)), at((1.48, P(be=36, bd=36, ae=-60, ad=-60, expr="serio", olhar=(0, 0))), (1.80, P(be=36, bd=36, ae=-60, ad=-60, expr="serio", olhar=(-1, .5), cab=-5), .08), (2.08, P(be=36, bd=36, ae=-60, ad=-60, expr="serio", olhar=(1, .5), cab=5), .10), (2.42, P(be=60, bd=60, ae=-96, ad=-96, expr="bravo", olhar=(.2, .6), curva=-4), .08), (2.62, P(be=74, bd=74, ae=-110, ad=-110, expr="bravo", olhar=(.2, .6), peito=1.3, curva=-8, cab=-6), .22)))
    return plano(cen(janela_mae(lambda t: k01(t, 1.50, 1.60), m.desenhar), "#6E5430", .8), [riscos(540, 870, T(1.56), .16, 14, 420, 620, (1, 1, 1), 20), papelada(540, 1250, T(1.56), 16, 760, ("#E2553F", "#F2879B", "#6DB56B"), 26, 1.0, 2.6)], cam=(540, 960, 1.0), livre=True)


@pl(2.86, "ov_sopro:-20@2.88")
def puxa_ar():                                                                  # ela puxa o ar: as petalas da janela vao junto
    k = lambda t: ek(t, 2.88, 3.24); m = V(MAE, 540, 760 + 610 * 2.5, lambda t, d: 2.5 + .10 * k(t), at((2.86, P(expr="bravo", olhar=(0, .4))), (3.1, P(expr="bravo", olhar=(0, .4), cab=-5), .2)), anda=False, sombra=False, sem=1.0, idle=0, corar=lambda t, d: .7 * k(t))
    def ar(cr, t, d):
        for i in range(18):
            h = sen(i * 91.7) * 43758.5 % 1; g = sen(i * 47.3) * 24634.6 % 1; u = min(1, max(0, (t - T(2.88)) / .36 * (.8 + .5 * h) - g * .25)); a = 6.283 * i / 18; R = (980 + 200 * g) * (1 - u) ** 1.4 + 20; X_, Y_ = 540 + R * math.cos(a), 1010 + R * sen(a) * 1.1
            if 0 < u < .97: cr.save(); cr.translate(X_, Y_); cr.rotate(u * 9 + i); ellipse(cr, 0, 0, 30 * (1 - .6 * u), 15 * (1 - .6 * u), H(("#E2553F", "#F2879B", "#F7C948", "#6DB56B")[i % 4]), lw=6); cr.restore(); linha(cr, [(540 + (R + 60) * math.cos(a), 1010 + (R + 60) * sen(a) * 1.1), (540 + (R + 150 * (1 - u)) * math.cos(a), 1010 + (R + 150 * (1 - u)) * sen(a) * 1.1)], (1, 1, 1), 8)
    return plano(raios("#F7D070", "#F2C25A", 540, 1010), [fininho(m, .5), ar], cam=C0)


@pl(3.28, "grito_abafado:-29@3.30~0.4", "janela_fecha:-60@3.3")
def berra():                                                                    # a boca gigante da mae, com as palavras saindo
    def ondas(cr, t, d):
        for i in range(24):
            a = 6.283 * i / 24 + .13; u = (t * 3.2 + (i % 3) / 3) % 1; r0 = 450 + 330 * u; linha(cr, [(540 + r0 * math.cos(a), 900 + r0 * 1.25 * sen(a)), (540 + (r0 + 110) * math.cos(a), 900 + (r0 + 110) * 1.25 * sen(a))], (1, 1, 1), 26 * (1 - u) + 4)
    return plano(bocao(MAE, bravo=1), [ondas], cam=C0)


def risca_careca(cr, a, t, d, k):
    """carinha de canetinha na careca do seu Jair."""
    x, y = a.cabeca(t, d)[:2]; s = a.s; c = H("#3E4FC0"); y += 16 * s
    if k > 0: circ(cr, x - 40 * s, y, 13 * s, c, stroke=False)
    if k > .3: circ(cr, x + 40 * s, y, 13 * s, c, stroke=False)
    if k > .5: q = [(x + 58 * s * math.cos(b), y + 14 * s + 34 * s * sen(b)) for b in [.2 + 2.74 * i / 10 * min(1, (k - .5) * 2) for i in range(11)]]; linha(cr, q, c, 12 * s)


def sala_soneca(ini, fim, gelo, extra=None, fala=None):
    """o Rafa desenhando na careca do seu Jair, que dorme no sofa."""
    j = V(J, 690, 1640, 1.16, P(agacha=74, be=12, bd=12, ae=-40, ad=-40, expr="sono", cab=7), sem=3.0, idle=1.2, anda=False)
    r = V(RAFA, 300, 1676, 1.16, ini, vira=1, sem=2.0, idle=0, anda=False)
    def f(cr, t, d):
        S.sofa12(cr, 660, 1600, 1.12, "#C0637E"); j.desenhar(cr, t, d); risca_careca(cr, j, t, d, fim(t)); r.desenhar(cr, t, d); x, y = mao(cr, 1); t < T(5.95) and (linha(cr, [(x - 6, y + 16), (x + 40, y - 74)], B.LINHA, 30), linha(cr, [(x - 6, y + 16), (x + 34, y - 62)], H("#3E4FC0"), 18)); gelo(t) > 0 and bloco(cr, 322, 1690, 470, 800, gelo(t)); extra and extra(cr, t, d)
    return f


@pl(4.03, "impacto:-20@4.05", "impacto:-20@4.47", "impacto:-18@5.0", "rachadura:-22@5.12~0.5", clima="dentro")
def fulano():                                                                   # o nome inteiro cai em tres pedacos em cima do menino levado: no terceiro ele congela
    hit = lambda t: sum(26 * math.exp(-(t - T(a)) * 9) * sen((t - T(a)) * 60) for a in (4.05, 4.47, 5.0) if t >= T(a))
    q = at((4.03, P(bd=128, ad=16, be=34, ae=-40, expr="riso", olhar=(.7, -.3))), (4.10, P(bd=128, ad=16, be=60, ae=20, expr="surpreso", olhar=(-.2, -.9)), .05), (4.50, P(bd=124, ad=16, be=80, ae=30, expr="medo", olhar=(-.2, -.9), agacha=14), .05), (5.02, P(bd=124, ad=16, be=112, ae=30, expr="surpreso", olhar=(0, -.8), agacha=8), .04))
    f = sala_soneca(q, lambda t: .4 if t < T(4.05) else .75, lambda t: k01(t, 5.06, 5.36))
    def nomes(cr, t, d):
        for w, a, y, k, r in (("FULANO", 4.05, 420, 190, -.05), ("DE TAL", 4.47, 600, 190, .04), ("DA SILVA", 5.0, 790, 176, -.03)):
            u = t - T(a - .07)
            if u > 0: e = 1 + 1.4 * max(0, 1 - u / .07) + .10 * math.exp(-max(0, u - .07) * 14) * math.cos((u - .07) * 50); letrao(cr, w, 540 + hit(t) * .3, y + hit(t) * .4, k, r, s=e)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [f, nomes, riscos(540, 420, T(4.05), .18, 12, 380, 520, (1, 1, 1), 18), riscos(540, 600, T(4.47), .18, 12, 380, 520, (1, 1, 1), 18), riscos(540, 790, T(5.0), .18, 12, 420, 560, (1, 1, 1), 18)], cam=(540, 1090, 1.0), livre=True)


@pl(5.93, "cristal:-60@5.9", "rachadura:-20@6.14~0.5", clima="dentro")
def pov_gela():                                                                 # voce: a mao de quem assiste ia no bolo e congela
    k = lambda t: ek(t, 5.93, 6.16)
    def m(cr, t, d):
        x, y = 960 - 230 * k(t), 1560 - 330 * k(t); maozona(cr, x, y, 1.05, 2.62, N["pele"], N["camisa"], (1, .25, .2, .15), 1.0, 1); g = k01(t, 6.16, 6.44); g > 0 and (cr.save(), cr.translate(x, y), cr.rotate(-.52), bloco(cr, 0, 300, 440, 640, g), cr.restore())
    return plano(cen(lambda cr, t, d: (papel(cr, "#F2B6C0", "#EBA7B3", "bola", 1180), rrect(cr, -320, 1180, 1740, 1300, 10, H("#C9814A"), lw=12), [linha(cr, [(-320, 1300 + i * 150), (1420, 1300 + i * 150)], H("#B5703C"), 7) for i in range(6)], S.bolo_festa(cr, 420, 1230, 1.5, 3, 1.0, t)), "#8A4A5E", .8), [cen(m, "#241E38", 1.0), borda_gelada(lambda t: ek(t, 6.20, 6.60))], cam=C0)


@pl(6.62, "rachadura:-23@6.64~0.2", "rachadura:-23@6.95~0.2", "impacto:-19@7.34", clima="dentro", cortes=[(6.93, None), (7.24, None)])
def flagras():                                                                  # tres flagrados no meio da arte: leite no gargalo, parede riscada, pulo na cama
    a = V(ZE, 400, 1690, 1.10, P(bd=128, ad=-128, be=30, expr="surpreso", cab=-10, frente=(False, True)), vira=1, sem=1.0, idle=0, anda=False, mao_d=lambda cr, hx, hy: (rrect(cr, hx - 46, hy - 150, 92, 170, 8, (1, 1, 1), lw=9), rrect(cr, hx - 46, hy - 100, 92, 50, 0, H("#4FA3E3"), stroke=False), poly(cr, [(hx - 46, hy - 150), (hx, hy - 196), (hx + 46, hy - 150)], (1, 1, 1), lw=9)))
    b = V(PRI, 420, 1690, 1.10, P(bd=112, ad=10, be=30, expr="surpreso", olhar=(-.6, 0)), vira=1, sem=2.0, idle=0, anda=False, mao_d=lambda cr, hx, hy: S.lapis(cr, hx, hy, .9, .8, "#E2553F"))
    yb = lambda t, d=0: 1230 + 250 * k01(t, 7.24, 7.34) ** 2; c = V(LARA, 540, yb, 1.0, P(be=150, bd=150, ae=-20, ad=-20, expr="surpreso", pulo=30), sem=3.0, idle=0, anda=False, sombra=False)
    def fundo(cr, t, d):
        if t < T(6.93) - 1e-3: cozinha_noite(lambda t: 1)(cr, t, d)
        elif t < T(7.24) - 1e-3:
            papel(cr, "#F7E3A8", "#F2DA95", "bola", 1500); tabuas(cr, 1500, "#A8683C"); rodape(cr, 1506); cr.new_path(); [cr.line_to(640 + i * 7, 1010 + 130 * sen(i * .9) * (1 - i / 70) - i * 3) for i in range(56)]; cr.set_source_rgb(*H("#E2553F")); cr.set_line_width(17); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); circ(cr, 880, 660, 90, H("#F7E3A8"), stroke=False); [(cr.new_path(), cr.arc(880, 660, 90, 0, 6.3), cr.set_source_rgb(*H("#4FA3E3")), cr.set_line_width(16), cr.stroke()), [linha(cr, [(880 + 112 * math.cos(q), 660 + 112 * sen(q)), (880 + 170 * math.cos(q), 660 + 170 * sen(q))], H("#4FA3E3"), 15) for q in [i * .785 for i in range(8)]]]
        else: papel(cr, "#9CC4EE", "#8DB8E6", "listra", 1500); tabuas(cr, 1500, "#8A5A3E"); janela(cr, 90, 420, 300, 340, cort="#F2C230"); S.cama(cr, 540, 1620, 1.25)
    def f(cr, t, d):
        if t < T(6.93) - 1e-3: a.desenhar(cr, t, d); bloco(cr, 430, 1700, 560, 820); frio68(cr, 430, 1700, 560, 820, t)
        elif t < T(7.24) - 1e-3: b.desenhar(cr, t, d); bloco(cr, 470, 1700, 640, 820); frio68(cr, 470, 1700, 640, 820, t)
        else: c.desenhar(cr, t, d); bloco(cr, 540, yb(t) + 20, 560, 850, racha=1 if t > T(7.34) else 0); frio68(cr, 540, yb(t) + 20, 560, 850, t)
    return plano(cen(fundo, "#4E4A6A", .76), [f, poeira_pe(540, 1480, T(7.34), 9, 3.0)], cam=(540, 1140, 1.0), livre=True)


# ==================================================================== 2. Vira gelo mesmo. E so derrete se confessar o que fez
@pl(7.556, "racao:-22@7.6~0.4", "respingo:-25@8.06", cortes=[(8.0, None)])
def raspa():                                                                    # o Ze raspa o gelo do Nino e faz raspadinha
    r = lambda t: 34 * sen(t * 30); z = V(ZE, 860, 1700, 1.0, lambda t: (lambda e, m: P(be=m[0], ae=m[1], bd=e[0], ad=e[1], frente=(True, True), expr="riso", olhar=(-.7, 0)))(alcance(ZE, 1.0, -170, -470 + r(t), 1, -1), alcance(ZE, 1.0, -150, -250, -1, -1)), vira=-1, sem=2.0, anda=False)
    def f(cr, t, d):
        if t < T(8.0) - 1e-3:
            congelado(330, 1700, 1.0, olhar=(1, .1))(cr, t, d); z.desenhar(cr, t, d); rrect(cr, 672, 1210 + r(t), 34, 120, 6, H("#C9CED8"), lw=8); u = k01(t, 7.6, 7.98); raspadinha(cr, 716, 1530, .62, 0)
            for i in range(14): q = (t * 3.1 + i / 14) % 1; circ(cr, 700 + 30 * sen(i * 2.7), 1290 + r(t) * .4 + 130 * q, 9 + 5 * (i % 3), (1, 1, 1), lw=4)
        else:
            raspadinha(cr, 540, 1360 + 16 * abs(sen(t * 14)) * (t > T(8.24)), 3.0, ek(t, 8.04, 8.26)); u = k01(t, 8.02, 8.24); u < 1 and (linha(cr, [(700, 300 + 0 * u), (640, 420)], H("#E2453B"), 46), circ(cr, 640, 430, 26, H("#E2453B"), stroke=False)); cr.save(); cr.translate(800, 250); cr.rotate(-2.2); rrect(cr, -70, -300, 140, 260, 30, H("#E2453B"), lw=12); poly(cr, [(-40, -40), (40, -40), (16, 40), (-16, 40)], H("#F7C948"), lw=10); rrect(cr, -70, -220, 140, 90, 0, (1, 1, 1), lw=8); cr.restore()
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, gol=None) if t < T(8.0) - 1e-3 else raios("#8FD3F2", "#A8DEF6")(cr, t, d), "#5E5372", .72), [cen(f, "#241E38", .92)], cam=lambda t, d: R0 if t < T(8.0) - 1e-3 else C0, livre=True)


@pl(8.36, "racao:-24@8.44~0.3")
def come_gelo():                                                                # o Leo come a raspadinha encostado no gelo; o Nino so olha
    l = V(LEO, 850, 1700, 1.04, lambda t: (lambda q: P(bd=q[0], ad=q[1], be=20, frente=(False, True), expr="calmo" if sen(t * 14) > .2 else "riso", olhar=(-.4, 0), inclina=-5))(alcance(LEO, 1.04, 60, -400 + 26 * abs(sen(t * 9)), 1, 1)), sem=2.0, anda=False, mao_d=lambda cr, hx, hy: raspadinha(cr, hx, hy + 40, .60, 1))
    return plano(RUASG, [congelado(330, 1700, 1.04, olhar=(1, .05), expr="bravo"), l], cam=(560, 1250, 1.16), livre=True)


@pl(8.86, "maquina:-24@8.88~0.6", "desliga:-24@9.50", "ov_pisca:-60@9.5")
def seca():                                                                     # nem secador resolve: quem congela e o secador
    ve = lambda t: T(8.92) < t < T(9.48); tr = lambda t: 7 * sen(t * 60) if ve(t) else 0; G_ = lambda t: k01(t, 9.42, 9.56)
    def L_(t): q = alcance(LARA, 1.06, -150, -420, 1, -1); return P(bd=q[0], ad=q[1], be=40, ae=-110, frente=(False, True), expr="feliz" if t < T(9.5) else "surpreso", olhar=(-.7, 0) if t < T(9.5) else (-.6, .2))
    l = V(LARA, 880, 1700, 1.06, L_, vira=-1, sem=3.0, anda=False)
    def f(cr, t, d):
        congelado(300, 1700, 1.0, olhar=lambda t: (.9, .1), neve=lambda t: 30 + 40 * k01(t, 9.4, 9.6))(cr, t, d); ve(t) and vento_quente(560, 1180, 6)(cr, t, d); l.desenhar(cr, t, d); x, y = mao(cr, 1); secador(cr, x + tr(t), y - 10, .92, .04); circ(cr, x + tr(t), y + 26, 34, LARA["pele"], lw=8)
        if G_(t) > 0: bloco(cr, x - 130, y + 20, 200, 230 * G_(t), 1); [poly(cr, [(x - 220 + i * 50, y + 14), (x - 190 + i * 50, y + 14), (x - 205 + i * 50, y + 14 + (60 + 30 * (i % 2)) * G_(t))], H("#DDF4FF"), lw=6) for i in range(4)]
    return plano(RUASG, [f], cam=(570, 1270, 1.10), livre=True)


@pl(9.80, "pop:-24@10.03", "rachadura:-20@10.28~0.4", clima="dentro")
def confessa_():                                                                # o menino do sofa confessa: o gelo racha
    f = sala_soneca(P(bd=124, ad=16, be=112, ae=30, expr="medo", olhar=(.3, 0), agacha=8), lambda t: .75, lambda t: 0)
    def g(cr, t, d): bloco(cr, 322 + 6 * sen(t * 70) * (t > T(10.28)), 1690, 470, 800, 1, racha=k01(t, 10.26, 10.68)); balao(cr, 470, 640, 300, 160, "FUI EU!", (330, 1000), pop_(t, 10.02), 120)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [f, g], cam=(470, 1130, 1.08), livre=True)


@pl(10.74, "vaso:-25@10.77", "respingo:-24@10.84", "disco_risca:-60@11.1", "risadinha:-30@11.24~0.3", clima="dentro", cortes=[(11.18, (590, 1100, 1.36))])
def solto():                                                                    # solto, ensopado; o seu Jair acorda e ve a careca no espelho
    j = V(J, 690, 1640, 1.16, at((10.74, P(agacha=74, be=12, bd=12, ae=-40, ad=-40, expr="sono", cab=7)), (10.84, P(agacha=62, be=40, bd=40, expr="surpreso", olhar=(-.4, 0)), .06), (11.14, P(agacha=74, bd=46, ad=-112, be=16, frente=(False, True), expr="surpreso", olhar=(.5, .3)), .10)), sem=3.0, anda=False, mao_d=lambda cr, hx, hy: t_(cr, hx, hy))
    def t_(cr, hx, hy): B.K.get("tg", 0) > 11.1 and (linha(cr, [(hx, hy + 10), (hx + 6, hy - 40)], B.LINHA, 30), ellipse(cr, hx + 10, hy - 110, 66, 82, H("#E85F8E"), lw=10), ellipse(cr, hx + 10, hy - 110, 48, 62, H("#CFEAF7"), lw=6))
    r = V(RAFA, 300, 1676, 1.16, at((10.74, P(be=130, bd=130, ae=20, ad=20, expr="surpreso", pulo=30)), (10.92, P(be=20, bd=20, expr="aliviado", agacha=10), .10), (11.2, P(be=60, bd=60, ae=60, ad=60, expr="vergonha", olhar=(.6, 0)), .10)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d):
        S.sofa12(cr, 660, 1600, 1.12, "#C0637E"); j.desenhar(cr, t, d); risca_careca(cr, j, t, d, .75); poca(cr, 310, 1700, 250 * ek(t, 10.78, 11.0), t); r.desenhar(cr, t, d)
        for i in range(12): u = t - T(10.76); a = i * 2.4; v = 700 + 500 * abs(sen(i * 1.7)); X_, Y_ = 322 + v * math.cos(a) * u, 1300 + v * sen(a) * u - 500 * u + 2600 * u * u; 0 < u < .6 and Y_ < 1760 and (cr.save(), cr.translate(X_, Y_), cr.rotate(u * 7 + i), poly(cr, [(-44, -26), (20, -44), (46, 10), (-10, 42)], H("#BFE6F8"), lw=8), cr.restore())
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [f, gotas(300, 1040, T(10.80), 9, 700, .5, "#9AD4F2", 20, .2)], cam=(470, 1130, 1.08), livre=True)



# ==================================================================== 3. Ontem a minha gritou da janela: Nino Augusto Ferreira da Silva!
def mae_longe(cr, t, d, pose=None, x=348, y=812, s=.40):
    """a janela de cima da casa 12 aberta, com a mae gritando la do alto."""
    rrect(cr, x - 82, y - 196, 164, 214, 6, (1, 1, 1), lw=8); rrect(cr, x - 66, y - 180, 132, 180, 3, H("#5A3E62"), lw=6); m = V(MAE, x, y + 330 * s, s, pose or P(be=74, bd=74, ae=-132, ad=-132, frente=(True, True), expr="bravo", olhar=(.5, .4)), sombra=False, idle=0, anda=False, sem=1.0)
    cr.save(); cr.rectangle(x - 160, y - 420, 320, 420); cr.clip(); m.desenhar(cr, t, d); cr.restore(); [rrect(cr, x + l * 112 - 30, y - 200, 60, 214, 4, H("#3E7FB8"), lw=7) for l in (-1, 1)]; rrect(cr, x - 100, y, 200, 24, 6, (1, 1, 1), lw=7)


@pl(11.655, "bola_chute:-24@11.75", "bola_chute:-25@12.0", "risadas_criancas:-34@11.7~0.5")
def jogo():                                                                     # ontem: o Nino vem driblando todo mundo
    x = lambda t: 40 + 640 * t; n = V(N, lambda t, d: x(t), 1700, 1.05, P(be=60, bd=60, ae=-40, ad=-50, expr="riso", olhar=(.8, .4), inclina=8), vira=1, corre=1.0, sem=1.0, idle=.2)
    z = V(ZE, lambda t, d: 560 - 150 * ek(t, 11.76, 12.04), lambda t, d: 1660, .98, at((11.655, P(expr="bravo", be=70, bd=70, olhar=(-.8, .4))), (11.84, P(expr="surpreso", be=100, bd=100, inclina=-26, olhar=(-.6, .6)), .10)), vira=-1, sem=2.0, anda=False, chuta=lambda t, d: (1, 150 * ek(t, 11.80, 11.95), -40 * ek(t, 11.80, 11.95)))
    l = V(LEO, lambda t, d: 815 + 46 * sen(t * 11), 1618, .80, P(be=112, bd=112, ae=20, ad=20, expr="serio", agacha=26, olhar=(-.8, .2)), vira=-1, sem=3.0, anda=False)
    def f(cr, t, d):
        l.desenhar(cr, t, d); z.desenhar(cr, t, d); n.desenhar(cr, t, d); q = abs(sen(t * 11)); bola(cr, x(t) + 130 + 26 * q, 1650 - 40 * q, 50, t * 14); k = pop_(t, 11.70); k > 0 and (cr.save(), cr.translate(226, 690), cr.rotate(-.08), calendario_ontem(cr, 0, 0, .92 * k), cr.restore())
    return plano(RUA, [f], cam=R0, livre=True)


@pl(12.30, "janela_fecha:-19@12.34", "ov_sopro:-24@12.72~0.3", cortes=[(12.70, (540, 800, 1.5))])
def janela3():                                                                  # a minha abriu a janela e fez concha com as maos
    m = mae_na_janela(lambda t, d: 1600 + 300 * (1 - ek(t, 12.30, 12.42)), at((12.30, P(be=36, bd=36, ae=-60, ad=-60, expr="surpreso", olhar=(.3, .4))), (12.50, P(be=30, bd=112, ae=-50, ad=20, expr="bravo", olhar=(.5, .7), curva=6), .08), (12.72, P(**dict(MAOS_ROSTO, expr="bravo", olhar=(.3, .7), peito=1.4)), .10)), corar=lambda t, d: k01(t, 12.75, 12.98))
    def f(cr, t, d): m.desenhar(cr, t, d); t > T(12.78) and grito(cr, m, t, d, .75 + .25 * abs(sen(t * 22))); cr.save(); cr.translate(700, 1226); cr.rotate(.24); rrect(cr, -90, -70, 180, 160, 6, H("#FFF6DC"), lw=9); rrect(cr, -72, -52, 144, 130, 4, H("#FFF6DC"), lw=5); linha(cr, [(-72, -52), (72, -52)], H("#D9A441"), 8); cr.restore()                 # a pontinha do diploma, pra quem repara
    return plano(cen(janela_mae(lambda t: k01(t, 12.31, 12.39), f), "#6E5430", .8), [riscos(540, 870, T(12.35), .16, 14, 420, 620, (1, 1, 1), 20), papelada(540, 1250, T(12.35), 14, 760, ("#E2553F", "#F2879B", "#6DB56B"), 26, 1.0, 2.6)], cam=(540, 960, 1.0), livre=True)


def voa_nome(w, a, b, y, k, cor="#FFD84D", x0=-520, x1=1560, rot=-.05):
    """palavra que atravessa a rua feito pedra, com risco de vento atras."""
    def f(cr, t, d):
        u = k01(t, a, b)
        if not 0 < u < 1: return
        X_ = x0 + (x1 - x0) * u; [linha(cr, [(X_ - 420 - 60 * (i % 3), y - 110 + i * 44), (X_ - 760 - 90 * (i % 2), y - 110 + i * 44)], (1, 1, 1), 14) for i in range(6)]; letrao(cr, w, X_, y, k, rot + .02 * sen(t * 60), cor)
    return f


@pl(13.02, "impacto:-25@13.04", "whoosh:-26@13.05")
def nome_nino():                                                                # NINO sai da janela e cresce na direcao dele
    n = V(N, 700, 1700, 1.05, at((13.02, P(be=60, bd=60, ae=-40, ad=-50, expr="riso", olhar=(.8, .4))), (13.10, P(be=96, bd=96, ae=30, ad=30, expr="surpreso", olhar=(-.8, -.5), curva=-4), .06)), vira=1, sem=1.0, anda=False)
    def f(cr, t, d):
        mae_longe(cr, t, d); n.desenhar(cr, t, d); bola(cr, 880, 1650, 50, 2); u = ek(t, 13.02, 13.18); letrao(cr, "NINO", 400 + 60 * u, 720 + 230 * u, 260, -.10 + .03 * sen(t * 60), s=.2 + .8 * u)
        for i in range(5): linha(cr, [(452 + i * 36, 760 + i * 22), (512 + i * 58 * u, 840 + i * 40 * u)], (1, 1, 1), 10) if u < .9 else None
    return plano(RUA, [f], cam=R0, livre=True)


@pl(13.26, "impacto:-24@13.30", "asas_passaro:-26@13.36~0.2", "papel_amassa:-26@13.34")
def nome_augusto():                                                             # AUGUSTO passa e leva o jornal e o cabelo do seu Jair
    k = lambda t: k01(t, 13.36, 13.58); j = V(J, 560, 1700, 1.08, at((13.26, P(be=64, bd=64, ae=-96, ad=-96, frente=(True, True), expr="calmo", olhar=(0, .5))), (13.36, P(be=120, bd=120, ae=20, ad=20, expr="surpreso", olhar=(.6, -.4), inclina=16, curva=6), .06)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d):
        j.desenhar(cr, t, d); u = k(t)
        if u <= 0: rrect(cr, 380, 1250, 360, 220, 8, H("#F4F1EA"), lw=11); texto(cr, "JORNAL", 560, 1318, 62, B.LINHA); [linha(cr, [(410 + 170 * q, 1350 + i * 28), (550 + 170 * q, 1350 + i * 28)], H("#AEB4C0"), 8) for i in range(4) for q in (0, 1)]
        else: [(cr.save(), cr.translate(560 + (240 + 190 * i) * u, 1330 - (260 + 90 * (i % 3)) * u), cr.rotate(u * (5 + i)), rrect(cr, -100, -70, 200, 140, 6, H("#F4F1EA"), lw=10), [linha(cr, [(-76, -36 + q * 28), (76, -36 + q * 28)], H("#AEB4C0"), 7) for q in range(4)], cr.restore()) for i in range(4)]
    return plano(RUASG, [f, passaros(560, 5, 900, T(13.30), 1.1), voa_nome("AUGUSTO", 13.26, 13.56, 860, 230)], cam=R0, livre=True)


@pl(13.58, "janela_fecha:-22@13.66", "janela_fecha:-22@13.74", "janela_fecha:-22@13.82")
def nome_ferreira():                                                            # FERREIRA: a vizinhanca se esconde e fecha tudo
    LS = (CD, VD, VO, PRI, J, PR); ab = lambda t, i: 1 - k01(t, 13.62 + .035 * i, 13.69 + .035 * i)
    def quem(cr, t, i, x, y): L = LS[i]; s = .62; V(L, x, y + (330 if L["adulto"] else 210) * s, s, P(be=80, bd=80, ae=60, ad=60, expr="medo", olhar=(-.6, 0)), sombra=False, idle=0, anda=False, sem=1.0 + i).desenhar(cr, t, d_[0])
    d_ = [1.0]
    return plano(cen(predio68(ab, quem), "#6E4A42", .76), [voa_nome("FERREIRA", 13.58, 13.95, 900, 240, rot=.04)], cam=(540, 1000, 1.0), livre=True)


@pl(13.95, "impacto:-23@14.09", "ov_batida:-27@14.12")
def nome_silva():                                                               # DA SILVA! acerta as costas dele bem na hora do chute
    h = 14.09; n = V(N, lambda t, d: 752 + 34 * ek(t, h, h + .08), 1700, 1.0, at((13.95, P(be=70, bd=70, ae=-30, ad=-40, expr="riso", olhar=(.8, .5), inclina=6)), (h, P(be=140, bd=140, ae=30, ad=30, expr="surpreso", olhar=(0, 0), inclina=-12, curva=-8), .05)), vira=1, sem=1.0, anda=False, chuta=lambda t, d: (1, 200 * ek(t, 13.97, 14.12), -150 * ek(t, 13.97, 14.12)))
    def f(cr, t, d):
        n.desenhar(cr, t, d); bola(cr, 1000, 1652, 52, 1); u = min(1, max(0, (t + .001) / (T(h)))); e = max(0, t - T(h)); X_ = -480 + 744 * u - 24 * math.exp(-e * 9) * sen(e * 60) * (e > 0); [letrao(cr, w, X_ + dx_, yy, 128, -.06 + .05 * math.exp(-e * 8) * sen(e * 50)) for w, yy, dx_ in (("DA", 1140, 60), ("SILVA!", 1276, 0))]
    return plano(RUASG, [f, riscos(600, 1330, T(h), .2, 13, 90, 330, (1, 1, 1), 20)], cam=(570, 1270, 1.02), livre=True)


# ==================================================================== 4. Eu congelei no meio do gol. Com a perna pra cima
@pl(14.527, "rachadura:-19@14.66~0.6", "ov_sopro:-28@15.32~0.3", cortes=[(15.28, (440, 1190, 2.2))])
def sobe_gelo():                                                                # o gelo sobe do pe ate o cabelo
    q = congelado(480, 1700, 1.10, olhar=lambda t: (0, .9) if t < T(15.1) else (0, 0) if t < T(15.36) else (-.9, 0) if t < T(15.52) else (.9, 0), expr=lambda t: "medo" if t < T(15.1) else "surpreso", k=lambda t: ek(t, 14.62, 15.16))
    def bafo(cr, t, d): u = sen(k01(t, 15.30, 15.66) * 3.14); u > 0 and (ellipse(cr, 404, 1300, 84 * u, 52 * u, (1, 1, 1), stroke=False, alfa=.72))
    return plano(RUA, [q, lambda cr, t, d: bola(cr, 900, 1652, 52, 1), pisca([(300, 1500), (760, 1300), (330, 1180), (700, 1050)], T(15.14), .4, 46), bafo], cam=(560, 1270, 1.04), livre=True)


@pl(15.69, "ov_pisca:-60@15.7", "bola_quica:-60@15.7", "suspiro:-29@16.5", cortes=[(16.41, (500, 1220, 1.26))])
def atras_gol():                                                                # visto de tras da rede: o goleiro esperando um chute que nao vem
    l = V(LEO, lambda t, d: 330 + 40 * sen(t * 8), 1950, 1.55, P(be=108, bd=108, ae=26, ad=26, agacha=24), vira=1, sem=3.0, anda=False, costas=True); l2 = V(LEO, 690, 1700, 1.12, at((16.41, P(be=108, bd=108, ae=26, ad=26, expr="serio", agacha=26, olhar=(0, 0))), (16.56, P(be=20, bd=20, expr="serio", olhar=(-1, 0)), .10), (16.78, P(**dict(OMBROS, expr="pensativo", olhar=(0, 0))), .12)), sem=3.0, anda=False)
    def longe(cr, t, d):
        if t < T(16.41) - 1e-3: congelado(690, 1610, .74)(cr, t, d); bola(cr, 600, 1610, 38, 1); l.desenhar(cr, t, d)
        else: l2.desenhar(cr, t, d)
    return plano(cen(lambda cr, t, d: atras_do_gol(longe)(cr, t, d) if t < T(16.41) - 1e-3 else (rua68(cr, t, d, gol=690), congelado(236, 1650, .74, olhar=(1, 0))(cr, t, d), longe(cr, t, d)), "#4E4A6E", .80), [], cam=(540, 1250, 1.0), livre=True)


@pl(17.14, "plic:-26@17.36", "boing:-30@17.9~0.3", "ov_batida:-18@18.62", "chinelo:-24@18.70", cortes=[(17.68, R0), (18.58, (540, 1330, 1.12))])
def perna_cima():                                                               # a perna pra cima: os amigos tentam imitar e caem
    pe_ = congelado(10, 1650, 3.1)
    def gelo_(cr, t, d): u = ek(t, 17.16, 17.42); [poly(cr, [(200 + i * 84 - 24, 1096 - i * 72 + 21), (200 + i * 84 + 24, 1096 - i * 72 - 21), (200 + i * 84, 1096 - i * 72 + (150 + 70 * (i % 2)) * u)], H("#DDF4FF"), lw=9) for i in range(4)]
    b = lambda t: sen(t * 13); eq = lambda f: lambda t: P(be=104 + 26 * sen(t * 17 + f), bd=104 - 26 * sen(t * 17 + f), ae=20, ad=20, expr="serio", olhar=(0, .4), inclina=-8 + 7 * sen(t * 9 + f)); cai = lambda t: P(expr="tonto", be=74, bd=74, ae=10, ad=10, agacha=150 * ek(t, 18.58, 18.66))
    z = V(ZE, 214, lambda t, d: 1712, .88, lambda t: eq(0)(t) if t < T(18.58) - 1e-3 else cai(t), vira=-1, sem=2.0, anda=False, pulo=lambda t, d: 110 * sen(k01(t, 18.58, 18.72) * 3.14), chuta=lambda t, d: (1, 226 * ek(t, 17.70, 17.90) + 16 * b(t), -170 * ek(t, 17.70, 17.90) - 14 * b(t)) if t < T(18.58) - 1e-3 else None)
    l = V(LEO, 890, lambda t, d: 1712, .92, lambda t: eq(2)(t) if t < T(18.58) - 1e-3 else cai(t), vira=1, sem=3.0, anda=False, pulo=lambda t, d: 110 * sen(k01(t, 18.62, 18.76) * 3.14), chuta=lambda t, d: (1, 226 * ek(t, 17.74, 17.94) + 16 * b(t + .4), -170 * ek(t, 17.74, 17.94) - 14 * b(t + .4)) if t < T(18.58) - 1e-3 else None)
    def f(cr, t, d):
        if t < T(17.68) - 1e-3: fininho(pe_, .42)(cr, t, d); gelo_(cr, t, d)
        else: congelado(516, 1690, .74, olhar=lambda t: (-.9 if sen(t * 5) > 0 else .9, .2) if t < T(18.58) else (0, .8))(cr, t, d); z.desenhar(cr, t, d); l.desenhar(cr, t, d)
    return plano(RUASG, [f, poeira_pe(214, 1712, T(18.70), 8, 2.4), poeira_pe(890, 1712, T(18.74), 8, 2.4), estrelas_tonto(lambda t, d: (214, 1290), T(18.74), r=80), estrelas_tonto(lambda t, d: (890, 1300), T(18.78), r=80)], cam=(540, 960, 1.0), livre=True)


# ==================================================================== 5. O problema e que eu nao sabia qual das coisas ela tinha descoberto
@pl(19.256, "gaveta_fecha:-24@19.32", "gaveta_fecha:-23@19.44", "gaveta_fecha:-23@19.56", "gaveta_fecha:-23@19.68", "papel_amassa:-28@19.5", clima="dentro", cortes=[(19.71, (330, 1010, 1.6))])
def arquivo_():                                                                 # dentro da cabeca dele: um arquivo cheio de arte
    return plano(cen(lambda cr, t, d: arquivo(cr, t, d, k01(t, 19.28, 19.80)), "#3E3270", .8), [papelada(330, 500, T(19.40), 12, 900, ("#FFFFFF", "#FFF6DC"), 40, .8, 2.4), papelada(770, 500, T(19.52), 12, 900, ("#FFFFFF", "#FFF6DC"), 40, .8, 2.4)], cam=(540, 960, 1.0), livre=True)


_FOTOS = (("PUDIM", lambda c: pudim(c, 0, 90, .52), 300, 560, -.07), ("VASO", lambda c: vaso68(c, 0, 112, .36), 780, 540, .06), ("PROVA", lambda c: prova(c, 0, 4, .42), 290, 1100, .05), ("CONTROLE", lambda c: controle(c, 0, 0, .56, .5), 790, 1120, -.06))


@pl(20.0, "carimbo:-24@20.02", "carimbo:-24@20.14", "carimbo:-24@20.26", "carimbo:-24@20.38", "ov_batida:-19@20.60", clima="dentro")
def mural_():                                                                   # as provas do crime no mural. e no meio, a duvida
    def f(cr, t, d):
        for i, (w, g, x, y, r) in enumerate(_FOTOS):
            a = 20.02 + .12 * i; u = t - T(a); u > -.05 and foto_(cr, x, y, g, r + .10 * math.exp(-max(0, u) * 14) * sen(u * 50), 1.42 * (1 + 1.1 * max(0, -u / .05)), w)
        [linha(cr, [(540, 850), (x, y - 150)], H("#E2453B"), 8) for i, (_, _, x, y, _) in enumerate(_FOTOS) if t > T(20.50 + .03 * i)]; e = pop_(t, 20.58); e > 0 and (cr.save(), cr.translate(540, 850), cr.scale(e, e), cr.rotate(.08 * sen(t * 16)), circ(cr, 0, 0, 170, H("#FFF6DC"), lw=14), texto(cr, "?", 0, 92, 260, H("#C0432F")), cr.restore())
    return plano(cen(cortica, "#5E3A2A", .8), [f], cam=(540, 1030, 1.0), livre=True)


# ==================================================================== 6. Comecei pela mais fraca: fui eu que comi o ultimo pudim. Nao derreteu nada
@pl(20.925, "carimbo:-31@20.98", "carimbo:-30@21.10", "carimbo:-29@21.22", "carimbo:-28@21.34", "pop:-24@21.66", clima="dentro")
def fraca_():                                                                   # em fila, da menor pra maior: o dedo escolhe a menorzinha
    tam = (.62, .82, 1.0, 1.18); xs = (116, 318, 566, 868)
    def f(cr, t, d):
        rrect(cr, -320, 1240, 1740, 60, 8, H("#8A5238"), lw=11)
        for i, (w, g, _, _, _) in enumerate(_FOTOS):
            a = 20.98 + .12 * i; u = t - T(a)
            if u > -.06: s = tam[i]; h = 60 * abs(sen(max(0, t - T(21.64)) * 13)) * (i == 0) + 900 * max(0, -u / .06); foto_(cr, xs[i] + (4 * sen(t * 60) if i == 0 and t > T(21.4) else 0), 1236 - 212 * s - h, g, .03 * sen(i * 2.2) * (i > 0), s, w)
        k = ek(t, 21.36, 21.56); k > 0 and braco_entra(cr, -60 + 200 * k, 2050, 130, 1620 - 270 * k - 16 * abs(sen(max(0, t - T(21.64)) * 13)), N["camisa"], N["pele"], 130, .55, True)
    return plano(cen(cortica, "#5E3A2A", .8), [cen(f, "#241E38", .95)], cam=(540, 1000, 1.0), livre=True)


@pl(21.89, "porta_abre:-27@21.92~0.2", "colher_panela:-26@22.34", "racao:-25@22.40~0.3", "risadinha:-60@22.6", "pop:-28@22.80", clima="frio", cortes=[(22.57, (420, 1105, 1.72))])
def pudim_():                                                                   # de madrugada, na luz da geladeira, o ultimo pudim
    G_ = lambda t: 1 if t > T(22.57) - 1e-3 else .55 * k01(t, 22.36, 22.44)
    def p_(t):
        e = alcance(N, 1.18, -30, -270, -1, 1); m = alcance(N, 1.18, 90, -320 if not T(22.28) < t < T(22.50) else -500, 1, 1); return P(be=e[0], ae=e[1], bd=m[0], ad=m[1], frente=(True, True), expr="feliz" if t < T(22.28) else "calmo" if t < T(22.57) - 1e-3 else "riso" if t < T(22.84) else "surpreso", olhar=(.5, .6) if t < T(22.57) else (.9, 0), amassa=.05 * sen(t * 30) * (T(22.45) < t < T(22.80)))
    n = V(N, 370, 1700, 1.18, p_, vira=1, sem=1.0, anda=False, corar=lambda t, d: .8 * (t > T(22.57)))
    def f(cr, t, d):
        n.desenhar(cr, t, d); a, b = mao(cr, 1); linha(cr, [(a - 6, b + 26), (a + 6, b - 74)], B.LINHA, 20); linha(cr, [(a - 6, b + 26), (a + 6, b - 74)], H("#C9CED8"), 11); ellipse(cr, a + 8, b - 92, 22, 30, H("#C9CED8"), lw=7); circ(cr, a, b, 30, N["pele"], lw=8); e = mao(cr, -1); pudim(cr, e[0] + 26, e[1] + 4, .62, G_(t), t); circ(cr, e[0] - 10, e[1] + 12, 32, N["pele"], lw=8)
        if t > T(22.57) - 1e-3: x, y = n.cabeca(t, d)[:2]; [circ(cr, x + a_ * 1.18, y + b_ * 1.18, 9, H("#B5652A"), stroke=False) for a_, b_ in ((-34, 66), (40, 70), (16, 84), (-12, 80))]
    return plano(cen(cozinha_noite(lambda t: ek(t, 21.80, 21.99)), "#2A3058", .8), [f], cam=(520, 1190, 1.0), livre=True)


@pl(23.10, "plic:-24@23.12", "rachadura:-26@23.46~0.2")
def nada_a():                                                                   # nao derreteu nada: a unica gota congela no caminho
    y_ = lambda t: 1000 + 250 * k01(t, 23.14, 23.46) ** 1.5; q = congelado(430, 1700, 1.10, olhar=lambda t: (.8, -.6 + 1.3 * k01(t, 23.14, 23.46)) if t < T(23.62) else (0, 0), expr=lambda t: "feliz" if t < T(23.46) else "triste", neve=34)
    def gota(cr, t, d):
        y = y_(t)
        if t < T(23.46): linha(cr, [(800, 960), (800, y)], H("#9AD4F2"), 14); circ(cr, 800, y, 30, H("#7CC4F2"), lw=9); circ(cr, 792, y - 9, 8, (1, 1, 1), stroke=False)
        else: k = 1 + .3 * math.exp(-(t - T(23.46)) * 14); poly(cr, [(800 - 34 * k, 950), (800 + 34 * k, 950), (800, 1290)], H("#DDF4FF"), lw=11); linha(cr, [(790, 980), (796, 1150)], (1, 1, 1), 8); pisca([(838, 1010), (764, 1180), (846, 1240)], T(23.46), .4, 40)(cr, t, d)
    return plano(RUASG, [q, gota], cam=(560, 1180, 1.22), livre=True)


# ==================================================================== 7. Fui eu que quebrei o vaso. E colei com chiclete. Nada
@pl(23.887, "bola_chute:-23@23.98", "vaso:-23@24.40", "pedras_caem:-27@24.6~0.3", clima="dentro")
def vaso_():                                                                    # a bola dentro de casa: la se foi o vaso
    h = 24.38; n = V(N, 190, 1700, 1.08, at((23.887, P(be=70, bd=70, ae=-30, ad=-30, expr="riso", olhar=(.8, 0))), (h, P(be=60, bd=60, ae=40, ad=40, expr="surpreso", olhar=(.8, 0)), .06), (24.62, P(**dict(MAOS_ROSTO, expr="medo", olhar=(.8, .3))), .10)), vira=1, sem=1.0, anda=False, chuta=lambda t, d: (1, 200 * sen(min(1, max(0, (t - .02) / .34)) * 3.14), -110 * sen(min(1, max(0, (t - .02) / .34)) * 3.14)))
    def f(cr, t, d):
        u = k01(t, 23.98, h); v = max(0, t - T(h)); vaso68(cr, 560, 1288, .92, .05 * sen(t * 40) * (u > .8 and v <= 0), quebra=min(1, v / .42)); n.desenhar(cr, t, d)
        if v <= 0: bola(cr, 330 + 150 * u, 1620 - 560 * u, 52, t * 16) if u > 0 else bola(cr, 330, 1650, 52, 0)
        else: bola(cr, 480 + 700 * v, 1060 - 500 * v + 2100 * v * v, 52, t * 16)
    return plano(cen(sala68, "#3E6E64", .74), [f, riscos(540, 1090, T(h), .18, 14, 200, 360, (1, 1, 1), 22)], cam=(540, 1210, 1.0), livre=True)


@pl(24.92, "adesivo_plec:-24@25.0", "adesivo_plec:-24@25.18", "pop:-26@25.60", clima="dentro", cortes=[(25.30, (300, 1080, 1.7))])
def chiclete_():                                                                # remendado com chiclete rosa, torto
    k = lambda t: k01(t, 24.96, 25.24); L_ = lambda t: alcance(N, 1.16, 190 + 14 * sen(t * 26), -470 + 40 * sen(t * 13), 1, 1)
    n = V(N, 300, 1700, 1.16, lambda t: P(bd=L_(t)[0], ad=L_(t)[1], be=40, ae=-60, expr="serio" if t < T(25.2) else "feliz" if t < T(25.60) else "surpreso", olhar=(.8, -.1) if t < T(25.3) else (.5, .5), inclina=5), vira=1, sem=1.0, anda=False)
    def f(cr, t, d):
        vaso68(cr, 575, 1288, .92, .10 * sen(t * 11) * (.4 + .6 * math.exp(-t * 3)) + .05, colado=True); n.desenhar(cr, t, d); a, b = mao(cr, 1)
        if t < T(25.26): [linha(cr, [(a, b), (545 + i * 16, 1070 + i * 60)], H("#F78FB8"), 13) for i in range(3)]; circ(cr, a, b, 34, N["pele"], lw=8)
        x, y = n.cabeca(t, d)[:2]; r = 96 * ek(t, 25.28, 25.58); y += 86
        if 0 < r and t < T(25.60): circ(cr, x + 10, y + r * .3, r, H("#F78FB8"), lw=10); circ(cr, x - r * .3, y - r * .1, r * .2, (1, 1, 1), stroke=False, alfa=.8)
        elif t >= T(25.60): ellipse(cr, x + 6, y - 16, 104, 70, H("#F78FB8"), lw=10); [circ(cr, x + 6 + 110 * math.cos(q), y - 16 + 76 * sen(q), 20, H("#F78FB8"), lw=7) for q in (.4, 1.5, 2.6, 3.9, 5.4)]
    return plano(cen(sala68, "#3E6E64", .74), [f], cam=(540, 1210, 1.0), livre=True)


@pl(25.71, "puf_penas:-22@25.76")
def nada_b():                                                                   # nada. e ainda cai mais neve em cima
    q = congelado(500, 1700, 1.12, olhar=lambda t: (0, -1), expr="triste", neve=lambda t: 34 + 90 * ek(t, 25.74, 25.86))
    return plano(RUASG, [q, papelada(560, 860, T(25.76), 24, 700, ("#FFFFFF", "#E8F6FD"), 34, .8, 3.0)], cam=(560, 1200, 1.16), livre=True)



def grito(cr, a, t, d, k=1.0):
    """boca escancarada de quem berra (o rosto continua bravo)."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; y += 62 * s; circ(cr, x, y, 40 * s, a.L["pele"], stroke=False); ellipse(cr, x, y + 4 * s, 46 * s, 38 * s * k, H("#5A1B2A"), lw=8); ellipse(cr, x, y + 22 * s * k, 26 * s, 15 * s * k, H("#E2607A"), stroke=False); rrect(cr, x - 27 * s, y - 28 * s * k, 54 * s, 13 * s * k, 5, (1, 1, 1), stroke=False)


# ==================================================================== 8. Os meus amigos foram sentando em volta. O Leo trouxe pipoca
def de_costas(L, x0, x1, a, s=.96, y=1770, cor="#F2C230"):
    """chega andando com a cadeirinha e senta de costas pra gente, no segundo a."""
    q = V(L, lambda t, d: ate(x0, x1, a - .34, a - .04, True)(t) if False else x0 + (x1 - x0) * k01(t, a - .34, a - .04), y, s, lambda t: P(be=20, bd=20, agacha=78 * ek(t, a - .02, a + .08)), costas=True, vira=1 if x1 > x0 else -1, sem=2.0 + x1 * .01)
    def f(cr, t, d): q.desenhar(cr, t, d); cadeira(cr, x0 + (x1 - x0) * k01(t, a - .34, a - .04), y + 10 - 150 * (1 - ek(t, a - .10, a)), s * 1.12, cor)
    return f


@pl(26.027, "encaixe:-23@26.51", "encaixe:-23@26.86", "encaixe:-23@27.17", "passos:-31@26.1~0.9")
def plateia():                                                                  # um por um, eles sentam em volta do bloco como num cinema
    g = congelado(520, 1590, .78, olhar=lambda t: (-.9, .3) if t < T(26.62) else (-.4, .5) if t < T(26.95) else (.9, .3), expr="triste", neve=70)
    return plano(RUASG, [g, de_costas(ZE, -420, 90, 26.51, cor="#E2553F"), de_costas(LARA, -500, 330, 26.86, cor="#F2C230"), de_costas(PRI, 1500, 950, 27.17, cor="#7DBB6A")], cam=(540, 1290, 1.04), livre=True)


@pl(27.60, "encaixe:-24@27.78", "risadinha:-30@27.7")
def em_volta():                                                                 # o que o Nino ve de dentro do gelo: todo mundo olhando
    s_ = lambda i: lambda t: P(be=30, bd=30, ae=-70, ad=-70, frente=(True, True), agacha=78, expr=("feliz", "surpreso", "riso")[i], olhar=(.1 * sen(t * 5 + i), .1), inclina=(5, 0, -5)[i] * k01(t, 27.75, 27.95))
    a = [V(L, x, 1660, .98, s_(i), sem=4.0 + i, anda=False) for i, (L, x) in enumerate(((ZE, 200), (LARA, 540), (PRI, 880)))]; r = V(RAFA, lambda t, d: 1300 - 520 * ek(t, 27.62, 27.80), 1800, .82, lambda t: P(be=70, bd=70, agacha=130 * ek(t, 27.74, 27.84), expr="riso", olhar=(-.1, -.2)), vira=-1, sem=8.0)
    def cad(cr, t, d): [(rrect(cr, x - 130, 1330, 260, 230, 16, H(c), lw=10), [rrect(cr, x + l * 128 - 14, 1310, 28, 380, 6, H("#C9CED8"), lw=9) for l in (-1, 1)]) for x, c in ((200, "#E2553F"), (540, "#F2C230"), (880, "#7DBB6A"))]
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, gol=None, muro=True, cal=False), "#5E5372", .72), [cad] + a + [r, borda_gelada(lambda t: .62)], cam=(540, 1230, 1.06), livre=True)


@pl(28.10, "racao:-24@28.22~0.4", "chinelo:-28@28.2", "plic:-21@28.93", "pop:-26@29.06", cortes=[(28.75, (610, 1210, 1.35))])
def pipoca():                                                                   # o Leo chega com o balde e tenta dar uma pro Nino: bate no gelo
    x = lambda t: 1260 - 370 * ek(t, 28.12, 28.44) if t < T(28.75) - 1e-3 else 800; l = V(LEO, lambda t, d: x(t), 1712, 1.02, lambda t: P(be=(66 if t < T(28.75) - 1e-3 else 96), ae=(-60 if t < T(28.75) - 1e-3 else -6 + 10 * (T(28.93) < t < T(29.0))), bd=44, ad=-96, frente=(False, True), expr="riso" if t < T(28.95) else "surpreso", olhar=(-.8, -.1)), vira=-1, sem=3.0)
    g = congelado(370, 1700, 1.0, olhar=lambda t: (.8, .3) if t < T(28.95) else (.5, .3 + .7 * k01(t, 28.95, 29.2)), expr=lambda t: "feliz" if t < T(28.95) else "triste", neve=70)
    def f(cr, t, d):
        g(cr, t, d); l.desenhar(cr, t, d); bucket(cr, x(t) - 10, 1640, .92, .04 * sen(t * 20) * (t < T(28.5))); u = max(0, t - T(28.93)); [circ(cr, q[0], q[1], 24, l.L["pele"], lw=8) for q in [mao(cr, -1)] if False]
        if t < T(28.75) - 1e-3: [circ(cr, x(t) - 70 + 40 * i + 90 * i * k01(t, 28.40, 28.62), 1400 - 260 * sen(3.14 * k01(t, 28.40 + .04 * i, 28.70 + .04 * i)), 24, H("#FFF3C8"), lw=6) for i in range(-1, 3) if t > T(28.40 + .04 * i)]
        else: k = k01(t, 28.76, 28.93); X_, Y_ = (672 - 190 * k, 1270 - 110 * sen(3.14 * k) + 24 * k) if u <= 0 else (482 + 260 * u, 1294 - 420 * u + 2300 * u * u); circ(cr, X_, Y_, 26, H("#FFF3C8"), lw=7); circ(cr, X_ + 16, Y_ - 14, 18, H("#FFE08A"), lw=6); 0 < u < .1 and [linha(cr, [(482 + 40 * math.cos(q), 1294 + 40 * sen(q)), (482 + 92 * math.cos(q), 1294 + 92 * sen(q))], (1, 1, 1), 11) for q in (-2.6, -1.8, -1.0, -.2, .6, 1.4, 2.6)]
    return plano(RUASG, [f], cam=R0, livre=True)


# ==================================================================== 9. A prova de matematica ta embaixo do colchao. Nada
@pl(29.287, "giz_escreve:-25@29.50~0.14", "giz_escreve:-25@29.68~0.14", "giz_escreve:-25@29.86~0.14", "carimbo:-22@30.10", clima="dentro")
def prova_():                                                                   # a prova sendo corrigida: xis, xis, xis, dois
    n = lambda t: sum(t >= T(a) for a in (29.42, 29.56, 29.70, 29.86))
    def f(cr, t, d):
        k = n(t); prova(cr, 520, 850, 1.72, -.03, "2,0" if t > T(30.08) else "", k); i = min(3, k) if t < T(30.0) else 4; x, y = (806, 850 - 110 * 1.72 + i * 148 + 10 * sen(t * 40)) if i < 4 else (830 + 20 * sen(t * 30), 500)
        linha(cr, [(x + 6, y - 6), (x + 150, y + 190)], B.LINHA, 46); linha(cr, [(x + 6, y - 6), (x + 150, y + 190)], H("#E2453B"), 32); braco_entra(cr, 1420, 1900, x + 130, y + 190, H("#8E7CC9"), H("#EDBB97"), 150, .5)
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#B9804F", "#B9804F"), [linha(cr, [(-320, i * 260 - 60), (1420, i * 260 - 60)], H("#9C683F"), 9) for i in range(10)], [linha(cr, [((i * 397) % 1080 - 60, i * 130 + 20), ((i * 397) % 1080 + 90, i * 130 + 20)], H("#A87244"), 7) for i in range(15)], rrect(cr, 860, 1330, 260, 120, 20, H("#4FA3E3"), lw=9), rrect(cr, -60, 1500, 200, 420, 12, H("#F2C230"), lw=9)), "#4E3226", .8), [cen(f, "#241E38", .95)], cam=(540, 930, 1.0), livre=True)


@pl(30.33, "colher_panela:-60@30.4", "papel_amassa:-25@30.50", "queda_folhas:-60@30.8", "ov_batida:-20@30.93", "assobio_mao:-60@31.0", clima="dentro")
def colchao():                                                                  # enfia a prova embaixo do colchao e senta em cima, assobiando
    lev = lambda t: ek(t, 30.34, 30.46) * (1 - ek(t, 30.84, 30.93)); px = lambda t: 120 + 380 * ek(t, 30.46, 30.72)
    n = V(N, lambda t, d: 80 + 420 * k01(t, 30.74, 30.93), lambda t, d: 1640 - 370 * k01(t, 30.74, 30.93), 1.0, at((30.33, P(be=70, bd=84, ae=10, ad=0, expr="medo", olhar=(-.8, 0), inclina=12)), (30.74, P(be=100, bd=100, expr="surpreso", olhar=(.3, .5)), .06), (30.93, P(be=36, bd=36, agacha=78, expr="feliz", olhar=(.8, -.7)), .05)), vira=1, sem=1.0, anda=False, pulo=lambda t, d: 150 * sen(k01(t, 30.74, 30.93) * 3.14), amassa=lambda t, d: .16 * math.exp(-max(0, t - T(30.93)) * 12) * (t > T(30.93)))
    def f(cr, t, d):
        if t < T(30.90): cr.save(); cr.rectangle(-300, 0, 2000, 1476); cr.clip(); prova(cr, px(t), 1420, .52, 1.4); cr.restore()
        n.desenhar(cr, t, d)
        if t < T(30.74): e = (px(t) - 120, 1430); braco_entra(cr, 40, 1300, *e, N["camisa"], N["pele"], 92, .4)
    return plano(cen(quarto_colchao(lev), "#3A3668", .78), [f, poeira_pe(200, 1476, T(30.93), 7, 2.6), poeira_pe(900, 1476, T(30.95), 7, 2.6), lambda cr, t, d: t > T(31.0) and notas(640, 860, 4, "#FFF6DC", 260, 260)(cr, t, d)], cam=(540, 1180, 1.02), livre=True)


@pl(31.33, "racao:-28@31.40~0.3")
def nada3():                                                                    # a plateia: ninguem ve o gelo derreter
    s_ = lambda i: lambda t: P(be=30, bd=30, ae=-70, ad=-70, frente=(True, True), agacha=78, expr="serio", olhar=(0, -.2), cab=12 * sen((t - T(31.33)) * 22 + (.5 if i == 1 else 0)))
    a = [V(L, x, 1660, .98, s_(i), sem=4.0 + i, anda=False) for i, (L, x) in enumerate(((ZE, 200), (LEO, 540), (PRI, 880)))]
    def cad(cr, t, d): [(rrect(cr, x - 130, 1330, 260, 230, 16, H(c), lw=10), [rrect(cr, x + l * 128 - 14, 1310, 28, 380, 6, H("#C9CED8"), lw=9) for l in (-1, 1)]) for x, c in ((200, "#E2553F"), (540, "#F2C230"), (880, "#7DBB6A"))]
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, gol=None, muro=True, cal=False), "#5E5372", .72), [cad] + a + [lambda cr, t, d: bucket(cr, 540, 1640, .8), borda_gelada(lambda t: .70)], cam=(540, 1210, 1.22), livre=True)


# ==================================================================== 10. O controle da televisao nao sumiu. Eu esqueci ele no micro-ondas. Ligado. Nada!
def almofada(cr, x, y, r, cor, s=1.0): cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(s, s); rrect(cr, -120, -80, 240, 160, 40, H(cor), lw=11); linha(cr, [(-90, 0), (90, 0)], esc(H(cor), .15), 8); cr.restore()


@pl(31.824, "whoosh:-26@31.95", "whoosh:-26@32.18", "whoosh:-26@32.42", "ov_batida:-24@32.30", "monitor:-60@32.8", clima="dentro", cortes=[(32.76, (640, 860, 1.6))])
def procura_():                                                                 # o pai vira a sala do avesso atras do controle; a TV chiando
    cava, joga = P(be=66, bd=70, ae=-10, ad=-10, inclina=24, curva=10, expr="bravo", olhar=(.4, .8)), P(be=150, bd=140, ae=20, ad=20, inclina=-6, expr="bravo", olhar=(.2, .3)); q = V(PAI, 300, 1700, 1.0, at((31.824, cava), (31.95, joga, .07), (32.07, cava, .07), (32.18, joga, .07), (32.30, cava, .07), (32.42, joga, .07), (32.56, P(**dict(MAOS_ROSTO, expr="medo", olhar=(.8, 0))), .08)), vira=1, sem=1.0, anda=False)
    tapa = lambda t: alcance(PAI, 1.0, 222, -768 - 120 * abs(sen((t - T(32.76)) * 13)), 1, 1)                        # sem controle: tapa na TV
    p2 = V(PAI, 400, 1480, 1.0, lambda t: P(be=30, bd=tapa(t)[0], ae=-40, ad=tapa(t)[1], expr="bravo", olhar=(.9, .1), inclina=5), vira=1, sem=1.0, anda=False, sombra=False)
    def f(cr, t, d):
        if t < T(32.76) - 1e-3:
            q.desenhar(cr, t, d)
            for i, a in enumerate((31.95, 32.18, 32.42)): u = t - T(a); u > 0 and almofada(cr, 330 + (900, -500, 1300)[i] * u, 1060 - 1500 * u + 2600 * u * u, u * (9, -8, 11)[i], ("#4E8FC9", "#F2C230", "#E2703A")[i], 1 + 1.2 * u)
        else: p2.desenhar(cr, t, d)
    return plano(cen(sala_revirada, "#4A3A5E", .76), [f], cam=(540, 1200, 1.0), livre=True)


@pl(33.51, "carimbo:-20@33.58", "carimbo:-22@33.72", "chinelo:-29@34.0")
def cartaz():                                                                   # cartaz de procurado no poste, e o culpado do lado, de fininho
    n = V(N, lambda t, d: 1240 - 330 * ek(t, 33.72, 33.92) + 420 * k01(t, 34.10, 34.34), 1700, 1.02, at((33.51, P(be=16, bd=16, expr="calmo", olhar=(0, 0))), (33.92, P(be=16, bd=16, expr="surpreso", olhar=(-.8, -.6)), .06), (34.08, P(be=16, bd=16, expr="medo", olhar=(1, 0)), .06)), vira=-1, sem=1.0)
    def f(cr, t, d):
        procura(cr, t, d, bate_(t, 33.58, .5)); n.desenhar(cr, t, d); u = abs(sen(k01(t, 33.51, 33.86) * 6.28)); t < T(33.88) and (linha(cr, [(150 + 60 * u, 900 - 130 * u), (320 - 30 * (1 - u), 540 + 0 * u)], H("#A8683C"), 34) if False else None)
        k = 1 - k01(t, 33.80, 33.92); k > 0 and braco_entra(cr, -200, 1500, 230 - 300 * (1 - k), 640 - 60 * u, PAI["camisa"], PAI["pele"], 140, .5)
    return plano(cen(f, "#5E5372", .76), [folhas(7, -40, 1160, 560)], cam=(540, 1050, .95), livre=True)


@pl(34.33, "porta_abre:-28@34.40~0.2", "encaixe:-24@34.96", "gaveta_fecha:-23@35.22", "ov_buzz:-60@35.3", clima="dentro")
def troca():                                                                    # com o sanduiche numa mao, ele guarda o controle no micro-ondas
    A = 34.92; L_ = lambda t: alcance(N, 1.28, *((lambda u: (170 + 190 * u, -430 + 0 * u))(ek(t, 34.50, A)) if t < T(A + .06) else (200, -380)), 1, 1)
    n = V(N, 200, 1820, 1.28, lambda t: P(bd=L_(t)[0], ad=L_(t)[1], be=70, ae=-104 - 14 * (t > T(35.32)) * abs(sen(t * 14)), frente=(True, False), expr="calmo" if t < T(35.2) else "riso", olhar=(-.7, -.5) if t < T(35.2) else (-.3, .2), inclina=5 * k01(t, 34.5, A)), vira=1, sem=1.0, anda=False)
    def f(cr, t, d):
        fecha = t > T(35.22); microondas(cr, 664, 1424, .90, False, t, (lambda c: (c.scale(1, .62), controle(c, 0, -10, .62, 1.35))) if t > T(A) else None, not fecha); n.desenhar(cr, t, d); a, b = mao(cr, 1)
        if t < T(A): controle(cr, a + 20, b - 40, .74, .5); circ(cr, a, b, 34, N["pele"], lw=9)
        a, b = mao(cr, -1); cr.save(); cr.translate(a - 6, b - 20); cr.rotate(-.2); rrect(cr, -86, -34, 172, 30, 14, H("#E9B872"), lw=9); rrect(cr, -80, -8, 160, 14, 4, H("#7DBB6A"), lw=6); rrect(cr, -86, 4, 172, 28, 12, H("#D99A4E"), lw=9); cr.restore(); circ(cr, a, b + 8, 32, N["pele"], lw=9)
    return plano(cen(cozinha_mo, "#7A4A3A", .78), [f], cam=(520, 1180, 1.0), livre=True)


@pl(35.68, "ventilador:-28@35.70~0.9", "faisca:-24@36.02", "faisca:-23@36.30", "despertador:-60@36.4", clima="dentro")
def gira():                                                                     # o controle girando no prato, soltando faisca
    def dentro(c): t = tq[0]; c.scale(1, .55); c.rotate(t * 5); controle(c, 0, 0, .62, 0)
    tq = [0]
    def f(cr, t, d):
        tq[0] = t; microondas(cr, 540, 1424, 1.22, True, t, dentro, False, "00:0%d" % max(0, 3 - int((t) * 3.2)))
        for i, a in enumerate((36.02, 36.16, 36.30, 36.42, 36.52)):
            u = t - T(a)
            if 0 <= u < .12: X_, Y_ = 330 + 90 * (i % 3), 1230 - 60 * (i % 2); [linha(cr, [(X_ + 24 * math.cos(q), Y_ + 24 * sen(q)), (X_ + 74 * math.cos(q + .2), Y_ + 74 * sen(q + .2)), (X_ + 120 * math.cos(q - .1), Y_ + 120 * sen(q - .1))], H("#FFFFFF" if i % 2 else "#7CD8FF"), 12) for q in (.3, 1.5, 2.8, 4.0, 5.2)]
    return plano(cen(cozinha_mo, "#7A4A3A", .78), [f], cam=(540, 1110, 1.0), livre=True)


@pl(36.65, "ov_batida:-17@36.72", "impacto:-19@36.72", "vidro:-60@36.8", "fritura:-30@36.85~0.4", clima="dentro")
def ligado():                                                                   # bum: a porta abre, o controle derretido e a cara de fuligem
    h = 36.72; n = V(N, 214, 1820, 1.28, at((36.65, P(be=60, bd=60, expr="riso", olhar=(.6, 0))), (h, P(be=130, bd=130, ae=20, ad=20, expr="surpreso", olhar=(.6, .2), inclina=-9), .05), (36.98, P(be=22, bd=22, expr="surpreso", olhar=(0, 0)), .10)), vira=1, sem=1.0, anda=False)
    def f(cr, t, d):
        b = t > T(h); microondas(cr, 664, 1424, .90, not b, t, (lambda c: (c.scale(1, .8), controle(c, 10, -10, .72, 1.35, 1.0))) if b else (lambda c: controle(c, 0, 0, .5, 1.2)), b, "00:00"); b and [rrect(cr, 330 + 40 * i, 1000 + 60 * (i % 3), 70, 50, 12, H("#3C3A45"), stroke=False, alfa=.35) for i in range(6)]; n.desenhar(cr, t, d)
        if b: x, y = n.cabeca(t, d)[:2]; s = 1.28; [ellipse(cr, x + a * s, y + e * s, r * s, r * .72 * s, H("#3C3A45"), stroke=False, alfa=.62) for a, e, r in ((-72, 34, 28), (66, 44, 30), (-20, -52, 24), (40, -40, 18), (0, 88, 22))]
    return plano(cen(cozinha_mo, "#7A4A3A", .78), [f, estouro(600, 1250, T(h), .32, 330), fumaca(560, 1200, T(h), .36, 260, "#8A8794", 11), lambda cr, t, d: t > T(36.9) and vapor(214, 1010, T(36.9), 3, 150, 200, 22, H("#8A8794"))(cr, t, d)], cam=(520, 1180, 1.0), livre=True)


@pl(37.32, "rachadura:-19@37.38~0.3", "ov_corrida:-60@37.4")
def nada4():                                                                    # nada: o gelo ate engrossa, e os dois pulam pra tras
    u = lambda t: ek(t, 37.36, 37.46); l = V(LEO, lambda t, d: 850 + 50 * u(t), 1712, .92, lambda t: P(be=100 * u(t) + 20, bd=100 * u(t) + 20, expr="surpreso", olhar=(-.8, -.2), inclina=8 * u(t)), vira=-1, sem=3.0, anda=False, pulo=lambda t, d: 60 * sen(k01(t, 37.38, 37.54) * 3.14))
    return plano(RUASG, [lambda cr, t, d: congelado(400, 1700, 1.0, olhar=(0, 0), expr="medo", w=690 + 90 * u(t), h=750 + 90 * u(t), neve=70 + 50 * u(t))(cr, t, d), l, pisca([(160, 1200), (690, 1050), (240, 900)], T(37.40), .3, 50)], cam=R0, livre=True)


# ==================================================================== 11. Ja tinha gente na janela. A dona Cida tava anotando
@pl(37.885, "janela_fecha:-26@37.95~0.16", "janela_fecha:-26@38.12~0.16", "janela_fecha:-26@38.29~0.16", "janela_fecha:-26@38.46~0.16", "janela_fecha:-26@38.63~0.16", "vizinhos_oh:-30@38.90~0.4")
def predio_():                                                                  # as janelas abrem uma a uma: todo mundo quer ver
    LS = (J, VD, PRI, VO, LARA, PR); A = (37.93, 38.10, 38.27, 38.44, 38.61, 38.78); ORD = (3, 0, 4, 1, 5, 2); ab = lambda t, i: k01(t, A[ORD[i]], A[ORD[i]] + .07)
    def quem(cr, t, i, x, y): L = LS[i]; s = .66; u = ek(t, A[ORD[i]] + .03, A[ORD[i]] + .13); V(L, x + (-24 if i % 2 else 24) * k01(t, 38.94, 39.06) + 12 * sen(t * 6 + i * 1.9), y + (330 if L["adulto"] else 205) * s + 160 * (1 - u) - 20 * abs(sen(t * 8 + i * 1.3)), s, P(be=52, bd=52, ae=-70, ad=-70, frente=(True, True), expr=("surpreso", "riso", "surpreso", "serio", "surpreso", "riso")[i], olhar=(.5 if i % 2 == 0 else -.5, .8)), sombra=False, idle=.4, anda=False, sem=1.0 + i).desenhar(cr, t, 1.0)
    return plano(cen(predio68(ab, quem), "#6E4A42", .76), [], cam=(540, 1010, .96), livre=True)


@pl(39.38, "risco_caneta:-24@39.50~0.5", "ov_sopro:-60@40.0", "papel_amassa:-24@40.06~0.4", clima="dia", cortes=[(40.03, (540, 1330, .95))])
def cida_():                                                                    # a dona Cida anota tudo: a lista desce ate a rua
    def esc_(t): k = k01(t, 39.45, 40.0) * 4; i = min(3, int(k)); return alcance(CD, 1.30, -148 + 230 * (k - i if k < 4 else 1), -468 + 38 * i + 8 * sen(t * 60), 1, 1)
    c = V(CD, 540, 1610, 1.30, lambda t: P(be=58, ae=-92, bd=esc_(t)[0], ad=esc_(t)[1], frente=(True, True), expr="serio" if t < T(39.86) else "feliz", olhar=(.1, .8) if sen(t * 6) > -.4 else (.7, .7)), sombra=False, idle=.2, anda=False, sem=1.0)
    def f(cr, t, d):
        c.desenhar(cr, t, d); a, b = mao(cr, 1); cr.save(); cr.translate(500, 1150); cr.rotate(-.05); rrect(cr, -150, -110, 300, 210, 10, H("#4E8FC9"), lw=11); rrect(cr, -132, -100, 264, 190, 6, H("#FFFDF4"), lw=7); k = k01(t, 39.45, 40.0); [linha(cr, [(-108, -66 + i * 38), (-108 + 210 * min(1, max(0, k * 4 - i)), -66 + i * 38)], H("#3E5FA8"), 9) for i in range(4) if k * 4 > i]; cr.restore(); linha(cr, [(a - 30, b + 34), (a + 60, b - 96)], B.LINHA, 26); linha(cr, [(a - 30, b + 34), (a + 60, b - 96)], H("#E2553F"), 15); circ(cr, a, b, 36, c.L["pele"], lw=9)
    def lista(cr, t, d): t >= T(40.03) - 1e-3 and lista_cida(cr, 540, 1190, 1.02, 7, 160 + 900 * ek(t, 40.04, 40.42), t)
    return plano(cen(janela_mae(lambda t: 1.0, f, "#F2B6C0", "#7A5AA8"), "#6E4654", .8), [lista], cam=(540, 1010, 1.12), livre=True)


# ==================================================================== 12. Ai eu olhei pro lado: o meu pai tambem tava congelado, no portao, com um pastel na mao
@pl(40.965, "dedo_vidro:-23@41.40~0.4", "coracao:-60@41.9")
def olha_lado():                                                                # so os olhos conseguem virar, devagar, ate arregalar
    q = congelado(660, 2520, 3.0, olhar=lambda t: (0, .1) if t < T(41.10) else (-.5, 0) if t < T(41.30) else (-.5 + 1.5 * k01(t, 41.38, 41.80), 0), expr=lambda t: "triste" if t < T(41.38) else "serio" if t < T(41.86) else "surpreso", neve=0)
    def bafo(cr, t, d): u = sen(k01(t, 41.86, 42.24) * 3.14); u > 0 and ellipse(cr, 580, 1300, 150 * u, 96 * u, (1, 1, 1), stroke=False, alfa=.6)
    return plano(RUASG, [fininho(q, .45), bafo], cam=(540, 960, 1.0), livre=True)


def pai_no_gelo(x=540, y=1700, s=.98, w=600, h=900, expr="surpreso", olhar=(0, 0), **bl):
    """o pai pego no flagra: pe ante pe, pastel na mao, tudo dentro do gelo."""
    q = V(PAI, x, y - 16, s, lambda t: P(be=54, ae=-60, bd=74, ad=-98, frente=(False, True), expr=val(expr, t), olhar=val(olhar, t), inclina=5), vira=1, sem=1.0, idle=0, anda=False, sombra=False, chuta=(-1, 40, -70))
    def dentro(cr, t, d): q.desenhar(cr, t, d); a, b = mao(cr, 1); pastel(cr, a + 26, b - 34, .62, -.25, 1); circ(cr, a, b + 12, 30, PAI["pele"], lw=8)
    return gelado(dentro, x + 20, y, w, h, **bl)


def fundo_portao(cr, t, d):
    rua68(cr, t, d, gol=None, muro=True, cal=False); grade_portao(cr, 130, 1640, 230, 400, abre=.0); grade_portao(cr, 960, 1640, -230, 400, abre=.0)


@pl(42.20, "impacto:-20@42.24", "rachadura:-60@42.3", "plic:-26@43.62", cortes=[(43.15, (560, 1130, 2.1))])
def pai_gelo():                                                                 # do lado: o pai, congelado igualzinho
    g = pai_no_gelo(expr=lambda t: "surpreso" if t < T(43.28) else "vergonha", olhar=lambda t: (-.9, 0) if t < T(42.7) else (.2, 0) if t < T(43.28) else (-.9, .1) if t < T(43.62) else (.9, -.3), neve=60)
    return plano(cen(fundo_portao, "#5E5372", .74), [g, riscos(560, 1250, T(42.24), .18, 14, 420, 640, (1, 1, 1), 22), pisca([(330, 980), (800, 1120), (700, 1560)], T(42.4), .5, 44)], cam=(540, 1240, 1.04), livre=True)


@pl(44.05, "portao_range:-28@44.12~0.4", "latido:-28@44.72~0.2", cortes=[(44.66, (600, 1330, 1.22))])
def portao_():                                                                  # no portao: o cachorro da rua fareja o pastel
    x = lambda t: 1420 - 540 * k01(t, 44.10, 44.62)
    return plano(cen(fundo_portao, "#5E5372", .74), [pai_no_gelo(expr="vergonha", olhar=lambda t: (.9, .5) if t > T(44.4) else (-.6, 0), neve=60), lambda cr, t, d: cachorro(cr, x(t), 1720, .86, t, andar=t * 9 if t < T(44.62) else 0, expr="feliz", olhar=(.8, -.6), vira=-1, cheira=t > T(44.7), rabo=1.6)], cam=(540, 1160, .90), livre=True)


@pl(45.05, "respingo:-60@45.1", "adesivo_plec:-21@45.52", "grito_abafado:-60@45.7")
def pastel_gelo():                                                              # o pastel de perto; o cachorro lambe o gelo e a lingua gruda
    def f(cr, t, d):
        pastel(cr, 350, 850, 1.85, -.22, 1); circ(cr, 214, 980, 92, PAI["pele"], lw=20); rrect(cr, -320, 920, 460, 170, 60, PAI["camisa"], lw=20)
    def frio(cr, t, d): rrect(cr, -400, -400, 1090, 3000, 0, (.62, .86, .98), stroke=False, alfa=.20); linha(cr, [(690, -400), (690, 2600)], H("#2F6FA8"), 22); [poly(cr, [(a, -400), (a + 130, -400), (a - 170, 2400), (a - 300, 2400)], (1, 1, 1), stroke=False, alfa=.24) for a in (250, 500)]; pisca([(560, 640), (180, 720), (600, 1100)], 0, .5, 50)(cr, t, d)
    def cao(cr, t, d):
        u = k01(t, 45.12, 45.30); puxa = 90 * abs(sen((t - T(45.62)) * 12)) if t > T(45.62) else 0; hx, hy = cachorro(cr, 1300 - 90 * u + puxa, 1560, 2.1, t, expr="feliz" if t < T(45.52) else "surpreso", olhar=(.8, -.5) if t < T(45.52) else (.2, .1), vira=-1, rabo=1.6)[:2]
        k = ek(t, 45.34, 45.50); mx, my = hx - 100, hy + 146; q = [(mx, my), (mx + (640 - mx) * k * .6, my + 26 * k), (mx + (640 - mx) * k, my - 70 * k)]; k > 0 and (linha(cr, q, B.LINHA, 80), linha(cr, q, H("#F2879B"), 56), k > .9 and ellipse(cr, 636, my - 74, 40, 58, H("#F2879B"), lw=11))
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, gol=None, muro=True, cal=False), "#5E5372", .60, .10, (1, 1, 1)), [cen(f, "#241E38", .5), frio, cao], cam=(540, 960, 1.0), livre=True)


# ==================================================================== 13. Porque a minha vo tambem e mae
@pl(46.016, "ov_batida:-24@46.10", "ov_batida:-24@46.44", "impacto:-24@46.72")
def vo_grita():                                                                 # a vo na porta dela, gritando o nome inteiro do filho
    v = V(VO, lambda t, d: 250 + 6 * sen(t * 64) * (t > T(46.08)), 1700, 1.10, lambda t: P(**dict(MAOS_ROSTO, be=96, bd=96, expr="bravo", olhar=(.8, .1), curva=-4, inclina=4 + 3 * math.exp(-max(0, t - T(46.44)) * 9))), vira=1, sem=1.0, anda=False)
    def f(cr, t, d): v.desenhar(cr, t, d); grito(cr, v, t, d, .8 + .3 * abs(sen(t * 15))); [letrao(cr, w, x + 5 * sen(t * 57 + y), y + 5 * sen(t * 49 + x), k, r + .012 * sen(t * 38 + y), s=min(1, max(.01, bate_(t, a, .8, 22) if t >= T(a) else .01))) for w, x, y, k, r, a in (("JOÃO", 690, 560, 210, -.06, 46.10), ("CARLOS", 690, 790, 160, .03, 46.44), ("DA SILVA!", 740, 976, 118, -.04, 46.72)) if t >= T(a)]
    return plano(cen(portao_vo, "#6A5A4A", .76), [folhas(6, -40, 1160, 500), f], cam=(540, 1090, 1.0), livre=True)


@pl(46.99, "ov_corte:-60@47.2", "impacto:-20@47.35", "rachadura:-20@47.42~0.3")
def pai_congela():                                                              # e o pai, que vinha de fininho com o pastel, congela no portao
    h = 47.35; x = lambda t: 380 + 160 * k01(t, 46.99, h); q = V(PAI, lambda t, d: x(t), 1684, .98, lambda t: P(be=54, ae=-60, bd=74, ad=-98 - (24 if t < T(47.18) else 0), frente=(False, True), expr="feliz" if t < T(h) else "surpreso", olhar=(.6, 0) if t < T(h) else (-.9, 0), inclina=5), vira=1, sem=1.0, idle=0, anda=False, andar=lambda t, d: min(t, T(h)) * 7, sombra=False)
    def dentro(cr, t, d): q.desenhar(cr, t, d); a, b = mao(cr, 1); pastel(cr, a + 26, b - 34, .62, -.25, 1); circ(cr, a, b + 12, 30, PAI["pele"], lw=8)
    def nome(cr, t, d): u = k01(t, 47.08, h); 0 < u < 1 and letrao(cr, "DA SILVA!", -520 + 800 * u, 1010, 150, -.05)
    return plano(cen(fundo_portao, "#5E5372", .74), [gelado(dentro, lambda t: x(t) + 20, 1700, 600, 900, k=lambda t: ek(t, h, 47.66)), nome, riscos(420, 1110, T(h), .2, 12, 90, 320, (1, 1, 1), 20)], cam=(540, 1240, 1.04), livre=True)



# ==================================================================== 14. Sete confissoes depois, a minha mae chegou, com um papel da escola
@pl(47.81, *["plic:-27@%.2f" % (47.83 + .125 * i) for i in range(7)], clima="dentro")
def sete():                                                                     # uma por uma, contadas ate sete
    D = (("PUDIM", lambda c: pudim(c, 0, 90, .52)), ("VASO", lambda c: vaso68(c, 0, 112, .36)), ("PROVA", lambda c: prova(c, 0, 4, .42)), ("CONTROLE", lambda c: controle(c, 0, 0, .56, .5)), ("TINTA", lambda c: lata_tinta(c, -30, -6, .74)), ("CHUVEIRO", lambda c: chuveiro(c, 20, 10, .9)), ("BOLA", lambda c: bola(c, 0, 0, 92, .4)))
    FU = ("#F2C230", "#7DBB6A", "#E2703A", "#8E7CC9", "#4FA3E3", "#F2879B", "#E2553F"); at_ = lambda t: min(6, int(max(0, t - T(47.815)) / .125))
    def fundo(cr, t, d): i = at_(t); c = H(FU[i]); ceu_(cr, FU[i], FU[i]); [poly(cr, [(540, 900), (540 + 1700 * math.cos(a), 900 + 1700 * sen(a)), (540 + 1700 * math.cos(a + .26), 900 + 1700 * sen(a + .26))], esc(c, .10), stroke=False) for a in [q * .5236 + .1 * i for q in range(12)]]
    def f(cr, t, d):
        i = at_(t); u = t - T(47.815) - .125 * i
        for j in range(max(0, i - 2), i + 1): foto_(cr, 560 + 10 * (j % 3) - 10, 772 + 8 * (j % 2), D[j][1], (-.07, .05, -.03, .08, -.05, .04, -.02)[j], 2.5 * (1 + (.22 * math.exp(-u * 30) if j == i else 0)), D[j][0])
        k = 1 + .5 * math.exp(-u * 26); cr.save(); cr.translate(236, 400); cr.scale(k, k); circ(cr, 0, 0, 150, (1, 1, 1), lw=14); texto(cr, str(i + 1), 0, 84, 250, H("#C0432F")); cr.restore()
    return plano(cen(fundo, "#5E3A2A", .7), [f], cam=C0)


@pl(48.70, "noite_grilos:-29@48.72~0.4", "ronco:-28@48.85~0.3")
def anoitece():                                                                 # o tempo passa: o sol desce e a plateia dorme
    k = lambda t: ek(t, 48.72, 49.06)
    a = [V(ZE, 150, 1708, .96, P(be=20, bd=20, agacha=78, expr="sono", cab=14, inclina=6), sem=2.0, anda=False), V(LEO, 930, 1712, .96, P(be=40, bd=40, ae=-60, ad=-60, frente=(True, True), agacha=78, expr="sono", cab=-14, inclina=-6), sem=3.0, anda=False)]
    def cad(cr, t, d): [(rrect(cr, x - 128, 1380, 256, 226, 16, H(c), lw=10), [rrect(cr, x + l * 126 - 14, 1360, 28, 370, 6, H("#C9CED8"), lw=9) for l in (-1, 1)]) for x, c in ((150, "#E2553F"), (930, "#F2C230"))]
    def bal(cr, t, d): bucket(cr, 930, 1700, .62, 0, 0); [texto(cr, "Z", x + 40 * sen(q * 5) + 60 * q, 1110 - 210 * q, 60 + 70 * q, (1, 1, 1), contorno=B.LINHA, lw=14, alfa=1) if False else texto(cr, "Z", x + 40 * sen(q * 5) + 60 * q, 1110 - 210 * q, 60 + 70 * q, (1, 1, 1), contorno=B.LINHA, lw=14) for x in (230, 850) for q in [((t * 1.6 + i / 3 + x * .001) % 1) for i in range(3)]]
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=k(t), gol=None), "#6A4A5E", .72), [congelado(480, 1620, .84, olhar=(0, .4), expr="sono", neve=120), cad] + a + [bal], cam=R0, livre=True)


@pl(49.16, "chinelo:-20@49.27", "chinelo:-20@49.46", "impacto:-24@49.62", clima="poente", cortes=[(49.59, (540, 1240, 1.06))])
def chega_():                                                                   # os passos dela; e la esta ela, com a turma encolhida
    x = lambda t: 790 - 420 * k01(t, 49.16, 49.59); m1 = V(MAE, lambda t, d: x(t), 1690, 1.0, P(be=16, bd=16, expr="serio"), vira=-1, sem=1.0); m2 = V(MAE, 540, 1700, 1.10, at((49.59, P(be=52, bd=52, ae=-84, ad=-84, expr="serio", olhar=(0, 0))), (49.86, P(be=52, bd=52, ae=-84, ad=-84, expr="serio", olhar=(-.8, .4)), .08), (50.06, P(be=52, bd=52, ae=-84, ad=-84, expr="serio", olhar=(.8, .4)), .08)), sem=1.0, anda=False)
    med = lambda l: P(be=70, bd=70, ae=-112, ad=-112, frente=(True, True), expr="medo", olhar=(.9, -.4), inclina=-12, agacha=20); z = V(ZE, 196, 1708, .92, med(1), vira=1, sem=2.0, anda=False); l = V(LEO, 896, 1712, .92, med(-1), vira=-1, sem=3.0, anda=False)
    def f(cr, t, d):
        if t < T(49.59) - 1e-3: p = max(math.exp(-abs(t - T(a)) * 20) * (t >= T(a)) for a in (49.27, 49.46)); m1.desenhar(cr, t, d); [(circ(cr, X_, 1712 + 22 * (i % 3) - 46 * p * (1 + i % 2), 15, H("#FFF3C8"), lw=5), circ(cr, X_ + 13, 1702 + 22 * (i % 3) - 46 * p * (1 + i % 2), 11, H("#FFE08A"), lw=5)) for i, X_ in enumerate((332, 366, 452, 497, 566, 640, 668, 742))]
        else: cr.save(); cr.set_source_rgba(.25, .1, .25, .22); cr.new_path(); cr.move_to(440, 1704); cr.line_to(640, 1704); cr.line_to(980, 2500); cr.line_to(100, 2500); cr.close_path(); cr.fill(); cr.restore(); z.desenhar(cr, t, d); l.desenhar(cr, t, d); m2.desenhar(cr, t, d)
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=1.0, gol=None), "#6A4A5E", .72), [f], cam=(540, 1560, 2.5), livre=True)


@pl(50.23, "papel_amassa:-21@50.34", "vizinhos_oh:-30@50.62~0.3", "coracao:-24@51.10~0.5", clima="poente", cortes=[(51.08, (540, 960, 1.0))])
def papel_esc():                                                                # ela tira das costas um papel da escola; todo mundo estica o pescoco
    k = lambda t: ek(t, 50.28, 50.44); g = lambda t: alcance(MAE, 1.10, 60 + 90 * k(t), -470 - 150 * k(t), 1, 1); m = V(MAE, 430, 1700, 1.10, lambda t: P(be=52, ae=-84, bd=g(t)[0] if k(t) > .1 else 20, ad=g(t)[1] if k(t) > .1 else -30, expr="serio", olhar=(.7, -.1)), vira=1, sem=1.0, anda=False)
    est = lambda t: ek(t, 50.58, 50.74); z = V(ZE, 110, lambda t, d: 1760 - 60 * est(t), .92, lambda t: P(expr="surpreso", olhar=(.9, -.5), inclina=12 * est(t)), vira=1, sem=2.0, anda=False); l = V(LEO, 940, lambda t, d: 1790 - 90 * est(t), .92, lambda t: P(expr="surpreso", olhar=(-.6, -.9), inclina=8 * est(t)), vira=-1, sem=3.0, anda=False)
    olho = congelado(660, 2520, 3.0, olhar=lambda t: (.6 + .06 * sen(t * 50), -.2 + .05 * sen(t * 43)), expr="medo", neve=0)
    def f(cr, t, d):
        if t < T(51.08) - 1e-3:
            z.desenhar(cr, t, d); m.desenhar(cr, t, d); a, b = mao(cr, 1); k(t) > .1 and folha_escola(cr, a + 208 * (.4 + .6 * k(t)), b - 96, .55 * (.4 + .6 * k(t)), .05 + .04 * sen(t * 9)); circ(cr, a, b, 34, MAE["pele"], lw=8); l.desenhar(cr, t, d)
        else: fininho(olho, .45)(cr, t, d); u = k01(t, 51.16, 51.5); y = 830 + 260 * u; cr.save(); cr.translate(330, y); poly(cr, [(0, -52), (30, 6), (0, 34), (-30, 6)], H("#7CC4F2"), stroke=False); circ(cr, 0, 6, 30, H("#7CC4F2"), stroke=False); circ(cr, -9, 0, 8, (1, 1, 1), stroke=False); cr.restore()
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=1.0, gol=None), "#6A4A5E", .72), [f], cam=(540, 1240, 1.06), livre=True)


# ==================================================================== 15. E leu: "Nino Augusto Ferreira da Silva, primeiro lugar no concurso de redacao"
@pl(51.635, "papel_amassa:-24@51.70", "registro:-60@52", clima="poente")
def leu():                                                                      # ergue o papel, aperta os olhos e enche o peito pra ler
    e = lambda l: alcance(MAE, 1.5, l * 190, -440, l, 1); m = V(MAE, 540, 1900, 1.5, lambda t: P(be=e(-1)[0], ae=e(-1)[1], bd=e(1)[0], ad=e(1)[1], frente=(True, True), expr="serio" if t < T(51.95) else "bravo", olhar=(-.5 + 1.0 * k01(t, 51.70, 51.95) if t < T(51.95) else 0, .8), peito=1 + .5 * ek(t, 51.92, 52.14), cab=-5 * ek(t, 51.92, 52.14)), sem=1.0, anda=False)
    def f(cr, t, d): m.desenhar(cr, t, d); y = 1330 - 30 * ek(t, 51.92, 52.14); folha_escola(cr, 540, y, .80, .02 * sen(t * 8)); [(circ(cr, 540 + l * 300, y + 30, 46, MAE["pele"], lw=10), rrect(cr, 540 + l * 300 - (74 if l > 0 else -10), y + 4, 64, 34, 17, MAE["pele"], lw=8)) for l in (-1, 1)]
    return plano(TARDE, [f], cam=(540, 1120, 1.0), livre=True)


_NOMES = (("NINO", 52.18, 52.36), ("AUGUSTO", 52.52, 52.72), ("FERREIRA", 52.98, 53.22), ("DA SILVA", 53.60, 53.84))
@pl(52.18, *["impacto:-22@%.2f" % b for _, _, b in _NOMES], *["rachadura:-27@%.2f~0.2" % (b + .02) for _, _, b in _NOMES], clima="poente", cortes=[(52.98, (640, 1210, 1.9)), (53.58, (560, 1180, .92))])
def camada():                                                                   # cada nome bate no bloco e vira mais uma camada de gelo
    n = lambda t: sum(ek(t, b, b + .10) for _, _, b in _NOMES); e1, e2 = alcance(MAE, .94, -52, -420, -1, 1), alcance(MAE, .94, 204, -420, 1, 1); m = V(MAE, 150, 1700, .94, lambda t: P(be=e1[0], ae=e1[1], bd=e2[0], ad=e2[1], frente=(True, True), expr="bravo", olhar=(.6, .5)), vira=1, sem=1.0, anda=False, fala=1.0)
    bate = lambda t: max(math.exp(-(t - T(b)) * 12) if t >= T(b) else 0 for _, _, b in _NOMES)
    def f(cr, t, d):
        congelado(lambda t: 640 + 18 * bate(t), 1700, .96, olhar=lambda t: (-.8, 0), expr=lambda t: "medo", w=620 + 62 * n(t), h=700 + 58 * n(t), neve=60 + 22 * n(t), forte=1 + .16 * n(t))(cr, t, d); m.desenhar(cr, t, d); folha_escola(cr, 226, 1262, .36, -.05); [circ(cr, 226 + l * 128, 1280, 26, MAE["pele"], lw=7) for l in (-1, 1)]
        for w, a, b in _NOMES:
            u = k01(t, a, b)
            if 0 < u < 1: letrao(cr, w, 250 + 400 * u, 1090 - 70 * sen(u * 3.14) + 60 * u, 150 if len(w) < 8 else 128, -.05, s=.25 + .75 * u)
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=1.0, gol=None), "#6A4A5E", .72), [f] + [papelada(520, 1160, T(b), 9, 760, ("#FFFFFF", "#CFEAF7", "#9AD4F2"), 26, .6, 3.1) for _, _, b in _NOMES], cam=(520, 1240, 1.04), livre=True)


@pl(54.25, "tomada:-60@54.3", "coro_anjo:-30@54.50~0.6", "palmas:-60@54.6", clima="poente")
def podio_():                                                                   # primeiro lugar: um podio sobe do chao debaixo dele
    k = lambda t: ek(t, 54.28, 54.56); Y_ = lambda t: 1760 - 340 * k(t)
    def f(cr, t, d):
        cr.save(); cr.rectangle(-300, -300, 1700, 2060); cr.clip(); podio(cr, 540, 1760 + 340 * (1 - k(t)), 1.06); cr.restore(); congelado(506, Y_(t), .62, olhar=lambda t: (0, .9) if t < T(54.8) else (.7 * (1 if sen(t * 14) > 0 else -1), 0), expr="surpreso", neve=60)(cr, t, d)
    b = [V(L, x, 1712, .84, lambda t, l=l: P(be=30, bd=30, expr="surpreso" if t > T(54.4) else "medo", olhar=(l * .6, -.9)), vira=l, sem=2.0 + x * .01, anda=False) for L, x, l in ((ZE, 96, 1), (LEO, 984, -1))]
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=1.0, gol=None), "#6A4A5E", .72), [f] + b + [papelada(540, 900, T(54.60), 30, 900, ("#F2C230", "#FFE58A", "#E2553F", "#FFFFFF"), 26, 1.4, 3.14)], cam=(540, 1330, 1.0), livre=True)


@pl(55.17, "carimbo:-23@55.40", "carimbo:-23@55.86", "vizinhos_oh:-28@56.32~0.4", "racao:-24@56.55~0.4", clima="poente", cortes=[(56.30, None)])
def diploma_():                                                                 # era um diploma; a turma fica de queixo caido e a pipoca cai
    q = [V(L, x, 1700, .98, lambda t, i=i: P(be=30 if i != 1 else 44, bd=30 if i != 1 else 44, ae=0 if i != 1 else -80, ad=0 if i != 1 else -80, frente=(i == 1, i == 1), expr="surpreso", olhar=(0, -.7), curva=-5 * ek(t, 56.3, 56.4)), sem=3.0 + i, anda=False) for i, (L, x) in enumerate(((ZE, 200), (LEO, 540), (PRI, 880)))]
    def f(cr, t, d):
        if t < T(56.30) - 1e-3:
            y = 900 + 6 * sen(t * 5); [braco_entra(cr, 540 + l * 760, 1900, 540 + l * 420, y + 190, MAE["camisa"], MAE["pele"], 150, .5) for l in (-1, 1)]; diploma(cr, 540, y, 1.16 * (1 + .03 * math.exp(-max(0, t - T(55.40)) * 14)), -.015, k=1 + (t > T(55.38)) + (t > T(55.84))); [rrect(cr, 540 + l * 404 - 50, y + 150, 100, 56, 28, MAE["pele"], lw=10) for l in (-1, 1)]
            pisca([(220, 660), (850, 700), (300, 1180)], T(55.9), .4, 54)(cr, t, d)
        else:
            [a.desenhar(cr, t, d) for a in q]; r = 1.9 * ek(t, 56.50, 56.72); bucket(cr, 540 + 60 * r, 1560 + 40 * r, .74, r, 1 - .6 * k01(t, 56.55, 56.8)); u = t - T(56.55); u > 0 and [circ(cr, 660 + (60 + 46 * i) * u * 3, min(1690 - 10 * (i % 3), 1500 - 260 * u * (1 + i % 3) + 1900 * u * u), 24, H("#FFF3C8" if i % 3 else "#FFE08A"), lw=6) for i in range(9)]
    return plano(lambda cr, t, d: (cen(raios("#6A5AA8", "#7C6BC0", 540, 900), "#3A2E5E", .8) if t < T(56.30) - 1e-3 else TARDE)(cr, t, d), [f], cam=lambda t, d: C0 if t < T(56.30) - 1e-3 else (540, 1290, 1.06), livre=True)


# ==================================================================== 16. Ela nao tava brava. Ela tava lendo o diploma
@pl(56.889, "papel_amassa:-26@57.42", "magia_sobe:-60@57.7", clima="poente")
def nao_brava():                                                                # atras do papel os olhos pareciam bravos; ele desce e e orgulho
    k = lambda t: ek(t, 57.40, 57.66); e = lambda l, t: alcance(MAE, 2.05, l * 410, -930 + 500 * k(t), l, 1); m = V(MAE, 540, 2160, 2.05, lambda t: P(be=e(-1, t)[0], ae=e(-1, t)[1], bd=e(1, t)[0], ad=e(1, t)[1], expr="bravo" if t < T(57.44) else "feliz", olhar=(0, .2)), sem=1.0, anda=False, idle=0, sombra=False, corar=lambda t, d: k(t))
    def f(cr, t, d):
        fininho(m, .55)(cr, t, d); y = 1210 + 500 * k(t); folha_escola(cr, 540, y, 1.24, .01 * sen(t * 6)); [rrect(cr, 540 + l * 440 - 56, y - 30, 112, 66, 33, MAE["pele"], lw=11) for l in (-1, 1)]
        if k(t) > .5: x, yy = m.cabeca(t, d)[:2]; [(circ(cr, x + l * 78, yy + 6, 15, (1, 1, 1), stroke=False)) for l in (-1, 1)]; pisca([(x - 250, yy - 60), (x + 256, yy + 40)], T(57.6), .4, 60)(cr, t, d)
    return plano(TARDE, [f], cam=C0, livre=True)


@pl(58.0, "vento:-60@58", "risadinha:-60@58.2", clima="dia", cortes=[(58.77, (450, 1170, 1.9))])
def lendo():                                                                    # ontem, por dentro da janela: era o diploma na mao dela
    e, g = alcance(MAE, 1.16, 350, -440, 1, 1), alcance(MAE, 1.16, 20, -430, -1, 1); m = V(MAE, 300, 1730, 1.16, lambda t: P(bd=e[0], ad=e[1], be=g[0], ae=g[1], frente=(True, True), expr="riso", olhar=(.7, .5), inclina=3 + 2 * sen(t * 9)), vira=1, sem=1.0, anda=False, fala=1.0)
    def f(cr, t, d):
        m.desenhar(cr, t, d); diploma(cr, 476, 1268, .46, -.05 + .02 * sen(t * 7)); [circ(cr, 476 + l * 172, 1296 - l * 8, 28, MAE["pele"], lw=8) for l in (-1, 1)]; cr.save(); cr.translate(190, 560); cr.rotate(-.06); calendario_ontem(cr, 0, 0, .74); cr.restore()
        u = k01(t, 58.10, 58.70); [letrao(cr, "NINO!", 720 + 150 * u, 900 - 90 * u, 120, -.06, s=.4 + .6 * u) for _ in (0,) if 0 < u < 1 and t < T(58.77)]
    return plano(cen(dentro_janela, "#7A4A3A", .78), [f], cam=(540, 1150, 1.0), livre=True)


# ==================================================================== 17. O gelo derreteu na hora. Eu ri. O Leo riu. Ela nao
def cacos(x, y, ini, n=22, forca=1100):
    """pedacos do bloco voando."""
    def f(cr, t, d):
        u = t - ini
        if not 0 < u < 1.0: return
        for i in range(n): h = sen(i * 12.9) * 43758.5 % 1; g = sen(i * 78.2) * 24634.6 % 1; a = -3.0 + 2.9 * i / n + .2 * h; v = forca * (.5 + .6 * g); X_, Y_ = x + (h - .5) * 380 + v * math.cos(a) * u, y - 300 * g + v * sen(a) * u + 1900 * u * u; r = 34 + 60 * h; cr.save(); cr.translate(X_, Y_); cr.rotate(i + u * (5 - 10 * h)); poly(cr, [(-r, -r * .5), (r * .3, -r), (r, r * .2), (-r * .1, r)], H(("#DDF4FF", "#9AD4F2", "#BFE6F7")[i % 3]), lw=8); cr.restore()
    return f


@pl(59.466, "rachadura:-20@59.56~0.4", "vaso:-24@60.11", "respingo:-28@60.18", "bola_chute:-27@60.22", clima="poente")
def estoura():                                                                  # racha, estoura, e o chute que tinha parado ontem termina
    h = 60.11; q = congelado(440, 1700, 1.06, olhar=lambda t: (.8, .2), expr=lambda t: "surpreso" if t < T(59.8) else "feliz", neve=lambda t: 90 * (1 - k01(t, 59.6, 59.9)), racha=lambda t: k01(t, 59.52, 60.05), poca=lambda t: k01(t, 59.6, 60.1))
    n = V(N, lambda t, d: 440 + 40 * ek(t, h, 60.3), 1674, 1.06, lambda t: P(be=122, bd=118, ae=26, ad=22, inclina=-12 + 16 * ek(t, 60.20, 60.36), expr="riso", olhar=(.8, .1)), vira=1, sem=1.0, anda=False, chuta=lambda t, d: (1, 262, -196) if t < T(60.14) else (1, 230 - 60 * k01(t, 60.3, 60.6), -40 - 90 * sen(k01(t, 60.14, 60.5) * 3.14)))
    def f(cr, t, d):
        if t < T(h): q(cr, t, d); bola(cr, 900, 1652, 52, 1)
        else: ellipse(cr, 500, 1712, 440, 40, H("#9AD4F2"), lw=6, alfa=.85); n.desenhar(cr, t, d); u = max(0, t - T(60.20)); X_, Y_ = 900 + 900 * u, 1652 - 1300 * u + 900 * u * u; bola(cr, X_, Y_, max(16, 52 - 50 * u), t * 18)
    return plano(TARDE, [f, cacos(500, 1500, T(h)), estouro(500, 1300, T(h), .28, 420, ("#FFFFFF", "#DDF4FF", "#9AD4F2", "#FFE58A")), gotas(500, 1500, T(h), 14, 900, .6, tam=20, sai=.2)], cam=(560, 1280, 1.0), livre=True)


@pl(60.83, "bola_chute:-60@60.9", "impacto:-22@60.98", "vizinhos_oh:-60@61", "festa_amb:-27@61.02~0.5", clima="poente")
def golaco():                                                                   # visto de tras da rede: a bola entra
    h = 60.98; l = V(LEO, lambda t, d: 330 - 120 * k01(t, 60.95, 61.1), 1950, 1.5, lambda t: P(be=130, bd=130, ae=10, ad=10, inclina=-30 * ek(t, 60.94, 61.06), agacha=16), vira=1, sem=3.0, anda=False, costas=True); n = V(N, 640, 1610, .74, lambda t: P(**dict(BRACOS_CIMA, expr="riso")) if t > T(h) else P(be=60, bd=60, expr="riso", olhar=(0, 0)), sem=1.0, anda=False, pulo=lambda t, d: 90 * abs(sen(max(0, t - T(h)) * 10)))
    def q(cr, t, d): n.desenhar(cr, t, d); ellipse(cr, 620, 1622, 210, 20, H("#9AD4F2"), lw=5, alfa=.8); l.desenhar(cr, t, d)
    def b(cr, t, d):
        u = k01(t, 60.83, h); X_, Y_ = 640 + 110 * u, 1560 - 640 * u; e = max(0, t - T(h)); bola(cr, X_, Y_ + 900 * e * e * 2, 26 + 96 * u, t * 10)
        if e < .3 and u >= 1: [linha(cr, [(X_ + 150 * math.cos(a), Y_ + 150 * sen(a)), (X_ + (230 + 300 * e) * math.cos(a), Y_ + (230 + 300 * e) * sen(a))], (1, 1, 1), 16) for a in [i * .628 for i in range(10)]]
    return plano(cen(atras_do_gol(q, 1.0), "#5E4A5E", .80), [b, papelada(540, 500, T(h), 26, 800, ("#F2C230", "#FFFFFF", "#E2553F", "#4FA3E3"), 24, 1.2, 3.14)], cam=(540, 1180, 1.0), livre=True)


@pl(61.55, "risadinha:-24@61.62~0.4", clima="poente")
def ri1():                                                                      # eu ri
    r = lambda t: abs(sen(t * 17)); n = V(N, 540, 1960, 1.62, lambda t: P(be=44, bd=44, ae=-96, ad=-96, frente=(True, True), expr="riso", inclina=5 * sen(t * 8.5), curva=6 * r(t)), sem=1.0, anda=False, pulo=lambda t, d: 24 * r(t), corar=1.0)
    p = V(PAI, 150, 1700, .84, lambda t: P(be=30, bd=74, ad=-104 - 10 * r(t), frente=(False, True), expr="riso", olhar=(.8, 0)), vira=1, sem=2.0, anda=False, pulo=lambda t, d: 14 * r(t + .1))
    def f(cr, t, d): p.desenhar(cr, t, d); a, b = mao(cr, 1); pastel(cr, a + 22, b - 28, .54, -.25, 2); circ(cr, a, b + 10, 26, PAI["pele"], lw=7); n.desenhar(cr, t, d); x, y = topo(n, t, d); [poly(cr, [(x + q - 26, y + 34), (x + q + 22, y + 26), (x + q + 8, y - 18)], H("#DDF4FF"), lw=7) for q in (-70, 60)]
    return plano(TARDE, [f, gotas(540, 1170, T(61.58), 8, 620, .7, tam=16, sai=.42)], cam=(500, 1230, 1.0), livre=True)


@pl(62.12, "risadas_criancas:-25@62.20~0.6", "racao:-60@62.3", clima="poente")
def ri2():                                                                      # o Leo rola de rir em cima da pipoca
    r = lambda t: sen(t * 15); l = V(LEO, 540, 1690, 1.24, lambda t: P(be=50, bd=50, ae=-104, ad=-104, frente=(True, True), agacha=150, expr="riso", inclina=10 * r(t), curva=5 * abs(r(t)), cab=6 * r(t)), sem=3.0, anda=False, amassa=lambda t, d: .05 * r(t * 2), corar=1.0); z = V(ZE, 170, 1690, .92, lambda t: P(be=60, ae=-110, bd=90, ad=0, dedo=(False, True), frente=(True, False), expr="riso", olhar=(.8, .2), inclina=5 * r(t + .2)), vira=1, sem=2.0, anda=False)
    def f(cr, t, d): z.desenhar(cr, t, d); bucket(cr, 900, 1690, .8, 1.5, .0); l.desenhar(cr, t, d); [circ(cr, 300 + i * 74, 1716 - 26 * abs(sen(t * 15 + i * 1.3)) + 10 * (i % 2), 22, H("#FFF3C8" if i % 3 else "#FFE08A"), lw=6) for i in range(9)]
    return plano(TARDE, [f], cam=(540, 1290, 1.10), livre=True)


@pl(63.0, "noite_grilos:-27@63.05~0.6", "disco_risca:-26@63.0~0.2", clima="poente")
def ela_nao():                                                                  # ela nao: o silencio, e as risadas morrendo do lado
    m = V(MAE, 540, 1840, 1.34, lambda t: P(be=52, bd=52, ae=-84, ad=-84, expr="serio", olhar=(-.8, .3) if t < T(63.32) else (.8, .3) if t < T(63.55) else (0, 0)), sem=1.0, anda=False)
    a = [V(L, x, 1730, .84, lambda t, i=i, l=l: P(be=44, bd=44, ae=-96, ad=-96, frente=(True, True), expr="riso" if t < T(63.18 + .22 * i) else "medo", olhar=(l * .8, -.3), curva=5 * abs(sen(t * 17)) * (t < T(63.18 + .22 * i))), vira=l, sem=2.0 + i, anda=False) for i, (L, x, l) in enumerate(((N, 130, 1), (LEO, 955, -1)))]
    return plano(TARDE, a + [m, folhas(5, 0, 1080, 500)], cam=(540, 1230, 1.0), livre=True)


# ==================================================================== 18. "Que vaso?"
@pl(63.854, "ov_corte:-60@63.9", "boing:-60@64", "ov_batida:-22@64.22", clima="poente", cortes=[(64.18, (540, 1200, 1.0))])
def que_vaso():                                                                 # a sobrancelha sobe; e o vaso colado aparece na mao dela
    a = V(MAE, 540, 2790, 3.1, lambda t: P(expr="serio" if t < T(63.98) else "pensativo", olhar=(0, .1), cab=-4 * ek(t, 63.98, 64.06)), sem=1.0, anda=False, idle=0, sombra=False, fala=1.0)
    e = alcance(MAE, 1.3, 250, -560, 1, 1); b = V(MAE, 400, 1830, 1.3, lambda t: P(be=52, ae=-84, bd=e[0], ad=e[1] + 5 * math.exp(-(t - T(64.18)) * 9), expr="bravo", olhar=(-.1, .3)), vira=1, sem=1.0, anda=False, fala=1.0)
    def f(cr, t, d):
        if t < T(64.18) - 1e-3: cr.save(); cr.translate(540, 960); cr.translate(-540, -1200); fininho(a, .45)(cr, t, d); cr.restore()
        else: b.desenhar(cr, t, d); x, y = mao(cr, 1); vaso68(cr, x + 30, y + 16, .92, .05 + .05 * math.exp(-(t - T(64.18)) * 8) * sen(t * 40), colado=True); circ(cr, x, y + 10, 40, MAE["pele"], lw=9)
    return plano(TARDE, [f], cam=(540, 1200, 1.0), livre=True)


# ==================================================================== 19. E ai ela falou o meu nome inteiro de novo
@pl(64.666, "ov_corrida:-24@64.70~0.6", "disco_risca:-60@64.7", clima="poente", cortes=[(65.18, (560, 1230, 1.9))])
def foge():                                                                     # eu saio correndo, olhando pra tras
    x = lambda t: 230 + 400 * k01(t, 64.70, 65.47); n = V(N, lambda t, d: x(t), 1700, 1.05, lambda t: P(be=70, bd=70, ae=-70, ad=-70, expr="medo", olhar=(-.9, -.2) if sen((t - T(64.7)) * 12) > -.3 else (.8, 0), inclina=10), vira=1, corre=1.0, sem=1.0, idle=.2)
    def vento_(cr, t, d): [linha(cr, [(x(t) - 190 - 60 * (i % 3) - 30 * sen(t * 30 + i), 1240 + i * 84), (x(t) - 420 - 90 * (i % 2), 1240 + i * 84)], (1, 1, 1), 13) for i in range(6)]
    return plano(TARDE, [vento_, poeira_pe(300, 1706, T(64.72), 8, 2.6), poeira_pe(480, 1706, T(65.0), 8, 2.4), n, lambda cr, t, d: gotas(n.cabeca(t, d)[0] - 60, n.cabeca(t, d)[1] - 40, T(65.18), 6, 520, .5, tam=15, sai=.3)(cr, t, d)], cam=R0, livre=True)


@pl(65.47, "ov_sopro:-20@65.49", clima="poente")
def inala():                                                                    # ela puxa o ar: bone, pipoca e diploma vao junto
    k = lambda t: ek(t, 65.49, 65.76); m = V(MAE, 540, 760 + 610 * 2.3, lambda t, d: 2.3 + .10 * k(t), P(expr="bravo", olhar=(.6, .2)), anda=False, sombra=False, sem=1.0, idle=0, corar=lambda t, d: .7 * k(t))
    def ar(cr, t, d):
        for i in range(16):
            h = sen(i * 91.7) * 43758.5 % 1; g = sen(i * 47.3) * 24634.6 % 1; u = min(1, max(0, (t - T(65.49)) / .28 * (.8 + .5 * h) - g * .25)); a = 6.283 * i / 16 + .2; R = (980 + 200 * g) * (1 - u) ** 1.4 + 20; X_, Y_ = 540 + R * math.cos(a), 960 + R * sen(a) * 1.1
            if 0 < u < .97: linha(cr, [(540 + (R + 60) * math.cos(a), 960 + (R + 60) * sen(a) * 1.1), (540 + (R + 170 * (1 - u)) * math.cos(a), 960 + (R + 170 * (1 - u)) * sen(a) * 1.1)], (1, 1, 1), 9); z = 1 - .6 * u; circ(cr, X_, Y_, 30 * z, H("#FFF3C8" if i % 3 else "#FFE08A"), lw=6); circ(cr, X_ + 18 * z, Y_ - 14 * z, 20 * z, H("#FFF3C8"), lw=5)
        u = k01(t, 65.50, 65.76)
        if u < .97: cr.save(); cr.translate(1000 - 440 * u, 1500 - 520 * u); cr.rotate(-1 + 5 * u); cr.scale(1.3 * (1 - .75 * u), 1.3 * (1 - .75 * u)); cr.new_path(); cr.arc(0, 0, 100, 3.14, 6.28); cr.close_path(); B.fill_stroke(cr, H("#C9622E"), lw=11); rrect(cr, 40, -14, 130, 30, 14, H("#A84E22"), lw=10); cr.restore()
    return plano(raios("#F2A05A", "#E88A4E", 540, 960), [fininho(m, .5), ar], cam=C0)


@pl(65.77, "impacto:-20@65.80", "asas_passaro:-26@65.9~0.2", clima="poente")
def nome_todo():                                                                # o nome inteiro de uma vez, atravessando a rua
    u = lambda t: k01(t, 65.77, 66.02)
    def f(cr, t, d):
        for i, (w, k) in enumerate((("NINO", 230), ("AUGUSTO", 190), ("FERREIRA", 180), ("DA SILVA!", 176))): letrao(cr, w, -260 + 760 * u(t) + 26 * i, 560 + i * 232, k, -.05 + .02 * sen(t * 60 + i)); [linha(cr, [(-700 + 760 * u(t) - 40 * q, 520 + i * 232 + q * 40), (-980 + 760 * u(t), 520 + i * 232 + q * 40)], (1, 1, 1), 13) for q in range(2)]
    z = V(ZE, 860, 1712, .92, lambda t: P(**dict(TAPA_BOCA, expr="medo", agacha=90 * ek(t, 65.80, 65.88), olhar=(-.8, -.6))), vira=-1, sem=2.0, anda=False)
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=1.0, gol=None), "#6A4A5E", .72), [z, passaros(700, 5, 700, T(65.80), 1.2), f], cam=(540, 1130, 1.0), livre=True)


@pl(66.01, "impacto:-18@66.14", "rachadura:-20@66.18~0.3", "saco_arrasta:-60@66.8", "chinelo:-27@66.5", "chinelo:-27@66.66", clima="poente")
def gelou_de_novo():                                                            # congelado de novo; o Leo ja vem empurrar: volta pro comeco
    h = 66.14; x = lambda t: 420 + 244 * k01(t, 66.01, h); n = V(N, lambda t, d: x(t), 1680, .98, P(be=70, bd=70, ae=-70, ad=-70, expr="medo", olhar=(-.9, 0), inclina=10), vira=1, corre=1.0, sem=1.0, idle=0); g = congelado(664, 1706, .98, olhar=lambda t: (-.9, .15) if t < T(66.7) else (0, .1) if t < T(66.86) else (-.9, .15), k=lambda t: ek(t, h, 66.40), neve=lambda t: 26 * ek(t, 66.42, 66.6))
    bx = lambda t: 98 - 560 * (1 - k01(t, 66.42, 66.84)); l = V(LEO, lambda t, d: bx(t), 1716, .92, lambda t: P(be=76 * ek(t, 66.70, 66.90) + 20, bd=82 * ek(t, 66.70, 66.90) + 20, ae=8, ad=4, expr="bravo" if t > T(66.75) else "serio", olhar=(.9, 0), inclina=13 * ek(t, 66.70, 66.90), curva=5), vira=1, sem=1.0)
    def f(cr, t, d):
        if t < T(h): n.desenhar(cr, t, d)
        else: g(cr, t, d)
        u = k01(t, 66.01, h); u < 1 and letrao(cr, "SILVA!", -320 + 560 * u, 1240, 180, -.06)
    return plano(cen(lambda cr, t, d: rua68(cr, t, d, tarde=max(0, 1 - k01(t, 66.5, 67.0)), gol=None), "#6A4A5E", .72), [f, riscos(420, 1300, T(h), .2, 13, 90, 340, (1, 1, 1), 20), l], cam=R0, livre=True)



def gera():
    from pathlib import Path
    PA.grava("vivo68", "N68-o-nome-inteiro.ep", Path(EP).name, [("id: N68\n", "id: N68V\n"), ("saida: N68-", "saida: N68V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 62\n", "regra: 62\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N68/tempos.json", "N68V3")


if __name__ == "__main__": gera()
