"""Le coffret attend la fin : jamais en plein ecran pendant Non-stop, Serie de 10, Course ou une revision, et garde (P.cof) si on quitte avant."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function unlock(a,b,fini){document.querySelector('.unl')?.remove();","""/* ce qui se joue a la chaine : rien ne s'ouvre par-dessus */
const rythme=()=>!!(A.ch||A.rev||enSea()||enNs())||!$('#play').hidden&&/^#(serie10|course|enprise|p-|c-|e-|l-|finale-|ecart-|repondre-|pas-|oc-|declic-)/.test(location.hash);
function unlock(a,b,fini){A.ul=a;document.querySelector('.unl')?.remove();""")
r("bye=()=>{const vu=st>1;st=9;","bye=()=>{const vu=st>1;st=9;A.ul=0;")
r("if(q)return{n:n+bonus,bonus,b0,a,b,x:P.xp};","if(b>a)A.ul=A.ul||a;if(q)return{n:n+bonus,bonus,b0,a,b,x:P.xp};")
r("<span>${bonus?'Programme du jour terminé !':'Niveau '+a}</span>","<span>${b>a&&rythme()?`Niveau ${b}. Un coffret t'attend.`:bonus?'Programme du jour terminé !':'Niveau '+a}</span>")
r("if(A.ch||enSea()||enNs()||/^#(pas|oc|declic)-/.test(location.hash)){if(b>a)A.ul=A.ul||a;return}","if(rythme())return;")
r("if(A.ch||enSea()||/^#(pas|oc|declic)-/.test(location.hash)||$('#play .fch')","if(rythme()||$('#play .fch')")
r("if(A.ul&&!A.ch){const u=A.ul;A.ul=0;setTimeout(function att(){if(!$('#play').hidden)A.ul=A.ul||u;else if(document.querySelector('#intro,#ob,#cqs,.unl'))setTimeout(att,500);else unlock(u,lvOf(P.xp))},calm()?0:600)}","if(A.ul&&!A.ch&&!A.ult){A.ult=1;setTimeout(function att(){if(!$('#play').hidden||!A.ul){A.ult=0;return}if(!ready&&!failed||document.querySelector('#intro,#ob,#cqs,.unl'))return setTimeout(att,500);A.ult=0;const u=A.ul,l=lvOf(P.xp);if(u<l)unlock(u,l);else A.ul=0},calm()?0:600)}")
r("coffre=v=>{if(!e.isConnected||","coffre=v=>{if(v!==1&&(A.rev||enSea()))return;if(!e.isConnected||")
r("if(A.cqd){const d=location.hash.slice(1);","if(A.cqd&&!(A.rev||enSea()||A.ch)){const d=location.hash.slice(1);")
i=h.rindex('</style>\n<svg width');h=h[:i]+'.xpt{width:max-content;max-width:calc(100vw - 24px)}.xpt span{white-space:nowrap}\n'+h[i:]
open('studio/app.html','w').write(h)
