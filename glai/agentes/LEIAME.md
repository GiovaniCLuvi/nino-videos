# Agentes da Glai (@glai.ia)

Robôs de verdade, rodando de graça no GitHub Actions (workflow **Agentes da Glai**, `.github/workflows/glai-agentes.yml`).
Só usam a API oficial da Meta. Nunca comentam em perfil de terceiros, nunca mandam DM pra quem não falou com a gente.
Não chamam IA paga: o texto dos posts continua sendo escrito pelo Claude nas sessões do projeto.

O escritório em pixel-art que mostra todos eles: `docs/escritorio-glai.html` (1º andar; a escada leva pro escritório do Nino).

| Agente | Arquivo | Quando | O que faz | Grava |
|---|---|---|---|---|
| Respondedor de comentários | `comentarios.py` | a cada 15 min | Comentário com palavra-chave (PROMPT, WHATS, CLIENTE, PROMPTS, KIT, VIDEO, BALCAO) recebe o link por DM privada (Private Replies: 1 por comentário, até 7 dias) e uma resposta pública. Se a Meta recusar, responde em público "me chama no direct com a palavra" e marca como pendente. Não manda link de página que não abre. | `dados/glai/comentarios.json` |
| Atendente do direct | `dm.py` | a cada 15 min | **Desligado** até a permissão de mensagens sair. Responde quem escreveu no direct com palavra-chave ou pergunta comum (preço, como funciona). O resto fica pro Gio. | `dados/glai/dm.json` |
| Revisor da agenda | `revisor_agenda.py` | 15 min (rápido) e 7h40 (abre os links) | Confere os posts da Glai: JPEG, legenda, hashtags, horário, id repetido, fila acabando e **toda chamada "comenta X" com X configurado**. | `dados/glai/agenda.json` |
| Radar de empresas | `radar.py` | 7h40 | Olha só quem comentou ou chamou no direct, consulta o perfil público pela API oficial (Business Discovery) e marca "negócio", "talvez" ou "pessoa" (conta comercial, site, contato na bio, palavra de ramo). Não manda mensagem pra ninguém. A lista com nomes fica **criptografada** em `dados/glai/radar.enc` e abre em `docs/radar-glai.html` com a senha do cofre (COFRE_CHAVE). | `dados/glai/radar.json` (só contagem) |
| Pesquisador | `pesquisador.py` | 7h40 | Lê feeds RSS (Google Notícias, OpenAI, Google, Tecnoblog, Canaltech, Olhar Digital), dá nota por tema e sugere a pauta do dia, com fonte. Banco de pautas que não envelhecem: `banco-pautas.json`. | `dados/glai/ideias.json` |
| Observador de referências | `observador.py` | 7h40 | "Rola o Instagram" pela API oficial (Business Discovery, sem login, sem curtir nem comentar): lê os últimos 25 posts de cada perfil de IA/tecnologia em `config.json > referencias`, acha os posts **fora da curva** (2x ou mais o engajamento normal daquele perfil) e compara com os normais e com os do @glai.ia: formato, horário, gancho (1ª linha), número, pergunta, "você". Tenta também o topo de hashtags (só funciona se a Meta liberar o recurso de conteúdo público). | `dados/glai/referencias.json` |
| Analista | `analista.py` | 7h40 | Lê as métricas do @glai.ia (já puxadas pelo robô às 7h17) e ranqueia posts por envios/salvamentos por alcance. Só compara grupos com 3+ posts. | `dados/glai/analise.json` |

Todos atualizam `dados/glai/agentes.json` (estado de cada um, lido pelo escritório). O repositório é público:
nenhum arquivo guarda @, nome ou texto de quem comentou, só contagens e ids embaralhados.

## Análise semanal de ganchos (Claude, toda segunda)
O Observador junta os números; quem **olha as capas** é uma tarefa agendada do Claude, toda segunda de manhã.
Ela baixa as capas dos posts fora da curva e as do @glai.ia, compara o que tem nas deles e não tem nas nossas
(primeira imagem do carrossel e primeiro frame do Reel), escreve o relatório em `dados/glai/ganchos/AAAA-MM-DD.md`
e ajusta as capas e ganchos dos posts da semana seguinte na fila, via PR com merge.

## Palavras-chave
Ficam em `config.json` (pode editar). Cada palavra tem o link, o texto da DM e as respostas públicas.
Os links apontam pras páginas em `docs/glai/brinde/` (geradas por `glai/site/gerar.py`).
**Regra:** post novo com "comenta X" só depois de X estar no `config.json`; o revisor avisa se esquecer.

## O que o Gio precisa fazer (uma vez)
1. **Merge do PR.** Liga o workflow, publica as páginas (`/glai/`, `/glai/kit/`, brindes) e as chamadas nos posts de 20 a 26/12.
2. **Primeiro teste.** GitHub > Actions > Agentes da Glai > Run workflow (`tudo`). Depois, com outra conta, comenta `PROMPT` num post do @glai.ia e espera até 15 min.
3. **Se a DM não chegar** (o escritório mostra o Respondedor com "!" e o motivo):
   - No painel do app da Meta (developers.facebook.com > app "Robo Nino"), confira se o login do Facebook pede `instagram_manage_comments`, `pages_read_engagement` e `instagram_manage_messages`.
   - Pra mandar DM pra qualquer pessoa (não só pra quem tem papel no app), a Meta costuma exigir **Acesso Avançado** dessas permissões (Análise do app). Enquanto isso, dá pra testar adicionando a outra conta como testadora do app.
   - Reconectar o Instagram pelo `conectar.html` (mesmos passos de `agenda/GLAI-LEIAME.md`).
4. **Ligar o atendente do direct:** depois do passo 3, trocar `"dm": {"ativo": false}` por `true` no `config.json`.
5. **Checkout do Kit:** criar o produto "Kit IA no Balcão" (R$ 27) na plataforma de pagamento, subir o PDF que está nos arquivos do projeto (`produtos/kit-ia-no-balcao/Kit-IA-no-Balcao.pdf`) e colar o link em `docs/glai/config.json` (`checkout_kit`). O PDF **não** vai pro repositório (ele é público).
6. **Bio do Instagram:** link `https://giovanicluvi.github.io/nino-videos/glai/`.

## Testes (sem rede, sem segredo)
`python glai/agentes/teste_simulado.py` simula a Meta e confere: palavra e sinônimo, sem resposta duplicada,
nada de @ nos arquivos públicos, permissão negada vira pendente, revisor pega CTA sem palavra e foto PNG,
pesquisador separa fonte, tira duplicada e assunto fora do tema.
