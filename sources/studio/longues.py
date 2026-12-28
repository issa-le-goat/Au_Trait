"""Parties longues : le gros bouton dit contre qui et a quel coup on reprend ; « Apprendre a finir » une fois par partie, contre tous les bots sauf Mamie Odette."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("if(G&&Array.isArray(G.m)&&G.m.length>1){","if(G&&Array.isArray(G.m)&&G.m.length>0){")
r("flip:G.me=='b',t:`Ta partie contre ${b.n}`,","flip:G.me=='b',n:(G.m.length>>1)+1,bn:b.n,t:`Ta partie contre ${b.n}`,")
r("return{go:R.go,s:'Reprendre',t:R.t,rep:1};","return R.bn?{go:R.go,s:`Coup ${R.n}`,t:`Reprendre contre ${R.bn}`,rep:1}:{go:R.go,s:'Reprendre',t:R.t,rep:1};")
r("return{go:'premiere-jeu',s:'Reprendre',t:'Ta partie contre Pépin',rep:1};","return{go:'premiere-jeu',s:`Coup ${(g.m.length>>1)+1}`,t:'Reprendre contre Pépin',rep:1};")
r("!(X?X.s=='Reprendre':R&&R.go!='seance')","!(X?X.rep||X.s=='Reprendre':R&&R.go!='seance')")
# la proposition reste le temps d'un coup, puis ne revient plus dans cette partie
r("fini=my&&!K.f&&m.b<=5&&m.w-m.b>=9;","fini=my&&(!K.f||K.f===G.m.length)&&m.b<=5&&m.w-m.b>=9;if(fini&&!K.f){K.f=G.m.length;save()}")
r("if(fini)$('#prf').onclick=()=>{K.f=1;save();","if(fini)$('#prf').onclick=()=>{K.f=1;save();")
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
q("const cnt=()=>{","""/* gros avantage : il ne lui reste presque rien, et une lecon de mat correspond a mes pieces */
 const finL=()=>{if(!debutant()||OD(b)||G.rp||over||busy||g.turn()!=me||G.af&&G.af!==G.m.length)return null;const o={w:0,b:0};for(const x of g.fen().split(' ')[0])if(/[pnbrq]/i.test(x))o[x<'a'?'w':'b']+=PV[x.toLowerCase()];return o[op]<=5&&o[me]-o[op]>=9?sgMat(g,me):null};
 const cnt=()=>{""")
q("${txC()?'courtes':'complètes'}</b></button>`}`}\n","${txC()?'courtes':'complètes'}</b></button>`}`;const fl=finL();if(fl){if(!G.af){G.af=G.m.length;save()}h=`<div class=\"cxc2\"><p>Gros avantage ! Il reste à finir. Ta partie t'attendra.</p><button class=\"act sec2\" data-go=\"${fl}\">Apprendre à finir</button></div>`+h}}\n")
h=h[:i]+b+h[j:]
open('studio/app.html','w').write(h)
