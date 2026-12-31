"""N70V versao 2 (30/12/2026): a mesma historia, encenada como o Vitinho: uma ideia por plano, detalhe de objeto, close de olho,
luz de cada momento, e a boca so mexe em quem esta falando. Aproveita as cenas boas de vivo70 pelo nome."""
import sys, cairo
import vivo70 as Z
import vivo as X
from vivo70 import *
PLANOS, _U = [], [""]
CORTES, CLIMA = {}, {}


def pl(ini, *sons, clima="dia", cortes=()):
    def dec(f):
        f = getattr(f, "raw", f)
        nome = f"w{len(PLANOS):02d}"; CORTES[nome], CLIMA[nome] = list(cortes), clima
        def g():
            def liga(): Z._I[0] = ini; _U[0] = nome
            liga(); c = f()
            def h(cr, t, d): liga(); c(cr, t, d)
            return h
        g.__name__ = nome; PLANOS.append((ini, nome, sons)); globals()[nome] = g; return f
    return dec


def plano(fundo, coisas, cam=(540, 1180, 1.1), **k):
    cs, i0 = CORTES.get(_U[0], []), Z._I[0]
    def c(t, d):
        r = cam
        for a, q in cs:
            if t + i0 >= a - 1e-3: r = q or cam
        return r
    k.setdefault("clima", CLIMA.get(_U[0], "dia"))
    if callable(fundo):                                                        # fundo desenhado (raios, papel, pele)
        def des(cr, t, d):
            fundo(cr, t, d)
            for q in coisas: (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d)
        return cena(None, [], antes=[des], cam=c, fx=[C.tela(X.luz(k["clima"]))] + [C.tela(f) for f in k.get("tela", ())])
    return X.plano(fundo, coisas, cam=c, **k)


Z.plano = plano
Z.fala_em = lambda *a, **k: (lambda cr, t, d: None)                            # sem balao: agora a boca fala


def rosto(L, y, s): return y - (610 if L["adulto"] else 465) * s
def fc(x, yr, z, h=.40): return (x, yr + (.5 - h) * 1920 / z, z)              # rosto (yr) na altura h da tela


_IM = {}


def imagem(cr, nome):
    if nome not in _IM: _IM[nome] = cairo.ImageSurface.create_from_png(f"/mnt/project-files/fabrica/estudio/fundos/{nome}.png")
    im = _IM[nome]; k = 1080 / im.get_width(); cr.save(); cr.scale(k, k); cr.set_source_surface(im, 0, 0); cr.paint(); cr.restore()


def raios(c1, c2, x=540, y=900):
    def f(cr, t, d):
        cr.set_source_rgb(*hexc(c1)); cr.paint(); cr.set_source_rgba(*hexc(c2), .55)
        for i in range(12):
            a = i * 6.2832 / 12 + .13; cr.new_path(); cr.move_to(x, y); cr.line_to(x + 2400 * math.cos(a), y + 2400 * sen(a)); cr.line_to(x + 2400 * math.cos(a + .26), y + 2400 * sen(a + .26)); cr.close_path(); cr.fill()
        X._grad(cr, x, y, 40, 900, (1, 1, .9), .5, 0)
    return f


def braco_entra(cr, x0, y0, x, y, manga, pele, larg=92, k=.62):
    """braco grande que entra pela borda e termina na mao em (x, y)."""
    B._tubo(cr, [(x0, y0), (x, y)], larg * .86, pele); B._tubo(cr, [(x0, y0), (x0 + (x - x0) * k, y0 + (y - y0) * k)], larg, manga); circ(cr, x, y, larg * .58, pele, lw=8)


# ---- a foto rasgada dos dois irmaos: aparece escondida, rasga, e se junta no fim
JM = dict(B.look(tipo="cacheado", cabelo="#4A3226", camisa="#2B8C5A", estampa="listras_v", cor2="#FFFFFF", iris="#5B7FB0"), pele=J["pele"])
VM = dict(B.look(tipo="liso", cabelo="#4A3226", camisa="#F08A3C", oculos=True, iris="#5B7FB0"), pele=VD["pele"])


def _rasgo(cr, l):
    p = [(0, -290), (16, -230), (-14, -170), (12, -110), (-16, -40), (14, 30), (-12, 100), (15, 170), (-10, 230), (0, 290)]
    cr.new_path(); cr.move_to(l * 400, -290)
    for a in p: cr.line_to(*a)
    cr.line_to(l * 400, 290); cr.close_path()


def foto(cr, t, lado=0, expr="riso"):
    """polaroid 440x540 centrada em (0,0). lado -1 = metade do Jorge, 1 = metade do Valdir, 0 = inteira."""
    cr.save()
    if lado: _rasgo(cr, lado); cr.clip()
    rrect(cr, -220, -270, 440, 540, 14, hexc("#FFFDF4"), lw=8)
    cr.save(); cr.new_path(); cr.rectangle(-190, -240, 380, 380); cr.clip(); cr.set_source_rgb(*hexc("#F6D79A")); cr.paint()
    ellipse(cr, 0, 190, 330, 130, hexc("#A9C77A"), lw=6); circ(cr, 120, -180, 34, hexc("#FFF3C0"), stroke=False)
    B._boneco(cr, -92, 262, .66, .6, JM, expr=expr, bd=62, ad=-10, be=8, sombra=False, semente=1.0); B._boneco(cr, 92, 262, .66, .6, VM, expr=expr, be=62, ae=-10, bd=8, sombra=False, semente=2.0)
    cr.save(); cr.translate(0, 142); cr.scale(.52, .52); desenha_carro(cr, 0, "#4FA3E3"); cr.restore()
    cr.set_source_rgba(.85, .55, .22, .16); cr.paint(); cr.restore()
    cr.new_path(); cr.rectangle(-190, -240, 380, 380); cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke()
    texto(cr, "1986", 0, 218, 58, hexc("#6A4A3A")); cr.restore()
    if lado:
        cr.save(); _rasgo(cr, lado); cr.clip(); cr.new_path()
        for i, a in enumerate([(0, -272), (16, -230), (-14, -170), (12, -110), (-16, -40), (14, 30), (-12, 100), (15, 170), (-10, 230), (0, 272)]): cr.line_to(*a)
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(26); cr.stroke_preserve(); cr.restore(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke()


def olhao(L, olhar, abre=1.0, triste=0.0, reflexo=None, lagrima=None, pisca=None):
    """close extremo de um olho. olhar(t) -> (x, y) -1..1; reflexo(cr) desenha dentro da iris."""
    def f(cr, t, d):
        pele = L["pele"]; cr.set_source_rgb(*pele); cr.paint(); X._grad(cr, 540, 760, 300, 1200, (.35, .10, .22), 0, .38)
        x, y, rx, ry = 540, 860, 400, 330; ox, oy = olhar(t); ab = abre(t) if callable(abre) else abre
        if pisca is not None and 0 < t - pisca < .2: ab *= abs((t - pisca) / .1 - 1)
        ellipse(cr, x, y + 470, 330, 120, (.95, .42, .40), stroke=False, alfa=.35)
        def forma(): cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.2832); cr.restore(); cr.close_path()
        forma(); cr.set_source_rgb(1, 1, 1); cr.fill(); cr.save(); forma(); cr.clip()
        px, py, ir = x + ox * 170, y + oy * 110, 225
        circ(cr, px, py, ir, L["iris"], lw=14); cr.set_line_width(5); cr.set_source_rgba(*cla(L["iris"], .35), .8)
        for i in range(40): a = i * .157; cr.new_path(); cr.move_to(px + 135 * math.cos(a), py + 135 * sen(a)); cr.line_to(px + (196 + 14 * (i % 3)) * math.cos(a), py + (196 + 14 * (i % 3)) * sen(a)); cr.stroke()
        circ(cr, px, py, 150 if reflexo else 118, (.09, .06, .11), stroke=False)
        if reflexo:
            cr.save(); cr.new_path(); cr.arc(px, py, 150, 0, 6.3); cr.clip(); cr.translate(px, py); reflexo(cr, t); cr.restore()
        circ(cr, px + 84, py - 96, 50, (1, 1, 1), stroke=False); circ(cr, px - 96, py + 84, 22, (1, 1, 1), stroke=False, alfa=.9)
        g = cairo.LinearGradient(0, y - ry, 0, y); g.add_color_stop_rgba(0, .15, .10, .32, .38); g.add_color_stop_rgba(1, .15, .10, .32, 0); cr.set_source(g); cr.paint()
        if lagrima: ellipse(cr, x, y + ry - 6, 330, 30 + 60 * min(1, t / lagrima), (.66, .87, 1), stroke=False, alfa=.75)
        h = 2 * ry * (1 - ab) + ry * .55 * triste
        if h > 3:
            cr.new_path(); cr.move_to(x - rx - 20, y - ry - 20); cr.line_to(x + rx + 20, y - ry - 20); cr.line_to(x + rx + 20, y - ry + h); cr.curve_to(x + 150, y - ry + h + 34, x - 150, y - ry + h + 34, x - rx - 20, y - ry + h); cr.close_path()
            cr.set_source_rgb(*esc(pele, .08)); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(16); cr.stroke()
        cr.restore(); forma(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(18); cr.stroke()
        if lagrima and t > lagrima * .6:
            k = (t - lagrima * .6) / .7; Y = y + ry + 30 + 620 * k * k; cr.new_path(); cr.move_to(x + 60, Y - 110); cr.curve_to(x + 135, Y, x + 115, Y + 75, x + 60, Y + 75); cr.curve_to(x + 5, Y + 75, x - 15, Y, x + 60, Y - 110); B.fill_stroke(cr, (.66, .87, 1), lw=9)
        cs = esc(L["cabelo"], .3); b = 60 * triste; cr.new_path(); cr.move_to(x - 330, y - 420 + b * .4 - 60 * (ab - 1)); cr.curve_to(x - 120, y - 540, x + 140, y - 545 - b, x + 330, y - 430 - b); cr.set_source_rgb(*cs); cr.set_line_width(74); cr.stroke()
    return f


# ==================================================================== a historia
pl(0.0, "passos:-30@0.1", "pombo:-30@0.55~0.8")(Z.v00)


@pl(0.80, "papel_amassa:-32@0.85", "impacto:-28@2.12", clima="dentro")
def deve():                                                                    # o bilhete da divida leva um carimbo
    def f(cr, t, d):
        e = B.pop(t, -.07, .24); h = T(2.13); u = t - h
        cr.save(); cr.translate(540, 860 + (14 * math.exp(-u * 12) if u > 0 else 0)); cr.rotate(-.05); cr.scale(e, e); rrect(cr, -330 + 16, -400 + 20, 660, 800, 20, (.3, .1, .2), stroke=False, alfa=.25); rrect(cr, -330, -400, 660, 800, 20, hexc("#FFFBEA"), lw=9)
        for i in range(7): linha(cr, [(-290, -190 + i * 86), (290, -190 + i * 86)], hexc("#BFD4EA"), 5)
        linha(cr, [(-235, -390), (-235, 390)], hexc("#F0A0A0"), 6)
        for i in range(6): circ(cr, -270 + i * 108, -352, 15, hexc("#E8A62C"), lw=5)
        
        for a, txt, yy, tm in ((.90, "EU DEVO", -212, 104), (1.34, "um pedido de", -65, 70), (1.70, "desculpa", 60, 112)): q = min(1, max(0, (t - T(a)) / .3)); cr.save(); cr.new_path(); cr.rectangle(-220, yy - 100, 520 * q, 140); cr.clip(); texto(cr, txt, 25, yy, tm, B.LINHA if yy < -200 else hexc("#3A62B0")); cr.restore()
        if u >= 0:
            cr.save(); cr.translate(30, 235); cr.rotate(-.13); c = hexc("#D6312B"); rrect(cr, -245, -72, 490, 144, 20, c, stroke=False, alfa=.10); cr.new_path(); B.rrect_path(cr, -245, -72, 490, 144, 20); cr.set_source_rgb(*c); cr.set_line_width(13); cr.stroke(); texto(cr, "NÃO PAGO", 0, 34, 92, c); cr.restore()
        cr.restore()
        # a mao com o carimbo desce, bate e sai
        k = min(1, max(0, (t - T(1.86)) / .27)); y = -260 + 1400 * k * k if u < 0 else 1140 - 2600 * max(0, u - .09)
        if t > T(1.86) and y > -500:
            cr.save(); cr.translate(575, y); B._tubo(cr, [(120, -900), (0, -190)], 150, hexc("#E2553F")); circ(cr, 0, -190, 92, hexc("#E2A074"), lw=9); rrect(cr, -34, -170, 68, 120, 22, hexc("#8A5A34"), lw=9); rrect(cr, -210, -70, 420, 74, 18, hexc("#6A4226"), lw=9); cr.restore()
    return plano(raios("#F7C948", "#FFE08A"), [f, riscos(560, 1090, T(2.13), .3, 12, 330, 470, (1, 1, 1), 14)], cam=(540, 960, 1.0))


pl(2.60, "passos:-28@2.65")(Z.v01)
pl(3.84, "latido:-34@4.2", cortes=[(4.55, fc(610, 1060, 1.95))])(Z.v02)


@pl(5.34, "pagina:-28@5.36", "pagina:-28@5.72", "pagina:-28@6.08", clima="dentro")
def quarenta():                                                                # ele envelhece andando de costas no mesmo lugar
    j1 = dict(J, tipo="curto", cabelo=hexc("#4A3226"), bigode=None, sobr=None); j2 = dict(J, tipo="curto", cabelo=hexc("#9A9AA2"), bigode=hexc("#8E8E98"), sobr=None)
    fs = [(T(5.34), "1986", j1, raios("#F2879B", "#F9B5C0"), "feliz"), (T(5.72), "2006", j2, raios("#6BC2B4", "#A5DED4"), "serio"), (T(6.08), "2026", J, raios("#8E7CC9", "#B8ABE2"), "triste")]
    def f(cr, t, d):
        a, ano, L, fu, e = [q for q in fs if t >= q[0] - 1e-6][-1]; u = t - a; fu(cr, t, d); m = .22 * math.exp(-u * 12) * math.cos(u * 26)
        cr.save(); cr.translate(540, 420); cr.scale(1 + m, 1 - m); texto(cr, ano, 0, 80, 270, (1, 1, 1), contorno=B.LINHA, lw=26); cr.restore()
        V(L, 540, 1690, 1.45, P(expr=e, amassa=-m * .5, inclina=-5, olhar=(.6, 0)), vira=-1, andar=lambda t, d: -t * 1.8 - .01, anda=False).desenhar(cr, t, d)
    return plano(lambda *a: None, [f], cam=(540, 960, 1.0))


pl(6.52, "passos:-32@6.6", "papel_amassa:-32@7.75", clima="dentro", cortes=[(7.35, (640, 1230, 1.75))])(Z.v04)
pl(8.50, "passos:-30@8.55", "ov_sopro:-34@9.5", clima="dentro", cortes=[(0, (730, 1210, 1.75)), (9.0, None), (9.75, (420, 800, 2.0))])(Z.v05)
pl(10.10, "palmas:-30@10.15", clima="dentro", cortes=[(10.70, fc(540, 1040, 1.7))])(Z.v06)
pl(11.34, "cochicho:-32@11.5", cortes=[(12.25, fc(790, 1120, 2.1))])(Z.v07)


@pl(13.02)
def esqueceu():                                                                # ele diz que esqueceu...
    a = V(J, 540, 1720, 1.1, at((13.02, P(expr="serio")), (13.15, P(**dict(OMBROS, expr="vergonha", olhar=(.7, -.2), cab=7)), .2)))
    return plano("duas_casas", [nuvens(230, 2), a], cam=fc(540, 1050, 2.0))


@pl(13.66, "orbe:-32@13.7", clima="poente")
def esconde():                                                                 # ...mas esconde metade de uma foto nas costas
    a = V(J, 540, 1720, 1.2, P(be=26, bd=26, ae=-78, ad=-78, frente=(True, True), alcance=1.05), costas=True, idle=.5)
    def ft(cr, t, d): e = B.pop(t, .02, .25); cr.save(); cr.translate(610, 1235 + 6 * sen(t * 7)); cr.rotate(-.06 + .03 * sen(t * 7)); cr.scale(.62 * e, .62 * e); foto(cr, t, -1); cr.restore()
    return plano("duas_casas", [a, ft], cam=(540, 1290, 2.2))


pl(14.31, "despertador:-32@14.35~0.7", "passos:-32@15.2", clima="dentro", cortes=[(0, (330, 1430, 1.9)), (14.98, None)])(Z.v09)
pl(15.90, "passos:-34@15.95~0.4", "bate_porta:-26@16.42", "impacto:-32@17.0", clima="dentro")(Z.v10)
pl(17.38, "boing:-32@17.95", clima="dentro", cortes=[(0, (540, 1500, 2.2)), (17.98, fc(540, 1070, 2.0))])(Z.v11)


@pl(18.78)
def sabia():
    n = V(N, 540, 1720, 1.15, at((18.78, P(expr="serio", olhar=(0, 0))), (19.12, P(expr="vergonha", olhar=(-.9, .1), cab=-6, curva=-3), .16)))
    return plano("casa_porta", [n], cam=fc(540, 1185, 2.0))


@pl(19.62)
def culpa():                                                                   # o olho dele foge da camera
    def ol(t): k = ease(min(1, max(0, (t - .28) / .14))); return (-.95 * k, .1 * k)
    return plano(olhao(N, ol, abre=lambda t: 1 - .16 * min(1, t / .5), triste=.35, pisca=.62), [], cam=(540, 960, 1.0), clima="dentro")


def crianca(i): return [(LARA, 1), (PRI, 1), (RAFA, -1)][i]


@pl(20.52, "risadas_criancas:-32@21.95", clima="sepia")
def burro():                                                                   # lembranca: ele aponta e fala na cara do Leo
    n = V(N, 300, 1740, 1.12, at((20.52, P(expr="feliz")), (21.3, P(be=20, bd=-12, ad=-60, curva=-9, expr="riso"), .2), (21.66, P(**dict(APONTA, curva=14, expr="riso")), .12)), vira=1, olhar=(.9, 0), fala=lambda t, d: T(21.62) < t < T(22.05))
    l = V(LEO, 800, 1740, 1.06, at((20.52, P(expr="feliz")), (21.72, P(curva=-13, be=50, bd=50, expr="surpreso", agacha=10), .1)), vira=-1, olhar=(.7, .1))
    bk = [V(crianca(i)[0], x, 1470, .68, P(expr="feliz"), vira=v, idle=.4, olhar=(.4, .2)) for i, (x, v) in enumerate(((110, 1), (470, 1), (640, -1)))]
    return plano("sala_aula", bk + [l, n, riscos(610, 1290, T(21.70), .3, 9, 40, 190, (1, 1, 1))], cam=(540, 1200, 1.15))


@pl(22.06, "risadas_criancas:-30@22.1", clima="sepia")
def turma():                                                                   # visto pelo Leo: a sala inteira rindo pra cima dele
    g = [V(L, x, y, s, dict(APONTA, expr="riso") if q else P(expr="riso", be=66, bd=66, ae=-96, ad=-96, frente=(True, True)), vira=v, idle=.4, pulo=lambda t, d, i=i: 34 * abs(sen(t * 8 + i))) for i, (L, x, y, s, v, q) in enumerate(((RAFA, 330, 1560, .95, 1, 0), (LEO if False else PRI, 760, 1560, .95, -1, 0), (LARA, 190, 1900, 1.25, 1, 0), (N, 560, 1960, 1.5, 1, 0), (RAFA, 940, 1900, 1.25, -1, 0)))]
    return plano("sala_aula", g, cam=(540, 1240, 1.2))


@pl(23.00, clima="frio")
def leo_olho():                                                                # o olho do Leo enche
    return plano(olhao(LEO, lambda t: (.05, .25), abre=.92, triste=.8, lagrima=.55), [], cam=(540, 960, 1.0))


pl(23.74, "passos:-30@23.8")(Z.v15)


@pl(24.86, "passos:-30@24.9")
def espelho():                                                                 # vai pra escola de re, se guiando pelo espelhinho
    n = V(N, 540, 1700, 1.0, at((24.86, P(expr="feliz")), (25.6, P(expr="riso", cab=-6))), vira=1, idle=1.0)
    def f(cr, t, d):
        b = 7 * abs(sen(t * 9)); cr.save(); cr.translate(520, 800 + b); cr.rotate(-.06)
        cr.save(); cr.translate(60, 330); B._tubo(cr, [(0, 0), (60, 330)], 62, hexc("#E2553F")); cr.restore()
        circ(cr, 0, 0, 372, hexc("#E2553F"), lw=11); cr.save(); cr.new_path(); cr.arc(0, 0, 326, 0, 6.3); cr.clip()
        k = 1.9 - .5 * t / d; cr.save(); cr.scale(k, k); cr.translate(-540, -1150); imagem(cr, "duas_casas"); cr.set_source_rgba(1, .97, .88, .25); cr.paint(); cr.restore()   # a rua ficando pra tras
        cr.save(); cr.scale(1.2, 1.2); cr.translate(-540, -1210); n.desenhar(cr, t, d); cr.restore()
        cr.set_source_rgba(1, 1, 1, .20); cr.new_path(); cr.move_to(-330, -60); cr.line_to(-60, -330); cr.line_to(60, -330); cr.line_to(-330, 80); cr.close_path(); cr.fill(); cr.restore()
        cr.new_path(); cr.arc(0, 0, 326, 0, 6.3); cr.set_source_rgb(*B.LINHA); cr.set_line_width(9); cr.stroke(); cr.restore()
        braco_entra(cr, 900, 1980, 625, 1420 + b, N["camisa"], N["pele"], 150, .5)
    return plano("escola", [f], cam=(540, 960, 1.0))


pl(26.26, "porta_abre:-32@26.3", "vizinhos_oh:-32@27.3", clima="dentro", cortes=[(27.22, fc(760, 1260, 1.9))])(Z.v16)
pl(27.72, "palmas:-34@27.8", clima="dentro")(Z.v17)
pl(28.70, "passos:-32@28.8", cortes=[(29.45, fc(480, 1230, 1.5))])(Z.v18)


@pl(30.18, "orbe:-34@30.4", clima="frio")
def reflexo():                                                                 # o que ficou pra tras aparece dentro do olho dele
    l = V(LEO, 0, 95, .36, dict(TRISTE, expr="triste"), idle=.6)
    def r(cr, t):
        X._grad(cr, 0, 0, 10, 160, hexc("#FFD98A"), 1, 1); ret = B.ret; ret(cr, -160, 62, 320, 120, hexc("#D9B98C")); rrect(cr, -110, 6, 220, 16, 6, hexc("#2E8BE0"), lw=5); rrect(cr, -110, 34, 220, 16, 6, hexc("#2E8BE0"), lw=5); l.desenhar(cr, t, 2)
    return plano(olhao(N, lambda t: (.0, .06), abre=lambda t: .80 + .2 * ease(min(1, t / .5)), triste=.45, reflexo=r, pisca=.06), [], cam=(540, 960, 1.0))


pl(31.22, clima="frio")(Z.v19)
pl(32.38, "vento:-32@32.4", "risadas_criancas:-38@32.6", clima="frio", cortes=[(33.55, fc(420, 1160, 2.0))])(Z.v20)


@pl(34.05, "suspiro:-30@34.3", clima="frio")
def sozinho():                                                                 # tudo perde a cor em volta dele
    bk = [passante(PRI, 1420, 420, .1, 1, .55, corre=1.0, expr="riso"), passante(LARA, 1420, 400, -.5, 1, .55, corre=1.0, expr="riso"), passante(RAFA, 1440, 330, .5, -1, .55, corre=1.0, expr="riso")]
    l = V(LEO, 540, 1640, .86, at((34.05, P(**dict(TRISTE, expr="triste"))), (34.5, P(**dict(TRISTE, curva=9, agacha=18, expr="triste")), .4)), idle=.5)
    def apaga(cr, t, d): X.cinza(cr, min(.95, t * 3)); X._grad(cr, 540, 1420, 190, 620, (.10, .08, .22), 0, .62 * min(1, t * 3))
    return plano("patio_escola", bk + [apaga, l], cam=(540, 1250, 1.12))


@pl(34.85, clima="frio")
def lanche():                                                                  # metade do lanche guardada pra um amigo que nao vem
    def parede(cr, t, d): cr.save(); cr.scale(2.1, 2.1); cr.translate(-60, -610); imagem(cr, "patio_escola"); cr.restore(); cr.set_source_rgba(.74, .80, .93, .30); cr.paint()
    def f(cr, t, d):
        rrect(cr, -60, 1010, 1200, 210, 20, hexc("#2E8BE0"), lw=11); linha(cr, [(-60, 1050), (1140, 1050)], (1, 1, 1), 12, .28); rrect(cr, -60, 1220, 1200, 60, 10, hexc("#1F6BB5"), lw=11)
        def pao(x, y, r):
            cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(1.5, 1.5); ellipse(cr, 0, 104, 140, 14, (.1, .06, .2), stroke=False, alfa=.25)
            for q, c, h in ((40, "#E9B872", 62), (14, "#7DB957", 34), (-8, "#F7C948", 28), (-66, "#E9B872", 66)): rrect(cr, -130, q, 260, h, 24, hexc(c), lw=6)
            linha(cr, [(-95, -46), (40, -46)], (1, 1, 1), 9, .4); cr.restore()
        k = ease(min(1, max(0, (t - .18) / .38))); pao(250, 900, 0); x = 500 + 310 * k; pao(x, 900, .02 * sen(t * 5))
        v = max(0, (t - .60) / .2); braco_entra(cr, 330 + 200 * k - 60 * v, 2050, x - 40 - 90 * v, 1010 + 250 * min(1.6, v), LEO["camisa"], LEO["pele"], 170, .42)
    return plano(parede, [f], cam=(540, 960, 1.0))


pl(35.67, "passos:-32@35.75", clima="frio")(Z.v22)
pl(36.74, "boing:-36@37.0", clima="frio")(Z.v23)
pl(37.36, "passos:-34@37.4", clima="frio", cortes=[(38.5, fc(330, 1235, 2.0)), (39.2, None)])(Z.v24)
pl(39.84, "ov_sopro:-32@41.7", "boing:-28@42.25", cortes=[(0, fc(400, 1225, 2.0)), (41.06, (400, 1560, 2.1)), (41.86, None), (42.72, (585, 1330, 1.6))])(Z.v25)
pl(43.42)(Z.v26)


@pl(44.22, "orbe:-32@44.25", clima="dentro")
def viu():
    return plano(olhao(J, lambda t: (-.75 * ease(min(1, t / .12)), 0), abre=lambda t: .55 + .45 * ease(min(1, max(0, (t - .1) / .12)))), [], cam=(540, 960, 1.0))


pl(44.62, "vaso:-30@44.86", clima="poente")(Z.v26)
pl(45.40, clima="poente", cortes=[(0, (540, 1200, 1.3)), (45.95, fc(540, 1050, 2.1))])(Z.v27)


@pl(47.20, "papel_amassa:-26@47.95", clima="dentro")
def irmaos():                                                                  # a foto dos dois, que rasga no meio
    q = T(47.94)
    def f(cr, t, d):
        u = max(0, t - q); e = B.pop(t, 0, .24); k = 1 - math.exp(-u * 7)
        for l in ((-1, 1) if u else (0,)):
            cr.save(); cr.translate(540 + l * 120 * k, 860 + 26 * k); cr.rotate(-.04 + l * .13 * k + .035 * sen(t * 6) + (.02 * sen(t * 60) if -.2 < t - q < 0 else 0)); cr.scale(1.62 * e, 1.62 * e); foto(cr, t, l); cr.restore()
    return plano(raios("#E9B872", "#F4D3A0"), [f, riscos(540, 860, q, .3, 10, 120, 420, (1, 1, 1), 14)], cam=(540, 960, 1.0))


pl(48.20, "janela_fecha:-30@49.05")(Z.v29)
pl(49.38, "ov_corrida:-36@50.1", clima="dentro", cortes=[(50.1, (290, 1330, 1.85)), (50.62, (760, 1300, 1.6))])(Z.v30)
pl(51.10, "boing:-32@51.95", clima="dentro")(Z.v31)
pl(52.43, "suspiro:-28@53.2", clima="poente", cortes=[(53.2, (540, 1130, 1.9))])(Z.v32)
pl(54.17, "portao:-34@54.25", "passos:-30@54.6", clima="poente", cortes=[(55.3, (620, 1250, 1.75))])(Z.v33)
pl(56.79, "passos:-32@57.0", clima="poente", cortes=[(58.8, (600, 1330, 1.8))])(Z.v34)
pl(59.92, "passos:-28@60.0", clima="poente")(Z.v35)


@pl(61.25, "orbe:-32@61.9", clima="poente", cortes=[(61.98, (540, 1290, 2.4))])
def outra_metade():                                                            # o Valdir tem a outra metade
    a = V(VD, 540, 1720, 1.12, at((61.25, P(expr="serio", olhar=(.3, 0))), (61.45, P(**dict(SEGURA, expr="triste", olhar=(.1, .9), curva=5)))))
    def ft(cr, t, d):
        e = B.pop(t, T(61.45), .25)
        if e > 0: cr.save(); cr.translate(480, 1330 + 4 * sen(t * 5)); cr.rotate(.05 * sen(t * 4)); cr.scale(.62 * e, .62 * e); foto(cr, t, 1); cr.restore()
    return plano("rua_prefeito", [nuvens(230, 2), folhas(5, 0, 1080, 400), a, ft], cam=(540, 1190, 1.5))


pl(62.83, "passos:-30@62.9", "passos:-30@64.0", clima="poente", cortes=[(63.55, (545, 1290, 2.2)), (63.98, None)])(Z.v37)


@pl(64.98, "impacto:-25@65.3", "vizinhos_oh:-30@65.5", clima="poente")
def batida():
    h = T(65.32)
    def x(l): return lambda t, d: 540 + l * (112 + (150 * (1 - t / h) if t < h else 60 * (1 - math.exp(-(t - h) * 9))))
    def am(t, d): u = t - h; return 0 if u < 0 else .24 * math.exp(-u * 7) * math.cos(u * 24)
    def pu(t, d): u = t - h; return 90 * sen(u / .34 * math.pi) if 0 < u < .34 else 0
    def mk(L, l): return V(L, x(l), 1730, 1.08, at((64.98, P(expr="serio", olhar=(.8, 0))), (65.32, P(expr="surpreso", be=150, bd=150, ae=20, ad=20, curva=12, olhar=(0, -.4)), .07), (65.8, P(expr="surpreso", curva=2, be=30, bd=30, ae=40, ad=40, olhar=(.5, .7)))), vira=l, amassa=am, pulo=pu, inclina=0)
    a, b = mk(J, -1), mk(VD, 1)
    def ft(cr, t, d):                                                            # as duas metades voam
        u = t - h
        if u > 0:
            for l in (-1, 1): cr.save(); cr.translate(540 + l * (60 + 400 * sen(min(1.5, u * 2))), 1130 - 1100 * u + 1150 * u * u); cr.rotate(l * (u * 3.2)); cr.scale(.36, .36); foto(cr, t, l); cr.restore()
    g = [V(L, xx, 1455, .62, at((64.98, P(expr="surpreso")), (65.36, dict(SUSTO, pulo=60), .12), (65.7, dict(SUSTO2))), vira=v) for L, xx, v in ((MAE, 130, 1), (LEO, 960, -1))]
    return plano("duas_casas", ceu() + g + [a, b, riscos(540, 1240, h, .42, 13, 90, 420, OURO, 16), poeira_pe(540, 1740, h, 10, 1.8), ft], cam=(540, 1180, 1.22))


@pl(66.26, "pagina:-28@66.75", clima="poente")
def encaixa():                                                                 # as metades caem no chao e se encaixam
    p = [T(66.62), T(66.80)]
    def f(cr, t, d):
        for l, L in ((-1, J), (1, VD)):
            for q in (0, 1): B._tubo(cr, [(540 + l * (330 + 150 * q), -80), (540 + l * (330 + 150 * q), 430)], 120, L["calca"]); B._sapato(cr, 540 + l * (330 + 150 * q), 470, 120, L, l)
        for l, q in zip((-1, 1), p):
            k = min(1, max(0, 1 - (q - t) / .42)); j = ease(min(1, max(0, (t - T(67.0)) / .25))); c = 1 - k
            X_ = 540 + l * (95 * (1 - j)) + l * 120 * sen(k * 9) * c; Y_ = 985 - 1400 * c
            cr.save(); cr.translate(X_ + 14, Y_ + 20 + 160 * c); cr.rotate(l * .15 * (1 - j)); cr.scale(1.22, 1.22); _rasgo(cr, l); cr.restore()
            cr.save(); cr.translate(X_, Y_); cr.rotate(l * (.15 * (1 - j) + .9 * c)); cr.scale(1.22, 1.22); foto(cr, t, l if t < T(67.27) else l); cr.restore()
        u = t - T(67.25)
        if u > 0: cr.save(); cr.translate(540, 985); cr.scale(1.22, 1.22); foto(cr, t, 0); cr.set_source_rgba(1, 1, 1, .7 * max(0, 1 - u * 4)); cr.rectangle(-220, -270, 440, 540); cr.fill(); cr.restore()
    def chao(cr, t, d):
        cr.save(); cr.scale(4.0, 4.0); cr.translate(-405, -1440); imagem(cr, "duas_casas"); cr.restore(); cr.set_source_rgba(1, .8, .62, .2); cr.paint()
    return plano(chao, [f, lambda cr, t, d: [estrela(cr, 540 + 380 * math.cos(i * 1.05 + .4), 985 + 390 * sen(i * 1.05 + .4), 34 * max(0, sen(min(1, max(0, (t - T(67.3)) / .4)) * 3.14)), hexc("#FFF3C0"), stroke=True) for i in range(6)] and None], cam=(540, 960, 1.0))


pl(67.86, "ov_sopro:-32@68.0", "boing:-30@68.5", "coro_anjo:-34@68.8", clima="poente", cortes=[(69.1, fc(540, 1130, 1.8))])(Z.v40)


@pl(69.90, clima="dentro")
def pergunta():
    n = V(N, 540, 1730, 1.15, at((69.9, P(expr="serio")), (70.12, P(**dict(CINTURA, expr="serio"))), (70.62, P(bd=70, ad=-125, be=46, ae=-112, dedo=(False, True), frente=(False, True), curva=-3, expr="serio")), (71.15, P(**dict(OMBROS, expr="serio", cab=6)))), fala=True)
    return plano("sala_estar", [n], cam=fc(540, 1195, 1.7, .47), tela=[bal("Pra quem você tá\ndevendo uma desculpa?", 540, 330, (540, 480), tam=62, ini=.05)])


if __name__ == "__main__":
    import re; from pathlib import Path
    R = Path("/mnt/project-files/fabrica/estudio/motor/roteiros"); velho = (R / "N70-quem-deve-anda-de-costas.ep").read_text(); cab, corpo = velho.split("---\n", 1)
    cab = cab.replace("id: N70\n", "id: N70V\n").replace("saida: N70-", "saida: N70V2-").replace("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo").replace("energia: firme", "energia: nao")
    falas = [l for l in corpo.splitlines() if l.strip() and not l.strip().startswith(">")]; fr = json.loads(Path("/mnt/project-files/producao/N70/tempos.json").read_text()); tot = fr["total"]; cs = [f["corte"] for f in fr["frases"]]; out = []
    bib = {p.stem for p in Path("/mnt/project-files/som/biblioteca").glob("*.mp3")}; usados = 0
    for i, f in enumerate(falas):
        a, b = cs[i], cs[i + 1] if i + 1 < len(cs) else tot; out.append(f); dentro = [p for p in PLANOS if a - .02 <= p[0] < b - .02]
        ant = [p for p in PLANOS if p[0] < a - .02]
        if not dentro or dentro[0][0] > a + .03: dentro = [(a, ant[-1][1], ())] + dentro; print("continua", ant[-1][1], "em", a)
        for ini, nome, sons in dentro:
            ss = []
            for s in sons:
                m = re.match(r"(\w+):(-\d+)@([\d.]+)(~[\d.]+)?", s)
                if m[1] in bib: ss.append(f"{m[1]}:{m[2]}@{max(0, (float(m[3]) - a) / (b - a)):.3f}{m[4] or ''}")
            out.append(f"  >@{max(0, (ini - a) / (b - a)):.4f} encena vivo70b.{nome}" + (" som=" + ",".join(ss) if ss else "")); usados += 1
    (R / "N70V2-quem-deve-anda-de-costas-vivo.ep").write_text(cab + "---\n" + "\n".join(out) + "\n"); print(len(PLANOS), "planos", usados)
