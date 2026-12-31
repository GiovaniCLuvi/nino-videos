"""Props e efeitos dos 10 videos restantes. Icones: f(cr, t) desenhados em volta de (0,0). Efeitos: f(cr, t, d)."""
import math
import cairo
import bonecos_e as B
from bonecos_e import hexc, ease, pop, rrect, circ, ellipse, poly, linha, texto, coracao, estrela, esc, cla, mix

L = B.LINHA
VERDE, AMAR, VERM = hexc("#5CCB5F"), hexc("#F7C948"), hexc("#E2553F")
DOURADO = hexc("#FFC93C")


# ------------------------------------------------------------ L3 bateria no pulso
def cor_bat(n):
    return VERDE if n >= 60 else (AMAR if n >= 25 else VERM)


def bateria(nivel, pisca=False):
    def f(cr, t):
        n = nivel(t) if callable(nivel) else nivel
        rrect(cr, -110, -55, 220, 110, 20, (1, 1, 1))
        rrect(cr, 110, -22, 22, 44, 8, (1, 1, 1))
        a = 1.0 if not (pisca and n < 10) else 0.4 + 0.6 * abs(math.sin(t * 6))
        w = max(10, 196 * n / 100)
        rrect(cr, -98, -43, w, 86, 12, cor_bat(n), alfa=a)
        texto(cr, f"{int(round(n))}%", 0, 22, 54, L)
    return f


def pulso(nivel, faixa=0.0, pele=hexc("#C98E66")):
    """Antebraco na horizontal com a bateria desenhada; faixa (0..1) cobre a bateria com pano."""
    def f(cr, t):
        rrect(cr, -330, -90, 560, 180, 80, pele)
        circ(cr, 270, 0, 110, pele)
        for i in range(4):
            rrect(cr, 300 + i * 10, -80 + i * 45, 120, 38, 18, pele)
        cr.save(); cr.scale(0.85, 0.85); bateria(nivel)(cr, t); cr.restore()
        fa = faixa(t) if callable(faixa) else faixa
        if fa > 0:
            rrect(cr, -150, -100, 300 * fa, 200, 16, hexc("#EDE6DA"))
            for i in range(int(6 * fa)):
                linha(cr, [(-140 + i * 50, -95), (-140 + i * 50, 95)], esc(hexc("#EDE6DA"), 0.12), 4)
    return f


def bateria_mao(nivel, s=0.45):
    """Para mao_e/mao_d de B.boneco: bateria pequena no pulso."""
    def f(cr, hx, hy):
        cr.save(); cr.translate(hx, hy - 60); cr.scale(s, s); bateria(nivel)(cr, 0); cr.restore()
    return f


def faixa_mao(cr, hx, hy):
    rrect(cr, hx - 40, hy - 80, 80, 50, 12, hexc("#EDE6DA"))


def energia(x0, y0, x1, y1, cor=VERDE, ini=0.0, n=6):
    """Bolinhas de energia passando de (x0,y0) para (x1,y1)."""
    def f(cr, t, d):
        if t < ini:
            return
        for i in range(n):
            k = ((t - ini) * 0.7 + i / n) % 1
            x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k - math.sin(k * math.pi) * 60
            circ(cr, x, y, 16, cor, lw=4)
    return f


def bone_heroi(cr, t):
    cr.save(); cr.scale(1.4, 1.4)
    cr.new_path(); cr.arc(0, 0, 70, math.pi, 0); cr.close_path(); cr.set_source_rgb(*VERM); cr.fill_preserve()
    cr.set_source_rgb(*L); cr.set_line_width(7); cr.stroke()
    ellipse(cr, 70, 0, 60, 14, esc(VERM, 0.25))
    estrela(cr, 0, -30, 22, AMAR, stroke=True)
    cr.restore()


# ------------------------------------------------------------ L1 raio-x dos abracos
def raiox(luzes=40, quebrado=False, adulto=False, sem=7):
    import random
    def f(cr, t):
        rrect(cr, -230, -300, 460, 600, 16, hexc("#121A2E"))
        osso = (0.86, 0.92, 1.0)
        s = 1.12 if adulto else 1.0
        cr.save(); cr.scale(s, s)
        circ(cr, 0, -205, 62, osso, lw=4)
        circ(cr, -20, -210, 12, hexc("#121A2E"), stroke=False); circ(cr, 20, -210, 12, hexc("#121A2E"), stroke=False)
        for i in range(9):
            rrect(cr, -12, -140 + i * 34, 24, 26, 6, osso, lw=3)
        for i in range(5):
            y = -110 + i * 36
            for sx in (-1, 1):
                cr.new_path(); cr.save(); cr.translate(0, y); cr.scale(sx, 1)
                cr.arc(0, 30, 110 - i * 6, math.radians(200), math.radians(300)); cr.restore()
                cr.set_source_rgb(*L); cr.set_line_width(14); cr.stroke_preserve(); cr.set_source_rgb(*osso); cr.set_line_width(8); cr.stroke()
        for sx in (-1, 1):
            linha(cr, [(sx * 70, -140), (sx * 150, -40), (sx * 175, 90)], osso, 14)
        ellipse(cr, 0, 190, 90, 40, osso, lw=4)
        if quebrado:
            linha(cr, [(-163, 0), (-140, 12), (-160, 22), (-138, 34)], hexc("#FF5A4A"), 6)
        cr.restore()
        rnd = random.Random(sem)
        for i in range(luzes):
            x = rnd.uniform(-190, 190); y = rnd.uniform(-260, 260)
            a = 0.6 + 0.4 * math.sin(t * 4 + i)
            g = cairo.RadialGradient(x, y, 0, x, y, 30)
            g.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.9 * a); g.add_color_stop_rgba(1, 1, 0.85, 0.3, 0)
            cr.set_source(g); cr.arc(x, y, 30, 0, 2 * math.pi); cr.fill()
            circ(cr, x, y, 7, DOURADO, stroke=False, alfa=a)
    return f


def luzinhas(x, y, r=180, n=14, ini=0.0, cor=(1, 0.85, 0.3)):
    """Luzinhas douradas acendendo em volta do peito de alguem."""
    def f(cr, t, d):
        for i in range(n):
            ti = ini + i * 0.12
            if t < ti:
                continue
            a = min(1, (t - ti) / 0.3) * (0.7 + 0.3 * math.sin(t * 5 + i))
            ang = i * 2.4; rr = r * (0.3 + 0.7 * ((i * 0.37) % 1))
            px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr * 0.8
            g = cairo.RadialGradient(px, py, 0, px, py, 34)
            g.add_color_stop_rgba(0, *cor, 0.9 * a); g.add_color_stop_rgba(1, *cor, 0)
            cr.set_source(g); cr.arc(px, py, 34, 0, 2 * math.pi); cr.fill()
            circ(cr, px, py, 8, DOURADO, stroke=False, alfa=a)
    return f


def gesso(cr, hx, hy):
    rrect(cr, hx - 34, hy - 120, 68, 130, 26, (0.97, 0.97, 0.99))


def bota_suja(cr, t):
    poly(cr, [(-60, -80), (20, -80), (20, 0), (80, 10), (90, 50), (-60, 50)], hexc("#7A5A3A"))
    for i in range(5):
        circ(cr, -40 + i * 28, 30 - (i % 2) * 20, 9, hexc("#B8A080"), stroke=False)


# ------------------------------------------------------------ B2 travesseiro / tv / vulcao
def travesseiro(cr, t):
    rrect(cr, -150, -80, 300, 160, 70, (0.98, 0.98, 1))
    for i in range(3):
        circ(cr, -60 + i * 60, 0, 10, hexc("#8FB8E8"), stroke=False)
    rrect(cr, 100, -30, 40, 20, 6, hexc("#E2553F"))
    linha(cr, [(140, -20), (200, -60), (240, -40)], hexc("#3C3A45"), 5)
    circ(cr, 120, 50, 9, VERDE if int(t * 2) % 2 else esc(VERDE, 0.4), lw=3)


def tv_sonho(conteudo=None, w=560, h=420, ruido=False):
    """Televisao; conteudo(cr, t) desenha dentro (coordenadas 0..w, 0..h)."""
    def f(cr, t):
        rrect(cr, -w / 2 - 30, -h / 2 - 30, w + 60, h + 60, 30, hexc("#7A5A3A"))
        cr.save(); cr.new_path(); B.rrect_path(cr, -w / 2, -h / 2, w, h, 20); cr.clip()
        cr.set_source_rgb(0.35, 0.55, 0.8); cr.paint()
        if conteudo:
            cr.save(); cr.translate(-w / 2, -h / 2); conteudo(cr, t); cr.restore()
        if ruido:
            import random
            r = random.Random(int(t * 20))
            for i in range(60):
                cr.rectangle(r.uniform(-w / 2, w / 2), r.uniform(-h / 2, h / 2), 30, 4); cr.set_source_rgba(1, 1, 1, 0.4); cr.fill()
        cr.restore()
        B.rrect_path(cr, -w / 2, -h / 2, w, h, 20); cr.set_source_rgb(*L); cr.set_line_width(8); cr.stroke()
        for sx in (-1, 1):
            linha(cr, [(sx * 40, -h / 2 - 30), (sx * 140, -h / 2 - 150)], L, 7)
    return f


def vulcao(erupcao=0.0):
    def f(cr, t):
        poly(cr, [(-160, 100), (-40, -90), (40, -90), (160, 100)], hexc("#8B5E3C"))
        for i in range(4):
            linha(cr, [(-120 + i * 70, 90), (-90 + i * 60, -20)], esc(hexc("#8B5E3C"), 0.25), 4)
        ellipse(cr, 0, -90, 40, 12, hexc("#5A3A28"))
        e = erupcao(t) if callable(erupcao) else erupcao
        if e > 0:
            for i in range(14):
                k = (t * 1.2 + i / 14) % 1
                x = math.sin(i * 2.3) * 140 * k; y = -90 - 260 * k * e + 300 * k * k * e
                circ(cr, x, y, 18 * (1 - k * 0.5), [hexc("#E2553F"), hexc("#F28C38"), hexc("#F7C948")][i % 3], lw=3)
            poly(cr, [(-40, -90), (40, -90), (60, -20), (20, 0), (-30, -10)], hexc("#F28C38"))
    return f


# ------------------------------------------------------------ B3 medidor de idade
def medidor(numero, cor=hexc("#6FDB6F")):
    def f(cr, t):
        rrect(cr, -150, -120, 300, 240, 30, hexc("#7FB3A6"))
        rrect(cr, -120, -95, 240, 120, 14, hexc("#1E2A3A"))
        n = numero(t) if callable(numero) else numero
        texto(cr, str(n), 0, -10, 84, cor)
        circ(cr, -70, 75, 22, VERM); circ(cr, 0, 75, 16, AMAR); circ(cr, 60, 75, 16, hexc("#4FA3E3"))
        linha(cr, [(100, -120), (130, -200)], L, 6); circ(cr, 132, -205, 12, VERM, lw=4)
    return f


def medidor_mao(numero, s=0.45):
    def f(cr, hx, hy):
        cr.save(); cr.translate(hx, hy - 30); cr.scale(s, s); medidor(numero)(cr, 0); cr.restore()
    return f


def bilhete(linhas, w=420, cor=hexc("#FFF3A8")):
    def f(cr, t):
        h = 80 + 62 * len(linhas)
        rrect(cr, -w / 2, -h / 2, w, h, 8, cor)
        circ(cr, 0, -h / 2 + 6, 14, VERM)
        for i, s in enumerate(linhas):
            texto(cr, s, 0, -h / 2 + 80 + i * 62, 38, hexc("#3E4A7A"))
    return f


# ------------------------------------------------------------ Z2 sombra / Z3 semente, livro
def sombra_de(L_, x, y, s, cor=(0.13, 0.1, 0.22), alfa=0.85, ini=0.0, fim=None, deitada=0.0, **kw):
    """Silhueta escura de um boneco (a sombra que ficou). deitada (0..1): achatada no chao, para tras."""
    def f(cr, t, d):
        if t < ini or (fim is not None and t > fim):
            return
        a = alfa * min(1, (t - ini) / 0.4) if ini < t else alfa
        X, Y = _v(x, t, d), _v(y, t, d)
        dt = _v(deitada, t, d)
        cr.push_group()
        if dt:
            cr.save(); cr.translate(X, Y); cr.transform(cairo.Matrix(1, 0, -1.1 * dt, 1 - 1.35 * dt, 0, 0)); cr.translate(-X, -Y)
        kk = {k: _v(v, t, d) for k, v in kw.items() if k != "anim"}
        if "anim" in kw:
            import cena as _C
            an = kw["anim"]
            for i, a_ in enumerate(an if isinstance(an, (list, tuple)) else (an,)):
                kk.update(_C._anim(a_, t, d, i))
        B.boneco(cr, X, Y, s, t, L_, sombra=False, **kk)
        if dt:
            cr.restore()
        pat = cr.pop_group()
        cr.set_source_rgba(*cor, a); cr.mask(pat)
    return f


def _v(v, t, d):
    return v(t, d) if callable(v) else v


def semente(cr, t):
    ellipse(cr, 0, 0, 40, 56, hexc("#8B5E3C"))
    linha(cr, [(0, -30), (0, 30)], (1, 1, 1), 6)


def caixa_fosforo(cr, t):
    rrect(cr, -110, -60, 220, 120, 10, hexc("#E2553F"))
    rrect(cr, -80, -36, 160, 72, 8, hexc("#F7C948"), lw=4)
    texto(cr, "FÓSFORO", 0, 12, 30, L)


def vaso_margarina(crescer=0.0, flor=False):
    def f(cr, t):
        g = crescer(t) if callable(crescer) else crescer
        if g > 0:
            h = 40 + 260 * g
            linha(cr, [(0, -40), (0, -40 - h)], hexc("#4E9E4E"), 12)
            for i in range(int(1 + 4 * g)):
                yy = -60 - i * h / 5
                for sx in (-1, 1):
                    ellipse(cr, sx * 40, yy, 40, 18, hexc("#6FBF73"))
            if flor:
                for k in range(5):
                    a = k * 2 * math.pi / 5
                    circ(cr, math.cos(a) * 22, -40 - h + math.sin(a) * 22, 18, (1, 1, 1))
                circ(cr, 0, -40 - h, 13, AMAR)
        poly(cr, [(-110, -50), (110, -50), (90, 90), (-90, 90)], hexc("#F7C948"))
        texto(cr, "MARGARINA", 0, 30, 30, VERM)
        ellipse(cr, 0, -50, 110, 22, hexc("#6B4A32"))
    return f


def livro(titulo="", virado=False, cor=hexc("#E2553F")):
    def f(cr, t):
        cr.save()
        if virado:
            cr.rotate(math.pi)
        poly(cr, [(-220, -140), (0, -120), (0, 150), (-220, 130)], (1, 1, 1))
        poly(cr, [(220, -140), (0, -120), (0, 150), (220, 130)], (1, 1, 1))
        circ(cr, -110, -40, 46, hexc("#F7C948"))
        poly(cr, [(60, 60), (110, -20), (160, 60)], hexc("#7FC97F"))
        for i in range(3):
            linha(cr, [(-190, 70 + i * 22), (-30, 76 + i * 22)], hexc("#8FB8E8"), 5)
            linha(cr, [(30, 90 + i * 22), (190, 84 + i * 22)], hexc("#8FB8E8"), 5)
        if titulo:
            texto(cr, titulo, 0, -170, 46, L)
        cr.restore()
    return f


def caderno_nome(nome="DAVI", letras=None):
    def f(cr, t):
        rrect(cr, -200, -150, 400, 300, 14, hexc("#7FC97F"))
        rrect(cr, -150, -60, 300, 120, 10, (1, 1, 1), lw=4)
        n = len(nome) if letras is None else (letras(t) if callable(letras) else letras)
        texto(cr, " ".join(nome[:int(n)]), 0, 25, 80, VERM)
    return f


def letra_grande(txt, cor=hexc("#4FA3E3")):
    def f(cr, t):
        texto(cr, txt, 0, 60, 220, cor, contorno=L, lw=14)
    return f


def foto_antiga(desenho=None, w=300, h=360, rot=0.0):
    """Foto de papel com borda branca; desenho(cr, t) no centro (coordenadas em volta de 0,0)."""
    def f(cr, t):
        cr.save(); cr.rotate(rot)
        rrect(cr, -w / 2, -h / 2, w, h, 6, hexc("#F7F2E6"))
        cr.save(); cr.new_path(); cr.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 80); cr.clip()
        cr.set_source_rgb(0.85, 0.75, 0.6); cr.paint()
        if desenho:
            desenho(cr, t)
        cr.restore()
        cr.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 80); cr.set_source_rgb(*L); cr.set_line_width(4); cr.stroke()
        cr.restore()
    return f


def rosto(Lk, s=0.5, expr="feliz", dy=150):
    """Desenha so o busto de um look em volta de (0,0) (para fotos e telas)."""
    def f(cr, t):
        B.boneco(cr, 0, dy + 700 * s, s, t, Lk, expr=expr, sombra=False)
    return f


def carta(cr, t):
    rrect(cr, -110, -70, 220, 140, 6, (0.98, 0.97, 0.94))
    linha(cr, [(-110, -70), (0, 10), (110, -70)], L, 5)
    rrect(cr, 50, -55, 40, 46, 4, VERM, lw=3)


# ------------------------------------------------------------ T1 numeros / T2 bichos / T3 filtro
def numero_cabeca(a, txt, cor=AMAR, tam=78, dy=-150, ini=0.0, txt2=None, cor2=(1, 1, 1), bate=False):
    """Numero flutuando em cima da cabeca do ator a (cena.ator)."""
    def f(cr, t, d):
        if t < ini:
            return
        hx, hy = a.cabeca(t, d)
        s = _v(a.s, t, d)
        e = pop(t, ini)
        y = hy - 150 * s + dy * 0.2 + math.sin(t * 2.5) * 8
        T2 = _v(txt2, t, d) if txt2 is not None else None
        if txt2 is not None:
            y -= tam * 0.95
        T = _v(txt, t, d)
        cr.save(); cr.translate(hx, y); cr.scale(e, e)
        texto(cr, T, 0, 0, tam, cor, contorno=L, lw=11)
        if T2:
            texto(cr, T2, 0, tam * 0.95, tam * 0.75, cor2, contorno=L, lw=9)
        cr.restore()
    return f


def contador(v0, v1, fmt=lambda n: f"{n:,}".replace(",", ".")):
    return lambda t, d: fmt(int(v0 + (v1 - v0) * ease(min(1, t / max(0.1, d * 0.8)))))


def bicho(tipo, s=1.0, cor=None):
    cores = dict(hamster=hexc("#E9B26A"), gato=(0.97, 0.97, 0.99), besouro=hexc("#3E86C4"), lagarto=hexc("#6FBF73"),
                 passarinho=hexc("#F7C948"), joaninha=VERM, monstro=hexc("#8E5BC9"), cinza=hexc("#8A8F9A"))
    def f(cr, t):
        c = cor or cores.get(tipo, cores["monstro"])
        cr.save(); cr.scale(s, s)
        b = math.sin(t * 4) * 4
        if tipo in ("monstro", "cinza"):
            pts = []
            for i in range(28):
                a = i * 2 * math.pi / 28
                r = 120 + (14 if i % 2 else 0)
                pts.append((math.cos(a) * r * 0.9, math.sin(a) * r * 1.05 + b))
            poly(cr, pts, c)
            for sx in (-1, 1):
                circ(cr, sx * 42, -30 + b, 26, (1, 1, 1)); circ(cr, sx * 42 + 4, -26 + b, 11, L, stroke=False)
                poly(cr, [(sx * 70, -100 + b), (sx * 110, -170 + b), (sx * 40, -120 + b)], esc(c, 0.2))
            cr.new_path(); cr.arc(0, 40 + b, 50, 0.2, math.pi - 0.2); cr.set_source_rgb(*L); cr.set_line_width(8); cr.stroke()
            for k in (-1, 1):
                poly(cr, [(k * 20, 52 + b), (k * 30, 76 + b), (k * 40, 50 + b)], (1, 1, 1))
        elif tipo == "besouro":
            ellipse(cr, 0, b, 50, 60, c); linha(cr, [(0, -60 + b), (0, 60 + b)], L, 5); circ(cr, 0, -66 + b, 24, L, stroke=False)
            for sx in (-1, 1):
                circ(cr, sx * 10, -70 + b, 6, (1, 1, 1), stroke=False)
        elif tipo == "joaninha":
            ellipse(cr, 0, b, 50, 44, c); circ(cr, 0, -40 + b, 22, L, stroke=False)
            for p in ((-20, 0), (20, 10), (0, 25)):
                circ(cr, p[0], p[1] + b, 8, L, stroke=False)
        elif tipo == "lagarto":
            ellipse(cr, 0, b, 120, 36, c); circ(cr, 120, -10 + b, 40, c)
            linha(cr, [(-110, b), (-200, 30 + b), (-230, 10 + b)], c, 18)
            circ(cr, 130, -24 + b, 9, L, stroke=False)
        else:   # hamster, gato, passarinho: bolinha com orelhas
            ellipse(cr, 0, b, 70, 60, c)
            for sx in (-1, 1):
                if tipo == "gato":
                    poly(cr, [(sx * 30, -40 + b), (sx * 60, -90 + b), (sx * 66, -30 + b)], c)
                elif tipo == "passarinho":
                    poly(cr, [(60, b), (100, 10 + b), (60, 20 + b)], hexc("#F28C38"))
                else:
                    circ(cr, sx * 44, -46 + b, 20, c)
                circ(cr, sx * 22, -6 + b, 8, L, stroke=False)
            circ(cr, 0, 12 + b, 6, hexc("#E58C7A"), stroke=False)
        cr.restore()
    return f


def no_ombro(a, desenho, lado=1, s=1.0, dy=0, ini=0.0, fim=None):
    """Desenha um bicho em cima do ombro do ator a."""
    def f(cr, t, d):
        if t < ini or (fim is not None and t > fim):
            return
        hx, hy = a.cabeca(t, d)
        sa = _v(a.s, t, d)
        e = pop(t, ini) * _v(s, t, d) * sa
        cr.save(); cr.translate(hx + lado * 120 * sa, hy + 110 * sa + dy); cr.scale(e, e)
        desenho(cr, t); cr.restore()
    return f


def moletom_mexe(a, cor=hexc("#8E7FB0")):
    """Calombo mexendo dentro do moletom (barriga do ator)."""
    def f(cr, t, d):
        hx, hy = a.cabeca(t, d)
        sa = _v(a.s, t, d)
        dx = math.sin(t * 5) * 20 * sa
        ellipse(cr, hx + dx, hy + 300 * sa, 40 * sa, 30 * sa, esc(cor, 0.1), alfa=0.8)
    return f


def celular_filtro(Lk, expr="feliz", brilho=True, txt=None):
    def f(cr, t):
        rrect(cr, -170, -300, 340, 600, 40, hexc("#2A2830"))
        cr.save(); cr.new_path(); B.rrect_path(cr, -150, -270, 300, 520, 24); cr.clip()
        cr.set_source_rgb(1, 0.85, 0.92); cr.paint()
        B.boneco(cr, 0, 230, 0.8, t, Lk, expr=expr, sombra=False)
        if brilho:
            for i in range(6):
                estrela(cr, -110 + (i * 53) % 220, -220 + (i * 97) % 300, 12 + 4 * math.sin(t * 6 + i), (1, 1, 1), stroke=True)
        cr.restore()
        if txt:
            rrect(cr, -110, 200, 220, 56, 28, hexc("#F2879B"))
            texto(cr, txt, 0, 240, 34, (1, 1, 1))
    return f


def tela_lig(txt, nome=None, cor=hexc("#5CCB5F")):
    def f(cr, t):
        rrect(cr, -150, -270, 300, 540, 36, hexc("#2A2830"))
        rrect(cr, -130, -245, 260, 480, 20, hexc("#3E4A66"), lw=3)
        texto(cr, nome or "", 0, -120, 40, (1, 1, 1))
        texto(cr, txt, 0, -60, 30, cla(hexc("#8FB8E8"), 0.3))
        k = 1 + 0.1 * math.sin(t * 8)
        circ(cr, 0, 150, 46 * k, cor)
    return f


# ------------------------------------------------------------ P3 portao
def portao(x0, x1, y_base, h=420, cor=hexc("#3E4E63")):
    def f(cr, t, d):
        rrect(cr, x0, y_base - h, x1 - x0, 26, 6, cor)
        rrect(cr, x0, y_base - 26, x1 - x0, 26, 6, cor)
        n = int((x1 - x0) / 60)
        for i in range(n + 1):
            x = x0 + i * (x1 - x0) / n
            linha(cr, [(x, y_base - h), (x, y_base)], L, 18)
            linha(cr, [(x, y_base - h), (x, y_base)], cor, 10)
            poly(cr, [(x - 12, y_base - h), (x, y_base - h - 30), (x + 12, y_base - h)], cor)
    return f


def latido(x, y, ini=0.0, txt="AU!", cor=hexc("#F7C948"), tam=110):
    def f(cr, t, d):
        if t < ini:
            return
        e = pop(t, ini)
        cr.save(); cr.translate(x, y + math.sin(t * 20) * 4); cr.scale(e, e); cr.rotate(-0.08)
        texto(cr, txt, 0, 0, tam, cor, contorno=L, lw=12)
        cr.restore()
    return f


def campainha(cr, t):
    rrect(cr, -60, -90, 120, 180, 20, hexc("#C9D3DE"))
    circ(cr, 0, 0, 34, VERM)
    for i in range(3):
        k = (t * 1.5 + i / 3) % 1
        cr.new_path(); cr.arc(0, 0, 60 + k * 80, -0.6, 0.6); cr.set_source_rgba(*L, 1 - k); cr.set_line_width(6); cr.stroke()


def meia(cr, t):
    poly(cr, [(-40, -100), (30, -100), (30, 40), (80, 70), (60, 110), (-40, 90)], (0.97, 0.97, 0.99))
    for i in range(3):
        linha(cr, [(-40, -80 + i * 22), (30, -80 + i * 22)], VERM, 7)


def osso(cr, t):
    rrect(cr, -90, -18, 180, 36, 18, (0.97, 0.95, 0.88))
    for sx in (-1, 1):
        for sy in (-1, 1):
            circ(cr, sx * 90, sy * 20, 24, (0.97, 0.95, 0.88))
