"""F1 : problemes au bon niveau. Difficulte choisie, points faibles expliques, duels figes."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# les defis tirent dans une liste figee : ajouter des problemes ne change pas les anciens codes
r("L=PUZZLES.filter(p=>p.r>650&&p.r<1900&&p.s.length<6&&p.c!='celebres').sort((a,b)=>a.k<b.k?-1:1),o=[]","L=DUELS.map(k=>PUZZLES.find(p=>p.k==k)).filter(Boolean),o=[]")
r("function five(seed){","const DUELS="+open('studio/duels.json').read()+";\nfunction five(seed){")
i=h.index("function mixPick(){");j=h.index("\n",i)
h=h[:i]+"""/* reussite visee : environ 80, 75 ou 60 %. ecart = niveau du probleme - niveau du joueur */
const DIF={t:['Tranquille',-240],e:['Équilibré',-190],c:['Corsé',-70]};
function mixPick(plus=0,sauf=[]){const w=P.ada===0?{}:Object.fromEntries(weak().filter(x=>x[1]<.7)),tg=EL()+(DIF[P.dif]||DIF.e)[1]+plus+Math.random()*160-80;let m=null,ms=1e9;
 for(const p of PUZZLES){if(!p.r||p.c=='pion'||p.soft||P.p[p.k]||p.k==(P.last||{}).p||sauf.includes(p.k))continue;const s=Math.abs(p.r-tg)-(p.c in w?Math.min(60,(.7-w[p.c])*150):0);if(s<ms){ms=s;m=p}}
 if(!m||Math.abs(m.r-tg)>320)return null;A.mw=m.c in w?m.c:null;return m}"""+h[j:]
r("const mix=()=>{A.mix=true;go('p-'+mixPick().i)};","const mix=(d=0)=>{const p=mixPick(d);if(!p){A.mxv=1;return location.hash=='#problemes'?route():go('problemes')}A.mix=true;go('p-'+p.i)};")
r("$('#mix').onclick=mix}","""$('#mix').onclick=()=>mix();$('#dif').onclick=e=>{const b=e.target.closest('[data-d]');if(!b)return;P.dif=b.dataset.d;save();document.querySelectorAll('#dif button').forEach(x=>x.setAttribute('aria-pressed',x==b));$('#mxs').textContent={t:'Environ 8 réussis sur 10.',e:'Environ 3 réussis sur 4.',c:'Environ 6 réussis sur 10.'}[P.dif]}}""")
r("""<button class="act" id="mix">Problème à mon niveau</button></div></header>""","""<button class="act" id="mix">Problème à mon niveau</button><div class="chips" id="dif" role="group" aria-label="Difficulté">${Object.entries(DIF).map(([k,[t]])=>`<button data-d="${k}" aria-pressed="${k==(DIF[P.dif]?P.dif:'e')}">${t}</button>`).join('')}</div><p id="mxs" role="status">${(m=>{A.mxv=0;return m?'Tu as fini les problèmes de ce niveau. Essaie Corsé ou révise.':''})(A.mxv)}</p></div></header>""")
# pourquoi celui-la. Le theme n'est dit qu'apres coup, sinon il devoile l'idee
r("$('#panel').innerHTML=h;$('#panel').scrollTop=done?0:1e4;","if(A.mix&&(done||!k))h=`<p class=\"mx${A.mxa==p.k?'':' in'}\">${A.mw!=p.c?'Choisi pour ton niveau':done?`Choisi parce que tu rates souvent les ${CATS.find(c=>c[0]==p.c)[1].toLowerCase()}`:'Choisi pour travailler un de tes points faibles'}</p>`+h;A.mxa=p.k;$('#panel').innerHTML=h;$('#panel').scrollTop=done?0:1e4;")
r("if(!cl)A.st=0;const d=rate(p,cl)","if(!cl)A.st=0;A.ko=cl?0:(A.ko||0)+1;const d=rate(p,cl)")
r(":done?[['Recommencer',()=>playP(i)],[A.mix||nxt?",":done?[['Recommencer',()=>playP(i)],['Terminer',()=>go(A.mix||!P.last.c?'problemes':'c-'+p.c)],...(A.mix&&A.ko>2?[['Un plus facile',()=>{A.ko=0;mix(-150)}]]:[]),[A.mix||nxt?")
# reglage dans le profil
r("Je t'en donne un peu plus dans les problèmes au hasard.","${P.ada===0?'':'Je t\\'en donne un peu plus dans les problèmes à ton niveau.'}")
r("\n ${sSet()}<h2 class=\"sec\">Animations</h2>","\n <h3 style=\"margin-top:18px\">Adapter à mes points faibles</h3><p class=\"foot\">Les thèmes que tu rates reviennent un peu plus souvent dans « Problème à mon niveau ».</p><div class=\"chips\" id=\"ada\" role=\"group\" aria-label=\"Adapter à mes points faibles\">${[[1,'Oui'],[0,'Non']].map(([v,t])=>`<button data-v=\"${v}\" aria-pressed=\"${v==(P.ada===0?0:1)}\">${t}</button>`).join('')}</div>\n ${sSet()}<h2 class=\"sec\">Animations</h2>")
r(" sBind();$('#ltc').onclick="," $('#ada').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.ada=+b.dataset.v;save();document.querySelectorAll('#ada button').forEach(x=>x.setAttribute('aria-pressed',x==b))};\n sBind();$('#ltc').onclick=")
r("'day','bc','th'])","'day','bc','th','dif','ada'])")
r("n=PUZZLES.length>100?PUZZLES.length:493","n=PUZZLES.length>100?PUZZLES.length:NBP")
r("près de 500 problèmes","plus de 700 problèmes")
i=h.index('</style>\n<svg width')
h=h[:i]+""".lite #board.win::after{display:none}#dif{margin-top:12px;flex-wrap:wrap;overflow:visible}#list #mxs{margin-top:8px;min-height:1.5em;font-size:14px}.mx{font-size:14px;font-weight:600;color:var(--zl)}.mx.in{animation:mxi .18s ease-out}@keyframes mxi{from{opacity:0;transform:translateY(6px)}}
"""+h[i:]
import json
h=h.replace("const DIF={","const NBP=%d;const DIF={"%(len(json.load(open('../problemes.json')))+26),1)
open('studio/app.html','w').write(h)
