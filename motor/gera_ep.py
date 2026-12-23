"""Escreve o .ep a partir de cortes por PALAVRA: cada linha = (indice da frase, [(palavra ou "", cena), ...]).
Uso: importar gera(ID, slug, regra, titulo, legenda, comentario, musica, quando, cenas)."""
from pathlib import Path
import unicodedata, re
JAN = Path("/mnt/project-files/producao/janeiro"); ROT = Path(__file__).parent / "roteiros"
def limpo(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
def gera(ID, slug, regra, titulo, leg, com, musica, quando, cenas):
    fr = [l.strip() for l in (JAN / f"{ID}.txt").read_text().splitlines() if l.strip()]
    assert len(fr) == len(cenas), (ID, len(fr), len(cenas))
    o = [f"# Regra {regra} (janeiro/2027). Cenas em motor/pecas/encena2.py; gerado por gera_ep.py", f"id: {ID}", f"saida: {ID}-{slug}.mp4", f"regra: {regra}", "voz: Jonas", "pecas: encena,natal,linha", "energia: firme", f"musica: {musica}", f"titulo: {titulo}"]
    for i, l in enumerate(leg + ["Me conta a regra mais estranha da sua casa. As melhores viram episódio, com o seu nome 🏠", "#aruadonino #historias #animacao #familia #nino"]):
        o += (["legenda:"] if i else []) + [f"legenda: {l}"]
    o += [f"comentario: {com}", f"quando: {quando}T18:00:00-03:00", "redes: instagram tiktok youtube", "---"]
    for f, cs in zip(fr, cenas):
        o.append(f); g = limpo(f); ant = 0
        for w, c in cs:
            if not w: o.append(f"  > {c}"); continue
            p = g.find(limpo(w), ant); assert p > 0, (ID, f, w); ant = p + 1; o.append(f"  >@{p / len(g):.2f} {c}")
    (ROT / f"{ID}-{slug}.ep").write_text("\n".join(o) + "\n"); print(ID, len(fr), "frases")
