"""BONECO VIVO (30/12/2026): o boneco do Nino com joelho, cotovelo, quadril, piscada de verdade e boca na voz.
Nasceu do estudo quadro a quadro de "A cidade das trocas" (o Vitinho mais curtido, 1,8 mi).
Este arquivo roda DENTRO do modulo bonecos_e (exec em vivo.py) e troca _boneco/_olhos/_boca. Nao importar direto."""


def fill_stroke(cr, cor, lw=None, stroke=True, alfa=1.0):
    """igual a de bonecos_e, mas o cenario pode pedir traco mais fino (K['fino'])."""
    cr.set_source_rgba(*cor[:3], alfa)
    if stroke:
        c, w = _TR[-1]; cr.fill_preserve(); cr.set_source_rgba(*c, alfa); cr.set_line_width((lw or w) * K.get("fino", 1.0)); cr.stroke()
    else:
        cr.fill()


_linha0 = linha


def linha(cr, pts, cor=None, lw=None, alfa=1.0):
    k = K.get("fino", 1.0); _linha0(cr, pts, cor, (lw or _TR[-1][1]) * (k if cor is None or cor == LINHA else 1), alfa)


MAOS = {}                                                                # onde cada mao ficou no ultimo boneco desenhado (coordenada de tela)
PES = {}                                                                 # e onde cada tornozelo ficou (para amarrar uma corda, por exemplo)
_sapato_velho = _sapato


def _sapato(cr, cx, cy, w, L, lado):
    """sapato normal, ou pantufa de coelho (L['pantufa'] = cor), que tem olhinho e orelha que balanca."""
    c = L.get("pantufa")
    if not c: return _sapato_velho(cr, cx, cy, w, L, lado)
    t = K.get("tg", 0); cr.save(); cr.translate(cx, cy); cr.scale(lado * w / 60, w / 60); q = .16 * math.sin(t * 13)
    for a, x in ((-.75 + q, 14), (-.45 - q, 24)): cr.save(); cr.translate(x, -24); cr.rotate(a); ellipse(cr, 0, -28, 11, 32, c, lw=LW); ellipse(cr, 0, -26, 4.5, 20, cla(c, .5), stroke=False); cr.restore()
    cr.new_path(); cr.move_to(-42, 22); cr.curve_to(-50, -34, -20, -38, 14, -32); cr.curve_to(58, -30, 86, -8, 82, 22); cr.close_path(); fill_stroke(cr, c, lw=LW)
    cr.new_path(); cr.move_to(-40, 10); cr.line_to(82, 10); cr.line_to(80, 19); cr.line_to(-39, 19); cr.close_path(); cr.set_source_rgba(.13, .07, .26, .18); cr.fill()
    ar = L.get("olho_pantufa", 1.0); pi = (t % 1.9) < .09; circ(cr, 46, -10, 9 * ar, (1, 1, 1), lw=4)
    if pi: linha(cr, [(38, -10), (54, -10)], lw=4)
    else: circ(cr, 48, -10, 4.2, LINHA, stroke=False)
    circ(cr, 78, 2, 6.5, (.95, .39, .48), lw=3.5); cr.restore()


def _passada(p, passo, ergue):
    """Pe durante o ciclo: meio ciclo no chao indo pra tras, meio ciclo no ar vindo pra frente. -> dx, dy, giro"""
    p %= 1.0
    if p < 0.5:
        k = p / 0.5; g = max(0.0, (k - 0.7) / 0.3)
        return passo * (1 - 2 * k), -10 * g, 0.45 * g
    k = (p - 0.5) / 0.5; e = k * k * (3 - 2 * k)
    return passo * (-1 + 2 * e), -ergue * math.sin(math.pi * k) - 10 * max(0.0, 1 - k * 4), 0.45 * (1 - k) - 0.30 * math.sin(math.pi * k) * k


def _tubo(cr, pts, larg, cor, contorno=True, brilho=0.0):
    """Membro sem emenda: uma linha grossa que dobra macio na junta."""
    def trilho():
        cr.new_path(); cr.move_to(*pts[0])
        if len(pts) == 3:
            (x0, y0), (x1, y1), (x2, y2) = pts; q = 0.62
            a = (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q); b = (x1 + (x2 - x1) * (1 - q), y1 + (y2 - y1) * (1 - q))
            cr.line_to(*a); cr.curve_to(a[0] + (x1 - a[0]) * .8, a[1] + (y1 - a[1]) * .8, b[0] + (x1 - b[0]) * .8, b[1] + (y1 - b[1]) * .8, *b); cr.line_to(x2, y2)
        else:
            cr.line_to(*pts[1])
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if contorno:
        trilho(); cr.set_source_rgb(*LINHA); cr.set_line_width(larg + LW); cr.stroke()
    trilho(); cr.set_source_rgb(*cor[:3]); cr.set_line_width(max(1, larg - (LW if contorno else 0))); cr.stroke()
    if contorno and brilho:                                               # um risco claro so, como tinta chapada
        cr.save(); cr.translate(-larg * .17, 0); trilho(); cr.set_source_rgba(1, 1, 1, brilho); cr.set_line_width(larg * .20); cr.stroke(); cr.restore()


def _brilho(cr, x0, y0, x1, y1, larg, cor):
    nx, ny = -(y1 - y0), x1 - x0; m = math.hypot(nx, ny) or 1; nx, ny = nx / m * larg * 0.16, ny / m * larg * 0.16
    if nx > 0 or (nx == 0 and ny > 0):
        nx, ny = -nx, -ny
    cr.new_path(); cr.move_to(x0 + (x1 - x0) * .30 + nx, y0 + (y1 - y0) * .30 + ny); cr.line_to(x0 + (x1 - x0) * .74 + nx, y0 + (y1 - y0) * .74 + ny)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(1, 1, 1, 0.42 if lum(cor) > .25 else .24); cr.set_line_width(larg * 0.19); cr.stroke()


def _perna(cr, hx, hy, fx, fy, leg, legw, L, longa, dir_pe, giro, dobra, sentado):
    """Perna com joelho (cinematica inversa): o pe fica onde manda, o joelho se vira."""
    seg = leg * 0.515; dx, dy = fx - hx, fy - hy; dist = math.hypot(dx, dy) or 1
    if dist > 2 * seg * 0.998:
        k = 2 * seg * 0.998 / dist; fx, fy, dist = hx + dx * k, hy + dy * k, dist * k; dx, dy = fx - hx, fy - hy
    alt = math.sqrt(max(0.0, seg * seg - dist * dist / 4))
    alt *= min(1.0, 0.04 + (2 * seg - dist) / (0.16 * leg)); mx, my = (hx + fx) / 2, (hy + fy) / 2
    kx, ky = mx + dy / dist * alt * dobra, my - dx / dist * alt * dobra
    pts = [(hx, hy), (kx, ky), (fx, fy)]
    if longa:
        _tubo(cr, pts, legw, L["calca"], brilho=.13)
    else:
        _tubo(cr, pts, legw * 0.66, L["pele"])
        if not L["vestido"]:
            _tubo(cr, [(hx, hy), (hx + (kx - hx) * .8, hy + (ky - hy) * .8)], legw + 6, L["calca"])
    PES["u"] = cr.user_to_device(fx, fy)
    cr.save(); cr.translate(fx, fy); cr.rotate(giro * (1 if dir_pe > 0 else -1)); _sapato(cr, 0, legw * 0.4, legw, L, dir_pe); cr.restore()


def _traco_cabelo(f):
    def g(cr, *a, **k):
        _TR.append((LINHA, LW * .92))
        try: return f(cr, *a, **k)
        finally: _TR.pop()
    return g


_cabelo_tras, _cabelo_frente = _traco_cabelo(_cabelo_tras), _traco_cabelo(_cabelo_frente)


def _cabelo_giro(cr, L, rx, ry, g):
    """cabelo da frente; de lado (g != 0) a franja anda pro lado do rosto e os tufos do careca giram junto."""
    if not g or L["tipo"] != "careca": return _cabelo_frente(cr, L, rx, ry)
    lg, v = (1 if g > 0 else -1), abs(g); cor = L["cabelo"]
    _TR.append((LINHA, LW * .92))
    pts = [(-lg * rx * (.98 - .14 * v), -ry * .16, ry * .22), (-lg * rx * (1.0 - .06 * v), ry * .08, ry * .20), (-lg * rx * (1.02 - .04 * v), ry * .30, ry * .15)]
    _bolhas(cr, pts, cor); _TR.pop()
    cr.new_path(); cr.set_source_rgba(1, 1, 1, .35); cr.set_line_width(9); cr.save(); cr.scale(rx * .7, ry * .76); cr.arc(0, 0, 1, math.radians(215), math.radians(255)); cr.restore(); cr.stroke()


def _nuca(cr, rx, ry, cor):
    cr.new_path(); cr.move_to(-rx * 1.1, -ry * 0.18); cr.curve_to(-rx * .5, ry * .16, rx * .5, ry * .16, rx * 1.1, -ry * 0.18)
    cr.line_to(rx * 1.1, ry * .52)
    for i in range(5):
        x0 = rx * (1.0 - i * 0.4); cr.curve_to(x0, ry * .78, x0 - rx * .4, ry * .78, x0 - rx * .4, ry * .6)
    cr.close_path(); fill_stroke(cr, cor, lw=LW)
    for i in (-2, -1, 0, 1, 2):
        linha(cr, [(i * rx * .3, ry * .18), (i * rx * .27, ry * .42)], esc(cor, 0.22), 4)


def _nuca_cabelo(cr, L, rx, ry, t):
    """cabeca vista de costas, cada cabelo do seu jeito."""
    tp, cor = L["tipo"], L["cabelo"]; som = esc(cor, .28)
    if tp == "cacheado":
        cr.save(); _cabeca_path(cr, rx - LW / 2, ry - LW / 2); cr.clip()
        pts = [(math.cos(a * 1.047 + j * .5) * rx * r, math.sin(a * 1.047 + j * .5) * ry * r - 4, ry * .25) for j, r in enumerate((.88, .48)) for a in range(6)] + [(0, 0, ry * .25)]
        for i, (x, y, r) in enumerate(pts):
            cr.new_path(); cr.arc(x, y, r * .72, i * 2.1, i * 2.1 + 3.6); cr.set_source_rgb(*(som if i % 2 else cla(cor, .16))); cr.set_line_width(5); cr.stroke()
        cr.restore(); return
    cr.save(); _cabeca_path(cr, rx - LW / 2, ry - LW / 2); cr.clip()
    cr.new_path(); cr.move_to(-rx * 1.1, ry * .52); cr.curve_to(-rx * .5, ry * .72, rx * .5, ry * .72, rx * 1.1, ry * .52); cr.line_to(rx * 1.1, ry * 1.2); cr.line_to(-rx * 1.1, ry * 1.2); cr.close_path(); cr.set_source_rgba(.13, .07, .26, .16); cr.fill()
    cr.save(); cr.scale(rx * .70, ry * .74); cr.new_path(); cr.arc(0, 0, 1, 3.6, 4.5); cr.restore(); cr.set_source_rgba(1, 1, 1, .26); cr.set_line_width(12); cr.stroke(); cr.restore()
    if tp in ("coque", "marias"):
        linha(cr, [(0, -ry * .96), (0, ry * .55)] if tp == "marias" else [(0, -ry * .5), (0, -ry * .2)], som, 5)
    if tp == "longo":
        q = 7 * math.sin(t * 2.2); rrect(cr, -rx * .80 + q * .3, -ry * .1, rx * 1.6, ry * 1.55, 40, cor, lw=LW)
        ret(cr, -rx * .80 + q * .3 + LW, -ry * .3, rx * 1.6 - 2 * LW, ry * .7, cor)
        for i in (-1, 0, 1): linha(cr, [(i * rx * .42, ry * .35), (i * rx * .42 + q, ry * 1.2)], som, 5)
    if tp == "rabo":
        q = 9 * math.sin(t * 2.6); cr.new_path(); cr.move_to(-16, -ry * .42); cr.curve_to(-44, ry * .3, -30 + q, ry * .9, q, ry * 1.25); cr.curve_to(30 + q, ry * .9, 44, ry * .3, 16, -ry * .42); cr.close_path(); fill_stroke(cr, cla(cor, .06), lw=LW); circ(cr, 0, -ry * .42, 15, L["cor2"], lw=5)
    if tp == "bone":
        cr.save(); _cabeca_path(cr, rx - LW / 2, ry - LW / 2); cr.clip()
        cr.new_path(); cr.move_to(-rx * .46, ry * .66); cr.curve_to(-rx * .40, ry * .22, rx * .40, ry * .22, rx * .46, ry * .66); cr.close_path(); fill_stroke(cr, esc(L["sobr"] or cor, .15), lw=LW * .9)
        rrect(cr, -rx * 1.1, ry * .62, rx * 2.2, ry * .13, 4, som, lw=LW * .9); ret(cr, -rx * 1.1, ry * .76, rx * 2.2, ry * .5, esc(L["sobr"] or cor, .15)); circ(cr, 0, ry * .69, 7, cla(cor, .4), lw=4)
        for a in (-1, 1): cr.new_path(); cr.move_to(a * rx * .12, -ry * .95); cr.curve_to(a * rx * .5, -ry * .5, a * rx * .55, 0, a * rx * .5, ry * .6); cr.set_source_rgb(*som); cr.set_line_width(5); cr.stroke()
        cr.restore(); circ(cr, 0, -ry * .97, 11, cor, lw=LW * .9)


def _palpebra_k(t, semente):
    """0 aberto .. 1 fechado: fecha em 2 quadros, segura 1, abre em 3. Cada boneco pisca na sua hora."""
    if t < .32: return 0.0                                                    # ninguem comeca um plano de olho fechado
    per = 2.3 + (semente * 0.77) % 1.5; u = (t + semente * 1.37) % per
    if int((t + semente * 1.37) / per) % 3 == 1 and u > 0.30:
        u -= 0.30                                                       # de vez em quando pisca duas vezes
    if u < 0.07: return u / 0.07
    if u < 0.11: return 1.0
    return max(0.0, 1 - (u - 0.11) / 0.1) if u < 0.21 else 0.0


def _olhos(cr, L, t, esp, r, ey, olhar, modo, pup, semente, verm, gx=None):
    for sx in (-1, 1):
        cr.save()
        if gx: cr.translate(gx(sx * esp)[0], 0); cr.scale(gx(sx * esp)[1], 1)
        else: cr.translate(sx * esp, 0)
        _olho(cr, L, t, sx, r, ey, olhar, modo, pup, semente, verm); cr.restore()


def _olho(cr, L, t, sx, r, ey, olhar, modo, pup, semente, verm):
    pk = _palpebra_k(t, semente) if modo in ("normal", "palpebra") else 0.0; x = 0
    for _ in (0,):
        if modo == "riso":
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(7)
            cr.arc(x, ey + r * 0.5, r * 0.8, math.radians(205), math.radians(335)); cr.stroke(); continue
        if modo == "fechado" or pk > 0.8:
            cr.new_path(); cr.set_source_rgb(*LINHA); cr.set_line_width(7)
            cr.arc(x, ey - r * 0.5, r * 0.8, math.radians(25), math.radians(155)); cr.stroke(); continue
        if modo == "espiral":                                                 # tonto: a pupila vira um caracol que gira
            circ(cr, x, ey, r, (1, 1, 1)); cr.new_path()
            for i in range(49): a = i * .27 + sx * t * 7; q = r * .80 * i / 48; cr.line_to(x + q * math.cos(a), ey + q * math.sin(a))
            cr.set_source_rgb(*LINHA); cr.set_line_width(6); cr.stroke(); continue
        circ(cr, x, ey, r, (1.0, 0.88, 0.88) if verm else (1, 1, 1))
        cr.save(); cr.new_path(); cr.arc(x, ey, r - LW / 2, 0, 2 * math.pi); cr.clip()
        ir = r * 0.62 * pup * K["pupila"]
        px, py = x - sx * r * 0.08 + olhar[0] * r * 0.34, ey + olhar[1] * r * 0.3
        circ(cr, px, py, ir, L["iris"], stroke=False)
        circ(cr, px, py, ir * 0.58, (0.10, 0.07, 0.10), stroke=False)
        cr.new_path(); cr.arc(px, py, ir * .80, .5, 2.64); cr.set_source_rgba(*cla(L["iris"], .45), .9); cr.set_line_width(ir * .22); cr.stroke()
        cr.new_path(); cr.arc(px, py, ir, 0, 6.3); cr.set_source_rgb(*esc(L["iris"], .6)); cr.set_line_width(3); cr.stroke()
        circ(cr, px + ir * 0.36, py - ir * 0.4, ir * 0.32, (1, 1, 1), stroke=False); circ(cr, px - ir * 0.42, py + ir * 0.38, ir * 0.14, (1, 1, 1), stroke=False)
        cr.new_path(); cr.arc(x, ey, r, math.pi, 2 * math.pi); cr.curve_to(x + r * .6, ey - r * .62, x - r * .6, ey - r * .62, x - r, ey); cr.set_source_rgba(.2, .15, .35, .20); cr.fill()
        cob = max(0.8 if modo == "palpebra" else 0.0, 2 * pk)
        if cob > 0.02:
            ret(cr, x - r - 4, ey - r - 4, 2 * r + 8, r * cob + 4, L["pele"])
            linha(cr, [(x - r, ey - r + r * cob), (x + r, ey - r + r * cob)], lw=LW + 1)
        cr.restore()
        cr.new_path(); cr.arc(x, ey, r, 0, 2 * math.pi); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()


_boca_velha = _boca


def _boca(cr, tipo, y, larg, t, fala):
    """fala: UMA boca so, que abre, fecha e muda de largura sem trocar de desenho (o ritmo vem de vivo.voz_em)."""
    if not fala and tipo == "tremida":                                        # onda larga e fina: a antiga, curtinha e grossa, virava bigode de longe
        cr.new_path(); w = larg * .62
        for i in range(25): u = i / 24; xx = -w + 2 * w * u; yy = y + 7 + math.sin(u * 12.0 + t * 9) * 5.5 - math.sin(u * math.pi) * 7; cr.line_to(xx, yy) if i else cr.move_to(xx, yy)
        cr.set_source_rgb(*LINHA); cr.set_line_width(LW - .5); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke(); return
    if not fala:
        return _boca_velha(cr, tipo, y, larg, t, False)
    ab, lg = VOZ_EM() if VOZ_EM else (abs(math.sin(t * 6)), 1.0)
    triste = tipo in ("triste", "tremida")
    w = larg * (.40 + .24 * lg + .05 * ab) * (.92 if triste else 1); canto = (6 if triste else -7) * lg
    if ab < .07:
        cr.new_path(); cr.move_to(-w * .8, y + canto * .5); cr.curve_to(-w * .3, y - canto * .7, w * .3, y - canto * .7, w * .8, y + canto * .5)
        cr.set_source_rgb(*LINHA); cr.set_line_width(LW + 1.5); cr.stroke(); return
    h = 7 + 50 * ab; y0 = y - 5 - 7 * ab; red = 1 - min(1, lg)                 # red = boca redonda (o, u)
    if triste:                                                                # canto pra baixo e labio de cima em arco: fala sem parecer sorriso
        h *= .86; c_ = y0 + h * (.62 + .10 * (1 - red)); cr.new_path(); cr.move_to(-w * .94, c_)
        cr.curve_to(-w * .80, y0 - h * .10, -w * .42, y0 - h * .16, 0, y0 - h * .16); cr.curve_to(w * .42, y0 - h * .16, w * .80, y0 - h * .10, w * .94, c_)
        cr.curve_to(w * .92, y0 + h * 1.04, w * .45, y0 + h * .96, 0, y0 + h * .94); cr.curve_to(-w * .45, y0 + h * .96, -w * .92, y0 + h * 1.04, -w * .94, c_)
    else:
        cr.new_path(); cr.move_to(-w, y0 + canto + h * .30 * red)
        cr.curve_to(-w * .75, y0 - h * .22 * red, w * .75, y0 - h * .22 * red, w, y0 + canto + h * .30 * red)
        cr.curve_to(w * 1.02, y0 + h * .72, w * .55, y0 + h, 0, y0 + h); cr.curve_to(-w * .55, y0 + h, -w * 1.02, y0 + h * .72, -w, y0 + canto + h * .30 * red)
    cr.close_path(); p = cr.copy_path(); cr.set_source_rgb(.55, .13, .19); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(p); cr.clip()
    ellipse(cr, 0, y0 + h * 1.05, w * .68, h * .46, (.94, .47, .47), stroke=False)
    ret(cr, -w * 1.1, y0 - h * .3, 2.2 * w, h * .3 + min(13, h * .34), (1, 1, 1)); cr.restore()
    cr.new_path(); cr.append_path(p); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()


VOZ_EM = None
EXPR["tonto"] = (14, -4, "espiral", 1.0, "tremida")


def _boneco(cr, x, y, s, t, L, andar=0.0, be=8, bd=8, ae=0, ad=0, olhar=(0, 0), expr="neutro", fala=False,
           cab=0.0, pulo=0.0, inclina=0.0, vira=1, sentado=False, frente=(False, False), semente=0.0,
           lagrima=False, verm=False, sombra=True, mao_e=None, mao_d=None, treme=0.0, corar=0.0, so_busto=False, costas=False,
           quadril=0.0, agacha=0.0, curva=0.0, corre=0.0, fundo_z=False, chuta=None, dedo=(False, False), peito=0.0, pernas_x=None, pe_vira=None, amassa=0.0, alcance=1.0, giro=0.0, giro_c=None):
    """(x,y) = ponto entre os pes. be/bd = elevacao dos bracos p/ fora (0 = caido, 90 = horizontal, 170 = p/ cima);
    ae/ad = dobra do cotovelo (positivo continua o giro, negativo dobra p/ dentro). mao_e/mao_d = fn(cr, hx, hy)."""
    ad_ = L["adulto"]
    hip, leg, legw = (290, 250, 66) if ad_ else (190, 150, 60)
    tw, th = (204, 250) if ad_ else (170, 190)
    arm, armw = (198, 55) if ad_ else (136, 50)
    hrx, hry = (124, 114) if ad_ else (130, 117)
    er, esp = (31, 40) if ad_ else (38, 45)
    er, esp = er * K["olho"], esp * (1 + (K["olho"] - 1) * 0.8)
    _kc = K["corpo"] if not ad_ else (1 + (K["corpo"] - 1) * 0.5)
    hip, leg, th, arm = hip * _kc, leg * _kc, th * _kc, arm * _kc
    tw *= L["largo"]
    if sentado:
        hip, leg = hip - 90, leg - 90
    pele, camisa, calca = L["pele"], L["camisa"], L["calca"]
    giro = 0.0 if costas else max(-1.0, min(1.0, giro)); gc = giro if giro_c is None else giro_c            # giro da cabeca (0 = de frente, 1 = tres quartos pro lado de +x); giro_c = o do corpo
    lg_, vg = (1 if gc >= 0 else -1), abs(gc); lh, vh = (1 if giro >= 0 else -1), abs(giro)
    if vg > .3: tw *= 1 - .10 * vg
    cr.save()
    cr.translate(x + (math.sin(t * 47) * treme if treme else 0), y - pulo); cr.scale(s * vira, s)
    if sombra and not so_busto:
        cr.save(); cr.set_source_rgba(0.1, 0.06, 0.2, 0.2); cr.translate(0, 8); cr.scale(tw * 0.78, 20)
        cr.arc(0, 0, 1, 0, 2 * math.pi); cr.fill(); cr.restore()
    if K["mola"] and not so_busto:
        _m = math.sin(t * 5.2 + semente * 3.1)
        cr.scale(1 - 0.035 * K["mola"] * _m, 1 + 0.045 * K["mola"] * _m)
    if inclina:
        cr.rotate(math.radians(inclina))
    fase = andar * 2 * math.pi
    if amassa:                                   # estica (+) ou achata (-) o corpo todo, presa no chao
        cr.scale(1 - 0.5 * amassa, 1 + amassa)
    bob = (abs(math.sin(fase)) * (9 + 13 * corre) - 7) if andar else math.sin(t * 2.2 + semente * 2.0) * 2.4
    bob -= agacha
    if andar:
        bal_ = math.sin(fase)
        if fundo_z:
            be, bd = be + 14 + 12 * bal_, bd + 14 - 12 * bal_; ae, ad = ae - 30 - 18 * bal_, ad - 30 + 18 * bal_
            quadril += 9 * bal_
        else:
            am = 26 + 22 * corre; dob = 20 + 62 * corre
            we, wd = max(0.0, 1 - max(0, be - 20) / 45), max(0.0, 1 - max(0, bd - 20) / 45)      # braco que ja esta levantado (acenando, segurando) nao balanca
            if vg > .3:                                                # de lado: mao de ca vai atras do quadril e volta; a de la some atras do corpo
                if lg_ > 0: be, bd, ae, ad = be + (14 + am * bal_) * we, bd + (am * bal_ - 5) * wd, ae - dob * we, ad + dob * wd
                else: be, bd, ae, ad = be + (am * bal_ - 5) * we, bd + (14 + am * bal_) * wd, ae + dob * we, ad - dob * wd
            else:
                be, bd = be + am * bal_ * we, bd + am * bal_ * wd; ae, ad = ae - dob * we, ad + dob * wd
        curva += 2.2 * math.sin(fase * 1.0 + 0.6)
    topo = -(hip + th - 22) - bob            # linha do queixo / topo do tronco antigo
    ty = topo + (28 if ad_ else 22)          # topo do tronco (sobra um pescocinho)
    tth = -hip - bob + 22 - ty               # altura do tronco
    longa_p = L["perna"] != "curta" and not L["vestido"]
    # ---- bracos
    def braco(lado, ang, cot, mao):
        sx, sy = lado * (tw * 0.42 + 1) + (-lg_ * tw * .10 * vg if lado == lg_ else lg_ * tw * .16 * vg), ty + 31
        a1 = math.radians(ang) * (-lado)
        c1 = arm * 0.5 * alcance
        ex, ey = sx - math.sin(a1) * c1, sy + math.cos(a1) * c1
        a2 = a1 + math.radians(cot) * (-lado)
        hx, hy = ex - math.sin(a2) * c1, ey + math.cos(a2) * c1
        longa = L["manga"] == "longa"
        cant = (L.get("manga_cor") or camisa) if longa else pele
        lb = armw * (1.16 if longa else 0.84)
        cm = L.get("manga_cor") or camisa
        if alcance >= .5: _tubo(cr, [(sx, sy), (ex, ey), (hx, hy)], lb, cant)
        fx_, fy_ = (ex, ey) if longa else (sx + (ex - sx) * 0.86, sy + (ey - sy) * 0.86)
        if longa:
            _brilho(cr, sx, sy, ex, ey, lb, cm)
        else:
            _tubo(cr, [(sx, sy), (fx_, fy_)], lb * 1.42, cm); _brilho(cr, sx, sy, fx_, fy_, lb * 1.42, cm)
        if alcance < .5: return                                        # alcance pequeno = so a manga (as maos da cena sao as maozonas)
        if dedo[0 if lado < 0 else 1]:
            _tubo(cr, [(hx, hy), (hx - math.sin(a2) * armw * 1.25, hy + math.cos(a2) * armw * 1.25)], armw * 0.42, pele)
        circ(cr, hx, hy, armw * 0.55, pele, lw=LW); MAOS[lado] = cr.user_to_device(hx, hy)
        if dedo[0 if lado < 0 else 1]:
            _tubo(cr, [(hx - math.sin(a2) * armw * .3, hy + math.cos(a2) * armw * .3), (hx - math.sin(a2) * armw * 1.2, hy + math.cos(a2) * armw * 1.2)], armw * 0.36, pele, contorno=False)
        if mao:
            mao(cr, hx, hy)

    def tronco_tf():                                                    # daqui pra cima gira em volta do quadril
        cr.translate(quadril, -hip - bob); cr.rotate(math.radians(curva)); cr.scale(1 + 0.10 * peito, 1 + 0.035 * peito); cr.translate(0, hip + bob)
    tras = [False, False]
    if vg > .3:                                                         # de lado, o braco de la fica atras do corpo e das pernas
        i = 1 if lg_ > 0 else 0
        if not frente[i]: tras[i] = True; cr.save(); tronco_tf(); braco(lg_, (be, bd)[i], (ae, ad)[i], (mao_e, mao_d)[i]); cr.restore()
    # ---- pernas
    if not so_busto:
        esp_q = legw * 0.58
        passo = (76 if ad_ else 54) * (1 + 0.55 * corre)
        ergue = (46 if ad_ else 34) * (1 + 1.1 * corre)
        yt = -(hip - leg)                                              # altura do tornozelo no chao
        for lado in (-1, 1):
            hx0, hy0_ = lado * esp_q + quadril, -hip - bob
            fx, fy, gira_pe, dir_pe = lado * esp_q, yt, 0.0, lado
            if andar:
                px_, py_, gira_pe = _passada(andar + (0.0 if lado > 0 else 0.5), passo, ergue)
                if fundo_z:
                    fx, fy = lado * esp_q * 0.8, yt + py_ * 0.9 + px_ * 0.16; gira_pe = 0
                else:
                    fx, fy, dir_pe = lado * esp_q * 0.35 + px_, yt + py_, 1
                if corre:
                    fy -= max(0.0, abs(math.sin(fase)) - 0.55) * 34 * corre
            elif pulo > 6:
                kk = min(1.0, pulo / 60); fx += lado * 16 * kk; fy -= (26 if lado > 0 else 10) * kk; gira_pe = lado * 0.35 * kk
            if chuta and chuta[0] == lado:
                fx, fy, gira_pe = fx + chuta[1], fy + chuta[2], -chuta[1] / 170.0; dir_pe = 1
            elif vg > .3 and not pulo > 6:
                fx = lado * esp_q * (1 - .22 * vg); hx0 = lado * esp_q * (1 - .22 * vg) + quadril; dir_pe = lg_
            if pernas_x:
                fx += pernas_x[0 if lado < 0 else 1]
            if pe_vira:
                dir_pe = pe_vira
            _perna(cr, hx0, hy0_, fx, fy, leg, legw, L, longa_p, dir_pe, gira_pe, 1 if (andar and not fundo_z) or chuta else lado, sentado); PES[lado] = PES["u"]
        if L["vestido"]:
            _bs = (math.sin(fase - 0.7) * 16 if andar else math.sin(t * 2.0 + semente) * 5) - quadril * 0.3
            cr.new_path(); cr.move_to(-tw * 0.46 + quadril, -hip - 40 - bob); cr.line_to(tw * 0.46 + quadril, -hip - 40 - bob)
            cr.line_to(tw * 0.68 + _bs + quadril, -hip + leg * 0.45 - bob)
            cr.curve_to(tw * 0.3 + _bs, -hip + leg * 0.52 - bob, -tw * 0.3 + _bs, -hip + leg * 0.52 - bob, -tw * 0.68 + _bs + quadril, -hip + leg * 0.45 - bob)
            cr.close_path(); fill_stroke(cr, camisa, lw=LW)
            for i in (-1, 0, 1):
                linha(cr, [(i * tw * 0.2 + quadril, -hip - bob), (i * tw * 0.3 + _bs + quadril, -hip + leg * 0.4 - bob)], esc(camisa, 0.22), 4.5)
        else:
            cr.save(); cr.translate(quadril, 0)
            if vg > .3: cr.scale(1 - .12 * vg, 1)
            rrect(cr, -esp_q - legw / 2, -hip - bob - legw * 0.55, 2 * esp_q + legw, legw * 0.82, 16, calca)
            ret(cr, -esp_q - legw / 2 + LW / 2, -hip - bob - 4, 2 * esp_q + legw - LW, legw * 0.32, calca)
            linha(cr, [(0, -hip - bob + 6), (0, -hip - bob + legw * 0.34)], lw=LW); cr.restore()

    if not so_busto:
        _extra(cr, L, "pernas", tw=tw, ty=ty, tth=tth, hip=hip, bob=bob, leg=leg, t=t)
    cr.save(); tronco_tf()
    hy0 = topo - (98 if not ad_ else 96)
    hrot = math.radians(cab + math.sin(t * 1.3 + semente * 2.1) * 1.3)
    cr.save(); _cabeca_tf(cr, hy0, hry, hrot); _cabelo_tras(cr, L, hrx, hry); cr.restore()
    # ---- pescoco
    rrect(cr, -24, topo - 22, 48, ty - topo + 44, 12, pele)
    ret(cr, -24 + LW / 2, topo - 4, 48 - LW, 16, esc(pele, 0.2))
    # ---- tronco
    if L["estampa"] == "capuz":
        ellipse(cr, 0, ty + 6, tw * 0.47, 50, esc(camisa, 0.14))
    cr.new_path(); r1, r2 = 44, (54 if not L["vestido"] else 22); w1, w2 = tw * .43, tw * .5
    cr.arc(w1 - r1, ty + r1, r1, -math.pi / 2, -.10); cr.arc(w2 - r2, ty + tth - r2, r2, -.05, math.pi / 2)
    cr.arc(-w2 + r2, ty + tth - r2, r2, math.pi / 2, math.pi + .05); cr.arc(-w1 + r1, ty + r1, r1, math.pi + .10, 3 * math.pi / 2)
    cr.close_path(); tp = cr.copy_path()
    cr.set_source_rgb(*camisa); cr.fill()
    cr.save(); cr.new_path(); cr.append_path(tp); cr.clip()
    est = L["estampa"]
    if vg: cr.translate(gc * tw * .10, 0)
    if est == "estrela":
        estrela(cr, 0, ty + tth * 0.52, tth * 0.22, L["cor2"])
    elif est == "listras":
        for i in range(5):
            ret(cr, -tw / 2, ty + 22 + i * 40, tw, 18, L["cor2"])
    elif est == "listras_v":
        for i in range(4):
            ret(cr, -tw / 2 + 20 + i * (tw / 4), ty, 13, tth, L["cor2"])
    elif est == "xadrez":
        for i in range(6):
            ret(cr, -tw / 2 + i * (tw / 5) - 8, ty, 12, tth, L["cor2"], 0.55)
            ret(cr, -tw / 2, ty + i * (tth / 5) - 8, tw, 12, L["cor2"], 0.55)
    elif est == "avental":
        if costas:
            for a in (-1, 1): linha(cr, [(a * tw * .30, ty - 6), (a * tw * .05, ty + tth * .50)], L["cor2"], 13)
            ret(cr, -tw, ty + tth * .50, 2 * tw, 17, L["cor2"])
            for a in (-1, 1): ellipse(cr, a * 24, ty + tth * .53, 23, 14, L["cor2"], lw=4.5); linha(cr, [(a * 6, ty + tth * .56), (a * 20, ty + tth * .86)], L["cor2"], 12)
            circ(cr, 0, ty + tth * .53, 10, L["cor2"], lw=4.5)
        else:
            rrect(cr, -tw * 0.36, ty + 40, tw * 0.72, tth, 16, L["cor2"])
            rrect(cr, -tw * 0.2, ty + tth * 0.55, tw * 0.4, tth * 0.26, 10, esc(L["cor2"], 0.1), lw=4.5)
    elif est == "capuz":
        rrect(cr, -tw * 0.28, ty + tth * 0.56, tw * 0.56, tth * 0.3, 18, esc(camisa, 0.12), lw=4.5)
        linha(cr, [(-16, ty + 20), (-20, ty + 78)], (0.96, 0.96, 0.98), 5); linha(cr, [(16, ty + 20), (20, ty + 78)], (0.96, 0.96, 0.98), 5)
    elif est == "bolinhas":
        for i in range(4):
            for j in range(4):
                circ(cr, -tw / 2 + 28 + i * tw / 4 + (j % 2) * 16, ty + 28 + j * tth / 4, 8.5, L["cor2"], stroke=False)
    elif est == "coracao":
        coracao(cr, 0, ty + tth * 0.5, tth * 0.16, L["cor2"], stroke=False)
    elif est == "gravata":
        poly(cr, [(-14, ty + 16), (14, ty + 16), (20, ty + tth * 0.6), (0, ty + tth * 0.72), (-20, ty + tth * 0.6)], L["cor2"])
    # tinta chapada: faixa de sombra na barra da camisa e sombra do queixo (recorte seco, sem degrade)
    cr.new_path(); cr.move_to(-tw, ty + tth * .74); cr.curve_to(-tw * .3, ty + tth * .78, tw * .3, ty + tth * .78, tw, ty + tth * .74); cr.line_to(tw, ty + tth + 20); cr.line_to(-tw, ty + tth + 20); cr.close_path(); cr.set_source_rgba(.13, .07, .26, .15); cr.fill()
    ellipse(cr, 0, ty - 6, tw * .34, 40, (.13, .07, .26), stroke=False, alfa=.16)
    if costas:
        ellipse(cr, 0, ty - 8, 34, 14, pele)
    elif est != "capuz":                                             # gola
        ellipse(cr, 0, ty - 2, 31, 17, pele); ret(cr, -26, ty - 12, 52, 12, esc(pele, 0.2))
        ellipse(cr, 0, ty - 2, 31, 17, (0, 0, 0), stroke=True, alfa=0.0)
    cr.restore()
    cr.new_path(); cr.append_path(tp); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    if not costas:
        _extra(cr, L, "tronco", tw=tw, ty=ty, tth=tth, t=t)
    if L["corrente"]:
        for cor_c, lw_c in ((LINHA, 7.5), ((0.86, 0.88, 0.93), 4)):
            cr.new_path(); cr.move_to(-25, ty + 1); cr.curve_to(-20, ty + (10 if costas else 34), 20, ty + (10 if costas else 34), 25, ty + 1)
            cr.set_source_rgb(*cor_c); cr.set_line_width(lw_c)
            if lw_c < 5:
                cr.set_dash([5, 3.5])
            cr.stroke(); cr.set_dash([])
    if not frente[0] and not tras[0]:
        braco(-1, be, ae, mao_e)
    if not frente[1] and not tras[1]:
        braco(1, bd, ad, mao_d)
    # ---- cabeca
    cr.save(); _cabeca_tf(cr, hy0, hry, hrot)
    if L["tipo"] in ("cacheado", "coque", "marias"):               # volume que fica acima dos ombros: redesenha por cima
        _cabelo_tras(cr, L, hrx, hry)
    ph = math.radians(33) * giro

    def gx(u):
        a = math.asin(max(-.96, min(.96, u / hrx))); return hrx * math.sin(a + ph), max(.38, math.cos(a + ph) / math.cos(a))
    cx_ = hrx * math.sin(ph)                                          # onde foi parar o meio do rosto
    for sx in (-1, 1) if not vh else ():                             # orelhas
        ellipse(cr, sx * (hrx + 2), hry * 0.2, hry * 0.17, hry * 0.2, pele)
        cr.new_path(); cr.set_source_rgb(*esc(pele, 0.38)); cr.set_line_width(4.5)
        cr.arc(sx * (hrx + 5), hry * 0.2, hry * 0.1, math.radians(60 if sx > 0 else 120) - 1.6, math.radians(60 if sx > 0 else 120) + 1.6)
        cr.stroke()
    _cabeca_path(cr, hrx, hry); hp = cr.copy_path()
    cr.set_source_rgb(*pele); cr.fill()
    if costas:                                                     # visto de costas: so cabelo
        cr.new_path(); cr.append_path(hp)
        if L["tipo"] == "careca":
            cr.save(); cr.new_path(); cr.append_path(hp); cr.clip(); _nuca(cr, hrx, hry, L["cabelo"]); cr.restore(); cr.new_path(); cr.append_path(hp); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
            for sx in (-1, 1):
                _bolhas(cr, [(sx * hrx * 0.98, -hry * 0.02, hry * 0.2), (sx * hrx * 0.96, hry * 0.24, hry * 0.17)], L["cabelo"])
            _extra(cr, L, "nuca", hrx=hrx, hry=hry, t=t)
        else:
            fill_stroke(cr, L["cabelo"], lw=LW); _nuca_cabelo(cr, L, hrx, hry, t)
            _extra(cr, L, "nuca", hrx=hrx, hry=hry, t=t)
        cr.restore()
        if frente[0]:
            braco(-1, be, ae, mao_e)
        if frente[1]:
            braco(1, bd, ad, mao_d)
        cr.restore(); cr.restore()
        return
    cr.save(); cr.new_path(); cr.append_path(hp); cr.clip()
    bi, bo, modo, pup, bc = EXPR[expr]
    ey = 12
    for sx in (-1, 1):
        ellipse(cr, (gx(sx * esp)[0] + sx * (hrx * .7 - esp) * gx(sx * esp)[1]) if vh else sx * hrx * 0.7, ey + er + 14, 21 + 8 * corar, 14 + 5 * corar, mix(pele, (0.95, 0.35, 0.35), 0.45 + 0.4 * min(1, corar)),
                stroke=False, alfa=min(1.0, 0.75 + 0.25 * corar))
    g = cairo.RadialGradient(-hrx * .3, -hry * .35, hrx * .35, -hrx * .05, 0, hrx * 1.12)
    g.add_color_stop_rgba(0, 1, .95, .82, .20); g.add_color_stop_rgba(.45, 1, .9, .8, 0); g.add_color_stop_rgba(.72, .35, .10, .22, 0); g.add_color_stop_rgba(1, .35, .10, .22, .17)
    cr.set_source(g); cr.paint()
    if L["barba"]:
        cr.new_path(); cr.move_to(-hrx - 6, hry * 0.0); cr.curve_to(-hrx * 0.62, hry * 0.3, -hrx * 0.4, hry * 0.36, 0, hry * 0.34)
        cr.curve_to(hrx * 0.4, hry * 0.36, hrx * 0.62, hry * 0.3, hrx + 6, hry * 0.0)
        cr.line_to(hrx + 6, hry + 6); cr.line_to(-hrx - 6, hry + 6); cr.close_path(); fill_stroke(cr, L["barba"])
        for i in (-2, -1, 1, 2):
            linha(cr, [(i * hrx * 0.24, hry * 0.62), (i * hrx * 0.22, hry * 0.8)], cla(L["barba"], 0.25), 4)
    cr.restore()
    cr.new_path(); cr.append_path(hp); cr.set_source_rgb(*LINHA); cr.set_line_width(LW); cr.stroke()
    if vh:                                                            # de lado: so a orelha de ca, por cima do rosto
        ox_ = -lh * hrx * (1.015 - .27 * vh)
        ellipse(cr, ox_, hry * .24, hry * .16, hry * .21, pele)
        cr.new_path(); cr.set_source_rgb(*esc(pele, .38)); cr.set_line_width(4.5); cr.arc(ox_ + lh * 3, hry * .24, hry * .09, -1.7 if lh < 0 else 1.45, 1.7 if lh < 0 else 4.85); cr.stroke()
    if L["sardas"]:
        cr.save(); cr.new_path(); cr.append_path(hp); cr.clip()
        for sx in (-1, 1):
            for dx, dy in ((-10, 0), (5, -7), (14, 5)):
                circ(cr, sx * hrx * 0.6 * (1 - .3 * vh) + cx_ * .8 + dx, ey + er + 14 + dy, 3.2, esc(pele, 0.45), stroke=False)
        cr.restore()
    _olhos(cr, L, t, esp, er, ey, olhar, modo, pup, semente, verm or expr == "choro", gx if vh else None)
    if L.get("cilios"):
        for sx in (-1, 1):
            Xc, wc = gx(sx * esp); fech = modo in ("riso", "fechado") or _palpebra_k(t, semente) > .8
            for j in range(3):
                if fech: a_ = (-1.05 + .42 * j) if modo == "riso" else (.95 - .42 * j); r0_, r1_ = er * .78, er * .78 + 15; yc = ey + er * (.5 if modo == "riso" else -.5)
                else: a_ = -.98 + .40 * j; r0_, r1_ = er + 1, er + 17 - 2 * abs(j - 1); yc = ey
                cr.new_path(); cr.move_to(Xc + sx * r0_ * math.cos(a_) * wc, yc + r0_ * math.sin(a_)); cr.line_to(Xc + sx * (r1_ * math.cos(a_ - .08) * wc + 2), yc + r1_ * math.sin(a_ - .08)); cr.set_source_rgb(*LINHA); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if L.get("brinco"):
        for bx_ in ((-lh * hrx * (1.015 - .27 * vh),) if vh else (-hrx - 5, hrx + 5)): circ(cr, bx_, hry * .50, 10, L["brinco"], lw=5)
    if L["oculos"]:
        (xe, we), (xd, wd) = gx(-esp), gx(esp)
        for X_, w_ in ((xe, we), (xd, wd)):
            cr.save(); cr.translate(X_, ey); cr.scale(w_, 1); cr.new_path(); cr.arc(0, 0, er + 8, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgba(1, 1, 1, 0.16); cr.fill_preserve(); cr.set_source_rgb(*LINHA); cr.set_line_width(5.5); cr.stroke()
        linha(cr, [(xe + (er + 8) * we, ey - 4), (xd - (er + 8) * wd, ey - 4)], lw=5.5)
        if vh: linha(cr, [((xe if lh > 0 else xd) - lh * (er + 8), ey - 4), (-lh * hrx * (.97 - .27 * vh), ey + 4)], lw=5.5)
    # sobrancelhas (grossas, cor do cabelo escurecida)
    cs = L["sobr"] or (esc(L["cabelo"], 0.55) if lum(L["cabelo"]) < 0.6 else esc(L["cabelo"], 0.3))
    by = ey - er - 13
    cr.set_source_rgb(*cs); cr.set_line_width(8)
    for sx in (-1, 1):
        bi2 = bi + (8 if (expr == "pensativo" and sx == 1) else 0); Xb, wb = gx(sx * esp)
        x0, y0, x1, y1 = Xb - sx * er * 0.82 * wb, by - bi2, Xb + sx * er * 0.9 * wb, by - bo
        cr.new_path(); cr.move_to(x0, y0); cr.curve_to(x0 + (x1 - x0) * 0.35, y0 - 7, x0 + (x1 - x0) * 0.7, y1 - 7, x1, y1)
        cr.stroke()
    # nariz
    cr.new_path(); cr.set_source_rgb(*esc(pele, 0.62)); cr.set_line_width(5)
    ny = ey + er * 0.95
    if vh > .3:                                                       # nariz de lado: um biquinho que aponta pra onde ele olha
        cr.save(); cr.translate(cx_ * .98, ny); cr.scale(lh, 1); cr.move_to(-3, -17); cr.curve_to(6, -9, 17, -1, 13, 5); cr.curve_to(9, 9, 2, 8, -4, 6); cr.set_line_width(5.5); cr.stroke(); cr.restore()
    else:
        cr.move_to(cx_ - 7, ny - 2); cr.curve_to(cx_ - 4, ny + 7, cx_ + 4, ny + 7, cx_ + 7, ny - 2); cr.stroke()
    cr.save(); cr.translate(giro * 6, 0); _cabelo_giro(cr, L, hrx, hry, giro)
    _extra(cr, L, "cabeca", hrx=hrx, hry=hry, t=t); cr.restore()
    if L.get("testa"): X0, w0 = gx(0); cr.save(); cr.translate(X0, -hry * .56); cr.scale(w0, 1); L["testa"](cr, t); cr.restore()          # coisa presa na testa (bateria do N69): f(cr, t do plano)
    cr.save(); cr.translate(cx_ * .76, 0); cr.scale(1 - .20 * vh, 1)
    _boca(cr, bc, hry * 0.6, 46 if not ad_ else 42, t, fala)
    if L["bigode"]:
        my = hry * 0.5
        cr.new_path(); cr.move_to(0, my - 12)
        cr.curve_to(22, my - 26, 52, my - 10, 62, my + 10); cr.curve_to(40, my + 14, 18, my + 10, 0, my + 2)
        cr.curve_to(-18, my + 10, -40, my + 14, -62, my + 10); cr.curve_to(-52, my - 10, -22, my - 26, 0, my - 12)
        cr.close_path(); fill_stroke(cr, L["bigode"])
    cr.restore()
    if lagrima or expr == "choro":
        for sx in (-1, 1):
            k = ((t * 1.25 + (0.45 if sx > 0 else 0)) % 1); kk = max(0.0, (k - .18) / .82)                                                 # enche na palpebra e depois escorre
            lx, gy = gx(sx * (esp + 10 + 7 * kk))[0], ey + er + 3 + 47 * kk ** 1.5; e_ = min(1.0, k / .18) * (1 if k < .88 else (1 - k) / .12)
            if e_ < .15: continue
            linha(cr, [(lx, ey + er + 2), (lx, gy - 8)], (0.72, 0.89, 1.0), 6, .75) if kk > .1 else None
            cr.save(); cr.translate(lx, gy); cr.scale(e_ * (.95 if vh < .3 else .9), e_)
            cr.new_path(); cr.move_to(0, -18); cr.curve_to(15, 2, 11, 16, 0, 16); cr.curve_to(-11, 16, -15, 2, 0, -18)
            fill_stroke(cr, (0.6, 0.84, 1.0), lw=4.5); circ(cr, -4, 5, 3.4, (1, 1, 1), stroke=False); cr.restore()
    cr.restore()
    if frente[0]:
        braco(-1, be, ae, mao_e)
    if frente[1]:
        braco(1, bd, ad, mao_d)
    cr.restore(); cr.restore()
