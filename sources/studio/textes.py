"""Moins de texte, au bon moment : une phrase d'abord, le reste derriere « Pourquoi ? »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/textes.js').read()+"function coachCard(){")
# --- problemes
r("strip(p.side,san,san.length);let h=txt;\n  if(done){","""strip(p.side,san,san.length);let h=txt;const C=txC();
  if(done&&C)h=`<div class="rsl"><h2 class="good">${p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}</div><p class="crt">${p.court||TXK[p.k]||txS(p.why,16)}</p>${txPq(`${p.soft?`<p>${p.th}</p>`:''}<p>${p.why}</p>${txt}`,help||miss)}`;
  else if(C){if(!k)h=`<h2>Aux ${col} de jouer</h2><p>${p.th.startsWith('Mat')&&P.last.c?p.th+'. Cherche les échecs.':nul?'Sauve la partie nulle.':p.soft?'Retrouve la suite célèbre.':'Trouve le coup gagnant.'}</p>${p.l?`<p class="vh">Le dernier coup adverse, de ${last.from} vers ${last.to}, est surligné.</p>`:''}`;
   const t=new Chess(g.fen()),m=mk(t,L[k][0]);if(k){const Q0=txt.match(/<p class="say[^]*?<\\/p>/g)||[],moi=Q0.filter(x=>!x.startsWith('<p class="say o'));h=txFin((txRel(last,g,m)?Q0[Q0.length-1]:moi[moi.length-1])||'')}h+=warn;
   if(hint==1){B.arrow([m.from]);h+=`<p class="say o">Indice : ${p.th.toLowerCase()}.<span class="vh"> Regarde la pièce en ${m.from}.</span></p>`}if(hint>1){B.arrow([m.from,m.to]);h+=`<p class="say"><b>${fr(m.san)}</b> ${L[k][1]}</p>`}
   if(k&&!hint)h+='<p class="say"><strong>Et ensuite ?</strong></p>'}
  else if(done){""")
r("if(A.mix&&(done||!k))h=`<p class=\"mx","if(A.mix&&(done&&!C||!k))h=`<p class=\"mx")
r("B.show(g,last,null);strip(p.side,san,san.length);$('#panel').innerHTML=txt;","B.show(g,last,null);strip(p.side,san,san.length);$('#panel').innerHTML=txC()?txFin(line(last,L[k-1][1])):txt;")
# --- ouvertures
r("let av=0,jo=0,paid=0,ply=0,","let av=0,jo=0,paid=0,ply=0,tout=0,")
r("ply=Math.max(ply,0);msg='';hint=0;draw()});\n  let h='';if(ply==0)h=","ply=Math.max(ply,0);msg='';hint=0;tout=1;draw();tout=0});\n  let h='';const C=txC();if(ply==0)h=")
r("h=say(a)+(a+1<ply?say(a+1):'')}","h=C&&!tout&&a+1<ply?txRel(l,g,turn?new Chess(g.fen()).move(L[ply][0]):null)||a<0?say(a+1):say(a):say(a)+(a+1<ply?say(a+1):'')}")
r("${mode=='test'?'Retrouve tous tes coups, sans flèche.':v.idea}</p>`;\n","${mode=='test'?'Retrouve tous tes coups, sans flèche.':C?txS(v.idea,20):v.idea}</p>`;\n")
r("if(msg)h=msg;h+=`<p class=\"ask\">","if(msg)h=msg;if(C)h+=`<p class=\"${ply?'say':'ask'}\"><strong>${msg?'Réessaie.':'À toi.'}</strong><span class=\"vh\"> ${mode=='learn'||hint>1?`Joue ${fr(L[ply][0])}, de ${m.from} vers ${m.to}.`:'Retrouve ton coup.'}</span></p>`;else h+=`<p class=\"ask\">")
r("else{h+='<p class=\"say o\">L\\'adversaire joue…</p>';","else{if(!C||!ply)h+='<p class=\"say o\">L\\'adversaire joue…</p>';")
# --- contre un bot : une bulle a la fois
r("</p>`:note+his;const hb=(said||!kt?row(","</p>`:txC()?(k=>k&&txNb(k)>20?txCoupe(k)+txPq(k):k)(bad?note:txRel(ls&&ls.color!=me?ls:null,g,null)?his:''):note+his;const hb=(said&&!(txC()&&kt)||!kt?row(")
# --- seance et accueil
r("<b>${fait?'C\\'est bon pour aujourd\\'hui.':cours?'Ta séance t\\'attend.':'Ta séance du jour'}</b> ${fait?","<b>${fait?'C\\'est bon pour aujourd\\'hui.':cours?'Ta séance t\\'attend.':txC()?'Ta séance :':'Ta séance du jour'}</b> ${txC()&&!cours?fait?'Repose-toi si tu veux.':`${dc?dc.m?'une vérification, ':'un nouveau motif, ':''}${n?`${n} révision${n>1?'s':''}, `:''}${dc&&!dc.m?2:3} problèmes, une ouverture.`:fait?")
r("<b>Salut, moi c'est Kavi, ton coach.</b> Je te prépare une séance chaque jour. Tu joues comment ?","<b>Salut, moi c'est Kavi${txC()?'.':', ton coach.'}</b> ${txC()?'':'Je te prépare une séance chaque jour. '}Tu joues comment ?")
r("<b>Salut, moi c'est Kavi, ton coach.</b> ${P.lvl===0?","<b>Salut, moi c'est Kavi${txC()?'.':', ton coach.'}</b> ${txC()?P.lvl===0?'On commence par les pièces.':'Cinq minutes, et tu sais quoi jouer.':P.lvl===0?")
r(" Le reste arrive juste après.</p>","${txC()?'':' Le reste arrive juste après.'}</p>")
r("Elle est seulement sur cet appareil. Mets-en une copie de côté, si tu veux.","${txC()?'Elle est seulement sur cet appareil.':'Elle est seulement sur cet appareil. Mets-en une copie de côté, si tu veux.'}")
r("Un mode clair : blanc, noir et bleu. Tu reviens en arrière en touchant la tour.","${txC()?'Un mode clair : blanc, noir et bleu.':'Un mode clair : blanc, noir et bleu. Tu reviens en arrière en touchant la tour.'}")
# --- reglage
r(" ${sSet()}<h2 class=\"sec\">Animations</h2>"," ${txSet()}${sSet()}<h2 class=\"sec\">Animations</h2>");r(" sBind();$('#ltc')"," txBind();sBind();$('#ltc')")
r("'nc','cl'])if","'nc','cl','txt'])if");r("un('cl',x=>int(x,0,1));","un('cl',x=>int(x,0,1));un('txt',x=>/^[cl]$/.test(x));")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".rsl{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 14px}.hl:has(>.cont[hidden]) .big0{position:relative;z-index:2;margin-top:-34px}.crt{font-size:18px;font-weight:600;line-height:1.4}.pq1{margin:2px 0 0}.pq1>summary{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border-radius:12px;background:var(--z1);color:var(--zx);font-weight:600;cursor:pointer;list-style:none}.pq1>summary::-webkit-details-marker{display:none}.pq1>summary::after{content:"";width:8px;height:8px;margin-top:-4px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg)}.pq1[open]>summary::after{margin-top:4px;transform:rotate(-135deg)}.pq1>div{display:grid;gap:10px;padding-top:10px;font-size:16px;line-height:1.5}.bul .pq1>summary{background:var(--zk3);color:var(--zq)}
.rpr{display:block;min-height:44px;margin-top:6px;padding:0;color:var(--zs);font-size:15px;text-align:left}.rpr b{color:var(--zx);text-decoration:underline;text-underline-offset:3px}.say strong{font-weight:700}
"""+h[i:]
open('studio/app.html','w').write(h)
