"""poe.py ID vivoNN base.ep nome repo [depois_de] : copia o video leve pro repo, poe (ou troca) o item na agenda/fila.json logo depois do item dado e grava as falas."""
import sys, json, shutil, re, subprocess
from pathlib import Path
ID, mod, base, nome, repo = sys.argv[1:6]; dep = sys.argv[6] if len(sys.argv) > 6 else None; MOT = '/mnt/project-files/fabrica/estudio/motor'; sys.path[:0] = [MOT, MOT + '/..', MOT + '/pecas']; repo = Path(repo)
import motor
cab, _ = motor.ler(f'{MOT}/roteiros/{base}'); leve = Path('/mnt/project-files/videos/novos') / (Path(cab['saida']).stem + '-leve.mp4'); dest = repo / 'videos/motor' / (nome + '.mp4'); shutil.copy(leve, dest)
F = json.loads((repo / 'agenda/fila.json').read_text()); P = F['posts']; pid = nome.lower()
post = dict(id=pid, quando=cab['quando'], video=f'https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/videos/motor/{nome}.mp4', titulo=re.sub(r' \(Regra \d+\)$', '', cab['titulo']),
            legenda='\n'.join(cab.get('legenda', [])).replace('\\n', '\n'), comentario=cab.get('comentario', ''), redes={r: {'status': 'pendente'} for r in cab.get('redes', 'instagram tiktok').split()})
cp = subprocess.run([sys.executable, MOT + '/capas/por_na_fila.py', ID.rstrip('V'), nome, str(repo)], capture_output=True, text=True); capa = cp.stdout.strip().split('\n')[-1] if cp.returncode == 0 else ''
if capa.startswith('http'): post['capa'] = capa
else: print('AVISO: sem capa. Ponha a cena em motor/capas/cenas_capa.py e rode de novo.')
k = [i for i, p in enumerate(P) if p['id'] == pid]
if k: P[k[0]] = post; print('trocado', pid)
else: j = [i for i, p in enumerate(P) if p['id'] == dep]; P.insert(j[0] + 1 if j else len(P), post); print('na fila', pid, post['quando'], '|', post['titulo'])
velho = (repo / 'agenda/fila.json').read_text(); recuo = len(velho.split('\n')[1]) - len(velho.split('\n')[1].lstrip())            # mantem o recuo do arquivo, senao o PR troca ele inteiro
(repo / 'agenda/fila.json').write_text(json.dumps(F, ensure_ascii=False, indent=recuo) + ('\n' if velho.endswith('\n') else ''))
subprocess.run([sys.executable, MOT + '/ferramentas/falas.py', ID, mod, nome, str(repo)], check=True); print(dest, round(dest.stat().st_size / 1e6, 1), 'MB')
