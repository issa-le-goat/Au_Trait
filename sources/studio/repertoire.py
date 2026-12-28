"""Mon repertoire : une ouverture avec les Blancs, une contre e4, une contre d4. Les revisions commencent par elles."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageOuv(){",open('studio/repertoire.js').read()+"function pageOuv(){")
r("""${ovBloc()}${neuf()?'':'<button class="act sec2" id="rnd">""","""${repBloc()}<h2 class="sec">Toutes les ouvertures</h2>${ovBloc()}${neuf()?'':'<button class="act sec2" id="rnd">""")
r(" ovLie();\n if($('#rnd'))"," ovLie();repLie();\n if($('#rnd'))")
r(".sort((a,b)=>'eop'.indexOf(a[0])-'eop'.indexOf(b[0]))}",".sort((a,b)=>rg(a)-rg(b))}")
r("function due(){const n=Date.now();","function due(){const n=Date.now(),I=repId(),rg=k=>k[0]=='o'&&I.includes(k.slice(2,k.lastIndexOf('-')))?-1:'eop'.indexOf(k[0]);")
# le plan du jour choisit d'abord dans le repertoire
r("S['o:'+k].d<=n).sort((a,b)=>S['o:'+a].d-S['o:'+b].d)[0];if(du)return{k:du,p:'C\\'est le jour de la revoir.'};","S['o:'+k].d<=n).sort((a,b)=>(repA(a)?0:1)-(repA(b)?0:1)||S['o:'+a].d-S['o:'+b].d)[0],rp=k=>repA(k)?' Elle est dans ton répertoire.':'';if(du)return{k:du,p:'C\\'est le jour de la revoir.'+rp(du)};")
r("const co=toutes.find(k=>P.o[k]==1);if(co)return{k:co,p:'Commencée, pas encore sue par cœur.'};","const co=repTri(toutes).find(k=>P.o[k]==1);if(co)return{k:co,p:'Commencée, pas encore sue par cœur.'+rp(co)};")
r("const nv=[...ORD[P.lvl||0]].flatMap(id=>","const nv=[...repId(),...ORD[P.lvl||0]].flatMap(id=>")
r("if(nv)return{k:nv,p:'La prochaine à découvrir.'}","if(nv)return{k:nv,p:repA(nv)?'La suite de ton répertoire.':'La prochaine à découvrir.'}")
r("un('epz',x=>","un('rep',x=>ob(x)&&Object.keys(x).every(k=>/^[wed]$/.test(k)&&OPENINGS.some(o=>o.id==x[k])));un('epz',x=>")
r("'rap','epz','s10',","'rap','epz','rep','om','s10',")
r("for(const k of['el','en','tt','lvl','bot','ps','imp','sem'])","for(const k of['el','en','tt','lvl','bot','ps','imp','sem','epz','fle','rep','om'])")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#rep .rpc{display:flex;flex-wrap:wrap;gap:8px;padding:12px 0 14px;overflow:visible}#list #rep .rpc button{display:inline-flex;align-items:center;width:auto;min-height:44px;margin:0;padding:0 14px;border:0;border-radius:calc(12px*var(--sq,1));background:var(--sh2);color:var(--shx);font-size:15px;font-weight:600}#list #rep .rpc [aria-pressed=true]{background:var(--za);color:var(--zi,#fff)}#list #rep .rpc [data-go]{background:none;text-decoration:underline}#rep .rpc[hidden]{display:none}#rep .mn [aria-expanded=true] i{transform:rotate(90deg)}
"""+h[i:]
open('studio/app.html','w').write(h)
