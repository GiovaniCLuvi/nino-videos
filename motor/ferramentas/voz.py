"""voz.py ID X.base.ep voz.mp3 : poe a voz nova no episodio. Acha as palavras direto na voz crua (escuta), corta as pausas, acelera e mede de novo.
Guarda o tempos.json de rascunho em tempos_antigo.json (se ainda nao houver), pra reloja2.py levar as cenas pro tempo novo."""
import sys, json, os, shutil, subprocess
ID, EP, MP3 = sys.argv[1:4]; MOT = '/mnt/project-files/fabrica/estudio/motor'; P = f'/mnt/project-files/producao/{ID}/'
sys.path[:0] = [MOT + '/ferramentas', MOT, MOT + '/..', MOT + '/pecas']
import motor, escuta
ep = f'{MOT}/roteiros/{EP}'; cab, fr = motor.ler(ep); pal = [w for f in fr for w in f['texto'].split()]
if not os.path.exists(P + 'tempos_antigo.json'): shutil.copy(P + 'tempos.json', P + 'tempos_antigo.json')
shutil.copy(MP3, P + 'narracao_bruta.mp3')
ini, fim, sc = escuta.ouve(P + 'narracao_bruta.mp3', pal)
json.dump({'words': [{'text': p, 'start': round(float(a), 3), 'end': round(float(b), 3), 'type': 'word'} for p, a, b in zip(pal, ini, fim)]}, open(P + 'words.json', 'w'), ensure_ascii=False)
print(ID, len(pal), 'palavras; nota', round(float(sc), 2), '; voz crua ate', round(float(fim[-1]), 2))
subprocess.run([sys.executable, MOT + '/motor.py', 'prep', ep], check=True)
subprocess.run([sys.executable, MOT + '/ferramentas/escuta.py', ID, '-v', '--grava'], check=True)
