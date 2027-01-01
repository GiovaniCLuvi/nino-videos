"""por_na_fila.py N77 nome-do-arquivo repo : desenha a capa, guarda em videos/capas do repo e na pasta capas-nino, e imprime o endereco (campo "capa" da fila)."""
import sys, shutil
ep, nome, repo = sys.argv[1:4]
from capa import faz
import cenas_capa
d = f"{repo}/videos/capas/{nome}.jpg"; __import__("os").makedirs(f"{repo}/videos/capas", exist_ok=True)
faz(cenas_capa.CENAS[ep], d); shutil.copy(d, f"/mnt/project-files/capas-nino/{nome}.jpg")
print(f"https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/videos/capas/{nome}.jpg")
