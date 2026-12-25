"""T4 : garder ses positions preferees."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/garder.js').read()+"function coachCard(){")
r("if(h=='pourquoi')return pageGo();","if(h=='pourquoi')return pageGo();if(h=='positions')return pagePos();if(a[0]=='garde'){let q=h.slice(6);try{q=decodeURIComponent(q)}catch(e){}return playGarde(q)}")
# ou le marque-page apparait
r(":'c-'+p.c);B.flip=p.side=='b';B.init();\n",":'c-'+p.c);if(!Q)favBar(favPb(p));B.flip=p.side=='b';B.init();\n")
r("$('.side').classList.add('sw10');","$('.side').classList.add('sw10');favBar(favPb(p));")
r("shell('Moment clé',b?'Contre '+esc(b.n):'Ta partie','jouer');","shell('Moment clé',b?'Contre '+esc(b.n):'Ta partie','jouer');favBar(favMo(e));")
r("if(R.cas=='sans_faute'&&B.last)","if(L.length>3)R.fav=favVar(key,L,me);if(R.cas=='sans_faute'&&B.last)")
r('</svg></button><div class="fba">','</svg></button>${o.fav?favBt(o.fav,"fvn"):""}<div class="fba">')
r('<p id="jbt" role="status"></p>','<div class="jbh"><p id="jbt" role="status"></p><span id="jbf"></span></div>')
r("const rz=gouCode(p,(A.rz||{})[p.k]||'v');","$('#jbf').innerHTML=favBt(favPb(p));const rz=gouCode(p,(A.rz||{})[p.k]||'v');")
r("['empreintes','Mes empreintes',(P.em||[]).length?","['positions','Mes positions',favN()?`${favN()} gardée${favN()>1?'s':''}`:'Celles que tu veux revoir'],['empreintes','Mes empreintes',(P.em||[]).length?")
r("['empreintes','Mes empreintes, affiches de parties','Profil','wN'],","['positions','Mes positions gardées','Profil','wB'],['empreintes','Mes empreintes, affiches de parties','Profil','wN'],")
r("gouFusion(R);","gouFusion(R);favFusion(R);",1)
r("un('ser',serVal);","""un('ser',serVal);if(ob(Q.fav)){o.fav={};for(const k in Q.fav){const x=Q.fav[k],g=new Chess();if(Object.keys(o.fav).length<1000&&/^[pvm]:/.test(k)&&ob(x)&&/^(pb|var|mo)$/.test(x.t)&&txt(x.f,100)&&g.load(x.f)&&Array.isArray(x.m)&&x.m.length>0&&x.m.length<30&&x.m.every(s=>san(s)&&g.move(s,{sloppy:true}))&&(x.l===''||/^([a-h][1-8]){2}/.test(x.l))&&txt(x.c,20)&&txt(x.n,80)&&int(x.d,0,1e9))o.fav[k]={t:x.t,f:x.f,l:x.l.slice(0,5),m:x.m,c:x.c,n:x.n,d:x.d,v:int(x.v,0,1e9)?x.v:0,g:Array.isArray(x.g)?x.g.filter(s=>txt(s,60)&&[...s].length<=30&&s).slice(0,20):[],gd:int(x.gd,0,1e9)?x.gd:0}}}dic('favx',x=>int(x,0,1e9));""")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".fvb{width:44px;height:44px;flex:none;display:grid;place-items:center;color:var(--zx)}.fvb svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}.fvb .b{fill:currentColor;visibility:hidden;transform-origin:50% 50%}.fvb[aria-pressed=true] .b{visibility:visible}.bar .fvb{margin:0}.fvb.fvn{position:absolute;left:max(8px,env(safe-area-inset-left,0px));top:calc(8px + var(--sat,env(safe-area-inset-top,0px)));width:48px;height:48px;border-radius:14px;background:var(--z1);z-index:1}
.jbh{display:flex;align-items:center;gap:8px}.jbh p{flex:1}#jbf{flex:none;margin-right:-10px}@media(max-width:374px){.bar #cr{display:none}}
.fvf{flex-wrap:wrap;margin-top:20px}.fvg .it{position:relative}.fvo{display:block;width:100%;text-align:left}.fvo .mb{width:100%}.fvl{display:flex;align-items:center;justify-content:space-between;margin-top:auto}.fvr{min-height:44px;padding:0 4px;font-size:14px;font-weight:600;text-decoration:underline;text-underline-offset:3px;color:inherit}.fvg .fvb{color:inherit;margin-right:-6px}
#fvd{position:fixed;inset:0;z-index:70;background:rgb(0 0 0/.55);display:grid;place-items:center;padding:16px}#fvd form{width:min(100%,380px);max-height:80vh;overflow:auto;background:var(--z2);color:var(--zx);border-radius:20px;padding:22px;display:grid;gap:8px}#fvd label{min-height:44px;display:flex;align-items:center;gap:10px;font-weight:600}#fvd input[type=checkbox]{width:22px;height:22px;accent-color:var(--za)}#fvn{min-height:48px;border-radius:12px;padding:0 14px;font-size:16px;background:var(--z1);color:var(--zx);border:1px solid rgb(var(--zxr)/.4);width:100%}
"""+h[i:]
open('studio/app.html','w').write(h)
