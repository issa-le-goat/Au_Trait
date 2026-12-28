"""Pendant la partie, pour un debutant, Kavi ne signale que les gaffes : une piece perdue pour rien, ou un mat a eviter. Le reste attend le bilan.
P.cch : 'g' seulement les gaffes, 't' tout. Sans choix : 'g' pour un debutant qui n'a pas regle ses explications, sinon 't'."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("txBind=()=>{","""cchG=()=>P.cch?P.cch=='g':debutant()&&P.txt===undefined,
cchSet=()=>`<h2 class="sec">Kavi pendant la partie</h2><p class="foot">Les gaffes : une pièce perdue pour rien, ou un mat à éviter. Le reste attend le bilan.</p><div class="chips" id="cchc" role="group" aria-label="Ce que Kavi signale">${[['g','Seulement les gaffes'],['t','Tout signaler']].map(([v,t])=>`<button data-v="${v}" aria-pressed="${(v=='g')==cchG()}">${t}</button>`).join('')}</div>`,
cchBind=()=>{$('#cchc').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.cch=b.dataset.v;save();document.querySelectorAll('#cchc button').forEach(x=>x.setAttribute('aria-pressed',x==b))}},
txBind=()=>{""")
r("P.txt=b.dataset.v;save();","{const c=cchG()?'g':'t';P.txt=b.dataset.v;if(!P.cch&&c=='g')P.cch='g'}save();")
r("${txSet()}${qmSet()}","${txSet()}${cchSet()}${qmSet()}")
r("txBind();qmBind();","txBind();cchBind();qmBind();")
r("un('qm',x=>int(x,0,1));","un('qm',x=>int(x,0,1));un('cch',x=>x==='g'||x==='t');")
r("'mna','qm','clf','sb','clc','cri','rep','om','s10',","'mna','qm','cch','clf','sb','clc','cri','rep','om','s10',")
r("'mna','qm','clf','sb','clc','cri','rep','om'])","'mna','qm','cch','clf','sb','clc','cri','rep','om'])")
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
# grave : la piece tombe (perdu), ou l'autre a maintenant un mat force qu'il n'avait pas
q("warn=bad||q[1]=='q2';if(bad&&","warn=bad||q[1]=='q2';const tais=cchG()&&!(warn&&pe)&&!(ck.s>25e3&&c0.s>-25e3);if(bad&&!tais&&")
q("B.shake();mood='ok';said=ph('bad')","if(!tais){B.shake();mood='ok';said=ph('bad')}")
q("me0?'q0':q[1],x);if(!busy","me0?'q0':q[1],x);if(tais){bad=warn=false;note='';cn=''}if(!busy")
q("C'est ce que je jouerais. ${expl(g.fen(),ht,true,'sac')}</p>`:txC()?","C'est ce que je jouerais. ${expl(g.fen(),ht,true,'sac')}</p>`:cchG()?warn&&cn?cn+txPq(note):'':txC()?")
h=h[:i]+b+h[j:]
r("${txC()?'Kavi te signale tes erreurs, avec le meilleur coup.':","${cchG()?'Kavi te signale les gaffes. Le reste attend le bilan.':txC()?'Kavi te signale tes erreurs, avec le meilleur coup.':")
open('studio/app.html','w').write(h)
