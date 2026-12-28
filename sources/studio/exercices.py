"""Chaque type d'erreur ouvre l'exercice qui l'entraine vraiment : proteger ses pieces (« En prise ? »), ou voir la menace de l'autre (fourchettes, mats, prises)."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# TH : [page de l'exercice, son nom]
r("const TH={'Pièce laissée en prise':['prise','les pièces en prise'],'Fourchette subie':['fourchettes','les fourchettes'],'Mat non vu':['mats','les mats'],'Menace non vue':['avantage','la recherche des menaces']};",
"""/* un type d'erreur -> la page de l'exercice. Dans les themes de problemes, c'est moi qui prends ou qui mate : ici, il faut voir ce que l'autre peut me faire */
const TH={'Pièce laissée en prise':['enprise','En prise ?'],'Fourchette subie':['menaces-f','Fourchettes adverses'],'Mat non vu':['menaces-m','Mats à éviter'],'Menace non vue':['menaces-cd','Prises à éviter']};
/*FINTH*/""")
r("data-go=\"c-${TH[ch.c]?TH[ch.c][0]:'avantage'}\"","data-go=\"${TH[ch.c]?TH[ch.c][0]:'menaces'}\"")
# les menaces, par genre
r("mnSuite=id=>{const i=MEN.findIndex(x=>x[0]==id),L=[...MEN.slice(i+1),...MEN.slice(0,i+1)];","mnDu=()=>A.mg?MEN.filter(x=>A.mg.includes(x[7])):MEN,mnSuite=id=>{const D=mnDu(),i=D.findIndex(x=>x[0]==id),L=[...D.slice(i+1),...D.slice(0,i+1)];")
r("function pageMen(){const n=mnN(),nx=mnSuite(MEN[MEN.length-1][0]);A.mix=false;list('problemes',top_('Menaces adverses',`Il vient de jouer. Que veut-il faire ? ${n} vue${n>1?'s':''} sur ${MEN.length}.`",
"function pageMen(q=''){A.mg=q;const D=mnDu(),n=D.filter(x=>(P.mna||{})[x[0]]!==undefined).length,nx=mnSuite(D[D.length-1][0]);A.mix=false;list('problemes',top_(q?(Object.values(TH).find(x=>x[0]=='menaces-'+q)||[0,'Menaces adverses'])[1]:'Menaces adverses',`Il vient de jouer. Que veut-il faire ? ${n} vue${n>1?'s':''} sur ${D.length}.`")
r("${MNL.map((t,v)=>`<h2 class=\"sec\">${t}</h2><div class=\"grid\">${MEN.map((x,i)=>x[6]!=v?'':","${MNL.map((t,v)=>!D.some(x=>x[6]==v)?'':`<h2 class=\"sec\">${t}</h2><div class=\"grid\">${MEN.map((x,i)=>x[6]!=v||!D.includes(x)?'':")
r("[['Toutes',()=>go('menaces')],","[['Toutes',()=>go('menaces'+(A.mg?'-'+A.mg:''))],")
r("if(h=='menaces')return pageMen();","if(h=='menaces')return pageMen();if(/^menaces-(f|m|cd)$/.test(h))return pageMen(h.slice(8));")
# le plan du jour
r("pjNom=c=>(CATS.find(x=>x[0]==c)||['','Problèmes'])[1]","pjNom=c=>(Object.values(TH).find(x=>x[0]==c)||CATS.find(x=>x[0]==c)||['','Problèmes'])[1]")
r("pjFais=()=>{const l=pjErr().map(e=>({t:'e',k:e.i})),f=pjFaible(),v=EL()-80,","""/* cinq positions du genre : jamais vues d'abord, puis celles ratees */
pjMen=q=>{const M=P.mna||{},L=MEN.filter(x=>q.includes(x[7])),o=x=>M[x[0]]===undefined?0:M[x[0]]?2:1;return L.map((x,i)=>[o(x),x[6],i,x]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]).slice(0,5).map(x=>({t:'mn',k:x[3][0]}))},
pjFais=()=>{const l=pjErr().map(e=>({t:'e',k:e.i})),f=pjFaible(),X=f.c=='enprise'?[{t:'ep',k:'serie'}]:f.c.startsWith('menaces-')?pjMen(f.c.slice(8)):null;if(X){const o=pjOuv();return[...l,...X,{t:'ouv',k:o.k,m:P.o[o.k]?'test':'learn'}]}const v=EL()-80,""")
r("L.push(['5 problèmes',`${pjNom(f.c)}. ${f.p}`])","L.push([f.c=='enprise'?'Une série « En prise ? »':f.c.startsWith('menaces-')?`${pjMen(f.c.slice(8)).length} menaces à voir`:'5 problèmes',`${f.c=='enprise'?'Protéger tes pièces':pjNom(f.c)}. ${f.p}`])")
r("p=nb('pb'),a=nb('dec','o','p');if(a)","p=nb('pb','mn','ep'),a=nb('dec','o','p');if(a)")
r("`${ok('pb')} sur ${p}`,ok('pb')==p]","`${ok('pb','mn','ep')} sur ${p}`,ok('pb','mn','ep')==p]")
r("const seH=s=>{if(s.t=='dec')","const seH=s=>{if(s.t=='ep')return'enprise';if(s.t=='mn')return mnDe(s.k)?'menace-'+s.k:'';if(s.t=='dec')")
r("pn=nb('pb'),po=ok('pb'),ov=","pn=nb('pb','mn'),po=ok('pb','mn'),ov=")
r("else if(s.t=='dec'&&DM[s.k])","else if(s.t=='mn'&&mnDe(s.k)){f=mnDe(s.k)[1];flip=f.split(' ')[1]=='b'}else if(s.t=='ep'){f=EPR[(epEn()||{l:[0],m:[]}).l[(epEn()||{m:[]}).m.length]||0][0]+' - 0 1';flip=f.split(' ')[1]=='b'}else if(s.t=='dec'&&DM[s.k])")
r("suite:['Une autre série',()=>{T++;pageEp()}]","suite:enSea()?[seBtn()[0][0],seBtn()[0][1]]:['Une autre série',()=>{T++;pageEp()}]")
# apres la derniere partie : l'exercice du type d'erreur, au lieu de trois problemes du theme voisin
r("t=dpTheme(P.imp.g,G),s=n>1?'s':'',q=dpPioche(t.c);","t=dpTheme(P.imp.g,G),s=n>1?'s':'';")
r("${q.length?`<button class=\"act\" id=\"dpq\">${q.length>1?`${q.length} problèmes`:'Un problème'} sur ${TH[t.c][1]}</button>`:''}","<button class=\"act\" id=\"dpq\">M'entraîner : ${TH[t.c][1]}</button>")
r("if($('#dpq'))$('#dpq').onclick=()=>{D.q=q;D.s=[];save();T++;pageDp()};","$('#dpq').onclick=()=>{journal('derniere_fini',{n,problemes:1});dpClot(G);go(TH[t.c][0])};")
i=h.index("/* trois problemes du meme genre, un peu sous ton niveau */");j=h.index("dpClot=g=>",i);h=h[:i]+"const "+h[j:]
open('studio/app.html','w').write(h)
