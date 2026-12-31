"""Elenco dos 6 personagens (fichas em roteiros/*/00-personagem.md) + acessorios + o cachorro Pipoca."""
import math
import bonecos_e as B
from bonecos_e import look, hexc, rrect, rrect_path, circ, ellipse, poly, linha, esc, cla, mix, coracao, estrela, fill_stroke

LIN = lambda: B.LINHA  # noqa


# ============================================================ acessorios (camadas: pernas, tronco, cabeca)
def _clip_tronco(cr, tw, ty, tth):
    cr.new_path(); rrect_path(cr, -tw / 2, ty, tw, tth, 30); cr.clip()


def jaleco_pernas(cr, L, tw, ty, tth, hip, bob, leg, t):
    c = L.get("jaleco_cor") or hexc("#FFFFFF")
    y0 = -hip - bob - 10
    y1 = -hip + leg * (0.62 if L["adulto"] else 0.5) - bob
    for sx in (-1, 1):
        poly(cr, [(sx * tw * 0.52, y0), (sx * tw * 0.1, y0), (sx * tw * 0.12, y1), (sx * tw * 0.62, y1 - 6)], c)


def jaleco_tronco(cr, L, tw, ty, tth, t):
    c = L.get("jaleco_cor") or hexc("#FFFFFF")
    cr.save(); _clip_tronco(cr, tw, ty, tth)
    for sx in (-1, 1):
        poly(cr, [(sx * tw * 0.6, ty - 10), (sx * tw * 0.1, ty - 10), (sx * tw * 0.2, ty + tth * 0.42), (sx * tw * 0.12, ty + tth + 10),
                  (sx * tw * 0.6, ty + tth + 10)], c)
        poly(cr, [(sx * tw * 0.12, ty - 4), (sx * tw * 0.3, ty + tth * 0.3), (sx * tw * 0.2, ty + tth * 0.42)], esc(c, 0.1))
        rrect(cr, sx * tw * 0.36 - 22, ty + tth * 0.66, 44, 34, 6, esc(c, 0.05), lw=3)
    cr.restore()


def estetoscopio(cr, L, tw, ty, tth, t):
    cor = hexc("#4A5866")
    cr.new_path(); cr.move_to(-tw * 0.22, ty + 2); cr.curve_to(-tw * 0.3, ty + tth * 0.5, -tw * 0.05, ty + tth * 0.55, 0, ty + tth * 0.42)
    cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke_preserve(); cr.set_source_rgb(*cor); cr.set_line_width(6); cr.stroke()
    cr.new_path(); cr.move_to(tw * 0.22, ty + 2); cr.curve_to(tw * 0.28, ty + tth * 0.4, tw * 0.15, ty + tth * 0.5, tw * 0.05, ty + tth * 0.6)
    cr.set_source_rgb(*B.LINHA); cr.set_line_width(10); cr.stroke_preserve(); cr.set_source_rgb(*cor); cr.set_line_width(6); cr.stroke()
    circ(cr, tw * 0.05, ty + tth * 0.64, 15, hexc("#C9D2DC"))


def cracha(cr, L, tw, ty, tth, t):
    x = L.get("cracha_x", -0.3) * tw
    rrect(cr, x - 22, ty + tth * 0.36, 44, 56, 6, hexc("#FFFFFF"))
    rrect(cr, x - 22, ty + tth * 0.36, 44, 16, 4, L.get("cracha_cor") or hexc("#4FA3E3"), lw=2.5)
    circ(cr, x, ty + tth * 0.36 + 30, 8, esc(L["pele"], 0.1), lw=2.5)


def gravata_borb(cr, L, tw, ty, tth, t):
    c = L.get("gravata_cor") or hexc("#D9433B")
    for sx in (-1, 1):
        poly(cr, [(0, ty + 12), (sx * 30, ty - 2), (sx * 30, ty + 28)], c)
    circ(cr, 0, ty + 12, 8, esc(c, 0.15), lw=3)


def fone(cr, L, tw, ty, tth, t):
    cr.new_path(); cr.move_to(-tw * 0.32, ty + 30); cr.curve_to(-tw * 0.3, ty - 14, tw * 0.3, ty - 14, tw * 0.32, ty + 30)
    cr.set_source_rgb(*B.LINHA); cr.set_line_width(13); cr.stroke_preserve(); cr.set_source_rgb(0.97, 0.97, 0.99); cr.set_line_width(8); cr.stroke()
    for sx in (-1, 1):
        ellipse(cr, sx * tw * 0.32, ty + 38, 15, 19, (0.97, 0.97, 0.99))


def xale(cr, L, tw, ty, tth, t):
    c = L.get("xale_cor") or hexc("#EAD9B5")
    poly(cr, [(-tw * 0.58, ty + 6), (tw * 0.58, ty + 6), (tw * 0.3, ty + tth * 0.4), (0, ty + tth * 0.62), (-tw * 0.3, ty + tth * 0.4)], c)
    for i in range(7):
        for j in range(3):
            x = -tw * 0.42 + i * tw * 0.14; y = ty + 26 + j * 28
            if abs(x) < tw * (0.5 - j * 0.12):
                circ(cr, x, y, 5, esc(c, 0.18), stroke=False)
    for i in range(9):
        x = -tw * 0.5 + i * tw / 8
        linha(cr, [(x * 0.9, ty + tth * 0.42 - abs(x) * 0.4), (x * 0.9, ty + tth * 0.5 - abs(x) * 0.4)], esc(c, 0.3), 3)


def bolsa_carteiro(cr, L, tw, ty, tth, t):
    linha(cr, [(tw * 0.38, ty + 4), (-tw * 0.4, ty + tth * 0.9)], hexc("#8A5A2C"), 11)
    rrect(cr, -tw * 0.68, ty + tth * 0.7, tw * 0.5, tth * 0.42, 14, hexc("#F2C230"))
    rrect(cr, -tw * 0.68, ty + tth * 0.7, tw * 0.5, tth * 0.17, 10, esc(hexc("#F2C230"), 0.12), lw=3)


def polo(cr, L, tw, ty, tth, t):
    c = L["camisa"]
    for sx in (-1, 1):
        poly(cr, [(0, ty + 4), (sx * 34, ty - 4), (sx * 28, ty + 30)], cla(c, 0.25))
    for i in range(2):
        circ(cr, 0, ty + 32 + i * 22, 4, cla(c, 0.4), lw=2)


def dino(cr, L, tw, ty, tth, t):
    c = L["cor2"]
    for i in range(4):
        y = ty + 22 + i * tth * 0.22
        poly(cr, [(-16, y + 24), (16, y + 24), (0, y)], c, lw=3)


def coracao_peito(cr, L, tw, ty, tth, t):
    coracao(cr, 0, ty + tth * 0.45, tth * 0.13, L["cor2"])


def oculos_testa(cr, L, hrx, hry, t):
    y = -hry * 0.62
    linha(cr, [(-hrx * 0.98, y + 6), (hrx * 0.98, y + 6)], hexc("#5E4A3A"), 9)
    for sx in (-1, 1):
        circ(cr, sx * 34, y, 27, hexc("#8C6A3A"), lw=4)
        circ(cr, sx * 34, y, 18, hexc("#BFE6F7"), lw=3)
        cr.new_path(); cr.arc(sx * 34 - 5, y - 5, 7, 3.4, 4.6); cr.set_source_rgba(1, 1, 1, 0.8); cr.set_line_width(4); cr.stroke()


def caneta_coque(cr, L, hrx, hry, t):
    cr.save(); cr.translate(0, -hry - 34); cr.rotate(-0.55)
    rrect(cr, -70, -8, 140, 16, 6, hexc("#3E7FD8"), lw=3)
    poly(cr, [(70, -8), (90, 0), (70, 8)], hexc("#F2E2C8"), lw=3)
    cr.restore()


def grampo(cr, L, hrx, hry, t):
    cr.save(); cr.translate(26, -hry - 40); cr.rotate(0.4)
    rrect(cr, -26, -6, 52, 12, 5, hexc("#E2553F"), lw=3)
    cr.restore()


def laco(cr, L, hrx, hry, t):
    c = L.get("laco_cor") or hexc("#F2879B")
    for sx in (-1, 1):
        poly(cr, [(hrx * 0.55, -hry * 0.88), (hrx * 0.55 + sx * 30, -hry * 0.88 - 22), (hrx * 0.55 + sx * 30, -hry * 0.88 + 22)], c)
    circ(cr, hrx * 0.55, -hry * 0.88, 9, esc(c, 0.15), lw=3)


def batom(cr, L, hrx, hry, t):
    pass


def franja(cr, L, hrx, hry, t):
    pass


B.EXTRAS.update({
    "jaleco": dict(pernas=jaleco_pernas, tronco=jaleco_tronco),
    "estetoscopio": dict(tronco=estetoscopio), "cracha": dict(tronco=cracha), "gravata_borb": dict(tronco=gravata_borb),
    "fone": dict(tronco=fone), "xale": dict(tronco=xale), "bolsa_carteiro": dict(tronco=bolsa_carteiro), "polo": dict(tronco=polo),
    "dino": dict(tronco=dino), "coracao": dict(tronco=coracao_peito),
    "oculos_testa": dict(cabeca=oculos_testa), "caneta_coque": dict(cabeca=caneta_coque), "grampo": dict(cabeca=grampo), "laco": dict(cabeca=laco),
})

# ============================================================ elenco
# --- Nino (conta principal)
NINO = B.NINO
NINO_PIJ = B.NINO_PIJ
MAE = look(adulto=True, pele="#D99A70", cabelo="#3A2418", tipo="coque", camisa="#3FA3A0", calca="#3E4A66", perna="longa",
           sapato="#3C3A45", sola="#DAD3C8", iris="#5A3A24", extras=("polo", "cracha"), cracha_cor=hexc("#E2553F"))
LARA = look(pele="#E5A57A", cabelo="#5A3A2C", tipo="marias", camisa="#F2879B", cor2="#F7C948", vestido=True, sapato="#E2553F",
            iris="#70432A", extras=("laco",))
JORGE = look(adulto=True, pele="#EDBB97", cabelo="#F4F1EA", tipo="careca", camisa="#2E8B57", cor2="#FFFFFF", estampa="listras_v",
             calca="#7B8794", perna="longa", sapato="#6B4A32", sola="#3E2C22", bigode="#F4F1EA", iris="#5E7FA3")
CIDA = B.CIDA
PREFEITO = look(adulto=True, pele="#E8B090", cabelo="#7A7A84", tipo="curto", camisa="#4A5878", cor2="#D9433B", estampa="gravata",
                manga="longa", calca="#4A5878", perna="longa", sapato="#2A2830", bigode="#7A7A84", iris="#3E2A20", largo=1.15)
VIZINHOS = [B.NEIDE, B.PAI] + B.COLEGAS

# --- Dra. Lia
LIA = look(adulto=True, pele="#C98E66", cabelo="#1E1A1C", tipo="coque", camisa="#7FD1C6", manga="longa", manga_cor=hexc("#FFFFFF"),
           calca="#5E8CC9", perna="longa", sapato="#F28FB2", sola="#FFFFFF", iris="#3E2A20",
           extras=("jaleco", "estetoscopio", "cracha", "caneta_coque"), cracha_x=0.28, cracha_cor=hexc("#F7C948"))
JUSSARA = look(adulto=True, pele="#B57A55", cabelo="#4A3428", tipo="curto", camisa="#8FB8E8", calca="#8FB8E8", perna="longa",
               sapato="#FFFFFF", sola="#DAD3C8", oculos=True, iris="#3E2A20", largo=1.12, extras=("cracha",))
DIRCEU = look(adulto=True, pele="#F0C8A8", cabelo="#EDEBE6", tipo="careca", camisa="#E8E4D8", cor2="#8FB8E8", estampa="bolinhas",
              manga="curta", calca="#E8E4D8", perna="longa", sapato="#7A5C4A", sola="#4A3A30", bigode="#EDEBE6", iris="#5E7FA3")

# --- Prof. Bento
BENTO = look(adulto=True, pele="#F0C09A", cabelo="#F4F2EE", tipo="careca", camisa="#F2F2F2", manga="longa", manga_cor=hexc("#A9B0B8"),
             calca="#6B5A4A", perna="longa", sapato="#7FA8D9", sola="#FFFFFF", bigode="#F4F2EE", iris="#5E7FA3",
             extras=("jaleco", "gravata_borb", "oculos_testa"), jaleco_cor=hexc("#A9B0B8"))
CECILIA = look(pele="#E8B08A", cabelo="#6B3E26", tipo="marias", camisa="#F7C948", cor2="#6FBF73", calca="#4E5A7E", oculos=True,
               iris="#5A3A24", sardas=True)
GLORIA = look(adulto=True, pele="#E8B090", cabelo="#C9C2D6", tipo="cacheado", camisa="#D9433B", cor2="#FFFFFF", estampa="bolinhas",
              vestido=True, sapato="#7A3A3A", sola="#4A2A2A", oculos=True, iris="#3E2A20")
ZE = look(adulto=True, pele="#8D5B3F", cabelo="#2A1D1A", tipo="bone", camisa="#F2C230", calca="#3E5A8A", perna="longa",
          sapato="#3C3A45", iris="#3E2A20", extras=("bolsa_carteiro",))

# --- Vo Zinha
ZINHA = look(adulto=True, pele="#C98E66", cabelo="#F2F0EC", tipo="coque", camisa="#5E8CD9", cor2="#FFFFFF", estampa="bolinhas",
             vestido=True, sapato="#8A5A3C", sola="#5A3A28", oculos=True, iris="#3E2A20", largo=1.2, extras=("xale", "grampo"))
ZINHA_MENINA = look(pele="#C98E66", cabelo="#3A2418", tipo="marias", camisa="#F7C948", cor2="#E2553F", estampa="bolinhas",
                    vestido=True, sapato="#C98E66", sola="#B07A55", iris="#3E2A20")
DAVI = look(pele="#EDBB97", cabelo="#7A4A2A", tipo="liso", camisa="#7FC97F", cor2="#4E9E4E", manga="longa", calca="#7FC97F",
            perna="longa", sapato="#7FC97F", sola="#4E9E4E", iris="#5A3A24", extras=("dino",))
ROSANA = look(adulto=True, pele="#C98E66", cabelo="#3A2418", tipo="longo", camisa="#E98A7A", calca="#4E5A7E", perna="longa",
              sapato="#3C3A45", iris="#3E2A20")

# --- Bia
BIA = look(pele="#7A4A30", cabelo="#2A1A16", tipo="coque", camisa="#B79AD9", estampa="capuz", manga="longa", calca="#5B7DB8",
           perna="longa", sapato="#F2F0EA", sola="#D8D2C4", iris="#3E2A20", extras=("fone",), largo=1.05)
DUDA = look(pele="#F0C8A8", cabelo="#7A4A2A", tipo="liso", camisa="#F28C38", calca="#4E5A7E", perna="longa", oculos=True,
            iris="#5A3A24", largo=1.25, sapato="#E2553F")
VALENTINA = look(pele="#F6D2B6", cabelo="#F2D27A", tipo="longo", camisa="#F2879B", cor2="#FFFFFF", estampa="coracao", calca="#FFFFFF",
                 perna="longa", sapato="#F2879B", iris="#4E7AA3")
GUI = look(pele="#B57A55", cabelo="#2A3A6A", tipo="bone", camisa="#3C3A45", calca="#3E4A66", perna="longa", sapato="#F2F0EA", iris="#3E2A20")
WAGNER = look(adulto=True, pele="#E8B090", cabelo="#5A4A3A", tipo="curto", camisa="#E8E4D8", cor2="#4A5878", estampa="gravata",
              manga="longa", calca="#6B6A72", perna="longa", sapato="#3C3A45", oculos=True, barba="#5A4A3A", iris="#3E2A20")
MAE_BIA = look(adulto=True, pele="#6E4630", cabelo="#1E1614", tipo="coque", camisa="#8FD1C6", calca="#8FD1C6", perna="longa",
               sapato="#FFFFFF", iris="#3E2A20", extras=("cracha",))

# --- Familia Souza (Pipoca)
ROGERIO = look(adulto=True, pele="#E0A47A", cabelo="#3A2A20", tipo="curto", camisa="#DCE8F5", cor2="#4A5878", estampa="gravata",
               manga="longa", calca="#4A5060", perna="longa", sapato="#2A2830", bigode="#3A2A20", iris="#3E2A20")
CARLA = look(adulto=True, pele="#E8B090", cabelo="#7A3A22", tipo="curto", camisa="#F2C230", calca="#3E5A8A", perna="longa",
             sapato="#E2553F", iris="#3E2A20", oculos=True)
LEO = look(pele="#E0A47A", cabelo="#C8632C", tipo="bone", camisa="#E2553F", calca="#3F4E6B", iris="#4E7A4A", sardas=True)
NANDA = look(pele="#E0A47A", cabelo="#3A2A20", tipo="longo", camisa="#6FBF73", calca="#3E4A66", perna="longa", iris="#3E2A20")
VALTER = look(adulto=True, pele="#B57A55", cabelo="#DAD6CE", tipo="bone", camisa="#F2C230", calca="#3E5A8A", perna="longa",
              sapato="#3C3A45", bigode="#DAD6CE", iris="#3E2A20", extras=("bolsa_carteiro",))


# ============================================================ Pipoca (cachorro caramelo, de lado, olhando para a direita)
CARAMELO = hexc("#E0A050")
BARRIGA = hexc("#F7D7A0")


def _perna_cao(cr, x, y, comp, ang, cor, pata=True):
    cr.save(); cr.translate(x, y); cr.rotate(math.radians(ang))
    poly(cr, [(-20, -6), (20, -6), (14, comp - 6), (-14, comp - 6)], cor)
    if pata:
        ellipse(cr, 8, comp - 4, 25, 15, cor)
    cr.restore()


def cachorro(cr, x, y, s, t, andar=0.0, expr="feliz", olhar=(0.6, 0.0), vira=1, rabo=1.0, sentado=False, deitado=False,
             latido=False, cheira=False, orelha_baixa=False, pulo=0.0, cab=0.0, treme=0.0, lingua=None, cor=CARAMELO, coleira=True,
             semente=0.0):
    """(x, y) = chao sob o meio do corpo. vira=1 olha para a direita, -1 para a esquerda. Devolve o centro da cabeca na tela."""
    cr.save()
    cr.translate(x + (math.sin(t * 47) * treme if treme else 0), y - pulo); cr.scale(s * vira, s)
    cr.save(); cr.set_source_rgba(0.1, 0.06, 0.2, 0.2); cr.translate(10, 6); cr.scale(170, 18); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.fill(); cr.restore()
    fase = andar * 2 * math.pi
    bob = abs(math.sin(fase * 2)) * 8 if andar else math.sin(t * 2.4 + semente) * 2
    escuro = esc(cor, 0.16)
    wag = math.sin(t * (10 if rabo > 0.5 else 3) + semente) * (30 * rabo + 5)

    def rabo_em(rx, ry, ang0):
        cr.save(); cr.translate(rx, ry); cr.rotate(math.radians(ang0 + wag + (50 if orelha_baixa else 0)))
        cr.new_path(); cr.move_to(0, 0); cr.curve_to(-14, -36, -34, -60, -26, -96)
        cr.set_source_rgb(*B.LINHA); cr.set_line_width(28); cr.stroke_preserve(); cr.set_source_rgb(*cor); cr.set_line_width(28 - 2 * B.LW); cr.stroke()
        circ(cr, -26, -97, 11, cla(cor, 0.3), lw=B.LW)
        cr.restore()

    if sentado:
        by = -150
        rabo_em(-120, -40, -95)
        _perna_cao(cr, 92, -150, 150, -4, escuro)                       # perna da frente do fundo
        ellipse(cr, -70, -78, 82, 74, cor)                               # quadril
        cr.save(); cr.translate(20, -170); cr.rotate(math.radians(-62))
        cr.new_path(); rrect_path(cr, -120, -64, 240, 128, 64); fill_stroke(cr, cor)
        cr.save(); cr.new_path(); rrect_path(cr, -120, -64, 240, 128, 64); cr.clip(); ellipse(cr, 10, 66, 110, 40, BARRIGA, stroke=False); cr.restore()
        cr.restore()
        ellipse(cr, -70, -78, 82, 74, cor)
        ellipse(cr, -40, -12, 52, 20, cor)                                # pata de tras
        _perna_cao(cr, 62, -150, 152, 2, cor)
        hx, hy = 92, -330
    elif deitado:
        by = -66
        rabo_em(-150, by, -150)
        cr.new_path(); rrect_path(cr, -160, by - 58, 300, 116, 58); fill_stroke(cr, cor)
        ellipse(cr, -110, by + 20, 60, 40, cor)
        for dx in (70, 120):
            cr.save(); cr.translate(dx, -26); cr.new_path(); rrect_path(cr, -10, -18, 100, 34, 17); fill_stroke(cr, cor if dx > 80 else escuro); cr.restore()
        hx, hy = 160, by - 80
    else:
        by = -150 - bob
        rabo_em(-136, by - 30, -45)
        _perna_cao(cr, -86, by + 26, 112 + bob, math.sin(fase) * 26, escuro)
        _perna_cao(cr, 94, by + 26, 112 + bob, -math.sin(fase) * 26, escuro)
        cr.new_path(); rrect_path(cr, -155, by - 60, 305, 120, 60); fill_stroke(cr, cor)
        cr.save(); cr.new_path(); rrect_path(cr, -155, by - 60, 305, 120, 60); cr.clip()
        ellipse(cr, 10, by + 62, 120, 38, BARRIGA, stroke=False); cr.restore()
        _perna_cao(cr, -112, by + 30, 108 + bob, -math.sin(fase) * 26, cor)
        _perna_cao(cr, 64, by + 30, 108 + bob, math.sin(fase) * 26, cor)
        hx, hy = 138, by - 112
    # ---- cabeca (grande, de frente/3-4)
    cr.save(); cr.translate(hx, hy); cr.rotate(math.radians(cab + math.sin(t * 1.4 + semente) * 2))
    if cheira:
        cr.rotate(math.radians(8 + math.sin(t * 14) * 3))
    # orelha do fundo (esquerda, em pe)
    ob = 1 if orelha_baixa else 0
    cr.save(); cr.translate(-62, -78); cr.rotate(math.radians(-18 - 60 * ob))
    poly(cr, [(-34, 16), (34, 16), (6, -78)], esc(cor, 0.28)); poly(cr, [(-16, 10), (20, 10), (6, -48)], hexc("#F2B8A0"), lw=0)
    cr.restore()
    # coleira
    if coleira:
        cr.save(); cr.translate(-30, 92); cr.rotate(math.radians(-10))
        rrect(cr, -78, -14, 156, 30, 14, hexc("#D9363E"))
        cr.restore()
    # cabeca
    ellipse(cr, 0, 0, 112, 100, cor)
    # mancha clara do focinho e testa
    ellipse(cr, 30, 52, 70, 46, BARRIGA)
    ellipse(cr, 4, -40, 22, 34, cla(cor, 0.3), stroke=False)
    # olhos
    bi, bo, modo, pup, bc = B.EXPR.get(expr, B.EXPR["feliz"])
    piscar = B._piscar(t, semente)
    for ex in (-34, 44):
        if modo == "fechado" or cheira or piscar > 0.9:
            cr.new_path(); cr.arc(ex, -8, 20, 0.2, math.pi - 0.2); cr.set_source_rgb(*B.LINHA); cr.set_line_width(7); cr.stroke()
        else:
            circ(cr, ex, -10, 28, (1, 1, 1))
            px, py = ex + olhar[0] * 9, -10 + olhar[1] * 9
            circ(cr, px, py, 18 * pup, hexc("#3A2418"), stroke=False)
            circ(cr, px - 6, py - 7, 6, (1, 1, 1), stroke=False)
            if modo == "palpebra":
                cr.save(); cr.new_path(); cr.arc(ex, -10, 30, 0, 2 * math.pi); cr.clip()
                cr.rectangle(ex - 32, -42, 64, 22); cr.set_source_rgb(*cor); cr.fill(); cr.restore()
                linha(cr, [(ex - 28, -20), (ex + 28, -20)], lw=5)
        # sobrancelha
        sy = -50
        cr.new_path(); cr.move_to(ex - 22, sy - (bo if ex < 0 else bi) * 0.8); cr.line_to(ex + 22, sy - (bi if ex < 0 else bo) * 0.8)
        cr.set_source_rgb(*esc(cor, 0.5)); cr.set_line_width(9); cr.stroke()
    # nariz
    ellipse(cr, 52, 34, 26, 18, hexc("#2A1E1E"))
    ellipse(cr, 46, 28, 8, 4, (1, 1, 1), stroke=False, alfa=0.7)
    # boca
    mx, my = 40, 64
    aberta = latido and (math.sin(t * 22) > -0.2)
    if aberta or bc in ("sorrisao", "o"):
        cr.new_path(); cr.move_to(mx - 34, my); cr.curve_to(mx - 24, my + 46, mx + 30, my + 46, mx + 38, my)
        cr.close_path(); fill_stroke(cr, hexc("#7A2A2A"))
        ellipse(cr, mx + 4, my + 26, 16, 10, hexc("#F27B8A"), stroke=False)
    else:
        triste = bc in ("triste", "tremida")
        cr.new_path(); cr.move_to(mx - 30, my + (8 if triste else 0))
        cr.curve_to(mx - 18, my + (-4 if triste else 14), mx - 4, my + (-4 if triste else 14), mx + 4, my + (6 if triste else 2))
        cr.curve_to(mx + 12, my + (-4 if triste else 14), mx + 26, my + (-4 if triste else 14), mx + 36, my + (8 if triste else 0))
        cr.set_source_rgb(*B.LINHA); cr.set_line_width(6); cr.stroke()
        if (lingua if lingua is not None else bc in ("sorriso",)):
            cr.new_path(); rrect_path(cr, mx - 6, my + 6, 26, 36, 13); fill_stroke(cr, hexc("#F27B8A"), lw=4)
    if expr == "choro":
        k = (t * 0.9) % 1
        ellipse(cr, -34, 26 + k * 50, 9, 13, (0.6, 0.84, 1.0), alfa=1 - k * 0.6)
    # orelha da frente (direita, dobrada)
    cr.save(); cr.translate(62, -74); cr.rotate(math.radians(20 + 40 * ob + math.sin(t * 3 + semente) * 3))
    cr.new_path(); cr.move_to(-26, 10); cr.curve_to(-20, -40, 30, -46, 44, -20); cr.curve_to(56, 2, 40, 40, 26, 46)
    cr.curve_to(14, 30, 0, 20, -26, 10); cr.close_path(); fill_stroke(cr, esc(cor, 0.28))
    cr.restore()
    # plaquinha de osso
    if coleira:
        cr.save(); cr.translate(-30, 122 + math.sin(t * 6) * 2)
        rrect(cr, -18, -8, 36, 16, 6, hexc("#F7C948"), lw=3)
        for sx in (-1, 1):
            for sy in (-1, 1):
                circ(cr, sx * 18, sy * 7, 7, hexc("#F7C948"), lw=3)
        cr.restore()
    cr.restore()
    cr.restore()
    return hx * s * vira + x, hy * s + y - pulo


def gato(cr, x, y, s, t, vira=1, expr="bravo", cor=hexc("#5E5A66")):
    """Gato Sultao do vizinho (sentado)."""
    cr.save(); cr.translate(x, y); cr.scale(s * vira, s)
    cr.new_path(); cr.move_to(-60, -20); cr.curve_to(-140, -40, -150, -150, -100, -170)
    cr.set_source_rgb(*B.LINHA); cr.set_line_width(26); cr.stroke_preserve(); cr.set_source_rgb(*cor); cr.set_line_width(26 - 2 * B.LW); cr.stroke()
    ellipse(cr, 0, -90, 80, 95, cor)
    ellipse(cr, 0, -60, 40, 55, cla(cor, 0.4), stroke=False)
    for sx in (-1, 1):
        poly(cr, [(sx * 20, -255), (sx * 80, -250), (sx * 60, -310)], cor)
    ellipse(cr, 0, -220, 82, 70, cor)
    for sx in (-1, 1):
        ellipse(cr, sx * 32, -228, 18, 14, hexc("#C8E86A"))
        ellipse(cr, sx * 32, -228, 5, 12, B.LINHA, stroke=False)
        linha(cr, [(sx * 14, -252 + (6 if expr == "bravo" else 0)), (sx * 50, -250 - (10 if expr == "bravo" else 0))], lw=6)
        for k in (-1, 1):
            linha(cr, [(sx * 30, -195 + k * 6), (sx * 90, -200 + k * 14)], lw=3)
    poly(cr, [(-8, -205), (8, -205), (0, -196)], hexc("#F27B8A"), lw=3)
    cr.restore()


# ============================================================ elenco extra (videos L3, L1, B2, B3, Z2, Z3, T1-T3, P3)
PEDRO = look(pele="#F0C8A8", cabelo="#E2553F", tipo="bone", camisa="#BFE6F7", cor2="#8FB8E8", estampa="bolinhas", calca="#BFE6F7",
             perna="longa", sapato="#BFE6F7", sola="#8FB8E8", iris="#4E7AA3")
RAFA = look(pele="#D99A70", cabelo="#3A2418", tipo="liso", camisa="#4FA3E3", calca="#3E4A66", perna="longa", iris="#3E2A20")
VALDIR = look(adulto=True, pele="#B57A55", cabelo="#2A1D1A", tipo="curto", camisa="#F28C38", calca="#3E5A8A", perna="longa",
              sapato="#7A5A3A", sola="#5A4030", barba="#2A1D1A", iris="#3E2A20", largo=1.3)
MARCOS = look(adulto=True, pele="#F0C09A", cabelo="#5A4030", tipo="curto", camisa="#5E8CC9", calca="#3E4A66", perna="longa",
              sapato="#3C3A45", oculos=True, iris="#5E7FA3")
MARCOS_MENINO = look(pele="#F0C09A", cabelo="#5A4030", tipo="curto", camisa="#F7C948", cor2="#E2553F", estampa="listras", calca="#4E5A7E",
                     oculos=True, iris="#5E7FA3")
BENTO_PIJ = look(adulto=True, pele="#F0C09A", cabelo="#F4F2EE", tipo="careca", camisa="#8FB8E8", cor2="#FFFFFF", estampa="listras_v",
                 manga="longa", calca="#8FB8E8", perna="longa", sapato="#6B5A4A", bigode="#F4F2EE", iris="#5E7FA3")
TIAGO = look(pele="#E8B08A", cabelo="#6B3E26", tipo="cacheado", camisa="#6FBF73", calca="#4E5A7E", iris="#5A3A24")
CECILIA_AVENTAL = look(pele="#E8B08A", cabelo="#6B3E26", tipo="marias", camisa="#F2F0EA", cor2="#E98A7A", estampa="bolinhas",
                       calca="#4E5A7E", oculos=True, iris="#5A3A24", sardas=True)
MAE_ZINHA = look(adulto=True, pele="#B57A55", cabelo="#DAD6CE", tipo="coque", camisa="#9C7FC9", vestido=True, sapato="#5A3A28",
                 sola="#3A2A20", iris="#3E2A20", largo=1.1)
ZINHA_MOCA = look(adulto=True, pele="#C98E66", cabelo="#3A2418", tipo="longo", camisa="#F7C948", cor2="#E2553F", estampa="bolinhas",
                  vestido=True, sapato="#8A5A3C", iris="#3E2A20")
NEIDE_PRIMA = look(adulto=True, pele="#B57A55", cabelo="#9A9A9A", tipo="cacheado", camisa="#6FBF73", vestido=True, iris="#3E2A20")
LU = look(pele="#7A4A30", cabelo="#2A1A16", tipo="marias", camisa="#F7C948", cor2="#F2879B", vestido=True, sapato="#F2879B",
          iris="#3E2A20", sardas=True)
BIA_SARDAS = dict(BIA); BIA_SARDAS["sardas"] = True
MAE_BIA_CASA = look(adulto=True, pele="#6E4630", cabelo="#1E1614", tipo="coque", camisa="#F2879B", calca="#3E4A66", perna="longa",
                    sapato="#FFFFFF", iris="#3E2A20")
