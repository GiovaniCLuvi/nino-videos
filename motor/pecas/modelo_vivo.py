"""MODELO de episodio animado. Copie este arquivo com o nome do episodio, troque os dados do topo e escreva os planos.
Receita completa: motor/COMO-ANIMAR.md. Exemplo inteiro: vivo70c.py (87 planos) + cen70.py (lugares e objetos).
Testar sem renderizar:  cd motor && python3 ferramentas/f3.py modelo_vivo 0 4 /tmp/folha.jpg 3 300"""
from palco import *
import palco as PA, cen70 as S                                                    # S: troque por um arquivo de lugares SO deste episodio
from cen70 import H
from vivo70 import N, LEO, LARA, J                                                # personagens prontos (Nino, Leo, Lara, seu Jorge)

MODULO, SAIDA, IDENT = "modelo_vivo", "MODELO-vivo.ep", "N70V"                    # IDENT = pasta em producao/ com voz.wav e tempos.json
EP = "/mnt/project-files/fabrica/estudio/motor/roteiros/" + SAIDA
C0 = (540, 960, 1.0)


# ------------------------------------------------------------------ 1. LUGAR: uma cor dominante, folga de 300 px dos lados, nada de parede vazia
def cozinha(cr, t, d):
    S.ceu_(cr, "#F7D9A8", "#FBEBCB")
    for i in range(9): rrect(cr, -300 + i * 200, -300, 100, 1750, 0, H("#F3CF95"), stroke=False)
    S.janela(cr, 120, 420, 330, 330, cort="#E2553F")
    rrect(cr, 610, 560, 430, 30, 8, H("#C98F55"), lw=6)
    for i, c in enumerate(("#6BC2B4", "#F2879B", "#F2C230", "#8E7CC9")): rrect(cr, 640 + i * 98, 470, 66, 90, 12, H(c), lw=6)
    S.faixa(cr, 1450, "#C77B58")


# ------------------------------------------------------------------ 2. OBJETO que volta na historia
def pote(cr, x, y, s=1.0, moedas=5):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rrect(cr, -110, -230, 220, 230, 40, H("#CFEAF5"), lw=9)
    for i in range(moedas): circ(cr, -62 + (i % 3) * 62, -38 - 46 * (i // 3), 30, H("#F2C230"), lw=6)
    rrect(cr, -122, -262, 244, 44, 12, H("#E2553F"), lw=8); cr.restore()


# ------------------------------------------------------------------ 3. PLANOS: uma ideia em cada um; tempo no relogio do video
@pl(0.0, "passos:-27@0.05~0.6", clima="dentro", cortes=[(.72, (650, 1210, 1.55))])
def entra():                                                                      # aberto, depois corte seco pra perto (camera parada nos dois)
    a = V(N, ate(120, 480, 0, .7), 1690, 1.15, at((0, P(expr="feliz")), (.72, P(expr="surpreso", bd=30, be=30, amassa=-.08), .1)), olhar=(.8, .1))
    return plano(cen(cozinha, "#7A5A40", .8), [a, lambda cr, t, d: pote(cr, 850, 1480, 1.0)], cam=(540, 1130, 1.05), livre=True)


@pl(1.2, "carimbo:-26@1.45", "campainha:-32@1.47~0.4", clima="dentro")
def mao_no_pote():                                                                # so a mao e o objeto: causa (entra), efeito (moeda pula)
    r = raios("#F2B632", "#FFD977", 540, 900)
    def f(cr, t, d):
        r(cr, t, d); u = t - T(1.45); pote(cr, 540, 1180, 2.2, 5); k = ek(t, 1.22, 1.45); braco_entra(cr, 1240, 1900, 1240 - 620 * k, 1900 - 1330 * k, N["camisa"], N["pele"], 150, .6)
        if u > 0: [circ(cr, 540 + v * u, 560 - (900 + w) * u + 2100 * u * u, 46, H("#F2C230"), lw=8) for v, w in ((-900, 260), (-380, 620), (300, 420), (860, 90))]
    return plano(None, [f, estouro(540, 620, T(1.45), .3, 300)], cam=C0)


@pl(2.0, "ov_pisca:-28@2.2", clima="dentro")
def olho_ve(): return plano(olhao(N, lambda t: (.6 * ek(t, 2.1, 2.2), 0), triste=.1, pisca=T(2.45), reflexo=lambda cr, t: pote(cr, 0, 110, .9)), [], cam=C0)      # um olho so, com o objeto refletido


@pl(2.7, "passos:-26@2.75~0.5", clima="frio")
def pes_fogem():                                                                  # so os pes
    return plano(cen(S.pes, "#6B9A8C", .8), [V(N, ate(420, 700, 2.7, 3.4), 1705, 1.25)] + [poeira_pe(430 + 110 * i, 1712, .05 + .2 * i, 8, 1.5) for i in range(3)], cam=(560, 1655, 3.7))


@pl(3.4, "boing:-28@3.45", clima="dia")
def fala():                                                                       # so aqui a boca mexe: ele fala com quem assiste (fala=True)
    return plano(raios("#43B8E8", "#8FDDF7", 540, 900), [V(N, 540, 860 + 465 * 2.6, 2.6, at((3.4, P(expr="serio")), (3.6, P(expr="feliz", bd=150, ad=20), .14)), fala=True, sombra=False, idle=.3)], cam=C0)


def gera():                                                                       # escreve o .ep: falas do roteiro base + estes planos, com os sons no segundo certo
    PA.grava(MODULO, "N70-quem-deve-anda-de-costas.ep", SAIDA, [("id: N70\n", f"id: {IDENT}\n"), ("saida: N70-", "saida: MODELO-"), ("pecas: encena,natal,linha", "pecas: encena,natal,linha,vivo"), ("energia: firme", "energia: nao\nsoco: nao\nacende: sim\nsom_no_quadro: sim\nvolume: -19")], f"/mnt/project-files/producao/{IDENT}/tempos.json", IDENT)
