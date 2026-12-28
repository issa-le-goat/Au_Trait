"""Mon habitude de la semaine, dans Ma journee : une seule, tiree des vraies parties, un exercice de trois positions par jour, et les erreurs par partie avant et apres."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageJour(){",open('studio/semaine-habitude.js').read()+"function pageJour(){")
r("<div id=\"kc\">${coachCard()}</div>${smCarte()}","<div id=\"kc\">${coachCard()}</div>${hbCarte()}${smCarte()}")
r(" jbBind();smBind();kcBind()}"," jbBind();smBind();kcBind();hbBind()}")
r("['jour','Ma journée, position du jour','Accueil','wQ'],","['jour','Ma journée, position du jour','Accueil','wQ'],['jour','Mon habitude de la semaine','Ma journée','wN'],")
# trois positions au lieu de dix pour « En prise ? »
r("epEn=()=>P.epz&&P.epz.c&&P.epz.c.m.length<EPN?P.epz.c:null;","epL=()=>P.epz.c.l.length,epEn=()=>P.epz&&P.epz.c&&P.epz.c.m.length<epL()?P.epz.c:null;")
r("function pageEp(){const T1=T;if(!epEn())epNeuve();","function pageEp(){const T1=T;if(!A.hbx&&P.epz&&P.epz.c&&epL()==3){P.epz.c=P.epz.o;delete P.epz.o}if(!epEn())epNeuve();")
r("shell(`${i+1} sur ${EPN}`,'En prise ?'","shell(`${i+1} sur ${epL()}`,'En prise ?'")
r("der=i+1>=EPN,z=P.epz","der=i+1>=epL(),z=P.epz")
r("function epFin(){const z=P.epz,C=z.c,","function epFin(){if(epL()==3){const z=P.epz;hbFait();z.c=z.o;delete z.o;if(!z.c)delete z.c;A.hbx=null;save();return go('jour')}const z=P.epz,C=z.c,")
r("[[der?'Voir mon score':'Suivant',()=>{T++;der?epFin():pageEp()},'pri']]","[[der?epL()==3?'C\\'est fait pour aujourd\\'hui':'Voir mon score':'Suivant',()=>{T++;der?epFin():pageEp()},'pri']]")
r("  ctl(enSea()?seBtn():Q?[[Q.length?'Révision suivante':'Terminer',nextRev,'pri']]:[['Toutes',()=>go('menaces'","  const hx=!Q&&!enSea()&&hbMn(id);ctl(hx?hx:enSea()?seBtn():Q?[[Q.length?'Révision suivante':'Terminer',nextRev,'pri']]:[['Toutes',()=>go('menaces'")
r("Array.isArray(x.c.l)&&x.c.l.length==10&&","Array.isArray(x.c.l)&&(x.c.l.length==10||x.c.l.length==3)&&")
r("un('pvu',x=>","un('hb',x=>ob(x)&&!!TH[x.c]&&int(x.t,0,9e15)&&int(x.n,0,1e4)&&int(x.g,1,99)&&ob(x.b)&&int(x.b.n,0,1e4)&&int(x.b.g,1,99)&&Array.isArray(x.j)&&x.j.length<99&&x.j.every(hJ));un('pvu',x=>")
r("'qn','pvu','cch','kv',","'qn','pvu','hb','cch','kv',")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".hbc .hbt{font-size:18px;color:var(--ink);margin:8px 0}.hbc dl{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}.hbc dl div{min-width:0}.hbc dt{font-size:14px;color:var(--soft)}.hbc dd{margin:0;font-size:15px}.hbc dd b{font-size:24px;display:block;line-height:1.15}.hbc .hbf{font-weight:700;color:var(--ink);margin-top:12px}
"""+h[i:]
open('studio/app.html','w').write(h)
