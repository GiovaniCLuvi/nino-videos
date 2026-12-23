"""Corta frases da narracao ja gravada, sem gastar credito.
  python3 cortar_frases.py ID "primeiras palavras da frase" ["outra frase" ...]
Guarda o original em narracao_bruta.orig.mp3 / words.orig.json e sempre corta a partir dele.
Cada argumento e o texto EXATO da frase (ou trecho) a tirar. Depois: tire as mesmas frases do .ep e rode o prep."""
import json, re, shutil, subprocess, sys
from pathlib import Path
P = Path("/mnt/project-files/producao") / sys.argv[1]
norm = lambda s: re.sub(r"[^\wà-ú]", "", s.lower())
for a, b in (("narracao_bruta.mp3", "narracao_bruta.orig.mp3"), ("words.json", "words.orig.json")):
    if not (P / b).exists(): shutil.copy(P / a, P / b)
w = json.loads((P / "words.orig.json").read_text()); w = w["words"] if isinstance(w, dict) else w
w = [x for x in w if x.get("type", "word") == "word"]
fora = set()
for fr in sys.argv[2:]:
    alvo = [norm(x) for x in fr.split() if norm(x)]
    txt = [norm(x["text"]) for x in w]
    i = next((i for i in range(len(w)) if txt[i:i + len(alvo)] == alvo), None)
    if i is None: sys.exit("nao achei: " + fr)
    fora |= set(range(i, i + len(alvo)))
fim = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "narracao_bruta.orig.mp3")], capture_output=True, text=True).stdout)
# trechos que ficam: do meio da pausa anterior ao meio da pausa seguinte
blocos, novo, base = [], [], 0.0
i = 0
while i < len(w):
    if i in fora: i += 1; continue
    j = i
    while j + 1 < len(w) and j + 1 not in fora: j += 1
    a = 0.0 if i == 0 else max(w[i - 1]["end"] + 0.02, w[i]["start"] - 0.07)
    b = fim if j == len(w) - 1 else min(w[j + 1]["start"] - 0.02, w[j]["end"] + 0.22)
    for x in w[i:j + 1]: novo.append(dict(x, start=round(x["start"] - a + base, 3), end=round(x["end"] - a + base, 3)))
    blocos.append((a, b)); base += b - a; i = j + 1
f = ";".join(f"[0]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.01,afade=t=out:st={b-a-0.02}:d=0.02[a{k}]" for k, (a, b) in enumerate(blocos))
f += ";" + "".join(f"[a{k}]" for k in range(len(blocos))) + f"concat=n={len(blocos)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(P / "narracao_bruta.orig.mp3"), "-filter_complex", f, "-map", "[o]", "-b:a", "192k", str(P / "narracao_bruta.mp3")], check=True)
(P / "words.json").write_text(json.dumps({"words": novo}, ensure_ascii=False))
print(sys.argv[1], f"{fim:.1f}s -> {base:.1f}s", len(w), "->", len(novo), "palavras")
