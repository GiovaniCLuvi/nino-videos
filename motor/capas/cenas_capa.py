"""Uma funcao por capa. Chave = numero do episodio."""
from capa import *


def n61(cr):
    """a mae bate no teto, o pai cabe na cabeca do Nino, e o CRESCE cresce."""
    import vivo61 as Z; S = Z.S
    cr.save(); cr.translate(150, 130); cen(lambda c, t, d: S.sala12(c, t, d, racha=1.0, sofa=False), "#8A5A3E", .74)(cr, 0, 1)
    riscos(540, 335, -.1, .30, 13, 250, 430, (1, 1, 1), 22)(cr, 0, 1); cr.restore()
    V(Z.MAE, 690, 1830, 1.80, P(be=118, bd=118, ae=74, ad=74, expr="tonto"), idle=0, anda=False).desenhar(cr, 0, 1)
    for i, (x, y) in enumerate(((430, 500), (500, 560), (405, 590), (905, 515), (960, 570), (890, 600), (1010, 500))): circ(cr, x, y, 17 - 3 * (i % 3), H("#FFF6E4"), lw=6)
    V(Z.N, 245, 1700, 1.32, P(bd=20, be=20, expr="surpreso", olhar=(.7, -.8)), vira=1, idle=0, anda=False).desenhar(cr, 0, 1)
    V(Z.PAI, 235, 905, .50, P(be=150, bd=150, ae=-14, ad=-14, expr="riso"), idle=0, anda=False, sombra=False).desenhar(cr, 0, 1)
    degrade(cr)
    letreiro(cr, "QUEM GANHA MAIS", 540, 1345, 102, BRANCO, 30)
    letreiro(cr, "CRESCE", 540, 1640, [165, 198, 232, 268, 302, 336], AMARELO, 36)
    etiqueta(cr, 58)


CENAS = {
    "N61": n61,
    "N67": capa("N67", 61, 6.0, "PROMESSA AMARRADA", "NO PÉ", 260, sobe=46, cx=540, cy=1110, z=1.0),
    "N68": capa("N68", 62, 53.5, "QUANDO A MÃE FALA O", "NOME INTEIRO", 200, cx=500, cy=880, z=1.12),
    "N69": capa("N69", 63, 29.3, "A BATERIA DA MINHA MÃE", "ACABOU", 290),
    "N70": capa("N70", 64, 5.0, "ELE ANDA FAZ 40 ANOS", "DE COSTAS", 220, cx=600, cy=1040, z=1.08),
    "N71": capa("N71", 65, 49.6, "O FILHO PREFERIDO", "BRILHA", 290),
    "N72": capa("N72", 66, 5.5, "O ABRAÇO QUE VIROU", "PEDRA", 310, cor=H("#C9CCD6"), cy=860),
    "N73": capa("N73", 67, 18.5, "A ETIQUETA QUE", "EU NÃO TENHO", 200, tam1=118, cx=500, cy=1010, z=1.0),
    "N74": capa("N74", 68, 24.5, "MEU PAI PASSOU O ANO", "BEGE", 330, cor=H("#E8D3A6"), cy=960, z=1.15),
    "N75": capa("N75", 69, 55.5, "QUEM LEVANTA A PAREDE", "MANDA", 290),
    "N76": capa("N76", 70, 30.5, "O PESO QUE NINGUÉM", "ME CONTOU", 220, cx=560, cy=1120, z=1.15),
}
