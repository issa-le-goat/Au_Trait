h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const save=()=>{try{localStorage.setItem('atelier',JSON.stringify(P))}catch(e){}};","const rawSave=()=>{try{localStorage.setItem('atelier',JSON.stringify(P))}catch(e){}},save=()=>{P.ts=Date.now();rawSave();cloud()};")
r("\nwear(P.set);\n","\nwear(P.set);\n"+open('studio/plus2.js').read()+"\n")
r("['mats','Mats','wK'],['sets','Sets','wR']]","['mats','Leçons','wB'],['profil','Profil','wK']]")
r("function list(tab,html){","function list(tab,html){A.rev=null;A.ch=null;")
r("list('sets',top_('Sets',`Niveau ${l}. ${l<SETS.length?`Encore ${b-P.xp} XP pour «\\u00a0${SETS[l][0]}\\u00a0».`:'Tu as tout débloqué !'}`,'',","list('profil',top_('Sets',`Niveau ${l}. ${l<SETS.length?`Encore ${b-P.xp} XP pour «\\u00a0${SETS[l][0]}\\u00a0».`:'Tu as tout débloqué !'}`,'<button class=\"back\" data-go=\"profil\">‹ Profil</button>',")
r("if(h=='sets')return pageS();","if(h=='sets')return pageS();if(h=='profil')return pageU();if(h=='importer')return pageI();if(h=='reviser'&&ready)return pageR();if(h=='potes'&&ready)return pageD();if(a[0]=='defi'&&ready&&/^[A-Z]{4}$/.test(a[1]))return pageD(a[1]);if(a[0]=='e'&&a[1])return playE(a[1]);if(a[0]=='l'&&LESS[a[1]])return playL(+a[1]);")
r("if(/^#(p|c)/.test(location.hash)||(!/^#[oms]/","if(/^#(p|c|d|r)/.test(location.hash)||(!/^#[omsjlei]/")
# lecons + mats
r("top_('Mats de base','Le roi noir se défend parfaitement. Les cases corail montrent sa cage : rétrécis-la.','','aK')","top_('Leçons','Quoi faire après l\\'ouverture, et comment finir une partie gagnée.','','aK')")
i=h.index("function pageM(){");j=h.index('<div class="grid" style="padding-top:28px">${MATES.map',i)
h=h[:j]+"<h2 class=\"sec\">Stratégie</h2><div class=\"grid\">${LESS.map((l,i)=>{const s=l.s.find(s=>s.f)||l.s[0];return item('l-'+i,mini(s.f||(()=>{const g=new Chess();s.m.split(' ').forEach(m=>g.move(m));return g.fen()})(),!!s.m),l.t,l.d,(P.ls||{})[i]?'Terminée':'À faire',(P.ls||{})[i])}).join('')}</div><h2 class=\"sec\">Mats de base</h2><p class=\"foot\">Le roi noir se défend parfaitement. Les cases corail montrent sa cage.</p>"+h[j:].replace('<div class="grid" style="padding-top:28px">${MATES.map','<div class="grid">${MATES.map',1)
i=h.index("function pageM(){");j=h.index("</div></div>`)}",i);h=h[:j]+"${vdeb()}"+h[j:]
# accueil
r("<div id=\"kc\">${coachCard()}</div>","${(n=>n?`<button class=\"rv\" data-go=\"reviser\"><b>${n}</b><span>${n>1?'choses à revoir':'chose à revoir'} aujourd'hui<small>Tes gaffes et ce que tu risques d'oublier</small></span></button>`:'')(due().length)}<div id=\"kc\">${coachCard()}</div>")
# ouvertures
r("gain(good?(was<2?50:10):was?5:20,'v')}","gain(good?(was<2?50:10):was?5:20,'v');if(good)srOk('o:'+key);else if(mode=='test'||!SR()['o:'+key])srKo('o:'+key)}")
r("ctl([['Revoir',()=>playO(o,vi,'learn')],","ctl([...(A.rev?[[A.rev.length?'Révision suivante':'Terminer',nextRev,'pri']]:[]),['Revoir',()=>playO(o,vi,'learn')],")
# problemes
i=h.index("const mix=()=>");j=h.index("\n",i);h=h[:i]+"const mix=()=>{A.mix=true;go('p-'+mixPick().i)};"+h[j:]
r("txt='',warn='',done=false;\n const L0=inC(p.c)","txt='',warn='',done=false,miss=0,dl='';const Q=A.ch;\n const L0=inC(p.c)")
r("shell(A.mix?'Problème au hasard':","shell(Q?`Défi, problème ${Q.i+1} sur 5`:A.rev?'Révision':A.mix?'Problème pour toi':")
r(",A.mix?'problemes':'c-'+p.c);B.flip",",Q?'potes':A.rev?'reviser':A.mix?'problemes':'c-'+p.c);B.flip")
r("${p.r?'Résolu !':'Résolu : '+p.t}</h2>","${p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}")
r("ctl(done?[['Recommencer',()=>playP(i)],[A.mix||nxt?","ctl(done&&Q?[[Q.i<4?'Problème suivant':'Voir mon score',chNext,'pri']]:done&&A.rev?[[A.rev.length?'Révision suivante':'Terminer',nextRev,'pri']]:Q?[['Pas d\\'indice pendant le défi',()=>{},'',true]]:done?[['Recommencer',()=>playP(i)],[A.mix||nxt?")
r("const fin=()=>{done=true;gain(","const fin=()=>{done=true;const cl=!help&&!miss,d=rate(p,cl),sk='p:'+p.k;if(d)dl=`<p class=\"dl\">Elo problèmes : <b>${EL()}</b> (${d>0?'+':''}${d})</p>`;if(cl){if(SR()[sk])srOk(sk)}else if(p.c!='pion')srKo(sk);if(Q)Q.ok++;gain(")
r("B.shake();warn=`<p><b>${fr(w.san)}</b> n'est pas","miss=1;B.shake();warn=`<p><b>${fr(w.san)}</b> n'est pas")
r("ctl([['Reprendre mon coup',()=>{warn='';draw()},'pri']])}\n draw()}\n\n/* tables","miss=1;if(Q){rate(p,false);srKo('p:'+p.k);return ctl([[Q.i<4?'Problème suivant':'Voir mon score',chNext,'pri']])}ctl([['Reprendre mon coup',()=>{warn='';draw()},'pri']])}\n draw()}\n\n/* tables")
r("Problème au hasard</button>","Problème à mon niveau</button>")
# bots
r("x=` Maintenant, ${fr(z.san)} fait mal.`","addErr({f:f0,y:ls.san,b:y.san,x:z.san,o:'Contre '+b.n,c:kind(f,z.san)});G.e=(G.e||0)+1;x=` Maintenant, ${fr(z.san)} fait mal.`")
r("ctl(over?[['Revanche',","ctl(over?[...(G.e?[[`Mes gaffes (${G.e})`,()=>go('reviser')]]:[]),['Revanche',")
r("/* mouvements */","""/* profil, revisions, potes */
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.sec2{background:var(--card);color:var(--ink)}
.rv{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:center;width:100%;margin-top:14px;padding:12px 18px;border-radius:18px;background:var(--btn);color:var(--bti);text-align:left;transition:transform .15s var(--e)}.rv:active{transform:scale(1.02,.95)}.rv b{font:800 36px/1 Gabarito,Figtree,sans-serif}.rv span{font-weight:700}.rv small{display:block;font-weight:400;font-size:14px;opacity:.85}
.mn button{display:grid;grid-template-columns:1fr auto;align-items:center;width:100%;text-align:left;min-height:68px;padding:8px 0;border-bottom:1px solid var(--line)}.mn b{display:block;font:700 19px/1.2 Gabarito,Figtree,sans-serif}.mn small{color:var(--soft);font-size:14px}.mn i{font-style:normal;font-size:26px;color:var(--soft)}
.bars{display:grid;gap:4px;margin-top:12px}.bars button{display:grid;grid-template-columns:minmax(0,1fr) 34% 52px;gap:12px;align-items:center;min-height:44px;text-align:left;padding:0;font-weight:600;font-size:15px}.bars i{height:12px;border-radius:6px;background:var(--card);overflow:hidden}.bars u{display:block;height:100%;background:var(--ok);border-radius:6px}.bars em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums}
.fd{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.fd input,.fd select{flex:1 1 150px;min-height:48px;font:inherit;font-size:16px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 14px}.fd select{flex:0 1 130px}
textarea{width:100%;min-height:96px;margin-top:6px;font:14px/1.4 ui-monospace,monospace;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;overflow-wrap:anywhere;resize:vertical}label.foot{display:block;margin-top:12px}
.rk{display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:10px;align-items:center;min-height:48px;border-bottom:1px solid var(--line)}.rk b{font:800 20px/1 Gabarito,Figtree,sans-serif}.rk span{overflow:hidden;text-overflow:ellipsis;font-weight:600}.rk em{font-style:normal;color:var(--soft);font-variant-numeric:tabular-nums}.rk.me{color:var(--acc)}
.gm>div{display:grid;grid-template-columns:36px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}.gm i{padding:0;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;font:800 18px/1 Gabarito,Figtree,sans-serif;font-style:normal;color:#fff;background:#56696b}.gm .g{background:#0b6b50}.gm .p{background:#b3261a}.gm b{display:block}.gm small{display:block;font-size:14px;line-height:1.4;color:var(--soft)}.gm button{min-height:44px;padding:0 12px;border-radius:12px;background:var(--card);font-weight:600;font-size:14px}
.dl{font-weight:600}.dl b{font-size:20px}
/* mouvements */""")
r("on débloque 50 sets","on révise au bon moment, on retravaille ses propres gaffes, on analyse ses parties en ligne, on suit dix leçons de stratégie, on défie ses amis, on débloque 50 sets")
open('studio/app.html','w').write(h)
