"""PALCO (30/12/2026): a caixa de ferramentas de encenacao tirada do estudo quadro a quadro do Vitinho. Serve para qualquer episodio.
Regras que ela ajuda a cumprir (todas medidas no video dele):
  1. uma ideia por plano; um corte a cada 0,7 s em media; cada frase muda de LUGAR ou de TAMANHO de plano
  2. acao em cadeia: causa -> efeito -> reacao, cada pedaco com 0,2 a 0,4 s; quem nao age fica quase parado
  3. lugar e objeto proprios da historia, uma cor dominante por lugar, traco do fundo mais claro e fino que o do boneco
  4. boca so mexe em quem fala; olho, mao, pe e objeto ganham close proprio
  5. camera nunca balanca nem desliza: corte seco, ou 3 cortes seguidos cada vez mais perto (degraus)
Uso: from palco import *;  @pl(inicio, "som:ganho@segundo", clima=, cortes=[(segundo, camera)]) def cena(): return plano(cen(fundo), [atores], cam=...)
Todos os tempos sao segundos do VIDEO; T(a) vira tempo do plano."""
import sys, cairo
from vivo import *
import vivo as X
PLANOS, CORTES, CLIMA = [], {}, {}
_I, _U = [0.0], [""]


def T(a): return a - _I[0]
def at(*ks, dur=.22): return atua(*[(T(k[0]) if i else 0, *k[1:]) for i, k in enumerate(ks)], dur=dur)
def ate(x0, x1, a, b, suave=False): return vai(x0, x1, b - a, T(a), suave)
def k01(t, a, b): return min(1.0, max(0.0, (t - T(a)) / (b - a)))
def ek(t, a, b): return ease(k01(t, a, b))


def pl(ini, *sons, clima="dia", cortes=()):
    """registra um plano. o nome vira p00, p01... na ordem."""
    def dec(f):
        nome = f"p{len(PLANOS):02d}"; CORTES[nome], CLIMA[nome] = list(cortes), clima
        def g():
            def liga(): _I[0] = ini; _U[0] = nome
            liga(); c = f()
            def h(cr, t, d): liga(); c(cr, t, d)
            return h
        g.__name__ = nome; g.raw = f; PLANOS.append((ini, nome, sons, f.__name__)); sys.modules[f.__module__].__dict__[nome] = g; return f
    return dec


def cen(f, linha="#5A5070", fino=.74, veu=0.0, cor=(1, .98, .93)):
    """fundo com traco colorido e fino, para o boneco saltar na frente. veu = quanto o fundo clareia."""
    def g(cr, t, d):
        a, L0 = B.K.get("fino", 1.0), B.LINHA; B._TR.append((hexc(linha), 5.0)); B.K["fino"] = fino; B.LINHA = hexc(linha)
        try: f(cr, t, d)
        finally: B._TR.pop(); B.K["fino"] = a; B.LINHA = L0
        if veu: cr.set_source_rgba(*cor, veu); cr.paint()
    return g


def plano(fundo, coisas, cam=(540, 960, 1.0), tela=(), clima=None, livre=False):
    """livre=True: a camera pode passar da borda do cenario (os lugares de cen70 tem folga de 250 px)."""
    cs, i0 = CORTES.get(_U[0], []), _I[0]; cl = clima or CLIMA.get(_U[0], "dia")
    def c(t, d):
        r = cam(t, d) if callable(cam) else cam
        for a, q in cs:
            if t + i0 >= a - 1e-3: r = q or (cam(t, d) if callable(cam) else cam)
        return r
    ordem = sorted(coisas, key=lambda q: 0 if getattr(q, "atras", 0) else 1)
    def des(cr, t, d):
        if livre: cr.save(); B.camera(cr, *c(t, d))
        if fundo: fundo(cr, t, d)
        for q in ordem: (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d)
        if livre: cr.restore()
    return cena(None, [], antes=[des], cam=(lambda t, d: (540, 960, 1.0)) if livre else c, fx=[C.tela(X.luz(cl))] + [C.tela(f) for f in tela])


def alcance(L, s, x, y, lado=1, vira=1, agacha=0.0, fora=True, giro=0.0, inclina=0.0):
    """angulos (ombro, cotovelo) para a MAO chegar no ponto (x, y) contado a partir do meio dos pes, em pixels do cenario. lado -1 = braco 'be/ae', 1 = 'bd/ad'.
    Assim a mao segura o objeto de verdade, em vez de ficar perto dele."""
    ad = L["adulto"]; kc = B.K["corpo"] if not ad else 1 + (B.K["corpo"] - 1) * .5
    hip, th, tw, arm = ((290, 250, 204, 198) if ad else (190, 190, 170, 136)); hip, th, arm = hip * kc, th * kc, arm * kc
    sx, sy = lado * (tw * L["largo"] * .42 + 1), -(hip + th - 22) + (28 if ad else 22) + 31 + agacha; c = arm * .5
    lg, vg = (1 if giro >= 0 else -1), abs(giro)
    if vg > .3: sx = lado * (tw * L["largo"] * (1 - .10 * vg) * .42 + 1) + (-lg * tw * .10 * vg if lado == lg else lg * tw * .16 * vg)
    q = math.radians(-inclina); px, py = x / s * vira, y / s; px, py = px * math.cos(q) - py * math.sin(q), px * math.sin(q) + py * math.cos(q)
    vx, vy = px - sx, py - sy; D = min(2 * c * .999, max(8, math.hypot(vx, vy))); a = math.atan2(-vx, vy); f = math.degrees(math.acos(D / (2 * c))) * (1 if fora else -1)
    return -lado * math.degrees(a) + f, -2 * f


def mao(cr, lado=1):
    """onde esta a mao do ULTIMO boneco desenhado (lado -1 = braco 'be', 1 = braco 'bd'), na coordenada do cenario."""
    return cr.device_to_user(*B.MAOS[lado])


def pe(cr, lado=1):
    """onde esta o tornozelo do ULTIMO boneco desenhado (lado -1 ou 1), na coordenada do cenario."""
    return cr.device_to_user(*B.PES[lado])


def onde(a, t, lado=1, d=1.0):
    """posicao da mao de um ator no segundo t do plano, sem desenhar na tela (para por um objeto fixo ali)."""
    sf = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None); a.desenhar(cairo.Context(sf), t, d); return B.MAOS[lado]


def rosto(L, y, s): return y - (610 if L["adulto"] else 465) * s
def fc(x, yr, z, h=.40): return (x, yr + (.5 - h) * 1920 / z, z)              # camera com o rosto (yr) na altura h da tela
def face(L, x, y, s, z, h=.40): return fc(x, rosto(L, y, s), z, h)


# ============================================================ fundos de efeito
def raios(c1, c2, x=540, y=900, gira=.10):
    def f(cr, t, d):
        cr.set_source_rgb(*hexc(c1)); cr.paint(); cr.set_source_rgba(*hexc(c2), .55)
        for i in range(12):
            a = i * 6.2832 / 12 + .13 + gira * t; cr.new_path(); cr.move_to(x, y); cr.line_to(x + 2400 * math.cos(a), y + 2400 * sen(a)); cr.line_to(x + 2400 * math.cos(a + .26), y + 2400 * sen(a + .26)); cr.close_path(); cr.fill()
        X._grad(cr, x, y, 40, 900, (1, 1, .9), .5, 0)
    return f


def chapado(c1, c2=None):
    def f(cr, t, d): X.__dict__["_deg"](cr, c1, c2 or c1)
    return f


def _deg(cr, a, b, y1=1920):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)); g.add_color_stop_rgb(1, *hexc(b)); cr.set_source(g); cr.paint()


X._deg = _deg


# ============================================================ brilhos, pancada, fumaca, papel
def brilho4(cr, x, y, r, cor=(1, 1, 1), alfa=1.0, rot=0.0):
    """estrelinha de 4 pontas."""
    if r < 1: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.new_path(); cr.move_to(r, 0)
    for i in range(1, 5): a = i * 1.5708; b = a - .7854; cr.curve_to(r * .10 * math.cos(b), r * .10 * sen(b), r * .10 * math.cos(b), r * .10 * sen(b), r * math.cos(a), r * sen(a))
    cr.close_path(); cr.set_source_rgba(*cor, alfa); cr.fill(); cr.restore()


def estouro(x, y, ini=0.0, dur=.5, r=230, cores=("#FFFFFF", "#FFE58A", "#FF9FB8", "#9FF0D8"), n=14):
    """a troca do Vitinho: clarao curto, riscos coloridos que abrem e estrelinhas. SEM anel: o Gio nao quer circulo em volta de nada."""
    def f(cr, t, d):
        u = (t - ini) / dur
        if not 0 <= u < 1: return
        k = 1 - (1 - u) ** 3; a = 1 - u ** 2
        if u < .28: X._grad(cr, x, y, 0, r * (.55 + .5 * k), (1, 1, .92), .62 * (1 - u / .28), 0)
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(n):
            q = i * 6.283 / n + .4 * sen(i * 3.3); e = .7 + .5 * abs(sen(i * 1.9)); r0, r1 = r * (.42 + .78 * k) * e, r * (.60 + .98 * k) * e
            cr.new_path(); cr.move_to(x + r0 * math.cos(q), y + r0 * sen(q)); cr.line_to(x + r1 * math.cos(q), y + r1 * sen(q)); cr.set_source_rgba(*hexc(cores[i % len(cores)]), a); cr.set_line_width(12 * (1 - u) + 2); cr.stroke()
            if i % 2: brilho4(cr, x + r1 * 1.10 * math.cos(q + .2), y + r1 * 1.10 * sen(q + .2), 34 * sen(min(1, u * 1.3) * 3.14), hexc(cores[(i // 2) % 2]), 1)
    return f


def pancada(x, y, ini=0.0, dur=.17, r=250, cor="#FFD84D", txt=None):
    """estrela de pancada: aparece cheia, some em 5 quadros."""
    def f(cr, t, d):
        u = (t - ini) / dur
        if not 0 <= u < 1: return
        e = .75 + .35 * min(1, u * 3); 
        for q, c, l in ((1.0, cor, 9), (.60, "#FFFFFF", 0)):
            cr.new_path()
            for i in range(24): a = i * 6.283 / 24 + .1; R = r * e * q * ((1.0 + .22 * sen(i * 2.3)) if i % 2 else .62); (cr.move_to if i == 0 else cr.line_to)(x + R * math.cos(a), y + R * sen(a))
            cr.close_path(); B.fill_stroke(cr, hexc(c), lw=l or 1, stroke=bool(l))
        if txt: texto(cr, txt, x, y + 30, 90, B.LINHA)
    return f


def fumaca(x, y, ini=0.0, dur=.6, r=150, cor="#FFFFFF", n=9, sobe=60):
    """bola de fumaca que infla e some."""
    def f(cr, t, d):
        u = (t - ini) / dur
        if not 0 <= u < 1: return
        k = 1 - (1 - u) ** 3; e = 1 if u < .45 else 1 - ((u - .45) / .55) ** 1.5; pts = [(x + r * (.30 + .50 * k) * math.cos(i * 6.283 / n + .3) * (1 + .15 * sen(i * 4)), y - sobe * u + r * (.25 + .40 * k) * sen(i * 6.283 / n + .3), r * (.34 + .16 * sen(i * 2.9)) * (.5 + .6 * k) * e) for i in range(n)] + [(x, y - sobe * u, r * .85 * (.6 + .4 * k) * e)]
        B._bolhas(cr, pts, hexc(cor)); [circ(cr, a - q * .2, b - q * .25, q * .35, (1, 1, 1), stroke=False, alfa=.5) for a, b, q in pts[::3] if q > 8]
    return f


def vapor(x, y, ini=0.0, n=3, larg=150, alt=260, lw=20, cor=(1, 1, 1)):
    """fumacinha quente em riscos que sobem ondulando (comida saindo do forno, cafe). (x, y) = de onde sai."""
    def f(cr, t, d):
        u = t - ini
        if u < 0: return
        for i in range(n):
            k = min(1, u / .22); x0 = x + (i - (n - 1) / 2) * larg; h = alt * (.72 + .28 * abs(sen(i * 2.3 + 1))) * k; pts = [(x0 + 18 * sen(j * .50 - t * 13 + i * 1.7) * (.35 + j / 14), y - h * j / 14) for j in range(15)]
            for w, c, a in ((lw + 12, B.LINHA, .85), (lw, cor, 1)): cr.new_path(); [cr.line_to(*p) for p in pts]; cr.set_source_rgba(*c, a); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    return f


def papelada(x, y, ini=0.0, n=26, forca=900, cores=("#F7C948", "#F2879B", "#6BC2B4", "#8E7CC9", "#FFFFFF"), tam=20, dur=1.6, leque=3.14, dire=-1.57):
    """papelzinho que explode do ponto e cai girando."""
    def f(cr, t, d):
        u = t - ini
        if not 0 <= u < dur: return
        for i in range(n):
            h = sen(i * 91.7) * 43758.5 % 1; g = sen(i * 47.3) * 24634.6 % 1; a = dire + (h - .5) * leque; v = forca * (.45 + .6 * g); at_ = 1 - math.exp(-u * 3.2)
            X_, Y_ = x + v * math.cos(a) * at_ * .55 + 26 * sen(u * 5 + i), y + v * sen(a) * at_ * .55 + 420 * u * u; w = tam * (.7 + .6 * g)
            cr.save(); cr.translate(X_, Y_); cr.rotate(u * (4 + 6 * h) * (1 if i % 2 else -1)); cr.scale(1, .35 + .65 * abs(sen(u * 7 + i))); rrect(cr, -w / 2, -w * .35, w, w * .7, 3, hexc(cores[i % len(cores)]), stroke=False, alfa=min(1, (dur - u) * 3)); cr.restore()
    return f


def pisca(pts, ini=0.0, per=.55, r=34, cor=(1, 1, 1)):
    """estrelinhas que piscam em pontos fixos (dente, objeto novo)."""
    def f(cr, t, d):
        for i, (x, y) in enumerate(pts):
            u = ((t - ini) / per - i * .37); 
            if t >= ini and u > 0: k = sen((u % 1) * 3.1416); brilho4(cr, x, y, r * k * (1 - .25 * (i % 2)), cor, 1)
    return f


def notas(x, y, n=5, cor="#FFFFFF", larg=380, alt=420):
    def f(cr, t, d):
        T_ = B.K.get("tg", t)
        for i in range(n):
            k = (T_ * .75 + i / n) % 1; X_, Y_ = x + (i / max(1, n - 1) - .5) * larg + 34 * sen(k * 7 + i), y - alt * k; e = .9 * min(1, k * 6) * min(1, (1 - k) * 4)
            if e <= .02: continue
            cr.save(); cr.translate(X_, Y_); cr.rotate(.25 * sen(k * 9 + i)); cr.scale(e, e); c = hexc(cor)
            for w, q in ((22, B.LINHA), (11, c)): linha(cr, [(18, -6), (18, -86)], q, w); linha(cr, [(18, -86), (58, -70)], q, w)
            ellipse(cr, 0, 0, 25, 19, c, lw=6); cr.restore()
    return f


def gotas(x, y, ini=0.0, n=8, v=520, dur=.55, cor="#7CC4F2", tam=15, sai=.07, leque=2.7):
    """espirro de agua / suor: gota com rabinho, apontada pra onde vai. sai = quanto ja andou quando aparece (v * sai pixels; ponha o raio da cabeca pra nascer na beirada dela)."""
    def f(cr, t, d):
        u = t - ini
        if not 0 <= u < dur: return
        for i in range(n):
            a = -1.57 + (i / (n - 1) - .5) * leque; q = .6 + .5 * abs(sen(i * 3.7)); r = v * sai + v * q * u; X_, Y_ = x + r * math.cos(a), y + r * sen(a) + 1150 * u * u; s = tam * (1 - u / dur * .5) * (.7 + .3 * (i % 2)); g = math.atan2(v * q * sen(a) + 2300 * u, v * q * math.cos(a))
            cr.new_path(); cr.arc(X_, Y_, s, g - 1.9, g + 1.9); cr.line_to(X_ - 2.5 * s * math.cos(g), Y_ - 2.5 * s * sen(g)); cr.close_path(); B.fill_stroke(cr, hexc(cor), lw=5)
    return f


# ============================================================ closes: olho, boca, braco
def braco_entra(cr, x0, y0, x, y, manga, pele, larg=92, k=.62, dedos=False):
    """braco grande que entra pela borda e termina na mao em (x, y)."""
    B._tubo(cr, [(x0, y0), (x, y)], larg * .78, pele); B._tubo(cr, [(x0, y0), (x0 + (x - x0) * k, y0 + (y - y0) * k)], larg * 1.12, manga, brilho=.2)
    m = math.hypot(x - x0, y - y0) or 1; ux, uy = (x - x0) / m, (y - y0) / m
    if dedos: B._tubo(cr, [(x, y), (x + ux * larg * 1.05, y + uy * larg * 1.05)], larg * .40, pele)
    circ(cr, x, y, larg * .56, pele, lw=9)
    if dedos: B._tubo(cr, [(x + ux * larg * .2, y + uy * larg * .2), (x + ux * larg, y + uy * larg)], larg * .40 - 9, pele, contorno=False)


def maozona(cr, x, y, s=1.0, rot=0.0, pele=None, manga=None, dedos=(1, 1, 1, 1), pol=1.0, vira=1, braco=900, leque=.06, unha=None, pol_ang=.75):
    """mao gigante vista pelas costas; (x, y) = meio da palma, dedos pra baixo (rot gira; vira=-1 troca o lado do polegar).
    dedos = quanto cada um esta esticado (0 = fechado, 1 = aberto, 1.4 = comprido); leque = abertura entre eles; unha = cor do esmalte."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s * vira, s); lw = B.LW
    B._tubo(cr, [(0, -braco), (0, -110)], 156, pele); B._tubo(cr, [(0, -braco), (0, -290)], 226, manga, brilho=.2); rrect(cr, -122, -250, 244, 62, 24, cla(manga, .14), lw=9)
    pts = []
    for i in range(4):
        a = leque[i] if isinstance(leque, (tuple, list)) else (i - 1.5) * leque * 2; x0 = (i - 1.5) * 62; q = 34 + (150, 186, 172, 126)[i] * dedos[i]; pts.append(((x0, 64), (x0 + sen(a) * (64 + q), 64 + math.cos(a) * q)))
    pg = ((-74, 0), (-74 - (40 + 112 * pol) * sen(pol_ang), 0 + (40 + 112 * pol) * math.cos(pol_ang)))
    for a, b in [pg] + pts: B._tubo(cr, [a, b], 68, pele)
    rrect(cr, -126, -124, 252, 226, 86, pele, lw=lw)
    for a, b in [pg] + pts: B._tubo(cr, [a, b], 68 - lw - 1, pele, contorno=False)
    rrect(cr, -126 + lw * .5, -124 + lw * .5, 252 - lw, 226 - lw, 82, pele, stroke=False)
    for i in range(3): linha(cr, [((i - 1) * 62, 74), ((i - 1) * 62, 108)], esc(pele, .30), 6)
    for a, b in [pg] + pts:
        m = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = (b[0] - a[0]) / m, (b[1] - a[1]) / m
        if m > 60: cr.save(); cr.translate(b[0] + ux * 10, b[1] + uy * 10); cr.rotate(math.atan2(-ux, uy)); rrect(cr, -17, -14, 34, 36, 15, unha or cla(pele, .38), lw=5); cr.restore()
    cr.restore()


def olhao(L, olhar, abre=1.0, triste=0.0, reflexo=None, lagrima=None, pisca=None, fundo2=None):
    """close extremo de um olho. olhar(t) -> (x, y) -1..1; reflexo(cr, t) desenha dentro da iris (raio 170); lagrima = segundos ate a gota cair."""
    def f(cr, t, d):
        pele = L["pele"]; cr.set_source_rgb(*pele); cr.paint(); X._grad(cr, 540, 760, 420, 1250, (.35, .10, .22), 0, .30)
        x, y, rx, ry = 540, 830, 420, 345; ox, oy = olhar(t); ab = abre(t) if callable(abre) else abre
        if pisca is not None and 0 < t - pisca < .2: ab *= abs((t - pisca) / .1 - 1)
        ellipse(cr, x - 40, y + 500, 360, 120, (.95, .42, .40), stroke=False, alfa=.32)
        def forma(): cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 6.2832); cr.restore(); cr.close_path()
        forma(); cr.set_source_rgb(1, 1, 1); cr.fill(); cr.save(); forma(); cr.clip()
        px, py, ir = x + ox * 175, y + oy * 115, 250
        circ(cr, px, py, ir, L["iris"], lw=16); cr.set_line_width(5); cr.set_source_rgba(*cla(L["iris"], .35), .8)
        for i in range(40): a = i * .157; cr.new_path(); cr.move_to(px + 150 * math.cos(a), py + 150 * sen(a)); cr.line_to(px + (218 + 14 * (i % 3)) * math.cos(a), py + (218 + 14 * (i % 3)) * sen(a)); cr.stroke()
        circ(cr, px, py, 186 if reflexo else 132, (.09, .06, .13), stroke=False)
        if reflexo:
            cr.save(); cr.new_path(); cr.arc(px, py, 180, 0, 6.3); cr.clip(); cr.translate(px, py); reflexo(cr, t); cr.restore(); cr.new_path(); cr.arc(px, py, 183, 0, 6.3); cr.set_source_rgb(.09, .06, .13); cr.set_line_width(9); cr.stroke()
        (circ(cr, px + 104, py - 118, 50, (1, 1, 1), stroke=False), circ(cr, px - 112, py + 104, 24, (1, 1, 1), stroke=False, alfa=.9)) if not reflexo else (ellipse(cr, px + 150, py - 142, 40, 34, (1, 1, 1), stroke=False), circ(cr, px - 160, py + 138, 17, (1, 1, 1), stroke=False, alfa=.9))
        g = cairo.LinearGradient(0, y - ry, 0, y); g.add_color_stop_rgba(0, .15, .10, .32, .36); g.add_color_stop_rgba(1, .15, .10, .32, 0); cr.set_source(g); cr.paint()
        if lagrima: ellipse(cr, x, y + ry - 6, 350, 30 + 66 * min(1, t / lagrima), (.66, .87, 1), stroke=False, alfa=.78); ellipse(cr, x - 120, y + ry - 40 * min(1, t / lagrima), 60, 9, (1, 1, 1), stroke=False, alfa=.7)
        h = 2 * ry * (1 - ab) + ry * .55 * triste
        if h > 3:
            cr.new_path(); cr.move_to(x - rx - 20, y - ry - 20); cr.line_to(x + rx + 20, y - ry - 20); cr.line_to(x + rx + 20, y - ry + h); cr.curve_to(x + 150, y - ry + h + 34, x - 150, y - ry + h + 34, x - rx - 20, y - ry + h); cr.close_path()
            cr.set_source_rgb(*esc(pele, .10)); cr.fill_preserve(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(17); cr.stroke()
        cr.restore(); forma(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(19); cr.stroke()
        if lagrima and t > lagrima * .6:
            k = (t - lagrima * .6) / .7; Y = y + ry + 30 + 620 * k * k; cr.new_path(); cr.move_to(x + 60, Y - 110); cr.curve_to(x + 135, Y, x + 115, Y + 75, x + 60, Y + 75); cr.curve_to(x + 5, Y + 75, x - 15, Y, x + 60, Y - 110); B.fill_stroke(cr, (.66, .87, 1), lw=10)
        cs = esc(L["cabelo"], .3); b = 60 * triste; cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.new_path(); cr.move_to(x - 330, y - 455 + b * .4 - 60 * (ab - 1)); cr.curve_to(x - 120, y - 575, x + 140, y - 580 - b, x + 330, y - 465 - b); cr.set_source_rgb(*cs); cr.set_line_width(80); cr.stroke()
        if L["oculos"]: cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(rx + 62, ry + 62); cr.arc(0, 0, 1, 0, 6.3); cr.restore(); cr.set_source_rgb(*B.LINHA); cr.set_line_width(26); cr.stroke()
    return f


def bocao(L, dentes=True, bravo=0.0, janela=None):
    """close extremo da boca de quem esta falando, seguindo a voz (vivo.voz_em)."""
    def f(cr, t, d):
        pele = L["pele"]; cr.set_source_rgb(*pele); cr.paint(); X._grad(cr, 540, 860, 420, 1250, (.35, .10, .22), 0, .30); ab, lg = X.voz_em() if janela is None or janela[0] <= t <= janela[1] else (0, .8); x, y = 540, 880
        for l in (-1, 1): ellipse(cr, x + l * 440, y - 70, 170, 120, (.95, .42, .40), stroke=False, alfa=.42)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.new_path(); cr.move_to(x - 62, y - 430); cr.curve_to(x - 40, y - 350, x + 40, y - 350, x + 62, y - 430); cr.set_source_rgb(*esc(pele, .55)); cr.set_line_width(26); cr.stroke()
        w = 250 + 170 * lg + 20 * ab; h = 26 + 400 * ab; y0 = y - 60 - 60 * ab; red = 1 - min(1, lg); c = (-40 if not bravo else 10) * lg
        cr.new_path(); cr.move_to(x - w, y0 + c + h * .30 * red); cr.curve_to(x - w * .75, y0 - h * .22 * red, x + w * .75, y0 - h * .22 * red, x + w, y0 + c + h * .30 * red)
        cr.curve_to(x + w * 1.02, y0 + h * .72, x + w * .55, y0 + h, x, y0 + h); cr.curve_to(x - w * .55, y0 + h, x - w * 1.02, y0 + h * .72, x - w, y0 + c + h * .30 * red); cr.close_path(); p = cr.copy_path()
        cr.set_source_rgb(.50, .11, .18); cr.fill(); cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
        if ab > .06:
            ellipse(cr, x, y0 + h * 1.02, w * .66, h * .44, (.94, .47, .47), lw=9)
            if dentes: B.ret(cr, x - w * 1.1, y0 - h * .4, 2.2 * w, h * .4 + min(86, h * .32), (1, 1, 1)); linha(cr, [(x - w, y0 + min(86, h * .32)), (x + w, y0 + min(86, h * .32))], lw=9); [linha(cr, [(x + i * 110, y0 - 60), (x + i * 110, y0 + min(86, h * .32))], (.75, .75, .82), 6) for i in (-2, -1, 0, 1, 2)]
        cr.restore(); cr.new_path(); cr.append_path(p); cr.set_source_rgb(*B.LINHA); cr.set_line_width(20); cr.stroke()
        if L["bigode"]:
            m = y0 - 70 - 30 * ab; cr.new_path(); cr.move_to(x, m - 90); cr.curve_to(x + 170, m - 190, x + 400, m - 60, x + 470, m + 90); cr.curve_to(x + 300, m + 120, x + 130, m + 90, x, m + 20); cr.curve_to(x - 130, m + 90, x - 300, m + 120, x - 470, m + 90); cr.curve_to(x - 400, m - 60, x - 170, m - 190, x, m - 90); cr.close_path(); B.fill_stroke(cr, L["bigode"], lw=18)
    return f


# ============================================================ transicoes que contam historia (sem mexer a camera)
def iris(a, b, x, y, ini, dur=.45):
    """a cor (cena b) nasce num ponto da tela e engole a cena a: mancha de tinta com borda ondulada e brilhos, sem anel."""
    def f(cr, t, d):
        a(cr, t, d); u = (t - T(ini)) / dur
        if u <= 0: return
        if u >= 1: b(cr, t, d); return
        R = 1420 * ease(min(1, .10 + .90 * u)) + 90
        def onda(q): return R * (1 + .075 * sen(q * 5 + t * 5) + .045 * sen(q * 9 - t * 8))
        cr.save(); cr.new_path()
        for i in range(73): q = i * 6.2832 / 72; cr.line_to(x + onda(q) * math.cos(q), y + onda(q) * sen(q))
        cr.close_path(); cr.clip(); b(cr, t, d); cr.restore()
        for i in range(22): q = i * .2856 + .3 * sen(i * 2.7); z = onda(q) + 26 * sen(i * 5.1); brilho4(cr, x + z * math.cos(q), y + z * sen(q), 26 + 22 * abs(sen(t * 14 + i * 1.7)), hexc(("#FFFFFF", "#FFE58A", "#FFC2D4", "#B8F5E4")[i % 4]), 1, i * .4)
    return f


def divide(a, b, cor=None, vertical=False, off=480):
    """tela dividida: a em cima (ou esquerda), b embaixo (ou direita)."""
    def f(cr, t, d):
        for i, q in enumerate((a, b)):
            cr.save(); cr.new_path(); cr.rectangle(*((i * 540, 0, 540, 1920) if vertical else (0, i * 960, 1080, 960))); cr.clip(); cr.translate(*(((i * 2 - 1) * 270, 0) if vertical else (0, (i * 2 - 1) * off))); q(cr, t, d); cr.restore()
        if vertical: rrect(cr, 531, -20, 18, 1980, 2, cor or (1, 1, 1), lw=7)
        else: rrect(cr, -20, 951, 1120, 18, 2, cor or (1, 1, 1), lw=7)
    return f


def silhueta(q, cor="#24143A", k=None):
    """pinta q de uma cor so. k(t) = 1 silhueta .. 0 cor normal."""
    def f(cr, t, d):
        a = 1 if k is None else k(t); des = q.desenhar if hasattr(q, "desenhar") else q
        if a < 1: des(cr, t, d)
        if a > 0: cr.push_group(); des(cr, t, d); g = cr.pop_group(); cr.set_source_rgba(*hexc(cor), a); cr.mask(g)
    return f


def apaga_cor(a=lambda t: .95, foco=None):
    """tira a cor de tudo que ja foi desenhado; foco=(x, y, r) deixa um claro em volta."""
    def f(cr, t, d):
        k = a(t) if callable(a) else a; X.cinza(cr, k)
        if foco: X._grad(cr, foco[0], foco[1], foco[2], foco[2] * 3.2, (.10, .08, .22), 0, .60 * k)
    return f


def cinzento(q, a=.95):
    """desenha q sem cor (so ele, nao o fundo). a pode ser f(t). use ator com sombra=False: sombra transparente fica roxa."""
    def f(cr, t, d):
        cr.push_group(); (q.desenhar if hasattr(q, "desenhar") else q)(cr, t, d); g = cr.pop_group(); cr.set_source(g); cr.paint(); k = a(t) if callable(a) else a
        if k > 0:
            cr.save(); cr.set_operator(cairo.OPERATOR_HSL_SATURATION); cr.set_source_rgba(.5, .5, .5, k); cr.mask(g); cr.restore()
    return f


def girando(L, x, y, s, a, b, voltas=1.0, pose=None, ini=0.0, **k):
    """gira em volta do proprio eixo (como piao) entre os segundos a e b. ini = 0 de frente, .5 de costas."""
    v = V(L, 0, 0, s, pose or P(), anda=False, **k)
    def f(cr, t, d):
        u = k01(t, a, b); ph = 6.2832 * (ini + voltas * (1 - (1 - u) ** 2)); c = math.cos(ph); cr.save(); cr.translate(x(t, d) if callable(x) else x, y(t, d) if callable(y) else y); cr.scale(max(.30, abs(c)) if 0 < u < 1 else 1, 1); v.kw["costas"] = c < 0; v.desenhar(cr, t, d); cr.restore()
        if 0 < u < 1:
            X_, Y_ = (x(t, d) if callable(x) else x), (y(t, d) if callable(y) else y)
            for i in range(4):
                q = ph * 1.0 + i * 1.6; cr.save(); cr.translate(X_, Y_ - (120 + 130 * i) * s); cr.scale(1, .26); cr.new_path(); cr.arc(0, 0, (150 + 22 * (i % 2)) * s, q, q + 1.5); cr.restore(); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(1, 1, 1, .85 * (1 - u * .5)); cr.set_line_width(11 * s); cr.stroke()
    return f


def corda(cr, x0, y0, x1, y1, h, cor="#F2F2F2", lw=9):
    """corda de pular: h > 0 embaixo, h < 0 em cima."""
    for c, w in ((B.LINHA, lw + 9), (hexc(cor), lw)): cr.new_path(); cr.move_to(x0, y0); cr.curve_to(x0 + (x1 - x0) * .25, y0 + h * 1.33, x0 + (x1 - x0) * .75, y1 + h * 1.33, x1, y1); cr.set_source_rgb(*c); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()


# ============================================================ gente
CAB = ("#3A241C", "#6B4630", "#2A1D1A", "#C8632C", "#E8C26A", "#4A3226"); CAM = ("#E2553F", "#2E8BE0", "#F2C230", "#3FAE7C", "#B07BE0", "#F2879B", "#F08A3C", "#6BC2B4"); PEL = ("#F0C09A", "#8D5B3F", "#D9966B", "#F6D2B6", "#6E4630", "#E5A57A")


def pessoa(i, adulto=False):
    """figurante numero i: sempre o mesmo, menina com cara de menina (cabelo longo, coque, marias) e menino de menino."""
    fem = i % 2 == 0; tp = (("marias", "curto", "longo", "espetado", "marias", "cacheado") if not adulto else ("coque", "curto", "longo", "liso", "coque", "curto"))[i % 6]
    k = dict(pele=PEL[(i * 5) % 6], cabelo=CAB[(i * 7 + i // 6) % 6], tipo=tp, camisa=CAM[(i * 3 + i // 8) % 8], cor2="#F7C948", calca=("#4E5A7E", "#5A5C6B", "#7A5C8E")[i % 3], perna="longa" if adulto or i % 3 else "curta", oculos=i % 5 == 3)
    if adulto: k["adulto"] = True
    if fem: k["vestido"] = True
    L = B.look(**k)
    return dict(L, cilios=True, **({"brinco": hexc("#F2C230")} if tp in ("coque", "marias") else {})) if fem else L


def multidao(linhas, pose=None, expr="riso", adulto=False, pula=30, seed=0, vira=None, larg=1180, idle=.5, **k):
    """linhas = [(y, escala, quantos)] de tras para frente. pose e expr podem ser f(numero)."""
    out = []; c = seed
    for y, s, n in linhas:
        for j in range(n):
            x = 540 + (j - (n - 1) / 2) * (larg / n) + 18 * sen(c * 9.1); p = pose(c) if callable(pose) else (pose or P())
            out.append(V(pessoa(c, adulto(c) if callable(adulto) else adulto), x, y + 14 * sen(c * 5.3), s, p, vira=(vira or (1 if x < 540 else -1)), idle=idle, expr=expr(c) if callable(expr) else expr, pulo=(lambda t, d, c=c: pula * abs(sen(t * 8 + c * 1.7))) if pula else 0, **k)); c += 1
    return out


CURTO = {"ov_liga": "~0.4", "ov_corte": "~0.45", "ov_pisca": "~0.4", "ov_corrida": "~0.7", "trovao": "~1.3", "brilho": "~0.5", "impacto": "~0.7", "latido": "~0.6", "ov_sopro": "~0.5"}      # som que fica zumbindo depois da pancada: corta sozinho quando o roteiro nao diz a duracao


def grava(modulo, base_ep, saida_ep, troca, tempos, ident):
    """escreve o .ep (as falas do roteiro base + os planos daqui, com os sons no segundo certo)."""
    import re; from pathlib import Path
    R = Path("/mnt/project-files/fabrica/estudio/motor/roteiros"); cab, corpo = (R / base_ep).read_text().split("---\n", 1)
    for a, b in troca: assert a in cab, a; cab = cab.replace(a, b)
    falas = [l for l in corpo.splitlines() if l.strip() and not l.strip().startswith(">")]; fr = json.loads(Path(tempos).read_text()); tot = fr["total"]; cs = [f["corte"] for f in fr["frases"]]; out = []; falta = set()
    bib = {p.stem for p in Path("/mnt/project-files/som/biblioteca").glob("*.mp3")}
    for i, f in enumerate(falas):
        a, b = cs[i], cs[i + 1] if i + 1 < len(cs) else tot; out.append(f); dentro = [p[:3] for p in PLANOS if a - .02 <= p[0] < b - .02]; ant = [p for p in PLANOS if p[0] < a - .02]
        if not dentro or dentro[0][0] > a + .03: dentro = [(a, ant[-1][1], ())] + dentro; print("continua", ant[-1][1], ant[-1][3], "em", a)
        for ini, nome, sons in dentro:
            ss = []
            for s in sons:
                m = re.match(r"(\w+):(-\d+)@([\d.]+)(~[\d.]+)?", s); assert m, s
                if m[1] in bib: ss.append(f"{m[1]}:{m[2]}@{max(0, (float(m[3]) - a) / (b - a)):.3f}{m[4] or CURTO.get(m[1], '')}")
                else: falta.add(m[1])
            out.append(f"  >@{max(0, (ini - a) / (b - a)):.4f} encena {modulo}.{nome}" + (" som=" + ",".join(ss) if ss else ""))
    alvo = R / saida_ep; novo = cab + "---\n" + "\n".join(out) + "\n"
    if not alvo.exists() or alvo.read_text() != novo: import os; tmp = alvo.with_suffix(f".tmp{os.getpid()}"); tmp.write_text(novo); os.replace(tmp, alvo)          # so grava se mudou, e de uma vez so
    n = len(PLANOS) + sum(len([c for c in v if c[0]]) for v in CORTES.values()); print(len(PLANOS), "planos,", n, "imagens diferentes,", round(n / tot * 60, 1), "por minuto", ("| sons que nao existem: " + ", ".join(sorted(falta))) if falta else "")
