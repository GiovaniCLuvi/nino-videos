"""Igual a 'motor.py prep', mas sem acelerar a voz (TEMPO 1.0). Use quando o vídeo ficaria com menos de 61 s."""
import sys, runpy
sys.path.insert(0, "/mnt/project-files/fabrica/estudio")
import audio
audio.TEMPO = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
sys.argv = ["motor.py", "prep", sys.argv[1]]
runpy.run_path("motor.py", run_name="__main__")
