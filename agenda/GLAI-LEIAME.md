# Robô de postagem do Instagram da Glai (@glai.ia)

Documento de passagem para o projeto da Glai. Quem ler isto (pessoa ou Claude) consegue agendar posts no @glai.ia sem precisar de mais nada.

## Como funciona, em uma frase
Um robô no GitHub (repositório `GiovaniCLuvi/nino-videos`, o mesmo do Nino) olha a agenda `agenda/fila.json` a cada 15 minutos e publica no Instagram o que estiver na hora. Ele já está conectado ao @glai.ia desde 16/12/2026.

## O que o projeto da Glai precisa
1. **Acesso ao repositório** `GiovaniCLuvi/nino-videos` (adicionar o repo nas configurações do projeto da Glai, aba de repositórios). O GitHub do Gio já tem o app do Claude instalado nele.
2. **Os arquivos** (fotos e vídeos) num endereço público. O jeito que já funciona: salvar o arquivo no próprio repositório, numa pasta `glai/` na branch `main`, e usar o link "raw":
   `https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/glai/NOME-DO-ARQUIVO.jpg`
3. **Uma linha na agenda** para cada post (formato abaixo), enviada por PR e com merge na `main`. O Gio liberou merge sem pedir permissão.

## Formato de um post da Glai em `agenda/fila.json`
Os posts ficam na lista `"posts"`. O campo que manda para a Glai é **`"instagram_conta": "glai.ia"`**. Sem ele, o post vai para o Nino.

Reel (vídeo):
```json
{
  "id": "glai-001-nome-curto",
  "quando": "2026-12-20T12:00:00-03:00",
  "instagram_conta": "glai.ia",
  "video": "https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/glai/001.mp4",
  "titulo": "Nome interno do post",
  "legenda": "Texto da legenda com #hashtags",
  "comentario": "Primeiro comentário (opcional)",
  "redes": {"instagram": {"status": "pendente"}}
}
```

Foto única: troque `"video"` por `"imagem": "https://.../glai/002.jpg"`.

Carrossel (2 a 10 itens, fotos e/ou vídeos): troque `"video"` por
`"midias": ["https://.../glai/003-1.jpg", "https://.../glai/003-2.jpg", "https://.../glai/003-3.mp4"]`.

Regras importantes:
- `quando` sempre com `-03:00` (horário de Brasília).
- `redes` só com `instagram` (a Glai não tem TikTok/YouTube no robô).
- `id` único (nunca repetir).
- Se o robô não conseguir postar até 3 horas depois do horário, marca como `perdido`.

## Regras do Instagram para os arquivos
- **Foto: só JPEG (.jpg)**. PNG é recusado. Proporção entre 4:5 (1080x1350) e 1.91:1; quadrado 1080x1080 funciona.
- **Reel: MP4 (H.264 + AAC)**, vertical 9:16 (1080x1920), de 3 s a 15 min, até 300 MB (prefira menos de 100 MB por causa do GitHub).
- Legenda até 2.200 caracteres, no máximo 30 hashtags.
- Limite da Meta: 50 posts por dia por conta (sobra muito).

## Como saber se postou
Depois do horário, o post na agenda muda de `"pendente"` para `"postado"` e ganha o link do post. Se der problema, fica `"erro"` com o motivo (o robô tenta 3 vezes).
Painel com tudo agendado e os números: https://giovanicluvi.github.io/nino-videos/painel.html (botão "Glai").
As métricas do @glai.ia são puxadas 1 vez por dia, de manhã, em `dados/metricas.json` (campo `contas_instagram` > `glai.ia`).

## Se a conexão cair (raro)
O acesso não vence sozinho (é token de Página do Facebook). Só cai se alguém tirar o acesso do app "Robo Nino" no Facebook do Gio, ou mudar a senha do Facebook.
Para reconectar: abrir https://giovanicluvi.github.io/nino-videos/conectar.html > Instagram > entrar com o Facebook do Gio > **Editar configurações** e marcar:
- Páginas: **Nino Histórias** e **Glai IA**
- Empresas: **Glai | Automação com IA** (sem isso o @glai.ia não aparece)
- Contas do Instagram: **nino.historia** e **glai.ia**

Depois copiar o código e rodar o fluxo "Conectar uma rede" no GitHub (Actions), escolhendo `instagram`. Desmarcar o Nino faz o Nino parar de postar.

## O que NÃO mexer
- `robo/cofre.json` (acessos criptografados), `.github/workflows/`, `robo/*.py`: é o motor do Nino também.
- Posts sem `"instagram_conta": "glai.ia"` são do Nino e de outras contas. Não editar.
