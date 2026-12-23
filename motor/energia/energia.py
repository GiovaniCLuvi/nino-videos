"""ENERGIA: deixa o video agitado como as referencias (Vitinho), sem mexer nos roteiros.
Medido em 21/12/2026: Vitinho troca de plano a cada ~1,3 s e 4-8% da tela muda por quadro;
os nossos trocavam a cada 3,4 s e 63% dos segundos ficavam quase parados.

O que esta camada faz em cada quadro (ligada por base.ENERGIA = True; o motor liga sozinho):
  1. sub-cortes: dentro de cada frase, troca o enquadramento a cada ~1,1-1,4 s, sempre no
     comeco de uma palavra (aberto -> close no rosto -> plano medio -> o outro personagem...);
  2. camera viva: zoom lento continuo, leve balanco e "camera na mao";
  3. soco de zoom em cada corte, tremida em palavras com "!" e chicote borrado entre frases;
  4. bonecos nunca parados: cabeca, tronco e bracos balancam (mais forte quando falam), respiracao.
"""
import math
import cairo
import bonecos_e as B

W, H, FPS = 1080, 1920, 30

# ---- ajustes
SUB_MIN = 1.1          # s minimos por enquadramento
SUB_FIM = 0.55         # nao corta se faltar menos que isso para acabar a frase
RAIO_CLOSE = 250       # raio da cabeca na tela no close (px)
RAIO_MEDIO = 165
Y_ROSTO = 800          # altura do rosto na tela nos closes (legenda fica em 1350-1480)
CHICOTE = 0.10         # s de cada lado do corte com chicote
FIRME = [True]         # 21/12: Gio odiou balanco/zoom continuo. FIRME = so cortes secos de enquadramento (jump cut + punch-in), camera parada

CAB = []               # cabecas registradas no ultimo desenho: (x, y, raio_tela, fala) em coords de tela-base
_INV = [None]
_TELA = [None]         # matriz sem a camera da energia, para placas/efeitos fixos na tela


def registra(cr, hx, hy, s, fala):
    """Chamado por cena.ator.desenhar: guarda onde a cabeca caiu na tela."""
    inv = _INV[0]
    if inv is None:
        return
    dx, dy = cr.user_to_device(hx, hy)
    ex, ey = cr.user_to_device_distance(0, 100 * s)
    bx, by = inv.transform_point(dx, dy)
    r = math.hypot(*inv.transform_distance(ex, ey)) / 100 * 125
    CAB.append((bx, by, r, bool(fala)))


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


class Camera:
    def __init__(self, video):
        self.v = video
        self.cache = {}
        self.sub = []                       # por bloco: lista de inicios (tempo global)
        self.jloc = []                      # por bloco: indice do enquadramento dentro da parte (0 = plano original)
        pal = sorted(a for _, a, _ in video.palavras)
        for (ini, fim, fn, i) in video.blocos:
            partes = getattr(fn, "partes", None)
            limites = [ini + f * (fim - ini) for f in partes] if partes else [ini]
            cortes, jl = [], []
            for n, a0 in enumerate(limites):
                b0 = limites[n + 1] if n + 1 < len(limites) else fim
                cortes.append(a0); jl.append(0)
                if FIRME[0] and not partes and not getattr(fn, "atores", None):
                    continue
                for a in pal:
                    if a > a0 and a - cortes[-1] >= SUB_MIN and b0 - a >= SUB_FIM:
                        cortes.append(a); jl.append(jl[-1] + 1)
            self.sub.append(cortes); self.jloc.append(jl)
        # palavras de impacto (terminam com !) -> tremida
        self.tremidas = [a for w, a, b in video.palavras if w.strip().endswith("!")]

    # cabecas da cena naquele instante (desenho rapido numa superficie minuscula)
    def cabecas(self, k, tg):
        ini, fim, fn, i = self.v.blocos[k]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
        cr = cairo.Context(surf)
        CAB.clear(); _INV[0] = cairo.Matrix()
        try:
            fn(cr, tg - ini, max(0.3, fim - ini))
        except Exception:
            pass
        _INV[0] = None
        return list(CAB)

    def enquadra(self, k, jg, t0, j):
        """(fx, fy, z, tx, ty): leva o ponto (fx,fy) da tela-base para (tx,ty) com zoom z."""
        chave = (k, jg)
        if chave in self.cache:
            return self.cache[chave]
        res = (W / 2, H / 2, 1.0, W / 2, H / 2)
        fnb = self.v.blocos[k][2]
        sem_ator = not getattr(fnb, "atores", None) and not getattr(fnb, "partes", None)
        fixos = getattr(fnb, "fixos", None)
        if j > 0 and fixos and any(fixos):
            ini, fim = self.v.blocos[k][0], self.v.blocos[k][1]
            q = (t0 - ini) / max(1e-6, fim - ini)
            n = max([0] + [i for i, f in enumerate(getattr(fnb, "partes", None) or [0]) if f <= q + 1e-4])
            if n < len(fixos) and fixos[n]:
                self.cache[chave] = res = (W / 2, 1100, 1.1 if j % 2 == 1 else 1.0, W / 2, 1100)
                return res
        if FIRME[0] and j > 0:
            hs = [h for h in self.cabecas(k, t0 + 0.05) if -100 < h[0] < W + 100 and -100 < h[1] < H + 100]
            if hs:                                              # jump cut: punch-in parado no rosto (alterna close / medio)
                falam = [h for h in hs if h[3]]
                alvo = (falam or hs)[(j - 1) % len(falam or hs)] if len(hs) >= 2 and j % 2 == 1 else None
                if alvo is None and len(hs) == 1:
                    alvo = hs[0]
                if alvo is not None:
                    raio = RAIO_CLOSE if j % 2 == 1 else RAIO_MEDIO
                    z = min(1.9, max(1.15, raio / max(20, alvo[2])))
                    res = (alvo[0], alvo[1], z, W / 2, Y_ROSTO if j % 2 == 1 else Y_ROSTO + 80)
                else:
                    xs = [h[0] for h in hs]; ys = [h[1] for h in hs]
                    res = ((min(xs) + max(xs)) / 2, sum(ys) / len(ys), 1.15, W / 2, Y_ROSTO + 120)
            self.cache[chave] = res
            return res
        if j > 0 and sem_ator:    # texto, objeto, lugar: soco de zoom alternado
            res = (W / 2, 760, 1.0 + (0.28 if j % 2 == 1 else 0.12), W / 2, 760)
        elif j > 0:
            hs = self.cabecas(k, t0 + 0.05)
            hs = [h for h in hs if -100 < h[0] < W + 100 and -100 < h[1] < H + 100]
            if hs:
                falam = [h for h in hs if h[3]]
                if len(hs) >= 2:
                    ordem = (falam + [h for h in hs if not h[3]]) if falam else hs
                    alvo = ordem[(j - 1) % len(ordem)] if j % 2 == 1 else None
                    if alvo is None:                       # plano medio com os dois
                        xs = [h[0] for h in hs]; ys = [h[1] for h in hs]
                        cx, cy = (min(xs) + max(xs)) / 2, sum(ys) / len(ys)
                        largura = max(xs) - min(xs) + 2.6 * max(h[2] for h in hs)
                        z = min(1.22, max(1.08, W * 0.92 / max(1, largura)))
                        res = (cx, cy, z, W / 2, Y_ROSTO + 120)
                    else:
                        z = min(2.0, max(1.15, RAIO_CLOSE / max(20, alvo[2])))
                        res = (alvo[0], alvo[1], z, W / 2, Y_ROSTO)
                else:
                    h = hs[0]
                    raio = RAIO_CLOSE if j % 2 == 1 else RAIO_MEDIO
                    z = min(2.0, max(1.12, raio / max(20, h[2])))
                    lado = 0 if j % 2 == 1 else (90 if (j // 2) % 2 else -90)
                    res = (h[0], h[1], z, W / 2 + lado, Y_ROSTO if j % 2 == 1 else Y_ROSTO + 60)
        self.cache[chave] = res
        return res

    def matriz(self, k, tg):
        """Transformacao da tela inteira para o bloco k no tempo global tg."""
        cortes = self.sub[k]
        ini, fim = self.v.blocos[k][0], self.v.blocos[k][1]
        j = max(n for n in range(len(cortes)) if cortes[n] <= tg + 1e-6)
        a = cortes[j]; b = cortes[j + 1] if j + 1 < len(cortes) else fim
        u = (tg - a) / max(0.3, b - a)
        fx, fy, z, tx, ty = self.enquadra(k, j, a, self.jloc[k][j])
        if FIRME[0]:
            if tg - a < 0.12 and (j > 0 or k > 0):
                z *= 1 + 0.03 * (1 - ease((tg - a) / 0.12))
            tx = min(max(tx, W - z * (W - fx)), z * fx); ty = min(max(ty, H - z * (H - fy)), z * fy)
            m = cairo.Matrix(); m.translate(tx, ty); m.scale(z, z); m.translate(-fx, -fy)
            return m
        z *= 1.035 + 0.045 * ease(u)                                   # zoom lento continuo
        if tg - a < 0.2 and (j > 0 or k > 0):                         # soco no corte
            z *= 1 + 0.06 * (1 - ease((tg - a) / 0.2))
        if not FIRME[0] and not getattr(self.v.blocos[k][2], "atores", None):  # sem boneco: pulsa
            z *= 1 + 0.025 * abs(math.sin(tg * 4.2))
        rot = 0.010 * math.sin(tg * 0.9 + k * 1.7) + 0.004 * math.sin(tg * 2.3)
        dx = 5 * math.sin(tg * 2.1 + k) + 2.5 * math.sin(tg * 5.3)
        dy = 4 * math.sin(tg * 1.7 + 2 * k) + 2.5 * math.sin(tg * 4.7 + 1)
        for tt in self.tremidas:                                        # tremida
            if 0 <= tg - tt < 0.3:
                amp = 14 * (1 - (tg - tt) / 0.3)
                dx += amp * math.sin(tg * 90); dy += amp * math.cos(tg * 77)
        # nao deixar aparecer borda: limita o destino
        tx = min(max(tx, W - z * (W - fx)), z * fx)
        ty = min(max(ty, H - z * (H - fy)), z * fy)
        m = cairo.Matrix()
        m.translate(tx + dx, ty + dy); m.rotate(rot); m.scale(z, z); m.translate(-fx, -fy)
        return m

    def desenha(self, cr, k, tg, offx=0.0):
        ini, fim, fn, i = self.v.blocos[k]
        m = self.matriz(k, tg)
        if offx:
            m = m.multiply(cairo.Matrix(x0=offx))
        cr.save()
        cr.set_source_rgb(0, 0, 0); cr.paint()
        cr.transform(m)
        inv = cairo.Matrix(*m); inv.invert(); _INV[0] = inv
        CAB.clear(); _TELA[0] = cairo.Matrix(x0=offx)
        fn(cr, tg - ini, max(0.3, fim - ini))
        _INV[0] = None; _TELA[0] = None
        cr.restore()

    def quadro(self, cr, tg):
        bl = self.v.blocos
        k = max(n for n in range(len(bl)) if bl[n][0] <= tg + 1e-6)
        # chicote nos cortes de frase impares (os outros ficam com corte seco + soco)
        alvo = None
        if FIRME[0]:
            self.desenha(cr, k, tg)
            return
        if k + 1 < len(bl) and bl[k + 1][0] - tg < CHICOTE and (k + 1) % 2 == 1:
            alvo = (k, (CHICOTE - (bl[k + 1][0] - tg)) / CHICOTE, 1)        # saindo
        elif k > 0 and tg - bl[k][0] < CHICOTE and k % 2 == 1:
            alvo = (k, 1 - (tg - bl[k][0]) / CHICOTE, -1)                   # entrando
        if alvo is None:
            self.desenha(cr, k, tg)
            return
        kk, e, lado = alvo
        sentido = 1 if (k // 2) % 2 else -1
        n = 4
        for s in range(n):
            p = min(1.0, e + 0.18 * s / n)
            off = sentido * W * 0.55 * p * p * (1 if lado == 1 else -1)
            cr.push_group()
            self.desenha(cr, kk, tg, off)
            cr.pop_group_to_source()
            cr.paint_with_alpha(1.0 / (s + 1))


def mexe_ator(kw, t, sem, sentado=False):
    """Movimento secundario constante dos bonecos (aditivo, nao estraga as poses)."""
    if FIRME[0]:
        return kw
    f = 1.0 if kw.get("fala") else 0.45
    kw["cab"] = kw.get("cab", 0.0) + 6 * f * math.sin(t * 3.4 + sem) + 2 * math.sin(t * 7.1 + sem)
    kw["inclina"] = kw.get("inclina", 0.0) + 2.6 * f * math.sin(t * 2.2 + sem * 1.3)
    kw["be"] = kw.get("be", 8) + 12 * f * abs(math.sin(t * 4.1 + sem))
    kw["bd"] = kw.get("bd", 8) + 12 * f * abs(math.sin(t * 3.6 + sem + 1.1))
    if kw.get("fala") and not sentado and not kw.get("andar"):
        kw["pulo"] = kw.get("pulo", 0.0) + 7 * max(0.0, math.sin(t * 6.5 + sem))
    return kw
