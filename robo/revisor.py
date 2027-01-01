"""Revisor: confere um vídeo antes de ele entrar na fila.

Uso:
  python3 robo/revisor.py VIDEO.mp4 --conta nino [--legenda "texto"] [--folha saida.jpg]

Checa (com ffmpeg, sem rede e sem créditos):
  - formato 1080x1920 vertical, tem áudio, tamanho < 95 MB (GitHub recusa > 100 MB)
  - duração dentro da faixa da conta (funcionarios/contas.json); Nino nunca < 61 s
  - volume integrado entre -24 e -12 LUFS (os vídeos aprovados de ouvido ficam em -21) e pico < -0,5 dBTP
  - no Nino: volume acima de -16 LUFS (meta -14) e saturação média de 27 para cima (meta 28 ou mais)
  - nenhum silêncio > 0,9 s (receita: pausas de no máximo 0,2 s) fora do último segundo
  - nenhuma tela preta > 0,4 s e nenhum congelamento > 3 s
  - primeiro segundo não é tela preta nem parada (lição do 1º post: a queda maior é em 0:01)
  - legenda sem isca de engajamento (política das 3 redes)
Gera uma folha com 8 quadros (--folha) para o Claude olhar legendas, cortes e personagens.
Sai com código 1 se algum item BLOQUEIA; avisos não bloqueiam.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ISCAS = [
    r"segue (pra|para) ganhar", r"quem (me )?segue (vira|ganha)", r"comenta (seu|o seu) nome",
    r"comenta (eu|sim|1|2)\b", r"marca (aquele|um|tr[eê]s|3|2|o seu|a sua) amig", r"compartilha se",
    r"curte se", r"d[aá] like se", r"cada seguidor (vira|vale|=)",
]


def rodar(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def sonda(v):
    r = rodar(["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,width,height",
               "-of", "json", str(v)])
    return json.loads(r.stdout or "{}")


def checar(video, conta="nino", legenda=None, folha=None):
    bloqueia, avisos, info = [], [], {}
    p = sonda(video)
    fmt = p.get("format", {})
    dur = float(fmt.get("duration", 0))
    tam = int(fmt.get("size", 0))
    vids = [s for s in p.get("streams", []) if s.get("codec_type") == "video"]
    auds = [s for s in p.get("streams", []) if s.get("codec_type") == "audio"]
    info.update(duracao_s=round(dur, 1), mb=round(tam / 1e6, 1))
    if not vids or (vids[0].get("width"), vids[0].get("height")) != (1080, 1920):
        bloqueia.append("formato não é 1080x1920 vertical")
    if not auds:
        bloqueia.append("vídeo sem áudio")
    if tam > 95e6:
        bloqueia.append(f"arquivo grande demais ({tam/1e6:.0f} MB); use a versão -leve")
    cfg = json.loads((RAIZ / "funcionarios/contas.json").read_text(encoding="utf-8"))["contas"].get(conta, {})
    lo, hi = cfg.get("duracao_s", [55, 120])
    if dur < lo:
        bloqueia.append(f"curto demais: {dur:.1f} s (mínimo {lo} s)")
    elif dur > hi + 10:
        avisos.append(f"longo: {dur:.1f} s (faixa {lo}-{hi} s)")

    if auds:
        r = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-af",
                   "ebur128=peak=true,silencedetect=n=-45dB:d=0.9", "-f", "null", "-"])
        e = r.stderr
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
        pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
        if m:
            lufs = float(m[-1]); info["lufs"] = lufs
            if lufs < -24 or lufs > -12:
                avisos.append(f"volume {lufs:.1f} LUFS (os aprovados ficam perto de -21)")
        if pk:
            info["pico_db"] = float(pk[-1])
            if float(pk[-1]) > -0.5:
                avisos.append(f"pico {pk[-1]} dB, pode distorcer")
        sil = [(float(a), float(b)) for a, b in re.findall(r"silence_start: (-?[\d.]+)[\s\S]*?silence_end: ([\d.]+)", e)]
        longos = [s for s in sil if s[0] < dur - 1.2 and s[1] - s[0] > 0.9]
        if longos:
            avisos.append("silêncio longo em " + ", ".join(f"{a:.1f}s ({b-a:.1f}s)" for a, b in longos[:4]))
        if sil and sil[0][0] <= 0.05 and sil[0][1] > 0.6:
            bloqueia.append("começa mudo (voz ou som deve entrar no 1º segundo)")

    if conta == "nino" and vids:    # Gio, 01/01/2027, sobre o N61: "meio apagado, com pouca saturação, até a voz parece mais baixa"
        if info.get("lufs", 0) < -16:
            avisos.append(f"volume {info['lufs']:.1f} LUFS, baixo para o TikTok (a meta do Nino é -14)")
        r = rodar(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf",
                   "fps=1,scale=216:384,signalstats,metadata=print:file=-", "-f", "null", "-"])
        sat, luz = ([float(x) for x in re.findall(k + r"=([\d.]+)", r.stdout)] for k in ("SATAVG", "YAVG"))
        if sat and luz:
            info["saturacao"] = round(sum(sat) / len(sat), 1)
            if info["saturacao"] < 27 and sum(sat) / sum(luz) < .20:       # história de noite tem menos cor por ser escura, não por ser apagada
                avisos.append(f"imagem apagada: saturação {info['saturacao']} (a meta do Nino é 28 ou mais)")

    r = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vf",
               "blackdetect=d=0.4:pix_th=0.08,freezedetect=n=0.003:d=3", "-an", "-f", "null", "-"])
    pretos = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)
    for a, b in pretos:
        (bloqueia if float(a) < 0.5 else avisos).append(f"tela preta {float(a):.1f}-{float(b):.1f}s")
    for a in re.findall(r"freeze_start: ([\d.]+)", r.stderr):
        (bloqueia if float(a) < 0.5 else avisos).append(f"imagem parada por 3 s+ a partir de {float(a):.1f}s")

    if legenda:
        baixa = legenda.lower()
        for pad in ISCAS:
            if re.search(pad, baixa):
                bloqueia.append(f"legenda com isca de engajamento: /{pad}/")
        if "?" not in legenda:
            avisos.append("legenda sem pergunta para o público")

    if folha and dur > 0:
        ts = [0.3] + [dur * k / 8 for k in range(1, 7)] + [max(0, dur - 0.5)]
        partes = []
        for i, t in enumerate(ts):
            q = Path(folha).with_suffix(f".q{i}.jpg")
            rodar(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                   "-vf", "scale=270:480", str(q)])
            partes.append(q)
        args = ["ffmpeg", "-y", "-v", "error"]
        for q in partes:
            args += ["-i", str(q)]
        args += ["-filter_complex", "".join(f"[{i}]" for i in range(len(partes))) + f"hstack=inputs={len(partes)}", str(folha)]
        rodar(args)
        for q in partes:
            q.unlink(missing_ok=True)
        info["folha"] = str(folha)

    return {"video": str(video), "conta": conta, "aprovado": not bloqueia, "bloqueia": bloqueia, "avisos": avisos, "info": info}


def main(a):
    if not a or a[0].startswith("-"):
        sys.exit(__doc__)
    op = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    res = checar(a[0], op("--conta", "nino"), op("--legenda"), op("--folha"))
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(0 if res["aprovado"] else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
