"""Cenarios novos dos 10 videos restantes (hospital, garagem, vila, escola, quintal). Registra em fundos.REG/POS."""
import math
import fundos as F
from fundos import *  # noqa
from fundos import W, H, est, P, comodo, cama, tv, mesa, cadeira, estante, maquina, bancada_lab, lampada_teto, janela_noite
from estilo import forma, traco, ret, circulo, elipse, chapado, grad_v, brilho, texto, C, mix, escuro, claro


def piso_ladrilho(cr, y0, c1="#E3EEF2", c2="#CFE0E8"):
    y0 -= 30
    chapado(cr, 0, y0, W, H - y0, C(c1))
    y = y0; r = 0
    while y < H:
        h = 46 + (y - y0) * 0.22
        w = h * 1.6
        x = -(r % 2) * w / 2
        while x < W:
            ret(cr, x + 2, y + 2, w - 4, h - 4, c1 if (int(x / w) + r) % 2 else c2, lw=2.2, amp=0.6)
            x += w
        y += h; r += 1


def cruz(cr, x, y, r=60):
    circulo(cr, x, y, r, "#FFFFFF")
    ret(cr, x - r * 0.18, y - r * 0.62, r * 0.36, r * 1.24, "#E2553F", lw=0)
    ret(cr, x - r * 0.62, y - r * 0.18, r * 1.24, r * 0.36, "#E2553F", lw=0)


def hospital_corredor(cr):
    est.semente(201)
    chapado(cr, 0, 0, W, 1400, C("#E6F5F0"))
    chapado(cr, 0, 980, W, 420, C("#9ED9C8"))
    traco(cr, [(0, 975), (W, 975)], 16, "#F7F2E6", 0.3)
    porta(cr, 70, 760, 280, 640, "#7FB3E6", numero="7")
    porta(cr, 730, 760, 280, 640, "#F2A65A", numero="8")
    cruz(cr, 540, 420, 80)
    texto(cr, "PEDIATRIA", 540, 580, 54, "#3E7F8A")
    for x in (220, 860):
        lampada_teto(cr, x, 0, 60)
    ret(cr, 400, 1240, 280, 30, "#5E8CC9", r=8)
    for bx in (420, 640):
        ret(cr, bx, 1270, 20, 120, "#4A5878", lw=4)
    rodape(cr, 1400, "#6FA8A0", 30)
    piso_ladrilho(cr, 1430)


def hospital_quarto(cr):
    est.semente(202)
    papel_listrado(cr, 0, 0, W, 1400, "#D6EEF8", "#C9E6F4", 52)
    janela(cr, 600, 230, 340, 340, cortina="#7FC97F", moldura="#F7EEDC")
    # desenhos de crianca na parede
    for i, (x, y, c) in enumerate([(90, 250, "#FFF3A8"), (300, 320, "#FFFFFF"), (130, 520, "#FFD8E4")]):
        ret(cr, x, y, 170, 140, c, lw=4)
        if i == 0:
            circulo(cr, x + 60, y + 60, 30, "#F7C948", 3)
        elif i == 1:
            forma(cr, [(x + 40, y + 110), (x + 40, y + 60), (x + 85, y + 25), (x + 130, y + 60), (x + 130, y + 110)], "#E98A7A", 3)
        else:
            traco(cr, [(x + 30, y + 100), (x + 70, y + 40), (x + 110, y + 90), (x + 140, y + 50)], 6, "#4FA3E3", 0.5)
    # cabeceira da cama hospitalar
    ret(cr, 170, 900, 44, 500, "#9FB4C8", r=10)
    ret(cr, 150, 880, 84, 30, "#8AA0B6", r=8)
    # suporte de soro
    traco(cr, [(990, 560), (990, 1390)], 10, "#8AA0B6", 0.2)
    traco(cr, [(930, 580), (1050, 580)], 8, "#8AA0B6", 0.2)
    ret(cr, 950, 590, 70, 120, "#DDF0FF", r=16)
    traco(cr, [(985, 710), (985, 900), (900, 1000)], 4, "#99AABB", 0.5)
    ret(cr, 950, 1380, 80, 20, "#6E7F94", r=6)
    # monitor
    ret(cr, 740, 700, 200, 160, "#3C4A5E", r=14)
    ret(cr, 756, 716, 168, 110, "#1E2A3A", r=8, lw=3)
    traco(cr, [(764, 780), (800, 780), (815, 740), (830, 810), (845, 770), (916, 770)], 4, "#6FDB6F", 0)
    P.placa(cr, "8", 540, 120, 60, "#F28C38")
    rodape(cr, 1400, "#8AA0B6", 30)
    piso_ladrilho(cr, 1430, "#EAF2F6", "#D6E4EC")


def hospital_raiox(cr):
    est.semente(203)
    chapado(cr, 0, 0, W, 1400, C("#33406A"))
    chapado(cr, 0, 1000, W, 400, C("#2A355A"))
    ret(cr, 170, 250, 740, 700, "#C9D3DE", r=18)
    ret(cr, 200, 280, 680, 640, "#EAF7FF", r=8, lw=4)
    brilho(cr, 540, 600, 520, "#DDF4FF", 0.35)
    # maquina
    traco(cr, [(980, 0), (980, 260)], 26, "#9FB4C8", 0.2)
    ret(cr, 930, 260, 110, 90, "#C9D3DE", r=12)
    # mesa com computador
    ret(cr, 40, 1130, 300, 30, "#8AA0B6", r=6)
    ret(cr, 60, 1160, 24, 240, "#6E7F94", lw=4); ret(cr, 300, 1160, 24, 240, "#6E7F94", lw=4)
    ret(cr, 90, 990, 200, 130, "#2A2830", r=10)
    ret(cr, 104, 1004, 172, 96, "#5E8CC9", r=6, lw=3)
    P.placa(cr, "RAIO-X", 540, 90, 54, "#E2553F")
    rodape(cr, 1400, "#222B48", 30)
    piso_ladrilho(cr, 1430, "#46527A", "#3C4770")


def hospital_recepcao(cr):
    est.semente(204)
    papel_listrado(cr, 0, 0, W, 1400, "#FFE9C9", "#FBDFB8", 52)
    P.placa(cr, "RECEPÇÃO", 760, 160, 56, "#3E7F8A")
    relogio(cr, 230, 300, 70, h=4.0, m=0.25)
    # balcao a direita
    ret(cr, 560, 900, 560, 40, "#F2F0EA", r=8)
    ret(cr, 580, 940, 520, 460, "#3E9E9A", r=6)
    ret(cr, 620, 990, 440, 360, "#52B5B0", r=6, lw=4)
    cruz(cr, 840, 1170, 70)
    # cadeiras azuis
    for i in range(3):
        x = 40 + i * 170
        ret(cr, x, 1080, 140, 150, "#4F7FD0", r=22)
        ret(cr, x - 6, 1220, 152, 40, "#3E6AB8", r=12)
        ret(cr, x + 20, 1260, 16, 130, "#3C3A45", lw=3); ret(cr, x + 104, 1260, 16, 130, "#3C3A45", lw=3)
    P.vaso(cr, 520, 1390, flor=None, s=1.3)
    rodape(cr, 1400, "#C99367", 30)
    piso_ladrilho(cr, 1430, "#F2E8DA", "#E6D8C4")


def garagem(cr):
    est.semente(205)
    chapado(cr, 0, 0, W, 1420, C("#B9C9D9"))
    for i in range(0, W, 120):
        traco(cr, [(i, 0), (i, 1420)], 3, "#A5B8CB", 0)
    # painel de ferramentas
    ret(cr, 60, 260, 520, 360, "#D9A86A", r=6)
    for i in range(10):
        for j in range(6):
            circulo(cr, 90 + i * 50, 290 + j * 55, 4, "#9C6A3E", 0)
    traco(cr, [(120, 330), (120, 520)], 12, "#7A5A3A", 0.3); ret(cr, 90, 320, 60, 40, "#5E6E82", r=6, lw=4)       # martelo
    traco(cr, [(250, 320), (250, 540)], 10, "#9AA7B8", 0.3); circulo(cr, 250, 320, 24, "#9AA7B8", 4)            # chave
    traco(cr, [(380, 330), (420, 540)], 10, "#E2553F", 0.3); traco(cr, [(460, 330), (420, 540)], 10, "#E2553F", 0.3)  # alicate
    ret(cr, 490, 340, 50, 160, "#F7C948", r=8, lw=4)
    # prateleira com potes
    ret(cr, 660, 330, 360, 24, "#8A6A4A")
    for i, c in enumerate(["#7FC97F", "#4FA3E3", "#F28C38", "#E98A7A"]):
        ret(cr, 680 + i * 86, 230, 64, 100, c, r=12, lw=4)
    # tv velha na prateleira
    ret(cr, 660, 560, 360, 24, "#8A6A4A")
    tv(cr, 700, 300 + 70, 280, 180, ligada=False) if False else tv(cr, 700, 380, 280, 170)
    lampada_teto(cr, 540, 0, 80)
    bancada_lab(cr, 80, 1060, 920)
    maquina(cr, 140, 840, 240, 220)
    maquina(cr, 640, 880, 200, 180, cor="#E9A070", luz="#F7C948")
    fios(cr, [(380, 950), (500, 1000), (640, 960)])
    chapado(cr, 0, 1420, W, H - 1420, C("#A9ADB8"))
    for i in range(7):
        elipse(cr, 100 + (i * 173) % 980, 1520 + (i * 97) % 340, 70, 22, "#9A9EAA", lw=0)
    traco(cr, [(0, 1420), (W, 1420)], 8, "#5E6670", 0)


def ginasio(cr):
    est.semente(206)
    chapado(cr, 0, 0, W, 1380, C("#F7E2A8"))
    parede_tabuas(cr, 0, 980, W, 1380, "#D9A06A", 110)
    bandeirinhas(cr, -20, 140, 1100, 140, sag=60)
    P.placa(cr, "FEIRA DE CIÊNCIAS", 540, 220, 56, "#4E7DB0")
    # porta grande a direita
    porta(cr, 800, 640, 240, 740, "#5E8CC9")
    # mesas com cartazes
    for x, c in ((60, "#E98A7A"), (420, "#7FC97F")):
        ret(cr, x, 640, 260, 200, c, r=6)
        for k in range(3):
            traco(cr, [(x + 30, 690 + k * 40), (x + 220 - k * 30, 690 + k * 40)], 6, "#FFFFFF", 0)
        ret(cr, x - 20, 1060, 300, 36, "#F2F0EA", r=6)
        ret(cr, x - 10, 1096, 280, 290, "#C9D3DE", r=4, lw=4)
    piso_tabuas(cr, 1380, H, "#E0A867")
    traco(cr, [(0, 1700), (W, 1700)], 8, "#E2553F", 0)


def vila(cr):
    est.semente(207)
    ceu(cr, 0, 1100, [(0, "#9EC8E8"), (0.6, "#F7D9B0"), (1, "#F8C99A")])
    sol(cr, 840, 360, 80, "#FFE3A6", "#FFB58A")
    nuvem(cr, 150, 220, 0.9, "#FFF4EC")
    forma(cr, [(-40, 900), (200, 700), (420, 820), (640, 660), (900, 780), (1120, 700), (1120, 1100), (-40, 1100)], "#9CC27E", 3)
    # casa velha com varanda
    ret(cr, 330, 640, 640, 560, "#F2C98F")
    forma(cr, [(290, 650), (650, 430), (1010, 650)], "#C9614E")
    janela(cr, 400, 760, 170, 180, persiana="#4E9E8A", moldura="#F7EEDC")
    porta(cr, 680, 830, 170, 370, "#4E9E8A")
    # varanda
    ret(cr, 280, 1190, 740, 40, "#C38A5E", r=4)
    forma(cr, [(260, 900), (1040, 900), (1040, 930), (260, 930)], "#C9614E")
    for x in (300, 990):
        ret(cr, x, 930, 24, 260, "#8B5E3C", lw=4)
    lampiao(cr, 950, 1190, 330, aceso=False)
    # pe de manga
    arvore(cr, 150, 1240, 210, "#5E9E4E")
    for dx, dy in ((-80, -300), (40, -260), (100, -380), (-20, -420)):
        elipse(cr, 150 + dx, 1240 + dy, 16, 22, "#F2A23A", lw=3)
    chapado(cr, 0, 1230, W, H - 1230, C("#D9A877"))
    chao_pedras(cr, 1240, H, "#D9A877", h0=20, h1=70, w_fator=1.8, var=0.08)


def parquinho(cr):
    est.semente(208)
    ceu(cr, 0, 1360, [(0, "#8EC9F0"), (1, "#D6EEFA")])
    nuvem(cr, 200, 240, 1.0); nuvem(cr, 820, 340, 0.8)
    arvore(cr, 920, 1320, 170)
    # escorregador
    traco(cr, [(200, 1340), (200, 820)], 14, "#E2553F", 0.3); traco(cr, [(330, 1340), (330, 820)], 14, "#E2553F", 0.3)
    for k in range(5):
        traco(cr, [(200, 900 + k * 90), (330, 900 + k * 90)], 8, "#F7C948", 0)
    forma(cr, [(330, 820), (380, 820), (640, 1300), (580, 1320)], "#F7C948")
    # balanco
    traco(cr, [(640, 1340), (720, 860), (900, 860), (980, 1340)], 12, "#4FA3E3", 0.3)
    traco(cr, [(780, 870), (780, 1160)], 4, "#3C3A45", 0); traco(cr, [(840, 870), (840, 1160)], 4, "#3C3A45", 0)
    ret(cr, 760, 1160, 100, 20, "#E98A7A", r=6)
    chapado(cr, 0, 1340, W, H - 1340, C("#8CC56E"))
    for i in range(30):
        x = (i * 137) % W; y = 1380 + (i * 71) % 520
        traco(cr, [(x, y), (x + 8, y - 22)], 4, "#6FA859", 0)
    ret(cr, 60, 1540, 360, 30, "#C38A5E", r=6)
    ret(cr, 80, 1570, 20, 120, "#8B5E3C", lw=4); ret(cr, 380, 1570, 20, 120, "#8B5E3C", lw=4)


def onibus(cr):
    est.semente(209)
    chapado(cr, 0, 0, W, H, C("#DCE6F0"))
    for x in (40, 560):
        ret(cr, x, 260, 480, 520, "#C9D3DE", r=30)
        chapado(cr, x + 20, 280, 440, 480, grad_v(280, 760, [(0, (0.14, 0.15, 0.36)), (1, (0.3, 0.26, 0.5))]))
        forma(cr, [(x + 20, 700), (x + 160, 600), (x + 300, 680), (x + 460, 620), (x + 460, 760), (x + 20, 760)], "#2E3A5C", 2)
        circulo(cr, x + 340, 380, 30, "#FFF1C6", 3)
    traco(cr, [(0, 840), (W, 840)], 14, "#9AA7B8", 0)
    for x in (80, 600):
        ret(cr, x, 1000, 400, 520, "#3E6AB8", r=40)
        ret(cr, x + 20, 1020, 360, 220, "#4F7FD0", r=30, lw=4)
    chapado(cr, 0, 1500, W, H - 1500, C("#5E6670"))


def quintal(cr):
    est.semente(210)
    ceu(cr, 0, 900, [(0, "#8EC9F0"), (1, "#E6F4FA")])
    ret(cr, -10, 620, W + 20, 760, "#F2C98F")
    for i in range(0, W, 90):
        traco(cr, [(i, 640), (i, 1380)], 2.5, "#E3B67A", 0)
    traco(cr, [(60, 720), (1020, 760)], 4, "#3C3A45", 0.2)
    for i, c in enumerate(["#E98A7A", "#4FA3E3", "#F7C948", "#FFFFFF"]):
        x = 160 + i * 210
        forma(cr, [(x, 724 + i * 10), (x + 120, 728 + i * 10), (x + 110, 880 + i * 10), (x + 10, 880 + i * 10)], c, 3)
    for x in (120, 940):
        P.vaso(cr, x, 1380, s=1.6)
    chapado(cr, 0, 1380, W, H - 1380, C("#C9B79A"))
    chao_pedras(cr, 1380, H, "#C9B79A", h0=18, h1=70, w_fator=2.0, var=0.06)


def quintal_rua(cr):
    """Quintal do Pipoca visto de dentro: rua ao fundo, muro baixo com vao do portao (portao e fx)."""
    est.semente(211)
    ceu(cr, 0, 900, [(0, "#9EC8E8"), (1, "#F2E6CF")])
    for k, (x, c, t) in enumerate([(-40, "#F1C26E", "#C85A45"), (380, "#AFB7DA", "#7A5E9A"), (760, "#F4C9A0", "#D2553F")]):
        casinha_fundo(cr, x, 1000, 360, 360, c, t, "#F2E6CF", 0.15)
    chapado(cr, 0, 1000, W, 280, C("#D9AE90"))
    ret(cr, -10, 1000, W + 20, 30, "#E3CDB4")
    arvore(cr, 960, 1030, 120)
    # muro baixo dos dois lados do portao
    ret(cr, -10, 960, 250, 300, "#E98A7A"); ret(cr, 840, 960, 250, 300, "#E98A7A")
    ret(cr, -10, 940, 260, 30, "#C9614E"); ret(cr, 830, 940, 260, 30, "#C9614E")
    # caixa de correio no muro
    ret(cr, 860, 860, 120, 90, "#F2C230", r=12); ret(cr, 880, 890, 80, 12, "#3C3A45", r=4, lw=2)
    # casinha de cachorro a esquerda
    chapado(cr, 0, 1260, W, H - 1260, C("#8CC56E"))
    for i in range(26):
        x = (i * 151) % W; y = 1290 + (i * 83) % 600
        traco(cr, [(x, y), (x + 8, y - 22)], 4, "#6FA859", 0)
    forma(cr, [(20, 1560), (20, 1340), (150, 1240), (280, 1340), (280, 1560)], "#C9614E")
    forma(cr, [(0, 1350), (150, 1220), (300, 1350), (300, 1380), (150, 1250), (0, 1380)], "#8B5E3C")
    forma(cr, [(90, 1560), (90, 1440), (150, 1390), (210, 1440), (210, 1560)], "#3C2A28")
    texto(cr, "PIPOCA", 150, 1320, 30, "#FFF6E6")
    elipse(cr, 420, 1600, 60, 20, "#C9D3DE")


def corredor_escola(cr):
    est.semente(212)
    chapado(cr, 0, 0, W, 1400, C("#F7EBD0"))
    chapado(cr, 0, 900, W, 500, C("#7FB3E6"))
    for i in range(6):
        x = 20 + i * 175
        ret(cr, x, 760, 160, 640, ["#E2553F", "#F7C948", "#4FA3E3"][i % 3], r=6)
        for k in range(4):
            traco(cr, [(x + 40, 800 + k * 16), (x + 120, 800 + k * 16)], 4, "#3C3A45", 0)
        circulo(cr, x + 130, 1080, 10, "#F2F0EA", 3)
    ret(cr, 160, 260, 760, 380, "#C98E5A", r=10)
    ret(cr, 180, 280, 720, 340, "#E9C99A", lw=4)
    for i, c in enumerate(["#FFF3A8", "#BFE6F7", "#FFD8E4", "#C9F2C0"]):
        ret(cr, 210 + i * 170, 320 + (i % 2) * 40, 140, 160, c, lw=3)
    for x in (300, 800):
        lampada_teto(cr, x, 0, 60)
    rodape(cr, 1400, "#4A74AE", 30)
    piso_ladrilho(cr, 1430, "#F2EDE4", "#DDD5C8")


def quarto_bia(cr):
    est.semente(213)
    papel_listrado(cr, 0, 0, W, 1400, "#D9C6F2", "#CDB8EC", 52)
    # fita de LED
    traco(cr, [(0, 120), (W, 120)], 16, "#FF6FCF", 0)
    for i in range(0, W, 60):
        circulo(cr, i + 30, 120, 6, "#FFFFFF", 0)
    # espelho
    ret(cr, 80, 330, 260, 520, "#F2C230", r=120)
    ret(cr, 104, 354, 212, 472, "#CFEFFF", r=100, lw=4)
    traco(cr, [(150, 420), (210, 380)], 6, "#FFFFFF", 0)
    # ring light e mesa
    cr.new_path(); cr.arc(760, 520, 130, 0, 2 * math.pi); cr.set_source_rgb(0.07, 0.05, 0.07); cr.set_line_width(40); cr.stroke()
    cr.new_path(); cr.arc(760, 520, 130, 0, 2 * math.pi); cr.set_source_rgb(1, 0.97, 0.9); cr.set_line_width(26); cr.stroke()
    traco(cr, [(760, 650), (760, 1000)], 8, "#3C3A45", 0)
    ret(cr, 560, 1000, 460, 32, "#F2F0EA", r=6)
    ret(cr, 580, 1032, 24, 370, "#C9D3DE", lw=4); ret(cr, 980, 1032, 24, 370, "#C9D3DE", lw=4)
    for i, c in enumerate(["#F2879B", "#B79AD9", "#7FD1C6"]):
        ret(cr, 620 + i * 70, 930, 50, 70, c, r=10, lw=3)
    rodape(cr, 1400, "#9C7FC9", 30)
    piso_tabuas(cr, 1400, H, "#D9A877")
    elipse(cr, 300, 1650, 380, 100, "#F2879B"); elipse(cr, 300, 1650, 280, 70, "#FFFFFF", lw=4)


def patio_escola(cr):
    est.semente(214)
    ceu(cr, 0, 900, [(0, "#8EC9F0"), (1, "#E6F4FA")])
    ret(cr, -10, 500, W + 20, 880, "#F2B36A")
    for j in range(6):
        for i in range(0, W + 120, 120):
            ret(cr, i - (j % 2) * 60, 520 + j * 70, 116, 66, "#F2B36A" if (i // 120 + j) % 2 else "#E9A55A", lw=2.5, amp=0.5)
    janela(cr, 120, 600, 220, 200, moldura="#F7EEDC"); janela(cr, 720, 600, 220, 200, moldura="#F7EEDC")
    arvore(cr, 900, 1360, 200, "#6FA859")
    chapado(cr, 0, 1360, W, H - 1360, C("#CDB99A"))
    chao_pedras(cr, 1370, H, "#CDB99A", h0=18, h1=70, w_fator=2.0, var=0.06)
    # banco
    ret(cr, 180, 1430, 560, 34, "#4FA3E3", r=8)
    ret(cr, 180, 1330, 560, 30, "#4FA3E3", r=8)
    for bx in (220, 680):
        ret(cr, bx, 1464, 22, 130, "#3C3A45", lw=4)


NOVOS = dict(hospital_corredor=hospital_corredor, hospital_quarto=hospital_quarto, hospital_raiox=hospital_raiox,
             hospital_recepcao=hospital_recepcao, garagem=garagem, ginasio=ginasio, vila=vila, parquinho=parquinho,
             onibus=onibus, quintal=quintal, quintal_rua=quintal_rua, corredor_escola=corredor_escola,
             quarto_bia=quarto_bia, patio_escola=patio_escola)
F.REG.update(NOVOS)
F.POS.update({"vila_noite": ("vila", lambda x: F.noite(x, 1.0, False)),
              "hospital_quarto_noite": ("hospital_quarto", lambda x: F.noite(x, 0.7, False)),
              "quarto_bia_noite": ("quarto_bia", lambda x: F.noite(x, 0.8, False)),
              "garagem_noite": ("garagem", lambda x: F.noite(x, 0.6, False)),
              "quintal_rua_noite": ("quintal_rua", lambda x: F.noite(x, 0.8, False))})

if __name__ == "__main__":
    import sys
    nomes = sys.argv[1:] or list(NOVOS) + ["vila_noite", "hospital_quarto_noite", "quarto_bia_noite", "garagem_noite", "quintal_rua_noite"]
    for n in nomes:
        print(F.gerar(n))
    print(F.folha(nomes))
