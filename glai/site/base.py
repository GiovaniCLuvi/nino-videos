"""Moldura comum das páginas públicas da Glai (docs/glai/). Gerado por glai/site/gerar.py."""
import html

FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
          '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800'
          '&family=Instrument+Sans:wght@400;600&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">')

CSS = """
:root{--f:#080A0F;--c:#0E1218;--l:#1E2530;--t:#F2F4F7;--s:#A9B0BC;--v:#C8FF00;--vv:#0b0d12}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--f);color:var(--t);font:17px/1.55 'Instrument Sans',system-ui,sans-serif}
a{color:var(--v)}
.w{max-width:680px;margin:0 auto;padding:28px 20px 64px}
.topo{display:flex;justify-content:space-between;align-items:center;font:500 13px 'IBM Plex Mono',monospace;color:var(--s);letter-spacing:1px}
.logo{font:800 26px 'Bricolage Grotesque',sans-serif;color:var(--t);text-decoration:none;letter-spacing:.5px}.logo b{color:var(--v)}
h1{font:800 clamp(34px,9vw,54px)/1.02 'Bricolage Grotesque',sans-serif;letter-spacing:-1px;margin:40px 0 14px}
h1 em,h2 em{font-style:normal;color:var(--v)}
h2{font:800 28px/1.1 'Bricolage Grotesque',sans-serif;margin:48px 0 12px;letter-spacing:-.5px}
h3{font:700 19px/1.3 'Bricolage Grotesque',sans-serif;margin:26px 0 8px}
.kick{font:500 13px 'IBM Plex Mono',monospace;color:var(--v);letter-spacing:2px;text-transform:uppercase;margin-top:36px}
.sub{font-size:19px;color:#d4d9e1}
p,li{color:#d4d9e1}
.cx{background:var(--c);border:1px solid var(--l);border-radius:18px;padding:18px 20px;margin:14px 0}
.prompt{position:relative;background:var(--vv);border:1px solid var(--l);border-left:4px solid var(--v);border-radius:12px;padding:16px 16px 52px;margin:10px 0 18px;
 font:500 14px/1.55 'IBM Plex Mono',monospace;white-space:pre-wrap;color:#e9edf3}
.copiar{position:absolute;right:10px;bottom:10px;background:var(--v);color:var(--f);border:0;border-radius:999px;padding:8px 16px;font:700 14px 'Instrument Sans',sans-serif;cursor:pointer}
.copiar:active{transform:translateY(1px)}
.bt{display:inline-block;background:var(--v);color:var(--f);text-decoration:none;font:800 20px 'Bricolage Grotesque',sans-serif;padding:16px 28px;border-radius:999px;margin:8px 0}
.bt.sec{background:none;color:var(--t);border:2px solid var(--l)}
.preco{font:800 56px/1 'Bricolage Grotesque',sans-serif}.preco small{font-size:20px;color:var(--s)}
.lista{list-style:none;padding:0}.lista li{padding:8px 0 8px 30px;position:relative;border-bottom:1px solid var(--l)}
.lista li::before{content:"";position:absolute;left:4px;top:17px;width:12px;height:12px;background:var(--v);border-radius:3px}
.msg{background:#1A202A;border-radius:18px 18px 18px 6px;padding:12px 16px;margin:8px 0;max-width:92%}
.nota{font-size:14px;color:var(--s)}
.rod{margin-top:64px;padding-top:20px;border-top:1px solid var(--l);font-size:14px;color:var(--s)}
details{border-bottom:1px solid var(--l);padding:12px 0}summary{cursor:pointer;font-weight:600;color:var(--t)}
.fixo{position:sticky;bottom:0;background:linear-gradient(transparent,var(--f) 30%);padding:18px 0 14px;text-align:center}
"""

JS = """
document.querySelectorAll('.prompt').forEach(function(p){var b=document.createElement('button');b.className='copiar';b.type='button';b.textContent='Copiar';
b.onclick=function(){var t=p.innerText.replace(/Copiar$|Copiado!$/,'').trim();(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='Copiado!';setTimeout(function(){b.textContent='Copiar'},1800)}).catch(function(){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r)})};p.appendChild(b)});
"""


def pagina(titulo, descricao, corpo, caminho_raiz="../"):
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title><meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}"><meta property="og:description" content="{html.escape(descricao)}">
<meta name="theme-color" content="#080A0F"><link rel="icon" href="data:,">{FONTES}<style>{CSS}</style></head>
<body><div class="w">
<div class="topo"><a class="logo" href="{caminho_raiz}">GLAI<b>.</b></a><span>@glai.ia</span></div>
{corpo}
<div class="rod">Glai · atendentes de IA pro WhatsApp de negócios locais · <a href="https://instagram.com/glai.ia">@glai.ia</a></div>
</div><script>{JS}</script></body></html>
"""


def prompt(txt):
    return f'<div class="prompt">{html.escape(txt.strip())}</div>'
