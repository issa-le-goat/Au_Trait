"""F9 : ma semaine et mon rendez-vous."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageU(){",open('studio/semaine.js').read()+"function pageU(){")
r("function seFin(){const S=P.sea,D=day();S.f=1;","function seFin(){const S=P.sea,D=day();smFini(S.d);S.f=1;")
r("if(h=='progres')return pageH();","if(h=='progres')return pageH();if(h=='semaine')return pageW();")
r("['empreintes','Mes empreintes',(P.em||[]).length?`","['semaine','Ma semaine',smOn()?smTxt():'Choisir mon rythme'],['empreintes','Mes empreintes',(P.em||[]).length?`")
r("<div id=\"kc\">${coachCard()}</div>","<div id=\"kc\">${coachCard()}</div>${smCarte()}")
r(" bkCBind();A.th="," bkCBind();smBind();A.th=")
r("'ada','sea','hid'])if","'ada','sea','hid','sem'])if")
r("'bot','ps','imp'])if(P[k]==null","'bot','ps','imp','sem'])if(P[k]==null")
r("hMerge(R,N);","hMerge(R,N);if(Array.isArray(R.fait))P.fait=smTri([...smF(),...R.fait]);")
r("un('sea',x=>","un('fait',x=>Array.isArray(x)&&x.length<=60&&x.every(hJ));un('sem',x=>ob(x)&&Object.keys(x).every(k=>/^(n|h|jours|pause|non|vu|u|q|k|r)$/.test(k))&&(x.n===undefined?x.h===undefined:int(x.n,2,5)&&int(x.h,8,21)&&Array.isArray(x.jours)&&x.jours.length>0&&x.jours.length<8&&new Set(x.jours).size==x.jours.length&&x.jours.every(i=>int(i,1,7)))&&(x.pause===undefined||hJ(x.pause))&&(x.vu===undefined||hJ(x.vu))&&(x.u===undefined||/^[a-z0-9]{8}$/.test(x.u))&&(x.q===undefined||int(x.q,0,1e5))&&(x.k===undefined||/^[1-7]{1,7}-\\d{1,2}$/.test(x.k)));un('sea',x=>")
r(".hg text{font:600 13px Figtree,sans-serif;fill:var(--zs)}",".hg text{font:600 13px Figtree,sans-serif;fill:#fff;fill-opacity:.85}")
r(".hg{overflow:hidden;",".hg{overflow:hidden;max-width:720px;")
# menu et glissements : la page deplacee sur le cote ne doit pas agrandir l'ecran du telephone
r("body.dw{overflow:hidden}","html{overflow-x:hidden}html.dwl{overflow:hidden}")
r("if(o){on.add('dw');","document.documentElement.classList.toggle('dwl',!!o);if(o){on.add('dw');")
i=h.index('</style>\n<svg width')
h=h[:i]+""".ryt{margin-top:22px}.smr{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin:0;padding:0;list-style:none;max-width:380px}.smr li{position:relative;display:grid;place-items:center;aspect-ratio:1;border-radius:50%;background:var(--z3);color:#fff}.smr li::before{content:"";position:absolute;inset:0;border-radius:50%;background:var(--za);opacity:0}.smr .f::before{opacity:1}.smr .t{outline:2px solid var(--zs);outline-offset:2px}.smr b{position:relative;font-weight:700;font-size:15px}.smr svg{display:block;width:22px;height:22px;fill:none;stroke:var(--zi);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}.smr .n::before{animation:smr .2s ease-out}@keyframes smr{from{opacity:0;transform:scale(.3)}}.lite .smr .n::before{animation:none}.ryt>p{display:flex;justify-content:space-between;align-items:center;gap:12px;font-weight:600;margin-top:6px}.ryt>p button{min-height:44px;padding:0 4px;text-decoration:underline;color:var(--zs);font-weight:600}.smw>p{display:block;font-weight:400;max-width:62ch;line-height:1.5;margin-top:10px}.smw #smt{font-weight:700;font-size:18px}.ryt select{min-height:48px;margin-top:10px;padding:0 14px;border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 16px Figtree,sans-serif}.ryt h3{margin-top:16px}.smw summary{min-height:44px;display:flex;align-items:center;font-weight:600;cursor:pointer;text-decoration:underline}.smw details p{max-width:62ch;line-height:1.5;margin-bottom:8px}#smj{flex-wrap:wrap;overflow:visible}#smj+.act{margin-top:14px}#smp{padding:4px 18px 18px;border-radius:20px;background:var(--z1)}
"""+h[i:]
open('studio/app.html','w').write(h)
