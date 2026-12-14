"""Põe um episódio da Roça na fila: python3 fila_roca.py R07 2026-12-16 "Título" "legenda..." "comentário" <repo>"""
import json, shutil, sys, pathlib
ID, dia, tit, leg, com, repo = sys.argv[1:7]
repo = pathlib.Path(repo)
cab = {}
for l in (pathlib.Path("/mnt/project-files/formatos-novos/roca") / f"{ID}.roca").read_text().split("\n---")[0].splitlines():
    if ":" in l: k, v = l.split(":", 1); cab[k.strip()] = v.strip()
saida = cab["saida"]
shutil.copy(f"/mnt/project-files/videos/novos/{saida}", repo / "formatos/videos" / saida)
f = json.load(open(repo / "agenda/fila.json"))
pid = "roca-" + ID.lower()
f["posts"] = [p for p in f["posts"] if p["id"] != pid]
f["posts"].append({"id": pid, "quando": f"{dia}T21:00:00-03:00",
                   "video": f"https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/formatos/videos/{saida}",
                   "titulo": tit, "legenda": leg, "comentario": com, "tiktok_conta": "naroca.davo",
                   "zernio_chave": "ZERNIO_API_KEY_FORMATOS", "redes": {"tiktok": {"status": "pendente"}}})
json.dump(f, open(repo / "agenda/fila.json", "w"), ensure_ascii=False, indent=2)
open(repo / "agenda/fila.json", "a").write("\n")
print("Na fila:", pid, dia)
