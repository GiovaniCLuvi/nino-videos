"""Guarda no cofre o acesso de uma rede, a partir do código que aparece em conectar.html."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from comum import ler_cofre, gravar_cofre, REDIRECT
import youtube, instagram, tiktok

REDES = {"youtube": youtube, "instagram": instagram, "tiktok": tiktok}

if __name__ == "__main__":
    rede, codigo = sys.argv[1].strip().lower(), sys.argv[2].strip()
    cofre = ler_cofre()
    if rede == "instagram":
        # Pode vir mais de uma conta (Nino, Glai...): cada uma ganha seu lugar no cofre, sem apagar as outras.
        chaves = instagram.guardar_contas(cofre, instagram.trocar_codigo(codigo, REDIRECT))
    else:
        cofre[rede] = REDES[rede].trocar_codigo(codigo, REDIRECT)
        chaves = [rede]
    gravar_cofre(cofre)  # guarda antes de testar: o teste não pode fazer perder o acesso novo
    for ch in chaves:
        if rede == "instagram":
            print(f"Conectado: {ch} -> conta {instagram.conta_rapida(cofre, ch)}")
        else:
            m = REDES[rede].metricas(cofre)  # testa o acesso
            print(f"Conectado: {ch} -> conta {m.get('conta')} ({m.get('seguidores')} seguidores)")
