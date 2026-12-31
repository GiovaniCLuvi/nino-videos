"""N69 no estilo novo: 'A bateria da mae'. Cada plano = uma ideia que mostra o que a frase diz. Tempos no relogio do VIDEO.
Lugares e objetos em cen69.py. Objetos que voltam: a bateria da testa, o carregador gigante, a pia, o desenho da Lara, a meia, a franja que levanta, o numero gigante (4% e depois 71%)."""
from palco import *
import palco as PA, cen61 as S, cen70 as S70, cen67 as S67, cen68 as C8
from ajuda_v import *
from cen69 import *
from vivo70 import N, VO, LARA, PRI, RAFA, ZE, CD, J, VD, PR, LEO
MAE, PAI = S.MAE_, S.PAI_
_mae = lambda tp, pele, cab, cam, oc=False: dict(B.look(pele=pele, cabelo=cab, tipo=tp, camisa=cam, calca="#4E5A7E", perna="longa", adulto=True, vestido=True, oculos=oc), cilios=True, brinco=hexc("#F2C230"))
M2, M3, M4, M5 = _mae("longo", "#F6D2B6", "#C8632C", "#8E7CC9"), _mae("coque", "#8D5B3F", "#2A1D1A", "#F2C230"), _mae("cacheado", "#8D5B3F", "#2A1D1A", "#3FAE7C"), _mae("liso", "#F0C09A", "#E8C26A", "#E2553F", True)
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/N69V3-a-bateria-da-mae.ep"
C0 = (540, 960, 1.0)
LN = "#5A4A72"
RUA9, COZ = cen(rua69, "#5E5372", .72), cen(cozinha69, LN, .74)


def sacola(cor="#7DBB6A", s=1.0, bal=0.0):
    """sacola de mercado pendurada na mao."""
    def f(cr, hx, hy): cr.save(); cr.translate(hx, hy); cr.scale(s, s); [linha(cr, [(l * 8, 0), (l * 34, 52)], B.LINHA, 9) for l in (-1, 1)]; rrect(cr, 6, -6, 24, 74, 10, hexc("#E9B872"), lw=6); circ(cr, -26, 38, 24, hexc("#E2553F"), lw=7); [ellipse(cr, 40 + i * 9, 34 - 9 * i, 16, 24, hexc("#4FAE5A"), lw=6) for i in range(2)]; poly(cr, [(-64, 48), (64, 48), (76, 178), (-76, 178)], hexc(cor), lw=9); rrect(cr, -40, 84, 80, 20, 8, cla(hexc(cor), .35), stroke=False); cr.restore()
    return f


# ==================================================================== 1. Na minha rua, toda mae tem uma bateria na testa. A da minha tava em quatro por cento
@pl(0.0, "passos:-31@0.0~0.9", "ov_notif:-29@0.34~0.3", "whoosh:-30@0.78", cortes=[(.62, (690, 1130, 1.66))])
def abre69():                                                                   # a mae passa apressada piscando vermelho; o Nino corre atras com um carregador gigante
    nx = lambda t: 176 + 180 * t; m = V(com_bat(MAE, 4), lambda t, d: 690 + 130 * t, 1700, 1.0, P(be=30, bd=30, ae=-12, ad=-12, expr="cansado", olhar=(.25, .2), inclina=4), vira=1, sem=1.0, cad=2.2, mao_e=sacola("#F2A03D"), mao_d=sacola(), giro=.35)
    alvo = lambda t: 1.0 if t < T(.62) else 1 + .9 * sen(k01(t, .66, 1.0) * 3.14); n = V(N, lambda t, d: nx(t), 1706, 1.0, lambda t: (lambda a, b: P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), expr="bravo", olhar=(.8, -.6), inclina=8))(alcance(N, 1.0, 150, -350 - 30 * alvo(t), -1, 1), alcance(N, 1.0, 196, -330 - 60 * alvo(t), 1, 1)), vira=1, corre=1.0, sem=2.0, pulo=lambda t, d: 60 * max(0, sen(k01(t, .66, 1.0) * 3.14)))
    def f(cr, t, d):
        n.desenhar(cr, t, d); a, b = mao(cr, 1); cabo69(cr, [(a - 60, b + 24), (nx(t) - 60, 1560), (nx(t) - 230, 1716), (-120, 1736)], "#F2C230", 20); n.desenhar(cr, t, d); tomada69(cr, a + 62, b - 34, .92, -.42); circ(cr, a, b, 32, N["pele"], lw=9)
    return plano(RUA9, [f, m], cam=(540, 1290, 1.16), livre=True)


@pl(1.17, "passos:-32@1.2~0.6")
def maes_rua():                                                                 # a rua cheia de maes, cada uma com a sua bateria
    vs = lambda cr, hx, hy: (linha(cr, [(hx + 26, hy - 190), (hx - 40, hy + 270)], B.LINHA, 26), linha(cr, [(hx + 26, hy - 190), (hx - 40, hy + 270)], hexc("#C98A4E"), 14), poly(cr, [(hx - 90, hy + 260), (hx + 6, hy + 270), (hx + 20, hy + 350), (hx - 130, hy + 340)], hexc("#F2C230"), lw=8))
    a = V(com_bat(M3, 23), lambda t, d: 110 + 190 * t, 1650, .84, P(be=30, bd=30, expr="feliz"), vira=1, sem=1.0, mao_d=sacola("#E2553F", .9)); b = V(com_bat(M2, 8), lambda t, d: 560 - 170 * t, 1700, .90, P(be=60, ae=-110, bd=30, expr="serio", frente=(True, False)), vira=-1, sem=2.0, mao_e=lambda cr, hx, hy: rrect(cr, hx - 24, hy - 70, 48, 92, 10, hexc("#23283A"), lw=8))
    c = V(com_bat(M4, 61), lambda t, d: 700 + 150 * t, 1650, .84, P(be=30, bd=30, expr="riso"), vira=1, sem=3.0, mao_d=sacola("#4FA3E3", .9)); e = V(com_bat(M5, 12), 960, 1720, .92, lambda t: P(be=66, ae=-60, bd=66 + 16 * sen(t * 15), ad=-60, frente=(True, True), expr="serio", olhar=(-.3, .8)), vira=-1, sem=4.0, anda=False, mao_d=vs)
    return plano(RUA9, [a, c, b, e, folhas(5, 0, 1080, 700)], cam=(540, 1230, 1.0), livre=True)


@pl(1.82, "sinal_escola:-34@1.84~0.3", "caminhao:-31@2.22~0.34", "plic:-28@2.70", cortes=[(2.20, None), (2.60, None)])
def tres_maes():                                                                # a do portao da escola, a do ponto de onibus, a do mercado
    a = V(com_bat(M3, 23), 540, 1975, 1.66, lambda t: P(be=20, bd=150 + 18 * sen(t * 22), ad=-14, expr="riso", olhar=(.5, .2)), vira=1, sem=1.0, anda=False); b = V(com_bat(M2, 8), lambda t, d: 480 + 60 * (t - T(2.2)), 1880, 1.66, lambda t: P(be=24, bd=132, ad=10, expr="surpreso", olhar=(.9, 0), inclina=5), vira=1, sem=2.0, anda=False)
    c = V(com_bat(M4, 61), 540, 1900, 1.60, P(be=58, ae=-96, bd=58, ad=-96, frente=(True, True), expr="medo", olhar=(0, -.9)), vira=1, sem=3.0, anda=False)
    def comp(cr, t, d):
        [V(pessoa(i), 160 + i * 250 + 60 * t, 1560 + 20 * (i % 2), .62, P(be=30, bd=30, expr="riso"), vira=1, andar=lambda t, d: t * 2.2, sem=i).desenhar(cr, t, d) for i in range(4)]
    def torre(cr, t, d):
        w = sen(t * 14) * .05; cr.save(); cr.translate(540, 1500); cr.rotate(w); [rrect(cr, -130 + 16 * sen(i * 3), -96 * (i + 1), 260 - 30 * (i % 2), 92, 12, hexc(k), lw=11) for i, k in enumerate(("#E2553F", "#4FA3E3", "#F2C230"))]; cr.restore()
    def f(cr, t, d):
        if t < T(2.2) - 1e-3: comp(cr, t, d); fininho(a, .62)(cr, t, d)
        elif t < T(2.6) - 1e-3: fininho(b, .62)(cr, t, d)
        else: fininho(c, .62)(cr, t, d); torre(cr, t, d); [circ(cr, *mao(cr, l), 1, (1, 1, 1), stroke=False, alfa=0) for l in ()]
    return plano(troca_((0, cen(escola69, "#5E4A5E", .7)), (2.20, cen(ponto69(lambda t: -900 + 2700 * (t - T(2.2))), "#5E4A5E", .7)), (2.60, cen(S.mercado, "#5E4A5E", .7))), [f], cam=C0, livre=True)


@pl(2.98, "adesivo_plec:-27@3.24", "brilho:-29@3.36~0.5", cortes=[(3.52, (540, 800, 1.9))])
def franja():                                                                   # no espelho do banheiro ela levanta a franja: olha ela ali
    u = lambda t: ek(t, 3.12, 3.32); m = V(com_bat(M2, 8), 540, 860 + 610 * 2.3, 2.3, lambda t: P(be=20, bd=20, expr="calmo" if t < T(3.2) else "feliz", olhar=(0, -.8 * u(t))), sem=2.0, anda=False, idle=.2)
    def f(cr, t, d):
        cr.save(); cr.new_path(); cr.rectangle(96, 176, 888, 1250); cr.clip(); ceu_(cr, "#D9EEF5", "#F3FAF6"); [poly(cr, [(a, 176), (a + 90, 176), (a - 400, 1430), (a - 490, 1430)], (1, 1, 1), stroke=False, alfa=.5) for a in (420, 900)]; fininho(m, .5)(cr, t, d); x, y = m.cabeca(t, d)[:2]; k = u(t); H_ = 190 * (1 - .92 * k); c = M2["cabelo"]
        cr.new_path(); cr.move_to(x - 236, y - 232); cr.curve_to(x - 230, y - 232 + H_ * .9, x - 210, y - 232 + H_ * 1.08, x - 190, y - 232 + H_); [cr.curve_to(x - 190 + i * 76 + 20, y - 232 + H_ * 1.16, x - 190 + i * 76 + 56, y - 232 + H_ * 1.16, x - 190 + i * 76 + 76, y - 232 + H_) for i in range(5)]; cr.curve_to(x + 214, y - 232 + H_ * 1.0, x + 236, y - 200, x + 236, y - 232); cr.curve_to(x + 120, y - 290, x - 120, y - 290, x - 236, y - 232); cr.close_path(); B.fill_stroke(cr, c, lw=11); [linha(cr, [(x - 130 + i * 70, y - 240), (x - 140 + i * 76, y - 236 + H_ * .9)], esc(c, .22), 7) for i in range(5)]
        braco_entra(cr, 1300, 1500, x + 150 + 74 * k, y - 60 - 206 * k, M2["camisa"], M2["pele"], 190, .5, True); cr.restore(); [(cr.new_path(), cr.rectangle(96, 176, 888, 1250), cr.set_source_rgb(*q), cr.set_line_width(w), cr.stroke()) for w, q in ((46, B.LINHA), (30, hexc("#F2C230")))]
    return plano(cen(S70.banheiro, "#4E6E72", .6), [f, pisca([(420, 560), (700, 540)], T(3.34), .4, 50)], cam=C0, livre=True)


@pl(4.02, "ov_liga:-28@4.10", "plic:-28@4.62", cortes=[(4.55, (560, 800, 1.7))])
def closebat():                                                                 # a bateria de perto, com os olhos dela tentando ver
    m = V(com_bat(M4, lambda t: 61 if t < T(4.62) else 60), 540, 1080 + 610 * 4.2, 4.2, lambda t: P(expr="feliz" if t < T(4.62) else "surpreso", olhar=(.35 * sen(t * 5), -1)), sem=3.0, anda=False, idle=0, sombra=False)
    def num(cr, t, d): k = pop_(t, 4.12); cr.save(); cr.translate(*((812, 560) if t < T(4.55) - 1e-3 else (560, 500))); cr.scale(k * (1 if t < T(4.55) - 1e-3 else .7), k * (1 if t < T(4.55) - 1e-3 else .7)); cr.rotate(.08); texto(cr, "61%" if t < T(4.62) else "60%", 0, 60, 190, hexc("#4FBF63"), contorno=(1, 1, 1), lw=34); cr.restore()
    return plano(cen(raios("#F7C9A0", "#F9D6B4", 540, 800), "#8A5A4A", .6), [fininho(m, .3), num], cam=C0, livre=True)


@pl(5.06, "toc_balao:-24@5.52", "risadinha:-29@5.62~0.6", cortes=[(5.45, (560, 880, 1.32))])
def bebe_testa():                                                               # o nenem aperta a bateria da mae como se fosse um botao
    pk = lambda t: max(math.exp(-abs(t - T(a)) * 20) for a in (5.52, 5.86, 6.16)); m = V(com_bat(M3, lambda t: 23 - (t > T(5.5)) - (t > T(5.84)) - (t > T(6.14))), 690, 1960, 1.80, lambda t: P(be=66, ae=-86, bd=30, frente=(True, False), expr="riso" if pk(t) < .4 else "calmo", olhar=(-.5, .1), cab=5 * pk(t)), vira=-1, sem=1.0, anda=False)
    BB = dict(LARA, tipo="careca", cabelo=hexc("#3A241C"), camisa=hexc("#9AD4F2")) if False else dict(PRI, camisa=hexc("#9AD4F2")); b = V(dict(BB, cilios=False), 300, 1500, 1.02, lambda t: (lambda e: P(be=50, ae=-60, bd=e[0], ad=e[1], frente=(False, True), dedo=(False, True), expr="riso", olhar=(.8, -.4), curva=4 * sen(t * 16)))(alcance(PRI, 1.02, 250 + 34 * pk(t), -640 + 10 * pk(t), 1, 1)), vira=1, sem=5.0, anda=False, sombra=False, pulo=lambda t, d: 10 * abs(sen(t * 15)))
    def f(cr, t, d): fininho(m, .55)(cr, t, d); rrect(cr, 96, 1420, 430, 110, 50, hexc("#F2A03D"), lw=11) if False else None; b.desenhar(cr, t, d); k = pk(t); k > .4 and [linha(cr, [(620 + 90 * math.cos(q), 770 + 90 * sen(q)), (620 + (100 + 70 * k) * math.cos(q), 770 + (100 + 70 * k) * sen(q))], (1, 1, 1), 15) for q in (-2.6, -2.0, -1.4, -.8)]
    def cadeirao(cr, t, d): [linha(cr, [(300 + l * 130, 1470), (300 + l * 190, 2000)], B.LINHA, 40) or linha(cr, [(300 + l * 130, 1470), (300 + l * 190, 2000)], hexc("#C98A4E"), 24) for l in (-1, 1)]; rrect(cr, 90, 1420, 420, 60, 24, hexc("#F2C230"), lw=12)
    return plano(cen(lambda cr, t, d: cozinha69(cr, t, d, dia=True, ferve=0), LN, .6), [cen(f, "#241E38", .8), cadeirao], cam=C0, livre=True)


def _janela_reflexo(cr, t, d, p=4):
    """a mae refletida no vidro da janela, com a bateria piscando."""
    cr.save(); cr.rectangle(58, 438, 304, 364); cr.clip(); rrect(cr, 58, 438, 304, 364, 0, hexc("#232A60"), stroke=False); V(com_bat(MAE, p), 210, 640 + 610 * .78, .78, P(expr="cansado", olhar=(0, .4)), sem=1.0, anda=False, sombra=False).desenhar(cr, t, d); rrect(cr, 58, 438, 304, 364, 0, hexc("#2F3C86"), stroke=False, alfa=.16); poly(cr, [(90, 438), (150, 438), (60, 640), (60, 540)], (1, 1, 1), stroke=False, alfa=.25); linha(cr, [(210, 438), (210, 802)], (1, 1, 1), 12); linha(cr, [(58, 620), (362, 620)], (1, 1, 1), 12); cr.restore()


@pl(6.36, "colher_panela:-31@6.45~0.5", "ov_notif:-29@7.06~0.3", "ov_notif:-29@7.46~0.3", clima="dentro", cortes=[(7.00, (225, 640, 2.35))])
def de_costas_():                                                               # a minha: de costas no fogao, e no vidro da janela uma luz vermelha piscando
    m = V(MAE, 700, 1700, 1.06, lambda t: P(be=54, ae=-80, bd=58 + 8 * sen(t * 9), ad=-84 + 14 * sen(t * 9), curva=3, cab=6), costas=True, sem=1.0, anda=False); n = V(N, lambda t, d: 60 + 180 * k01(t, 6.36, 6.80), 1716, 1.0, lambda t: P(be=20, bd=20, expr="neutro" if t < T(6.8) else "medo", olhar=(.3, -.9)), vira=1, sem=2.0)
    v = lambda t: .30 + .30 * (sen(t * 15) > -.35)
    return plano(COZ, [_janela_reflexo, m, escuro(.24, lambda t: [(210, 620, 420, 1), (800, 1040, 460, .8)]), clarao(210, 560, 380, lambda t: .42 * v(t), (.95, .25, .2)), n], cam=(540, 1160, 1.0), livre=True)


@pl(7.78, "whoosh:-29@7.82", "ov_buzz:-34@8.2~0.4", clima="dentro", cortes=[(8.40, (540, 900, 1.62))])
def vira_():                                                                    # ela vira: o cabelo solto, o olho pesado, a testa vermelha
    g = girando(com_bat(MAE, 4), 540, 1700, 1.12, 7.80, 8.10, .5, P(be=30, bd=52, ad=-60, frente=(False, True), expr="cansado"), ini=.5); m = V(com_bat(MAE, 4), 540, 1700, 1.12, lambda t: P(be=26, bd=52, ad=-66 + 6 * sen(t * 7), frente=(False, True), expr="cansado", olhar=(0, .2), cab=5 * sen(t * 3), curva=4), sem=1.0, anda=False)
    n = V(N, 200, 1730, 1.0, at((7.78, P(expr="medo", olhar=(.8, -.7))), (8.12, dict(SUSTO, olhar=(.8, -.7)), .08)), vira=1, sem=2.0, anda=False, pulo=lambda t, d: 60 * sen(k01(t, 8.12, 8.30) * 3.14))
    def f(cr, t, d):
        (g.desenhar if hasattr(g, "desenhar") else g)(cr, t, d) if t < T(8.10) else m.desenhar(cr, t, d)
        if t >= T(8.10): a, b = mao(cr, 1); cr.save(); cr.translate(a, b); cr.rotate(.3); cr.scale(.62, .62); colher_(cr, 0, 0, 1.0, 3.14) if False else (rrect(cr, -12, -240, 24, 250, 10, hexc("#C98A4E"), lw=9), ellipse(cr, 0, -262, 44, 58, hexc("#C98A4E"), lw=9)); cr.restore(); circ(cr, a, b, 34, MAE["pele"], lw=9)
    return plano(COZ, [f, escuro(.18, lambda t: [(540, 1000, 620, .95)]), clarao(540, 920, 420, lambda t: .20 * (sen(t * 15) > -.35) * (t > T(8.1)), (.95, .25, .2)), n], cam=(540, 1160, 1.0), livre=True)


@pl(8.82, "impacto:-25@8.88", "ov_buzz:-33@9.1~0.4", clima="dentro")
def quatro_():                                                                  # o numero: quatro por cento
    def f(cr, t, d): k = pop_(t, 8.84); a = 6 * sen(t * 50) * math.exp(-max(0, t - T(8.9)) * 5); bateria(cr, 520 + a, 640, 6.6 * (.7 + .3 * k), 4, t, -.05); cr.save(); cr.translate(540, 1150); q = bate_(t, 8.98, .8, 20) if t > T(8.98) else 0; cr.scale(max(.01, q), max(.01, q)); texto(cr, "4%", 0, 150, 430, hexc("#EE4B3E"), contorno=(1, 1, 1), lw=44); cr.restore()
    return plano(cen(raios("#3A2E5E", "#46386E", 540, 760), "#2A2040", .8), [cen(f, "#241E38", .9)], cam=C0)


@pl(9.73, "ov_notif:-26@9.78~0.3", "plic:-25@10.52", "ov_notif:-27@10.88~0.3", "ov_notif:-27@11.10~0.3", clima="dentro")
def aviso_():                                                                   # o aviso na cara dela; ela fecha, e aparecem mais dois
    fecha = lambda t: k01(t, 10.56, 10.68); m = V(com_bat(MAE, 4), 540, 1760, 1.34, lambda t: P(be=54, ae=-84, bd=56 + 6 * sen(t * 12), ad=-84 + 16 * sen(t * 12), frente=(True, True), expr="cansado" if t < T(10.88) else "surpreso", olhar=(0, .1)), sem=1.0, anda=False)
    def f(cr, t, d):
        k = pop_(t, 9.76) * (1 - fecha(t)); k > .02 and pop_bat(cr, 540, 1080, .92 * k, 4, 1 if t > T(10.50) else 0)
        for i, (a, x, y, r) in enumerate(((10.88, 400, 560, -.06), (11.10, 700, 1210, .05))): q = pop_(t, a); q > .02 and (cr.save(), cr.translate(x, y), cr.rotate(r), pop_bat(cr, 0, 0, .80 * q, 4 - i), cr.restore())
        if T(10.30) < t < T(10.74): a, b = mao(cr, 1)
    def dedo(cr, t, d):
        if T(10.28) < t < T(10.76): u = ek(t, 10.28, 10.48); w = ek(t, 10.62, 10.76); braco_entra(cr, 1160, 1960, 700 + 260 * (1 - u) + 300 * w, 1240 + 300 * (1 - u) + 260 * w, N["camisa"], N["pele"], 150, .5, True)
    return plano(COZ, [m, escuro(.12, [(540, 950, 700, .95)]), cen(f, "#241E38", .8), dedo], cam=(540, 1010, 1.0), livre=True)


# ==================================================================== 2. E ela ainda tava fazendo o jantar
def mao_mae(cr, x, y, de=1, L=None, larg=150): L = L or MAE; braco_entra(cr, 540 + de * 760, 1900, x, y, L["camisa"], L["pele"], larg, .5)


@pl(11.457, "fritura:-32@11.48~0.6", "colher_panela:-29@11.60~0.4", clima="dentro")
def quatro_panelas():                                                           # quatro panelas fervendo e duas maos que nao dao conta
    A = ((300, 800), (790, 800), (300, 1120), (790, 1120)); onde_ = lambda t, l: A[(int(max(0, t - T(11.457)) / .19) * (2 if l > 0 else 1) + (1 if l > 0 else 2)) % 4]
    def f(cr, t, d):
        for l in (-1, 1): x, y = onde_(t, l); u = (max(0, t - T(11.457)) / .19) % 1; y -= 60 * sen(u * 3.14); (linha(cr, [(x + 20 * l, y - 20), (x - 30 * l, y + 210)], B.LINHA, 34), linha(cr, [(x + 20 * l, y - 20), (x - 30 * l, y + 210)], hexc("#C98A4E"), 20)) if l > 0 else None; mao_mae(cr, x + 20 * l, y - 20, l)
    return plano(cen(fogao_cima, LN, .7), [cen(f, "#241E38", .85), gotas(300, 860, T(11.62), 6, 420, .4, "#E2553F", 20), gotas(790, 860, T(11.90), 6, 420, .4, "#F2C230", 20)], cam=C0, livre=True)


@pl(12.20, "whoosh:-29@12.22", "telefone:-33@12.5~0.3", "vassoura:-31@12.3~0.4", clima="dentro")
def seis_bracos():                                                              # seis bracos: panela, vassoura, telefone, licao, sacola, ferro
    m = V(com_bat(MAE, 4), 540, 1800, 1.42, lambda t: P(be=30, bd=30, expr="cansado" if sen(t * 9) > -.5 else "serio", olhar=(.6 * sen(t * 9), .1), curva=4 * sen(t * 8)), sem=1.0, anda=False, alcance=.02)
    def f(cr, t, d):
        k = ek(t, 12.20, 12.36); q = [(-1, 200, 560, 0), (1, 870, 560, 1), (-1, 130, 900, 2), (1, 950, 900, 3), (-1, 220, 1230, 4), (1, 860, 1230, 5)]
        for l, x, y, i in q:
            X_, Y_ = 540 + (x - 540) * k + 18 * sen(t * 15 + i * 1.9), 1120 + (y - 1120) * k + 26 * sen(t * 13 + i * 2.3); B._tubo(cr, [(540 + l * 120, 1190), (X_, Y_)], 62, MAE["pele"]); B._tubo(cr, [(540 + l * 120, 1190), (540 + l * 120 + (X_ - 540 - l * 120) * .5, 1190 + (Y_ - 1190) * .5)], 92, MAE["camisa"], brilho=.2)
            cr.save(); cr.translate(X_, Y_)
            if i == 0: panela(cr, 0, -6, .86, "#E2553F", t, 1.0, cabo=1)
            elif i == 1: linha(cr, [(-30, -250), (30, 190)], B.LINHA, 30); linha(cr, [(-30, -250), (30, 190)], hexc("#C98A4E"), 17); poly(cr, [(-104, -250), (30, -272), (46, -360), (-120, -334)], hexc("#F2C230"), lw=9)
            elif i == 2: rrect(cr, -42, -140, 84, 160, 18, hexc("#23283A"), lw=9); rrect(cr, -30, -124, 60, 116, 8, hexc("#8ED9A0"), stroke=False)
            elif i == 3: S67.caderno(cr, 0, -80, .62, .12, 3)
            elif i == 4: sacola("#7DBB6A", 1.0)(cr, 0, 10)
            else: poly(cr, [(-96, 40), (80, 40), (70, -20), (-10, -44), (-70, -30)], hexc("#4FA3E3"), lw=10); rrect(cr, -104, 36, 196, 22, 8, hexc("#C9CED8"), lw=8); linha(cr, [(-50, -40), (-30, -92), (46, -86), (56, -34)], B.LINHA, 20)
            circ(cr, 0, 0, 42, MAE["pele"], lw=11); cr.restore()
    return plano(cen(raios("#F2879B", "#F59DB0", 540, 960), "#8A4A5E", .6), [cen(f, "#241E38", .85), fininho(m, .7)], cam=C0, livre=True)


@pl(13.03, "encaixe:-27@13.08", "encaixe:-27@13.20", "encaixe:-27@13.32", "encaixe:-26@13.44", clima="dentro")
def servido_():                                                                 # quatro pratos na mesa, pof pof pof pof
    m = V(com_bat(MAE, 4), 540, 1530, 1.05, lambda t: P(be=70 + 30 * abs(sen(t * 26)), ae=-30, bd=70 + 30 * abs(sen(t * 26 + 1.5)), ad=-30, frente=(True, True), expr="sorri_cansado", olhar=(0, .7)), sem=1.0, anda=False)
    def f(cr, t, d):
        m.desenhar(cr, t, d); poly(cr, [(60, 1200), (1020, 1200), (1200, 1440), (-120, 1440)], hexc("#C9814A"), lw=12); rrect(cr, -130, 1436, 1340, 70, 10, hexc("#A8683C"), lw=11)
        for i, (x, a) in enumerate(((170, 13.08), (420, 13.20), (670, 13.32), (915, 13.44))): u = (t - T(a)) / .07; u > -1 and prato_feito(cr, x, 1312 - 400 * max(0, -u) - 26 * max(0, sen(min(1, max(0, u / 2.4)) * 3.14)), .68)
    return plano(COZ, [f, vapor(540, 1240, T(13.3), 4, 700, 200)], cam=(540, 1080, 1.10), livre=True)


# ==================================================================== 3. Cada vez que alguem grita mae, a bateria cai
@pl(13.661, "grito_abafado:-29@13.98~0.2", cortes=[(13.86, C0)])
def grita_mae():                                                                # uma porta abre e um menino berra
    n = V(PRI, 540, 1560, 1.0, lambda t: P(**dict(MAOS_ROSTO, expr="riso")), sem=5.0, anda=False)
    def letras(cr, t, d): u = k01(t, 13.94, 14.10); u > 0 and letrao(cr, "MÃE!", 540, 760 + 420 * (1 - u) * .4, 360, -.05 + .02 * sen(t * 60), s=.15 + 1.0 * u)
    porta_ = lambda cr, t, d: porta_vo69(lambda t: ek(t, 13.67, 13.80), lambda cr, t, d: n.desenhar(cr, t, d))(cr, t, d) if t < T(13.86) - 1e-3 else bocao(PRI, bravo=1)(cr, t, d)
    return plano(cen(porta_, "#6A3E56", .7), [letras], cam=(540, 1080, 1.15), livre=True)


@pl(14.10, "impacto:-26@14.19", "desliga:-27@14.24~0.3")
def letras_batem():                                                             # o MAE! bate na bateria e arranca um pedaco
    h = 14.19; w = lambda t: math.exp(-max(0, t - T(h)) * 9) * (t >= T(h)); m = V(com_bat(M3, lambda t: 23 if t < T(h) else 22), 610, 1040 + 610 * 2.3, 2.3, lambda t: P(expr="serio" if t < T(h) else "cansado", olhar=(-.7, -.3) if t < T(h) else (0, -.7), cab=12 * w(t)), sem=1.0, anda=False, idle=.2, sombra=False)
    def f(cr, t, d):
        fininho(m, .5)(cr, t, d); u = k01(t, 14.10, h); e = max(0, t - T(h)); letrao(cr, "MÃE!", -160 + 420 * u - 340 * e, 880 + 620 * e * e - 260 * e, 230, -.05 - 1.6 * e)
        e > 0 and (cr.save(), cr.translate(770, 780 - 360 * (1 - math.exp(-e * 7))), cr.scale(pop_(t, h), pop_(t, h)), texto(cr, "-1%", 0, 0, 210, hexc("#EE4B3E"), contorno=(1, 1, 1), lw=36), cr.restore())
    return plano(cen(escola69, "#5E4A5E", .5), [f, riscos(560, 880, T(h), .2, 12, 150, 420, (1, 1, 1), 22), papelada(600, 890, T(h), 10, 700, ("#F7C948", "#F4F7FA"), 26, .6)], cam=C0, livre=True)


# ==================================================================== 4. Mae, cade a minha meia? Tres. Mae, tem pao? Dois. Amor, viu a minha chave? Um
@pl(14.63, "chinelo:-29@14.66", "chinelo:-29@14.86", "desliga:-27@15.34~0.3", "papel_amassa:-29@15.52~0.2", "desliga:-27@15.87~0.3", "chaves:-31@16.1~0.3", "desliga:-26@16.67~0.3", clima="dentro",
    cortes=[(15.34, (540, 900, 1.9)), (15.50, None), (15.87, (540, 900, 2.0)), (16.02, None), (16.67, (540, 900, 2.2))])
def pedem_():                                                                   # um de cada lado pedindo coisa, e o numero caindo
    nv = lambda t: 4 if t < T(15.34) else 3 if t < T(15.87) else 2 if t < T(16.67) else 1; h_ = (15.34, 15.87, 16.67); w = lambda t: max(math.exp(-(t - T(a)) * 8) if t >= T(a) else 0 for a in h_)
    m = V(com_bat(MAE, nv), 540, 1800, 1.30, lambda t: P(be=26, bd=54, ad=-80, frente=(False, True), expr="serio" if t < T(15.34) else "cansado", olhar=(-.9, .4) if t < T(15.50) else (.9, .4) if t < T(16.02) else (-.8, -.1), cab=7 * w(t), curva=5 * w(t), agacha=14 * (4 - nv(t))), sem=1.0, anda=False)
    n = V(LARA, lambda t, d: 170 - 460 * (1 - ek(t, 14.63, 14.76)), 1750, 1.06, lambda t: P(be=30, bd=110 + 14 * sen(t * 20), ad=-20, expr="medo", olhar=(.8, -.6), inclina=4), vira=1, sem=2.0, anda=False, chuta=lambda t, d: (-1, -30, -90 - 14 * sen(t * 20)), pulo=lambda t, d: 60 * abs(sen(t * 12)) * (t < T(15.5)), fala=lambda t, d: 1.0 if t < T(15.32) else 0)
    l = V(N, lambda t, d: 905 + 460 * (1 - ek(t, 15.44, 15.56)), 1750, 1.06, lambda t: P(be=20, bd=96, ad=-60, expr="triste", olhar=(-.8, -.6)), vira=-1, sem=3.0, anda=False, fala=lambda t, d: 1.0 if T(15.44) < t < T(15.86) else 0)
    p = V(PAI, lambda t, d: 235 - 620 * (1 - ek(t, 16.00, 16.14)), 1800, 1.10, lambda t: P(be=66, ae=-96, bd=66, ad=-96, expr="medo", olhar=(.8, 0), curva=6 * sen(t * 16)), vira=1, sem=4.0, anda=False, fala=lambda t, d: 1.0 if T(16.0) < t < T(16.66) else 0)
    def f(cr, t, d):
        m.desenhar(cr, t, d)
        if t < T(16.06): n.desenhar(cr, t, d); a, b = pe(cr, -1); ellipse(cr, a + 6, b + 30, 58, 32, LARA["pele"], lw=10); [circ(cr, a + 34 + i * 12, b + 16 + i * 9, 10, LARA["pele"], lw=6) for i in range(3)]
        if t > T(15.42): l.desenhar(cr, t, d); a, b = mao(cr, 1); pao_saco(cr, a - 10, b - 10, .74, 2.9 + .12 * sen(t * 26)); [circ(cr, a - 40 + i * 26, b + 110 + (60 + 40 * i) * ((t * 3 + i * .3) % 1), 7, hexc("#E9B872"), lw=4) for i in range(4)]
        if t > T(15.98): p.desenhar(cr, t, d); [poly(cr, [(235 + s_ * 96, 1420), (235 + s_ * 168, 1440), (235 + s_ * 150, 1540), (235 + s_ * 90, 1500)], (1, 1, 1), lw=9) for s_ in (-1, 1)]
    def baloes(cr, t, d):
        k = pop_(t, 14.74) * (t < T(15.50)); k > .02 and (balao(cr, 250, 860, 190, 150, "", (210, 1130), k), cr.save(), cr.translate(200, 850), cr.scale(k, k), meia(cr, 0, 0, .2, "#E2553F", "#FFFFFF", 1.0), texto(cr, "?", 120, 50, 150, B.LINHA), cr.restore())
        k = pop_(t, 15.56) * (t < T(16.02)); k > .02 and (balao(cr, 840, 860, 190, 150, "", (890, 1130), k), cr.save(), cr.translate(800, 860), cr.scale(k, k), [rrect(cr, -80, -40, 150, 84, 40, hexc("#E9B872"), lw=9)], [linha(cr, [(-44 + i * 40, -22), (-58 + i * 40, 22)], hexc("#B57C3E"), 9) for i in range(3)], texto(cr, "?", 122, 50, 150, B.LINHA), cr.restore())
        k = pop_(t, 16.16) * (t < T(16.67)); k > .02 and (balao(cr, 270, 720, 200, 150, "", (240, 960), k), cr.save(), cr.translate(230, 720), cr.scale(k, k), chave_(cr, -20, 0, 1.0, -.2), texto(cr, "?", 140, 50, 150, B.LINHA), cr.restore())
    def num(cr, t, d):
        perto = any(T(a) - 1e-3 <= t < T(b) - 1e-3 for a, b in ((15.34, 15.50), (15.87, 16.02), (16.67, 17.0))); a = max([q for q in h_ if t >= T(q)] or [0]); k = (bate_(t, a, .7, 14) if a else 1) * (.62 if perto else 1); cr.save(); cr.translate(540, 622 if perto else 560); cr.scale(k, k); texto(cr, f"{nv(t)}%", 0, 60, 190, hexc("#EE4B3E"), contorno=(1, 1, 1), lw=34); cr.restore()
    return plano(COZ, [f, baloes, num], cam=(540, 1100, 1.0), livre=True)


# ==================================================================== 5. A minha mae piscou, e apagou. Em pe, no meio da cozinha, com a colher na mao
@pl(16.907, "ov_buzz:-33@17.0~0.5", "ov_pisca:-29@17.72", "suspiro:-31@17.80~0.4", clima="dentro", cortes=[(17.47, C0)])
def piscou_():                                                                  # a palpebra vai pesando ate fechar
    m = V(com_bat(MAE, 1), 540, 1010 + 610 * 2.4, 2.4, lambda t: P(expr="cansado", olhar=(.2 * sen(t * 5), .3), cab=6 * sen(t * 3.4), curva=5 * k01(t, 16.95, 17.4)), sem=1.0, anda=False, idle=.4, sombra=False)
    ab = lambda t: 1 - .35 * k01(t, 17.47, 17.66) - .65 * ek(t, 17.70, 17.80) + .55 * ek(t, 17.84, 17.94) - .55 * ek(t, 18.0, 18.16)
    def r(cr, t):
        ceu_(cr, "#5A4A72", "#3A2E5E"); [V(L, x, 170, .24, P(be=150 + 14 * sen(t * 18 + i), bd=150 - 14 * sen(t * 18 + i), expr="medo"), sem=i, anda=False, sombra=False).desenhar(cr, t, 1) for i, (L, x) in enumerate(((N, -96), (PAI, 0), (LARA, 98)))]; bateria(cr, 0, -96, .9, 1, t)
    return plano(lambda cr, t, d: (cen(cozinha69, LN, .5)(cr, t, d) if t < T(17.47) - 1e-3 else olhao(MAE, lambda t: (0, .12), abre=ab, triste=.3, reflexo=r)(cr, t, d)), [lambda cr, t, d: t < T(17.47) - 1e-3 and (fininho(m, .5)(cr, t, d), escuro(.16, [(540, 900, 700, 1)])(cr, t, d))], cam=C0, livre=True)


def mae_apagada(x=540, y=1700, s=1.06, p=0, pinga=True, **k):
    """ela dormindo em pe: cabeca caida, um braco solto, a colher parada no ar."""
    return V(com_bat(MAE, p), x, y, s, P(be=10, ae=-4, bd=46, ad=-74, frente=(False, True), expr="sono", cab=15, curva=9, agacha=10), sem=1.0, anda=False, **dict(dict(idle=.10, mao_d=colher_pau(pinga)), **k))


def colher_pau(pinga=True, rot=.35):
    def f(cr, hx, hy): cr.save(); cr.translate(hx, hy); cr.rotate(rot); rrect(cr, -9, -150, 18, 170, 8, hexc("#C98A4E"), lw=8); ellipse(cr, 0, -166, 29, 40, hexc("#C98A4E"), lw=8); ellipse(cr, 0, -160, 18, 25, hexc("#C0432F"), stroke=False); cr.restore(); circ(cr, hx, hy, 27, MAE["pele"], lw=8)
    return f


NOITE = lambda k=.52, luz=(): escuro(k, [(300, 520, 330, .85), (810, 1080, 330, .55)] + list(luz))
@pl(18.20, "desliga:-23@18.30", "ov_interruptor:-24@18.32", clima="dentro")
def apagou_():                                                                  # desligou: a luz some e a cabeca cai
    a = V(com_bat(MAE, lambda t: 1 if t < T(18.31) else 0), 540, 1700, 1.06, at((18.20, P(be=20, bd=46, ad=-74, frente=(False, True), expr="cansado", olhar=(0, .4))), (18.32, P(be=10, ae=-4, bd=46, ad=-74, frente=(False, True), expr="sono", cab=15, curva=9, agacha=10), .16)), sem=1.0, anda=False, idle=.1, mao_d=colher_pau())
    def tv(cr, t, d): u = k01(t, 18.32, 18.50); 0 < u < 1 and (rrect(cr, 540 - 640 * (1 - u) ** 2, 1040 - 7, 1280 * (1 - u) ** 2, 14, 7, (1, 1, 1), stroke=False), ellipse(cr, 540, 1040, 220 * (1 - u), 40 * (1 - u), (1, 1, 1), stroke=False, alfa=.8))
    return plano(COZ, [a, escuro(lambda t: 0 if t < T(18.31) else .86 - .30 * ek(t, 18.42, 18.76), lambda t: [(300, 520, 330, .85), (810, 1080, 330, .45)]), tv], cam=(540, 1120, 1.0), livre=True)


@pl(18.80, "noite_grilos:-31@18.82~0.6", clima="dentro")
def em_pe_():                                                                   # em pe, imovel, com a luzinha vermelha de aparelho desligado
    m = mae_apagada(540, 1900, 1.55, s_=0) if False else mae_apagada(540, 1900, 1.55)
    def f(cr, t, d): x, y = m.cabeca(t, d)[:2]; k = .5 + .5 * sen(t * 9); circ(cr, x + 6, y - 150, 60, (.95, .2, .2), stroke=False, alfa=.35 * k)
    return plano(COZ, [m, NOITE(.50, [(540, 1000, 420, .55)]), f, borboleta(700, 820, "#F2C230", 1.1)], cam=(540, 1060, 1.0), livre=True)


@pl(19.41, "colher_panela:-28@19.45~0.6", "fritura:-30@19.6~0.7", clima="dentro", cortes=[(19.93, (800, 1080, 2.0))])
def no_meio_():                                                                 # no meio da cozinha: as panelas transbordando e ela nem ai
    m = mae_apagada(330, 1720, 1.10)
    def espuma(cr, t, d):
        k = k01(t, 19.41, 20.36); pts = [(636 + i * 43, 1008 - 18 * abs(sen(t * 9 + i)), 36 + 7 * sen(i * 2 + t * 7)) for i in range(9)]
        for c, (x, L) in enumerate(((655, 300), (738, 470), (828, 230), (902, 520), (972, 350))): h = L * min(1, k * (1.1 + .3 * sen(c * 2))); pts += [(x + 7 * sen(j * .9 + c), 1016 + j * 22, 29 + 5 * sen(j * 1.7 + c)) for j in range(int(h / 22) + 1)] + [(x, 1016 + h, 36)]
        B._bolhas(cr, pts, hexc("#FFF6E4")); [circ(cr, a_ - r * .25, b_ - r * .3, r * .3, (1, 1, 1), stroke=False, alfa=.9) for a_, b_, r in pts[::4]]
        for i in range(6): u = (t * .8 + i / 6) % 1; circ(cr, 690 + (i % 2) * 210 + 34 * sen(u * 5 + i), 900 - 330 * u, 26 + 46 * u, hexc("#8C86A0"), stroke=False, alfa=.62 * (1 - u))
    return plano(COZ, [m, NOITE(.42, [(820, 1080, 560, .9)]), espuma], cam=(540, 1130, 1.0), livre=True)


@pl(20.43, "respingo:-28@20.72~0.2", "respingo:-28@21.02~0.2", "whoosh:-31@21.36", "whoosh:-31@21.62", clima="dentro", cortes=[(21.22, (520, 1180, 1.12))])
def colher_():                                                                  # a colher pingando molho; o Nino passa a mao na frente do olho dela: nada
    m = mae_apagada(500, 1720, 1.10); n = V(N, 860, lambda t, d: 1740, 1.06, lambda t: P(be=20, bd=150 + 30 * sen(t * 15), ad=-20 + 20 * sen(t * 15), expr="medo", olhar=(-.8, -.8)), vira=-1, sem=2.0, anda=False, pulo=lambda t, d: 130 * abs(sen((t - T(21.22)) * 8)))
    def f(cr, t, d):
        m.desenhar(cr, t, d); a, b = mao(cr, 1); X_, Y0 = a + 62, b - 160
        for h in (20.60, 20.90, 21.20, 21.5): u = (t - T(h)) / .14; 0 < u < 1 and (cr.new_path(), ellipse(cr, X_, Y0 + 40 + (1690 - Y0) * u * u, 12, 18, hexc("#C0432F"), lw=6))
        k = sum(t > T(h + .14) for h in (20.60, 20.90, 21.20, 21.5)); k and ellipse(cr, X_, 1712, 30 + 26 * k, 9 + 6 * k, hexc("#C0432F"), lw=7)
        t >= T(21.22) - 1e-3 and n.desenhar(cr, t, d)
    return plano(COZ, [f, NOITE(.38, [(600, 1300, 620, .8)])], cam=lambda t, d: (640, 1330, 2.1), livre=True)


# ==================================================================== 6. A casa inteira ficou em silencio. Ninguem sabia onde ficava o carregador
@pl(22.017, "torcida:-33@22.03~0.8", "disco_risca:-26@22.86~0.25", "noite_grilos:-31@23.0~0.35", clima="dentro")
def casa_corte_():                                                              # a casa de boneca: cada comodo com seu barulho, e de repente tudo para e olha pra cozinha
    p = T(22.88); q = lambda t: min(t, p); on = lambda t: t < p
    la = V(LARA, 20, lambda t, d: -72, .44, lambda t: P(**dict(BRACOS_CIMA, expr="riso")) if on(t) else P(expr="surpreso", olhar=(.9, .8)), sem=1.0, anda=False, pulo=lambda t, d: 190 * abs(sen(t * 8)) * on(t))
    pa = V(PAI, -70, -4, .46, lambda t: P(be=150 + 14 * sen(t * 24), bd=150 - 14 * sen(t * 24), expr="riso", olhar=(.6, 0)) if on(t) else P(be=80, bd=80, ae=-60, ad=-60, expr="surpreso", olhar=(.1, .9)), sem=2.0, anda=False, pulo=lambda t, d: 60 * abs(sen(t * 11)) * on(t))
    ma = V(com_bat(MAE, 0), 40, -4, .46, P(be=10, ae=-4, bd=46, ad=-74, frente=(False, True), expr="sono", cab=15, curva=9, agacha=10), sem=1.0, anda=False, idle=.1, mao_d=colher_pau(False)); ni = V(N, -110, -4, .46, lambda t: P(be=20, bd=150 + 30 * sen(q(t) * 15), expr="medo", olhar=(.8, -.7)), sem=4.0, anda=False)
    def som_(cr, x, y, t, c="#FFFFFF"):                                          # notas subindo; quando cala, despencam
        for i in range(3):
            k = (q(t) * 1.3 + i / 3) % 1; X_, Y_ = x + (i - 1) * 80 + 14 * sen(k * 7 + i), y - 150 * k + (0 if on(t) else min(-y + 150 * k - 14, 1500 * (t - p) ** 2)); cr.save(); cr.translate(X_, Y_); cr.scale(.62, .62); [linha(cr, [(18, -6), (18, -80)], z, w) for w, z in ((20, B.LINHA), (10, hexc(c)))]; ellipse(cr, 0, 0, 24, 18, hexc(c), lw=6); cr.restore()
    def quarto_(cr, t, d): S.cama(cr, 10, -4, .48, "#F2879B"); la.desenhar(cr, t, d); som_(cr, -60, -250, t)
    def sala_(cr, t, d): S.sofa12(cr, -210, -4, .40); pa.desenhar(cr, t, d); rrect(cr, 96, -210, 110, 150, 10, hexc("#3A3648"), lw=9); rrect(cr, 108, -196, 86, 108, 6, hexc("#5FD07A" if int(t * 12) % 2 else "#8EF0A0") if on(t) else hexc("#23202E"), stroke=False); rrect(cr, 90, -60, 124, 58, 6, hexc("#8A5238"), lw=8); som_(cr, 130, -260, t, "#F7C948")
    def lavand(cr, t, d):
        z = 9 * sen(t * 70) * on(t); rrect(cr, -110 + z, -260, 220, 258, 16, (1, 1, 1), lw=10); rrect(cr, -110 + z, -260, 220, 46, 12, hexc("#C9CED8"), lw=8); circ(cr, z, -110, 78, hexc("#5A6488"), lw=10); [circ(cr, z + 44 * math.cos(q(t) * 11 + i * 1.6), -110 + 44 * sen(q(t) * 11 + i * 1.6), 24, hexc(c), stroke=False) for i, c in enumerate(("#E2553F", "#F2C230", "#7DBB6A", "#F2879B"))]
        cr.save(); cr.translate(z * 1.2, -336 - 16 * abs(sen(t * 26)) * on(t)); poly(cr, [(-80, 0), (80, 0), (62, 74), (-62, 74)], hexc("#D9A566"), lw=8); [circ(cr, -46 + i * 46, -8, 32, hexc(c), lw=7) for i, c in enumerate(("#4FA3E3", "#FFF6E4", "#8E7CC9"))]; cr.restore(); [circ(cr, 170 + 14 * i, -60 - 130 * ((q(t) * 1.2 + i * .3) % 1), 13, hexc("#CFEAF5"), lw=5) for i in range(3)]
    def coz_(cr, t, d): fogao69(cr, 108, -2, .30, t, 1.0); ma.desenhar(cr, t, d); ni.desenhar(cr, t, d)
    return plano(cen(corte_casa([quarto_, sala_, lavand, coz_]), "#4A4468", .8), [escuro(lambda t: .46 * ek(t, 22.88, 23.0), [(790, 1220, 330, 1.0)])], cam=(540, 860, .96), livre=True)


@pl(23.35, "porta_abre:-31@23.37~0.3", "whoosh:-33@23.92", "whoosh:-33@24.08", clima="dentro")
def tres_cabecas():                                                             # tres cabecas no batente da porta; ninguem sabe: nao, nao, nao
    nao = lambda t, f=0: 13 * sen((t - T(23.9)) * 24 + f) * (t > T(23.9)); e = lambda a: (lambda t, d: 318 - 330 * (1 - ek(t, a, a + .12)))
    g = lambda ex, f: (lambda t: P(be=20, bd=20, inclina=13, cab=nao(t, f), expr=ex if t < T(23.9) else "medo", olhar=(.8, .1) if t < T(23.9) else (.9 * sen((t - T(23.9)) * 24 + f), .1)))
    vs = [V(PAI, e(23.35), 1540, 1.42, g("surpreso", 0), sem=1.0, anda=False), V(LARA, e(23.43), 1500, 1.12, g("surpreso", .5), sem=2.0, anda=False), V(N, e(23.51), 1770, 1.12, g("medo", 1.0), sem=3.0, anda=False)]
    def f(cr, t, d):
        papel(cr, "#CDBDE8", "#BFADE0", "flor", 1560); [rrect(cr, -320 + i * 180, 1560 + j * 120, 180, 120, 0, hexc("#FBE9D0" if (i + j) % 2 else "#EBC79E"), stroke=False) for i in range(10) for j in range(5)]; linha(cr, [(-320, 1560), (1420, 1560)], B.LINHA, 9); rrect(cr, 270, 220, 660, 1346, 10, (1, 1, 1), lw=13)
        cr.save(); cr.rectangle(320, 270, 560, 1290); cr.clip(); ceu_(cr, "#6A5A9A", "#8A78B8", 1500); [rrect(cr, 320 + i * 110, 270, 46, 1300, 0, hexc("#7869A8"), stroke=False) for i in range(6)]; circ(cr, 740, 560, 260, hexc("#FFE39A"), stroke=False, alfa=.35); rrect(cr, 640, 420, 170, 220, 8, hexc("#8A5238"), lw=9); rrect(cr, 662, 442, 126, 176, 4, hexc("#CFEAF5"), lw=6); circ(cr, 724, 540, 34, hexc("#D9966B"), lw=6)
        for v in vs: v.desenhar(cr, t, d)
        cr.restore(); cr.new_path(); cr.rectangle(320, 270, 560, 1290); cr.set_source_rgb(*B.LINHA); cr.set_line_width(12); cr.stroke(); rrect(cr, 60, 860, 110, 150, 12, (1, 1, 1), lw=10); rrect(cr, 96, 900, 38, 66, 8, hexc("#F2C230"), lw=7)
    return plano(cen(f, LN, .74), [], cam=(560, 1010, 1.12), livre=True)


@pl(24.30, "gaveta_fecha:-28@24.32~0.3", "saco_arrasta:-31@24.5~0.35", "linha_puxao:-30@24.90~0.3", clima="dentro", cortes=[(24.87, None)])
def gaveta_fios():                                                              # a gaveta dos carregadores: um no so. Ele sai de la enrolado que nem mumia
    n = V(N, 540, 1800, 1.55, lambda t: P(be=26, bd=26, ae=-20, ad=-20, expr="medo", olhar=(.8 * sen(t * 7), .1), curva=6 * sen(t * 13), cab=8 * sen(t * 9)), sem=1.0, anda=False)
    def g(cr, t, d):
        u = ek(t, 24.30, 24.44); cr.set_source_rgb(*hexc("#7A4C30")); cr.paint(); cr.save(); cr.translate(0, -900 * (1 - u)); gaveta_cabos(cr, t, d, 1.6); cr.restore()
        for l in (-1, 1): a = t * 13 + l; x, y = 540 + l * 170 + 110 * math.cos(a) * l, 930 + 150 * sen(a) + 700 * (1 - u); cabo69(cr, [(x, y), (x - l * 60, y - 120), (x + l * 40, y - 220 - 60 * sen(a)), (x + l * 170, y - 160)], ("#E2553F", "#F2C230")[l > 0], 20); braco_entra(cr, 540 + l * 520, 2050, x, y, N["camisa"], N["pele"], 150, .5)
    def mum(cr, t, d):
        n.desenhar(cr, t, d); x, y = n.cabeca(t, d)[:2]
        for i, c in enumerate(("#F4F7FA", "#E2553F", "#4FA3E3", "#F2C230", "#7DBB6A", "#F4F7FA", "#8E7CC9")): yy = 1190 + i * 74; w = 190 - 8 * abs(i - 2); cabo69(cr, [(540 - w, yy + 20 * sen(i * 2)), (540 - w * .4, yy + 46), (540 + w * .4, yy + 34), (540 + w, yy - 12 + 20 * sen(i))], c, 26)
        cabo69(cr, [(x - 200, y - 96), (x - 60, y - 150), (x + 90, y - 132), (x + 200, y - 60)], "#3A3648", 24); cabo69(cr, [(x + 196, y - 70), (x + 260, y + 90), (x + 230, y + 260 + 24 * sen(t * 12)), (x + 290, y + 330 + 30 * sen(t * 12))], "#3A3648", 22)
        for l, c in ((-1, "#E2553F"), (1, "#4FA3E3")): a = .3 * sen(t * 11 + l); px, py = 540 + l * 300 + 40 * sen(t * 11 + l), 1330 + 20 * l; cabo69(cr, [(540 + l * 180, 1210), (540 + l * 290, 1180), (px, py - 40)], c, 20); cr.save(); cr.translate(px, py); cr.rotate(1.57 + a); rrect(cr, -44, -36, 92, 72, 14, hexc(c), lw=10); [rrect(cr, 48, q, 34, 14, 4, hexc("#C9CED8"), lw=7) for q in (-22, 8)]; cr.restore()
    return plano(cen(lambda cr, t, d: g(cr, t, d) if t < T(24.87) - 1e-3 else cozinha69(cr, t, d), LN, .74), [lambda cr, t, d: t >= T(24.87) - 1e-3 and fininho(mum, .7)(cr, t, d)], cam=C0, livre=True)


@pl(25.35, "toc_balao:-25@25.50", "toc_balao:-25@25.74", "ov_buzz:-29@25.92~0.22", clima="dentro")
def nao_cabe():                                                                 # o carregador de celular nao encaixa em mae
    em = lambda t: max(sen(k01(t, a, a + .16) * 3.14) for a in (25.42, 25.66, 25.88)); m = V(com_bat(MAE, 0), 700, 800 + 610 * 1.9, 1.9, lambda t: P(expr="sono", cab=15 + 9 * em(t), curva=4 + 5 * em(t)), sem=1.0, anda=False, idle=.1, sombra=False)
    def f(cr, t, d):
        fininho(m, .6)(cr, t, d); x, y = m.cabeca(t, d)[:2]; k = em(t); f_ = ek(t, 25.96, 26.06); px, py = x - 350 + 70 * k - 30 * f_, y - 110 + 30 * f_; cabo69(cr, [(px - 120, py + 10), (px - 230, py + 90), (px - 200, py + 330), (-60, py + 380)], "#F2C230", 26); tomada69(cr, px, py, 1.3, .06 * sen(t * 40) * k + .5 * f_); braco_entra(cr, -80, 1640, px - 14, py + 96, N["camisa"], N["pele"], 150, .5)
        if t > T(25.9): z = pop_(t, 25.9); cr.save(); cr.translate(x - 130, y - 300); cr.scale(z, z); [linha(cr, [(-62 * l, -62), (62 * l, 62)], q, w) for w, q in ((60, B.LINHA), (40, hexc("#EE4B3E"))) for l in (-1, 1)]; cr.restore()
    return plano(COZ, [f, riscos(470, 700, T(25.50), .14, 8, 60, 170, (1, 1, 1), 14), riscos(470, 700, T(25.74), .14, 8, 60, 170, (1, 1, 1), 14)], cam=C0, livre=True)


# ==================================================================== 7. Alias, ninguem sabia onde ficava nada
_POTE = (("#4FA3E3", 1), ("#F2879B", 0), ("#7DBB6A", 1), ("#F2C230", 0), ("#E2553F", 1), ("#8E7CC9", 0))
def pote(cr, x, y, i=0, rot=0.0, s=1.0):
    """pote de plastico (com ou sem tampa), tampa, panela ou bacia."""
    c, tp = _POTE[i % 6]; cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if i % 5 == 3: ellipse(cr, 0, 0, 88, 26, hexc(c), lw=9); ellipse(cr, 0, -4, 60, 15, cla(hexc(c), .3), stroke=False)
    elif i % 5 == 4: panela(cr, 0, 60, .8, c, 0, 0, tampa=False)
    else: poly(cr, [(-80, -46), (80, -46), (64, 50), (-64, 50)], cla(hexc(c), .45), lw=9); tp and rrect(cr, -90, -64, 180, 28, 10, hexc(c), lw=8)
    cr.restore()


@pl(26.154, "porta_abre:-29@26.24~0.2", "pedras_caem:-28@26.42~0.55", "colher_panela:-27@26.72~0.25", clima="dentro")
def avalanche_():                                                               # o pai abre o armario dos potes e leva tudo na cabeca
    imp = lambda t: max([math.exp(-(t - T(a)) * 13) for a in (26.44, 26.56, 26.68) if t > T(a)] or [0]); p = V(PAI, 540, 1770, 1.05, lambda t: P(be=158, bd=158, expr="feliz", olhar=(0, -.9)) if t < T(26.36) else P(be=112, bd=112, ae=70, ad=70, frente=(True, True), expr="medo", olhar=(0, -.4), agacha=16 + 30 * imp(t), cab=10 * sen(t * 30) * imp(t)), sem=1.0, anda=False)
    its = [(300 + (i * 137) % 480, 26.30 + .026 * i, i) for i in range(17)]
    def cai(cr, t, d):
        [pote(cr, 250 + (i % 5) * 145, (440 if i < 5 else 660), i, 0, .82) for i in range(10) if t < T(its[i][1])]; p.desenhar(cr, t, d); hx, hy = p.cabeca(t, d)[:2]
        for x, a, i in its:
            u = t - T(a)
            if u < 0: continue
            y0 = 470 + 200 * (i % 2); y = y0 + 2300 * u * u; ch = 1790 - 34 * (i % 4)
            if abs(x - 540) < 150 and i != 11 and y > hy - 150: v = u - math.sqrt(max(0, (hy - 150 - y0) / 2300)); l = 1 if x > 540 else -1; X_, Y_ = x + l * 620 * v, hy - 150 - 500 * v + 1900 * v * v
            else: X_, Y_ = x + (x - 540) * .5 * u, y
            pote(cr, X_, min(ch, Y_), i, (u * 7 * (1 if i % 2 else -1)) if Y_ < ch else .3 * sen(i * 3), .9)
        if t > T(26.74): cr.save(); cr.translate(hx, hy - 60); cr.rotate(.12 * sen(t * 26) * math.exp(-(t - T(26.74)) * 6)); cr.new_path(); cr.arc(0, 0, 142, 3.14, 6.2832); cr.close_path(); B.fill_stroke(cr, hexc("#C9CED8"), lw=11); [circ(cr, -96 + 38 * j, -34 - 34 * (j % 3), 9, hexc("#6C7488"), stroke=False) for j in range(6)]; rrect(cr, -166, -12, 332, 30, 12, hexc("#AEB8C6"), lw=9); cr.restore()
    return plano(cen(armario69(lambda t: ek(t, 26.22, 26.30), cai), LN, .74), [], cam=(540, 1010, 1.0), livre=True)


@pl(27.02, "papel_amassa:-29@27.06~0.35", "boing:-33@27.3~0.2", clima="dentro")
def lara_procura():                                                             # a Lara enfiada no bau, jogando tudo pra tras
    l = V(LARA, 560, 1690, 1.15, lambda t: P(be=100 + 60 * sen(t * 26), bd=100 - 60 * sen(t * 26), ae=-50, ad=-50, frente=(True, True), expr="bravo", olhar=(0, .9), curva=16 + 8 * sen(t * 26), cab=6 * sen(t * 26)), sem=2.0, anda=False)
    def coisa(cr, i): (S.meia(cr, 0, 0, .3, "#4FA3E3", "#FFFFFF", .9) if i % 5 == 0 else poly(cr, [(-60, -60), (60, -60), (96, -14), (62, 4), (56, 80), (-56, 80), (-62, 4), (-96, -14)], hexc(("#F2C230", "#E2553F", "#8E7CC9")[i % 3]), lw=9) if i % 5 == 1 else (circ(cr, 0, 0, 58, hexc("#E2553F"), lw=9), linha(cr, [(-56, 0), (56, 0)], (1, 1, 1), 16)) if i % 5 == 2 else S67.livros(cr, 0, 40, .5, 1, 0) if i % 5 == 3 else (circ(cr, 0, -30, 44, hexc("#C98A4E"), lw=8), ellipse(cr, 0, 40, 50, 54, hexc("#C98A4E"), lw=8), [circ(cr, q * 34, -68, 17, hexc("#C98A4E"), lw=7) for q in (-1, 1)], [circ(cr, q * 15, -34, 6, B.LINHA, stroke=False) for q in (-1, 1)]))
    def f(cr, t, d):
        for i in range(16):
            u = t - T(26.56) - .050 * i
            if 0 < u < .75: h = sen(i * 91.7) * 43758.5 % 1; sd = 1 if i % 2 else -1; cr.save(); cr.translate(560 + sd * (260 + 620 * h) * u * 1.7, 1230 - (1500 + 500 * h) * u + 2500 * u * u); cr.rotate(u * 8 * sd); coisa(cr, i); cr.restore()
        poly(cr, [(230, 1260), (890, 1260), (930, 1010), (190, 1010)], hexc("#B5703F"), lw=13); l.desenhar(cr, t, d); rrect(cr, 220, 1330, 680, 380, 22, hexc("#C98A4E"), lw=14); [rrect(cr, 220, y, 680, 40, 8, hexc("#F2C230"), lw=9) for y in (1370, 1620)]; circ(cr, 560, 1510, 60, hexc("#F2879B"), lw=11); poly(cr, [(560, 1548), (524, 1506), (542, 1482), (560, 1498), (578, 1482), (596, 1506)], (1, 1, 1), lw=6)
    return plano(cen(quarto_lara, "#8A4A6E", .7), [f], cam=(560, 1110, 1.12), livre=True)


@pl(27.59, "plic:-29@27.66", "apito_triste:-31@27.92~0.4", clima="dentro")
def tudo_errado():                                                              # acharam de tudo, menos o que procuravam: os tres dao de ombros no meio da bagunca
    o = lambda t, f: ek(t, 27.90 + f, 28.02 + f); q = lambda f, ex, ol: (lambda t: P(be=58 + 20 * o(t, f), bd=58 + 20 * o(t, f), ae=-60 + 130 * o(t, f), ad=-60 + 130 * o(t, f), agacha=-4 * o(t, f), cab=9 * o(t, f), expr=ex if t < T(27.9 + f) else "triste", olhar=ol if t < T(27.9 + f) else (0, 0)))
    ferro = lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy + 10), poly(cr, [(-92, 40), (78, 40), (66, -20), (-10, -44), (-68, -30)], hexc("#4FA3E3"), lw=9), rrect(cr, -100, 36, 190, 20, 8, hexc("#C9CED8"), lw=7), linha(cr, [(-48, -40), (-28, -88), (44, -82), (54, -34)], B.LINHA, 18), cr.restore()); chuv = lambda cr, hx, hy: S70.guarda(cr, hx, hy) if False else (linha(cr, [(hx, hy + 60), (hx, hy - 210)], B.LINHA, 16), cr.new_path(), cr.arc(hx, hy - 190, 130, 3.14, 6.2832), cr.close_path(), B.fill_stroke(cr, hexc("#8E7CC9"), lw=9), [linha(cr, [(hx + k, hy - 192), (hx + k * .4, hy - 310)], hexc("#6E5CA9"), 6) for k in (-60, 0, 60)])
    bat = lambda cr, hx, hy: (linha(cr, [(hx, hy + 40), (hx, hy - 60)], B.LINHA, 26), linha(cr, [(hx, hy + 40), (hx, hy - 60)], hexc("#E2553F"), 14), [(cr.new_path(), cr.save(), cr.translate(hx, hy - 150), cr.scale(w, 96), cr.arc(0, 0, 1, 0, 6.2832), cr.restore(), cr.set_source_rgb(*hexc("#6C7488")), cr.set_line_width(9), cr.stroke()) for w in (14, 38, 60)])
    p = V(PAI, 205, 1640, .98, q(0, "surpreso", (.5, 0)), sem=1.0, anda=False, mao_d=bat); n = V(N, 560, 1700, .95, q(.05, "surpreso", (0, .3)), sem=2.0, anda=False, mao_e=ferro); l = V(LARA, 850, 1700, .95, q(.10, "surpreso", (-.6, 0)), sem=3.0, anda=False, mao_d=chuv)
    m = mae_apagada(880, 1500, .74, pinga=False)
    def bag(cr, t, d): [pote(cr, 40 + (i * 163) % 1040, 1690 + 46 * (i % 4), i, .5 * sen(i * 5), .8) for i in range(12)]; S.meia(cr, 380, 1770, 1.2, "#4FA3E3", "#FFFFFF", .8)
    def frio_(cr, t, d): [pote(cr, 200 + i * 230, 1010 + 1500 * max(0, t - T(27.62 + .1 * i)) ** 2 if t < T(27.95 + .1 * i) else 1700, i + 1, 4 * max(0, min(.4, t - T(27.62 + .1 * i))), .8) for i in range(4)]
    return plano(COZ, [m, frio_, p, l, n, bag], cam=(540, 1130, 1.06), livre=True)


# ==================================================================== 8. O meu pai tentou cafe. Subiu um. A Lara tentou um desenho. Subiu dois
AVENTAL = dict(cor="#F2C230")
def canecao(cr, x, y, s, t=0.0, rot=0.0): S.caneca(cr, x, y, s, rot, False, "#E2553F", "CAFÉ", 0, t); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); ellipse(cr, 0, -170, 70, 10, hexc("#5A3426"), lw=5); cr.restore()


def cheiro(x0, y0, x1, y1, ini, n=3):
    """fitas de vapor que saem da caneca e entram no nariz."""
    def f(cr, t, d):
        for i in range(n):
            pts = [(x0 + (i - (n - 1) / 2) * 60 * (1 - u) + (x1 - x0) * u + 26 * sen(u * 9 - t * 12 + i * 2) * (1 - u), y0 + (y1 - y0) * u) for u in [j / 18 for j in range(int(18 * min(1, max(0, t - ini) / .22)) + 1)]]
            if len(pts) > 2: linha(cr, pts, B.LINHA, 30); linha(cr, pts, (1, 1, 1), 17)
    return f


@pl(28.412, "passos:-31@28.44~0.5", "cafe:-31@28.9~0.5", "respingo:-33@29.2~0.3", clima="dentro", cortes=[(29.14, C0)])
def cafe_():                                                                    # o pai chega com um canecao de cafe e poe debaixo do nariz dela
    p = V(PAI, ate(-160, 300, 28.41, 28.86), 1700, 1.05, lambda t: (lambda a, b: P(be=a[0], ae=a[1], bd=b[0], ad=b[1], frente=(True, True), expr="feliz", olhar=(.8, 0), inclina=5))(alcance(PAI, 1.05, 130, -420, -1, 1), alcance(PAI, 1.05, 210, -400, 1, 1)), vira=1, sem=1.0); m = mae_apagada(800, 1700, 1.06, pinga=False)
    mc = V(com_bat(MAE, 0), 540, 720 + 610 * 2.2, 2.2, lambda t: P(expr="sono", cab=10 + 3 * sen(t * 22) * (t > T(29.34)), curva=3), sem=1.0, anda=False, idle=.1, sombra=False)
    def f(cr, t, d):
        if t < T(29.14) - 1e-3: m.desenhar(cr, t, d); p.desenhar(cr, t, d); a, b = mao(cr, 1); canecao(cr, a - 20, b + 50, 1.02, t, .04 * sen(t * 18)); vapor(a - 10, b - 136, 0, 2, 60, 74, 11)(cr, t, d); circ(cr, a + 60, b - 8, 27, PAI["pele"], lw=8)
        else: fininho(mc, .5)(cr, t, d); u = ek(t, 29.14, 29.28); canecao(cr, 500, 1500 + 500 * (1 - u), 2.1, t); cheiro(500, 1130, 540, 800, T(29.24))(cr, t, d); braco_entra(cr, 1200, 1800, 760, 1330 + 500 * (1 - u), PAI["camisa"], PAI["pele"], 170, .5)
    return plano(COZ, [f, lambda cr, t, d: t < T(29.14) - 1e-3 and NOITE(.36, [(800, 1000, 500, .7)])(cr, t, d)], cam=(540, 1130, 1.0), livre=True)


@pl(29.60, "ov_liga:-27@29.99", "torcida:-32@30.25~0.5", clima="dentro", cortes=[(30.24, (540, 1130, 1.0))])
def sobe1():                                                                    # subiu UM por cento, e o pai comemora que nem gol de final
    nv = lambda t: 0 if t < T(29.99) else 1; mc = V(com_bat(MAE, nv), 540, 980 + 610 * 3.4, 3.4, lambda t: P(expr="sono", cab=8, curva=3), sem=1.0, anda=False, idle=.1, sombra=False); m = mae_apagada(820, 1600, .86, 1, pinga=False)
    p = V(PAI, 400, 1720, 1.12, lambda t: P(be=158 + 10 * sen(t * 26), bd=158 - 10 * sen(t * 26), expr="riso", olhar=(0, -.4)), sem=2.0, anda=False, pulo=lambda t, d: 190 * abs(sen((t - T(30.24)) * 9)))
    n = V(N, 690, 1740, .92, P(be=24, bd=18, ae=-112, ad=-118, frente=(True, True), expr="serio", olhar=(-.8, -.4)), sem=3.0, anda=False); l = V(LARA, 960, 1740, .92, P(be=46, bd=46, ae=-112, ad=-112, expr="serio", olhar=(-.8, -.4)), sem=4.0, anda=False)
    def f(cr, t, d):
        if t < T(30.24) - 1e-3: fininho(mc, .4)(cr, t, d); k = pop_(t, 29.99); k > .02 and (cr.save(), cr.translate(540, 470 - 40 * k), cr.scale(k, k), texto(cr, "+1%", 0, 0, 260, hexc("#F7C948"), contorno=B.LINHA, lw=34), cr.restore())
        else: m.desenhar(cr, t, d); p.desenhar(cr, t, d); n.desenhar(cr, t, d); l.desenhar(cr, t, d); cr.save(); cr.translate(820, 640); cr.rotate(.06 * sen(t * 9)); rrect(cr, -150, -86, 300, 172, 24, (1, 1, 1), lw=12); texto(cr, "1%", 0, 46, 130, hexc("#EE4B3E")); cr.restore()
    return plano(COZ, [lambda cr, t, d: t >= T(30.24) - 1e-3 and [papelada(x, 900, T(30.25), 16, 900, tam=30, dur=.9)(cr, t, d) for x in (200, 600)], f], cam=C0, livre=True)


@pl(30.64, "risco_caneta:-29@30.72~0.7", clima="dentro")
def lara_desenha():                                                             # no chao do quarto, a Lara desenha a mae de capa, com a bateria cheia
    k = lambda t: .10 + .88 * k01(t, 30.62, 31.55); ps = ((210, -300), (-60, 100), (60, 120), (0, -200), (30, -140), (0, -212), (120, 340)); cs = ("#F7C948", "#E2553F", "#3FA3A0", "#4A2E22", "#C0432F", "#4FBF63", "#E8457A")
    def chao(cr, t, d): ceu_(cr, "#D9A07A", "#D9A07A"); tabuas(cr, -300, "#D9A07A", 24); ellipse(cr, 540, 960, 760, 700, hexc("#F2879B"), lw=13); ellipse(cr, 540, 960, 690, 630, hexc("#F7AEBE"), lw=9); [(cr.save(), cr.translate(x, y), cr.rotate(r), rrect(cr, -80, -17, 130, 34, 8, hexc(c), lw=8), poly(cr, [(50, -17), (50, 17), (84, 0)], cla(hexc(c), .3), lw=8), rrect(cr, -50, -17, 60, 34, 0, cla(hexc(c), .35), stroke=False), cr.restore()) for x, y, r, c in ((130, 420, .6, "#E2553F"), (960, 560, -.9, "#4FA3E3"), (120, 1240, 1.9, "#7DBB6A"), (970, 1200, .3, "#8E7CC9"), (900, 300, 2.2, "#F2C230"))]
    def f(cr, t, d):
        q = k(t); desenho_mae(cr, 520, 860, 1.16, -.05, q); i = min(6, int(q * 7)); a = t * 34; x, y = 520 + ps[i][0] * 1.16 + 50 * math.cos(a), 860 + ps[i][1] * 1.16 + 34 * sen(a * 1.3); lapis(cr, x, y, .55, 1.0, cs[i]); braco_entra(cr, 1000, 2000, x + 116, y - 150 + 170, LARA["camisa"], LARA["pele"], 130, .5); braco_entra(cr, -40, 1980, 190, 1230, LARA["camisa"], LARA["pele"], 130, .5)
    return plano(cen(chao, "#8A4A6E", .7), [f], cam=C0, livre=True)


@pl(31.55, "papel_amassa:-31@31.58~0.2", "pop:-28@31.98", clima="dentro")
def mostra_desenho():                                                           # em cima do banquinho, ela mostra: um olho da mae abre
    ab = lambda t: t > T(31.98); m = V(com_bat(MAE, 1), 800, 1740, 1.16, lambda t: P(be=10, ae=-4, bd=46, ad=-74, frente=(False, True), expr="cansado" if ab(t) else "sono", cab=(15 if not ab(t) else -4), curva=9 if not ab(t) else -4, agacha=10, olhar=(-.9, .1)), vira=1, sem=1.0, anda=False, idle=.15, mao_d=colher_pau(False))
    l = V(LARA, 300, 1600, 1.10, lambda t: P(be=150, bd=150, ae=-30, ad=-30, expr="riso", olhar=(.8, -.5)), vira=1, sem=2.0, anda=False, pulo=lambda t, d: 40 * abs(sen(t * 12)))
    def f(cr, t, d): m.desenhar(cr, t, d); rrect(cr, 170, 1590, 260, 40, 12, hexc("#F2C230"), lw=10); [rrect(cr, q, 1626, 34, 130, 6, hexc("#D9A52A"), lw=9) for q in (190, 376)]; l.desenhar(cr, t, d); desenho_mae(cr, 330, 760 - 40 * abs(sen(t * 12)) + 700 * (1 - ek(t, 31.55, 31.70)), .74, .05 + .03 * sen(t * 12), 1.0); [circ(cr, *q, 27, LARA["pele"], lw=8) for q in (mao(cr, -1), mao(cr, 1))]
    return plano(COZ, [f, NOITE(.30, [(420, 820, 560, .9)])], cam=(540, 1090, 1.04), livre=True)


@pl(32.34, "ov_liga:-27@32.36", "ov_liga:-26@32.73", "brilho:-31@32.8~0.4", clima="dentro")
def sobe2():                                                                    # dois, tres; e um sorriso pequeno
    nv = lambda t: 1 if t < T(32.36) else 2 if t < T(32.73) else 3; m = V(com_bat(MAE, nv), 540, 860 + 610 * 2.1, 2.1, lambda t: P(expr="cansado" if t < T(32.73) else "sorri_cansado", olhar=(-.3, .8), cab=5 * sen(t * 4)), sem=1.0, anda=False, idle=.4, sombra=False)
    l = V(LARA, 190, lambda t, d: 2060 - 200 * ek(t, 32.73, 32.88), 1.5, P(expr="riso", olhar=(.7, -.7)), vira=1, sem=2.0, anda=False, sombra=False)
    def num(cr, t, d): a = 32.36 if t < T(32.73) else 32.73; k = bate_(t, a, .6, 14); t > T(32.36) and (cr.save(), cr.translate(540, 400), cr.scale(k, k), texto(cr, f"{nv(t)}%", 0, 60, 220, hexc("#F7C948"), contorno=B.LINHA, lw=36), cr.restore())
    return plano(COZ, [clarao(540, 700, 700, lambda t: .5 * math.exp(-max(0, t - T(32.73)) * 3) * (t > T(32.73))), fininho(m, .55), l, num, pisca([(230, 560), (860, 620), (780, 360)], T(32.76), .4, 44)], cam=C0, livre=True)


# ==================================================================== 9. Ela acordou, viu a pia cheia de louca, e apagou de novo
@pl(33.239, "magia_sobe:-34@33.3~0.4", "risadas_criancas:-34@33.56~0.45", clima="dentro")
def acordou():                                                                  # abre os olhos, se espreguica, todo mundo pula
    u = lambda t: ek(t, 33.50, 33.66); m = V(com_bat(MAE, 3), 540, 1700, 1.08, at((33.24, P(be=10, bd=30, ad=-60, expr="sono", cab=12, curva=8, agacha=10)), (33.50, P(be=150, bd=150, ae=-36, ad=-36, expr="feliz", curva=-6), .16)), sem=1.0, anda=False)
    n = V(N, 200, 1730, 1.0, lambda t: P(be=150, bd=150, expr="riso", olhar=(.7, -.5)), sem=2.0, anda=False, pulo=lambda t, d: 120 * abs(sen(t * 10)) * (t > T(33.5))); l = V(LARA, 880, 1730, 1.0, lambda t: P(be=150, bd=150, expr="riso", olhar=(-.7, -.5)), sem=3.0, anda=False, pulo=lambda t, d: 120 * abs(sen(t * 10 + 1.2)) * (t > T(33.5)))
    return plano(COZ, [raios_(33.5), m, n, l, escuro(lambda t: .42 * (1 - u(t)), [(540, 1000, 500, .6)])], cam=(540, 1130, 1.0), livre=True)


@pl(34.03, "encaixe:-29@34.12", "encaixe:-28@34.24", "impacto:-28@34.59", "ov_corte:-27@35.08", clima="dentro", cortes=[(34.59, (420, 660, 1.7)), (35.08, C0)])
def pia_():                                                                     # a torre de louca suja sobe ate o teto
    m = V(com_bat(MAE, 3), 860, 1640, .98, lambda t: P(be=120, bd=120, ae=100, ad=100, frente=(True, True), expr="surpreso", olhar=(-.8, -.9), curva=-5, cab=-6), vira=-1, sem=1.0, anda=False)
    olho_ = olhao(MAE, lambda t: (.04 * sen(t * 40), -.05), abre=1.0, triste=.25, reflexo=lambda cr, t: (ceu_(cr, "#CDBDE8", "#CDBDE8"), rrect(cr, -200, 128, 400, 80, 0, hexc("#E9AE45"), lw=6), pilha_louca(cr, 0, 132, 11, .36, t)))
    pia = cen(pia_alta(lambda t: 14 * ek(t, 34.03, 34.40) + .001), LN, .72)
    return plano(lambda cr, t, d: (pia if t < T(35.08) - 1e-3 else olho_)(cr, t, d), [lambda cr, t, d: t < T(35.08) - 1e-3 and m.desenhar(cr, t, d)], cam=C0, livre=True)


@pl(35.47, "desliga:-24@35.58~0.4", "whoosh:-28@35.66", "impacto:-27@35.96", clima="dentro")
def apagou2():                                                                  # tres, zero; cai dura que nem tabua e a familia segura
    u = lambda t: k01(t, 35.64, 35.96) ** 2; w = lambda t: math.exp(-max(0, t - T(35.96)) * 7) * sen((t - T(35.96)) * 26) * (t > T(35.96)); m = V(com_bat(MAE, lambda t: 3 if t < T(35.58) else 0), 760, 1700, 1.05, lambda t: P(be=6, bd=6, ae=0, ad=0, expr="surpreso" if t < T(35.58) else "sono", inclina=-47 * u(t) + 3 * w(t), olhar=(-.8, -.6)), sem=1.0, anda=False, idle=.1, sombra=False)
    k = lambda t: ek(t, 35.60, 35.92); p = V(PAI, lambda t, d: 60 - 420 * (1 - k(t)), 1720, 1.05, lambda t: P(be=74, bd=74, ae=-30, ad=-30, frente=(True, True), expr="medo", olhar=(.7, .1), agacha=20 + 20 * w(t)), vira=1, sem=2.0)
    n = V(N, lambda t, d: 566 - 960 * (1 - k(t)), 1740, 1.15, lambda t: P(be=74, bd=74, ae=-40, ad=-40, frente=(True, True), expr="medo", olhar=(.3, .5), agacha=4 + 14 * w(t)), vira=1, sem=3.0); l = V(LARA, lambda t, d: 815 + 600 * (1 - k(t)), 1735, 1.0, lambda t: P(be=74, bd=74, ae=-40, ad=-40, frente=(True, True), expr="medo", olhar=(-.4, .5), agacha=4 + 14 * w(t)), vira=-1, sem=4.0)
    return plano(COZ, [p, n, l, m, riscos(330, 1230, T(35.96), .2, 10, 130, 300, (1, 1, 1), 16), escuro(lambda t: .30 * ek(t, 35.58, 35.7), [(480, 1100, 640, .9)])], cam=(500, 1130, 1.0), livre=True)


# ==================================================================== 10. Ai eu liguei pra minha vo: "Vo, como e que carrega uma mae?"
def tel_(cr, hx, hy): cr.save(); cr.translate(hx - 8, hy - 26); cr.rotate(-.12); rrect(cr, -30, -72, 58, 138, 14, hexc("#23283A"), lw=9); rrect(cr, -8, -58, 24, 104, 6, hexc("#8ED9A0"), stroke=False); cr.restore(); circ(cr, hx, hy, 27, N["pele"], lw=8)
def fone_vo(cr, hx, hy): fone69(cr, hx - 4, hy - 34, .82, .12); circ(cr, hx, hy, 27, VO["pele"], lw=8)
ouvido = lambda L, s, dx=0, dy=0: alcance(L, s, (146 if L["adulto"] else 156) * s + dx, (-572 if L["adulto"] else -430) * s + dy, 1, 1)


@pl(36.554, "plic:-27@36.95", "orbe:-31@37.18~0.3", clima="dentro", cortes=[(37.15, C0)])
def disca():                                                                    # o dedo no contato VO, e o chamado voa da casa 12 pra casa 8
    ap = lambda t: sen(k01(t, 36.84, 37.06) * 3.14)
    def f(cr, t, d):
        if t < T(37.15) - 1e-3:
            braco_entra(cr, -120, 1960, 250, 1160, N["camisa"], N["pele"], 170, .5); S.celular(cr, 520, 800, 1.62, -.04, "VÓ", "ligando...", "#23283A", t); k = ap(t); braco_entra(cr, 1160, 2040, 660 - 16 * k, 1310 - 36 * k + 160 * (1 - ek(t, 36.56, 36.80)), N["camisa"], N["pele"], 170, .5, True); k > .4 and riscos(520, 1156, T(36.94), .2, 9, 110, 200, (1, 1, 1), 14)(cr, t, d)
        else:
            ceu_(cr, "#171B45", "#3C3F86", 1400); estrelas69(cr, 34, 90, 760); circ(cr, 860, 300, 76, hexc("#F6F1CF"), stroke=False); circ(cr, 828, 282, 68, hexc("#1C2150"), stroke=False); casa(cr, 20, 1400, 400, 480, "#C98AA0", "#6E3A5E", "#7A5AA8", luz="#FFE58A", num=8); casa(cr, 650, 1400, 400, 520, "#C9A03E", "#7A3E3C", "#2E6B6A", luz="#FFE58A", num=12); faixa(cr, 1400, "#4A4A86"); faixa(cr, 1520, "#33376E"); [rrect(cr, -60 + i * 330, 1720, 180, 20, 4, (1, 1, 1), stroke=False, alfa=.25) for i in range(4)]
            u = ek(t, 37.17, 37.46); q = lambda v: (850 - 630 * v, 800 - 330 * sen(v * 3.1416) - 0 * v)
            for i in range(int(26 * u)): v = i / 26; circ(cr, *q(v), 11, hexc("#FFE58A"), lw=5)
            x, y = q(u); [(cr.new_path(), cr.arc(x, y, 60 + j * 34, 2.4 + .3 * sen(t * 30), 3.9 + .3 * sen(t * 30)), cr.set_source_rgba(1, 1, 1, .9 - .25 * j), cr.set_line_width(12), cr.stroke()) for j in range(3)]; circ(cr, x, y, 50, hexc("#3FBF6B"), lw=11); cr.save(); cr.translate(x, y); cr.rotate(.8); rrect(cr, -9, -26, 18, 52, 8, (1, 1, 1), stroke=False); [rrect(cr, -19, k, 28, 18, 7, (1, 1, 1), stroke=False) for k in (-30, 12)]; cr.restore()
    return plano(cen(lambda cr, t, d: ceu_(cr, "#8FA8E8", "#C9D4F7"), "#4E5A8A", .8), [f], cam=C0, livre=True)


SALA_VO = cen(sala_vo69, "#4E5E50", .72)
def mesinha(cr, x, y): rrect(cr, x - 150, y - 26, 300, 36, 10, hexc("#A8683C"), lw=11); [rrect(cr, x + q, y + 8, 26, 330, 6, hexc("#8A5238"), lw=9) for q in (-120, 94)]


def vo_senta(x, y, s, pose, **k): return V(VO, x, y, s, pose, **dict(dict(agacha=74, anda=False, sem=6.0, idle=.4), **k))


@pl(37.51, "telefone:-30@37.52~0.3", "encaixe:-29@37.80", clima="dentro")
def vo_atende():                                                                # na casa da vo o telefone vermelho pula em cima do croche; ela larga a agulha e atende
    at_ = lambda t: t > T(37.78); v = vo_senta(400, 1640, 1.06, lambda t: P(be=44, ae=-84, frente=(True, True), bd=ouvido(VO, 1.06)[0] if at_(t) else 50 + 8 * sen(t * 30), ad=ouvido(VO, 1.06)[1] if at_(t) else -84, expr="feliz" if at_(t) else "surpreso", olhar=(.9, .2) if not at_(t) else (.2, 0)))
    def f(cr, t, d): poltrona(cr, 400, 1650, 1.08); v.desenhar(cr, t, d); croche(cr, 400, 1360, 300, 190, t, 4); a, b = mao(cr, -1); [linha(cr, [(a, b), (a + 90 + 8 * sen(t * 30 * (not at_(t))), b - 60)], w, z) for w, z in ((B.LINHA, 17), (hexc("#C9CED8"), 8))]; at_(t) and fone_vo(cr, *mao(cr, 1)); mesinha(cr, 860, 1350); telefone69(cr, 860, 1318, 1.05, at_(t), 0 if at_(t) else 1, t); not at_(t) and riscos(860, 1190, T(37.52), .3, 9, 190, 280, (1, 1, 1), 15)(cr, t, d)
    return plano(SALA_VO, [f], cam=(560, 1150, 1.05), livre=True)


@pl(38.02, clima="dentro")
def dividida():                                                                 # tela dividida: ele pergunta, ela escuta
    n = V(N, 490, 860 + 465 * 1.5, 1.5, lambda t: P(be=20, bd=ouvido(N, 1.5)[0], ad=ouvido(N, 1.5)[1], frente=(False, True), expr="medo", olhar=(.5, .1)), sem=2.0, anda=False, fala=1.0, mao_d=lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy), cr.scale(1.35, 1.35), tel_(cr, 0, 0), cr.restore()))
    v = V(VO, 500, 870 + 610 * 1.4, 1.4, lambda t: P(be=20, bd=ouvido(VO, 1.4)[0], ad=ouvido(VO, 1.4)[1], frente=(False, True), expr="feliz" if t < T(38.6) else "surpreso", olhar=(-.6, .1), cab=6 * sen(t * 5)), sem=6.0, anda=False, mao_d=lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy), cr.scale(1.2, 1.2), fone_vo(cr, 0, 0), cr.restore()))
    a = lambda cr, t, d: (cen(cozinha69, LN, .74)(cr, t, d), fininho(n, .65)(cr, t, d)); b = lambda cr, t, d: (SALA_VO(cr, t, d), fininho(v, .65)(cr, t, d))
    def ondas(cr, t, d): [(cr.new_path(), cr.arc(540, 760, 46 + 40 * j + 14 * ((t * 5) % 1), q - .5, q + .5), cr.set_source_rgba(1, 1, 1, .95 - .22 * j), cr.set_line_width(11), cr.stroke()) for j in range(3) for q in (0,)]
    return plano(divide(a, b, vertical=True), [ondas], cam=C0, livre=True)


def carrinho(cr, x, y, rot, vai=0.0):
    """carrinho de carga (de levar geladeira), com o pe em (x, y)."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); [linha(cr, [(q, 6), (q - 6, -640)], B.LINHA, 34) for q in (-118, -84)]; [linha(cr, [(q, 6), (q - 6, -640)], hexc("#E2553F"), 18) for q in (-118, -84)]; linha(cr, [(-124, -640), (-220, -676)], B.LINHA, 34); linha(cr, [(-124, -640), (-220, -676)], hexc("#3A3648"), 20); [rrect(cr, -128, k, 60, 20, 5, hexc("#E2553F"), lw=8) for k in (-480, -300, -120)]; rrect(cr, -110, 0, 260, 24, 6, hexc("#C9CED8"), lw=9); cr.restore(); circ(cr, x - 96, y + 30, 58, hexc("#3A3648"), lw=11); circ(cr, x - 96, y + 30, 24, hexc("#C9CED8"), lw=7); linha(cr, [(x - 96, y + 30), (x - 96 + 40 * math.cos(vai), y + 30 + 40 * sen(vai))], (1, 1, 1), 7)


@pl(38.85, "saco_arrasta:-30@38.9~0.8", clima="dentro", cortes=[(39.47, (700, 1190, 1.5))])
def carrega_():                                                                 # carregar ele entendeu errado: o pai leva a mae no carrinho de geladeira
    dx = lambda t: 120 * (t - T(38.85)); z = lambda t: .028 * sen(t * 23); r = -.13
    def f(cr, t, d):
        x = 500 + dx(t); y = 1640; carrinho(cr, x, y, r + z(t), dx(t) / 58); m = V(com_bat(MAE, 0), 0, 0, 1.0, P(be=4, bd=4, ae=0, ad=0, expr="sono", cab=-6), sem=1.0, anda=False, idle=.05, sombra=False); cr.save(); cr.translate(x + 10, y); cr.rotate(r + z(t)); m.desenhar(cr, t, d); [rrect(cr, -122, k, 244, 30, 8, hexc("#F2C230"), lw=8) for k in (-330,)]; cr.restore()
        p.desenhar(cr, t, d); n.desenhar(cr, t, d); gotas(150 + dx(t), 1010, T(39.0), 6, 300, .5, "#7CC4F2", 15)(cr, t, d)
    p = V(PAI, lambda t, d: 112 + dx(t), 1710, 1.0, lambda t: P(be=66, bd=66, ae=-10, ad=-10, frente=(True, True), expr="bravo", olhar=(.8, 0), inclina=6, agacha=16), vira=1, sem=3.0, cad=2.0)
    n = V(N, 870, 1720, 1.12, lambda t: P(be=24, bd=ouvido(N, 1.12)[0], ad=ouvido(N, 1.12)[1], frente=(False, True), expr="medo", olhar=(-.9, -.1) if t < T(39.3) else (.1, .1)), sem=2.0, anda=False, fala=1.0, mao_d=tel_)
    return plano(COZ, [f], cam=(540, 1130, 1.0), livre=True)


# ==================================================================== 11. Ela ficou quieta. E falou: "Nao sei, meu filho. Nunca ninguem perguntou"
@pl(39.911, "relogio_tique:-31@40.0~0.6", clima="dentro", cortes=[(40.58, C0), (41.07, (540, 840, 1.28))])
def quieta_():                                                                  # a agulha para, o novelo rola pro chao; so o relogio anda
    v = vo_senta(400, 1640, 1.06, lambda t: P(be=44, ae=-84, frente=(True, True), bd=ouvido(VO, 1.06)[0], ad=ouvido(VO, 1.06)[1], expr="surpreso" if t < T(40.3) else "triste", olhar=(.2, 0) if t < T(40.2) else (.5, .8)))
    g = V(VO, 520, 880 + 610 * 2.1, 2.1, lambda t: P(be=20, bd=ouvido(VO, 2.1)[0], ad=ouvido(VO, 2.1)[1], frente=(False, True), expr="triste" if t < T(41.3) else "neutro", olhar=(-.5 * sen(t * 2), .7) if t < T(41.07) else (.1, .15), cab=4 * sen(t * 3)), sem=6.0, anda=False, idle=.4, fala=lambda t, d: 1.0 if t > T(41.44) else 0, mao_d=lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy), cr.scale(1.45, 1.45), fone_vo(cr, 0, 0), cr.restore()))
    def pend(cr, x, y, t): rrect(cr, x - 74, y - 110, 148, 330, 14, hexc("#8A5238"), lw=10); circ(cr, x, y, 58, hexc("#FFF6E4"), lw=9); linha(cr, [(x, y), (x, y - 40)], B.LINHA, 8); linha(cr, [(x, y), (x + 26, y + 12)], B.LINHA, 8); a = .42 * sen(t * 6.283); linha(cr, [(x, y + 76), (x + 96 * sen(a), y + 76 + 96 * math.cos(a))], hexc("#F2C230"), 10); circ(cr, x + 104 * sen(a), y + 76 + 104 * math.cos(a), 24, hexc("#F2C230"), lw=8)
    def f(cr, t, d):
        if t < T(40.58) - 1e-3:
            u = max(0, t - T(40.06)); poltrona(cr, 400, 1650, 1.08); v.desenhar(cr, t, d); croche(cr, 400, 1360, 300, 190, t, 4); a, b = mao(cr, -1); [linha(cr, [(a, b), (a + 90, b - 60)], w, z) for w, z in ((B.LINHA, 17), (hexc("#C9CED8"), 8))]; fone_vo(cr, *mao(cr, 1)); mesinha(cr, 860, 1350); telefone69(cr, 860, 1318, 1.05, True, 0, t)
            y = min(1690, 1340 + 2600 * u * u); x = 540 + 60 * min(u, .37) / .37 + max(0, u - .37) * 700; cabo69(cr, [(500, 1400), (530, 1500), (560, 1660), (x, y + 40)], "#E8857A", 9); novelo(cr, x, y - 10, 62, u * 9)
        else: fininho(g, .5)(cr, t, d)
        t >= T(40.58) - 1e-3 and pend(cr, 170, 420, t)
    return plano(SALA_VO, [f], cam=(560, 1150, 1.05), livre=True)


@pl(42.05, clima="dentro")
def ouve_():                                                                    # do outro lado ele escuta, parado
    n = V(N, 500, 900 + 465 * 2.0, 2.0, lambda t: P(be=20, bd=ouvido(N, 2.0)[0], ad=ouvido(N, 2.0)[1], frente=(False, True), expr="triste", olhar=(.2, -.2), cab=5 * sen(t * 4)), sem=3.3, anda=False, mao_d=lambda cr, hx, hy: (cr.save(), cr.translate(hx, hy), cr.scale(1.6, 1.6), tel_(cr, 0, 0), cr.restore()))
    def ondas(cr, t, d): [(cr.new_path(), cr.arc(830, 860, 60 + 60 * ((t * 1.6 + j / 3) % 1) * 3, -.6, .6), cr.set_source_rgba(1, 1, 1, .95 * (1 - (t * 1.6 + j / 3) % 1)), cr.set_line_width(14), cr.stroke()) for j in range(3)]
    return plano(COZ, [NOITE(.34, [(540, 900, 640, .8)]), fininho(n, .55), ondas], cam=C0, livre=True)


@pl(42.70, "vassoura:-31@42.76~0.3", "asas_passaro:-33@43.0~0.35", clima="dentro")
def franja_vo():                                                                # ela levanta os cachinhos brancos: a bateria mais velha da rua, com teia e tudo
    u = lambda t: ek(t, 42.78, 42.96); g = V(dict(VO, testa=lambda cr, t: bateria(cr, 0, 6, .90, 2, t, teia=True)), 540, 900 + 610 * 2.4, 2.4, lambda t: P(be=20, bd=20, expr="triste", olhar=(0, -.7 * u(t)), cab=3 * sen(t * 4)), sem=6.0, anda=False, idle=.2, fala=lambda t, d: 1.0)
    def f(cr, t, d):
        fininho(g, .45)(cr, t, d); x, y = g.cabeca(t, d)[:2]; k = u(t); c = VO["cabelo"]; dy = -176 * k
        B._bolhas(cr, [(x + (i - 3) * 66, y - 176 + dy + 16 * abs(i - 3) + 6 * sen(i * 2), 58) for i in range(7)] + [(x + (i - 2.5) * 74, y - 226 + dy * .8, 62) for i in range(6)], c); [(cr.new_path(), cr.arc(x + (i - 3) * 66, y - 176 + dy + 16 * abs(i - 3), 30, .4, 4.2), cr.set_source_rgb(*esc(c, .16)), cr.set_line_width(8), cr.stroke()) for i in range(7)]
        braco_entra(cr, 1300, 1560, x + 226 + 20 * k, y - 60 - 200 * k, VO["camisa"], VO["pele"], 190, .5, True); [circ(cr, x - 200 + (i * 67) % 400, y - 170 + ((t - T(42.9)) * (150 + 40 * (i % 3)) + i * 37) % 420, 7 + i % 4, hexc("#D9CFC0"), stroke=False, alfa=.85) for i in range(16) if t > T(42.92)]
        k = pop_(t, 43.06); k > .02 and (cr.save(), cr.translate(250, 560), cr.scale(k, k), cr.rotate(-.08), texto(cr, "2%", 0, 60, 200, hexc("#EE4B3E"), contorno=(1, 1, 1), lw=34), cr.restore())
        if t > T(42.94): q = t - T(42.94); borboleta(x - 60 - 420 * q, y - 200 - 460 * q + 40 * sen(t * 14), "#B9A98E", 1.3)(cr, t, d)
    return plano(SALA_VO, [f], cam=C0, livre=True)


_vj = lambda cab, tp, cam, ro=None: dict(VO, cabelo=hexc(cab), tipo=tp, camisa=hexc(cam))
@pl(43.46, "camera:-29@43.48~0.25", "camera:-29@43.70~0.25", "camera:-29@43.92~0.25", clima="dentro")
def epocas_():                                                                  # tres retratos na parede: 1968, 1985, 2004; a bateria caindo e ninguem viu
    q = (("1968", 80, _vj("#4A2E22", "longo", "#F2879B"), "feliz", 43.46), ("1985", 35, _vj("#6B4630", "coque", "#F2C230"), "serio", 43.68), ("2004", 9, _vj("#B9B2B8", "coque", "#6BC2B4"), "cansado", 43.90))
    def f(cr, t, d):
        for i, (ano, p, L, ex, a) in enumerate(q):
            k = pop_(t + .10, a) if i else 1
            if k <= .02: continue
            x, y = (270, 810, 540)[i], (470, 470, 1036)[i]; cr.save(); cr.translate(x, y); cr.rotate((-.04, .035, -.02)[i]); cr.scale(k, k); rrect(cr, -236, -250, 472, 500, 18, hexc("#8A5238"), lw=13); rrect(cr, -204, -218, 408, 436, 8, hexc(("#F2D9A8", "#CFE0F0", "#D9CFE8")[i]), lw=9); cr.save(); cr.rectangle(-200, -214, 400, 428); cr.clip(); V(com_bat(L, p), 0, 690, 1.18, P(be=14, bd=14, expr=ex, olhar=(0, 0)), sem=6.0 + i, anda=False, idle=.2, sombra=False).desenhar(cr, t, d); cr.restore(); rrect(cr, -96, 190, 192, 84, 12, hexc("#F7C948"), lw=9); texto(cr, ano, 0, 256, 68, B.LINHA); rrect(cr, 50, -246, 180, 92, 20, (1, 1, 1), lw=9); texto(cr, f"{p}%", 140, -174, 68, hexc({80: "#2E9B4A", 35: "#D99A10"}.get(p, "#EE4B3E"))); cr.restore()
    def comoda_(cr, t, d):
        papel(cr, "#9CC7A8", "#8DBB9B", "flor", 2300); rrect(cr, -60, 1540, 1200, 60, 14, hexc("#B5703F"), lw=12); rrect(cr, -20, 1598, 1120, 700, 8, hexc("#9A5F3C"), lw=12); [(rrect(cr, 30 + i * 520, 1640, 480, 200, 12, hexc("#B5703F"), lw=9), circ(cr, 270 + i * 520, 1740, 22, hexc("#F2C230"), lw=8)) for i in range(2)]; [circ(cr, 40 + i * 50, 1560, 27, (1, 1, 1), lw=6) for i in range(21)]
        for x, c in ((150, "#E2553F"), (930, "#F2C230")): [(linha(cr, [(x, 1420), (x + dx, 1280 + 16 * sen(t * 3 + dx) - abs(dx) * .1)], hexc("#4E8A5A"), 11), circ(cr, x + dx, 1270 + 16 * sen(t * 3 + dx) - abs(dx) * .1, 36, hexc(c), lw=8), circ(cr, x + dx, 1270 + 16 * sen(t * 3 + dx) - abs(dx) * .1, 13, (1, 1, .8), stroke=False)) for dx in (-70, 0, 70)]; poly(cr, [(x - 60, 1390), (x + 60, 1390), (x + 44, 1545), (x - 44, 1545)], hexc("#4FA3E3"), lw=11)
    return plano(cen(comoda_, "#4E5E50", .74), [f, pisca([(420, 300), (960, 320), (700, 800)], T(43.48), .3, 60)], cam=C0, livre=True)


# ==================================================================== 12. Entao a gente mudou. O meu pai lavou a louca. E nao avisou ninguem que lavou
def luva(cr, hx, hy, r=33, cor="#F7D038"): circ(cr, hx, hy, r, hexc(cor), lw=8)


@pl(44.316, "impacto:-28@44.56", clima="dentro", cortes=[(44.79, None)])
def time_():                                                                    # tres maos empilhadas; depois os tres prontos pro servico
    b = lambda a: ek(t_[0], a, a + .10); t_ = [0]
    p = V(PAI, 250, 1740, 1.14, lambda t: P(be=150, bd=122 - 30 * ek(t, 45.05, 45.12), ae=-40, ad=60, expr="bravo", olhar=(.4, 0), agacha=20 * sen(k01(t, 44.80, 44.98) * 3.14)), sem=1.0, anda=False, mao_e=lambda cr, a, c: luva(cr, a, c), mao_d=lambda cr, a, c: luva(cr, a, c))
    n = V(N, 560, 1780, 1.10, lambda t: P(be=66, ae=-76, bd=66, ad=-76, frente=(True, True), expr="bravo", olhar=(0, 0), agacha=20 * sen(k01(t, 44.80, 44.98) * 3.14)), sem=2.0, anda=False); l = V(LARA, 860, 1780, 1.10, lambda t: P(be=46, ae=-112, bd=150, ad=-10, expr="bravo", olhar=(-.3, 0), agacha=20 * sen(k01(t, 44.80, 44.98) * 3.14)), sem=3.0, anda=False, mao_d=lambda cr, a, c: lanterna(cr, a, c, -1.0))
    def f(cr, t, d):
        t_[0] = t
        if t < T(44.79) - 1e-3:
            raios("#F7D27A", "#F9DE9C", 540, 830)(cr, t, d)
            for L, x0, y0, x1, y1, a, r in ((PAI, -500, 1150, 520, 960, 44.22, -1.40), (LARA, 1500, 1050, 580, 870, 44.31, 1.40), (N, 620, 2100, 545, 790, 44.44, 3.10)): u = ek(t, a, a + .10); u > 0 and maozona(cr, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, (1.12 if L is PAI else .92) * (1 + .05 * sen(k01(t, 44.56, 44.70) * 3.14)), r, L["pele"], L["camisa"], vira=-1 if L is LARA else 1, braco=1700)
            riscos(540, 860, T(44.55), .2, 14, 300, 520, (1, 1, 1), 22)(cr, t, d)
        else:
            cozinha69(cr, t, d); raios_(44.8, x=540, y=1000, dur=2)(cr, t, d); [q.desenhar(cr, t, d) for q in (p, l, n)]; a, c = [(mao(cr, -1)[0] + mao(cr, 1)[0]) / 2, (mao(cr, -1)[1] + mao(cr, 1)[1]) / 2]; almofada(cr, a, c - 6, .92); [circ(cr, *q, 28, N["pele"], lw=8) for q in (mao(cr, -1), mao(cr, 1))]
    return plano(cen(f, LN, .76), [], cam=(550, 1130, 1.04), livre=True)


def almofada(cr, x, y, s=1.0, cor="#F2879B", am=0.0): cr.save(); cr.translate(x, y); cr.scale(s * (1 + .25 * am), s * (1 - .5 * am)); cr.new_path(); cr.move_to(-120, -76); cr.curve_to(-60, -96, 60, -96, 120, -76); cr.curve_to(138, -30, 138, 30, 120, 76); cr.curve_to(60, 96, -60, 96, -120, 76); cr.curve_to(-138, 30, -138, -30, -120, -76); cr.close_path(); B.fill_stroke(cr, hexc(cor), lw=10); [circ(cr, a, b, 9, (1, 1, 1), stroke=False) for a, b in ((-70, -36), (0, -46), (70, -36), (-36, 6), (36, 6), (-70, 42), (0, 48), (70, 42))]; cr.restore()


def lanterna(cr, x, y, rot, s=1.0, luz=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if luz: g = cairo.LinearGradient(70, 0, 70 + luz, 0); g.add_color_stop_rgba(0, 1, .95, .65, .62); g.add_color_stop_rgba(1, 1, .95, .65, .22); cr.new_path(); cr.move_to(70, -26); cr.line_to(70 + luz, -luz * .28); cr.line_to(70 + luz, luz * .28); cr.line_to(70, 26); cr.close_path(); cr.set_source(g); cr.fill()
    rrect(cr, -80, -20, 120, 40, 10, hexc("#E2553F"), lw=9); poly(cr, [(34, -22), (72, -36), (72, 36), (34, 22)], hexc("#C9CED8"), lw=9); rrect(cr, -30, -10, 30, 14, 6, hexc("#F2C230"), lw=5); cr.restore()


@pl(45.44, "chuveiro:-32@45.46~1.1", "dedo_vidro:-31@46.10~0.25", "brilho:-30@46.38~0.3", clima="dentro", cortes=[(45.93, C0)])
def lava_():                                                                    # luva amarela, espuma pra todo lado: a torre vai baixando
    p = V(PAI, 730, 1660, 1.10, lambda t: (lambda a, b: P(bd=a[0], ad=a[1], be=b[0], ae=b[1], frente=(True, True), expr="feliz", olhar=(.7, .6), cab=5 * sen(t * 14)))(alcance(PAI, 1.10, -236, -440, 1, -1), alcance(PAI, 1.10, -120 + 44 * sen(t * 34), -430 + 34 * math.cos(t * 34), -1, -1)), vira=-1, sem=1.0, anda=False, mao_e=lambda cr, a, c: luva(cr, a, c), mao_d=lambda cr, a, c: luva(cr, a, c))
    bolhas = lambda cr, t, x, y, n, f=1.0: [circ(cr, x + (sen(i * 37.1) * 43.7 % 1 - .5) * 620 * f + 30 * sen(t * 4 + i), y - 760 * f * ((t * .9 + i * .137) % 1), 14 + 24 * (sen(i * 5.7) * 17.3 % 1), hexc("#DDF1FB"), lw=6) for i in range(n)]
    def f(cr, t, d):
        if t < T(45.93) - 1e-3: pia_alta(lambda t: 14 - 10 * k01(t, 45.46, 45.93), agua=1)(cr, t, d); B._bolhas(cr, [(520 + i * 62, 1262 - 26 * abs(sen(i * 1.9 + t * 6)), 52) for i in range(7)], (1, 1, 1)); pilha_louca(cr, 960, 1292, 1 + 9 * k01(t, 45.46, 45.93), .9, t, .3, True); p.desenhar(cr, t, d); a, c = mao(cr, 1); circ(cr, a + 30, c - 10, 96, (1, 1, 1), lw=11); circ(cr, a + 30, c - 10, 60, hexc("#F1ECFB"), lw=6); luva(cr, a, c); a, c = mao(cr, -1); rrect(cr, a - 44, c - 30, 88, 56, 16, hexc("#F2C230"), lw=8); luva(cr, a, c + 8); bolhas(cr, t, 560, 1200, 18)
        else:
            ceu_(cr, "#8CCBEF", "#BFE6F7"); [ellipse(cr, 540 + 300 * sen(i * 2.1), 960 + 700 * sen(i * 1.3 + 1), 240, 90, (1, 1, 1), stroke=False, alfa=.35) for i in range(6)]; B._bolhas(cr, [(-40 + i * 110, 1640 + 40 * sen(i * 1.7 + t * 5), 130) for i in range(12)], (1, 1, 1)); lim = k01(t, 45.95, 46.36); q = t * 26; X_, Y_ = 540 + 170 * math.cos(q) * (1 - (t > T(46.38))) + 700 * ek(t, 46.38, 46.5), 830 + 130 * sen(q) * (1 - (t > T(46.38)))
            circ(cr, 540, 830, 400, (1, 1, 1), lw=16); circ(cr, 540, 830, 272, hexc("#F1ECFB"), lw=8); [ellipse(cr, 540 + 170 * math.cos(i * 1.4), 830 + 150 * sen(i * 1.4), (92 - 8 * i) * (1 - lim) + .1, (54 - 4 * i) * (1 - lim) + .1, hexc(("#A8683C", "#D9803A")[i % 2]), stroke=False) for i in range(5) if lim < .98]
            braco_entra(cr, -120, 1500, 190, 1010, PAI["camisa"], hexc("#F7D038"), 190, .4); rrect(cr, X_ - 130, Y_ - 80, 260, 160, 40, hexc("#F2C230"), lw=13); rrect(cr, X_ - 130, Y_ + 30, 260, 56, 26, hexc("#4FAE5A"), lw=11); braco_entra(cr, 1240, 1700, X_ + 30, Y_ + 10, PAI["camisa"], hexc("#F7D038"), 190, .4); bolhas(cr, t, 540, 1500, 14, 1.5); t > T(46.38) and pisca([(400, 640), (700, 720), (560, 980)], T(46.38), .3, 96)(cr, t, d)
    return plano(cen(f, LN, .74), [], cam=C0, livre=True)


@pl(46.68, "ov_sopro:-31@46.72~0.2", "pop:-26@47.18", clima="dentro")
def quase_conta():                                                              # ia contar pra todo mundo, mas tapa a propria boca
    tp = lambda t: t > T(47.02); p = V(PAI, 330, 1760, 1.34, lambda t: (lambda a, b: P(bd=a[0], ad=a[1], be=b[0], ae=b[1], frente=(True, True), expr="medo", olhar=(.9 * sen((t - T(47.02)) * 9), .1), agacha=16 * math.exp(-(t - T(47.02)) * 8)))(alcance(PAI, 1.34, 40, -536 * 1.34, 1, 1), alcance(PAI, 1.34, 0, -530 * 1.34, -1, 1)) if tp(t) else P(be=46, ae=-112, bd=130, ad=20, dedo=(False, True), expr="riso", olhar=(.5, -.2), peito=1.2 * ek(t, 46.68, 46.9), curva=-6), vira=1, sem=1.0, anda=False, mao_e=lambda cr, a, c: luva(cr, a, c, 40), mao_d=lambda cr, a, c: luva(cr, a, c, 42))
    limpo = cen(pia_alta(5, limpa=True), LN, .72)
    def f(cr, t, d):
        k = pop_(t, 46.74) if t < T(47.18) else 0; k > .02 and balao(cr, 740, 520, 280 * (1 + .03 * sen(t * 20)), 190, "FUI EU|QUE LA...", (430, 820), k, 104); p.desenhar(cr, t, d); t > T(47.18) and (estouro(740, 520, T(47.18), .4, 260)(cr, t, d))
    return plano(lambda cr, t, d: (cr.save(), cr.translate(560, 0), limpo(cr, t, d), cr.restore(), cr.save(), cr.rectangle(-400, -400, 650, 2800), cr.clip(), cr.translate(-900, 0), cr.restore()) if False else limpo(cr, t, d), [pisca([(250, 1000), (480, 1080), (380, 860)], T(46.7), .5, 50), f], cam=C0, livre=True)


@pl(47.72, "brilho:-32@47.78~0.3", clima="dentro")
def pe_ante_pe():                                                               # sai na ponta do pe, deixando a pia brilhando e a mae dormindo
    st = lambda t: abs(sen((t - T(47.72)) * 13)); p = V(PAI, lambda t, d: 610 + 330 * (t - T(47.72)), 1690, 1.02, lambda t: P(bd=100, ad=-150, frente=(False, True), dedo=(False, True), be=60, ae=60, expr="feliz", olhar=(-.5, .3), curva=9, cab=5), vira=1, sem=1.0, corre=.2, cad=2.0, pulo=lambda t, d: 34 * st(t), mao_e=lambda cr, a, c: luva(cr, a, c), mao_d=lambda cr, a, c: luva(cr, a, c))
    m = V(com_bat(MAE, 3), 250, 1700, 1.0, P(be=10, bd=10, expr="sono", cab=13, curva=8), agacha=152, sem=1.0, anda=False, idle=.2)
    def zz(cr, t, d): [(lambda u: texto(cr, "Z", 330 + 90 * u + 16 * sen(u * 7), 1180 - 280 * u, 50 + 50 * u, (1, 1, 1), contorno=B.LINHA, lw=12))((t * .9 + i / 3) % 1) for i in range(3)]
    def limpos(cr, t, d): pilha_louca(cr, 150, 1092, 5, .7, t, .3, True)
    return plano(COZ, [limpos, m, zz, p, pisca([(110, 1000), (240, 900), (190, 1060)], T(47.74), .4, 44)], cam=(540, 1130, 1.0), livre=True)


# ==================================================================== 13. A Lara achou a meia sozinha. E eu sentei do lado dela e falei: "Mae, como foi o seu dia?"
@pl(48.399, "ov_liga:-30@48.44", "plic:-28@49.02", clima="dentro")
def sob_cama_():                                                                # de cabeca pra baixo, com a lanterna, ela acha a meia no meio da poeira
    k = lambda t: ek(t, 48.62, 49.02); mx, my = 800, 1590; al = lambda t: (190 + (mx - 190) * k(t) + 40 * sen(t * 6) * (1 - k(t)), 1600 - 10 * k(t)); pg = lambda t: ek(t, 49.20, 49.34); vv = lambda t: ek(t, 49.40, 49.55)
    l = V(LARA, 540, 1530, 1.42, lambda t: P(be=20, bd=20, inclina=(-13 + 20 * k(t)), expr="pensativo" if t < T(49.02) else "riso", olhar=(-.8 + 1.6 * k(t), .8), cab=(-8 + 16 * k(t))), agacha=88, sem=2.4, anda=False, sombra=False, idle=.2)
    def f(cr, t, d):
        x, y = al(t); ang = math.atan2(y - 1190, x - 300); lanterna(cr, 300, 1190, ang, 1.25, math.hypot(x - 300, y - 1190)); q = vv(t); q <= 0 and S.meia(cr, mx, my, 1.2, "#E2553F", "#FFFFFF", .95)
        cr.save(); cr.new_path(); cr.rectangle(62, 492, 956, 776); cr.clip(); l.desenhar(cr, t, d); cr.restore()
        B._tubo(cr, [(360, 1262), (300, 1200)], 66, LARA["pele"]); lanterna(cr, 300, 1190, ang, 1.25); circ(cr, 300, 1194, 40, LARA["pele"], lw=9)
        hx, hy = 720 + (mx - 730) * pg(t) * (1 - q), 1230 + (my - 1270) * pg(t) * (1 - q) - 130 * q; B._tubo(cr, [(690, 1266), (hx, hy)], 66, LARA["pele"]); q > 0 and S.meia(cr, hx + 10, hy - 70, .1, "#E2553F", "#FFFFFF", .95); circ(cr, hx, hy, 40, LARA["pele"], lw=9)
        [ellipse(cr, 120 + (i * 263) % 900 + 14 * sen(t * 5 + i), 1500 + (i * 71) % 260, 34, 20, hexc("#B9AFC4"), stroke=False, alfa=.9) for i in range(5)]
    return plano(cen(sob_cama, "#3A2E4E", .74), [escuro(.30, lambda t: [(al(t)[0], al(t)[1], 330, .95), (540, 860, 420, .9)]), f, lambda cr, t, d: t > T(49.02) and riscos(mx, my, T(49.02), .25, 10, 130, 220, (1, 1, 1), 14)(cr, t, d)], cam=C0, livre=True)


@pl(49.57, "coro_anjo:-31@49.6~0.45")
def trofeu():                                                                   # a meia levantada que nem taca
    l = V(LARA, 440, lambda t, d: 1700 + 300 * (1 - ek(t, 49.55, 49.68)), 1.42, lambda t: P(be=46, ae=-112, bd=142, ad=22, expr="riso", olhar=(.6, -.6), inclina=-5), sem=2.0, anda=False, pulo=lambda t, d: 40 * abs(sen(t * 12)))
    def f(cr, t, d): l.desenhar(cr, t, d); a, b = mao(cr, 1); S.meia(cr, a - 4, b - 150, .08 * sen(t * 14), "#E2553F", "#FFFFFF", 1.7); circ(cr, a, b, 40, LARA["pele"], lw=9)
    return plano(cen(raios("#F7A9BC", "#F9BCCB", 540, 620), "#8A4A6E", .7), [papelada(620, 760, T(49.58), 26, 1300, tam=32, dur=1.2), f, pisca([(560, 640), (960, 700), (760, 420)], T(49.6), .3, 80)], cam=C0, livre=True)


CHAO = cen(chao_cozinha, LN, .74)
def mae_chao(x, y, s, p, pose, **k): return V(com_bat(MAE, p), x, y, s, pose, **dict(dict(agacha=152, anda=False, sem=1.0, idle=.25), **k))


@pl(50.07, "chinelo:-31@50.12~0.2", "sopro_velas:-31@50.72~0.25", clima="dentro")
def senta_():                                                                   # ele larga a almofada, senta do lado dela e encosta a cabeca
    q = lambda t: ek(t, 50.52, 50.72); en = lambda t: ek(t, 51.0, 51.2); m = mae_chao(730, 1610, 1.22, 5, lambda t: P(be=14, bd=14, expr="sono", cab=11 + 2 * sen(t * 2.4), curva=7))
    n = V(N, ate(-160, 330, 50.07, 50.48), lambda t, d: 1640 - 54 * q(t), 1.22, lambda t: P(be=44 - 24 * q(t), ae=-70 + 60 * q(t), bd=44 - 24 * q(t), ad=-70 + 60 * q(t), frente=(True, True), expr="triste" if t > T(50.8) else "neutro", olhar=(.8, -.3), cab=-10 * en(t), inclina=5 * en(t), agacha=138 * q(t)), vira=1, sem=2.0)
    def f(cr, t, d):
        m.desenhar(cr, t, d); u = q(t); x = n.pos(t, d)[0]; almofada(cr, x + 10, 1340 + 280 * ek(t, 50.40, 50.54), 1.1, am=.6 * u) if t > T(50.40) else None; n.desenhar(cr, t, d); t <= T(50.40) and (almofada(cr, x + 24, 1370, .92), [circ(cr, *z, 30, N["pele"], lw=8) for z in (mao(cr, -1), mao(cr, 1))])
    return plano(CHAO, [f, poeira_pe(330, 1650, T(50.70), 6, 1.2)], cam=(540, 1130, 1.0), livre=True)


@pl(51.44, clima="dentro", cortes=[(52.53, C0)])
def pergunta():                                                                 # ele pergunta, e o olho dela abre
    ab = lambda t: ek(t, 52.76, 52.94); nv = lambda t: 5 if t < T(53.0) else 8; m = mae_chao(730, 1610, 1.22, 5, lambda t: P(be=14, bd=14, expr="sono", cab=11, curva=7)); n = V(N, 330, 1586, 1.22, lambda t: P(be=20, bd=60, ae=-10, ad=-70, frente=(False, True), expr="neutro", olhar=(.9, -.6), cab=-6, agacha=138), vira=1, sem=4.1, anda=False, fala=lambda t, d: 1.0 if t > T(51.88) else 0)
    mc = V(com_bat(MAE, nv), 600, 860 + 458 * 2.3, 2.3, lambda t: P(agacha=152, expr="sono" if t < T(52.80) else "cansado" if t < T(53.0) else "surpreso", olhar=(-.8, .4), cab=10 - 14 * ab(t), curva=5 - 6 * ab(t)), sem=1.0, anda=False, idle=.25, sombra=False); nc = V(N, 110, 2030, 1.9, lambda t: P(be=10, bd=10, expr="neutro", olhar=(.9, -.8), cab=-6), vira=1, sem=2.0, anda=False, sombra=False, fala=1.0)
    def f(cr, t, d):
        if t < T(52.53) - 1e-3: m.desenhar(cr, t, d); almofada(cr, 340, 1620, 1.1, am=.6); n.desenhar(cr, t, d)
        else: fininho(mc, .5)(cr, t, d); fininho(nc, .55)(cr, t, d)
    return plano(CHAO, [f, lambda cr, t, d: t > T(53.0) and riscos(600, 640, T(53.0), .2, 9, 220, 330, (1, 1, 1), 14)(cr, t, d)], cam=(500, 1180, 1.42), livre=True)


# ==================================================================== 14. Ela ia dizer "tudo bem". Parou. E contou. Por uma hora e meia
def plaquinha(cr, x, y, rot=0.0, s=1.0, a=True, b=True):
    """a plaquinha TUDO BEM, gasta de tanto usar."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); rrect(cr, -330, -170, 660, 340, 26, hexc("#FFF6DC"), lw=14); [ellipse(cr, q, w, 60, 22, hexc("#EADBB6"), stroke=False) for q, w in ((-230, 110), (240, -110), (180, 120))]; a and texto(cr, "TUDO", -150, 20, 124, B.LINHA); b and texto(cr, "BEM", 178, 20, 124, B.LINHA)
    cr.new_path(); cr.arc(0, 20, 110, .55, 2.59); cr.set_source_rgb(*hexc("#E2553F")); cr.set_line_width(17); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); [(cr.save(), cr.translate(q, w), cr.rotate(r), rrect(cr, -56, -20, 112, 40, 4, hexc("#F2D37A"), lw=6), cr.restore()) for q, w, r in ((-320, -160, -.7), (322, 160, -.7))]; cr.restore()


@pl(53.532, "saco_arrasta:-32@54.10~0.2", "carimbo:-28@54.54", "carimbo:-28@54.96", "encaixe:-27@55.52", clima="dentro", cortes=[(55.21, (620, 830, 1.26))])
def tudo_bem():                                                                 # a plaquinha de sempre sobe sozinha; ela olha pro filho e larga
    up = lambda t: ek(t, 54.08, 54.26); cai = lambda t: max(0, t - T(55.34)); nv = 8
    m = V(com_bat(MAE, nv), 645, 860 + 458 * 2.0, 2.0, lambda t: (lambda q: P(agacha=152, be=q[0], ae=q[1], bd=q[0], ad=q[1], frente=(True, True), expr="surpreso" if t < T(53.95) else "sorri_cansado" if t < T(55.21) else "triste", olhar=(-.8, .5) if t < T(53.9) or t > T(55.21) else (0, 0), cab=-4))((24 + 34 * up(t) * (cai(t) <= 0), -30 - 60 * up(t) * (cai(t) <= 0))), sem=1.0, anda=False, idle=.25, sombra=False)
    n = V(N, 45, 2030, 1.9, lambda t: P(be=10, bd=10, expr="neutro", olhar=(.9, -.8), cab=-6), vira=1, sem=2.0, anda=False, sombra=False)
    def f(cr, t, d):
        fininho(m, .55)(cr, t, d); c = cai(t)
        if up(t) > 0: y = 1120 + 700 * (1 - up(t)) + 5200 * c * c; plaquinha(cr, 665 + 60 * c, y, .03 * sen(t * 9) + 1.5 * c, .96 * (bate_(t, 54.52, .10, 16) if t < T(54.95) else bate_(t, 54.95, .10, 16)), t > T(54.50), t > T(54.93)); c <= 0 and [circ(cr, 665 + l * 336, y + 74, 56, MAE["pele"], lw=9) for l in (-1, 1)]
        fininho(n, .6)(cr, t, d)
    return plano(CHAO, [f], cam=C0, livre=True)


@pl(55.70, "pagina:-31@55.74~0.2", "pop:-30@55.86", "pop:-30@55.98", "pop:-30@56.10", "pop:-30@56.22", "pop:-30@56.34", clima="dentro")
def contou_():                                                                  # e o dia inteiro sai de uma vez pela boca
    m = mae_chao(730, 1610, 1.22, 14, lambda t: P(be=70 + 34 * sen(t * 11), ae=-40, bd=70 + 34 * sen(t * 11 + 2), ad=-40, frente=(True, True), expr="feliz", olhar=(-.6, -.2), curva=5 * sen(t * 7)), idle=.6)
    n = V(N, 330, 1586, 1.22, lambda t: P(be=20, bd=20, expr="surpreso", olhar=(.5, -.9), cab=-8, agacha=138), vira=1, sem=4.1, anda=False)
    def f(cr, t, d):
        m.desenhar(cr, t, d); almofada(cr, 340, 1620, 1.1, am=.6); n.desenhar(cr, t, d); k = pop_(t, 55.72); q = 1 + .012 * int((t - T(55.7)) / .06)
        balao(cr, 520, 530, 480 * min(1.02, q * .98), 352, "", (556, 1040), k)
        for i in range(12):
            z = pop_(t, 55.80 + .055 * i)
            if z > .02: cr.save(); cr.translate(*((340 + i * 180, 340) if i < 3 else (172 + (i - 3) * 174, 520) if i < 8 else (262 + (i - 8) * 172, 704))); cr.rotate(.10 * sen(t * 8 + i)); cr.scale(z * .86, z * .86); fig_dia(cr, i, t); cr.restore()
    return plano(CHAO, [f], cam=(540, 1100, 1.0), livre=True)


@pl(56.40, "relogio_tique:-29@56.42~1.4", "plic:-31@56.96", "plic:-31@57.45", clima="dentro", cortes=[(56.96, None), (57.45, None)])
def hora_meia():                                                                # uma hora e meia no relogio: a familia inteira vai chegando pra ouvir
    e = lambda t: 0 if t < T(56.96) - 1e-3 else 1 if t < T(57.45) - 1e-3 else 2; nv = lambda t: (14, 22, 30)[e(t)]; mn = lambda t: 90 * ek(t, 56.42, 57.85)
    m = mae_chao(620, 1600, 1.08, nv, lambda t: P(be=66 + 30 * sen(t * 10 + e(t)), ae=-40, bd=66 + 30 * sen(t * 10 + 2 + e(t)), ad=-40, frente=(True, True), expr=("feliz", "riso", "feliz")[e(t)], olhar=((-.6, 0), (.6, 0), (-.4, .1))[e(t)], curva=5 * sen(t * 7)), idle=.6)
    n = V(N, 340, 1590, 1.08, lambda t: P(be=104, bd=104, ae=-148, ad=-148, frente=(True, True), expr=("surpreso", "riso", "triste")[e(t)], olhar=(.8, -.4), cab=(0, 6, -8)[e(t)], agacha=138), vira=1, sem=4.1, anda=False)
    p = V(PAI, 905, 1600, 1.05, lambda t: P(be=104, bd=104, ae=-148, ad=-148, frente=(True, True), expr=("surpreso", "surpreso", "choro")[e(t)], olhar=(-.8, -.1), agacha=152), vira=-1, sem=5.0, anda=False); l = V(LARA, 110, 1600, 1.02, lambda t: P(be=20, bd=20, expr=("riso", "riso", "medo")[e(t)], olhar=(.9, -.3), agacha=138), vira=1, sem=6.0, anda=False)
    def f(cr, t, d):
        r = 268; v = mn(t); ellipse(cr, 552, 506, r + 10, r + 10, (.1, .05, .15), stroke=False, alfa=.18); S67.relogio(cr, 540, 490, r, 8, v, "#E2553F"); [(cr.new_path(), cr.arc(540, 490, r + 40 + 26 * j, -1.57 + v / 60 * 6.283 - .9 + .1 * j, -1.57 + v / 60 * 6.283 - .1), cr.set_source_rgba(1, 1, 1, .8 - .3 * j), cr.set_line_width(13), cr.stroke()) for j in range(2)]
        m.desenhar(cr, t, d); almofada(cr, 348, 1622, 1.0, am=.6); n.desenhar(cr, t, d); e(t) >= 1 and p.desenhar(cr, t, d); e(t) >= 2 and l.desenhar(cr, t, d)
        k = pop_(t, 56.44); i = int(t * 5.5) % 12; balao(cr, 880, 830 if e(t) < 1 else 800, 130, 112, "", (690, 1090), k); cr.save(); cr.translate(880, 830 if e(t) < 1 else 800); cr.scale(.82 * k + .01, .82 * k + .01); fig_dia(cr, i, t); cr.restore()
    return plano(CHAO, [f], cam=(520, 1070, 1.0), livre=True)


# ==================================================================== 15. Quando ela terminou, a testa dela iluminava a cozinha. Setenta e um por cento
@pl(58.013, "suspiro:-29@58.62~0.55", "ov_sopro:-31@58.70~0.5", clima="dentro")
def terminou():                                                                 # ela solta o ar que tava preso o dia inteiro
    s_ = lambda t: ek(t, 58.62, 59.0); m = V(com_bat(MAE, lambda t: 30 + 14 * k01(t, 58.6, 59.2)), 640, 860 + 458 * 1.9, 1.9, lambda t: P(agacha=152 - 16 * ek(t, 58.1, 58.5) + 16 * s_(t), be=12, bd=12, peito=2.2 * ek(t, 58.1, 58.5) * (1 - s_(t)), expr="serio" if t < T(58.60) else "aliviado", cab=-10 * ek(t, 58.1, 58.5) + 16 * s_(t), curva=-5 * ek(t, 58.1, 58.5) + 9 * s_(t), olhar=(0, -.4)), sem=1.0, anda=False, idle=.25, sombra=False)
    n = V(N, 160, 1950, 1.6, lambda t: P(be=20, bd=20, expr="surpreso" if t < T(58.9) else "feliz", olhar=(.9, -.7), cab=-6 - 6 * s_(t)), vira=1, sem=4.1, anda=False, sombra=False)
    def ar_(cr, t, d):
        x, y = 640, 862; u = (t - T(58.64)) / .85                                  # um suspiro so: uma nuvenzinha que sai da boca, cresce e some
        if 0 < u < 1:
            r = 30 + 96 * u; cx, cy = x - 60 - 470 * (1 - (1 - u) ** 2), y + 60 - 250 * u; cr.push_group(); B._bolhas(cr, [(cx, cy, r), (cx - r * .95, cy + r * .22, r * .70), (cx + r * .92, cy + r * .26, r * .62), (cx - r * .30, cy - r * .50, r * .66), (cx + r * .46, cy - r * .36, r * .56)], (1, 1, 1)); cr.pop_group_to_source(); cr.paint_with_alpha(min(1, (1 - u) * 2.2) * .92)
            [linha(cr, [(x - 50 - (120 + 60 * i) * u, y + 34 + 26 * i), (x - 50 - (250 + 80 * i) * u, y + 26 + 30 * i - 40 * u)], (1, 1, 1), 9, .8 * (1 - u)) for i in range(2)]
    return plano(CHAO, [fininho(m, .55), fininho(n, .6), ar_], cam=C0, livre=True)


@pl(59.25, "ov_liga:-29@59.32", "ov_liga:-28@59.52", "magia_sobe:-29@59.55~0.4", clima="dentro")
def acende_():                                                                  # a bateria sobe na testa: amarela, verde
    nv = lambda t: 44 + 22 * k01(t, 59.28, 59.90); g = lambda t: k01(t, 59.3, 59.92); m = V(com_bat(MAE, nv), 540, 1090 + 458 * 4.0, 4.0, lambda t: P(agacha=152, expr="feliz", olhar=(.2 * sen(t * 5), -.9)), sem=1.4, anda=False, idle=0, sombra=False)
    return plano(CHAO, [escuro(lambda t: .5 * g(t), [(540, 800, 900, .9)]), fininho(m, .32), clarao(540, 830, lambda t: 420 + 700 * g(t), lambda t: .75 * g(t)), riscos(540, 830, T(59.60), .3, 14, 330, 560, (1, 1, .8), 22)], cam=C0, livre=True)


def oculos_sol(cr, a, t, d):
    """oculos escuros no rosto do ultimo boneco."""
    x, y = a.cabeca(t, d)[:2]; s = a.s(t, d) if callable(a.s) else a.s; w = 1.0 if a.L["adulto"] else 1.05; y += 12 * s; linha(cr, [(x - 118 * s * w, y - 14 * s), (x + 118 * s * w, y - 14 * s)], B.LINHA, 13 * s)
    for l in (-1, 1): rrect(cr, x + (l * 56 - 46) * s * w, y - 34 * s, 92 * s * w, 66 * s, 24 * s, hexc("#23202E"), lw=8); linha(cr, [(x + (l * 56 - 20) * s, y - 18 * s), (x + (l * 56 + 4) * s, y - 18 * s)], (1, 1, 1), 8 * s, .75)


@pl(59.97, "ov_liga:-26@60.0", "orbe:-36@60.05~0.7", clima="dentro")
def farol_():                                                                   # a cozinha no escuro, e a testa dela que nem farol; a familia de oculos escuros
    ps = lambda t: ek(t, 60.40, 60.52); m = V(com_bat(MAE, 68), 540, 1640, 1.10, lambda t: P(be=46, bd=46, ae=-112, ad=-112, peito=1.0, expr="riso", olhar=(0, 0), cab=5 * sen(t * 4)), sem=1.0, anda=False)
    n = V(N, 180, 1750, 1.05, lambda t: P(be=20, bd=130, ad=70, frente=(False, True), expr="riso", olhar=(.8, -.6)), vira=1, sem=2.0, anda=False); l = V(LARA, 890, 1750, 1.05, lambda t: P(be=20, bd=130, ad=70, frente=(False, True), expr="riso", olhar=(.8, -.6)), vira=-1, sem=3.0, anda=False)
    def feixe(cr, t, d):
        x, y = m.cabeca(t, d)[:2]; y -= 66
        for q in range(4): a = -1.57 + .5 * sen(t * 1.9) + (q - 1.5) * .80; g = cairo.RadialGradient(x, y, 40, x, y, 1300); g.add_color_stop_rgba(0, 1, .97, .70, .85); g.add_color_stop_rgba(1, 1, .97, .70, .10); cr.new_path(); cr.move_to(x, y); cr.line_to(x + 1900 * math.cos(a - .16), y + 1900 * sen(a - .16)); cr.line_to(x + 1900 * math.cos(a + .16), y + 1900 * sen(a + .16)); cr.close_path(); cr.set_source(g); cr.fill()
    def f(cr, t, d):
        feixe(cr, t, d); m.desenhar(cr, t, d); x, y = m.cabeca(t, d)[:2]; clarao(x, y - 66, 420, .9)(cr, t, d); bateria(cr, x, y - 66, .95, 68, t)
        for v in (n, l): v.desenhar(cr, t, d); u = ps(t); cr.save(); cr.translate(0, -460 * (1 - u)); u > .02 and oculos_sol(cr, v, t, d); cr.restore()
    return plano(COZ, [escuro(.66, [(540, 980, 760, .92)]), f], cam=(540, 1130, 1.0), livre=True)


@pl(61.03, "magia_sobe:-34@61.04~0.4", "impacto:-27@61.50", "palmas:-32@61.76~0.5", clima="dentro", cortes=[(61.75, C0)])
def setenta():                                                                  # o mesmo quadro dos 4%, agora verde: 71
    c = lambda t: 66 + 5 * k01(t, 61.10, 61.48); m = V(com_bat(MAE, 71), 540, 900 + 610 * 1.8, 1.8, lambda t: P(be=66, bd=66, ae=-62, ad=-62, frente=(True, True), expr="riso", cab=5 * sen(t * 9)), sem=1.0, anda=False, sombra=False)
    n = V(N, lambda t, d: 200 - 400 * (1 - ek(t, 61.75, 61.88)), 1790, 1.5, lambda t: P(be=20, bd=76, ad=-40, frente=(False, True), expr="calmo", inclina=9), vira=1, sem=2.0, anda=False, sombra=False); l = V(LARA, lambda t, d: 880 + 400 * (1 - ek(t, 61.80, 61.93)), 1790, 1.5, lambda t: P(be=20, bd=76, ad=-40, frente=(False, True), expr="calmo", inclina=-9), vira=-1, sem=3.0, anda=False, sombra=False)
    fd = lambda cr, t, d: (raios("#2E7E5E", "#3A9270", 540, 760) if t < T(61.75) - 1e-3 else raios("#8EDBA0", "#A6E5B4", 540, 760))(cr, t, d)
    def f(cr, t, d):
        if t < T(61.75) - 1e-3:
            v = c(t); bateria(cr, 520, 640, 6.6, max(1, v), t, -.05, brilho=.5); q = bate_(t, 61.48, .7, 18) if t > T(61.48) else .8; cr.save(); cr.translate(540, 1150); cr.scale(q, q); texto(cr, f"{int(round(v))}%", 0, 150, 430, hexc("#5FD07A"), contorno=(1, 1, 1), lw=44); cr.restore()
        else: m.desenhar(cr, t, d); n.desenhar(cr, t, d); l.desenhar(cr, t, d); [S70.coracao(cr, 0, 0) if False else None]; [(lambda u: (cr.save(), cr.translate(540 + (i - 2.5) * 170, 700 - 460 * u), cr.scale(.5 + .5 * u, .5 + .5 * u), poly(cr, [(0, 40), (-52, -14), (-28, -46), (0, -26), (28, -46), (52, -14)], hexc("#E8457A"), lw=9), cr.restore()))((t * .9 + i * .29) % 1) for i in range(6)]
    return plano(cen(fd, "#1E5A44", .8), [cen(f, "#241E38", .8), riscos(540, 1150, T(61.49), .22, 14, 420, 620, (1, 1, 1), 24)], cam=C0)


# ==================================================================== 16. E o recorde da rua
@pl(62.383, "bar_amb:-33@62.4~0.6" , "vizinhos_oh:-31@62.70~0.6", "impacto:-26@63.05")
def recorde_():                                                                 # a rua inteira de noite, clareada pela janela da casa 12; a placa do recorde desce
    y = lambda t: 520 - 900 * (1 - ek(t, 62.88, 63.03)) + 20 * sen((t - T(63.03)) * 26) * math.exp(-max(0, t - T(63.03)) * 7) * (t > T(63.03)); vs = [(J, 150, 1700, .86, 1), (CD, 850, 1710, .86, -1), (VD, 1010, 1660, .80, -1)]
    at_ = [V(L, x, yy, s, lambda t, i=i: P(be=20, bd=128 + 10 * sen(t * 14 + i), ad=40, dedo=(False, True), expr="riso", olhar=(.6, -.6)), vira=v, sem=i * 1.3 + 1, anda=False, pulo=lambda t, d, i=i: 40 * abs(sen(t * 10 + i))) for i, (L, x, yy, s, v) in enumerate(vs)]
    def f(cr, t, d):
        [(a.desenhar(cr, t, d), oculos_sol(cr, a, t, d)) for a in at_]; k = y(t); [linha(cr, [(q, -300), (q, k - 160)], B.LINHA, 12) for q in (330, 750)]; recorde69(cr, 540, k, 1.25, 71, 0, t)
    return plano(cen(lambda cr, t, d: rua69(cr, t, d, noite=True, farol=1.0), "#3A3A6E", .72), [f, papelada(540, 520, T(63.04), 24, 1200, tam=30, dur=1.0)], cam=(540, 1050, 1.02), livre=True)


# ==================================================================== 17. E no domingo a gente foi todo mundo pra casa da minha vo. Com uma pergunta so
@pl(63.514, "pagina:-28@63.60~0.2", "pagina:-27@63.82~0.2", clima="dentro")
def domingo_():                                                                 # a folhinha arranca sexta, sabado: domingo
    def f(cr, t, d):
        calendario69(cr, 540, 820, 1.18, 0, "DOMINGO")
        for dia, a in (("SÁBADO", 63.82), ("SEXTA", 63.60)):
            u = max(0, t - T(a)) / .30
            if u < 1: calendario69(cr, 540 + 620 * u * u, 820 - 260 * u + 1100 * u * u, 1.18, .9 * u, dia)
        k = sen(k01(t, 63.56, 63.70) * 3.14) + sen(k01(t, 63.78, 63.92) * 3.14); braco_entra(cr, 1240, 1900, 900 + 120 * k, 1190 - 60 * k, N["camisa"], N["pele"], 150, .5)
    return plano(cen(lambda cr, t, d: cozinha69(cr, t, d, 0, True), LN, .74), [f], cam=(540, 960, 1.0), livre=True)


@pl(64.21, "caminhao:-34@64.22~1.0", "risadas_criancas:-32@64.5~0.6")
def carro_():                                                                   # todo mundo no carro, visto pelo para-brisa
    b = lambda t, f=0: 9 * abs(sen(t * 11 + f)); mk = lambda L, x, y, s, f, **k: V(L, x, lambda t, d: y - b(t, f), s, lambda t: P(**dict(dict(be=20, bd=20, expr="riso", olhar=(0, 0), cab=5 * sen(t * 7 + f)), **k)), sem=f + 1, anda=False, sombra=False)
    n, l = mk(N, 445, 1200, .80, .4), mk(LARA, 640, 1200, .80, 1.2); p = mk(PAI, 760, 1500, 1.02, .8, be=60, bd=60, ae=-70, ad=-70, frente=(True, True)); m = mk(com_bat(MAE, 71), 320, 1500, 1.02, 0, be=150, ae=-20)
    def quem(cr, t, d):
        n.desenhar(cr, t, d); l.desenhar(cr, t, d); [rrect(cr, q, 1010, 190, 300, 40, hexc("#4A4066"), lw=9) for q in (225, 665)]; m.desenhar(cr, t, d); p.desenhar(cr, t, d); cr.new_path(); cr.save(); cr.translate(760, 1190); cr.scale(120, 70); cr.arc(0, 0, 1, 0, 6.2832); cr.restore(); [(cr.set_source_rgb(*c), cr.set_line_width(w), cr.stroke_preserve()) for c, w in ((B.LINHA, 34), (hexc("#3A3648"), 18))]; cr.new_path()
    return plano(cen(carro_frente(quem, 1.6), "#5E5372", .74), [notas(880, 640, 4, "#FFF3B0", 260, 360)], cam=lambda t, d: (540, 1010 + 7 * (int(t * 12) % 2), 1.0), livre=True)


@pl(65.31, "campainha:-30@65.36~0.35", "porta_abre:-30@65.74~0.2")
def porta_():                                                                   # tocam a campainha da casa 8: a vo abre e da de cara com todo mundo
    ab = lambda t: ek(t, 65.72, 65.90); v = V(VO, 560, 1560, 1.12, lambda t: P(**dict(BRACOS_CIMA, expr="riso", olhar=(0, .3))) if t > T(65.95) else P(be=20, bd=20, expr="surpreso", olhar=(0, .4)), sem=6.0, anda=False, pulo=lambda t, d: 40 * abs(sen(t * 11)) * (t > T(65.95)))
    c = lambda L, x, y, s, i, **k: V(L, x, y, s, lambda t: P(**dict(dict(be=20, bd=20), **k)), costas=True, sem=i, anda=False, pulo=lambda t, d: 26 * abs(sen(t * 9 + i)))
    p, m = c(PAI, 130, 1960, 1.12, 1), c(MAE, 960, 1960, 1.12, 2, be=40, bd=30); n = c(N, 330, 1980, 1.06, 3, bd=60); l = c(LARA, 740, 1980, 1.06, 4)
    def toca(cr, t, d): rrect(cr, 838, 960, 66, 110, 14, (1, 1, 1), lw=10); k = sen(k01(t, 65.32, 65.46) * 3.14); circ(cr, 871, 1015, 20 - 4 * k, hexc("#E2553F"), lw=8); k > .5 and riscos(871, 1015, T(65.36), .25, 9, 80, 150, (1, 1, 1), 13)(cr, t, d)
    return plano(cen(porta_vo69(ab, lambda cr, t, d: v.desenhar(cr, t, d)), "#6A3E56", .72), [toca, p, m, n, l], cam=(540, 1050, 1.0), livre=True)


@pl(66.35, "chinelo:-32@66.38~0.2", "pop:-28@66.60", "ov_liga:-27@67.18", "brilho:-31@67.24~0.25", clima="dentro")
def pergunta_so():                                                              # todos em volta da poltrona, a mesma pergunta; e a bateria velha acende
    nv = lambda t: 2 if t < T(67.16) else 2 + 30 * k01(t, 67.16, 67.46); tl = lambda t: t < T(67.16); vb = dict(VO, testa=lambda cr, t: bateria(cr, 0, -34, .92, nv(t), t, teia=tl(t)))
    v = V(vb, 540, 1640, 1.22, lambda t: P(be=44, ae=-84, bd=44, ad=-84, frente=(True, True), expr="surpreso" if tl(t) else "aliviado", olhar=(0, -.1), agacha=74), sem=6.0, anda=False, idle=.4); e = lambda a: ek(t_[0], a, a + .12); t_ = [0]
    mk = lambda L, x0, x, y, s, a, vi, i, **k: V(L, lambda t, d: x0 + (x - x0) * ek(t, a, a + .13), y, s, lambda t: P(**dict(dict(be=30, bd=60, ad=-60, expr="riso", olhar=(.7, .2), inclina=12), **k)), vira=vi, sem=i, anda=False)
    p, m = mk(PAI, -300, 90, 1600, 1.12, 66.36, 1, 1), mk(com_bat(MAE, 71), 1400, 965, 1600, 1.12, 66.40, -1, 2); n, l = mk(N, -300, 190, 1790, 1.12, 66.44, 1, 3, olhar=(.8, -.6)), mk(LARA, 1400, 890, 1790, 1.12, 66.48, -1, 4, olhar=(.8, -.6))
    def f(cr, t, d):
        t_[0] = t; poltrona(cr, 540, 1660, 1.26); p.desenhar(cr, t, d); m.desenhar(cr, t, d); v.desenhar(cr, t, d); not tl(t) and clarao(540, 960, 460, .7 * k01(t, 67.16, 67.3))(cr, t, d); n.desenhar(cr, t, d); l.desenhar(cr, t, d); balao(cr, 540, 560, 390 * (1 + .015 * sen(t * 16)), 172, "COMO FOI|O SEU DIA?", (300, 900), pop_(t, 66.58), 104)
    return plano(cen(lambda cr, t, d: sala_vo69(cr, t, d, False), "#4E5E50", .72), [f], cam=(540, 1090, 1.0), livre=True)


# ==================================================================== 18. Quanto ta a bateria da sua mae agora?
@pl(67.485, "ov_notif:-29@67.52~0.3", "ov_notif:-29@68.14~0.3", "plic:-26@68.99", cortes=[(68.10, (540, 850, 2.0)), (68.58, C0)])
def tela_():                                                                    # o celular de quem esta assistindo: MAE, 4%, e o dedo chegando no botao
    lg = lambda t: k01(t, 68.97, 69.01); ap = lambda t: ek(t, 68.70, 68.98) - .4 * ek(t, 69.03, 69.14); mc = H("#8E7CC9"); pl_ = H("#D9966B")
    def f(cr, t, d):
        braco_entra(cr, -140, 2000, 210, 1290, mc, pl_, 200, .5); tela_mae(cr, 540, 760, 1.12, -.02 + .012 * sen(t * 30) * (int(t * 3) % 2 == 0), t, lg(t)); [rrect(cr, 206, 880 + i * 112, 100, 78, 36, pl_, lw=10) for i in range(3)]
        if t > T(68.58): k = ap(t); braco_entra(cr, 1280, 2160, 720 - 40 * k, 1500 - 170 * k, mc, pl_, 200, .5, True)
        t > T(68.99) and riscos(532, 1164, T(68.99), .22, 12, 160, 290, (1, 1, 1), 20)(cr, t, d)
    return plano(cen(lambda cr, t, d: raios("#8FA8E8", "#A3B8EE", 540, 800)(cr, t, d), "#4E5A8A", .8), [f], cam=C0, livre=True)


# ==================================================================== FIM DOS PLANOS
def gera():
    from pathlib import Path
    PA.grava("vivo69", "N69-a-bateria-da-mae.ep", Path(EP).name, [("id: N69\n", "id: N69V\n"), ("saida: N69-", "saida: N69V3-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19"), ("regra: 63\n", "regra: 63\nregra_ate: 2.2\n")], "/mnt/project-files/producao/N69/tempos.json", "N69V3")


if __name__ == "__main__": gera()
