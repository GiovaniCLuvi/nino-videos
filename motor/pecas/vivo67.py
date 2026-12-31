"""N67 no estilo novo: 'A promessa amarrada no pe'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen67.py, ferramentas em palco.py. Objetos que voltam: a corda no tornozelo, a esteira, o violao, o curso de ingles, a caixinha, a pipa."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen67 as C7
from cen67 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
from encena import pers
MAE, PAI = S.MAE_, S.PAI_
TIO = dict(pers("TIO"), camisa=H("#C0432F"), cor2=H("#C0432F"), manga="curta", largo=1.32, estampa=None)
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N67V3-a-promessa-amarrada-no-pe.ep"
C0 = (540, 960, 1.0)
R0 = (540, 1290, 1.04)                                                            # camera da rua: o chao (1700) cai logo acima da legenda
RUA, RUAN, RUAC = cen(rua67, "#5E5372", .72), cen(lambda c, t, d: rua67(c, t, d, noite=True), "#3E3A6E", .72), cen(lambda c, t, d: rua67(c, t, d, cedo=True), "#6E5A5E", .72)


def fininho(q, k=.4):
    """boneco gigante: sem isto o traco engorda junto."""
    return cen(lambda cr, t, d: q.desenhar(cr, t, d), "#241E38", k)


def pop_(t, a): u = max(0, t - T(a)); return (1 - math.exp(-u * 16) * math.cos(u * 28)) if u > 0 else 0
def topo(a, t, d, dy=0.0):
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; return x, y - (118 if a.L["adulto"] else 128) * s + dy * s


def amarra(cr, lado, s, vira=1, n=3, dy=-20, k=.9):
    """laco no tornozelo do ultimo boneco desenhado; devolve por onde a corda sai."""
    x, y = pe(cr, lado); laco(cr, x, y + dy * s, k * s, vira, n=n); return x - vira * 46 * s * k / .9, y + dy * s


def presa(q, s, alvo, lado=-1, h=0, lw=17, vira=1, atras=True):
    """ator q com a corda no pe, esticada ate alvo(t) -> (x, y). h = quanto a corda fica bamba."""
    def f(cr, t, d):
        q.desenhar(cr, t, d); x, y = amarra(cr, lado, s, vira); a, b = alvo(t); corda_(cr, folga(a, b, x, y, h(t) if callable(h) else h) if h else [(a, b), (x, y)], lw)
    return f


def faisca(x, y, a=None, b=None, n=8, k=1.0, vira=1):
    """faisca de coisa pesada raspando no chao, jogada pra tras."""
    def f(cr, t, d):
        if a is not None and not T(a) <= t <= T(b): return
        q = int(tg() * 22); X_, Y_ = (x(t) if callable(x) else x), y; cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(n): h = sen((q * 7 + i) * 91.7) * 43758.5 % 1; g = sen((q * 3 + i) * 47.3) * 24634.6 % 1; an = 3.25 + 1.15 * h; r0, r1 = (18 + 46 * g) * k, (60 + 110 * g) * k; cr.new_path(); cr.move_to(X_ + vira * r0 * math.cos(an), Y_ + r0 * sen(an)); cr.line_to(X_ + vira * r1 * math.cos(an), Y_ + r1 * sen(an)); cr.set_source_rgb(*H(("#FFE58A", "#F2A03D", "#FFFFFF")[i % 3])); cr.set_line_width((10 - 4 * g) * k); cr.stroke()
    return f


def poeira(x, y, n=6, k=1.0, vira=1, cor="#F3E7D2"):
    """poeira que fica pra tras de quem arrasta peso."""
    def f(cr, t, d):
        X_ = x(t) if callable(x) else x
        for i in range(n): u = (tg() * 2.1 + i / n) % 1; circ(cr, X_ - vira * (30 + 170 * u) * k, y - (12 + 60 * u * (.5 + .5 * sen(i * 3.1))) * k, (16 + 26 * u) * k, H(cor), stroke=False, alfa=.85 * (1 - u))
    return f


def tr(t, f=14): return abs(sen(t * f))                                            # tranco de coisa pesada sendo puxada
PUXA = P(be=34, bd=58, ae=-60, ad=-74, expr="bravo", olhar=(.8, .1))


def balao(cr, cx, cy, rx, ry, txt, bico, k=1.0, tam=96, borda=None):
    """balao de fala; bico = para onde ele aponta."""
    if k <= .02: return
    cr.save(); cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy); bx, by = bico; a = math.atan2(by - cy, bx - cx); p = lambda q: (cx + rx * math.cos(q), cy + ry * sen(q))
    poly(cr, [p(a - .16), bico, p(a + .16)], (1, 1, 1), lw=12); ellipse(cr, cx, cy, rx, ry, (1, 1, 1), lw=12); q0, q1 = p(a - .15), p(a + .15); poly(cr, [(q0[0] - (bx - cx) * .06, q0[1] - (by - cy) * .06), bico, (q1[0] - (bx - cx) * .06, q1[1] - (by - cy) * .06)], (1, 1, 1), stroke=False)
    ls = txt.split("|"); [texto(cr, w, cx, cy + tam * .35 + (i - (len(ls) - 1) / 2) * tam * 1.02, tam, B.LINHA) for i, w in enumerate(ls)]; cr.restore()


def taca(cr, hx, hy):
    linha(cr, [(hx, hy - 10), (hx, hy - 70)], B.LINHA, 9); cr.new_path(); cr.move_to(hx - 42, hy - 170); cr.line_to(hx + 42, hy - 170); cr.curve_to(hx + 40, hy - 90, hx + 16, hy - 70, hx, hy - 66); cr.curve_to(hx - 16, hy - 70, hx - 40, hy - 90, hx - 42, hy - 170); cr.close_path(); B.fill_stroke(cr, H("#FFE58A"), lw=8); linha(cr, [(hx - 36, hy - 150), (hx + 36, hy - 150)], (1, 1, 1), 7)


def cone(cr, x, y, s=1.0, rot=0.0, cor="#4FA3E3"):
    """chapeuzinho de festa; (x, y) = meio da base."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); poly(cr, [(-62, 0), (62, 0), (0, -140)], H(cor), lw=8); [circ(cr, a, b, 9, (1, 1, 1), stroke=False) for a, b in ((-24, -24), (14, -44), (0, -84), (30, -16))]; circ(cr, 0, -142, 19, H("#F2C230"), lw=7); cr.restore()


# ==================================================================== 1. Na minha rua, promessa que nao e cumprida fica amarrada no seu pe
@pl(0.000, "saco_arrasta:-18@0.000~0.7", "ov_batida:-26@0.23", "ov_batida:-26@0.47")
def arrasta():                                                                  # o pai puxa uma esteira pelo pe; o Nino vai de carona
    p = V(PAI, ate(572, 676, 0, .75), 1700, 1.06, dict(PUXA, inclina=14, curva=7), vira=1, idle=.3, corre=.35); x = lambda t: 572 + 139 * t - 418 + 16 * sen(t * 14)
    def est(cr, t, d):
        r = -.03 * tr(t); esteira(cr, x(t), 1700, .92, r, t); cen(lambda c, a, b: V(N, x(t) - 30, 1604 - 22 * tr(t), .62, P(be=130, bd=130, ae=20, ad=20, expr="riso"), vira=1, sombra=False, anda=False, sem=1.0).desenhar(c, t, d), "#241E38", 1.0)(cr, t, d)
    vz = [V(CD, ate(560, 430, 0, .75), 1535, .54, P(inclina=12, expr="serio"), vira=-1, idle=.3), V(ZE, ate(1000, 860, 0, .75), 1540, .56, P(inclina=12, expr="serio"), vira=-1, idle=.3)]
    def tras(cr, t, d): livros(cr, 750 - 170 * t, 1535, .52, 5); presa(vz[0], .54, lambda t: (680 - 170 * t, 1520), lado=1, lw=9, vira=-1)(cr, t, d)
    return plano(RUA, [cen(tras, "#241E38", .8), poeira(lambda t: x(t) - 250, 1700, 7, 1.2), est, faisca(lambda t: x(t) - 270, 1694, n=10, k=1.3), presa(p, 1.06, lambda t: (x(t) + 276, 1640), lw=21)], cam=R0, livre=True)


@pl(0.930, "pop:-28@0.96", "linha_puxao:-24@1.32~0.4", "ov_batida:-22@1.55", clima="dentro")
def promete():                                                                  # EU PROMETO: a borda do balao se solta e se enrola no pe dele
    p = V(PAI, 400, 1660, 1.0, at((.93, P(bd=140, ad=16, be=24, expr="riso", olhar=(.2, -.2))), (1.36, P(bd=120, ad=30, be=40, expr="surpreso", olhar=(.2, .8)), .14), (1.55, P(bd=90, ad=60, be=80, ae=40, expr="medo", olhar=(0, .9), agacha=12), .10)), mao_d=taca, sem=1.0, idle=.2)
    cx, cy, rx, ry = 700, 800, 300, 170
    def f(cr, t, d):
        p.desenhar(cr, t, d); a = topo(p, t, d, 12); cone(cr, a[0], a[1], .92, .08, "#E2553F"); ax, ay = pe(cr, -1); u = k01(t, 1.29, 1.50)
        if u <= 0: k = pop_(t, .95); balao(cr, cx, cy, rx, ry, "EU|PROMETO!", (500, 1040), k, 86); return
        n, q = 72, []
        for i in range(n):
            th = 2.3 + 6.0 * i / n; X0, Y0 = cx + rx * math.cos(th), cy + ry * sen(th); j = i / 50
            X1, Y1 = (ax + 50 * math.cos(j * 15.7), ay - 24 + 12 * sen(j * 15.7) + (j - .5) * 50) if i < 50 else (ax - 50 - (i - 50) * 22, ay + 30 + 8 * sen(i * .9)); v = ease(min(1, max(0, u * 1.7 - (i / n) * .7))); q.append((X0 + (X1 - X0) * v + 90 * sen(v * 3.14), Y0 + (Y1 - Y0) * v * v))
        if u < 1: corda_(cr, q, 17)
        else: x, y = amarra(cr, -1, 1.0 * (1 + .25 * math.exp(-(t - T(1.55)) * 14)), 1); corda_(cr, [(x, y), (x - 120, y + 34), (x - 420, y + 20)], 17)
    return plano(cen(reveillon("", 2, faixa_=False), "#4A2A5E", .74), [f, riscos(362, 1610, T(1.55), .22, 9, 90, 190, (1, 1, 1), 16)], cam=(540, 1262, 1.0), livre=True)


@pl(1.720, "risco_caneta:-24@1.84~0.2", "risco_caneta:-24@2.07~0.2", "risco_caneta:-23@2.29~0.2", clima="dentro")
def lista():                                                                    # a lista na geladeira: nada foi cumprido
    def m(cr, t, d):
        ks = [(0, 900, 1500), (.10, 214, 720), (.20, 270, 780), (.24, 214, 900), (.34, 270, 960), (.38, 214, 1080), (.48, 270, 1140), (.62, 700, 1500)]; i = max(j for j, q in enumerate(ks) if q[0] <= t + 1e-6); a = ks[i]; b = ks[min(i + 1, len(ks) - 1)]; u = 0 if a is b else (t - a[0]) / (b[0] - a[0]); x, y = a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
        braco_entra(cr, x + 760, y + 900, x + 110, y + 90, N["camisa"], N["pele"], 140, .55); cr.save(); cr.translate(x, y); cr.rotate(-.75); rrect(cr, -26, 30, 52, 230, 14, H("#D93A33"), lw=10); poly(cr, [(-18, 34), (18, 34), (8, 0), (-8, 0)], H("#7A1F1C"), lw=7); cr.restore(); [B._tubo(cr, [(x + 128, y + 122 + q * 40), (x + 74 + q * 20, y + 84 + q * 40)], 42, N["pele"]) for q in (0, 1)]
    return plano(cen(geladeira(), "#5E6B7E", .8), [m], cam=C0)


def chao_perto(cr, t, d):
    """o rodape da sala visto do chao."""
    papel(cr, "#8E4A7E", "#9E588E", "bola", 930); rrect(cr, -320, 830, 1740, 110, 4, H("#FFF6E4"), lw=9); tabuas(cr, 940, "#7A4C3A", 9, 150)


@pl(2.470, "ov_sopro:-28@2.49", "linha_puxao:-22@2.72~0.4", "ov_batida:-20@2.94", clima="dentro")
def aperta():                                                                   # a corda da tres voltas no tornozelo e puxa
    k = lambda t: ek(t, 2.90, 2.88); p = V(PAI, 640, 1250, 3.7, P(be=0, bd=0), idle=0, anda=False, sem=1.0, pernas_x=lambda t, d: (-34 * k(t), 0))
    def f(cr, t, d):
        fininho(p)(cr, t, d); x, y = pe(cr, -1); y -= 74; u = t - T(2.72); n = min(3, int(max(0, t - T(2.50)) / .065) + 1) if t > T(2.50) else 0; a = 1 + .22 * math.exp(-max(0, u) * 12) if u > 0 else 1.22
        if t < T(2.72): q = (t - T(2.470)) * 30; corda_(cr, [(1160, 500), (900, 640 + 60 * sen(q)), (x + 250 * math.cos(q), y - 60 + 60 * sen(q)), (x + 120, y + 10)], 44)
        else: z = 16 * math.exp(-u * 8) * sen(u * 90); corda_(cr, [(-260, y + 10), (60, y + 4 + z), (x - 150, y)], 52)
        n and laco(cr, x, y, 3.28 * a, 1, n=n, pontas=u > 0)
    return plano(cen(chao_perto, "#4A2A4E", .74), [f, riscos(470, 1010, T(2.74), .22, 12, 250, 420, (1, 1, 1), 24)], cam=C0)


@pl(3.066, "ov_batida:-29@3.31", "saco_arrasta:-35@3.51~0.35", clima="dentro")
def seu_pe():                                                                   # e agora no pe de quem esta assistindo
    return plano(cen(lambda cr, t, d: pov_pes(cr, t, d, vem=k01(t, 3.066, 3.29), bate=1 if t < T(3.29) else 0, no=1 + .25 * math.exp(-max(0, t - T(3.31)) * 12) if t > T(3.29) else 0, tensa=k01(t, 3.43, 3.5) * (.6 + .4 * sen(t * 21)), txt="?" if t > T(3.38) else ""), "#241E38", .95), [riscos(715, 1310, T(3.31), .22, 10, 200, 330, (1, 1, 1), 22)], cam=(540, 1020, 1.06))


# ==================================================================== 2. O meu pai entrou em 2027 arrastando uma esteira
@pl(3.900, "porta_abre:-27@3.91~0.5", "palmas:-33@4.18~0.6")
def entra_ano():                                                                # o pai atravessa a porta de 2027
    k = lambda t: ek(t, 3.87, 4.51); p = V(PAI, 540, lambda t, d: 1575 + 175 * k(t), lambda t, d: .56 + .44 * k(t), at((3.89, P(expr="feliz", be=30, bd=30)), (4.43, P(be=150, bd=150, ae=-20, ad=-20, expr="riso"), .14)), fundo_z=True, cad=2.4)
    return plano(cen(arco_2027(), "#3E2A5E", .8), [p, papelada(540, 640, T(4.30), 40, 1100, tam=26, leque=6.28)], cam=(540, 1180, 1.0), livre=True)


def noite_alta(cr, t, d):
    """ceu da virada, com telhados la embaixo."""
    ceu_(cr, "#171A4C", "#5A4E9A", 1500); [estrela(cr, (sen(i * 91.7) * 43758.5 % 1) * 1300 - 100, 60 + (sen(i * 47.3) * 24634.6 % 1) * 1000, 8 + 4 * (i % 3), H("#C9D3F5")) for i in range(26)]
    for i in range(6): x = -280 + i * 290; poly(cr, [(x, 1500), (x + 150, 1290 - 60 * (i % 2)), (x + 300, 1500)], H("#4A3C78" if i % 2 else "#5A4688"), lw=9); rrect(cr, x + 30, 1500, 240, 400, 4, H("#3E3468"), lw=8); rrect(cr, x + 110, 1530, 80, 90, 6, H("#FFE58A"), lw=7)
    faixa(cr, 1640, "#6A5A9E")


@pl(4.642, "bar_amb:-38@4.642~1", "impacto:-26@4.71", "impacto:-26@4.90", "impacto:-26@5.04", "impacto:-24@5.26")
def fogos_2027():                                                               # os fogos escrevem 2027 no ceu
    q = ((4.69, "2", 170, "#F7C948"), (4.89, "0", 415, "#FF9FB8"), (5.03, "2", 660, "#8FF0D8"), (5.25, "7", 905, "#FFFFFF"))
    def f(cr, t, d):
        for a, w, x, c in q:
            if t > T(a): u = t - T(a); k = pop_(t, a); cr.save(); cr.translate(x, 640); cr.scale(k, k); texto(cr, w, 0, 150, 430, H(c), contorno=H("#2A2060"), lw=34); cr.restore(); estouro(x, 640, T(a), .5, 260, ("#FFFFFF", c, "#FFE58A", c), 18)(cr, t, d)
            else: v = max(0, 1 - (T(a) - t) / .18); v and linha(cr, [(x, 1300 - 640 * v), (x, 1390 - 640 * v)], H(c), 13)
    g = [V(L, x, 1840, s, P(**po), costas=True, idle=.6, sem=1.0 + i, pulo=lambda t, d, i=i: 46 * abs(sen(t * 8 + i)) if t > T(5.25) else 0) for i, (L, x, s, po) in enumerate(((MAE, 330, .98, dict(bd=60, ad=30)), (N, 560, .98, dict(be=150, bd=150)), (VO, 790, .96, dict(be=50, ae=30, bd=130, ad=20))))]
    return plano(cen(noite_alta, "#2A2458", .74), [f] + g, cam=(540, 1000, 1.0))


@pl(5.571, "linha_puxao:-24@5.64~0.4", "rachadura:-25@5.89~0.3", "impacto:-17@6.16", "vaso:-31@6.19", cortes=[(6.15, (496, 1390, 1.10))])
def entala():                                                                   # a esteira entala na porta do ano novo, ate estourar
    h = 6.16; w = lambda t: 9 * sen(t * 46) * k01(t, 5.64, 5.9) if t < T(h) else 0
    def f(cr, t, d):
        u = t - T(h); k = k01(t, 5.84, h) if u < 0 else 0
        if u < 0: esteira(cr, 452 + w(t), 1575 + 20 * k, 1.08, .012 * w(t), 0)
        cen(arco_2027(lambda t: k * 1.0 if u < 0 else 1.6, parte=2), "#3E2A5E", .8)(cr, t, d)
        if u >= 0: v = min(1, u / .16); esteira(cr, 452 + 78 * v, 1590 + 120 * v - 210 * sen(v * 3.14), 1.08 + .04 * v, -.10 * sen(v * 3.14), 0)
    p = V(PAI, lambda t, d: 300 - 20 * ek(t, h, h + .12), lambda t, d: 1830 + 30 * ek(t, h, h + .12), 1.06, at((5.571, P(be=60, bd=60, ae=-70, ad=-70, expr="bravo", olhar=(0, .2), inclina=-9, curva=-7)), (6.16, P(be=120, bd=120, ae=20, ad=20, expr="surpreso", olhar=(.6, -.3), inclina=-14), .08)), andar=lambda t, d: t * 2.6 if t < T(h) else 0, fundo_z=True, anda=False, vira=1)
    p.pose = (lambda g: lambda t: dict(g(t), fundo_z=True))(p.pose)
    return plano(cen(arco_2027(parte=1), "#3E2A5E", .8), [f, presa(p, 1.06, lambda t: (560, 1540 if t < T(h) else 1660), lado=1, lw=20, vira=-1, h=lambda t: 0.01 if t < T(h) else 60), estouro(540, 1400, T(h), .4, 420), poeira_pe(560, 1712, T(h + .16), 10, 3.2)], cam=(540, 1296, 1.0), livre=True)


# ==================================================================== 3. Era a academia. Ele promete desde 2019
def academia(cr, t, d):
    """parede de academia: espelho, halteres."""
    papel(cr, "#E8705E", "#DE6352", "listra", 1400); tabuas(cr, 1400, "#5A5C6B"); rrect(cr, -200, 1190, 1500, 40, 8, H("#3C3A45"), lw=9)
    for i in range(6): x = -60 + i * 240; B._tubo(cr, [(x - 60, 1150), (x + 60, 1150)], 26, H("#C9CED8")); [rrect(cr, x + l * 74 - 24, 1086, 48, 128, 12, H("#2B2D3A"), lw=9) for l in (-1, 1)]


@pl(6.930, "tomada:-24@6.95", "ov_batida:-28@7.30", clima="dentro")
def carteirinha():                                                              # a carteirinha da academia: zero visitas, com teia e aranha
    def f(cr, t, d):
        k = ek(t, 6.83, 7.00); q = 1 + .06 * math.exp(-max(0, t - T(7.00)) * 12) * math.cos(max(0, t - T(7.00)) * 40); cr.save(); cr.translate(540, 800 + 1300 * (1 - k)); cr.scale(q, q); cartao(cr, 0, 0, 1.10, -.06 + .10 * (1 - k), t); cr.restore()
        y = 120 + 260 * ek(t, 7.04, 7.30) + 14 * sen(t * 9); x = 860; linha(cr, [(x, -100), (x, y)], (1, 1, 1), 5); circ(cr, x, y + 30, 38, B.LINHA, stroke=False); [linha(cr, [(x + l * 22, y + 20 + j * 12), (x + l * (64 + 6 * sen(t * 20 + j)), y - 4 + j * 24), (x + l * 82, y + 22 + j * 22)], B.LINHA, 7) for l in (-1, 1) for j in range(3)]; [circ(cr, x + l * 14, y + 22, 9, (1, 1, 1), stroke=False) for l in (-1, 1)]; [circ(cr, x + l * 14, y + 24, 4, B.LINHA, stroke=False) for l in (-1, 1)]
    return plano(cen(academia, "#8A3A34", .74), [f], cam=C0)


@pl(7.572, "ov_sopro:-27@7.74", "adesivo_plec:-31@8.05", clima="dentro")
def cabide():                                                                   # em casa, a esteira virou cabide de roupa
    m = V(MAE, 190, 1690, 1.10, at((7.572, P(bd=60, ad=-60, be=20, expr="calmo", olhar=(.7, 0))), (7.78, P(bd=122, ad=8, be=20, expr="feliz", olhar=(.8, -.2)), .10), (8.12, P(be=46, bd=46, ae=-112, ad=-112, expr="feliz", olhar=(.7, 0)), .14)), vira=1, sem=1.0)
    def toalha(cr, t, d):
        u = k01(t, 7.81, 8.09); x, y = 440 + 316 * u, 1120 - 190 * sen(u * 3.14) + 106 * u
        if t < T(7.81): x, y = 440, 1120
        cr.save(); cr.translate(x, y); cr.rotate((1 - u) * 1.2 * (u > 0)); q = 10 * sen(t * 12) * (u < 1); poly(cr, [(-90, 0), (90, 0), (100 + q, 210), (30, 232 - q), (-40, 214), (-96 + q, 226)], H("#F2879B"), lw=10); [linha(cr, [(-84 + q * .4, 60 + i * 60), (92 + q * .4, 60 + i * 60)], (1, 1, 1), 14) for i in range(2)]; cr.restore()
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [cen(lambda cr, t, d: esteira(cr, 684, 1700, .98, 0, 0, roupa=True, teia=1), "#241E38", .9), m, toalha], cam=(540, 1190, 1.06))


ANOS = [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019]
_QUANDO = [8.36] + [8.86 + .097 * i for i in range(6)] + [9.46]                      # 2019 fica na placa enquanto ele fala "dezenove"
_CAMISAS = ["#7DBB6A", "#4FA3E3", "#E2553F", "#F2C230", "#8E6BC9", "#F08A3C", "#6BC2B4", "#F2879B"]


@pl(8.330, "pop:-28@8.41", *[f"ov_pisca:-29@{a:.3f}" for a in _QUANDO[1:]], "apito_triste:-37@9.56~0.5", clima="dentro", cortes=[(a, None) for a in _QUANDO[1:]])
def todo_ano():                                                                 # todo reveillon a mesma promessa: 2026, 2025... 2019
    i_ = lambda t: max(i for i, a in enumerate(_QUANDO) if t >= T(a) - 1e-3 or i == 0)
    ps = [V(PAI if i == 0 else dict(PAI, camisa=H(_CAMISAS[i]), cor2=H(_CAMISAS[i]), largo=1.30 - .043 * i), 380, 1680, 1.06, at((8.330, P(bd=140, ad=16, be=46, ae=-112, expr="riso")), (9.58, P(bd=118, ad=22, be=46, ae=-112, expr="riso", olhar=(0, 0)), .12)), mao_d=taca, sem=1.0, idle=.3) for i in range(8)]
    def f(cr, t, d):
        i = i_(t); p = ps[i]; p.desenhar(cr, t, d); a = topo(p, t, d, 12); cone(cr, a[0], a[1], .96, .08 if i % 2 else -.08, ("#E2553F", "#4FA3E3", "#F2C230", "#7DBB6A")[i % 4]); u = t - T(_QUANDO[i]) if i else 1
        balao(cr, 730, 800, 290, 170, "ESSE ANO|EU VOU!", (520, 1040), pop_(t, 8.39) * (1 + .05 * math.exp(-u * 14)), 84)
    return plano(cen(reveillon(lambda t: str(ANOS[i_(t)]), i_), "#3A2A5E", .74), [f], cam=(540, 1130, 1.0))


@pl(9.760, *[f"pop:-31@{9.78 + .03 * i:.3f}" for i in range(0, 8, 2)], "linha_puxao:-32@9.99~0.2", clima="dentro")
def oito_voltas():                                                              # cada ano que ele prometeu virou mais uma volta na perna
    p = V(PAI, 600, 1300, 3.7, P(be=0, bd=0), idle=0, anda=False, sem=1.0)
    def f(cr, t, d):
        fininho(p)(cr, t, d); x, y = pe(cr, -1); y -= 60; n = min(8, int(max(0, t - T(9.78)) / .03) + 1); corda_(cr, [(-260, y + 20), (60, y + 14), (x - 130, y + 6)], 52)
        for i in range(n): e = 1 + .22 * math.exp(-(t - T(9.78) - .03 * i) * 22); cr.save(); cr.translate(x + 26 * (i > 5), y - i * 62); cr.rotate(-.08); cr.scale(3.25 * e, 3.25 * e); rrect(cr, -46, -12, 92, 24, 12, H(COR_C), lw=7); [linha(cr, [(q, -7), (q + 9, 7)], esc(H(COR_C), .3), 4) for q in range(-32, 34, 17)]; cr.restore()
        laco(cr, x, y, 3.25, 1, n=1)
        a = pop_(t, 9.77); a > 0 and (cr.save(), cr.translate(800, 700), cr.scale(a, a), cr.rotate(.07), etiqueta(cr, 0, 0, "2019", 1.7), cr.restore())
    return plano(cen(chao_perto, "#4A2A4E", .74), [f], cam=C0)


# ==================================================================== 4. Atras da esteira vinha um violao. Atras do violao, um curso de ingles inteiro
@pl(10.070, "saco_arrasta:-23@10.07~1.1", "ov_batida:-29@10.54", cortes=[(10.52, (600, 1420, 1.34))])
def passa_esteira():                                                            # na calcada, o Nino ve a esteira passar
    x = lambda t: -120 + 480 * t + 14 * sen(t * 15); p = V(PAI, lambda t, d: 400 + 480 * t, 1700, 1.05, dict(PUXA, inclina=14, curva=8), vira=1, idle=.3)
    n = V(N, 935, 1550, .72, at((10.06, P(expr="feliz", olhar=(-.8, .3))), (10.7, P(be=40, bd=40, expr="surpreso", olhar=(-.3, .5)), .14)), vira=-1)
    def est(cr, t, d): corda_(cr, folga(-420, 1655, x(t) - 280, 1655, 6 * sen(t * 40)), 19); esteira(cr, x(t), 1700, .92, -.03 * tr(t), t)
    return plano(RUA, [n, poeira(lambda t: x(t) - 250, 1700, 7, 1.2), est, faisca(lambda t: x(t) - 270, 1694, n=10, k=1.3), presa(p, 1.05, lambda t: (x(t) + 276, 1640), lw=20)], cam=R0, livre=True)


@pl(11.093, "saco_arrasta:-27@11.10~0.5", "violao_desafinado:-25@11.93~0.8", cortes=[(11.86, (560, 1420, 1.42))])
def violao_():                                                                  # o violao vem deitado, com teia; o Nino puxa uma corda e sai um som horrivel
    x = lambda t: -260 + 640 * ek(t, 11.07, 11.40) + 14 * sen(t * 15) * (t < T(11.40)); b = lambda t: t - T(11.97)
    def vi(cr, t, d): corda_(cr, folga(-420, 1650, x(t) - 160, 1610, 24), 19); violao(cr, x(t), 1560, 1.0, 1.47, t, vibra=math.exp(-max(0, b(t)) * 3) if b(t) > 0 else 0); corda_(cr, [(x(t) + 610, 1500), (1500, 1640)], 19)
    def pn(t):
        if t < T(11.48): return P(expr="feliz", olhar=(-.7, .3))
        if t < T(12.04): L_ = alcance(N, 1.02, 520 - 780, 1530 - 1690, -1, -1, agacha=30); k = ek(t, 11.48, 11.78); return P(be=9 + (L_[0] - 9) * k, ae=L_[1] * k - 60 * sen(k01(t, 11.93, 12.04) * 3.14), agacha=30 * k, curva=8 * k, expr="feliz", olhar=(.8, .6))
        k = ek(t, 12.04, 12.14); return P(be=104 * k + 20, bd=104 * k + 20, ae=-148 * k, ad=-148 * k, frente=(True, True), expr="tonto" if t > T(12.08) else "surpreso")
    n = V(N, 780, 1690, 1.02, pn, vira=-1, sem=1.0, idle=.2)
    return plano(RUA, [poeira(lambda t: x(t) - 120, 1690, 6, 1.0), vi, n, lambda cr, t, d: b(t) > 0 and notas(420, 1390, 5, "#F2C230", 520, 330)(cr, t, d)], cam=R0, livre=True)


@pl(12.304, "caminhao:-27@12.31~0.7", "ov_batida:-25@12.44", "ov_batida:-22@12.71", "ov_batida:-25@12.93")
def vem_coisa():                                                                # a corda continua: vem uma coisa enorme, a sombra cobre o Nino
    s = lambda t: k01(t, 12.33, 12.98); tq = lambda t: max(0.0, *[math.exp(-(t - T(a)) * 9) if t >= T(a) else 0 for a in (12.44, 12.71, 12.93)])
    n = V(N, 660, 1690, 1.12, at((12.304, P(expr="neutro", olhar=(.8, .2))), (12.45, P(expr="surpreso", olhar=(.8, -.3), be=30, bd=30), .10), (12.71, P(expr="medo", olhar=(.8, -.8), be=70, bd=70, ae=60, ad=60, agacha=16), .10)), vira=-1, sem=1.0, pulo=lambda t, d: 40 * tq(t))
    def sombra(cr, t, d): x = -700 + 1250 * ease(s(t)); cr.new_path(); cr.move_to(-600, -200); cr.line_to(x, -200); cr.line_to(x + 260, 2300); cr.line_to(-600, 2300); cr.close_path(); cr.set_source_rgba(.10, .06, .24, .50); cr.fill()
    return plano(RUA, [lambda cr, t, d: corda_(cr, folga(-400, 1650 + 10 * sen(t * 60), 1500, 1650, 5 * sen(t * 50)), 26), lambda cr, t, d: S70.vaso(cr, 960, 1690 - 60 * tq(t), .9, .2 * tq(t)), n, sombra], cam=(600, 1330, 1.22), livre=True)


@pl(12.996, "giz_escreve:-29@13.02~0.3", "escola_amb:-32@13.07~0.8", "ov_batida:-30@13.45", clima="dentro", cortes=[(13.40, (1072, 1330, 1.55))])
def aula_perto():                                                               # uma aula de ingles normal
    return plano(cen(fundo_aula, "#8A6A3E", .74), [lambda cr, t, d: aula(cr, 640, 1800, 1.36, t, base=False)], cam=(430, 1130, 1.04), livre=True)


@pl(13.737, "caminhao:-26@13.75~0.8", "saco_arrasta:-25@13.78~0.8", "vizinhos_oh:-30@13.98~0.6")
def aula_anda():                                                                # abre: a sala inteira esta sendo arrastada pela rua
    x = lambda t: 450 + 100 * t + 10 * sen(t * 15)
    n = V(N, 962, 1570, .66, at((13.737, SUSTO2), (14.07, P(be=128, bd=128, ae=28, ad=28, expr="surpreso", olhar=(.8, -.2)), .12)), vira=-1, sem=1.0)
    return plano(RUA, [n, papelada(x(.2) - 60, 1240, T(13.75), 26, 1000, ("#FFFFFF", "#FFF6DC"), 40, 1.6, 2.6, -1.9), poeira(lambda t: x(t) - 420, 1712, 9, 1.6), lambda cr, t, d: corda_(cr, folga(x(t) + 440, 1660, 1500, 1660, 5 * sen(t * 50)), 24), lambda cr, t, d: (cr.save(), cr.translate(0, -10 * tr(t, 13)), aula(cr, x(t), 1720, .82, t), cr.restore()), faisca(lambda t: x(t) - 400, 1712, n=9, k=1.3)], cam=(540, 1270, 1.0), livre=True)


# ==================================================================== 5. A minha mae arrastava uma dieta. A minha vo, uma viagem pra praia
def bolo(cr, x, y, s=1.0): S.bolo_festa(cr, x, y, s, velas=0)


@pl(14.620, "passos:-29@14.65~0.4", "linha_puxao:-22@14.95~0.4", "chinelo:-25@15.23", clima="dentro")
def quase_bolo():                                                               # a mao da mae nao chega no bolo: a corda segura
    x = lambda t: 200 + 138 * ek(t, 14.55, 14.88) - 170 * ek(t, 15.20, 15.38); q = lambda t: 8 * sen(t * 50) * (T(14.92) < t < T(15.20))
    m = V(MAE, lambda t, d: x(t) + q(t), 1700, 1.12, at((14.603, P(bd=80, ad=-20, be=50, ae=-60, expr="feliz", olhar=(.8, 0))), (14.88, P(bd=94, ad=-4, be=66, ae=-30, curva=20, expr="riso", olhar=(.9, .1)), .16), (15.20, P(bd=120, ad=20, be=120, ae=20, curva=-8, expr="surpreso", olhar=(.6, .2)), .08), (15.40, P(bd=40, ad=-20, be=10, curva=8, expr="triste", olhar=(.8, .1)), .16)), vira=1, sem=1.0, idle=.2)
    def mesa_(cr, t, d): rrect(cr, 730, 1290, 620, 46, 10, H("#C9814A"), lw=10); [rrect(cr, a, 1336, 44, 370, 6, H("#A8683C"), lw=8) for a in (780, 1200)]; bolo(cr, 965, 1286, .78)
    return plano(cen(lambda cr, t, d: S.cozinha12(cr, t, d, mesa=False), "#4E7A72", .74), [mesa_, presa(m, 1.12, lambda t: (-400, 1660), lw=21, h=lambda t: 40 * (1 - k01(t, 14.83, 14.91)) + .01)], cam=(560, 1290, 1.06), livre=True)


@pl(15.641, "impacto:-25@15.67", "vaso:-33@15.70")
def dieta():                                                                    # do outro lado da corda: a dieta inteira
    x = lambda t: 275 + 40 * t + 10 * sen(t * 15); m = V(MAE, lambda t, d: 790 + 40 * t, 1700, .92, dict(PUXA, inclina=13, expr="triste", olhar=(.5, .5)), vira=1, idle=.3)
    def fo(cr, t, d):
        for i in range(4): u = (t * 1.1 + i * .27) % 1; cr.save(); cr.translate(110 + i * 120 - 40 * u, 1290 + 420 * u * u - 90 * u); cr.rotate(3 * u + i); ellipse(cr, 0, 0, 40, 24, H("#8CCB6E"), lw=7); linha(cr, [(-26, 0), (26, 0)], H("#DDF3C4"), 5); cr.restore()
    return plano(RUA, [poeira(lambda t: x(t) - 200, 1700, 7, 1.4), lambda cr, t, d: (cr.save(), cr.translate(x(t), 1700), cr.rotate(-.025 * tr(t)), salada(cr, 0, 0, 1.16 * (1 + .10 * math.exp(-t * 12)), t), cr.restore()), fo, presa(m, .92, lambda t: (x(t) + 236, 1610), lw=18)], cam=(540, 1290, 1.0), livre=True)


@pl(16.692, "chinelo:-28@16.72", "chinelo:-28@17.01", "ov_sopro:-31@17.20")
def vo_vai():                                                                   # a vo pronta pra praia: chapelao, oculos escuros e mala
    k = lambda t: ek(t, 16.67, 17.33); p = V(VO, 540, lambda t, d: 1600 + 110 * k(t), lambda t, d: .98 + .24 * k(t), P(bd=24, ad=-10, be=60, ae=-112, expr="feliz", olhar=(0, 0)), fundo_z=True, cad=2.6, sem=1.0, mao_d=lambda cr, hx, hy: S.mala(cr, hx + 10, hy + 296, .86, "#4FA3E3"))
    def f(cr, t, d): p.desenhar(cr, t, d); s = p.s(t, d); a = topo(p, t, d, 16); x, y = p.cabeca(t, d)[:2]; chapeu_praia(cr, a[0], a[1], 1.08 * s); oculos_sol(cr, x, y + 2 * s, .98 * s)
    return plano(RUA, [f], cam=(540, 1250, 1.10), livre=True)


@pl(17.362, "tchibum:-24@17.52", "ov_batida:-27@17.90")
def praia_anda():                                                               # atras dela, um pedaco inteiro de praia
    x = lambda t: 262 + 60 * t + 9 * sen(t * 15) - 700 * (1 - ek(t, 17.31, 17.50)); p = V(VO, lambda t, d: 860 + 36 * t, 1700, .78, dict(PUXA, inclina=11, expr="feliz"), vira=1, idle=.3)
    def f(cr, t, d): presa(p, .78, lambda t: (x(t) + 462, 1644), lw=17)(cr, t, d); a = topo(p, t, d, 16); chapeu_praia(cr, a[0] + 70, a[1] + 10, .82)
    return plano(RUA, [poeira(lambda t: x(t) - 420, 1712, 8, 1.5), lambda cr, t, d: (cr.save(), cr.translate(0, -8 * tr(t)), praia(cr, x(t), 1712, .85, t), cr.restore()), f], cam=(560, 1290, 1.0), livre=True)


@pl(18.028, "tchibum:-25@18.14", "risadinha:-31@18.30~0.4")
def nino_praia():                                                               # o Nino aproveita: deitado na areia da vo, leva uma onda
    n = V(N, 690, 1560, 1.0, at((18.028, P(be=60, bd=60, ae=-150, ad=-150, expr="calmo", agacha=150)), (18.16, P(be=120, bd=120, ae=40, ad=40, expr="surpreso", agacha=150), .07), (18.36, P(be=130, bd=130, ae=20, ad=20, expr="riso", agacha=150), .10)), vira=1, sem=1.0, sombra=False, idle=.2, anda=False)
    def onda(cr, t, d):
        k = sen(k01(t, 18.06, 18.43) * 3.14)
        if k <= .02: return
        w = 560 * k; bz = lambda p, u: tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c_ + u ** 3 * e for a, b, c_, e in zip(*p)); A = ((-320, 1240 - 60 * k), (-60, 1150 - 200 * k), (120 + w * .6, 1080 - 240 * k), (330 + w, 1210 - 120 * k)); C_ = ((330 + w, 1210 - 120 * k), (220 + w * .8, 1170 - 60 * k), (150 + w * .7, 1330), (260 + w * .9, 1640))
        cr.new_path(); cr.move_to(-320, 1660); [cr.line_to(*bz(A, i / 16)) for i in range(17)]; [cr.line_to(*bz(C_, i / 12)) for i in range(13)]; cr.close_path(); p = cr.copy_path(); B.fill_stroke(cr, H("#3FA9D9"), lw=13); cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
        for q in (90, 190, 290): cr.new_path(); [cr.line_to(a, b + q) for a, b in (bz(A, i / 16) for i in range(17))]; cr.set_source_rgb(*H("#8FD6F0")); cr.set_line_width(20); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        cr.restore(); B._bolhas(cr, [(*bz(A, .25 + .75 * i / 9), 30 + 26 * k * (.5 + .5 * abs(sen(i * 2.3 + t * 12))) + 2.2 * i) for i in range(10)], (1, 1, 1))
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#86CFF0", "#EAF7F0"), nuvens(230, 3)(cr, t, d), faixa(cr, 1770, "#C9BCA8"), praia(cr, 330, 1800, 1.75, t)), "#4E6A7A", .84), [n, onda], cam=(560, 1150, 1.0), livre=True)


# ==================================================================== 6. E so tem um jeito de soltar: cumprir
@pl(18.600, "ov_corte:-25@18.77", "ov_batida:-20@18.83", clima="dentro")
def tesoura_():                                                                 # a tesoura entorta na corda
    h = 18.82
    def f(cr, t, d):
        u = t - T(h); a = .46 - .40 * k01(t, 18.63, h); tz = pop_(t, h) if u > 0 else 0; q = 16 * math.exp(-max(0, u) * 9) * sen(max(0, u) * 70) if u > 0 else 0
        cr.save(); tesoura(cr, 540 + q, 980 + 500 * (1 - ek(t, 18.56, 18.68)), 1.75, max(.10, a), .0, 1.1 * tz); cr.restore(); corda_(cr, [(-300, 680), (200, 680 + q), (880, 680 - q), (1400, 680)], 76)
    return plano(raios("#6FB7E0", "#8CC9EC"), [f, riscos(540, 680, T(h), .26, 13, 230, 430, (1, 1, 1), 24)], cam=C0)


@pl(19.067, "ov_corte:-26@19.09", "ov_corte:-26@19.24", "ov_corte:-26@19.41", "racao:-24@19.47~0.3", clima="dentro")
def serrote_():                                                                 # o serrote fica sem dente
    mv = lambda t: 110 * sen((t - T(19.067)) * 17); den = lambda t: 1 - k01(t, 19.28, 19.55)
    p = V(PAI, 540, 1640, 1.5, at((19.067, P(be=30, bd=52, ad=-86, frente=(False, True), expr="bravo", olhar=(0, .8))), (19.55, P(be=30, bd=52, ad=-86, frente=(False, True), expr="surpreso", olhar=(0, .8)), .10)), sem=1.0, idle=.1, anda=False)
    def f(cr, t, d): p.desenhar(cr, t, d); m = mv(t) if t < T(19.55) else mv(T(19.55) - T(0) if 0 else t * 0 + (19.55 - 19.067)); corda_(cr, [(-300, 1200), (540, 1212), (1400, 1200)], 58); serrote(cr, 590 + m, 1130, 1.15, -.02, den(t)); circ(cr, 860 + m, 1110, 62, PAI["pele"], lw=11)
    return plano(cen(lambda cr, t, d: S.sala12(cr, t, d, sofa=False), "#8A5A3E", .74), [f, papelada(520, 1190, T(19.30), 24, 1100, ("#D8DDE6", "#FFFFFF", "#AEB8C6"), 34, .9, 2.4)], cam=(540, 1010, 1.10))


@pl(19.600, "linha_puxao:-23@19.64~0.3", "ov_buzz:-34@19.96", clima="dentro")
def no_cego():                                                                  # puxa o no com a mao: aperta mais
    k = lambda t: ek(t, 19.64, 19.96)
    def f(cr, t, d):
        q = 7 * sen(t * 60) * k(t); cen(lambda c, a, b: (c.save(), c.translate(540, 820), c.scale(1 - .16 * k(t), 1 + .06 * k(t)), laco(c, 60, 0, 5.4, 1, pontas=False), circ(c, -190, -20, 112, H(COR_C), lw=26), linha(c, [(-240, -52), (-150, 14)], esc(H(COR_C), .3), 26), c.restore()), "#241E38", .5)(cr, t, d)
        braco_entra(cr, -260, 1500, 210 - 70 * k(t) + q, 1010 + 30 * k(t), N["camisa"], N["pele"], 170, .5, True); braco_entra(cr, 1340, 1500, 880 + 60 * k(t) - q, 1010 + 30 * k(t), N["camisa"], N["pele"], 170, .5, True); corda_(cr, [(250 - 70 * k(t) + q, 990 + 20 * k(t)), (330, 880)], 60); corda_(cr, [(840 + 60 * k(t) - q, 1000 + 20 * k(t)), (720, 860)], 60)
    return plano(raios("#F2C230", "#F7D25A"), [f, riscos(540, 820, T(19.76), .24, 12, 380, 560, (1, 1, 1), 24)], cam=C0)


@pl(20.366, "torcida:-40@20.366", "louca:-26@20.64", "brilho:-26@20.67~0.4", "pop:-27@20.93", clima="dentro", cortes=[(20.91, (560, 1470, 1.9)), (21.11, None)])
def cumpre():                                                                   # a Lara lava a louca que prometeu e a corda cai do pe
    h = 20.95; pt = lambda t: ek(t, 20.53, 20.66); solta = at((20.366, P(be=110, bd=100, ae=-30, ad=-40, expr="feliz", olhar=(-.7, -.2))), (20.69, P(be=46, bd=46, ae=-112, ad=-112, expr="riso"), .10), (21.02, P(be=150, bd=150, expr="riso"), .10))
    def esfrega(t):
        if t > T(20.54): return solta(t)
        e, d_ = alcance(LARA, 1.22, -104, -286, -1, 1), alcance(LARA, 1.22, 40 + 50 * math.cos(t * 40), -300 + 46 * sen(t * 40), 1, 1); return P(be=e[0], ae=e[1], bd=d_[0], ad=d_[1], frente=(True, True), expr="feliz", olhar=(0, .8))
    m = V(LARA, 620, 1780, 1.22, esfrega, vira=1, sem=1.0, idle=.2, pulo=lambda t, d: 90 * abs(sen(max(0, t - T(21.02)) * 11)))
    def pia_(cr, t, d):
        [(ellipse(cr, 250, 1180 - i * 26, 120, 26, (1, 1, 1), lw=8), ellipse(cr, 250, 1174 - i * 26, 70, 13, H("#D9EEF2"), stroke=False)) for i in range(7)]; cr.save(); cr.rectangle(690, 990, 100, 200); cr.clip(); [linha(cr, [(740 + 7 * sen(j * 1.3 + t * 30), 990 + j * 26), (740 + 7 * sen(j * 1.3 + 1.3 + t * 30), 1016 + j * 26)], H("#8FD6F0"), 26) for j in range(8)]; cr.restore()
        a = pop_(t, 20.66); cr.save(); cr.translate(620, 560); cr.scale(.96, .96); rrect(cr, -350, -110, 700, 210, 26, H("#FFF6DC"), lw=13); rrect(cr, -322, -62, 116, 116, 16, (1, 1, 1), lw=12); texto(cr, "LAVAR A LOUÇA", 72, 16, 55, B.LINHA); a > 0 and (cr.save(), cr.translate(-262, -6), cr.scale(a, a), linha(cr, [(-46, 0), (-12, 40), (62, -62)], H("#3FAE7C"), 30), cr.restore()); cr.restore()
    def f(cr, t, d):
        m.desenhar(cr, t, d); u = t - T(h); x, y = pe(cr, -1); k = pt(t)
        for i in range(9): z = (t * 1.5 + i * .37) % 1; l = -1 if i % 2 else 1; r = 13 + 9 * (i * .37 % 1); t < T(20.97) and circ(cr, 620 + l * (190 + 26 * (i % 4)) + 16 * sen(t * 6 + i), 1500 - 520 * z, r * min(1, (1 - z) * 5), H("#DDF3FB"), lw=5)
        X_, Y_, e = 604 - 354 * k, 1492 - 494 * k - 150 * sen(k * 3.14), 1 - .78 * k; ellipse(cr, X_, Y_, 122, 122 * e, (1, 1, 1), lw=9); ellipse(cr, X_, Y_ - 5 * k, 74, 74 * e, H("#D9EEF2"), lw=5)
        if k <= 0: hx, hy = 660 + 50 * math.cos(t * 40), 1480 + 46 * sen(t * 40); rrect(cr, hx - 52, hy - 34, 104, 68, 16, H("#F7C948"), lw=9); [circ(cr, hx - 46 + 23 * j, hy + 34 + 9 * sen(t * 22 + j * 2), 19, (1, 1, 1), lw=4) for j in range(5)]; circ(cr, hx + 22, hy - 4, 40, LARA["pele"], lw=8); circ(cr, 516, 1494, 38, LARA["pele"], lw=8)
        if u < 0: x, y = amarra(cr, -1, 1.22); corda_(cr, folga(-420, 1760, x, y, 30), 21)
        else: k = min(1, u / .14); corda_(cr, [(-420, 1790), (x - 150, 1792), (x - 40, y + 60 * k + 6), (x + 90 + 40 * k, y - 30 + 86 * k), (x + 40, y - 60 + 120 * k), (x - 70 - 40 * k, y + 60 * k), (x + 30, 1800)], 21)
    return plano(cen(cozinha_pia, "#7A6A4A", .74), [cen(pia_, "#241E38", .9), f, pisca([(520, 1690), (660, 1600), (440, 1590), (700, 1720)], T(h), .4, 60, (1, 1, .8))], cam=(540, 1200, 1.0), livre=True)
# ==================================================================== 7. Entao, no dia primeiro, as seis da manha, a rua inteira saiu correndo. Com tudo no pe
@pl(21.310, "pagina:-20@22.18", "brilho:-31@22.39~0.4", cortes=[(22.38, (540, 900, 1.22))])
def dia_primeiro():                                                             # sai 31 de dezembro, fica 1 de janeiro
    r = 22.18 - 21.297
    def mao_(cr, t, d):
        u = t - r; k = ease(min(1, max(0, (t - .04) / .60))); x, y = (1240 - 420 * k, 1700 - 460 * k) if u < 0 else (820 + 520 * u + 900 * u * u, 1240 + 60 * u + 2400 * u * u); q = 7 * sen(t * 40) * (-.22 < u < 0)
        braco_entra(cr, x + 520, y + 420, x + q, y, N["camisa"], N["pele"], 130, .5, True)
    return plano(cen(dia1(r), "#3E6E5E", .8), [mao_], cam=C0)


@pl(22.658, "despertador:-19@22.70~0.45", clima="frio")
def seis_horas():                                                               # o despertador toca: seis em ponto
    return plano(cen(beira, "#3E3A6E", .74), [lambda cr, t, d: despertador(cr, 540, 900, 1.08, t, k01(t, 22.69, 22.72)), riscos(540, 840, T(22.71), .36, 14, 420, 620, (1, 1, 1), 22)], cam=C0)


@pl(23.103, "porta_abre:-26@23.13~0.3", "porta_abre:-28@23.35~0.3", "canarinho:-32@23.11~0.6")
def portas():                                                                   # todas as portas se abrem na mesma hora
    q = ((PAI, 330, 23.11, .66), (J, 752, 23.22, .66), (CD, 138, 23.35, .60), (VD, 940, 23.44, .60), (MAE, 542, 23.54, .62))
    def f(cr, t, d):
        for x, y, w, h, a in ((262, 1144, 104, 300, 23.11), (712, 1144, 100, 300, 23.22)): t > T(a) and (rrect(cr, x, y, w, h, 4, H("#FFE9A8"), lw=8))
        for i, (L, x, a, s) in enumerate(q):
            k = pop_(t, a)
            if k > 0: V(L, x, 1500, s * max(.55, k), P(be=150, bd=150, ae=-20, ad=-20, expr="riso") if i % 2 == 0 else P(be=46, bd=150, ae=-112, expr="riso"), sem=1.0 + i, pulo=lambda t, d, i=i: 40 * abs(sen(t * 11 + i))).desenhar(cr, t, d)
    return plano(RUAC, [passaros(420, 4, 620, ini=-.1, s=1.3), f], cam=(540, 1130, 1.12), livre=True)


@pl(23.810, "torcida:-33@23.83~0.6", "apito_juiz:-24@24.45~0.3")
def largada_():                                                                 # todo mundo na linha de largada, com a corda no pe
    ps = [V(L, x, 1700, .88, at((23.810, P(be=30, bd=30, ae=-90, ad=-90, expr="feliz", olhar=(.5, 0))), (24.07, P(be=40, bd=40, ae=-100, ad=-100, agacha=60, curva=12, expr="bravo", olhar=(.8, .1)), .14), (24.48, P(be=70, bd=70, ae=-90, ad=-90, agacha=10, curva=22, inclina=14, expr="bravo", olhar=(.9, 0)), .07)), vira=1, sem=1.0 + i, idle=.4, pulo=lambda t, d, i=i: 34 * abs(sen(t * 15 + i * 1.1)) * (t < T(24.04)), amassa=lambda t, d, i=i: .045 * sen(t * 19 + i * 1.7) * (T(24.11) < t < T(24.48))) for i, (L, x) in enumerate(((VO, 128), (MAE, 312), (J, 498), (PAI, 690)))]
    g_ = at((23.810, P(bd=165, ad=0, be=20, expr="feliz", olhar=(-.6, 0))), (24.45, P(bd=60, ad=0, be=20, expr="riso", olhar=(-.6, 0)), .08)); n = V(N, 930, 1660, .82, lambda t: dict(g_(t), bd=165 + 11 * sen(t * 16)) if t < T(24.43) else g_(t), vira=-1, sem=1.0, mao_d=lambda cr, hx, hy: bandeira_xadrez(cr, hx, hy, .9, .2, 0))
    def gente(cr, t, d):
        for p in ps: presa(p, .88, lambda t, p=p: (p.x - 300, 1690), lw=13, h=14)(cr, t, d)
    return plano(cen(largada, "#6E5A5E", .72), [n, gente], cam=(540, 1270, 1.0), livre=True)


@pl(24.554, "passos:-22@24.57~0.8", "ov_corrida:-28@24.59~0.7")
def saiu():                                                                     # saiu correndo a rua inteira
    q = ((CD, -130, .74, 1585, 800), (VO, 90, .80, 1600, 760), (LEO, 330, .84, 1590, 820), (J, 560, .80, 1595, 780), (MAE, 30, 1.0, 1710, 860), (PAI, 420, 1.04, 1715, 840), (LARA, 230, .92, 1720, 900))
    def f(cr, t, d):
        for i, (L, x0, s, y, v) in enumerate(q):
            p = V(L, lambda t, d, x0=x0, v=v: x0 + v * t, y, s, P(be=30, bd=30, ae=-80, ad=-80, expr="riso" if i % 2 else "bravo", inclina=10, olhar=(.8, 0)), vira=1, corre=1.0, idle=.3, sem=1.0 + i); X_ = x0 + v * t
            poeira(X_ - 40, y, 4, .9)(cr, t, d); presa(p, s, lambda t, X_=X_, y=y: (X_ - 900, y - 20), lw=15 * s)(cr, t, d)
    return plano(RUAC, [f], cam=(540, 1290, 1.02), livre=True)


@pl(25.503, "ov_batida:-21@25.58", "vaso:-28@25.71", "louca:-28@25.87", "ov_batida:-21@26.05", "sinal_escola:-36@26.04~0.3", cortes=[(25.95, None)])
def com_tudo():                                                                 # e tudo que esta preso no pe vem atras, pulando
    b = lambda t, i, h=110: (h * abs(sen(t * 9 + i * 1.3)), .13 * sen(t * 9 + i * 2.1))
    def linha_(cr, t, itens, v):
        for i, (g, x0, y) in enumerate(itens): h, r = b(t, i); cr.save(); cr.translate(x0 + v * t, y - h); cr.rotate(r); g(cr, t); cr.restore()
    def f(cr, t, d):
        if t < T(25.95) - 1e-3:
            corda_(cr, folga(-400, 1680, 1500, 1680, 12 * sen(t * 30)), 18); poeira(lambda t: 500, 1710, 10, 2.4)(cr, t, d)
            linha_(cr, t, ((lambda c, a: esteira(c, 0, 0, .86, 0, a), 590, 1700), (lambda c, a: salada(c, 0, 0, .74, a), -40, 1700)), 520)
        else:
            u = t - T(25.95); corda_(cr, folga(-400, 1680, 1500, 1680, 12 * sen(t * 30)), 18); poeira(lambda t: 420, 1710, 10, 2.4)(cr, t, d); h, r = b(t, 0, 70); papelada(420 + 620 * u, 1100, T(25.97), 26, 800, ("#FFFFFF", "#FFF6DC"), 44, 1.4, 2.6, -2.4)(cr, t, d); cr.save(); cr.translate(150 + 620 * u, 1712 - h); cr.rotate(r * .6); aula(cr, 0, 0, .92, t); cr.restore()
    return plano(RUAC, [f], cam=(540, 1290, 1.0), livre=True)


# ==================================================================== 8. Durou ate as seis e dez
@pl(26.350, "apito_triste:-27@26.38~0.6", "chinelo:-24@26.62", "chinelo:-24@26.68", "impacto:-23@26.78")
def caem():                                                                     # acabou o folego: caem em fila, igual domino
    q = ((VO, 110, 26.51), (MAE, 245, 26.57), (J, 380, 26.63), (PAI, 505, 26.70))
    ps = [V(L, x, 1700, .74, at((26.34, P(be=40, bd=40, ae=-60, ad=-60, curva=14, agacha=26, expr="tonto", olhar=(0, .3))), (26.46, P(be=20, bd=20, ae=-20, ad=-20, curva=16, agacha=34, expr="tonto"), .12)), vira=1, sem=1.0 + i, idle=1.2, inclina=lambda t, d, a=a: 84 * k01(t, a, a + .16) ** 2, sombra=False) for i, (L, x, a) in enumerate(q)]
    def f(cr, t, d):
        for i, p in enumerate(ps[::-1]): p.desenhar(cr, t, d); t < T(q[::-1][i][2]) and [circ(cr, p.x + l * 108 + 16 * sen(t * 9 + i), 1210 + 100 * ((t * 2.4 + i * .3 + l * .2) % 1), 12, H("#7CC4F2"), lw=5) for l in (-1, 1)]
    return plano(RUAC, [poeira_pe(700, 1700, T(26.80), 10, 2.6), f], cam=(545, 1410, 1.08), livre=True)


@pl(26.888, "relogio_tique:-22@26.91~0.4", "ronco:-28@27.34~0.5")
def seis_e_dez():                                                               # o relogio da rua: passaram so dez minutos
    m = lambda t: 10 * ek(t, 26.92, 27.35)
    def f(cr, t, d):
        rrect(cr, 508, 1180, 64, 540, 8, H("#3C3A45"), lw=11); q = 1 + .06 * math.exp(-max(0, t - T(27.36)) * 9) * math.cos(max(0, t - T(27.36)) * 30) * (t > T(27.36)); cr.save(); cr.translate(540, 900); cr.scale(q, q); relogio(cr, 0, 0, 300, 6, m(t), "#E2553F"); cr.restore()
        esteira(cr, 205, 1700, .74); V(PAI, 20, 1604, .62, P(be=30, bd=60, ad=30, expr="tonto"), inclina=88, sombra=False, sem=1.0, idle=.9, amassa=lambda t, d: .04 * sen(t * 13)).desenhar(cr, t, d)
        salada(cr, 812, 1700, .64, t, bandeira=False); V(MAE, 700, 1716, .72, P(be=20, bd=20, expr="tonto", cab=12, agacha=165), sombra=False, sem=2.0, idle=.9).desenhar(cr, t, d); V(VO, 928, 1726, .66, P(be=10, bd=10, expr="tonto", cab=-10, agacha=165), sombra=False, sem=3.0, idle=.9).desenhar(cr, t, d)
        for i in range(3): u = (t * 1.1 + i / 3) % 1; cr.save(); cr.translate(905 + 60 * u + 20 * sen(u * 8), 1290 - 230 * u); cr.scale(.5 + .5 * u, .5 + .5 * u); texto(cr, "Z", 0, 0, 90, (1, 1, 1), contorno=B.LINHA, lw=16); cr.restore()
    return plano(RUAC, [f], cam=(540, 1310, 1.0), livre=True)


# ==================================================================== 9. Ai eu fui contar as coisas do meu pai. E no fim da corda, la atras de tudo, tinha uma caixinha
@pl(27.970, "risco_caneta:-27@28.06~0.4", cortes=[(28.26, (520, 1200, 1.42))])
def anota():                                                                    # o Nino com caderno e lapis
    n = V(N, 520, 1700, 1.30, at((27.92, P(be=52, ae=-96, bd=60, ad=-100, frente=(True, True), expr="feliz", olhar=(-.2, .7))), (28.25, P(be=52, ae=-96, bd=60, ad=-104, frente=(True, True), expr="pensativo", olhar=(.8, -.2)), .12)), vira=1, sem=1.0, idle=.4)
    def cd(cr, t, d): x, y = mao(cr, -1); caderno(cr, x + 60, y - 40, .92, -.10, 1 + int(max(0, t - T(28.00)) / .11)); a, b = mao(cr, 1); S.lapis(cr, a - 50 + 26 * sen(t * 40), b - 30, .7, .62); circ(cr, a, b, 34, N["pele"], lw=8)
    return plano(RUA, [lambda cr, t, d: corda_(cr, folga(-300, 1690, 1500, 1690, 5), 22), n, cd], cam=(540, 1270, 1.08), livre=True)


_CONTA = [28.43 + .292 * i for i in range(6)]


@pl(28.429, *[f"ov_pisca:-{26 - i // 2}@{a + .01:.3f}" for i, a in enumerate(_CONTA)], cortes=[(a, None) for a in _CONTA[1:]])
def conta():                                                                    # 1, 2, 3... quanta coisa que ele prometeu
    co = (("#F7C948", "#FFDD7A"), ("#7CC4F2", "#A2D8F7"), ("#F2879B", "#F7A9B8"), ("#8FD08A", "#ABDEA6"), ("#B79BE8", "#CBB6F0"), ("#F2A05A", "#F7BC86"))
    ob = (lambda c, t: esteira(c, 470, 1330, 1.12, 0, t), lambda c, t: violao(c, 470, 1130, 1.10, .12 * sen(t * 9), t), lambda c, t: aula(c, 540, 1330, .86, t), lambda c, t: latas(c, 480, 1310, 1.30), lambda c, t: livros(c, 480, 1310, 1.30, 7), lambda c, t: bicicleta(c, 500, 1310, 1.10, t * 5))
    i_ = lambda t: max(i for i, a in enumerate(_CONTA) if t >= T(a) - 1e-3 or i == 0)
    def f(cr, t, d):
        i = i_(t); u = t - T(_CONTA[i]); raios(*co[i], y=1000)(cr, t, d); e = 1 + .16 * math.exp(-u * 20) * math.cos(u * 40); cr.save(); cr.translate(540, 1330); cr.scale(2 - e, e); cr.translate(-540, -1330); ob[i](cr, t); cr.restore(); cr.save(); cr.translate(225, 400); cr.scale(e * 1.15 - .15, e * 1.15 - .15); texto(cr, str(i + 1), 0, 110, 330, (1, 1, 1), contorno=B.LINHA, lw=34); cr.restore()
    return plano(None, [f], cam=C0)


@pl(30.149, "passos:-29@30.17~1.5", "vento:-33@30.17~1.6", cortes=[(30.73, None), (31.56, None)])
def fim_da_corda():                                                             # ele segue a corda: de dia, de tarde e de noite
    h_ = lambda t: 0 if t < T(30.73) - 1e-3 else 1 if t < T(31.56) - 1e-3 else 2
    def fundo(cr, t, d): colinas(("dia", "tarde", "noite")[h_(t)])(cr, t, d)
    def f(cr, t, d):
        i = h_(t); q = corda_longe(cr, fase=i * 1.9); u0, u1, a, b = ((.20, .32, 30.149, 30.73), (.36, .47, 30.73, 31.56), (.52, .60, 31.56, 32.32))[i]; u = u0 + (u1 - u0) * k01(t, a, b); x, y = q(u); s = 1.02 * (y - 1200) / (2100 - 1200) * 1.75; w = t * 2.6
        if i == 2: ellipse(cr, x + 20, y - 34, 190, 44, (1, .95, .65), stroke=False, alfa=.55)
        V(N, x + 70 * s, y, s, P(be=20, bd=100 if i == 2 else 20, expr="serio", fundo_z=True), costas=True, andar=w, anda=False, sem=1.0).desenhar(cr, t, d)
    return plano(cen(fundo, "#4E5A4E", .74), [f], cam=(540, 1230, 1.0), livre=True)


@pl(32.318, "noite_grilos:-33@32.318~1", "ov_interruptor:-28@32.34", "plic:-24@32.62", clima="frio", cortes=[(32.61, (540, 1700, 2.5))])
def achou():                                                                    # no fim de tudo, sozinha: uma caixinha
    n = V(N, ate(60, 230, 32.25, 32.51, True), 1760, .92, at((32.318, P(bd=80, ad=-10, expr="surpreso", olhar=(.8, .3))),), vira=1, sem=1.0, mao_d=lambda cr, hx, hy: (rrect(cr, hx - 14, hy - 16, 74, 32, 8, H("#3C3A45"), lw=7), rrect(cr, hx + 52, hy - 24, 26, 48, 6, H("#F2C230"), lw=7)))
    def po(cr, t, d): [circ(cr, 400 + (i * 83) % 290 + 14 * sen(t * 2 + i), 1330 + ((i * 131 + t * 50) % 380), 5 + i % 3, (1, .97, .8), stroke=False, alfa=.75) for i in range(16)]
    return plano(cen(lambda cr, t, d: lote(cr, t, d, False, t > T(32.36)), "#2E2A5E", .74), [lambda cr, t, d: corda_(cr, folga(-400, 1790, 470, 1722, 20), 16), lambda cr, t, d: caixinha(cr, 540, 1752, .62), po, lambda cr, t, d: t < T(32.61) - 1e-3 and n.desenhar(cr, t, d)], cam=(540, 1330, 1.0), livre=True)


# ==================================================================== 10. Era a menor de todas. Eu tentei levantar. Nem mexeu
@pl(33.250, "ov_batida:-29@33.27", "ov_batida:-25@33.37", "ov_batida:-27@33.46", "pop:-28@33.50", "plic:-28@33.67", cortes=[(34.01, (905, 1585, 2.3))])
def fila_tam():                                                                 # em fila, da maior pra menor
    q = ((lambda c, t: violao(c, 0, -150, .92, 0, t), 132, 33.25), (lambda c, t: esteira(c, 0, 0, .56, 0, t), 360, 33.36), (lambda c, t: latas(c, 0, 0, .66), 622, 33.45), (lambda c, t: livros(c, 0, 0, .62, 4), 808, 33.49), (lambda c, t: caixinha(c, 0, 0, .62, argola=False), 950, 33.65))
    def f(cr, t, d):
        for g, x, a in q:
            u = t - T(a)
            if u < -.10: continue
            y = 1700 - 700 * max(0, -u / .10) ** 2; e = 1 - .12 * math.exp(-max(0, u) * 14) * math.cos(max(0, u) * 34) * (u >= 0); cr.save(); cr.translate(x, y); cr.scale(2 - e, e); g(cr, t); cr.restore(); poeira_pe(x, 1704, T(a), 5, .9)(cr, t, d)
        if t > T(34.01) - 1e-3: k = ek(t, 34.01, 34.25); braco_entra(cr, 1210, 1330, 1110 - 60 * k + 8 * sen(t * 16), 1560 + 60 * k, N["camisa"], N["pele"], 58, .5, True)
    return plano(cen(lote, "#6E6A4A", .74), [f], cam=(540, 1300, 1.02), livre=True)


@pl(34.866, "ov_sopro:-31@34.90", "racao:-31@35.03~0.6", clima="dia", cortes=[(35.21, (540, 1370, 1.45))])
def tenta():                                                                    # o Nino tenta erguer a caixinha com as duas maos
    k = lambda t: ek(t, 35.01, 35.14); tm = lambda t: 5 * sen(t * 62) * k(t)
    def pn(t): a = 66 - 26 * k(t); L1, L2 = alcance(N, 1.35, -70, -74, -1, 1, agacha=a), alcance(N, 1.35, 70, -74, 1, 1, agacha=a); return P(be=L1[0], ae=L1[1], bd=L2[0], ad=L2[1], frente=(True, True), agacha=a, curva=2, expr="bravo" if t > T(35.03) else "feliz", olhar=(0, .9))
    n = V(N, lambda t, d: 540 + tm(t), 1690, 1.35, pn, sem=1.0, idle=0, anda=False, corar=lambda t, d: .9 * k01(t, 35.03, 35.57))
    return plano(cen(lote, "#6E6A4A", .74), [n, lambda cr, t, d: caixinha(cr, 540, 1716, .98), lambda cr, t, d: [circ(cr, *mao(cr, 1), 1, N["pele"], stroke=False)] if 0 else None, gotas(540, 1040, T(35.30), 6, 560, .55, "#7CC4F2", 21, .36, 2.5), gotas(540, 1040, T(35.66), 6, 560, .55, "#7CC4F2", 19, .36, 2.1)], cam=(540, 1290, 1.02), livre=True)


@pl(35.986, "ov_sopro:-26@36.00", "impacto:-24@36.25", "pombo:-31@36.42~0.3")
def nem_mexeu():                                                                # ele cai pra tras; a caixinha continua no mesmo lugar
    p_ = lambda t: k01(t, 36.00, 36.25)
    n = V(N, lambda t, d: 520 + 170 * p_(t), 1480, 1.0, at((35.986, P(be=100, bd=100, ae=30, ad=30, expr="surpreso")), (36.25, P(be=40, bd=40, expr="tonto"), .08)), vira=-1, sem=1.0, anda=False, inclina=lambda t, d: -34 * p_(t), agacha=lambda t, d: 120 * k01(t, 36.19, 36.26), pulo=lambda t, d: 330 * sen(p_(t) * 3.14))
    return plano(cen(lote, "#6E6A4A", .74), [n, estrelas_tonto(lambda t, d: (850, 1080), T(36.28), 9, 150, 4), poeira_pe(690, 1490, T(36.25), 8, 1.8), lambda cr, t, d: caixinha(cr, 330, 1720, 2.3)], cam=(540, 1310, 1.0), livre=True)


# ==================================================================== 11. O meu tio tentou. A gente tentou junto. Nada
@pl(36.730, "ov_sopro:-29@36.77", "rachadura:-25@37.03~0.4", "whoosh:-24@37.56", "impacto:-20@37.86", cortes=[(37.02, (540, 1180, 1.42)), (37.53, None)])
def tio_():                                                                     # o tio forte puxa ate voar pra tras
    k = lambda t: ek(t, 36.90, 37.01); u_ = lambda t: k01(t, 37.56, 37.85)
    def pt(t):
        if t > T(37.85): return P(be=70, bd=70, ae=10, ad=10, expr="tonto", agacha=150)
        if t > T(37.56): return P(be=130, bd=130, ae=20, ad=20, expr="surpreso")
        if t < T(36.88): return P(be=60, bd=60, ae=-150, ad=-150, expr="feliz", peito=1.0)
        a = 128 - 34 * k(t); L1, L2 = alcance(TIO, 1.25, -84, -70, -1, 1, agacha=a), alcance(TIO, 1.25, 84, -70, 1, 1, agacha=a); return P(be=L1[0], ae=L1[1], bd=L2[0], ad=L2[1], frente=(True, True), agacha=a, expr="bravo", olhar=(0, .9))
    p = V(TIO, lambda t, d: 540 + 5 * sen(t * 60) * k(t) * (t < T(37.56)) + 230 * u_(t), lambda t, d: 1690 - 150 * u_(t), lambda t, d: 1.25 - .52 * u_(t), pt, sem=1.0, idle=.1, anda=False, corar=lambda t, d: k01(t, 36.95, 37.27), pulo=lambda t, d: 300 * sen(u_(t) * 3.14))
    def racha(cr, t, d):
        if t > T(37.85): [linha(cr, [(770, 1120), (770 + 120 * math.cos(a), 1120 + 120 * sen(a)), (770 + 250 * math.cos(a + .18), 1120 + 250 * sen(a + .18))], H("#8A4A34"), 11) for a in (-2.9, -2.3, -1.7, -1.0, -.3, .3)]
    return plano(cen(lote, "#6E6A4A", .74), [racha, p, lambda cr, t, d: caixinha(cr, 540, 1716, .98), gotas(540, 1010, T(37.09), 6, 700, .5, "#7CC4F2", 24, .27, 2.5), gotas(540, 1010, T(37.27), 6, 700, .5, "#7CC4F2", 22, .27, 2.0), riscos(770, 1120, T(37.85), .16, 11, 190, 330, (1, 1, 1), 20)], cam=(540, 1290, 1.0), livre=True)


@pl(38.038, "vizinhos_oh:-33@38.13~0.6", "linha_puxao:-23@38.28~0.6", "linha_puxao:-23@38.62~0.4", "chinelo:-29@38.73", cortes=[(38.49, (640, 1400, 1.62)), (38.67, None)])
def cabo_guerra():                                                              # a familia inteira puxando a caixinha pela corda
    q = ((N, 335, .76), (LARA, 462, .76), (MAE, 598, .76), (PAI, 742, .78), (TIO, 890, .76)); g = lambda t: 16 * sen(t * 13)
    def f(cr, t, d):
        caixinha(cr, 146, 1700, .92); hs = []
        for i, (L, x, s) in enumerate(q): p = V(L, x + g(t - i * .03), 1700, s, P(bd=84, ad=-4, be=72, ae=-20, inclina=-15 - 4 * sen(t * 13), curva=-5, expr="bravo", olhar=(.9, .1), agacha=12), vira=-1, sem=1.0 + i, idle=.2, anda=False); p.desenhar(cr, t, d); hs.append(mao(cr, 1))
        corda_(cr, [(242, 1660)] + hs + [(hs[-1][0] + 120, hs[-1][1] + 70)], 18); [circ(cr, a, b, 21 if i > 1 else 19, L[0]["pele"], lw=7) for i, ((a, b), L) in enumerate(zip(hs, q))]
    return plano(cen(lote, "#6E6A4A", .74), [poeira(960, 1704, 8, 1.4, -1), f], cam=(550, 1330, 1.06), livre=True)


@pl(39.257, "impacto:-23@39.42", "papagaio:-60@39.39")
def monte():                                                                    # cai todo mundo num monte so
    u = lambda t: 1 + .10 * math.exp(-max(0, t - T(39.42)) * 10) * math.cos(max(0, t - T(39.42)) * 30)
    def f(cr, t, d):
        k = 1 - (1 - k01(t, 39.22, 39.42)) ** 2; cr.save(); cr.translate(600, 1700 - 420 * (1 - k)); cr.scale(2 - u(t), u(t)); cr.translate(-600, -1700)
        for L, x, y, s, r, e, i in ((TIO, 250, 1640, .84, 88, "tonto", 1), (PAI, 960, 1530, .84, -88, "tonto", 2), (MAE, 310, 1420, .80, 88, "tonto", 3)): V(L, x, y, s, P(be=40 + 20 * sen(t * 9 + i), bd=50, expr=e), inclina=r, sombra=False, sem=float(i), idle=.6).desenhar(cr, t, d)
        V(N, 600, 1470, .86, P(be=30, bd=30, expr="tonto", agacha=165), sombra=False, sem=4.0, idle=1.0).desenhar(cr, t, d); cr.restore(); caixinha(cr, 130, 1722, 1.02)
    return plano(cen(lote, "#6E6A4A", .74), [poeira_pe(600, 1690, T(39.42), 12, 3.4), f, estrelas_tonto(lambda t, d: (600, 900), T(39.48), 9, 170, 4)], cam=(560, 1300, 1.0), livre=True)


# ==================================================================== 12. A esteira pesava cem quilos. A caixinha pesava mais
YB, SB = 1560, 1.02
@pl(40.070, "ov_batida:-20@40.25", "boing:-29@40.30~0.4", "carimbo:-21@41.02", clima="dentro", cortes=[(40.99, (540, 1130, 1.22))])
def pesa_esteira():                                                             # na balanca do armazem: a esteira da cem quilos
    h = 40.25; k = lambda t: 0 if t < T(h) else 1 - math.exp(-(t - T(h)) * 3.4) * math.cos((t - T(h)) * 14) + .006 * sen(t * 60)      # o ponteiro passa, volta e so entao para, tremendo com o peso
    bx = lambda t: 0 if t < T(h) else 34 * (1 - math.exp(-(t - T(h)) * 14) * math.cos((t - T(h)) * 26))
    def f(cr, t, d):
        tr = 5 * sen(t * 52) * (t > T(h)) * (.35 + .65 * math.exp(-max(0, t - T(h)) * 2)); balanca(cr, 540 + tr * .5, YB, SB, k(t), bx(t)); y = YB - 562 * SB + bx(t) * SB - (900 * (1 - k01(t, 40.06, h) ** 2) if t < T(h) else 0); esteira(cr, 540 + tr, y, .84, .012 * sen(t * 23) * (t > T(h)), t, 1.0 if t > T(h) else 0)
        a = pop_(t, 41.02); a > 0 and (cr.save(), cr.translate(540, 1240), cr.rotate(-.07), cr.scale(a, a), rrect(cr, -270, -104, 540, 190, 26, H("#FFF6DC"), lw=13), texto(cr, "100 KG", 0, 38, 130, H("#C0432F")), cr.restore())
    return plano(cen(armazem, "#4E5A7A", .74), [f], cam=(540, 1090, 1.0), livre=True)


@pl(41.929, "impacto:-23@42.09", "ov_corrida:-34@42.18~0.4", "boing:-26@42.62~0.4", "vaso:-29@42.62", clima="dentro", cortes=[(42.58, (540, 1150, 1.26))])
def pesa_caixa():                                                               # a caixinha: o prato afunda, o ponteiro roda ate a mola pular
    h, e = 42.09, 42.62; bx = lambda t: 0 if t < T(h) else 150 * (1 - math.exp(-(t - T(h)) * 14) * math.cos((t - T(h)) * 22))
    def f(cr, t, d):
        u = t - T(e); balanca(cr, 540, YB, SB, 0 if t < T(h) else 6.5 * k01(t, h, e) ** 1.4 * 2, bx(t), num=u < 0); y = YB - 562 * SB + bx(t) * SB - (800 * (1 - k01(t, 41.929, h) ** 2) if t < T(h) else 0); caixinha(cr, 540, y, .80, argola=False)
        if u > 0: k = 1 - math.exp(-u * 12) * math.cos(u * 30); [linha(cr, [(540, YB - 275), (540 + 170 * math.cos(a), YB - 275 + 170 * sen(a))], B.LINHA, 7) for a in (.3, 1.4, 2.6, 3.9, 5.2)]; mola(cr, 560, YB - 290, 420 * k, 44, 7, .45); mola(cr, 510, YB - 290, 300 * k, 36, 6, -.7)
    return plano(cen(armazem, "#4E5A7A", .74), [f, riscos(540, YB - 560, T(h), .22, 12, 240, 430, (1, 1, 1), 22), papelada(540, YB - 280, T(e), 18, 1300, ("#D8DDE6", "#F2C230", "#E2553F"), 34, 1.0, 4.4), fumaca(540, YB - 300, T(e), .26, 120)], cam=(540, 1090, 1.0), livre=True)


@pl(42.901, "impacto:-22@43.05", "whoosh:-23@43.09", "passaro_canto_triste:-60@43.29")
def gangorra_():                                                                # na gangorra: a caixinha desce e a esteira sai voando
    h = 43.05; an = lambda t: -.30 + .60 * (1 - math.exp(-max(0, t - T(h)) * 26)) if t > T(h) else -.30
    g = S70.gangorra(lambda t: an(t), 540, 1660, 400)
    def f(cr, t, d):
        g[0](cr, t, d); a, b = g[1](t, -1), g[1](t, 1); u = t - T(h)
        if u < 0: esteira(cr, a[0] + 30, a[1] - 6, .60, an(t), 0); caixinha(cr, b[0], b[1] - 10 - 700 * (1 - k01(t, 42.85, h) ** 2), .72)
        else: esteira(cr, a[0] + 30 - 60 * u, a[1] - 6 - 2300 * u + 900 * u * u, .60, an(t) - 5.5 * u, 0); caixinha(cr, b[0], b[1] - 8, .72)
    n = V(N, 540, 1470, .84, at((42.901, P(expr="feliz", olhar=(.6, -.6))), (43.09, P(be=150, bd=150, expr="surpreso", olhar=(-.5, -1)), .10)), sem=1.0)
    return plano(cen(lambda cr, t, d: S70.parque(cr, t, d, alegre=True), "#5E6E4E", .74), [n, f, poeira_pe(880, 1700, T(h), 8, 2.0)], cam=(540, 1270, 1.0), livre=True)


# ==================================================================== 13. Eu abri. Tinha uma pipa. E um papel
@pl(43.870, "ov_buzz:-60@43.86", "porta_abre:-25@44.06~0.4", "brilho:-29@44.51~0.5", clima="dentro", cortes=[(44.85, (560, 850, 1.24))])
def abre_():                                                                    # visto de dentro da caixinha: a tampa abre e aparecem os dois
    n = V(N, 430, 1500, 1.35, at((43.85, P(be=60, bd=60, expr="serio", olhar=(0, .6))), (44.51, P(be=60, bd=60, expr="surpreso", olhar=(0, .7)), .12)), so_busto=True, sombra=False, sem=1.0)
    p = V(PAI, 780, 1600, 1.15, at((43.85, P(expr="neutro", olhar=(-.2, .6))), (44.70, P(expr="medo", olhar=(-.2, .7)), .12)), so_busto=True, sombra=False, sem=2.0)
    q = lambda cr, t, d: cen(lambda c, a, b: t > T(44.05) and (p.desenhar(c, t, d), n.desenhar(c, t, d)), "#241E38", 1.0)(cr, t, d)
    return plano(cen(dentro_caixa(lambda t: max(ek(t, 44.04, 44.43), .04 + .09 * abs(sen(t * 24))), q), "#3A2018", .8), [], cam=C0)


@pl(45.067, "magia_sobe:-28@45.09~0.6", "ov_sopro:-28@45.26")
def pipa_():                                                                    # sai de dentro uma pipa desbotada, cheia de po
    k = lambda t: ek(t, 45.067, 45.34); n = V(N, 262, 1700, 1.02, at((45.067, P(be=30, bd=40, expr="surpreso", olhar=(.7, .2))), (45.26, P(be=46, bd=60, ae=-70, ad=30, expr="surpreso", olhar=(.6, -.8)), .14)), vira=1, sem=1.0)
    def f(cr, t, d):
        caixinha(cr, 640, 1712, 1.25, abre=1); u = k(t); pipa(cr, 640, 1560 - 620 * u, .30 + 1.05 * u, .16 * sen(t * 7) * u, t, gasta=.85, rabo=int(6 * u), larg=.12 + .88 * ek(t, 45.18, 45.43))
        [circ(cr, 520 + (i * 61) % 260 + 16 * sen(t * 5 + i), 900 + ((i * 97) % 380) + 520 * max(0, t - T(45.26)) * (.4 + .1 * (i % 5)), 6 + 2 * (i % 3), H("#F3E7D2"), stroke=False, alfa=.85) for i in range(18) if t > T(45.26)]
    return plano(cen(lote, "#6E6A4A", .74), [pisca([(470, 700), (830, 760), (560, 1180), (780, 1120)], T(45.34), .5, 46, (1, 1, .85)), f, n], cam=(540, 1270, 1.0), livre=True)


@pl(46.086, "papel_amassa:-28@46.10", "ov_sopro:-33@46.13")
def cai_papel():                                                                # e um papel cai do meio da pipa
    u = lambda t: k01(t, 46.08, 46.63)
    def f(cr, t, d): v = u(t); pipa(cr, 690, 600, 1.35, .10 * sen(t * 7), t, gasta=.85); cr.save(); cr.translate(650 - 66 * ease(v) + 150 * sen(v * 7) * (1 - v), 700 + 560 * v); cr.rotate(.5 * sen(v * 9) * (1 - v)); cr.scale(.36, .36); bilhete(cr, 0, 0, 1, 0, 0, 0); cr.restore()
    n = V(N, 300, 1720, 1.15, at((46.086, P(be=60, bd=60, expr="surpreso", olhar=(.6, -.8))), (46.42, P(be=70, bd=70, ae=-60, ad=-60, frente=(True, True), expr="surpreso", olhar=(.6, -.2)), .14)), vira=1, sem=1.0)
    return plano(cen(lote, "#6E6A4A", .74), [n, f], cam=(540, 1230, 1.0), livre=True)


@pl(46.798, "risco_caneta:-27@46.90~0.4", "risco_caneta:-27@47.65~0.4", "risco_caneta:-26@48.30~0.35", clima="dentro", cortes=[(47.61, (540, 850, 1.16)), (48.27, (540, 760, 1.34))])
def papel_():                                                                   # SOLTAR COM O NINO. DOMINGO.
    n = lambda t: 0 if t < T(46.87) else 1 if t < T(47.63) else 2 if t < T(48.30) else 3
    def f(cr, t, d):
        for l in (-1, 1): B._tubo(cr, [(540 + l * 560, 1760), (540 + l * 425, 1290)], 176, N["camisa"], brilho=.2); B._tubo(cr, [(540 + l * 452, 1384), (540 + l * 418, 1200)], 118, N["pele"]); circ(cr, 540 + l * 410, 1150, 82, N["pele"], lw=11)
        cr.save(); cr.translate(540, 780 + 7 * sen(t * 3.4)); cr.rotate(.024 * sen(t * 4.4)); bilhete(cr, 0, 0, 1.16, 0, n(t), k01(t, 47.65, 48.16)); cr.restore()
        for l in (-1, 1): B._tubo(cr, [(540 + l * 420, 1176), (540 + l * 322, 1106)], 62, N["pele"])
    return plano(raios("#8A6BC9", "#9A7DD6"), [f], cam=C0)


# ==================================================================== 14. Fazia quatro anos daquele domingo
@pl(48.500, "coracao:-26@48.66~0.4", clima="dentro")
def olhos_():                                                                   # o Nino levanta os olhos do papel
    n = V(N, 540, 2130, 2.55, at((48.630, P(expr="surpreso", olhar=(0, .9))), (48.76, P(expr="triste", olhar=(.5, -.3)), .10)), so_busto=True, sombra=False, sem=1.0, idle=.2)
    return plano(cen(lote, "#6E6A4A", .74), [fininho(n, .55), lambda cr, t, d: (cr.save(), cr.translate(540 + 4 * sen(t * 41), 1690 + 90 * ek(t, 48.73, 48.84) + 3 * sen(t * 33)), cr.rotate(.010 * sen(t * 37)), cr.scale(1.5, 1.5), rrect(cr, -330, -200, 660, 700, 10, H("#FFF6DC"), lw=9), cr.restore())], cam=(540, 1130, 1.12), livre=True)


_CRESCE = ((48.94, .56), (49.21, .66), (49.38, .77), (49.58, .88), (49.77, .99))


@pl(48.940, "ov_pisca:-28@49.21", "ov_pisca:-27@49.38", "ov_pisca:-26@49.58", "ov_pisca:-25@49.77", clima="dentro")
def marcas_():                                                                  # quatro riscos no batente: quatro anos
    i_ = lambda t: max(i for i, (a, _) in enumerate(_CRESCE) if t >= T(a) - 1e-3)
    s = lambda t, d: _CRESCE[i_(t)][1] * (1 + .10 * math.exp(-(t - T(_CRESCE[i_(t)][0])) * 14) * (i_(t) > 0))
    n = V(N, 400, 1700, s, lambda t: P(be=9, bd=9, expr=("feliz", "riso", "feliz", "serio", "triste")[i_(t)], olhar=(.3, .1)), sem=1.0, amassa=lambda t, d: -.055 * abs(sen(t * 12)) * (t < T(49.21)))                      # estica na ponta do pe pra parecer maior
    def m(cr, t, d):
        for i, (a, q) in enumerate(_CRESCE):
            if t >= T(a) - 1e-3: y = 1700 - 598 * q; linha(cr, [(604, y), (696, y)], H("#E2553F"), 13)
        i = i_(t); k = 1 + .35 * math.exp(-(t - T(_CRESCE[i][0])) * 14); i and (texto(cr, str(i), 868, 1290, 330 * k, H("#E2553F"), contorno=B.LINHA, lw=26), texto(cr, "ANO" if i == 1 else "ANOS", 868, 1420, 104, B.LINHA))
    return plano(cen(marcas, "#5E7A8E", .74), [m, n], cam=(590, 1330, 1.16), livre=True)


@pl(50.101, "relogio_tique:-24@50.12~0.9", "suspiro:-31@50.54", clima="sepia")
def espera():                                                                   # naquele domingo, o pequeno esperou com a pipa ate escurecer
    p = V(N, 400, 1690, .84, at((50.101, P(be=60, ae=-60, bd=20, expr="riso", olhar=(.8, -.1))), (50.36, P(be=40, ae=-50, bd=10, expr="serio", olhar=(.8, 0), agacha=165), .12), (50.62, P(be=30, ae=-50, bd=10, expr="triste", olhar=(0, .8), agacha=165, cab=9), .16)), vira=1, sem=1.0, pulo=lambda t, d: 46 * abs(sen(t * 17)) * (t < T(50.31)))
    return plano(cen(hall(lambda t: k01(t, 50.12, 50.79)), "#6E4A3E", .74), [lambda cr, t, d: pipa(cr, 205, 1440 + 60 * k01(t, 50.36, 50.46) - 30 * abs(sen(t * 17)) * (t < T(50.31)), .92, -.12 + .05 * sen(t * 7), .4, gasta=0, rabo=3), p], cam=(520, 1230, 1.10), livre=True)


# ==================================================================== 15. O meu pai leu e nao falou nada. Pegou a pipa com uma mao, e a minha mao com a outra
@pl(50.890, "papel_amassa:-31@50.92", cortes=[(51.30, (412, 1080, 1.78))])
def le():                                                                       # o pai le o papel que ele mesmo escreveu
    q = P(be=44, bd=44, ae=-100, ad=-100, frente=(True, True)); p = V(PAI, 430, 1710, 1.18, at((50.88, dict(q, expr="neutro", olhar=(0, .8))), (51.27, dict(q, expr="medo", olhar=(0, .8)), .14), (51.87, dict(q, expr="triste", olhar=(0, .9), cab=6), .2)), sem=1.0, idle=.3)
    n = V(N, 862, 1710, .96, P(be=10, bd=10, expr="triste", olhar=(-.7, -.7)), vira=1, sem=2.0)
    def pp(cr, t, d): cr.save(); cr.translate(430, 1300); cr.scale(.40, .40); poly(cr, [(-330, -300), (330, -300), (330, 320), (-330, 320)], H("#F3E4C2"), lw=22); cr.restore(); [circ(cr, 430 + l * 118, 1330, 34, PAI["pele"], lw=8) for l in (-1, 1)]
    return plano(cen(lote, "#6E6A4A", .74), [p, pp, lambda cr, t, d: t < T(51.30) - 1e-3 and n.desenhar(cr, t, d)], cam=(560, 1240, 1.0), livre=True)


@pl(52.022, "coracao:-24@52.03~0.5", "plic:-26@52.55")
def nada():                                                                     # abre a boca, nao sai nada, cai uma lagrima
    p = V(PAI, 540, 2230, 2.15, at((52.022, P(expr="surpreso", olhar=(.4, .2))), (52.18, P(expr="triste", olhar=(.3, .5), cab=5), .12)), so_busto=True, sombra=False, sem=1.0, idle=.2)
    def lag(cr, t, d):
        u = t - T(52.21)
        if u > 0: y = 960 + 5200 * u * u * u + 330 * u; y < 1570 and (cr.new_path(), cr.move_to(468, y - 66), cr.curve_to(508, y, 500, y + 40, 468, y + 40), cr.curve_to(436, y + 40, 428, y, 468, y - 66), B.fill_stroke(cr, H("#7CC4F2"), lw=9))
    return plano(cen(lote, "#6E6A4A", .74), [fininho(p, .6), lambda cr, t, d: (rrect(cr, 90, 1420, 900, 1000, 14, H("#FFF6DC"), lw=12), [(B._tubo(cr, [(540 + l * 640, 2150), (540 + l * 500, 1690)], 210, PAI["camisa"], brilho=.2), B._tubo(cr, [(540 + l * 520, 1760), (540 + l * 478, 1600)], 128, PAI["pele"]), circ(cr, 540 + l * 462, 1540, 88, PAI["pele"], lw=11), B._tubo(cr, [(540 + l * 456, 1560), (540 + l * 356, 1510)], 68, PAI["pele"])) for l in (-1, 1)], t > T(52.47) and ellipse(cr, 468, 1580, 34 * k01(t, 52.43, 52.64), 20 * k01(t, 52.43, 52.64), H("#BFD9E6"), stroke=False)), lag], cam=(540, 960, 1.0), livre=True)


@pl(52.901, "ov_sopro:-28@52.94", "racao:-31@53.23~0.2", "magia_sobe:-32@53.31~0.6", clima="dentro")
def pega_pipa():                                                                # a mao grande dele pega a pipa, e a cor volta
    g = lambda t: ek(t, 52.88, 53.22); up = lambda t: ek(t, 53.28, 53.65)
    def f(cr, t, d):
        y = 1130 - 250 * up(t); pipa(cr, 540, y, 1.75, -.10 + .14 * up(t) + .05 * sen(t * 8) * up(t), t, gasta=.85 * (1 - ek(t, 53.31, 53.84)), rabo=6)
        cen(lambda c, a, b: maozona(c, 540, -420 + 1110 * g(t) - 250 * up(t), 1.35, 0, PAI["pele"], PAI["camisa"], dedos=(1, 1, 1, 1) if t < T(53.22) else (.55, .55, .55, .55), pol=1 if t < T(53.22) else .5), "#241E38", 1.0)(cr, t, d)
    return plano(cen(lambda cr, t, d: (rrect(cr, -320, -320, 1740, 2600, 0, H("#A9CB74"), stroke=False), [poly(cr, [(a, b), (a + 26, b), (a + 13 + 8 * sen(t * 2 + i), b - 60)], H("#8DB85C"), lw=5) for i, (a, b) in enumerate(((k * 211) % 1500 - 200, (k * 137) % 1900 + 60) for k in range(34))]), "#6E8A4A", .74), [f, pisca([(300, 800), (780, 760), (360, 1250), (740, 1290)], T(53.39), .5, 56, (1, 1, .85))], cam=C0)


@pl(54.172, "adesivo_plec:-26@54.67", "coracao:-25@54.72~0.4", clima="dentro")
def maos_dadas():                                                               # a mao pequena entra na mao grande
    k = lambda t: ek(t, 54.19, 54.64)
    def f(cr, t, d):
        q = 10 * sen(max(0, t - T(54.67)) * 9) * (t > T(54.67)); u = k(t); X, Y = -40 + 520 * u, 260 + 560 * u + q; x2, y2 = 1160 - 560 * u, 1560 - 610 * u + q; L_ = lambda a, b, w: (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w)
        A, C = (-300 + 160 * u, -420), (1330 - 130 * u, 2050); B._tubo(cr, [C, (x2, y2)], 118, N["pele"]); B._tubo(cr, [C, L_(C, (x2, y2), .52)], 172, N["camisa"], brilho=.2); circ(cr, x2 - 16, y2 - 24, 82, N["pele"], lw=12)
        B._tubo(cr, [A, (X, Y)], 186, PAI["pele"]); B._tubo(cr, [A, L_(A, (X, Y), .60)], 262, PAI["camisa"], brilho=.2); circ(cr, X + 26, Y + 34, 126, PAI["pele"], lw=13)
        a = .72 + .28 * k01(t, 54.59, 54.69); c_ = 1 - k01(t, 54.56, 54.65); c_ > 0 and [B._tubo(cr, [(x2 - 40 + i * 34, y2 - 74 + i * -6 + (i == 3) * 26), (x2 - 92 + i * 34 + 14 * i, y2 - 74 - 88 * c_ + i * 4)], 40, N["pele"]) for i in range(4)]; c_ > 0 and circ(cr, x2 - 16, y2 - 24, 74, N["pele"], stroke=False); [B._tubo(cr, [(X + 96 - i * 50, Y + 40 + i * 34), (X + 96 - i * 50 + 118 * a, Y + 40 + i * 34 + 96 * a)], 64, PAI["pele"]) for i in range(4)]; circ(cr, X + 14, Y + 26, 104, PAI["pele"], stroke=False)
    return plano(raios("#F2A05A", "#F7BC86"), [f, pisca([(540, 560), (330, 1160), (780, 1160), (860, 640)], T(54.69), .45, 60, (1, 1, .9))], cam=C0)


@pl(54.954, "passos:-29@54.97~0.5")
def de_costas():                                                                # os dois saem de maos dadas, com a pipa
    v = lambda t: t * 1.9; p = V(PAI, 440, 1700, 1.12, P(bd=22, ad=0, be=70, ae=60, fundo_z=True), costas=True, andar=lambda t, d: v(t) + .01, anda=False, sem=1.0); n = V(N, 710, 1700, .98, P(be=52, ae=0, bd=20, fundo_z=True), costas=True, andar=lambda t, d: v(t) + .26, anda=False, sem=2.0)
    def f(cr, t, d): p.desenhar(cr, t, d); a = mao(cr, -1); x, y = amarra(cr, -1, 1.12, 1); pipa(cr, a[0] - 24, a[1] - 70, .80, -.2 + .05 * sen(t * 9), t, gasta=.1, rabo=4); corda_(cr, folga(x, y, 40, 2300, 30), 24); n.desenhar(cr, t, d)
    return plano(cen(lambda cr, t, d: S70.rua_funda(cr, t, d), "#6E5A5E", .74), [f], cam=(525, 1260, 1.0), livre=True)


# ==================================================================== 16. E foi arrastando tudo, a esteira, o violao, o ingles, ate o campinho
def dupla(x, y, s, t0=0.0, inc=12, pip=True):
    """pai e Nino de maos dadas puxando tudo pra direita. x(t). devolve f(cr, t, d) e guarda em .corda por onde a corda sai."""
    p = V(PAI, lambda t, d: x(t), y, s, P(be=158, bd=30, ae=6, ad=0, inclina=inc, curva=6, expr="riso", olhar=(.8, -.1)), vira=1, idle=.3, sem=1.0); n = V(N, lambda t, d: x(t) + 215 * s, y, s * .88, P(be=30, bd=40, ae=0, ad=-50, inclina=inc, curva=6, expr="riso", olhar=(.8, -.1)), vira=1, idle=.3, sem=2.0)
    def f(cr, t, d):
        hx, hy = onde(p, t, -1, d); pip and pipa(cr, hx - 34 * s, hy - 96 * s, .74 * s, -.34 + .06 * sen(t * 9), t, gasta=0, rabo=4); p.desenhar(cr, t, d); pip and circ(cr, hx, hy, 34 * s, PAI["pele"], lw=8)
        f.corda = amarra(cr, -1, s, 1); n.desenhar(cr, t, d)
    f.corda = (0, 0); return f


@pl(55.450, "linha_puxao:-25@55.75~0.4", "saco_arrasta:-27@55.81~0.5", "ov_batida:-25@55.88", cortes=[(55.74, None)])
def puxa_tudo():                                                                # a corda estica e tudo sai do lugar, desta vez com ele rindo
    h = 55.74; pp = V(PAI, 640, 1250, 3.7, P(be=0, bd=0), idle=0, anda=False, sem=1.0, pernas_x=lambda t, d: (0, 60 * ek(t, 55.55, 55.68)))
    x = lambda t: 604 + 150 * (t - T(h)); xe = lambda t: x(t) - 470 + 12 * sen(t * 15); du = dupla(x, 1700, .96)
    def f(cr, t, d):
        if t < T(h) - 1e-3: cen(chao_perto2, "#6E8A4A", .74)(cr, t, d); fininho(pp)(cr, t, d); a, b = pe(cr, -1); b -= 74; k = k01(t, 55.55, 55.68); z = 14 * sen(t * 80) * (k >= 1); corda_(cr, folga(-260, b + 40, a - 150, b, 130 * (1 - k)) if k < 1 else [(-260, b + 30), (0, b + 20 + z), (a - 150, b)], 52); laco(cr, a, b, 3.25, 1); return
        RUA(cr, t, d); poeira(lambda t: xe(t) - 250, 1700, 8, 1.4)(cr, t, d); du(cr, t, d); a, b = du.corda; corda_(cr, folga(-400, 1650, xe(t) - 280, 1650, 5 * sen(t * 40)), 20); esteira(cr, xe(t), 1700, .92, -.03 * tr(t), t); corda_(cr, [(xe(t) + 276, 1640), (a, b)], 20); faisca(lambda t: xe(t) - 270, 1694, n=10, k=1.3)(cr, t, d)
    c1 = (540, 960, 1.0)
    return plano(None, [f], cam=lambda t, d: c1 if t < T(h) - 1e-3 else (540, 1270, .94), livre=True)


def chao_perto2(cr, t, d): ceu_(cr, "#86CFF0", "#EAF7F0", 900); rrect(cr, -320, 560, 1740, 420, 4, H("#E6A07A"), lw=9); [linha(cr, [(-320, 660 + j * 100), (1420, 660 + j * 100)], H("#D58C66"), 7) for j in range(3)]; faixa(cr, 960, "#C9BCA8")


@pl(56.225, "saco_arrasta:-22@56.26~1.1", "ov_batida:-26@56.89", cortes=[(56.88, (300, 1420, 1.5))])
def sobe_esteira():                                                             # a esteira sobe a ladeira
    x = lambda t: 640 + 175 * t; xe = lambda t: x(t) - 480 + 10 * sen(t * 15)
    def f(cr, t, d):
        cr.save(); xx = x(t); cr.translate(xx, chao_l(xx)); cr.rotate(ANG_L); cr.translate(-xx, -1700); du = dupla(lambda t: xx, 1700, .92); V_ = du; V_(cr, t, d); a, b = du.corda; e = xe(t); poeira(lambda t: e - 230, 1700, 7, 1.2)(cr, t, d); corda_(cr, folga(e - 1200, 1655, e - 262, 1655, 5 * sen(t * 40)), 19); esteira(cr, e, 1700, .86, -.03 * tr(t), t); corda_(cr, [(e + 258, 1645), (a, b)], 19); faisca(lambda t: e - 250, 1694, n=9, k=1.2)(cr, t, d); cr.restore()
    return plano(cen(ladeira, "#6E5A5E", .74), [f], cam=(560, 1290, 1.0), livre=True)


@pl(57.584, "violao_desafinado:-24@57.64~0.5", "ov_batida:-25@57.79", "ov_batida:-25@58.11")
def violao_pula():                                                              # o violao sobe pulando e tocando sozinho
    x = lambda t: 330 + 330 * t
    def f(cr, t, d):
        xx = x(t); h = 80 * abs(sen(t * 11)); cr.save(); cr.translate(xx, chao_l(xx)); cr.rotate(ANG_L); corda_(cr, folga(-1200, -40, -190, -120 - h, 20), 20); corda_(cr, [(600, -140 - h * .5), (1500, -60)], 20); violao(cr, 0, -140 - h, 1.05, 1.47 + .10 * sen(t * 11), t, vibra=1, teia=0); poeira(0, 0, 6, 1.3)(cr, t, d); cr.restore()
    return plano(cen(ladeira, "#6E5A5E", .74), [f, notas(480, 1130, 6, "#F2C230", 760, 420)], cam=(560, 1270, 1.08), livre=True)


@pl(58.328, "caminhao:-27@58.34~0.7", "sinal_escola:-35@58.41~0.4", "vizinhos_oh:-34@58.56~0.5")
def aula_sobe():                                                                # a aula de ingles inteira subindo inclinada
    x = lambda t: 545 + 40 * t
    def f(cr, t, d):
        xx = x(t); cr.save(); cr.translate(xx, chao_l(xx)); cr.rotate(ANG_L); poeira(-420, 0, 8, 1.5)(cr, t, d); corda_(cr, folga(-1300, -44, -470, -44, 6 * sen(t * 40)), 21); corda_(cr, [(470, -44), (1500, -44)], 21); cr.translate(0, -12 * tr(t, 13)); aula(cr, 0, 0, .86, t); cr.restore()
    return plano(cen(ladeira, "#6E5A5E", .74), [papelada(420, 1160, T(58.35), 24, 1100, ("#FFFFFF", "#FFF6DC"), 42, 1.5, 2.6, -1.9), f], cam=(540, 1230, .94), livre=True)


@pl(59.396, "passaro_canto_triste:-33@59.396~0.5", "vento:-34@59.46~0.8", clima="poente")
def chega():                                                                    # o campinho no fim da tarde
    x = lambda t: 60 + 330 * ek(t, 59.34, 59.80); du = dupla(x, 1700, .96, inc=4)
    def f(cr, t, d): du(cr, t, d); a, b = du.corda; corda_(cr, folga(-500, 1690, a, b, 40), 19)
    return plano(cen(campinho, "#7A5A4E", .74), [passaros(520, 4, 260, ini=-1.4, s=1.1), f], cam=(540, 1270, 1.0), livre=True)


# ==================================================================== 17. Quando a pipa subiu, eu ouvi um barulho no chao. Era a corda. Ela arrebentou inteira
@pl(60.100, "passos:-26@60.11~0.7", "risadas_criancas:-34@60.16~0.6", clima="poente")
def corre_pipa():                                                               # o Nino corre com a pipa no alto, o pai solta a linha
    x = lambda t: 380 + 620 * t; n = V(N, lambda t, d: x(t), 1700, 1.10, P(be=150, bd=165, ae=10, ad=0, expr="riso", olhar=(.7, -.6), inclina=8), vira=1, corre=1.0, idle=.2, sem=1.0)
    p = V(PAI, 150, 1690, 1.05, P(be=60, bd=70, ae=-70, ad=-70, frente=(True, True), expr="riso", olhar=(.8, -.3)), vira=1, sem=2.0)
    def f(cr, t, d):
        p.desenhar(cr, t, d); a, b = mao(cr, 1); carretel(cr, a + 26, b, .8, t * 20); q = amarra(cr, -1, 1.05, 1); corda_(cr, folga(-500, 1700, *q, 20), 20); poeira(x(t) - 40, 1700, 5, 1.0, cor="#D8E8B8")(cr, t, d); kx, ky = x(t) + 150, 690 + 24 * sen(t * 11); linha(cr, [(a + 26, b), (kx, ky + 60)], (1, 1, 1), 5); pipa(cr, kx, ky, .92, .30 + .05 * sen(t * 12), t, gasta=0, rabo=5); n.desenhar(cr, t, d)
    return plano(cen(campinho, "#7A5A4E", .74), [f], cam=(560, 1230, 1.0), livre=True)


@pl(60.605, "magia_sobe:-27@60.62~0.7", "vento:-30@60.70~0.7", "asas_passaro:-32@61.18~0.4", clima="poente")
def pipa_ceu():                                                                 # a pipa ganha o ceu
    k = lambda t: 1 - (1 - k01(t, 60.58, 61.32)) ** 3
    def f(cr, t, d): u = k(t); x, y = 300 + 300 * u + 40 * sen(t * 5) * u, 1900 - 1130 * u + 26 * sen(t * 7) * u; cr.new_path(); cr.move_to(x, y + 60); cr.curve_to(x - 60, y + 500, 260, 1500, 120, 2100); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke(); pipa(cr, x, y, 1.55, .22 + .10 * sen(t * 6), t, gasta=0, rabo=8)
    return plano(cen(ceu_alto, "#5E7A9A", .74), [passaros(1180, 3, 480, ini=-.4, s=1.2), f, riscos(560, 1100, T(60.67), .4, 9, 300, 620, (1, 1, 1), 16)], cam=C0)


@pl(61.420, "cano_quebra:-24@61.60~0.4", clima="poente")
def ouviu():                                                                    # o Nino escuta um barulho la embaixo
    n = V(N, 470, 1700, 1.42, at((61.498, P(be=120, bd=20, expr="riso", olhar=(.5, -.9))), (61.62, P(be=30, bd=112, ad=98, frente=(False, True), expr="surpreso", olhar=(-.7, .7)), .08)), vira=1, sem=1.0, idle=.2)
    def barulho_(cr, t, d):
        u = t - T(61.60)
        if u > 0: [(cr.new_path(), cr.arc(80, 1640, 110 + 90 * i + 30 * sen(t * 26), -1.15, -.25), cr.set_source_rgb(1, 1, 1), cr.set_line_width(20), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke()) for i in range(3) if u > i * .06]
    return plano(cen(campinho, "#7A5A4E", .74), [n, barulho_], cam=(540, 1250, 1.05), livre=True)


@pl(61.840, "rachadura:-22@61.87~0.4", "cano_quebra:-25@62.01~0.3", clima="poente", cortes=[(62.82, (420, 1000, 1.45))])
def desfia():                                                                   # no chao, a corda treme e os fios estouram um por um
    p = V(PAI, 620, 1250, 3.7, P(be=0, bd=0), idle=0, anda=False, sem=1.0); fs = (61.97, 62.49, 62.91, 63.17, 63.61)
    def f(cr, t, d):
        fininho(p)(cr, t, d); x, y = pe(cr, -1); y -= 74; q = 9 * sen(t * 75); n = sum(t > T(a) for a in fs); corda_(cr, [(-260, y + 24 + q), (60, y + 14 - q), (x - 150, y)], 52 - 6 * n); laco(cr, x + q * .3, y, 3.25, 1, n=3)
        for i, a in enumerate(fs):
            if t > T(a): u = t - T(a); k = 1 - math.exp(-u * 16) * math.cos(u * 30); s_ = 1 if i % 2 else -1; X0 = 250 - 46 * i; cr.new_path(); cr.move_to(X0, y + 10 * s_); cr.curve_to(X0 - 20, y + s_ * 90 * k, X0 + 60 * k, y + s_ * 150 * k, X0 + 110 * k, y + s_ * (110 + 16 * i) * k); [(cr.set_source_rgb(*c), cr.set_line_width(w), cr.set_line_cap(cairo.LINE_CAP_ROUND), cr.stroke_preserve()) for w, c in ((23, B.LINHA), (12, H(COR_C)))]; cr.new_path(); riscos(X0, y, T(a), .16, 7, 40, 130, (1, 1, 1), 14)(cr, t, d)
    return plano(cen(lambda cr, t, d: (ceu_(cr, "#F7A86A", "#FFE9BF", 900), rrect(cr, -320, 760, 1740, 260, 4, H("#8CC46A"), lw=9), faixa(cr, 960, "#8CC46A"), [poly(cr, [(a, b), (a + 30, b), (a + 15 + 8 * sen(t * 2 + a), b - 90)], H("#6FA854"), lw=6) for a, b in (((k * 83) % 1400 - 160, 980 + (k * 57) % 520) for k in range(30))]), "#5E7A3E", .74), [f], cam=C0)


@pl(63.871, "fita_adesiva:-60@63.871", "impacto:-17@63.90", "ov_buzz:-60@63.94", "pedras_caem:-22@63.94~0.5", clima="poente", cortes=[(64.11, None)])
def arrebenta():                                                                # estoura de ponta a ponta e as promessas se soltam
    a0, a1 = 63.88, 64.25
    def f(cr, t, d):
        k = k01(t, a0, a1); xk = 960 - 1300 * k; u = max(0, t - T(a0)); hop = lambda x: 120 * sen(min(1, max(0, (t - T(a0 + (a1 - a0) * (960 - x) / 1300)) / .30)) * 3.14)
        if xk > -300: corda_(cr, [(-400, 1686), (xk, 1686)], 24)
        esteira(cr, 640, 1690 - hop(640), .62, .10 * sen(hop(640) * .02), t); violao(cr, 330, 1610 - hop(330), .66, 1.47, t, vibra=1, teia=0); aula(cr, -60, 1690 - hop(60), .52, t)
        for i in range(9):
            X_ = 900 - i * 150; ti = a0 + (a1 - a0) * (960 - X_) / 1300; estouro(X_, 1670, T(ti), .34, 190, ("#FFFFFF", COR_C, "#FFE58A", "#C48F48"), 14)(cr, t, d)
        for i in range(26): X_ = 960 - i * 50; v = t - T(a0 + (a1 - a0) * i / 26); v > 0 and (cr.save(), cr.translate(X_ + 90 * sen(i * 3.7) * v * 3, 1670 - 900 * v * (.6 + .4 * abs(sen(i * 1.9))) + 1900 * v * v), cr.rotate(v * 12 + i), rrect(cr, -34, -10, 68, 20, 9, H(COR_C), lw=6), cr.restore())
        p = V(PAI, 886, 1700, .82, P(be=120, bd=120, ae=20, ad=20, expr="surpreso", olhar=(-.8, .6)), vira=1, sem=1.0, pulo=lambda t, d: 130 * sen(min(1, u / .3) * 3.14)); p.desenhar(cr, t, d)
    return plano(cen(campinho, "#7A5A4E", .74), [f], cam=(540, 1290, 1.0), livre=True)


@pl(64.325, "palmas:-32@64.325~0.5", "risadinha:-29@64.41~0.4", clima="poente")
def pe_livre():                                                                 # o pe do pai esta livre: ele pula de um pe so, o Nino abraca
    p = V(PAI, 460, 1700, 1.15, P(be=150, bd=150, ae=-20, ad=-20, expr="riso", olhar=(.3, .3)), vira=1, sem=1.0, pulo=lambda t, d: 120 * abs(sen(t * 9)), chuta=(-1, -90, -60), anda=False); n = V(N, 790, 1700, 1.02, P(be=150, bd=150, ae=-20, ad=-20, expr="riso", olhar=(-.3, -.3)), vira=-1, sem=2.0, pulo=lambda t, d: 110 * abs(sen(t * 9 + 1.2)))
    return plano(cen(campinho, "#7A5A4E", .74), [p, n, papelada(600, 1760, T(64.17), 34, 1700, (COR_C, "#C48F48", "#FFE58A"), 34, 1.8, 2.4)], cam=(560, 1260, 1.0), livre=True)


# ==================================================================== 18. A esteira? A gente vendeu. Ele nem queria emagrecer
@pl(64.940, "ov_sopro:-31@64.97", "carimbo:-18@66.19", "registro:-26@66.24~0.4", cortes=[(66.17, (400, 1060, 1.60))])
def vende():                                                                    # VENDE-SE vira VENDIDA
    j = V(J, ate(1180, 930, 64.88, 65.45, True), 1700, .98, at((64.92, P(expr="feliz", olhar=(.7, .2))), (65.51, P(bd=112, ad=98, be=20, frente=(False, True), expr="pensativo", olhar=(.7, .2)), .14), (66.06, P(bd=80, ad=-10, be=20, expr="riso", olhar=(.7, .1)), .12)), vira=-1, sem=1.0, mao_d=lambda cr, hx, hy: S.nota_(cr, hx, hy - 30, .62, .3) if B.K.get("tg", 0) > 66.05 else None)
    n = V(N, 135, 1700, .92, at((64.92, P(be=30, bd=30, expr="feliz", olhar=(.7, 0))), (66.08, P(be=150, bd=150, expr="riso", olhar=(.7, 0)), .12)), vira=1, sem=2.0)
    def f(cr, t, d):
        linha(cr, [(330, 1000), (330, 1690)], B.LINHA, 34); linha(cr, [(330, 1000), (330, 1684)], H("#8A5238"), 20); esteira(cr, 470, 1700, .92, 0, t); u = t - T(66.19); placa(cr, 330, 960, "VENDE-SE", .78, .04 * sen(t * 7), pau=False)
        if u > -.08: k = max(0, -u / .08); e = 1 + .3 * k + .05 * math.exp(-max(0, u) * 12) * math.cos(max(0, u) * 40); cr.save(); cr.translate(330, 960); cr.rotate(-.12); cr.scale(e * .88, e * .88); co = H("#D6312B"); rrect(cr, -290, -84, 580, 168, 22, (1, 1, 1), stroke=False, alfa=.86); cr.new_path(); B.rrect_path(cr, -290, -84, 580, 168, 22); cr.set_source_rgb(*co); cr.set_line_width(17); cr.stroke(); texto(cr, "VENDIDA", 0, 41, 114, co); cr.restore()
    return plano(RUA, [lambda cr, t, d: t < T(66.17) - 1e-3 and n.desenhar(cr, t, d), f, lambda cr, t, d: t < T(66.17) - 1e-3 and j.desenhar(cr, t, d)], cam=(540, 1290, 1.0), livre=True)


@pl(66.860, "formiga:-60@66.860", "racao:-26@67.03~0.3", "racao:-27@67.27~0.3", "boing:-31@67.50~0.4", "risadinha:-30@67.58~0.4", cortes=[(67.41, (400, 1330, 1.52))])
def pastel_():                                                                  # ele queria mesmo era pastel com o filho
    G_ = dict(PAI, largo=1.34); m = lambda t: 0 if t < T(67.05) else 1 if t < T(67.28) else 2
    b = lambda t: math.exp(-max(0, t - T(67.05)) * 9) * (t > T(67.05)) + math.exp(-max(0, t - T(67.28)) * 9) * (t > T(67.28))
    L_ = lambda t: alcance(G_, 1.08, 92, -590, 1, 1)
    p = V(G_, 400, 1720, 1.08, lambda t: P(bd=L_(t)[0], ad=L_(t)[1], be=46, ae=-104, frente=(True, True), expr="calmo" if b(t) > .2 else "riso", olhar=(.3, .1)), sem=1.0, idle=.3, amassa=lambda t, d: .05 * sen(t * 24) * math.exp(-max(0, t - T(67.47)) * 3) * (t > T(67.47)))
    def f(cr, t, d): p.desenhar(cr, t, d); x, y = mao(cr, 1); pastel(cr, x + 30, y - 30, .62, -.25, m(t)); circ(cr, x, y + 16, 30, PAI["pele"], lw=8)
    n = V(N, 880, 1720, .96, lambda t: P(bd=60 + 24 * abs(sen(t * 8.5)), ad=-120, be=30, expr="riso", olhar=(-.6, -.2)), vira=-1, sem=2.0, mao_d=lambda cr, hx, hy: pastel(cr, hx, hy - 34, .56, .2, 1))
    return plano(cen(feira, "#6E5A5E", .74), [f, lambda cr, t, d: t < T(67.41) - 1e-3 and n.desenhar(cr, t, d), papelada(460, 1130, T(67.06), 12, 420, ("#EDB24E", "#F9D58A"), 18, .6, 3.0), papelada(460, 1130, T(67.28), 12, 420, ("#EDB24E", "#F9D58A"), 18, .6, 3.0)], cam=(560, 1290, 1.0), livre=True)


# ==================================================================== 19. Que promessa ia ta amarrada no seu pe?
@pl(68.020, "pop:-28@68.06", cortes=[(68.57, (520, 1160, 1.5))])
def pergunta():                                                                 # o Nino olha pra quem esta assistindo e aponta pro pe
    g_ = at((68.017, P(be=46, ae=-112, bd=20, expr="serio", olhar=(0, 0))), (68.16, P(be=46, ae=-112, bd=70, ad=-40, frente=(False, True), dedo=(False, True), expr="serio", olhar=(0, 0)), .12), (68.82, P(be=46, ae=-112, bd=40, ad=-10, dedo=(False, True), expr="surpreso", olhar=(0, .9)), .12)); n = V(N, 520, 1700, 1.30, lambda t: (lambda q: dict(q, ad=q["ad"] + 13 * sen(t * 19) * (t > T(68.21))))(g_(t)), sem=1.0, idle=.4)
    return plano(RUA, [n], cam=(540, 1270, 1.06), livre=True)


@pl(68.998, "linha_puxao:-27@69.30~0.3", "saco_arrasta:-26@69.56~0.4", clima="dentro")
def pov_fim():                                                                  # a corda puxa o pe de quem esta assistindo
    return plano(cen(lambda cr, t, d: pov_pes(cr, t, d, no=1 + .2 * math.exp(-max(0, t - T(68.998)) * 12), tensa=k01(t, 69.29, 69.33) * (.7 + .3 * sen(t * 24)), txt="?"), "#241E38", .95), [riscos(715, 1310, T(69.31), .22, 10, 200, 330, (1, 1, 1), 22)], cam=(540, 1020, 1.06))


def gera():
    from pathlib import Path
    PA.grava("vivo67", "N67-a-promessa-amarrada-no-pe.ep", Path(EP).name, [("id: N67\n", "id: N67V\n"), ("saida: N67-", "saida: N67V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 61\n", "regra: 61\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N67V/tempos.json", "N67V3")


if __name__ == "__main__": gera()
