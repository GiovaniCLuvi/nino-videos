# gera.sh vivoNN : escreve o roteiro NxxV3-....ep a partir das cenas (rodar antes de previa e de render)
cd /tmp; PYTHONPATH=/mnt/project-files/fabrica/estudio/motor:/mnt/project-files/fabrica/estudio:/mnt/project-files/fabrica/estudio/motor/pecas python3 -c "
import motor,motor_ref,importlib;importlib.import_module('$1').gera()" 2>&1 | tail -3
