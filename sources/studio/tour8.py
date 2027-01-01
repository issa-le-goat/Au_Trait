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

# ---- 2. « tu perds ton cavalier » : seulement si la note du moteur suit. Sinon il se sauve, et la phrase dit « attaque »
r("const consequence=(...a)=>","""/* x : une perte lue dans la suite, l : ce que mon coup coute, av : [ses points d'avance avant, sa note apres]. Un pion n'explique pas une grosse faute, et une piece perdue se voit dans la note */
const csTenu=(x,l,av)=>{if(!x||l===undefined)return x;const v=L=>L.reduce((a,k)=>a+PVV[k],0),n=v(x.p)-v(x.c);return(n<2?l>=60&&l<250:l>=Math.min(900,110*n))&&(av===undefined||av[1]>=(n<2?50:90)*(av[0]+n))?x:null};
const consequence=(...a)=>""")
r("const x=csPerte(g0,[san,...(o.pv||[])],c,2,10),kr=","const x=csTenu(csPerte(g0,[san,...(o.pv||[])],c,2,10),/* sa reponse ne prend rien, et toutes mes pieces peuvent encore se sauver : rien n'est perdu d'avance */!r.captured&&!h.in_check()&&!csPiege(h,c)&&o.l<350?0:o.l,[csMat(g0,e),ap]),kr=")
r("const z=csPerte(g0,[san,...o.pv],c,1,18);if(z)return","const z=csTenu(csPerte(g0,[san,...o.pv],c,1,18),o.l,[csMat(g0,e),ap]);if(z)return")
r("l-ap-100*csMat(g0,c)>=80*","l-ap-100*csMat(g0,c)>=115*")

# ---- 3. un mat en un coup rate : c'est la premiere chose a dire
r(" /* 1. le mat */\n"," /* 0. j'avais le mat sous la main */\n if(mieux){const x=new Chess(f);if(x.move(mieux)&&x.in_checkmate())return R0('rate',`Tu pouvais le mater tout de suite, avec <b>${fr(mieux)}</b>.`)}\n /* 1. le mat */\n")
r("C.z.k=='rate'&&(C.pv0||[]).length>2","C.z.k=='rate'&&((C.pv0||[]).length>2||/#$/.test((C.pv0||[])[0]))")

# ---- 4. le bilan connait la suite du moteur : la raison d'une grosse faute n'est plus « tu ne peux plus roquer »
r("&&!/[kq]/.test(m.flags)&&tot>16){const q=enf","&&!/[kq]/.test(m.flags)&&tot>16&&!(o.grave&&o.l>=250)){const q=enf")
r("if(!vif())return null;const bas=bascule(E,G.me),basA=bascule(E,G.me=='w'?'b':'w'),","if(!vif())return null;const bas=bascule(E,G.me),basA=bascule(E,G.me=='w'?'b':'w');if(bas){const y=E[bas.k+1];if(y&&y.f&&!new Chess(y.f).game_over()){const q=await sfPv(y.f,500,undefined,12).catch(()=>null);if(!vif())return null;if(q&&q.pv&&q.pv.length){y.b=bas.x=q.pv[0];y.pv=q.pv}}}const ")
r("habTxt(cause(bas.f,bas.m,r,-v*y.s,bas.b,{grave:1})","habTxt(cause(bas.f,bas.m,r,-v*y.s,bas.b,{grave:1,l:bas.l,...(y&&y.pv?{pv:y.pv}:{})})")
r("-v*y.s,x.b,{grave:1}).t","-v*y.s,x.b,{grave:1,l:(x.s-y.s)*v,...(y.pv?{pv:y.pv}:{})}).t")

# ---- 5. un sacrifice qui mate se felicite
r(" if(m.t=='beau'||m.t=='meilleur')return P("," const sm=x.c==me&&y&&y.s*(me=='w'?1:-1)>=28e3&&suSac(x.f,mv(x.f,x.m));if((m.t=='beau'||m.t=='meilleur')&&sm)return P(`${J} : tu donnes ${PM[mv(x.f,x.m).piece]}, et le mat est forcé. Bravo.`);\n if(m.t=='beau'||m.t=='meilleur')return P(")

r("if(b&&biEcart(x.s*v,b.s)>=60&&b.s<500)C.push({k,m,e:biEcart(x.s*v,b.s)})","const sm=E[k+1].s*v>=28e3&&suSac(x.f,m);if(b&&biEcart(x.s*v,b.s)>=60&&(b.s<500||sm&&b.s<28e3))C.push({k,m,e:biEcart(x.s*v,b.s)+(sm?1e4:0)})")

r("const e=biEcart(a.s,b.s);if(e>=80&&(!r||e>r.e))r={k:c.k,s:a.s,second:b.s,e,beau:biBeau(E,c.k,a.s,b.s)}","const sm=c.e>=1e4,e=biEcart(a.s,b.s)+(sm?1e4:0);if(e>=80&&(!r||e>r.e))r={k:c.k,s:a.s,second:b.s,e,beau:sm||biBeau(E,c.k,a.s,b.s)}")

# ---- 6. apres une victoire, un petit ecart n'est pas un moment ou la partie bascule
r("if(R.bas&&!G.rp){const e=R.bas;","if(R.bas&&!G.rp&&(r!='w'||R.bas.l>=300)){const e=R.bas;")

# ---- 8. « ta dame etait deja perdue » : seulement si aucun coup ne la sauvait
r("return z&&z.captured==r.captured&&z.to==r.to})(new Chess(f)))return R0('calme'","return z&&z.captured==r.captured&&z.to==r.to})(new Chess(f))&&!g0.moves().some(s=>{const q=new Chess(f),y=q.move(s);return csPrend(q,e)[0]-(y.captured?PVV[y.captured]:0)<PVV[r.captured]/2}))return R0('calme'")

# ---- 9. sa prise donne echec et vise une autre piece : c'est ce qu'il faut voir, pas le pion
r("return false};\n const nu=ALL.filter(","return false};\n if(o.grave&&o.l>=200&&r&&!evite){const h=new Chess(g.fen());h.move(r.san);const q=h.in_check()&&hits(h,r.to).filter(s=>{const p=h.get(s);return p&&p.color==c&&/[nbrq]/.test(p.type)&&s!=m.from}).sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type])[0];if(q&&hits(h,r.to).some(s=>{const p=h.get(s);return p&&p.type=='k'&&p.color==c})&&!h.moves({verbose:true}).some(x=>x.to==r.to&&x.captured))return R0('fourchette',`Après <b>${fr(r.san)}</b>, ton roi est en échec, et s${PN[r.piece].replace(/^le /,'on ').replace(/^la /,'a ')} attaque aussi ${PM[h.get(q).type]} en ${q}.`)}\n const nu=ALL.filter(")

# ---- 10. donner une piece ne passe jamais, meme si une lecture du moteur se trompe. Et une position tres gagnante ne depend plus d'un quart de pion
r("if((o.ouv||o.jeu||o.sur)&&donne&&s-v>=30||","if((o.ouv||o.jeu)&&donne&&v<150&&pnBilan(f,[w.san,...a.pv],me).b<=-2)return false;if(o.sur&&v>=300&&v<28e3&&s-v<.12*v)return true;if((o.ouv||o.jeu||o.sur)&&donne&&s-v>=30||")

# ---- 11. un coup joue a la limite : une lecture longue de plus tranche, au lieu d'un avis qui change
r("if(eg())return{egal:1,e:b?","if(o.jeu&&!eg()&&b&&-a.s>-170&&b.s+a.s<190&&pnBilan(f,[w.san,...a.pv],me).b>=0){const a3=await lire(f1,2000),b3=await lire(f,1200,sol);if(a3&&b3){a=a3;b=b3}}if(eg())return{egal:1,e:b?")

# dans une ouverture, la troisieme lecture reste reservee aux coups qui ne donnent rien, mais elle dure plus longtemps
r("const a3=await lire(f1,900),b3=await lire(f,900,sol);","const a3=await lire(f1,1800),b3=await lire(f,1200,sol);")

# la menace est deja dite : « ne te fait rien gagner » la contredirait
r(" if(bon)T.push(bon);return{t:T.join(' ')"," if(T.length>1&&T[T.length-1]=='Ce coup ne te fait rien gagner.'&&T.some(x=>/il menace de prendre/.test(x)))T.pop();if(bon)T.push(bon);return{t:T.join(' ')")

# doubler ses pions sans rien en echange : l'ecart mesure va de 0,3 a 1 pion, le seuil de 0,3 changeait d'avis
r("if((o.ouv||o.jeu||o.sur)&&donne&&s-v>=30||o.ouv&&abime&&s-v>=30)return false;","if((o.ouv||o.jeu||o.sur)&&donne&&s-v>=30||o.ouv&&abime&&s-v>=10)return false;")
# la lecon ecrite dit deja que ce coup perd : l'avis ne peut pas etre « jouable » a dix centiemes pres
r("const av=acAvis(d,!!csPerte(new Chess(f1),pv,e,1)),i=","const av=acAvis(d,!!csPerte(new Chess(f1),pv,e,1)||!!(deja&&/tu gagnes/.test(deja.e[4]))),i=")

# ---- 12. « Tres propre » pour une partie perdue : si la lecture rapide n'a rien trouve, Stockfish relit les trois coups les plus douteux
r("L=leave(g),bl=[];for(let k=0;","L=leave(g),bl=[],dou=[];for(let k=0;")
r("if(b&&a.s+b.s>230){const A2=","if(b&&g.r=='p'&&a.s+b.s>60)dou.push({f,y:c.history().pop(),k,d:a.s+b.s});if(b&&a.s+b.s>230){const A2=")
r("  {const z={m:g.m,L};await lgPartie(z)","  if(!bl.length)for(const d of dou.sort((x,y)=>y.d-x.d).slice(0,3)){const c2=new Chess(d.f),v=c2.move(d.y);if(!v||c2.game_over())continue;const a=await sfPv(d.f,500,undefined,12).catch(()=>null),b=a&&await sfPv(c2.fen(),500,undefined,12).catch(()=>null);if(t!=T)return null;if(b&&a.m.san!=d.y&&a.s+b.s>=200)bl.push({f:d.f,y:d.y,b:a.m.san,x:b.m.san,l:Math.min(2000,a.s+b.s),k:d.k,c:kind(c2.fen(),b.m.san,v),ph:d.k<20?0:d.f.split(' ')[0].replace(/[^a-z]/gi,'').length<13?2:1})}\n  {const z={m:g.m,L};await lgPartie(z)")
r(":'Très propre : aucune grosse gaffe trouvée.'",":I.g.some(g=>g.r=='p')?'Aucune grosse gaffe trouvée. Ouvre un bilan : tes défaites se sont jouées petit à petit.':'Très propre : aucune grosse gaffe trouvée.'")
r(":'Partie lue : aucune grosse erreur.'}</p>",":x.r=='p'?'Partie lue : pas de grosse gaffe d\\'un coup. Le bilan montre où elle t\\'a échappé.':'Partie lue : aucune grosse erreur.'}</p>")

# apres une victoire, meme regle pour la faute notee pendant la partie
r("const mk0=G.rp?null:moPlus(G);A.mo=","const mk0=G.rp?null:(e=>e&&(over!='w'||e.l>=300)?e:null)(moPlus(G));A.mo=")

# ---- 7. les noms : ni « Roque » ni « Diagonale » ne sont des mots a expliquer
r("(?<![\\\\p{L}\\\\d'’-])(?:${x[0]})(?![\\\\p{L}\\\\d-])`,'iu')","(?<![\\\\p{L}\\\\d'’-]|Tonton |Dia la )(?:${x[0]})(?![\\\\p{L}\\\\d-])`,'iu')")
open('studio/app.html','w').write(h)
