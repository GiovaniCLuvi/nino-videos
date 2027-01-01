"""MOTOR: um comando por video. Le um roteiro .ep (texto simples) e monta o video com a biblioteca.
Uso (sempre a partir de qualquer pasta):
  python3 motor.py texto  roteiros/X.ep      -> grava producao/ID/texto_narracao.txt e imprime o texto para a voz
  python3 motor.py prep   roteiros/X.ep      -> narracao_bruta.mp3 + words.json -> tempos.json (confere n. de frases)
  python3 motor.py folha  roteiros/X.ep      -> folha de conferencia (1 quadro por cena) em producao/ID/folha_*.jpg
  python3 motor.py render roteiros/X.ep      -> video final (som incluso) em /mnt/project-files/videos/novos/<saida>
  python3 motor.py fila   roteiros/X.ep REPO -> copia o mp4 para REPO/videos/motor/ e adiciona o post em REPO/agenda/fila.json
  python3 motor.py checar roteiros/X.ep      -> so valida o roteiro (nomes de cenario, personagem, peca, som)
Formato do roteiro: ver COMO-USAR.md. Catalogo de nomes: CATALOGO.md (python3 catalogo.py atualiza)."""
import importlib, inspect, json, math, re, shlex, shutil, subprocess, sys
from pathlib import Path

EST = Path("/mnt/project-files/fabrica/estudio")
MOT = EST / "motor"
for p in (EST, EST / "videos", EST / "videos" / "rua_dez", MOT, MOT / "pecas"):
    sys.path.insert(0, str(p))
PROD = Path("/mnt/project-files/producao")
BIB_SOM = Path("/mnt/project-files/som/biblioteca")

# ------------------------------------------------------------------ leitura do roteiro
def ler(arq):
    cab, frases, extras = {}, [], {}
    corpo = False
    for bruta in Path(arq).read_text(encoding="utf-8").splitlines():
        ln = bruta.rstrip()
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        if ln.strip() == "---":
            corpo = True; continue
        if not corpo:
            k, _, v = ln.partition(":")
            k, v = k.strip(), v.strip()
            if k in ("pers", "legenda"):
                cab.setdefault(k, []).append(v)
            else:
                cab[k] = v
            continue
        s = ln.strip()
        if s.startswith(">"):
            m = re.match(r">\s*@([\d.]+)\s+(.*)", s)
            ini, cmd = (float(m.group(1)), m.group(2)) if m else (None, s[1:].strip())
            frases[-1]["cenas"].append((ini, cmd))
        else:
            frases.append(dict(texto=s, cenas=[]))
    for f in frases:
        if not f["cenas"]:
            raise SystemExit(f"Frase sem cena (> ...): {f['texto']}")
    return cab, frases


def opcoes(cmd):
    toks = shlex.split(cmd)
    pos, kw = [], {}
    for t in toks:
        if "=" in t and not t.startswith('"'):
            k, _, v = t.partition("="); kw[k] = v
        else:
            pos.append(t)
    return pos, kw

# ------------------------------------------------------------------ biblioteca (pecas, personagens)
_IDX = None


def indice():
    global _IDX
    if _IDX is None:
        arq = MOT / "catalogo.json"
        _IDX = json.loads(arq.read_text()) if arq.exists() else {"pecas": {}, "pers": {}}
    return _IDX


def _mod(nome):
    return importlib.import_module(nome)


def peca(nome):
    """Desenho f(cr, t). 'modulo.funcao' ou nome do catalogo. 'nome:texto' passa txt= quando a peca aceita."""
    nome, _, arg = nome.partition(":")
    if "." in nome:
        m, f = nome.rsplit(".", 1)
    else:
        m = indice()["pecas"].get(nome)
        if not m:
            raise KeyError(f"peca desconhecida: {nome} (veja CATALOGO.md ou desenhe em motor/pecas/)")
        f = nome
    fn = getattr(_mod(m), f)
    if arg:
        return lambda cr, t=0.0: fn(cr, t, arg)
    return fn


PERS_EXTRA = {}


def pers(nome):
    if nome in PERS_EXTRA:
        return PERS_EXTRA[nome]
    import kit
    if hasattr(kit, nome) and isinstance(getattr(kit, nome), dict):
        return getattr(kit, nome)
    import elenco as E, bonecos_e as B
    for m in (E, B):
        if isinstance(getattr(m, nome, None), dict):
            return getattr(m, nome)
    m = indice()["pers"].get(nome)
    if m:
        return getattr(_mod(m), nome)
    raise KeyError(f"personagem desconhecido: {nome}")


def def_pers(linha):
    """pers: NOME = BASE campo=valor ...  (BASE opcional: copia um personagem existente)"""
    import bonecos_e as B
    nome, _, resto = linha.partition("=")
    pos, kw = opcoes(resto)
    kw = {k: (v == "sim" if v in ("sim", "nao") else (float(v) if re.fullmatch(r"[\d.]+", v) else v)) for k, v in kw.items()}
    novo = dict(pers(pos[0])) if pos else B.look()
    for k, v in kw.items():
        novo[k] = B.hexc(v) if isinstance(v, str) and v.startswith("#") else v
    PERS_EXTRA[nome.strip()] = novo

# ------------------------------------------------------------------ montagem das cenas
CORES = None


def cor(v):
    global CORES
    import kit
    CORES = CORES or dict(amarelo=kit.AMARELO, verm=kit.VERM, branco=kit.BRANCO, verde=kit.VERDE, azul=kit.AZUL, rosa=kit.ROSA,
                          roxo=kit.hexc("#7B3FA0"), preto=kit.hexc("#151530"), creme=kit.hexc("#F3E3C3"), ceu=kit.hexc("#BFE6F7"))
    return kit.hexc(v) if v.startswith("#") else CORES[v]


def _num(v, padrao=None):
    return padrao if v is None else float(v)


def _par(v):
    a, b = v.split(","); return (float(a), float(b))


def kw_ator(kw, pref=""):
    """Opcoes de um ator: expr anim olhar s vira segura entra sai fala costas sentado."""
    g = lambda k: kw.get(pref + k)
    out = {}
    if g("expr"): out["expr"] = g("expr")
    if g("anim"): out["anim"] = tuple(g("anim").split(","))
    if g("olhar"): out["olhar"] = _par(g("olhar"))
    if g("s"): out["s"] = float(g("s"))
    if g("vira"): out["vira"] = int(g("vira"))
    if g("entra"): out["entra"] = (g("entra"), 1.1)
    if g("sai"): out["sai"] = (g("sai"), 0.6)
    if g("costas") == "sim": out["costas"] = True
    if g("sentado") == "sim": out["sentado"] = True
    if g("segura"):
        import kit
        out.update(kit.segura_(peca(g("segura")), float(g("segura_s") or 0.45)))
    return out


def efeitos_comuns(kw, cam_mundo=True):
    """placa ono fx item -> (fx_tela, fx_mundo)."""
    import kit, cena as C
    from n32_props import onomato
    f = []
    if kw.get("placa"):
        f.append(kit.pl(kw["placa"].replace("/", "\n"), y=int(kw.get("placa_y", 470)), tam=int(kw.get("placa_tam", 76)),
                        ini=float(kw.get("placa_ini", 0.15)), cor=cor(kw.get("placa_cor", "amarelo")),
                        ct=kit.BRANCO if kw.get("placa_cor") in ("verm", "roxo", "preto", "azul") else kit.B.LINHA))
    if kw.get("ono"):
        f.append(onomato(kw["ono"], 540, int(kw.get("ono_y", 640)), tam=int(kw.get("ono_tam", 100)), ini=0.15,
                         cor=cor(kw.get("ono_cor", "branco"))))
    for g in f:
        g.fixa = True          # placa e onomatopeia ficam fixas na tela mesmo com a camera da energia
    for nome in filter(None, kw.get("fx", "").split(",")):
        f.append({"confete": lambda: C.confete(30), "coracoes": lambda: C.coracoes(760, 760, 3, ini=0.3),
                  "brilhos": lambda: C.brilhos(540, 800, 160), "impacto": lambda: C.impacto(540, 900),
                  "escurece": lambda: C.escurece(0.5), "zzz": lambda: C.zzz(700, 700), "suor": lambda: C.gotas_suor(650, 820),
                  "luz": lambda: C.luz_quente(540, 700), "anel": lambda: kit.anel(540, 900, 160, 0.3)}[nome]())
    from cena import tela as _tela
    for it in filter(None, kw.get("pop", "").split(";")):            # pop=peca@x,y,s,ini[,fim]  (tela, entra pulando e fica se mexendo)
        nome, _, posi = it.rpartition("@")
        v = [float(q) for q in posi.split(",")]
        x, y, sc, ini = v[0], v[1], v[2] if len(v) > 2 else 1.0, v[3] if len(v) > 3 else 0.1
        fim = v[4] if len(v) > 4 else None
        def fpop(cr, t, d, des=peca(nome), x=x, y=y, sc=sc, ini=ini, fim=fim):
            if t < ini:
                return
            import bonecos_e as BB
            e = BB.pop(t, ini, 0.3)
            if fim is not None and t > fim:
                e *= max(0.0, 1 - (t - fim) / 0.2)
                if e <= 0: return
            cr.save(); cr.translate(x, y + 7 * math.sin((t - ini) * 4)); cr.rotate(0.04 * math.sin((t - ini) * 3)); cr.scale(sc * e, sc * e)
            des(cr, t - ini); cr.restore()
        f.append(_tela(fpop))
    for it in filter(None, kw.get("voa", "").split(";")):            # voa=peca@x0,y0,x1,y1,s,ini,dur  (tela, atravessa)
        nome, _, posi = it.rpartition("@")
        v = [float(q) for q in posi.split(",")] + [1.0, 0.0, 1.2][len(posi.split(",")) - 4:]
        x0, y0, x1, y1, sc, ini, du = v[:7]
        def fvoa(cr, t, d, des=peca(nome), x0=x0, y0=y0, x1=x1, y1=y1, sc=sc, ini=ini, du=du):
            if t < ini or t > ini + du:
                return
            k = (t - ini) / du; k = k * k * (3 - 2 * k)
            cr.save(); cr.translate(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - 25 * abs(math.sin((t - ini) * 9)))
            cr.rotate(0.08 * math.sin((t - ini) * 9)); cr.scale(sc, sc); des(cr, t - ini); cr.restore()
        f.append(_tela(fvoa))
    mundo = []
    for it in filter(None, kw.get("item", "").split(";")):
        nome, _, pos = it.partition("@")
        x, y, *s = [float(v) for v in pos.split(",")]
        mundo.append(kit.em(peca(nome), x, y, s[0] if s else 0.8))
    return f, mundo


def cabecas(pares):
    """cabeca=peca: desenha a peca presa no topo da cabeca do ator (chapeu, flor, coroa...)."""
    out = []
    for at, nome in pares:
        if not nome:
            continue
        d = peca(nome)
        def f(cr, t, dd, at=at, d=d):
            x, y = at.cabeca(t, dd); s = at.s if not callable(at.s) else at.s(t, dd)
            cr.save(); cr.translate(x, y - 112 * s); cr.scale(s, s); d(cr, t); cr.restore()
        out.append(f)
    return out


def peitos(pares):
    """peito=peca: a peca fica presa no peito do ator (cracha, medalha...) em vez de voar pela tela."""
    import encena
    return [encena.no_peito(at, peca(n), 0.95) for at, n in pares if n]


def noite_de(kw):
    v = kw.get("noite")
    if v is None: return 0.0
    if v == "cai":
        import kit
        return lambda t, d: 0.5 * kit.ATE(t, d)
    return float(v)


_CENARIO = [None]          # ultimo cenario usado (os cartoes objeto/texto aparecem por cima dele, nunca em fundo liso)


def _fundo_vivo(rgb, forca=0.62):
    """O cenario da cena anterior, desfocado e tingido com a cor pedida (23/12: fundo de cor lisa parecia slide)."""
    nome = _CENARIO[0]
    if not nome:
        from nino_kit import fundo_cor
        return fundo_cor(rgb)
    surf = _borrado(nome)

    def f(cr, t, d):
        cr.save(); cr.scale(4.0, 4.0); cr.set_source_surface(surf, 0, 0); cr.paint(); cr.restore()
        cr.set_source_rgba(*rgb[:3], forca); cr.paint()
    return f


_BOR = {}


def _borrado(nome):
    if nome not in _BOR:
        import base, cairo, numpy as np
        from PIL import Image, ImageFilter
        s0, c0 = base.novo_cr(); base.fundo(c0, nome); s0.flush()
        im = Image.frombuffer("RGBA", (1080, 1920), bytes(s0.get_data()), "raw", "RGBA", 0, 1).resize((270, 480)).filter(ImageFilter.GaussianBlur(3.2))
        buf = bytearray(im.tobytes()); _BOR[nome] = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, 270, 480, 1080)
    return _BOR[nome]


def _marca_cenario(pos):
    i = {"so": 2, "dois": 3, "grupo": 1, "mesa": 1, "anda": 2, "lugar": 1, "pergunta": 2}.get(pos[0])
    if i and len(pos) > i:
        _CENARIO[0] = pos[i]
    elif pos[0] == "encena":
        import inspect
        mod, _, fn_ = pos[1].rpartition(".")
        m = re.search(r'cena\("(\w+)"', inspect.getsource(getattr(_mod(mod or "encena"), fn_)))
        if m:
            _CENARIO[0] = m.group(1)


def _uma_cena(cmd):
    import kit, cena as C
    from nino_kit import fundo_cor, calendario
    pos, kw = opcoes(cmd)
    tipo = pos[0]
    fxt, mundo = efeitos_comuns(kw)
    nt = noite_de(kw)
    _marca_cenario(pos)
    if tipo == "continua":
        return None
    if tipo == "encena":                               # encena funcao   (cena desenhada a mao em pecas/encena*.py)
        mod, _, fn_ = pos[1].rpartition(".")
        base_e = getattr(_mod(mod or "encena"), fn_)()
        if not (fxt or mundo):
            return base_e

        def fn_e(cr, t, d):
            base_e(cr, t, d)
            for f in mundo + fxt:
                f(cr, t, d)
        return fn_e
    if tipo == "so":                                   # so PERS fundo
        L, fundo = pers(pos[1]), pos[2]
        a = dict(expr="feliz", olhar=(0, 0)); a.update(kw_ator(kw)); s = a.pop("s", 1.0)
        x = int(kw.get("x", 540))
        if kw.get("fala"): a["fala"] = True
        at = kit.ator(L, x, kit.YR, s, **a)
        cam = kit.cam_cab(L, x, kit.YR, s, float(kw.get("zoom", 1.8)), ys=1000)
        f = cabecas([(at, kw.get("cabeca"))]) + peitos([(at, kw.get("peito"))]) + mundo + fxt
        if kw.get("fala"):
            f.append(kit.diz(at, cam, kw["fala"].replace("/", "\n"), tam=int(kw.get("fala_tam", 50)), ini=0.03))
        return kit.cena(fundo, [at], cam=cam, fx=f, noite=nt)
    if tipo == "dois":                                 # dois A B fundo
        La, Lb, fundo = pers(pos[1]), pers(pos[2]), pos[3]
        ka = dict(expr="feliz", olhar=(1, -0.1), vira=1); ka.update(kw_ator(kw, "a."))
        kb = dict(expr="feliz", olhar=(1, -0.1), vira=-1); kb.update(kw_ator(kw, "b."))
        sa, sb = ka.pop("s", 1.0), kb.pop("s", 1.0)
        if kw.get("fala_a"): ka["fala"] = True
        if kw.get("fala_b"): kb["fala"] = True
        A = kit.ator(La, 380, kit.YR, sa, **ka); Bt = kit.ator(Lb, 740, kit.YR, sb, **kb)
        f = cabecas([(A, kw.get("a.cabeca")), (Bt, kw.get("b.cabeca"))]) + peitos([(A, kw.get("a.peito")), (Bt, kw.get("b.peito"))]) + mundo + fxt
        tam = int(kw.get("fala_tam", 46))
        if kw.get("fala_a"):
            f.append(kit.diz(A, kit.DOIS, kw["fala_a"].replace("/", "\n"), tam=tam, ini=0.03, outros=(Bt,)))
        if kw.get("fala_b"):
            f.append(kit.diz(Bt, kit.DOIS, kw["fala_b"].replace("/", "\n"), tam=tam, ini=0.03, outros=(A,)))
        return kit.cena(fundo, [A, Bt], cam=kit.DOIS, fx=f, noite=nt)
    if tipo in ("grupo", "mesa"):                      # grupo fundo A B C ...
        fundo, nomes = pos[1], pos[2:]
        n = len(nomes)
        xs = [540] if n == 1 else [int(120 + k * (840 / (n - 1))) for k in range(n)] if n > 2 else [380, 740]
        atores = []
        for k, nm in enumerate(nomes):
            v = 1 if xs[k] < 540 else -1
            a = dict(expr=kw.get("expr", "feliz"), olhar=(0.6 * v, -0.1), vira=v)
            a.update(kw_ator(kw, nm + "."))
            s = a.pop("s", 0.85 if pers(nm).get("adulto") is False and "s" not in a else 1.0)
            atores.append(kit.ator(pers(nm), xs[k], kit.YR, s, **a))
        f = cabecas([(at, kw.get(nm + ".cabeca")) for at, nm in zip(atores, nomes)]) + peitos([(at, kw.get(nm + ".peito")) for at, nm in zip(atores, nomes)]) + list(fxt)
        if tipo == "mesa":
            f = [kit.mesa_frente(-100, 1600, 1280, toalha=cor(kw.get("toalha", "rosa")))] + mundo + f
        else:
            f = mundo + f
        fala_de = kw.get("quem_fala")
        if fala_de and kw.get("fala"):
            i = nomes.index(fala_de); atores[i].kw["fala"] = True
            f.append(kit.diz(atores[i], kit.LARGA, kw["fala"].replace("/", "\n"), tam=int(kw.get("fala_tam", 44)), ini=0.03,
                             outros=[a for a in atores if a is not atores[i]]))
        cam = (550, 1220, 1.0, 1.04) if n > 4 else kit.LARGA
        return kit.cena(fundo, atores, cam=cam, fx=f, noite=nt)
    if tipo == "anda":                                 # anda PERS fundo [de=e|d]
        L, fundo = pers(pos[1]), pos[2]
        a = dict(expr="feliz"); a.update(kw_ator(kw)); s = a.pop("s", 1.0)
        lado = kw.get("de", "e")
        a.setdefault("vira", 1 if lado == "e" else -1)
        at = kit.ator(L, 540, kit.YR, s, entra=(lado, 1.2), **a)
        return kit.cena(fundo, [at], cam=(540, 1250, 1.05, 1.08), fx=cabecas([(at, kw.get("cabeca"))]) + peitos([(at, kw.get("peito"))]) + mundo + fxt, noite=nt)
    if tipo == "lugar":                                # lugar fundo  (so o cenario, camera lenta)
        z = float(kw.get("zoom", 1.0))
        return kit.cena(pos[1], [], cam=(int(kw.get("x", 540)), int(kw.get("y", 1100)), z, z + 0.08), fx=mundo + fxt, noite=nt)
    if tipo == "objeto":                               # objeto peca
        g0 = kit.fundo_cor; kit.fundo_cor = lambda c: _fundo_vivo(c, 0.5)
        try:
            return kit.objeto(peca(pos[1]), fundo=cor(kw.get("cor", "creme")), s=float(kw.get("s", 1.6)), fx=fxt + mundo,
                              rot=float(kw.get("rot", 0)))
        finally:
            kit.fundo_cor = g0
    if tipo == "texto":                                # texto "LINHA/LINHA" [l2="..."]
        l1 = pos[1].split("/")
        l2 = kw["l2"].split("/") if kw.get("l2") else None
        tam = int(kw.get("tam", 105))
        g0 = kit.fundo_cor; kit.fundo_cor = _fundo_vivo
        base_t = kit.final_tela(l1, l2, cor=cor(kw.get("cor", "preto")), tam1=tam, tam2=tam)
        kit.fundo_cor = g0
        if not (fxt or mundo):
            return base_t
        def fn_t(cr, t, d, base_t=base_t, extra=fxt + mundo):
            base_t(cr, t, d)
            for g in extra:
                g(cr, t, d)
        fn_t.tela = True
        return fn_t
    if tipo == "calendario":                           # calendario SEG,TER,QUA
        return kit.cena(None, [], fx=[fundo_cor(cor(kw.get("cor", "ceu"))), calendario(pos[1].split(","), 540, 860)] + fxt)
    if tipo == "pergunta":                             # pergunta "txt" fundo
        L = pers(kw["pers"]) if kw.get("pers") else None
        return kit.pergunta(pos[1].replace("/", "\n"), pos[2], L=L, noite=nt, tam=int(kw.get("fala_tam", 48)))
    if tipo == "credito":                              # credito "A LAURA" fundo
        return kit.credito(pos[1], pos[2])
    if tipo == "proxima":                              # proxima "TXT" fundo
        return kit.proxima(pos[1], pos[2], noite=nt)
    raise SystemExit(f"tipo de cena desconhecido: {tipo}")


# ------------------------------------------------------------------ modificadores de plano (v4, 21/12, tecnicas do Vitinho)
def _ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def _vals(v, n_padrao):
    out = [float(q) for q in v.split(",")]
    return out + n_padrao[len(out):]


def uma_cena(cmd):
    """Plano + modificadores (camera sempre firme, sem balanco):
    degraus=x,y[,z]      zoom em 3 degraus (cortes secos) chegando perto do ponto x,y da tela (z final, padrao 1.8)
    afasta=x,y[,z]       o contrario: comeca perto e afasta em 3 degraus
    empurra=x,y[,z]      aproximacao lenta e reta (padrao 1.08), sem tremer
    circulo=   DESATIVADO (22/12, Gio nao quer circulo vermelho em nenhum video)
    destaca=x,y,r[,ini]  o resto da tela perde a cor; so o circulo fica colorido, com anel de luz
    cinza=1              tela inteira sem cor (tristeza) ; escuro=0.5 vinheta escura
    flash=x,y[,ini][,s]  estouro de brilho (estrela + raios + faiscas) - para toda transformacao
    """
    fn = _uma_cena(cmd)
    if fn is None:
        return fn
    _, kw = opcoes(cmd)
    chaves = ("degraus", "afasta", "empurra", "circulo", "destaca", "cinza", "escuro", "flash")
    if not any(kw.get(k) for k in chaves):
        return fn
    import cairo
    deg = _vals(kw["degraus"], [540, 960, 1.8]) if kw.get("degraus") else None
    afa = _vals(kw["afasta"], [540, 960, 1.8]) if kw.get("afasta") else None
    emp = _vals(kw["empurra"], [540, 960, 1.08]) if kw.get("empurra") else None
    cir = None   # 22/12: Gio proibiu o circulo vermelho em todas as contas ("sempre fica uma merda"); circulo= e ignorado
    des = None   # 22/12: destaca= desenhava um anel redondo, parecido com o circulo que o Gio proibiu; ignorado
    fla = [_vals(q, [540, 900, 0.1, 1.0]) for q in kw["flash"].split(";")] if kw.get("flash") else []
    cinza = float(kw.get("cinza", 0) or 0); escuro = float(kw.get("escuro", 0) or 0)

    def g(cr, t, d):
        k = t / max(d, 1e-6)
        z, px, py = 1.0, 540, 960
        if deg:
            px, py = deg[0], deg[1]; z = 1 + (deg[2] - 1) * min(2, int(k * 3)) / 2
        elif afa:
            px, py = afa[0], afa[1]; z = afa[2] - (afa[2] - 1) * min(2, int(k * 3)) / 2
        elif emp:
            px, py = emp[0], emp[1]; z = 1 + (emp[2] - 1) * _ease(k)
        cr.save()
        if z != 1.0:
            cr.translate(px, py); cr.scale(z, z); cr.translate(-px, -py)
        fn(cr, t, d)
        cr.restore()
        if cinza or des:
            a = 1.0 if cinza else _ease((k - des[3]) / 0.12)
            if a > 0:
                cr.save()
                cr.rectangle(-50, -50, 1180, 2020)
                if des:
                    cr.new_sub_path(); cr.arc_negative(des[0], des[1], des[2], 0, -2 * math.pi)
                cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.clip()
                cr.set_operator(cairo.OPERATOR_HSL_SATURATION); cr.set_source_rgba(0.5, 0.5, 0.5, a); cr.paint()
                cr.set_operator(cairo.OPERATOR_OVER); cr.set_source_rgba(0.15, 0.15, 0.2, 0.18 * a); cr.paint()
                cr.restore()
                if des:
                    pul = 1 + 0.03 * math.sin(t * 6)
                    for lw, al in ((26, 0.18), (12, 0.35), (5, 0.9)):
                        cr.set_source_rgba(1, 0.86, 0.35, al * a); cr.set_line_width(lw)
                        cr.arc(des[0], des[1], des[2] * pul, 0, 2 * math.pi); cr.stroke()
        if escuro:
            pat = cairo.RadialGradient(540, 900, 300, 540, 900, 1250)
            pat.add_color_stop_rgba(0, 0, 0, 0.05, 0); pat.add_color_stop_rgba(1, 0, 0, 0.05, escuro)
            cr.set_source(pat); cr.paint()
        if cir and k >= cir[3]:
            p = _ease((t - cir[3] * d) / 0.28)
            x, y, r = cir[0], cir[1], cir[2]
            cr.save(); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            pts = []
            n = 48
            for i in range(int(n * 1.12 * p) + 1):
                ang = -2.2 + 2 * math.pi * i / n
                rr = r * (1 + 0.05 * math.sin(i * 0.9) + 0.04 * i / n)
                pts.append((x + rr * 1.08 * math.cos(ang), y + rr * 0.95 * math.sin(ang)))
            for lw, c in ((22, (1, 1, 1)), (13, (0.86, 0.12, 0.12))):
                cr.set_line_width(lw); cr.set_source_rgb(*c)
                for i, (qx, qy) in enumerate(pts):
                    (cr.move_to if i == 0 else cr.line_to)(qx, qy)
                cr.stroke()
            cr.restore()
        for (x, y, ini, s) in fla:
            u = t - ini * d
            if 0 <= u < 0.55:
                e = u / 0.55; al = 1 - e
                cr.save(); cr.translate(x, y); cr.scale(s, s)
                pat = cairo.RadialGradient(0, 0, 0, 0, 0, 420 * (0.4 + e))
                pat.add_color_stop_rgba(0, 1, 1, 0.9, 0.85 * al); pat.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
                cr.set_source(pat); cr.paint()
                cr.rotate(e * 0.6)
                cr.set_source_rgba(1, 0.92, 0.4, al)
                for i in range(12):
                    a0 = i * math.pi / 6; L = 160 + 240 * _ease(e * 1.6)
                    cr.move_to(math.cos(a0 - 0.05) * 60, math.sin(a0 - 0.05) * 60)
                    cr.line_to(math.cos(a0) * L, math.sin(a0) * L)
                    cr.line_to(math.cos(a0 + 0.05) * 60, math.sin(a0 + 0.05) * 60); cr.close_path()
                cr.fill()
                R = 90 * (1 - e) + 30; cr.set_source_rgba(1, 1, 1, al)
                cr.move_to(0, -R)
                for i in range(1, 8):
                    a0 = -math.pi / 2 + i * math.pi / 4; rr = R if i % 2 == 0 else R * 0.35
                    cr.line_to(math.cos(a0) * rr, math.sin(a0) * rr)
                cr.close_path(); cr.fill()
                for i in range(10):
                    a0 = i * 2.4 + 0.3; dd = 120 + 330 * e
                    cr.arc(math.cos(a0) * dd, math.sin(a0) * dd, 11 * al + 2, 0, 2 * math.pi); cr.fill()
                cr.restore()
    for at in ("tela", "partes"):
        if hasattr(fn, at):
            setattr(g, at, getattr(fn, at))
    return g


def montar(cab, frases):
    import kit
    for linha in cab.get("pers", []):
        def_pers(linha)
    for m in filter(None, cab.get("pecas", "").split(",")):
        _mod(m.strip())
    cenas = []
    for f in frases:
        partes = [(ini, uma_cena(c)) for ini, c in f["cenas"]]
        if len(partes) == 1:
            cenas.append(partes[0][1])
        else:
            n = len(partes)
            cenas.append(kit.montagem([(ini if ini is not None else k / n, c) for k, (ini, c) in enumerate(partes)]))
        # fixo=1 na cena: a camera da energia nao da close no rosto (o objeto da cena nao sai do quadro)
        try: cenas[-1].fixos = [opcoes(c)[1].get("fixo") == "1" for _, c in f["cenas"]]
        except AttributeError: pass
    return cenas

# ------------------------------------------------------------------ som
def sons(frases):
    """som=nome[:ganho][@fracao][~dur] em qualquer cena da frase."""
    ef = []
    for i, f in enumerate(frases):
        for _, c in f["cenas"]:
            _, kw = opcoes(c)
            for s in filter(None, kw.get("som", "").split(",")):
                m = re.match(r"([\w]+)(?::(-?\d+))?(?:@([\d.]+))?(?:~([\d.]+))?$", s)
                nome, g, off, dur = m.group(1), int(m.group(2) or -32), float(m.group(3) or 0.15), m.group(4)
                ef.append((i, off, nome, g) + ((float(dur),) if dur else ()))
    return ef


def trilha(cab, n):
    """musica: leve@0 curioso@8 pad_triste@13 quente@22  (indice da frase onde comeca)"""
    itens = [(c.split("@")[0], int(c.split("@")[1])) for c in cab.get("musica", "leve@0").split()]
    return [(a, itens[k + 1][1] if k + 1 < len(itens) else n, cl) for k, (cl, a) in enumerate(itens)]


def ambientes(cab):
    out = []
    for a in cab.get("ambiente", "").split():
        nome, _, r = a.partition("@"); i, _, j = r.partition("-")
        out.append((nome, int(i), int(j), -42))
    return out

# ------------------------------------------------------------------ video
def video(arq):
    import base
    import nino_kit as K
    cab, frases = ler(arq)
    # 21/12: Gio rejeitou balanco/zoom continuo. "firme" = jump cuts com punch-in parado (tecnica de edicao), sem balanco.
    modo = cab.get("energia", "nao")
    base.ENERGIA = modo in ("sim", "1", "firme")
    import energia
    energia.FIRME[0] = modo != "sim"
    if modo == "sim":
        import bonecos_e
        bonecos_e.K["mola"] = max(bonecos_e.K["mola"], 0.6)
    if cab.get("boneco"):   # 22/12: estilo do boneco, ex.: "boneco: cab=0.62 corpo=1.7 olho=0.8 lw=6"
        import bonecos_e
        _p, _kw = opcoes(cab["boneco"])
        bonecos_e.estilo(**{k: float(v) for k, v in _kw.items()})
    base.SOCO = 0.0 if cab.get("soco") == "nao" else .025
    import legenda
    legenda.ACENDE = cab.get("acende") == "sim"
    cenas = montar(cab, frases)
    extra = K.regra_card(int(cab["regra"]), ate=float(cab.get("regra_ate", 2.6))) if cab.get("regra") else None
    return cab, frases, base.Video(cab["id"], cenas, cab["saida"], extras_quadro=extra)


def cmd_texto(arq):
    cab, frases = ler(arq)
    txt = " ".join(f["texto"] for f in frases)
    p = PROD / cab["id"]; p.mkdir(parents=True, exist_ok=True)
    (p / "texto_narracao.txt").write_text(txt, encoding="utf-8")
    print(f"{len(frases)} frases, {len(txt)} caracteres, voz {cab.get('voz', '?')}\n")
    print(txt)


def cmd_prep(arq):
    import audio
    cab, frases = ler(arq)
    p = PROD / cab["id"]
    w = json.loads((p / "words.json").read_text())
    w = w["words"] if isinstance(w, dict) else w
    w = [x for x in w if x.get("type", "word") == "word"]
    # forca a pontuacao do roteiro (o Scribe as vezes troca . por ,): marca fim de frase pela contagem de palavras
    n_por = [len(f["texto"].split()) for f in frases]
    if sum(n_por) == len(w):
        k = 0
        for f, n in zip(frases, n_por):
            alvo = f["texto"].split()
            for j in range(n):
                txt = alvo[j]
                if j < n - 1:   # so a ultima palavra da linha fecha frase
                    txt = re.sub(r'[.!?…]+(["”]?)$', r",\1", txt).replace(":", ",") if re.search(r'[.!?…:]["”]?$', txt) else txt
                elif not re.search(r'[.!?…]["”]?$', txt):
                    txt += "."
                w[k + j]["text"] = txt
            k += n
    else:
        print(f"AVISO: roteiro tem {sum(n_por)} palavras e a voz {len(w)}; usando a pontuacao do Scribe")
    (p / "palavras.json").write_text(json.dumps({"words": w}, ensure_ascii=False))
    j = audio.preparar(p)
    ok = len(j["frases"]) == len(frases)
    print("frases:", len(j["frases"]), "roteiro:", len(frases), "OK" if ok else "DIFERENTE - ajuste o roteiro ou o words.json")
    if not ok:
        for i, f in enumerate(j["frases"]):
            print(f"{i:2d} {f['texto']}")
        sys.exit(1)


def cmd_checar(arq):
    cab, frases = ler(arq)
    for linha in cab.get("pers", []):
        def_pers(linha)
    erros = []
    fundos = {p.stem for p in (EST / "fundos").glob("*.png")}
    for i, f in enumerate(frases):
        for _, c in f["cenas"]:
            try:
                pos, kw = opcoes(c)
                uma_cena(c)
                for s in filter(None, kw.get("som", "").split(",")):
                    nome = re.match(r"\w+", s).group(0)
                    if not (BIB_SOM / f"{nome}.mp3").exists():
                        erros.append(f"frase {i}: som {nome} nao existe")
                fpos = {"so": 2, "dois": 3, "grupo": 1, "mesa": 1, "anda": 2, "lugar": 1, "pergunta": 2, "credito": 2, "proxima": 2}.get(pos[0])
                if fpos and pos[fpos] not in fundos:
                    erros.append(f"frase {i}: cenario {pos[fpos]} nao existe")
            except Exception as e:
                erros.append(f"frase {i}: {type(e).__name__}: {e}")
    print("\n".join(erros) if erros else f"Roteiro OK: {len(frases)} frases")
    return not erros


def cmd_render(arq):
    import base
    sys.path.insert(0, str(EST / "videos" / "rua_dez"))
    from somkit import mixar_com
    cab, frases, V = video(arq)
    n = len(frases)
    import som
    som.ALINHA = cab.get("som_no_quadro") == "sim"; som.VOLUME = float(cab["volume"]) if cab.get("volume") else None
    mix = lambda v: mixar_com(v, trilha(cab, n), sons(frases), ambientes=ambientes(cab))
    sys.argv = [sys.argv[0]] + [a for a in sys.argv[3:]]
    base.rodar(V, mix)
    final = Path("/mnt/project-files/videos/novos") / cab["saida"]
    leve = final.with_name(final.stem + "-leve.mp4")
    if cab.get("volume"):                                       # estilo vivo: cor mais viva, cor marcada bt709 e voz na altura do TikTok (ferramentas/acaba.sh)
        import soundfile as sf
        muda = abs(sf.read(PROD / cab["id"] / "narracao.wav")[0]).max() < 1e-3
        subprocess.run(["bash", str(Path(__file__).resolve().parent / "ferramentas" / "acaba.sh"), str(final), str(leve), cab.get("cor", "1.25"), "-25" if muda else cab.get("mestre", "-14")], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-c:v", "libx264", "-crf", "22", "-maxrate", "2500k", "-bufsize", "5000k",
                        "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", str(leve)], check=True)
    print("Leve (para postar):", leve, round(leve.stat().st_size / 1e6, 1), "MB")


def rascunho_tempos(cab, frases):
    """Sem narracao ainda: tempos falsos (0,36 s por palavra) so para ver a folha antes de gastar credito."""
    p = PROD / cab["id"]; p.mkdir(parents=True, exist_ok=True)
    if (p / "tempos.json").exists():
        return
    t, fr, pal = 0.0, [], []
    for f in frases:
        d = max(1.2, 0.36 * len(f["texto"].split()))
        fr.append(dict(texto=f["texto"], ini=t, fim=t + d, corte=t)); pal.append((f["texto"].split()[0], t, t + 0.3)); t += d
    (p / "tempos.json").write_text(json.dumps(dict(total=t, palavras=pal, frases=fr, rascunho=True), ensure_ascii=False))


def cmd_folha(arq):
    cab, frases = ler(arq)
    rascunho_tempos(cab, frases)
    cab, frases, V = video(arq)
    print(*V.folha(), sep="\n")


def cenas_txt(arq):
    """As linhas '> cena' do roteiro, uma lista por frase, na ordem."""
    saida, corpo = [], False
    for l in Path(arq).read_text().splitlines():
        if l.strip() == "---":
            corpo = True
        elif corpo and l.strip() and not l.lstrip().startswith("#"):
            if l.lstrip().startswith(">"):
                if saida:
                    saida[-1] += (" + " if saida[-1] else "") + l.strip()[1:].strip()
            else:
                saida.append("")
    return saida


def gravar_falas(pid, nome, repo, cenas=None, **extra):
    """dados/falas/<nome>.json: o que é dito (e a cena) em cada segundo. O robô usa para dizer em que frase o público sai."""
    t = json.loads((Path("/mnt/project-files/producao") / pid / "tempos.json").read_text())
    if t.get("rascunho"):
        return print("AVISO: tempos de rascunho, falas não gravadas")
    fr = [dict(ini=f["ini"], fim=f["fim"], texto=f["texto"], **({"cena": cenas[i]} if cenas and i < len(cenas) else {}))
          for i, f in enumerate(t["frases"])]
    d = Path(repo) / "dados" / "falas" / (nome + ".json")
    d.parent.mkdir(parents=True, exist_ok=True)
    d.write_text(json.dumps(dict(id=pid, total=t["total"], frases=fr, **extra), ensure_ascii=False, separators=(",", ":")) + "\n")


def cmd_fila(arq, repo):
    cab, frases = ler(arq)
    repo = Path(repo)
    leve = Path("/mnt/project-files/videos/novos") / (Path(cab["saida"]).stem + "-leve.mp4")
    dest = repo / "videos" / "motor" / cab["saida"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(leve, dest)
    fila = repo / "agenda" / "fila.json"
    F = json.loads(fila.read_text())
    pid = cab.get("post_id") or (cab["id"].lower() + "-" + Path(cab["saida"]).stem.split("-", 1)[-1])
    if any(p["id"] == pid for p in F["posts"]):
        raise SystemExit(f"post {pid} ja esta na fila")
    post = dict(id=pid, quando=cab["quando"], video=f"https://raw.githubusercontent.com/GiovaniCLuvi/nino-videos/main/videos/motor/{cab['saida']}",
                titulo=cab["titulo"], legenda="\n".join(cab.get("legenda", [])).replace("\\n", "\n"),
                comentario=cab.get("comentario", ""), redes={r: {"status": "pendente"} for r in cab.get("redes", "instagram tiktok").split()})
    if cab.get("tiktok_conta"):
        post["tiktok_conta"] = cab["tiktok_conta"]
    F["posts"].append(post)
    fila.write_text(json.dumps(F, ensure_ascii=False, indent=1) + "\n")
    try:
        gravar_falas(cab["id"], Path(cab["saida"]).stem, repo, cenas_txt(arq))
    except Exception as e:  # nunca trava a fila por causa disso
        print("AVISO: falas não gravadas:", e)
    print("Na fila:", pid, cab["quando"], "->", dest)


if __name__ == "__main__":
    acao, arq = sys.argv[1], sys.argv[2]
    if not Path(arq).exists():
        arq = str(MOT / "roteiros" / arq)
    if acao == "fila":
        cmd_fila(arq, sys.argv[3])
    else:
        {"texto": cmd_texto, "prep": cmd_prep, "checar": cmd_checar, "render": cmd_render, "folha": cmd_folha}[acao](arq)
