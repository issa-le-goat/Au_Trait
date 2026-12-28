"""La meme regle d'XP dans tous les problemes : tout du premier coup, la moitie apres une erreur ou un indice, zero si la solution (ou le coup) a ete montree. L'XP deja gagnee ne bouge pas."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function gain(n,k,q){","""const xpPb=(base,ok,vu)=>vu?0:ok?base:Math.max(1,Math.round(base/2));
function gain(n,k,q){if(!n&&!q){const D=day();D[k]=(D[k]||0)+1;save();return}""")
# le tronc commun : Non-stop, Serie de 10, position du jour, revisions, Mes positions
r("const n=P.p[p.k]||(P.pvu||{})[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(r.ind?.5:1));","const n=xpPb(P.p[p.k]||(P.pvu||{})[p.k]?2:10+10*LV(p)+(p.c=='marathon'?20:0),r.ok,r.ind>1);")
r("gain(r.ok?8:4,'p')","gain(xpPb(8,r.ok,r.ind>1),'p')",2)
r("gain(deja?2:20,'p')","gain(xpPb(deja?2:20,r.ok,r.ind>1),'p')")
r("theme:'garde',mode:'garde'});gain(2,'p')","theme:'garde',mode:'garde'});gain(xpPb(2,r.ok,r.ind>1),'p')")
# la page d'un probleme. coupVu : « Montrer le coup » a servi
r("help=false,vuS=0,","help=false,vuS=0,coupVu=0,")
r("()=>{hint++;help=true;draw()}","()=>{hint++;help=true;if(hint>1)coupVu=1;draw()}")
r("gain(P.p[p.k]||(P.pvu||{})[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(help?.5:1)),'p')","gain(xpPb(P.p[p.k]||(P.pvu||{})[p.k]?2:10+10*LV(p)+(p.c=='marathon'?20:0),!help&&!miss,coupVu),'p')")
# les gaffes a rejouer
r("gain(miss?8:15,'p')","gain(xpPb(15,!miss&&!hint,hint>1),'p')",2)
r("gain(G.f?2:miss?8:15,'p')","gain(xpPb(G.f?2:15,!miss&&!hint,hint>1),'p')")
# menaces, calcul, position critique
r("gain(ok?neuf?8:3:2,'p')","gain(xpPb(neuf?8:3,ok,vue),'p')")
r("gain(ok?20:5,'p');seFait(ok);save();journal('calcul_fini'","gain(xpPb(20,ok,!ok),'p');seFait(ok);save();journal('calcul_fini'")
# roi et pion : un indice ou un coup repris compte comme une aide
r("function undo(){T++;B.pm=[];B.pc=null;const h=hist.pop();if(!h)return;g=new Chess(h.f);last=h.l;san=h.s;n--;state='';hint=null;note=","function undo(){T++;aidK=1;B.pm=[];B.pc=null;const h=hist.pop();if(!h)return;g=new Chess(h.f);last=h.l;san=h.s;n--;state='';hint=null;note=")
r("['Indice',()=>{hint=b[0].m;draw()},'',!!hint]","['Indice',()=>{aidK=1;hint=b[0].m;draw()},'',!!hint]")
r("gain(P.p[p.k]?3:15+5*LV(p),'m')","gain(xpPb(P.p[p.k]?3:15+5*LV(p),!aidK),'m')")
r("function playK(p){","function playK(p){let aidK=0;")
r("gain(ok?15:5,'p');seFait(ok);save();journal('critique_finie'","gain(xpPb(15,ok,!ok),'p');seFait(ok);save();journal('critique_finie'")
open('studio/app.html','w').write(h)
