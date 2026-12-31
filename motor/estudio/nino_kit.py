"""Pecas reaproveitaveis dos videos do Nino v2 (N04 em diante).

    import nino_kit as K
    T = K.Tempos("N04"); tw, dur, FR = T.tw, T.dur, T.FR
    V = base.Video(ID, C, "saida.mp4", extras_quadro=K.regra_card(4)); K.sem_legenda(V, FR, [85])
"""
import json, math, re, sys
sys.path.insert(0, "/mnt/project-files/fabrica/estudio")
import base, elenco as E, bonecos_e as B
from cena import ator, cena, tela, placa, icone, balao, simbolo, brilhos, escurece, luz_quente, montagem, segura, celular, AMARELO, DOURADO
from bonecos_e import poly, circ, ellipse, rrect, linha, texto, esc, cla, hexc, ease, lin, pop, estrela, coracao

FLASH = (1.0, 0.86, 0.55, 0.16)          # tinta de lembranca
_n = lambda w: re.sub(r"[^\wÀ-ÿ]", "", w).lower()
_v = lambda x, t, d: x(t, d) if callable(x) else x


# ============================================================ tempos
class Tempos:
    def __init__(self, ID):
        self.TJ = json.load(open(f"/mnt/project-files/producao/{ID}/tempos.json"))
        self.FR, self.PAL = self.TJ["frases"], self.TJ["palavras"]

    def tw(self, i, palavra, base_i=None, fim=False):
        """Tempo da palavra (dentro da frase i) relativo ao inicio da cena que comeca na frase base_i."""
        base_i = i if base_i is None else base_i
        f = self.FR[i]
        for k in range(f["p0"], f["p1"] + 1):
            w, a, b = self.PAL[k]
            if _n(w) == _n(palavra):
                return (b if fim else a) - self.FR[base_i]["corte"]
        raise KeyError(palavra)

    def dur(self, i, j=None):
        j = i if j is None else j
        fim = self.FR[j + 1]["corte"] if j + 1 < len(self.FR) else self.TJ["total"]
        return fim - self.FR[i]["corte"]


def regra_card(n, ate=3.0):
    txt = f"REGRA Nº {n}"

    def f(cr, tg):
        if tg > ate:
            return
        cr.save(); cr.translate(540, 250); cr.rotate(-0.05)
        cr.select_font_face("Fredoka One"); cr.set_font_size(66)
        w = cr.text_extents(txt).width + 70
        rrect(cr, -w / 2, -58, w, 98, 26, AMARELO)
        texto(cr, txt, 0, 18, 66, B.LINHA)
        cr.restore()
    return f


def sem_legenda(V, FR, idxs):
    """Tira a legenda das frases idxs (frase de print sozinha na tela)."""
    _montar = V.montar

    def m(mudo, aud, dest):
        cortes = [(FR[i]["ini"] - 0.05, FR[i]["fim"] + 0.05) for i in idxs]
        pal = V.palavras
        novas = [p for p in pal if not any(a <= p[1] <= b for a, b in cortes)]
        # bloco invisivel no comeco de cada frase sem legenda, pra legenda da frase anterior nao ficar por cima da tela do print
        for i in idxs:
            t0 = min(FR[i].get("corte", FR[i]["ini"]), FR[i]["ini"] - 0.05)
            novas.append(("\u200b.", t0, t0 + 0.05))
        V.palavras = sorted(novas, key=lambda p: p[1])
        try:
            return _montar(mudo, aud, dest)
        finally:
            V.palavras = pal
    V.montar = m


# ============================================================ dente torto (L["dente_torto"] = True)
_boneco_orig = B._boneco


def _boneco_kit(cr, x, y, s, t, L, *a, **k):
    B._L_ATUAL = L
    return _boneco_orig(cr, x, y, s, t, L, *a, **k)


_boca_orig = B._boca


def _boca_kit(cr, tipo, y, larg, t, fala):
    _boca_orig(cr, tipo, y, larg, t, fala)
    L = getattr(B, "_L_ATUAL", None)
    if not L or not L.get("dente_torto") or tipo == "o":
        return
    if fala:
        ab = abs(math.sin(t * 10.5)) * (0.55 + 0.45 * abs(math.sin(t * 3.1)))
        y0 = y - 6 if ab >= 0.18 else y + 2
    elif tipo in ("sorriso", "sorrisao"):
        y0 = y - (10 if tipo == "sorriso" else 14)
    else:
        y0 = y + 3
    cr.save(); cr.translate(larg * 0.2, y0); cr.rotate(0.42)
    rrect(cr, -8, -3, 16, 20, 4, (1, 1, 1), lw=3.5)
    cr.restore()


B._boneco = _boneco_kit
B._boca = _boca_kit


# ============================================================ atores especiais
class muda(ator):
    """Ator que troca de look no meio da cena: etapas = [(t0, L0), (t1, L1), ...] (s da cena). Puf na cabeca a cada troca."""
    def __init__(self, etapas, x, y=1700, s=1.2, puf=(1.0, 1.0, 1.0), **kw):
        super().__init__(etapas[0][1], x, y, s, **kw)
        self.etapas, self.puf_cor = etapas, puf

    def look(self, t):
        L = self.etapas[0][1]
        for t0, Lk in self.etapas:
            if t >= t0:
                L = Lk
        return L

    def desenhar(self, cr, t, d):
        self.L = self.look(t)
        super().desenhar(cr, t, d)
        if self.puf_cor and t >= self.ini and (self.fim is None or t <= self.fim):
            hx, hy = self.cabeca(t, d)
            s = _v(self.s, t, d)
            for t0, _ in self.etapas[1:]:
                B.puff(cr, hx, hy - 30 * s, lin(t, t0 - 0.06, t0 + 0.5), cor=self.puf_cor, r=44 * s, dist=170 * s)


class fantasma(ator):
    """Ator meio transparente (alfa pode ser f(t, d))."""
    def __init__(self, *a, alfa=0.5, **kw):
        super().__init__(*a, **kw)
        self.alfa = alfa

    def desenhar(self, cr, t, d):
        cr.push_group(); super().desenhar(cr, t, d); cr.pop_group_to_source(); cr.paint_with_alpha(_v(self.alfa, t, d))


def look_em(etapas, t):
    L = etapas[0][1]
    for t0, Lk in etapas:
        if t >= t0:
            L = Lk
    return L


# ============================================================ objetos
def espelho(x, y, w, h, etapas, s=1.0, expr="neutro", olhar=(0, 0), moldura=hexc("#C38A5E"), puf=(1, 1, 1), dx=0, **kw):
    """Espelho de parede centrado em (x, y) com o reflexo (busto) do boneco. etapas = L ou [(t, L), ...]."""
    etapas = etapas if isinstance(etapas, list) else [(0.0, etapas)]

    def f(cr, t, d):
        L = look_em(etapas, t)
        rrect(cr, x - w / 2 - 24, y - h / 2 - 24, w + 48, h + 48, 34, moldura)
        rrect(cr, x - w / 2, y - h / 2, w, h, 20, hexc("#CFE6F2"))
        cr.save(); cr.new_path(); B.rrect_path(cr, x - w / 2, y - h / 2, w, h, 20); cr.clip()
        hy = y - h * 0.08
        pe = hy + B.altura_cabeca(L, s)
        e_ = _v(expr, t, d)
        B.boneco(cr, x + dx, pe, s, t, L, vira=-1, expr=e_, olhar=_v(olhar, t, d), **{k: _v(v, t, d) for k, v in kw.items()})
        if puf:
            for t0, _ in etapas[1:]:
                B.puff(cr, x + dx, hy - 30 * s, lin(t, t0 - 0.06, t0 + 0.5), cor=puf, r=44 * s, dist=170 * s)
        for i, (a, b) in enumerate(((0.12, 0.2), (0.3, 0.06))):          # reflexo do vidro
            poly(cr, [(x - w / 2 + w * a, y + h / 2), (x - w / 2 + w * (a + b), y + h / 2),
                      (x - w / 2 + w * (a + b) + h * 0.5, y - h / 2), (x - w / 2 + w * a + h * 0.5, y - h / 2)], (1, 1, 1), stroke=False, alfa=0.22)
        cr.restore()
        cr.new_path(); B.rrect_path(cr, x - w / 2, y - h / 2, w, h, 20); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
    return f


def camera_off(cr, x, y, s=1.0, cor=(0.85, 0.86, 0.9)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -70, -45, 100, 90, 16, cor, stroke=False)
    poly(cr, [(30, -10), (75, -38), (75, 38), (30, 10)], cor, stroke=False)
    linha(cr, [(-85, 55), (85, -55)], hexc("#E2553F"), 12)
    cr.restore()


def quadro_video(cr, x, y, w, h, q, t):
    """Um quadro de chamada de video. q = None (camera desligada) ou dict(L, expr, fala, olhar, fundo, kw)."""
    if q is None:
        rrect(cr, x, y, w, h, 24, hexc("#1A1A22"))
        camera_off(cr, x + w / 2, y + h / 2, 1.0)
        return
    rrect(cr, x, y, w, h, 24, q.get("fundo", hexc("#BFE0F5")))
    cr.save(); cr.new_path(); B.rrect_path(cr, x, y, w, h, 24); cr.clip()
    L = q["L"]; s = q.get("s", 0.95)
    hy = y + h * 0.42
    B.boneco(cr, x + w / 2, hy + B.altura_cabeca(L, s), s, t, L, expr=q.get("expr", "feliz"), fala=q.get("fala", False),
             olhar=q.get("olhar", (0, 0)), **q.get("kw", {}))
    cr.restore()
    cr.new_path(); B.rrect_path(cr, x, y, w, h, 24); cr.set_source_rgb(*B.LINHA); cr.set_line_width(5); cr.stroke()


def chamada(x, y, s=1.0, cima=None, baixo=None, ini=0.0, extra=None):
    """Celular grande com 2 quadros de video (cima e baixo); cima/baixo podem ser f(t) -> dict|None."""
    def f(cr, t, d):
        if t < ini:
            return
        e = pop(t, ini) if ini > 0 else 1.0
        cr.save(); cr.translate(x, y); cr.scale(s * e, s * e)
        rrect(cr, -250, -460, 500, 920, 56, hexc("#2A2830"))
        for k, q in enumerate((cima, baixo)):
            quadro_video(cr, -220, -425 + k * 430, 440, 410, q(t) if callable(q) else q, t)
        if extra:
            extra(cr, t, d)
        cr.restore()
    return f


def fala_voa(txt, x0, y0, x1, y1, t0=0.0, dt=0.45, tam=48, cor=(1, 1, 1), some=0.25):
    """Balao de fala que voa de (x0, y0) ate (x1, y1) e estoura ao chegar (t0 + dt)."""
    def f(cr, t, d):
        if t < t0 or t > t0 + dt + some:
            return
        k = ease(min(1, (t - t0) / dt))
        x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        fim = t > t0 + dt
        a = 1.0 if not fim else max(0.0, 1 - (t - t0 - dt) / some)
        sc = 1.0 if not fim else 1 + (t - t0 - dt) / some * 0.5
        cr.save(); cr.translate(x, y); cr.scale(sc, sc); cr.rotate(math.sin(t * 6) * 0.05)
        cr.select_font_face("Fredoka One"); cr.set_font_size(tam)
        w = cr.text_extents(txt).width + tam
        cr.push_group()
        rrect(cr, -w / 2, -tam * 0.95, w, tam * 1.6, tam * 0.6, cor)
        texto(cr, txt, 0, tam * 0.32, tam, B.LINHA)
        cr.pop_group_to_source(); cr.paint_with_alpha(a)
        cr.restore()
    return f


def arvore_natal(x, y, s=1.0):
    """(x, y) = base do tronco."""
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        rrect(cr, -34, -70, 68, 80, 8, hexc("#8A5A3A"))
        for w, yy in ((300, -60), (240, -250), (175, -420)):
            poly(cr, [(-w, yy), (w, yy), (0, yy - 280)], hexc("#2E9B5F"))
        for i, (bx, by) in enumerate(((-170, -100), (130, -120), (-40, -190), (200, -80), (90, -300), (-110, -310),
                                      (40, -420), (-60, -470), (60, -540), (-200, -95))):
            circ(cr, bx, by, 22, hexc(("#E2553F", "#F7C948", "#4FA3E3")[i % 3]))
        for i in range(16):                                       # pisca-pisca
            k = i / 15
            px = math.sin(k * 9) * (250 - k * 200); py = -90 - k * 520
            on = math.sin(t * 6 + i * 1.7) > -0.2
            circ(cr, px, py, 9, hexc(("#FFE36E", "#FF8FA3", "#9FE0FF")[i % 3]) if on else hexc("#4A5A50"), lw=2)
        estrela(cr, 0, -720, 64, AMARELO)
        cr.restore()
    return f


def piano(x, y, s=1.0):
    """Piano de parede visto de frente; (x, y) = meio da base."""
    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        rrect(cr, -270, -560, 540, 560, 22, hexc("#2A2830"))
        rrect(cr, -300, -330, 600, 64, 12, hexc("#3E3C48"))
        rrect(cr, -265, -268, 530, 84, 6, (1, 1, 1))
        for i in range(1, 15):
            linha(cr, [(-265 + i * 530 / 15, -268), (-265 + i * 530 / 15, -184)], B.LINHA, 3)
        for i in (1, 2, 4, 5, 6, 8, 9, 11, 12, 13):
            rrect(cr, -265 + i * 530 / 15 - 12, -268, 24, 48, 3, B.LINHA)
        rrect(cr, -150, -520, 300, 150, 10, hexc("#F2E8D0"))           # partitura
        for j in range(4):
            linha(cr, [(-130, -490 + j * 30), (130, -490 + j * 30)], B.LINHA, 2)
        cr.restore()
    return f


def notas(x, y, cor=hexc("#8FB8E8"), n=4, alcance=500, dirx=-1, ini=0.0):
    def f(cr, t, d):
        if t < ini:
            return
        for i in range(n):
            k = ((t - ini) * 0.35 + i / n) % 1
            px = x + dirx * k * alcance + math.sin(t * 3 + i) * 20
            py = y - k * 160 + math.sin(t * 2 + i * 2) * 30
            a = 1 - abs(2 * k - 1) ** 3
            cr.save(); cr.translate(px, py); cr.rotate(math.sin(t * 2 + i) * 0.2)
            ellipse(cr, 0, 0, 20, 15, cor, alfa=a)
            linha(cr, [(18, -4), (18, -70)], cor, 7, alfa=a)
            linha(cr, [(18, -70), (42, -52)], cor, 7, alfa=a)
            cr.restore()
    return f


def cofrinho(x, y, s=1.0, moedas=0):
    """Porquinho; moedas = quantas moedas transbordando (pode ser f(t, d))."""
    rosa, rosa2 = hexc("#F2879B"), hexc("#E36F86")

    def f(cr, t, d):
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        for px in (-100, -30, 40, 100):
            rrect(cr, px - 18, 80, 36, 70, 10, rosa2)
        ellipse(cr, 0, 0, 180, 130, rosa)
        poly(cr, [(70, -105), (110, -175), (130, -95)], rosa2)
        ellipse(cr, 178, 10, 34, 44, rosa2)
        circ(cr, 168, 2, 6, B.LINHA, stroke=False); circ(cr, 186, 18, 6, B.LINHA, stroke=False)
        circ(cr, 120, -40, 11, B.LINHA, stroke=False)
        rrect(cr, -55, -138, 110, 18, 7, B.LINHA)
        n = int(_v(moedas, t, d))
        for i in range(n):
            mx = -60 + (i * 47) % 140 + math.sin(i * 1.7) * 10
            my = -150 - (i // 3) * 30
            moeda(cr, mx, my, 0.9)
        cr.restore()
    return f


def moeda(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    ellipse(cr, 0, 0, 34, 34, hexc("#F7C948"))
    texto(cr, "1", 0, 13, 36, esc(hexc("#F7C948"), 0.45))
    cr.restore()


def moeda_cai(x, y0, y1, t0=0.0, dt=0.5):
    def f(cr, t, d):
        if t < t0 or t > t0 + dt:
            return
        k = ease((t - t0) / dt)
        moeda(cr, x, y0 + (y1 - y0) * k, 1.0)
    return f


def buque(cr, t):
    for i, (bx, c) in enumerate(((-34, "#E2553F"), (0, "#F2879B"), (34, "#F7C948"), (-16, "#B79AD9"), (18, "#E2553F"))):
        linha(cr, [(bx * 0.4, 60), (bx, -10 - (i % 2) * 26)], hexc("#3E8E4E"), 6)
        circ(cr, bx, -18 - (i % 2) * 26, 22, hexc(c))
        circ(cr, bx, -18 - (i % 2) * 26, 7, AMARELO, stroke=False)
    poly(cr, [(-40, 20), (40, 20), (12, 80), (-12, 80)], hexc("#F2E2C8"))


def placar(a, b, na="NINO", nb="RAFAEL"):
    def f(cr, t):
        rrect(cr, -190, -80, 380, 160, 22, hexc("#2A2830"))
        texto(cr, na, -95, -28, 34, (1, 1, 1)); texto(cr, nb, 95, -28, 34, (1, 1, 1))
        texto(cr, str(a), -95, 52, 74, hexc("#E2553F")); texto(cr, str(b), 95, 52, 74, hexc("#6FDB6F"))
        texto(cr, "x", 0, 40, 46, (1, 1, 1))
    return f


def calendario(dias, x=540, y=560):
    def f(cr, t, d):
        i = min(len(dias) - 1, int(t / max(0.12, d / len(dias))))
        rrect(cr, x - 170, y - 170, 340, 340, 24, (1, 1, 1))
        rrect(cr, x - 170, y - 170, 340, 90, 22, hexc("#E2553F"))
        texto(cr, dias[i], x, y + 90, 110 if len(dias[i]) <= 3 else 80, B.LINHA)
    return tela(f)


def frase_tela(linhas, y=860, tam=92, cor=(1, 1, 1)):
    def f(cr, t, d):
        a = min(1.0, t / 0.4)
        for i, l in enumerate(linhas):
            texto(cr, l, 540, y + i * tam * 1.25, tam, cor, alfa=a, contorno=B.LINHA, lw=12)
    return tela(f)


def fundo_cor(cor=hexc("#151530")):
    return lambda cr, t, d: (cr.set_source_rgb(*cor), cr.paint())


def split(esq, dir_, linha_cor=(1, 1, 1)):
    """Tela dividida ao meio: esq e dir_ sao funcoes de cena inteiras (cada uma desenha a tela toda)."""
    def fn(cr, t, d):
        for k, sc in enumerate((esq, dir_)):
            cr.save(); cr.rectangle(k * 540, 0, 540, 1920); cr.clip()
            cr.translate(-270 + k * 540, 0)
            sc(cr, t, d)
            cr.restore()
        linha(cr, [(540, 0), (540, 1920)], linha_cor, 12)
        linha(cr, [(540, 0), (540, 1920)], B.LINHA, 4)
    return fn


def close(fundo_, L, x=540, y=1720, s=1.35, zf=(1.55, 1.7), fx=(), antes=(), noite=0.0, tinta=None, **kw):
    return cena(fundo_, [ator(L, x, y, s, **kw)], foco=0, zf=zf, fx=list(fx), antes=list(antes), noite=noite, tinta=tinta)
