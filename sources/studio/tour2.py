"""Retours de testeurs simules : la revanche d'un debutant passe devant le plan, le retour du telephone sort du plan, une promotion compte dans le bilan."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# l'accueil d'un debutant : le prochain adversaire en gros, le plan en une ligne dessous
r("&&!(X?X.rep||X.s=='Reprendre':","&&!(X&&X.rv&&debutant())&&!(X?X.rep||X.s=='Reprendre':")
r(" const S=P.ns;if(S&&S.d==jJour()&&!S.z&&S.k&&(S.n||S.t>1))return{go:'nonstop'"," const S=P.ns;if(S&&S.d==jJour()&&!S.z&&S.k&&(S.n||S.t>1)&&!(debutant()&&rvO()))return{go:'nonstop'")
# le plan : une etape remplace la precedente dans l'historique, le retour ramene donc a l'ecran d'avant
r("if(location.hash=='#'+h)route();else go(h)}\nfunction seFait","if(location.hash!='#'+h)history.replaceState(null,'','#'+h);route()}\nfunction seFait")
r("A.seN=1;if(location.hash=='#seance')route();else go('seance')}","A.seN=1;if(location.hash!='#seance')history.replaceState(null,'','#seance');route()}")
# le bilan : le pion que je viens de transformer paie la piece perdue juste apres
r("don=av.captured?V[av.captured]:0,net=","don=(av.captured?V[av.captured]:0)+(av.promotion?V[av.promotion]-1:0),net=")
# l'idee en images : si on touche « Suivant » avant la fin d'une scene, ses coups ne sont pas sautes
r("function va(n){const av0=i;T++;susp=null;pause=false;i=n;pret=false;","function va(n){const av0=i,vu=pret;T++;susp=null;pause=false;i=n;pret=false;")
r("suit=n>av0&&L==fait&&s.m.startsWith(dit)","suit=vu&&n>av0&&L==fait&&s.m.startsWith(dit)")
# « ton coup tient » : jamais pour un coup qui baisse la note, meme dans une position deja perdue
r("qg=(me0||pr<50)&&!bad","qg=(me0||pr<50&&c0.s+ck.s<50)&&!bad")
# une piece reprise juste apres etait protegee, meme de derriere ; et l'echec que je donne, c'est lui qui y repond
r("const d=by(g0,v.to,e).length,L=PVV[v.captured]","const d=by(g0,v.to,e).length||g.moves({verbose:true}).some(x=>x.to==v.to&&x.captured),L=PVV[v.captured]")
r('''o.push("C'est échec : il faut répondre tout de suite.")''','''o.push(my?"C'est échec : il doit répondre tout de suite.":"C'est échec : il faut répondre tout de suite.")''')
# « tu as assez en échange » : la phrase du joueur, jamais celle de l'adversaire
r("q!='perd')o.splice(1,0,q=='sac'?","q!='perd')o.splice(1,0,q=='sac'&&my?")
r("q!='perd')o.splice(0,0,q=='sac'?","q!='perd')o.splice(0,0,q=='sac'&&my?")
# un echange a egalite n'est pas une piece laissee en prise
r("const kind=(f,r)=>{const g=new Chess(f),m=g.move(r);","const kind=(f,r,d)=>{const g=new Chess(f),m=g.move(r);")
r("return m.captured?'Pièce laissée en prise':'Menace non vue'}","return m.captured&&!(d&&d.captured&&d.to==m.to&&PVV[d.captured]>=PVV[m.captured])?'Pièce laissée en prise':'Menace non vue'}")
r("c:kind(f,z.san)","c:kind(f,z.san,ls)")
r("c:kind(c.fen(),x.san)","c:kind(c.fen(),x.san,c.history({verbose:true}).pop())")
# « tu ne peux plus le prendre » : seulement si aucune piece ne peut le prendre
r("&&!echange(H,r.to)[0])t=`${P} s'en va","&&!h.moves({verbose:true}).some(y=>y.to==r.to&&y.captured))t=`${P} s'en va")
# le film d'une erreur : un pion a une case de la dame, c'est cela qu'il faut voir
r("if(!x){const e=expl(f,m,moi,'sac');x=e&&!pqPareil","if(!x&&!moi&&m.piece=='p'&&!m.promotion&&/[27]/.test(m.to[1])&&(m.color=='w')==(m.to[1]=='7')&&!g.moves({verbose:true}).some(y=>y.to==m.to&&y.captured))x='Son pion est à une case de devenir une dame.';if(!x){const e=expl(f,m,moi,'sac');x=e&&!pqPareil")
# un duel express n'efface pas le prochain adversaire d'un debutant
r("mode:'express'});P.rv=0;","mode:'express'});if(!debutant())P.rv=0;")
# premiere partie : mon fou est attaque, mais je peux prendre mieux tout de suite
r("if(d&&L.includes('d'))return`Attention,","const[pv,ps]=d&&L.includes('d')?csPrend(g,g.turn()):[0];if(pv&&pv>=prVal[D[d]])return`Tu peux prendre ${PN[g.get(ps).type]} en ${ps}, et tu y gagnes.`;if(d&&L.includes('d'))return`Attention,")
# le bilan : l'avantage date du premier coup adverse a partir duquel je l'ai garde, pas de sa plus grosse erreur
r("if(basA&&biTient(E,basA.i+1,v,100))return`L'erreur de ${nom} au coup ${biN(basA.i)} t'a","let k0=L;while(k0>0&&E[k0-1].s*v>=100)k0--;if(basA&&k0>0&&k0<L&&E[k0-1].c!=me&&biB(E[k0].s*v)-biB(E[k0-1].s*v)>=80&&biTient(E,basA.i+1,v,100))return`L'erreur de ${nom} au coup ${biN(k0-1)} t'a")
# petit ecran : a la fin d'une partie ou devant une explication, la liste des coups laisse sa place au texte
i=h.rindex('</style>\n<svg width');h=h[:i]+'''@media(max-height:620px) and (max-aspect-ratio:1/1){#play:has(.prs,.pnt) #moves{display:none}#play:has(.prs,.pnt) #ctl{padding-block:6px}#play:has(.prs,.pnt) #panel{padding-block:8px 4px}.prs{gap:6px}.prs h2{font-size:19px;line-height:1.15}.prs .kv0,#panel:has(.pnt) .kv0{width:38px;height:38px}#panel:has(.pnt) .lxa{display:none}}
'''+h[i:]
open('studio/app.html','w').write(h)
