"""Lot « les moments ou on decroche » : premiere victoire, un moment fort, Non-stop plus doux et jamais coupe."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function homeO(){",open('studio/moments.js').read()+"function homeO(){")
# --- fin de partie
r("async function biLire(M,ev,vif){const D={},g=new Chess(),","async function biLire(M,ev,vif,dep){const D={},g=dep?new Chess(dep):new Chess(),")
r("function finPr(){","function finPr(){if(over=='w')vic1();")
r("{P.bw=P.bw||{};const f=!P.bw[b.id];","{vic1();P.bw=P.bw||{};const f=!P.bw[b.id];")
r("""role="status" class="prs">${h}</div>`;""","""role="status" class="prs">${h}</div>${over=='p'?'':'<div id="prm"></div>'}`;setTimeout(fete);if(over!='p')prMoment(G.m.slice(),PRH[G.h][0],g,ls);""")
r("""`<h2 class="${over=='w'?'good':''}">${quit?'Partie abandonnée':T[over]}</h2>`""","""`<h2 class="${over=='w'?'good':''}">${quit?'Partie abandonnée':A.v1?'Ta première victoire !':T[over]}</h2>`""")
r("if($('#ods'))$('#ods').onclick=odPartage;","if($('#ods'))$('#ods').onclick=odPartage;if(over&&A.v1)setTimeout(fete);")
# le bilan montre de lui-meme son plus beau moment
r("function bilan(G,b,r,fin,fini){const z=$('#bil'),t=T,","function bilan(G,b,r,fin,fini){const z=$('#bil'),t=T,t0=Date.now(),")
r("${m.t=='manque'?'gagnait davantage':'était plus fort'}.`}}).catch(","${m.t=='manque'?'gagnait davantage':'était plus fort'}.`};const au=[...['beau','meilleur'],...(r=='n'?[]:['tournant'])].map(k=>mo.findIndex(m=>m.t==k)).find(i=>i>=0);if(au!==undefined&&!G.rp)setTimeout(()=>quandLibre(()=>vif()&&z.isConnected&&vu<0,()=>z.querySelector(`.bim [data-j=\"${au}\"]`).click()),Math.max(500,1900-(Date.now()-t0)))}).catch(")
# --- Non-stop : dix premiers problemes, 10 points perdus au plus par erreur. P.nsn : problemes deja faits dans ce mode
r("function rate(p,ok){","function rate(p,ok,plafond){")
r("*((ok?1:0)-x));P.el=","*((ok?1:0)-x));if(plafond&&d<-plafond)d=-plafond;P.el=")
r("x=1/(1+10**((prt(p)-e)/400)),d=Math.round(","x=1/(1+10**((prt(p)-e)/400));let d=Math.round(")
r("theme:p.c,mode});rate(p,ok);","theme:p.c,mode});if(mode=='nonstop'&&P.nsn==null)P.nsn=P.ns&&P.ns.n||(P.en||0)>=20?10:0;rate(p,ok,mode=='nonstop'&&P.nsn<10?10:0);if(mode=='nonstop'&&P.nsn<10)P.nsn++;")
# --- Non-stop : probleme fini, l'echiquier se balaye aussi
r(" z.onwheel=e=>{if(e.deltaY>30&&fait&&!A.nsw",""" const bd=$('#board');let sur=0;const E1={capture:true};
 bd.addEventListener('pointerdown',e=>{if(!fait||e.button||e.pointerType=='mouse'||B.cr)return;sur=1;y0=e.clientY;on=0;d=0;lit=0},E1);
 bd.addEventListener('pointermove',e=>{if(!sur||y0===null)return;d=e.clientY-y0;if(!on){if(Math.abs(d)<10)return;on=1;bd.onpointercancel&&bd.onpointercancel(e);try{bd.setPointerCapture(e.pointerId)}catch(_){}}e.stopPropagation();if(d>0)d/=4;if(!calm())M.style.transform=`translateY(${d}px)`},E1);
 bd.addEventListener('pointerup',e=>{if(!sur)return;sur=0;if(on)e.stopPropagation();lache()},E1);bd.addEventListener('pointercancel',()=>{if(sur){sur=0;d=0;lache()}},E1);
 z.onwheel=e=>{if(e.deltaY>30&&fait&&!A.nsw""")
r("const a1=A.ul||a;A.ul=0;setTimeout(function att(){","const a1=A.ul||a;A.ulp=1;setTimeout(function att(){if(!A.ul){A.ulp=0;return}")
r("A.ul=A.ul||a1;else unlock(a1,b)},1900)}","{A.ulp=0;A.ul=A.ul||a1}else{A.ulp=A.ul=0;unlock(a1,b)}},1900)}")
# --- Non-stop : rien ne coupe l'enchainement
r("if(A.ch||enSea()||/^#(pas|oc|declic)-/.test(location.hash)){if(b>a)A.ul=A.ul||a;return}","if(A.ch||enSea()||enNs()||/^#(pas|oc|declic)-/.test(location.hash)){if(b>a)A.ul=A.ul||a;return}")
r("if($('#cqs')||A.nsj&&location.hash=='#nonstop'||","if($('#cqs')||$('#sua')||A.fet>Date.now()||enNs()||")
r("setTimeout(()=>{if($('#play').hidden)unlock(u,lvOf(P.xp));else A.ul=A.ul||u},calm()?0:600)","setTimeout(function att(){if(!$('#play').hidden)A.ul=A.ul||u;else if(document.querySelector('#intro,#ob,#cqs,.unl'))setTimeout(att,500);else unlock(u,lvOf(P.xp))},calm()?0:600)")
r("const suFile=[];","const suFile=Array.isArray(P.suf)?P.suf.filter(i=>SUT[i]):[];")
r("suFile.push(id)});suMontre()","suFile.push(id)});if(!deb)suGarde();suMontre()")
r("const occ=document.hidden||","const occ=document.hidden||enNs()||A.ul||A.ulp||A.fet>Date.now()||")
r("const id=suFile.shift();","if(enNs())return suMontre();const id=suFile.shift();suGarde();")
r("suFile.length=0;","suFile.length=0;suGarde();")
r("const x0=P.xp,e0=EL(),m0=S.m||0,ok=r.ok?1:0;","const x0=P.xp,e0=EL(),m0=S.m||0,ok=r.ok?1:0,u0=A.ul,q0=suFile.length;")
r("""Pourquoi ?</button>');bt();""","""Pourquoi ?</button>');bt();const T2=T;setTimeout(()=>{if(T!=T2||pqx||!pan.isConnected)return;const c=A.ul&&!u0,s=suFile.length>q0;if(!c&&!s)return;const p=document.createElement('p');p.className='s10g nsa';p.setAttribute('role','status');p.textContent=`${c&&s?'Un coffret et un succès t\\'attendent':c?'Un coffret t\\'attend':'Nouveau succès, il t\\'attend'} : touche « Terminer » quand tu veux.`;pan.insertBefore(p,pan.querySelector('.nsq'));an(p,[{opacity:0},{opacity:1}],{duration:200});H=pan.innerHTML},60);""")
r("const H=pan.innerHTML,fg=new Chess(p.start);","H=pan.innerHTML;const fg=new Chess(p.start);")
r("const nm=p.ouv?p.nom:p.c=='celebres'","let H='';const nm=p.ouv?p.nom:p.c=='celebres'")
r("journal('ouverture',{","setTimeout(suMontre,1500);journal('ouverture',{")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".fet{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:6}.fet i{position:absolute;top:0;border-radius:2px}
#prm{margin-top:10px}#prm #bit{margin:10px 0 0}
"""+h[i:]
open('studio/app.html','w').write(h)
