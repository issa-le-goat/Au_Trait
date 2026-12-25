"""F8 : mes progres."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageU(){",open('studio/progres.js').read()+"function pageU(){")
r("t[0]++;if(ok)t[1]++;return d}","t[0]++;if(ok)t[1]++;hNote(p,ok);return d}")
r("b=s?Math.min(5,s.b+1):0;SR()[k]={b,d:","b=s?Math.min(5,s.b+1):0,a=apNote(k,s);SR()[k]={...(a?{a}:{}),b,d:")
r("if(h=='confidentialite')return pageV();","if(h=='confidentialite')return pageV();if(h=='progres')return pageH();")
r("function route(){","function route(){if(location.hash!='#progres')A.hv=0;")
r("<div class=\"mn\">${[['empreintes','Mes empreintes',","<div class=\"mn\">${[['progres','Mes progrès','Ce que tu retiens, et quoi travailler'],['empreintes','Mes empreintes',")
# Elo masque partout
r("`Niveau ${l}, ${EL()} Elo en problèmes.`","`Niveau ${l}${P.hid?'':`, ${EL()} Elo en problèmes`}.`")
r("'Problème à mon niveau',EL()+' Elo','bQ'","'Problème à mon niveau',eloT()||'Choisi pour toi','bQ'")
r("Niveau ${lv}, ${EL()} Elo<","Niveau ${lv}${P.hid?'':`, ${EL()} Elo`}<")
r("if(d)dl=`<p class=\"dl\">","if(d&&!P.hid)dl=`<p class=\"dl\">")
r("`${+r.el||0} Elo, niv. ","`${r.id==mine&&P.hid?'':`${+r.el||0} Elo, `}niv. ")
r("P.o=mx(P.o||{},R.o);","hMerge(R,N);P.o=mx(P.o||{},R.o);")
r("'dif','ada','sea'])if","'dif','ada','sea','hid'])if")
r("un('sea',x=>","un('h',x=>Array.isArray(x)&&x.length<=400);if(o.h)o.h=o.h.filter(x=>hOk(x)&&(x[3]===undefined||ob(x[3])&&x[3].s>=0&&ob(x[3].t)&&Object.values(x[3].t).every(t=>Array.isArray(t)&&int(t[0],0,1e4)&&int(t[1],0,t[0]))));un('ap',x=>Array.isArray(x)&&x.length<=500&&x.every(y=>Array.isArray(y)&&hJ(y[0])&&/^[eo]$/.test(y[1])));un('hid',x=>int(x,0,1));un('sea',x=>")
# le coffret n'arrive jamais sur un exercice deja commence
r("setTimeout(()=>unlock(u,lvOf(P.xp)),calm()?0:600)","setTimeout(()=>{if($('#play').hidden)unlock(u,lvOf(P.xp));else A.ul=A.ul||u},calm()?0:600)")
r("setTimeout(()=>unlock(a1,b),1900)","setTimeout(()=>{if(A.ch||enSea()||/^#(pas|oc)-/.test(location.hash))A.ul=A.ul||a1;else unlock(a1,b)},1900)")
i=h.index('</style>\n<svg width')
h=h[:i]+""".hp>p{max-width:62ch;line-height:1.5;margin-top:8px}.hp .say2{font-size:19px;font-weight:700;margin-top:14px}.hg{overflow:hidden;margin-top:12px;border-radius:18px;background:var(--z1)}.hg svg{display:block}.hg text{font:600 13px Figtree,sans-serif;fill:var(--zs)}.hg .hv{font-size:17px;font-weight:800;fill:#fff}.hg .hc{fill:none;stroke:var(--zl);stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.hg .ho{stroke:var(--zt);stroke-width:1}.hg circle{fill:var(--zl)}#hd summary{min-height:44px;display:flex;align-items:center;font-weight:600;cursor:pointer;text-decoration:underline}.ht{max-height:320px;overflow-y:auto}.ht table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}.ht th,.ht td{text-align:left;padding:9px 6px;border-bottom:1px solid var(--zt)}
"""+h[i:]
open('studio/app.html','w').write(h)
