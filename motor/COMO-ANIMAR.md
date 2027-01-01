# Como animar um episódio no nível do Vitinho

Receita tirada do estudo quadro a quadro de "A cidade das trocas" (o vídeo mais curtido dele, guardado em `/mnt/project-files/analise-vitinho/quadro-a-quadro/a-cidade-das-trocas.mp4`) e do episódio modelo **N70V3 "Quem deve anda de costas"**. Leia inteiro antes de animar qualquer episódio novo do Nino. O exemplo vivo de cada regra está em `pecas/vivo70c.py` (as cenas) e `pecas/cen70.py` (os lugares e objetos).

Para começar rápido: copie `pecas/modelo_vivo.py`, troque o ID e escreva os planos.

## 1. As metas (medir sempre)

| O que | Vitinho | Nino antigo | N70V3 | Meta |
|---|---|---|---|---|
| trocas de imagem por minuto | 82 | 48 | 112 | 82 ou mais |
| tela que muda por quadro (mediana) | 5,9% | 4,5% | 6,8% | 5 a 8% |
| quadros quase parados | 2,1% | 8,2% | 1,9% | até 3% |
| lugares diferentes em 70 s | uns 25 | uns 8 | mais de 30 | 25 ou mais |
| volume (LUFS) | -19,5 | -21,3 | -19 | **-14** no `-leve.mp4` |
| cor (saturação / contraste) | .27 / 44 | .46 / 54 | .34 / 45 | **.37 / 45 ou mais**, viva como o Nino antigo (seção 14) |

## 2. As regras de cena

1. **Uma ideia por plano.** Um corte a cada 0,7 s em média. Cada frase ganha de 4 a 7 planos, e cada pedaço da frase (3 ou 4 palavras) ganha o seu.
2. **O que a voz fala aparece na tela**, na mesma hora da palavra. "Bati na parede" = parede, batida, marca do corpo na parede.
3. **Ação em cadeia:** causa, efeito, reação. Cada pedaço dura de 0,2 a 0,4 s. Quem não está agindo fica quase parado, só respira e pisca.
4. **Lugar próprio da história.** Nada de cenário genérico repetido: cada frase muda de lugar ou de tamanho de plano. Uma cor dominante por lugar, fundo com traço fino e claro.
5. **Objeto próprio da história.** Invente 3 ou 4 objetos que voltam no vídeo (no N70: o espelhinho de mão, a foto rasgada, o fusca, a gangorra). Plante no começo e resolva no fim.
6. **Piada visual em toda frase séria.** As pantufas saem andando sozinhas, a placa pula de 50 m para 900 km, a árvore cresce enquanto ele demora, a placa "Rua da Amizade" entorta quando os irmãos batem a janela, a fumaça de cada casa vai para um lado.
7. **Alterne os tamanhos:** aberto, médio, close do rosto, um olho só, só os pés, só a mão, visto de cima, por cima do ombro, tela dividida, silhueta, dentro do espelho. Dois planos seguidos nunca com o mesmo tamanho.
8. **Câmera parada.** Nunca balança, desliza nem treme (dá enjoo no Gio). Para aproximar: corte seco, ou 2 a 3 cortes seguidos cada vez mais perto. Quem se mexe é o desenho.
9. **Boca só mexe em quem fala** (Nino olhando pra câmera, ou o personagem dono da frase entre aspas). Abre uma vez por sílaba forte, segura a forma e fecha nas pausas.
10. **Cada batida tem som no mesmo quadro** (`som_no_quadro: sim`). Música uns 23 dB abaixo da voz, efeito sempre abaixo da voz enquanto alguém fala.
11. **Nenhum cenário pobre.** Se sobra parede, chão ou céu liso, falta coisa da história ali: número na porta, vaso, telha, sombra, placa, gente na janela. Rode `ferramentas/vazio.py` e enriqueça os cenários do topo da lista (close de olho, boca e silhueta podem ser lisos).
12. **As datas batem.** Quem tinha 10 anos em 1986 aparece criança, jovem, grisalho e velho conforme o ano que está na tela.

## 3. O banco de ideias (escolha uma por plano)

| Ideia | Quando usar | Ferramenta (em `palco.py`) |
|---|---|---|
| braço entra pela borda e faz a ação | listas, objetos, escrever, carimbar | `braco_entra` |
| um olho gigante com o reflexo dentro | culpa, lembrança, choro | `olhao(..., reflexo=)` |
| só a boca, com a palavra saindo em letras | palavra forte, nome dito | `bocao` |
| fundo de raios | virada, vitória, objeto importante | `raios`, `estouro`, `papelada` |
| tela dividida | dois personagens fazendo igual | `divide` |
| silhueta, depois a cor volta | revelar quem é | `silhueta(ator, cor, k)` |
| todo mundo cinza, um colorido | solidão, destaque (no lugar do círculo vermelho) | `cinzento` |
| a cor nasce de um ponto e toma a tela | perdão, solução | `iris(cena_a, cena_b, ...)` |
| girar feito pião | virar, transformar | `girando` |
| batida | impacto | `pancada`, `riscos`, `poeira_pe` |
| visto de cima | encontro na rua | `cen70.de_cima` |
| estrada que some no horizonte com tudo o que passou | "o que deixou pra trás" | `cen70.estrada` |
| chão que estica | "fica mais longe" | `cen70.amarelinha` |
| dia e noite passando, árvore crescendo | "demorou" | `cen70.passa_dia(vel, cresce=)` |
| contador de anos rolando e os personagens envelhecendo | "quarenta anos" | `quarenta_anos` em `vivo70c.py` |
| objeto vazio | falta de alguém | assento vazio, retrato faltando na parede |
| reencontro com todos no fim | última cena | `multidao`, atores já vistos |

## 4. Enquadramento (tela 1080 x 1920)

- A legenda ocupa y 1380 a 1490. **Rosto e objeto principal acima de y 1360.**
- O selo "REGRA Nº" fica em y 195 a 270 até 2,2 s (`regra_ate`).
- `cam=(x, y, z)`: ponto do cenário que fica no centro da tela, e o zoom. Na tela: `540 + (X - x) * z`, `960 + (Y - y) * z`.
- Rosto do boneco: `y_pes - 610 * s` (adulto) ou `y_pes - 465 * s` (criança). Meia cabeça: 124·s adulto, 130·s criança, mais uns 35·s de cabelo.
- `plano(..., livre=True)` deixa a câmera passar da borda do cenário. Sem isso ela trava e empurra o assunto para baixo da legenda. Os lugares precisam ter uns 300 px de folga dos lados e em cima.
- Dois adultos lado a lado sem tampar rosto: pelo menos 260·s entre eles.
- Perspectiva de verdade: tamanho e posição caem com `1 / (1 + distância)`, tudo na mesma conta (estrada, árvores, faixas da grama).

## 5. O boneco (o que ele sabe fazer)

- `V(L, x, y, s, pose, ...)`: respira, pisca, olha em volta. Se `x` muda, ele anda sem escorregar.
- **Vira de lado sozinho** quando anda ou olha para o lado. Para mandar: `giro=0` (de frente) a `giro=.95` (três quartos). `giro_c` é só o corpo. `vira=-1` espelha.
- Andar de costas: `andar=lambda t, d: -t * 3 - .01` com o olhar para o lado de onde veio. De costas para a câmera: `costas=True`.
- `at((t, POSE), (t, POSE, duração))`: trilha de poses no relógio do vídeo. Comece com a antecipação (encolhe) e só então a ação.
- Expressões: neutro feliz riso triste choro medo surpreso bravo pensativo vergonha calmo sono serio aliviado.
- **Mão que alcança objeto:** `alcance(L, s, x, y, lado)` devolve os ângulos do braço para a mão cair em (x, y). Objeto preso na mão: `mao_d=` / `mao_e=` ou `mao(cr, lado)`. Nunca chute o ângulo.
- **Ator criado dentro da função de cada quadro precisa de `sem=` fixo**, senão a piscada sorteia de novo e o olho treme.
- Mulher sempre com cílios, brinco e cabelo comprido ou preso. Adulto com `adulto=True` (corpo maior, cabeça proporcional).

## 6. O cabeçalho do roteiro (.ep)

```
pecas: encena,natal,linha,vivo
energia: nao          (nada de zoom contínuo)
soco: nao             (nada de tranco na câmera a cada corte)
acende: sim           (a palavra falada acende na legenda)
regra_ate: 2.2        (segundo em que o selo da regra sai)
som_no_quadro: sim    (cada efeito é adiantado para a batida cair no quadro marcado)
volume: -19           (LUFS da mixagem; o acabamento sobe o -leve para -14)
```

Som de um plano: `"nome:ganho@segundo~duração"`, por exemplo `"bate_porta:-26@48.98"`. Os nomes estão em `CATALOGO.md`.

## 7. Passo a passo

1. **Tempos:** `producao/<ID>/tempos.json` tem o segundo de cada palavra. Tudo no roteiro usa o segundo do vídeo.
2. **Lista de planos:** para cada frase, de 4 a 7 planos com palavra, lugar, ação em cadeia, objeto e som. Conferir se nenhum lugar se repete em seguida.
3. **Lugares e objetos primeiro**, num arquivo só do episódio (modelo: `pecas/cen70.py`), de 20 a 30 funções. Olhar uma folha com todos antes de animar.
4. **Cenas:** um arquivo por episódio (modelo: `pecas/vivo70c.py`), com `from palco import *`. Cada plano é uma função com `@pl(inicio, "som:ganho@segundo", clima=, cortes=[(segundo, camera)])`.
5. **Olhar em folhas** logo depois de escrever cada frase: `python3 ferramentas/f3.py MODULO t0 t1 folha.jpg 3 300`.
6. **Gerar e renderizar:** `gera()` escreve o `.ep`; depois `python3 motor.py checar X.ep` e `python3 motor.py render X.ep` (uns 3 minutos). **Um render por vez.** Esvaziar antes e ler depois `producao/<ID>/erros_render.log`: o motor engole erro de desenho em silêncio, e o log precisa terminar vazio.
7. **Três rodadas** antes de mostrar (seção 8).

## 8. As três rodadas (não mostrar ao Gio antes disso)

**Rodada 1, números e lado a lado**
- `ferramentas/mov.py video.mp4`: cortes, movimento e quadros parados. Comparar com a tabela da seção 1.
- `ferramentas/quieto.py video.mp4 MODULO roteiro.ep`: quais planos estão parados demais.
- `ferramentas/olhar.py novo.mp4 vitinho.mp4`: cor, brilho, contraste e detalhe.
- `ferramentas/comparar.sh antigo novo vitinho saida.mp4`: as três colunas.

**Rodada 2, olho de diretor**
- `ferramentas/meio.py video.mp4 MODULO pasta`: um quadro de cada imagem do vídeo, 15 por folha. Em cada uma: a ideia se entende sem som? tem rosto tampado? alguém cortado? algo debaixo da legenda? mão longe do objeto? o objeto falado aparece?
- `ferramentas/vazio.py video.mp4 MODULO`: cenários mais pobres, para enriquecer.
- `ferramentas/stems.py roteiro.ep`: onde um efeito está cobrindo a voz.

**Rodada 3, quadro a quadro**
- `ferramentas/tira.sh video t0 duração .1 10 3 190 folha.jpg`: o vídeo inteiro a 10 quadros por segundo, em pedaços de 3 s. Boca, piscada, pé, batida, som.
- `ferramentas/pulo1.py video.mp4`: defeito de um quadro só (tela preta, objeto que pula).

Se em qualquer rodada aparecer algo em que o Vitinho ganha, **conserte e rode de novo**. Nunca entregar o vídeo com uma lista do que ainda falta.

## 9. Erros que já aconteceram (e o conserto)

- Boca abrindo e fechando o tempo todo parece defeito. Só na fala, com formas seguradas.
- Todo mundo pulando ao mesmo tempo cansa e ninguém sabe para onde olhar.
- Bonecos sempre de frente: ninguém entende quem anda de costas. Use o giro.
- Som atrasado: arquivo de som com começo lento (vento, corte) batia até 1,6 s depois. `som_no_quadro: sim` resolve.
- Efeito tão alto quanto a voz (choro, risada, porta): baixar para -25 dB ou menos quando alguém fala.
- Quadro preto solto: `max()` numa lista vazia dentro do desenho. O `erros_render.log` mostra.
- Sombra ou noite pintada com retângulo deixa uma faixa reta no céu. Pintar só o chão e os morros, e os objetos inteiros com `cr.mask`.
- Texto encostando na borda da placa: conferir em tamanho grande.
- Cenário de um episódio usado em outro é o que deixava os vídeos com cara de repetido.
- Proibido: círculo vermelho de destaque, balanço de câmera, "me conta nos comentários" na tela, gente na frente da placa da padaria.

## 10. Lições dos episódios N61, N67 e N68

**O que o Gio falou do N70 aprovado: "ainda acho que tem uma cena ou outra sem sentido".** Regra que saiu daí: cada imagem mostra as palavras que estão sendo ditas, e quem nunca viu a história entende na primeira olhada. Nada de piada solta. Saíram do N70, por exemplo, as pantufas andando sozinhas, o skate, o semáforo, o esqueleto, o pombo com sanduíche e o pato de borracha.

- **Primeiro plano da frase = tempo do corte.** Ele começa no `corte` da frase em `tempos.json` (no máximo 0,03 s depois). Se passar, o motor segura a imagem anterior e avisa "continua…".
- **Plano parado ganha movimento com motivo físico:** a esponja esfregando, o vapor, a respiração embaçando o vidro, o ponteiro tremendo. Nunca um enfeite mexendo por mexer.
- **Suor e lágrima em forma de gota** (`gotas`, já corrigido em `palco.py`). Bolinha azul parece bolha de sabão.
- **Mão segurando papel** = manga, punho e polegar por cima do papel. Papel colado na mão parece flutuar.
- **Poeira e papel voando se desenham antes das pessoas**, para não tampar rosto.
- **Boneco gigante** (só o pé, só o joelho): envolva em `fininho(q, .42)`, senão o contorno fica grosso demais. Mão gigante: `maozona`, com `rot=2.6` para o braço vir de baixo e da direita.
- **Tela dividida:** cada metade centraliza o assunto no meio dela, não no meio da tela.
- **Texto em placa, balão e etiqueta:** conferir a largura em tamanho grande; precisa sobrar uns 8% de cada lado.
- **Efeito sonoro embaixo da voz:** rodar `ferramentas/stems.py` depois do primeiro render e baixar todo efeito que passe da voz enquanto alguém fala.
- **Um arquivo de cenas nunca importa o de outro episódio** (`vivo61` dentro do `vivo67`): os planos do outro entram na fila.
- **Prévias em paralelo:** quando o módulo mudou, rodar uma prévia sozinha primeiro (ela regrava o `.ep`) e só depois as outras juntas.

## 11. Lições dos episódios N61 (correção), N69, N71 e N72

- **Mão apontando é sempre com o indicador.** Em `maozona`, `dedos=(indicador, médio, anelar, mindinho)`: o índice 0 fica do lado do polegar. Esticar só o índice 1 é o dedo do meio (aconteceu no N61 e foi trocado no dia do post). Use `dedos=(1.45, .08, .05, .05), leque=(0, .02, .05, .10)` e ande com a mão uns `93·s` para o indicador cair no alvo.
- **Areia, água e pó escorrendo:** fio de beirada irregular com contorno na cor do próprio material (marrom para areia). Contorno preto reto parece tábua ou perna de mesa. Modelo: `cen72.escorre72`.
- **Ninguém começa um plano de olho fechado.** Não pisque antes de 0,32 s do plano.
- **`a.cabeca()` não conta o `agacha`:** some o desconto na mão quando o objeto vai preso na cabeça de quem está sentado.
- **Boca só na fala:** se o plano mistura narração e fala do personagem, `fala=1.0 * (t > T(x))`.
- **Close que anda:** depois de escolher a câmera, conte `960 + (topo da cabeça - y) * z`. Se der menos de 60, a cabeça encosta em cima.
- **Quem abraça de costas não pode ter cabelo branco** quando o abraçado tem barba ou bigode branco: vira uma barba gigante.
- **Tempo da voz se mede, não se adivinha:** `ferramentas/escuta.py ID --grava` (compara com a voz do Jonas). Os tempos antigos erravam até 7 s.
- **Episódio sem voz ainda:** `ferramentas/rascunha_voz.py roteiro.ep ID` faz os tempos de rascunho com o ritmo real do Jonas (acerta o total em uns 3 s). Anima em cima deles e, quando a voz chegar, `escuta.py` + `reloja2.py` passam os planos para o tempo certo.

## 12. Lições dos episódios N73 a N76 (animados antes de ter voz)

- **Render sem voz:** `ferramentas/mudo.py ID` grava uma narração calada do tamanho certo. O `som.py` percebe a voz calada, não tenta normalizar e deixa o volume em -25 LUFS. Quando a voz chegar, é só trocar o `narracao.wav`.
- **Espaço entre trocas de imagem:** `ferramentas/vaos2.py vivoNN .72 <segundos>` conta também os cortes feitos dentro da cena (`if t < T(x) - 1e-3`). Deixar no máximo 0,72 s sem trocar de imagem.
- **Medir só depois do fim do render.** O `rend_*.txt` termina em "== erros". Antes disso o arquivo leve ainda é o antigo.
- **Movimento sem mexer na câmera:** raios girando (`gira` de .4 a .6, com contraste), nuvens e pássaros sempre andando, toldo, roupa no varal, fumaça, carga balançando no passo. Foto parada de verdade conta como quadro congelado: ponha algo andando na frente.
- **Carga em cima da cabeça:** `cabeca()` não conta `agacha`, `pulo` nem `inclina`. Use `alto76(v, t, d)` (em `vivo76.py`), que conta agacha e pulo. O campo `alcance=1.4` a `2.2` na pose estica os braços até a carga.
- **Coisa na mão perto do rosto:** faça a conta antes. Meia cabeça = 130·s (criança) ou 124·s (adulto). A borda do objeto tem de ficar fora disso.
- **Mão levantada tampa boca e olho.** Braço esticado por ângulo (`be`/`bd`) é mais seguro que `alcance()` perto do rosto. Dedo na boca: mão em (26·s, -328·s).
- **Gotas de suor:** use `suor(v)` (dos dois lados). `gotas()` no alto da cabeça parece flor azul no cabelo.
- **Continuidade da carga:** se a pessoa aparece carregando dez coisas no plano aberto, o close dela também mostra as coisas. Desenhe a pessoa com a carga numa função só (`mae_` em `vivo76.py`) e mude só o tamanho.
- **Construção que alguém carrega precisa de correia e balanço**, senão parece um prédio lá atrás.
- **Grito com barba:** `grito76` pinta em volta da boca com a cor da barba.
- **Pose repetida:** as poses são dicionários com todas as chaves. Escreva `P(**dict(CINTURA, expr="riso"))` ou `apt_(150, 1, be=24)`. Chave repetida dá erro e o desenho some.
- **Pegadinhas do Python daqui:** `from cenNN import *` não traz nome que começa com `_`; `corda()` só aceita cor em texto (`"#8A5238"`); no olho gigante (`olhao`) o reflexo recebe só `(cr, t)`; `chuta=(lado, dx, dy)`.
- **Letra Q em palavra grande:** a letra seguinte tampa o rabinho dela e vira "O". Conferir a palavra em tamanho grande.
- **Sombra gigante** cobrindo gente: escureça a tela toda de uma vez ou use o desenho da coisa. Faixa reta parece defeito.
- **Coisa pesada caindo cai do lado da pessoa, nunca em cima de criança.** O piano que esmagava o menino ficava estranho; caindo ao lado dele, com ele pulando de susto, a cena se explica sozinha.
- **Olhar o vídeo em três pontos de cada cena:** `meio.py` com 0.12, 0.45 e 0.85. O começo da cena mostra legenda em cima de rosto e desenho que ainda não chegou no lugar.
- **No corte para perto, refaça a conta da legenda** (ela ocupa y 1380 a 1490). O que a voz cita naquela hora (a nota 10 da prova, a palavra da etiqueta, os olhos de quem está triste) tem de cair acima de y 1360. Quase sempre basta somar 80 a 120 no segundo número da câmera do corte.
- **Contagem que passa rápido:** o último número é o que a voz diz. Ele entra junto com a palavra e fica até ela acabar. No N67 a placa parava em 2020 enquanto a voz dizia "dois mil e dezenove".

## 13. Quando a voz chegar num episódio que já está animado

Feito nos N73 a N76 em 31/12: uns 30 minutos por episódio, sem mexer em desenho.

1. `python3 motor.py texto roteiros/X.base.ep` dá o texto. Gerar a voz do Jonas uma vez só (cerca de 530 créditos) e baixar o mp3.
2. `python3 ferramentas/voz.py ID X.base.ep voz.mp3` faz o resto do áudio: acha as palavras na voz crua, corta as pausas, acelera, mede de novo e grava o `tempos.json`. O tempo de rascunho fica guardado em `tempos_antigo.json`. O fim tem de dizer "frases OK" e a diferença mediana tem de ser de poucos milissegundos.
3. Guardar uma cópia do `pecas/vivoNN.py` antes de mexer. `ferramentas/reloja2.py vivoNN ID plano.json` (plano vazio: `{"fora":[],"cenas":{},"corta":{}}`) passa as cenas para o tempo novo. Rodar sempre a partir da cópia de rascunho, nunca duas vezes em cima do mesmo arquivo. Depois `encosta.py vivoNN ID` e `fora.py vivoNN`.
4. `ferramentas/invertidos.py vivoNN.py` tem de dar 0, e `ferramentas/esquecidos.py copia.py vivoNN.py` mostra tempo que ficou no valor do rascunho. No N76 o lençol da balança subia em vez de cair e a mão saía da boca em vez de tapar, porque só o fim do movimento não tinha andado. Nenhuma folha mostra isso sozinha: a cena parece certa e conta a história ao contrário. Tempo escrito sem o zero (`.50`), no primeiro segundo, também não anda.
   `ferramentas/trocados.py copia.py vivoNN.py` mostra os números trocados que talvez não sejam tempo. Ler um por um: fase de seno (3.14, 6.28, 9.42), escala 1.0 e número inteiro (`48`) já enganaram.
5. `ferramentas/duracoes.py copia.py vivoNN.py 1.25 TOTAL` mostra as cenas que esticaram ou encolheram. Cena parada por mais de .80 s ganha um corte novo de perto. Contagem com passo fixo dentro da cena (1, 2, 3, 4, 5) não anda com o reloja2: acertar à mão com a palavra, e o som junto.
6. `ferramentas/tres.py vivoNN TOTAL` dá os tempos do meio de cada imagem. Fazer a prévia (`previa.sh`, a pasta tem de existir) só das cenas mexidas.
7. No corte de perto, plaquinha e rosto descem para cima da legenda (y 1380 a 1490). Subir o segundo número da câmera levanta o desenho.
8. `ferramentas/gera.sh vivoNN`, `vaos2.py`, um render (`rend.sh`), `meio.py` (com o caminho inteiro do vídeo, senão sai vazio), `retile.py pasta` (junta tudo em folhas menores), `mov.py`, `quieto.py` e o `robo/revisor.py`. Olhar todas as folhas (0.12 e 0.85) antes de pôr na fila.
9. Na fila: copiar o `-leve.mp4` para `videos/motor/` do repositório, pôr o item em `agenda/fila.json` e rodar `ferramentas/falas.py ID vivoNN nome-do-video repo`, que grava o que é dito e o que aparece em cada frase. O robô usa isso para dizer em que frase o público sai.

## Capa do Instagram (01/01/2027)
Todo episodio do Nino sai com capa. Ver capas/LEIAME.md: por a cena em capas/cenas_capa.py ANTES de rodar ferramentas/poe.py.

## 14. Cor e volume: nada apagado, nada baixo (Gio, 01/01/2027)

O Gio viu o N61 no TikTok e achou "meio apagado, com pouca saturação", e a voz baixa. Ele tinha razão na cor: copiamos do Vitinho também o que não era para copiar. O estilo novo pintava um véu creme no fundo, uma claridade amarela por cima de tudo e uma borda escura. O N61 perdeu 18% da cor em relação à versão antiga e o N67 perdeu 30%.

- **A cor do Nino é viva**, contorno quase preto, cor chapada forte. Do Vitinho vêm o ritmo e a animação, não a cor.
- `vivo.py`: `ar()` e `luz()` agora são quase transparentes. Não aumentar. Cena triste ou de noite muda a cor da própria cena, não põe véu.
- O `-leve.mp4` sai do `ferramentas/acaba.sh`, chamado sozinho pelo `motor.py render` quando o roteiro tem `volume:`. Ele sobe a saturação em 25%, marca a cor como bt709 (sem a marca, cada celular adivinha) e leva o som a -14 LUFS com pico em -1,5. No roteiro dá para mudar com `cor: 1.25` e `mestre: -14`. Episódio sem voz fica em -25.
- `ferramentas/cor.py video...` mede tudo em uma linha. Metas: croma 68 a 86, saturação 37 ou mais, p5 (o escuro) até 50, -14 LUFS. Abaixo disso, não vai para a fila.
- Para comparar, as contas Cidade e Roça já saem em -14. O Nino saía em -19.
