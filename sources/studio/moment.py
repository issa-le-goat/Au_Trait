"""F7 : le moment cle, en fin de partie contre un bot."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== niveau de problemes qui s'adapte ==== */",open('studio/moment.js').read()+"/* ==== niveau de problemes qui s'adapte ==== */")
r("if(h=='seance')return pageSea();","if(h=='seance')return pageSea();if(h=='moment')return playMo();")
# chaque gaffe est gardee avec la partie. Au-dela de 9 pions d'ecart, la partie etait deja jouee
r("addErr({f:f0,y:ls.san,b:y.san,x:z.san,o:'Contre '+b.n,c:kind(f,z.san)});","addErr({f:f0,y:ls.san,b:y.san,x:z.san,o:'Contre '+b.n,c:kind(f,z.san)});if(Math.abs(c0.s)<=900&&!G.rp){G.g=[...(G.g||[]),{l:Math.min(loss,30000),f:f0,y:ls.san,b:y.san,x:z.san,n:G.m.length-1}].slice(-40);save()}")
r("while(G.m.length&&(G.m.length%2==0)!=(me=='w'))G.m.pop();","while(G.m.length&&(G.m.length%2==0)!=(me=='w'))G.m.pop();if(G.g)G.g=G.g.filter(e=>e.n<G.m.length);")
r("function begin(){B.pm=[];G.m=[];","function begin(){B.pm=[];G.m=[];G.g=[];")
# une reprise ne compte ni comme victoire, ni comme nouvelle affiche
r("abandon:quit,aide:help});A.em=null;if(G.m.length>=12){","abandon:quit,aide:help,reprise:!!G.rp});const mk0=G.rp?null:moPlus(G);A.mo=mk0?{e:mk0,b:b.id,me,m:G.m.slice()}:null;A.em=null;if(G.m.length>=12&&!G.rp){")
r("P.game=null;if(over=='w'){P.bw=P.bw||{};","P.game=null;if(G.rp)gain(5,'b');else if(over=='w'){P.bw=P.bw||{};")
r("ctl(over?[...(G.e?","ctl(over&&A.mo&&!G.rp?[['Terminer',()=>go('jouer')],['Revanche',()=>{P.game={b:b.id,me:op,m:[]};save();T++;playB()}],['Rejouer le moment clé',()=>go('moment'),'pri']]:over?[...(G.e?")
r("||'Bonne partie.'))+(A.em?","||'Bonne partie.'))+(G.rp?'':A.mo?'<p>Un coup a fait basculer la partie. Tu veux le rejouer ?</p>':quit||G.m.length<8?'':'<p>Partie propre, rien à corriger.</p>')+(A.em?")
r("Array.isArray(x.m)&&joue(x.m));","Array.isArray(x.m)&&joue(x.m)&&(x.g===undefined||Array.isArray(x.g)&&x.g.every(e=>ob(e)&&txt(e.f,100)&&new Chess().load(e.f)&&[e.y,e.b,e.x].every(san)&&e.l>=0&&int(e.n,0,600))));")
i=h.index('</style>\n<svg width')
h=h[:i]+""".joue{position:absolute;width:12.5%;z-index:3;pointer-events:none;text-align:center;font:700 clamp(12px,3.4vw,15px)/1 Figtree,sans-serif;color:#fff;background:#c22a1c;border-radius:6px;padding:3px 0}
"""+h[i:]
open('studio/app.html','w').write(h)
