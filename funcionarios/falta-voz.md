# Episódios prontos esperando voz (feitos em 31/12/2026)

Gio coloca crédito na ElevenLabs em 01/01. Aí: gerar a voz (conector ElevenLabs, eleven_v4, generations_count 1, nunca repetir), alinhar, renderizar, revisor, fila, PR e merge.

## Pior Pai (voz Will ScDpkFnyxvW1fpg3ryCk), motor .ep em fabrica/estudio/motor/roteiros
| ep | arquivo | data | caracteres |
| P23 | P23-mais-um-dia.ep | 01/01 18h | 998 |
| P24 | P24-a-pasta-do-hospital.ep | 02/01 18h | 982 |
| P25 | P25-a-destroca.ep | 03/01 18h | 1064 |
| P26 | P26-o-cartao-32.ep | 04/01 18h (final da temporada 3) | 962 |
Texto: `python3 motor.py texto roteiros/X.ep`. Depois: apague producao/PNN/tempos.json (é rascunho), `bash processar_local.sh PNN X.ep AUDIO_URL lento` (ou prep_lento 1.0 + render), revisor, `motor.py fila` e zernio_chave ZERNIO_API_KEY_FORMATOS à mão.

## Roça (voz Leo EbiSUflQjzm4g7S895SC), estilo 2, motor em ~/w (motor-roca-episodio.tar.gz)
| ep | história | data 21h |
| ep22 | O galo da meia-noite, parte 1 | 31/12 (já passou: vai pro 1º dia livre) |
| ep23 | O galo da meia-noite, parte 2 | |
| ep24 | O rádio do vô, parte 1 | |
| ep25 | O rádio do vô, parte 2 | |
| ep26 | O rádio do vô, parte 3 (final) | |
Arquivos em roca/: epNN.js (cenas, já conferidas), epNN_frases.txt (texto, | = quebra da legenda), galo.js e radiokit.js (peças novas, vão em ~/w/r/), fake.py (tempos de rascunho).
Voz: texto = frases sem os |. Salve como ~/w/epNN/leo.mp3, `python3 genF.py epNN`, `cd epNN && python3 linha.py` (troca o t.json de rascunho), copie som.py de ep21 (trocar ep21->epNN), `python3 som.py`, `DUR= AUDIO=epNN/epNN.m4a node render.js epNN video 4`, confere.sh, revisor, fila à mão (formatos/videos/RNN-*.mp4, zernio_chave formatos, 21h).
Prévias mudas: /mnt/project-files/estilos-roca/previas-sem-voz/.
