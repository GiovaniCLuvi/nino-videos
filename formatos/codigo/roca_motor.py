"""Motor da Roça (silhueta) dirigido por roteiro .roca, para não escrever um R0N.py por episódio.

Uso:
  python3 roca_motor.py R07 texto     -> grava ../roca/R07-narracao.txt (1 frase por linha, para a voz e o alinhar.py)
  python3 roca_motor.py R07 --folha   -> folha de quadros (precisa de producao/R07/tempos.json; se não houver, cria um rascunho)
  python3 roca_motor.py R07           -> render completo (depois do alinhar.py)

Roteiro ../roca/R07.roca:
  titulo: A CADEIRA DA VÓ
  parte: 1            (número da parte; vazio = história única)
  continua: 2         (opcional: rodapé "CONTINUA NA PARTE 2" na última cena)
  saida: R07-na-roca-da-vo-....mp4
  musica: tenso@0 silencio@8 pad_triste@9 pad_quente@17   (clima a partir da frase N)
  ambiente: noite_grilos@2-12 vento@0-3                   (entre as frases N e M)
  ---
  Frase falada.
  > pal=lua fundo=bananal,chao figs=vo@380:1.2:1:parado placa="TEXTO" som=impacto@0.3

Opções de cena:
  pal=lamp|noite|lua|manha|tarde|sangue    push=0.06  foco=540,1050  lua=x,y  tremor=0.04  brilho=1
  fundo= lista: chao chao_casa parede bananal bananal_forte bananal_vulto casa casa_longe casa_luz terreiro varanda
         quarto cozinha janela janela_mao janela_mao_some janela_vulto janela_sal cama mesa lampiao lampiao_apaga porteira
         porteira_abre arvore cerca fogao porta porta_abre sal cachorro cachorro_late pegadas vassoura prato
  figs= tipo@x[:esc[:vira[:pose]]] separados por vírgula; tipo: vo menino tiago zefinha homem
        pose: parado andar rir sentado close treme aponta abraco susto deitado (close = rosto grande embaixo)
  fant= tipo@x[:esc[:alfa]]  (vulto claro)
  notas=x,y   notas_desce=x,y   placa="TXT"  placa_y=560  placa_cor=creme|ambar  som=nome[:ganho][@frac][~dur],...
"""
import math, re, sys, json, pathlib
sys.path.insert(0, "/mnt/project-files/formatos-novos/codigo")
sys.path.insert(0, "/mnt/project-files/fabrica/estudio")
import base
import sombra as S
from roca_kit import *

ROCA = pathlib.Path("/mnt/project-files/formatos-novos/roca")


def ler(ID):
    cab, linhas = {}, []
    txt = (ROCA / f"{ID}.roca").read_text(encoding="utf-8")
    topo, corpo = txt.split("\n---", 1)
    for l in topo.splitlines():
        if ":" in l and not l.startswith("#"):
            k, v = l.split(":", 1); cab[k.strip()] = v.strip()
    for l in corpo.splitlines():
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith(">@"):
            fr, resto = (s[2:].split(None, 1) + [""])[:2]
            linhas[-1][1].append([float(fr), [resto]])
        elif s.startswith(">"):
            if not linhas[-1][1]:
                linhas[-1][1].append([0.0, []])
            linhas[-1][1][0][1].append(s[1:].strip())
        else:
            linhas.append([s, []])
    return cab, linhas


def opts(s):
    o = {}
    for m in re.finditer(r'(\w+)=("([^"]*)"|\S+)', s):
        o[m.group(1)] = m.group(3) if m.group(3) is not None else m.group(2)
    return o


def janela_noite(cr, t, d, mao=0.0, vulto=0.0, sal=False):
    S.parede_interna(cr, 220); S.janela(cr, 360, 620, 360, 420, luz=None)
    if vulto:
        S.boneco_cor(cr, "homem", 540, 1060, alfa=vulto * (0.8 + 0.2 * math.sin(t * 6)), esc=0.7, vira=1, pose=S.pose_parado(t))
    if sal:
        S.sal(cr, 400, 600, t, 0.0, n=50, semente=7)
    if mao:
        cr.set_source_rgba(0.95, 0.9, 0.8, 0.55 * mao)
        cr.arc(540, 860, 60, 0, 2 * math.pi); cr.fill()
        for k in range(6):
            a = -2.4 + k * 0.42
            cr.save(); cr.translate(540 + 70 * math.cos(a), 860 + 70 * math.sin(a)); cr.rotate(a + math.pi / 2)
            S.ret(cr, -12, -80, 24, 80); cr.fill(); cr.restore()


def notas_desce(cr, x, y, t, n=5):
    for i in range(n):
        f = (t * 0.45 + i / n) % 1.0
        px = x + 30 * math.sin(f * 6 + i) + i * 30; py = y + f * 260
        cr.set_source_rgba(*S.PRETO, 1 - f)
        cr.save(); cr.translate(px, py)
        cr.arc(0, 0, 13, 0, 2 * math.pi); cr.fill()
        cr.set_line_width(5); cr.move_to(12, 0); cr.line_to(12, 48); cr.line_to(30, 38); cr.stroke()
        cr.restore()


def bananal(cr, t, forca=1.0, vulto=0.0):
    for i, bx in enumerate((640, 780, 930, 1040)):
        S.bananeira(cr, bx, Y, 0.8 + 0.1 * (i % 2), t * forca + i)
    if vulto:
        S.boneco_cor(cr, "homem", 860, Y - 10, alfa=vulto * (0.8 + 0.2 * math.sin(t * 5)), esc=1.0, vira=-1, pose=S.pose_parado(t))


def pegadas(cr, t, d):
    n = int(1 + 7 * entre(t, 0.1, d * 0.8))
    for k in range(n):
        S.pegada(cr, 180 + k * 110, Y + 40 + (12 if k % 2 else -12), esq=k % 2 == 0, esc=0.8, alfa=0.9)


FUNDO = {
    "chao": lambda cr, t, d: S.chao(cr),
    "chao_casa": lambda cr, t, d: S.chao(cr, mato=False),
    "parede": lambda cr, t, d: S.parede_interna(cr, 220),
    "bananal": lambda cr, t, d: bananal(cr, t),
    "bananal_forte": lambda cr, t, d: bananal(cr, t, 3.0),
    "bananal_vulto": lambda cr, t, d: bananal(cr, t, 1.0, 0.6),
    "casa": lambda cr, t, d: S.casa(cr, 540, Y, 0.8),
    "casa_longe": lambda cr, t, d: S.casa(cr, 560, Y, 0.55),
    "casa_luz": lambda cr, t, d: S.casa(cr, 540, Y, 0.8, janela_luz=(1, 0.85, 0.5)),
    "terreiro": lambda cr, t, d: terreiro(cr, t, d),
    "varanda": lambda cr, t, d: varanda(cr, t, d),
    "quarto": lambda cr, t, d: quarto(cr, t, d),
    "cozinha": lambda cr, t, d: cozinha(cr, t, d),
    "janela": lambda cr, t, d: janela_noite(cr, t, d),
    "janela_mao": lambda cr, t, d: janela_noite(cr, t, d, mao=entre(t, 0.1, 0.9)),
    "janela_mao_some": lambda cr, t, d: janela_noite(cr, t, d, mao=1 - entre(t, 0.3, d)),
    "janela_vulto": lambda cr, t, d: janela_noite(cr, t, d, vulto=0.6),
    "janela_sal": lambda cr, t, d: janela_noite(cr, t, d, sal=True),
    "cama": lambda cr, t, d: S.cama(cr, 200, Y, 480),
    "mesa": lambda cr, t, d: S.mesa(cr, 260, Y, 560),
    "lampiao": lambda cr, t, d: S.lampiao(cr, 540, 230, 200, t),
    "lampiao_apaga": lambda cr, t, d: S.lampiao(cr, 540, 230, 200, t, luz=t < d * 0.5),
    "porteira": lambda cr, t, d: (S.cerca(cr, 0, 360, Y, 140), S.porteira(cr, 380, Y, 0.0, 0.8)),
    "porteira_abre": lambda cr, t, d: (S.cerca(cr, 0, 360, Y, 140), S.porteira(cr, 380, Y, 1.2 * entre(t, 0.2, d * 0.7), 0.8)),
    "arvore": lambda cr, t, d: S.arvore(cr, 900, Y, 1.0, 5),
    "cerca": lambda cr, t, d: S.cerca(cr, 0, 1080, Y, 140),
    "fogao": lambda cr, t, d: S.fogao(cr, 760, Y, t),
    "porta": lambda cr, t, d: S.porta(cr, 760, Y, 260, 600, 0.0),
    "porta_abre": lambda cr, t, d: S.porta(cr, 760, Y, 260, 600, entre(t, 0.2, d * 0.6)),
    "sal": lambda cr, t, d: S.sal(cr, 300, Y - 300, t, 0.1, n=60, semente=3),
    "cachorro": lambda cr, t, d: S.cachorro(cr, 760, Y, 0.8, -1),
    "cachorro_late": lambda cr, t, d: S.cachorro(cr, 760, Y, 0.8, -1, latindo=0.5 + 0.5 * math.sin(t * 6)),
    "pegadas": pegadas,
    "vassoura": lambda cr, t, d: S.vassoura(cr, 880, Y, 0.15, 1.0),
    "prato": lambda cr, t, d: S.prato(cr, 540, Y - 4, 90, brilho=0.3),
}


def pose(nome, vira):
    if nome == "andar":
        return lambda t: S.pose_andar(t, 0.8)
    if nome == "rir":
        return S.pose_rir
    if nome == "treme":
        return lambda t: dict(cabeca=0.12 + 0.03 * math.sin(t * 30), oe=1.2, ce=1.6, od=-1.2, cd=1.6)
    if nome == "aponta":
        return lambda t: dict(S.pose_parado(t), oe=1.6, ce=0.1)
    if nome == "abraco":
        return dict(oe=1.3, ce=1.2, od=-1.3, cd=1.2)
    if nome == "susto":
        return lambda t: dict(S.pose_parado(t), oe=2.4, od=-2.4, ce=0.3, cd=0.3, cabeca=-0.1)
    if nome == "close":
        return lambda t: dict(S.pose_parado(t), cabeca=-0.1)
    return lambda t: S.pose_parado(t)


def figs(spec, fant=False):
    out = []
    for item in [s for s in spec.split(",") if s]:
        tipo, resto = item.split("@")
        p = resto.split(":")
        x = float(p[0]); esc = float(p[1]) if len(p) > 1 else 1.2
        if fant:
            alfa = float(p[2]) if len(p) > 2 else 0.5
            out.append(fantasma(tipo, x, esc, 1, lambda t: S.pose_parado(t), alfa=alfa))
            continue
        vira = int(p[2]) if len(p) > 2 else 1
        pn = p[3] if len(p) > 3 else "parado"
        kw = {}
        y = Y
        if pn == "close":
            y = Y + 560; esc = max(esc, 2.3)
        if pn == "sentado":
            kw["sentado"] = True; y = Y - 20
        if pn == "deitado":
            kw["deitado"] = True
        vx = 90 * vira if pn == "andar" else 0.0
        out.append(fig(tipo, x, esc, vira, pose(pn, vira), y=y, vx=vx, **kw))
    return out


def montar(ID):
    cab, linhas = ler(ID)
    tit = cab.get("titulo", "NA ROÇA DA VÓ")
    parte = int(cab["parte"]) if cab.get("parte") else None
    CAB = cabecalho(tit, None)
    CAB1 = cabecalho(tit, parte, ate=3.5)
    cenas = []
    for i, (frase, subs) in enumerate(linhas):
        if not subs:
            subs = [[0.0, []]]
        planos = []
        for fr, specs in sorted(subs, key=lambda x: x[0]):
            planos.append((fr, plano(i, specs, linhas, cab, CAB, CAB1)))
        def f(cr, t, d, planos=planos):
            esc = planos[0][1]
            for fr, c in planos:
                if t >= fr * d:
                    esc = c
            esc(cr, t, d)
        cenas.append(f)
    return cab, linhas, cenas


def plano(i, specs, linhas, cab, CAB, CAB1):
    if True:
        o = opts(" ".join(specs))
        itens = [FUNDO[f] for f in o.get("fundo", "").split(",") if f]
        itens += figs(o.get("figs", "")) + figs(o.get("fant", ""), fant=True)
        if "notas" in o:
            x, y = map(float, o["notas"].split(",")); itens.append(lambda cr, t, d, x=x, y=y: S.notas(cr, x, y, t, 4))
        if "notas_desce" in o:
            x, y = map(float, o["notas_desce"].split(",")); itens.append(lambda cr, t, d, x=x, y=y: notas_desce(cr, x, y, t, 5))
        sobre = [CAB1 if i == 0 else CAB]
        if "placa" in o:
            cor = AMBAR if o.get("placa_cor") == "ambar" else CREME
            sobre.append(placa(o["placa"], int(o.get("placa_y", 560)), int(o.get("placa_tam", 84)), 0.2, cor=cor))
        if i == len(linhas) - 1 and cab.get("continua"):
            sobre.append(rodape_continua(int(cab["continua"])))
        k = dict(push=float(o.get("push", 0.0)), zoom=float(o.get("zoom", 1.0)), tremor=float(o.get("tremor", 0.04)), brilho=float(o.get("brilho", 1.0)))
        if "foco" in o:
            k["foco"] = tuple(map(float, o["foco"].split(",")))
        if "lua" in o:
            k["lua"] = tuple(map(float, o["lua"].split(","))) + (70,)
        return comp(o.get("pal", "lamp"), itens, sobre=sobre, **k)


def mixar(cab, linhas):
    import som_roca
    def f(video):
        M, F = som_roca._base(video)
        fim = M.total
        n = len(linhas)
        mus = [(int(m.split("@")[1]), m.split("@")[0]) for m in cab.get("musica", "tenso@0").split()]
        mus.sort()
        tr = []
        for j, (ini, nome) in enumerate(mus):
            fim_j = F(mus[j + 1][0]) if j + 1 < len(mus) else fim
            tr.append((F(ini) if ini > 0 else 0, fim_j, nome))
        M.trilha(tr, g=-18)
        for a in cab.get("ambiente", "").split():
            nome, rng = a.split("@"); a0, a1 = map(int, rng.split("-"))
            M.ambiente(nome, F(a0) if a0 > 0 else 0, F(a1) if a1 < n else fim, -40)
        for i, (_, subs) in enumerate(linhas):
          for _fr, specs in subs:
            o = opts(" ".join(specs))
            if "som" not in o:
                continue
            ini = F(i); dur_fr = (F(i + 1) if i + 1 < n else fim) - ini
            for s in o["som"].split(","):
                m = re.match(r"([\w]+)(?::(-?\d+))?(?:@([\d.]+))?(?:~([\d.]+))?", s)
                nome, g, fr, du = m.groups()
                M.efeito(nome, ini + float(fr or 0.1) * dur_fr, int(g or -30), float(du) if du else None)
        return M.salvar()
    return f


if __name__ == "__main__":
    ID = sys.argv[1]
    cab, linhas, cenas = montar(ID)
    if len(sys.argv) > 2 and sys.argv[2] == "texto":
        (ROCA / f"{ID}-narracao.txt").write_text("\n".join(l[0] for l in linhas) + "\n", encoding="utf-8")
        print(f"{len(linhas)} frases, {sum(len(l[0]) for l in linhas)} caracteres -> {ROCA / (ID + '-narracao.txt')}")
        sys.exit()
    pasta = pathlib.Path("/mnt/project-files/producao") / ID
    if "--folha" in sys.argv and not (pasta / "tempos.json").exists():
        pasta.mkdir(parents=True, exist_ok=True)
        t = 0; frs = []; pal = []; p = 0
        for fr, _ in linhas:
            ws = fr.split(); d = 0.33 * len(ws)
            frs.append(dict(texto=fr, ini=round(t, 2), fim=round(t + d, 2), p0=p, p1=p + len(ws) - 1, corte=round(max(0, t - 0.1), 2)))
            pal += [[w, round(t + k * 0.33, 2), round(t + (k + 1) * 0.33, 2)] for k, w in enumerate(ws)]
            p += len(ws); t += d + 0.15
        json.dump(dict(total=round(t, 2), palavras=pal, frases=frs), open(pasta / "tempos.json", "w"))
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    V = base.Video(ID, cenas, cab["saida"])
    usar_legenda_sombra(V)
    base.rodar(V, mixar(cab, linhas))
