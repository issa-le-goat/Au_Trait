"""F6 : premiers pas."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const last=()=>{const L=P.last;if(L){",open('studio/pas.js').read()+"const last=()=>{const L=P.last;if(L&&L.h=='pas'&&!(ppFini()&&(P.pp||{}).oc)||!L&&P.lvl===0&&!ppFini()&&!Object.keys(P.o||{}).length)return ppCarte();if(L&&L.h!='pas'){")
r("if(a[0]=='p'&&PUZZLES[a[1]]){","if(a[0]=='pas'){if(a[1]=='test')return playPQ();const p=PAS.find(p=>p.k==a[1]);return p?playPas(p):pagePas()}if(a[0]=='oc'){const o=OPENINGS.find(o=>o.id==a.slice(1,-1).join('-'));if(o&&o.vars[a[a.length-1]])return playO(o,+a[a.length-1],'learn',o.side=='w'?9:10)}if(a[0]=='p'&&PUZZLES[a[1]]){")
r("/^#(p|c|d|r)/.test(location.hash)","/^#(p(?!as)|c|d|r)/.test(location.hash)")
# coups interdits : on dit pourquoi
r("this.pc=null;this.mk=[];","this.pc=null;this.miss=null;this.mk=[];")
r("if(m.promotion)this.ask(f,s,c);else c(m)}else{const p=this.g.get(s);","if(m.promotion)this.ask(f,s,c);else c(m)}else{const p=this.g.get(s);if(this.miss&&this.sel&&s!=this.sel&&!(p&&p.color==this.g.turn()))return this.miss(this.sel,s);")
r("this.ghost()}this.pick(null)}};","this.ghost()}if(this.miss&&this.sel&&this.on)return this.miss(this.sel,s);this.pick(null)}};")
r("if(this.legal(c.s).some(m=>m.to==t))this.tap(t);else this.paint()","if(this.legal(c.s).some(m=>m.to==t))this.tap(t);else if(this.miss&&this.on)this.miss(c.s,t);else this.paint()")
# accueil, presentation, lecons
r("first=plan()[0][2][0]","first=P.lvl===0&&!ppFini()?'pas-'+ppNx():plan()[0][2][0]")
r("&&!Object.keys(P.bw||{}).length&&!P.game;","&&!Object.keys(P.bw||{}).length&&!P.game&&!((P.pp||{}).mats>2);")
r("+`</div></header><div class=\"g\"><div class=\"in\"><h2 class=\"sec\">Stratégie</h2><div class=\"grid\">${LESS.map(","+`</div></header><div class=\"g\"><div class=\"in\">${(x=>P.lvl===0||P.pp?`<h2 class=\"sec\">Premiers pas</h2>${x}`:'')(`<div class=\"mn\"><button data-go=\"pas\"><span><b>Comment bougent les pièces</b><small>${ppFini()?'Terminé':'Six petites leçons, puis le mat'}</small></span><i aria-hidden=\"true\">›</i></button></div>`)}<h2 class=\"sec\">Stratégie</h2><div class=\"grid\">${LESS.map(")
i=h.index("function pageM(){");j=h.index("${vdeb()}",i);h=h[:j]+"${P.lvl===0||P.pp?'':'<p class=\"foot\"><button class=\"chg\" data-go=\"pas\">Revoir comment bougent les pièces</button></p>'}"+h[j:]
r("['reviser','Mes révisions','Page','bB']" if "['reviser','Mes révisions','Page','bB']" in h else "['mats','Leçons','wB'],","['mats','Leçons','wB'],") if h.count("['mats','Leçons','wB'],")==1 else None
# ouvertures : une version courte, et la lecture n'est pas une reussite
r("function playO(o,vi,mode){A.next=null;const v=o.vars[vi],L=v.mv,","function playO(o,vi,mode,nc=0){A.next=null;const v=o.vars[vi],L=nc?v.mv.slice(0,nc):v.mv,")
r("let paid=0,ply=0,err=0,","let av=0,jo=0,paid=0,ply=0,err=0,")
r("['Avancer',()=>{if(turn){ply++;","['Avancer',()=>{if(turn){av++;ply++;")
r("function played(m){if(m.san==L[ply][0]){ply++;","function played(m){if(m.san==L[ply][0]){jo++;ply++;")
r("()=>playO(o,vi,mode=='learn'?'test':'learn')]])}","()=>playO(o,vi,mode=='learn'?'test':'learn',nc)]])}")
r("if(end){const good=mode=='test'&&err==0,was=P.o[key]||0;","""if(end&&nc){P.pp=P.pp||{};if(!paid){paid=1;journal('lecon_finie',{type:'debut',id:key,mode,erreurs:err});if(!P.pp.oc){P.pp.oc=1;gain(av>jo?5:15,'v')}save()}$('#panel').innerHTML=h+`<h2 class="${av>jo?'':'good'}">Tu connais le début.</h2><p>Quand tu veux, on joue la suite : ${v.idea}</p>`;return ctl([['Terminer',()=>go('ouvertures')],['Refaire',()=>playO(o,vi,'learn',nc)],['La variante complète',()=>go(`o-${o.id}-${vi}`),'pri']])}
  if(end){const good=mode=='test'&&err==0,was=P.o[key]||0,lu=mode=='learn'&&av>jo;""")
r("seFait(good||mode=='learn');","seFait(good||mode=='learn'&&!lu);")
r("type:'ouverture',id:key,mode,erreurs:err}","type:'ouverture',id:key,mode:lu?'lu':mode,erreurs:err}")
r("gain(good?(was<2?50:10):was?5:20,'v')","gain(good?(was<2?50:10):was||lu?5:20,'v')")
r("h+=`<h2 class=\"good\">${mode=='test'?","h+=`<h2 class=\"${lu?'':'good'}\">${lu?'Tu as tout lu. Joue-la maintenant.':mode=='test'?")
r("[good?'Refaire de mémoire':'Jouer de mémoire',()=>playO(o,vi,'test'),good?'':'pri']","...(lu?[['La jouer',()=>playO(o,vi,'learn'),'pri']]:[[good?'Refaire de mémoire':'Jouer de mémoire',()=>playO(o,vi,'test'),good?'':'pri']])")
r("'dif','ada','sea'])if","'dif','ada','sea'])if") 
r("P.p={...(P.p||{}),...(R.p||{})};","P.p={...(P.p||{}),...(R.p||{})};if(R.pp)P.pp={...R.pp,...(P.pp||{}),mats:Math.max((P.pp||{}).mats||0,R.pp.mats||0)};")
r("un('sea',x=>","un('pp',x=>ob(x)&&Object.keys(x).every(k=>/^(pion|tour|fou|dame|cavalier|roi|reg|saute|v|mx|oc|mats)$/.test(k)&&(x[k]===true||int(x[k],0,3))));un('sea',x=>")
r("On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup. Le reste arrive juste après.","${P.lvl===0?'On commence par les pièces : quelques minutes, et tu sais faire échec et mat.':'On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup.'} Le reste arrive juste après.")
# le coffret attend la fin d'une lecon, d'une seance ou d'un duel
r("if(b>a&&A.ch){A.ul=A.ul||a;return}","if(A.ch||enSea()||/^#(pas|oc)-/.test(location.hash)){if(b>a)A.ul=A.ul||a;return}")
r("{A.rev=null;if(A.ch||P.duc&&","{A.rev=null;if(A.ul&&!A.ch){const u=A.ul;A.ul=0;setTimeout(()=>unlock(u,lvOf(P.xp)),calm()?0:600)}if(A.ch||P.duc&&")
i=h.index('</style>\n<svg width')
h=h[:i]+"""#board.pas .pc{transition-duration:.45s;transition-timing-function:ease-in-out}#board.pas>svg:last-of-type circle{animation:pasc .15s ease-out backwards;transform-box:fill-box;transform-origin:center}@keyframes pasc{from{opacity:0;transform:scale(.4)}}.ppl{margin:18px 0}
"""+"".join(f"#board.pas>svg:last-of-type circle:nth-child({k}){{animation-delay:{(k-1)*20}ms}}" for k in range(2,28))+"\n"+h[i:]
open('studio/app.html','w').write(h)
