"""Les ajouts demandes par les testeurs, sans serveur : echelle des bots, lecon rappelee, temps par coup, menaces, position libre, PGN, course et devoir par lien, partie a deux."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:110],h.count(a));h=h.replace(a,b)
r("function route(){",open('studio/ajouts.js').read()+"function route(){")
r(" if(h=='problemes')return pageP();"," if(ajRoute(h,a))return;if(h=='problemes')return pageP();")
r("critique-|course-|derniere|defi|","critique-|course-|derniere|defi|faire-|")
# ---- partie depuis une position : G.f0
r("const load=()=>{g=new Chess();ls=null;for(const s of G.m)ls=g.move(s)};load();","const tr0=G.f0?G.f0.split(' ')[1]:'w',load=()=>{g=G.f0?new Chess(G.f0):new Chess();ls=null;for(const s of G.m)ls=g.move(s)};load();")
r("hs=()=>{const x=new Chess(),o=[x.fen()];","hs=()=>{const x=G.f0?new Chess(G.f0):new Chess(),o=[x.fen()];")
r("function book(){const m=[];","function book(){if(G.f0)return null;const m=[];")
r("const bn=bookSay(G.m),","const bn=G.f0?'':bookSay(G.m),")
r("while(G.m.length&&(G.m.length%2==0)!=(me=='w'))G.m.pop();","while(G.m.length&&(G.m.length%2==0)!=(me==tr0))G.m.pop();")
r("if(G.m.length==0&&me=='b')return begin();","if(G.m.length==0&&me!=tr0)return begin();")
r("B.show(g,ls,my?played:null,over?null:me);strip('w',G.m,G.m.length);","B.show(g,ls,my?played:null,over?null:me);strip(tr0,G.m,G.m.length);")
r("const b=bots().find(x=>x.id==G.b),g=new Chess();let l=null;for(const s of G.m)","const b=bots().find(x=>x.id==G.b),g=G.f0?new Chess(G.f0):new Chess();let l=null;for(const s of G.m)")
r("  ctl(over&&OD(b)&&!G.rp?","  ctl(over&&G.f0?ajFinF(G,b,op):over&&OD(b)&&!G.rp?")
r("&&Array.isArray(x.m)&&joue(x.m)&&","&&Array.isArray(x.m)&&(x.f0===undefined?joue(x.m):typeof x.f0=='string'&&!!ajFen(x.f0)[0]&&ajFen(x.f0)[0]==x.f0&&x.m.length<600&&(g=>x.m.every(m=>san(m)&&g.move(m)))(new Chess(x.f0)))&&(x.tp===undefined||Array.isArray(x.tp)&&x.tp.length<400&&x.tp.every(e=>Array.isArray(e)&&int(e[0],0,600)&&int(e[1],0,3600)))&&")
# ---- le temps de chaque coup, les pieces donnees
r("function draw(){if(film)return;if(qs&&!over)return qmDraw();","let tpn=-1,tp0=0,tpv=null,mnn=0,mnf='';function draw(){if(film)return;if(!over&&!busy&&g.turn()==me&&tpn!=G.m.length){tpn=G.m.length;tp0=performance.now()}if(qs&&!over)return qmDraw();")
r("const qv0=garde?qv:'';","const dt=garde?tpv:ajDt(tp0);tpv=dt;const qv0=garde?qv:'';")
r("ls=g.move(m);G.m.push(ls.san);if(!ht0&&!G.rp)","ls=g.move(m);G.m.push(ls.san);if(dt!==null)G.tp=[...(G.tp||[]).filter(e=>e[0]<G.m.length-1),[G.m.length-1,dt]].slice(-300);if(!ht0&&!G.rp)")
r("x:z.san,n:G.m.length-1}].slice(-40);save()}","x:z.san,n:G.m.length-1,...(dt===null?{}:{t:dt}),...(ajDonne(cz,loss)?{d:1}:{})}].slice(-40);save()}")
r("<b>${fr(ls.san)}</b>${tag(...q)} ${cs||txS(w0,14)} Mieux : <b>${fr(y.san)}</b>.</p>`","<b>${fr(ls.san)}</b>${tag(...q)} ${cs||txS(w0,14)} Mieux : <b>${fr(y.san)}</b>.${bad&&!G.pd?ajVite(dt,G.m.length):''}</p>`")
r("function done(){PD.stop();","function done(){PD.stop();ajPzMet(G,b);")
# ---- la lecon de la derniere fois, et le bilan
r("journal('bilan_vu',{resultat:res});if(court||!mo.length)A.mf=0;" if "journal('bilan_vu',{resultat:res});if(court||!mo.length)A.mf=0;" in h else "journal('bilan_vu',{resultat:res});\n  if(court||!mo.length)A.mf=0;","journal('bilan_vu',{resultat:res});if(R.bas)ajLc(biHab(E,R.bas),G);\n  if(court||!mo.length)A.mf=0;")
r("return z.t?`<p class=\"say\"><b>${fr(e.y)}</b> t'a coûté cher.","if(z.t)ajLc(habTxt(z,e.f,e.y,m),G);return z.t?`<p class=\"say\"><b>${fr(e.y)}</b> t'a coûté cher.")
r("if(court)return dit(`<p class=\"bip\" role=\"status\">${esc(R.t)}</p>`);","if(court)return dit(`<p class=\"bip\" role=\"status\">${esc(R.t)}</p>${ajTemps(G)}`);")
r("<p class=\"foot\">${R.bons} bon${R.bons>1?'s':''} coup${R.bons>1?'s':''} sur ${R.tot}.</p>`);","<p class=\"foot\">${R.bons} bon${R.bons>1?'s':''} coup${R.bons>1?'s':''} sur ${R.tot}.</p>${ajTemps(G)}${ajPzTxt(G)}`);")
# ---- a mon tour : la lecon rappelee, sa menace, la regle des 50 coups
r("h=bad||warn?hk+hb:hb+hk;h+=","const leR=OD(b)?'':ajRappel(G),mnf1=g.fen();if(mnf!=mnf1){mnf=mnf1;mnn=0}h=(bad||warn?hk+hb:leR?hb+leR:hb+hk)+ajPreuve(G,'');const mnO=my&&!busy&&!G.sf&&!OD(b)&&G.m.length>1&&!g.in_check()&&!ht;h+=ajR50(g.fen())+(mnO?`<button class=\"txj\" id=\"mna\"><b>${mnn?'':'Que menace-t-il ?'}</b></button>`:'');h+=")
r("if($('#txj'))$('#txj').onclick=","if($('#mna')){const mt=()=>{$('#mna').innerHTML=mnn?`<span role=\"status\">${ajMontre(g.fen(),mnn)}</span>${mnn<2&&ajMenace(g.fen())?' <b>Voir comment</b>':''}`:'<b>Que menace-t-il ?</b>'};if(mnn)mt();$('#mna').onclick=v=>{v.stopPropagation();mnn=mnn>1?0:mnn+1;if(!mnn){B.arr=[];B.paint()}mt()}}if($('#txj'))$('#txj').onclick=")
# ---- fin de partie : le bot suivant te provoque
r("esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+(G.rp?'':","esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+ajPreuve(G,over)+(ajNx?ajSuivant(ajNx):'')+(G.rp?'':")
r("  if(over){const T={w:'Gagné !'","  const ajNx=over=='w'&&!G.rp&&!OD(b)?rvSuit(b):null;if(over){const T={w:'Gagné !'")
r("['Autre adversaire',()=>go('jouer'),'pri']]:[...(G.pd?[]:[['Reprendre'","ajNx?['Contre '+ajCourt(ajNx),()=>ajVs(ajNx.id,op),'pri']:['Autre adversaire',()=>go('jouer'),'pri']]:[...(G.pd?[]:[['Reprendre'")
r("if(over)sugLie(sg0);","if(over)sugLie(sg0);if($('#ajn'))$('#ajn').onclick=()=>ajVs(ajNx.id,op);")
# dans l'ordre de force : Kavi avant Zorg
r("const rvSuit=b=>BOTS.find(x=>x.l>b.l&&!OD(x)&&!(P.bw||{})[x.id]),","const rvSuit=b=>ajOrd().find(x=>x.l>b.l&&!(P.bw||{})[x.id]),")
# ---- la page Jouer
r("'Tu as battu le précédent. Voici le suivant.'","AJP[R.b.id]?`« ${AJP[R.b.id]} »`:'Tu as battu le précédent. Voici le suivant.'")
r("${f?'':rcT(['importer','express','defier','mon-bot'])}","${f?'':ajEch()+rcT(['importer','express','defier','mon-bot'])+ajPotes()+ajMn([['poser','Partir de ma position','Pose les pièces ou colle une FEN']])}")
r(" jeuBind();odBind();cxBind();pdBind();"," jeuBind();ajEchB();odBind();cxBind();pdBind();")
# ---- finales : prends l'autre camp
r("['Continuer',()=>{fini='';lim=n+15;draw()},'pri']]","['Prouve-le',()=>ajJoue(g.fen(),me=='w'?'b':'w','stockfish',{pr:1})],['Continuer',()=>{fini='';lim=n+15;draw()},'pri']]")
r("mais l\\'échiquier, si : continue jusqu\\'à la nulle.'","mais l\\'échiquier, si : continue jusqu\\'à la nulle. Ou prends l\\'autre camp, et prouve que ça gagne.'")
r("`<p class=\"foot\">Coup ${Math.min(lim,n+1)} sur ${lim}.</p>`:''}","`<p class=\"foot\">Coup ${Math.min(lim,n+1)} sur ${lim}.</p>`:''}${ajR50(g.fen(),10)}")
# ---- « Bon, mais il y a mieux »
r("if(eg())return{egal:1,t:'',mv:[]}}","if(eg())return{egal:1,e:b?Math.max(1,Math.min(2000,b.s+a.s)):0,t:'',mv:[]}}")
for a,done,bons in (("${fr(done.san)}</b> ${expl(e.f,done,true)}</p><p class=\"say o\">${e.c=='Occasion","Cette fois, c'est bon !",0),("${fr(done.san)}</b> ${expl(e.f,done,true)}</p><p class=\"say o\"><b>${fr(e.y)}</b> permettait","Voilà.",0)):
    r("<h2 class=\"good\">"+done+"</h2><p class=\"say\"><b>"+a,"<h2 class=\"good\">${ajx>=30?'Bon, mais il y a mieux.':'"+done.replace("'","\\'")+"'}</h2><p class=\"say\"><b>"+a.replace("</p><p class=\"say o\">","</p>${ajMieux(e.f,done,e.b,ajx)}<p class=\"say o\">"))
r("ok=!!(R&&R.egal&&v.san!=e.y);","ok=!!(R&&R.egal&&v.san!=e.y);ajx=ok?R.e||1:0;",2)
r("let g=new Chess(e.f),done=0,hint=0,miss=0,txt='',busy=0;","let g=new Chess(e.f),done=0,hint=0,miss=0,txt='',busy=0,ajx=0;",2)
r("function draw(){B.show(g,done||null,done||busy?null:played);const b=new Chess(e.f).move(e.b);let h;\n  if(done)h=","function draw(){B.show(g,done||null,done||busy?null:played);if(done)ajDeux(e.f,done,e.b,ajx);const b=new Chess(e.f).move(e.b);let h;\n  if(done)h=")
r("function draw(){B.show(g,done||null,done||busy?null:played);const y=new Chess(e.f).move(e.b);let h;\n  if(done)h=","function draw(){B.show(g,done||null,done||busy?null:played);if(done)ajDeux(e.f,done,e.b,ajx);const y=new Chess(e.f).move(e.b);let h;\n  if(done)h=")
r("()=>{T++;der?epFin():pageEp()},'pri']]);","()=>{T++;der?epFin():pageEp()},'pri']]);if(!vue)ajEpMieux(g.fen(),w,S[0],vif);")
# ---- la course : graine, defi, record
r("let cible=EL()-400,score=0","const Df=A.cod||null,base=Df?Df.b:EL()-400,gr=Df?Df.g:coGraine(stock,base,vu),tire=coSuite(gr,base,stock);A.cod=null;let nb=0,cible=base,score=0")
r("p=coTire(stock,cible,pris,vu);if(!p)return fin('stock');","p=tire(nb++);if(!p)return fin('stock');")
r("if(score&&C.n<=3)gain(Math.min(40,2*score),'p');","const mien=coDe(gr)||[gr,f,score,base];if(!coDe(gr))C.df=[mien,...(C.df||[])].slice(0,20);if(score&&C.n<=3)gain(Math.min(40,2*score),'p');")
r("list('problemes',top_(coSc(score),`${rec?`Ton record : ${score}.`:","list('problemes',top_(rec?av?'Nouveau record !':'Ton premier record !':coSc(score),`${Df?coDuel(mien[2],Df)+' ':''}${rec?av?`Avant : ${av}.`:'':")
r("`,'<button class=\"back\" data-go=\"course\">‹ Course</button>','aQ')+`</div></header><div class=\"g\"><div class=\"in\"><p class=\"vh\" role=\"status\">Course finie.","`,'<button class=\"back\" data-go=\"course\">‹ Course</button>','aQ')+`${rec?`<p class=\"cog\"><b>${score}</b> problème${ajS(score)}</p>`:''}</div></header><div class=\"g\"><div class=\"in\"><p class=\"vh\" role=\"status\">Course finie.")
r("<button class=\"act${n?' sec2':''}\" id=\"con\" style=\"margin:0\">Recommencer</button></div></div></div>`);","<button class=\"act${n?' sec2':''}\" id=\"con\" style=\"margin:0\">Recommencer</button></div>${mien[2]?coEnvZ(mien,Df):''}</div></div>`);coEnvB(mien);")
r("if(rec&&av)an($('#list h1'),[{transform:'scale(.9)'},{transform:'scale(1.06)',offset:.6},{transform:'none'}],{duration:400});","if(rec)coRec();")
r("un('co',x=>ob(x)&&Object.keys(x).every(k=>/^(r|d|j|n|a|e|vu)$/.test(k))","un('co',x=>ob(x)&&Object.keys(x).every(k=>/^(r|d|j|n|a|e|vu|df)$/.test(k))&&(x.df===undefined||Array.isArray(x.df)&&x.df.length<=20&&x.df.every(d=>Array.isArray(d)&&/^[a-z0-9]{6}$/.test(d[0])&&/^[ts]$/.test(d[1])&&int(d[2],0,999)&&int(d[3],-400,4000)))")
# ---- pages voisines
r("</form>`:'<p class=\"foot\">${CXT}</p>`" if 0 else "<p class=\"foot\">Au trait n'est lié ni à Chess.com ni à Lichess.","${ajPgnZ()}<p class=\"foot\">Au trait n'est lié ni à Chess.com ni à Lichess.")
r("if($('#cxt'))$('#cxt').onclick=cxTrav;","ajPgnB();if($('#cxt'))$('#cxt').onclick=cxTrav;")
r("<h2 class=\"sec\">Mes gaffes</h2>${E.length?","${ajOccZ()}<h2 class=\"sec\">Mes gaffes</h2>${E.length?")
r("if(d.length)$('#rs').onclick=()=>{A.rev=d.slice(0,20)","ajOccB();if(d.length)$('#rs').onclick=()=>{A.rev=d.slice(0,20)")
r("${moisProg()}<h2 class=\"sec\">À travailler</h2>","${moisProg()}${ajPzGraph()}<h2 class=\"sec\">À travailler</h2>")
r("<div id=\"rkz\" hidden>","${code?'':ajPotes()+ajCoach()}<div id=\"rkz\" hidden>")
r("${li('Vidéos et liens.'","${li('Les liens que tu envoies.','Un défi, une partie, un devoir ou un bilan est écrit dans le lien lui-même. L\\'appli ne l\\'envoie à personne : c\\'est toi qui choisis à qui le donner. Ton prénom n\\'y est que si tu l\\'écris.')}${li('Vidéos et liens.'")
# ---- sauvegarde et fusion : rien ne se perd, rien d'inattendu n'entre
r("/^[cl][\\w-]{1,24}$/.test(x.id||'')&&int(x.i,0,3)","/^[cld][\\w-]{1,24}$/.test(x.id||'')&&int(x.i,0,3)")
r("un('ser',serVal);","un('ser',serVal);un('lc',x=>ob(x)&&txt(x.t,200)&&txt(x.b,20)&&hJ(x.j));un('pz',x=>Array.isArray(x)&&x.length<=30&&x.every(y=>Array.isArray(y)&&hJ(y[0])&&txt(y[1],20)&&int(y[2],0,99)));dic('pot',(x,k)=>ob(x)&&potV(k,x)&&x.t>=0&&(x.n===undefined||txt(x.n,20)));dic('dv',(x,k)=>AJID.test(k)&&ob(x)&&txt(x.t,40)&&dvOk(x.l)&&hJ(x.j)&&(x.res===undefined||Array.isArray(x.res)&&x.res.length<=40&&x.res.every(y=>Array.isArray(y)&&txt(y[0],20)&&Array.isArray(y[1])&&y[1].length==x.l.length&&y[1].every(v=>v===0||v===1)&&int(y[2],0,86400))));dic('dve',(x,k)=>AJID.test(k)&&ob(x)&&Array.isArray(x.r)&&x.r.length<=10&&x.r.every(v=>v===0||v===1)&&int(x.s,0,86400));")
r("hMerge(R,N);gouFusion(R);","hMerge(R,N);if(R.lc&&(!P.lc||R.lc.j>P.lc.j))P.lc=R.lc;if(Array.isArray(R.pz)&&R.pz.length>(P.pz||[]).length)P.pz=R.pz;for(const k of['dv','dve'])if(R[k])P[k]={...R[k],...(P[k]||{})};if(R.pot){const a=P.pot||{};P.pot={...a};for(const k in R.pot)if(!a[k]||R.pot[k].m.length>a[k].m.length)P.pot[k]=R.pot[k]}gouFusion(R);")
i=h.rindex('</style>\n<svg width');h=h[:i]+'''.aje ol{display:flex;gap:6px;list-style:none;margin:6px 0 0;padding:6px 2px 10px;overflow-x:auto;scrollbar-width:none;position:relative}.aje li{flex:none;width:76px;text-align:center}.aje li button{width:100%;min-height:92px;display:grid;justify-items:center;align-content:start;gap:6px;padding:8px 2px;border-radius:calc(16px*var(--sq,1));color:var(--zx);position:relative;opacity:.62}.aje .kv0{width:48px;height:48px;animation:none}.aje li b{font-size:13px;line-height:1.15;font-weight:600}.aje .ok button,.aje .nx button{opacity:1}.aje .nx button{background:var(--z1);box-shadow:inset 0 0 0 2px var(--za)}.aje .ok button::after{content:"✓";position:absolute;right:8px;top:40px;width:22px;height:22px;border-radius:50%;background:var(--zw);color:var(--zwi);font:800 14px/22px Gabarito,sans-serif}.aje .moi{width:56px;display:grid;align-content:start;justify-items:center;gap:6px;padding-top:8px}.aje .moi i{width:36px;height:48px;background:linear-gradient(var(--za),var(--za)) 50% 100%/4px 100% no-repeat;position:relative}.aje .moi i::before{content:"";position:absolute;left:50%;top:0;margin-left:-11px;width:22px;height:22px;border-radius:50%;background:var(--za)}.ajq{margin-top:4px;font-size:16px}.ajq b{margin-right:4px}.aje .act{margin-top:10px}
.ajn{margin-top:0}.ajn .kv0{width:46px;height:46px}#panel .xca.ajn{padding:12px 14px;gap:12px}
.ajo{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}.ajo button{min-height:46px;padding:2px;border-radius:calc(10px*var(--sq,1));background:#8a9bb3;color:#10131c}.ajo button svg{width:34px;height:34px;display:block;margin:auto}.ajo .gom{font-size:12px;font-weight:700;background:var(--z1);color:var(--zx)}.ajo [aria-pressed=true]{outline:3px solid var(--za);outline-offset:1px}.ajo+.chips{padding-block:4px 0}
.ajx{width:100%;max-width:420px;min-height:48px;font:inherit;font-size:16px;color:var(--zx);background:var(--z2);border:1px solid rgb(var(--zxr)/.24);border-radius:calc(12px*var(--sq,1));padding:0 12px}
.ajsel{display:grid;grid-template-columns:3fr 2fr;gap:10px;margin-top:14px}.ajsel select{width:100%;min-width:0}
.cog{margin:18px 0 0!important;font-size:24px!important;font-weight:700;color:var(--zx);transform-origin:0 100%}.cog b{font:800 clamp(120px,38vw,220px)/.8 Gabarito,sans-serif;letter-spacing:-.04em;color:var(--zw);margin-right:6px}.ajg{display:flex;align-items:flex-end;gap:5px;height:120px;margin:14px 0 10px}.ajg i{flex:1;max-width:34px;height:100%;display:grid;grid-template-rows:1fr auto;font-style:normal;text-align:center;align-items:end}.ajg u{display:block;min-height:3px;background:var(--za);border-radius:4px 4px 0 0}.ajg b{font-size:12px;margin-top:4px;color:var(--zs)}
.ajd{margin-top:20px;justify-content:flex-start}.ajres i{background:var(--za)!important;color:var(--zi)!important}.ajr p{margin:0}#mna{text-align:left;line-height:1.4;color:inherit;font-size:15px}#mna:has(span) b{white-space:nowrap}
'''+h[i:]
open('studio/app.html','w').write(h)
