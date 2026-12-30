"""Guarda no GitHub o que o robô mudou (agenda e cofre), sem perder nada.

Antes, o passo "Guardar mudanças" fazia git pull --rebase. Quando alguém mexia na
agenda durante a postagem (outra conversa, os funcionários), dava conflito no
fila.json, a agenda não era salva e o ciclo seguinte postava o mesmo vídeo de novo
(vídeos duplicados no YouTube em 26/12 e outros dias).

Agora: pega a agenda mais nova do GitHub e copia por cima dela só o estado das redes
que este ciclo mudou. Os outros arquivos que o robô mudou (cofre etc.) vão como estão.
Um "postado" que já está no GitHub nunca é trocado por outro estado.
"""
import json
import pathlib
import subprocess
import sys
import time

FILA = "agenda/fila.json"
FINAIS = ("postado", "rascunho_no_tiktok")


def sh(*a, check=True):
    return subprocess.run(a, check=check, capture_output=True, text=True)


def juntar_fila(local, remota):
    lp = {x.get("id"): x for x in local.get("posts", [])}
    for x in remota.get("posts", []):
        y = lp.get(x.get("id"))
        if not y:
            continue
        redes = x.setdefault("redes", {})
        for rede, st in y.get("redes", {}).items():
            atual = redes.get(rede, {})
            if st == atual or st.get("status") == "pendente":
                continue
            if atual.get("status") in FINAIS and st.get("status") not in FINAIS:
                continue
            redes[rede] = st
    return remota


def main():
    sh("git", "config", "user.name", "robo-nino")
    sh("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    linhas = sh("git", "status", "--porcelain", "-uall").stdout.splitlines()
    arquivos = [l[3:].strip('"') for l in linhas if l.strip()]
    if not arquivos:
        print("Nada mudou.")
        return 0
    copias = {a: pathlib.Path(a).read_bytes() for a in arquivos if pathlib.Path(a).is_file()}
    for tentativa in range(6):
        sh("git", "fetch", "-q", "origin", "main")
        sh("git", "reset", "-q", "--hard", "origin/main")
        for a, conteudo in copias.items():
            if a == FILA:
                continue
            p = pathlib.Path(a)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(conteudo)
        if FILA in copias:
            local = json.loads(copias[FILA])
            remota = json.loads(pathlib.Path(FILA).read_text())
            pathlib.Path(FILA).write_text(json.dumps(juntar_fila(local, remota), ensure_ascii=False, indent=2) + "\n")
        sh("git", "add", "-A")
        if sh("git", "diff", "--cached", "--quiet", check=False).returncode == 0:
            print("Nada novo para salvar.")
            return 0
        sh("git", "commit", "-q", "-m", "Robô: agenda atualizada")
        if sh("git", "push", "-q", "origin", "HEAD:main", check=False).returncode == 0:
            print(f"Agenda salva (tentativa {tentativa + 1}).")
            return 0
        time.sleep(5 + 5 * tentativa)
    print("::error::Não consegui salvar a agenda no GitHub")
    return 1


if __name__ == "__main__":
    sys.exit(main())
