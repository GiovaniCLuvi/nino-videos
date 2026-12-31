"""Cenarios dos videos novos, no estilo da versao 7 (desenhados com cenarios/pecas.py), contorno mais fino.
gerar(nome) -> estudio/fundos/<nome>.png (2x). Rodar: python3 fundos.py [nomes...] (sem nomes = todos) e --folha."""
import importlib.util, math, sys
from pathlib import Path
import numpy as np
import cairo

CEN = Path("/mnt/project-files/cenarios")
F7 = Path("/mnt/project-files/fabrica/versoes30")
PASTA = Path(__file__).resolve().parent / "fundos"
PASTA.mkdir(exist_ok=True)
W, H = 1080, 1920
FINO = 0.54           # versao 7 = 0.72; 25% mais fino


def _mod(nome, base=CEN):
    chave = f"_cen_{nome}"
    if chave in sys.modules:
        return sys.modules[chave]
    if str(base) not in sys.path:
        sys.path.insert(0, str(base))
    spec = importlib.util.spec_from_file_location(nome, base / f"{nome}.py")
    m = importlib.util.module_from_spec(spec); sys.modules[nome] = m; sys.modules[chave] = m; spec.loader.exec_module(m)
    return m


est = _mod("estilo"); P = _mod("pecas"); CENAS = _mod("cenas")
est.registrar_fontes()
from pecas import *  # noqa
from estilo import forma, traco, ret, circulo, elipse, chapado, grad_v, brilho, texto, C, mix, escuro, claro  # noqa


class _CtxFino(cairo.Context):
    def set_line_width(self, w):
        super().set_line_width(w * FINO)


def avivar(rgb, sat=1.4, contraste=1.1):
    l = rgb.mean(axis=2, keepdims=True)
    rgb = l + (rgb - l) * sat
    rgb = (rgb - 0.5) * contraste + 0.5
    lum = rgb.mean(axis=2, keepdims=True)
    rgb = np.where(lum < 0.3, rgb * 0.45, rgb)
    return np.clip(rgb, 0, 1)


def _render(desenho):
    sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2 * W, 2 * H); cr = _CtxFino(sup)
    cr.scale(2, 2); desenho(cr); sup.flush()
    buf = np.ndarray((2 * H, 2 * W, 4), np.uint8, buffer=sup.get_data())
    return buf[:, :, [2, 1, 0]].astype(np.float32) / 255


def _salvar(nome, rgb):
    from PIL import Image
    out = PASTA / f"{nome}.png"
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(out)
    return out


def noite(rgb, forca=1.0, janelas=True):
    """Versao noturna: escurece para azul, acende janelas (vidro azul claro) e luzinhas amarelas."""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    vidro = (np.abs(r - 0.66) < 0.12) & (np.abs(g - 0.76) < 0.12) & (np.abs(b - 0.85) < 0.12)
    luz = np.zeros_like(vidro)
    if not janelas:
        vidro = np.zeros_like(vidro)
    out = rgb * np.array([0.30, 0.34, 0.62], np.float32) + np.array([0.02, 0.02, 0.07], np.float32)
    out = rgb + (out - rgb) * forca
    quente = np.array([1.0, 0.84, 0.45], np.float32)
    out[vidro] = quente * (0.85 + 0.15 * g[vidro, None])
    out[luz] = rgb[luz]
    # brilho em volta das luzes
    from PIL import Image, ImageFilter
    m = ((vidro | luz).astype(np.float32) * 255).astype(np.uint8)
    gl = np.asarray(Image.fromarray(m).resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(10)).resize((2 * W, 2 * H)), np.float32) / 255
    out = out + gl[..., None] * np.array([0.35, 0.25, 0.08], np.float32) * 0.9
    return np.clip(out, 0, 1)


# ============================================================ pecas extras
def pia(cr, x, y, w=520, louca=True, cor="#9AA7B8"):
    """Bancada com pia; (x,y) = canto de cima-esquerda do tampo."""
    ret(cr, x, y + 40, w, 460, "#D98A5A", r=6)
    for i in range(3):
        ret(cr, x + 20 + i * (w - 40) / 3, y + 80, (w - 40) / 3 - 14, 380, "#E9A070", r=8, lw=4)
        circulo(cr, x + 20 + i * (w - 40) / 3 + (w - 40) / 6 - 7, y + 140, 9, "#F2E2C8", 3)
    ret(cr, x - 14, y, w + 28, 46, "#E8E2D6", r=8)
    ret(cr, x + w * 0.22, y + 6, w * 0.56, 30, "#B9C3CF", r=10, lw=4)
    # torneira
    traco(cr, [(x + w * 0.5, y), (x + w * 0.5, y - 110), (x + w * 0.5 + 70, y - 110), (x + w * 0.5 + 70, y - 80)], 18, (0.07, 0.05, 0.07), 0)
    traco(cr, [(x + w * 0.5, y), (x + w * 0.5, y - 110), (x + w * 0.5 + 70, y - 110), (x + w * 0.5 + 70, y - 80)], 10, "#C9D2DC", 0)
    if louca:
        cores = ["#F7F2E6", "#8FC1D8", "#F2CF6B", "#E98A7A", "#F7F2E6", "#A8CF8E"]
        for i in range(9):
            px = x + w * 0.2 + (i % 5) * w * 0.13 + (i // 5) * 30
            py = y - 30 - (i // 5) * 46
            elipse(cr, px, py, 46, 22, cores[i % len(cores)], lw=4)
            elipse(cr, px, py - 4, 26, 10, escuro(C(cores[i % len(cores)]), 0.1), lw=2)
        ret(cr, x + w * 0.78, y - 120, 56, 110, "#F2879B", r=10, lw=4)       # copo
        for k in range(6):
            circulo(cr, x + w * 0.3 + k * 50, y - 60 - (k % 3) * 20, 16, "#FFFFFF", 2.5)   # espuma


def armario_alto(cr, x, y, w, h, cor="#E9A070"):
    ret(cr, x, y, w, h, cor, r=6)
    ret(cr, x + 12, y + 12, w / 2 - 18, h - 24, claro(C(cor), 0.1), r=6, lw=4)
    ret(cr, x + w / 2 + 6, y + 12, w / 2 - 18, h - 24, claro(C(cor), 0.1), r=6, lw=4)
    circulo(cr, x + w / 2 - 20, y + h / 2, 8, "#F2E2C8", 3); circulo(cr, x + w / 2 + 20, y + h / 2, 8, "#F2E2C8", 3)


def geladeira(cr, x, y, w=240, h=560, cor="#E8EEF5", bilhete=False):
    ret(cr, x, y, w, h, cor, r=26)
    traco(cr, [(x + 4, y + h * 0.36), (x + w - 4, y + h * 0.36)], 6)
    ret(cr, x + w - 40, y + 50, 16, 100, "#9AA7B8", r=8, lw=3); ret(cr, x + w - 40, y + h * 0.42, 16, 140, "#9AA7B8", r=8, lw=3)
    if bilhete:
        ret(cr, x + 40, y + h * 0.45, 110, 130, "#FFF3A8", lw=3)
        for i in range(5):
            traco(cr, [(x + 54, y + h * 0.45 + 24 + i * 20), (x + 134 - (i % 2) * 20, y + h * 0.45 + 24 + i * 20)], 3, "#6B7A99", 0)
        circulo(cr, x + 95, y + h * 0.45 + 2, 9, "#E2553F", 3)


def fogao(cr, x, y, w=300, panela=True):
    ret(cr, x, y, w, 420, "#F2F0EA", r=10)
    ret(cr, x + 26, y + 120, w - 52, 240, "#3E4A5A", r=12, lw=4)
    ret(cr, x + 46, y + 140, w - 92, 120, "#5E6E82", r=8, lw=3)
    for i in range(4):
        circulo(cr, x + 40 + i * (w - 80) / 3, y + 60, 16, "#3C3A45", 3)
    ret(cr, x - 6, y - 16, w + 12, 26, "#C9D2DC", r=6)
    if panela:
        ret(cr, x + 40, y - 110, 140, 96, "#5E8CC9", r=14)
        ret(cr, x + 20, y - 124, 180, 22, "#4A74AE", r=10, lw=4)


def mesa(cr, x, y, w=520, cor="#C38A5E", toalha=None):
    if toalha:
        forma(cr, [(x - 30, y), (x + w + 30, y), (x + w + 50, y + 130), (x - 50, y + 130)], toalha)
    else:
        ret(cr, x, y, w, 36, cor, r=6)
    for lx in (x + 20, x + w - 50):
        ret(cr, lx, y + (130 if toalha else 36), 30, 220 - (94 if toalha else 0), escuro(C(cor), 0.15), lw=4)


def cadeira(cr, x, y, cor="#C38A5E"):
    ret(cr, x, y - 260, 30, 300, cor, lw=4); ret(cr, x + 120, y - 260, 30, 300, cor, lw=4)
    ret(cr, x - 6, y - 270, 162, 40, cor, r=10)
    ret(cr, x - 10, y - 20, 170, 34, cor, r=8)
    ret(cr, x, y + 14, 26, 140, escuro(C(cor), 0.15), lw=4); ret(cr, x + 124, y + 14, 26, 140, escuro(C(cor), 0.15), lw=4)


def estante(cr, x, y, w, h, cor="#A87050"):
    ret(cr, x, y, w, h, cor, r=4)
    n = 4
    cores = ["#E2553F", "#4FA3E3", "#F7C948", "#6FBF73", "#B79AD9", "#F28C38"]
    for i in range(n):
        yy = y + 20 + i * (h - 40) / n
        ret(cr, x + 14, yy, w - 28, (h - 40) / n - 14, escuro(C(cor), 0.25), lw=3)
        xx = x + 22
        k = i * 3
        while xx < x + w - 50:
            bw = 22 + (k % 3) * 8
            ret(cr, xx, yy + 12 + (k % 2) * 8, bw, (h - 40) / n - 40 - (k % 2) * 8, cores[k % len(cores)], lw=3)
            xx += bw + 4; k += 1


def cama(cr, x, y, w=620, cor="#3E7FD8", lencol="#FFFFFF", travesseiro=True):
    ret(cr, x - 20, y - 260, 40, 420, "#B07A4F", r=8)
    ret(cr, x, y - 60, w, 160, "#B07A4F", r=8)
    ret(cr, x + 10, y - 120, w - 20, 90, lencol, r=24)
    ret(cr, x + 150, y - 130, w - 160, 140, cor, r=20)
    for i in range(6):
        circulo(cr, x + 200 + i * (w - 220) / 6, y - 60, 7, "#FFFFFF", 2)
    if travesseiro:
        ret(cr, x + 20, y - 190, 150, 80, "#FFFFFF", r=30)


def tv(cr, x, y, w=420, h=280, ligada=False):
    ret(cr, x, y, w, h, "#2A2830", r=14)
    ret(cr, x + 16, y + 16, w - 32, h - 32, "#5E8CC9" if ligada else "#3C4A5E", r=8, lw=3)
    ret(cr, x + w / 2 - 40, y + h, 80, 40, "#3C3A45", lw=4)
    ret(cr, x + w / 2 - 120, y + h + 40, 240, 18, "#3C3A45", r=6, lw=4)


def bancada_lab(cr, x, y, w=900):
    ret(cr, x, y, w, 40, "#8A6A4A", r=6)
    ret(cr, x + 20, y + 40, 40, 320, "#6B5040", lw=4); ret(cr, x + w - 60, y + 40, 40, 320, "#6B5040", lw=4)
    ret(cr, x + 60, y + 200, w - 120, 26, "#6B5040", lw=4)


def maquina(cr, x, y, w=260, h=220, cor="#7FB3A6", luz="#6FDB6F"):
    ret(cr, x, y, w, h, cor, r=18)
    ret(cr, x + 24, y + 24, w * 0.5, h * 0.45, "#F7F2E6", r=10, lw=4)
    traco(cr, [(x + 24 + w * 0.25, y + 24 + h * 0.4), (x + 24 + w * 0.36, y + 40)], 6, (0.85, 0.2, 0.2), 0)
    circulo(cr, x + w - 50, y + 50, 18, luz, 4)
    for i in range(3):
        circulo(cr, x + 40 + i * 50, y + h - 46, 14, ["#E2553F", "#F7C948", "#4FA3E3"][i], 3)


def fios(cr, pts, cor="#3C3A45"):
    traco(cr, pts, 8, cor, 0.6)


def lampada_teto(cr, x, y0=0, y1=220, acesa=True):
    traco(cr, [(x, y0), (x, y1)], 5)
    forma(cr, [(x - 70, y1 + 70), (x + 70, y1 + 70), (x + 34, y1), (x - 34, y1)], "#5E6E82")
    if acesa:
        circulo(cr, x, y1 + 76, 26, "#FFF1B0", 4)


def janela_noite(cr, x, y, w, h, cortina="#7A5C8E", lua=True):
    ret(cr, x - 6, y - 6, w + 12, h + 12, "#F3E6CF")
    chapado(cr, x + 6, y + 6, w - 12, h - 12, grad_v(y, y + h, [(0, (0.12, 0.13, 0.32)), (1, (0.24, 0.24, 0.5))]))
    if lua:
        circulo(cr, x + w * 0.7, y + h * 0.28, min(w, h) * 0.11, "#FFF1C6", 3)
    for i in range(8):
        cr.new_path(); cr.arc(x + 20 + (i * 53) % (w - 40), y + 24 + (i * 37) % (h * 0.6), 3, 0, 6.3); cr.set_source_rgb(1, 0.96, 0.8); cr.fill()
    traco(cr, [(x + w / 2, y + 6), (x + w / 2, y + h - 6)], 7, "#F3E6CF", 0)
    traco(cr, [(x + 6, y + h * 0.45), (x + w - 6, y + h * 0.45)], 7, "#F3E6CF", 0)
    for lado in (0, 1):
        cx0 = x + 6 if lado == 0 else x + w - 6; d = 1 if lado == 0 else -1
        forma(cr, [(cx0, y + 6), (cx0 + d * w * 0.24, y + 6), (cx0 + d * w * 0.1, y + h * 0.55), (cx0 + d * w * 0.18, y + h - 6), (cx0, y + h - 6)], cortina, 4, 0.6)


def comodo(cr, parede=("#F7C9A8", "#F2BD98"), piso_y=1400, piso="#C38A5E", rodape_cor="#9B6A4D", tapete=None, azulejo=None,
           listras=True):
    if azulejo:
        chapado(cr, 0, 0, W, piso_y, C(parede[0]))
        for i in range(0, W, 90):
            for j in range(int(piso_y * 0.45), piso_y, 90):
                ret(cr, i + 3, j + 3, 84, 84, azulejo if (i // 90 + j // 90) % 2 else parede[1], lw=2.5)
    elif listras:
        papel_listrado(cr, 0, 0, W, piso_y, *parede, 52)
    else:
        chapado(cr, 0, 0, W, piso_y, C(parede[0]))
    rodape(cr, piso_y, rodape_cor, 34)
    piso_tabuas(cr, piso_y, H, piso)
    if tapete:
        elipse(cr, 540, piso_y + 260, 420, 110, tapete[0]); elipse(cr, 540, piso_y + 260, 320, 80, tapete[1], lw=4)


# ============================================================ cenarios
def cozinha_noite(cr):
    est.semente(61)
    comodo(cr, ("#BFE3D0", "#B2DAC5"), 1420, "#B98260", azulejo="#E8F4EE")
    janela_noite(cr, 380, 200, 330, 330, cortina="#E98A7A")
    relogio(cr, 180, 230, 62, h=9, m=0.0)            # 21h
    armario_alto(cr, 760, 120, 300, 300)
    geladeira(cr, 30, 900, 240, 520, bilhete=True)
    pia(cr, 330, 880, 560)
    lampada_teto(cr, 540, 0, 60)


def cozinha_dia(cr):
    est.semente(62)
    comodo(cr, ("#FFE3A6", "#FBD98F"), 1420, "#C38A5E", azulejo="#FFF6DA")
    janela(cr, 380, 220, 330, 300, cortina="#E98A7A", moldura="#F7EEDC")
    relogio(cr, 180, 230, 62, h=5, m=0.0)
    armario_alto(cr, 760, 120, 300, 300)
    geladeira(cr, 30, 900, 240, 520, bilhete=True)
    fogao(cr, 760, 1000, 290)
    pia(cr, 330, 880, 400, louca=False)
    vaso(cr, 650, 880, flor="#F2879B", s=0.8)


def rua_noite_desenho(cr):
    CENAS.CENAS["rua"](cr)
    P.lua(cr, 820, 430, 78, "#1E2450")


def padaria_dentro(cr):
    est.semente(71)
    comodo(cr, ("#FFE3C2", "#FBD6AE"), 1380, "#C99367")
    P.placa(cr, "PADARIA DA CIDA", 540, 90, 56, "#9C5B3E")
    # prateleiras de pao
    for k in range(3):
        y = 330 + k * 200
        ret(cr, 60, y, 560, 24, "#A87050")
        for i in range(6):
            elipse(cr, 110 + i * 88, y - 34, 40, 30, ["#E9B26A", "#D9964A", "#F2C98F"][(i + k) % 3], lw=4)
            traco(cr, [(98 + i * 88, y - 44), (112 + i * 88, y - 28)], 3, "#B07A4F", 0)
    # forno de parede
    ret(cr, 680, 300, 340, 620, "#C9574A", r=20)
    ret(cr, 720, 420, 260, 220, "#3E3238", r=60, lw=5)
    brilho(cr, 850, 530, 140, "#FFB060", 0.6)
    ret(cr, 750, 450, 200, 160, "#F28C38", r=50, lw=4)
    for i in range(3):
        circulo(cr, 760 + i * 60, 720, 16, "#F7C948", 3)
    ret(cr, 700, 800, 300, 26, "#9B6A4D", lw=4)
    # balcao
    ret(cr, -10, 1060, 1100, 60, "#F2E2C8", r=10)
    ret(cr, 20, 1120, 1040, 300, "#9C5B3E", r=6)
    ret(cr, 60, 1140, 420, 240, "#BFE6F7", lw=4)
    for i in range(4):
        elipse(cr, 120 + i * 100, 1300, 38, 26, "#E9B26A", lw=4)


def sala_estar(cr):
    _mod("fundos7", F7)._sala_estar(cr)


def escada_noite_desenho(cr):
    est.semente(81)
    comodo(cr, ("#C9B8E6", "#BDA9DE"), 1500, "#A87050", listras=True)
    # escada diagonal da esquerda-cima para direita-baixo
    n = 9
    for i in range(n):
        x = 60 + i * 95; y = 380 + i * 125
        ret(cr, x, y, 400, 40, "#C38A5E", r=4)
        ret(cr, x, y + 40, 400, 85, "#A87050", lw=4)
    traco(cr, [(110, 260), (900, 1250)], 14, "#7E5540", 0.3)
    for i in range(n):
        traco(cr, [(130 + i * 95, 300 + i * 125), (130 + i * 95, 380 + i * 125)], 6, "#7E5540", 0.3)
    P.quadro = None
    ret(cr, 700, 300, 200, 160, "#9B6A4D", r=4); ret(cr, 716, 316, 168, 128, "#BFE6F7", lw=4)
    forma(cr, [(716, 444), (770, 370), (820, 420), (850, 390), (884, 444)], "#7FB06C", lw=3)


def quarto_dia(cr):
    est.semente(91)
    comodo(cr, ("#CFE8F7", "#C2E0F2"), 1400, "#C38A5E", tapete=("#F2879B", "#F7C948"))
    janela(cr, 600, 250, 330, 330, cortina="#F2879B", moldura="#F7EEDC")
    cama(cr, 80, 1430, 560, cor="#F2879B")
    estante(cr, 760, 820, 260, 580)
    for i, c in enumerate(["#4FA3E3", "#F7C948", "#E2553F"]):
        circulo(cr, 180 + i * 70, 400, 26, c, 4)


REG = {
    "rua": lambda cr: CENAS.CENAS["rua"](cr),
    "escola": lambda cr: CENAS.CENAS["escola"](cr),
    "sala_aula": lambda cr: CENAS.CENAS["sala"](cr),
    "quarto_noite": lambda cr: CENAS.CENAS["quarto_noite"](cr),
    "casa_porta": lambda cr: CENAS.CENAS["casa_caio"](cr),
    "sala_estar": sala_estar,
    "cozinha_noite": cozinha_noite,
    "cozinha_dia": cozinha_dia,
    "padaria": padaria_dentro,
    "escada": escada_noite_desenho,
    "quarto_dia": quarto_dia,
}
POS = {"rua_noite": ("rua", noite), "escada_noite": ("escada", lambda x: noite(x, 0.8, False)), "sala_noite": ("sala_estar", lambda x: noite(x, 0.75, False))}


def gerar(nome):
    if nome in POS:
        base, fn = POS[nome]
        rgb = fn(avivar(_render(REG[base])))
    else:
        rgb = avivar(_render(REG[nome]))
    return _salvar(nome, rgb)


def folha(nomes):
    from PIL import Image
    ims = [Image.open(PASTA / f"{n}.png").convert("RGB").resize((270, 480)) for n in nomes]
    f = Image.new("RGB", (270 * min(6, len(ims)), 480 * math.ceil(len(ims) / 6)), "white")
    for i, im in enumerate(ims):
        f.paste(im, ((i % 6) * 270, (i // 6) * 480))
    out = PASTA.parent / "fundos_folha.jpg"; f.save(out, quality=85); return out


if __name__ == "__main__":
    nomes = [a for a in sys.argv[1:] if not a.startswith("--")] or list(REG) + list(POS)
    for n in nomes:
        print(gerar(n))
    if "--folha" in sys.argv:
        print(folha(nomes))
