# mudo.py ID : cria a narracao.wav calada (so quando ainda nao ha voz) com a duracao de tempos.json
import json,sys,wave
from pathlib import Path
P=Path("/mnt/project-files/producao")/sys.argv[1]; t=json.loads((P/"tempos.json").read_text())
if (P/"narracao_bruta.mp3").exists(): raise SystemExit("ja existe voz de verdade: nao mexo")
w=wave.open(str(P/"narracao.wav"),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(b"\0\0"*int(44100*t["total"])); w.close(); print("narracao calada:",t["total"],"s")
