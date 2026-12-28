"""Un coup qui perd nettement du materiel est au moins une « Erreur », et une dame donnee une « Gaffe », meme quand la partie est deja jouee. Une seule regle pour le coach, le bilan, Mes parties et les revisions."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("if(w<2||!p.length)return null;return{p,c:","if(w<2||!p.length)return null;return{v:w,p,c:")
r("const PUNE={p:'un pion'","""/* le materiel perdu, seulement si le moteur ne voit pas de compensation. a : sa note avant, b : apres, vues du joueur et jamais bornees. Rien si le mat contre lui etait deja force */
const matPerdu=(f,san,rep,a,b)=>a>-29e3&&a-b>=150?perdu(f,san,rep):null,
/* la perte retenue partout : au moins une erreur (170), une gaffe (330) pour la dame, ou si la note baisse aussi */
matNote=(p,x)=>!x?p:Math.max(p,x.p.includes('q')&&x.v>=4||p>=150?330:170);
const PUNE={p:'un pion'""")
# bilan : biCouts, et Mes parties : rlPerte. E[k].f, E[k].m, et la meilleure reponse E[k+1].b
r("const biCouts=(E,me)=>{","""const biMat=(E,k)=>{const x=E[k],y=E[k+1];if(!x.f||!y||!y.b||typeof matPerdu=='undefined')return null;const v=x.c=='w'?1:-1,g=new Chess(x.f);if(!g.move(x.m))return null;const r=g.move(y.b);return r?matPerdu(x.f,x.m,r,x.s*v,y.s*v):null},
biCouts=(E,me)=>{""")
r("p:E[k].m==E[k].b?0:Math.max(0,biB(E[k].s*v)-biB(E[k+1].s*v))}","p:E[k].m==E[k].b?0:matNote(Math.max(0,biB(E[k].s*v)-biB(E[k+1].s*v)),biMat(E,k))}")
r("return E[k].m==E[k].b?0:Math.max(0,rlB(E[k].s*v)-rlB(E[k+1].s*v))}","return E[k].m==E[k].b?0:matNote(Math.max(0,rlB(E[k].s*v)-rlB(E[k+1].s*v)),biMat(E,k))}")
# le coach
r("pe=!me0&&pr>=150?perdu(f0,ls.san,don&&don.m||ck.m):null","pe=!me0?don?matPerdu(f0,ls.san,don.m||ck.m,don.loss,0):matPerdu(f0,ls.san,ck.m,c0.s,-ck.s):null")
r("q=pe?['Gaffe','q4']:QL(me0?0:pr);","q=QL(me0?0:matNote(pr,pe));")
# les parties importees : une position deja jouee ne compte que si une piece est laissee
r("if(a&&a.s>-600&&a.s<900&&!c.game_over()){","const joue2=a&&!(a.s>-600&&a.s<900);if(a&&!c.game_over()&&(!joue2||a.s>-29e3&&csPrend(c,c.turn())[0]>=2)){")
r("if(bs&&x&&bs.san!=y)bl.push(","if(bs&&x&&bs.san!=y&&(!joue2||matPerdu(f,y,x,A2.s,-B2.s)))bl.push(")
open('studio/app.html','w').write(h)
