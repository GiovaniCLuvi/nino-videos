"""Legenda .ass de 2-3 palavras com a palavra-chave em amarelo (copiado de legenda03, sem mudar o visual)."""
import re
from pathlib import Path
W, H = 1080, 1920
AMARELO = "&H0032D7FF&"
ACENDE = False   # True ("acende: sim" no cabecalho) = cada palavra fica amarela na hora em que e falada, igual ao Vitinho; False = palavra-chave amarela o bloco inteiro


def blocos(palavras, max_pal=3, max_car=17):
    """Agrupa (palavra, ini, fim) em blocos de legenda de 2-3 palavras, quebrando na pontuacao."""
    out, atual = [], []
    for w, a, b in palavras:
        limpo = re.sub(r'["“”]', "", w)
        if not limpo:
            continue
        car = sum(len(x[0]) for x in atual) + len(atual) + len(limpo)
        if atual and (len(atual) >= max_pal or car > max_car):
            out.append(atual); atual = []
        atual.append((limpo, a, b))
        if re.search(r"[.!?…:;,]$", limpo):
            out.append(atual); atual = []
    if atual:
        out.append(atual)
    return out


FRACO = set("a o as os um uma de do da dos das no na nos nas e em que pra pro por com se meu minha seu sua te me ao num numa muito".split())


def blocos_vivos(palavras, max_car=17, max_pal=4):
    """divide cada frase no melhor lugar: o bloco nunca termina em "de", "um", "pra"... e fica com uns 12 caracteres ("um pedido | de desculpa", nao "um pedido de | desculpa")."""
    frs, at, out = [], [], []
    for w, a, b in palavras:
        w = re.sub(r'["“”]', "", w)
        if not w: continue
        at.append((w, a, b))
        if re.search(r"[.!?…:;,]$", w): frs.append(at); at = []
    if at: frs.append(at)
    for f in frs:
        n = len(f); best, de = [0] + [1e9] * n, [0] * (n + 1); lim = [re.sub(r"[.,;:]+$", "", x[0]) for x in f]
        for i in range(1, n + 1):
            for k in range(1, min(max_pal, i) + 1):
                s = lim[i - k:i]; car = sum(map(len, s)) + k - 1
                if car > max_car and k > 1: continue
                c = 1 + (0 if i == n or lim[i - 1].lower() not in FRACO else 4) + ((1.2 if len(s[0]) < 6 else .4) if k == 1 else 0) + (.6 if k == 4 else 0) + .05 * abs(car - 12)
                if (f[i][1] if i < n else f[i - 1][2]) - f[i - k][1] < .32: c += 1.5
                if best[i - k] + c < best[i]: best[i], de[i] = best[i - k] + c, i - k
        L, i = [], n
        while i > 0: L.append(f[de[i]:i]); i = de[i]
        out += L[::-1]
    return out


def ass_tempo(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def escrever_ass(palavras, destino, total):
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Fredoka One,100,&H00FFFFFF,&H00FFFFFF,&H00301A1A,&H78000000,0,0,0,0,100,100,1,0,1,9,4,2,50,50,440,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    bs = blocos_vivos(palavras) if ACENDE else blocos(palavras)
    linhas = []
    for k, b in enumerate(bs):
        ini = b[0][1]
        fim = bs[k + 1][0][1] if k + 1 < len(bs) else min(total, b[-1][2] + 0.6)
        fim = min(fim, b[-1][2] + 0.7)
        textos = [re.sub(r"[.,;:]+$", "", w) for w, _, _ in b]
        cand = [i for i, w in enumerate(textos) if len(re.sub(r"\W", "", w)) >= 4]
        dest = max(cand, key=lambda i: len(textos[i])) if cand else -1
        partes = [("{\\c" + AMARELO + "}" + w + "{\\c&HFFFFFF&}") if i == dest else w for i, w in enumerate(textos)]
        if ACENDE:
            ms = lambda x: int(round((x - ini) * 1000)); partes = []
            for i, (w, a, z) in enumerate(b):
                a1 = b[i + 1][1] if i + 1 < len(b) else fim; on, off = ms(a), ms(a1)
                partes.append(("{\\c" + AMARELO + "}" if on <= 0 else "{\\c&HFFFFFF&\\t(%d,%d,\\c%s)}" % (max(0, on - 30), on + 40, AMARELO)) + ("{\\t(%d,%d,\\c&HFFFFFF&)}" % (off, off + 90) if i + 1 < len(b) else "") + textos[i])
        txt = "{\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}" + " ".join(partes)
        linhas.append(f"Dialogue: 0,{ass_tempo(ini)},{ass_tempo(max(fim, ini + 0.12))},L,,0,0,0,,{txt}")
    Path(destino).write_text(cab + "\n".join(linhas) + "\n", encoding="utf-8")
    return len(linhas)


