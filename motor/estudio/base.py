"""Estudio: base comum a todos os videos novos (estilo versao 7 com contorno 25% mais fino).
Cada video e um modulo em estudio/videos/<id>.py com CENAS (uma por frase) e chama base.rodar(...)."""
import json, math, os, re, subprocess, sys
from contextlib import contextmanager
from pathlib import Path
import cairo
import numpy as np

AQUI = Path(__file__).resolve().parent
FAB = AQUI.parent
PROJ = FAB.parent
sys.path.insert(0, str(AQUI))
import bonecos_e as B  # noqa
from bonecos_e import *  # noqa

W, H, FPS = 1080, 1920, 30
SOCO = .025       # aproximadinha de 2,5% no comeco de cada corte; "soco: nao" no cabecalho do roteiro desliga (camera 100% parada)
ENERGIA = False   # True = camada energia.py (cortes rapidos, camera viva, bonecos sempre mexendo)
B.estilo(lw=3.6, linha=(0.07, 0.05, 0.07))     # versao 7 usava 4.8; pedido: ~25% mais fino
LW_B = 3.6
FUNDOS = AQUI / "fundos"
_SF = {}


def fundo(cr, nome, cx=W / 2, cy=H / 2, z=1.0, alfa=1.0):
    """Pinta o cenario pre-renderizado (PNG 2x) com zoom z centrado em (cx, cy) do cenario."""
    if nome not in _SF:
        arq = FUNDOS / f"{nome}.png"
        if not arq.exists():
            import fundos as F
            F.gerar(nome)
        _SF[nome] = cairo.ImageSurface.create_from_png(str(arq))
    cr.save()
    cr.translate(W / 2, H / 2); cr.scale(z, z); cr.translate(-cx, -cy); cr.scale(0.5, 0.5)
    p = cairo.SurfacePattern(_SF[nome]); p.set_filter(cairo.FILTER_GOOD); p.set_extend(cairo.EXTEND_PAD)
    cr.set_source(p)
    cr.paint_with_alpha(alfa) if alfa < 1 else cr.paint()
    cr.restore()


@contextmanager
def cam(cr, cx=W / 2, cy=H / 2, z=1.0, rot=0.0):
    z = max(1.0, z)
    cx = min(max(cx, W / (2 * z)), W - W / (2 * z)); cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    cr.save(); B.camera(cr, cx, cy, z, rot)
    try:
        yield
    finally:
        cr.restore()


def cab_y(L, y, s, sentado=False):
    return y - B.altura_cabeca(L, s, sentado)


class CtxSeguro(cairo.Context):
    def scale(self, sx, sy):
        e = 1e-3
        sx = sx if abs(sx) > e else (e if sx >= 0 else -e)
        sy = sy if abs(sy) > e else (e if sy >= 0 else -e)
        super().scale(sx, sy)


def novo_cr():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = CtxSeguro(surf)
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    return surf, cr


# ============================================================ video
class Video:
    def __init__(self, vid, cenas, saida_nome, extras_quadro=None):
        self.id = vid
        self.pasta = PROJ / "producao" / vid
        self.cenas = cenas
        self.saida_nome = saida_nome
        self.extras_quadro = extras_quadro
        j = json.loads((self.pasta / "tempos.json").read_text())
        self.total = j["total"]; self.palavras = j["palavras"]; self.frases = j["frases"]
        n = len(self.frases)
        assert len(cenas) == n, f"{len(cenas)} cenas para {n} frases"
        # agrupa cenas continuadas (None = continua a cena anterior)
        self.blocos = []      # (ini, fim, fn, i_frase)
        for i, f in enumerate(self.frases):
            ini = f["corte"]; fim = self.frases[i + 1]["corte"] if i + 1 < n else self.total
            if cenas[i] is None and self.blocos:
                a, _, fn, k = self.blocos[-1]; self.blocos[-1] = (a, fim, fn, k)
            else:
                self.blocos.append((ini, fim, cenas[i], i))

    def quando(self, palavra, depois=0.0, fim=False):
        alvo = re.sub(r"[^\wÀ-ÿ]", "", palavra).lower()
        for w, a, b in self.palavras:
            if a >= depois - 1e-6 and re.sub(r"[^\wÀ-ÿ]", "", w).lower() == alvo:
                return b if fim else a
        raise KeyError(palavra)

    def quadro(self, cr, tg):
        if ENERGIA:
            if getattr(self, "_cam_energia", None) is None:
                import energia
                self._cam_energia = energia.Camera(self)
            self._cam_energia.quadro(cr, tg)
            if self.extras_quadro:
                self.extras_quadro(cr, tg)
            return
        k = max(i for i in range(len(self.blocos)) if self.blocos[i][0] <= tg + 1e-6)
        ini, fim, fn, i = self.blocos[k]
        t, d = tg - ini, max(0.3, fim - ini)
        cr.save(); cr.set_source_rgb(0, 0, 0); cr.paint()
        soco = 1 + SOCO * (1 - B.ease(t / 0.22)) if k > 0 else 1.0
        cr.translate(W / 2, H / 2); cr.scale(soco, soco); cr.translate(-W / 2, -H / 2)
        fn(cr, t, d)
        cr.restore()
        if self.extras_quadro:
            self.extras_quadro(cr, tg)

    # ---------------------------------------------------- render
    def _parte(self, args):
        a, b, destino = args
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(destino)],
                              stdin=subprocess.PIPE)
        surf, cr = novo_cr()
        for f in range(a, b):
            try:
                self.quadro(cr, f / FPS)
            except Exception as e:
                with open(self.pasta / "erros_render.log", "a") as lg:
                    lg.write(f"quadro {f} t={f / FPS:.2f}: {type(e).__name__}: {e}\n")
                cr = CtxSeguro(surf); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            surf.flush()
            ff.stdin.write(bytes(surf.get_data()))
        ff.stdin.close(); ff.wait()
        return str(destino)

    def render_mudo(self, t0=0.0, t1=None, procs=None):
        from multiprocessing import Pool
        procs = procs or max(2, min(8, os.cpu_count() or 4))
        t1 = self.total if t1 is None else min(t1, self.total)
        fa, fb = int(t0 * FPS), int(math.ceil(t1 * FPS))
        passo = math.ceil((fb - fa) / procs)
        tmp = self.pasta / "tmp"; tmp.mkdir(exist_ok=True)
        partes = [(fa + i * passo, min(fb, fa + (i + 1) * passo), tmp / f"parte_{i}.mp4") for i in range(procs)]
        partes = [p for p in partes if p[0] < p[1]]
        import multiprocessing as mp
        global _VIDEO
        _VIDEO = self
        with mp.get_context("fork").Pool(len(partes)) as pool:
            arqs = pool.map(_parte_global, partes)
        lista = tmp / "partes.txt"; lista.write_text("".join(f"file '{a}'\n" for a in arqs))
        mudo = self.pasta / "mudo.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(mudo)], check=True)
        for a in arqs:
            Path(a).unlink()
        return mudo

    def folha(self, nome="folha", quando=0.6, cols=6):
        from PIL import Image
        surf, cr = novo_cr()
        ims = []
        for (ini, fim, fn, i) in self.blocos:
            self.quadro(cr, ini + (fim - ini) * quando); surf.flush()
            ims.append(Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB").resize((216, 384)))
        linhas = math.ceil(len(ims) / cols)
        pags = []
        por = cols * 3
        for p0 in range(0, len(ims), por):
            bloco = ims[p0:p0 + por]
            f = Image.new("RGB", (cols * 216, math.ceil(len(bloco) / cols) * 384), "white")
            for j, im in enumerate(bloco):
                f.paste(im, ((j % cols) * 216, (j // cols) * 384))
            arq = self.pasta / f"{nome}_{p0 // por + 1}.jpg"; f.save(arq, quality=85); pags.append(arq)
        return pags

    def montar(self, mudo, audio_final, destino):
        import legenda
        ass = self.pasta / "legenda.ass"
        legenda.escrever_ass(self.palavras, ass, self.total)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mudo), "-i", str(audio_final), "-filter_complex",
                        f"[0:v]ass={ass.as_posix()}:fontsdir={(FAB / 'fontes').as_posix()}[vv]", "-map", "[vv]", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", "-t", f"{self.total:.3f}", str(destino)], check=True)
        return destino


_VIDEO = None


def _parte_global(args):
    return _VIDEO._parte(args)


def rodar(video, som_fn=None):
    """CLI: --folha | --trecho a b | (completo)."""
    a = sys.argv
    if "--folha" in a:
        print(*video.folha(), sep="\n")
    elif "--trecho" in a:
        i = a.index("--trecho"); t0, t1 = float(a[i + 1]), float(a[i + 2])
        m = video.render_mudo(t0, t1)
        print(m)
    else:
        mudo = video.render_mudo() if "--sem-render" not in a else video.pasta / "mudo.mp4"
        aud = som_fn(video) if som_fn else video.pasta / "narracao.wav"
        dest = PROJ / "videos" / "novos" / video.saida_nome
        dest.parent.mkdir(parents=True, exist_ok=True)
        print("Pronto:", video.montar(mudo, aud, dest))
