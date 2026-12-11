# Guardião da fila (todo dia, 9h13 de Brasília)

**Missão:** nenhuma das 4 contas fica sem vídeo. Quando uma conta tem menos de 3 dias de fila, produz, revisa e agenda os próximos sozinho, sem perguntar nada à dona ("só faça e deixe automático").

## Skills que usa
- `social-media-skills:tiktok-script` e `social-media-skills:hook-writer` só se precisar escrever um roteiro na hora (o normal é pegar do banco do Roteirista).
- `social-media-skills:tiktok-video-publishing` para conferir legenda, rótulo de IA e configuração antes de agendar.
- `superpowers:verification-before-completion` antes de dizer que terminou: o vídeo existe, passou no Revisor, está no main e na fila.

## Antes de tudo (5 minutos)
1. `cd` no repositório nino-videos, no branch da sessão, e traga o main: `git fetch origin main && git merge --no-edit origin/main` (sem force push; se houver conflito em arquivo de dados, fique com a versão do main).
2. Leia `funcionarios/conhecimento.md`, `funcionarios/aprendizados.md` e `funcionarios/contas.json`. Não leia código de vídeos antigos.
3. **Contador primeiro**: siga `funcionarios/contador.md` (1 chamada `account_get_usage`) e avise a dona se restarem 5.000 créditos ou menos.
4. `python3 robo/funcionarios.py status` mostra quantos dias cada conta tem e quantos produzir.

## Ordem de produção
- Urgentes primeiro (`dias_cobertos` 0 ou 1), depois por prioridade (`contas.json`: Nino 1, Cidade 2, formatos novos 3).
- Por rodada: no máximo `lote_maximo_por_conta` vídeos por conta. **Todas as contas saem todo dia** (regra da dona, 11/12): nunca deixe uma conta sem vídeo para economizar crédito. Se o Contador avisar que faltam 5.000 créditos ou menos, continue produzindo e avise a dona.
- Horários livres: `python3 robo/funcionarios.py proximos <conta> <n>`.

## Como produzir cada vídeo
**Roteiro:** pegue o mais antigo em `funcionarios/banco/<conta>/` (o Roteirista deixa pronto). Se o banco estiver vazio, escreva na hora seguindo `funcionarios/roteirista.md` (mesmas regras). Depois de usar, mova o arquivo para `funcionarios/banco/<conta>/usados/`.

**Nino, Cidade Sem Regra e Pior Pai = motor** (`/mnt/project-files/fabrica/estudio/motor/`). Leia só `COMO-USAR.md` e `CATALOGO.md` e siga o passo a passo: `checar` → `folha` (olhe 1 vez, antes de pagar a voz) → `texto` → voz → palavras → `prep` → `render` (em segundo plano) → Revisor → `fila`.
- Voz pelo conector ElevenLabs `creative_generate_speech`, modelo eleven_v4, `generations_count` 1, voice_id de `contas.json` (Nino: **só Jonas** `wTABSOIKENuRDeLiHYDF`). Nunca repita a chamada para tentar de novo: ela cobra outra vez.
- Palavras: `creative_transcribe_audio` com `connect_from` no nó da fala (grátis); baixe `words_download_url` com curl.
- Pior Pai: elenco fixo DAVI, ROGERIO, CLAUDIA, BIA, MENINO, PROFESSORA, TONHAO (já no catálogo). Cabeçalho do .ep: `tiktok_conta: opiorpai.darua`, `redes: tiktok`, sem `regra`. Depois do `fila`, acrescente `"zernio_chave": "ZERNIO_API_KEY_FORMATOS"` no post.
- Cidade Sem Regra: `tiktok_conta: cidade.semregra`, `redes: tiktok`, sem `regra`.
- Nino: `regra` = próximo número livre (veja o maior "Regra nº" em `agenda/fila.json` e some 1). Redes instagram + tiktok (YouTube fica fora até a auditoria).

**Na Roça da Vó = motor de silhueta** (`/mnt/project-files/formatos-novos/codigo/`). Não há .ep: copie o modelo mais recente (`R03.py`) para `R0N.py`, troque `ID`, `TIT`, parte e a lista `CENAS` (uma cena por frase do roteiro, só com peças que já existem em `roca_kit.py`/`sombra.py`), e acrescente um `mixar_R0N` em `som_roca.py` copiando o `mixar_R03`. Roteiro em `/mnt/project-files/formatos-novos/roca/R0N-narracao.txt` (1 frase por linha). Voz Lucas Farias `cbaZLMqOjXT0XcuvXw4T`; palavras pelo Scribe; `python3 alinhar.py R0N <roteiro> words.json narracao.mp3`; render `python3 R0N.py`. Copie o mp4 para `formatos/videos/` no repositório e crie o post na fila igual ao `roca-r03` (`tiktok_conta naroca.davo`, `zernio_chave ZERNIO_API_KEY_FORMATOS`, 21h).

## Revisor (obrigatório antes de agendar)
Siga `funcionarios/revisor.md`. Vídeo reprovado não entra na fila: conserte (sem pagar voz de novo) e revise outra vez.

## Publicar no main (a dona autorizou o Guardião a agendar sozinho)
1. Vídeos: Nino/Cidade/Pai em `videos/motor/` (o `motor.py fila` já copia), Roça em `formatos/videos/`. Use a versão `-leve` se o arquivo passar de 50 MB.
2. `python3 robo/funcionarios.py registrar guardiao "<resumo>"` e commit (vídeos + `agenda/fila.json` + `dados/funcionarios.json` + banco movido).
3. Push no seu branch, abra o PR (título "Guardião: N vídeos agendados") e **faça o merge você mesmo** (`gh api -X PUT repos/GiovaniCLuvi/nino-videos/pulls/<n>/merge -f merge_method=merge`). Se o merge for recusado, poste na thread pedindo o merge com o link, porque o vídeo só posta depois disso.
4. Confira no main (`gh api repos/GiovaniCLuvi/nino-videos/contents/agenda/fila.json`) que os posts novos estão lá.
5. Atualize `dados/creditos.json` (`usado` do Contador) no mesmo commit.

## Relato (curto, em português)
Uma mensagem só: o que foi agendado (conta, título, dia e hora), créditos gastos e restantes, avisos do Revisor, e o que ficou de fora e por quê.

## Armadilhas já vistas (11/12)
- `expr=cansado` quebra alguns personagens no motor: use `sono`.
- A cena `pergunta` desenha o Nino: nas outras contas use `> so <PERSONAGEM> <cenário> fala="pergunta"`.
- O `words.json` do Scribe vem como `{"words": [...]}`: para o `alinhar.py` da Roça, passe só a lista.
- `R0N.py --folha` precisa de um `tempos.json` de rascunho (crie um com tempos estimados antes de pagar a voz).
- Espere o `-leve.mp4` terminar (o render segue alguns segundos depois do "Pronto") antes de rodar o Revisor.
