"""Painel de controle dos 5 funcionários (Guardião, Roteirista, Analista, Revisor, Contador).

Uso:
  python3 robo/funcionarios.py status            # dias de fila por conta + créditos de voz (texto)
  python3 robo/funcionarios.py status --json     # o mesmo em JSON
  python3 robo/funcionarios.py proximos CONTA N  # próximos N horários livres da conta (para agendar)
  python3 robo/funcionarios.py registrar AGENTE "resumo" [--alerta "texto"]
  python3 robo/funcionarios.py gravar            # recalcula e grava dados/funcionarios.json

Sem rede e sem segredos: só lê agenda/fila.json, dados/creditos.json e funcionarios/contas.json.
O workflow de métricas roda `gravar` todo dia; os funcionários rodam `registrar` ao terminar.
"""
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BR = timezone(timedelta(hours=-3))
ARQ = RAIZ / "dados" / "funcionarios.json"
AGENTES = {
    "guardiao": "Guardião da fila",
    "roteirista": "Roteirista",
    "analista": "Analista",
    "revisor": "Revisor",
    "contador": "Contador de créditos",
}


def ler(caminho, padrao=None):
    try:
        return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def agora():
    return datetime.now(BR)


def conta_do_post(p):
    return p.get("tiktok_conta") or "nino"


def pendente(p):
    redes = p.get("redes") or {}
    return any((r or {}).get("status") == "pendente" for r in redes.values())


def resumo_fila(ref=None):
    ref = ref or agora()
    fila = ler("agenda/fila.json", {"posts": []})
    cfg = ler("funcionarios/contas.json", {"contas": {}, "minimo_dias_fila": 3})
    minimo = cfg.get("minimo_dias_fila", 3)
    hoje = ref.date()
    out = {}
    for conta, c in cfg["contas"].items():
        futuros = []
        for p in fila.get("posts", []):
            if conta_do_post(p) != conta or not pendente(p):
                continue
            q = datetime.fromisoformat(p["quando"])
            if q >= ref - timedelta(hours=3):
                futuros.append(q)
        futuros.sort()
        dias = sorted({q.astimezone(BR).date() for q in futuros})
        # dias cobertos seguidos a partir de hoje (hoje conta se ainda tem post hoje)
        cobertos, d = 0, hoje
        while d in dias:
            cobertos += 1
            d += timedelta(days=1)
        ultimo = dias[-1].isoformat() if dias else None
        faltam = max(0, minimo - cobertos)
        out[conta] = {
            "nome": c.get("nome", conta),
            "posts_pendentes": len(futuros),
            "dias_cobertos": cobertos,
            "ultimo_dia": ultimo,
            "precisa_produzir": faltam,
            "urgente": cobertos <= 1,
        }
    return out


def proximos_horarios(conta, n, ref=None):
    """Próximos n dias sem post da conta, no horário fixo dela (ISO com -03:00)."""
    ref = ref or agora()
    cfg = ler("funcionarios/contas.json")["contas"][conta]
    hh, mm = map(int, cfg["horario"].split(":"))
    fila = ler("agenda/fila.json", {"posts": []})
    ocupados = {datetime.fromisoformat(p["quando"]).astimezone(BR).date()
                for p in fila.get("posts", []) if conta_do_post(p) == conta}
    d, res = ref.date(), []
    while len(res) < n:
        slot = datetime(d.year, d.month, d.day, hh, mm, tzinfo=BR)
        if d not in ocupados and slot > ref + timedelta(hours=2):
            res.append(slot.isoformat())
        d += timedelta(days=1)
    return res


def resumo_creditos(ref=None):
    ref = ref or agora()
    c = ler("dados/creditos.json", {}) or {}
    limite, usado = c.get("limite") or 0, c.get("usado") or 0
    restante = max(0, limite - usado)
    por_video = c.get("por_video") or 1000
    try:
        renova = date.fromisoformat(c.get("renova"))
    except (TypeError, ValueError):
        renova = None
    dias = max(1, (renova - ref.date()).days) if renova else None
    videos = restante // por_video if por_video else 0
    contas_ativas = len((ler("funcionarios/contas.json", {}) or {}).get("contas", {})) or 4
    por_dia = round(restante / dias) if dias else None
    # regra da dona (11/12/2026): todas as contas todo dia; avisar com 5.000 créditos ou menos
    nivel = "ok"
    if dias and videos < dias * contas_ativas:
        nivel = "atencao"  # não chega à renovação no ritmo atual (só informativo)
    if restante <= 5000:
        nivel = "critico"
    return {
        "limite": limite, "usado": usado, "restante": restante, "por_video": por_video,
        "videos_que_cabem": videos, "renova": c.get("renova"), "dias_ate_renovar": dias,
        "orcamento_por_dia": por_dia, "nivel": nivel, "lido_em": c.get("lido_em"),
    }


def gravar(registro=None):
    atual = ler("dados/funcionarios.json", {}) or {}
    agentes = atual.get("agentes") or {}
    for k, nome in AGENTES.items():
        agentes.setdefault(k, {"nome": nome, "ultima": None, "resumo": "Ainda não rodou", "alerta": None})
    if registro:
        k, resumo, alerta = registro
        agentes[k].update({"ultima": agora().isoformat(timespec="minutes"), "resumo": resumo[:280], "alerta": alerta})
    dados = {
        "_leia": "Gerado por robo/funcionarios.py. Lido pelo Escritório virtual e pelo painel.",
        "atualizado": agora().isoformat(timespec="minutes"),
        "fila": resumo_fila(),
        "creditos": resumo_creditos(),
        "agentes": agentes,
    }
    ARQ.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return dados


def texto_status():
    f, c = resumo_fila(), resumo_creditos()
    linhas = ["FILA (dias cobertos a partir de hoje):"]
    for conta, r in f.items():
        alerta = "  <-- PRODUZIR %d" % r["precisa_produzir"] if r["precisa_produzir"] else ""
        linhas.append(f"  {conta:16} {r['dias_cobertos']} dia(s), último {r['ultimo_dia']}, {r['posts_pendentes']} post(s){alerta}")
    linhas.append(f"VOZ: {c['restante']} créditos ({c['videos_que_cabem']} vídeos de ~{c['por_video']}), "
                  f"renova {c['renova']} (em {c['dias_ate_renovar']} dias), orçamento {c['orcamento_por_dia']}/dia, nível {c['nivel']}")
    return "\n".join(linhas)


def main(a):
    if not a or a[0] == "status":
        if "--json" in a:
            print(json.dumps({"fila": resumo_fila(), "creditos": resumo_creditos()}, ensure_ascii=False, indent=1))
        else:
            print(texto_status())
    elif a[0] == "proximos":
        print("\n".join(proximos_horarios(a[1], int(a[2]) if len(a) > 2 else 3)))
    elif a[0] == "registrar":
        if a[1] not in AGENTES:
            sys.exit("agente desconhecido: " + a[1])
        alerta = a[a.index("--alerta") + 1] if "--alerta" in a else None
        gravar((a[1], a[2], alerta))
        print("ok")
    elif a[0] == "gravar":
        gravar()
        print(texto_status())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
