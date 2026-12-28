"""Menaces adverses : une lecon, un theme de 60 positions, et une question avant une gaffe contre les bots. Trois finales de tours de plus, et les finales ratees dans les revisions."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# les lecons, a la fin de LESS
r("/* la position a jouer : le moteur defend",open('studio/lecons3.js').read()+"/* la position a jouer : le moteur defend")
# le theme
r("function pageC([c,n,d]){","const MEN="+open('studio/menaces.json').read()+";\n"+open('studio/menaces.js').read()+"function pageC([c,n,d]){")
r("if(h=='enprise')return pageEp();","if(h=='enprise')return pageEp();if(h=='menaces')return pageMen();if(a[0]=='menace')return playMen(a[1]);")
r("serie10|nonstop|course-|derniere|defi|","serie10|nonstop|menace-|course-|derniere|defi|")
r("DG={prise:[","DG={menaces:[['bB',0,.2],['wR',2.800,2],[0,.2,2.800,2]],prise:[")
r("""Par thème</h2><div class="dam fix">${""","""Par thème</h2><div class="dam fix"><button class="th" style="--n:0" data-go="menaces"><span class="dgv" data-l="menaces" aria-hidden="true"></span><h3>Menaces adverses</h3><small>${mnN()} sur ${MEN.length}</small><i style="--w:${mnN()/MEN.length*100}%"></i></button>${""")
# revisions : m: menaces, f: finales
r("'eop'.indexOf(k[0]);return Object.keys(SR())","'emfop'.indexOf(k[0]);return Object.keys(SR())")
r("if(k[0]=='e')return ERR().some(e=>e.i==v);return PUZZLES.some(p=>p.k==v)})","if(k[0]=='e')return ERR().some(e=>e.i==v);if(k[0]=='m')return!!mnDe(v);if(k[0]=='f')return!!(LESS[FIN0+ +v]||{}).jeu;return PUZZLES.some(p=>p.k==v)})")
r("else if(k[0]=='e')h='e-'+v;else h='p-'","else if(k[0]=='e')h='e-'+v;else if(k[0]=='m')h='menace-'+v;else if(k[0]=='f')h='finale-'+v;else h='p-'")
r("for(const k of due()){if(l.length>=nr)break;const v=k.slice(2);","for(const k of due()){if(l.length>=nr)break;if('mf'.includes(k[0]))continue;const v=k.slice(2);")
r("raté${c('p')>1?'s':''}</div></div>","raté${c('p')>1?'s':''}</div>${c('m')+c('f')?`<div><b>${c('m')+c('f')}</b>position${c('m')+c('f')>1?'s':''} à rejouer</div>`:''}</div>")
r("dic('sr',(x,k)=>/^[oep]:/","dic('sr',(x,k)=>/^[oepmf]:/")
r("un('fle',x=>ob(x)&&Object.keys(x).every(k=>/^[0-3]$/.test(k)&&x[k]===1));","un('fle',x=>ob(x)&&Object.keys(x).every(k=>/^\\d{1,2}$/.test(k)&&x[k]===1));un('mna',x=>ob(x)&&Object.keys(x).every(k=>/^[0-9a-z]{4,8}$/.test(k)&&int(x[k],0,1)));un('qm',x=>int(x,0,1));")
r("'epz','fle','rep','om','s10',","'epz','fle','mna','qm','rep','om','s10',")
r("'sem','epz','fle','rep','om'])","'sem','epz','fle','mna','qm','rep','om'])")
# finales : une position ratee revient
r("function finit(r){fini=r;busy=0;ht=null;if(bon()){","function finit(r){fini=r;busy=0;ht=null;if(!bon())srKo('f:'+i);else if(SR()['f:'+i])aide?srKo('f:'+i):srOk('f:'+i);if(bon()){")
r("bon()?'':'<p>Relis la leçon, ou recommence tout de suite.</p>'","bon()?'':'<p>Relis la leçon, ou recommence tout de suite. Cette position reviendra aussi dans tes révisions.</p>'")
r("ctl(fini?[['La leçon',","ctl(fini&&A.rev?[...(bon()?[]:[['Recommencer',()=>{const q=A.rev;T++;pageFi(i);A.rev=q}]]),[A.rev.length?'Révision suivante':'Terminer',nextRev,'pri']]:fini?[['La leçon',")
r("if(J.b=='dame'){if(moi&&","if(J.b=='dame'){if(J.col&&!dame()&&![1,2,3,4,5,6,7,8].some(y=>{const p=g.get(J.col+y);return p&&p.type=='p'&&p.color==me})&&!(moi&&m.promotion)){const t=c=>ALL.some(s=>{const p=g.get(s);return p&&p.type=='r'&&p.color==c});if(t(me)&&!t(me=='w'?'b':'w'))return't';if(!(g.turn()==me&&g.moves({verbose:true}).some(x=>x.captured=='r')))return'c'}if(moi&&")
r("x:'Ton pion est tombé : partie nulle.',","x:'Ton pion est tombé : partie nulle.',c:`Ton pion ${J.col} est tombé. Le gain s'éloigne.`,q:'Tu as tenu, mais ta position est perdue : sa tour ou son pion ont pris le dessus.',")
# tenir ne suffit pas : a la fin, Stockfish regarde si c'est encore tenable
r("const q=juge(ls);q?finit(q):draw()}","const q=juge(ls);if(q=='w'&&J.sf&&n>=J.n&&!g.in_threefold_repetition()&&!g.in_stalemate()){busy=1;draw();rlAsk(g.fen(),1500).then(a=>{if(T==T1)finit(a&&a.s<-300?'q':'w')},()=>{if(T==T1)finit('w')});return}q?finit(q):draw()}")
# la liste des lecons, par famille
r("[['Stratégie',0],['Finales à connaître',1]].map(([ti,fi])=>`","[['Stratégie',0],['Finales de pions',1],['Finales de tours',2]].map(([ti,fi])=>`")
r("if(!!l.fi!=!!fi)return'';","if((l.fi||0)!=fi)return'';")
# la question avant une gaffe
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
q("over='',said=''","qs=null,qf=-1,over='',said=''")
q("function draw(){PD.va();","""function qmDraw(){const v=qs;B.show(g,ls,played,me);B.arr=ls?[[ls.from,ls.to]]:[];B.paint();strip('w',G.m,G.m.length);$('#panel').innerHTML=`<div class="co">${kavi('oups','in')}<div class="bul"><p class="s10t" role="status">Attends. Que menace son dernier coup ?</p><p class="say">Tu allais jouer <b>${fr(v.san)}</b>. Regarde ses échecs et ses prises après ce coup, puis choisis.</p></div></div><button class="txj" id="qmn">Ne plus poser cette question</button>`;$('#qmn').onclick=()=>{P.qm=0;save();qs=null;draw()};
  ctl([['Jouer quand même',()=>{qs=null;played({from:v.from,to:v.to,promotion:v.promotion})}],['Changer de coup',()=>{qs=null;G.he=1;note='';his='';draw();journal('question_gaffe',{change:true})},'pri']])}
 function draw(){if(qs&&!over)return qmDraw();PD.va();""")
q("async function played(m){const f0=g.fen(),","async function played(m){qs=null;const f0=g.fen(),")
q("warn=bad||q[1]=='q2';","warn=bad||q[1]=='q2';if(bad&&!me0&&!bn&&qmOn()&&!G.rp&&!G.pd&&!OD(b)&&qf!=G.m.length&&G.m.length>1){qf=G.m.length;const v=ls;T++;busy=false;G.m.pop();if(G.ev)G.ev=G.ev.filter(e=>e[0]<=G.m.length);load();qs=v;bad=warn=false;note='';his='';said='';ht=null;save();return draw()}")
q("function undo(){T++;","function undo(){T++;qs=null;")
h=h[:i]+b+h[j:]
r("${txSet()}${sSet()}","${txSet()}${qmSet()}${sSet()}")
r("txBind();sBind();$('#ltc')","txBind();qmBind();sBind();$('#ltc')")
open('studio/app.html','w').write(h)
