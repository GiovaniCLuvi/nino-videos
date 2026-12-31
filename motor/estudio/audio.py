"""Narracao: encurta pausas (max ~0.17 s), acelera 1.07x e remapeia os tempos das palavras (Scribe).
Entrada em producao/<ID>/: narracao_bruta.mp3 + palavras.json (Scribe).
Saida: narracao.wav (pronta) + tempos.json (palavras, frases)."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 44100
PAUSA_MAX = 0.17
TEMPO = 1.07


def ler(arq):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def energia_db(x, q=0.01):
    n = int(SR * q)
    e = np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(e / (np.percentile(e, 95) + 1e-9)), q


def preparar(pasta):
    pasta = Path(pasta)
    x = ler(pasta / "narracao_bruta.mp3")
    pal = [w for w in json.loads((pasta / "palavras.json").read_text())["words"] if w.get("type", "word") == "word"]
    db, q = energia_db(x)
    # pausas: entre o fim real da fala de uma palavra (ultimo quadro acima de LIM dB) e o inicio da proxima
    LIM = -24
    cortes = []
    for k in range(len(pal) - 1):
        a0, nx = pal[k]["start"], pal[k + 1]["start"]
        i0, i1 = int(a0 / q) + 2, int(nx / q) - 1
        if i1 - i0 < 3:
            continue
        seg = db[i0:i1]
        alto = np.where(seg > LIM)[0]
        e = (i0 + alto[-1] + 1) * q if len(alto) else a0 + 0.05
        e += 0.03                                   # folga para o finalzinho da palavra
        b = nx - 0.03
        if b - e > PAUSA_MAX:
            cortes.append((e + PAUSA_MAX / 2, b - PAUSA_MAX / 2))
    # pontas
    if pal[0]["start"] > 0.1:
        cortes.insert(0, (0.0, pal[0]["start"] - 0.05))
    # monta audio e mapa de tempo
    partes, mapa_o, mapa_n = [], [0.0], [0.0]
    pos, novo = 0.0, 0.0
    for a, b in cortes:
        if a > pos:
            partes.append(x[int(pos * SR):int(a * SR)]); novo += a - pos
        mapa_o += [a, b]; mapa_n += [novo, novo]
        pos = b
    fim = len(x) / SR
    if pos < fim:
        partes.append(x[int(pos * SR):]); novo += fim - pos
    mapa_o.append(fim); mapa_n.append(novo)
    y = np.concatenate(partes)
    # pequenas rampas nos cortes ja ficam no silencio; grava e acelera
    tmp = pasta / "_curta.wav"; sf.write(tmp, y, SR)
    out = pasta / "narracao.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", f"atempo={TEMPO}", "-ar", str(SR), "-ac", "1", str(out)], check=True)
    tmp.unlink()
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                                 capture_output=True, text=True).stdout)

    def conv(t):
        return float(np.interp(t, mapa_o, mapa_n)) / TEMPO
    palavras = [(w["text"], round(conv(w["start"]), 3), round(conv(w["end"]), 3)) for w in pal]
    # frases: termina em . ! ? … (com ou sem aspas) ou ':' antes de fala entre aspas
    frases, atual = [], []
    for k, (w, a, b) in enumerate(palavras):
        atual.append(k)
        limpo = w.rstrip('"”')
        prox = palavras[k + 1][0] if k + 1 < len(palavras) else ""
        if re.search(r"[.!?…]$", limpo) or (limpo.endswith(":") and prox.startswith(('"', "“"))):
            frases.append(atual); atual = []
    if atual:
        frases.append(atual)
    fr = []
    for idx in frases:
        fr.append(dict(texto=" ".join(palavras[i][0] for i in idx), ini=palavras[idx[0]][1], fim=palavras[idx[-1]][2],
                       p0=idx[0], p1=idx[-1]))
    # inicio de cada frase = um pouco antes da 1a palavra (corte de cena)
    for i, f in enumerate(fr):
        f["corte"] = 0.0 if i == 0 else max(fr[i - 1]["fim"], f["ini"] - 0.08)
    j = dict(total=total, palavras=palavras, frases=fr)
    (pasta / "tempos.json").write_text(json.dumps(j, ensure_ascii=False, indent=0))
    nsil = sum(len(re.findall(r"[aeiouáéíóúâêôãõà]+", w.lower())) for w, _, _ in palavras)
    print(f"bruto {fim:.1f}s -> {total:.1f}s, {len(fr)} frases, {nsil / total:.2f} silabas/s (aprox.)")
    return j


if __name__ == "__main__":
    j = preparar(sys.argv[1])
    for i, f in enumerate(j["frases"]):
        print(f"{i:2d} {f['corte']:6.2f} {f['texto']}")
