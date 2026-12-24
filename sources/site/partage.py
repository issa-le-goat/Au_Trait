"""Refait logo/partage.png, l'image d'apercu des liens (1200 x 630)."""
import re
from playwright.sync_api import sync_playwright
h=open('../index.html').read()
O=re.search(r'const CVO="([^"]+)"',h)[1]
b="../polices/"
import base64
f=lambda n:base64.b64encode(open(b+n,'rb').read()).decode()
pg=f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:G;font-weight:800;src:url(data:font/woff2;base64,{f('gabarito-800.woff2')})}}@font-face{{font-family:F;font-weight:600;src:url(data:font/woff2;base64,{f('figtree-600.woff2')})}}
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;background:#111217;color:#fff;position:relative;overflow:hidden}}
.d{{position:absolute;inset:0;background:radial-gradient(900px 640px at 82% 6%,#3e80ff,#25447f 38%,#18243c 66%,transparent);-webkit-mask:conic-gradient(#000 25%,transparent 0 50%,#000 0 75%,transparent 0) 100% 0/300px 300px}}
h1{{position:absolute;left:84px;top:196px;margin:0;font:800 148px/1 G;letter-spacing:-.02em}}.t{{position:absolute;left:92px;top:366px;width:300px;height:16px;border-radius:8px;background:#1f6bff}}p{{position:absolute;left:90px;top:412px;margin:0;font:600 38px/1.3 F;color:#dfe5eb}}
svg{{position:absolute;right:92px;top:36px;height:560px}}</style><div class=d></div><h1>Au trait</h1><div class=t></div><p>Apprends les échecs,<br>coup par coup.</p>
<svg viewBox="0 -14 276 336"><g fill=none stroke="#5e94ff" stroke-width=1.2 opacity=.75><path d="M141 -10V318M20 228H262M20 274H262"/><circle cx=100 cy=108 r=40 /><circle cx=44 cy=143 r=20 /><circle cx=135 cy=120 r=86 /></g><path d="{O}" fill="#fff" fill-rule=evenodd /><path fill="#111217" d="M78.5 85.0C84.4 78.0 93.8 76.0 103.2 79.0C99.7 88.0 86.7 92.0 78.5 85.0ZM36.0 131.0C43.1 133.0 44.2 140.0 37.2 145.0C34.8 140.0 34.8 135.0 36.0 131.0Z"/></svg>"""
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1200,'height':630});g.set_content(pg);g.wait_for_timeout(400);g.screenshot(path='../logo/partage.png')
