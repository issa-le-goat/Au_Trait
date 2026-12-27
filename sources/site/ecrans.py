"""Refait logo/ecran-1.png et ecran-2.png, les images montrees quand on installe l'appli. A lancer depuis sources/."""
import http.server, json, threading
from functools import partial
from PIL import Image
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(H, directory='..')); threading.Thread(target=s.serve_forever, daemon=True).start()
U = f'http://127.0.0.1:{s.server_port}/'
P = {'o': {'italienne-0': 2, 'italienne-1': 1}, 'p': {'x': 1}, 'm': {}, 'xp': 1600, 'cv': 9, 'lvl': 1, 'ob': 1, 'sr': {}, 'el': 1240, 'cq': 1, 'nc': 1}
with sync_playwright() as p:
    c = p.chromium.launch().new_context(viewport={'width': 390, 'height': 780}, device_scale_factor=2, has_touch=True, service_workers='block'); g = c.new_page()
    g.goto(U + 'manifest.webmanifest'); g.evaluate("a=>{localStorage.atelier=a;localStorage.anim='0';localStorage.installer='non'}", json.dumps(P))
    for i, h in enumerate(('ouvertures', 'o-italienne-0'), 1):
        g.goto(U + '#' + h); g.reload(); g.wait_for_timeout(2500); f = f'../logo/ecran-{i}.png'
        g.screenshot(path=f); Image.open(f).convert('RGB').quantize(200, dither=0).save(f, optimize=True)
