"""TikTok via Zernio (app já aprovado pelo TikTok): publica direto, público, sozinho.
Precisa do secret ZERNIO_API_KEY e da conta TikTok conectada no painel do Zernio."""
import os, time
import requests

API = "https://zernio.com/api/v1"


def _h(var="ZERNIO_API_KEY"):
    """var = nome do secret da conta Zernio (cada conta do Zernio tem a sua chave; post.zernio_chave escolhe)."""
    chave = os.environ.get(var or "ZERNIO_API_KEY")
    if not chave:
        raise RuntimeError(f"falta o secret {var}")
    return {"Authorization": f"Bearer {chave}", "Content-Type": "application/json"}


def _limpa(u):
    return (u or "").lower().lstrip("@").strip()


def conta_tiktok(usuario=None, var=None):
    """Conta TikTok conectada no Zernio. Com usuario (ex. "nino.historia"), so aceita essa conta:
    nunca posta na conta errada quando ha mais de uma conectada."""
    r = requests.get(f"{API}/accounts", headers=_h(var), timeout=60)
    r.raise_for_status()
    contas = r.json().get("accounts", [])
    tk = [c for c in contas if c.get("platform") == "tiktok"]
    if not tk:
        raise RuntimeError("nenhuma conta TikTok conectada no Zernio")
    if usuario:
        alvo = _limpa(usuario)
        tk = [c for c in tk if alvo in (_limpa(c.get("username")), _limpa(c.get("displayName")))]
        if not tk:
            raise RuntimeError(f"conta TikTok @{alvo} não está conectada no Zernio")
    elif len(tk) > 1:
        raise RuntimeError("mais de uma conta TikTok no Zernio: defina tiktok_conta no post ou tiktok_conta_zernio na config")
    return tk[0]["_id"], tk[0].get("username") or tk[0].get("displayName")


def postar(post, cfg):
    var = post.get("zernio_chave") or "ZERNIO_API_KEY"
    h = _h(var)
    conta, nome = conta_tiktok(post.get("tiktok_conta") or cfg.get("tiktok_conta_zernio"), var)
    corpo = {
        "content": post["legenda"][:2200],
        "mediaItems": [{"type": "video", "url": post["video"]}],
        "platforms": [{"platform": "tiktok", "accountId": conta}],
        "tiktokSettings": {
            "privacy_level": cfg.get("tiktok_privacidade_zernio", "PUBLIC_TO_EVERYONE"),
            "allow_comment": True, "allow_duet": True, "allow_stitch": True,
            "videoMadeWithAi": True,
            "content_preview_confirmed": True, "express_consent_given": True,
        },
        "publishNow": True,
    }
    r = requests.post(f"{API}/posts", headers={**h, "Idempotency-Key": post["id"] + "-tiktok"}, json=corpo, timeout=120)
    if r.status_code >= 300:
        raise RuntimeError(f"Zernio {r.status_code}: {r.text[:300]}")
    p = r.json().get("post") or r.json()
    pid = p.get("_id") or p.get("id")
    estado, link = p.get("status", "?"), None
    for _ in range(30):
        if estado in ("published", "failed", "partial", "cancelled"):
            break
        time.sleep(10)
        p = requests.get(f"{API}/posts/{pid}", headers=h, timeout=60).json().get("post", {})
        estado = p.get("status", "?")
    for pl in p.get("platforms", []):
        link = pl.get("platformPostUrl") or link
        if pl.get("status") == "failed":
            raise RuntimeError(f"Zernio/TikTok falhou: {str(pl.get('error') or pl.get('errorMessage') or pl)[:300]}")
    if estado == "failed":
        raise RuntimeError(f"Zernio falhou: {str(p)[:300]}")
    return {"id": pid, "estado": estado, "modo": "zernio", "conta": nome, "link": link}


CHAVES = ("ZERNIO_API_KEY", "ZERNIO_API_KEY_CSR", "ZERNIO_API_KEY_FORMATOS")


def _num(d, *nomes):
    for n in nomes:
        v = d.get(n)
        if isinstance(v, (int, float)):
            return int(v)
    for k, v in d.items():  # qualquer campo de seguidores que o Zernio mande
        if "follower" in k.lower() and "following" not in k.lower() and isinstance(v, (int, float)):
            return int(v)
    return None


def metricas_contas(pular=("nino.historia",)):
    """Métricas das contas TikTok ligadas no Zernio (todas as chaves). A do Nino o robô já lê direto do TikTok.
    Tenta: dados da própria conta -> insights da conta -> views por vídeo. O que o plano do Zernio não liberar fica com 'aviso'."""
    contas, vistas = {}, set()
    for var in CHAVES:
        if not os.environ.get(var):
            continue
        h = _h(var)
        try:
            r = requests.get(f"{API}/accounts", headers=h, timeout=60)
            r.raise_for_status()
        except Exception as e:
            print(f"Zernio {var}: não li as contas ({str(e)[:120]})")
            continue
        for c in r.json().get("accounts", []):
            if c.get("platform") != "tiktok" or c["_id"] in vistas:
                continue
            vistas.add(c["_id"])
            user = _limpa(c.get("username") or c.get("displayName"))
            if user in pular:
                continue
            res = {"conta": user, "rede": "tiktok", "seguidores": _num(c, "followersCount", "followers_count", "followers"),
                   "videos": [], "avisos": []}
            meta = c.get("metadata") or c.get("profileData") or {}
            if res["seguidores"] is None and isinstance(meta, dict):
                res["seguidores"] = _num(meta, "follower_count", "followersCount")
            ins = requests.get(f"{API}/analytics/tiktok/account-insights", headers=h, timeout=60,
                               params={"accountId": c["_id"], "metricType": "total_value",
                                       "metrics": "follower_count,likes_count,video_count"})
            if ins.ok:
                m = ins.json().get("metrics", {})
                tot = lambda k: (m.get(k) or {}).get("total")
                if tot("follower_count") is not None:
                    res["seguidores"] = tot("follower_count")
                res["curtidas_total"] = tot("likes_count")
                res["total_videos"] = tot("video_count")
            else:
                res["avisos"].append(f"insights {ins.status_code}: {ins.text[:160]}")
            an = requests.get(f"{API}/analytics", headers=h, timeout=60,
                              params={"accountId": c["_id"], "platform": "tiktok", "limit": 20, "sortBy": "date", "order": "desc"})
            if an.ok:
                for p in an.json().get("posts", []):
                    a = p.get("analytics") or {}
                    pa = next((x for x in p.get("platformAnalytics") or p.get("platforms") or [] if isinstance(x, dict)), {})
                    a = a or pa.get("analytics") or {}
                    res["videos"].append({"id": p.get("postId") or p.get("_id"), "titulo": (p.get("content") or "")[:60],
                                          "data": p.get("publishedAt") or p.get("scheduledFor"),
                                          "link": pa.get("platformPostUrl") or p.get("platformPostUrl"),
                                          "views": a.get("views", 0) or 0, "likes": a.get("likes", 0) or 0,
                                          "comentarios": a.get("comments", 0) or 0, "compartilhamentos": a.get("shares", 0) or 0})
            else:
                res["avisos"].append(f"vídeos {an.status_code}: {an.text[:160]}")
            if res["seguidores"] is None:
                res["chaves_conta"] = sorted(k for k in c.keys())[:40]  # para descobrir onde o Zernio põe os números
            contas[user] = res
    return contas
