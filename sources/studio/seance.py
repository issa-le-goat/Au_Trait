"""F3 : la seance du jour."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/seance.js').read()+"function coachCard(){")
# accueil : la seance devant, l'ancien programme sous « Choisir moi-meme »
i=h.index(" const D=day(),pl=plan();return`<div class=\"co big0\">");j=h.index("<div class=\"pl\">${pl.map(",i)
h=h[:i]+" const D=day(),pl=plan();return`${seCarte()}<button class=\"chg\" id=\"chm\" aria-expanded=\"${!!A.chm}\" aria-controls=\"plm\">Choisir moi-même</button><div class=\"pl\" id=\"plm\"${A.chm?'':' hidden'}>${pl.map("+h[j+len("<div class=\"pl\">${pl.map("):]
r("else if(e.target.id=='chg')P.lvl=null;else return;","else if(e.target.id=='chg')P.lvl=null;else if(e.target.id=='chm'){A.chm=!A.chm;$('#plm').hidden=!A.chm;e.target.setAttribute('aria-expanded',A.chm);return}else return;")
r("Je te prépare un programme chaque jour. Tu joues comment ?","Je te prépare une séance chaque jour. Tu joues comment ?")
r("Le programme du jour ajoute 50.","La séance du jour ajoute 50.")
# barre du menu
i=h.index("<button class=\"dj\" data-a=\"ouvertures\">");j=h.index("</button>",i)
h=h[:i]+"<button class=\"dj\" data-a=\"seance\"><b>${seOk()&&P.sea.f?'Séance finie':'Ma séance'}</b><span>${(S=>S?S.l.map((_,i)=>`<i class=\"${S.r[i]!=null?'on':''}\"></i>`).join(''):'')(seOk()?P.sea:null)}</span>"+h[j:]
r("pg=Math.min(1,DD.v)+Math.min(5,DD.p)+Math.min(1,DD.m);","pg=0;")
# routes
r("if(h=='confidentialite')return pageV();","if(h=='confidentialite')return pageV();if(h=='seance')return pageSea();")
r("return playO(o,n,A.next||'learn')","return playO(o,n,A.next||(enSea()&&(P.sea.l[P.sea.i].m||'test'))||'learn')")
# ecran de jeu
r("function shell(title,sub,back){","function shell(title,sub,back){const sb=seBar();if(sb)back='ouvertures';")
r("</header><div class=\"main\"><div id=\"board\"></div>","</header>${sb}<div class=\"main\"><div id=\"board\"></div>")
# fin de chaque etape
r("jp(true);","jp(true);seFait(!help&&!miss);")
r("if(ok){g=c;done=v;","if(ok){g=c;done=v;seFait(!miss);")
r("if(!paid){paid=1;","if(!paid){paid=1;seFait(good||mode=='learn');")
r("mode:Q?'defi':A.rev?","mode:Q?'defi':enSea()?'seance':A.rev?")
r(":done&&A.rev?[[A.rev.length?",":done&&enSea()?[['Recommencer',()=>playP(i)],...seBtn()]:done&&A.rev?[[A.rev.length?")
r("ctl(done?[[A.rev?(A.rev.length?","ctl(done&&enSea()?seBtn():done?[[A.rev?(A.rev.length?")
r("   ctl([...(A.rev?[[A.rev.length?","   ctl(enSea()?[['Revoir',()=>playO(o,vi,'learn')],...seBtn()]:[...(A.rev?[[A.rev.length?")
r("'th','dif','ada'])","'th','dif','ada','sea'])")
r("un('bk',x=>","un('sea',x=>ob(x)&&/^\\d{4}-\\d\\d-\\d\\d$/.test(x.d)&&Array.isArray(x.l)&&x.l.length<40&&x.l.every(s=>ob(s)&&/^(o|e|p|pb|ouv)$/.test(s.t)&&txt(s.k,80)&&(s.m===undefined||/^(test|learn)$/.test(s.m)))&&int(x.i,0,40)&&Array.isArray(x.r)&&x.r.every(v=>v===null||v===0||v===1));un('bk',x=>")
i=h.index('</style>\n<svg width')
h=h[:i]+"""#sea{width:100%;min-height:54px;font-size:18px;margin-top:14px}.sef ul{margin:0;padding:14px 16px;list-style:none;display:grid;gap:8px}.sef .fd{margin-top:16px}.sef>p{margin-top:14px}.seq{margin-top:26px;color:var(--zs)}.seq .chips{margin-top:8px}#kc .chg{display:block}
.seb{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center;flex:none;padding-block:0 8px;font-size:13px;font-weight:700;color:#fff}.seb i{display:block;height:7px;border-radius:4px;background:var(--z5);overflow:hidden}.seb u{display:block;height:100%;border-radius:4px;background:var(--za);transform-origin:0 50%;animation:seb .24s cubic-bezier(.2,.8,.2,1)}@keyframes seb{from{transform:scaleX(0)}}
@media(max-width:699px){.seb~.main #board{--s:min(100vw,52dvh)}}@media(min-width:700px){.seb~.main{--sbh:26px}.seb~.main #board{--s:min(56vw,calc(100dvh - 104px),760px)}.seb{max-width:1240px;width:100%;margin:0 auto}}
"""+h[i:]
open('studio/app.html','w').write(h)
