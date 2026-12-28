"""Lot « faire decouvrir le reste » : une seule suggestion en fin de partie, une carte differente toutes les six positions en Non-stop."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function homeO(){",open('studio/decouvre.js').read()+"function homeO(){")
# --- partie contre un bot ; apres deux defaites, les trois sorties claires suffisent
r("(G.rp?'':'<div id=\"bil\"></div>'+(over=='l'&&!OD(b)?sortieTxt(b):''))","(G.rp?'':'<div id=\"bil\"></div>'+(over=='l'&&!OD(b)?sortieTxt(b):'')+sugHtml(sg0))")
r("h=OD(b)&&!G.rp?odTexte(b):","if(sg0===undefined)sg0=G.rp||over=='l'&&!OD(b)&&sortie2()?null:sugFin({M:G.m,me,g,r:over,quit,od:OD(b)});h=OD(b)&&!G.rp?odTexte(b)+sugHtml(sg0):")
r("let nosf=0,his0='',bad=false,g=new Chess()","let sg0,nosf=0,his0='',bad=false,g=new Chess()")
r("if($('#ods'))$('#ods').onclick=odPartage;","if($('#ods'))$('#ods').onclick=odPartage;if(over)sugLie(sg0);")
# --- partie contre Pepin
r("""<div id="prm"></div>'}`;""","""<div id="prm"></div>'}${sugHtml(s1)}`;sugLie(s1);""")
r("const q=over=='w'&&plein&&L[0];","const q=over=='w'&&plein&&L[0],s1=q?null:sugFin({M:G.m,me:'w',g,r:over,quit,h:G.h});")
# --- apres la variante conseillee, la revanche
r("function finEcran(o){","function finEcran(o){{const v=P.rv&&P.rv.s&&location.hash=='#'+P.rv.s&&rvO();if(v)o={...o,suite:[`Ta revanche ${v.t[0].toLowerCase()+v.t.slice(1)}`,rvGo]}}")
# --- Non-stop
r("const nsDe=k=>k.startsWith('o:')?nsOuv(k):pbDe(k);","const nsDe=k=>k.startsWith('o:')?nsOuv(k):k.startsWith('e:')?nsErr(k.slice(2)):k=='c:course'?{k,c:'co',co:1,start:'8/8/8/8/8/8/8/K1k5 w - - 0 1',side:'w',mv:[]}:pbDe(k);")
r("let p=null,g='n';\n if(j==2)","let p=null,g='n';\n const C=nsCarte(n,pris,libre);if(C){S.t=n+1;S.k=C.k;S.g=C.g;S.ca=1;delete S.p;save();return}S.ca=0;\n if(j==2)")
r("const nsCons=p=>{","const nsCons=p=>{if(P.ns.ca&&P.ns.g=='g')return`${p.side=='w'?'Les blancs jouent':'Les noirs jouent'}. Celle-là, tu l'as ratée.<small>${p.err?`Ta partie ${esc((ERR().find(e=>e.i==p.err)||{}).o||'').replace(/^Contre /,'contre ')}`:'À toi de la reprendre.'}</small>`;")
r("if(!p.ouv)glNote(p.c,'p',p.k);","if(!p.ouv&&!p.err)glNote(p.c,'p',p.k);")
r("S.l=[...S.l,[S.k,2]].slice(-40);S.m=nsElan(S.m||0,2);","S.l=[...S.l,[S.k,2]].slice(-40);if(!S.ca)S.m=nsElan(S.m||0,2);")
r("gain(r.ok?8:4,'p')}else pbCompte(p,r,'nonstop');","gain(r.ok?8:4,'p')}else if(p.err){journal('nonstop_gaffe',{ok:r.ok});if(r.ok)srOk('e:'+p.err);else srKo('e:'+p.err);gain(r.ok?8:4,'p')}else pbCompte(p,r,'nonstop');")
r("S.b=(S.b||0)+ok;S.m=nsElan(m0,ok);","S.b=(S.b||0)+ok;S.q=ok?(S.q||0)+1:0;if(!p.err)S.m=nsElan(m0,ok);")
r("const nm=p.ouv?p.nom:","const nm=p.err?'Ta gaffe':p.ouv?p.nom:")
r("journal('nonstop_probleme',{ok:r.ok,passe:false});nsBarre(dx,de);","journal('nonstop_probleme',{ok:r.ok,passe:false});nsBarre(dx,de);")
# la carte Course : la derniere position reste a l'ecran, le geste et « Passer » continuent
r(" J=pbJeu(p,{de:E?E.n:0,miss:E?E.m:0,ind:E?E.h:0,pas:(n,m,h)=>{S.p={k:S.k,n,m,h};rawSave()}",""" if(p.co){fait=true;A.nsj=0;S.q=0;const z=S.l.filter(x=>x[1]!=2&&x[0]!='c:course').pop(),q=z&&nsDe(z[0]),g=q?new Chess(q.start):new Chess();let l=null;if(q)for(const m of q.mv)l=mk(g,m[0]);B.cr=false;B.flip=!!q&&q.side=='b';B.init();B.show(g,l,null);
  dire('Cinq de suite sans faute !<small>Tente la Course : de plus en plus dur, trois erreurs et c\\'est fini.</small>','ok');ctl([['Terminer',()=>{T++;nsPioche();nsFin()}],['Passer',av],['La Course',()=>{T++;nsPioche();journal('nonstop_course');go('course')},'pri']]);$('#ctl .pri').focus({preventScroll:true})}
 else J=pbJeu(p,{de:E?E.n:0,miss:E?E.m:0,ind:E?E.h:0,pas:(n,m,h)=>{S.p={k:S.k,n,m,h};rawSave()}""")
r("nom:'Problème suivant'})}}});bt();if(E&&E.n)","nom:'Problème suivant'})}}});if(!p.co)bt();if(E&&E.n)")
r(".filter(p=>p&&!p.ouv).slice(-3);S.z=1;",".filter(p=>p&&!p.ouv&&!p.err&&!p.co).slice(-3);S.z=1;")
# une ouverture preparee n'est pas recalculee a l'affichage
r("function nsOuv(cle){let o,v,i;if(cle){","let nsOM=null;function nsOuv(cle){let o,v,i;if(cle&&nsOM&&nsOM.k==cle)return nsOM;if(cle){")
r("return{k:cle,c:'ouv',ouv:1,","return nsOM={k:cle,c:'ouv',ouv:1,")
# le changement d'ecran d'abord, le reste apres
r("A.s10k={PageDown:av};if(sens){const h=$('.bar h1');h.tabIndex=-1;h.focus({preventScroll:true})}","A.s10k={PageDown:av};if(sens)wait(()=>{const h=$('.bar h1'),a=document.activeElement;if(h&&(!a||a==document.body)){h.tabIndex=-1;h.focus({preventScroll:true})}},calm()?0:300);")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".sgf{display:flex;align-items:center;gap:14px;width:100%;min-height:60px;margin-top:16px;padding:10px 16px;border-radius:calc(16px*var(--sq,1));background:var(--z1);color:var(--zx);text-align:left}.sgf small{display:block;font-size:14px;line-height:1.35;opacity:.85}.sgf b{display:block;font-size:17px;line-height:1.25;margin-top:2px}.sgf>span:not(.sgi){flex:1;min-width:0}.sgf>i{font-style:normal;opacity:.6}.sgi{width:52px;flex:none}
"""+h[i:]
open('studio/app.html','w').write(h)
