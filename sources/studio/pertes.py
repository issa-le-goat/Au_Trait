"""Coach : un sacrifice seulement si le moteur confirme la compensation ; une piece perdue pour rien est une gaffe."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* f: position avant, m: coup, my: est-ce le joueur */\nfunction expl(f,m,my){",open('studio/pertes.js').read()+"/* f : position avant, m : coup, my : est-ce le joueur, q : 'sac' si le moteur confirme la compensation, 'perd' si la perte est dite a cote */\nfunction expl(f,m,my,q){")
r("const gA=by(g,v.to,e),","const pris=g.moves({verbose:true}).some(x=>x.to==v.to&&x.captured),gA=pris?by(g,v.to,e):[],")
r("if(!safe&&v.captured&&PVV[v.captured]<PVV[t])o.push(`Mais ${own(t)} peut être repris${/[rq]/.test(t)?'e':''} : c'est un sacrifice.`);",
"if(!safe&&v.captured&&PVV[v.captured]<PVV[t]&&q!='perd')o.splice(1,0,q=='sac'?`${up(own(t))} peut être repris${/[rq]/.test(t)?'e':''}, mais tu as assez en échange : c'est un sacrifice.`:`Mais ${own(t)} peut être repris${/[rq]/.test(t)?'e':''}.`);")
r("if(!safe&&!v.captured&&PVV[t]>1)o.push(","if(!safe&&!v.captured&&PVV[t]>1&&q!='perd')o.splice(0,0,q=='sac'?`${up(own(t))} peut être pris${/[rq]/.test(t)?'e':''}, mais tu as assez en échange : c'est un sacrifice.`:")
# --- partie contre un bot : le texte attend l'avis du moteur
r("q=QL(Math.abs(c0.s)>2500?(ck.s>-1500?400:0):loss),me0=ls.from==c0.m.from&&ls.to==c0.m.to;bad=","me0=ls.from==c0.m.from&&ls.to==c0.m.to,don=!me0&&!bn&&suSac(f0,ls)?await sacVrai(f0,f):null;if(t!=T)return;const pr=don?don.loss:loss,pe=!me0&&pr>=150?perdu(f0,ls.san,don&&don.m||ck.m):null,sac=!pe&&pr<80&&(don?don.s:ck.s)<=100&&suSac(f0,ls),q=pe?['Gaffe','q4']:QL(Math.abs(c0.s)>2500?(ck.s>-1500?400:0):pr);if(pe||sac)w0=expl(f0,ls,true,pe?'perd':'sac');bad=")
r("bad=false;const w0=expl(f0,ls,true),bn=bookSay(G.m)","bad=false;let w0=expl(f0,ls,true);const bn=bookSay(G.m)")
r("G.e=(G.e||0)+1;x=` Maintenant,","G.e=(G.e||0)+1;x=(pe?` ${perduTxt(pe)}`:'')+` Maintenant,")
# le coup conseille vient du moteur : s'il donne une piece, c'est un vrai sacrifice
r("C'est ce que je jouerais. ${expl(g.fen(),ht,true)}","C'est ce que je jouerais. ${expl(g.fen(),ht,true,'sac')}")
r("(expl(f0,y,true)):''}`","(expl(f0,y,true,'sac')):''}`")
# une piece donnee : Stockfish tranche, avec le petit moteur en secours
r("function playB(){","const sacVrai=async(f0,f)=>{try{const A2=new Chess(f),r=await Promise.race([(async()=>{const a=await rlAsk(f0,350),b=A2.game_over()?null:await rlAsk(f,350);return b&&{loss:a.s+b.s,s:b.s,m:new Chess(f).move(b.san)}})(),new Promise(y=>setTimeout(()=>y(null),6e3))]);return r}catch(e){return null}};\nfunction playB(){")
# --- bilan d'une partie importee : meme regle
r("seul:new Chess(E[k].f).moves().length==1})),moi=k=>","seul:new Chess(E[k].f).moves().length==1})).map((q,k)=>(q=='er'||q=='im')&&rlPerte(E,k)>=150&&E[k+1].b&&perdu(E[k].f,E[k].m,new Chess(E[k+1].f).move(E[k+1].b))?'ga':q),moi=k=>")
open('studio/app.html','w').write(h)
