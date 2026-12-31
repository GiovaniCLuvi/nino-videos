"""Sistema de cenas: uma cena por frase, descrita em poucas linhas.
  cena(fundo, [ator(L, x, y, s, expr=..., anim=...)], cam=(cx, cy, z0, z1), fx=[...])
Qualquer parametro de ator pode ser funcao f(t, d)."""
import math
import bonecos_e as B
from bonecos_e import hexc, ease, lin, pop, rrect, circ, ellipse, poly, linha, texto, coracao, estrela, esc, cla
import base
from base import W, H, fundo as _fundo, cam as _cam, cab_y
import elenco as E

AMARELO = hexc("#F7C948")
DOURADO = hexc("#FFC93C")


def _v(x, t, d):
    return x(t, d) if callable(x) else x


# ============================================================ animacoes prontas (kw extras por tempo)
def _anim(nome, t, d, k):
    s = math.sin
    if nome == "fala":
        return dict(fala=True)
    if nome == "acena":
        return dict(bd=150 + 15 * s(t * 9), ad=-25 + 25 * s(t * 9))
    if nome == "bracos_cima":
        return dict(be=160 + 8 * s(t * 7), bd=160 - 8 * s(t * 7), ae=-10, ad=-10)
    if nome == "comemora":
        return dict(be=150 + 15 * s(t * 10), bd=150 - 15 * s(t * 10), ae=-30, ad=-30, pulo=max(0, s(t * 9)) * 40)
    if nome == "pula":
        return dict(pulo=max(0, s(t * 8 + k)) * 45)
    if nome == "treme":
        return dict(treme=3.0)
    if nome == "tapa_orelhas":
        return dict(be=125, bd=125, ae=125, ad=125, frente=(True, True))
    if nome == "tapa_olhos":
        return dict(be=105, bd=105, ae=150, ad=150, frente=(True, True))
    if nome == "maos_cintura":
        return dict(be=45, bd=45, ae=-115, ad=-115)
    if nome == "cruza":
        return dict(be=35, bd=35, ae=-150, ad=-150, frente=(True, True))
    if nome == "aponta":
        return dict(bd=88, ad=-4)
    if nome == "aponta_cima":
        return dict(bd=150, ad=0)
    if nome == "palmas":
        a = 70 + 10 * s(t * 18)
        return dict(be=a, bd=a, ae=-95 - 20 * s(t * 18), ad=-95 - 20 * s(t * 18), frente=(True, True))
    if nome == "maos_peito":
        return dict(be=40, bd=40, ae=-130, ad=-130, frente=(True, True))
    if nome == "maos_rosto":
        return dict(be=100, bd=100, ae=140, ad=140, frente=(True, True))
    if nome == "abraco_d":            # abraca alguem a direita
        return dict(be=75, bd=75, ae=-80, ad=-60, frente=(True, False))
    if nome == "abraco_e":
        return dict(be=75, bd=75, ae=-60, ad=-80, frente=(False, True))
    if nome == "lava":                # mexe as maos na frente (pia)
        return dict(be=60 + 10 * s(t * 8), bd=60 - 10 * s(t * 8), ae=-110, ad=-110, frente=(True, True))
    if nome == "lava_costas":          # de costas na pia: antebracos escondidos na frente do corpo
        return dict(be=28 + 8 * s(t * 8), bd=28 - 8 * s(t * 8 + 1), ae=-100, ad=-100, frente=(False, False))
    if nome == "ombros":
        return dict(be=30 + 15 * abs(s(t * 3)), bd=30 + 15 * abs(s(t * 3)), ae=-60, ad=-60, cab=4 * s(t * 3))
    if nome == "chora":
        return dict(expr="choro")
    if nome == "suspira":
        return dict(cab=6 * s(t * 1.5))
    if nome == "nega":
        return dict(cab=8 * s(t * 9))
    if nome == "sim":
        return dict(cab=3 * s(t * 8), olhar=(0, 0.4 * s(t * 8)))
    return {}


class ator:
    def __init__(self, L, x, y=1700, s=1.2, anim=(), entra=None, sai=None, cao=False, ini=0.0, fim=None, **kw):
        """entra/sai: ('e'|'d', segundos) caminhando da esquerda/direita. ini/fim: aparece/some (s)."""
        self.L, self.x, self.y, self.s, self.anim, self.kw = L, x, y, s, anim if isinstance(anim, (list, tuple)) else (anim,), kw
        self.entra, self.sai, self.cao, self.ini, self.fim = entra, sai, cao, ini, fim

    def pos(self, t, d):
        x = _v(self.x, t, d); y = _v(self.y, t, d)
        andar = 0.0
        if self.entra:
            lado, dur = self.entra
            k = ease(min(1, t / dur))
            x0 = -260 if lado == "e" else W + 260
            x = x0 + (x - x0) * k
            if t < dur:
                andar = t * 1.7
        if self.sai:
            lado, t0 = self.sai
            k = ease(max(0, (t - t0) / 1.4))
            x1 = -300 if lado == "e" else W + 300
            x = x + (x1 - x) * k
            if t > t0:
                andar = t * 1.7
        return x, y, andar

    def cabeca(self, t, d):
        x, y, _ = self.pos(t, d)
        if self.cao:
            return x + 138 * self.s * self.kw.get("vira", 1), y - 262 * self.s
        return x, cab_y(self.L, y, _v(self.s, t, d), self.kw.get("sentado", False))

    def desenhar(self, cr, t, d):
        if t < self.ini or (self.fim is not None and t > self.fim):
            return
        x, y, andar = self.pos(t, d)
        kw = {k: (v if k in ("mao_e", "mao_d") else _v(v, t, d)) for k, v in self.kw.items()}
        for i, a in enumerate(self.anim):
            kw.update(_anim(a, t, d, i + x * 0.01))
        if andar and "andar" not in kw:
            kw["andar"] = andar
            if self.cao:
                pass
            elif "vira" not in self.kw:
                kw["vira"] = 1
        s = _v(self.s, t, d)
        if base.ENERGIA and not self.cao:
            import energia
            energia.mexe_ator(kw, t, self.x * 0.01 if not callable(self.x) else 0.7, kw.get("sentado", False))
            hx, hy = self.cabeca(t, d)
            energia.registra(cr, hx, hy, s, kw.get("fala"))
        if self.cao:
            for k in ("fala", "be", "bd", "ae", "ad", "frente"):
                kw.pop(k, None)
            E.cachorro(cr, x, y, s, t, **kw)
        else:
            B.boneco(cr, x, y, s, t, self.L, **kw)


def cena(fundo=None, atores=(), cam=(540, 960, 1.0, 1.06), fx=(), antes=(), noite=0.0, tinta=None, foco=None, zf=(1.5, 1.6)):
    """cam = (cx, cy, z0, z1) ou funcao (t,d)->(cx,cy,z). foco = indice do ator: camera na cabeca dele com zoom zf."""
    def fn(cr, t, d):
        if callable(cam):
            cx, cy, z = cam(t, d)
        elif foco is not None:
            hx, hy = atores[foco].cabeca(t, d)
            cx, cy, z = hx, hy + 260, zf[0] + (zf[1] - zf[0]) * ease(min(1, t / d))
        else:
            cx, cy, z0, z1 = cam
            z = z0 + (z1 - z0) * ease(min(1, t / d))
        with _cam(cr, cx, cy, z):
            if fundo:
                _fundo(cr, _v(fundo, t, d))
            else:
                cr.set_source_rgb(0.98, 0.95, 0.88); cr.paint()
            for f in antes:
                f(cr, t, d)
            for a in atores:
                a.desenhar(cr, t, d)
            for f in fx:
                if getattr(f, "tela", False):
                    continue
                f(cr, t, d)
        mt = None
        if base.ENERGIA:
            import energia
            mt = energia._TELA[0]
        for f in fx:
            if getattr(f, "tela", False):
                if mt is not None and getattr(f, "fixa", False):
                    cr.save(); cr.set_matrix(mt); f(cr, t, d); cr.restore()
                else:
                    f(cr, t, d)
        if noite:
            cr.set_source_rgba(0.05, 0.06, 0.2, _v(noite, t, d)); cr.paint()
        if tinta:
            cr.set_source_rgba(*tinta); cr.paint()
    fn.atores = atores
    return fn


def tela(f):
    """Marca um efeito para ser desenhado fora da camera (posicao fixa na tela)."""
    f.tela = True
    return f


# ============================================================ efeitos
def placa(txt, x, y, tam=90, ini=0.15, cor_fundo=AMARELO, cor_txt=B.LINHA, rot=-0.06, fim=None):
    def f(cr, t, d):
        if t < ini or (fim is not None and t > fim):
            return
        e = pop(t, ini)
        cr.save(); cr.translate(x, y); cr.scale(e, e); cr.rotate(rot)
        cr.select_font_face("Fredoka One"); cr.set_font_size(tam)
        w = cr.text_extents(txt).width + tam * 0.9
        rrect(cr, -w / 2, -tam * 0.85, w, tam * 1.5, tam * 0.4, cor_fundo)
        texto(cr, txt, 0, tam * 0.28, tam, cor_txt)
        cr.restore()
    return f


def icone(desenho, x, y, s=1.0, ini=0.15, fim=None, bal=0.0, rot=0.0):
    """desenho(cr) desenha em volta de (0,0)."""
    def f(cr, t, d):
        if t < ini or (fim is not None and t > fim):
            return
        e = pop(t, ini) * s
        cr.save(); cr.translate(x, y + math.sin(t * 3) * 6 * bal); cr.rotate(rot + math.sin(t * 2.5) * 0.05 * bal); cr.scale(e, e)
        desenho(cr, t)
        cr.restore()
    return f


def balao(x, y, w, h, rabo, conteudo=None, ini=0.2, tipo="pensa", s=1.0):
    def f(cr, t, d):
        if t < ini:
            return
        e = pop(t, ini, 0.35) * s
        if tipo == "pensa":
            B.balao_pensa(cr, x, y, w, h, t, rabo=rabo, esc=e)
        else:
            B.balao_fala(cr, x, y, w, h, ponta=rabo, esc=e)
        if conteudo:
            cr.save(); cr.translate(x, y); cr.scale(e, e); conteudo(cr, t); cr.restore()
    return f


def simbolo(s, x, y, tam=90, ini=0.1):
    return lambda cr, t, d: B.simbolo(cr, s, x, y, tam, t, ini)


def coracoes(x, y, n=4, ini=0.0, cor=hexc("#F2647A")):
    def f(cr, t, d):
        for i in range(n):
            k = ((t - ini) * 0.6 + i / n) % 1
            if t < ini:
                return
            coracao(cr, x + math.sin(i * 2.1 + t * 2) * 60, y - k * 260, 22 + 10 * (i % 2), cor, alfa=1 - k)
    return f


def zzz(x, y):
    def f(cr, t, d):
        for i in range(3):
            k = (t * 0.5 + i / 3) % 1
            texto(cr, "z", x + k * 60 + i * 10, y - k * 160, 60 + k * 40, hexc("#7A5C8E"), alfa=1 - k)
    return f


def gotas_suor(x, y):
    def f(cr, t, d):
        for i in range(2):
            k = (t * 1.2 + i * 0.5) % 1
            ellipse(cr, x + i * 30, y + k * 60, 9, 13, (0.6, 0.84, 1.0), alfa=1 - k)
    return f


def brilhos(x, y, r=120, n=6, cor=DOURADO, ini=0.0):
    def f(cr, t, d):
        if t < ini:
            return
        for i in range(n):
            a = i * 2 * math.pi / n + t * 0.8
            k = 0.6 + 0.4 * math.sin(t * 5 + i)
            estrela(cr, x + math.cos(a) * r, y + math.sin(a) * r * 0.8, 16 * k, cor, rot=t)
    return f


def confete(n=50):
    return lambda cr, t, d: B.confete(cr, t, n=n)


def impacto(x, y, ini=0.1, cor=(1, 0.85, 0.2), r=120):
    return lambda cr, t, d: B.impacto(cr, x, y, lin(t, ini, ini + 0.35), cor=cor, r=r)


def escurece(alfa=0.5, ini=0.0, dur=0.6, cor=(0.05, 0.05, 0.15)):
    def f(cr, t, d):
        a = alfa * lin(t, ini, ini + dur)
        if a > 0:
            cr.set_source_rgba(*cor, a); cr.paint()
    return tela(f)


def luz_quente(x, y, r=700, alfa=0.35):
    import cairo
    def f(cr, t, d):
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, alfa); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        cr.set_source(g); cr.paint()
    return f


def texto_tremido(txt, x, y, tam=78, ini=0.0, cor=(0.55, 0.57, 0.66), vel=26, tremor=3.0):
    """Frase do eco: letra tremida, aparece letra por letra."""
    def f(cr, t, d):
        n = int(max(0, t - ini) * vel)
        if n <= 0:
            return
        cr.select_font_face("Fredoka One"); cr.set_font_size(tam)
        usados = 0
        for li, lt in enumerate(txt.split("\n")):
            s = lt[:max(0, n - usados)]; usados += len(lt)
            wtot = cr.text_extents(lt).x_advance
            xx = x - wtot / 2; yy = y + li * tam * 1.15
            for i, ch in enumerate(s):
                dx = math.sin(t * 30 + i * 1.7) * tremor; dy = math.cos(t * 27 + i * 2.3) * tremor
                texto(cr, ch, xx + cr.text_extents(lt[:i]).x_advance + cr.text_extents(ch).x_advance / 2 + dx, yy + dy, tam, cor,
                      contorno=B.LINHA, lw=9)
    return f


# ============================================================ props
def prova(cr, t, nota="3,5"):
    rrect(cr, -120, -150, 240, 300, 10, (1, 1, 1))
    for i in range(6):
        linha(cr, [(-90, -60 + i * 34), (80 - (i % 3) * 30, -60 + i * 34)], hexc("#8FB8E8"), 4)
    texto(cr, "MATEMÁTICA", -10, -105, 30, B.LINHA)
    circ(cr, 70, 90, 56, (1, 1, 1), lw=0)
    cr.new_path(); cr.arc(70, 90, 54, 0, 2 * math.pi); cr.set_source_rgb(0.86, 0.2, 0.2); cr.set_line_width(7); cr.stroke()
    texto(cr, nota, 70, 108, 48, (0.86, 0.2, 0.2))


def vaso_quebrado(cr, t):
    poly(cr, [(-80, 40), (-30, -60), (10, 0), (-20, 60)], hexc("#4FA3E3"))
    poly(cr, [(20, 50), (40, -40), (100, -10), (90, 60)], hexc("#4FA3E3"))
    poly(cr, [(-20, -70), (30, -110), (50, -60)], hexc("#3E86C4"))
    for i in range(3):
        estrela(cr, -60 + i * 70, -110 + (i % 2) * 30, 10, hexc("#F7C948"))


def tenis_sujo(cr, t):
    cr.save(); cr.scale(1.6, 1.6)
    poly(cr, [(-70, 20), (-60, -30), (-10, -30), (10, -10), (70, 0), (80, 30), (-70, 30)], (0.97, 0.97, 0.99))
    linha(cr, [(-72, 28), (82, 28)], lw=8)
    for i in range(5):
        circ(cr, -40 + i * 25, 0 + (i % 2) * 10, 8 + (i % 3) * 3, hexc("#7A5A3A"), stroke=False)
    cr.restore()
    for i in range(3):
        k = (t * 0.8 + i / 3) % 1
        linha(cr, [(-40 + i * 40, -70 - k * 60), (-30 + i * 40, -100 - k * 60)], hexc("#6B8F3A"), 6, alfa=1 - k)


def caderno(cr, t):
    rrect(cr, -150, -100, 300, 200, 10, hexc("#4FA3E3"))
    rrect(cr, -140, -90, 280, 180, 8, (1, 1, 1), lw=3)
    for i in range(5):
        linha(cr, [(-120, -60 + i * 30), (120, -60 + i * 30)], hexc("#8FB8E8"), 3)
    linha(cr, [(0, -90), (0, 90)], hexc("#E2553F"), 3)


def pano_prato(cr, t):
    rrect(cr, -60, -80, 120, 160, 10, (1, 1, 1))
    for i in range(3):
        linha(cr, [(-58, -50 + i * 50), (58, -50 + i * 50)], hexc("#E2553F"), 7)


def prato(cr, t, cor=(0.97, 0.97, 0.99)):
    ellipse(cr, 0, 0, 70, 30, cor); ellipse(cr, 0, -2, 40, 15, esc(cor, 0.08), lw=2.5)


def celular(cr, t, tela=hexc("#5E8CC9"), txt=None):
    rrect(cr, -60, -110, 120, 220, 18, hexc("#2A2830"))
    rrect(cr, -50, -96, 100, 180, 8, tela, lw=2)
    if txt:
        texto(cr, txt, 0, 0, 28, (1, 1, 1))


def coracao_batendo(cr, t):
    k = 1 + 0.18 * abs(math.sin(t * 9))
    cr.save(); cr.scale(k, k); coracao(cr, 0, 0, 70, hexc("#E2553F")); cr.restore()


def relogio_digital(txt):
    def f(cr, t):
        rrect(cr, -150, -70, 300, 140, 22, hexc("#2A2830"))
        texto(cr, txt, 0, 30, 92, hexc("#FF5A4A"))
    return f


def ondas_som(x, y, t, cor=(0.6, 0.62, 0.72), n=3, raio=60, alfa=1.0, dir=1):
    for i in range(n):
        k = ((t * 1.3 + i / n) % 1)
        cr = None
    return None


def eco_ondas(x, y, cor=(0.62, 0.64, 0.74), ini=0.0, vel=1.0, alcance=900, alfa=1.0, n=4):
    """Aneis concentricos saindo de (x, y): o eco passando pela rua."""
    def f(cr, t, d):
        if t < ini:
            return
        for i in range(n):
            k = ((t - ini) * 0.55 * vel + i / n) % 1
            r = 40 + k * alcance
            cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi)
            cr.set_source_rgba(*B.LINHA, (1 - k) * 0.6 * alfa); cr.set_line_width(16); cr.stroke_preserve()
            cr.set_source_rgba(*cor, (1 - k) * alfa); cr.set_line_width(9); cr.stroke()
    return f


# ============================================================ composicao
def montagem(partes):
    """partes = [(fracao_inicio, fn_cena), ...]: troca de cena dentro da mesma frase."""
    def fn(cr, t, d):
        k = t / d
        i = max((j for j in range(len(partes)) if partes[j][0] <= k + 1e-9), default=0)
        a = partes[i][0] * d; b = (partes[i + 1][0] * d) if i + 1 < len(partes) else d
        if i > 0 and t - a < 0.2:
            s = 1 + base.SOCO * (1 - ease((t - a) / 0.2))
            cr.save(); cr.translate(W / 2, H / 2); cr.scale(s, s); cr.translate(-W / 2, -H / 2)
            partes[i][1](cr, t - a, b - a); cr.restore()
        else:
            partes[i][1](cr, t - a, b - a)
    fn.partes = [p[0] for p in partes]
    return fn


def segura(desenho, s=0.6, rot=0.0, dx=0, dy=0):
    """Para mao_e/mao_d: desenha um objeto na mao."""
    def f(cr, hx, hy):
        cr.save(); cr.translate(hx + dx, hy + dy); cr.rotate(rot); cr.scale(s, s); desenho(cr, 0.0); cr.restore()
    return f


def relogio_ic(h=9, m=0):
    def f(cr, t):
        circ(cr, 0, 0, 100, hexc("#8A5A3C")); circ(cr, 0, 0, 84, hexc("#F7EEDC"))
        for i in range(12):
            a = i * math.pi / 6
            linha(cr, [(math.cos(a) * 66, math.sin(a) * 66), (math.cos(a) * 76, math.sin(a) * 76)], lw=5)
        ah = 2 * math.pi * (h % 12) / 12 - math.pi / 2; am = 2 * math.pi * m / 60 - math.pi / 2
        linha(cr, [(0, 0), (math.cos(ah) * 42, math.sin(ah) * 42)], lw=10)
        linha(cr, [(0, 0), (math.cos(am) * 62, math.sin(am) * 62)], hexc("#C9473E"), 7)
        circ(cr, 0, 0, 8, B.LINHA, stroke=False)
    return f


def sacola(cr, t):
    rrect(cr, -70, -60, 140, 130, 14, hexc("#F2E2C8"))
    cr.new_path(); cr.arc(0, -60, 40, math.pi, 0); cr.set_source_rgb(*B.LINHA); cr.set_line_width(8); cr.stroke()
    circ(cr, -30, -70, 22, hexc("#6FBF73")); circ(cr, 20, -74, 18, hexc("#E2553F"))


def cesto(cr, t):
    for i in range(3):
        circ(cr, -40 + i * 40, -50, 30, [hexc("#8FB8E8"), hexc("#F2879B"), hexc("#F7C948")][i])
    rrect(cr, -95, -40, 190, 110, 20, hexc("#C9A06A"))
    for i in range(4):
        linha(cr, [(-80 + i * 50, -30), (-80 + i * 50, 60)], esc(hexc("#C9A06A"), 0.2), 4)


def panela(cr, t):
    rrect(cr, -90, -50, 180, 100, 20, hexc("#5E8CC9"))
    rrect(cr, -110, -64, 220, 22, 10, hexc("#4A74AE"))
    for i in range(3):
        k = (t * 0.7 + i / 3) % 1
        linha(cr, [(-40 + i * 40, -80 - k * 80), (-30 + i * 40, -110 - k * 80)], (1, 1, 1), 7, alfa=1 - k)


def bolhas(x, y, n=10, r=26):
    def f(cr, t, d):
        for i in range(n):
            k = (t * 0.5 + i / n) % 1
            cr.new_path(); cr.arc(x + math.sin(i * 2.7 + t) * 140, y - k * 380, r * (0.6 + 0.4 * (i % 3) / 2), 0, 2 * math.pi)
            cr.set_source_rgba(0.85, 0.95, 1, 0.55 * (1 - k)); cr.fill_preserve()
            cr.set_source_rgba(*B.LINHA, 0.6 * (1 - k)); cr.set_line_width(3); cr.stroke()
    return f


def mesa_frente(x, y, w, h=60, cor=hexc("#C38A5E"), toalha=None):
    """Tampo de mesa na frente dos bonecos (esconde da cintura para baixo)."""
    def f(cr, t, d):
        if toalha:
            poly(cr, [(x - 20, y), (x + w + 20, y), (x + w + 40, H + 50), (x - 40, H + 50)], toalha)
            for i in range(6):
                linha(cr, [(x + i * w / 5, y + 10), (x + i * w / 5 + (i - 2.5) * 12, H)], esc(toalha, 0.15), 4)
        else:
            rrect(cr, x, y, w, h, 10, cor)
            rrect(cr, x + 30, y + h, 40, H - y, 6, esc(cor, 0.2)); rrect(cr, x + w - 70, y + h, 40, H - y, 6, esc(cor, 0.2))
    return f


def coberta(x, y, w, cor=hexc("#3E7FD8"), bolinhas=True):
    """Coberta da cama por cima do boneco deitado/sentado na cama."""
    def f(cr, t, d):
        rrect(cr, x, y, w, 140, 22, cor)
        if bolinhas:
            for i in range(int(w / 85)):
                circ(cr, x + 45 + i * 85, y + 70, 9, (1, 1, 1), stroke=False)
    return f


def sofa_b(x, y, w=760, cor=hexc("#4FA3A0")):
    return lambda cr, t, d: B.sofa(cr, x, y, w, cor)
