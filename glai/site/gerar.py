"""Gera as páginas públicas da Glai em docs/glai/ (link da bio, brindes e página de venda).
Uso: python glai/site/gerar.py
O link do checkout NÃO fica aqui: fica em docs/glai/config.json (o Gio cola lá quando criar o produto
na plataforma de pagamento). Enquanto estiver vazio, os botões de compra abrem o direct do @glai.ia.
"""
import json, pathlib
from base import pagina, prompt

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs" / "glai"
DM = "https://ig.me/m/glai.ia"

CHECKOUT_JS = """<script>
fetch('%sconfig.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(function(c){
 document.querySelectorAll('[data-checkout]').forEach(function(a){var u=c[a.dataset.checkout];if(u){a.href=u;a.removeAttribute('data-sem')}});
 document.querySelectorAll('[data-preco]').forEach(function(e){var v=c[e.dataset.preco];if(v)e.textContent=v});
}).catch(function(){});
</script>"""


def oferta_kit(raiz="../"):
    return f"""<div class="cx" style="margin-top:48px">
<div class="kick" style="margin-top:0">Quer o kit completo?</div>
<h3 style="margin-top:8px">Kit IA no Balcão</h3>
<p>60 prompts prontos pra atendimento, Instagram, vendas e gestão, 25 mensagens de WhatsApp pra copiar e um plano de 7 dias. PDF na hora, pra ler no celular.</p>
<a class="bt" href="{raiz}kit/">Ver o kit</a>
</div>"""


def oferta_videos(raiz="../"):
    return f"""<div class="cx" style="margin-top:48px">
<div class="kick" style="margin-top:0">Quer fazer isso toda semana?</div>
<h3 style="margin-top:8px">Fábrica de Vídeos com Claude</h3>
<p>O método completo: 13 prompts prontos, 10 roteiros de 20 segundos, o modelo que faz 7 vídeos numa tarde e o MP4 sem gravar a tela. PDF na hora.</p>
<a class="bt" href="{raiz}videos/">Ver o guia</a>
</div>"""


# ---------------------------------------------------------------- brinde: prompt do vídeo
PROMPT_VIDEO = """Crie uma animação em HTML, CSS e JavaScript puro (um arquivo só, sem bibliotecas externas) para virar um vídeo vertical de Instagram/TikTok.

TEMA DO VÍDEO: [descreva a ideia em 1 ou 2 frases. Ex.: "uma mensagem de cliente chegando às 23h47 numa barbearia fechada e sendo respondida na hora"]

FORMATO
- Tela 9:16 (desenhe num canvas de 1080x1920 que se ajusta à janela sem distorcer).
- Duração total: [15] segundos, em loop.
- A animação inteira deve ser uma função do tempo t (de 0 a 15 s): o mesmo t sempre desenha o mesmo quadro. Use requestAnimationFrame só pra avançar o t.

ROTEIRO (cenas)
- 0 a 2 s: gancho. Uma frase curta e grande que prende: [frase do gancho].
- 2 a 11 s: o desenvolvimento em 3 ou 4 cenas curtas: [o que acontece em cada cena].
- 11 a 15 s: final com a mensagem principal e o @[seu perfil] pequeno embaixo.

ESTILO
- Paleta: fundo [cor], destaque [cor], texto [cor]. No máximo 4 cores.
- Texto grande (no mínimo 64 px no canvas de 1080), no máximo 8 palavras por tela, sempre dentro da área segura (deixe 200 px livres em cima e 380 px embaixo, onde o Instagram põe botões e legenda).
- Movimento com easing (nada de movimento linear), entradas com leve deslize e escala, uma ação por vez.
- Fonte: sans-serif do sistema, peso forte nos títulos.

CONTROLES
- Botões "Reiniciar" e "Modo gravação". O modo gravação esconde os botões, coloca em tela cheia e começa do zero depois de 3 segundos, pra eu gravar a tela.

Antes do código, me mostre o roteiro cena por cena com o tempo de cada uma. Depois entregue o arquivo completo."""

PROMPT_VIDEO_AJUSTE = """Ficou bom. Agora:
1. Deixe o gancho dos primeiros 2 segundos mais forte (mais contraste e movimento).
2. Aumente o texto em 20%.
3. Troque a cena [número] por: [o que você quer].
Mantenha todo o resto igual e me entregue o arquivo completo de novo."""

PROMPT_VIDEO_MP4 = """(Para quem usa o Claude Code no computador)
Pegue o arquivo animacao.html desta pasta e gere um MP4 1080x1920, 30 fps, com a duração da animação, sem gravar a tela: avance o tempo quadro a quadro (t = quadro / 30), capture cada quadro do canvas e monte o vídeo com ffmpeg em H.264, yuv420p. Me diga o caminho do arquivo no final."""


def brinde_video():
    corpo = f"""
<div class="kick">Brinde · comentou PROMPT</div>
<h1>O prompt do vídeo animado <em>feito com Claude</em></h1>
<p class="sub">Sem After Effects, sem câmera, sem saber programar. Tu descreve a ideia, o Claude escreve a animação, tu grava a tela.</p>

<h2>Passo 1 · Abre o Claude</h2>
<p>Entra em <a href="https://claude.ai">claude.ai</a> (ou no app) com a conta grátis. Funciona também no ChatGPT e no Gemini, mas o Claude mostra a animação rodando do lado da conversa, o que facilita muito.</p>

<h2>Passo 2 · Cola este prompt</h2>
<p>Troca o que está entre [colchetes] pela tua ideia.</p>
{prompt(PROMPT_VIDEO)}

<h2>Passo 3 · Ajusta</h2>
<p>Quase nunca sai perfeito de primeira. Pede ajuste na mesma conversa:</p>
{prompt(PROMPT_VIDEO_AJUSTE)}

<h2>Passo 4 · Vira vídeo</h2>
<ul class="lista">
<li><b>No celular:</b> abre a animação em tela cheia, liga a gravação de tela do aparelho e toca no "Modo gravação". Depois corta o começo e o fim na galeria.</li>
<li><b>No computador:</b> mesma coisa com o gravador de tela (Windows: tecla Windows + Alt + R; Mac: Cmd + Shift + 5).</li>
<li><b>Sem gravar a tela (avançado):</b> com o Claude Code instalado, este prompt gera o MP4 direto:</li>
</ul>
{prompt(PROMPT_VIDEO_MP4)}

<div class="cx"><b>Dica que muda tudo:</b> o vídeo que prende é o que diz em 2 segundos por que a pessoa deve continuar assistindo. Gasta mais tempo na frase do gancho do que em qualquer outra parte.</div>
<p class="nota">O Reel "23h47" do @glai.ia (uma simulação de atendimento) foi feito assim: animação escrita pelo Claude e transformada em vídeo.</p>
{oferta_videos()}
"""
    return pagina("O prompt do vídeo animado feito com Claude · Glai", "Passo a passo e prompt pra criar vídeo animado com o Claude, sem saber programar.", corpo)


# ---------------------------------------------------------------- brinde: checklist WhatsApp
def brinde_whats():
    itens = [
        ("Perfil comercial completo", "Configurações › Ferramentas comerciais › Perfil comercial. Endereço, horário, uma linha do que tu faz, e-mail e Instagram. É o que o cliente vê antes de te chamar.", None),
        ("Mensagem de saudação", "Ferramentas comerciais › Mensagem de saudação › liga. Ela sai quando alguém te chama pela primeira vez (ou depois de 14 dias sem conversa).",
         "Oi! Aqui é da [negócio] 👋 Me conta o que tu precisa que eu já te ajudo."),
        ("Mensagem de ausência", "Ferramentas comerciais › Mensagem de ausência › Programar › Fora do horário comercial.",
         "Oi! Agora estamos fechados, mas amanhã a partir das [hora] eu te respondo. Se quiser, já deixa aqui o que precisa (ou agenda direto: [link])."),
        ("Respostas rápidas", "Ferramentas comerciais › Respostas rápidas. Cria um atalho pra cada pergunta que chega todo dia. Na conversa, digita / e escolhe.",
         "/preco  O [serviço] sai [preço] e inclui [o que inclui]. Quer que eu veja um horário pra ti essa semana?\n/horario  Atendemos de [dias], das [hora] às [hora].\n/endereco  Estamos na [rua, número, bairro]. [link do mapa]\n/pix  Nosso Pix é [chave] ([nome do titular])."),
        ("Etiquetas", "Segura uma conversa › ícone de etiqueta. Cria: Novo cliente · Orçamento enviado · Agendado · Pago · Sumiu. Toda segunda, abre \"Sumiu\" e manda uma mensagem de retorno.", None),
    ]
    blocos = ""
    for i, (t, como, txt) in enumerate(itens, 1):
        blocos += f'<h2>{i}. {t}</h2><p>{como}</p>' + (prompt(txt) if txt else "")
    corpo = f"""
<div class="kick">Brinde · comentou WHATS</div>
<h1>As 5 configurações do <em>WhatsApp Business</em></h1>
<p class="sub">Dá pra arrumar o atendimento do teu negócio hoje, de graça, em uns 10 minutos. Com os textos prontos pra copiar.</p>
<p class="nota">Ainda usa o WhatsApp comum pro negócio? Baixa o WhatsApp Business (grátis) e entra com o mesmo número: as conversas vêm junto. Os nomes dos menus podem mudar um pouco conforme a versão do app.</p>
{blocos}
<h2>Prompt bônus</h2>
<p>Pra gerar as respostas rápidas do teu negócio com IA (Claude, ChatGPT ou Gemini):</p>
{prompt("Liste as 10 perguntas que clientes de um(a) [tipo de negócio] mais mandam no WhatsApp. Para cada uma, escreva uma resposta rápida pronta (até 3 linhas), informal, usando estas informações do meu negócio: [horário, endereço, serviços e preços, formas de pagamento].")}
{oferta_kit()}
"""
    return pagina("Checklist: 5 configurações do WhatsApp Business · Glai", "As 5 configurações do WhatsApp Business com textos prontos pra copiar.", corpo)


# ---------------------------------------------------------------- brinde: cliente sumido
def brinde_cliente():
    msgs = [
        ("Lembrete leve", "Oi, [nome]! Faz um tempinho que tu não aparece por aqui. Tá tudo bem? Tenho horário essa semana se quiser."),
        ("Novidade", "[Nome], chegou [novidade] aqui e lembrei de ti. Quer dar uma olhada?"),
        ("Convite com horário", "Oi, [nome]! Abri uns horários extras [dia]. Quer que eu reserve um pra ti? Tenho [hora] ou [hora]."),
        ("A última, sem insistir", "Oi, [nome], prometo que é a última mensagem 😅 Só queria saber se posso te ajudar em algo. Se não for o momento, tudo certo!"),
        ("Aniversário (se tu sabe a data)", "Feliz aniversário, [nome]! 🎉 Teu presente: [presente] até [data]. É só me avisar quando quiser usar."),
        ("Depois de uma reclamação", "Oi, [nome]. Fiquei pensando no que aconteceu da última vez e queria fazer diferente. Se tu topar voltar, o próximo [serviço] é por minha conta pra eu te mostrar."),
    ]
    blocos = "".join(f"<h3>{i}. {t}</h3>{prompt(m)}" for i, (t, m) in enumerate(msgs, 1))
    corpo = f"""
<div class="kick">Brinde · comentou CLIENTE</div>
<h1>Cliente sumiu? <em>Mensagens prontas</em> pra trazer de volta</h1>
<p class="sub">Cliente que some não é cliente perdido. Manda uma por semana, nessa ordem, e para quando ele responder.</p>
{blocos}
<h2>Como usar sem virar chato</h2>
<ul class="lista">
<li>Uma mensagem por semana, no máximo. Na quarta sem resposta, para.</li>
<li>Sempre com o nome da pessoa. Nunca lista de transmissão com "Olá cliente".</li>
<li>Manda entre 10h e 19h, nunca de madrugada.</li>
<li>Usa a etiqueta "Sumiu" do WhatsApp Business pra saber quem já recebeu.</li>
</ul>
<h2>Prompt bônus</h2>
{prompt("Escreva 4 mensagens de WhatsApp para clientes de um(a) [tipo de negócio] que não aparecem há mais de [X] dias: um lembrete leve, uma com novidade, um convite com dois horários e uma final sem insistência. Nenhuma pode parecer cobrança. Tom informal, até 3 linhas cada.")}
{oferta_kit()}
"""
    return pagina("Mensagens pra cliente sumido · Glai", "Mensagens prontas de WhatsApp pra trazer cliente sumido de volta, sem parecer cobrança.", corpo)


# ---------------------------------------------------------------- brinde: 10 prompts
DEZ = [
    ("Responder \"quanto custa?\"", "Aja como atendente do meu negócio, um(a) [tipo de negócio]. Um cliente mandou só \"quanto custa [serviço]?\". O preço é [preço] e inclui [o que inclui]. Escreva 3 respostas curtas que informem o preço e terminem com uma pergunta que leve ao agendamento."),
    ("Mensagem de ausência", "Escreva 5 opções de mensagem de ausência para o WhatsApp do meu negócio, enviada fora do horário. Não use \"no momento não podemos atender\". Diga que voltamos [dia/hora] e peça pra pessoa já deixar o que precisa. Até 3 linhas."),
    ("Uma semana de posts", "Monte um calendário de 7 dias de posts para o Instagram de um(a) [tipo de negócio]. Para cada dia: tema, formato (carrossel, Reel ou foto), a primeira frase e a legenda. Misture bastidor, dica, prova e oferta."),
    ("Legenda em 1 minuto", "Escreva 3 legendas para esta foto do meu negócio: [descreva a foto]. Primeira linha que prende, 2 a 4 linhas de texto e um pedido de ação no final. No máximo 5 hashtags."),
    ("Cliente bravo", "Um cliente mandou esta mensagem irritado: \"[cole]\". Primeiro me diga em 2 linhas o que ele realmente quer. Depois escreva 2 respostas calmas, sem ser submisso e sem prometer o que eu não posso cumprir."),
    ("Avaliação negativa no Google", "Recebi esta avaliação negativa: \"[cole]\". Escreva uma resposta pública educada que reconheça o problema, explique sem brigar e convide a pessoa a falar comigo no privado. Até 5 linhas."),
    ("Pedido de avaliação", "Escreva 3 mensagens curtas pra pedir avaliação no Google depois do atendimento, com o link [link]. Natural, agradecendo, explicando em meia linha por que isso ajuda um negócio pequeno."),
    ("Foto vira planilha", "Vou mandar uma foto de [nota, cardápio, lista de preços]. Transforme em uma tabela organizada que eu possa copiar pra uma planilha."),
    ("Calcular preço", "Me ajude a calcular o preço de [serviço]. Custos: material [valor], tempo [minutos], aluguel [valor/mês], outros fixos [valor/mês], e atendo [quantidade] por mês. Mostre a conta passo a passo e sugira um preço com margem de [X]%."),
    ("O assistente do teu negócio", "A partir de agora você é meu assistente de atendimento. Meu negócio: [nome, o que faz, horário, serviços e preços, pagamento, jeito de falar]. Toda vez que eu colar uma mensagem de cliente, responda com: (1) o que ele quer, em uma linha; (2) uma resposta pronta no meu tom; (3) se faltar informação, me pergunte antes de inventar. Nunca invente preço ou horário."),
]


def brinde_prompts():
    blocos = "".join(f"<h3>{i}. {t}</h3>{prompt(p)}" for i, (t, p) in enumerate(DEZ, 1))
    corpo = f"""
<div class="kick">Brinde · comentou PROMPTS</div>
<h1>10 prompts pro <em>dono de negócio</em></h1>
<p class="sub">Copia, troca o que está entre [colchetes] e cola no Claude, ChatGPT ou Gemini. Funciona nos três.</p>
<div class="cx"><b>Regra de ouro:</b> a IA às vezes inventa coisas com toda a confiança. Nunca mande pro cliente preço, prazo ou dado que a IA escreveu sem conferir.</div>
{blocos}
{oferta_kit()}
"""
    return pagina("10 prompts pro dono de negócio · Glai", "10 prompts prontos de IA pra atendimento, Instagram e gestão do teu negócio.", corpo)


# ---------------------------------------------------------------- página de venda do kit
def kit():
    amostra = "".join(f"<h3>{t}</h3>{prompt(p)}" for t, p in [DEZ[0], DEZ[9]])
    corpo = f"""
<div class="kick">Kit · PDF na hora</div>
<h1>IA no Balcão: a IA trabalhando <em>no teu atendimento</em> a partir de hoje</h1>
<p class="sub">60 prompts prontos, 25 mensagens de WhatsApp pra copiar e um plano de 7 dias. Pra quem tem negócio e não tem tempo de aprender tecnologia.</p>
<a class="bt" data-checkout="checkout_kit" data-sem href="{DM}">Quero o kit · <span data-preco="preco_kit">R$ 27</span></a>
<p class="nota">Pagamento por Pix ou cartão. O PDF chega no teu e-mail logo depois.</p>

<h2>Se isso é a tua rotina, o kit é pra ti</h2>
<ul class="lista">
<li>Tu responde a mesma pergunta 20 vezes por dia no WhatsApp.</li>
<li>Cliente pergunta o preço, tu responde e ele some.</li>
<li>Tu sabe que devia postar no Instagram, mas não sabe o que escrever.</li>
<li>Já abriu o ChatGPT, digitou "me ajuda com meu negócio" e recebeu um texto genérico que não serve pra nada.</li>
</ul>

<h2>O que tem dentro</h2>
<ul class="lista">
<li><b>A Ficha do Negócio:</b> o texto que tu preenche uma vez e faz a IA responder com o jeito do teu negócio, não resposta de robô.</li>
<li><b>60 prompts</b> em 6 partes: atendimento no WhatsApp (12), Instagram e conteúdo (12), vendas e orçamento (10), pós-venda e avaliações (8), gestão, planilhas e dinheiro (10), equipe e situações difíceis (8).</li>
<li><b>25 mensagens prontas de WhatsApp:</b> saudação, ausência, preço, confirmação, falta, cliente sumido, avaliação, aniversário, indicação, orçamento, cobrança educada e avisos.</li>
<li><b>As 5 configurações do WhatsApp Business</b> passo a passo.</li>
<li><b>Plano de 7 dias</b>, um passo de 15 minutos por dia.</li>
<li><b>O prompt mestre:</b> transforma o Claude ou o ChatGPT no assistente de atendimento do teu negócio.</li>
</ul>
<p>Funciona com Claude, ChatGPT ou Gemini, nas versões grátis. PDF de 24 páginas, feito pra ler no celular.</p>

<h2>Prova grátis: 2 dos 60 prompts</h2>
{amostra}

<h2>Pra quem é</h2>
<p>Barbearia, salão, clínica, consultório, loja, restaurante, oficina, pet shop, academia, imobiliária: todo negócio local que atende cliente pelo WhatsApp e pelo Instagram.</p>
<p><b>Não é pra ti</b> se tu já usa IA todo dia no negócio e quer automação avançada. Aí o caminho é um atendente de IA sob medida (é o que a Glai faz).</p>

<h2>Quanto custa</h2>
<div class="cx" style="text-align:center">
<div class="preco" data-preco="preco_kit">R$ 27</div>
<p class="nota">pagamento único, sem mensalidade</p>
<a class="bt" data-checkout="checkout_kit" data-sem href="{DM}">Quero o kit</a>
<p class="nota" style="margin-bottom:0"><b>Garantia de 7 dias:</b> se não servir pra ti, pede o reembolso dentro de 7 dias e recebe o valor de volta.</p>
</div>

<h2>Quem fez</h2>
<p>Eu sou o Gio, da <b>Glai</b>. A gente cria atendentes de IA pro WhatsApp de negócios locais. Este kit é o que eu ensinaria pra um dono de negócio que quer começar a usar IA sozinho, antes de precisar de um atendente automático.</p>

<h2>Perguntas</h2>
<details><summary>Preciso pagar alguma IA?</summary><p>Não. Os prompts funcionam nas versões grátis do Claude, do ChatGPT e do Gemini.</p></details>
<details><summary>Como recebo?</summary><p>Logo depois do pagamento, o PDF chega no e-mail que tu usou na compra. Dá pra abrir no celular ou imprimir.</p></details>
<details><summary>Serve pro meu tipo de negócio?</summary><p>Se tu atende cliente pelo WhatsApp ou pelo Instagram, serve. Os prompts têm [colchetes] pra trocar pelo teu serviço, preço e jeito de falar.</p></details>
<details><summary>A IA vai responder meus clientes sozinha?</summary><p>Não. O kit te ajuda a escrever mais rápido e melhor; quem manda é tu. Atendimento automático 24 h é o serviço da Glai, aí é outra conversa.</p></details>
<details><summary>E se eu não gostar?</summary><p>Garantia de 7 dias: pede o reembolso pela plataforma de pagamento e recebe o valor de volta.</p></details>
<div class="fixo"><a class="bt" data-checkout="checkout_kit" data-sem href="{DM}">Quero o kit · <span data-preco="preco_kit">R$ 27</span></a></div>
{CHECKOUT_JS % "../"}
"""
    return pagina("Kit IA no Balcão · 60 prompts e 25 mensagens de WhatsApp · Glai",
                  "60 prompts, 25 mensagens prontas de WhatsApp e plano de 7 dias pra usar IA no teu negócio. PDF na hora.", corpo)


# ---------------------------------------------------------------- página de venda do guia de vídeos
AMOSTRA_VIDEOS = [
    ("Roteiro com tempo", """Escreva o roteiro de um Reel animado de [20] segundos sobre: [ideia].
Regras:
- Gancho de 0 a 2 s, desenvolvimento em 3 a 5 cenas, fechamento com [chamada pra ação] nos últimos 4 s.
- No máximo 8 palavras por tela.
- Cada tela fica no ar pelo menos 1,5 s e 1 s a cada 3 palavras.
Me entregue uma tabela: cena, de que segundo a que segundo, texto exato na tela, o que se mexe.
Antes da tabela, me dê 5 opções de gancho e diga qual você escolheria e por quê."""),
    ("Conversa de WhatsApp", """Cena de conversa estilo WhatsApp (sem logo e sem marca do WhatsApp): balões chegando um por um, com o indicador "digitando..." por 1 s antes de cada resposta. Balão do cliente à esquerda em [cor], resposta à direita em [cor]. Hora pequena em cada balão. Mensagens:
[cliente, 23:47] [texto]
[resposta, 23:47] [texto]"""),
]


def videos():
    amostra = "".join(f"<h3>{t}</h3>{prompt(p)}" for t, p in AMOSTRA_VIDEOS)
    corpo = f"""
<div class="kick">Guia · PDF na hora</div>
<h1>Fábrica de Vídeos com Claude: Reels animados <em>sem câmera e sem editor</em></h1>
<p class="sub">O método que eu uso nos Reels do @glai.ia. Tu escreve a ideia, o Claude faz a animação, tu publica. Sem aparecer e sem saber programar.</p>
<a class="bt" data-checkout="checkout_videos" data-sem href="{DM}">Quero o guia · <span data-preco="preco_videos">R$ 47</span></a>
<p class="nota">Pagamento por Pix ou cartão. O PDF chega no teu e-mail logo depois.</p>

<h2>Se isso é a tua rotina, o guia é pra ti</h2>
<ul class="lista">
<li>Tu sabe que Reels é o que mais aparece, mas não quer (ou não pode) aparecer em vídeo.</li>
<li>Abre o CapCut, perde uma hora num vídeo de 15 segundos e desiste.</li>
<li>Já pediu "faz um vídeo pra mim" pra uma IA e recebeu nada que desse pra postar.</li>
<li>Faz conteúdo pra cliente e precisa entregar vídeo toda semana.</li>
</ul>

<h2>O que tem dentro</h2>
<ul class="lista">
<li><b>O método em 5 passos:</b> ideia, roteiro, animação, vídeo e publicação.</li>
<li><b>13 prompts prontos:</b> ideias, roteiro com tempo, a animação, ajuste fino, paleta, 5 tipos de cena (conversa de WhatsApp, antes e depois, número grande, lista e fechamento) e legenda.</li>
<li><b>10 roteiros de 20 segundos</b> com o tempo de cada tela: cena reconhecível, antes e depois, 3 erros, notícia, passo a passo, mito ou verdade, POV e outros.</li>
<li><b>3 jeitos de virar vídeo:</b> gravar a tela do celular, do computador, ou gerar o MP4 perfeito com o Claude Code.</li>
<li><b>A fábrica:</b> o modelo reutilizável que faz 7 vídeos numa tarde trocando só o texto.</li>
<li><b>Checklist de publicação</b> e tabela de erros comuns com o que pedir ao Claude pra corrigir.</li>
</ul>
<p>A animação funciona com a conta grátis do Claude. O MP4 sem gravar a tela usa o Claude Code, que precisa de plano pago. PDF de 22 páginas, feito pra ler no celular.</p>

<h2>Prova grátis: 2 dos 13 prompts</h2>
{amostra}

<h2>Quanto custa</h2>
<div class="cx" style="text-align:center">
<div class="preco" data-preco="preco_videos">R$ 47</div>
<p class="nota">pagamento único, sem mensalidade</p>
<a class="bt" data-checkout="checkout_videos" data-sem href="{DM}">Quero o guia</a>
<p class="nota" style="margin-bottom:0"><b>Garantia de 7 dias:</b> se não servir pra ti, pede o reembolso dentro de 7 dias e recebe o valor de volta.</p>
</div>

<h2>Quem fez</h2>
<p>Eu sou o Gio, da <b>Glai</b>. Os Reels do @glai.ia são feitos com este método: nenhum foi gravado nem editado em programa de vídeo.</p>

<h2>Perguntas</h2>
<details><summary>Preciso saber programar?</summary><p>Não. O Claude escreve o código; tu cola os prompts e diz o que quer mudar.</p></details>
<details><summary>Preciso pagar o Claude?</summary><p>Pra fazer a animação e gravar a tela, não. Pra gerar o MP4 direto, sem gravar a tela, sim: o Claude Code precisa de plano pago.</p></details>
<details><summary>Funciona no celular?</summary><p>Dá pra fazer tudo no app do Claude e gravar a tela do celular. O caminho do MP4 perfeito é no computador.</p></details>
<details><summary>Serve pro meu nicho?</summary><p>Os roteiros têm [colchetes] pra trocar pelo teu tema. Serve pra qualquer perfil que ensina, informa ou vende algo.</p></details>
<details><summary>E se eu não gostar?</summary><p>Garantia de 7 dias: pede o reembolso pela plataforma de pagamento e recebe o valor de volta.</p></details>
<div class="fixo"><a class="bt" data-checkout="checkout_videos" data-sem href="{DM}">Quero o guia · <span data-preco="preco_videos">R$ 47</span></a></div>
{CHECKOUT_JS % "../"}
"""
    return pagina("Fábrica de Vídeos com Claude · Reels animados sem câmera · Glai",
                  "13 prompts, 10 roteiros e o método pra fazer Reels animados com o Claude, sem câmera e sem editor. PDF na hora.", corpo)


# ---------------------------------------------------------------- link da bio
def hub():
    corpo = f"""
<h1>IA sem enrolação <em>pro teu negócio</em></h1>
<p class="sub">Notícias, dicas práticas e o que muda pro dono de negócio. E, quando tu quiser, um atendente de IA no teu WhatsApp.</p>
<a class="bt" href="kit/" style="display:block;text-align:center">Kit IA no Balcão · 60 prompts</a>
<a class="bt" href="videos/" style="display:block;text-align:center">Fábrica de Vídeos com Claude</a>
<h2>Brindes grátis</h2>
<a class="bt sec" href="brinde/10-prompts.html" style="display:block">10 prompts pro dono de negócio</a>
<a class="bt sec" href="brinde/checklist-whatsapp.html" style="display:block">Checklist do WhatsApp Business</a>
<a class="bt sec" href="brinde/cliente-sumido.html" style="display:block">Mensagens pra cliente sumido</a>
<a class="bt sec" href="brinde/prompt-video.html" style="display:block">O prompt do vídeo animado</a>
<h2>Atendente de IA no teu WhatsApp</h2>
<p>Responde na hora, tira dúvida de preço e horário e agenda, até de madrugada. Quando precisa de gente, passa pra ti.</p>
<a class="bt" href="{DM}">Chama no direct</a>
"""
    return pagina("Glai · IA sem enrolação pro teu negócio", "Brindes, kit de prompts e atendentes de IA pro WhatsApp de negócios locais.", corpo, "./")


def gravar(rel, conteudo):
    p = DOCS / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(conteudo, encoding="utf-8")
    print("ok", p.relative_to(RAIZ))


if __name__ == "__main__":
    gravar("index.html", hub())
    gravar("kit/index.html", kit())
    gravar("videos/index.html", videos())
    gravar("brinde/prompt-video.html", brinde_video())
    gravar("brinde/checklist-whatsapp.html", brinde_whats())
    gravar("brinde/cliente-sumido.html", brinde_cliente())
    gravar("brinde/10-prompts.html", brinde_prompts())
    cfg = DOCS / "config.json"
    if not cfg.exists():
        cfg.write_text(json.dumps({"_leia": "Cole aqui o link do checkout quando criar o produto (Cakto, Kiwify, Hotmart...). Vazio = botão abre o direct do @glai.ia.",
                                   "checkout_kit": "", "preco_kit": "R$ 27",
                                   "checkout_videos": "", "preco_videos": "R$ 47"}, ensure_ascii=False, indent=1) + "\n")
