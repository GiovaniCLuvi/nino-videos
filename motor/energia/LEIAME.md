# Energia (21/12/2026)

Camada que deixa os vídeos do motor agitados como os do Vitinho. DESLIGADA por padrão (21/12: o Gio achou o balanço e o zoom horríveis, dá ânsia). Só liga com `energia: sim`. Não usar câmera nervosa.

Cópia de segurança. Os arquivos em uso ficam em `/mnt/project-files/fabrica/estudio/` (energia.py, base.py, cena.py) e `.../estudio/motor/motor.py`.

Medição (`medir_movimento.py video.mp4`):

| | cortes/min | tela mexendo por quadro | segundos quase parados |
|---|---|---|---|
| Vitinho (5 vídeos) | 28 a 67 | 3,7% a 8% | 1% a 18% |
| Nosso antes (N64, N65) | 14 | 0,8% a 0,9% | 63% |
| N65 com energia | 47 | 6,7% | 7% |

O que faz: troca de enquadramento a cada ~1,2 s no começo de uma palavra (aberto, close no rosto de quem fala, plano médio), zoom lento contínuo, câmera na mão, soco de zoom em cada corte, tremida em palavra com "!", chicote borrado entre frases, bonecos balançando cabeça/tronco/braços e respirando. Placas e onomatopeias ficam fixas na tela; balões de fala acompanham a câmera.

## 21/12, 2ª versão (sem balanço)
- `energia: firme` no cabeçalho: câmera parada, só jump cuts com zoom de corte no rosto (close/médio) a cada ~1,2 s. Sem balanço, sem zoom contínuo, sem tremida, sem chicote.
- Novos no roteiro: `pop=peça@x,y,escala,ini[,fim]` (desenho entra pulando na tela, coordenadas de tela, ini em segundos dentro do plano) e `voa=peça@x0,y0,x1,y1,escala,ini,dur`. `texto` agora aceita `tam=` e `pop=`.
- Peças animadas novas em `motor/pecas/linha.py`: dedo_linha, dedo_linha_some, dedo_linha_grossa, puxa_dedo, linha_corre, relogio_corre, ampulheta, interroga, exclama, coracao_partido, nuvem_balanca, zzz_pula, campainha_toca, numero_conta:TXT.
- Exemplo: `motor/roteiros/N65A-a-linha-do-meu-pai-animado.ep` (2 a 4 planos por frase).

## v4 (21/12): modificadores de plano copiados do Vitinho (decupagem quadro a quadro em pesquisa/vitinho-quadro-a-quadro)
Em qualquer linha `>` de cena (câmera sempre firme):
- `degraus=x,y[,z]` zoom em 3 cortes secos chegando no ponto; `afasta=x,y[,z]` o contrário; `empurra=x,y[,z]` aproximação lenta e reta.
- `circulo=x,y,r[,ini]` círculo vermelho desenhado à mão em volta do detalhe.
- `destaca=x,y,r[,ini]` o resto da tela fica cinza, só o círculo colorido com anel de luz.
- `cinza=1` tela sem cor (tristeza); `escuro=0.5` vinheta escura.
- `flash=x,y[,ini][,s]` estouro de brilho (use em toda transformação). Vários: separar com `;`.
Exemplo completo: motor/roteiros/N65B-a-linha-do-meu-pai-v4.ep (52 cortes/min, Vitinho 55).
