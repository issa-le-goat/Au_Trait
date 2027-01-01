# le plan du jour part des faiblesses vues dans les parties et dans les problemes. « En prise ? » : seulement pour les petits niveaux
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- le motif d'un bon coup, lu sur l'echiquier : ce qu'il y avait a trouver
r("pjFaible=()=>{const n={}","""pjMotif=(f,san)=>{const g0=new Chess(f),g=new Chess(f),m=g.move(san);if(!m)return'';if(g.in_checkmate())return'mats';if(m.promotion)return'promotion';const c=m.color,V=x=>x=='k'?99:PVV[x],pr=m.captured?PVV[m.captured]:0,perd=echange(g,m.to)[0];if(perd>pr)return'';
 if(pr-perd>=2&&!(mnVise(g,m.to).length>1))return'prise';const T=mnVise(g,m.to);if(T.length>1&&perd<=0)return'fourchettes';
 const F=(x,s,dx,dy)=>{let a=s.charCodeAt(0)+dx,b=+s[1]+dy;const o=[];while(a>96&&a<105&&b>0&&b<9){const q=String.fromCharCode(a)+b,p=x.get(q);if(p)o.push([q,p]);a+=dx;b+=dy}return o},D=p=>[...(p!='b'?[[1,0],[-1,0],[0,1],[0,-1]]:[]),...(p!='r'?[[1,1],[1,-1],[-1,1],[-1,-1]]:[])];
 if(/[brq]/.test(m.piece)&&perd<=0)for(const[x,y]of D(m.piece)){const[a,b]=F(g,m.to,x,y);if(!a||!b||a[1].color==c||b[1].color==c||a[1].type=='p')continue;if(V(a[1].type)>V(b[1].type)&&V(a[1].type)>V(m.piece)&&b[1].type!='p')return'enfilades';if(b[1].type=='k')return'clouages'}
 /* la piece partie ouvre la ligne d'une autre, sur une piece plus chere ou sans defense */
 for(const s of ALL){const p=g.get(s);if(!p||p.color!=c||s==m.to||!/[brq]/.test(p.type))continue;if(hits(g,s).some(q=>{const o=g.get(q);return o&&o.color!=c&&!hits(g0,s).includes(q)&&(V(o.type)>V(p.type)||o.type!='p'&&!by(g,q,o.color).length)}))return'decouvertes'}return''},
/* les occasions saisies contre les bots : les ratees sont deja dans mes erreurs. Une simple reprise ne compte pas */
pjSaisi=G=>{if(G.rp||G.f0||!(G.ok||[]).length)return;const g=new Chess(),O=[],K=new Map(G.ok.map(e=>[e.n,e.s]));let av=null;G.m.forEach((s,i)=>{const f=g.fen(),m=g.move(s);if(!m)return;if(K.get(i)==s&&!(av&&av.captured&&av.to==m.to)){const k=pjMotif(f,s);if(k)O.push([jJour(),k])}av=m});if(O.length)P.oc=[...(P.oc||[]),...O].slice(-150)},
pjPetit=()=>P.lvl===0||EL()<1000,
/* ce que j'ai laisse passer : [motif, etait-ce la faute elle-meme] */
pjRates=()=>{const o=ERR().filter(e=>!e.dm&&!e.im).map(e=>[pjMotif(e.f,e.b)]);if(P.imp&&!P.imp.demo)for(const G of P.imp.g){if(!G.m||!G.bl.some(b=>b.b))continue;const g=new Chess(),B=new Map(G.bl.filter(b=>b.b).map(b=>[b.k,b]));G.m.split(' ').every((s,i)=>{const b=B.get(i);if(b)o.push([pjMotif(g.fen(),b.b)]);return g.move(s)})}return o.map(x=>x[0]).filter(Boolean)},
/* toutes mes faiblesses, la plus couteuse d'abord. c : l'exercice, p : la preuve */
pjFaibles=()=>{const o=[],s=n=>n>1?'s':'',R=pjRates(),n={},ok={};R.forEach(k=>n[k]=(n[k]||0)+1);(P.oc||[]).forEach(x=>ok[x[1]]=(ok[x[1]]||0)+1);
 for(const k in n){const a=ok[k]||0,t=n[k]+a;if(n[k]>1&&n[k]/t>=.34)o.push({c:k,v:n[k]*n[k]/t,p:`Dans tes parties : ${n[k]} ratée${s(n[k])} sur ${t} occasion${s(t)}.`})}
 const I=P.imp&&!P.imp.demo?P.imp.g.flatMap(g=>g.bl.map(b=>b.c)):[],L=I.length>1?I:ERR().filter(e=>!e.dm).map(e=>e.c),d={};L.forEach(c=>{if(TH[c])d[c]=(d[c]||0)+1});for(const k in d)if(d[k]>1){const c=TH[k][0];o.push({c:c=='enprise'&&!pjPetit()?'menaces-cd':c,v:d[k],p:`${k} : ${d[k]} fois dans tes parties.`})}
 const G=GL(),O=gouScores(G,gMin(),GOI);for(const c of GOI)if(O[c]&&O[c].n>=4&&O[c].r<=.65){const T=G.filter(x=>x[1]==c&&'rie'.includes(x[2])),b=T.filter(x=>x[2]=='r').length,e=o.find(x=>x.c==c);if(e){e.v+=(T.length-b)/2;e.p+=` En problèmes : ${b} réussi${s(b)} sur ${T.length}.`}else o.push({c,v:(T.length-b)/2,p:`En problèmes : ${b} réussi${s(b)} sur ${T.length}.`})}
 return o.sort((a,b)=>b.v-a.v).filter((x,i,A)=>A.findIndex(y=>y.c==x.c)==i).slice(0,2)},
pjFaible=()=>{const F=pjFaibles();if(F.length)return F[0];const k=(ERR().filter(e=>!e.dm&&TH[e.c]).slice(-1)[0]||{}).c;
""")
i=h.index("\n/* la faiblesse : d'abord mes vraies parties");j=h.index("\n",i+1);h=h[:i]+h[j:]
i=h.index("const k=(ERR().filter(e=>!e.dm&&TH[e.c]).slice(-1)[0]||{}).c;\n")+len("const k=(ERR().filter(e=>!e.dm&&TH[e.c]).slice(-1)[0]||{}).c;\n")
j=h.index(" if(k)return{c:TH[k][0],p:`${k}, dans une de tes parties.`};",i);h=h[:i]+h[j:]
r(" if(k)return{c:TH[k][0],p:`${k}, dans une de tes parties.`};"," if(k)return{c:TH[k][0]=='enprise'&&!pjPetit()?'menaces-cd':TH[k][0],p:`${k}, dans une de tes parties.`};")

# ---- le plan : cinq exercices, ou trois puis deux quand il y a deux faiblesses
i=h.index("pjFais=()=>{");j=h.index("/* la carte : ce qui m'attend, et pourquoi",i)
h=h[:i]+"""pjBloc=(c,n)=>{if(c=='enprise')return[{t:'ep',k:'serie'}];if(c.startsWith('menaces-'))return pjMen(c.slice(8)).slice(0,n);const v=EL()-80,Q=inC(c).filter(p=>p.mv&&p.start&&!p.soft),L=Q.filter(p=>!P.p[p.k]),R=(L.length>=n?L:Q).sort((a,b)=>Math.abs(prt(a)-v)-Math.abs(prt(b)-v)).slice(0,14);for(let i=R.length;i>1;){const j=Math.random()*i--|0;[R[i],R[j]]=[R[j],R[i]]}return R.slice(0,n).sort((a,b)=>prt(a)-prt(b)).map(p=>({t:'pb',k:p.k}))},
pjDeux=()=>{const F=pjFaibles();return F.length?F:[pjFaible()]},
pjFais=()=>{const F=pjDeux(),o=pjOuv(),B=F.flatMap((f,i)=>pjBloc(f.c,F.length<2?5:i?2:3)).filter((x,i,A)=>A.findIndex(y=>y.t==x.t&&y.k==x.k)==i);return[...pjErr().map(e=>({t:'e',k:e.i})),...B,{t:'ouv',k:o.k,m:P.o[o.k]?'test':'learn'}]},
"""+h[j:]
r("const E=pjErr(),f=pjFaible(),o=cours?","const E=pjErr(),F=cours?[]:pjDeux(),nF=F.length&&pjFaibles().length,o=cours?")
r("L.push([S.c?pjNom(S.c):'Problèmes',","L.push([S.c?[S.c,S.c2].filter(Boolean).map(pjNom).join(' et '):'Problèmes',")
i=h.index("L.push([f.c=='enprise'?'Une série");j=h.index("if(O)L.push(['1 ouverture'",i)
h=h[:i]+"""F.forEach((f,i)=>{const n=F.length<2?5:i?2:3;L.push([f.c=='enprise'?'Protéger tes pièces':f.c.startsWith('menaces-')?`${pjNom(f.c)} : ${pjMen(f.c.slice(8)).slice(0,n).length} positions`:`${pjNom(f.c)} : ${n} problèmes`,f.p])});"""+h[j:]
r(":'Environ 10 minutes.'}</p>",":nF?`Tes points faibles du moment : ${enSuite(F.map(f=>pjNom(f.c).toLowerCase()))}. Environ 10 minutes.`.replace('Tes points faibles',F.length>1?'Tes points faibles':'Ton point faible'):'Environ 10 minutes.'}</p>")
r("i:0,r:[],c:pjFaible().c};","i:0,r:[],...((F=>({c:F[0].c,...(F[1]?{c2:F[1].c}:{})}))(pjDeux()))};")
r("ajPzMet(G,b);journal('partie","ajPzMet(G,b);pjSaisi(G);journal('partie")
open('studio/app.html','w').write(h)
