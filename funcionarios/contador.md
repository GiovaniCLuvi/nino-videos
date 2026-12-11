# Contador de créditos (no começo de cada rodada do Guardião e toda segunda com o Analista)

**Missão:** a voz nunca acaba no meio de um lote e o crédito dura até a renovação (dia 9 de cada mês).

## Passo a passo
1. Conector ElevenLabs: `account_get_usage` (1 chamada). Anote o `character_count` usado e o limite.
2. Atualize `dados/creditos.json`: `usado`, `limite`, `lido_em` (hora de Brasília). Se tiver os gastos dos últimos vídeos, ajuste `por_video` para a média real (Nino ~520-1.000; formatos novos ~1.000-1.500).
3. `python3 robo/funcionarios.py status` calcula `videos_que_cabem`, `orcamento_por_dia` e o `nivel`.
4. Regra da dona (11/12/2026): **todas as contas saem todo dia, sempre**. O Contador nunca corta nem alterna contas por causa de crédito.
   - Quando restarem **5.000 créditos ou menos**, avise a dona na thread na mesma hora (créditos restantes, quantos vídeos ainda cabem, data de renovação e o link da assinatura da ElevenLabs que o `account_get_usage` devolve). Ela resolve (plano maior ou créditos extras). Avise uma vez por queda de faixa (5.000, depois 2.500, depois 1.000), não todo dia.
   - Não compre nada e não troque de voz.
5. `python3 robo/funcionarios.py registrar contador "<restante> créditos, cabem N vídeos, renova DD/MM" [--alerta "..."]`.

O Escritório virtual mostra o nível (o Produtor levanta a placa "a voz está no fim" quando está crítico).
