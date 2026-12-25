"""Compte les mots visibles en mode « Courtes » et echoue au-dela des limites. Lancer depuis sources/ : python3 outils/mots.py [--tout]
Consigne 15, commentaire d'un coup 20, fin de probleme 25, carte d'accueil 12. Demande Playwright."""
import atexit, json, re, subprocess, sys, time
from playwright.sync_api import sync_playwright
R = '..'; U = 'http://localhost:8197/'
s = subprocess.Popen([sys.executable, '-m', 'http.server', '8197', '-d', R], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); atexit.register(s.kill); time.sleep(1)
a = "addEventListener('hashchange',()=>{if(skip)"
H = open(R + '/index.html').read().replace(a, "window.X={ev:s=>eval(s)};" + a, 1)
MOTS = "(e=>{let t='';const w=document.createTreeWalker(e,4);while(w.nextNode()){const p=w.currentNode.parentElement;if(p.closest('.vh,summary,svg,[hidden]')||p.closest('button')&&!e.closest('button')||!p.checkVisibility())continue;t+=' '+w.currentNode.data}return[t.split(/\\s+/).filter(x=>/[\\p{L}\\d]/u.test(x)).length,t.replace(/\\s+/g,' ').trim()]})"
ko = 0; pire = {}
def lim(nom, n, x):
    global ko
    pire[nom] = max(pire.get(nom, (0, '')), (x[0], x[1]))
    if x[0] > n: ko += 1; print('TROP', nom, x[0], '>', n, '|', x[1][:200])
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); g = c.new_page()
    g.route(re.compile(r'^' + U + r'(index\.html)?(#.*)?$'), lambda r: r.fulfill(body=H, content_type='text/html'))
    def ouvre(P):
        g.goto(U + 'manifest.webmanifest'); g.evaluate("d=>{localStorage.clear();localStorage.anim='0';localStorage.atelier=JSON.stringify(d)}", P); g.goto(U); g.wait_for_timeout(1300)
    V = {'o': {'italienne-0': 2}, 'p': {}, 'm': {}, 'xp': 300, 'lvl': 1, 'ob': 1, 'dec': {}}; j = time.strftime('%Y-%m-%d')
    for P in (V, {**V, 'nc': 1}, {**V, 'nc': 1, 'xp': 900}, {**V, 'o': {}, 'xp': 0}, {**V, 'o': {}, 'xp': 0, 'lvl': 0}, {**V, 'lvl': None}, {**V, 'nc': 1, 'rap': {'on': 1, 'h': '17:30', 'jours': [1, 3, 5], 'deb': '2026-01-01', 'q': 1}}, {**V, 'rap': {'on': 0, 'h': '17:30', 'jours': [1], 's': 6}}):
        ouvre(P)
        for q in ('.cont', '#kc .bul', '#cuc', '#bkc', '#rpc'):
            for e in range(g.locator(q).count()):
                if g.locator(q).nth(e).is_visible(): lim('carte ' + q, 12, g.evaluate("([q,e])=>" + MOTS + "(document.querySelectorAll(q)[e])", [q, e]))
    ouvre(V); g.wait_for_function("X.ev('ready')")
    n = g.evaluate("X.ev('PUZZLES').length"); pas = 1 if '--tout' in sys.argv else 9
    for i in range(0, n, pas):
        r = g.evaluate("""async i=>{const E=X.ev,p=E('PUZZLES')[i];if(p.c=='pion'||!p.why)return null;const M=""" + MOTS + """,q=()=>document.querySelector('#panel'),o={};E('A').mix=false;location.hash='p-'+i;await new Promise(r=>setTimeout(r,40));if(!q())return null;o.consigne=M(q());o.com=[];
          const L=p.mv,B=E('B');for(let k=0;k<L.length;k+=2){let t=0;while(!B.on&&t++<60)await new Promise(r=>setTimeout(r,30));if(!B.on)return{err:p.k};const m=new (E('Chess'))(B.g.fen()).move(L[k][0]);if(!m)return{err:p.k};B.on(m);if(k+2<L.length){t=0;while((!B.on||new (E('Chess'))(B.g.fen()).turn()!=p.side)&&t++<60)await new Promise(r=>setTimeout(r,30));o.com.push(M(q()))}}
          await new Promise(r=>setTimeout(r,20));o.fin=document.querySelector('.crt')?M(q()):null;return o}""", i)
        if not r: continue
        if r.get('err') or not r['fin']: print('non joue', r.get('err') or i); ko += 1; continue
        lim('consigne', 15, r['consigne']); lim('fin de probleme', 25, r['fin'])
        for x in r['com']: lim("commentaire", 23, x)  # 20 mots, plus le nom du coup et « Et ensuite ? »
    for t in g.evaluate("X.ev('OPENINGS').flatMap(o=>o.vars.flatMap(v=>v.mv.map(m=>m[1])))"): lim("commentaire d'ouverture", 28 if t.startswith('Le coup malin') else 20, [len([w for w in t.split() if re.search(r'\w', w)]), t])
    for t in g.evaluate("(()=>{const r=[];for(let i=0;i<40;i++)r.push(...X.ev('rapMod')(X.ev('rapPlus')('" + j + "',i)).map(x=>x.txt));return r})()"): lim('rappel', 12, [len([w for w in t.split() if re.search(r'\w', w)]), t])
    b.close()
for k, v in pire.items(): print(f'{k:26} {v[0]:3}  {v[1][:110]}')
print('ok' if not ko else f'{ko} depassements'); sys.exit(1 if ko else 0)
