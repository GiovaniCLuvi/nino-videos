# Contador de créditos (no começo de cada rodada do Guardião e toda segunda com o Analista)

**Missão:** a voz nunca acaba no meio de um lote e o crédito dura até a renovação (dia 9 de cada mês).

## Passo a passo
1. Conector ElevenLabs: `account_get_usage` (1 chamada). Anote o `character_count` usado e o limite.
2. Atualize `dados/creditos.json`: `usado`, `limite`, `lido_em` (hora de Brasília). Se tiver os gastos dos últimos vídeos, ajuste `por_video` para a média real (Nino ~520-1.000; formatos novos ~1.000-1.500).
3. `python3 robo/funcionarios.py status` calcula `videos_que_cabem`, `orcamento_por_dia` e o `nivel`.
4. Regras para o Guardião:
   - `ok`: produzir o que a fila pede.
   - `atencao` (não dá 1 vídeo por dia para todas as contas até renovar): Nino todo dia; Cidade e formatos novos dia sim, dia não, priorizando a conta com mais seguidores por mil views (`dados/metricas.json` → `contas`).
   - `critico` (menos de 6 vídeos ou menos de 10% do limite): só Nino, e avise a dona na mesma hora com o número de créditos, a data de renovação e as opções (esperar, comprar créditos extras na ElevenLabs, ou pausar uma conta). Não compre nada.
5. `python3 robo/funcionarios.py registrar contador "<restante> créditos, cabem N vídeos, renova DD/MM" [--alerta "..."]`.

O Escritório virtual mostra o nível (o Produtor levanta a placa "a voz está no fim" quando está crítico).
