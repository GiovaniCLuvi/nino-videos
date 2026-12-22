"""Peças de cena e legenda do formato "Na roça da vó" (teatro de sombras)."""
import math, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, "/mnt/project-files/formatos-novos/codigo")
sys.path.insert(0, "/mnt/project-files/fabrica/estudio")
import sombra as S
from sombra import ease, entre, CHAO_Y

Y = CHAO_Y
CREME = (1, 0.93, 0.78)
AMBAR = (1, 0.72, 0.3)


def comp(pal="lamp", itens=(), push=0.06, foco=(540, 1050), vin=0.55, sobre=(), lua=None, brilho=1.0, tremor=0.04, pan=0.0, zoom=1.0):
    """Cena composta: tela de luz + itens (fn(cr,t,d)) com leve aproximação + vinheta + textos por cima."""
    def f(cr, t, d):
        S.tela(cr, t, pal, brilho=brilho, tremor=tremor)
        if lua:
            S.lua(cr, *lua)
        cr.save()
        z = zoom * (1 + push * ease(t / max(d, 0.1)))
        fx, fy = foco
        cr.translate(fx - pan * ease(t / max(d, 0.1)), fy); cr.scale(z, z); cr.translate(-fx, -fy)
        for it in itens:
            it(cr, t, d)
        cr.restore()
        S.vinheta(cr, vin)
        for o in sobre:
            o(cr, t, d)
    return f


# ---------------------------------------------------- itens
def chao(**kw):
    return lambda cr, t, d: S.chao(cr, **kw)


def fig(tipo, x, esc=1.0, vira=1, pose=None, y=Y, vx=0.0, entra=None, **kw):
    """pose: dict ou fn(t)->dict. vx: px/s andando. entra=(x_ini, t0, t1) desliza até x."""
    def f(cr, t, d):
        p = pose(t) if callable(pose) else pose
        xx = x + vx * t
        if entra:
            x0, t0, t1 = entra
            xx = x0 + (x - x0) * entre(t, t0, t1)
        S.boneco(cr, tipo, xx, y, esc, vira, p, **kw)
    return f


def fantasma(tipo, x, esc=1.0, vira=1, pose=None, y=Y, alfa=0.5, aparece=(0, 0.6), **kw):
    def f(cr, t, d):
        p = pose(t) if callable(pose) else pose
        a = alfa * entre(t, *aparece) * (0.85 + 0.15 * math.sin(t * 7))
        S.boneco_cor(cr, tipo, x, y, alfa=a, esc=esc, vira=vira, pose=p, **kw)
    return f


def el(fn, *a, **k):
    """Elemento estático/animado: el(S.casa, x, y, ...) ; se k tiver 't_' passa o tempo como t=."""
    usa_t = k.pop("_t", False)
    def f(cr, t, d):
        if usa_t:
            fn(cr, *a, t=t, **k)
        else:
            fn(cr, *a, **k)
    return f


def anim(fn):
    """Item livre: fn(cr, t, d)."""
    return fn


# ---------------------------------------------------- textos por cima
def cabecalho(titulo, parte, ate=3.2):
    def f(cr, t, d):
        S.texto(cr, titulo, 540, 150, 40, cor=CREME, esp=12, alfa=0.85)
        if parte and t < ate:
            a = 1 - entre(t, ate - 0.4, ate)
            S.texto(cr, f"PARTE {parte}", 540, 215, 30, cor=AMBAR, esp=8, alfa=a, fonte="Cinzel")
    return f


def placa(s, y=560, tam=84, ini=0.15, cor=CREME, dur=None):
    return S.placa(s, y, tam, ini, cor, dur)


def rodape_continua(n, ini_frac=0.55):
    def f(cr, t, d):
        if t < d * ini_frac:
            return
        a = entre(t, d * ini_frac, d * ini_frac + 0.4)
        S.texto(cr, f"CONTINUA NA PARTE {n}", 540, 1800, 34, cor=AMBAR, esp=6, alfa=a, fonte="Cinzel")
    return f


# ---------------------------------------------------- legenda (serifada, creme, palavra-chave âmbar)
def escrever_ass(palavras, destino, total):
    sys.path.insert(0, "/mnt/project-files/fabrica/estudio")
    import legenda as L
    cab = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Playfair Display,86,&H00C8EEFF,&H00C8EEFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,6,3,2,60,60,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    AMB = "&H004DB8FF&"
    bs = L.blocos(palavras)
    linhas = []
    for k, b in enumerate(bs):
        ini = b[0][1]
        fim = bs[k + 1][0][1] if k + 1 < len(bs) else min(total, b[-1][2] + 0.6)
        fim = min(fim, b[-1][2] + 0.7)
        textos = [re.sub(r"[.,;:]+$", "", w) for w, _, _ in b]
        cand = [i for i, w in enumerate(textos) if len(re.sub(r"\W", "", w)) >= 5]
        dest = max(cand, key=lambda i: len(textos[i])) if cand else -1
        partes = [("{\\c" + AMB + "}" + w + "{\\c&H00C8EEFF&}") if i == dest else w for i, w in enumerate(textos)]
        txt = "{\\fad(60,60)}" + " ".join(partes)
        linhas.append(f"Dialogue: 0,{L.ass_tempo(ini)},{L.ass_tempo(max(fim, ini + 0.12))},L,,0,0,0,,{txt}")
    Path(destino).write_text(cab + "\n".join(linhas) + "\n", encoding="utf-8")


def usar_legenda_sombra(V):
    def montar(mudo, audio_final, destino):
        ass = V.pasta / "legenda.ass"
        escrever_ass(V.palavras, ass, V.total)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mudo), "-i", str(audio_final), "-filter_complex",
                        f"[0:v]ass={ass.as_posix()}:fontsdir=/mnt/project-files/canal-dark/codigo/fontes[vv]", "-map", "[vv]", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", "-t", f"{V.total:.3f}", str(destino)], check=True)
        return destino
    V.montar = montar


# ---------------------------------------------------- cenários prontos
def varanda(cr, t, d, noite=False):
    """Varanda vista de perto: telhadinho, esteio, porta da casa à direita."""
    cr.set_source_rgb(*S.PRETO)
    S.ret(cr, 0, 300, 1080, 70); cr.fill()                      # beiral
    S.ret(cr, 120, 370, 30, Y - 370); S.ret(cr, 980, 370, 30, Y - 370); cr.fill()
    S.ret(cr, 900, 520, 180, Y - 520); cr.fill()                 # parede com porta
    S.ret(cr, 0, Y - 30, 1080, 40); cr.fill()                    # piso


def terreiro(cr, t, d, porteira=0.0, casa=True, arv=True):
    if arv:
        S.arvore(cr, 930, Y, 1.0, 5)
        S.bananeira(cr, 80, Y, 0.9, t)
    if casa:
        S.casa(cr, 560, Y, 0.55, janela_luz=None)
    S.cerca(cr, 0, 360, Y, 140)
    S.porteira(cr, 380, Y, porteira, 0.8)


def quarto(cr, t, d, janela=True):
    S.parede_interna(cr, 200)
    if janela:
        x, y, w, h = 660, 520, 280, 320
        g = __import__("cairo").RadialGradient(x + w / 2, y + h / 2, 20, x + w / 2, y + h / 2, 260)
        g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.95); g.add_color_stop_rgba(1, 0.9, 0.6, 0.3, 0.75)
        cr.set_source(g); S.ret(cr, x, y, w, h); cr.fill()
        S.lua(cr, x + 190, y + 110, 34)
        cr.set_source_rgb(*S.PRETO); S.ret(cr, x + w / 2 - 6, y, 12, h); S.ret(cr, x, y + h / 2 - 6, w, 12); cr.fill()
        cr.set_line_width(16); S.ret(cr, x, y, w, h); cr.stroke()


def cozinha(cr, t, d):
    S.parede_interna(cr, 230)
    S.lampiao(cr, 540, 230, 200, t)
    S.fogao(cr, 700, Y, t)
    S.mesa(cr, 120, Y, 380)


