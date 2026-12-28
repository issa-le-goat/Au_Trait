"""La question avant de jouer : aussi avant de bons coups, sans dire si le coup est bon. Deux questions, selon d'ou vient le danger. De moins en moins souvent quand on repond bien."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== contre les bots : la question avant une gaffe ==== P.qm 1 oui, 0 non.",open('studio/question.js').read()+"/* ==== contre les bots : la question avant de jouer ==== P.qm 1 oui, 0 non.")
r("<h2 class=\"sec\">Une question avant une gaffe</h2><p class=\"foot\">Contre les bots, si ton coup perd beaucoup, Kavi t'arrête une fois et te demande ce que l'autre menace. Il ne donne pas le coup.</p>","<h2 class=\"sec\">Une question avant de jouer</h2><p class=\"foot\">Contre les bots, Kavi t'arrête parfois, avant un bon ou un mauvais coup. À toi de vérifier. Plus tu réponds bien, moins il demande.</p>")
r("aria-label=\"Une question avant une gaffe\"","aria-label=\"Une question avant de jouer\"")
i=h.index(" function qmDraw(){const v=qs;");j=h.index(" function draw(){if(qs&&!over)return qmDraw();",i)
h=h[:i]+""" /* la meme mise en page pour un bon et un mauvais coup : rien ne doit trahir la reponse */
 function qmDraw(){const v=qs,c=v.q!='m',a=new Chess(g.fen()),w=a.move(v.san);B.show(c?a:g,c?w:ls,c?null:played,me);B.arr=!c&&ls?[[ls.from,ls.to]]:[];B.paint();strip('w',G.m,G.m.length);$('#panel').innerHTML=`<div class="co">${kavi('ok','in')}<div class="bul"><p class="s10t" role="status">${QNQ[v.q][0]}</p><p class="say">Ton coup : <b>${fr(v.san)}</b>. ${QNQ[v.q][1]}</p></div></div><button class="txj" id="qmn">Ne plus poser cette question</button>`;const fini=x=>{qs=null;P.qn=qnNote(P.qn||{},v.bad,x);journal('question_gaffe',{change:x,bon_coup:!v.bad})};$('#qmn').onclick=()=>{P.qm=0;save();qs=null;draw()};
  ctl([['Changer de coup',()=>{fini(true);G.he=1;note='';his='';qv=v.bad?'':'Ton premier coup était bon aussi.';save();draw()}],['Garder mon coup',()=>{fini(false);qv=v.bad?'':'Bien vérifié : ton coup tient.';save();played({from:v.from,to:v.to,promotion:v.promotion},1)}]])}
"""+h[j:]
r("qs=null,qf=-1,","qs=null,qf=-1,qv='',")
r("async function played(m){qs=null;","async function played(m,garde){if(qs&&!garde){const v=qs;P.qn=qnNote(P.qn||{},v.bad,m.from!=v.from||m.to!=v.to);qv=''}qs=null;const qv0=garde?qv:'';if(!garde)qv='';")
r("if(bad&&!tais&&!me0&&!bn&&qmOn()&&!G.rp&&!G.pd&&!OD(b)&&qf!=G.m.length&&G.m.length>1){qf=G.m.length;const v=ls;",
"const qb=bad&&!tais&&!me0,qg=(me0||pr<50)&&!bad&&G.m.length>5&&!f0.includes('x'),dq=G.m.length-(G.qd===undefined?-9:G.qd);if((qb||qg)&&!bn&&qmOn()&&!G.rp&&!G.pd&&!OD(b)&&qf!=G.m.length&&G.m.length>1&&qnPose(qb,P.qn||{},dq,Math.random())){qf=G.m.length;G.qd=G.m.length;const v={from:ls.from,to:ls.to,promotion:ls.promotion,san:ls.san,bad:qb,q:qnType(f0,ls.san,ck.m,qb,(h=>{G.m.slice(0,-2).forEach(s=>h.move(s));return h.fen()})(new Chess()),qb?cause(f0,ls.san,ck.m,ck.s,'',{grave:1,pv:ck.pv}):null)};")
r("if(tais){bad=warn=false;note='';cn=''}","if(qv0&&!bad){warn=false;cn='';note=`<p class=\"say\">${qv0}</p>`;qn1=1}else if(tais){bad=warn=false;note='';cn=''}")
r("qv='',over='',","qv='',qn1=0,over='',")
# le petit retour apres « Garder mon coup » passe meme en mode discret
r(":cchG()?warn&&cn?cn+txPq(note):'':",":qn1&&note?note:cchG()?warn&&cn?cn+txPq(note):'':")
r("let w0=expl(f0,ls,true);const bn=","qn1=0;let w0=expl(f0,ls,true);const bn=")
r("un('cch',x=>x==='g'||x==='t');","un('cch',x=>x==='g'||x==='t');un('qn',x=>ob(x)&&['b','g','k'].every(k=>int(x[k],0,k=='k'?4:1e6)));")
r("'mna','qm','cch','kv',","'mna','qm','qn','cch','kv',")
r("'mna','qm','cch','clf','sb','clc','cri','rep','om'])","'mna','qm','qn','cch','clf','sb','clc','cri','rep','om'])")
r("&&!f0.includes('x')","")
open('studio/app.html','w').write(h)
