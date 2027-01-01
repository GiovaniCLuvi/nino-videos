# Capa do Reel do Nino (todo episodio tem)
1. Em `cenas_capa.py`, uma linha por episodio: `"N77": capa("N77", regra, segundo_do_video, "LINHA DE CIMA", "PALAVRA FORTE", tamanho, cx=, cy=, z=)`.
   - o segundo e um momento do video que mostra a regra absurda sozinho, com rosto grande; (cx, cy) = ponto do quadro que vai pro meio da capa; z = zoom.
   - palavra forte curta (1 a 2 palavras). `sobe=46` se ela tiver acento no alto. `cor=` so quando a cor conta a historia (PEDRA cinza, BEGE bege).
2. `python3 capa.py N77 /tmp/c.jpg` e olhar. Cabeca e titulo entre y=250 e y=1670: o perfil corta em 3:4.
3. `ferramentas/poe.py` ja desenha, guarda em videos/capas do repo e poe o campo `capa` na fila. So vale pro Instagram; se a capa falhar o robo posta sem ela.
Container novo: pip install pycairo pillow numpy soundfile scipy e as fontes (ver COMO-USAR.md).
