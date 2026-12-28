"""Dosage : un petit repertoire pour debuter, « quel est le plan ? » dans l'apprentissage, le gambit Alien presente pour ce qu'il est, et « Niveau en problemes » a la place d'Elo."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# ---- le programme : d'abord le petit repertoire. Jamais l'Alien
r("[['italienne','contre-scandinave','londres','caro-kann','scandinave','ecossaise'],['italienne','caro-kann','contre-sicilienne','londres','contre-londres','ecossaise','francaise','alien'],","[['italienne','caro-kann','contre-gambit-dame','contre-scandinave','londres','scandinave','ecossaise'],['italienne','caro-kann','contre-sicilienne','londres','contre-londres','ecossaise','francaise'],")
r("o=[...ORD[L],...OPENINGS.map(o=>o.id)];","o=[...ORD[L],...OVP()];")
r("const L=[...ORD[P.lvl||0],...OPENINGS.map(o=>o.id)].flatMap(","const L=[...ORD[P.lvl||0],...OVP()].flatMap(")
r("function plan(){const L=","/* ce que l'appli peut proposer d'elle-meme : pas le gambit Alien, objectivement mauvais */\nconst OVP=()=>OPENINGS.filter(o=>o.id!='alien').map(o=>o.id);\nfunction plan(){const L=")
r("const k=toutes.slice().sort(","const k=toutes.filter(k=>!k.startsWith('alien-')||P.o[k]).sort(")
r("q=s.length?s:all;","q=s.length?s:all.filter(x=>!x.startsWith('alien-'));")
# ---- le gambit Alien : dit clairement. Stockfish 10 et 19 donnent environ deux pions de moins apres 6.Cxf7 Rxf7 7.Cf3 c5
AL="`<div class=\"alw\" role=\"note\"><b>Un pari, pas une bonne ouverture</b><p>Tu donnes un cavalier dès le sixième coup. Si les noirs répondent bien, Stockfish te donne environ deux pions de retard. À garder pour les parties rapides entre amis. Pour progresser, choisis plutôt l'italienne.</p></div>`"
r("""<div class="g"><div class="in"><h2 class="sec">${o.vars.length} variantes</h2>""","""<div class="g"><div class="in">${o.id=='alien'?"""+AL+""":''}<h2 class="sec">${o.vars.length} variantes</h2>""")
r("""if(ply==0)h=`<h2>${mode=='test'?'De mémoire':v.name}</h2><p>${mode=='test'?'Retrouve tous tes coups, sans flèche.':C?txS(v.idea,20):v.idea}</p>`;""","""if(ply==0)h=`<h2>${mode=='test'?'De mémoire':v.name}</h2><p>${mode=='test'?'Retrouve tous tes coups, sans flèche.':C?txS(v.idea,20):v.idea}</p>${o.id=='alien'?'<p class="foot">Attention : ce gambit est mauvais si les noirs connaissent la réponse. Tu auras environ deux pions de moins, selon Stockfish.</p>':''}`;""")
r("""<span class="st ${d==st.length?'done':''}">${d} sur ${st.length} par cœur</span></button>`}).join('');""","""<span class="st ${d==st.length?'done':''}">${o.id=='alien'&&!d?'Risqué : environ deux pions de moins':`${d} sur ${st.length} par cœur`}</span></button>`}).join('');""")
# ---- le petit repertoire, en avant quand on debute
r("repBloc=()=>`<section id=\"rep\" aria-label=\"Mon répertoire\">","""REPD={w:'italienne',e:'caro-kann',d:'contre-gambit-dame'},repDeb=()=>!Object.keys(P.rep||{}).length&&(P.lvl||0)<2,
repBloc=()=>`<section id="rep" aria-label="Mon répertoire">${repDeb()?`<div class="rpd"><b>Un petit répertoire pour commencer</b><ul><li>Avec les blancs : <strong>l'italienne</strong>.</li><li>Contre 1.e4 : <strong>la Caro-Kann</strong>, 1...c6.</li><li>Contre 1.d4 : <strong>1...d5</strong>, puis on tient le centre.</li></ul><button class="act" id="rpd">Prendre ces trois-là</button></div>`:''}""")
r("function repLie(){const z=$('#rep');if(!z)return;","function repLie(){const z=$('#rep');if(!z)return;if($('#rpd'))$('#rpd').onclick=()=>{P.rep={...REPD};save();journal('repertoire_choisi',{camp:'tous',id:'debut'});z.outerHTML=repBloc();repLie();$('#rep [data-rep=\"w\"]').focus({preventScroll:true})};")
r("""${repBloc()}<h2 class="sec">Toutes les ouvertures</h2>${ovBloc()}""","""${repBloc()}${(P.lvl||0)<1?`<details class="ovd"><summary>Toutes les ouvertures</summary><p class="foot">Tu n'en as pas besoin pour commencer. Elles restent là si tu es curieux.</p>${ovBloc()}</details>`:`<h2 class="sec">Toutes les ouvertures</h2>${ovBloc()}`}""")
# ---- « quel est le plan ? » : une fois par variante, en apprenant. Les deux autres reponses sont des coups deja joues
r(" function draw(){if(rv)return relu();if(!nc){",""" const moi=L.map((_,i)=>i).filter(i=>mine(i)),qp=mode=='learn'&&!nc&&moi.length>4&&P.o[key]!==2?moi.slice(3).sort((a,b)=>Math.abs(a-L.length*.6)-Math.abs(b-L.length*.6)).find(i=>txNb(L[i][1])>4&&/[a-zé]{4}/.test(L[i][1])):undefined;let qd=0,qc=null;
 const plQ=()=>{if(!qc){const D=moi.filter(i=>i<qp&&i>0&&txS(L[i][1],14)!=txS(L[qp][1],14)).slice(-3),A1=[qp,...(D.length>2?[D[0],D[D.length-1]]:D)];if(A1.length<3)return null;const k=(vi*7+qp)%3;qc=A1.slice(1);qc.splice(k,0,qp)}return qc};
 function plDraw(g,l){B.show(g,l,m=>{qd=1;played(m)});strip('w',L.slice(0,ply).map(x=>x[0]),ply);$('#panel').innerHTML=`<p class="s10t">Quel est le plan, maintenant ?</p><div class="pln" role="group" aria-label="Choisis une idée">${qc.map(i=>`<button data-i="${i}">${txS(L[i][1],14)}</button>`).join('')}</div>`;$('#panel').scrollTop=0;
  $('.pln').onclick=e=>{const b=e.target.closest('[data-i]');if(!b)return;const i=+b.dataset.i,ok=i==qp;qd=1;if(ok)snd('ok',.1);msg=`<p class="say" role="status">${ok?'<b>Oui.</b> '+L[qp][1]:`Ça, tu l'as déjà fait avec <b>${fr(L[i][0])}</b>. Maintenant : ${L[qp][1]}`}</p>`;journal('plan_question',{ok});draw()};
  ctl([['Reculer',()=>{T++;ply=Math.max(0,ply-2);msg='';draw()},'',ply<2],['Voir la flèche',()=>{qd=1;draw()}]])}
 function draw(){if(rv)return relu();if(mode=='learn'&&ply===qp&&!qd&&!msg&&plQ()){const[g,l]=G(ply);return plDraw(g,l)}if(!nc){""")
r("${msg?'Réessaie.':'À toi.'}","${msg&&!/role=\"status\"/.test(msg)?'Réessaie.':'À toi.'}")
# ---- Niveau en problemes
NOTE="Ton niveau en problèmes sert à choisir tes exercices. Ce n'est pas un classement Chess.com, Lichess ou FIDE."
r("<div><span>Elo</span><b id=\"nse\">","<div><span>Niveau</span><b id=\"nse\">")
r("`Ton Elo est monté de ${d} point${d>1?'s':''}.`","`Ton niveau en problèmes est monté de ${d} point${d>1?'s':''}.`")
r("<div><b>${EL()}</b>Elo</div>","<div><b>${EL()}</b>niveau en problèmes</div>")
r("`${+r.el||0} Elo, `","`${+r.el||0} en problèmes, `")
r("ton Elo et ton score","ton niveau en problèmes et ton score")
r("EL()+' Elo';","'Niveau en problèmes : '+EL();")
r("Ton Elo est masqué.","Ton niveau en problèmes est masqué.")
r("de ${a} à ${b} Elo depuis","de ${a} à ${b} depuis")
r("tourne autour de ${b} Elo.","tourne autour de ${b}.")
r("<h2 class=\"sec\">Masquer mon Elo</h2>","<p class=\"foot\">"+NOTE+"</p><h2 class=\"sec\">Masquer mon niveau en problèmes</h2>")
r('aria-label="Masquer mon Elo"','aria-label="Masquer mon niveau en problèmes"')
r("`, ${EL()} Elo en problèmes`}.`","`. Niveau en problèmes : ${EL()}`}.`")
r("()=>P.hid?'À ton niveau':EL().toLocaleString('fr-FR')+' Elo'","()=>P.hid?'À ton niveau':'Niveau en problèmes : '+EL()")
r("`À ton niveau, ${EL()} Elo`","`Ton niveau en problèmes : ${EL()}`")
r("la difficulté suit ton niveau.</p>","la difficulté suit ton niveau.${P.hid?'':' Ce niveau ne correspond pas à un classement Chess.com, Lichess ou FIDE.'}</p>")
r("Elo problèmes : <b>","Niveau en problèmes : <b>")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".alw{margin:4px 0 18px;padding:14px 16px;border-radius:calc(14px*var(--sq,1));background:var(--sh2);color:var(--shx);border:1px solid var(--soft)}.alw b{display:block;font-size:17px}.alw p{margin:6px 0 0;font-size:15px}
.rpd{margin:4px 0 22px;padding:16px;border-radius:calc(16px*var(--sq,1));background:var(--sh2);color:var(--shx)}.rpd>b{font-size:18px}.rpd ul{margin:10px 0 14px;padding:0;list-style:none}.rpd li{margin:6px 0;font-size:16px}.rpd .act{margin:0}
.ovd summary{min-height:48px;display:flex;align-items:center;font-size:20px;font-weight:700;cursor:pointer}.ovd summary::after{content:'›';margin-left:auto;font-size:24px;transition:transform .15s}.ovd[open] summary::after{transform:rotate(90deg)}
.pln{display:grid;gap:8px;margin-top:10px}#panel .pln button{min-height:48px;margin:0;padding:10px 14px;text-align:left;border:0;border-radius:calc(12px*var(--sq,1));background:var(--sh2);color:var(--shx);font-size:15px;line-height:1.35}
"""+h[i:]
open('studio/app.html','w').write(h)
