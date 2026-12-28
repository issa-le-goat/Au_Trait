"""Les parcours a l'ecran, un par point. python3 outils/ecrans.py [numeros] depuis sources/, apres construire.sh. Demande Playwright."""
import http.server,json,os,re,sys,threading,functools
from playwright.sync_api import sync_playwright
ICI=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAC=os.path.dirname(ICI)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=RAC));threading.Thread(target=S.serve_forever,daemon=True).start()
U=f'http://localhost:{S.server_port}/';KO=0
EX="window.X={get P(){return P},get A(){return A},B,save,Chess,ev:s=>eval(s)};"
PAGE=open(ICI+'/studio/maquette/page.html').read().replace("addEventListener('hashchange',()=>{if(skip)",EX+"addEventListener('hashchange',()=>{if(skip)",1)
BASE={'o':{'italienne-0':1},'p':{},'m':{},'xp':900,'cv':9,'lvl':0,'ob':1,'sr':{},'el':800,'txt':'c','cch':'t'}
def ok(n,c,x=''):
    global KO;KO+=not c;print('OK  ' if c else 'RATE',n,x)
pw=sync_playwright().start();BR=pw.chromium.launch()
def ouvre(w=390,h=844,**d):
    c=BR.new_context(viewport={'width':w,'height':h},has_touch=True,service_workers='block');g=c.new_page();g.er=[]
    g.on('pageerror',lambda e:g.er.append(str(e)))
    g.route(re.compile('^'+re.escape(U)+r'(index\.html)?(#.*)?$'),lambda r:r.fulfill(body=PAGE,content_type='text/html'))
    g.goto(U+'manifest.webmanifest');g.evaluate("d=>{localStorage.anim='0';localStorage.atelier=JSON.stringify(d)}",{**BASE,**d});g.goto(U);g.wait_for_timeout(1200);return g
def va(g,h,t=700):g.evaluate("h=>{location.hash=h}",h);g.wait_for_timeout(t)
def joue(g,a,b):
    x=g.locator('#board').bounding_box();q=x['width']/8;f=g.evaluate('X.B.flip')
    for k in(a,b):
        c,l=ord(k[0])-97,int(k[1])-1;g.mouse.click(x['x']+((7-c if f else c)+.5)*q,x['y']+((l if f else 7-l)+.5)*q);g.wait_for_timeout(120)
def partie(g,b,m,**k):
    g.evaluate("([b,m,k])=>{X.P.game={b,me:'w',m,...k};X.save();location.hash='jouer'}",[b,m,k]);g.wait_for_timeout(300);va(g,'partie',1500)
def attend(g,re_,t=15000):
    try:g.wait_for_function("r=>new RegExp(r,'i').test(document.querySelector('#panel').innerText)",arg=re_,timeout=t)
    except Exception:pass
    return re.sub(r'\s+',' ',g.locator('#panel').inner_text())
T={}
def point(n):return lambda f:T.setdefault(n,f)
IMP=lambda c,n=3:{'u':'moi','t':1,'g':[{'me':'w','r':'p','o':'Bob','d':'2026-12-20','id':f'c{i}aaaa','L':{'k':0,'i':0},'bl':[{'c':c,'l':300,'k':10,'ph':0}]} for i in range(n)]}

@point(2)
def p2():
    for c,page,txt in(('Pièce laissée en prise','enprise','Touche tes pièces en danger'),('Fourchette subie','menaces-f','Fourchettes adverses'),('Mat non vu','menaces-m','Mats à éviter'),('Menace non vue','menaces-cd','Prises à éviter')):
        g=ouvre(imp=IMP(c));va(g,'importer');b=g.locator('#list button',has_text="M'entraîner");ok(c+' : M\'entraîner',b.count()==1 and b.get_attribute('data-go')==page)
        b.click();g.wait_for_timeout(800);ok('  ouvre le bon exercice',txt in g.evaluate('document.body.innerText'))
        L=g.evaluate("X.ev('pjFais')()");t=[s['t'] for s in L if s['t'] in('ep','mn','pb')];gen=g.evaluate("L=>[...new Set(L.filter(s=>s.t=='mn').map(s=>X.ev('mnDe')(s.k)[7]))].sort().join('')",L)
        ok('  plan du jour',t==['ep'] if page=='enprise' else t==['mn']*5 and set(gen)<=set(page[8:]),str(t)+gen);ok('  sans erreur',not g.er,g.er[:1])
        va(g,'jour');g.locator('#sea').click();g.wait_for_timeout(1500);ok('  le plan démarre',(g.evaluate('location.hash')=='#enprise') if page=='enprise' else g.evaluate('location.hash').startswith('#menace-'),g.evaluate('location.hash'));g.close()

for n in([int(x) for x in sys.argv[1:]] or sorted(T)):print('== point',n);T[n]()
BR.close();pw.stop();sys.exit(1 if KO else 0)
