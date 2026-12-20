#!/bin/bash
# uso: processar_local.sh ID roteiro.ep AUDIO_URL [lento]   (sem transcrição paga: palavras_local.py)
ID=$1; EP=$2; P=/mnt/project-files/producao/$ID; mkdir -p $P
cd /mnt/project-files/fabrica/estudio/motor
curl -sfo $P/narracao_bruta.mp3 "$3" || { echo "$ID download falhou"; exit 1; }
rm -f $P/tempos.json
python3 palavras_local.py $ID roteiros/$EP || exit 1
if [ "$4" = "lento" ]; then python3 prep_lento.py roteiros/$EP 1.0 2>&1 | tail -n 2; else python3 motor.py prep roteiros/$EP 2>&1 | tail -n 2; fi
( flock -n /tmp/render_a.lock python3 motor.py render roteiros/$EP > /tmp/render_$ID.log 2>&1 || flock /tmp/render_b.lock python3 motor.py render roteiros/$EP > /tmp/render_$ID.log 2>&1 ) &
