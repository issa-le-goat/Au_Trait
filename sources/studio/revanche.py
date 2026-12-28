"""Non-stop : un probleme deja rate s'annonce, et se fete quand il est repris. L'XP ne change pas."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const nsCons=p=>{if(P.ns.ca&&P.ns.g=='g')return`${p.side=='w'?'Les blancs jouent':'Les noirs jouent'}. Celle-là, tu l'as ratée.<small>${p.err?`Ta partie ${esc((ERR().find(e=>e.i==p.err)||{}).o||'').replace(/^Contre /,'contre ')}`:'À toi de la reprendre.'}</small>`;",
"""/* deja rate : une gaffe de ses parties, ou un probleme garde dans les revisions apres une erreur */
const nsRev=p=>!p.co&&!p.ouv&&(!!p.err||!!SR()['p:'+p.k]);
const nsCons=p=>{if(nsRev(p))return`Celle-là, tu l'as ratée. Ta revanche ?<small>${p.side=='w'?'Les blancs jouent':'Les noirs jouent'}${p.err?`. Ta partie ${esc((ERR().find(e=>e.i==p.err)||{}).o||'').replace(/^Contre /,'contre ')}`:''}.</small>`;""")
r("p=nsDe(S.k),vieux=","p=nsDe(S.k),rev=nsRev(p),vieux=")
r("dire(`${nm?`<small class=\"nst\">${esc(nm)}</small>`:''}${esc(pbCourt(p))||'C\\'est ça !'}`,'ok');","dire(rev&&r.ok?`Revanche prise !<small>${esc(pbCourt(p))||'C\\'est ça !'}</small>`:`${nm?`<small class=\"nst\">${esc(nm)}</small>`:''}${esc(pbCourt(p))||'C\\'est ça !'}`,'ok');if(rev&&r.ok)journal('nonstop_revanche');")
open('studio/app.html','w').write(h)
