"""L'accueil « Les raccourcis » : une action, six raccourcis au choix, le reste range sur deux pages. Barre du bas posee."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index('function homeO(){');j=h.index('function pageO(o){',i)
h=h[:i]+open('studio/accueil2.js').read()+h[j:]
r("if(h=='importer')return pageI();","if(h=='importer')return pageI();if(h=='jour')return pageJour();if(h=='repertoire')return pageRep();if(h=='raccourcis')return pageRac();")
r("""<button class="back" data-go="ouvertures">‹ Ouvertures</button>""","""<button class="back" data-go="repertoire">‹ Ouvertures</button>""")
r("return location.hash=='#ouvertures'||!location.hash?route():go('ouvertures')}","return location.hash=='#repertoire'?route():go('repertoire')}")
r("un('cq',x=>int(x,0,5));","un('cq',x=>int(x,0,5));un('rac',x=>Array.isArray(x)&&x.length>0&&x.length<7&&new Set(x).size==x.length&&x.every(k=>typeof k=='string'&&Object.hasOwn(RAC,k)));")
r("if(P.cq==null&&R.cq!=null)P.cq=R.cq;","if(P.cq==null&&R.cq!=null)P.cq=R.cq;if(P.rac==null&&R.rac)P.rac=R.rac;")
# le menu : le mode clair, les ouvertures, la recherche
r('<button class="dj" ','<div class="dmt"><span>Mode clair</span>${tour()}</div><button class="dj" ')
r("""<div class="dl2">${[['reviser',""","""<div class="dl2">${[['repertoire','Ouvertures',rcSu()+'/'+rcTo,'Q'],['reviser',""")
r("b.innerHTML='<button></button><b></b>'","b.innerHTML='<button></button><button id=\"chx\" aria-label=\"Rechercher\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"10.500\" cy=\"10.500\" r=\"6.500\"/><path d=\"M15.500 15.500 21 21\"/></svg></button><b></b>'")
r("x.onclick=()=>p?go(p):drawer(1);","x.onclick=()=>p?go(p):drawer(1);$('#chx').hidden=!!p;$('#chx').onclick=()=>$('#sheet')?closeAll():openSheet();")
r("if(e.key=='Escape'){closeAll();$('#plus').focus()}","if(e.key=='Escape'){closeAll();($('#plus').getClientRects().length?$('#plus'):$('#chx')).focus()}")
r("[...TABS.map(t=>[t[0],t[1],'Onglet',t[2]]),","[...TABS.map(t=>[t[0],t[1],'Onglet',t[2]]),['repertoire','Toutes les ouvertures','Accueil','wN'],['jour','Ma journée, position du jour','Accueil','wQ'],['raccourcis','Choisir mes raccourcis','Accueil','wR'],")
r("const b=$('.top>.tour');b.focus({preventScroll:true});setTimeout(()=>modeMet(b),calm()?0:450)","P.cl=1;save();setTh();journal('mode_clair',{clair:true})")
r("Tu reviens en arrière en touchant la tour.","Tu reviens en arrière dans le menu.")
# les ouvertures en tete des lecons, le pied de page au profil
r("""list('mats',top_('Leçons','Quoi faire après l\\'ouverture, et comment finir une partie gagnée.','','aB')+`</div></header><div class="g"><div class="in">""","""list('mats',top_('Leçons','Les ouvertures, quoi faire après, et comment finir une partie gagnée.','','aB')+`</div></header><div class="g"><div class="in"><h2 class="sec">Ouvertures</h2><div class="mn"><button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button></div>""")
r("""<div id="cz"></div></div></div>`);stat();""","""<div id="cz"></div>${rcPied()}</div></div>`);stat();rcPiedB();""")
r("'.home .lvb,#list .cont,#kc>*,#list .ryt,#list .nums,#bkc'","'.home .lvb,#list .rcg,#kc>*,.rct>*,#list .hq>.hl>.chg,#bkc'")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""/* accueil : un damier a plat, la piece posee dessus */
.top{--d1:color-mix(in srgb,var(--za) 78%,var(--zg));--d2:color-mix(in srgb,var(--za) 30%,var(--zg));--d3:color-mix(in srgb,var(--za) 8%,var(--zg));--q:min(25vw,112px)}.cl .top{--d1:color-mix(in srgb,var(--za) 55%,#fff);--d2:color-mix(in srgb,var(--za) 20%,#fff);--d3:color-mix(in srgb,var(--za) 7%,#fff)}
#list .top{background:var(--zg)}#list .top::before{-webkit-mask:none;mask:none;background:linear-gradient(var(--d1),var(--d1)) 100% 0,linear-gradient(var(--d3),var(--d3)) calc(100% - 2*var(--q)) 0,linear-gradient(var(--d2),var(--d2)) calc(100% - var(--q)) var(--q),linear-gradient(var(--d3),var(--d3)) calc(100% - 3*var(--q)) var(--q),linear-gradient(var(--d2),var(--d2)) 100% calc(2*var(--q)),linear-gradient(var(--d3),var(--d3)) calc(100% - 2*var(--q)) calc(2*var(--q))!important;background-size:calc(var(--q) + .5px) calc(var(--q) + .5px)!important;background-repeat:no-repeat!important}#list .top::after{display:none}
#list .top.home{padding-bottom:0}.top.home .in,.home .in{min-height:252px;padding-bottom:18px}#list .home h1+p{min-height:0;font-size:16px;line-height:1.45}#list .cvb{bottom:6px;height:290px;right:-26px}
.in.hq{padding-top:12px}#list .rcg{display:block;width:100%;min-height:66px;margin:0;padding:9px 16px;text-align:center;line-height:1.2;background:var(--za);color:var(--zi)}.rcg small{display:block;font-size:14px;font-weight:600}.rcg b{display:block;font:800 21px/1.2 Gabarito,Figtree,sans-serif;overflow-wrap:anywhere}
.rct{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:14px}.rct>button{display:flex;flex-direction:column;justify-content:space-between;gap:10px;min-height:98px;padding:13px 14px;border-radius:16px;background:var(--z1);color:var(--zx);text-align:left;transition:transform .15s var(--e),background-color .2s}.rct>button:active{transform:scale(.97)}.rct svg,.rcc svg{width:26px;height:26px;flex:none;fill:none;stroke:currentColor;stroke-width:2.200;stroke-linecap:round;stroke-linejoin:round}.rct b{display:block;font-size:16px;line-height:1.25}.rct small{display:block;font-size:14px;line-height:1.3;color:var(--zs)}
@media(hover:hover){.rct>button:hover{background:var(--z5)}}.cl .rct>button{background:#eef2f8}.cl .rct small{color:var(--zx);opacity:.8}.cl .rct>button:hover{background:#dfe7f4}
.hq .mn{margin-top:10px}.hq>.hl>.chg{margin-top:4px}
.rcc{display:grid;gap:8px;margin:10px 0 18px}.rcc button{display:flex;align-items:center;gap:14px;min-height:56px;padding:8px 14px;border-radius:14px;background:var(--z1);color:var(--zx);text-align:left}.rcc b{flex:1;font-size:17px}.rcc em{width:30px;height:30px;border-radius:50%;border:2px solid currentColor;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:16px}.rcc [aria-pressed=true]{background:var(--za);color:var(--zi)}.rcc [aria-pressed=true] em{background:var(--zi);color:var(--zq);border-color:var(--zi)}.cl .rcc [aria-pressed=false]{background:#eef2f8}#rcs{margin:0;font-weight:700}
.dmt{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 8px 4px 12px;font-weight:700;color:var(--zx)}
@media(min-width:700px){.rct{grid-template-columns:repeat(3,minmax(0,1fr))}.top.home .in{min-height:300px}#list .cvb{height:320px;right:3%}}@media(max-width:359px){#list .cvb{height:250px}}
/* telephone : la barre du bas est posee au bord, elle ne cache plus le contenu. La recherche passe en haut */
@media(max-width:999px){body #tabs,body.dw #tabs{left:0;right:0;bottom:0;width:100%;transform:none;display:block;pointer-events:auto;background:var(--zg);border-top:1px solid rgb(var(--zxr)/.14);padding:0 6px env(safe-area-inset-bottom,0px)}body.dw #tabs{transform:translateY(130px)}body #tabs>.pil{width:100%;max-width:560px;margin:auto;padding:4px 0;border-radius:0;background:none!important;box-shadow:none!important}body #tabs>#plus{display:none}body #tabs .nth{background:none}.pil button{border-radius:12px}body #tabs .pil button{min-height:58px;gap:2px;color:var(--zx)!important;opacity:.7}body #tabs .pil :is([aria-current],[data-on]){opacity:1;font-weight:700}#list{padding-bottom:calc(92px + env(safe-area-inset-bottom,0px))}
body #tabs.sm .pil{width:100%}body #tabs.sm .pil button:not([aria-current]){max-width:120px;padding:0 5px;opacity:.7;flex:1 1 auto}body #tabs.sm .pil [aria-current]{display:grid;gap:2px;width:auto;flex:1 1 auto}}
@media(min-width:1000px){#chx{display:none!important}.in.hq{max-width:1200px}#list{padding-bottom:120px}}
"""+h[i:]
open('studio/app.html','w').write(h)
