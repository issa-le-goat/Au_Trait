# tour 7 : ce que les quatre profils ont trouve de faux. Passe apres bilan-plein.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. « Que menace-t-il ? » : un pion qui arrive au bout est une menace. Et « rien » dit ce qui a ete regarde
r(" const y=pnFourche(z,e);if(y){const d=new Chess(z.fen());d.move(y);const V=hits(d,y.to)",""" const pm=ajPromo(z,me);if(pm&&pm.v>=2&&!(q&&q.s&&q.s.some(s=>PVV[g.get(s).type]>pm.v)))return{k:'promo',c:[pm.m.to],a:[[pm.m.from,pm.m.to]],t:pm.m.captured?`Il menace <b>${fr(pm.m.san)}</b> : son pion prend ${PM[pm.m.captured]} et se transforme en dame.`:`Son pion menace de se transformer en dame, en ${pm.m.to}.`};
 PRISE
 const y=pnFourche(z,e);if(y){const d=new Chess(z.fen());d.move(y);const V=hits(d,y.to)""")
i=h.index(" if(q&&q.s){const S=q.s.sort(");j=h.index(" const pm=ajPromo(",i);pr=h[i:j].rstrip('\n');h=h[:i]+h[j:];r(" PRISE\n",pr+"\n")
r("const ajMenace=f=>{","""const /* la promotion qui rapporte le plus : m le coup, v ce qu'elle gagne si je reprends au mieux */ajPromo=(z,me)=>{let b=null;for(const m of z.moves({verbose:true})){if(m.promotion!='q')continue;const d=new Chess(z.fen());d.move(m);const re=d.moves({verbose:true}).some(y=>y.to==m.to),v=8+(m.captured?PVV[m.captured]:0)-(re?9:0);if(!b||v>b.v)b={m,v,re}}return b},
ajMenace=f=>{""")
r("return'Rien de direct pour l\\'instant.'}","return'Ni mat en un coup, ni pièce à prendre, ni fourchette, ni pion qui devient une dame.'}")
r("m.k=='mat'?'Regarde ton roi.':","m.k=='mat'?'Regarde ton roi.':m.k=='promo'?'Regarde cette case.':")

# la dame serait reprise : on le dit quand meme, apres tout le reste
r("attaqués en même temps.`}}\n return null},\n/* un appui","attaqués en même temps.`}}\n if(pm)return{k:'promo',c:[pm.m.to],a:[[pm.m.from,pm.m.to]],t:`Son pion peut se transformer en dame, en ${pm.m.to}. Tu pourrais la prendre : garde bien cette case.`};\n return null},\n/* un appui")

open('studio/app.html','w').write(h)
