"""Lecons et premiers pas : on reprend a l'etape ou on s'est arrete. P.rpl {'pas-tour':4, 'l-18':2}, la derniere en dernier. Rien de garde a la premiere etape, ni une fois la lecon finie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== premiers pas : du tout premier regard","""const rpLit=(k,n)=>{const j=(P.rpl||{})[k];return j>0&&j<n?j:0},rpMet=(k,j)=>{const R=P.rpl=P.rpl||{};if(!j&&!(k in R)||j&&R[k]===j&&Object.keys(R).pop()==k)return;delete R[k];if(j)R[k]=j;save()},
rpN=k=>k[0]=='p'?(PAS.find(p=>'pas-'+p.k==k)||{e:[]}).e.length:(LESS[k.slice(2)]||{s:[]}).s.length,rpT=k=>{const j=rpLit(k,rpN(k));return j?`Reprendre à l'étape ${j+1}`:''},
rpDer=()=>Object.keys(P.rpl||{}).reverse().find(k=>rpLit(k,rpN(k))),rpNom=k=>k[0]=='p'?PAS.find(p=>'pas-'+p.k==k).N:LESS[k.slice(2)].t,
rpMot=j=>`<p class="rpm" role="status">Tu reprends à l'étape ${j+1}. <button class="chg" id="rpd">Depuis le début</button></p>`;
/* ==== premiers pas : du tout premier regard""")
# premiers pas
r("vu=[];\n shell(p.T||p.N","vu=[],rp=Z?0:rpLit('pas-'+p.k,M);j=rp;\n shell(p.T||p.N")
r("function etape(){T++;const e=p.e[j];","function etape(){T++;if(!Z)rpMet('pas-'+p.k,j);if(j!=rp)rp=0;const e=p.e[j];")
r("$('#panel').innerHTML=ppEsp(h);$('#panel').scrollTop=0;","if(rp&&!fini)h+=rpMot(j);$('#panel').innerHTML=ppEsp(h);$('#panel').scrollTop=0;if($('#rpd'))$('#rpd').onclick=()=>{j=0;etape()};")
r("function bout(){T++;","function bout(){T++;if(!Z)rpMet('pas-'+p.k,0);")
r("<small>${ppF(p.k)?'Fait':'À faire'}</small>","<small>${rpT('pas-'+p.k)||(ppF(p.k)?'Fait':'À faire')}</small>")
r("s:n&&k!='plateau'?'Continuer les premiers pas':'Ta première leçon'","s:rpT('pas-'+k)||(n&&k!='plateau'?'Continuer les premiers pas':'Ta première leçon')")
r("s:'Continuer les premiers pas',m:ppMini(r)","s:rpT('pas-'+r.k)||'Continuer les premiers pas',m:ppMini(r)")
# lecons
r("function playL(i,j=0){const l=LESS[i],","function playL(i,j){let rp=0;if(j===undefined)rp=j=rpLit('l-'+i,LESS[i].s.length);rpMet('l-'+i,j);const l=LESS[i],")
r("(ok&&end?`<h2 class=\"good\">Leçon terminée</h2>`:'');if(ok&&end&&!playL.p){","(ok&&end?`<h2 class=\"good\">Leçon terminée</h2>`:'')+(rp&&!msg?rpMot(j):'');if($('#rpd'))$('#rpd').onclick=()=>playL(i,0);if(ok&&end)rpMet('l-'+i,0);if(ok&&end&&!playL.p){")
r("l.jeu&&(P.fle||{})[i-FIN0]?'Position réussie'","rpT(k)?rpT(k):l.jeu&&(P.fle||{})[i-FIN0]?'Position réussie'")
r("${P.lvl===0&&ppNx()?rcG('pas-'+ppNx()","${rpDer()?rcG(rpDer(),rpT(rpDer()),rpNom(rpDer())):P.lvl===0&&ppNx()?rcG('pas-'+ppNx()")
r("un('cl',x=>int(x,0,1));","un('cl',x=>int(x,0,1));un('rpl',x=>ob(x)&&Object.keys(x).length<=60&&Object.keys(x).every(k=>/^(pas-[a-z]{2,12}|l-\\d{1,2})$/.test(k)&&int(x[k],1,40)));")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".rpm{display:flex;flex-wrap:wrap;align-items:center;gap:0 10px;margin:4px 0 0;font-size:15px}.rpm .chg{min-height:44px;margin:0}
"""+h[i:]
open('studio/app.html','w').write(h)
