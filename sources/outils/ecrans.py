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
def tape(g,k):
    x=g.locator('#board').bounding_box();q=x['width']/8;f=g.evaluate('X.B.flip');c,l=ord(k[0])-97,int(k[1])-1;g.mouse.click(x['x']+((7-c if f else c)+.5)*q,x['y']+((l if f else 7-l)+.5)*q);g.wait_for_timeout(120)
def partie(g,b,m,G=None,**k):
    if G is not None:k['g']=G
    g.evaluate("([b,m,k])=>{X.P.game={b,me:'w',m,...k};X.save();location.hash='jouer'}",[b,m,k]);g.wait_for_timeout(300);va(g,'partie',1500)
def attend(g,re_,t=15000):
    try:g.wait_for_function("r=>new RegExp(r,'i').test(document.querySelector('#panel').innerText)",arg=re_,timeout=t)
    except Exception:pass
    return re.sub(r'\s+',' ',g.locator('#panel').inner_text())
def plein(g,sel='.bfc,#bil .blr'):
    """ouvre le bilan en pleine page, et rend son texte"""
    try:g.wait_for_selector(sel,timeout=40000,state='attached')
    except Exception:pass
    # l'annonce d'un succes peut passer devant : on la ferme
    for _ in range(4):
        g.wait_for_timeout(900);z=g.locator('#sua button',has_text='Continuer')
        if z.count():z.click()
    g.locator('#ctl button',has_text=re.compile('Voir le bilan|Comprendre')).click();g.wait_for_timeout(400);return re.sub(r'\s+',' ',g.locator('#panel').inner_text())
PAGE_JS=lambda:open(RAC+'/app.js').read()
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

@point(3)
def p3():
    import random
    HAS="Math.random=()=>window.AL??.01;"
    def pose(coup,**k):
        g=ouvre(**k);g.evaluate(HAS);partie(g,'roque',['e4','e5','Nf3','Nc6','Nc3','Nf6']);joue(g,*coup);return g,attend(g,'Ton coup :|Tu perds|perds ton|Matériel égal.*Explications')
    g,t=pose(('f3','h4'));t=attend(g,'Ton coup :');ok('coup qui met en danger','peut prendre après ce coup' in t,t[:80]);g.close()
    g,t=pose(('d2','d4'));t=attend(g,'Ton coup :');ok('avant un bon coup','peut prendre après ce coup' in t and not re.search('bon|mauvais|gaffe|erreur',t.split('Ne plus')[0],re.I),t[:120])
    B=g.locator('#ctl button').all_inner_texts();ok('deux choix égaux',B==['Changer','Garder'] and g.locator('#ctl .pri').count()==0,B)
    g.locator('#ctl button',has_text='Garder').click();t=attend(g,'tient');ok('retour après la décision','Bien vérifié' in t,t[:80]);q=g.evaluate('X.P.qn');ok('compté comme bien répondu',q=={'b':0,'g':1,'k':1},q);ok('sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();g.evaluate(HAS);partie(g,'roque',['e4','e5','Bc4','Nc6','Qh5']);g.close()
    g=ouvre();g.evaluate(HAS);g.evaluate("X.P.game={b:'roque',me:'b',m:['e4','e5','Bc4','Nc6','Qh5']};X.save()");va(g,'partie',1500);joue(g,'g8','f6');t=attend(g,'Ton coup :');ok('vraie menace : le mat du berger','Que menace son dernier coup' in t,t[:80]);g.locator('#ctl button',has_text='Changer').click();g.wait_for_timeout(300);ok('changer rend la main',g.evaluate('X.P.game.m.length')==5 and g.evaluate('X.P.qn.k')==1);g.close()

@point(4)
def p4():
    g=ouvre(qm=0);partie(g,'roque',['e4','e5','Nf3','Nc6']);joue(g,'f3','g5');t=attend(g,'Pourquoi');ok('le résumé','tu perds ton cavalier' in t,t[:90]);dit=t.split('Mieux')[0]
    g.wait_for_timeout(2500);g.locator('#panel .nsq').click();g.wait_for_timeout(900);S=[]
    for _ in range(6):
        g.wait_for_timeout(700);x=g.locator('#panel .pqs').inner_text();S.append(re.sub(r'\s+',' ',x));b=g.locator('#ctl button',has_text='Suivant')
        if not b.count() or b.is_disabled():break
        b.click()
    print('    ',*S,sep='\n     ');ok('deux ou trois coups montrés, puis la règle',3<=len(S)<=4 and S[0].startswith('Sa réponse') and S[-1].startswith('À retenir'),len(S));ok('le résumé n\'est pas répété',not any('perds ton cavalier' in x or 'perds' in x for x in S));ok('la règle parle du cavalier','Avant de poser ton cavalier' in S[-1],S[-1])
    g.locator('#ctl .pri').click();g.wait_for_timeout(600);ok('retour à la partie, le bot a joué',g.evaluate('X.P.game.m.length')==6 and g.locator('#ctl button',has_text='Reprendre').count()==1);ok('sans erreur',not g.er,g.er[:1]);g.close()

@point(5)
def p5():
    g=ouvre();M='e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 d5 exd5 Nxd4 Qa4+ Bd7 Qa5 Bb6 Qa3 Nc2+ Ke2 Nxa3 Nxa3 e4 Nd4 Bg4+'.split()
    partie(g,'roque',M);g.wait_for_timeout(800);g.locator('#ctl button',has_text='Abandonner').click();g.wait_for_timeout(200);g.locator('#ctl button',has_text='Sûr').click();t=plein(g)
    ok('le bilan donne l\'habitude','À retenir Avant chaque coup, regarde ce que tu peux prendre, surtout la pièce qui vient de bouger.' in t,t[:330]);ok('sans erreur',not g.er,g.er[:1]);g.close()

def faux(g,p):
    m=g.evaluate("p=>{const c=new X.Chess(p.f),s=c.moves({verbose:true}).find(m=>!(m.from==p.a&&m.to==p.b)&&!/[#=]/.test(m.san));return[s.from,s.to]}",p);joue(g,*m)
PB="k=>{const p=X.ev('PUZZLES').find(p=>p.k==k)||X.ev('nsDe')(k),c=new X.Chess(p.start),m=X.ev('mk')(c,p.mv[0][0]);return{k:p.k,i:p.i,f:p.start,a:m.from,b:m.to}}"
@point(6)
def p6():
    def verifie(g,k,x0,nom):
        q=g.evaluate("k=>({xp:X.P.xp,fait:!!X.P.p[k],rev:!!(X.P.sr||{})['p:'+k],jour:(X.P.day||{}).p||0})",k);ok(nom+' : pas d\'XP',q['xp']==x0,q['xp']-x0);ok(nom+' : pas compté réussi',not q['fait'] and not q['jour']);ok(nom+' : dans les révisions',q['rev'])
    g=ouvre();g.wait_for_function("X.ev('ready')");k=g.evaluate("X.ev('PUZZLES').find(p=>p.r&&p.c=='fourchettes'&&p.mv.length==3&&!p.alt).k");p=g.evaluate(PB,k);va(g,'p-%d'%p['i']);x0=g.evaluate('X.P.xp');faux(g,p);g.wait_for_timeout(500);g.locator('#ctl button',has_text='Voir la solution').click();t=attend(g,'La solution|Résolu');ok('page problème : titre','La solution' in t and 'Résolu' not in t,t[:80]);verifie(g,k,x0,'page problème')
    g.locator('#ctl button',has_text='Recommencer').click();g.wait_for_timeout(500);e0=g.evaluate("X.ev('EL')()")
    g.evaluate("k=>{const p=X.ev('PUZZLES').find(p=>p.k==k);window.M=[];const c=new X.Chess(p.start);p.mv.forEach((m,i)=>{const v=X.ev('mk')(c,m[0]);if(i%2==0)M.push([v.from,v.to])})}",k)
    for m in g.evaluate('M'):joue(g,*m);g.wait_for_timeout(1300)
    ok('refait seul ensuite : compté, 2 XP, niveau inchangé',g.evaluate("k=>!!X.P.p[k]",k) and g.evaluate('X.P.xp')==x0+2 and g.evaluate("X.ev('EL')()")==e0,g.evaluate('X.P.xp')-x0);ok('sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();g.wait_for_function("X.ev('ready')");va(g,'nonstop',1500);k=g.evaluate('X.P.ns.k');p=g.evaluate(PB,k);x0=g.evaluate('X.P.xp');faux(g,p);g.wait_for_timeout(600);g.locator('[data-rf="1"]').first.click();t=attend(g,'était la solution|Pourquoi');ok('Non-stop : phrase','solution' in t,t[:100]);verifie(g,k,x0,'Non-stop');ok('sans erreur',not g.er,g.er[:1]);g.close()

@point(8)
def p8():
    import time as t0
    now=int(t0.time()*1000);D=86400000
    def parties(c,avant,apres,par):return [{'me':'w','r':'p','o':'Bob','d':'2026-12-20','t':now-(20+i)*D,'id':f'c{i}aaaa','L':{'k':0,'i':0},'bl':[{'c':c,'l':300,'k':10,'ph':0}]*2} for i in range(avant)]+[{'me':'w','r':'g','o':'Eve','d':'2026-12-27','t':now-D-i*60000,'id':f'c{i}bbbb','L':{'k':0,'i':0},'bl':[{'c':c,'l':300,'k':10,'ph':0}]*par} for i in range(apres)]
    txt=lambda g:re.sub(r'\s+',' ',g.locator('.hbc').inner_text())
    g=ouvre();va(g,'jour');ok('sans partie : invitation courte','Ajoute-les' in txt(g),txt(g));g.close()
    g=ouvre(imp={'u':'moi','t':1,'g':parties('Pièce laissée en prise',10,0,0)});va(g,'jour');x=txt(g);ok('choisie, avec sa raison','20 fois dans tes 10' in x and '2 par partie' in x and 'pas encore de partie' in x,x)
    g.locator('#hbx').click();g.wait_for_timeout(800);ok('exercice : « En prise ? », trois positions',g.evaluate('location.hash')=='#enprise' and '1 sur 3' in g.evaluate('document.body.innerText'));
    for i in range(3):
        d=g.evaluate("()=>{const C=X.P.epz.c,e=X.ev('EPR')[C.l[C.m.length]],c=new X.Chess(e[0]+' - 0 1'),q=X.ev('epCib')(c,e[1]==2?'wb':c.turn()).filter(x=>x.ok).map(x=>x.s);return{q,m:e[2].split(' ')[0]}}")
        for s in d['q']:
            joue(g,s,s);g.wait_for_timeout(50)
        if g.locator('#ctl .pri').is_disabled():
            for s in d['q']:
                b=g.locator('#board').bounding_box();q=b['width']/8;f=g.evaluate('X.B.flip');c,l=ord(s[0])-97,int(s[1])-1;g.mouse.click(b['x']+((7-c if f else c)+.5)*q,b['y']+((l if f else 7-l)+.5)*q);g.wait_for_timeout(80)
        g.locator('#ctl .pri').click();g.wait_for_timeout(250);g.locator('#ctl .pri').click();g.wait_for_timeout(250);joue(g,d['m'][:2],d['m'][2:4]);g.wait_for_timeout(400);g.locator('#ctl .pri').click();g.wait_for_timeout(600)
    ok('fait pour aujourd\'hui',g.evaluate('location.hash')=='#jour' and 'Exercice du jour : fait' in txt(g),txt(g)[-60:]);va(g,'enprise');ok('« En prise ? » reste une série de dix','1 sur 10' in g.evaluate('document.body.innerText'));ok('sans erreur',not g.er,g.er[:1]);g.close()
    H=lambda c:{'c':c,'t':now-3*D,'n':20,'g':10,'b':{'n':20,'g':10},'j':[]}
    for n,par,att in((5,0,'Encore 3 parties avant de comparer'),(9,0,'Tu fais nettement moins'),(9,2,'Pas de différence nette')):
        g=ouvre(imp={'u':'moi','t':1,'g':parties('Fourchette subie',10,n,par)},hb=H('Fourchette subie'));va(g,'jour');ok(f'{n} parties après, {par} erreurs chacune',att in txt(g),txt(g)[-150:]);
        if n==5:
            g.locator('#hbx').click();g.wait_for_timeout(700);a=g.evaluate('location.hash');ok('exercice : fourchettes adverses',a.startswith('#menace-') and g.evaluate("X.ev('mnDe')(location.hash.slice(8))[7]")=='f')
            for i in range(3):
                g.locator('#ctl button',has_text='Montrer la menace').click();g.wait_for_timeout(200);g.locator('#ctl button',has_text='Montrer un bon coup').click();g.wait_for_timeout(300);g.locator('#ctl .pri').click();g.wait_for_timeout(700)
            ok('trois positions, puis retour',g.evaluate('location.hash')=='#jour' and 'fait' in txt(g))
        ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(9)
def p9():
    g=ouvre(bc='w',txt='l');va(g,'jouer');g.locator('#sfc button',has_text='Oui').click();ok('sans pendule choisie : 10 minutes','10 minutes' in g.locator('#sfd').inner_text());g.locator('[data-bot=roque]:not(.aje *)').click();g.wait_for_timeout(1500);G=g.evaluate('X.P.game');ok('partie sans filet, avec pendule',G.get('sf')==1 and G['pd']['b']==600000,G.get('pd'))
    ok('seulement Abandonner',g.locator('#ctl button').all_inner_texts()==['Abandonner']);ok('la pendule est là',g.locator('.pdb').count()==1)
    vu=[]
    for a,b in(('e2','e4'),('d1','h5'),('h5','f7')):
        if not g.evaluate("([a,b])=>{const c=new X.Chess();X.P.game.m.forEach(m=>c.move(m));return c.moves({verbose:true}).some(m=>m.from==a&&m.to==b)}",[a,b]):break
        n=g.evaluate('X.P.game.m.length');joue(g,a,b)
        try:g.wait_for_function('n=>!X.P.game||X.P.game.m.length>n+1',arg=n,timeout=20000)
        except Exception:pass
        g.wait_for_timeout(1200);vu.append(re.sub(r'\s+',' ',g.locator('#panel').inner_text()))
    ok('Kavi se tait, même sur une gaffe',len(vu)>1 and not any(re.search('Gaffe|Erreur|Imprécision|Mieux|Excellent|Bon coup|Théorie|Pourquoi|Explications|Tu perds|puis décide',x) for x in vu),vu)
    ok('l\'erreur est gardée pour le bilan',g.evaluate('(X.P.err||[]).length')>=(1 if len(vu)>2 else 0));ok('sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();M='e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 d5 exd5 Nxd4 Qa4+ Bd7 Qa5 Bb6 Qa3 Nc2+ Ke2 Nxa3 Nxa3 e4 Nd4 Bg4+'.split();partie(g,'roque',M,sf=1,pd={'b':600000,'i':0,'t':{'w':500000,'b':500000}});g.locator('#ctl button').click();g.wait_for_timeout(200);g.locator('#ctl button').click();t=plein(g);ok('le bilan s\'ouvre à la fin','À retenir' in t and g.locator('.bic').count()==1,t[:160]);
    g.locator('#ctl button',has_text='Revanche').click();g.wait_for_timeout(800);ok('la revanche reste sans filet',g.evaluate('X.P.game.sf')==1);g.close()
    g=ouvre();partie(g,'roque',['e4','e5']);ok('une partie normale garde ses aides',g.locator('#ctl button').all_inner_texts()==['Reprendre','Indice','Abandonner']);g.close()

P1='e4 c6 Ke2 Nf6 e5 Nd5 c3 d6 d4 dxe5 c4 Nf4+ Kf3 c5 d5 Nc6 Bxf4 Nd4+ Ke4 Bf5+ Ke3 Nc2+ Kd2 exf4 Nc3 Nxa1 Ne4 Bxe4 Qxa1 e6 f3 Qa5+ Kd1 Bg6 d6 Qb6 d7+ Kxd7 Ne2 Bd6 Nc3 Be5 Kc1 Rhf8'.split()
@point(101)
def p101():
    g=ouvre(qm=0,lvl=1);partie(g,'kavi',P1);joue(g,'a1','b1');t=attend(g,'Gaffe|Erreur|Imprécision');ok('coach : 23.Db1 est une gaffe','Gaffe' in t and 'ta dame' in t,t[:120]);ok('dans les révisions',g.evaluate("X.P.err.some(e=>e.y=='Qb1')"));ok('sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1);R=g.evaluate("async m=>{const R=await X.ev('analyse')([{m,me:'w',r:'p',o:'Bob',d:'2026-12-20',id:'c1x'}],()=>{});return R[0].bl.map(b=>[b.k,b.c])}",' '.join(P1+['Qb1','Bxb1','Kxb1']));ok('Mes parties : la dame laissée est comptée',[44,'Pièce laissée en prise'] in R,R);g.close()

@point(102)
def p102():
    def seuil(g):return g.evaluate("X.ev('need')(9)-1")
    g0=ouvre();xp=seuil(g0);menace=g0.evaluate("X.ev('MEN')[0][0]");g0.wait_for_function("X.ev('ready')");calc=g0.evaluate("(()=>{X.ev('go')('calcul');return 1})()");g0.wait_for_timeout(700);calc=g0.evaluate("[...document.querySelectorAll('[data-go^=\"calcul-\"]')][0].dataset.go");va(g0,'critique');cri=g0.evaluate("[...document.querySelectorAll('[data-go^=\"critique-\"]')][0].dataset.go");g0.close()
    for h in(cri,calc,'menace-'+menace,'enprise','finale-0','l-3','serie10','nonstop','p-5'):
        g=ouvre(xp=xp,cv=8,ob=1);g.wait_for_function("X.ev('ready')");va(g,h,1200);g.evaluate("X.ev('gain')(12,'p')");g.wait_for_timeout(3200);ok(h+' : rien par-dessus',g.locator('.unl').count()==0 and g.locator('#play').is_visible());g.reload();g.wait_for_timeout(500)
        ok('  gardé, même si on ferme',g.evaluate("(JSON.parse(localStorage.atelier)).cof")==8);va(g,'problemes',4000);ok('  ouvert au retour',g.locator('.unl').count()==1);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(xp=xp,cv=8);g.wait_for_function("X.ev('ready')");va(g,'jour',1200)
    if g.locator('#jb').count():
        g.evaluate("(()=>{const p=X.ev('jbPos')();window.M=[];const c=new X.Chess(p.start);p.mv.forEach((m,i)=>{const v=X.ev('mk')(c,m[0]);if(i%2==0)M.push([v.from,v.to])})})()")
        for m in g.evaluate('M'):
            joue(g,*m);g.wait_for_timeout(1000)
            if g.locator('.pro button').count():g.locator('.pro button').first.click();g.wait_for_timeout(1000)
        g.wait_for_timeout(3000);ok('position du jour : l\'explication reste lisible',g.evaluate('X.P.xp')>xp and g.locator('.unl').count()==0,g.locator('#jbt').inner_text());va(g,'problemes',4000);ok('  ouvert ensuite',g.locator('.unl').count()==1)
    g.close()

@point(103)
def p103():
    for w,h in((320,568),(360,640),(390,844),(1366,768)):
        g=ouvre(w,h,lvl=0);g.evaluate("Math.random=()=>.01");partie(g,'kavi',['e4','e5']);joue(g,'e1','e2');t=attend(g,'Ton coup :')
        R=g.evaluate("""()=>{const p=document.querySelector('#panel').getBoundingClientRect(),v=q=>{const b=document.querySelector(q).getBoundingClientRect();return b.top>=p.top-1&&b.bottom<=Math.min(p.bottom,innerHeight)+1&&b.height>0},B=[...document.querySelectorAll('#ctl button')].map(b=>b.getBoundingClientRect());return{q:v('#panel .s10t'),c:v('#panel .say'),h:Math.min(...B.map(b=>b.height)),cote:B[0].top==B[1].top,large:document.documentElement.scrollWidth<=innerWidth,b:document.querySelector('#board').offsetWidth}}""")
        ok(f'{w} x {h} : question et coup lisibles sans défiler',R['q'] and R['c'] and R['h']>=44 and R['cote'] and R['large'],R);g.screenshot(path=os.environ.get('CAP','/tmp')+f'/q{w}.png');b0=R['b'];g.locator('#ctl button',has_text='Changer').click();g.wait_for_timeout(300);ok('  l\'échiquier reprend sa taille',g.evaluate("!document.querySelector('#play').classList.contains('qz')"));ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(105)
def p105():
    def P(m,k,x,y,i='c1x'):return {'me':'w','r':'g','o':'Bob','d':'2026-12-20','id':i,'m':m,'L':{'k':k,'o':'italienne','i':2,'n':'Partie italienne','x':x,'y':y,'mine':True},'bl':[]}
    g=ouvre(imp={'u':'moi','t':1,'g':[P('e4 e5 Nf3 Nc6 Bc4 Nf6 d3 Bc5',6,'Ng5','d3'),P('e4 e5 Nf3 Nc6 Bc4 Nf6 g4 d5',6,'Ng5','g4','c2x')]});va(g,'importer')
    try:g.wait_for_function("X.P.imp.g.every(g=>g.L.bon!==undefined)",timeout=60000)
    except Exception:pass
    g.wait_for_timeout(500);t=re.sub(r'\s+',' ',g.locator('#list').inner_text());ok('4.d3 est bon aussi','d3 est bon aussi. Ici, tu apprends Cg5.' in t);ok('4.g4 garde le message actuel','Tu en sors au coup 4 avec g4, la ligne était Cg5.' in t);ok('« Ton ouverture » ne compte que g4',g.evaluate("X.ev('cxSorties')(X.P.imp.g)[0].n")==1);ok('sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();R=g.evaluate("async()=>{const R=await X.ev('analyse')([{m:'e4 e5 Nf3 Nc6 Bc4 Nf6 d3 Bc5 O-O O-O',me:'w',r:'g',o:'Bob',d:'2026-12-20',id:'c3x'}],()=>{});return R[0].L}");ok('nouvelle partie : jugée à la lecture',R.get('bon')==1,R);g.close()
    g=ouvre(o={'italienne-2':1});g.evaluate("X.A.next='test'");va(g,'o-italienne-2',1500)
    for a,b in(('e2','e4'),('g1','f3'),('f1','c4')):joue(g,a,b);g.wait_for_timeout(1500)
    joue(g,'d2','d3');t=attend(g,'est bon aussi|pas le coup');ok('de mémoire : dit bon, puis on redemande','d3 est bon aussi. Cherche maintenant le coup de ta variante' in t and 'Cg5' not in t,t[:140]);joue(g,'f3','g5');g.wait_for_timeout(1500);t=attend(g,'.');ok('la variante continue','n\'est pas' not in t,t[:90])
    joue(g,'h2','h4');t=attend(g,'est bon aussi|pas le coup');ok('un mauvais coup reste une erreur','n\'est pas le coup de cette variante' in t,t[:100]);ok('sans erreur',not g.er,g.er[:1]);g.close()

def bons(g,k):return g.evaluate("k=>{const p=X.ev('PUZZLES').find(p=>p.k==k)||X.ev('nsDe')(k),c=new X.Chess(p.start),o=[];p.mv.forEach((m,i)=>{const v=X.ev('mk')(c,m[0]);if(i%2==0)o.push([v.from,v.to])});return o}",k)
@point(106)
def p106():
    ok('la règle',(lambda g:(g.evaluate("[X.ev('xpPb')(20,true),X.ev('xpPb')(20,false),X.ev('xpPb')(20,true,true)]"),g.close()))(ouvre())[0]==[20,10,0])
    g=ouvre();g.wait_for_function("X.ev('ready')");L=g.evaluate("X.ev('PUZZLES').filter(p=>p.r&&p.c=='fourchettes'&&p.mv.length==3&&!p.alt&&X.ev('LV')(p)==0).slice(0,8).map(p=>[p.k,p.i])");g.close()
    for ecran in('p','nonstop'):
        R={}
        for cas,(k,i) in zip(('direct','erreur','indice','montré'),L):
            g=ouvre();g.wait_for_function("X.ev('ready')")
            if ecran=='p':va(g,f'p-{i}')
            else:g.evaluate("k=>{X.P.ns={d:X.ev('jJour')(),l:[],x:0,e:X.ev('EL')(),m:0,k}}",k);va(g,'nonstop',1500)
            x0=g.evaluate('X.P.xp')
            if cas=='erreur':
                faux(g,g.evaluate(PB,k));g.wait_for_timeout(700)
                b=g.locator('[data-rf="0"]') if ecran!='p' else g.locator('#ctl button',has_text='Réessayer');b.first.click();g.wait_for_timeout(300)
            if cas in('indice','montré'):g.locator('#ctl button',has_text='Indice').click();g.wait_for_timeout(200)
            if cas=='montré':g.locator('#ctl button').filter(has_text=re.compile('Indice|Montrer')).first.click();g.wait_for_timeout(200)
            for m in bons(g,k):joue(g,*m);g.wait_for_timeout(1300)
            R[cas]=g.evaluate('X.P.xp')-x0;ok('  '+ecran+' '+cas+' sans erreur',not g.er,g.er[:1]);g.close()
        ok(ecran+' : tout, moitié, moitié, zéro',R=={'direct':10,'erreur':5,'indice':5,'montré':0},R)
    f='rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2'
    for h,n in((0,15),(1,8),(2,0)):
        g=ouvre(err=[{'i':'abc1','f':f,'y':'Ke7','b':'Nc6','x':'Nxe5','o':'Contre Bob','c':'Menace non vue'}]);va(g,'e-abc1');x0=g.evaluate('X.P.xp')
        for _ in range(h):g.locator('#ctl button').first.click();g.wait_for_timeout(150)
        joue(g,'b8','c6');g.wait_for_timeout(500);ok(f'gaffe à rejouer, {h} indice(s) : {n} XP',g.evaluate('X.P.xp')-x0==n,g.evaluate('X.P.xp')-x0);g.close()

@point(107)
def p107():
    for w,h in((320,568),(390,844),(1366,768)):
        g=ouvre(w,h,lvl=1);bots=g.evaluate("X.ev('BOTS').map(b=>b.id)");M=[]
        for b in bots:
            for sf in(0,1):
                if sf and b=='odette':continue
                g.evaluate("([b,s])=>{X.P.game={b,me:'w',m:['e4','e5'],...(s?{sf:1,pd:{b:6e5,i:0,t:{w:6e5,b:6e5}}}:{})};X.save();location.hash='jouer'}",[b,sf]);g.wait_for_timeout(60);va(g,'partie',260)
                x=g.evaluate("()=>{const a=document.querySelector('.bar p'),t=document.querySelector('.bar h1');return[t.innerText,a.innerText,a.scrollWidth<=a.clientWidth+1&&t.scrollWidth<=t.clientWidth+1]}")
                if not x[2] or not re.search(r'[Vv]ers \d{3,4}',x[1]):M.append(x)
        ok(f'{w} x {h} : nom et Elo entiers pour les {len(bots)} bots',not M,M[:4])
        va(g,'jouer');t=g.evaluate("[...document.querySelectorAll('.bl')].map(l=>[...l.querySelectorAll('[data-bot]')].map(b=>+/(\\d{3,4})/.exec(b.querySelector('em').innerText)[1]))");ok('  liste triée par Elo',all(l==sorted(l) for l in t),t);k=g.locator('[data-bot=kavi]:not(.aje *)').inner_text();ok('  fiche de Kavi','Il te signale tes erreurs, avec le meilleur coup.' in k and 'chaque coup' not in k);ok('  identifiants et niveaux inchangés',g.evaluate("X.ev('BOTS').map(b=>b.id+b.l).join()")=='pepin0,roque1,dia2,zorg4,kavi3,muraille5,ivoire6,onyx7,volta8,quartz9,obsi10,odette11,stockfish12');ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(108)
def p108():
    for w,h in((390,844),(320,568)):
        for i,j,bon,mal,vu,pasvu in((19,2,('h2','d2'),('h2','h6'),"D'autres coups peuvent gagner. Ici, on s'entraîne à couper le roi : tour sur la colonne d.",'nulle'),(22,1,('a2','e2'),('a2','a6'),"D'autres coups peuvent gagner. Ici, on s'entraîne à couper le roi : tour sur la colonne e.",'nulle'),(26,2,('g1','h2'),('h3','e3'),'La tour doit rester en h3','sous un mat'),(20,4,('d8','e7'),('d7','d5'),'mais d3 l\'attaque encore','pion qui défend')):
            g=ouvre(w,h,ls={str(i-1):1});va(g,f'l-{i}',700)
            for _ in range(j):
                q=g.evaluate("([i,j])=>{const s=X.ev('LESS')[i].s[j],g=s.m?new X.Chess():new X.Chess(s.f);if(s.m)s.m.split(' ').forEach(m=>g.move(m));if(!s.q)return null;const m=g.move(s.q[0]);return[m.from,m.to]}",[i,_])
                if q:joue(g,*q);g.wait_for_timeout(1500)
                g.locator('#ctl .pri').click();g.wait_for_timeout(500)
            t0=g.locator('#panel').inner_text();joue(g,*mal);g.wait_for_timeout(400);t1=g.locator('#panel').inner_text().replace('\u00a0',' ').replace('\u202f',' ');joue(g,*bon);g.wait_for_timeout(900);t2=g.locator('#panel').inner_text()
            ok(f'{w} : leçon {i}, mauvais puis bon coup',vu in t1 and pasvu not in t0+t1 and g.locator('#ctl .pri').is_enabled(),t1[:150]);ok('  leçon déjà faite gardée',g.evaluate("i=>X.P.ls[i-1]",i)==1);ok('  rien ne déborde',g.evaluate('document.documentElement.scrollWidth<=innerWidth'));ok('  sans erreur',not g.er,g.er[:1]);g.close()
@point(109)
def p109():
    g=ouvre();xp=g.evaluate("X.ev('need')(9)-1");g.wait_for_function("X.ev('ready')");va(g,'critique');cri=g.evaluate("document.querySelector('[data-go^=\"critique-\"]').dataset.go");cal='calcul-'+g.evaluate("X.ev('PUZZLES').find(p=>p.r&&p.c=='fourchettes'&&p.mv.length==3&&!p.alt&&!p.mv.some(m=>/=/.test(m[0]))).k");men='menace-'+g.evaluate("X.ev('MEN')[0][0]");g.close()
    for h in(cri,cal,men):
        g=ouvre(xp=xp,cv=8,lvl=2);g.wait_for_function("X.ev('ready')");va(g,h,1500)
        if h==men:
            d=g.evaluate("()=>{const x=X.ev('MEN')[0];return[x[3][0].slice(2,4),x[5][0]]}");tape(g,d[0]);g.wait_for_timeout(600)
            joue(g,d[1][:2],d[1][2:4]);g.wait_for_timeout(800)
        elif h==cal:
            m=g.evaluate("h=>{const p=X.ev('PUZZLES').find(p=>p.k==h.slice(7)),c=new X.Chess(p.start);return p.mv.map(x=>{const v=X.ev('mk')(c,x[0]);return[v.from,v.to]})}",cal)
            for a in m:joue(g,*a);g.wait_for_timeout(500)
            g.locator('#ctl button',has_text='Valider').click();g.wait_for_timeout(1500)
        else:
            u=g.evaluate("id=>X.ev('crDe')(id)[3][0][1][0]",cri[9:]);joue(g,u[:2],u[2:4]);g.wait_for_timeout(400);g.locator('.crc [data-u]').first.click();g.wait_for_timeout(1000)
        up=g.evaluate("X.ev('lvOf')(X.P.xp)");g.wait_for_timeout(3500);t=g.locator('#panel').inner_text();ok(h.split('-')[0]+' : niveau passé, analyse lisible',up==9 and g.locator('.unl').count()==0 and len(t)>60,[up,re.sub(r'\s+',' ',t)[:110]]);g.evaluate("location.hash='problemes'");g.wait_for_timeout(4000);ok('  le coffret arrive ensuite',g.locator('.unl').count()==1);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(110)
def p110():
    g=ouvre();g.wait_for_function("X.ev('ready')");va(g,'nonstop',1500);x0=g.evaluate('X.P.xp');G=[]
    for i in range(12):
        if len(G)>5:break
        k=g.evaluate('X.P.ns.k');p=g.evaluate("k=>{const p=X.ev('nsDe')(k);return !p||p.co||p.ouv||p.err||p.soft?null:1}",k)
        if not p:g.locator('#ctl button',has_text='Passer').click();g.wait_for_timeout(700);continue
        a=g.evaluate('X.P.xp');rate=len(G) in(1,3)
        if rate:faux(g,g.evaluate(PB,k));g.wait_for_timeout(700);g.locator('[data-rf="0"]').first.click();g.wait_for_timeout(300)
        for m in bons(g,k):
            joue(g,*m);g.wait_for_timeout(300)
            z=g.locator('.pro button');z.count() and z.first.click();g.wait_for_timeout(1000)
        base=g.evaluate("k=>{const p=X.ev('PUZZLES').find(p=>p.k==k);return 10+10*X.ev('LV')(p)+(p.c=='marathon'?20:0)}",k);G.append((rate,g.evaluate('X.P.xp')-a,base));b=g.locator('#ctl button',has_text='Suivant');b.count() and b.click();g.wait_for_timeout(700)
    ok('Non-stop : six problèmes, deux ratés',len(G)==6 and all(x==(b//2 if r else b) for r,x,b in G),G);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();va(g,'importer');g.locator('#dm').click()
    try:g.wait_for_function("X.P.imp&&X.P.imp.demo&&document.querySelector('.cxl')",timeout=120000)
    except Exception:pass
    g.wait_for_timeout(1500);t=g.locator('#list').inner_text();ok('compte de démo : analysé','Compte de démonstration' in t and 'Ce qui coûte le plus' in t);g.wait_for_timeout(15000);t=g.locator('#list').inner_text();ok('  sorties de ligne jugées',g.evaluate("X.P.imp.g.filter(g=>g.L.mine&&g.L.k>1&&g.L.x&&g.L.y).every(g=>g.L.bon!==undefined)"),re.findall(r'[^\n]*(?:est bon aussi|Tu en sors)[^\n]*',t)[:4]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(201)
def p201():
    def juge(g,a,b):
        joue(g,a,b);return attend(g,'Réponds|échec et mat|ne répond pas|coup de ta leçon',20000)
    for w,h in((320,568),(390,844),(1366,768)):
        g=ouvre(w,h,o={});va(g,'o-italienne-0',900)
        for a,b in(('e2','e4'),('g1','f3')):
            if g.locator('.pln').count():break
            joue(g,a,b);g.wait_for_timeout(1700)
        x0=g.evaluate('X.P.xp');m0=g.locator('#moves').inner_text();ok(f'{w} : le bouton est là',g.locator('#aco').is_visible());g.screenshot(path=os.environ.get('CAP','/tmp')+f'/ac0_{w}.png');g.locator('#aco').click();g.wait_for_timeout(300)
        ok('  à lui de jouer, on voit son coup de la leçon','Joue un coup pour lui' in g.locator('#panel').inner_text());t=juge(g,'b8','c6');ok('  le coup de la leçon est reconnu','coup de ta leçon' in t,t[:80])
        t=juge(g,'f7','f6');ok('  2...f6 : mauvais coup, réponse déjà écrite','mauvais coup' in t and 'Réponds Cxe5' in t,t[:260]);g.screenshot(path=os.environ.get('CAP','/tmp')+f'/ac1_{w}.png')
        ok('  rien ne déborde',g.evaluate('document.documentElement.scrollWidth<=innerWidth') and g.evaluate("Math.min(...[...document.querySelectorAll('#ctl button,#acv')].map(b=>b.offsetHeight))")>=44)
        g.locator('#acv').scroll_into_view_if_needed();g.locator('#acv').click();g.wait_for_timeout(500);S=[]
        for _ in range(6):
            g.wait_for_timeout(900);S.append(re.sub(r'\s+',' ',g.locator('.pqs').inner_text()));b=g.locator('#ctl button',has_text='Suivant')
            if not b.count() or b.is_disabled():break
            b.click()
        ok('  la suite, puis la phrase à retenir',len(S)==4 and S[0].startswith('Ton coup Cxe5') and S[-1].startswith('À retenir'),S);g.locator('#ctl .pri').click();g.wait_for_timeout(300)
        joue(g,'f3','e5');g.wait_for_timeout(400);ok('  on peut continuer',"Continue : que pourrait-il" in g.locator('#panel').inner_text());t=juge(g,'f6','e5');ok('  coup suivant jugé','Réponds Dh5' in t,t[:200])
        g.locator('#ctl button',has_text='Autre coup').click();g.wait_for_timeout(200);g.locator('#ctl button',has_text='Retour').click();g.wait_for_timeout(500);ok('  retour à la leçon, au même endroit, sans rien compter',g.locator('#moves').inner_text()==m0 and g.evaluate('X.P.xp')==x0 and g.locator('#aco').count()==1);joue(g,'f1','c4');g.wait_for_timeout(1600);ok('  la leçon continue','Fc4' in g.locator('#moves').inner_text());ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(o={});va(g,'o-caro-kann-1',900);joue(g,'c7','c6');g.wait_for_timeout(1700);g.locator('#aco').click();g.wait_for_timeout(300);t=juge(g,'d2','d3');ok('noirs : un coup calme est accepté',re.search('bon coup|jouable',t) and 'Réponds d5' in t,t[:200])
    g.locator('#ctl button',has_text='Autre coup').click();g.wait_for_timeout(200);t=juge(g,'d1','g4');ok('noirs : dame sortie trop tôt','Réponds d5' in t,t[:200]);g.close()
    g=ouvre(o={});g.evaluate("X.A.next='test'");va(g,'o-italienne-0',900);joue(g,'e2','e4');g.wait_for_timeout(1700);ok('de mémoire : pas de bouton',g.locator('#aco').count()==0);g.close()

@point(301)
def p301():
    """Les premiers pas, comme quelqu'un qui n'a jamais joue : chaque lecon, chaque ecran, puis la suite."""
    CAP=os.environ.get('CAP')
    MES="()=>{const p=document.querySelector('#panel'),c=[...document.querySelectorAll('#ctl button,#panel button')];return [document.documentElement.scrollWidth>innerWidth+1,p.scrollHeight-p.clientHeight,Math.min(...c.map(b=>b.getBoundingClientRect().height)),document.querySelector('#ctl').getBoundingClientRect().bottom>innerHeight+1]}"
    for w,ht in((390,844),(320,568),(1366,768)):
        g=ouvre(w,ht,o={},xp=0,pp={'z':1});K=g.evaluate("X.ev('PAS.map(p=>[p.k,p.e.length])')");va(g,'pas-plateau');lar=[];defil=[];petit=[];bas=[];vus=[];aides=[]
        for k,n in K:
            if g.evaluate('location.hash')!='#pas-'+k:
                if k=='pat':g.wait_for_timeout(300)
                ok(f'{w} : on arrive à {k}',False,g.evaluate('location.hash'));va(g,'pas-'+k)
            for j in range(n):
                e=g.evaluate("([k,j])=>X.ev('PAS').find(p=>p.k==k).e[j]",[k,j]);g.wait_for_timeout(120)
                if j==n-1 or CAP:g.wait_for_timeout(250)
                if CAP and w==390:g.wait_for_timeout(300);g.screenshot(path=f'{CAP}/{k}-{j+1:02d}.png')
                m=g.evaluate(MES);lar+=[k]*m[0];bas+=[k]*m[3]
                if m[2]<43.5:petit.append((k,j,m[2]))
                if m[1]>4:defil.append((k,j+1,m[1]))
                if e['t']=='touche':
                    tape(g,'h5');vus.append('Là' in g.locator('#panel').inner_text());tape(g,e['c'][0])
                elif e['t']=='quiz':g.locator('.ppq button').nth(e['i']).click()
                elif e['t']=='joue':
                    if e.get('p'):g.wait_for_timeout(800)
                    a=g.locator('#ctl button',has_text='Aide-moi');aides.append((k,j+1,g.evaluate('(X.B.arr||[]).length'),a.is_disabled()))
                    if a.is_enabled():a.click()
                    s=g.evaluate("()=>{const e=X.B.arr[0];return [e[0],e[1]]}");joue(g,*s)
                    if g.locator('.pro').count():g.locator('.pro button').first.click()
                g.wait_for_timeout(120)
                b=g.locator('#ctl .pri')
                if not b.count():ok(f'{w} : {k} {j+1} réussie',False,g.locator('#panel').inner_text()[:90]);g.evaluate("location.hash='pas'");break
                b.click()
            g.wait_for_timeout(250)
            if k=='mats':ok(f'{w} : après le mat, jouer ou continuer',g.locator('#ctl button').all_inner_texts()==['Refaire','Jouer','Continuer'] and g.evaluate("X.ev('ppFini')()"),g.locator('#ctl button').all_inner_texts())
            g.locator('#ctl .pri').click();g.wait_for_timeout(450)
        ok(f'{w} : tout le cours, {sum(n for _,n in K)} écrans',g.evaluate("X.ev('ppTout')()"),g.evaluate('X.P.pp'));ok('  la suite : première partie',g.evaluate('location.hash').startswith('#premiere'),g.evaluate('location.hash'))
        ok('  rien ne dépasse',not lar and not bas,(lar,bas));ok('  boutons assez grands',not petit,petit[:4]);ok('  un mot quand on se trompe',all(vus),vus);print('     à faire défiler :',defil);ok('  la main tenue au début, lâchée ensuite',all(x[3] for x in aides if x[0]=='plateau') and not any(x[2] for x in aides if x[0] in('mats','pat','reg','cases','lire','signes')),[x for x in aides if x[2]]);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # une erreur ne bloque pas, l'aide montre le coup
    g=ouvre(o={},pp={'z':1});va(g,'pas-pion');g.locator('#ctl .pri').click();g.wait_for_timeout(200);joue(g,'e3','f4');t=g.locator('#panel').inner_text();ok('coup interdit : on dit pourquoi','prend en diagonale' in t,t[:90]);g.close()
    # celui qui avait deja fini n'est pas renvoye au debut
    V={x:1 for x in('pion','tour','fou','dame','cavalier','roi')}
    g=ouvre(pp={**V,'mats':3,'mx':1,'v':1});ok('ancien parcours fini : rien ne change',g.evaluate("X.ev('ppFini')()") and g.evaluate("!X.ev('ppReste')()"));va(g,'pas');ok('  les nouvelles leçons sont là',g.locator('.ppl button').count()==len(K));g.close()
    g=ouvre(o={},pp={'saute':True,'tour':1,'fou':1,'dame':1,'roi':1,'pion':1,'v':1});ok('petit test déjà passé : seulement ce qui manque',g.evaluate("X.ev('ppNx')()")=='cavalier');g.close()
    # premiere visite
    g=ouvre(o={},xp=0,lvl=None,ob=0);g.evaluate("()=>{localStorage.clear();localStorage.anim='0'}");g.goto(U);g.reload();g.wait_for_selector('#ob',timeout=15000);g.wait_for_timeout(500);b=g.locator('#ob [data-n]');ok('« Je n\'ai jamais joué » en premier',b.count()==5 and 'jamais' in b.first.inner_text())
    b.first.click();g.wait_for_timeout(400);t=g.locator('#ob').inner_text();ok('pas de question sur Chess.com','Chess.com' not in t and 'premier coup' in t,t[:60]);x=g.locator('.obb').bounding_box();q=x['width']/8
    g.mouse.click(x['x']+4.5*q,x['y']+6.5*q);g.mouse.click(x['x']+4.5*q,x['y']+4.5*q);g.wait_for_timeout(300);ok('puis la première leçon',g.locator('#obn').inner_text()=='Ma première leçon');g.locator('#obn').click();g.wait_for_timeout(700);ok('  bien ouverte',g.evaluate('location.hash')=='#pas-plateau');ok('sans erreur',not g.er,g.er[:2]);g.close()

@point(302)
def p302():
    """Qui parle dans les bulles, les premiers coups montres, et la lecon proposee apres une erreur."""
    CAP=os.environ.get('CAP')
    g=ouvre(o={},pp={'z':1,'v':1});va(g,'premiere-jeu',1500);t=attend(g,'Kavi');b=g.locator('#panel .bul').all_inner_texts()
    ok('le nom au-dessus de chaque bulle',len(b)==2 and b[0].startswith('Pépin :\n') and b[1].startswith('Kavi :\n'),b);ok('une queue',g.evaluate("()=>getComputedStyle(document.querySelector('#panel .bul'),'::before').width")=='10px')
    if CAP:g.screenshot(path=CAP+'/x-pepin.png')
    a=g.evaluate('X.B.arr.map(x=>x.slice(0,2))');ok('premier coup montré',a==[['e2','e4']],a);n=0
    for _ in range(5):
        a=g.evaluate("()=>{const r=X.ev('prGuide')(X.B.g,X.P.pg.g.m.length);return r&&[r.a,r.b,r.f]}")
        if not a:break
        joue(g,a[0],a[1]);n+=1;g.wait_for_function("()=>X.B.on||/Mat|Pat|Perdu/.test(document.querySelector('#panel').innerText)",timeout=30000);g.wait_for_timeout(300)
    ok('coups suivis, puis plus rien',n>=2,n);ok('sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre(pp={'z':1});f=lambda m,me='w',q=False:g.evaluate("([m,me,q])=>{const e=X.ev('cpErr')(m.split(' '),me,null,q);return e&&[e.k,e.n,e.d]}",[m,me,q])
    for m,me,k in(('e4 e5 Qh5 Nf6 a3 Nxh5','w','cavalier'),('e4 d5 Bc4 dxc4','w','pion'),('e4 e5 Nf3 Nc6 Nxe5 Nxe5','w','valeur'),('e4 b6 a4 Bb7 a5 Bxe4 Nc3 Bxc2 Ra4 Bxd1','w','danger'),('f3 e5 g4 Qh4#','w','mats'),('e4 e5 Bc4 Nc6 Qh5 Nf6 Qxf7#','b','mats'),('e4 e5 Nf3 Nc6 Bb5 a6 Bxc6 dxc6','w',None),('e4 e5 Bc4 Nc6 Qh5 g6 Qxe5+ Nxe5','w','valeur')):
        x=f(m,me);ok(f'{m[-24:]} : {k}',(x and x[0])==k,x)
    g.close()
    g=ouvre(pp={'z':1});partie(g,'pepin',['e4','e5','Qh5','Nf6','a3','Nxh5']);b=g.locator('#panel .bul').first.inner_text();ok('partie normale : le nom aussi',b.replace('\u00a0',' ').startswith('Pépin :'),b)
    for _ in range(2):g.locator('#ctl button',has_text=re.compile('Abandonner|Sûr')).click();g.wait_for_timeout(300)
    g.wait_for_timeout(1500);plein(g,'#sgf');x=g.locator('#sgf');t=x.inner_text() if x.count() else '';ok('leçon proposée','cavalier' in t.lower() and 'ta dame' in t,t);ok('  avec la position',g.locator('#sgf .sgm svg').count()==1)
    if CAP:x.scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path=CAP+'/x-fin.png')
    x.click();g.wait_for_timeout(2500);t=g.locator('#panel').inner_text();ok('elle commence par ta partie',g.evaluate('location.hash')=='#pas-cavalier' and 'Dans ta partie' in t and g.evaluate("X.B.g.get('h5').type")=='n',t[:90])
    if CAP:g.screenshot(path=CAP+'/x-lecon.png')
    ok('sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre(lvl=2);partie(g,'pepin',['e4','e5','Qh5','Nf6','a3','Nxh5'])
    for _ in range(2):g.locator('#ctl button',has_text=re.compile('Abandonner|Sûr')).click();g.wait_for_timeout(300)
    g.wait_for_timeout(1000);ok('joueur de club : pas de leçon de débutant',g.locator('.sgc').count()==0);g.close()

@point(303)
def p303():
    """Installer l'appli : le menu de gauche des le debut, une fenetre, proposee une seule fois. Sur le vrai site construit."""
    CAP=os.environ.get('CAP')
    UA={'android':'Mozilla/5.0 (Linux; Android 14; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36','iphone':'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1','pc':None}
    INV="()=>{const e=new Event('beforeinstallprompt');e.prompt=()=>{window.DEM=1};e.userChoice=Promise.resolve({outcome:'accepted'});dispatchEvent(e)}"
    def site(q,neuf=0,w=390,ht=844,d=None,**ls):
        c=BR.new_context(viewport={'width':w,'height':ht},has_touch=True,service_workers='block',**({'user_agent':UA[q]} if UA[q] else {}));g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)))
        g.goto(U+'manifest.webmanifest');g.evaluate("([d,ls])=>{localStorage.anim='0';if(d)localStorage.atelier=JSON.stringify(d);for(const k in ls)localStorage[k]=ls[k]}",[None if neuf else {**BASE,**(d or {})},ls]);g.goto(U);g.wait_for_timeout(1500);return g
    menu=lambda g:(g.locator('#hb button').first.click(),g.wait_for_timeout(500))
    for w,ht in((390,844),(320,568)):
        g=site('android',w=w,ht=ht);g.wait_for_selector('#ins',timeout=9000);b=g.locator('#ins button').all_inner_texts();ok(f'{w} : proposé sur l\'accueil',b==['Installer','Plus tard'],b)
        r=g.evaluate("()=>{const r=document.querySelector('#ins').getBoundingClientRect();return [r.left>=0,r.right<=innerWidth,r.top>=0,r.bottom<=innerHeight,...[...document.querySelectorAll('#ins button')].map(b=>b.offsetHeight>=44)]}");ok('  tient dans l\'écran',all(r),r)
        if CAP:g.screenshot(path=f'{CAP}/i-pop{w}.png')
        g.locator('#ins .nn').click();ok('  plus tard : fermé',g.locator('#ins').count()==0);g.reload();g.wait_for_timeout(5000);ok('  jamais proposé deux fois',g.locator('#ins').count()==0)
        menu(g);ok('  dans le menu',g.locator('#dwi').inner_text()=="Installer l'appli")
        if CAP:g.screenshot(path=f'{CAP}/i-menu{w}.png')
        g.locator('#dwi').click();g.wait_for_timeout(500);ok('  le menu ouvre la fenêtre',g.locator('#ins').count()==1 and not g.evaluate("document.body.classList.contains('dw')"))
        g.evaluate(INV);g.locator('#ins .go').click();g.wait_for_timeout(400);ok('  Installer : la vraie demande du téléphone',g.evaluate('window.DEM')==1 and g.locator('#aide').count()==0)
        g.evaluate("dispatchEvent(new Event('appinstalled'))");menu(g);ok('  installée : l\'option disparaît',g.locator('#dwi').count()==0);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    g=site('android',neuf=1);g.wait_for_timeout(5000);ok('toute première visite : rien par-dessus l\'accueil de bienvenue',g.locator('#ins').count()==0 and g.locator('#ob').count()==1)
    g.locator('#ob .obs').click();g.wait_for_selector('#ins',timeout=9000);ok('  proposé juste après',True);g.keyboard.press('Escape');g.wait_for_timeout(200);ok('  Échap ferme',g.locator('#ins').count()==0);g.close()
    g=site('iphone');g.wait_for_selector('#ins',timeout=9000);g.locator('#ins .go').click();g.wait_for_timeout(300);ok('iPhone : les étapes','Partager' in g.locator('#aide').inner_text());g.close()
    g=site('android',installer='non');g.wait_for_timeout(4500);ok('déjà refusé : on ne redemande pas',g.locator('#ins').count()==0);menu(g);ok('  mais l\'option reste au menu',g.locator('#dwi').count()==1);g.close()
    g=site('pc',w=1366,ht=768);g.wait_for_timeout(4500);ok('ordinateur : rien ne s\'ouvre seul',g.locator('#ins').count()==0);menu(g);g.locator('#dwi').click();g.wait_for_timeout(400);ok('  le menu donne le code à scanner',g.locator('#ins svg').count()==1);g.close()

@point(304)
def p304():
    """Les lecons : chaque etape de chaque lecon a l'ecran, avec la suite qui se joue apres la bonne reponse."""
    CAP=os.environ.get('CAP')
    for w,ht in((390,844),(320,568)):
        g=ouvre(w,ht,lvl=1);N=g.evaluate("X.ev('LESS').map(l=>l.s.length)");ko=[];su=0
        for i,n in enumerate(N):
            va(g,'l-'+str(i),350)
            for j in range(n):
                s=g.evaluate("([i,j])=>X.ev('LESS')[i].s[j]",[i,j]);t=g.locator('#panel').inner_text()
                if s.get('q'):
                    m=g.evaluate("([f,q])=>{const g=new X.Chess(X.B.g.fen()),v=g.move(q);return [v.from,v.to]}",[0,s['q'][0]]);joue(g,*m);S=s.get('su');S=S if isinstance(S,list) else (S or {}).get(s['q'][0])
                    if S and w==390:
                        su+=1;g.wait_for_timeout(1000*len(S)+500);z=g.evaluate("([i,j,q,S])=>{const s=X.ev('LESS')[i].s[j],g=s.m?new X.Chess():new X.Chess(s.f);for(const m of (s.m||'').split(' ').filter(Boolean))g.move(m);g.move(q);for(const m of S)g.move(m);return g.fen().split(' ')[0]==X.B.g.fen().split(' ')[0]}",[i,j,s['q'][0],S])
                        if not z:ko.append((i,j,'suite'))
                        if g.locator('#ctl button',has_text='Revoir').count()!=1:ko.append((i,j,'revoir'))
                        if CAP and (i,j)==(18,3):g.screenshot(path=CAP+'/x-suite.png')
                b=g.locator('#ctl .pri')
                if b.count()!=1:ko.append((i,j,'bouton',g.locator('#panel').inner_text()[:60]));break
                if g.evaluate("document.documentElement.scrollWidth>innerWidth+1"):ko.append((i,j,'large'))
                if j<n-1:b.click();g.wait_for_timeout(120)
        ok(f'{w} : {len(N)} leçons, {sum(N)} étapes, {su} suites jouées',not ko,ko[:6]);ok('  sans erreur',not g.er,g.er[:2]);g.close()

@point(305)
def p305():
    """Reprendre une lecon a l'etape quittee, et le fond de l'accueil au choix (cases par defaut)."""
    CAP=os.environ.get('CAP')
    for w,ht in((390,844),(320,568)):
        g=ouvre(w,ht,o={},pp={'z':1});va(g,'pas-tour',900);g.locator('#ctl .pri').click();g.wait_for_timeout(200);joue(g,'c4','c8');g.wait_for_timeout(200);g.locator('#ctl .pri').click();g.wait_for_timeout(200)
        ok(f'{w} : étape gardée',g.evaluate("X.P.rpl['pas-tour']")==2,g.evaluate('X.P.rpl'));va(g,'pas');t=g.locator('[data-go="pas-tour"]').inner_text();ok('  la liste le dit',"Reprendre à l'étape 3" in t,t)
        va(g,'mats');t=g.locator('#list .rcg').inner_text();ok('  et la page Leçons',"étape 3" in t and 'tour' in t,t)
        if CAP:g.screenshot(path=f'{CAP}/r-lec{w}.png')
        g.evaluate("location.hash='pas-tour'");g.reload();g.wait_for_selector('#rpd',timeout=15000);g.wait_for_timeout(500);t=g.locator('#panel').inner_text();ok('  repris au bon endroit, même après avoir fermé','saute par-dessus personne' in t and "étape 3" in t,t[:120])
        ok('  bouton assez grand',g.locator('#rpd').bounding_box()['height']>=43.5 and not g.evaluate('document.documentElement.scrollWidth>innerWidth+1'))
        if CAP:g.screenshot(path=f'{CAP}/r-pas{w}.png')
        g.locator('#rpd').click();g.wait_for_timeout(300);ok('  depuis le début','La tour va tout droit' in g.locator('#panel').inner_text() and not (g.evaluate('X.P.rpl')or{}).get('pas-tour'));ok('  sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre(lvl=1);va(g,'l-3',900);g.locator('#ctl .pri').click();g.wait_for_timeout(300);va(g,'mats');va(g,'l-3',900);t=g.locator('.bar,#play').first.inner_text();ok('leçon : reprise à l\'étape 2','étape 2 sur 3' in t and g.locator('#rpd').count()==1,t[:90])
    g.locator('#ctl .pri').click();g.wait_for_timeout(200);joue(g,'c8','a6');g.wait_for_timeout(400);ok('  finie : plus rien à reprendre','l-3' not in (g.evaluate('X.P.rpl')or{}) and g.evaluate('X.P.ls[3]')==1);va(g,'mats');va(g,'l-3',900);ok('  et elle repart du début',g.locator('#rpd').count()==0 and g.locator('#ctl button').first.is_disabled());g.close()
    g=ouvre(rpl={'l-3':99,'pas-tour':39});va(g,'l-3',800);ok('étape qui n\'existe plus : début',g.locator('#rpd').count()==0);va(g,'mats');ok('  page Leçons normale','étape' not in g.locator('#list .rcg').inner_text());ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # le fond
    F="()=>{const s=getComputedStyle(document.querySelector('header.top.home'),'::before');return [s.maskImage.slice(0,3),document.documentElement.classList.contains('ptz')]}"
    g=ouvre();va(g,'ouvertures');ok('échiquier par défaut',g.evaluate(F)==['non',False],g.evaluate(F));va(g,'personnalisation');b=g.locator('.fac [data-pts]');ok('deux choix, échiquier choisi',b.count()==2 and b.first.get_attribute('aria-pressed')=='true')
    b.nth(1).click();g.wait_for_timeout(300);M="s=>getComputedStyle(document.querySelector(s),'::before').maskImage.slice(0,3)"
    for p in('problemes','jouer','mats','profil','personnalisation'):va(g,p,500);ok('points sur '+p,g.evaluate(M,'#list header.top')=='url')
    va(g,'l-3',500);ok('points en leçon',g.evaluate(M,'#play .bar')=='url');va(g,'mats',400);g.locator('#hb button').first.click();g.wait_for_timeout(500);ok('points dans le menu',g.evaluate(M,'body')=='url');g.keyboard.press('Escape');g.wait_for_timeout(400);va(g,'personnalisation')
    b.nth(1).scroll_into_view_if_needed();g.wait_for_timeout(200)
    if CAP:g.screenshot(path=CAP+'/r-fond.png')
    va(g,'ouvertures');ok('points à l\'accueil',g.evaluate(F)==['url',True],g.evaluate(F));g.reload();g.wait_for_selector('.top.home',timeout=15000);g.wait_for_timeout(500);ok('  gardé après avoir fermé',g.evaluate(F)==['url',True]);va(g,'personnalisation');g.locator('[data-pts="0"]').click();va(g,'ouvertures');ok('  et on revient à l\'échiquier',g.evaluate(F)==['non',False]);ok('  sans erreur',not g.er,g.er[:2]);g.close()

@point(306)
def p306():
    """Balayer entre onglets : l'apercu de la page voisine ne reste jamais par-dessus le menu."""
    t=lambda g,k,*L:g.evaluate("([t,L])=>{const e=new Event(t,{bubbles:true});e.touches=L.map(([x,y])=>({clientX:x,clientY:y}));document.querySelector('#list header').dispatchEvent(e)}",[k,[list(x) for x in L]])
    n=lambda g:g.locator('.nxt').count()
    for nom,suite in(('deuxième doigt',lambda g:(t(g,'touchstart',(160,300),(250,400)),t(g,'touchend'),t(g,'touchend'))),('geste perdu',lambda g:None)):
        g=ouvre();va(g,'mats',600);t(g,'touchstart',(100,300));t(g,'touchmove',(130,300));t(g,'touchmove',(160,302));ok(nom+' : aperçu visible pendant le geste',n(g)==1);suite(g);g.wait_for_timeout(500)
        g.evaluate("document.querySelector('#hb button').click()");g.wait_for_timeout(600);ok('  menu ouvert, sans rien par-dessus',n(g)==0 and g.evaluate("document.body.classList.contains('dw')"));g.keyboard.press('Escape');g.wait_for_timeout(500);t(g,'touchstart',(100,300));t(g,'touchend');g.wait_for_timeout(500)
        ok('  la page est bien en place',g.evaluate("()=>{const l=document.querySelector('#list');return !l.style.transform&&!document.body.classList.contains('hz')}"));ok('  sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre();va(g,'mats',600);t(g,'touchstart',(300,300));t(g,'touchmove',(250,300));t(g,'touchmove',(120,300));t(g,'touchend');g.wait_for_timeout(700);ok('un vrai balayage change toujours d\'onglet',g.evaluate('location.hash')=='#profil' and n(g)==0,g.evaluate('location.hash'));g.close()
    g=ouvre();va(g,'ouvertures',600);t(g,'touchstart',(60,300));t(g,'touchmove',(110,300));t(g,'touchmove',(240,300));t(g,'touchend');g.wait_for_timeout(700);ok('balayer depuis l\'accueil ouvre toujours le menu',g.evaluate("document.body.classList.contains('dw')") and n(g)==0);g.close()

@point(401)
def p401():
    def fin(i,f,a,b,n=15):
        g=ouvre();g.evaluate("([i,f,n])=>{const J=X.ev('LESS[FIN0+'+i+'].jeu');J.f=f;J.n=n}",[i,f,n]);va(g,f'finale-{i}',900);joue(g,a,b);t=attend(g,'Réussi|Pas cette fois',20000);er=g.er[:1];g.close();return t,er
    t,e=fin(14,'Q6R/5k2/8/r7/8/5K2/8/8 b - - 0 1','a5','a8');ok('Vancura : la dame prise, mais la tour perdue ensuite',"Pas cette fois" in t and not e,t[:90])
    t,e=fin(14,'Q7/5k2/8/r7/8/5K2/8/8 b - - 0 1','a5','a8');ok('Vancura : la dame prise pour rien','Réussi' in t and not e,t[:90])
    t,e=fin(15,'8/8/8/8/8/4K3/2k5/1q6 w - - 0 1','e3','f3',1);ok('fous : une dame noire sur l\'échiquier','Pas cette fois' in t and not e,t[:90])
    t,e=fin(13,'8/5pk1/6p1/7p/5K1P/p5P1/r4P2/8 w - - 0 1','f4','f3',1);ok('quinze coups, mais une tour de moins','Pas cette fois' in t and not e,t[:90])

@point(402)
def p402():
    HI='e4 e5 Qh5 Nc6 Qxe5+ Nxe5 a3 Nf6 Nc3 d6'.split(' ')
    for w,h in((390,844),(320,568)):
        g=ouvre(w,h,lvl=0,o={},el=750,qm=0);partie(g,'dia',HI)
        for x in('Abandonner','Sûr'):g.locator('#ctl button',has_text=x).click();g.wait_for_timeout(500)
        g.wait_for_timeout(3000);plein(g);R=g.evaluate("[...document.querySelectorAll('#panel>:not(.bff),.bff>:not(#bil),#bil>*')].sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top).map(e=>[e.className,e.scrollHeight-e.clientHeight,e.getBoundingClientRect().top,e.getBoundingClientRect().bottom])")
        ok(f'fin de partie {w} : aucune carte coupée',len(R)>3 and all(r[1]<3 for r in R),R);ok('  rien ne se recouvre',all(a[3]<=b[2]+1 for a,b in zip(R,R[1:])));g.close()
    g=ouvre(lvl=0,o={},el=750,rv={'b':'dia','c':'b','r':'l'});R=lambda:g.locator('#rvb').count();ok('débutant : la revanche en haut',R()==1)
    g.evaluate("X.ev('serNote')('nonstop_probleme')");g.reload();g.wait_for_timeout(1500);ok('  toujours là après un problème',R()==1);g.close()
    g=ouvre(lvl=1,el=1100,rv={'b':'dia','c':'b','r':'l'});g.evaluate("X.ev('serNote')('nonstop_probleme')");g.reload();g.wait_for_timeout(1500);ok('  joueur régulier : le plan du jour reprend la place',g.locator('#rvb').count()==0);g.close()

@point(403)
def p403():
    g=ouvre();G=lambda f,n=2:g.evaluate("([f,n])=>{const x=X.ev('prGuide')(new X.Chess(f),n);return x&&[x.a+x.b,x.t]}",[f,n])
    r=G('1n1qkbnr/ppppp1pp/8/5p2/4P3/8/PPPP1PPP/RNBQKBNR w KQk - 0 2');ok('aide : un pion donné se prend',r and r[0]=='e4f5',r)
    r=G('1n1qkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQk - 0 2');ok('aide : sinon, un cavalier sort',r and r[0]=='g1f3',r)
    D=lambda m:g.evaluate("m=>{const x=X.ev('cpErr')(m.split(' '),'w');return x&&x.d}",m)
    r=D('e4 d5 exd5 e6 Qf3 e5 a3 e4 h3 exf3 Nxf3');ok('dame perdue contre un pion : dit',r and 'contre un pion seulement' in r,r)
    r=D('e4 e5 Qg4 d6 a3 Bxg4 a4');ok('dame perdue pour rien : dit',r and 'rien eu en échange' in r,r);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(404)
def p404():
    CO={'access-control-allow-origin':'*'}
    for existe,txt in((True,'Lichess ne répond pas'),(False,'Aucun compte avec ce pseudo')):
        g=ouvre();g.route(re.compile('lichess.org/api/games'),lambda r:r.fulfill(status=404,headers=CO,body='{}'));g.route(re.compile('lichess.org/api/user'),lambda r:r.fulfill(status=200 if existe else 404,headers=CO,body='{}'))
        va(g,'importer');g.locator('#si').select_option('l');g.locator('#un').fill('essai');g.locator('#fi button').click();g.wait_for_timeout(1500);t=g.locator('#ip').inner_text();ok('Lichess 404, compte '+('réel' if existe else 'inconnu'),txt in t,t);g.close()

@point(405)
def p405():
    g=ouvre();e=lambda f,a,b:g.evaluate("([f,a,b])=>X.ev('expl')(f,{from:a,to:b},false)",[f,a,b])
    t=e('r1bq1rk1/pp4bp/6p1/5p2/n3p3/1PB3P1/P2Q1PBP/R3NR1K b - - 0 18','a4','c3');ok('prise gardée par un fou : pas « valeur égale »','sans perdre plus' in t,t)
    t=e('4k3/8/8/8/n7/2B5/3Q4/4K3 b - - 0 1','a4','c3');ok('vrai échange : « valeur égale »','valeur égale' in t,t);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(320)
def p320():
    """Un coup rate dans un probleme : toujours la reponse de Stockfish, jouee, expliquee, et le bouton Revoir."""
    CAP=os.environ.get('CAP');sq="()=>[...document.querySelectorAll('#board .pc,#board [data-sq]')].length"
    def film(g,nom,ms=3500):
        try:g.wait_for_selector('.pnv',timeout=20000)
        except Exception:pass
        g.wait_for_timeout(ms);t=re.sub(r'\s+',' ',g.locator('#panel').inner_text());ok(nom,('l répond' in t or 'Il commence par' in t or 'Tu mates' in t) and 'Je regarde' not in t and g.locator('.pnv').count()==1,t[:220]);return t
    # rien de vide, sur des problemes au hasard
    g=ouvre();g.wait_for_function("X.ev('ready')")
    R=g.evaluate("""async()=>{const pn=X.ev('pourquoiNon'),nul=X.ev('pbNul'),mk=X.ev('mk'),L=X.ev('PUZZLES').filter(p=>p.c!='pion'),O=[];for(let i=0;i<24;i++){const p=L[(i*389+17)%L.length],g=new X.Chess(p.start),s=mk(new X.Chess(p.start),p.mv[0][0]),M=g.moves({verbose:true}).filter(m=>m.san!=s.san&&!/#/.test(m.san)),T=M.filter(m=>/[+x]/.test(m.san)),m=(i%4?T[0]:0)||M[(i*7)%M.length];if(!m)continue;const r=await pn(g,m,p.mv[0][0],{nul:nul(p)});const h=new X.Chess(p.start);h.move(m);O.push({k:p.k,w:m.san,t:r.t,e:r.egal||0,mv:r.mv,ok:r.mv.every(x=>h.move(x))})}return O}""")
    ok('24 erreurs : toujours une explication',all(o['t'] or o['e'] for o in R),[o for o in R if not o['t'] and not o['e']][:2]);ok('  la suite est jouable',all(o['ok'] for o in R));ok('  un coup à montrer (sauf partie finie)',all(o['mv'] or o['e'] or 'nulle' in o['t'] for o in R));ok('  rien de cassé dans les phrases',not [o for o in R if re.search(r'undefined|null|NaN|  |\.\.',o['t'])],[o['t'] for o in R if re.search(r'undefined|null|NaN|\.\.',o['t'])][:2])
    pat=g.evaluate("""async()=>{const r=await X.ev('pourquoiNon')(new X.Chess('7k/8/6K1/8/8/8/8/5Q2 w - - 0 1'),'Qf7','Qf8#',{});return r.t}""");ok('le pat est expliqué','pat' in pat,pat)
    m=g.evaluate("""async()=>{const r=await X.ev('sfPv')('7k/8/8/8/8/8/R7/1R4K1 w - - 0 1',500);return Math.ceil((3e4-r.s)/2)}""");ok('le nombre de coups avant le mat est juste',m==3 or m==2,m);g.close()
    TENTE="""re=>{const t=new RegExp(re),mk=X.ev('mk');for(const p of X.ev('PUZZLES')){if(!t.test(p.th)||p.alt||p.soft)continue;const s=mk(new X.Chess(p.start),p.mv[0][0]),m=new X.Chess(p.start).moves({verbose:true}).find(m=>/\\+/.test(m.san)&&!m.promotion&&m.from+m.to!=s.from+s.to&&/[qr]/.test(m.piece));if(m)return{i:p.i,k:p.k,f:p.start,l:[m.from,m.to]}}}"""
    for w,ht in((360,736),(320,568)):
        g=ouvre(w,ht);g.wait_for_function("X.ev('ready')");p=g.evaluate(TENTE,'Découverte');va(g,f'p-{p["i"]}',900);joue(g,*p['l']);g.wait_for_timeout(60);ok(f'{w} : on dit tout de suite qu\'on regarde','Je regarde pourquoi' in g.locator('#panel').inner_text())
        t=film(g,'  échec tentant à la place de la découverte');ok('  il parle de l\'échec','échec' in t.lower() or 'que rien ne protégeait' in t,t[:120]);f1=g.evaluate("X.B.g.fen()")
        n=len(g.locator('#pnl b').all());ok('  la suite est écrite',n>=1);g.wait_for_timeout(n*1200);ok('  la position a bougé après mon coup',g.evaluate("X.B.g.fen()").split(' ')[0]!=p['f'].split(' ')[0]);b=g.locator('.pnv').bounding_box();ok('  Revoir assez grand',b['height']>=43.5);ok('  rien ne déborde',not g.evaluate('document.documentElement.scrollWidth>innerWidth+1'))
        if CAP:g.screenshot(path=f'{CAP}/pn{w}.png')
        g.locator('.pnv').click();g.wait_for_timeout(200);g.locator('#ctl .pri').click();g.wait_for_timeout(1500);ok('  Réessayer pendant la suite : retour au départ',g.evaluate("X.B.g.fen()").split(' ')[0]==p['f'].split(' ')[0] and g.locator('.pnr').count()==0)
        joue(g,*p['l']);g.wait_for_timeout(80);g.locator('#ctl .pri').click();g.wait_for_timeout(3000);ok('  Réessayer pendant l\'analyse : rien ne revient après',g.locator('.pnr').count()==0 and g.evaluate("X.B.g.fen()").split(' ')[0]==p['f'].split(' ')[0])
        joue(g,*p['l']);film(g,'  encore',200);g.locator('#ctl button',has_text='Voir la solution').click();t=attend(g,'La solution');ok('  Voir la solution marche toujours','La solution' in t);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # sans Stockfish, et sans animation
    g=ouvre();g.wait_for_function("X.ev('ready')");g.evaluate("X.A.rlk=1");p=g.evaluate(TENTE,'Fourchette');va(g,f'p-{p["i"]}',900);joue(g,*p['l']);film(g,'sans Stockfish : le petit moteur explique');ok('  sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre(sb=1);g.wait_for_function("X.ev('ready')");p=g.evaluate(TENTE,'Fourchette');va(g,f'p-{p["i"]}',900);joue(g,*p['l']);film(g,'animations réduites : pareil');ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # position celebre
    g=ouvre();g.wait_for_function("X.ev('ready')");p=g.evaluate("(()=>{const p=X.ev('PUZZLES').find(p=>p.soft);return{i:p.i,k:p.k,...("+PB+")(p.k)}})()");va(g,f'p-{p["i"]}',900);faux(g,p);g.wait_for_timeout(6000);t=g.locator('#panel').inner_text();ok('position célèbre : expliqué aussi','position célèbre' in t and ('l répond' in t or 'marche aussi' in t or 'Il commence' in t),t[:200]);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # au doigt : sans fin, serie de 10
    g=ouvre();g.wait_for_function("X.ev('ready')");k=g.evaluate("X.ev('PUZZLES').find(p=>p.r&&p.c=='fourchettes'&&p.mv.length==3&&!p.alt).k");g.evaluate("k=>{X.P.ns={d:X.ev('jJour')(),l:[],x:0,e:X.ev('EL')(),m:0,k}}",k);va(g,'nonstop',1500);faux(g,g.evaluate(PB,k));film(g,'sans fin');ok('  les deux boutons, une seule fois',g.locator('.rfb').count()==1 and g.locator('.pnr').count()==1)
    if CAP:g.screenshot(path=f'{CAP}/pn-ns.png')
    g.locator('[data-rf="0"]').click();g.wait_for_timeout(600);ok('  on peut rejouer','Cherche encore' in g.locator('#panel').inner_text() and g.locator('.pnr').count()==0);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # menaces adverses
    g=ouvre();g.wait_for_function("X.ev('ready')");x=g.evaluate("""()=>{for(const x of X.ev('MEN')){const g=new X.Chess(x[1]),r=g.moves({verbose:true}).filter(m=>!x[5].includes(m.from+m.to+(m.promotion||''))&&!/#/.test(m.san)).find(m=>{const c=new X.Chess(x[1]);c.move(m);return !X.ev('mnReste')(x,c)});if(r)return{id:x[0],l:[r.from,r.to]}}}""");va(g,'menace-'+x['id'],1600);g.locator('#ctl button',has_text='Montrer la menace').click();g.wait_for_timeout(400);joue(g,*x['l']);g.wait_for_timeout(7000);t=g.locator('#panel').inner_text();ok('menaces : expliqué et montré',('parée' in t) and (g.locator('.pnv').count()==1 or 'Menace' in t),t[:200]);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # sa propre gaffe
    f='rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2'
    for l,nom in((('g8','h6'),'autre mauvais coup'),(('e8','e7'),'la même gaffe')):
        g=ouvre(err=[{'i':'abc1','f':f,'y':'Ke7','b':'Nc6','x':'Nxe5','o':'Contre Bob','c':'Menace non vue'}]);va(g,'e-abc1');joue(g,*l);film(g,'ma gaffe, '+nom);g.locator('#ctl .pri').click();g.wait_for_timeout(300);joue(g,'b8','c6');g.wait_for_timeout(600);ok('  puis le bon coup passe','bon' in g.locator('#panel').inner_text());ok('  sans erreur',not g.er,g.er[:2]);g.close()

@point(321)
def p321():
    """Partout ailleurs aussi : lecons, premiers pas, ouvertures, bilan, pieces en danger, finales, mats. Et les mots expliques au toucher."""
    CAP=os.environ.get('CAP')
    def film(g,nom,re_="[Ii]l répond|empêcher le mat|C'est pat|mate aussi",ms=3000):
        try:g.wait_for_selector('.pnv',timeout=20000)
        except Exception:pass
        g.wait_for_timeout(ms);t=re.sub(r'\s+',' ',g.locator('#panel').inner_text());ok(nom,bool(re.search(re_,t)) and 'Je regarde' not in t and g.locator('.pnv').count()==1,t[:260]);ok('  sans erreur',not g.er,g.er[:2]);return t
    FAUX="""(f,bons)=>{const X_=X,g=new X.Chess(f),M=g.moves({verbose:true}).filter(m=>!bons.includes(m.san)&&!/#/.test(m.san)),V={p:1,n:3,b:3,r:5,q:9,k:0};let b=null;for(const m of M){const h=new X.Chess(f);h.move(m);const r=h.moves({verbose:true}).filter(x=>x.captured&&x.to==m.to).length;const v=(r?V[m.piece]:0)-(m.captured?V[m.captured]:0);if(!b||v>b[0])b=[v,m]}return[b[1].from,b[1].to,b[1].san]}"""
    # lecon : un coup qui perd une piece
    g=ouvre();g.wait_for_function("X.ev('ready')");q=g.evaluate("""()=>{const L=X.ev('LESS');for(let i=0;i<L.length;i++)for(let j=0;j<L[i].s.length;j++){const s=L[i].s[j];if(s.q&&s.f&&!L[i].jeu)return{i,j,f:s.f,q:s.q,no:s.no}}}""")
    va(g,f'l-{q["i"]}',700);g.evaluate("([i,j])=>X.ev('playL')(i,j)",[q['i'],q['j']]);g.wait_for_timeout(500);m=g.evaluate(FAUX,[q['f'],q['q']]) if 0 else g.evaluate("([f,b])=>("+FAUX+")(f,b)",[q['f'],q['q']]);joue(g,m[0],m[1]);t=film(g,'leçon : un vrai mauvais coup');ok('  la phrase de la leçon reste',q['no'][:20] in t);g.locator('#ctl .pri').click();g.wait_for_timeout(400);ok('  Réessayer',g.locator('.pnr').count()==0);mm=g.evaluate("([f,s])=>{const m=new X.Chess(f).move(s);return[m.from,m.to]}",[q['f'],q['q'][0]]);joue(g,*mm);g.wait_for_timeout(700);ok('  puis le bon coup passe',not g.locator('#ctl .pri').is_disabled());g.close()
    # ouverture, de memoire
    g=ouvre();g.wait_for_function("X.ev('ready')");va(g,'o-italienne-0',900);g.locator('#ctl button',has_text='De mémoire').click();g.wait_for_timeout(600);joue(g,'g2','g4');film(g,'ouverture : un mauvais coup',"[Ii]l répond");g.locator('#ctl .pri').click();g.wait_for_timeout(500);joue(g,'e2','e4');g.wait_for_timeout(1500);ok('  puis le bon coup passe','e5' in g.locator('#moves').inner_text() or g.evaluate("X.B.g.fen()").startswith('rnbqkbnr/pppp1ppp/8/4p3'));g.close()
    # premiers pas : la piece donnee se fait prendre
    g=ouvre();va(g,'pas-tour',900);n=0
    for _ in range(14):
        e=g.locator('#ctl .pri');
        if e.count() and not e.is_disabled():e.click();g.wait_for_timeout(500);continue
        break
    ok('premiers pas : la page marche',not g.er,g.er[:2]);g.close()
    # pieces en danger
    g=ouvre();g.wait_for_function("X.ev('ready')");va(g,'enprise',1200)
    if g.locator('#ctl button').count():
        s=g.evaluate("(()=>{const c=X.P.epz&&X.P.epz.c;if(!c)return null;const x=X.ev('EPR')[c.l[0]],g=new X.Chess(x[0]+' - 0 1');return{f:g.fen(),b:x[2].split(' ')}})()")
        if s:
            g.evaluate("()=>{const e=[...document.querySelectorAll('#board .sq,#board [data-sq]')];}");sq=g.evaluate("f=>{const h=new X.Chess(f),c=h.turn();return X.ev('ALL').find(s=>{const p=h.get(s);return p&&p.color==c&&'nbrq'.includes(p.type)})}",s['f']);tape(g,sq);g.wait_for_timeout(300);g.locator('#ctl .pri').click();g.wait_for_timeout(700);g.locator('#ctl .pri').click();g.wait_for_timeout(500)
            m=g.evaluate("""([f,b])=>{const g=new X.Chess(f);const V={p:1,n:3,b:3,r:5,q:9,k:0};const M=g.moves({verbose:true}).filter(m=>!b.includes(m.from+m.to+(m.promotion||''))&&!/#/.test(m.san));return M.length?[M[0].from,M[0].to]:null}""",[s['f'],s['b']])
            if m:joue(g,*m);film(g,'pièces en danger : pourquoi ce coup n\'est pas sûr');g.locator('#ctl .pri').click();g.wait_for_timeout(400);ok('  on peut reprendre','Choisis un coup sûr' in g.locator('#panel').inner_text(),g.locator('#panel').inner_text()[:80])
    g.close()
    # finale perdue : le coup qui a tout change
    g=ouvre();g.wait_for_function("X.ev('ready')");i=g.evaluate("X.ev('LESS').slice(X.ev('FIN0')).findIndex(l=>/carré du pion/.test(l.t))");va(g,f'finale-{i}',900);joue(g,'g5','h4');g.wait_for_timeout(600)
    for _ in range(14):
        g.wait_for_timeout(1300);t=g.locator('#panel').inner_text()
        if 'Pas cette fois' in t or 'Réussi' in t:break
        m=g.evaluate("()=>{const g=X.B.g;if(g.turn()!='b')return null;const M=g.moves({verbose:true}).filter(m=>'gh'.includes(m.to[0]));const m=M[0]||g.moves({verbose:true})[0];return m&&[m.from,m.to]}")
        if m:joue(g,*m)
    try:g.wait_for_selector('.pnr',timeout=25000)
    except Exception:pass
    g.wait_for_timeout(1500);t=re.sub(r'\s+',' ',g.locator('#panel').inner_text());ok('finale perdue : on montre le coup qui a tout changé','Tout a changé à ton coup 1' in t,t[:300]);ok('  sans erreur',not g.er,g.er[:2]);
    if CAP:g.screenshot(path=f'{CAP}/fin.png')
    g.close()
    # les mots et les coups au toucher
    for w,ht in((360,736),(320,568)):
        g=ouvre(w,ht);g.wait_for_function("X.ev('ready')");p=g.evaluate("(()=>{const p=X.ev('PUZZLES').find(p=>p.c=='fourchettes');return{i:p.i,k:p.k,...("+PB+")(p.k)}})()");va(g,f'p-{p["i"]}',900);g.locator('#ctl button',has_text='Indice').click();g.wait_for_timeout(400);u=g.locator('#panel .mot',has_text='fourchette').first;ok(f'{w} : le mot est souligné',u.count()==1);u.click();g.wait_for_timeout(200);t=g.locator('#lx').inner_text();ok('  sa définition','attaque deux' in t,t);b=g.locator('#lx').bounding_box();ok('  dans l\'écran',b['x']>=0 and b['x']+b['width']<=w and b['y']+b['height']<=ht);ok('  le bouton est assez grand',g.locator('#lx button').bounding_box()['height']>=43.5);g.keyboard.press('Escape');ok('  Échap ferme',g.locator('#lx').count()==0)
        ok('  l\'astuce ne revient pas',g.evaluate('X.P.mo')==3);ok('  rien ne déborde',not g.evaluate('document.documentElement.scrollWidth>innerWidth+1'));ok('  sans erreur',not g.er,g.er[:2]);g.close()
    g=ouvre();T={'Cxe5+':'Le cavalier prend en e5, et c\'est échec.','exd5':'Le pion de la colonne e prend en d5.','O-O':'Le petit roque : le roi va vers la tour la plus proche.','e8=D+':'Un pion avance en e8, et il devient une dame, et c\'est échec.','Tad1':'La tour de la colonne a va en d1.','Dh7#':'La dame va en h7, et c\'est échec et mat.','T1e2':'La tour de la rangée 1 va en e2.'}
    for a,b in T.items():ok('coup '+a,g.evaluate("t=>X.ev('lxCoup')(t)",a)==b,g.evaluate("t=>X.ev('lxCoup')(t)",a))
    va(g,'parametres',700);g.locator('#lxc button',has_text='Non').click();ok('réglage : on peut couper',g.evaluate('X.P.mo')==0);va(g,'p-0',900);ok('  plus rien n\'est souligné',g.locator('#panel .mot').count()==0);ok('  sans erreur',not g.er,g.er[:2]);g.close()

@point(322)
def p322():
    """Balayer vers le haut mene a la suite : revisions, lecons, bilan, ouvertures, problemes. Et un texte long se lit d'abord."""
    CAP=os.environ.get('CAP');F='rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2'
    def doigt(g,dy=-190,x=None,y=None,pas=8,garde=None):
        c=g.context.new_cdp_session(g);b=g.locator('#fin' if g.locator('#fin').count() else '#panel').bounding_box();X=x or b['x']+b['width']/2;Y=y or min(b['y']+b['height']-12,g.viewport_size['height']-20)
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':X,'y':Y}]})
        for i in range(1,pas+1):c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':X,'y':Y+dy*i/pas}]});g.wait_for_timeout(25)
        if garde:g.screenshot(path=garde)
        c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(900);c.detach()
    net=lambda g:g.evaluate("[...document.querySelectorAll('#play .main,#list,#panel')].every(e=>!e.style.transform)")
    H=lambda g:g.evaluate('location.hash')
    E3=[{'i':f'abc{i}','f':F,'y':'Ke7','b':'Nc6','x':'Nxe5','o':'Contre Bob','c':'Menace non vue'} for i in(1,2,3)]
    for w,ht in((360,736),(320,568)):
        g=ouvre(w,ht,err=E3);g.wait_for_function("X.ev('ready')");g.evaluate("()=>{X.A.rev=['e:abc1','e:abc2','e:abc3'];X.A.rvn=3;X.ev('nextRev')()}");g.wait_for_timeout(700);ok(f'{w} : première gaffe',H(g)=='#e-abc1',H(g))
        doigt(g,-30);ok('  un petit geste ne change rien',H(g)=='#e-abc1' and net(g));doigt(g,-190,garde=CAP and f'{CAP}/bal{w}.png')
        for _ in range(4):
            if H(g)!='#e-abc1':break
            doigt(g)
        ok('  pas finie : on passe, elle reviendra',H(g)=='#e-abc2' and g.evaluate('X.A.rev.join()')=='e:abc3,e:abc1',(H(g),g.evaluate('X.A.rev.join()')));ok('  rien ne reste décalé',net(g))
        joue(g,'b8','c6');g.wait_for_timeout(700);
        for _ in range(4):
            if H(g)!='#e-abc2':break
            doigt(g)
        ok('  finie : la suivante',H(g)=='#e-abc3',H(g));doigt(g,190);ok('  vers le bas : rien',H(g)=='#e-abc3' and net(g))
        joue(g,'g8','h6');g.wait_for_selector('.pnv',timeout=20000);g.wait_for_timeout(1500)
        for _ in range(6):
            if H(g)!='#e-abc3':break
            doigt(g)
        ok('  pendant l\'explication aussi, après l\'avoir lue',H(g)=='#e-abc1',H(g));ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # lecon : etape suivante, bloquee tant que ce n'est pas joue
    g=ouvre(360,736);g.wait_for_function("X.ev('ready')");va(g,'l-0',800);e=lambda:g.locator('.bar p').inner_text();ok('leçon : étape 1','étape 1' in e());doigt(g);ok('  étape 2','étape 2' in e(),e());doigt(g);ok('  pas encore jouée : on reste','étape 2' in e(),e());ok('  rien ne reste décalé',net(g));g.keyboard.press('PageDown');g.wait_for_timeout(500);ok('  clavier : pareil','étape 2' in e());joue(g,'b1','d2');g.wait_for_timeout(1200);g.locator('#panel').hover();g.mouse.wheel(0,120);g.wait_for_timeout(900);ok('  jouée : la molette avance','étape 3' in e(),e());ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # ouverture lue : l'ecran de fin
    g=ouvre(360,736);g.wait_for_function("X.ev('ready')");va(g,'o-italienne-0',900)
    L=g.evaluate("(()=>{const o=X.ev('OPENINGS').find(o=>o.id=='italienne'),h=new X.Chess();return o.vars[0].mv.map(x=>{const m=h.move(x[0]);return[m.from,m.to]})})()")
    for k in range(0,len(L),2):
        if g.locator('#fin').count():break
        joue(g,*L[k]);g.wait_for_timeout(1100)
    g.wait_for_timeout(2500);ok('ouverture : écran de fin',g.locator('#fin').count()==1);doigt(g);g.wait_for_timeout(400);ok('  balayer continue',g.locator('#fin').count()==0 and net(g),g.locator('#play').inner_text()[:80]);ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # probleme resolu
    g=ouvre(360,736);g.wait_for_function("X.ev('ready')");p=g.evaluate("(()=>{const p=X.ev('PUZZLES').find(p=>p.th=='Mat en 1'&&p.id&&p.r),m=X.ev('mk')(new X.Chess(p.start),p.mv[0][0]);return{i:p.i,l:[m.from,m.to]}})()");va(g,'c-mats',500);va(g,f'p-{p["i"]}',900);doigt(g);ok('problème pas fini : on reste',H(g)==f'#p-{p["i"]}');joue(g,*p['l']);g.wait_for_timeout(1500);n=0
    while H(g)==f'#p-{p["i"]}' and n<6:doigt(g);n+=1
    ok('  résolu : le suivant',H(g).startswith('#p-') and H(g)!=f'#p-{p["i"]}',(H(g),n));ok('  sans erreur',not g.er,g.er[:2]);g.close()
    # bilan d'une partie : d'une erreur a l'autre
    g=ouvre(360,736,imp={'u':'moi','t':1,'g':[{'me':'w','r':'p','o':'Bob','d':'2026-12-20','id':'cc00001','L':{'k':0,'i':0},'bl':[],'m':'e4 e5 Qh5 Nc6 Qxf7+ Kxf7 Nf3 Nf6 Nc3 Bc5 Nxe5+ Nxe5 d4 Bxd4 Bh6 gxh6'}]});g.wait_for_function("X.ev('ready')");va(g,'relire-cc00001',500)
    try:g.wait_for_selector('#bil',timeout=90000)
    except Exception:pass
    n=g.locator('.rll [data-k]').count();ok('bilan : plusieurs erreurs',n>1,n)
    if n>1:
        ks=g.evaluate("[...document.querySelectorAll('.rll [data-k]')].map(b=>+b.dataset.k)");g.locator('.rll [data-k]').first.click();g.wait_for_timeout(700);k0=g.evaluate('X.A.rl.k')
        for _ in range(4):
            if g.evaluate('X.A.rl.k')!=k0:break
            doigt(g)
        ok('  balayer : l\'erreur d\'après',g.evaluate('X.A.rl.k')==ks[1],(ks,g.evaluate('X.A.rl.k')));ok('  sans erreur',not g.er,g.er[:2])
    g.close()
    # une partie contre un bot : rien ne se balaye
    g=ouvre(360,736);partie(g,'pepin',['e4','e5']);f=g.evaluate('X.P.game.m.length');doigt(g);ok('partie en cours : rien ne bouge',H(g)=='#partie' and g.evaluate('X.P.game.m.length')==f and net(g));g.close()

@point(406)
def p406():
    D=dict(lvl=0,el=800,o={});haut=lambda g:g.evaluate("(document.querySelector('.hl>.act')||{}).innerText")
    for n,rv,mot in(('défaite',{'b':'dia','c':'b','r':'l'},'Dia'),('victoire',{'b':'roque','c':'b','r':'w'},'Prochain adversaire')):
        g=ouvre(**D,rv=rv,bw={'pepin':1,'roque':1});x=haut(g);ok(f'débutant après une {n} : en gros',x and mot in x,x);y=g.locator('.hl>.act').first.bounding_box()['y'];ok('  visible sans défiler',y<700,y);ok('  le plan reste en une ligne',g.locator('.pjl #sea').count()==1)
        va(g,'nonstop',1500);g.evaluate("X.P.ns={...X.P.ns,d:X.ev('jJour')(),k:(X.P.ns||{}).k||1,n:2,t:3,z:0};X.save()");va(g,'ouvertures');x=haut(g);ok('  toujours après un Non-stop',x and mot in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1,el=1100,rv={'b':'dia','c':'b','r':'l'});ok('joueur régulier : le plan en carte',g.locator('section.pj').count()==1);g.close()
    g=ouvre(lvl=1,el=1100);va(g,'profil');va(g,'ouvertures');g.locator('#sea').click();g.wait_for_timeout(1500);a=g.evaluate('location.hash');g.evaluate("X.ev('seSuite')()");g.wait_for_timeout(900);b=g.evaluate('location.hash');ok('plan : les étapes s\'enchaînent',a!=b and a!='#seance',(a,b))
    g.go_back();g.wait_for_timeout(900);c=g.evaluate('location.hash');ok('plan : un retour ramène à l\'accueil',c=='#ouvertures' and g.locator('.home, .hl').count()>0,c)
    r=g.evaluate("f=>{const x=X.ev('cpErr')(['a8=Q','Bxa3'],'w',f);return x&&x.d}",'2B2k1r/P5p1/3p4/1Pp2p2/7p/R6P/1b1B1PP1/1N1Q2K1 w - - 0 24');ok('dame faite, tour perdue : pas de reproche',not r,r);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(407)
def p407():
    F=[]
    for d in(300,1500,6000):
        g=ouvre(lvl=1,el=1000,sb=0);g.evaluate("()=>{localStorage.anim='1'}");g.reload();g.wait_for_timeout(1200);va(g,'o-italienne-0');ok('  animations actives',not g.evaluate("X.ev('calm')()"))
        g.evaluate("()=>{const o=X.ev('OPENINGS').find(o=>o.id=='italienne');X.ev('jouerIdee')('italienne-0',o,o.vars[0],()=>{})}")
        if d==6000:g.wait_for_timeout(500)
        for i in range(6):
            if d==6000:g.wait_for_function("[...document.querySelectorAll('#board')].some(b=>b.classList.contains('idc'))",timeout=15000)
            else:g.wait_for_timeout(d)
            g.locator('#ctl button',has_text='Suivant').click()
        g.wait_for_function("document.querySelector('#board').classList.contains('idc')",timeout=20000);g.wait_for_timeout(900);b=g.locator('#board').bounding_box();F.append(g.evaluate("b=>[...document.querySelectorAll('#board use')].map(e=>{const r=e.getBoundingClientRect(),q=b.width/8;return e.getAttribute('href')+Math.floor((r.x+r.width/2-b.x)/q)+Math.floor((r.y+r.height/2-b.y)/q)}).sort().join(' ')",b));g.close()
    ok("l'idée en images : même position finale, vite ou lentement",len(F[0])>50 and F[0]==F[1]==F[2],F)
    g=ouvre();e=lambda f,a,b,m:g.evaluate("([f,a,b,m])=>X.ev('expl')(f,{from:a,to:b},m)",[f,a,b,m])
    t=e('4r1k1/8/8/4b3/8/8/4R3/4RK2 w - - 0 1','e2','e5',True);ok('reprise possible : pas « rien ne protégeait »','rien ne' not in t,t)
    t=e('q3k3/8/8/4b3/8/8/4R3/4K3 w - - 0 1','e2','e5',True);ok('échec donné : « il doit répondre »','il doit répondre' in t and 'rien ne protégeait' in t,t);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(408)
def p408():
    g=ouvre();E=lambda x,a:g.evaluate("([x,a])=>X.ev(x)(...a)",[x,a])
    A='4Rk2/p5p1/2P2pq1/3p4/P2p2P1/3N1P2/R1PK4/8 b - - 0 1'
    x=E('kind',[A,'Qxe8',{'captured':'r','to':'e8'}]);ok('échange à égalité : pas « laissée en prise »',x=='Menace non vue',x);x=E('kind',[A,'Qxe8',{'to':'e8'}]);ok('  tour donnée : si',x=='Pièce laissée en prise',x)
    x=E('expl',['3qk3/8/8/3B4/8/8/8/3RK3 b - - 0 1',{'from':'d8','to':'d5'},False,'sac']);ok('sa dame donnée : pas de « sacrifice » pour toi','sacrifice' not in x and 'peut être reprise' in x,x)
    x=g.evaluate("()=>{const x=new X.Chess('6k1/8/8/8/2n3Q1/8/3R4/7K b - - 0 1'),a=new X.Chess('6k1/8/8/8/2n3Q1/8/3R4/7K b - - 0 1'),r=a.move('Nxd2');return r?1:0}")
    x=g.evaluate("""()=>{const f0='7k/8/8/8/4n3/8/2R5/K4Q2 w - - 0 1',g=new X.Chess(f0),w=g.move('Qe1'),h=new X.Chess(g.fen()),r=h.move('Nd2');return X.ev('pnRep')(g,w,r,h)}""");ok('un cavalier qu\'on peut prendre : pas « tu ne peux plus »','ne peux plus' not in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(409)
def p409():
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);N=lambda f,w,b,o:g.evaluate("async([f,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(f),new X.Chess(f).move(w),b,o);return R.t||''}",[f,w,b,o])
    F='r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4';L=[N(F,w,'c3',{'large':60}) for w in('Bd5','Nd4','Nxe5','Nd4')]
    ok('italienne : aucun gain inventé pour le bon coup',not any(re.search('avantage|tu gagnais',x.split('Avec le bon coup')[-1]) for x in L),L);ok('  la perte est dite','prend ton cavalier' in L[1] and 'Tu perds ton cavalier' in L[2])
    x=N('6k1/2p2pp1/7p/1p1n4/8/7P/P2R1PP1/6K1 w - - 0 30','a3','Rxd5',{});ok('un vrai gain est toujours dit',('tu gagnais son cavalier' in x or 'tu prenais son cavalier' in x),x)
    x=N('r1bqkb1r/pp1np3/2p1p2p/3p4/3P2p1/2PBP3/PP1N2PP/R1BQK2R w KQkq - 0 11','Qxg4','Bg6+',{});ok('mat raté mais position gagnée : pas « ça ne suffit pas »','ne suffit pas' not in x and 'mater' in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(410)
def p410():
    g=ouvre(lvl=0,el=800,o={},rv={'b':'roque','c':'b','r':'w'},bw={'pepin':1,'roque':1});va(g,'express',900)
    H="(document.querySelector('.hl>.act')||{}).innerText"
    g.locator('#list .act, #play .pri').first.click();g.wait_for_timeout(2500)
    if g.evaluate('location.hash')!='#express-duel':va(g,'express-duel',2500)
    for x in('Abandonner','Sûr'):g.locator('#ctl button',has_text=x).first.click(timeout=8000);g.wait_for_timeout(400)
    g.wait_for_timeout(1500);fini=g.locator('#panel').inner_text();va(g,'ouvertures');x=g.evaluate(H);ok('duel express : le prochain adversaire reste',x and 'Prochain adversaire' in x,(x,fini[:60]));ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=0,o={},pp={'z':1,'v':1})
    for m,mot in(('e4 e5 Bc4 Qh4 Nf3 b5','prendre la dame en h4'),('e4 e5 Bc4 a6 Nf3 b5','en danger')):
        g.evaluate("m=>{X.ev('PG')().g={h:'tf',m:m.split(' ')};X.save();location.hash='ouvertures'}",m);g.wait_for_timeout(500);va(g,'premiere-jeu',1500);x=g.locator('#panel').inner_text();ok('Kavi : '+mot,mot in x,x[:120])
    g.close()
    E=[{'c':'w','m':'a','s':0},{'c':'b','m':'b','s':20},{'c':'w','m':'c','s':500},{'c':'b','m':'d','s':480},{'c':'w','m':'e','s':900},{'c':'b','m':'f','s':900}]
    g=ouvre();x=g.evaluate("E=>X.ev('biPhrase')(E,'w','w','abandon',null,null,{i:3},'Roque',x=>x,x=>x,'')",E);ok("bilan : l'avantage date du bon coup",'au coup 1 ' in x,x);g.close()

@point(411)
def p411():
    g=ouvre(lvl=1,el=1000,cch='t',qm=0);g.wait_for_timeout(800);N=lambda f,w,b,o:g.evaluate("async([f,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(f),new X.Chess(f).move(w),b,o);return R.egal?'EGAL':R.t||''}",[f,w,b,o]);E=lambda f,a,b,m:g.evaluate("([f,a,b,m])=>X.ev('expl')(f,{from:a,to:b},m)",[f,a,b,m])
    F='r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4';o={'large':60,'ouv':1};L=[N(F,w,'c3',o) for w in('d3','h3','Nc3','Qe2','d3')];ok('italienne : les coups jouables sont acceptés',all(x=='EGAL' for x in L),L)
    L=[N(F,w,'c3',o) for w in('Ng5','Nxe5','Bxf7+')];ok('  les vraies gaffes, non',all(x!='EGAL' and 'cavalier' in x or 'fou' in x for x in L),L)
    x=N('r1bqk1nr/pppp1ppp/2n5/2b5/3NP3/8/PPP2PPP/RNBQKB1R w KQkq - 1 5','Nc3','Be3',o);ok('écossaise : reprendre avec la dame la perd, dit','Si tu reprends avec ta dame, il la prend à son tour' in x,x)
    x=N('r1r4k/4q1p1/n3p2p/1pppP2P/2nP1N2/P2R2P1/2Q2P2/R5K1 w - - 0 32','dxc5','Ng6+',{});ok('fourchette évitée par le roi : dit','évite ta fourchette' in x or 'Kg8' not in x and 'Rg8' not in x,x)
    x=E('2kr3r/pp3p1p/2n1b3/2bp4/4P3/2N5/PPP2qPP/1K1R1BNR b - - 0 12','d5','e4',False);ok('reprendre fait mater : pas « valeur égale »','te mater' in x and 'valeur égale' not in x,x)
    x=g.evaluate("X.ev('csAutre')('<b>fxe6</b>, et tu perds ta dame.','fxe6')+' / '+X.ev('csAutre')('Après <b>c6</b>, tu perds un pion.','c6')");ok('coup prévu mais pas joué : la phrase le dit',x=="Il pouvait jouer <b>fxe6</b>, et tu perdais ta dame. / S'il joue <b>c6</b>, tu perds un pion.",x)
    W=[60,130,-660,-640,-750,-750,-970,-970];x=g.evaluate("W=>{const E=W.map((s,i)=>({s,c:i%2?'b':'w',b:'a',m:'b',i}));return X.ev('bascule')(E,'b')&&0||X.ev('bascule')([{s:130,c:'w',b:'a',m:'b',i:0},{s:-660,c:'b',b:'a',m:'a',i:1},{s:-640,c:'w',b:'a',m:'b',i:2},{s:-1900,c:'b',b:'a',m:'a',i:3}],'w').i}",W);ok('tournant : la première grosse gaffe, pas une perte de plus',x==0,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1,el=1000,cch='t',qm=0);partie(g,'kavi','e4 c6 c3 d5 e5 Qb6 d4 Bd7'.split(' '));joue(g,'f1','b5')
    try:g.wait_for_function("X.P.game.m.length>9",timeout=15000)
    except Exception:pass
    g.wait_for_timeout(800);x=re.sub(r'\s+',' ',g.locator('#panel').inner_text());m=g.evaluate("X.P.game.m[9]");ok('fou donné : la phrase suit le coup joué ('+m+')',re.search('tu perd(s|ais) ton fou',x) and ('Il pouvait jouer' in x or ('cxb5' in x)==(m=='cxb5')),x[:200]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(412)
def p412():
    g=ouvre(lvl=1);g.wait_for_timeout(1500);x=g.evaluate("""()=>{const z=X.ev('MEN').filter(x=>x[1]=='r1bqkb1r/1p1p1ppp/p1n1p3/6B1/2BQP3/2N5/PPP2PPP/R3K2R w KQkq - 4 9')[0];return z&&X.ev('mnTxt')(z)}""");ok('deux menaces : les deux sont dites',x and 'fou g5' in x and 'aussi de prendre ta dame d4' in x,x);g.close()

@point(413)
def p413():
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);J=lambda F,w:g.evaluate("""async([F,w])=>{X.ev('cjM').clear();const z=await X.ev('coJuge')(F,new X.Chess(F).move(w));return z?z.c0.m.san==w?0:X.ev('coPerte')(z.c0.s,-z.ck.s):-1}""",[F,w])
    L=[J('r1bqkb1r/pp1npp1p/7p/2ppP3/3P4/3B1N2/PPP2PPP/RN1QK2R w KQkq - 0 7','O-O') for _ in range(4)];ok('un roque correct n\'est jamais reproché',all(0<=x<80 for x in L),L)
    L=[J('r2qkbnr/p1p1ppp1/2n1b3/1B1N3p/3pP3/5N2/PPPP1PPP/R1BQ1RK1 b kq - 0 7','Bxd5') for _ in range(4)];ok('une vraie faute garde la même étiquette',all(x>=330 for x in L),L)
    x=g.evaluate("""()=>{const g=new X.Chess('7k/8/8/8/2n5/8/8/K4Q2 w - - 0 1'),w=g.move('Qf4'),h=new X.Chess(g.fen()),r=h.move('Nd2');return X.ev('pnRep')(g,w,r,h)}""");ok('une pièce ne protège pas la case qu\'elle quitte','protège son cavalier en c4' not in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(414)
def p414():
    g=ouvre(lvl=1,el=1000,cch='t',qm=0);partie(g,'kavi','e4 e5 Qh5 Nc6 Bc4 Nf6'.split(' '));joue(g,'h5','f7');g.wait_for_timeout(1500);g.evaluate("()=>{const l=X.ev('lvOf')(X.P.xp);X.P.cof=l;let n=0;while(X.ev('lvOf')(X.P.xp+n)==l)n++;X.ev('gain')(n,'p')}");g.wait_for_timeout(4500)
    t=re.sub(r'\s+',' ',g.locator('#panel').inner_text());ok('fin de partie : le coffret ne couvre rien',g.locator('.unl').count()==0 and len(t)>40,t[:120]);g.evaluate("location.hash='jouer'");g.wait_for_timeout(4500);ok('  il s\'ouvre au retour',g.locator('.unl').count()==1);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(415)
def p415():
    g=ouvre(lvl=1,el=1000,cch='t',qm=0);g.wait_for_timeout(1000);G=lambda f:g.evaluate("f=>{const[m,v]=X.ev('csGagne')(new X.Chess(f));return[m&&m.san,v]}",f)
    x=G('rn1q1bnr/2B1p3/2P2k1p/p7/P7/1P1P1b2/R4P1P/1N1QK1N1 w - - 1 18');ok('prendre la dame en perdant la mienne : pas conseillé',x[0]!='Bxd8',x);x=G('rnb1kbnr/pppp1ppp/8/4p3/4P2q/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3');ok('  une dame vraiment gratuite, si',x==['Nxh4',9],x)
    F='r2qkb1r/pp2pppp/2n2n2/3p4/3P1Bb1/1QPB4/PP3PPP/RN2K1NR b KQkq - 4 7';L=[g.evaluate("""async F=>{X.ev('cjM').clear();const z=await X.ev('coJuge')(F,new X.Chess(F).move('e6'));return z?X.ev('coPerte')(z.c0.s,-z.ck.s):-1}""",F) for _ in range(4)];ok('pion laissé en prise : toujours signalé',all(x>=80 for x in L),L)
    F='2kr1b1r/pp2pp1p/2P2n1p/1B2Q2b/8/5p1P/PPP5/2KN2NR w - - 1 17';L=[g.evaluate("""async([F,w])=>{const c=new X.Chess(F),R=await X.ev('pourquoiNon')(new X.Chess(F),c.move(w),'Qc5',{large:70});return R.egal?'EGAL':R.t}""",[F,w]) for w in('Nc3','Qe3','Nxf3','Qxe7')];ok('trouve mieux : un coup aussi fort est accepté',L[:3]==['EGAL']*3,L);ok('  une vraie perte, non',L[3]!='EGAL');ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(416)
def p416():
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);R=lambda F,w,r:g.evaluate("([F,w,r])=>{const x=new X.Chess(F),m=x.move(w),h=new X.Chess(x.fen()),k=h.move(r);return X.ev('pnRep')(x,m,k,h,[r])}",[F,w,r])
    x=R('4r2k/4P1p1/1p1p3p/p3pQ2/P3n3/7P/1P3PPK/2r5 w - - 0 30','Qe6','Rc7');ok('réponse calme : on dit ce qu\'elle attaque','attaque ton pion en e7' in x,x)
    x=R('r1b5/ppr2k1p/5p2/5p2/8/2P3P1/P4PP1/4RK1R w - - 2 24','Ke2','Kg6');ok('  ou ce qu\'elle empêche','empêche de gagner son pion en h7' in x,x)
    B=lambda F,w,s0:g.evaluate("""([F,w,s0])=>{const c=new X.Chess(F),E=[{i:0,f:F,c:'w',s:s0,b:w,m:w}];c.move(w);E.push({i:1,f:c.fen(),c:'b',s:c.in_stalemate()?0:s0,b:'',m:''});return X.ev('biPhrase')(E,'w','n','nulle',null,null,null,'Kavi',x=>x,x=>x,'')}""",[F,w,s0])
    x=B('7k/8/8/6Q1/8/8/8/K7 w - - 0 1','Qg6',900);ok('pat : le mot et la leçon sont dits','aucun coup' in x and 'laisse-lui toujours une case' in x,x)
    x=B('7k/8/8/6R1/8/8/8/K7 w - - 0 1','Rg2',900);ok('nulle en position gagnante : pas « équilibrée »','gagnais encore' in x and 'équilibrée' not in x,x)
    x=g.evaluate("""()=>{const F='r1bqkb1r/pppp1ppp/2n2n2/8/3pP3/2P2N2/PP3PPP/RNBQKB1R w KQkq - 0 5',c=new X.Chess(F);c.move('Nh4');return X.ev('cause')(F,'Nh4',c.move('Nxe4'),270,'e5',{grave:1,l:300}).t}""");ok('pion perdu et pièce visée : les deux sont dits','tu perds un pion, et ton cavalier en h4 est menacé' in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(417)
def p417():
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);H=lambda a,b,m:g.evaluate("([a,b,m])=>X.ev('pnTenu')(a,b,m)",[a,b,m])
    T='8/R4pk1/6p1/7p/7P/p5P1/r4PK1/8 w - - 0 1';V='R7/6k1/P4r2/8/8/8/6K1/8 b - - 0 1';FO='8/8/3k4/2p5/1pKb4/8/8/3B4 w - - 0 1'
    x=H(T,'R7/8/5p2/2k2p1p/7P/3K2P1/pr6/8 w - - 0 1','w');ok('finale perdue après quinze coups : jamais « réussi »',x!='w',x);x=[H(FO,'8/8/3k4/2p5/1pKb4/8/B7/8 b - - 0 1','w'),H(V,'R7/5k2/P4r2/8/8/8/6K1/8 w - - 0 1','b')];ok('  tenue : oui, perdue : non',x==['w','q'],x)
    N=lambda f,m,s:g.evaluate("""async([f,m,s])=>{const z=await X.ev('pnTournant')(f,s.split(' '),m,-200,()=>true);return z&&[z.n,z.m.san,z.sur]}""",[f,m,s])
    x=N(FO,'w','Kb5 Ke5 Kc6 Bg1 Kb5 Kd4 Ka4 Kc3 Be2 Bd4 Kb5 Be3 Bc4 b3');ok('le coup fautif : le bon',x==[2,'Kc6',True],x);x=N(V,'b','Kf7 a7 Rg6+ Kf1 Rf6+ Ke2 Re6+');ok('  Vancura : le bon',x==[1,'Kf7',True],x)
    x=N(T,'w','Kf1 Kf6 Ke1 Ra1+ Kd2 a2 Kc3 Rc1+ Kb2 Rf1 Kxa2 Rxf2+ Kb3 Rf3+ Kc2 Rxg3 Kd2 Rg4 Ra6+ Kg7 Ke3 Rxh4 Rc6 g5');ok('  une position qui glisse : aucun coupable désigné',x is None or x[2] is False,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();g.evaluate("()=>{const J=X.ev('LESS[FIN0+13].jeu'),d=J.f;let z=0;window.apres=()=>z=1;Object.defineProperty(J,'f',{get:()=>z?d:'R7/8/5p2/2k2p1p/7P/3K2P1/pr6/8 w - - 0 1'});J.n=1}");va(g,'finale-13',900);g.evaluate('apres()');joue(g,'a8','a5');t=re.sub(r'\s+',' ',attend(g,'Réussi|Pas cette fois|tenus',25000) or '');ok('  à l\'écran : ni « réussi », ni coupable inventé',('tenus' in t or 'Pas cette fois' in t) and 'Réussi' not in t,t[:200]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(418)
def p418():
    g=ouvre(lvl=0,el=400);g.evaluate("()=>{X.P.rv={b:'roque',r:'w',j:0,d:Date.now(),t:Date.now()};X.P.pg={n:2};X.save()}");va(g,'jouer',900);t=g.locator('#list').inner_text();ok('Jouer : le prochain adversaire en premier','Dia la Diagonale' in t and t.index('Dia la Diagonale')<(t.index('Pépin') if 'Pépin' in t else 9999),t[:160]);g.locator('#jt [data-bot]').click();g.wait_for_timeout(900);ok('  le bouton lance la partie',g.evaluate('X.P.game.b')=='dia' and g.evaluate('location.hash')=='#partie');ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1,el=600);va(g,'jouer',600);x=g.evaluate("()=>{X.ev('BL')();const L=X.ev('BL')();while(L.length)L.pop();L.push(['roque',0],['roque',0]);return JSON.stringify((X.ev('sortieBtn')({id:'roque',n:'Roque'},'l',null)||[]).map(b=>b[0]))}");ok('deux défaites : la revanche est proposée','Revanche' in x,x);g.close()
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);N=lambda F,w,b:g.evaluate("async([F,w,b])=>{const c=new X.Chess(F),R=await X.ev('pourquoiNon')(new X.Chess(F),c.move(w),b,{large:70,jeu:1});return R.egal?'EGAL':R.t}",[F,w,b])
    A='rnbq1rk1/ppp2ppp/5n2/3p4/1b1P1B2/P1N2N2/1P2PPPP/R2QKB1R b KQ - 0 7';L=[N(A,w,'Bxc3+') for w in('Bd6','Be7','Ba5')];ok('trouve mieux, partie égale : sauver son fou est accepté',L==['EGAL']*3,L);x=N(A,'Nc6','Bxc3+');ok('  laisser le fou, non',x!='EGAL',x)
    L=[N('rnbqkb1r/pp1ppppp/2p2n2/8/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3','Nc3','e5') for _ in range(4)];ok('  même réponse à chaque fois',L==['EGAL']*4,L);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(xp=0,lvl=1,el=1000);va(g,'seance',300);g.evaluate("()=>{location.hash='seance';const l=X.ev('lvOf')(X.P.xp);X.P.cof=l;let n=0;while(X.ev('lvOf')(X.P.xp+n)==l)n++;X.ev('gain')(n,'p')}");g.wait_for_timeout(3500);ok('plan : le coffret ne couvre pas',g.locator('.unl').count()==0);g.close()

@point(419)
def p419():
    def pose(f,n=1,d0=''):
        g=ouvre();g.evaluate("([f,n,d0])=>{const J=X.ev('LESS[FIN0+13].jeu'),d=d0||J.f;let z=0;window.apres=()=>z=1;Object.defineProperty(J,'f',{get:()=>z?d:f});J.n=n}",[f,n,d0]);va(g,'finale-13',900);g.evaluate('apres()');return g
    L=lambda g:re.sub(r'\s+',' ',g.locator('#panel').inner_text())
    g=pose('8/2R5/5pp1/8/7P/8/pk3PK1/r7 w - - 0 1',1,'8/R4pk1/6p1/7p/7P/6P1/r4PK1/8 w - - 0 1');joue(g,'c7','b7');attend(g,'Réussi|Pas cette|tenus',25000);t=L(g);ok('nulle que le moteur ne sait pas juger : ni refus, ni « l\'autre a pris l\'avantage »','Pas cette' not in t and "pris l'avantage" not in t,t[:230]);B=g.locator('#ctl button').all_inner_texts()
    if 1:
        ok('  continuer est proposé','tenus' in t and 'Continuer' in B and 'Relis' not in t,B);g.locator('#ctl button',has_text='Continuer').click();g.wait_for_timeout(500);ok('  et la partie reprend','sur 16' in L(g) or 'sur 17' in L(g),L(g)[:120])
    ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=pose('k7/5p2/6P1/8/7P/5P2/p4K2/6r1 w - - 0 1',15);joue(g,'g6','f7');g.wait_for_timeout(9000);t=L(g);ok('il fait dame, moi aussi ensuite : la partie continue','Pas cette' not in t,[g.evaluate("X.B.g.fen()"),t[:120]]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(420)
def p420():
    g=ouvre(lvl=1,el=700);g.wait_for_timeout(1000)
    N=lambda F,w,b,o={}:re.sub('<.*?>','',g.evaluate("async([F,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(F),new X.Chess(F).move(w),b,o);return R.egal?'EGAL':R.t}",[F,w,b,o]));O={'large':60,'ouv':1}
    L=[N('rnbqkb1r/pppppp1p/5np1/8/2PP4/2N5/PP2PPPP/R1BQKBNR b KQkq - 0 3','b5','Bg7',O) for _ in range(4)];ok('un pion donné ne « se joue » jamais',all('ton pion en b5' in x for x in L),L[:2])
    x=N('rnbqkbnr/ppp2ppp/4p3/3pP3/3P4/8/PPP2PPP/RNBQKBNR b KQkq - 0 3','f6','c5',O);ok('f6 : le chemin ouvert vers le roi est dit',x=='EGAL' or 'roi' in x or 'pion' in x and 'prend' in x,x)
    x=N('8/1p6/p7/4B3/1n2p1k1/PP2P3/5KP1/8 b - - 0 45','Na2','Nd3+');ok('cavalier enfermé : dit',"n'a plus aucune case" in x or 'perds un cavalier' in x,x);ok('  sans erreur',not g.er,g.er[:1])
    x=g.evaluate("async()=>{const f='r1b1kbnr/pp3ppp/1qn1p3/2pp4/3P1B2/2N1PN2/PPP2PPP/R2QKB1R w KQkq - 0 6',J=await X.ev('coJuge')(f,new X.Chess(f).move('Rg1'));return X.ev('cause')(f,'Rg1',J.ck.m,J.ck.s,J.c0.m.san,{grave:1,l:J.c0.s+J.ck.s,pv:[J.ck.m.san,...(J.ck.pv||[]).slice(1)],pv0:J.c0.pv}).t}");ok('occasion manquée : ce qu\'on pouvait gagner est dit','Cb5' in x and ('gagner' in x or 'Cc7+' in x),x)
    x=g.evaluate("()=>X.ev('biCourt')({g:[{l:800,f:'rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 2',y:'Qg4',b:'Nf3',x:'d6'},{l:900,f:'rnbqkbnr/ppp2ppp/3p4/4p3/4P1Q1/8/PPPP1PPP/RNB1KBNR w KQkq - 0 3',y:'Qe6+',b:'Qd1',x:'Bxe6'}]})");ok('partie arrêtée tôt : la dame donnée et quoi retenir','dame' in x and 'À retenir' in x,x);g.close()
    g=ouvre(lvl=1,el=700);g.set_viewport_size({'width':320,'height':568});va(g,'p-598',1200);joue(g,'b4','a2');attend(g,'[Ii]l répond',15000);g.wait_for_timeout(1500);d=g.evaluate("()=>{const r=document.querySelector('#panel .bul').getBoundingClientRect(),c=document.querySelector('#ctl').getBoundingClientRect();return[r.bottom,c.top,c.bottom,innerHeight]}");ok('petit écran : toute l\'explication est visible',d[0]<=d[3] and (d[0]<=d[1] or d[2]<=d[0]),d);g.close()

@point(421)
def p421():
    g=ouvre(lvl=0,el=400);x=g.evaluate("()=>{const c=new X.Chess();'e4 e5 Bc4 Nc6 Bxf7+ Kxf7 Nf3 Nf6 O-O d6'.split(' ').forEach(m=>c.move(m));return X.ev('cpErr')(c.history(),'w').d}");ok('le roi qui reprend est nommé','son roi a repris ton fou' in x and 'undefined' not in x,x)
    g.evaluate("()=>{X.P.rv={b:'pepin',p:1,r:'w',j:0,d:Date.now(),t:Date.now()};X.P.pg={n:1};X.save()}");va(g,'jouer',900);t=g.locator('#list').inner_text();ok('Pépin battu avec aides : on ne saute pas à un autre','Trouver un adversaire' not in t and 'Pépin' in t,t[:200]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(422)
def p422():
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);L=[re.sub('<.*?>','',g.evaluate("async w=>{const F='8/8/8/1P3k2/8/8/8/6K1 w - - 0 1',R=await X.ev('pourquoiNon')(new X.Chess(F),new X.Chess(F).move(w),'b6',{large:90,nul:true});return R.t}",w)) for w in('Kf2','Kg2','Kh1','Kf2')];ok('carré du pion : un gain n\'est pas appelé une nulle',all('sauvais' not in x and 'Avec le bon coup' in x for x in L),L);g.close()
    g=ouvre();g.evaluate("()=>{const J=X.ev('LESS[FIN0+13].jeu');let z=0;window.apres=()=>z=1;const d='8/R4pk1/6p1/7p/7P/6P1/r4PK1/8 w - - 0 1';Object.defineProperty(J,'f',{get:()=>z?d:'8/2R5/5pp1/8/7P/8/pk3PK1/r7 w - - 0 1'});J.n=1;const k='f:'+(X.ev('FIN0')+13);X.ev('SR')()['f:13']={b:0,d:Date.now()-1e6}}");va(g,'finale-13',900);g.evaluate('apres()');x0=g.evaluate('X.P.xp');joue(g,'c7','b7');attend(g,'Réussi|Pas cette|tenus',25000);t=g.locator('#panel').inner_text();ok('objectif atteint : il compte',('tenus' in t or 'Réussi' in t) and g.evaluate("!!(X.P.fle||{})[13]&&X.ev('SR')()['f:13'].d>Date.now()") and g.evaluate('X.P.xp')>x0,[t[:80],x0,g.evaluate("[X.P.xp,X.P.fle,X.ev('SR')()]")]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(423)
def p423():
    def ep(F,sel=None):
        g=ouvre(lvl=1,el=1000);i=g.evaluate("F=>X.ev('EPR').findIndex(e=>e[0]==F)",F)
        g.evaluate("i=>{X.P.epz={n:1,d:0,v:[],c:{l:Array(10).fill(i),p:[],m:[]}};X.save()}",i);va(g,'enprise',1200);return g,i
    F='1r2k2r/1Bp2p1p/p6p/2b1Pb2/8/3P4/PP3PPP/2KR2NR w - -'
    g,i=ep(F)
    if i<0:F=g.evaluate("X.ev('EPR').find(e=>e[0].startsWith('1r2k2r/1Bp2p1p')||0)[0]");g.close();g,i=ep(F)
    b0=g.locator('#ctl .pri').inner_text();ok('en prise : on peut dire « aucune »',b0=='Aucune en danger',b0);tape(g,'b7');g.wait_for_timeout(300);g.locator('#ctl .pri').click();g.wait_for_timeout(700);t=g.locator('#panel').inner_text();ok('  une pièce qui tient n\'est pas « oubliée »','Oubliée' not in t and 'toutes vues' in t,t[:300]);g.screenshot(path='/tmp/ep.png') if 0 else None
    g.locator('#ctl .pri').click();g.wait_for_timeout(500);joue(g,'b7','c6');attend(g,'Coup sûr\\.|pas un coup sûr',15000);t=g.locator('#panel').inner_text();ok('  un coup qui sauve la pièce est accepté','Coup sûr.' in t,t[:200]);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g,i=ep(F);g.locator('#ctl .pri').click();g.wait_for_timeout(600);t=g.locator('#panel').inner_text();ok('  la vraie pièce en danger est demandée','Oubliée' in t and 'b7' in t,t[:160]);g.locator('#ctl .pri').click();g.wait_for_timeout(500);joue(g,'a2','a3');attend(g,'Coup sûr\\.|pas un coup sûr',15000);t=g.locator('#panel').inner_text();ok('  un coup qui la laisse prendre est refusé','pas un coup sûr' in t,t[:250]);g.close()

@point(424)
def p424():
    g=ouvre(lvl=1,el=700);g.wait_for_timeout(1000)
    N=lambda F,w,b,o={}:re.sub('<.*?>','',g.evaluate("async([F,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(F),new X.Chess(F).move(w),b,o);return R.egal?'EGAL':R.t}",[F,w,b,o]));O={'large':60,'ouv':1}
    L=[N('rn1qkbnr/pp2pppp/2p5/5b2/3P4/6N1/PPP2PPP/R1BQKBNR b KQkq - 2 5','e6','Bg6',O) for _ in range(6)];ok('Caro-Kann : le fou laissé en prise n\'est jamais « jouable »','EGAL' not in L,L);ok('  et la raison est dite',all('avec un pion' in x or 'avec ton pion' in x or 'perds' in x for x in L),L[:2])
    x=N('rn1qkbnr/pp2pppp/2p3b1/8/3P3P/6N1/PPP2PP1/R1BQKBNR b KQkq - 0 6','Nf6','h6',O);ok('  fou menacé : dit, sans « rien gagner »','ton fou' in x and 'rien gagner' not in x,x)
    x=N('r2qk2r/ppp2ppp/8/8/8/8/PPPB1PPP/R2QK2R b KQkq - 0 10','Qxd2+','O-O');ok('  dame contre fou : la perte est dite','perds ta dame' in x or 'prend ta dame' in x,x)
    x=N('r3k2r/pppq1ppp/8/8/8/8/PPPQ1PPP/R3K2R b KQkq - 0 10','Qxd2+','Qe6+');ok('  échange de dames : dit comme un échange','échangé vos dames' in x or x=='EGAL',x)
    x=g.evaluate("()=>{const p=X.ev('pqBot')({f:'r1b1kbnr/pp3ppp/1qn1p3/2pp4/3P1B2/2N1PN2/PPP2PPP/R2QKB1R w KQkq - 0 6',san:'Ng5',pv:['a6'],pv0:['Nb5','cxd4','Nc7+','Kd8','Nxa8'],z:{k:'rate',t:'x'},dit:''});return JSON.stringify([p.mv.map(m=>m[0]),p.sc.map(s=>s.x)])}");ok('Pourquoi ? : l\'occasion manquée est jouée','Nxa8' in x and 'occasion' in x and 'undefined' not in x,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

def lien(g,sel):
    g.evaluate("()=>{Object.defineProperty(navigator,'share',{value:undefined,configurable:true});Object.defineProperty(navigator,'clipboard',{value:{writeText:async u=>{window.LIEN=u}},configurable:true});window.LIEN=''}")
    g.locator(sel).click();g.wait_for_timeout(500);u=g.evaluate('LIEN');return u[u.index('#')+1:] if '#' in u else ''
TX=lambda g,s='#list':re.sub(r'\s+',' ',g.locator(s).inner_text())
OKPB="()=>{const p=X.ev('PUZZLES').find(p=>'p-'+p.i==location.hash.slice(1));return p}"

@point(425)
def p425():
    """le bot suivant, la premiere victoire, la lecon rappelee, les pieces donnees"""
    g=ouvre();partie(g,'pepin','e4 e5 Bc4 Nc6 Qh5 a6'.split());joue(g,'h5','f7');attend(g,'Gagné');t=plein(g);ok('victoire : Roque provoque','Roque t\'attend' in t and 'échauffement' in t,t[:200])
    ok('  succès de la première victoire',g.evaluate("X.ev('suEtat')('victoire')[0]")==1 and g.evaluate("X.P.su&&X.P.su.victoire!==undefined"),g.evaluate("JSON.stringify(X.P.su||0)"))
    g.wait_for_timeout(5000)
    for _ in range(4):
        if not g.locator('#sua').count():break
        print('    ',TX(g,'#sua')[:80]);g.locator('#sua button').last.click();g.wait_for_timeout(1500)
    g.evaluate("location.hash='jouer'");g.wait_for_timeout(300);g.evaluate("()=>{X.P.bw={};X.P.game={b:'pepin',me:'w',m:'e4 e5 Bc4 Nc6 Qh5 a6'.split(' ')};X.save();location.hash='partie'}");g.wait_for_timeout(1500);joue(g,'h5','f7');attend(g,'Gagné');g.wait_for_timeout(800);B=g.locator('#ctl button').all_inner_texts();ok('  le bouton porte son nom','Contre Roque' in B and B[-1]=='Voir le bilan',B)
    while g.locator('#sua').count():g.locator('#sua button').last.click();g.wait_for_timeout(1500)
    if not g.locator('#ajn').is_visible():plein(g,'#ajn')
    g.locator('#ajn').click();g.wait_for_timeout(700);ok('  la partie contre Roque démarre',g.evaluate("X.P.game.b")=='roque' and g.evaluate("X.P.game.m.length")<2);ok('  sans erreur',not g.er,g.er[:1])
    va(g,'jouer');ok('échelle : Pépin coché, Roque ensuite',g.locator('.aje .ok').count()==1 and 'Roque' in g.locator('.aje .nx').inner_text(),TX(g,'.aje'));g.close()
    g=ouvre(bw={'pepin':1});ok('déjà une victoire : succès donné en silence',g.evaluate("X.P.su===undefined||X.P.su.victoire===''"));g.close()
    g=ouvre(lc={'t':'Avant de bouger ta dame, vérifie.','b':'roque','j':'2026-12-30'});partie(g,'dia',[]);t=TX(g,'#panel');ok('la leçon est rappelée au début','La dernière fois : avant de bouger ta dame' in t,t[:150]);joue(g,'e2','e4');g.wait_for_timeout(3500);ok('  puis elle disparaît','La dernière fois' not in TX(g,'#panel'));ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();M='e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 d5 exd5 Nxd4 Qa4+ Bd7 Qa5 Bb6 Qa3 Nc2+ Ke2 Nxa3 Nxa3 e4 Nd4 Bg4+'.split();G=[{'l':900,'f':'r1bqk2r/ppp2ppp/5n2/2bP4/2Bn4/2P2N2/PP3PPP/RNBQK2R w KQkq - 0 8','y':'Qa4+','b':'cxd4','x':'Bd7','n':12,'t':2,'d':1}]
    partie(g,'roque',M,G=G,tp=[[8,9],[10,12],[12,2],[14,11],[16,10],[18,9]]);g.locator('#ctl button',has_text='Abandonner').click();g.wait_for_timeout(200);g.locator('#ctl button',has_text='Sûr').click();t=plein(g,'.bfn');ok('bilan : trop vite, avec les temps','Tu as joué trop vite : ta grosse faute en 2 s, tes autres coups en 10 s' in t,t[-420:]);ok('  pièces données comptées','1 pièce donnée' in t and g.evaluate("X.P.pz.length")==1);ok('  la leçon est gardée',bool(g.evaluate("X.P.lc&&X.P.lc.t")),g.evaluate("X.P.lc"));ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(426)
def p426():
    """sa menace, les cinquante coups, une position a moi, prouve-le"""
    g=ouvre();m=g.evaluate("()=>[['mat','rnb1kbnr/pppp1ppp/8/4p3/6Pq/5P2/PPPPP2P/RNBQKBNR b KQkq - 0 1'],['mat','r1bqkbnr/pppp1ppp/2n5/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 3 3'],['prise','r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 0 1'],['fourchette','r3k2r/ppp2ppp/8/3N4/8/8/PPP2PPP/4K3 b - - 0 1'],['','rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1']].map(([k,f])=>{const m=X.ev('ajMenace')(f);return[k,m&&m.k,m&&m.t,m&&m.a]})")
    ok('mat du berger annoncé',m[1][1]=='mat' and 'Dxf7' in m[1][2],m[1]);ok('fourchette annoncée',m[3][1]=='fourchette' and 'Cxc7' in m[3][2],m[3]);ok('au départ, rien',m[4][1] is None,m[4])
    partie(g,'roque','e4 e5 Nf3 Nc6 Bc4 Nd4 a3 Nxf3+ Qxf3 Qh4'.split());b=g.locator('#mna');ok('bouton de menace',b.count()==1);b.click();g.wait_for_timeout(200);t1=TX(g,'#mna');b.click();g.wait_for_timeout(200);t2=TX(g,'#mna');ok('  premier appui : où regarder ; second : la réponse',('Regarde' in t1 and 'menace' in t2 or 'peut prendre' in t2) or 'ni mat en un coup' in t1,[t1,t2]);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    F=lambda x:g.evaluate("x=>X.ev('ajFen')(x)",x)
    g=ouvre();ok('position : deux rois, camp en échec, texte faux',F('8/8/8/8/8/8/8/K7 w')[0] is None and 'échec' in F('4k3/8/8/8/8/8/8/K3R3 w - - 0 1')[1] and F('bonjour')[0] is None and F('4k3/8/8/8/8/8/P7/4K3 w KQkq - 0 1')[0]=='4k3/8/8/8/8/8/P7/4K3 w - - 0 1',F('4k3/8/8/8/8/8/8/K3R3 w - - 0 1'))
    va(g,'poser');g.locator('#ctl button',has_text='Coller').click();g.locator('#pof').fill('4k3/8/8/8/8/8/P7/4K3 b - - 60 80');g.locator('#ctl .pri').click();g.wait_for_timeout(300);g.locator('#pom [data-c=b]').click();g.locator('#pob').select_option('roque');g.locator('#ctl .pri').click();g.wait_for_timeout(900);t=TX(g,'#panel');ok('je commence avec les noirs, et le compteur est là','30 sur 50' in t,t[:200])
    joue(g,'e8','e7');g.wait_for_timeout(5000);n=g.evaluate("X.P.game.m.length");ok('  le bot répond',n==2,n);g.evaluate("location.hash='jouer'");g.wait_for_timeout(500);va(g,'partie',900);ok('  la partie reprend après un détour',g.evaluate("X.P.game.m.length")==2 and g.evaluate("X.B.g.get('e7')&&X.B.g.get('e7').type")=='k');ok('  rechargée, la sauvegarde est valide',bool(g.evaluate("()=>{const R=JSON.parse(JSON.stringify(X.P));X.ev('propre')(R);return R.game&&R.game.f0}")))
    g.locator('#ctl button',has_text='Reprendre').click();g.wait_for_timeout(500);ok('  reprendre rend mon coup',g.evaluate("X.P.game.m.length")==0);g.locator('#ctl button',has_text='Abandonner').click();g.wait_for_timeout(200);g.locator('#ctl button',has_text='Sûr').click();g.wait_for_timeout(1500);B=g.locator('#ctl button').all_inner_texts();ok('  à la fin : rejouer ou autre position',B==['Terminer','Autre position','Rejouer'],B);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre();g.evaluate("()=>{X.P.game={b:'roque',me:'w',m:['e4','e5','Nf3','Nc6']};X.save();X.ev('ajJoue')('8/8/8/8/4k3/8/3QK3/8 w - - 0 1','w','stockfish',{pr:1})}");g.wait_for_timeout(900);ok('prouve-le : consigne et partie d\'avant gardée','Prouve-le' in TX(g,'#panel') and 'mise de côté' in TX(g,'body'),TX(g,'#panel')[:120]);g.get_by_text('Annuler').last.click();g.wait_for_timeout(700);ok('  elle revient',g.evaluate("X.P.game.b")=='roque' and g.evaluate("X.P.game.m.length")==4);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(427)
def p427():
    """la course par lien"""
    g=ouvre();g.wait_for_function("X.ev('ready')");L=g.evaluate("()=>{const s=()=>X.ev('coSuite')('abc123',400,X.ev('PUZZLES').filter(X.ev('coBon')));const a=s(),b=s();return[[0,1,2,3,4,5].map(i=>a(i).k),[0,1,2,3,4,5].map(i=>b(i).k)]}");ok('même graine, mêmes problèmes',L[0]==L[1] and len(set(L[0]))==6,L[0])
    u=g.evaluate("()=>X.ev('coLien')(['abc123','s',4,400],'Lea')");u=u[u.index('#')+1:];va(g,u);t=TX(g);ok('le défi annonce le score','Lea a fait 4' in t,t[:160]);g.locator('#cob1').click();g.wait_for_timeout(1500)
    k=lambda:g.evaluate("()=>{const f=X.B.g.fen().split(' ')[0];const p=X.ev('PUZZLES').find(p=>p.k&&p.start&&p.start.split(' ')[0]==f);return p&&p.k}");k1=k();ok('  mêmes problèmes que lui',k1==L[0][0],[k1,L[0][0]])
    for _ in range(3):
        p=g.evaluate("()=>{const c=X.B.g,f=c.fen().split(' ')[0],p=X.ev('PUZZLES').find(p=>p.start&&p.start.split(' ')[0]==f),b=X.ev('mk')(new X.Chess(p.start),p.mv[0][0]);const s=c.moves({verbose:true}).find(m=>m.san!=b.san&&!/[#=]/.test(m.san)&&m.piece!='k'&&!(p.alt||[]).includes(m.san));return[s.from,s.to]}");joue(g,*p);g.wait_for_timeout(1600)
        if g.locator('#ctl .pri').count():g.locator('#ctl .pri').click();g.wait_for_timeout(900)
    g.wait_for_timeout(800);t=TX(g);ok('  la fin compare','garde la main' in t or 'Tu bats' in t or 'Égalité' in t,t[:200]);ok('  un seul essai compte',g.evaluate("X.P.co.df[0][0]")=='abc123',g.evaluate("X.P.co"));va(g,'jour');va(g,u);ok('  le lien rouvert compare, sans rejouer',g.locator('#cob1').count()==0 and 'contre' in TX(g),TX(g)[:120]);ok('  sauvegarde valide',bool(g.evaluate("()=>{const R=JSON.parse(JSON.stringify(X.P));X.ev('propre')(R);return R.co&&R.co.df}")));ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre()
    for h in('bats-xx','coup-eyJ2IjoxfQ','faire-eyJ2IjoxfQ','note-zzzz','bilan-eyJ2IjoxfQ','pote-zz','devoir-zz'):
        va(g,h,400);ok('lien abîmé : '+h,not g.er and len(TX(g,'body'))>40,g.er[:1])
    g.close()

@point(428)
def p428():
    """un coup par lien, entre deux telephones ; a deux sur le meme"""
    a=ouvre();b=ouvre();va(a,'pote');a.locator('#pon').click();a.wait_for_timeout(700);joue(a,'e2','e4');a.wait_for_timeout(300);a.locator('#ajn1').fill('Tom');u=lien(a,'#ctl .pri');ok('le lien est fait',u.startswith('coup-'),u[:20]);t=TX(a,'#panel');ok('  j\'attends sa réponse','C\'est à lui' in t,t[:120])
    va(b,u,900);t=TX(b,'#panel');ok('il reçoit la partie, avec les noirs','Tom a joué e4' in t and b.evaluate('X.B.flip'),t[:120]);joue(b,'e7','e5');b.wait_for_timeout(300);u2=lien(b,'#ctl .pri');va(a,u2,900);t=TX(a,'#panel');ok('sa réponse arrive dans ma partie','a joué e5' in t and len(a.evaluate("Object.keys(X.P.pot)"))==1,t[:120])
    joue(a,'g1','f3');a.wait_for_timeout(200);a.locator('#ctl button',has_text='Changer').click();a.wait_for_timeout(200);joue(a,'f1','c4');a.wait_for_timeout(200);lien(a,'#ctl .pri');ok('  on peut changer avant d\'envoyer',list(a.evaluate("X.P.pot").values())[0]['m']=='e4 e5 Bc4');va(a,'jour');va(a,u2,700);ok('  un vieux lien ne fait pas reculer la partie',list(a.evaluate("X.P.pot").values())[0]['m']=='e4 e5 Bc4')
    i=list(a.evaluate("X.P.pot"))[0];x=a.evaluate("i=>X.ev('ajU')('coup',{v:1,i,m:'d4 d5'})",i);va(a,x[x.index('#')+1:],700);ok('  un lien qui ne suit pas : on choisit','ne suit pas' in TX(a),TX(a)[:120]);ok('  sauvegarde valide',a.evaluate("()=>{const R=JSON.parse(JSON.stringify(X.P));X.ev('propre')(R);return Object.keys(R.pot||{}).length}")==1);ok('  sans erreur',not a.er and not b.er,(a.er+b.er)[:1]);b.close();a.close()
    g=ouvre();va(g,'duo');joue(g,'f2','f3');g.wait_for_timeout(200);joue(g,'e7','e5');g.wait_for_timeout(200);va(g,'jour');va(g,'duo');ok('à deux : la partie reste là',g.evaluate("X.P.duo.m.join(' ')")=='f3 e5');joue(g,'g2','g4');g.wait_for_timeout(200);joue(g,'d8','h4');g.wait_for_timeout(300);t=TX(g,'#panel');ok('  mat, les noirs gagnent','Les noirs gagnent' in t,t);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(429)
def p429():
    """le devoir : le coach envoie, l'eleve repond, le score revient ; et le bilan de la semaine"""
    c=ouvre();c.wait_for_function("X.ev('ready')");va(c,'devoirs');c.locator('#dvg').click();c.wait_for_timeout(900);u=c.evaluate('location.hash')[8:];D=c.evaluate("X.P.dv")[u];ok('dix positions préparées',len(D['l'])==10 and len(set(D['l']))==10,D['t'])
    va(c,'devoirs');c.locator('#dvs [data-s=p]').click();c.locator('#dvx').fill('6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1 ; Te8\n6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1');c.locator('#dvg').click();c.wait_for_timeout(4000);h=c.evaluate('location.hash')[1:];ok('mes positions, bon coup donné ou cherché',h.startswith('devoir-') and [x[1] for x in c.evaluate("X.P.dv")[h[7:]]['l']]==['Re8#','Rd8#'],TX(c)[:200]);l=lien(c,'#dvl')
    e=ouvre();e.wait_for_function("X.ev('ready')");va(e,l,900);ok('l\'élève voit le devoir','2 positions' in TX(e),TX(e)[:120]);e.locator('#dvd').click();e.wait_for_timeout(800);joue(e,'e1','e8');e.wait_for_timeout(900);ok('  bon coup',e.evaluate("Object.values(X.P.dve)[0].r")==[1],TX(e,'#panel'));e.locator('#ctl .pri').click();e.wait_for_timeout(700);joue(e,'g1','f1');e.wait_for_timeout(900);ok('  mauvais coup : compté raté',e.evaluate("Object.values(X.P.dve)[0].r")==[1,0],TX(e,'#panel'))
    va(e,'jour');va(e,l,900);ok('  à la fin, le score','1 sur 2' in TX(e),TX(e)[:120]);e.locator('#ajn1').fill('Lea');n=lien(e,'#dvr');va(c,n,900);t=TX(c);ok('le coach reçoit le score','Lea : 1 sur 2' in t and 'Position 2' in t,t[:200]);va(c,'jour');va(c,n,600);ok('  rangé une seule fois',len(c.evaluate("X.P.dv")[h[7:]]['res'])==1);ok('  sauvegardes valides',c.evaluate("()=>{const R=JSON.parse(JSON.stringify(X.P));X.ev('propre')(R);return Object.keys(R.dv||{}).length}")==2 and bool(e.evaluate("()=>{const R=JSON.parse(JSON.stringify(X.P));X.ev('propre')(R);return R.dve}")));ok('  sans erreur',not c.er and not e.er,(c.er+e.er)[:1]);e.close()
    c.evaluate("()=>{const j=X.ev('jJour')();X.P.pz=[[j,'roque',2],[j,'dia',1]];X.save();for(let i=0;i<3;i++)X.ev('journal')('partie_finie',{resultat:'gagne'})}");va(c,'bilan',800);t=TX(c);ok('bilan de la semaine','1,5 par partie' in t and '3 gagnées' in t,t[:300]);k=lien(c,'#bils');va(c,k,700);ok('  le lien montre les mêmes chiffres','1,5 par partie' in TX(c) and 'Sa semaine' in TX(c),TX(c)[:200]);ok('  sans erreur',not c.er,c.er[:1]);c.close()

@point(430)
def p430():
    """une seule partie collee ; occasions manquees ; mais il y a mieux"""
    g=ouvre();N=lambda t:g.evaluate("t=>X.ev('ajPgn')(t)",t);x=N('[White "A"]\n[Black "B"]\n[Result "0-1"]\n\n1. e4 {bien} e5 2. Nf3 (2. f4 exf4 (2... d5)) 2... Nc6 3. Bc4! $1 Bc5 4. O-O Nf6 5. d3 d6 0-1');ok('PGN avec commentaires et variantes',x[0] and x[0]['m']=='e4 e5 Nf3 Nc6 Bc4 Bc5 O-O Nf6 d3 d6' and x[0]['r']=='0-1' and x[0]['b']=='B',x);x=N('1. e4 e5 2. Cf3 Cc6 3. Fc4 Fc5 4. 0-0 Cf6 5. d3 d6');ok('  notation française',bool(x[0]),x);ok('  texte faux : dit où',"coup 3" in N('1. e4 e5 2. Nf3 Nc6 3. Qh8 a6')[1] and 'Je ne trouve pas' in N('salut')[1])
    va(g,'importer');g.locator('#pgn').fill('1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5 4. O-O Nf6 5. d3 d6 6. Nxe5 dxe5 7. a3 O-O 8. Qg4 Nxg4 0-1');g.locator('#pga').click()
    try:g.locator('text=Partie lue').wait_for(timeout=40000)
    except Exception:pass
    t=TX(g);ok('partie analysée sans pseudo','Partie lue : ' in t and 'à rejouer' in t,t[:120]);g.locator('#ip .act').first.click();g.wait_for_timeout(1200);ok('  mes erreurs se rejouent',g.evaluate('location.hash').startswith('#derniere') and len(TX(g,'body'))>60,g.evaluate('location.hash'));ok('  sans erreur',not g.er,g.er[:1]);g.close()
    E=[{'f':'r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5Q2/PPPP1PPP/RNB1K1NR w KQkq - 0 1','y':'a3','b':'Qxf7#','x':'d6','c':'Occasion manquée','o':'Roque','i':'abc12345'},{'f':'r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5Q2/PPPP1PPP/RNB1K1NR w KQkq - 0 1','y':'a3','b':'Qxf7#','x':'d6','c':'Mat non vu','o':'Roque','i':'abc12346'}]
    g=ouvre(err=E);va(g,'reviser');g.locator('#ajoc').click();g.wait_for_timeout(900);ok('occasions manquées : seulement elles',g.evaluate("X.A.rvn")==1 and 'abc12345' in g.evaluate('location.hash'),g.evaluate('location.hash'));ok('  sans erreur',not g.er,g.er[:1])
    m=g.evaluate("()=>{const f='r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5Q2/PPPP1PPP/RNB1K1NR w KQkq - 0 1',j=new X.Chess(f).move('Nh3');return[X.ev('ajMieux')(f,j,'Nc3',10),X.ev('ajMieux')(f,j,'Nc3',80),X.ev('ajMieux')(f,j,'Nh3',80)]}");ok('bon, mais il y a mieux','se valent' in m[0] and 'encore mieux' in m[1] and m[2]=='',m);g.close()

GROS="""([np,nv,ne])=>{const P=X.P,Z=X.ev('PUZZLES'),j=X.ev('jJour')();P.p={};P.o={};P.sr={};P.err=[];const now=Date.now();Z.slice(0,np).forEach((p,i)=>{P.p[p.k]=1;if(i%4==0)P.sr['p:'+p.k]={b:i%5,d:now+i*977131}});let n=0;for(const o of X.ev('OPENINGS'))o.vars.forEach((v,i)=>{if(n++<nv){P.o[o.id+'-'+i]=2;P.sr['o:'+o.id+'-'+i]={b:n%5,d:now+n*1871131}}});
const E=X.ev('EPR');for(let i=0;i<ne;i++){const f=E[i%E.length][0]+' - 0 1',c=new X.Chess(f),m=c.moves();if(m.length<3)continue;P.err.push({f,y:m[0],b:m[1],x:'a6',o:'Tonton Roque',c:'Pièce laissée en prise',i:(now-i*1e7).toString(36)+'ab'})}P.xp=4000+np*8;P.lvl=1;P.ps='Tom';P.game={b:'dia',me:'w',m:['e4','e5']};P.fi=[];for(let i=0;i<8;i++)P.fi.push({m:'e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 exd4 cxd4 Bb4+ Nc3 Nxe4 O-O Bxc3 d5 Bf6 Re1 Ne7 Rxe4 d6',o:'Roque',r:'w',me:'w',d:j,p:80});X.save();return JSON.stringify(P).length}"""

@point(431)
def p431():
    """changer d'appareil par lien"""
    def neuf(h,**k):
        c=BR.new_context(viewport={'width':390,'height':844},has_touch=True,service_workers='block',**k);g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.route(re.compile('^'+re.escape(U)+r'(index\.html)?(#.*)?$'),lambda r:r.fulfill(body=PAGE,content_type='text/html'));g.goto(U+h);g.wait_for_timeout(2500);return g
    ET="()=>{const P=X.P,sr={};for(const k in P.sr)sr[k]=[P.sr[k].b,Math.floor(P.sr[k].d/36e5)];return JSON.stringify([P.xp,P.lvl,Object.keys(P.p).sort(),Object.entries(P.o).sort(),Object.entries(sr).sort()])}"
    a=ouvre();a.wait_for_function("X.ev('ready')")
    for t in([300,40,25],[2500,250,60]):
        a.evaluate(GROS,t);a.evaluate("()=>{X.P.su={};for(const i of X.ev('suTous')())X.P.su[i]='';X.save()}");va(a,'jour',300);va(a,'sauvegarde');u=lien(a,'#bl');ok(f'{t[0]} problèmes résolus : le lien se fait',u.startswith('reprise-') and 'Lien copié' in TX(a),[len(u),TX(a)[-200:-120]])
        b=neuf('#'+u);x=TX(b);ok('  appareil neuf : tout revient sans rien demander','Te revoilà' in x and b.evaluate('location.hash')=='#retrouve',x[:120]);ok('  niveau, problèmes, variantes et révisions identiques',b.evaluate(ET)==a.evaluate(ET));ok('  les gaffes récentes sont là',b.evaluate("X.P.err.length")==min(30,a.evaluate("X.P.err.length")),b.evaluate("X.P.err.length"))
        if t[0]==300:
            b.locator('#rc').click();b.wait_for_timeout(700);ok('  Continuer mène à l\'accueil, sans présentation',b.locator('#ob').count()==0 and b.evaluate("location.hash")=='#ouvertures');ok('  sans erreur',not b.er,b.er[:1])
        b.close()
    old=a.evaluate("async()=>{const{imp,em,cx,dp,ps,...Q}=X.P;return X.ev('b64')(await X.ev('zip')(new TextEncoder().encode(JSON.stringify({v:1,p:Q})),1)).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')}");b=neuf('#reprise-'+old);ok('un lien d\'avant marche encore','Te revoilà' in TX(b) and b.evaluate(ET)==a.evaluate(ET));b.locator('#ra').click();b.wait_for_timeout(300);ok('  annuler remet à zéro',b.evaluate("Object.keys(X.P.p).length")==0);b.close()
    b=neuf('');b.locator('#obj').wait_for(timeout=9000);b.locator('#obj').click();b.wait_for_timeout(800);ok('nouveau : « J\'ai déjà une progression »','ancien appareil' in TX(b) and b.locator('#ob').count()==0,TX(b)[:80])
    b.evaluate("t=>{Object.defineProperty(navigator,'clipboard',{value:{readText:async()=>t},configurable:true})}",'Ma progression : '+U+'#'+u+' à plus');b.locator('#cpc').click();b.wait_for_timeout(1500);ok('  un appui sur « Coller » suffit, même avec du texte autour','Te revoilà' in TX(b) and b.evaluate(ET)==a.evaluate(ET),TX(b)[:80]);ok('  sans erreur',not b.er,b.er[:1]);b.close()
    b=neuf('');b.locator('#obj').click();b.wait_for_timeout(600);b.locator('#cpr').click();b.wait_for_timeout(700);ok('  Retour : la présentation revient',b.locator('#ob').count()==1);b.close()
    b=ouvre();va(b,'sauvegarde');b.evaluate("()=>Object.defineProperty(navigator,'clipboard',{value:{readText:async()=>{throw 1}},configurable:true})");b.locator('#cpc').click();b.wait_for_timeout(200);b.locator('#cpt').fill('#'+u[:900]);b.wait_for_timeout(500);ok('lien coupé : dit clairement','coupé' in TX(b) and b.evaluate("X.P.xp")==900,TX(b)[-160:])
    b.locator('#cpt').fill('#'+u[:3000]+'\n'+u[3000:]);b.wait_for_timeout(1200);ok('  collé avec un retour à la ligne : lu tout seul, et il demande avant de mélanger','Tout réunir' in TX(b),TX(b)[:120]);b.locator('#ry').click();b.wait_for_timeout(500);ok('  réuni','problèmes résolus' in TX(b) and b.evaluate("X.P.o['italienne-0']")>=1);b.locator('#ra').click();b.wait_for_timeout(200);ok('  annuler rend l\'ancienne',b.evaluate("X.P.xp")==900);ok('  sans erreur',not b.er,b.er[:1])
    x=b.evaluate("async()=>{const z=async p=>X.ev('b64')(await X.ev('zip')(new TextEncoder().encode(JSON.stringify({v:2,p})),1));const R=[];for(const p of[{xp:50,zp:'<img<abcde',zs:[1,'zzzz.9.9']},{xp:5,zp:7,sr:3},{zp:'__proto__x',zs:'x',p:[]}])try{R.push(await X.ev('lireRep')(await z(p)))}catch(e){R.push('refus')}return JSON.stringify(R)}");ok('lien trafiqué : rien d\'inattendu n\'entre','<' not in x and '__proto__' not in x,x[:200]);b.close();a.close()

@point(432)
def p432():
    """fluidite : pieces par la carte graphique, son pret, lexique toujours la"""
    g=ouvre();g.evaluate("localStorage.anim='1'");g.reload();g.wait_for_timeout(5500);partie(g,'dia','e4 e5 Nf3 Nc6'.split());x=g.evaluate("()=>{const e=X.B.ps?X.B.ps.f1.e:null;return[e.style.translate,e.style.left]}");ok('une pièce est placée par translate',x[0]=='500% 700%',x)
    t=g.evaluate("()=>{const e=X.B.ps.f1.e;e.getBoundingClientRect();X.B.put(e,'c4');return e.getAnimations().map(a=>a.transitionProperty)}");ok('  elle glisse sans refaire la mise en page',t==['translate'],t);g.evaluate("X.B.put(X.B.ps.f1.e,'f1')");g.wait_for_timeout(400)
    b=g.locator('#board').bounding_box();q=b['width']/8;g.mouse.move(b['x']+5.5*q,b['y']+7.5*q);g.mouse.down();g.mouse.move(b['x']+2.5*q,b['y']+4.5*q,steps=5);r=g.evaluate("()=>{const e=document.querySelector('.pc.drag').getBoundingClientRect(),b=document.querySelector('#board').getBoundingClientRect();return[(e.x+e.width/2-b.x)/b.width*8,(e.y+e.height/2-b.y)/b.height*8]}");ok('  elle suit le doigt',abs(r[0]-2.5)<.1 and abs(r[1]-4.5)<.1,r);g.mouse.up();g.wait_for_timeout(1500);ok('  et le coup est joué',g.evaluate("X.P.game.m[4]")=='Bc4')
    ok('le son est prêt après un geste',g.evaluate("()=>!!X.ev('SE')"));ok('  les mots restent soulignés',g.locator('#panel .mot').count()>0);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(433)
def p433():
    """phrases : claires, et vraies"""
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(1000);sp=lambda t:re.sub('<[^>]*>','',t)
    N=lambda f,w,b,o={}:sp(g.evaluate("async([f,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(f),new X.Chess(f).move(w),b,o);return R.t||''}",[f,w,b,o]))
    E=lambda f,a,b,my=True:g.evaluate("([f,a,b,my])=>X.ev('expl')(f,{from:a,to:b,promotion:'q'},my)",[f,a,b,my])
    F='r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4';L=[N(F,'Nxe5','c3',{'large':60}) for _ in range(4)];ok('jamais « tu gagnais un pion » dans une position égale',all('gagnais' not in x and 'avantage' not in x and ('égale' in x or 'bonne position' in x) for x in L),L)
    x=L[0];ok('  une seule phrase pour le coup tentant','est tentant, mais il répond Cxe5' in x and 'reprend et prend' not in x,x)
    x=N('r1bqk2r/pp1pnppp/2n1p3/1Bb3N1/4P3/2N5/PP3PPP/R1BQ1RK1 b kq - 5 8','Bxf2+','Ng6');ok('la pièce perdue est celle qu\'on voit partir',re.search('(perds|prend) ton fou',x) and 'cavalier' not in x.split('Avec')[0],x)
    t=g.evaluate("X.ev('perduTxt')({p:['q','b'],c:['p','q']})+X.ev('perduTxt')({p:['q'],c:['p','p']})");ok('les pièces égales s\'annulent, les pions se comptent',t=='Tu perds finalement ton fou contre un pion.Tu perds ta dame contre deux pions.',t)
    t=E('rnbqkbnr/ppp1pppp/8/3p4/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 2','e4','d5');ok('on sait à qui est la pièce','Tu prends son pion' in t and 'il peut reprendre' in t,t);t=E('rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2','b8','c6',False);ok('  la sienne aussi','son pion' in t and ' le pion' not in t,t)
    ok('aucune phrase ne dit « l\'autre » pour l\'adversaire',not re.search("[Ll].?'autre (peut|pouvait|menace|te |prend |le prend)",g.evaluate("''+X.ev('cause')+X.ev('expl')+X.ev('pourquoiNon')")));ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(434)
def p434():
    """le bilan : une phrase sous le plateau, sans rien a faire defiler ; le reste en pleine page"""
    M='e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 exd4 cxd4 Bb4+ Nc3 Nxe4 O-O Bxc3 bxc3 d5 Ba3 dxc4 Re1 f5 Nd2 Kf7 Nxe4 fxe4 Rxe4 Qf6 Qh5+ g6 Qd5+ Be6'.split()
    P="()=>{const p=document.querySelector('#panel'),b=document.querySelector('#board');return[p.scrollHeight-p.clientHeight,p.scrollWidth-p.clientWidth,b.offsetHeight,p.clientHeight]}";bt=lambda g:g.locator('#ctl button').all_inner_texts()
    for w,h in((360,640),(390,844),(1280,800),(740,360)):
        g=ouvre(w,h,lvl=1,el=1000);partie(g,'roque',M)
        for x in('Abandonner','Sûr'):g.locator('#ctl button',has_text=x).click();g.wait_for_timeout(200)
        try:g.wait_for_selector('.bfc',timeout=40000,state='attached')
        except Exception:pass
        g.wait_for_timeout(300);n=f'{w}x{h} : ';d=g.evaluate(P);t=g.locator('#panel').inner_text();ok(n+'tout tient sous le plateau',d[0]<=(0 if h>400 else 40) and d[1]<=0 and d[2]>0,d);ok('  une phrase, pas de détail',len(t)<170 and 'retenir' not in t,t);ok('  le bilan est le bouton principal',bt(g)==['Terminer','Revanche','Voir le bilan'],bt(g))
        t=plein(g);d=g.evaluate(P);seul=h>w or h<400;ok('  en grand : le plateau laisse la place',(d[2]==0)==seul and d[1]<=0,d);ok('  tout y est',all(x in t for x in('À retenir','coup ','bons coups','pièce donnée','Voir le film','Créer un défi')),t[:300]);ok('  un échiquier par moment',g.locator('.bfc>svg').count()==g.locator('.bfc').count()>0 and g.locator('.bfc>svg g path').count()>0);ok('  Trouve mieux',bt(g)[-1]=='Trouve mieux',bt(g))
        k=g.evaluate("()=>{const s=document.querySelector('.bic svg').getBoundingClientRect().top;const D=document.querySelector('.bic svg path:last-child').getAttribute('d').slice(1).split('L').map(x=>x.split(' ').map(Number));return Math.max(...[...document.querySelectorAll('.bic>b')].map(b=>{const r=b.getBoundingClientRect(),x=parseFloat(b.style.left)*3.2,p=D.reduce((a,q)=>Math.abs(q[0]-x)<Math.abs(a[0]-x)?q:a);return Math.abs(r.top+r.height/2-s-p[1])}))}");ok('  les points sont sur la courbe',k<2,k)
        g.locator('#bk').click();g.wait_for_timeout(300);d=g.evaluate(P);ok('  ‹ rend le plateau',d[2]>0 and bt(g)[-1]=='Voir le bilan' and g.evaluate('location.hash')=='#partie',d)
        g.locator('#ctl .pri').click();g.wait_for_timeout(300);g.locator('#ctl .pri').click();g.wait_for_timeout(900);ok('  Trouve mieux ouvre le moment, avec son plateau',g.evaluate('location.hash')=='#moment' and g.evaluate(P)[2]>0);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(435)
def p435():
    """tour 7 : menaces de promotion, gain imaginaire, sacrifice gagnant, coup qui donne une piece, compte des pieces"""
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(800);sp=lambda h:re.sub('<.*?>','',h or '').replace('\u00a0',' ')
    M=lambda f:sp(g.evaluate("f=>{const m=X.ev('ajMenace')(f);return m?m.t:''}",f))
    t=M('6k1/5ppp/8/8/8/8/p4PPP/6K1 w - - 0 2');ok('un pion qui va à dame est une menace','a1=D' in t,t)
    t=M('6k1/5ppp/8/8/8/8/p4PPP/5RK1 w - - 0 2');ok('  même si je peux la prendre','peut se transformer en dame, en a1' in t and 'garde bien' in t,t)
    t=M('rnbqk2r/1pp1Pppp/p4n2/2b5/P7/3P1N2/1PP1NPPP/R2QKB1R b KQkq - 0 10');ok('  en prenant une pièce','exd8=D' in t and 'ta dame' in t,t)
    t=M('4k3/8/8/8/8/8/4P3/4K3 w - - 0 1');ok('  rien à voir : rien d\'inventé',t=='',t)
    ok('  « rien » dit ce qui a été regardé','Rien de direct' not in PAGE_JS() and 'Regarde quand même ses échecs' in PAGE_JS())
    J="""async()=>{const F='rnbqk2r/ppp2ppp/8/3Pp3/2BP2n1/5N2/PPPK1PPP/RN1Q3R b kq - 2 9',O=[];for(let i=0;i<8;i++){const g=new X.Chess(F),m=g.move('h6'),j=await X.ev('coJuge')(F,m);O.push(X.ev('cause')(F,'h6',j.ck.m,j.ck.s,new X.Chess(F).move(j.c0.m).san,{grave:1,pv:j.ck.pv,pv0:j.c0.pv,l:j.c0.s+j.ck.s}).t)}return O}"""
    L=[sp(x) for x in g.evaluate(J)];n=sum('gagner une tour' in x for x in L);ok('plus de tour imaginaire (au plus 1 lecture sur 8)',n<=1,L)
    c=lambda s:g.evaluate("s=>{const e=X.ev('cpErr')(s.split(' '),'w');return e&&e.d}",s)
    x=c('e4 e5 Nf3 d6 Bc4 Bg4 Nc3 h6 Nxe5 Bxd1 Bxf7+ Ke7 Nd5#');ok('le mat de Légal n\'est pas une dame perdue',x is None,x)
    x=c('e4 e5 Qh5 Nc6 Qxf7+ Kxf7 Nf3 Nf6 Nc3 Bc5 Nxe5+ Nxe5');ok('  une vraie dame donnée, si',x and 'dame' in x,x)
    N=lambda f,w,b,o:sp(g.evaluate("async([f,w,b,o])=>{const R=await X.ev('pourquoiNon')(new X.Chess(f),new X.Chess(f).move(w),b,o);return R.egal?'EGAL':R.t||'?'}",[f,w,b,o]))
    L=[N('r1bqk2r/ppppbppp/5n2/4n1N1/2B1Pp2/2N5/PPPP2PP/R1BQK2R w KQkq - 4 7','Bxf7+','Be2',{'large':70,'jeu':1}) for _ in range(5)];ok('donner son fou n\'est jamais accepté',all('ton fou' in x for x in L),L)
    L=[N('rnbqkbnr/pp2pppp/3p4/8/3NP3/8/PPP2PPP/RNBQKB1R b KQkq - 0 4','e5','Nf6',{'large':70,'ouv':1}) for _ in range(5)];ok('sicilienne 4…e5 : toujours le même avis',all(x=='EGAL' for x in L),L)
    b=g.evaluate("()=>{const f='rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2';return X.ev('pqBot')({z:{k:'rate',t:'x'},f,san:'a6',pv0:['Nc6','Bb5','a6','Ba4','Nf6']}).sc.map(s=>s.x)}");ok('la démonstration : pas de code visible, pas de phrase répétée','<b>' not in b[0] and 'l\'occasion' in b[0] and len(set(b))==len(b) and not any('idée reste' in x for x in b),b)
    n=g.evaluate("()=>{const G={m:Array(20).fill('x'),g:[{d:1}],pd1:[3,7,11]};X.P.pz=[];X.ev('ajPzMet')(G,X.ev('BOTS')[1]);return X.P.pz[0][2]}");ok('toutes les pièces données comptent',n==3,n)
    ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(436)
def p436():
    """tour 8 : fourchettes, pertes annoncees, mat rate, dame deja perdue, sacrifice qui mate, partie collee"""
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(800);sp=lambda h:re.sub('<.*?>','',h or '').replace('\u00a0',' ')
    M=lambda f:sp(g.evaluate("f=>{const m=X.ev('ajMenace')(f);return m?m.t:''}",f))
    t=M('r1bqkbnr/ppp2ppp/2n5/3pp3/8/3BPN2/PPPP1PPP/RNBQK2R w KQkq - 2 4');ok('fourchette de pion sans échec : vue','e4' in t and 'ton fou et ton cavalier' in t,t)
    t=M('r5k1/5ppp/8/8/4n3/P7/1PP3PP/1K1Q2NR w - - 0 1');ok('  de cavalier aussi','Cf2' in t and 'ta dame et ta tour' in t,t)
    ok('  position calme : aucune fausse alerte',M('r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4')=='')
    C=lambda f,s,n:[sp(x) for x in g.evaluate("""async([F,s,n])=>{const O=[];for(let i=0;i<n;i++){const g=new X.Chess(F),m=g.move(s),j=await X.ev('coJuge')(F,m);O.push(X.ev('cause')(F,m.san,j.ck.m,j.ck.s,new X.Chess(F).move(j.c0.m).san,{grave:1,pv:j.ck.pv,pv0:j.c0.pv,l:j.c0.s+j.ck.s}).t)}return O}""",[f,s,n])]
    L=C('rnbqkb1r/1pp1pppp/5n2/p2p4/4P3/3P1N2/PPP2PPP/RNBQKB1R w KQkq - 0 4','Ng5',5);ok('un cavalier qui peut reculer n\'est pas perdu',not any('perds ton cavalier' in x for x in L),L)
    L=C('r1bqkb1r/pppp1ppp/2n2n2/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 4 4','Qf3',1);ok('mat en un raté : dit en premier','Tu pouvais le mater tout de suite, avec Dxf7#' in L[0],L)
    L=C('r3kb1r/ppp1pppp/2n2n2/8/2q1P1b1/2N2Q2/PP2NPPP/R1B1K2R w KQkq - 2 8','a3',4);ok('une dame qui pouvait partir n\'était pas déjà perdue',all('déjà perdue' not in x and 'tu perds ta dame' in x for x in L),L)
    L=C('r1b1k2r/pp1p1p2/2n2n2/q3p1B1/4P3/2P5/P1P2PPP/R2QKB1R w KQkq - 1 12','Bxf6',2);ok('la prise avec échec, pas le pion en c3',all('ton roi' in x or 'tu perds ta tour' in x for x in L),L)
    L=C('rnbqkbnr/pppp1ppp/8/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2','Qg5',1)+C('rnbqkbnr/ppp1pppp/8/3p4/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2','Bh3',1);ok('  une vraie pièce donnée est toujours dite','perds ta dame' in L[0] and 'perds ton fou' in L[1],L)
    b=g.evaluate("""async()=>{const m='e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5 Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+ Nxb8 Rd8#'.split(' '),R=await X.ev('biCalcul')({m,me:'w'},'w','mat','Dia',()=>true);return R.mo.map(x=>X.ev('biDit')(R.E,x,'w','Dia')).join(' ')}""");b=sp(b);ok('le sacrifice qui mate est félicité','tu donnes ta dame, et le mat est forcé' in b and 'attention' not in b,b)
    z=g.evaluate("""async()=>{const m='e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 e5 Nf3 Bb4 Bg5 h6 Bh4 g5 Nxg5 hxg5 Bxg5 Bxc3+ bxc3 Qa5 Bxf6 Qxc3+ Ke2 Nd4+ Qxd4 Qxd4 Bxh8 Qxa1';const Z=await X.ev('analyse')([{id:'dpzz',me:'w',o:'x',d:'2026-01-01',r:'p',m}],()=>{});return Z[0].bl.map(b=>b.b)}""");ok('partie collée et perdue : les gaffes sont trouvées','Qd2' in z,z)
    n=g.evaluate("()=>X.ev('LXR').some(r=>r.test('Tonton Roque réfléchit, puis Dia la Diagonale'))||!X.ev('LXR').some(r=>r.test('fais le roque'))");ok('les noms des adversaires ne sont pas des mots à expliquer',not n);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1,el=1000);partie(g,'roque','e4 e5 Qh5 Nc6 Bc4 h6'.split());joue(g,'h5','f7');g.wait_for_timeout(1500)
    for _ in range(12):
        if 'Je relis' not in g.locator('#panel').inner_text():break
        g.wait_for_timeout(1000)
    b=g.locator('#ctl button').all_inner_texts();ok('mat du berger : pas de « Trouve mieux »','Voir le bilan' in b and not g.evaluate("!!X.A.mo"),[b,g.evaluate("JSON.stringify(X.A.mo)")]);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(437)
def p437():
    """le plan du jour suit les faiblesses vues dans les parties et les problemes ; « En prise ? » pour les petits niveaux"""
    G="""([n,oc,c,el])=>{const F=X.ev('PUZZLES').filter(p=>p.c=='fourchettes'&&p.start&&p.mv&&X.ev('pjMotif')(p.start,p.mv[0][0])=='fourchettes').slice(0,n);X.P.err=F.map((p,i)=>({i:'t'+i,f:p.start,y:new X.Chess(p.start).moves().find(s=>s!=p.mv[0][0]),b:p.mv[0][0],x:'',o:'Contre Dia',c}));X.P.oc=Array(oc).fill(['2026-12-30','fourchettes']);X.P.el=el;const q=X.ev('pjFais')();return[X.ev('pjFaibles')(),q.map(s=>s.t+':'+((X.ev('PUZZLES').find(p=>p.k==s.k)||{}).c||''))]}"""
    g=ouvre(lvl=1,el=1100)
    try:g.wait_for_function("X.ev('PUZZLES').length>500",timeout=20000)
    except Exception:pass
    f,q=g.evaluate(G,[4,1,'Occasion manquée',1100]);ok('fourchettes ratées en partie : cinq problèmes de fourchettes',q.count('pb:fourchettes')==5 and 'ep:' not in q,q);ok('  la preuve est chiffrée',f[0]['p']=='Dans tes parties : 4 ratées sur 5 occasions.',f)
    f,q=g.evaluate(G,[4,0,'Pièce laissée en prise',1100]);ok('deux faiblesses : trois exercices, puis deux',len([x for x in q if x[:2] in('pb','mn')])==5 and len(f)==2,[f,q]);ok('  niveau 1100 : pas de « En prise ? »','ep:' not in q,q)
    f,q=g.evaluate(G,[3,0,'Pièce laissée en prise',800]);ok('  niveau 800 : « En prise ? » reste','ep:' in q,q)
    f,q=g.evaluate(G,[3,9,'Occasion manquée',1100]);ok('fourchettes presque toujours trouvées : pas une faiblesse',not any(x['c']=='fourchettes' for x in f),f)
    f,q=g.evaluate(G,[1,0,'Occasion manquée',1100]);ok('une seule occasion ratée ne suffit pas',f==[],f)
    n=g.evaluate("()=>{X.P.oc=[];X.ev('pjSaisi')({m:'e4 e5 Nc3 Qf6 Nd5 a6 Nxc7+ Kd8'.split(' '),ok:[{n:6,s:'Nxc7+'}]});return X.P.oc.map(x=>x[1])}");ok('une fourchette réussie en partie est comptée',n==['fourchettes'],n)
    g.evaluate(G,[4,1,'Occasion manquée',1100]);g.evaluate('X.save()');va(g,'jouer',500);va(g,'',900);t=re.sub(r'\\s+',' ',g.locator('.pj').first.inner_text());t=t.replace('\u00a0',' ');ok('la carte nomme la faiblesse','Ton point faible du moment : fourchettes' in t and 'Fourchettes : 5 problèmes' in t,t)
    for w in(320,1280):g.set_viewport_size({'width':w,'height':700});g.wait_for_timeout(200);ok(f'  rien ne dépasse à {w}',g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    g.set_viewport_size({'width':390,'height':844});g.locator('#sea').click();g.wait_for_timeout(1500);ok('  le plan démarre',g.evaluate("location.hash").startswith('#e-') and g.evaluate("X.P.sea.c")=='fourchettes',g.evaluate('location.hash'));ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(438)
def p438():
    """tour 9 : suite trop courte, fourchette nommee, dame perdue a la relecture, un coup une reponse, mes fourchettes dans le plan"""
    g=ouvre(lvl=1,el=1000);g.wait_for_timeout(800);sp=lambda h:re.sub('<.*?>','',h or '').replace('\u00a0',' ')
    C=lambda f,s,n:[[sp(x[0]),x[1]] for x in g.evaluate("""async([F,s,n])=>{const O=[];for(let i=0;i<n;i++){const g=new X.Chess(F),m=g.move(s),j=await X.ev('coJuge')(F,m);O.push([X.ev('cause')(F,m.san,j.ck.m,j.ck.s,new X.Chess(F).move(j.c0.m).san,{grave:1,pv:j.ck.pv,pv0:j.c0.pv,l:j.c0.s+j.ck.s}).t,X.ev('coPerte')(j.c0.s,-j.ck.s)])}return O}""",[f,s,n])]
    L=C('3rkr2/1p3p2/pP3Q2/q7/5N2/P2b4/1P1R1P2/4KR2 b - - 6 31','Qxd2+',4);ok('dame contre deux tours : pas de reproche',all(x[1]<80 for x in L),L)
    F='rnb1kbnr/pppp1pp1/7p/1N2p3/4P2q/8/PPPP1PPP/R1BQKBNR w KQkq - 0 4';L=C(F,'d3',1)+C(F,'a3',1)+C(F,'Be2',1);ok('fourchette ratée : nommée, avec les deux pièces',all('fourchette' in x[0] and 'Cxc7+' in x[0] and 'son roi et sa tour' in x[0] for x in L),L)
    L=C('rnbqk2r/pppp1ppp/3bpn2/8/3PP3/5N2/PPP2PPP/RNBQKB1R w KQkq - 3 4','a3',1)+C('rnbqkb1r/pppp1ppp/8/4p3/2B1N3/8/PPPP1PPP/R1BQK1NR b KQkq - 0 4','a6',2);ok('  de pion aussi',all('fourchette' in x[0] for x in L),L)
    R=lambda f,s,b,o:g.evaluate("""async([F,s,b,o])=>{const O=[];for(let i=0;i<4;i++){const r=await X.ev('pnJuge')(new X.Chess(F),new X.Chess(F).move(s),b,o);O.push(!!r.egal)}return O}""",[f,s,b,o])
    x=R('r2qk1nr/pppbb1p1/2n4p/1B1Npp2/3P3B/4PN2/PPP2PPP/R2QK2R w KQkq - 0 1','Nxe5',{'from':'d5','to':'e7','promotion':'q'},{'sur':1});ok('« En prise ? » : Cxe5 toujours accepté',all(x),x)
    x=R('rnbq1rk1/ppp2ppp/5n2/3p4/1b1P1B2/P1N2N2/1P2PPPP/R2QKB1R b KQ - 0 7','Nh5','Bxc3+',{'large':70,'jeu':1});ok('« Trouve mieux » : Ch5, toujours la même réponse',len(set(x))==1,x)
    x=R('r1bqk2r/ppppbppp/5n2/4n1N1/2B1Pp2/2N5/PPPP2PP/R1BQK2R w KQkq - 4 7','Bxf7+','Be2',{'large':70,'jeu':1});ok('  donner un fou reste refusé',not any(x),x)
    E=lambda m:g.evaluate("m=>{const e=X.ev('cpErr')(m.split(' '),'w');return e?e.d:''}",m)
    t=E('e4 e5 Nf3 Nc6 Bb5 a6 Bxc6 h6 d3 dxc6 O-O Bd6 a3 Nf6 b3 O-O');ok('un fou qui vient de prendre un cavalier n\'est pas donné pour rien','rien eu en échange' not in t,t)
    t=E('e4 e5 Nf3 Nc6 Bc4 h6 Bxf7+ Kxf7 a3 Nf6 b3 d5 h3 Be6 g3 a6');ok('  un fou vraiment donné est dit',t!='' ,t);g.close()
    g=ouvre(imp={'u':'moi','t':1,'g':[{'me':'b','r':'p','o':'Bob','d':'2026-12-20','id':'cc00002','L':{'k':0,'i':0},'bl':[],'m':'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 Nf6 Nc6+ Qe7 Nxe7 Bxe7'}]});g.wait_for_function("X.ev('ready')");va(g,'relire-cc00002',500)
    for _ in range(25):
        if g.locator('.rll button').count():break
        g.wait_for_timeout(1000)
    g.locator('.rll button',has_text='Coup 4').first.click()
    for _ in range(12):
        g.wait_for_timeout(700)
        if not g.locator('#rlw').count():break
    t=g.locator('#panel').inner_text();ok('relire sa partie : la dame perdue est dite','tu perds ta dame contre un cavalier' in t,t[:300]);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    g=ouvre(lvl=1,el=1100)
    try:g.wait_for_function("X.ev('PUZZLES').length>500",timeout=20000)
    except Exception:pass
    x=g.evaluate("""()=>{const q=new X.Chess(),V=[];for(const s of ['a3','a6','b3','b6']){V.push({i:'v'+V.length,f:q.fen(),y:'h3',b:'e4',x:'e5',o:'Contre Dia',c:'Menace non vue'});q.move(s)}const F=X.ev('PUZZLES').filter(p=>p.c=='fourchettes'&&p.start&&p.mv&&X.ev('pjMotif')(p.start,p.mv[0][0])=='fourchettes').slice(0,2).map((p,i)=>({i:'t'+i,f:p.start,y:'x',b:p.mv[0][0],x:'',o:'Contre Dia',c:'Occasion manquée'}));X.P.err=[...V,...F];X.P.oc=[];X.P.el=1100;const l=X.ev('pjFais')(),pb=l.filter(s=>s.t=='pb').map(s=>X.ev('PUZZLES').find(p=>p.k==s.k).mv[0][0]);return[l.slice(0,3).map(s=>s.k),pb]}""");ok('mes fourchettes ratées d\'abord','t0' in x[0],x);ok('  des fourchettes avec échec et sans échec',0<len([s for s in x[1] if '+' in s])<5,x[1])
    g.evaluate('X.save()');va(g,'jouer',400);va(g,'',800);t=g.locator('body').inner_text();ok('l\'accueil nomme le point faible','fourchettes' in t.lower(),t[:200])
    x=g.evaluate("X.ev('pjDit')('enprise')");ok('  jamais « en prise ? » dans une phrase',x=='pièces laissées en prise',x);ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(439)
def p439():
    """tour 10 : ce qu'on vient de laisser passer passe avant ce que l'autre peut punir"""
    g=ouvre(lvl=1,el=1000);g.wait_for_function("X.ev('ready')")
    K=lambda f,m:g.evaluate("""async([F,m])=>{const ev=X.ev,z=await ev('coJuge')(F,new X.Chess(F).move(m)),b=new X.Chess(F).move({...z.c0.m,promotion:'q'}).san,l=Math.max(90,ev('coPerte')(z.c0.s,-z.ck.s));return ev('cause')(F,m,z.ck.m,z.ck.s,b,{grave:l>=170,pv:z.ck.pv,pv0:z.c0.pv,l,s0:z.c0.s}).t.replace(/<[^>]*>/g,'')}""",[f,m])
    S='rnbqk2r/ppp1bpp1/4pB1p/3p4/2PP4/2N1P3/PP3PPP/R2QKBNR b KQkq - 0 6'
    for f,m,x in((S,'b6','son fou en f6'),(S,'dxc4','son fou en f6'),('r3q1k1/ppp1nrpp/8/6N1/2B3b1/3P4/P1P1QPPP/bR4K1 w - - 2 16','f3','son fou en g4'),('r5k1/ppp2qpp/8/6N1/6b1/3P1P2/P1Pb2PP/1R4K1 w - - 0 20','a4','sa dame en f7'),('b1r2rk1/2p2ppp/Q3p3/3p4/1q6/1PN1B3/P1P1BPPP/R4RK1 b - - 0 20','h5','son cavalier en c3')):
        t=K(f,m);ok('pièce à prendre oubliée : '+m,'Tu pouvais prendre '+x in t,t)
    t=K('r1b1r1k1/1p1p1p1p/1p1b1P2/p4Q2/3P4/2P3p1/PP4B1/R5K1 w - - 0 21','Bd5');ok('mat en deux raté : nommé','Tu avais un mat en 2 coups' in t,t)
    t=K('r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4','Ng5');ok('  une pièce donnée reste dite',' perds ton cavalier' in t,t)
    x=g.evaluate("""async()=>{const F='1rb5/1p3k2/3p1P2/1pbP4/p5Q1/P1P1r1p1/1P6/5R1K w - - 0 32',z=await X.ev('coJuge')(F,new X.Chess(F).move('Rf5'));return X.ev('coPerte')(z.c0.s,-z.ck.s)}""");ok('toujours gagnant : plus jamais « Gaffe »',x<170,x);ok('  sans erreur',not g.er,g.er[:1]);g.close()
@point(440)
def p440():
    """tour 10 : plan, menaces, partie en cours, devoir, course"""
    g=ouvre(lvl=1,el=1100);g.wait_for_function("X.ev('ready')")
    x=g.evaluate("""()=>{const F=X.ev('PUZZLES').filter(p=>p.c=='fourchettes'&&p.start&&p.mv&&X.ev('pjMotif')(p.start,p.mv[0][0])=='fourchettes').slice(0,3);X.P.err=F.map((p,i)=>({i:'t'+i,f:p.start,y:'x',b:p.mv[0][0],x:'',o:'Contre Dia',c:'Occasion manquée'}));X.P.sr={};X.P.err.forEach(e=>X.P.sr['e:'+e.i]={b:0,d:Date.now()});const n=()=>X.ev('pjFais')().filter(s=>s.t=='e').length,o=[n()];X.P.err.forEach(e=>X.ev('srOk')('e:'+e.i));o.push(n(),X.ev('pjFaibles')()[0].p);for(let i=0;i<9;i++)X.ev('glNote')('fourchettes','r','z'+i);o.push(X.ev('pjFaibles')().length);return o}""")
    ok('plan : mes erreurs, puis elles se reposent une fois corrigées',x[:2]==[3,0],x);ok('  mes corrections sont dites','Toutes corrigées depuis' in x[2],x[2]);ok('  point faible battu : il disparaît',x[3]==0,x)
    i=g.evaluate("X.ev('PUZZLES').findIndex(p=>p.c=='enfilades'&&p.start&&!p.soft&&p.mv)");va(g,f'p-{i}',700)
    g.evaluate("i=>{const c=new X.Chess(X.B.g.fen()),p=X.ev('PUZZLES')[i],m=c.moves({verbose:true}).find(m=>{const d=new X.Chess(c.fen());d.move(m);return m.san!=p.mv[0][0]&&!d.in_checkmate()});X.B.on({from:m.from,to:m.to,promotion:m.promotion})}",i);g.wait_for_timeout(700);va(g,'problemes',400)
    x=g.evaluate("X.P.gl.slice(-1)[0].slice(1,3)");ok('problème raté puis quitté : compté',x==['enfilades','e'],x)
    i=g.evaluate("X.ev('MEN').find(x=>x[1].startsWith('rn2kbnr/ppp1pppp/8/4q1N1'))[0]");va(g,'menace-'+i,1200);g.get_by_text('Montrer la menace').click();g.evaluate("X.B.on({from:'e5',to:'g5'})");g.wait_for_timeout(700);t=g.locator('#panel').inner_text();ok('menaces : la dame donnée est dite','tu perds ta dame' in t,t[:200])
    g.evaluate("()=>{X.P.game={b:'roque',me:'w',m:['e4','e5','Nf3','Nc6','Bc4']};X.save()}");va(g,'jouer',500);g.locator('[data-bot=kavi]').first.click();g.wait_for_timeout(400);ok('une partie en cours : on demande avant',g.evaluate("X.P.game.b")=='roque' and g.locator('#jgn').count()==1);g.locator('#jgn').click();g.wait_for_timeout(500);ok('  puis la nouvelle commence',g.evaluate("X.P.game.b")=='kavi')
    h=g.evaluate("""()=>{const l=X.ev('PUZZLES').filter(p=>p.c=='fourchettes'&&X.ev('coBon')(p)).slice(0,2).map(p=>p.k);X.P.dve={abcdef12:{r:[0,1],s:5}};X.save();return X.ev('ajU')('faire',{v:1,i:'abcdef12',t:'Test',l}).split('#')[1]}""");va(g,h,900);t=g.locator('#list').inner_text();ok('devoir : le corrigé des ratés','Le corrigé' in t and 'reviendront' in t,t[:200])
    g.evaluate("()=>{document.querySelector('#hb').className='';X.ev('list')('problemes',X.ev('top_')('Ton premier record !','','<button class=\"back\" data-go=\"course\">x</button>','aQ')+'</div></header>');X.ev('topBar')()}");g.wait_for_timeout(300);ok('petit en-tête : la barre ne cache pas le titre',not g.evaluate("document.querySelector('#hb').classList.contains('dk')"));ok('  sans erreur',not g.er,g.er[:1]);g.close()
@point(441)
def p441():
    """tour 11 : causes des fautes, mats rates, plan, Non-stop, ecrans, batterie"""
    g=ouvre(lvl=1,el=1000);g.wait_for_function("X.ev('ready')")
    K=lambda f,m,a,r,b,pv,pv0,l,s0:g.evaluate("""([f,m,a,r,b,pv,pv0,l,s0])=>{const c=new X.Chess(f);c.move(m);return X.ev('cause')(f,m,c.move(r),a,b,{grave:1,pv:pv.split(' '),pv0:pv0.split(' '),l,s0}).t.replace(/<[^>]*>/g,'')}""",[f,m,a,r,b,pv,pv0,l,s0])
    t=K('r1bq3r/ppp1kpp1/2nbp3/1B1p4/3P1P1p/PQN1PN2/RPPB1nPP/2K4R w - - 2 15','Nxd5+',265,'exd5','Rf1','exd5 Rf1 Ne4 Qxd5 Nxd2 Qg5+ Kf8 Qxd8+','Rf1 Ng4 e4 dxe4 Nxe4 Kf8',427,162);ok('pièce donnée : la vraie cause','perds ton cavalier' in t and 'tour' not in t,t)
    t=K('rr4k1/p4ppp/5n2/2pB4/4bP2/P3P3/1PPR3P/3R2K1 b - - 2 30','a5',110,'Bxa8','Nxd5','Bxa8 Rxa8 Rd8+ Ne8 Rxa8 Bxa8 Rd8 Bc6','Nxd5 Rxd5 Bxd5 Rxd5 Rxb2 Rxc5',817,707);ok('gain manqué : compté en entier','gagner une tour contre un cavalier' in t,t)
    t=K('5k1r/R3bp2/7p/5p2/2n4p/8/1P3PP1/6K1 w - - 0 33','Ra3',1710,'Nxa3','Ra4','Nxa3 bxa3 Bxa3 f3','Ra4 Nd6 Ra3 Kg7',170,-995);ok('la pièce reprise est la bonne','contre un cavalier' in t,t)
    x=g.evaluate("()=>{const e=X.ev('expl'),f='r1b1kbnr/pp3ppp/4p3/3pP3/3q4/3B4/PP3PPP/RNBQK2R w KQkq - 0 9';return e(f,new X.Chess(f).move('Bb5+'),true)}");ok('découverte : la pièce libérée est dite','ta dame en d1 attaque maintenant sa dame en d4' in x,x)
    x=g.evaluate("()=>[X.ev('coPerte')(758,442),X.ev('coPerte')(140,-20),X.ev('coPerte')(0,-29996),X.ev('coPerte')(300,-50)]");ok('verdicts : pas de falaise, un mat permis reste une gaffe',x[0]<170 and x[1]<170 and x[2]>=330 and x[3]>=330,x)
    x=g.evaluate("""()=>{const p=X.ev('PUZZLES').find(p=>p.c=='mats'&&p.mv&&p.mv.length==3),F=X.ev('PUZZLES').filter(p=>p.c=='mats'&&p.start)[9],e=(i,p,o)=>({i,f:p.start,y:'x',b:p.mv[0][0],x:'',o:'A',c:'Occasion manquée',...o});X.P.err=[e('a1',p,{mt:2}),e('a2',F,{mt:3}),e('a3',{start:'4k3/8/8/8/8/8/4P3/4K1qq w - - 0 1',mv:[['e4']]},{})];return[X.ev('pjFaibles')().map(f=>f.c),X.ev('pjErr')().map(e=>e.i),X.ev('mtDit')(X.P.err[0],new X.Chess(p.start).move(p.mv[0][0]),0)]}""")
    ok('mats ratés : ils font le point faible',x[0][:1]==['mats'],x[0]);ok('  une position déjà perdue ne sert pas dans le plan','a3' not in x[1] and len(x[1])==2,x[1]);ok('  en révision, c\'est un mat','le mat suit' in x[2].lower(),x[2])
    x=g.evaluate("async()=>{const f='r1bqkb1r/1pp1pppp/1nn5/1p6/3P3P/P2p1N2/1P1BPPP1/R3KB1R w KQkq - 0 10',r=[];for(const m of['d5','exd3'])r.push(!!(await X.ev('pourquoiNon')(new X.Chess(f),new X.Chess(f).move(m),'e3',{large:70,jeu:1})).egal);return r}");ok('déjà perdu : les coups qui se valent passent',x==[True,True],x)
    va(g,'nonstop',1500);g.evaluate("()=>{const S=X.P.ns;S.p={k:S.k,n:0,m:1,h:0};S.q=4}");g.locator('#ctl button',has_text='Passer').click();g.wait_for_timeout(500);x=g.evaluate("()=>{const S=X.P.ns;return[S.l[0][1],S.n,S.q]}");ok('Non-stop : raté puis passé compte comme raté',x==[0,1,0],x)
    va(g,'profil',400);va(g,'reviser',400);a=g.locator('#list .back').inner_text();va(g,'ouvertures',400);va(g,'reviser',400);b=g.locator('#list .back').inner_text();ok('retour : là d\'où l\'on vient','Profil' in a and 'Accueil' in b,[a,b])
    va(g,'ouvertures',500);g.evaluate("scrollTo(0,80)");g.wait_for_timeout(500);ok('accueil défilé : le menu a un fond',g.evaluate("document.querySelector('#hb').classList.contains('dk')"))
    ok('  sans erreur',not g.er,g.er[:1]);g.close()

@point(442)
def p442():
    """tour 12 : mes parties contre les bots, score, fleche, mat joue, repetition, plan express, erreurs choisies, mini-partie"""
    pan=lambda g:re.sub(r'\s+',' ',g.locator('#panel').inner_text())
    def bon(g):return g.evaluate("async()=>{const f=X.B.g.fen(),a=await X.ev('sfPv')(f,500,null,12),m=new X.Chess(f).move(a.pv[0]);return[m.from,m.to]}")
    M='e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Na5 Bb5+ c6 dxc6 bxc6'
    g=ouvre(lvl=1,el=1000,qm=0,em=[{'m':M,'o':'Dia la Diagonale','r':'l','me':'w','d':'2027-1-1','p':0},{'m':M+' Bd3 h6','o':'Pépin','r':'w','me':'b','d':'2027-1-2','p':0}],bl=[['dia',0,0,1]],bt={'dia':{'w':1,'n':1,'l':3,'i':0}},rv={'b':'dia','c':'b','r':'l'})
    va(g,'jouer',600);t=g.locator('#list').inner_text();ok('score sur la carte de revanche','Toi 1, Dia 3, 1 nulle' in t);ok('lien vers mes parties contre les bots','2 parties à revoir' in t)
    va(g,'parties',500);g.locator('#rbf button',has_text='Dia').click();g.wait_for_timeout(200);t=g.locator('#list').inner_text();ok('  filtre et score total','Score total : Toi 1, Dia 3' in t and g.locator('.rlp>div').count()==1,t[:200])
    g.locator('[data-go^=relire-]').first.click()
    try:g.wait_for_selector('#bil',timeout=45000)
    except Exception:pass
    ok('  une partie contre un bot se relit','Coups Toi Adversaire' in pan(g),pan(g)[:150]);g.locator('#ctl button',has_text='Retour').click();g.wait_for_timeout(400);ok('  retour à la liste',g.evaluate('location.hash')=='#parties')
    partie(g,'kavi',[],f0='r3kb1r/ppp1pppp/2n5/q2n4/6b1/2N2N2/PP1BPPPP/R2QKB1R w KQkq - 0 8');joue(g,'c3','a4');g.wait_for_timeout(300);x=g.evaluate('X.B.arr');ok('flèche : ce que mon coup ouvre',bool(x) and x[0][:2]==['d2','a5'],x)
    R='e4 d5 exd5 a6 d6 Qxd6 Nc3 Qxd2+ Qxd2 h6 Nf3 Nf6 Ng1 Ng8'.split();partie(g,'kavi',R);ok('répétition : prévenu quand je gagne','déjà arrivée deux fois' in pan(g),pan(g)[:200]);partie(g,'kavi',R[:10]);ok('  pas avant',not g.locator('.rpt').count());g.evaluate('()=>{X.P.game=null;X.save()}')
    g.evaluate("()=>{const p=X.ev('PUZZLES').find(p=>p.c=='mats'&&p.mv&&p.mv.length==3),c=new X.Chess(p.start),v=c.move(p.mv[0][0]);window.V=[v.from,v.to];X.P.err=[{i:'a1',f:p.start,y:new X.Chess(p.start).moves().find(s=>s!=v.san),b:v.san,x:'',o:'Contre Kavi',c:'Occasion manquée',mt:2}]}")
    va(g,'e-a1',900);joue(g,*g.evaluate('V'));g.locator('#ctl button',has_text='Jouer le mat').click(timeout=15000);t=''
    for _ in range(4):
        t=attend(g,'Mat en|Mate-le|Échec et mat',9000)
        if 'Échec et mat' in t:break
        joue(g,*bon(g));g.wait_for_timeout(1200)
    ok('révision : le mat se joue jusqu\'au bout','Échec et mat' in t,t[:150])
    g.evaluate("()=>{const F=X.ev('PUZZLES').filter(p=>p.c=='fourchettes'&&p.mv&&p.start).slice(3,9);X.P.err=F.map((p,i)=>({i:'a'+i,f:p.start,y:new X.Chess(p.start).moves().find(s=>s!=p.mv[0][0]),b:p.mv[0][0],x:'',o:'Contre Dia',c:'Occasion manquée'}));X.save()}")
    va(g,'mes-erreurs',500);n=g.locator('#pch [aria-pressed=true]').count()
    while g.locator('#pch [aria-pressed=true]').count():g.locator('#pch [aria-pressed=true]').first.click()
    g.locator('#pch [data-i=a5]').click();g.locator('#pch [data-i=a2]').click();g.locator('#pco').click();g.wait_for_timeout(500);x=g.evaluate("X.ev('pjErr')().map(e=>e.i)");ok('mes erreurs choisies sont dans le plan',n==3 and x==['a5','a2'],[n,x])
    g.locator('[data-sx]').click();g.wait_for_timeout(900);x=g.evaluate("[X.P.sea.ex,X.P.sea.l.map(s=>s.t)]");ok('plan de 3 minutes : cinq étapes au plus',x[0]==1 and x[1][0]=='e' and len(x[1])<=5 and 'mp' not in x[1],x)
    g.evaluate("()=>{X.P.sea=null;X.save()}");va(g,'ouvertures',500);g.locator('#sea').click();g.wait_for_timeout(900);x=g.evaluate("[X.P.sea.ex||0,X.P.sea.l.map(s=>s.t)]");ok('plan complet : finit par une mini-partie',x[0]==0 and x[1][-1]=='mp',x)
    g.evaluate("()=>{const d=X.ev('jJour')();X.P.sea={d,t:Date.now(),l:[{t:'mp',k:'mp',f:'6k1/5ppp/8/8/8/8/5PPP/3RR1K1 b - - 0 1',me:'w'}],i:0,r:[],c:'fourchettes'};X.save()}");va(g,'ouvertures',300);va(g,'seance',300);t=attend(g,'Garde-le|mate');ok('mini-partie : l\'objectif est dit','Garde-le 6 coups' in t,t[:150]);joue(g,'e1','e7');t=attend(g,'s\'en va|Encore|mat !',9000);ok('  sans erreur',not g.er,[t[:120],g.er[:1]]);g.close()

@point(443)
def p443():
    """tour 13 : a deux sur le meme telephone (prenoms, pendule, score, revanche, bilan) ; deux telephones en direct, sans serveur"""
    T=lambda g,s='#panel':re.sub(r'\s+',' ',g.locator(s).inner_text()) if g.locator(s).is_visible() else ''
    def bt(g,t):g.locator('#ctl button',has_text=t).click(timeout=5000);g.wait_for_timeout(300)
    def voit(g,t,ms=9000):
        try:g.wait_for_function("t=>document.querySelector('#play:not([hidden]) #panel')?.innerText.replace(/\\s+/g,' ').includes(t)",arg=t,timeout=ms);return True
        except Exception:return False
    g=ouvre();va(g,'duo',500);g.locator('.dn').nth(0).fill('Léa');g.locator('.dn').nth(1).fill('Tom');g.locator('#dup button',has_text='5 min').click();joue(g,'f2','f3');g.wait_for_timeout(1300);ok('même téléphone : prénoms et pendule','À Tom de jouer' in T(g) and re.search('Tom 4:5[789]',T(g,'.pdb')),T(g,'.pdb'))
    for m in('e7e5','g2g4','d8h4'):joue(g,m[:2],m[2:])
    g.wait_for_timeout(300);ok('  mat, prénom et score','Tom gagne' in T(g) and 'Léa 0, Tom 1' in T(g),T(g));bt(g,'Revanche');ok('  revanche, couleurs inversées','À Tom de jouer, avec les blancs' in T(g),T(g)[:80])
    g.evaluate("()=>{Object.assign(X.P.duo,{m:['e4'],pd:{b:3e5,i:0,t:{w:3e5,b:900}}});X.save()}");va(g,'jouer',200);va(g,'duo',300);ok('  le temps tombe',voit(g,'Temps écoulé',4000) and 'Léa 0, Tom 2' in T(g),T(g))
    bt(g,'Revanche');g.evaluate("()=>{X.P.duo.p=0;X.P.duo.pd=null;X.P.duo.m='e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Na5 Bb5+ c6'.split(' ');X.save()}");va(g,'jouer',200);va(g,'duo',300);e0=g.evaluate('(X.P.err||[]).length');bt(g,'Finir');g.locator('[data-k=n]').click();g.wait_for_timeout(200);ok('  nulle comptée','1 nulle' in T(g),T(g));bt(g,'Bilan');bt(g,'Léa')
    try:g.wait_for_selector('#bil',timeout=40000)
    except Exception:pass
    ok('  bilan, sans toucher à mes révisions','Coups Toi Adversaire' in T(g) and g.evaluate('(X.P.err||[]).length')==e0,T(g)[:100]);ok('  sans erreur',not g.er,g.er[:1]);g.close()
    a=ouvre();b=ouvre()
    def relie(h,i,bout,nom=None):
        va(h,'direct',500)
        if nom:h.locator('#ajn1').fill(nom)
        h.locator(bout).click();h.wait_for_selector('.qr',timeout=9000);va(i,'direct-'+h.evaluate("X.ev('DX').code"),600);i.locator('#dxa').click();i.wait_for_selector('.qr',timeout=9000);return i.evaluate("X.ev('DX').code")
    va(a,'direct',300);a.locator('#dxc [data-v=w]').click();a.locator('#dxp [data-v="5"]').click();b.evaluate("X.ev('A').dn='Tom'");c=relie(a,b,'#dxn','Léa');a.locator('#dxi').fill('abc');a.locator('#dxk').click();a.wait_for_timeout(200);ok('deux téléphones : mauvaise réponse refusée','pas une réponse' in a.locator('#ajs').inner_text())
    a.locator('#dxi').fill('http://x/#direct-'+c);ok('  connectés sans serveur',voit(a,'À toi de commencer') and voit(b,"C'est à Léa de jouer"),[T(a),T(b)])
    for x,y,m in((a,b,'e2e4'),(b,a,'e7e5'),(a,b,'g1f3')):joue(x,m[:2],m[2:]);voit(y,'À toi')
    a.wait_for_timeout(1300)
    ok('  les coups passent, la pendule aussi','Léa a joué Cf3' in T(b) and '4:5' in T(b,'.pdb') and a.evaluate("X.P.dir.m.join()")==b.evaluate("X.P.dir.m.join()"),[T(b),T(b,'.pdb')]);bt(a,'Proposer nulle');ok('  nulle proposée',voit(b,'propose la nulle'));bt(b,'Refuser')
    b.reload();b.wait_for_timeout(900);a.wait_for_timeout(600);ok('  coupure : la partie est gardée','Partie en cours contre Tom' in T(a,'#list'),T(a,'#list')[:120]);c=relie(b,a,'#dxg','Tom');b.locator('#dxi').fill(c);ok('  reprise là où on en était',voit(b,'À toi') and b.evaluate('X.P.dir.m.length')==3 and a.evaluate('X.P.dir.me')=='w',T(b))
    joue(b,'b8','c6');ok('  on rejoue après la reprise',voit(a,'Tom a joué Cc6'),T(a));bt(b,'Abandonner');bt(b,'Sûr');ok('  abandon',voit(a,'Tom abandonne') and 'Toi 1, Tom 0' in T(a),T(a));bt(b,'Revanche');voit(a,'veut une revanche');bt(a,'Revanche');ok('  revanche, couleurs inversées',voit(a,"C'est à Tom") and voit(b,'À toi de commencer'),[T(a),T(b)]);ok('  sans erreur',not a.er and not b.er,(a.er+b.er)[:1]);a.close();b.close()

@point(444)
def p444():
    """la ligne des bots defile au doigt sans changer de page ; ailleurs, glisser change toujours de page"""
    g=ouvre();c=g.context.new_cdp_session(g)
    def glisse(x,y,dx):
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
        for k in range(1,13):c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/12,'y':y}]});g.wait_for_timeout(16)
        c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(700)
    E=lambda:g.evaluate("[location.hash,document.querySelector('.aje ol')?.scrollLeft]")
    va(g,'jouer',700);g.locator('.aje ol').scroll_into_view_if_needed();b=g.locator('.aje ol').bounding_box();y=b['y']+b['height']/2;a=E();glisse(330,y,-250);d=E();ok('la ligne des bots défile, la page reste',d[0]=='#jouer' and d[1]>a[1]+100,[a,d])
    for _ in range(8):glisse(330,y,-250)
    d=E();ok('  jusqu\'au dernier bot',d[0]=='#jouer' and g.evaluate("()=>{const o=document.querySelector('.aje ol');return o.scrollLeft+o.clientWidth>=o.scrollWidth-3}"),d);glisse(60,y,250);d2=E();ok('  et en arrière',d2[0]=='#jouer' and d2[1]<d[1]-100,d2)
    h=g.locator('.aje .ajq').bounding_box();glisse(330,h['y']+5,-250);ok('ailleurs, glisser change de page',E()[0]!='#jouer',E());ok('  sans erreur',not g.er,g.er[:1]);g.close()


for n in([int(x) for x in sys.argv[1:]] or sorted(T)):print('== point',n);T[n]()
BR.close();pw.stop();sys.exit(1 if KO else 0)
