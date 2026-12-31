"""Versão curta de um vídeo pronto, cortando nas frases (tempos.json).
Uso: python3 cortar_curto.py N07 "0-5,41-64,67-75,93,96-97" saida.mp4
"""
import json, subprocess, sys
ID, faixas, saida = sys.argv[1], sys.argv[2], sys.argv[3]
P = "/mnt/project-files"
t = json.load(open(f"{P}/producao/{ID}/tempos.json"))
fr = t["frases"]
import glob
video = glob.glob(f"{P}/videos/novos/{ID}-*.mp4")[0]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",video]).decode())
segs = []
for f in faixas.split(","):
    a, b = (f.split("-") + [f])[:2] if "-" in f else (f, f)
    a, b = int(a), int(b)
    ini = fr[a]["corte"] if a else 0.0
    fim = fr[b + 1]["corte"] if b + 1 < len(fr) else dur
    segs.append((ini, fim))
import os, tempfile
tmp = tempfile.mkdtemp()
lista = []
for i, (a, b) in enumerate(segs):
    d = b - a
    seg = f"{tmp}/s{i}.mp4"
    subprocess.check_call(["ffmpeg","-nostdin","-y","-v","error","-ss",f"{a:.3f}","-i",video,"-t",f"{d:.3f}",
        "-af",f"afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04",
        "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-threads","2",
        "-c:a","aac","-b:a","192k","-ar","48000",seg])
    lista.append(seg)
open(f"{tmp}/lista.txt","w").write("".join(f"file '{x}'\n" for x in lista))
subprocess.check_call(["ffmpeg","-nostdin","-y","-v","error","-f","concat","-safe","0","-i",f"{tmp}/lista.txt",
    "-c:v","libx264","-preset","medium","-crf","22","-maxrate","2500k","-bufsize","5000k","-pix_fmt","yuv420p","-threads","2",
    "-c:a","aac","-b:a","160k","-movflags","+faststart",saida])
import shutil; shutil.rmtree(tmp)
print(saida, "%.1f s" % sum(b - a for a, b in segs))
