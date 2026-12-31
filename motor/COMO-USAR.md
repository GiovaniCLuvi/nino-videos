# Motor de vídeo (um comando por vídeo)

> **Episódio do Nino (desde 31/12/2026):** use o estilo novo aprovado pelo Gio. Leia `COMO-ANIMAR.md` antes de começar; o jeito antigo daqui para baixo vale só para texto, voz e montagem.


Para fazer um vídeo novo, escreva só um roteiro `.ep`. O motor monta as cenas a partir da biblioteca, prepara a voz, mixa o som pela receita aprovada e coloca o vídeo na fila.
**Não leia o código dos vídeos antigos.** Leia este arquivo e o `CATALOGO.md`, e use `roteiros/N52-as-flores-do-meu-pai.ep` como modelo.

## Passo a passo (cerca de 10 chamadas de ferramenta por vídeo)
Container novo: `pip install -q pycairo pillow numpy soundfile scipy; mkdir -p ~/.fonts; cp /mnt/project-files/fabrica/fontes/* ~/.fonts/; fc-cache -f`
```
cd /mnt/project-files/fabrica/estudio/motor
python3 motor.py checar X.ep     # valida nomes de cenário, personagem, peça e som
python3 motor.py folha X.ep      # sem voz ainda: 1 quadro por cena em producao/ID/folha_*.jpg (olhe 1 vez)
python3 motor.py texto X.ep      # imprime o texto da narração
```
- Voz pelo conector ElevenLabs: `creative_generate_speech` (model eleven_v4, generations_count 1, Jonas = `wTABSOIKENuRDeLiHYDF`, confirmado com creative_list_voices em 10/12/2026). Consulte o status até terminar e baixe o mp3 com curl para `producao/ID/narracao_bruta.mp3`. Custa uns 500 créditos por vídeo de 70 s.
- Palavras: `creative_transcribe_audio` (eleven_scribe_v1, grátis) com o mesmo flow_id e `connect_from=[node_id da fala]`. Não precisa subir o arquivo. A resposta do status já traz as palavras; baixe só o `words_download_url` com curl para `producao/ID/words.json`, sem copiar nada à mão.
```
rm -f /mnt/project-files/producao/ID/tempos.json   # se a folha de rascunho criou um
python3 motor.py prep X.ep       # corta as pausas, acelera 1.07x e confere 1 frase = 1 cena
python3 motor.py render X.ep     # uns 5 min. Gera videos/novos/<saida> e <saida>-leve.mp4 (para postar)
python3 motor.py fila X.ep /home/user/nino-videos   # copia para videos/motor/ e adiciona o post em agenda/fila.json
```
Depois: commit + PR no nino-videos, como sempre. Rode render/folha em segundo plano se passar de 2 min.

## Formato do roteiro
Cabeçalho (até `---`): `id`, `saida`, `regra` (Nino: o selo "Regra nº"; não use na Cidade Sem Regra), `voz`, `musica`, `ambiente`, `pecas`, `pers`, `titulo`, `legenda` (uma linha por `legenda:`), `comentario`, `quando`, `redes`, `tiktok_conta`.
- `musica: leve@0 curioso@7 pad_quente@20` = clima começando na frase de índice N (a contagem começa em 0).
- `ambiente: festa_amb@22-28` = som ambiente baixo entre as frases.
- `pers: LAURA = VALENTINA cabelo=#7A4A2A camisa=#F7C948` = personagem novo copiando um existente (ou sem base: `pers: X = pele=#.. tipo=marias ...`). Campos: pele cabelo tipo(curto, cacheado, liso, marias, coque, longo, careca, bone) camisa cor2 estampa calca perna(curta, longa) sapato adulto=sim oculos=sim bigode barba sardas=sim vestido=sim iris.
- `pecas: flores` = carrega motor/pecas/flores.py (peças novas).

Corpo: **uma linha por frase falada**, e logo abaixo uma ou mais linhas `> cena`. Duas ou mais linhas `>` fazem uma montagem; `>@0.55` faz a segunda começar em 55% da frase.

Tipos de cena:
| cena | exemplo |
|---|---|
| close de um personagem | `> so NINO rua expr=riso anim=aponta` |
| dois conversando | `> dois NINO PAI sala_estar a.expr=riso b.cabeca=buque9 fala_b="Nem um pouco!"` |
| grupo (2 a 6) | `> grupo rua LARA LEO NINO expr=riso NINO.anim=ombros` |
| grupo numa mesa | `> mesa sala_jantar MAE NINO PAI toalha=verde` |
| alguém entrando | `> anda PAI sala_noite de=d expr=cansado` |
| só o cenário | `> lugar duas_casas_noite placa="MISTÉRIO"` |
| objeto em destaque | `> objeto flores_mao cor=rosa s=5` |
| tela de texto | `> texto "LINHA 1/LINHA 2" l2="SEGUNDA PARTE" cor=preto` |
| calendário | `> calendario SEG,TER,QUA` |
| pergunta final | `> pergunta "Qual mentira os seus/pais contavam?" sala_estar` |
| crédito da ideia | `> credito "A LAURA" rua_prefeito` |
| próxima regra | `> proxima "A RUA SEM ESPELHO" rua` |
| continua a cena anterior | `> continua` |

Opções de ator (em `dois`, use os prefixos `a.`/`b.`; em grupo/mesa, `NOME.`): `expr= anim= olhar=x,y s= vira=1|-1 segura=peça segura_s=0.45 entra=e|d sai=e|d cabeca=peça costas=sim sentado=sim`.
A legenda fica em y≈1350-1480. Placa embaixo: use `placa_y=1700`, nunca 1400-1550. O selo "Regra nº" fica em y≈250 nos primeiros 2,6 s.
Opções de cena: `zoom=1.8 x=540 noite=0.4|cai fala="txt/linha 2" fala_tam=50 placa="TXT" placa_y=470 placa_cor= placa_tam= ono="PLIM!" ono_y= fx=confete,coracoes item=peça@x,y,escala;peça@...`.
Som: `som=nome[:ganho][@fração][~duração]`, separado por vírgula. Ganho padrão -32, use de -28 (forte) a -38 (fundo). Exemplo: `som=pop:-28@0.2,passos:-34~1.0`.
Peça com texto: `segura=celular:OI` passa o texto como 3º argumento, quando a peça aceita.
Na frase falada, `?` e `!` no meio da linha não quebram a cena: só o fim da linha fecha a frase.

## Variedade: o que fazer quando falta algo
- Cenário novo: desenhe uma vez em `fabrica/estudio/fundos2.py` (ou num arquivo novo) e salve o PNG em `estudio/fundos/<nome>.png` (1080x1920, 2x). Depois ele vale para todos os vídeos.
- Peça nova: escreva uma função `def nome(cr, t=0.0):` em `motor/pecas/<tema>.py`, desenhada na origem, com uns 100 a 200 px. Coloque `pecas: <tema>` no roteiro e rode `python3 catalogo.py`.
- Personagem novo: linha `pers:` no roteiro. Se for voltar em outros vídeos, copie a definição para `motor/pecas/elenco_extra.py` como `NOME = look(...)`.
- Varie o cenário, o parente, o clima e o final de vídeo para vídeo (regra contra a "fábrica" no YouTube).

## Economia
- Produção = escrever o `.ep` e rodar os comandos. Uma conversa só de produção pode rodar no Sonnet.
- Faça vários vídeos por conversa (lotes de 7). Olhe a folha só 1 vez por vídeo, a de rascunho antes da voz, para não pagar voz duas vezes.
