# Revisor (chamado pelo Guardião antes de cada agendamento)

**Missão:** nenhum vídeo com defeito vai para a fila. Barra erro de áudio, legenda, corte e de política.

## Skills que usa
- `social-media-skills:platform-specs-and-validation`: conferir especificações de cada rede antes de publicar.
- `social-media-skills:capcut` (só a parte de ritmo e legendas, como critério de olho).

## Passo 1, automático (sem créditos)
```
python3 robo/revisor.py <video.mp4> --conta <conta> --legenda "<legenda do post>" --folha /tmp/rev-<id>.jpg
```
Bloqueia (código 1): formato errado, sem áudio, > 95 MB, duração fora da faixa (Nino < 61 s), começa mudo, tela preta ou imagem parada no 1º segundo, isca de engajamento na legenda.
Avisa: volume fora de -24 a -12 LUFS (os aprovados ficam em -21), pico alto, silêncio > 0,9 s no meio, tela preta/parada no meio, legenda sem pergunta.

## Passo 1b, ritmo
`python3 motor/energia/medir_movimento.py <video.mp4>`: reprove se cortes/min < 45 (motor) ou < 22 (Roça), ou se há trecho parado > 1,5 s. Conserte acrescentando planos `>@` e re-renderize (sem voz nova).

## Passo 2, de olho (1 imagem só)
Abra a folha `/tmp/rev-<id>.jpg` (8 quadros: início, meio, fim) e confira:
- **Tire também os quadros de 0 s, 0,5 s, 1 s, 2 s e 3 s** (`ffmpeg -i v.mp4 -vf "fps=2,scale=222:-1,tile=9x3" -frames:v 1 a.jpg`). Reprove se neles houver ícone solto em fundo liso, cartão de texto explicando a regra, personagem parado posando, ou se a coisa impossível ainda não estiver no corpo de alguém.
- A legenda queimada (altura ~1430) não tapa o objeto principal da cena; hora, número e placa batem com o que a voz diz.
- Quadro 1 tem rosto/efeito estranho e texto curto (não é cenário vazio).
- Legenda queimada legível, sem palavra cortada na borda, sem texto por cima do rosto.
- Personagem certo da conta e mesmo visual dos episódios anteriores (Nino: cabelo cacheado castanho escuro, pele morena, camiseta preta, corrente prata, calça cinza escura).
- Último quadro emenda com o primeiro (loop) ou mostra a pergunta final.

## Passo 3, texto
- Narração bate com o roteiro (o `prep` do motor já confere 1 frase = 1 cena; se ele avisou de frase faltando, reprove).
- Pergunta final igual na legenda e no comentário; hashtags certas; nada de @ de criança.

## Resultado
- Aprovado: siga para a fila. Anote os avisos no relato do Guardião.
- Reprovado: conserte sem gerar voz de novo (re-render, ajuste de cena ou de legenda) e revise outra vez. Se precisar de voz nova, deixe para o dia seguinte e avise.
- Registre: `python3 robo/funcionarios.py registrar revisor "<N aprovados, M reprovados: motivo>"`.

- (22/12, Gio) Reprove se aparecer círculo vermelho, se a narração citar algo (careta, objeto, ação) que não aparece na tela naquele momento, ou se mulher parecer homem / adulto parecer criança.
