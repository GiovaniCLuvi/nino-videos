# Os 5 funcionários da produção

| Funcionário | Quando roda | O que faz | Manual |
|---|---|---|---|
| Roteirista | todo dia 8h21 | Tendências das 7h47 viram roteiros prontos (banco de 3 por conta) | `roteirista.md` |
| Guardião da fila | todo dia 9h13 | Conta com menos de 3 dias de fila: produz, revisa e agenda sozinho | `guardiao.md` |
| Revisor | dentro do Guardião | Barra vídeo com erro de áudio, legenda, corte ou política | `revisor.md` + `robo/revisor.py` |
| Contador de créditos | dentro do Guardião e do Analista | Mede a ElevenLabs e avisa a dona quando restarem 5.000 créditos ou menos (todas as contas saem todo dia) | `contador.md` |
| Analista | segunda 10h37 | Lê as métricas, diz o que funcionou e muda as regras do Roteirista | `analista.md` |

Horários de Brasília. As três rodadas são tarefas agendadas do Claude (na thread "Criar os 5 funcionários da produção").

- Conhecimento comum (leitura obrigatória): `conhecimento.md`. Aprendizados semanais: `aprendizados.md`.
- Configuração das contas (voz, horário, duração, prioridade): `contas.json`.
- Banco de roteiros: `banco/<conta>/` (usados em `banco/<conta>/usados/`).
- Estado para o Escritório virtual e o painel: `dados/funcionarios.json`, gerado por `python3 robo/funcionarios.py`.
- A Pesquisa (7h47) continua na tarefa de tendências que já existia.

## Git (vale para todos)
- Trabalhe no branch da sessão. No começo: `git fetch origin main && git merge --no-edit origin/main`. Nunca force push.
- No fim: push, PR e merge você mesmo (a dona autorizou em 11/12/2026) com `gh api -X PUT repos/GiovaniCLuvi/nino-videos/pulls/<n>/merge -f merge_method=merge` (merge comum, não squash, para o branch continuar em dia com o main).
- O robô de métricas também grava no main todo dia: em conflito de `dados/*.json`, fique com a versão do main e rode `python3 robo/funcionarios.py gravar` de novo.
