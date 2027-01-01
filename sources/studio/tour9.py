# tour 9 : les defauts trouves par les quatre profils. Passe apres plan-du-jour.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. une suite du moteur trop courte fait dire n'importe quoi : on la prolonge avant de parler
r("pvLong=C=>Promise.race(","""pvPlus=async(f,pv,n=6)=>{pv=(pv||[]).slice();for(let i=0;i<2&&pv.length<n;i++){const g=new Chess(f);if(!pv.every(s=>g.move(s))||g.game_over())break;const q=await sfPv(g.fen(),250).catch(()=>null);if(!q)break;pv.push(...q.pv)}return pv},
pvLong=C=>Promise.race(""")
r("r=z.m;pv=z.pv}return{c0:{s:a.s,m:a.m,pv:a.pv}","""r=z.m;pv=z.pv}if(b!=a&&a.s-b.s>=80&&Math.abs(b.s)<28e3){const g=new Chess(f);g.move(m.san);pv=await pvPlus(g.fen(),pv);/* deja perdu, et mon echange rend autant qu'il donne, mieux que la suite conseillee : rien a reprocher */if(m.captured&&a.s<=-450&&a.s-b.s<400){const q=new Chess(g.fen()),x=pv[0]&&q.move(pv[0]),z=Math.max(pnBilan(f,[m.san,...pv],m.color).b,x&&!q.game_over()?PVV[m.captured]-(x.captured?PVV[x.captured]:0)+csGagne(q)[1]:-9);if(z>=-2&&z>pnBilan(f,a.pv||[],m.color).b)a={...a,s:b.s+75}}}return{c0:{s:a.s,m:a.m,pv:a.pv}""")
r("y.b=bas.x=q.pv[0];y.pv=q.pv}","y.b=bas.x=q.pv[0];y.pv=await pvPlus(y.f,q.pv);if(!vif())return null}")

# un pion ou une piece laisses en prise : la suite doit aller assez loin pour dire s'ils sont vraiment perdus
r("const pr=(()=>{try{return!m.captured&&!!csPerte(new Chess(f),[m.san,...y.pv],m.color,1,9)}","const yv=nu&&y.pv.length<8?await pvPlus(f,y.pv,8):y.pv,pr=(()=>{try{return!m.captured&&!!csPerte(new Chess(f),yv[0]==m.san?yv:[m.san,...yv],m.color,1,9)}")

# sa prise me laisse en prendre une autre : « tu perds ta dame contre une tour » serait faux
r("const juste=!pe||!lg||","const rend=pe&&m.captured&&!h.game_over()?(x=>x[0]&&x[0].to!=r.to?x[1]:0)(csGagne(h)):0,juste=!(pe&&rend&&val(pe.p)-val(pe.c)-rend<1.5)&&(!pe||!lg||")
r("vrai&&val(pe.p)-val(pe.c)+vrai.b<1.5;if(pe&&!juste)","vrai&&val(pe.p)-val(pe.c)+vrai.b<1.5);if(pe&&!juste)")

# ---- 2. ma dame perdue se dit, meme quand j'etais deja mal : elle n'est pas perdue dans la suite du bon coup
r("return(n<2?l>=60&&l<250:l>=Math.min(900,110*n))&&(av===undefined","return(n<2?l>=60&&l<250:l>=Math.min(900,110*n)||n>2&&l>=250&&!!sans&&!sans.includes(x.p[0]))&&(av===undefined")
r("const csTenu=(x,l,av)=>","/* sans : ce que je perds aussi avec le bon coup */\nconst csTenu=(x,l,av,sans)=>")
r("&&o.l<350?0:o.l,[csMat(g0,e),ap]),kr=","&&o.l<350?0:o.l,[csMat(g0,e),ap],sans),kr=")
r("const z=csTenu(csPerte(g0,[san,...o.pv],c,1,18),o.l,[csMat(g0,e),ap]);","const z=csTenu(csPerte(g0,[san,...o.pv],c,1,18),o.l,[csMat(g0,e),ap],sans);")
r("let evite='',troc=false;if(r){","let evite='',troc=false;const sans=o.pv0&&o.pv0.length>4?(csPerte(g0,o.pv0,c,1,10)||{p:[]}).p:null;if(r){")
r("&&csPerte(g0,[san,...(o.pv||[])],c,1,10))return R0('perte',`Après <b>${fr(r.san)}</b>, tu perds un pion.`)","&&(x=>x&&x.p.every(k=>k=='p'))(csPerte(g0,[san,...(o.pv||[])],c,1,10)))return R0('perte',`Après <b>${fr(r.san)}</b>, tu perds un pion.`)")

# ---- 3. la fourchette que j'ai ratee porte son nom, et dit ce qu'elle attaquait
r("const consequence=(...a)=>cause(...a).t;","""/* le bon coup etait une fourchette, et la suite du moteur prend une des pieces visees */
const csFour=(f,mieux,pv0)=>{if(!mieux||!pv0||pjMotif(f,mieux)!='fourchettes')return null;const g=new Chess(f),m=g.move(mieux),T=mnVise(g,m.to).sort((a,b)=>(g.get(b).type=='k'?99:PVV[g.get(b).type])-(g.get(a).type=='k'?99:PVV[g.get(a).type]));const q=new Chess(g.fen()),t0=T.map(s=>g.get(s).type);let pris=false;for(const s of pv0.slice(1,6)){const v=q.move(s);if(!v)break;if(v.color==m.color&&v.captured&&v.captured!='p'&&(T.includes(v.to)||v.to==m.to&&t0.includes(v.captured))){pris=true;break}}if(!pris)return null;const[a,b]=t0;return`${pnF(m.piece)?'ta':'ton'} ${PM[m.piece].split(' ')[1]} attaque ${a==b?`ses deux ${PM[a].split(' ')[1]}s`:`${pnS[a]} et ${pnS[b]}`} en même temps`};
const consequence=(...a)=>cause(...a).t;""")
r("  if(pe&&juste)return R0('prise',","  const fq=o.grave&&o.l>=200&&!(pe&&val(pe.p)-val(pe.c)>1.5)?csFour(f,mieux,o.pv0):null,FQ=()=>{const y=csPerte(g0,o.pv0,e);return R0('rate',y&&csVrai(g0,y,c,o.l,ap)?`Tu pouvais gagner ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''} avec <b>${fr(mieux)}</b>, une fourchette : ${fq}.`:`Tu passes à côté d'une fourchette. Avec <b>${fr(mieux)}</b>, ${fq}.`)};if(pe&&juste&&fq)return FQ();\n  if(pe&&juste)return R0('prise',")
r("   /* un pion pousse devant le roi roque, et aucune piece perdue : c'est la vraie raison */","   if(fq&&!(x&&x.p.some(k=>k!='p')))return FQ();\n   /* un pion pousse devant le roi roque, et aucune piece perdue : c'est la vraie raison */")
r("if(D0&&!D1&&m.piece=='r'&&tot>16)","if(D0&&!D1&&m.piece=='r'&&tot>16&&!(o.grave&&o.l>=250))")

# ---- 4. relire sa vraie partie : la meme raison que contre un bot
r("function rlTxt(G,E,k,q){","""const rlPv=new Map();
async function rlSuite(G,x,y){const K=G.id+':'+x.i;try{if(A.rlk)throw 1;const a=await sfPv(y.f,450,undefined,12),b=x.b&&x.b!=x.m?await sfPv(x.f,450,new Chess(x.f).move(x.b),12):null;rlPv.set(K,{pv:await pvPlus(y.f,a.pv),pv0:b?await pvPlus(x.f,b.pv,7):undefined})}catch(e){rlPv.set(K,{})}}
function rlTxt(G,E,k,q){const su=rlPv.get(G.id+':'+k)||{};""")
r("consequence(x.f,x.m,mv(y.f,y.b),-(x.c=='w'?1:-1)*y.s,x.b,{grave:p>=170,","consequence(x.f,x.m,mv(y.f,su.pv&&su.pv[0]||y.b),-(x.c=='w'?1:-1)*y.s,x.b,{grave:p>=170,...(su.pv?{pv:su.pv,...(su.pv0?{pv0:su.pv0}:{})}:{}),")
r("${rlTxt(G,E,k,Q[k])}${b?","${att?`<p class=\"say\" id=\"rlw\" role=\"status\"><b>${fr(x.m)}</b><em class=\"${RLN[Q[k]][1]}\">${RLN[Q[k]][0]}</em> Je regarde pourquoi…</p>`:rlTxt(G,E,k,Q[k])}${b?")
r("s=mes.find(j=>j>k);\n  pan.innerHTML=`<p class=\"rln\">","s=mes.find(j=>j>k),att=mal&&moi(k)&&Q[k]!='th'&&E[k+1].b&&!rlPv.has(G.id+':'+k);if(att)rlSuite(G,x,E[k+1]).then(()=>{if(vif()&&A.rl&&A.rl.id==id&&A.rl.k==k&&$('#rlw'))pasV(k)});\n  pan.innerHTML=`<p class=\"rln\">")

# ---- 5. un coup, une reponse : ce que je reprends juste apres compte, et un avis donne ne change plus
r("return y[1]-(w.captured?PVV[w.captured]:0)>=1})(),","const k=(o.sur||o.jeu)&&y[0]?(h=>{h.move(y[0]);return csPrend(h,me)[0]})(new Chess(f1)):0;return y[1]-k-(w.captured?PVV[w.captured]:0)>=1})(),")
r("async function pourquoiNon(g0,w,sol,o={}){","""const pnVu=new Map();
async function pourquoiNon(g0,w,sol,o={}){const K=[g0.fen(),typeof w=='string'?w:w.from+w.to+(w.promotion||''),typeof sol=='string'?sol:sol?sol.from+sol.to:'',JSON.stringify(o)].join('|');if(pnVu.has(K))return pnVu.get(K);const R=await pnJuge(g0,w,sol,o);if(R&&!A.rlk&&(R.egal||R.mv&&R.mv.length)){if(pnVu.size>200)pnVu.clear();pnVu.set(K,R)}return R}
async function pnJuge(g0,w,sol,o={}){""")

# une suite coupee au milieu d'un echange compte une piece perdue qui est reprise au coup suivant
r("for(let k=0;k<2&&a.pv.length<5;k++){const h=new Chess(F);a.pv.forEach(s=>h.move(s));if(h.game_over())break;const b=await pnRace(sfPv(h.fen(),150),3e3)","for(let k=0;k<3&&(a.pv.length<5||a.pv.length<12&&/x/.test(a.pv[a.pv.length-1]));k++){const h=new Chess(F);a.pv.forEach(s=>h.move(s));if(h.game_over())break;const b=await pnRace(sfPv(h.fen(),150),3e3)")
r("v>(o.jeu?-110:-95)&&s-v<(o.jeu?150:130)","v>(o.jeu?donne?-110:-140:-95)&&s-v<(o.jeu?donne?150:190:130)")

# « En prise ? » : avant de refuser un coup qui ne perd rien, une lecture plus longue, comme ailleurs
r("if(eg()||(o.ouv||o.jeu)&&b&&b.s+a.s<220){","if(eg()||(o.ouv||o.jeu)&&b&&b.s+a.s<220||o.sur&&b&&b.s+a.s<400&&pnBilan(f,[w.san,...a.pv],me).b>=0){")

# la regle affichee : « un coup sur ne perd pas de piece ». Un coup encore nettement gagnant la respecte
r("if(o.sur&&v>=300&&v<28e3&&s-v<.12*v)return true;","if(o.sur&&v>=300&&v<28e3&&s-v<.12*v)return true;if(o.sur&&!donne&&v>=150&&s<28e3&&s-v<450&&pnBilan(f,[w.san,...a.pv],me).b>=0)return true;")

# ---- 6. « tu n'as rien eu en echange » : jamais si j'ai tout repris dans les coups qui suivent
r("let d=0;for(let j=i-1;j<=Math.min(n,i+6);j++){","let d=0;for(let j=i-1;j<=Math.min(n,i+8);j++){")
r("d+=s*((m.captured?prVal[m.captured]:0)+(m.promotion?prVal[m.promotion]-1:0))}return n>=i+6&&d>=0}","d+=s*((m.captured?prVal[m.captured]:0)+(m.promotion?prVal[m.promotion]-1:0));/* le compte se fait quand l'echange est fini */if(j>i&&d>=0&&!(H[j+1]&&H[j+1].m.captured&&H[j+1].m.to==m.to))return true}return false}")
r("const av=H[i-1].m,ap=H[i+1]&&H[i+1].m,","const av=H[i-1].m.to==h.m.to||H[i-1].m.captured?H[i-1].m:/* la piece prise venait elle-meme de prendre */(z=>z&&z.m.captured?z.m:H[i-1].m)(H.slice(Math.max(0,i-5),i).reverse().find(z=>z.m.color==me&&z.m.to==h.m.to)),ap=H[i+1]&&H[i+1].m,")

# ---- 7. « Ta gaffe » : dire ce qui est vrai de l'ancien coup
r("`Avec <b>${fr(e.y)}</b>, tu laissais passer l'occasion.`:`<b>${fr(e.y)}</b> perdait à cause de ${fr(e.x)}.`","bad&&bad.captured&&(z=>z&&z.captured&&z.to==bad.to)(new Chess(e.f).move(e.b))?`<b>${fr(e.y)}</b> prenait aussi, mais avec la mauvaise pièce.`:`Avec <b>${fr(e.y)}</b>, tu laissais passer l'occasion.`:`Après <b>${fr(e.y)}</b>, il pouvait répondre <b>${fr(e.x)}</b>.`")

# ---- 8. le plan du jour
# mes propres erreurs sur mon point faible passent d'abord, puis les plus anciennes
r("return ERR().slice().sort((a,b)=>(a.dm?1:0)-(b.dm?1:0)||d(a)-d(b)).slice(0,3)}","const L=ERR().slice().sort((a,b)=>(a.dm?1:0)-(b.dm?1:0)||d(a)-d(b)),F=pjDeux().map(f=>f.c),va=(e,c)=>!e.dm&&(d(e)<=Date.now()+DAY||d(e)>8e15)&&(pjMotif(e.f,e.b)==c||!!TH[e.c]&&TH[e.c][0]==c),o=[];/* deux au plus par point faible */for(const c of F)o.push(...L.filter(e=>!o.includes(e)&&va(e,c)).slice(0,2));return[...o,...L.filter(e=>!o.includes(e))].slice(0,3)}")
r("'Les plus anciennes à revoir.'","E.some(e=>pjDeux().some(f=>f.c==pjMotif(e.f,e.b)))?'D\\'abord celles de ton point faible, puis les plus anciennes.':'Les plus anciennes à revoir.'")
# une reprise reussie compte comme une reprise manquee
r("if(K.get(i)==s&&!(av&&av.captured&&av.to==m.to)){const k=pjMotif(f,s);if(k)O.push","if(K.get(i)==s){const k=pjMotif(f,s);if(k&&(k=='prise'||!(av&&av.captured&&av.to==m.to)))O.push")
r("Une simple reprise ne compte pas */","Une reprise qui gagne une piece compte, comme quand elle est ratee */")
# la meme occasion ratee deux coups de suite : une seule
r("const o=ERR().filter(e=>!e.dm&&!e.im).map(e=>[pjMotif(e.f,e.b)]);","const o=ERR().filter((e,i,A)=>!e.dm&&!e.im&&!(i&&A[i-1].b==e.b&&A[i-1].o==e.o&&Math.abs(A[i-1].f.split(' ')[5]-e.f.split(' ')[5])==1)).map(e=>[pjMotif(e.f,e.b)]);")
r("pjDeux=()=>","pjDit=c=>c=='enprise'?'pièces laissées en prise':pjNom(c).toLowerCase(),\npjDeux=()=>")
r("enSuite(F.map(f=>pjNom(f.c).toLowerCase()))","enSuite(F.map(f=>pjDit(f.c)))")
# l'accueil nomme le point faible
r(":'Environ 10 minutes'}</small></span><i aria-hidden=\"true\">›</i></button></div>`",":pjFaibles().length?`${pjFaibles().length>1?'Tes points faibles':'Ton point faible'} : ${enSuite(pjFaibles().map(f=>pjDit(f.c)))}`:'Environ 10 minutes'}</small></span><i aria-hidden=\"true\">›</i></button></div>`")
# des fourchettes avec echec et sans echec
r("R=(L.length>=n?L:Q).sort((a,b)=>Math.abs(prt(a)-v)-Math.abs(prt(b)-v)).slice(0,14);for(let i=R.length;","Z=(L.length>=n?L:Q).sort((a,b)=>Math.abs(prt(a)-v)-Math.abs(prt(b)-v)),ec=p=>/\\+/.test(p.mv[0][0]),R=c=='fourchettes'?[]:Z.slice(0,14);if(!R.length)for(const t of[true,false])R.push(...Z.filter(p=>ec(p)==t).slice(0,7));for(let i=R.length;")
r("return R.slice(0,n).sort((a,b)=>prt(a)-prt(b)).map(p=>({t:'pb',k:p.k}))}","if(c=='fourchettes'){/* l'une puis l'autre : en partie, personne ne previent */const x=R.filter(ec),y=R.filter(p=>!ec(p));R.length=0;while(x.length||y.length){if(y.length)R.push(y.pop());if(x.length)R.push(x.pop())}}return R.slice(0,n).sort((a,b)=>prt(a)-prt(b)).map(p=>({t:'pb',k:p.k}))}")
# la fin du plan dit ce qu'on a travaille
r("problème${s(pn)} réussi${s(po)} du premier coup`)","problème${s(pn)} réussi${s(po)} du premier coup${S.c?` : ${[S.c,S.c2].filter(c=>c&&c!='enprise').map(pjDit).join(' et ')}`.replace(/ : $/,''):''}`)")
r("erreur${s(ge)} corrigée${s(ge)}`","erreur${s(ge)} corrigée${s(ge)} du premier coup`")
open('studio/app.html','w').write(h)
