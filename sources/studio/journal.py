"""Journal local et page Confidentialite."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== import des vraies parties ==== */",open('studio/journal.js').read()+"/* ==== import des vraies parties ==== */")
r("if(h=='couleurs')return pageTh();","if(h=='couleurs')return pageTh();if(h=='confidentialite')return pageV();")
r("gardée${ERR().length>1?'s':''}`]].map(([h,t,p])","gardée${ERR().length>1?'s':''}`],['confidentialite','Confidentialité','Ce que l\\'appli garde, et où']].map(([h,t,p])")
# le profil dit vrai quand rien n'est en ligne
r("<p class=\"foot\">Ton pseudo, ton Elo et ton score au défi sont visibles par les personnes qui ont accès à l'appli. Le reste est privé.</p>","<p class=\"foot\" id=\"cvi\"></p>")
r("function stat(){","function stat(){const v=$('#cvi');if(v)v.textContent=CL.st=='off'?'Ton pseudo et tes scores restent sur cet appareil. Personne d\\'autre ne les voit.':CL.st=='wait'?'':'Ton pseudo, ton Elo et ton score au défi sont visibles par les personnes qui ont accès à l\\'appli. Le reste est privé.';")
r("'Impossible de joindre le site depuis cette maquette. L\\'import marchera dans la version installable. En attendant, essaie le compte de démo.'","`${$('#si').value=='c'?'Chess.com':'Lichess'} ne répond pas. Vérifie ta connexion et réessaie. En attendant, il y a le compte de démo.`")
# evenements
r("if(OBT)onboard();","journal('ouverture',{niv:lvOf(P.xp),app:matchMedia('(display-mode: standalone)').matches});if(OBT)onboard();")
r("P.ob=1;save();const f=()=>{d.remove()","P.ob=1;save();if(!A.obf)journal('presentation_finie',{ecran:+d.dataset.s+1,niveau:P.lvl??null});const f=()=>{d.remove()")
r("if(!paid){paid=1;gain(good","if(!paid){paid=1;journal('lecon_finie',{type:'ouverture',id:key,mode,erreurs:err});gain(good")
r("playL.p=1;P.ls=P.ls||{};","playL.p=1;journal('lecon_finie',{type:'strategie',id:i});P.ls=P.ls||{};")
r("if(!demo)gain(helped?5:P.m[id]?15:60,'m');","if(!demo){journal('lecon_finie',{type:'mat',id,indice:helped,coups:n});gain(helped?5:P.m[id]?15:60,'m')}")
r("const fin=()=>{done=true;","const jp=ok=>journal('probleme_fini',{reussi:ok,ecart:p.r?p.r-EL():null,premier_coup:ok&&!help&&!miss,indice:help,theme:p.c,mode:Q?'defi':A.rev?'revision':A.mix?'niveau':P.last&&P.last.c?'theme':'libre'}),fin=()=>{done=true;jp(true);")
r("miss=1;if(Q){rate(p,false);","miss=1;if(Q){jp(false);rate(p,false);")
r("function done(){A.em=null;","function done(){journal('partie_finie',{bot:b.id,resultat:over=='w'?'gagne':over=='l'?'perdu':'nulle',coups:G.m.length,abandon:quit,aide:help});A.em=null;")
r("const k=A.rev&&A.rev.shift();if(!k){","const k=A.rev&&A.rev.shift();if(!k){if(A.rev&&A.rvn)journal('revision_finie',{n:A.rvn});A.rvn=0;")
r("if(ok){g=c;done=v;gain(","if(ok){g=c;done=v;journal('probleme_fini',{reussi:true,ecart:null,premier_coup:!miss,indice:hint>0,theme:'gaffe',mode:A.rev?'revision':'libre'});gain(")
r("if(m.promotion&&v){state='fini';","if(m.promotion&&v){state='fini';journal('probleme_fini',{reussi:true,ecart:null,premier_coup:null,indice:null,theme:'pion',mode:A.rev?'revision':P.last&&P.last.c?'theme':'libre'});")
r("A.rev=d.slice(0,20);","A.rev=d.slice(0,20);A.rvn=A.rev.length;")
i=h.index('</style>\n<svg width')
h=h[:i]+"""@media(max-width:759px){.cft0 h1{font-size:clamp(28px,8.6vw,35px)}}.cfd ul{margin:10px 0 0;padding:0;list-style:none;display:grid;gap:12px}.cfd li,.cfd p{max-width:62ch;line-height:1.5}.cfd li{padding-left:18px;position:relative;color:var(--zs)}.cfd li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:3px;border-radius:2px;background:var(--za)}.cfd li b,.cfd p{color:#fff}.cfd p.foot{color:var(--zs)}.cfd h2+p{margin-top:8px}.cfd .fd{margin-top:14px}.cfd .act:disabled{opacity:.45;cursor:default}
"""+h[i:]
open('studio/app.html','w').write(h)
