// Aula de exemplo que já vem no app, pra ver tudo funcionando antes de subir material de verdade.
// Conteúdo geral de IA (não é material da FIAP). Pode apagar na página da aula.

export const DEMO_MATERIAL = `[p. 1] IA, machine learning e deep learning
Inteligência artificial (IA) é o campo que busca fazer máquinas executarem tarefas que, em pessoas, exigiriam inteligência: entender linguagem, reconhecer imagens, decidir, planejar.
Há dois grandes jeitos de construir IA: escrever regras à mão (sistemas especialistas, "se acontecer X, faça Y") ou deixar a máquina aprender padrões a partir de exemplos.
[p. 2] Machine learning (aprendizado de máquina) é o subcampo da IA em que o sistema aprende a partir de dados, em vez de seguir só regras escritas por alguém.
Um modelo de ML recebe exemplos (dados de treino), ajusta parâmetros internos para errar menos e depois é usado em dados novos (inferência).
Tipos principais: supervisionado (exemplos com resposta certa, o "rótulo"), não supervisionado (sem rótulo, acha grupos e padrões) e por reforço (aprende por tentativa, erro e recompensa).
[p. 3] Deep learning (aprendizado profundo) é um tipo de machine learning que usa redes neurais com muitas camadas.
Cada camada transforma a informação um pouco; juntas, conseguem aprender padrões complexos direto de dados brutos, como pixels, áudio e texto.
Deep learning precisa de muitos dados e muito poder de computação (GPUs). É a base dos grandes modelos de linguagem (LLMs), como os que rodam por trás dos chatbots atuais.
[p. 4] Relação entre os três: deep learning está dentro de machine learning, que está dentro de IA (círculos concêntricos).
Nem toda IA é machine learning: um chatbot de menu com regras fixas é IA simbólica, sem aprendizado.
Escolher a técnica: regras quando o problema é simples e estável; ML clássico quando há dados tabulares e pouca quantidade; deep learning quando há muitos dados não estruturados (texto, imagem, áudio).
[p. 5] Linha do tempo resumida: 1956, conferência de Dartmouth cunha o termo "inteligência artificial"; anos 1980, sistemas especialistas; 2012, rede neural profunda (AlexNet) vence com folga a competição ImageNet e populariza o deep learning; 2017, artigo "Attention Is All You Need" apresenta a arquitetura Transformer; a partir de 2022, chatbots baseados em LLMs se popularizam.`;

const q = (enunciado, alternativas, correta, explicacao, fonte) => ({ tipo: 'multipla', enunciado, alternativas, correta, explicacao, fonte });

export const DEMO_PACOTE = {
  ideia_central: 'Deep learning está dentro de machine learning, que está dentro de IA: cada camada é um jeito mais específico (e mais faminto de dados) de fazer a máquina resolver problemas.',
  blocos: [
    {
      titulo: 'O que é IA, afinal',
      pre_pergunta: q('Um chatbot de WhatsApp que só segue um menu fixo ("digite 1 pra horários") é inteligência artificial?',
        ['Não, IA precisa aprender sozinha', 'Sim, é IA baseada em regras', 'Só se usar ChatGPT', 'Só se tiver rede neural'], 1,
        'É IA simbólica: alguém escreveu as regras à mão. IA é o campo todo; aprender com dados é só um dos caminhos.', 'p. 1, 4'),
      explicacao: [
        'IA é o campo que tenta fazer máquinas executarem tarefas que, em gente, pediriam inteligência: entender texto, reconhecer imagem, decidir.',
        'Tem dois caminhos clássicos. Um: escrever as regras à mão, tipo "se o cliente digitar 1, manda os horários".',
        'Dois: dar exemplos pra máquina e deixar ela aprender o padrão sozinha. Esse segundo caminho é o machine learning.',
      ],
      exemplo: 'Um fluxo no n8n com IF e Switch é IA de regras. Um classificador que aprende, olhando conversas antigas, se a mensagem é reclamação ou elogio é machine learning.',
      quadro: { tipo: 'comparacao', titulo: 'Dois jeitos de fazer IA', colunas: [
        { titulo: 'Regras à mão', itens: ['alguém escreve o "se X, faça Y"', 'previsível', 'quebra com caso novo'] },
        { titulo: 'Aprender com dados', itens: ['máquina acha o padrão', 'precisa de exemplos', 'lida com variação'] },
      ] },
      checagem: { tipo: 'vf', enunciado: 'Todo sistema de IA aprende a partir de dados.', correta: false,
        explicacao: 'Falso. Sistemas de regras (como os especialistas dos anos 80) são IA e não aprendem nada; só seguem o que foi escrito.', fonte: 'p. 1, 4' },
      fonte: 'p. 1',
    },
    {
      titulo: 'Machine learning: aprender com exemplos',
      pre_pergunta: q('Você tem 2 mil conversas já marcadas como "venda" ou "não venda" e quer prever as próximas. Que tipo de aprendizado é esse?',
        ['Supervisionado', 'Não supervisionado', 'Por reforço', 'Nenhum, isso é regra'], 0,
        'Os exemplos já vêm com a resposta certa (o rótulo). Aprender a partir de rótulos é aprendizado supervisionado.', 'p. 2'),
      explicacao: [
        'No machine learning o modelo vê exemplos (o treino), ajusta parâmetros internos pra errar menos e depois é usado em casos novos (a inferência).',
        'Supervisionado: os exemplos vêm com a resposta certa, o rótulo. Não supervisionado: sem rótulo, ele acha grupos e padrões sozinho.',
        'Por reforço: aprende por tentativa e erro, ganhando recompensa quando acerta. É o jeito de ensinar um agente a jogar, por exemplo.',
      ],
      exemplo: 'Separar clientes em grupos parecidos sem dizer antes quais são os grupos é não supervisionado (agrupamento).',
      quadro: { tipo: 'fluxo', titulo: 'Como um modelo de ML nasce', passos: ['Dados de exemplo', 'Treino: ajusta parâmetros', 'Mede o erro', 'Modelo pronto', 'Inferência em dados novos'] },
      checagem: q('Qual frase descreve o aprendizado NÃO supervisionado?',
        ['Aprende com exemplos que têm a resposta certa', 'Acha grupos e padrões em dados sem rótulo', 'Aprende por recompensa e punição', 'Segue regras escritas à mão'], 1,
        'Sem rótulo, o modelo procura estrutura nos dados, como grupos de clientes parecidos. Com rótulo seria supervisionado.', 'p. 2'),
      fonte: 'p. 2',
    },
    {
      titulo: 'Deep learning e a relação entre os três',
      pre_pergunta: q('Qual destas afirmações você acha que está certa?',
        ['IA está dentro de deep learning', 'Machine learning e deep learning são a mesma coisa', 'Deep learning está dentro de machine learning, que está dentro de IA', 'Deep learning não usa dados'], 2,
        'São círculos um dentro do outro: IA (o campo) ⊃ machine learning (aprender com dados) ⊃ deep learning (redes neurais com muitas camadas).', 'p. 4'),
      explicacao: [
        'Deep learning é um tipo de machine learning que usa redes neurais com muitas camadas. Cada camada transforma a informação um pouco.',
        'Juntas, as camadas aprendem padrões complexos direto do dado bruto: pixel, áudio, texto. Por isso é a base dos LLMs dos chatbots atuais.',
        'O preço: precisa de muito dado e muita GPU. Pra planilha pequena, ML clássico costuma bastar; pra problema fixo e simples, regra resolve.',
      ],
      exemplo: 'Transcrever o áudio da live e resumir em texto usa deep learning. Calcular se um lead está quente pelo número de mensagens pode ser regra simples.',
      quadro: { tipo: 'mapa', titulo: 'Um dentro do outro', centro: 'Inteligência artificial', ramos: ['Regras (IA simbólica)', 'Machine learning', '↳ Deep learning', '↳ LLMs e chatbots'] },
      checagem: q('Uma loja tem 300 linhas de planilha de vendas e quer prever o estoque do mês. O que faz mais sentido testar primeiro?',
        ['Treinar uma rede neural profunda do zero', 'ML clássico com os dados tabulares', 'Nada, IA não serve pra isso', 'Um LLM gigante treinado pela loja'], 1,
        'Pouco dado e tabular: ML clássico é mais barato e costuma bastar. Deep learning brilha com muito dado não estruturado.', 'p. 4'),
      fonte: 'p. 3-4',
    },
    {
      titulo: 'Linha do tempo em 5 marcos',
      pre_pergunta: q('Em que década o termo "inteligência artificial" foi criado?',
        ['1950', '1980', '2010', '2020'], 0,
        'Na conferência de Dartmouth, em 1956. A ideia é bem mais velha do que o ChatGPT.', 'p. 5'),
      explicacao: [
        '1956: a conferência de Dartmouth cria o nome "inteligência artificial". Anos 80: era dos sistemas especialistas, feitos de regras.',
        '2012: uma rede neural profunda (AlexNet) vence com folga a competição de imagens ImageNet e o deep learning explode.',
        '2017: o artigo "Attention Is All You Need" apresenta o Transformer, a arquitetura dos LLMs. De 2022 pra cá, os chatbots com LLM viram coisa do dia a dia.',
      ],
      exemplo: 'Quando alguém diz que IA "surgiu agora", você pode lembrar: o nome tem quase 70 anos; o que é novo é o Transformer em escala.',
      quadro: { tipo: 'linha_tempo', titulo: 'De Dartmouth ao chatbot', marcos: [
        { rotulo: '1956', texto: 'nasce o termo IA' }, { rotulo: 'anos 80', texto: 'sistemas especialistas' },
        { rotulo: '2012', texto: 'AlexNet e o deep learning' }, { rotulo: '2017', texto: 'Transformer' }, { rotulo: '2022+', texto: 'chatbots com LLM' },
      ] },
      checagem: { tipo: 'vf', enunciado: 'A arquitetura Transformer, base dos LLMs, foi apresentada em 2017.', correta: true,
        explicacao: 'Verdadeiro: artigo "Attention Is All You Need", 2017.', fonte: 'p. 5' },
      fonte: 'p. 5',
    },
  ],
  explica: {
    pergunta: 'Explica pra um cliente da Glai, com as suas palavras, a diferença entre IA, machine learning e deep learning, e quando usar cada um.',
    palavras_chave: ['regras', 'dados', 'exemplos', 'redes neurais', 'camadas', 'dentro', 'supervisionado', 'muitos dados'],
  },
  servico: 'Saber escolher entre regra, ML clássico e deep learning é o que evita vender canhão pra matar mosquito. Numa agência, muita automação de pequeno negócio resolve com regras no n8n; LLM entra quando tem texto livre do cliente pra entender.',
  resumo: {
    topicos: [
      { titulo: 'IA é o campo inteiro', texto: 'Fazer máquinas executarem tarefas que pediriam inteligência. Pode ser feita com regras à mão ou aprendendo com dados.', fonte: 'p. 1' },
      { titulo: 'Machine learning aprende com exemplos', texto: 'Treino ajusta parâmetros pra errar menos; inferência usa o modelo em dados novos.', fonte: 'p. 2' },
      { titulo: 'Três tipos de aprendizado', texto: 'Supervisionado (com rótulo), não supervisionado (sem rótulo, acha grupos) e por reforço (tentativa, erro e recompensa).', fonte: 'p. 2' },
      { titulo: 'Deep learning = redes com muitas camadas', texto: 'Aprende direto de dado bruto (texto, imagem, áudio), mas pede muito dado e GPU. É a base dos LLMs.', fonte: 'p. 3' },
      { titulo: 'Um dentro do outro', texto: 'Deep learning ⊂ machine learning ⊂ IA. Nem toda IA aprende: chatbot de menu é IA de regras.', fonte: 'p. 4' },
      { titulo: 'Escolher a técnica', texto: 'Regra pra problema simples e estável; ML clássico pra dado tabular e pouco; deep learning pra muito dado não estruturado.', fonte: 'p. 4' },
    ],
    glossario: [
      { termo: 'Rótulo', definicao: 'A resposta certa que acompanha cada exemplo no aprendizado supervisionado.' },
      { termo: 'Treino', definicao: 'Fase em que o modelo ajusta seus parâmetros olhando os exemplos.' },
      { termo: 'Inferência', definicao: 'Usar o modelo já treinado em dados novos.' },
      { termo: 'Rede neural', definicao: 'Modelo feito de camadas de unidades que transformam a informação passo a passo.' },
      { termo: 'LLM', definicao: 'Grande modelo de linguagem, treinado com muito texto; base dos chatbots atuais.' },
      { termo: 'Transformer', definicao: 'Arquitetura de rede neural de 2017 baseada em atenção; base dos LLMs.' },
    ],
    mapa: { centro: 'Inteligência artificial', ramos: [
      { rotulo: 'Regras', itens: ['sistemas especialistas', 'chatbot de menu'] },
      { rotulo: 'Machine learning', itens: ['supervisionado', 'não supervisionado', 'reforço'] },
      { rotulo: 'Deep learning', itens: ['redes com camadas', 'muito dado + GPU', 'LLMs'] },
      { rotulo: 'Escolha', itens: ['simples: regra', 'tabular: ML', 'texto/imagem: DL'] },
    ] },
  },
  flashcards: [
    { frente: 'Qual a relação entre IA, machine learning e deep learning?', verso: 'Um dentro do outro: deep learning ⊂ machine learning ⊂ IA.', fonte: 'p. 4' },
    { frente: 'O que diferencia machine learning de IA baseada em regras?', verso: 'ML aprende o padrão a partir de dados; na IA de regras alguém escreve o "se X, faça Y" à mão.', fonte: 'p. 1-2' },
    { frente: 'O que é aprendizado supervisionado?', verso: 'Aprender com exemplos que trazem a resposta certa (rótulo).', fonte: 'p. 2' },
    { frente: 'O que é aprendizado não supervisionado?', verso: 'Achar grupos e padrões em dados sem rótulo.', fonte: 'p. 2' },
    { frente: 'Como funciona o aprendizado por reforço?', verso: 'O agente aprende por tentativa e erro, ganhando recompensa quando acerta.', fonte: 'p. 2' },
    { frente: 'Treino x inferência: qual a diferença?', verso: 'Treino ajusta o modelo com exemplos; inferência usa o modelo pronto em dados novos.', fonte: 'p. 2' },
    { frente: 'O que torna o deep learning "profundo"?', verso: 'Redes neurais com muitas camadas, cada uma transformando um pouco a informação.', fonte: 'p. 3' },
    { frente: 'Por que deep learning é caro?', verso: 'Precisa de muitos dados e muito poder de computação (GPUs).', fonte: 'p. 3' },
    { frente: 'Quando ML clássico costuma bastar?', verso: 'Com dados tabulares e em pouca quantidade.', fonte: 'p. 4' },
    { frente: 'Em que ano foi criado o termo "inteligência artificial"?', verso: '1956, na conferência de Dartmouth.', fonte: 'p. 5' },
    { frente: 'O que aconteceu em 2012 que popularizou o deep learning?', verso: 'A rede AlexNet venceu com folga a competição de imagens ImageNet.', fonte: 'p. 5' },
    { frente: 'Qual arquitetura de 2017 é a base dos LLMs?', verso: 'O Transformer, do artigo "Attention Is All You Need".', fonte: 'p. 5' },
  ],
  questoes: [
    q('Um sistema que separa clientes em grupos parecidos sem ninguém dizer antes quais são os grupos usa:', ['Aprendizado supervisionado', 'Aprendizado não supervisionado', 'Aprendizado por reforço', 'Regras fixas'], 1, 'Sem rótulo prévio, o modelo descobre os grupos: é não supervisionado (agrupamento).', 'p. 2'),
    q('Qual é o principal custo do deep learning?', ['Não lida com texto', 'Precisa de muitos dados e GPU', 'Só funciona com regras', 'Não serve pra imagem'], 1, 'Deep learning é poderoso com dado bruto, mas pede muito dado e computação.', 'p. 3'),
    q('Em que fase o modelo é usado em dados que nunca viu?', ['Treino', 'Rotulagem', 'Inferência', 'Coleta'], 2, 'Inferência é usar o modelo pronto. Treino é quando ele ajusta os parâmetros.', 'p. 2'),
    q('O que o ano de 2012 marcou na história da IA?', ['Criação do termo IA', 'Vitória da AlexNet no ImageNet', 'Lançamento do Transformer', 'Fim dos sistemas especialistas'], 1, 'AlexNet venceu o ImageNet com folga e popularizou o deep learning. O termo IA é de 1956; o Transformer, de 2017.', 'p. 5'),
    q('Um robô aprende a andar ganhando pontos quando fica de pé e perdendo quando cai. Isso é:', ['Supervisionado', 'Não supervisionado', 'Por reforço', 'Sistema especialista'], 2, 'Tentativa, erro e recompensa: aprendizado por reforço.', 'p. 2'),
    { tipo: 'vf', enunciado: 'Todo machine learning é deep learning.', correta: false, explicacao: 'Falso: é o contrário. Todo deep learning é machine learning, mas existe muito ML clássico sem redes profundas.', fonte: 'p. 4' },
    { tipo: 'vf', enunciado: 'Sistemas especialistas dos anos 80 funcionavam com regras escritas por pessoas.', correta: true, explicacao: 'Verdadeiro: eram IA simbólica, baseada em regras.', fonte: 'p. 1, 5' },
    { tipo: 'vf', enunciado: 'No aprendizado supervisionado os exemplos vêm sem a resposta certa.', correta: false, explicacao: 'Falso: supervisionado é justamente com rótulo (a resposta certa).', fonte: 'p. 2' },
    { tipo: 'curta', enunciado: 'Com as suas palavras: por que um LLM é considerado deep learning?', correta: 'Porque é uma rede neural com muitas camadas treinada com muitos dados de texto.', palavras_chave: ['rede neural', 'camadas', 'dados'], explicacao: 'LLMs são redes neurais profundas (Transformers) treinadas com enormes volumes de texto.', fonte: 'p. 3, 5' },
    { tipo: 'curta', enunciado: 'Quando faz mais sentido usar regras em vez de machine learning?', correta: 'Quando o problema é simples e estável e dá pra escrever as regras à mão.', palavras_chave: ['simples', 'estável', 'regras'], explicacao: 'Regra é barata e previsível quando o problema não muda e cabe num "se X, faça Y".', fonte: 'p. 4' },
    { tipo: 'curta', enunciado: 'Qual a diferença entre treino e inferência?', correta: 'Treino é quando o modelo aprende ajustando parâmetros com exemplos; inferência é usar o modelo pronto em dados novos.', palavras_chave: ['treino', 'ajusta', 'inferência', 'dados novos'], explicacao: 'Primeiro o modelo aprende (treino), depois trabalha (inferência).', fonte: 'p. 2' },
  ],
};
