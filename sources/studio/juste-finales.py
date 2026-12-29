"""Finales « tiens la nulle » : avant de dire « Réussi », Stockfish verifie que la position n'est pas perdue. Une dame adverse, meme promue avec prise, est une defaite."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# la promotion se regarde avant le materiel, et la dame compte quelle que soit sa couleur. 'v' : reussi, si le moteur est d'accord
r("""if(g.in_stalemate()||g.in_threefold_repetition()||!pion()&&!dame())return'w';if(!moi&&m.promotion&&!g.moves({verbose:true}).some(x=>x.to==m.to))return'l';if(!moi&&n>=J.n)return'w'}""",
"""if(g.in_stalemate()||g.in_threefold_repetition()||g.insufficient_material())return'w';if(!moi&&m.promotion&&!g.moves({verbose:true}).some(x=>x.to==m.to))return'l';if(!pion()&&!ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'})||!moi&&n>=J.n)return'v'}""")
r("""const r=juge(ls);if(r)return finit(r);busy=1;draw();const t0""","""const r=juge(ls);if(r)return r=='v'?verif():finit(r);busy=1;draw();const t0""")
r("""if(q=='w'&&J.sf&&n>=J.n&&!g.in_threefold_repetition()&&!g.in_stalemate()){busy=1;draw();rlAsk(g.fen(),1500).then(a=>{if(T==T1)finit(a&&a.s<-300?'q':'w')},()=>{if(T==T1)finit('w')});return}q?""","""if(q=='v')return verif();q?""")
# les bonnes defenses restent au-dessus de -2,5 pour le moteur, les positions perdues passent sous -4
r(""" async function joue(m){hs.push(san.length);ls=g.move(m)""",""" function verif(){busy=1;draw();const moi=g.turn()==me;rlAsk(g.fen(),1800).then(a=>{if(T==T1)finit((moi?a.s:-a.s)<-300?'q':'w')},()=>{if(T==T1)finit('w')})}
 async function joue(m){hs.push(san.length);ls=g.move(m)""")
r("q:'Tu as tenu, mais ta position est perdue : sa tour ou son pion ont pris le dessus.'","q:'Ta position est perdue : l\\'autre peut gagner maintenant.'")
open('studio/app.html','w').write(h)
