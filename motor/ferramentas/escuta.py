"""escuta.py: acha o tempo real de cada palavra na voz (alinhamento forcado feito em casa, sem transcricao paga).
Um modelo de sons (fonemas) da voz do Jonas e treinado nos episodios que tinham tempo certo, e depois
cada palavra do roteiro e encaixada no audio.
  python3 escuta.py treina N45 N50 ...        -> grava ferramentas/voz_jonas.npz
  python3 escuta.py ID [ID ...] [--grava]     -> mostra a diferenca pro tempos.json; --grava conserta (guarda tempos_antigo.json)
"""
import sys, json, re, subprocess, unicodedata, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); PROD = '/mnt/project-files/producao/'; MOD = AQUI + '/voz_jonas.npz'
SR, H, N, NF = 16000, 160, 400, 512


def audio(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float64) / 32768


def _mel():
    m = lambda f: 2595 * np.log10(1 + f / 700); inv = lambda q: 700 * (10 ** (q / 2595) - 1); pts = inv(np.linspace(m(60), m(7700), 28)); f = np.arange(NF // 2 + 1) * SR / NF; F = np.zeros((26, len(f)))
    for i in range(26): a, b, c = pts[i:i + 3]; F[i] = np.maximum(0, np.minimum((f - a) / (b - a), (c - f) / (c - b)))
    return F


MEL = _mel(); DCT = np.cos(np.pi / 26 * (np.arange(26) + .5)[None] * np.arange(13)[:, None])


def feats(a):
    a = np.concatenate([np.zeros(N // 2), a, np.zeros(N)]); a = np.append(a[0], a[1:] - .97 * a[:-1]); n = (len(a) - N) // H; ix = np.arange(N)[None] + H * np.arange(n)[:, None]
    S = np.abs(np.fft.rfft(a[ix] * np.hamming(N), NF)) ** 2; L = np.log(S @ MEL.T + 1e-7); C = L @ DCT.T
    en = C[:, 0].copy(); fala = en > np.percentile(en, 25); C = (C - C[fala].mean(0)) / (C[fala].std(0) + 1e-6)
    def dl(X): P = np.pad(X, ((2, 2), (0, 0)), 'edge'); return (2 * (P[4:] - P[:-4]) + P[3:-1] - P[1:-3]) / 10
    D = dl(C); return np.hstack([C, 2.2 * D, 3 * dl(D)]).astype(np.float32), en


NUM = {'0': 'zero', '1': 'um', '2': 'dois', '3': 'três', '4': 'quatro', '5': 'cinco', '6': 'seis', '7': 'sete', '8': 'oito', '9': 'nove', '10': 'dez'}
VO = 'aáàâãeéêiíoóôõuúü'


def g2p(p):
    w = re.sub(r'[^a-záàâãéêíóôõúüç0-9]', '', p.lower()); w = NUM.get(w, w); o = []; i = 0; n = len(w); V = lambda k: 0 <= k < n and w[k] in VO; base = {'á': 'a', 'à': 'a', 'â': 'a', 'é': 'e', 'ê': 'e', 'í': 'i', 'ó': 'o', 'ô': 'o', 'ú': 'u', 'ü': 'u'}
    while i < n:
        c = w[i]; d = w[i:i + 2]; ult = i == n - 1 or (i == n - 2 and w[-1] == 's')
        if d == 'ch': o.append('S'); i += 2; continue
        if d == 'lh': o.append('L'); i += 2; continue
        if d == 'nh': o.append('J'); i += 2; continue
        if d == 'rr': o.append('H'); i += 2; continue
        if d == 'ss' or d == 'sc' and w[i + 2:i + 3] in 'eiêé': o.append('s'); i += 2; continue
        if d in ('qu', 'gu') and w[i + 2:i + 3] and w[i + 2] in 'eiéêí': o.append('k' if c == 'q' else 'g'); i += 2; continue
        if d in ('qu', 'gu') and V(i + 2): o += ['k' if c == 'q' else 'g', 'w']; i += 2; continue
        if c in VO:
            b = base.get(c, c); nas = (w[i + 1:i + 2] in ('m', 'n') and w[i + 1:i + 2] != '' and not V(i + 2) and w[i + 2:i + 3] != 'h')
            if c in 'ãõ': o.append({'ã': 'A', 'õ': 'O'}[c])
            elif nas: o.append(b.upper() if b.upper() in 'AEIOU' else b); i += 2; continue
            elif ult and i > 0 and c == 'o': o.append('u')
            elif ult and i > 0 and c == 'e': o.append('i')
            elif b in 'iu' and i > 0 and V(i - 1) and c not in 'íú': o.append('y' if b == 'i' else 'w')
            else: o.append(b)
            i += 1; continue
        nx = w[i + 1:i + 2]
        if c == 'c': o.append('s' if nx and nx in 'eiéêí' else 'k')
        elif c == 'ç': o.append('s')
        elif c == 'g': o.append('Z' if nx and nx in 'eiéêí' else 'g')
        elif c == 'j': o.append('Z')
        elif c == 'x': o.append('S')
        elif c == 's': o.append('z' if V(i - 1) and V(i + 1) else 's')
        elif c == 'z': o.append('z' if nx else 's')
        elif c == 'r': o.append('H' if i == 0 or w[i - 1] in 'nls' else 'r' if V(i + 1) else 'R')
        elif c == 'l': o.append('l' if V(i + 1) else 'w')
        elif c in 'td': fim_e = nx and nx in 'ií' or (nx == 'e' and (i + 2 == n or w[i + 2:] == 's')); o.append(({'t': 'T', 'd': 'D'}[c]) if fim_e else c)
        elif c == 'h': pass
        elif c == 'y': o.append('i')
        elif c in 'bpfvkmnw': o.append(c)
        i += 1
    return o or ['a']


FON = sorted('a e i o u A E I O U y w b p t d k g f v s z S Z T D m n J l L r R H'.split()); IDX = {f: i * 3 + 1 for i, f in enumerate(FON)}; NE = len(FON) * 3 + 1    # estado 0 = silencio


def grafo(pal):
    """lista de estados: sil, palavra, sil, palavra ... sil. devolve estados, pode_pular (vem de j-2), palavra de cada estado."""
    es, pula, dona = [0], [False], [-1]
    for k, p in enumerate(pal):
        pr = True
        for f in g2p(p):
            for q in range(3): es.append(IDX[f] + q); pula.append(pr and k > 0); dona.append(k); pr = False
        es.append(0); pula.append(False); dona.append(-1)
    return np.array(es), np.array(pula), np.array(dona)


def loglik(X, mu, va): return -.5 * (((X[:, None, :] - mu[None]) ** 2 / va[None]).sum(2) + np.log(va).sum(1)[None])


def viterbi(X, pal, mu, va, banda=None):
    es, pula, dona = grafo(pal); LL = loglik(X, mu, va)[:, es].astype(np.float32); T, S = LL.shape; INF = -1e12; d = np.full(S, INF, np.float32); d[0] = LL[0, 0]; d[1] = LL[0, 1]; bp = np.zeros((T, S), np.uint8); self_ = np.where(es == 0, -.05, -.55).astype(np.float32); adv = np.float32(-.9)
    if banda is not None: LL = LL + banda(T, dona)
    for t in range(1, T):
        a = d + self_; b = np.empty(S, np.float32); b[0] = INF; b[1:] = d[:-1] + adv; c = np.full(S, INF, np.float32); c[2:] = np.where(pula[2:], d[:-2] + adv - .7, INF); m = a; q = np.zeros(S, np.uint8); k = b > m; m = np.where(k, b, m); q[k] = 1; k = c > m; m = np.where(k, c, m); q[k] = 2; d = m + LL[t]; bp[t] = q
    j = S - 1 if d[S - 1] >= d[S - 2] else S - 2; cam = np.empty(T, int); sc = float(d[j])
    for t in range(T - 1, -1, -1): cam[t] = j; j -= int(bp[t, j]) if t else 0
    return cam, es, dona, sc / T


def tempos_de(cam, dona, n, H_=.01):
    ini = np.full(n, np.nan); fim = np.full(n, np.nan)
    for t, j in enumerate(cam):
        k = dona[j]
        if k >= 0:
            if np.isnan(ini[k]): ini[k] = t * H_
            fim[k] = (t + 1) * H_
    return ini, fim


def palavras_de(ID):
    P = PROD + ID + '/'; d = json.load(open(P + 'tempos.json')); return d, [w[0] for w in d['palavras']], np.array([[w[1], w[2]] for w in d['palavras']], float)


def treina(IDS, its=9):
    dados = []
    for ID in IDS:
        d, pal, tm = palavras_de(ID); X, en = feats(audio(PROD + ID + '/narracao.wav')); dados.append((ID, X, en, pal, tm)); print(ID, len(X), len(pal), flush=True)
    A = [[] for _ in range(NE)]                                             # partida: tempos conhecidos, sons repartidos por igual
    for ID, X, en, pal, tm in dados:
        A[0].append(X[en < np.percentile(en, 7)])
        for p, (a, b) in zip(pal, tm):
            fs = g2p(p); st = [IDX[f] + q for f in fs for q in range(3)]; i0, i1 = int(a * 100), max(int(a * 100) + len(st), int(b * 100)); z = X[i0:i1]
            for k, s in enumerate(st): A[s].append(z[len(z) * k // len(st):max(len(z) * k // len(st) + 1, len(z) * (k + 1) // len(st))])
    def ajusta(A):
        G = np.vstack([x for a in A for x in a if len(x)]); gm, gv = G.mean(0), G.var(0); mu = np.tile(gm, (NE, 1)); va = np.tile(gv, (NE, 1))
        for s, a in enumerate(A):
            a = [x for x in a if len(x)]
            if a:
                x = np.vstack(a); w = len(x) / (len(x) + 12.0); mu[s] = w * x.mean(0) + (1 - w) * gm; va[s] = np.maximum(w * x.var(0) + (1 - w) * gv, .06 * gv)
        return mu, va
    mu, va = ajusta(A)
    for it in range(its):
        A = [[] for _ in range(NE)]; er = []; sc = 0
        for ID, X, en, pal, tm in dados:
            larg = 1.2 if it < 3 else 2.5
            def banda(T, dona, tm=tm, larg=larg):
                M = np.zeros((T, len(dona)), np.float32); k = dona >= 0; t = np.arange(T)[:, None] * .01; M[:, k] = np.where((t > tm[dona[k], 0][None] - larg) & (t < tm[dona[k], 1][None] + larg), 0, -400); return M
            cam, es, dona, s = viterbi(X, pal, mu, va, banda); sc += s; ini, fim = tempos_de(cam, dona, len(pal)); er += list(np.abs(ini - tm[:, 0]))
            e = es[cam]; o = np.argsort(e, kind='stable'); q = e[o]; c = np.flatnonzero(np.diff(q)) + 1
            for g in np.split(o, c): A[e[g[0]]].append(X[g])
        mu, va = ajusta(A); print(f'volta {it}: nota {sc / len(dados):.3f}  erro do inicio: mediana {np.median(er) * 1000:.0f} ms, 90% {np.percentile(er, 90) * 1000:.0f} ms', flush=True)
    np.savez(MOD, mu=mu, va=va)


def ouve(wav, pal):
    m = np.load(MOD); X, en = feats(audio(wav)); cam, es, dona, sc = viterbi(X, pal, m['mu'], m['va']); ini, fim = tempos_de(cam, dona, len(pal)); return ini, fim, sc


if __name__ == '__main__':
    if sys.argv[1] == 'treina': treina(sys.argv[2:]); sys.exit()
    for ID in [a for a in sys.argv[1:] if a[0] != '-']:
        d, pal, tm = palavras_de(ID); ini, fim, sc = ouve(PROD + ID + '/narracao.wav', pal); df = ini - tm[:, 0]
        print(f'{ID}: nota {sc:.2f}; o tempos.json estava fora: mediana {np.median(np.abs(df)) * 1000:.0f} ms, 90% {np.percentile(np.abs(df), 90) * 1000:.0f} ms, pior {np.abs(df).max():.2f} s')
        json.dump([[p, round(float(a), 3), round(float(b), 3)] for p, a, b in zip(pal, ini, fim)], open(f'/tmp/ouve_{ID}.json', 'w'), ensure_ascii=False)
        if '--grava' in sys.argv:
            P = PROD + ID + '/'; os.path.exists(P + 'tempos_antigo.json') or open(P + 'tempos_antigo.json', 'w').write(open(P + 'tempos.json').read())
            d['palavras'] = [[p, round(float(a), 3), round(float(b), 3)] for p, a, b in zip(pal, ini, fim)]
            for i, f in enumerate(d['frases']): f['ini'] = d['palavras'][f['p0']][1] if i else 0.0; f['fim'] = d['palavras'][f['p1']][2]; f['corte'] = round(max(0, f['ini'] - .06), 3) if i else 0.0
            open(P + 'tempos.json', 'w').write(json.dumps(d, ensure_ascii=False)); print('  tempos.json consertado')
        if '-v' in sys.argv:
            for f in d['frases']: a, b = f['p0'], f['p1']; print(f"  {tm[a, 0]:6.2f} -> {ini[a]:6.2f}..{fim[b]:6.2f}  {' '.join(f'{p}@{x:.2f}' for p, x in zip(pal[a:b + 1], ini[a:b + 1]))}")
