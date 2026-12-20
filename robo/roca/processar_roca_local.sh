#!/bin/bash
# uso: bash processar_roca_local.sh R12 AUDIO_URL  (sem transcrição paga: palavras_local.py acha as frases pelas pausas)
ID=$1; P=/mnt/project-files/producao/$ID; mkdir -p $P; cd /mnt/project-files/formatos-novos/codigo
curl -sfo $P/voz.mp3 "$2" || { echo "$ID download falhou"; exit 1; }
cp $P/voz.mp3 $P/narracao_bruta.mp3
python3 roca_motor.py $ID texto >/dev/null; rm -f $P/tempos.json
python3 /mnt/project-files/fabrica/estudio/motor/palavras_local.py $ID x --texto ../roca/$ID-narracao.txt || exit 1
python3 -c "import json;d=json.load(open('$P/words.json'));json.dump(d['words'],open('$P/words_lista.json','w'))"
python3 alinhar.py $ID ../roca/$ID-narracao.txt $P/words_lista.json $P/voz.mp3 2>&1 | tail -n 1
( flock /tmp/render_b.lock python3 roca_motor.py $ID > /tmp/render_$ID.log 2>&1 & )
