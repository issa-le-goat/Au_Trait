"""Refait logo/icones : une icone d'appli par piece, avec le dessin de l'appli. Apres une construction, depuis sources/ : python3 outils/icones.py"""
import http.server, os, threading
from functools import partial
from PIL import Image
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(H, directory='studio/maquette')); threading.Thread(target=s.serve_forever, daemon=True).start()
h = open('studio/maquette/index.html').read(); a = "function icMet(){"; assert h.count(a) == 1
D = '../logo/icones/'; os.makedirs(D, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page()
    g.route('**/x.html', lambda r: r.fulfill(body=h.replace(a, 'setTimeout(()=>{window.IC=[ICN,icSvg]});' + a, 1), content_type='text/html'))
    g.goto(f'http://127.0.0.1:{s.server_port}/x.html'); g.wait_for_function('window.IC')
    L = g.evaluate("()=>Object.entries(IC[0]).map(([k,n])=>[n,IC[1](k),IC[1](k,2.2)])")
    for n, normal, petit in L:
        open(D + n + '.svg', 'w').write(normal)
        for t, svg, f in ((180, normal, '-180'), (192, normal, '-192'), (512, normal, '-512'), (512, petit, '-android')):
            q = b.new_page(viewport={'width': t, 'height': t}); q.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{t}px;height:{t}px}}</style>' + svg); q.screenshot(path=D + n + f + '.png'); q.close()
            Image.open(D + n + f + '.png').convert('RGB').quantize(128, dither=0).save(D + n + f + '.png', optimize=True)
print(len(L), 'icones')
