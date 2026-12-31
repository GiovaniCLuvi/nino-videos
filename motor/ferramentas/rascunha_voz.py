#!/usr/bin/env python3
"""rascunha_voz.py roteiro.ep ID : tempos de rascunho PARECIDOS com a voz do Jonas, para animar antes de gastar credito.
Aprende a duracao de cada palavra e de cada pausa nos episodios ja medidos (N61V..N72V) e escreve producao/ID/tempos.json com rascunho=true.
Quando a voz de verdade chegar: narrar, escuta.py ID --grava, e reloja2.py passa os planos para os tempos novos."""
import json, re, sys
from pathlib import Path
import numpy as np
P = Path("/mnt/project-files/producao"); BASE = ("N61V", "N67V", "N68V", "N69V", "N70V", "N71V", "N72V")
VOG = "aeiouáéíóúâêôãõàü"; limpa = lambda w: re.sub(r"[^\wáéíóúâêôãõàüç-]", "", w.lower())


def silabas(w):
    w = limpa(w); w = re.sub(r"(qu|gu)([eiéí])", r"k\2", w); g = re.findall(rf"[{VOG}]+", w); n = 0
    for x in g:
        n += 1
        if len(x) > 1 and not re.fullmatch(r"(ai|ei|oi|ui|au|eu|ou|iu|ão|ãe|õe|éu|ói|ái|éi|ia|io|ua|uá|ue|uê|uo|ie|iã|ões|uai|uei|uão|êu|ié|iê|ió|iô|iu)", x): n += 1
        elif x in ("ia", "io", "ua", "uo") and w.endswith(x) and len(g) == 1: n += 1
    return max(1, n)


def fim(w): return 2 if re.search(r"[.!?:]", w) else 1 if "," in w or ";" in w or "…" in w else 0


def x(w, ult):
    s = silabas(w); c = len(limpa(w)); f = fim(w); return [1, s, c, f == 1, f == 2, ult, (s == 1) and c <= 3, s * (f > 0)]


def aprende():
    X, Y, pz = [], [], {0: [], 1: [], 2: [], 3: []}
    for i in BASE:
        t = json.loads((P / i / "tempos.json").read_text()); pal = t["palavras"]; ult = {f["p1"] for f in t["frases"]}
        for k, (w, a, b) in enumerate(pal):
            ul = k in ult; X.append(x(w, ul)); Y.append(b - a)
            if k + 1 < len(pal): pz[3 if ul else fim(w)].append(pal[k + 1][1] - b)
    co, *_ = np.linalg.lstsq(np.array(X, float), np.array(Y), rcond=None); err = np.abs(np.array(X, float) @ co - np.array(Y)); return co, {k: float(np.mean(v)) if v else 0 for k, v in pz.items()}, float(np.median(err))


def main():
    ep, pid = Path(sys.argv[1]), sys.argv[2]; co, pz, err = aprende(); corpo = ep.read_text().split("---\n", 1)[1]
    falas = [l.strip() for l in corpo.splitlines() if l.strip() and not l.strip().startswith((">", "#"))]; t = .01; pal, fr = [], []
    for f in falas:
        ws = f.split(); p0 = len(pal); ini = t
        for j, w in enumerate(ws):
            ul = j == len(ws) - 1; d = max(.07, float(np.dot(co, np.array(x(w, ul), float)))); pal.append([w, round(t, 2), round(t + d, 2)]); t += d; fimf = t; t += pz[3 if ul else 1 if fim(w) == 1 else 2 if fim(w) == 2 else 0] if not (fim(w) == 2 and not ul) else max(pz[1], .28)
        fr.append(dict(texto=f, ini=round(ini, 2), fim=round(fimf, 2), p0=p0, p1=len(pal) - 1, corte=round(max(0, ini - .06), 2) if fr else 0.0))
    tot = round(fimf + .45, 2); d = P / pid; d.mkdir(parents=True, exist_ok=True); alvo = d / "tempos.json"
    if alvo.exists() and not json.loads(alvo.read_text()).get("rascunho"): sys.exit("ja existe tempos.json de voz de verdade: nao mexo")
    alvo.write_text(json.dumps(dict(total=tot, palavras=pal, frases=fr, rascunho=True), ensure_ascii=False)); sil = sum(silabas(w) for w, *_ in pal)
    print(f"{pid}: {tot} s, {len(pal)} palavras, {sil} silabas, {sil / tot:.2f} por segundo; erro mediano por palavra no treino {err:.3f} s; pausas {({k: round(v, 2) for k, v in pz.items()})}")


if __name__ == "__main__": main()
