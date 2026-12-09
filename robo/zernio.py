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
