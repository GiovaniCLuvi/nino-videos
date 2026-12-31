"""Varre a biblioteca e grava catalogo.json (nome -> modulo) + CATALOGO.md (lista curta para ler antes de escrever roteiro).
Rode de novo depois de desenhar pecas novas em motor/pecas/ ou de criar cenarios novos."""
import importlib, inspect, json, sys, io, contextlib
from pathlib import Path
EST = Path("/mnt/project-files/fabrica/estudio"); MOT = EST / "motor"
for p in (EST, EST / "videos", EST / "videos" / "rua_dez", MOT, MOT / "pecas"):
    sys.path.insert(0, str(p))

# ordem = prioridade quando o mesmo nome existe em dois lugares (o primeiro ganha)
mods = [f"{p.stem}" for p in sorted((MOT / "pecas").glob("*.py"))]
mods += [p.stem for p in sorted((EST / "videos" / "rua_dez").glob("props*.py"), reverse=True)]
mods += [p.stem for p in sorted((EST / "videos").glob("c0*_props.py"), reverse=True)]
mods += [p.stem for p in sorted((EST / "videos").glob("n*_props.py"), reverse=True)]
mods += [p.stem for p in sorted((EST / "videos").glob("[ps]0*_props.py"))]
mods += ["cena", "props2"]
pecas, pers, falhou = {}, {}, []
for m in mods:
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            M = importlib.import_module(m)
    except Exception as e:
        falhou.append(f"{m}: {e}"); continue
    for nome, v in vars(M).items():
        if nome.startswith("_"):
            continue
        if inspect.isfunction(v) and v.__module__ == M.__name__:
            ps = list(inspect.signature(v).parameters)
            if ps[:2] == ["cr", "t"]:
                pecas.setdefault(nome, m)
        elif isinstance(v, dict) and "pele" in v and nome.isupper():
            pers.setdefault(nome, m)
import elenco as E, bonecos_e as B, kit
base_pers = sorted({n for mod in (kit, E, B) for n, v in vars(mod).items() if n.isupper() and isinstance(v, dict) and "pele" in v})
(MOT / "catalogo.json").write_text(json.dumps({"pecas": pecas, "pers": pers}, ensure_ascii=False, indent=0))

fundos = sorted(p.stem for p in (EST / "fundos").glob("*.png"))
sons = sorted(p.stem for p in Path("/mnt/project-files/som/biblioteca").glob("*.mp3") if not p.stem.endswith("_cru"))
import cena as C
anims = [l.split('"')[1] for l in inspect.getsource(C._anim).splitlines() if 'if nome ==' in l]
exprs = list(B.EXPR)
md = ["# CATALOGO da biblioteca (gerado por catalogo.py, nao editar a mao)", "",
      f"## Cenarios ({len(fundos)})", ", ".join(fundos), "",
      f"## Personagens prontos ({len(base_pers)} fixos + {len(pers)} de episodios)", "Fixos: " + ", ".join(base_pers),
      "De episodios: " + ", ".join(sorted(pers)), "",
      f"## Pecas / objetos ({len(pecas)}) - usar em segura=, item=, objeto", ", ".join(sorted(pecas)), "",
      f"## Sons gravados ({len(sons)}) - som=nome", ", ".join(sons), "",
      "## Musica (cabecalho musica:)", "leve, curioso, triste, quente, tenso, pad_triste, pad_quente, silencio", "",
      "## Expressoes (expr=)", ", ".join(exprs), "", "## Animacoes (anim=, pode juntar com virgula)", ", ".join(anims), "",
      "## Cores (placa_cor=, cor=, toalha=)", "amarelo, verm, branco, verde, azul, rosa, roxo, preto, creme, ceu ou #RRGGBB", "",
      "## Efeitos (fx=, juntar com virgula)", "confete, coracoes, brilhos, impacto, escurece, zzz, suor, luz, anel"]
if falhou:
    md += ["", "## Modulos que nao carregaram", *falhou]
(MOT / "CATALOGO.md").write_text("\n".join(md) + "\n")
print(len(fundos), "cenarios,", len(base_pers) + len(pers), "personagens,", len(pecas), "pecas,", len(sons), "sons; falhas:", len(falhou))
