# tour 8 : la suite des defauts trouves par les quatre profils. Passe apres tour7.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. « Que menace-t-il ? » : toutes les fourchettes, pas seulement celles qui donnent echec
r("ajMenace=f=>{const g=","""/* une piece qu'on ne peut pas prendre sans perdre, et deux des miennes visees que je ne peux pas sauver ensemble */
ajFourche=(z,me)=>{for(const y of z.moves({verbose:true})){if(y.promotion)continue;const d=new Chess(z.fen());d.move(y);if(d.in_check()||mnVise(d,y.to).length<2||echange(d,y.to)[0]>(y.captured?PVV[y.captured]:0))continue;const q=csPiege(d,me);if(q&&mnVise(d,y.to).some(s=>s==q.p||q.d&&q.d.includes(s)))return y}return null},
ajMenace=f=>{const g=""")
r(" const y=pnFourche(z,e);if(y){const d=new Chess(z.fen());d.move(y);const V=hits(d,y.to).filter(s=>{const p=d.get(s);return p&&p.color==me&&(p.type=='k'||PVV[p.type]>PVV[y.piece])}).slice(0,3);"," const y=pnFourche(z,e)||ajFourche(z,me);if(y){const d=new Chess(z.fen());d.move(y);const V=mnVise(d,y.to).sort((a,b)=>PVV[g.get(b).type]-PVV[g.get(a).type]).slice(0,3);")
r("'Ni mat en un coup, ni pièce à prendre, ni fourchette, ni pion qui devient une dame.'","'Je ne vois ni mat en un coup, ni pièce à prendre, ni fourchette. Regarde quand même ses échecs.'")

open('studio/app.html','w').write(h)
