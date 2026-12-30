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
open('studio/app.html','w').write(h)
