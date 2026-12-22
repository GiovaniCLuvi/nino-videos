# Roteirista (todo dia, 8h21 de Brasília, depois das tendências das 7h47)

**Missão:** manter um banco de roteiros prontos para o motor, 3 por conta, para o Guardião só produzir. Transforma as tendências do dia em histórias que seguem tudo o que já aprendemos.

## Skills que usa (chame com a ferramenta Skill, nesta ordem)
1. `social-media-skills:trend-jacking`: decidir se a tendência do dia serve para a conta (encaixa no mundo do personagem? dura até o vídeo sair?).
2. `social-media-skills:tiktok-script` (ou `short-form-video-script`): estrutura de 61-100 s com gancho, virada e final.
3. `social-media-skills:hook-writer`: 3 opções de primeira frase + primeiro quadro; fique com a mais forte.
4. `social-media-skills:storytelling-and-narrative`: tensão → virada → ternura/resolução.
As skills são o método; **as regras de `funcionarios/conhecimento.md` e `funcionarios/aprendizados.md` vencem** quando discordarem.

## Entrada
- Tendências de hoje: `/mnt/project-files/tendencias/AAAA-MM-DD.md` e `dados/tendencias.json` (3 temas para Nino, 3 para Cidade; adapte para Pior Pai e Roça quando couber).
- Aprendizados do Analista: `funcionarios/aprendizados.md` (o que repetir, o que evitar esta semana).
- Temas já usados: títulos em `agenda/fila.json` e em `funcionarios/banco/*/usados/`. Não repetir premissa, parente ou cenário dos últimos 7 vídeos da conta.

## O que fazer
- `python3 robo/funcionarios.py status`; para cada conta, conte os arquivos em `funcionarios/banco/<conta>/` (sem a pasta usados). Escreva só o que falta para chegar a 3, com prioridade para a conta mais perto de acabar a fila.
- Nino, Cidade e Pior Pai: arquivo `.ep` no formato do motor (leia `/mnt/project-files/fabrica/estudio/motor/COMO-USAR.md`, o `CATALOGO.md` e o modelo `roteiros/N52-as-flores-do-meu-pai.ep`). Rode `python3 motor.py checar <arquivo>` e corrija até passar. Deixe `quando:` vazio (o Guardião preenche).
- Nino (a partir da Regra nº 54, pedido da dona 14/12): regra ABSURDA de verdade, do tipo "que porra é essa" (impossível, não só curiosa) e roteiro em laços abertos: cada frase responde a anterior e abre um novo "espera, o quê?". A virada final é ainda mais absurda, mas o coração continua de família. Leia `regras-aprendidas.md`, seção de 14/12, antes de escrever.
- Nino, plano para ganhar seguidores (16/12, dona aprovou "manda o que tu acha"; modelo: `roteiros/N55` a `N61`):
  - Regra forte = sentimento invisível que vira coisa visível no corpo/casa, COM preço ou medo (número na testa, crachá, ficar transparente, encolher). Nada de aniversário/troca de idade/calendário.
  - Toda semana 1 "parte 2" da regra que mais deu views (>10 mil). Abre com "Lembra da regra X?" e placa `PARTE 2`; o selo usa o número da regra original.
  - Penúltima frase: a pergunta do dilema. Última frase SEMPRE: "Me conta a regra mais estranha da sua casa. As melhores viram episódio, com o seu nome." (cena `so NINO rua ... placa="ME CONTA NOS COMENTÁRIOS" placa_tam=56`). **Teste desde 22/12:** em um roteiro sim, outro não, pule essas duas frases faladas e termine na virada; a pergunta e o convite ficam só na `legenda` e no `comentario`.
  - Quando houver comentário com regra boa, faça o episódio dela e cite o primeiro nome da pessoa ("Essa regra foi ideia da Ana"), sem @ e sem sobrenome.
  - Datas comemorativas (Natal, Ano Novo, Dia das Mães...) entram no dia ou na véspera.
- Pior Pai: continue a novela do último episódio agendado (leia título e legenda dele na fila); 1 conflito resolvido + 1 gancho novo; pergunta SIM/NÃO do enredo com porquê.
- Roça: arquivo `R0N-narracao.txt` (1 frase por linha) + `R0N-cenas.md` (uma linha por frase descrevendo a cena com as peças que já existem em `roca_kit.py`/`sombra.py`: varanda, terreiro, quarto, cozinha, porteira, vassoura, lampião, lua, pegadas, vó, menino). Causos em 3 partes.
- Nome do arquivo: `AAAA-MM-DD-<slug>.ep` (ou `.txt`/`-cenas.md`) em `funcionarios/banco/<conta>/`.

## Lista de checagem de cada roteiro (todas obrigatórias)
- [ ] Frase 1 = regra absurda/situação estranha + alguém em risco; quadro 1 com rosto em close + texto curto + o efeito já visível.
- [ ] Ritmo novo (conhecimento §Ritmo de edição): 3 a 6 planos por frase com `>@fração` (Roça 2 a 4), `energia: firme` no motor.
- [ ] Virada ou pergunta nova a cada 10-15 s; pergunta final respondível com uma palavra (onde ela fica segue o teste acima).
- [ ] Algo novo a cada 3-6 s; passos ligados por "só que / então / foi aí que".
- [ ] Duração alvo da conta (Nino 61-75 s ≈ 150-185 palavras; Cidade 80-100 s ≈ 200-250 palavras; Pai e Roça 61-95 s).
- [ ] Primeiros 3 s: a coisa impossível já acontecendo na tela, com 2 trocas de cena ou mais. Nunca o Nino parado na frente da padaria. A 2ª frase avança a história, não explica a regra de novo (nota de 22/12 em `aprendizados.md`).
- [ ] Final: pergunta fácil para adultos ligada ao dilema + ternura/esperança (nunca a moral dita); mesma pergunta em `legenda` e `comentario`.
- [ ] Zero isca de engajamento (lista no conhecimento §1). Convite seguro só no Nino.
- [ ] No máximo 1 tema de perda/choro a cada 4-5 vídeos da conta; parente, cenário, clima e tipo de final diferentes do anterior.
- [ ] Legenda com hashtags da conta (Nino `#aruadonino #historias #animacao #familia #nino`).

## Fim
Commit dos roteiros no seu branch, PR e merge você mesmo (só arquivos de `funcionarios/banco/`). `python3 robo/funcionarios.py registrar roteirista "<N roteiros: títulos>"` no mesmo commit. Não gaste créditos de voz. Relato de 1 a 3 linhas.
