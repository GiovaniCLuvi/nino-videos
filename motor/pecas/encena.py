"""Cenas ENCENADAS (23/12/2026): a coisa impossivel acontece no corpo do personagem, dentro do cenario.
No roteiro: > encena n61_a som=...   (chama a funcao n61_a() daqui; os modificadores degraus/flash/cinza continuam valendo)
Por que existe: as Regras 8 a 32 (encenadas) perdiam 21% nos 3 s; as montadas com icone em fundo liso perdem 30%.
Regra: abertura SEMPRE por aqui. Nada de Nino parado apontando, icone em fundo liso ou placa explicando."""
import math
import kit, cena as C, bonecos_e as B, elenco as E
from cena import ator, cena, tela
from bonecos_e import rrect, circ, ellipse, poly, linha, texto, hexc, ease, estrela, com_alfa, pop
from kit_v2 import diz, bal, cam_cab
from motor_ref import pers, peca

YR = 1720
UP = lambda t, a, b: ease(min(1.0, max(0.0, (t - a) / max(1e-6, b - a))))
OURO, VERM, BRANCO = hexc("#F7C948"), hexc("#D9433B"), (1, 1, 1)


# ------------------------------------------------------------ ajudantes
def peito_xy(a, t, d):
    x, y, _ = a.pos(t, d); s = a.s(t, d) if callable(a.s) else a.s
    alt = (290 + 150) if a.L["adulto"] else (190 + 84)
    if a.kw.get("sentado"): alt -= 90
    return x, y - alt * s, s


def no_peito(a, des, esc=0.62, ini=0.0, dx=0):
    def f(cr, t, d):
        if t < ini: return
        x, y, s = peito_xy(a, t, d)
        cr.save(); cr.translate(x + dx * s, y); cr.rotate(0.05 * math.sin(t * 5)); cr.scale(s * esc, s * esc); des(cr, t); cr.restore()
    return f


def cracha(cr, t=0.0, txt="VISITA"):
    rrect(cr, -110, -70, 220, 150, 18, BRANCO, lw=5)
    rrect(cr, -110, -70, 220, 48, 18, VERM, lw=5)
    texto(cr, txt, 0, 46, 56, B.LINHA)
    rrect(cr, -22, -92, 44, 28, 8, hexc("#8A8F9C"), lw=4)


class some(ator):
    """ator que perde a opacidade: alfa(t, d) de 1 a 0 (fica um fantasminha de contorno)."""
    def __init__(self, *a, alfa=None, **k):
        self.alfa = alfa; super().__init__(*a, **k)

    def desenhar(self, cr, t, d):
        com_alfa(cr, self.alfa(t, d), lambda c: super(some, self).desenhar(c, t, d))


class vira_outro(ator):
    """ator que pisca entre dois visuais e termina no segundo (troca de cara)."""
    def __init__(self, L, L2, *a, em=0.9, dur=0.6, **k):
        self.L1, self.L2, self.em, self.dur = L, L2, em, dur; super().__init__(L, *a, **k)

    def desenhar(self, cr, t, d):
        u = t - self.em
        self.L = self.L1 if u < 0 else self.L2 if (u > self.dur or int(u / 0.075) % 2 == 0) else self.L1
        super().desenhar(cr, t, d)


def com_cabeca_de(L, M):
    n = dict(L)
    for k in ("cabelo", "tipo", "pele", "iris", "sardas", "oculos", "sobr"):
        n[k] = M[k]
    return n


def poeira(x, y, ini=0.0, n=9, cor=hexc("#EDE6D6")):
    def f(cr, t, d):
        u = t - ini
        if u < 0 or u > 1.3: return
        for i in range(n):
            a = i * 2.4; k = u / 1.3
            circ(cr, x + math.cos(a) * (60 + 210 * k), y + abs(math.sin(a)) * 160 * k + 300 * k * k * (i % 3) / 2, 20 * (1 - k) + 4, cor,
                 stroke=False, alfa=1 - k)
    return f


def rachadura(x, y, ini=0.0, s=1.0):
    def f(cr, t, d):
        k = UP(t, ini, ini + 0.25)
        if k <= 0: return
        for pts in ([(0, 0), (-60, -20), (-95, 15), (-170, -10)], [(0, 0), (50, -26), (100, 8), (180, -22)], [(0, 0), (-15, -45), (20, -80)]):
            linha(cr, [(x + px * k * s, y + py * k * s) for px, py in pts], B.LINHA, 7)
    return f


def notas_caem(n=12, x0=80, x1=1000, ate=9):
    def f(cr, t, d):
        for i in range(n):
            k = (t * 0.75 + i * 0.37) % 1.25
            x = x0 + (x1 - x0) * ((i * 0.618) % 1) + 30 * math.sin(t * 4 + i); y = -80 + k * 1750
            cr.save(); cr.translate(x, y); cr.rotate(math.sin(t * 5 + i) * 0.5)
            rrect(cr, -52, -28, 104, 56, 8, hexc("#7BC47F"), lw=4); circ(cr, 0, 0, 17, hexc("#CDEBC9"), lw=3); texto(cr, "$", 0, 10, 28, B.LINHA)
            cr.restore()
    return f


def numero_testa(a, n, muda=None, cor=OURO):
    """numero brilhando NA TESTA (nao em cima do olho). muda=(tempo, novo): troca com um pulo."""
    def f(cr, t, d):
        x, y = a.cabeca(t, d); s = a.s(t, d) if callable(a.s) else a.s
        v, k, c = n, 1.0, cor
        if muda and t > muda[0]:
            v = muda[1]; u = t - muda[0]; k = 1 + 0.9 * math.exp(-u * 6) * abs(math.cos(u * 16)); c = VERM if v < n else hexc("#5FBF6A")
        cr.save(); cr.translate(x, y - 84 * s); cr.scale(s * k, s * k)
        for r, al in ((72, 0.25), (56, 0.45)):
            circ(cr, 0, 0, r + 4 * math.sin(t * 6), c, stroke=False, alfa=al)
        rrect(cr, -58 if v > 99 else -44, -40, 116 if v > 99 else 88, 78, 30, BRANCO, lw=5)
        texto(cr, str(v), 0, 24, 66 if v < 100 else 50, B.LINHA)
        cr.restore()
    return f


def mesa(toalha="#F28B9B"):
    return kit.mesa_frente(-100, 1560, 1280, toalha=hexc(toalha))


def pratos(xs, y=1600):
    def f(cr, t, d):
        for x in xs:
            ellipse(cr, x, y, 92, 26, BRANCO); ellipse(cr, x, y - 4, 56, 14, hexc("#E7E3DA"), lw=3)
            circ(cr, x - 14, y - 16, 20, hexc("#C98B4B"), lw=3); circ(cr, x + 20, y - 14, 16, hexc("#6FBF73"), lw=3)
    return f


def fone(x, y, s=1.0, rot=-0.12):
    def f(cr, t, d):
        cr.save(); cr.translate(x, y + 5 * math.sin(t * 3 + x)); cr.rotate(rot); cr.scale(s, s)
        circ(cr, 0, -10, 120, hexc("#9FE0FF"), stroke=False, alfa=0.22)
        rrect(cr, -50, -88, 100, 176, 16, hexc("#2B2B38"), lw=5); rrect(cr, -40, -74, 80, 146, 8, hexc("#8FD3FA"), lw=3)
        for i in range(4):
            yy = -60 + ((t * 90 + i * 40) % 130); rrect(cr, -30, yy, 60, 18, 5, BRANCO, lw=0.1)
        cr.restore()
    return f


# ------------------------------------------------------------ N57 cracha no pai
def n57_a():
    a = ator(kit.PAI, 540, YR, 1.0, expr=lambda t, d: "sono" if t < 0.32 else "surpreso",
             be=lambda t, d: 8 + 70 * UP(t, 0.32, 0.5), bd=lambda t, d: 8 + 70 * UP(t, 0.32, 0.5))
    def voa(cr, t, d):
        x, y, s = peito_xy(a, t, d); k = min(1, 0.25 + t / 0.4)
        if k < 1:
            cr.save(); cr.translate(900 + (x - 900) * k, 700 + (y - 700) * k - 120 * math.sin(k * math.pi)); cr.rotate(k * 12.56); cr.scale(1.0, 1.0); cracha(cr, t); cr.restore()
    return cena("sala_noite", [a], cam=(540, 1180, 1.35, 1.38), fx=[voa, no_peito(a, cracha, 0.95, 0.3), C.impacto(540, 1310, 0.3, r=190)])


def n57_b():
    a = ator(kit.PAI, 540, YR, 1.0, expr="medo", olhar=(0, 0.9), be=42, bd=42, ae=-120, ad=-120, frente=(True, True))
    def puxa(cr, t, d):
        x, y, s = peito_xy(a, t, d); k = abs(math.sin(min(t, 1.2) * 5.2)) * 1.0
        yy = y + 150 * k
        for dx in (-60, 60):
            linha(cr, [(x + dx, y - 30), (x + dx * 0.9, yy - 50)], hexc("#F2E9D8"), 10)
        cr.save(); cr.translate(x, yy); cr.rotate(0.12 * math.sin(t * 20)); cr.scale(1.0, 1.0); cracha(cr, t); cr.restore()
    return cena("sala_noite", [a], cam=(540, 1215, 1.7, 1.75), fx=[puxa])


def n57_c():
    m = ator(kit.MAE, 230, YR, 1.0, expr="serio", olhar=(1, 0), fala=True, anim="cruza")
    n = ator(kit.NINO, 470, YR + 20, 0.95, expr="surpreso", olhar=(1, -0.3))
    a = ator(kit.PAI, 820, YR, 1.0, vira=-1, expr="vergonha", olhar=(1, 0))
    cam = (540, 1240, 1.05, 1.07)
    return cena("sala_estar", [m, a, n], cam=cam, fx=[no_peito(a, cracha_d, 0.95), diz(m, cam, "E o senhor,\nquem é?", tam=54, ini=0.02, outros=(n,))])


def cracha_d(cr, t=0.0):
    cracha(cr, t)


def n57_foto():
    """porta-retrato da familia com o pai no meio; ele do lado, com cracha de visita."""
    a = ator(kit.PAI, 700, YR + 60, 1.12, expr=lambda t, d: "surpreso" if t < 0.8 else "triste", olhar=(-0.9, -0.7), vira=1)
    def foto(cr, t, d):
        rrect(cr, 60, 470, 560, 520, 18, hexc("#8A5A34"), lw=7); rrect(cr, 95, 505, 490, 450, 8, hexc("#BFE6F7"), lw=4)
        cr.save(); cr.rectangle(97, 507, 486, 446); cr.clip()
        for L, x, y, s in ((kit.MAE, 200, 1250, 0.78), (kit.PAI, 350, 1255, 0.8), (kit.LARA, 485, 1190, 0.7)):
            B.boneco(cr, x, y, s, 0.5, L, expr="riso", sombra=False)
        cr.restore()
        texto(cr, "FAMÍLIA", 340, 945, 44, BRANCO, contorno=B.LINHA, lw=9)
    return cena("sala_estar", [a], antes=[foto], cam=(540, 1080, 1.12, 1.16), fx=[no_peito(a, cracha, 0.95)])


# ------------------------------------------------------------ N58 Papai Noel espia a briga
NOEL = B.look(adulto=True, pele="#F0C0A0", cabelo="#FFFFFF", tipo="careca", camisa="#D9433B", manga="longa", calca="#D9433B", perna="longa",
              sapato="#2A2830", sola="#2A2830", barba="#FFFFFF", bigode="#FFFFFF", iris="#4A6A8A", largo=1.35)


def gorro(a):
    def f(cr, t, d):
        x, y = a.cabeca(t, d); s = a.s
        cr.save(); cr.translate(x, y - 78 * s); cr.scale(1.75 * s, 1.5 * s)
        poly(cr, [(-72, 8), (72, 8), (40, -78), (102, -52)], VERM, lw=4); rrect(cr, -86, -10, 172, 36, 18, BRANCO, lw=4); circ(cr, 104, -48, 19, BRANCO, lw=4)
        cr.restore()
    return f


def rena(cr, t, x, y):
    M, M2 = hexc("#A8703C"), hexc("#7A4A2A")
    for i, dx in enumerate((-52, -30, 40, 62)):
        a = math.sin(t * 13 + i * 1.7) * 26
        linha(cr, [(x + dx, y + 10), (x + dx + a * 0.6, y + 52), (x + dx + a, y + 88)], B.LINHA, 19); linha(cr, [(x + dx, y + 10), (x + dx + a * 0.6, y + 52), (x + dx + a, y + 88)], M2, 11)
    ellipse(cr, x, y, 88, 42, M)
    poly(cr, [(x + 52, y - 10), (x + 80, y - 92), (x + 118, y - 82), (x + 86, y + 18)], M)
    for sx in (0, 18):
        linha(cr, [(x + 88 + sx, y - 112), (x + 74 + sx, y - 168), (x + 50 + sx, y - 190)], M2, 9); linha(cr, [(x + 77 + sx, y - 158), (x + 102 + sx, y - 186)], M2, 9)
    ellipse(cr, x + 116, y - 96, 46, 30, M); circ(cr, x + 158, y - 98, 15, VERM); circ(cr, x + 116, y - 106, 6, B.LINHA, stroke=False)


def treno_noel(px, py, s=1.0, expr="feliz", olhar=(0.8, 0.4)):
    def f(cr, t, d):
        x, y = kit.V(px, t, d), kit.V(py, t, d) + 10 * math.sin(t * 5)
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        for i in range(8):
            k = (t * 1.6 + i / 8) % 1; estrela(cr, -210 - k * 280, 30 * math.sin(i * 2 + t * 3) + 20, 15 * (1 - k), OURO, alfa=1 - k)
        linha(cr, [(60, -20), (300, -30)], B.LINHA, 6); rena(cr, t, 330, -10)
        circ(cr, -120, -80, 74, hexc("#7A9B5A"))
        a = ator(NOEL, -10, 230, 0.62, expr=expr, olhar=olhar, sombra=False, bd=70, ad=-10); cr.save(); cr.rectangle(-300, -900, 700, 940); cr.clip(); a.desenhar(cr, t, d); cr.restore(); gorro(a)(cr, t, d)
        poly(cr, [(-190, -70), (-150, -20), (60, -20), (112, -80), (128, 10), (90, 74), (-150, 74)], hexc("#C2382F"), lw=5)
        linha(cr, [(-170, 20), (110, 20)], OURO, 9)
        linha(cr, [(-190, 112), (110, 112), (160, 78)], B.LINHA, 16); linha(cr, [(-190, 112), (110, 112), (160, 78)], OURO, 9)
        for q in (-110, 50): linha(cr, [(q, 74), (q, 110)], OURO, 9)
        cr.restore()
    return f


def n58_a():
    return cena("duas_casas_noite", [], cam=(540, 760, 1.0, 1.05), fx=[treno_noel(lambda t, d: 330 + 170 * UP(t, 0, 0.9), lambda t, d: 560 + 150 * UP(t, 0, 1.0), 1.1)])


def _brigam(x0=0, farofa=True):
    m = ator(kit.MAE, 500, 1540, 1.0, expr="bravo", olhar=(1, 0), fala=True, bd=lambda t, d: 80 + 25 * math.sin(t * 13), ad=-10, vira=1)
    v = ator(kit.VO, 830, 1540, 1.0, expr="bravo", olhar=(1, 0), fala=True, bd=lambda t, d: 80 + 25 * math.cos(t * 12), ad=-10, vira=-1)
    return m, v


def n58_b():
    """de fora da janela: la dentro a mae e a vo brigam; o Papai Noel espia, faz que nao com a cabeca."""
    m, v = _brigam()
    noel = ator(NOEL, 210, 2010, 1.1, expr=lambda t, d: "surpreso" if t < 0.6 else "serio", olhar=(0.9, -0.2),
                cab=lambda t, d: 0 if t < 0.6 else 13 * math.sin((t - 0.6) * 11))
    def dentro(cr, t, d):
        cr.set_source_rgb(*hexc("#3C3568")); cr.paint()
        for i in range(14): linha(cr, [(0, i * 145), (1080, i * 145)], hexc("#322C5A"), 6)
        rrect(cr, 150, 430, 860, 860, 20, BRANCO, lw=8)
        cr.save(); cr.rectangle(185, 465, 790, 790); cr.clip()
        cr.set_source_rgb(*hexc("#FFD98A")); cr.paint()
        for a in (m, v): a.desenhar(cr, t, d)
        for i in range(12):                    # farofa voando
            k = (t * 1.1 + i / 12) % 1; circ(cr, 600 + math.cos(i * 1.9) * 330 * k, 1080 - 420 * math.sin(k * 3.1) + 100 * k, 11, hexc("#E0B45A"), lw=3)
        cr.restore()
        linha(cr, [(185, 860), (975, 860)], BRANCO, 14, alfa=0.0)
        rrect(cr, 120, 1255, 920, 46, 10, BRANCO, lw=6)
        for i in range(9): ellipse(cr, 150 + i * 108, 1262, 62, 24, BRANCO, stroke=False)
    return cena(None, [noel], antes=[dentro], cam=(540, 960, 1.0, 1.03), fx=[gorro(noel)])


def n58_c():
    n = ator(kit.NINO, 300, YR + 40, 0.95, expr="medo", olhar=(0.9, -1), bd=150, ad=0, be=150, ae=0, fala=True)
    cam = (540, 960, 1.0, 1.02)
    return cena("duas_casas_noite", [n], cam=cam,
                fx=[treno_noel(lambda t, d: 520 + 1500 * UP(t, 0.1, 1.3), lambda t, d: 560 - 260 * UP(t, 0.1, 1.2), 0.9, expr="serio"), diz(n, cam, "VOLTA!", tam=74, ini=0.05)])


def n58_seis():
    """quarto: risquinhos na parede (6 natais) e o treno passando na janela."""
    n = ator(kit.pers("NINO_PIJ") if hasattr(kit, "pers") else E.NINO_PIJ, 300, YR + 20, 1.0, expr="triste", olhar=(0.9, -0.8), bd=70, ad=60)
    def fora(cr, t, d):
        cr.save(); cr.rectangle(560, 270, 400, 500); cr.clip(); treno_noel(lambda t, d: 380 + 900 * (t / max(d, 0.1)), 480, 0.46, expr="serio")(cr, t, d); cr.restore()
    def riscos(cr, t, d):
        rrect(cr, 60, 640, 430, 330, 14, hexc("#F3E9D2"), lw=6); texto(cr, "NATAIS SEM NOEL", 275, 705, 42, B.LINHA)
        for i in range(6):
            if t > 0.08 * i:
                x = 115 + i * 62; linha(cr, [(x, 770), (x + 6, 900)], VERM, 14)
    return cena("quarto_noite", [n], antes=[fora, riscos], cam=(540, 960, 1.05, 1.1))


# ------------------------------------------------------------ N59 transparente
def n59_a():
    p = some(kit.PAI, 640, YR, 1.0, expr="calmo", olhar=(0, 0.9), be=60, bd=60, ae=-105, ad=-105, frente=(True, True), cab=5, alfa=lambda t, d: 0.75 - 0.63 * UP(t, 0.1, 1.2))
    n = ator(kit.NINO, 270, YR - 30, 1.0, expr="surpreso", olhar=(1, -0.2), bd=lambda t, d: 30 + 55 * UP(t, 0.3, 0.6), ad=0)
    return cena("sala_jantar", [p, n], cam=(560, 1130, 1.4, 1.44), fx=[mesa(), pratos((270, 640)), fone(640, 1370, 0.95)])


def n59_b():
    n = ator(kit.NINO, 540, YR - 30, 1.0, expr="medo", olhar=lambda t, d: (math.sin(t * 6), 0), anim="maos_rosto")
    ps = [some(kit.MAE, 180, YR, 1.0, expr="calmo", olhar=(0, 0.9), be=60, bd=60, ae=-105, ad=-105, frente=(True, True), alfa=lambda t, d: 1 - 0.9 * UP(t, 0.1, 0.8)),
          some(pers("PRIMA"), 900, YR - 20, 1.0, expr="calmo", olhar=(0, 0.9), be=60, bd=60, ae=-105, ad=-105, frente=(True, True), alfa=lambda t, d: 1 - 0.9 * UP(t, 0.5, 1.2))]
    return cena("sala_jantar", ps + [n], cam=(540, 1200, 1.02, 1.05), fx=[mesa(), pratos((180, 540, 900)), fone(180, 1400, 0.9), fone(900, 1440, 0.9)])


def n59_sumiu():
    """a familia inteira some da mesa, um por um; ficam os celulares e os garfos."""
    L = [(kit.VO, 130), (kit.MAE, 345), (kit.PAI, 735), (pers("PRIMA"), 950)]
    ps = [some(l, x, YR, 0.92, expr="calmo", olhar=(0, 0.9), be=60, bd=60, ae=-105, ad=-105, frente=(True, True),
               alfa=(lambda i: lambda t, d: 1 - UP(t, 0.35 + 0.33 * i, 0.6 + 0.33 * i))(i)) for i, (l, x) in enumerate(L)]
    n = ator(kit.NINO, 540, YR - 40, 0.95, expr=lambda t, d: "riso" if t < 0.5 else "surpreso", olhar=lambda t, d: (math.sin(t * 5), 0))
    def puf(cr, t, d):
        for i, (_, x) in enumerate(L): B.puff(cr, x, 1230, min(1, max(0, (t - 0.45 - 0.33 * i) / 0.45)))
    return cena("sala_jantar", ps + [n], cam=(540, 1200, 1.0, 1.04), fx=[mesa("#5FAE74"), pratos((130, 345, 540, 735, 950)), puf] + [fone(x, 1400, 0.8) for _, x in L])


def n59_sozinho():
    n = ator(kit.NINO, 540, YR - 40, 0.95, expr="medo", olhar=lambda t, d: (0.9 * math.sin(t * 4), 0), cab=lambda t, d: 6 * math.sin(t * 4))
    def garfos(cr, t, d):
        for i, x in enumerate((130, 345, 735, 950)):
            cr.save(); cr.translate(x + 60, 1470 - 110 * abs(math.sin(t * 4 + i))); cr.rotate(0.5); peca("garfo")(cr, t); cr.restore()
    return cena("sala_jantar", [n], cam=(540, 1230, 1.0, 1.0), fx=[mesa("#5FAE74"), pratos((130, 345, 540, 735, 950)), garfos] + [fone(x, 1380, 0.8) for x in (130, 345, 735, 950)])


# ------------------------------------------------------------ N63 cara do outro
def n63_a():
    N2 = com_cabeca_de(kit.NINO, kit.PRIMO)
    v = ator(kit.VO, 540, YR - 30, 1.0, expr="serio", olhar=(-0.6, 0.4), fala=True, be=70, ae=0)
    n = vira_outro(kit.NINO, N2, 230, YR + 20, 1.05, em=0.75, dur=0.7, expr=lambda t, d: "triste" if t < 0.75 else "medo", olhar=(0.5, -0.4),
                   be=lambda t, d: 8 + 92 * UP(t, 0.7, 1.0), bd=lambda t, d: 8 + 92 * UP(t, 0.7, 1.0), ae=140, ad=140, frente=(True, True))
    p = ator(kit.PRIMO, 860, YR + 20, 1.05, expr="feliz", olhar=(-0.8, 0))
    cam = (540, 1200, 1.05, 1.08)
    return cena("sala_estar", [v, p, n], cam=cam, fx=[diz(v, cam, "Por que você não é\nigual ao seu primo?", tam=54, ini=0.0)])


def n63_b():
    N2 = com_cabeca_de(kit.NINO, kit.PRIMO)
    n = ator(N2, 420, YR + 40, 1.1, expr="medo", olhar=(0.8, 0), anim="maos_rosto")
    e = ator(N2, 860, YR - 60, 0.85, vira=-1, expr="medo", olhar=(0.8, 0), anim="maos_rosto", sombra=False)
    def espelho(cr, t, d):
        rrect(cr, 640, 640, 420, 900, 40, hexc("#C28A3A"), lw=7); rrect(cr, 672, 672, 356, 836, 26, hexc("#CFEAF5"), lw=4)
        cr.save(); cr.rectangle(674, 674, 352, 832); cr.clip(); e.desenhar(cr, t, d); linha(cr, [(700, 860), (880, 690)], BRANCO, 16, alfa=0.6); cr.restore()
    return cena("quarto_dia", [n], antes=[espelho], cam=(560, 1130, 1.25, 1.3))


def _rosana():
    return pers("ROSANA")


def nariz(a, cresce=0.0, ini=0.0, k0=0.0):
    """narigao redondo da tia Rosana (cresce no rosto)."""
    def f(cr, t, d):
        x, y = a.cabeca(t, d); s = a.s
        k = 1.0 if not cresce else k0 + (1 - k0) * UP(t, ini, ini + cresce)
        if k <= 0.02: return
        k *= 1 + (0.12 * math.sin(t * 22) if cresce and t < ini + cresce else 0)
        cr.save(); cr.translate(x, y + 28 * s); cr.scale(s * k, s * k)
        ellipse(cr, 0, 0, 40, 34, B.esc(a.L["pele"], 0.06), lw=4.5); ellipse(cr, -13, -12, 10, 6, BRANCO, stroke=False, alfa=0.5)
        cr.restore()
    return f


def n63_mae():
    a = ator(kit.MAE, 400, YR + 30, 1.12, expr=lambda t, d: "triste" if t < 0.9 else "medo", olhar=(0, 0.5))
    return cena("sala_estar", [a], antes=[kit.em(peca("arvore_natal"), 850, 1330, 2.4)], cam=(470, 1080, 1.3, 1.34), fx=[nariz(a, 0.8, 0.9)])


def n63_nariz():
    a = ator(kit.MAE, 290, YR + 30, 1.1, expr="surpreso", olhar=(0, 0.6), anim="maos_peito")
    r = ator(_rosana(), 800, YR + 30, 1.1, vira=-1, expr="feliz", olhar=(0.4, 0), anim="acena")
    return cena("sala_estar", [a, r], cam=(545, 1150, 1.1, 1.12), fx=[nariz(a, 0.5, 0.0, 0.5), nariz(r), kit.pl("TIA ROSANA", x=780, y=560, tam=52, ini=0.05)])


def n63_cabelo():
    a = vira_outro(kit.MAE, com_cabeca_de(kit.MAE, _rosana()), 540, YR + 30, 1.15, em=0.2, dur=0.5, expr="medo", olhar=(0, -0.5), anim="maos_rosto")
    return cena("sala_estar", [a], cam=(540, 1080, 1.45, 1.5), fx=[nariz(a)])


# ------------------------------------------------------------ N64 tamanho da professora
def n64_a():
    P = pers("PROFESSORA")
    n = ator(kit.NINO, 420, YR + 30, 1.15, expr="surpreso", olhar=(0.8, 0.3), bd=82, ad=12)
    p = ator(P, 672, 1448, 0.36, expr="riso", olhar=(-0.4, -0.5), anim="acena", fala=True, sombra=False)
    return cena("sala_aula", [n, p], cam=(520, 1130, 1.45, 1.5))


def n64_b():
    P = pers("PROFESSORA")
    p = ator(P, 640, 2010, lambda t, d: 1.7 + 0.35 * UP(t, 0.0, 0.7), expr="riso", olhar=(-0.6, 0.6))
    f = ator(kit.PAI, 215, YR + 40, 0.6, expr="surpreso", olhar=(0.7, -1), bd=150, be=150)
    return cena("escola", [p, f], cam=(540, 960, 1.0, 1.03))


def n64_mesa():
    """professora do tamanho da caneta, em pe na carteira; os alunos olham de cima."""
    P = pers("PROFESSORA")
    ks = [ator(pers("LEO"), 200, 1560, 1.0, expr="surpreso", olhar=(0.7, 0.7)), ator(kit.LARA, 880, 1540, 1.0, expr="riso", olhar=(-0.7, 0.7)), ator(kit.NINO, 540, 1520, 1.0, expr="surpreso", olhar=(0, 0.9))]
    p = ator(P, 470, 1470, 0.38, expr="feliz", olhar=(0, -0.8), anim="acena", sombra=False)
    def tampo(cr, t, d):
        rrect(cr, -40, 1420, 1160, 560, 20, hexc("#D9A05B"), lw=6)
    def caneta(cr, t, d):
        rrect(cr, 610, 1190, 40, 230, 12, hexc("#3E7FD8"), lw=5); poly(cr, [(610, 1420), (650, 1420), (630, 1466)], hexc("#F3E3C3")); rrect(cr, 610, 1180, 40, 34, 10, hexc("#23457E"), lw=5)
    def prof(cr, t, d): p.desenhar(cr, t, d)
    return cena("sala_aula", ks, cam=(540, 1080, 1.2, 1.26), fx=[tampo, caneta, prof])


def n64_patio():
    """grande demais: a cabeca dela passa da parede da escola, os alunos dela na altura do joelho."""
    p = ator(pers("PROFESSORA"), 600, 2030, lambda t, d: 1.75 + 0.3 * UP(t, 0.1, 0.7), expr="surpreso", olhar=(-0.5, 0.8))
    c = [ator(kit.PAI, 200, YR + 60, 0.55, expr="surpreso", olhar=(0.7, -1), bd=150, be=150), ator(kit.NINO, 950, YR + 60, 0.55, vira=-1, expr="riso", olhar=(0.7, -1), bd=150, be=150)]
    return cena("patio_escola", [p] + c, cam=(540, 960, 1.0, 1.02))


def n64_rua():
    p = ator(pers("PROFESSORA"), 560, 2030, 2.05, expr="feliz", olhar=(-0.4, 0.8), anim="acena")
    c = [ator(kit.NINO, 160, YR + 70, 0.5, expr="surpreso", olhar=(0.7, -1), be=150, bd=150)]
    return cena("rua", [p] + c, cam=(540, 960, 1.0, 1.02))


def n64_chega():
    """a senhora de bengala entra andando, pequenininha perto da gigante."""
    p = ator(pers("PROFESSORA"), 700, 2030, 2.05, expr="surpreso", olhar=(-0.8, 0.9))
    v = ator(kit.VO, lambda t, d: -60 + 270 * UP(t, 0.0, 1.0), YR + 70, 0.62, expr="riso", olhar=(0.7, -0.9), bd=40)
    def bengala(cr, t, d):
        x = -60 + 270 * UP(t, 0.0, 1.0) + 92
        linha(cr, [(x, YR - 92), (x, YR + 70)], hexc("#6B3F1D"), 13); linha(cr, [(x, YR - 92), (x - 28, YR - 98)], hexc("#6B3F1D"), 13)
    return cena("rua", [p, v], cam=(540, 1050, 1.1, 1.12), fx=[bengala])


# ------------------------------------------------------------ N62 devolver o ano
def caixa_ano(x, y, s=1.0, abre=0.0, treme=1.0):
    def f(cr, t, d):
        q = treme * 7 * math.sin(t * 38); pulo = 26 * abs(math.sin(t * 9)) * treme
        cr.save(); cr.translate(x + q, y); cr.scale(s, s)
        cr.save(); cr.translate(0, -190 - pulo); cr.rotate(0.09 * math.sin(t * 17) * treme - kit.V(abre, t, d)); rrect(cr, -205, -34, 410, 62, 10, hexc("#C98B4B"), lw=6); cr.restore()
        if pulo > 9: rrect(cr, -180, -186, 360, 26, 4, hexc("#2A2440"), lw=0.1)
        rrect(cr, -188, -166, 376, 210, 12, hexc("#E0A862"), lw=6); texto(cr, "2026", 0, -30, 112, B.LINHA)
        cr.restore()
    return f


def placa_loja(cr, t, d):
    rrect(cr, 175, 110, 730, 150, 24, VERM, lw=7); texto(cr, "DEVOLUÇÃO DE ANO", 540, 206, 62, BRANCO)


def n62_a():
    m = ator(pers("VENDEDORA"), 800, 1500, 1.0, vira=-1, expr="surpreso", olhar=(0.7, 0.5), fala=True)
    p = ator(kit.PAI, 250, YR + 60, 1.05, expr="serio", olhar=(0.9, 0.2), bd=74, ad=-20)
    def balcao(cr, t, d): rrect(cr, 360, 1370, 800, 640, 14, hexc("#8E5A34"), lw=7); rrect(cr, 330, 1330, 830, 62, 14, hexc("#C98B4B"), lw=7)
    return cena("loja_horas", [m], antes=[placa_loja], cam=(540, 960, 1.0, 1.04),
                fx=[balcao, caixa_ano(600, 1300, 0.95), lambda cr, t, d: p.desenhar(cr, t, d)])


def n62_b():
    p = ator(kit.PAI, 540, YR + 130, 1.15, expr="medo", olhar=(0, 0.9), be=58, bd=58, ae=-80, ad=-80)
    def sai(cr, t, d):
        its = [("contas", 0.0), ("raio", 0.3), ("nuvem_escura", 0.55), ("coracao_partido", 0.8)]
        for i, (n, o) in enumerate(its):
            k = (t * 0.9 + o) % 1; a = (-0.95, -0.35, 0.35, 0.95)[i]
            cr.save(); cr.translate(540 + a * 480 * k, 1180 - 560 * math.sin(k * 2.4)); cr.rotate(a * t * 2); cr.scale(0.95 * min(1, k * 4), 0.95 * min(1, k * 4)); peca(n)(cr, t); cr.restore()
    return cena("loja_horas", [p], antes=[placa_loja], cam=(540, 1130, 1.18, 1.22), fx=[sai, caixa_ano(540, 1530, 1.25, 0.12)])


def n62_nota():
    m = ator(pers("VENDEDORA"), 330, YR - 20, 1.1, expr="feliz", olhar=(0.9, 0), bd=80, ad=10)
    def nota(cr, t, d):
        h = 720 * UP(t, 0.0, 0.8); cr.save(); cr.translate(745, 560)
        rrect(cr, -190, 0, 380, h + 40, 6, BRANCO, lw=6)
        cr.rectangle(-188, 2, 376, h + 34); cr.clip()
        for i, (s, z, c) in enumerate((("NOTA FISCAL", 50, B.LINHA), ("1 ANO USADO", 46, B.LINHA), ("estado: pesado", 40, VERM), ("devolve:", 40, B.LINHA), ("365 DIAS", 76, hexc("#3E9B4F")))):
            texto(cr, s, 0, 90 + i * 125, z, c)
        cr.restore()
    return cena("loja_horas", [m], antes=[placa_loja], cam=(540, 1060, 1.08, 1.12), fx=[nota])


# ------------------------------------------------------------ N56 numero na testa
def n56_a():
    n = ator(kit.NINO, 330, YR + 40, 1.12, expr=lambda t, d: "riso" if t < 0.75 else "surpreso", olhar=lambda t, d: (0.8, -0.4) if t < 0.75 else (0, -1))
    p = ator(kit.PAI, 780, YR + 40, 1.08, vira=-1, expr=lambda t, d: "riso" if t < 0.9 else "medo", olhar=(0.8, 0.3), fala=True, bd=lambda t, d: 20 + 40 * UP(t, 0, 0.3))
    cam = (550, 1130, 1.12, 1.15)
    return cena("sala_estar", [p, n], cam=cam, fx=[numero_testa(n, 4, (0.7, 3)), diz(p, cam, "Te amo, filho!", tam=62, ini=0.0)])


def _bebe(cr, x, y, t, n, pele, cab):
    rrect(cr, x - 135, y - 20, 270, 190, 34, hexc("#DDF1FA"), lw=6)
    ellipse(cr, x, y + 10, 104, 60, hexc("#F7C948"), lw=5)
    circ(cr, x, y - 66, 78, pele); cr.save(); cr.translate(x, y - 138); ellipse(cr, 0, 0, 26, 17, cab, lw=4); cr.restore()
    for sx in (-28, 28): circ(cr, x + sx, y - 56, 11, B.LINHA, stroke=False); circ(cr, x + sx + 3, y - 60, 4, BRANCO, stroke=False)
    ellipse(cr, x, y - 24, 10, 7, VERM, lw=3)
    k = 1 + 0.06 * math.sin(t * 7 + x)
    cr.save(); cr.translate(x, y - 108); cr.scale(k, k); circ(cr, 0, 0, 64, OURO, stroke=False, alfa=0.35); w = 116 if n > 99 else 84
    rrect(cr, -w / 2, -34, w, 66, 26, BRANCO, lw=5); texto(cr, str(n), 0, 20, 52, B.LINHA); cr.restore()
    rrect(cr, x - 150, y + 60, 300, 130, 24, BRANCO, lw=6)


def n56_b():
    n = ator(kit.NINO, 540, YR + 60, 1.05, costas=True)
    def bs(cr, t, d):
        for x, k, c in ((200, 217, "#8D5B3F"), (540, 40, "#F2C9A6"), (880, 3, "#C98E66")): _bebe(cr, x, 900, t, k, hexc(c), hexc("#3E2A20"))
    return cena("hospital_corredor", [], cam=(540, 900, 1.05, 1.15), fx=[bs])


def n56_c():
    n = ator(kit.NINO, 420, YR + 60, 1.2, expr="medo", olhar=(0, -1), be=80, bd=80, ae=120, ad=120)
    p = ator(kit.PAI, 830, YR, 1.0, vira=-1, expr="medo", olhar=(0.8, 0.2), be=100, bd=100, ae=138, ad=138, frente=(True, True))
    return cena("sala_estar", [p, n], cam=(480, 1080, 1.35, 1.4), fx=[numero_testa(n, 3)])


# ------------------------------------------------------------ N60 mae demitida
def n60_a():
    """Nino de gravata atras da mesa do RH; a mae do outro lado; o carimbo gigante desce no papel."""
    chefe = dict(kit.NINO, camisa=BRANCO, estampa="gravata", cor2=VERM)
    n = ator(chefe, 330, 1545, 1.12, expr="serio", olhar=(0.8, 0.1), be=60, ae=-90, bd=lambda t, d: 150 - 95 * UP(t, 0.25, 0.42), ad=0)
    m = ator(pers("MAE_CASA"), 850, YR + 50, 1.08, vira=-1, expr=lambda t, d: "neutro" if t < 0.45 else "surpreso", olhar=(0.8, 0.3))
    def mesa_(cr, t, d):
        rrect(cr, 60, 1440, 620, 560, 14, hexc("#8E5A34"), lw=7); rrect(cr, 30, 1400, 680, 60, 14, hexc("#C98B4B"), lw=7)
        rrect(cr, 90, 1500, 300, 110, 12, OURO, lw=6); texto(cr, "CHEFE", 240, 1578, 66, B.LINHA)
    def carimba(cr, t, d):
        k = UP(t, 0.25, 0.42); y = 800 + 480 * k - 330 * UP(t, 0.7, 1.0)
        cr.save(); cr.translate(560, 1392); cr.scale(1, 0.32); rrect(cr, -150, -150, 300, 280, 6, BRANCO, lw=6); cr.restore()
        if t > 0.42:
            e = pop(t, 0.42); cr.save(); cr.translate(560, 1130); cr.rotate(-0.12); cr.scale(e, e); rrect(cr, -235, -76, 470, 140, 14, BRANCO, lw=0.1); rrect(cr, -235, -76, 470, 140, 14, VERM, lw=6); texto(cr, "DEMITIDA", 0, 26, 88, BRANCO); cr.restore()
        if t < 1.0:
            cr.save(); cr.translate(560, y - 60); rrect(cr, -100, 90, 200, 50, 10, VERM, lw=6); rrect(cr, -34, -60, 68, 160, 20, hexc("#8E5A34"), lw=6); circ(cr, 0, -80, 52, hexc("#8E5A34"), lw=6); cr.restore()
    return cena("sala_estar", [n, m], cam=(540, 1080, 1.1, 1.13), fx=[mesa_, carimba])


def n60_b():
    """a mae vai embora com a caixa das coisas; os filhos olham."""
    m = ator(pers("MAE_CASA"), 600, YR + 20, 1.05, expr="triste", olhar=(0.6, 0.6), sai=("d", 0.7), be=52, bd=52, ae=-85, ad=-85, frente=(True, True))
    n = ator(kit.NINO, 190, YR + 40, 1.0, expr="riso", olhar=(1, -0.2), anim="acena"); 
    def cx(cr, t, d):
        x, y, s = peito_xy(m, t, d); cr.save(); cr.translate(x, y + 60); cr.scale(1.1, 1.1)
        rrect(cr, 30, -190, 30, 120, 8, hexc("#6FBF73"), lw=5); circ(cr, 45, -200, 40, hexc("#6FBF73"), lw=5); rrect(cr, -80, -160, 60, 100, 8, hexc("#8FD3FA"), lw=5)
        rrect(cr, -140, -90, 280, 180, 10, hexc("#E0A862"), lw=6); texto(cr, "COISAS", 0, -10, 48, B.LINHA); texto(cr, "DA MÃE", 0, 46, 48, B.LINHA); cr.restore()
    return cena("corredor_casa", [m, n], cam=(540, 1180, 1.12, 1.14), fx=[cx])


def n60_c():
    m = ator(pers("MAE_CASA"), 540, YR + 40, 1.12, expr=lambda t, d: "surpreso" if t < 0.7 else "bravo", olhar=(0, -0.7))
    def testa(cr, t, d):
        x, y = m.cabeca(t, d); cr.save(); cr.translate(x, y - 96); cr.rotate(-0.08 + 0.04 * math.sin(t * 8)); rrect(cr, -165, -52, 330, 98, 8, BRANCO, lw=5); texto(cr, "DEMITIDA", 0, 18, 62, VERM); cr.restore()
    return cena("cozinha_dia", [m], cam=(540, 1060, 1.5, 1.55), fx=[testa])


# ------------------------------------------------------------ N61 dinheiro = altura
def n61_a():
    m = ator(kit.MAE, 360, 1800, lambda t, d: 1.35 + 0.72 * UP(t, 0.1, 1.3), expr=lambda t, d: "feliz" if t < 1.0 else "surpreso", olhar=(0.4, 0.3))
    p = ator(kit.PAI, 830, 1800, lambda t, d: 0.95 - 0.55 * UP(t, 0.1, 1.3), expr="medo", olhar=(-0.6, -1), be=lambda t, d: 60 * UP(t, 0.3, 0.8), bd=lambda t, d: 60 * UP(t, 0.3, 0.8))
    return cena("sala_teto", [m, p], cam=(540, 960, 1.0, 1.0), fx=[notas_caem(9, 90, 640), rachadura(360, 232, 1.2, 1.1), poeira(360, 250, 1.2)])


def n61_b():
    m = ator(kit.MAE, 500, 1850, 2.0, expr="vergonha", olhar=(0.2, 0.9), cab=lambda t, d: 24 + 2 * math.sin(t * 5), be=150, ae=20, bd=150, ad=20)
    n = ator(kit.NINO, 890, 1810, 0.85, expr="surpreso", olhar=(-0.5, -1))
    return cena("sala_teto", [m, n], cam=(540, 700, 1.25, 1.3), fx=[rachadura(500, 232, 0.0, 1.3), poeira(500, 250, 0.1)])


def n61_c():
    p = ator(kit.PAI, 540, 1660, 0.72, expr=lambda t, d: "triste" if t < 0.9 else "vergonha", olhar=(0, -0.9), anim="acena", sombra=False)
    def movel(cr, t, d):
        rrect(cr, 60, 1000, 960, 1000, 20, hexc("#B9783F"), lw=8); rrect(cr, 120, 1060, 840, 200, 14, hexc("#8E5A34"), lw=6)
        rrect(cr, 135, 1210, 810, 90, 6, hexc("#3A2418"), lw=5)
    def frente(cr, t, d):
        for i, c in enumerate(("#F2879B", "#8FD3FA", "#F7C948", "#6FBF73")): ellipse(cr, 260 + i * 190, 1345, 110, 46, hexc(c), lw=5)
        rrect(cr, 68, 1500, 944, 700, 6, hexc("#B9783F"), lw=0.1); rrect(cr, 90, 1350, 900, 230, 16, hexc("#D9A05B"), lw=8); rrect(cr, 120, 1640, 840, 200, 14, hexc("#A86A34"), lw=6); circ(cr, 540, 1740, 24, OURO, lw=6); circ(cr, 540, 1465, 28, OURO, lw=6)
    return cena("sala_estar", [p], antes=[movel], cam=(540, 1120, 1.12, 1.18), fx=[frente])


# ------------------------------------------------------------ cenas de apoio (tiram os cartoes de fundo liso)
def sofa(cr, t, d):
    V1, V2 = hexc("#4F7FC4"), hexc("#3C68A8")
    rrect(cr, 330, 1130, 640, 400, 60, V2, lw=7)
    for x in (365, 655): rrect(cr, x, 1180, 280, 260, 40, V1, lw=5)
    rrect(cr, 350, 1430, 600, 130, 36, V1, lw=7)
    rrect(cr, 280, 1290, 110, 330, 44, V2, lw=7); rrect(cr, 910, 1290, 110, 330, 44, V2, lw=7)
    rrect(cr, 330, 1540, 640, 80, 20, V2, lw=7)


def n57_sofa():
    """o pai duro no sofa da propria sala, de cracha; a mae serve cafe pra visita."""
    a = ator(kit.PAI, 640, YR - 40, 1.05, expr="vergonha", olhar=(-0.6, 0.2), sentado=True)
    m = ator(kit.MAE, 230, YR + 20, 1.0, expr="calmo", olhar=(1, 0), bd=70, ad=10)
    def xic(cr, t, d):
        x, y, s = peito_xy(m, t, d); cr.save(); cr.translate(x + 175, y - 60); cr.scale(1.0, 1.0); peca("xicara")(cr, t); cr.restore()
    return cena("sala_estar", [m, a], antes=[sofa], cam=(520, 1260, 1.12, 1.15), fx=[no_peito(a, cracha, 0.95), xic])


def n58_farofa():
    """as duas farofas na mesa: a da mae com uva-passa, a da vo sem."""
    m = ator(kit.MAE, 270, YR - 20, 1.05, expr="bravo", olhar=(1, 0), fala=True, bd=75, ad=0)
    v = ator(kit.VO, 810, YR - 20, 1.05, vira=-1, expr="bravo", olhar=(1, 0), anim="nega")
    def tig(cr, t, d):
        for x, uva in ((300, True), (780, False)):
            poly(cr, [(x - 130, 1540), (x + 130, 1540), (x + 90, 1640), (x - 90, 1640)], hexc("#5B8FD9") if uva else hexc("#E86A8A"), lw=6)
            ellipse(cr, x, 1540, 130, 52, hexc("#E8BE62"), lw=6)
            for i in range(9): circ(cr, x - 90 + i * 23, 1532 + (i % 3) * 12 - 8, 7, hexc("#C98F35"), stroke=False)
            if uva:
                for i in range(7): ellipse(cr, x - 84 + i * 28, 1526 + (i % 2) * 22, 12, 9, hexc("#4A2340"), lw=3)
    return cena("sala_jantar", [m, v], cam=(540, 1210, 1.08, 1.1), fx=[mesa("#5FAE74"), tig, kit.pl("COM UVA-PASSA", x=290, y=830, tam=44, ini=0.02), kit.pl("SEM UVA-PASSA", x=790, y=830, tam=44, ini=0.02)])


def n60_castigo():
    m = ator(pers("MAE_CASA"), 740, YR + 20, 1.1, vira=-1, expr="bravo", olhar=(1, 0.2), bd=125, ad=10, fala=True)
    n = ator(kit.NINO, 300, YR + 40, 1.05, expr="bravo", olhar=(0.8, -0.8), be=62, bd=62, ae=0, ad=0)
    def ctr(cr, t, d):
        cr.save(); cr.translate(505, 1040 - 190 * UP(t, 0.1, 0.5)); cr.rotate(0.12 * math.sin(t * 8)); cr.scale(1.0, 1.0); peca("controle_game")(cr, t); cr.restore()
    return cena("sala_estar", [m, n], cam=(540, 1180, 1.12, 1.15), fx=[ctr])


def n60_cartorio():
    """balcao do cartorio: Nino na ponta do pe e o carimbo batendo no papel."""
    c = ator(pers("PREFEITO"), 740, 1500, 1.0, vira=-1, expr="serio", olhar=(0.6, 0.6), be=70, ae=-20)
    n = ator(kit.NINO, 250, YR + 60, 1.05, expr="bravo", olhar=(0.9, -0.5), bd=100, ad=0)
    def bal_(cr, t, d): rrect(cr, 360, 1370, 800, 640, 14, hexc("#8E5A34"), lw=7); rrect(cr, 330, 1330, 830, 62, 14, hexc("#C98B4B"), lw=7)
    def car(cr, t, d):
        q = abs(math.sin(t * 6)); rrect(cr, 440, 1290, 220, 44, 6, BRANCO, lw=5)
        cr.save(); cr.translate(550, 1240 - 190 * q); rrect(cr, -90, 0, 180, 48, 10, VERM, lw=6); rrect(cr, -30, -130, 60, 134, 18, hexc("#8E5A34"), lw=6); circ(cr, 0, -150, 46, hexc("#8E5A34"), lw=6); cr.restore()
    return cena("cartorio", [c], cam=(540, 1130, 1.1, 1.13), fx=[bal_, car, lambda cr, t, d: n.desenhar(cr, t, d)])


def relogio_digital(cr, t=0.0, txt="0h00"):
    """relogio com a hora CERTA (o despertador de ponteiro sempre marca 4h30)."""
    rrect(cr, -170, -80, 340, 160, 30, hexc("#3A2F55"), lw=6); rrect(cr, -145, -56, 290, 112, 14, hexc("#1B1630"), lw=4)
    h, m = txt.split("h"); texto(cr, h + (":" if int(t * 2) % 2 == 0 else " ") + m, 0, 32, 92, hexc("#FF6B5E"))
    for x in (-110, 110): rrect(cr, x - 22, 80, 44, 22, 8, hexc("#3A2F55"), lw=5)


def n57_hora():
    l = ator(kit.LARA, 640, YR + 20, 1.05, expr="medo", olhar=(-0.5, -0.3), be=100, bd=100, ae=120, ad=120)
    def r(cr, t, d): cr.save(); cr.translate(330, 900); cr.scale(1.25, 1.25); relogio_digital(cr, t, "2h10"); cr.restore()
    return cena("quarto_noite", [l], cam=(540, 1130, 1.12, 1.15), fx=[r])


def n57_cai():
    """o cracha descola do peito e cai no chao, sozinho."""
    a = ator(kit.PAI, 540, YR, 1.0, expr=lambda t, d: "calmo" if t < 0.35 else "surpreso", olhar=lambda t, d: (0, 0) if t < 0.35 else (0, 1))
    def c(cr, t, d):
        x, y, s = peito_xy(a, t, d); u = max(0, t - 0.35); k = min(1.0, (u / 0.55) ** 2)
        q = 0 if u < 0.55 else 60 * abs(math.sin((u - 0.55) * 9)) * math.exp(-(u - 0.55) * 5)
        cr.save(); cr.translate(x + 150 * k, y + (YR + 10 - y) * k - q); cr.rotate(0.05 + 0.5 * k); cr.scale(0.95, 0.95); cracha(cr, t); cr.restore()
    return cena("quarto_noite", [a], cam=(540, 1230, 1.25, 1.28), fx=[c])


def arvore_sem_estrela(cr, t):
    import natal
    g = natal.estrela; natal.estrela = lambda *a, **k: None
    try: natal.arvore_natal(cr, t)
    finally: natal.estrela = g


def n57_estrela(k0=None):
    """a Lara no ombro do pai coloca a estrela no alto da arvore."""
    K = (lambda t: UP(t, 0.15, 0.95)) if k0 is None else (lambda t: k0)
    l = ator(kit.LARA, 330, 1120, 0.85, expr="riso", olhar=(0.9, 0.1), bd=lambda t, d: 115 - 20 * K(t), ad=0, be=20, sombra=False)
    a = ator(kit.PAI, 330, YR, 1.05, expr="riso", olhar=(0.5, -0.9), be=150, bd=150, ae=20, ad=20)
    n = ator(kit.NINO, 930, YR + 40, 0.95, vira=-1, expr="riso", olhar=(0.7, -0.8), anim="bracos_cima")
    def arv(cr, t, d): cr.save(); cr.translate(700, 1330); cr.scale(3.2, 3.2); arvore_sem_estrela(cr, t); cr.restore()
    def est(cr, t, d):
        k = K(t); x, y = 480 + 220 * k, 830 + 55 * k - 70 * math.sin(k * 3.1)
        if k >= 1: circ(cr, x, y, 120 + 10 * math.sin(t * 7), OURO, stroke=False, alfa=0.35)
        estrela(cr, x, y, 78, OURO, stroke=True)
    return cena("sala_estar", [l, a, n], antes=[arv], cam=(560, 1130, 1.05, 1.08), fx=[est])


def n57_estrela2():
    return n57_estrela(1.0)


# ------------------------------------------------------------ N58, segunda metade
def farofa(cr, t=0.0):
    poly(cr, [(-130, 0), (130, 0), (90, 100), (-90, 100)], hexc("#5B8FD9"), lw=6); ellipse(cr, 0, 0, 130, 52, hexc("#E8BE62"), lw=6)
    for i in range(11): circ(cr, -95 + i * 19, (i % 3) * 13 - 14, 7, hexc("#C98F35"), stroke=False)


def n58_sete():
    """o treno passa de novo na janela; o Nino faz o setimo risco, rindo."""
    n = ator(E.NINO_PIJ, 300, YR + 20, 1.0, expr="riso", olhar=(0.6, -0.8), be=150, ae=20)
    def fora(cr, t, d):
        cr.save(); cr.rectangle(560, 270, 400, 500); cr.clip(); treno_noel(lambda t, d: 380 + 900 * (t / max(d, 0.1)), 480, 0.46, expr="riso")(cr, t, d); cr.restore()
    def riscos(cr, t, d):
        rrect(cr, 60, 640, 430, 330, 14, hexc("#F3E9D2"), lw=6); texto(cr, "NATAIS SEM NOEL", 275, 705, 42, B.LINHA)
        for i in range(7):
            if i < 6 or t > 0.45:
                x = 95 + i * 58; linha(cr, [(x, 770), (x + 6, 900)], VERM if i < 6 else hexc("#3E9B4F"), 14)
    return cena("quarto_noite", [n], antes=[fora, riscos], cam=(540, 960, 1.05, 1.1))


def n58_passa():
    m, v = ator(kit.MAE, 330, YR, 1.0, expr="riso", olhar=(0.6, -1)), ator(kit.VO, 700, YR, 1.0, vira=-1, expr="riso", olhar=(0.6, -1))
    return cena("duas_casas_noite", [m, v], cam=(540, 960, 1.0, 1.02), fx=[treno_noel(lambda t, d: -100 + 1500 * t / max(d, 0.1), 600, 0.9, expr="riso")])


def n58_bilhete():
    n = ator(kit.NINO, 235, YR + 60, 1.0, expr="surpreso", olhar=(0.9, -0.8))
    def b(cr, t, d):
        cr.save(); cr.translate(560, 960); cr.rotate(-0.04); rrect(cr, -270, -230, 540, 420, 10, hexc("#FFF6DC"), lw=6)
        circ(cr, 0, -205, 18, VERM, lw=4)
        for i, (s, z, c) in enumerate((("Briga que termina", 50, B.LINHA), ("em risada", 50, B.LINHA), ("NÃO CONTA.", 62, VERM), ("Ass: Noel", 40, B.LINHA))): texto(cr, s, 0, -120 + i * 82, z, c)
        cr.restore()
    return cena("casa_porta", [], cam=(540, 960, 1.05, 1.1), fx=[b, lambda cr, t, d: n.desenhar(cr, t, d)])


def n61_sofa():
    """os tres apertados no sofa, do mesmo tamanho, o Nino no meio."""
    m = ator(kit.MAE, 380, YR - 30, 1.0, expr="riso", olhar=(0.5, 0.4), sentado=True, bd=60, ad=-20)
    p = ator(kit.PAI, 880, YR - 30, 1.0, vira=-1, expr="riso", olhar=(0.5, 0.4), sentado=True, bd=60, ad=-20)
    n = ator(kit.NINO, 632, YR - 20, 1.0, expr="riso", olhar=(0, -0.3), sentado=True)
    return cena("sala_estar", [m, p, n], antes=[sofa_largo], cam=(632, 1230, 1.12, 1.15))


def sofa_largo(cr, t, d):
    cr.save(); cr.translate(632, 0); cr.scale(1.3, 1); cr.translate(-650, 0); sofa(cr, t, d); cr.restore()


from encena2 import *  # cenas de janeiro/2027 (N67 a N72)
