# Escritório Virtual: desenho e plano de implementação

> **Para quem for executar:** use `superpowers:executing-plans` (pedido do Giovani), tarefa por tarefa, marcando os `- [ ]`.
> Erros: `superpowers:systematic-debugging` antes de consertar. Fim: `superpowers:verification-before-completion`.

**Objetivo:** `docs/escritorio.html` mostra em pixel-art animada os robôs e as 4 contas trabalhando, com os dados públicos do repositório, para abrir no celular, no computador e numa TV.

**Arquitetura:** um HTML só, com CSS e JS inline em seções comentadas (CONFIG, PALETA, UTIL, DADOS, ARTE, MUNDO, SIMULAÇÃO, RENDER, UI, MODOS, INÍCIO). O mundo é desenhado num buffer de 384×224 "pixels de arte" e copiado para o canvas visível em escala inteira de pixels do aparelho. A lógica pura (datas, fila, alertas, escala, caminhos) é testada pela própria página em `?teste=1`.

**Tecnologia:** HTML, CSS e JavaScript puro; Canvas 2D; WebAudio; Fullscreen API; fonte Pixelify Sans (Google Fonts) com fallback `monospace`. Sem npm, build, bibliotecas ou CDN.

**Especificação:** o prompt do Giovani (`prompt-claude-code.md`, fora do repositório) e a seção "Desenho" abaixo.

---

## Desenho

### Para que serve
Ver de relance se a máquina de postagem está viva: quem está trabalhando agora, o que sai hoje, o que quebrou e o que está acabando (fila, créditos de voz). Precisa ser gostoso de deixar aberto numa TV e útil no celular. Custo zero: só lê JSON público.

### Objetivos, não-objetivos, anti-objetivos
- **Objetivos:** cena viva e fiel aos dados; alertas acionáveis; acessível por teclado e leitor de tela; funciona offline com o último dado bom.
- **Não-objetivos:** editar a fila, postar, autenticar, chamar IA, mexer no robô ou nos workflows.
- **Anti-objetivos:** cara de dashboard genérico ou de "site feito por IA" (degradê, brilho, vidro, emoji, cards dentro de cards); pixel borrado; erro no console; estourar o limite da API do GitHub; mostrar dado pessoal.

### Direções consideradas
| Direção | Como é | Por que sim / não |
|---|---|---|
| **A. Casa da Rua Dez** (escolhida) | Escritório numa casa antiga em 3/4: piso de tábua, parede creme, janelona à esquerda com o céu real de Brasília, 4 mesas em 2×2 sobre tapetes nas cores das contas, equipe nas bordas | Aconchegante; os materiais quentes fazem as 4 cores das contas saltarem; a noite fica linda com troca de paleta e lâmpadas |
| B. Central noturna | Carpete azul-cinza, parede de monitores, interface escura com ciano | Cai no clichê "escuro + ciano = futurista"; fraca no tema claro |
| C. Corredor de salinhas | 4 salas fechadas lado a lado | Paredes comem espaço e escondem bonecos; ilegível no celular |

### Decisões
- **Mundo:** 24×14 tiles de 16 px = 384×224. Linhas 0–2 são a parede do fundo; 3–13, o piso. As colunas 0 e 23 são só decoração: a "área segura" de 352 px (colunas 1–22) sempre aparece.
- **Escala:** `s = min(⌊largura·dpr / 352⌋, ⌊altura·dpr / 224⌋)` em pixels do aparelho, nunca menor que 1; a câmera mostra `min(384, ⌊largura·dpr / s⌋)` colunas de arte, centralizadas. O canvas recebe largura CSS = `vw·s/dpr`. Pixel sempre inteiro, inclusive com dpr 1,25 ou 2,625.
- **Planta:** janela (col. 2–5) e cafeteira à esquerda; estante do Pesquisador (6–8); relógio de parede (10); quadro do Analista (12–15); porta "INTERNET" (17–18); balcão do Carteiro com escaninho de 4 cores (19–22). Mesas: Nino (5–9 × 5–7), Cidade (12–16 × 5–7), Roça (5–9 × 10–12), Pior Pai (12–16 × 10–12). Estúdio no canto inferior esquerdo, servidor com o gato à direita. Corredores livres entre as zonas.
- **Paleta:** 32 cores fechadas, com chave de 1 caractere cada: 7 neutros ameixa (contorno `#1a1423`, nunca preto puro), 5 de madeira/creme, rampa escura/base/clara para cada conta (bases `#e8a33d`, `#7b5cd6`, `#3f9b54`, `#2f7fd1`), 2 de pele, 2 de vermelho, luz amarela, céu noturno, coral de pôr do sol e aço. A interface HTML usa só essas cores.
- **Luz:** vem de cima à esquerda. Sombra, tarde e noite são **mapas de troca de cor dentro da paleta** (`LUZ.sombra`, `LUZ.tarde`, `LUZ.noite`, `LUZ.acesa`), nunca transparência. Assim nenhuma cor nova nasce. Fundo e sprites são pré-renderizados por luz e guardados em cache. À noite, as poças de luz das luminárias são feitas com pontilhado ordenado na borda.
- **Personagens:** 16×24, cabeção (estilo chibi), contorno de 1 px no tom escuro da própria cor. Os **robôs** (Carteiro, Analista, Pesquisador, Produtor do Estúdio) saem de um molde com rosto de tela, mais troca de cores e acessório por função (boné e bolsa, óculos e prancheta, chapéu e lupa, fone). Os **mascotes** são gente e ficam na própria mesa: Nino (cabelo cacheado escuro, camiseta preta, corrente prateada; mesa com bola e skate), Cidade (capuz e placa de rua; placas tortas), Vó (coque, vassoura, lamparina e fogão a lenha), Pior Pai (bermuda, controle remoto; sofá). E o gato dorme no servidor.
- **Animação:** andar 4 quadros × 140 ms; respirar 2 × 500 ms; digitar 2 × 160 ms; bob de 1 px; anda a 28 px/s (a animação tem ritmo próprio). Extras com 2 quadros: café, alongar, regar, comemorar, dormir.
- **Comportamento:** caminhada em grade com BFS (4 vizinhos) sem atravessar móveis, desenho ordenado pelo pé (y). Ociosos: café, alongar, regar planta, conversar. Das 22h às 6h dormem na cadeira.
- **Dados:** RAW a cada 60 s com `?t=Date.now()` e `cache:'no-store'`. API do GitHub: `actions/runs?per_page=10` a cada 2 min; `actions/workflows/relogio.yml/runs?per_page=1` a cada 10 min, porque o relógio roda ~6 h seguidas e nunca aparece entre os 10 últimos; `contents/dados` a cada 30 min para saber se `tendencias.json` existe sem gerar 404 no console. A API usa `cache:'no-cache'` (revalida por ETag), lê `X-RateLimit-Remaining/Reset`, desacelera abaixo de 15 restantes, para até o reset em 403/429, e as abas do mesmo navegador dividem o resultado pelo `localStorage`.
- **Interface:** topo (título, hora de Brasília, "dados de hh:mm", ponto de saúde com texto); faixa de alertas; palco (canvas + balões HTML por cima); painel "Equipe" com todas as contas e robôs (vira cartão de detalhe ao selecionar; no celular é gaveta inferior); "Agenda de hoje" em 4 raias (uma por conta) de 0h a 24h com linha do agora. Bordas em pixel por 9-slice gerado em canvas (`border-image`), fonte Pixelify Sans, botões que afundam 1 px.
- **Modos por URL:** `?demo=1` (dados falsos com todos os estados, sem rede), `?hora=21` ou `?hora=21:30` (relógio simulado), `?folha=1` (folha de referência), `?teste=1` (testes), `?tv=1` (abre no modo TV), `?tema=claro|escuro`, `?grade=1` (mostra tiles bloqueados).

### Fica a critério de quem implementa
Desenho exato de cada sprite (validado na folha), textos secundários dos balões, ritmo dos comportamentos ociosos e os bipes 8-bit.

---

## Restrições globais
- Arquivo único `docs/escritorio.html`; nada externo além da fonte do Google Fonts.
- Somente leitura: só `GET` em `RAW='https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/'` e `API='https://api.github.com/repos/GiovaniCLuvi/nino-videos/'`. Nenhum token, chave, POST, chamada de IA ou dado pessoal.
- Não tocar em `robo/`, `.github/`, `agenda/`, `dados/`. Em `docs/painel.html`, só o link "Escritório".
- Paleta ≤ 32 cores, incluindo `#e8a33d #7b5cd6 #3f9b54 #2f7fd1`. Nenhuma cor fora dela, nem no CSS.
- Tiles 16×16, personagens 16×24, escala inteira, `image-rendering: pixelated`, sem rotação nem escala fracionária.
- Sem degradê suave, blur, neon, glassmorphism, sombra difusa ou emoji.
- 60 fps com `requestAnimationFrame`; pausa com `visibilitychange`; `prefers-reduced-motion` deixa os bonecos parados e só os balões mudam.
- Textos em pt-BR; horários sempre em `America/Sao_Paulo`.
- Tudo o que o canvas mostra também existe no painel HTML (Tab/Enter, leitor de tela).
- Console limpo, nada de `alert()`, abre em menos de 1 s.

## Pontos de atenção
1. **Datas em formatos mistos:** `+0000` sem dois-pontos, ISO sem segundos, segundos unix. Têm que funcionar no Safari. Teste `datas: formatos do robô` (Tarefa 1).
2. **Fila com status desconhecido, rede faltando ou post sem título:** mostra o valor cru com estilo neutro, sem quebrar. Teste `fila: status desconhecido não quebra` (Tarefa 6).
3. **Limite da API com vários aparelhos na mesma rede:** recua até o reset e mostra aviso discreto. Teste `api: 403 agenda recuo até o reset` (Tarefa 6).
4. **dpr fracionário e celular de 360 px:** escala inteira com área segura. Teste `escala: celulares e TV` (Tarefa 5).
5. **Aparelho em outro fuso (TV em UTC) e virada do dia:** "hoje" é o dia de Brasília. Teste `datas: dia de Brasília perto da meia-noite` (Tarefa 1).

---

## Tarefas

Verificação usada em todas: servir a pasta `docs/` (`python -m http.server`) e abrir no Edge sem janela, controlado pelo protocolo de depuração (script local, fora do repositório). Ele tira screenshots, lê `window.__testes` e junta os erros do console.

### Tarefa 1: Esqueleto, datas e modo teste
**Arquivos:** criar `docs/escritorio.html`
**Produz:** `PARAM`; `agora()` (respeita `?hora=`); `parseData(v) → ms|NaN`; `diaBR(ms) → 'AAAA-MM-DD'`; `horaBR(ms) → 'HH:MM'`; `horaCurta(ms) → '18h'|'18h30'`; `teste(nome, fn)`, `igual(a, b)`. Com `?teste=1`, mostra a lista e grava `window.__testes = {total, falhas: []}`.
- [ ] Testes: `parseData('2026-12-06T15:05:01+0000') === Date.UTC(2026,11,6,15,5,1)`; `parseData('2026-11-24T12:12-03:00') === Date.UTC(2026,10,24,15,12)`; `parseData(1796569515) === 1796569515000`; `isNaN(parseData('x'))`; `diaBR(Date.UTC(2026,11,11,2,30)) === '2026-12-10'`; `horaCurta` de 18:00 e 18:30 de Brasília dá `'18h'` e `'18h30'`.
- [ ] Rodar e ver falhar; implementar; rodar e ver passar.
- [ ] **Pronto quando:** `?teste=1` todo verde e console limpo. Commit.

### Tarefa 2: Paleta, luz, fonte 3×5 e painéis 9-slice
**Produz:** `PALETA [{k, hex, nome}]` (32), `COR[k]`; `LUZ.{sombra,tarde,noite,acesa}[k] → k`; `FONTE[ch] → 5 linhas de 3`; `textoPx(ctx, txt, x, y, k)`; `largTexto(txt)`; `painel9(estilo, tema) → dataURL` (`painel`, `botao`, `botaoApertado`, `alerta`, `balao`), aplicado em variáveis CSS.
- [ ] Testes: `paleta: 32 cores únicas com as 4 das contas`; `paleta: mapas de luz cobrem a paleta e não saem dela`; `fonte: glifos 3×5 e todo texto do canvas tem glifo`; `css: nenhuma cor fora da paleta` (varre os hex do `<style>`).
- [ ] Falhar, implementar, passar.
- [ ] **Pronto quando:** testes verdes. Commit.

### Tarefa 3: Sprites e folha de referência (`?folha=1`)
**Produz:** `sprite(nome, quadro, luz, espelhar?) → canvas` (com cache); `ANIM[ator][acao] = {quadros, ms, loop}`. Robôs: `carteiro`, `analista`, `pesquisador`, `produtor` (ações `parado`, `andarBaixo`, `andarCima`, `andarLado`, `digitar`, `cafe`, `alongar`, `regar`, `dormir`, `comemorar`). Mascotes `nino`, `cidade`, `roca`, `pai` (`parado`, `especial`, `comemorar`), mais o `gato`. Móveis e objetos, entre eles `envelope` recolorível e `confete`.
- [ ] Testes: `sprites: só chaves da paleta`; `sprites: quadros de uma animação do mesmo tamanho`; `sprites: toda animação com tempo e loop`; `sprites: nenhum pixel semitransparente` (lê o alfa dos canvas gerados).
- [ ] Desenhar a folha: paleta com hex, fonte, painéis 9-slice, cada sprite em 4× com nome, animações rodando e o checklist da `pixel-art-sprites`.
- [ ] Screenshot da folha; conferir silhueta, contorno, luz de cima à esquerda e ausência de *pillow shading*; corrigir.
- [ ] **Pronto quando:** testes verdes e folha revisada. Commit.

### Tarefa 4: Mundo, colisão e caminhos
**Produz:** `MUNDO {W:384, H:224, T:16, COLS:24, LINHAS:14}`; `MOVEIS [{tipo, tx, ty, ...}]`; `livre(tx, ty) → bool`; `PONTOS[nome] → {tx, ty, dir}`; `caminho(de, para) → [{tx, ty}] | null`.
- [ ] Testes: `caminho: contorna móveis`; `caminho: todo ponto alcança todos os outros`; `caminho: destino bloqueado dá null`.
- [ ] Falhar, implementar, passar; `?grade=1` desenha os tiles bloqueados.
- [ ] **Pronto quando:** testes verdes. Commit.

### Tarefa 5: Render, escala e céu de Brasília
**Produz:** `escala(cssW, cssH, dpr) → {s, vw, vx}`; `fase(horaDecimal) → 'madrugada'|'manha'|'dia'|'tarde'|'por'|'noite'`; laço `quadro(t)` com fundo em cache por luz, céu dinâmico na janela, objetos ordenados por y, detalhes vivos (vapor, poeira no feixe da janela, monitores, plantas de 1 px, lâmpadas à noite, gato).
- [ ] Testes: `escala: celulares e TV`: (390,700,3)→{s:3,vw:384}; (412,700,2.625)→{s:3,vw:360}; (360,700,2)→{s:2,vw:360}; (1536,896,1)→{s:4,vw:384}. `fase: horários de Brasília`: 7→`manha`, 12→`dia`, 18,7→`por`, 21→`noite`.
- [ ] Falhar, implementar, passar.
- [ ] Screenshots com `?hora=10`, `?hora=18:40` e `?hora=21`; tempo médio por quadro < 4 ms.
- [ ] **Pronto quando:** céu e luz certos nas três horas. Commit.

### Tarefa 6: Dados reais, cache e consultas com recuo
**Produz:** `contaDoPost(p)` (vazio ou `nino.historia` = `nino`); `redesAtivas(p, cfg)`; `infoStatus(status, quando, agora) → {rotulo, tipo}`; `lerHistorico(csv)`; `resumoContas(estado, agora)` (próximo, último e resultado, seguidores, crescimento de 7 dias, dias de fila, erros); `estadoRelogio(runs, runsRelogio, agora) → {estado, desde, rodando}`; `calcAlertas(estado, agora) → [{nivel, texto, alvo}]`; `saude(alertas, conexao)`; `postsDeHoje(estado, agora)`; `falasDe(id, estado, agora) → string[]`; `ESTADO`; `planejarApi(resp, agora)`.
- [ ] Testes com dados de exemplo: `fila: conta vazia e nino.historia viram Nino`; `fila: status desconhecido não quebra`; `fila: dias de fila (Pior Pai acaba em 2 dias)`; `relógio: rodando = ok; 5 h sem rodar = parado`; `alertas: erro, perdido, fila<3, créditos<2, robô>4h, métricas>30h`; `api: 403 agenda recuo até o reset`; `histórico: crescimento de 7 dias`.
- [ ] Falhar, implementar, passar.
- [ ] Carregar dados reais; com a rede bloqueada, mostrar o cache e "sem conexão, dados de hh:mm".
- [ ] **Pronto quando:** testes verdes e as duas situações conferidas. Commit.

### Tarefa 7: Simulação da equipe
**Produz:** `ATORES`; `decidir(ator, estado, agora)`; `evento(tipo, dados)` (`postado`, `erro`, `medindo`).
Objetos que mostram dado: a telinha de cada mesa (seguidores + seta de 7 dias), o quadro do Analista (mini-gráfico do `historico.csv`), o medidor de créditos do Estúdio com 4 barrinhas de dias de fila e o LED do relógio (verde piscando se o "Relógio do robô" está rodando ou rodou há pouco; vermelho se passou de 4 h).
Regras: o Carteiro pega o envelope 15 min antes ou com "Postar vídeos" rodando, vai à mesa e depois à porta. `postado` novo solta confete na mesa; `erro`/`perdido` deixa o Carteiro parado com "!" vermelho. O Analista visita as 4 mesas às 07:17 ou com "Métricas do dia" rodando. O Pesquisador fica ativo das 07:40 às 08:00 e mostra o tema se houver tendência. O Produtor cuida dos créditos e da fila. Movimento reduzido: todos na posição de casa, no quadro 0.
- [ ] Testes: `simulação: carteiro pega envelope 15 min antes`; `simulação: nenhum passo cai em tile bloqueado` (10 mil passos de decisões ociosas).
- [ ] Falhar, implementar, passar.
- [ ] **Pronto quando:** no demo dá para ver a entrega e o confete. Commit.

### Tarefa 8: Interface
**Produz:** topo, faixa de alertas, painel "Equipe" (todas as contas e robôs como botões), cartões de detalhe (conta: próximo post, último post e resultado, seguidores e 7 dias, dias de fila, alertas; robô: o que faz e os dados dele), gaveta no celular, seleção ligada entre canvas e painel, balões (no máximo 3, ou 2 no celular), "Agenda de hoje" em raias, região `aria-live` para eventos.
- [ ] Revisão `no-ai-design-slop` (portões compactos e teste de remoção) nos screenshots de 390×844 e 1440×900, claro e escuro; corrigir o que aparecer.
- [ ] Teste manual só com teclado: Tab chega a tudo, Enter abre, Esc fecha e o foco volta.
- [ ] **Pronto quando:** screenshots revisados e teclado ok. Commit.

### Tarefa 9: Modo TV e som
**Produz:** botão e tecla F; tela cheia 16:9; sem gaveta; letras maiores; foco alterna entre as 4 contas a cada 20 s; Wake Lock quando houver. Som desligado por padrão; bipes WebAudio quando um post sai; preferência no `localStorage`.
- [ ] Screenshot 1920×1080 em `?tv=1&demo=1`; conferir a rotação e o som ligado/desligado.
- [ ] **Pronto quando:** layout TV ok e nenhum som sem ser ligado. Commit.

### Tarefa 10: Modo demo e robustez
**Produz:** `dadosDemo(agora)`: post saindo em 3 min com run em andamento, erro, perdido, Pior Pai com 2 dias de fila, relógio parado há 5 h, créditos para 1 vídeo, tendência do dia; depois de 25 s o post vira `postado`. Estados vazios (conta sem post, conta sem métricas). Tudo protegido com `try/catch` por seção.
- [ ] Screenshots do demo com todos os estados visíveis; cenário com `fila.json` sem `posts` e `metricas.json` sem `contas`.
- [ ] **Pronto quando:** nada quebra e o console fica limpo. Commit.

### Tarefa 11: Link no painel
**Arquivos:** `docs/painel.html` (só o link "Escritório" no topo).
- [ ] **Pronto quando:** o diff tem só o link. Commit.

### Tarefa 12: Verificação final e PR
- [ ] Screenshots: 390×844, 1440×900 e TV 1920×1080 (modo TV); claro e escuro; dia e `?hora=21`; demo.
- [ ] Console limpo em todos; abertura < 1 s (`domContentLoaded`); `?teste=1` verde.
- [ ] Push da branch `escritorio-virtual` e PR descrito para a sessão de integração. **Sem merge na main.**
