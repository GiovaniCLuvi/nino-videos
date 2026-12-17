"""Agente RADAR DE EMPRESAS da Glai.

Roda uma vez por dia (workflow glai-agentes). Olha só quem JÁ interagiu com o @glai.ia
(comentou nos posts ou mandou direct) e marca quem parece ser um negócio, pra o Gio
prospectar depois, com calma e do jeito dele.

Como decide:
- consulta o perfil público pela API oficial (Business Discovery). Só contas comerciais ou
  de criador respondem; conta pessoal ou privada não aparece, e isso já é um sinal;
- dá pontos pra: conta comercial, site na bio, contato/agendamento na bio (WhatsApp, wa.me,
  agende, delivery, endereço...) e palavras de ramo (barbearia, salão, clínica, loja...);
- 6 pontos ou mais = "negócio"; 3 a 5 = "talvez"; menos = "pessoa".

NÃO manda mensagem pra ninguém, não segue, não comenta. Só lê e anota.
A lista com os nomes fica CRIPTOGRAFADA em dados/glai/radar.enc (o repositório é público),
com a mesma senha do cofre do robô (COFRE_CHAVE). O Gio abre em docs/radar-glai.html.
Em público fica só a contagem (dados/glai/radar.json), que o escritório mostra.

Uso: python glai/agentes/radar.py [--simular]
"""
import base64, hashlib, json, os, sys
from datetime import datetime, timedelta

import requests

from base import (DADOS, CONTA, agora, iso, ler_json, gravar_se_mudou, config, normalizar, palavras,
                  acesso, erro_meta, eh_falta_permissao, registrar_agente)

CIFRADO = DADOS / "radar.enc"
RESUMO = DADOS / "radar.json"
REVER_DIAS = 14          # reconsulta um perfil a cada 14 dias
MAX_CONSULTAS = 25       # consultas de perfil por rodada (limite de uso da API)

RAMOS = {
    "barbearia": ["BARBEARIA", "BARBER", "BARBEIRO"],
    "salão e beleza": ["SALAO", "CABELEIREIRA", "CABELEIREIRO", "MANICURE", "NAIL", "UNHAS", "ESTETICA", "SOBRANCELHA",
                       "CILIOS", "MAQUIAGEM", "MAKE", "BEAUTY", "DEPILACAO", "SPA"],
    "saúde": ["CLINICA", "CONSULTORIO", "ODONTO", "ODONTOLOGIA", "DENTISTA", "FISIOTERAPIA", "FISIO", "NUTRI",
              "NUTRICIONISTA", "PSICOLOGA", "PSICOLOGO", "MEDICA", "MEDICO", "DR", "DRA", "PILATES", "FARMACIA"],
    "alimentação": ["RESTAURANTE", "PIZZARIA", "HAMBURGUERIA", "BURGER", "LANCHONETE", "PADARIA", "CONFEITARIA",
                    "DOCES", "BOLOS", "CAFE", "CAFETERIA", "SUSHI", "ACAI", "DELIVERY", "MARMITA", "BAR", "CERVEJARIA"],
    "loja": ["LOJA", "STORE", "SHOP", "BOUTIQUE", "MODA", "ROUPAS", "MODAFEMININA", "CALCADOS", "OTICA", "PRESENTES",
             "PAPELARIA", "MAGAZINE", "OUTLET"],
    "serviços": ["OFICINA", "MECANICA", "AUTO", "LAVACAO", "LAVAJATO", "PET", "PETSHOP", "VETERINARIA", "ACADEMIA",
                 "CROSSFIT", "STUDIO", "ESTUDIO", "TATTOO", "TATUAGEM", "FOTOGRAFIA", "FOTOGRAFO", "ADVOCACIA", "ADVOGADO",
                 "ADVOGADA", "CONTABILIDADE", "CONTADOR", "IMOBILIARIA", "IMOVEIS", "CORRETOR", "CORRETORA", "ESCOLA",
                 "CURSOS", "CURSO", "REFORMAS", "CONSTRUTORA", "ARQUITETURA", "ENGENHARIA", "MARKETING", "AGENCIA",
                 "EVENTOS", "BUFFET", "TURISMO", "POUSADA", "HOTEL"],
}
CONTATO = ["WHATSAPP", "WHATS", "ZAP", "WAME", "AGENDE", "AGENDAMENTO", "AGENDAMENTOS", "AGENDA", "ORCAMENTO",
           "ORCAMENTOS", "PEDIDOS", "PEDIDO", "ENCOMENDAS", "ATENDIMENTO", "HORARIO", "RUA", "AV", "AVENIDA", "CENTRO",
           "CNPJ", "LOJA", "ENDERECO", "DELIVERY", "RESERVAS"]


# ------------------------------------------------------------------ criptografia (mesma do cofre)
def _chave():
    senha = os.environ.get("COFRE_CHAVE", "")
    if len(senha) < 12:
        raise SystemExit("Falta o segredo COFRE_CHAVE (mínimo 12 caracteres).")
    return hashlib.sha256(senha.encode()).digest()


def abrir():
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if not CIFRADO.exists():
        return {"perfis": {}}
    p = json.loads(CIFRADO.read_text())
    bruto = AESGCM(_chave()).decrypt(base64.b64decode(p["n"]), base64.b64decode(p["d"]), None)
    return json.loads(bruto)


def fechar(dados):
    """Grava cifrado só se o conteúdo mudou (cada cifragem gera bytes novos e viraria commit)."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    try:
        if abrir() == dados:
            return False
    except Exception:
        pass
    n = os.urandom(12)
    d = AESGCM(_chave()).encrypt(n, json.dumps(dados, ensure_ascii=False).encode(), None)
    CIFRADO.parent.mkdir(parents=True, exist_ok=True)
    CIFRADO.write_text(json.dumps({"_leia": "Lista do radar de empresas, criptografada. Abra em docs/radar-glai.html com a senha do cofre.",
                                   "n": base64.b64encode(n).decode(), "d": base64.b64encode(d).decode()}) + "\n")
    return True


# ------------------------------------------------------------------ pontuação
def pontuar(perfil, comercial):
    """(pontos, rotulo, ramo, motivos) a partir do que o perfil mostra publicamente."""
    texto = " ".join(str(perfil.get(k) or "") for k in ("username", "name", "biography"))
    ws = palavras(texto.replace("_", " ").replace(".", " "))
    junto = normalizar(texto).replace(" ", "")
    pts, motivos, ramo = 0, [], ""
    if comercial:
        pts += 3; motivos.append("conta comercial")
    if perfil.get("website"):
        pts += 2; motivos.append("site na bio")
    if ws & set(CONTATO) or "WAME" in junto or "📍" in texto:
        pts += 2; motivos.append("contato ou endereço na bio")
    for nome, lista in RAMOS.items():
        achou = [w for w in lista if w in ws or (len(w) >= 6 and w in junto)]
        if achou:
            pts += 3; ramo = nome; motivos.append(f"ramo: {nome}")
            break
    rotulo = "negócio" if pts >= 6 else "talvez" if pts >= 3 else "pessoa"
    return pts, rotulo, ramo, motivos


# ------------------------------------------------------------------ coleta
def quem_interagiu(g, token, uid, cfg, chamar):
    """{username: {"comentarios": n, "palavras": [...], "ultimo": iso, "origem": [...]}} de quem comentou ou chamou no direct."""
    gente, avisos = {}, []
    r = chamar("GET", f"{g}/{uid}/media", params={"fields": "id,timestamp", "limit": 30, "access_token": token})
    if r.status_code != 200:
        return gente, [f"posts: {erro_meta(r)}"]
    sin, chaves = cfg.get("sinonimos", {}), set(cfg.get("palavras", {}))
    for m in r.json().get("data", []):
        rc = chamar("GET", f"{g}/{m['id']}/comments",
                    params={"fields": "username,text,timestamp", "limit": 50, "access_token": token})
        if rc.status_code != 200:
            avisos.append(f"comentários: {erro_meta(rc)}")
            continue
        for c in rc.json().get("data", []):
            u = (c.get("username") or "").lower()
            if not u or u == CONTA:
                continue
            p = gente.setdefault(u, {"comentarios": 0, "palavras": [], "ultimo": "", "origem": []})
            p["comentarios"] += 1
            for w in palavras(c.get("text", "")):
                w = sin.get(w, w)
                if w in chaves and w not in p["palavras"]:
                    p["palavras"].append(w)
            p["ultimo"] = max(p["ultimo"], c.get("timestamp", ""))
            if "comentário" not in p["origem"]:
                p["origem"].append("comentário")
    # direct (só se a Meta já liberou mensagens; senão segue sem)
    rd = chamar("GET", f"{g}/me/conversations",
                params={"platform": "instagram", "fields": "participants,updated_time", "limit": 50, "access_token": token})
    if rd.status_code == 200:
        for conv in rd.json().get("data", []):
            for part in (conv.get("participants") or {}).get("data", []):
                u = (part.get("username") or "").lower()
                if not u or u == CONTA:
                    continue
                p = gente.setdefault(u, {"comentarios": 0, "palavras": [], "ultimo": "", "origem": []})
                p["ultimo"] = max(p["ultimo"], conv.get("updated_time", ""))
                if "direct" not in p["origem"]:
                    p["origem"].append("direct")
    elif not eh_falta_permissao(rd):
        avisos.append(f"direct: {erro_meta(rd)}")
    return gente, avisos


def consultar(g, token, uid, username, chamar):
    """(perfil|None, comercial, aviso). Business Discovery só enxerga contas comerciais/criador."""
    campos = "username,name,biography,website,followers_count,media_count"
    r = chamar("GET", f"{g}/{uid}", params={"fields": f"business_discovery.username({username}){{{campos}}}",
                                            "access_token": token})
    if r.status_code == 200:
        return r.json().get("business_discovery", {}), True, None
    if eh_falta_permissao(r):
        return None, False, "sem permissão pra consultar perfis (Business Discovery)"
    return {"username": username}, False, None   # conta pessoal, privada ou inexistente


def rodar(chamar=None, acesso_fn=None):
    chamar = chamar or (lambda m, u, **kw: requests.request(m, u, timeout=60, **kw))
    cfg = config()
    try:
        g, token, uid = (acesso_fn or acesso)()
    except Exception as e:
        registrar_agente("radar", "erro", f"Sem acesso à conta: {e}"[:160])
        return
    banco = abrir()
    perfis = banco.setdefault("perfis", {})
    gente, avisos = quem_interagiu(g, token, uid, cfg, chamar)
    limite = agora() - timedelta(days=REVER_DIAS)
    consultas, sem_perm = 0, False
    for u, inter in sorted(gente.items(), key=lambda kv: kv[1]["ultimo"], reverse=True):
        p = perfis.setdefault(u, {"username": u, "visto_em": iso()})
        p.update(comentarios=inter["comentarios"], palavras=inter["palavras"], ultimo=inter["ultimo"], origem=inter["origem"])
        velho = not p.get("consultado_em") or datetime.fromisoformat(p["consultado_em"]) < limite
        if velho and consultas < MAX_CONSULTAS and not sem_perm:
            consultas += 1
            perfil, comercial, aviso = consultar(g, token, uid, u, chamar)
            if aviso:
                sem_perm = True; avisos.append(aviso)
            else:
                pts, rot, ramo, mot = pontuar(perfil, comercial)
                p.update(nome=perfil.get("name", ""), bio=(perfil.get("biography") or "")[:300], site=perfil.get("website", ""),
                         seguidores=perfil.get("followers_count"), comercial=comercial, pontos=pts, rotulo=rot, ramo=ramo,
                         motivos=mot, consultado_em=iso())
        if "rotulo" not in p:   # ainda sem consulta: julga só pelo nome de usuário
            pts, rot, ramo, mot = pontuar({"username": u}, False)
            p.update(pontos=pts, rotulo=rot, ramo=ramo, motivos=mot + ["sem consulta do perfil"])
    mudou = fechar(banco)
    conta = {"negócio": 0, "talvez": 0, "pessoa": 0}
    ramos = {}
    for p in perfis.values():
        conta[p.get("rotulo", "pessoa")] = conta.get(p.get("rotulo", "pessoa"), 0) + 1
        if p.get("rotulo") in ("negócio", "talvez") and p.get("ramo"):
            ramos[p["ramo"]] = ramos.get(p["ramo"], 0) + 1
    resumo = {"_leia": "Contagem do radar de empresas (sem nomes). A lista fica cifrada em radar.enc; abrir em docs/radar-glai.html.",
              "total": len(perfis), **{"negocios" if k == "negócio" else k: v for k, v in conta.items()}, "ramos": ramos,
              "consultas_na_rodada": consultas, "avisos": avisos[:5], "atualizado": iso()}
    gravar_se_mudou(RESUMO, resumo)
    if sem_perm:
        estado, texto = "pausado", f"{len(perfis)} pessoas anotadas; falta permissão pra olhar os perfis"
    elif conta["negócio"]:
        estado, texto = "trabalhou", f"{conta['negócio']} negócio(s) e {conta['talvez']} talvez entre {len(perfis)} pessoas que interagiram"
    else:
        estado, texto = "ok", f"Nenhum negócio ainda entre {len(perfis)} pessoas que interagiram"
    registrar_agente("radar", estado, texto, negocios=conta["negócio"], talvez=conta["talvez"])
    print(texto, "| lista mudou" if mudou else "| lista igual")


if __name__ == "__main__":
    if "--simular" in sys.argv:
        from teste_simulado import testar_radar
        testar_radar()
    else:
        rodar()
