# rend.sh modulo roteiro.ep ID : gera, confere e renderiza um episodio; log em /root/w/rend_ID.txt
set -e
cd /mnt/project-files/fabrica/estudio/motor
PYTHONPATH=.:..:pecas python3 -c "import sys,importlib;sys.path[:0]=['/mnt/project-files/fabrica/estudio/motor','/mnt/project-files/fabrica/estudio/motor/pecas'];import motor,motor_ref;importlib.import_module('$1').gera()"
: > /mnt/project-files/producao/$3/erros_render.log
python3 motor.py checar roteiros/$2 | tail -8
time python3 motor.py render roteiros/$2 | tail -12
echo "== erros"; sort /mnt/project-files/producao/$3/erros_render.log | uniq -c | sort -rn | head
