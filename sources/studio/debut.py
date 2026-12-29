"""Lot « le debut » : une partie tout de suite pour qui debute, plus de choix de raccourcis, un gros bouton qui suit la derniere action."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# --- presentation : trois ecrans, et la partie contre Pepin juste apres le premier coup
r('<span aria-hidden="true"><i></i><i></i><i></i><i></i></span><button class="obs">Passer</button>','<span aria-hidden="true"><i></i><i></i><i></i></span><button class="obs">Passer</button>')
r("${up?' <b>+15 XP</b>':''}`;const n=$('#obn');n.disabled=false;n.onclick=s3;n.focus({preventScroll:true})};",
"""${up?' <b>+15 XP</b>':''}`;P.nc=1;save();const n=$('#obn'),deb=P.lvl===0,dc=!deb&&!dcV(dcO()[0]);n.disabled=false;n.textContent=deb?'Jouer contre Pépin':dc?'Commencer : 3 minutes, une idée':'Ma première leçon';n.onclick=()=>bye(deb?'premiere-jeu':dc?'declic-'+dcO()[0]:plan()[0][2][0]);n.insertAdjacentHTML('afterend',`<button class="obs2">${deb?'Revoir les pièces':'Voir l\\'accueil'}</button>`);m.querySelector('.obs2').onclick=()=>bye(deb&&!ppFini()?'pas-'+ppNx():undefined);n.focus({preventScroll:true})};""")
i=h.index(" /* les vraies cases de l'accueil : six deja choisies");j=h.index(" d.querySelector('.obs').onclick=()=>bye();",i);h=h[:i]+h[j:]
i=h.index(",OBR=()=>P.lvl===0?[");j=h.index(";",i);h=h[:i]+h[j:]
r("function playPr(){const R=PG();if(!R.g||","function playPr(){const R=PG();if(!R.g&&!R.n){R.g={h:prH(),m:[]};save()}if(!R.g||")
r("et ta dame. Ici, chaque coup est expliqué comme ça.","et ta dame. ${P.lvl===0?'À toi contre Pépin : il débute aussi, et il te laisse une tour et un fou.':'Ici, chaque coup est expliqué comme ça.'}")
# --- qui debute commence par la partie ; les pieces restent a cote. Celui qui a deja commence les pieces les finit
r("if(k){const p=PAS.find(p=>p.k==k);return{go:'pas-'+k","if(k&&(n||P.lvl!==0)){const p=PAS.find(p=>p.k==k);return{go:'pas-'+k")
r("if(!prFait())return{go:'premiere',t:'Ta première partie'","if(!prFait())return{go:'premiere-jeu',t:'Ta première partie'")
r("(P.last||{}).h=='pas'&&!ppFini())","(P.last||{}).h=='pas'&&!ppFini()&&!PG().n)")
r("txC()?'On commence par les pièces.':'On commence par les pièces : quelques minutes, et tu sais faire échec et mat.'","PG().n?'Tu progresses déjà. Je suis là si tu veux un conseil.':'On commence par une partie. Pépin te laisse une tour et un fou.'")
r("tu sais quoi jouer dès le premier coup.'}</p></div></div>`:''}","tu sais quoi jouer dès le premier coup.'}</p></div>${P.lvl===0&&!ppFini()?`<button class=\"chg kpi\" data-go=\"pas-${ppNx()}\">Revoir les pièces</button>`:''}</div>`:''}")
# --- la derniere partie est retenue
r("P.game=null;if(G.rp)gain(5,'b')","P.game=null;if(!G.rp)P.rv={b:b.id,c:op,r:over};if(G.rp)gain(5,'b')")
r("gain(over=='w'?20:over=='l'?5:10,over=='w'?'m':'b');save();","P.rv={b:'pepin',p:1,r:over};gain(over=='w'?20:over=='l'?5:10,over=='w'?'m':'b');save();")
r("abandon:f=='abandon',aide:0,mode:'express'});","abandon:f=='abandon',aide:0,mode:'express'});P.rv=0;")
r("function serNote(n){","function serNote(n){if(P.rv&&n!='partie_finie'&&n!='moment_reussi'&&!(P.rv.s&&n=='lecon_finie')&&(SERX.test(n)||n=='nonstop_probleme')&&!debutant()){/* un debutant garde sa revanche en haut de l'accueil jusqu'a ce qu'il la joue */P.rv=0;rawSave()}")
# --- le gros bouton
r("dp=!dpJeu(R)&&dpG();","dp=!dpJeu(R)&&dpG(),X=grosO(),Y=X?R&&R.go!=X.go?{go:R.go,t:R.t,r:1}:dp?{go:'derniere',t:'Rejouer les erreurs de ta dernière partie'}:c.go==X.go?null:c:dp||R?{...(R||c),r:R}:null;")
r("${dp?dpBtn(dp):rcG(","${X?grosB(X):dp?dpBtn(dp):rcG(")
i=h.index("${dp||R?`<button data-go=\"${R?R.go:c.go}\"");j=h.index(":''}<button data-go=\"jour\">",i)
h=h[:i]+"${Y?`<button data-go=\"${Y.go}\"${Y.r?' data-rep=\"1\"':''}><span><b>${Y.r?'Reprendre':'Continuer'}</b><small>${Y.t}</small></span><i aria-hidden=\"true\">›</i></button>`"+h[j:]
r("ovLie();dpVeille();cqGuette();","if($('#rvb'))$('#rvb').onclick=rvGo;ovLie();if(!X)dpVeille();cqGuette();")
r("function homeO(){",open('studio/debut.js').read()+"function homeO(){")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".kpi{margin:6px 0 0 100px}
"""+h[i:]
open('studio/app.html','w').write(h)
