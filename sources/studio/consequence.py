"""Le coach dit ce que le coup coute (piece en prise, fourchette, roque perdu, pieces enfermees, roi expose, retard), au lieu de le decrire."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* commentaire ecrit, si la partie suit une ouverture de l'appli */",open('studio/consequence.js').read()+"/* commentaire ecrit, si la partie suit une ouverture de l'appli */")
r("bad=q[1]=='q3'||q[1]=='q4';warn=bad||q[1]=='q2';","bad=q[1]=='q3'||q[1]=='q4';warn=bad||q[1]=='q2';const cs=warn?consequence(f0,ls.san,ck.m,ck.s,new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'}).san):'';if(cs)w0=cs;")
r("${pe?perduTxt(pe):txS(w0,14)}","${cs||txS(w0,14)}")
r("x=(pe?` ${perduTxt(pe)}`:'')+` L'autre peut répondre ${fr(z.san)}.`+x","x=(cs?'':` L'autre peut répondre ${fr(z.san)}.`)+x")
r("`${up(own('k'))} change de case, sans roquer.`","/[KQ]/.test(c=='w'?f.split(' ')[2]:f.split(' ')[2].replace(/[KQ]/g,'').toUpperCase())?`${up(own('k'))} bouge : il ne pourra plus roquer.`:`${up(own('k'))} change de case.`")
# bilan d'une vraie partie : la meme phrase
r("p=rlPerte(E,k),ex=expl(x.f,mv(x.f,x.m),moi);","p=rlPerte(E,k),cs=moi&&p>=80&&q!='th'&&y.b?consequence(x.f,x.m,mv(y.f,y.b),-(x.c=='w'?1:-1)*y.s,x.b):'',ex=cs||expl(x.f,mv(x.f,x.m),moi);")
r("if(p>=170&&y.b){const r=mv(y.f,y.b);","if(p>=170&&y.b&&!cs){const r=mv(y.f,y.b);")
open('studio/app.html','w').write(h)
