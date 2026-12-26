"""Toutes les pages sur le modele de l'accueil : entete a hauteur fixe, piece pleine posee au bord, une action, des tuiles. Ressort refait. Coins en squircle."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
J=open('studio/partout.js').read();k=J.index('/* ---- effet ressort');
i=h.index('/* ---- rebond elastique en bout de page */');j=h.index('wear(P.set);',i);h=h[:i]+J[k:]+h[j:]
r('/* une seule carte en plus, la plus utile */',J[:k]+'/* une seule carte en plus, la plus utile */')
r('<div class="fl"></div>${plq(a[1])}${x||\'\'}<h1>','<div class="fl"></div>${pcTop(CVD[a[1]]?a[1]:\'N\')}${x||\'\'}<h1>')
r("$('#list').innerHTML=html;scrollTo(0,0);","window.rbZero&&rbZero();A.sautS=Date.now();$('#list').innerHTML=html;tpRange();scrollTo(0,0);")
# accueil : ses tuiles passent par la meme fonction
r("""<div class="rct" role="group" aria-label="Mes raccourcis">${rcL().map(k=>`<button data-go="${k}">${rcI(k)}<span><b>${RAC[k][0]}</b><small>${RAC[k][2]()}</small></span></button>`).join('')}</div>""","${rcT(rcL(),'Mes raccourcis')}")
r("""<button class="act rcg" data-go="${R?R.go:c.go}"${R?' data-rep="1"':''}><small>${R?'Reprendre':c.s}</small><b>${R?R.t:c.t}</b></button>""","""${rcG(R?R.go:c.go,R?'Reprendre':c.s,R?R.t:c.t,R?' data-rep="1"':'')}""")
r('class="art".*?<\\/svg>/s,cvHome)','class="art[^"]*".*?<\\/svg>/s,cvHome)')
# problemes
i=h.index('`<button class="act nsg" data-go="nonstop">');j=h.index('<div class="chips" id="dif"',i)
h=h[:i]+"""`${rcG('nonstop',P.hid?'À ton niveau':`À ton niveau, ${EL()} Elo`,P.ns&&P.ns.d==jJour()&&!P.ns.z&&P.ns.t>1?'Reprendre Non-stop':'Non-stop')}${rcT(['serie10','course','potes','positions'])}<h2 class="sec">Difficulté</h2>"""+h[j:]
r("${failed?'<p class=\"trap g\">Les nouveaux problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.</p>':''}<div class=\"dam fix\">","${failed?'<p class=\"trap g\">Les nouveaux problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.</p>':''}<h2 class=\"sec g nsh\">Par thème</h2><div class=\"dam fix\">")
r("""sur ${PUZZLES.length}. Choisis un type plus bas, ou enchaîne-les sans fin, à ton niveau.`""","""sur ${PUZZLES.length}.`""")
# jouer
r("""${f?'':cxCarte()}${f?'':`<button class="xca" data-go="${xOk()?'express-duel':'express'}">""","""${f?'':rcT(['express','importer','defier','mon-bot'])}${1?'':`<button class="xca" data-go="${xOk()?'express-duel':'express'}">""")
r("""<button class="act" id="mkb">${P.bot?'Modifier mon bot':'Créer mon bot'}</button>""","""<button class="act sec2" id="mkb">${P.bot?'Modifier mon bot':'Créer mon bot'}</button>""")
# lecons
r("""<div class="g"><div class="in"><h2 class="sec">Ouvertures</h2><div class="mn"><button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button></div>""","""<div class="g"><div class="in">${(n=>rcG('l-'+(n<0?0:n),n<0?'Revoir':n?'La suite':'Pour commencer',LESS[n<0?0:n].t))(LESS.findIndex((_,j)=>!(P.ls||{})[j]))}${rcT(['repertoire','pas'])}""")
i=h.index("${(x=>P.lvl===0||P.pp?`<h2 class=\"sec\">Premiers pas</h2>");j=h.index('<h2 class="sec">Stratégie</h2>',i);h=h[:i]+h[j:]
r("""${P.lvl===0||P.pp?'':'<p class="foot"><button class="chg" data-go="pas">Revoir comment bougent les pièces</button></p>'}""","")
# profil
r("""${suProfil()}<div class="mn">${[['importer',""","""${rcT(['progres','serie','reviser','sets','couleurs','positions'])}${suProfil()}<div class="mn">${[['importer',""")
r("""return`<button data-go="${h}"><span><b>${t}</b>""","""return`<button data-go="${h}"><span><b>${t}</b>""",0)
r("""].map(([h,t,p])=>`<button data-go="${h}"><span><b>${t}</b><small>${p}</small></span>""","""].filter(x=>!['progres','serie','reviser','sets','couleurs','positions'].includes(x[0])).map(([h,t,p])=>`<button data-go="${h}"><span><b>${t}</b><small>${p}</small></span>""")
# le menu : la carte de la seance sans trou quand il n'y a pas d'etapes
i=h.index('<button class="dj" data-a="seance">');j=h.index('</button>',i);m=h[i:j];a=m.index('<span>');h=h[:i]+m[:a]+"${seOk()&&P.sea.l?`"+m[a:].replace("${(S=>S?S.l.map((_,i)=>`<i class=\"${S.r[i]!=null?'on':''}\"></i>`).join(''):'')(seOk()?P.sea:null)}","${P.sea.l.map((_,i)=>`<i class=\"${P.sea.r[i]!=null?'on':''}\"></i>`).join('')}")+"`:''}"+h[j:]
# textes : ce qui sonnait comme une publicite ou une formule
for a,b in [
("Ton rythme, sans pression.","Les jours où tu veux jouer."),
("Rien à revoir pour l\\'instant. Beau travail.","Rien à revoir pour l\\'instant."),
("Ce que tu risques d\\'oublier, au bon moment.","Ce que tu risques d\\'oublier."),
("Une position, ta séance, et tu peux t\\'arrêter là.","Une position et ta séance du jour."),
("La moitié pour renforcer, un tiers pour le plaisir, le reste pour découvrir.","La moitié sur ce que tu rates, un tiers sur ce que tu aimes. Le reste, c\\'est du nouveau."),
("Vacances, contrôles, envie de souffler : cette semaine ne compte pas.","Cette semaine ne compte pas."),
("Personne n\\'a encore joué. À toi d\\'ouvrir le bal.","Personne n\\'a encore joué."),
("Ton cerveau range mieux après un repos.","Tu retiendras mieux après."),
("Une petite pause ? Tu reprendras avec les yeux frais.","Fais une pause si tu veux."),
("Une vraie partie chaque semaine. Rien ne disparaît.","Une vraie partie chaque semaine."),
("Le sujet change, jamais la difficulté.","Ça change les thèmes, pas la difficulté."),
("Nouvelle empreinte. Elle est à toi.","Nouvelle empreinte."),
("Chaque position vue te servira en partie.","C\\'est fait."),
("Ton roi est en place. Chapeau.","Ton roi est en place. Il n\\'y a rien au-dessus."),
("passe par un autre coup, encore plus parlant : cherche-le.","passe par un autre coup : cherche-le."),
("Chaque partie laisse le tracé de ses pièces. Il n\\'y en a pas deux pareils.","Le chemin de tes pièces, dessiné partie par partie."),
("Élégante et sans pitié.","Avec elle, une pièce oubliée est une pièce perdue."),
("Précis, froid, sans une seule imprécision gratuite.","Il ne te fera aucun cadeau."),
("Les moments forts de tes parties","Tes parties, coup par coup"),
("Tes parties transformées en affiches","Une affiche par partie"),
("Choisis une ambiance. Tout le site change tout de suite.","Touche un thème pour l\\'essayer."),
("Kavi t\\'explique chaque coup, les tiens et les siens.","Kavi t\\'explique chaque coup."),
]:r(a,b)
i=h.index("`${p.id&&p.r?LN[LV(p)]+', tu':'Tu'} j");j=h.index('`,',i);h=h[:i]+"`${p.id&&p.r?LN[LV(p)]:'À toi de jouer'}"+h[j:]
r("`Tu as les ${me=='w'?'blancs':'noirs'}. ${LNM[b.l]}`","LNM[b.l]")
r("'Amène le pion à dame, sans pat','c-pion'","'Amène-le à dame','c-pion'")
r("'Les blancs matent, le roi noir se défend au mieux','mats'","'Mat de base','mats'")
r("/pris une dame/.test(p.why)&&!/donné une dame/.test(p.why)","/Tu gagnes [^.]*une dame/.test(p.why)&&!/contre [^.]*une dame/.test(p.why)")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""/* la page garde sa hauteur pendant que la liste bouge (rebond, menu) : sinon le navigateur la fait remonter */
body:has(>#list:not([hidden])){height:auto;min-height:100%}
/* le menu : fond fixe a plat, une croix, les pieces posees au bord */
body:is(.dw,.hz){background:var(--zg)!important}body:is(.dw,.hz)::before{background:conic-gradient(rgb(var(--zxr)/.045) 25%,transparent 0 50%,rgb(var(--zxr)/.045) 0 75%,transparent 0) 0 0/112px 112px!important}
.dwt{display:grid;grid-template-columns:minmax(0,1fr) 48px;gap:6px;align-items:center}#dw .who b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#dw .who{grid-template-columns:54px minmax(0,1fr)}#dw .who .kv0{width:54px;height:54px}#dw .dwx{width:48px;min-height:48px;padding:0;justify-content:center}#dw .dwx:hover{padding:0}.dwx svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:2.400;stroke-linecap:round}
@media(max-height:799px){.crew{display:none!important}}
@media(hover:none){html body #dw button:hover:not(:active,:focus-visible),html body #dw button:hover:not(:active,:focus-visible) :is(b,small,em){color:var(--zx)}#dw button:not(.who):hover{padding-left:12px}#dw .dl2 button:hover{padding-left:10px}#dw .dwx:hover{padding:0}}.dmt span{white-space:nowrap}@media(max-width:359px){#dw .dl2 button{font-size:16px;gap:9px}#dw .ic{width:32px;height:32px}}
#dw>.crew{flex:0 1 170px;min-height:0;height:auto;padding:14px 10px 0;gap:2px}.crew::before{display:none}.crew .dwp{height:120px;width:auto;flex:none;margin-bottom:-3px}.crew .dwp:nth-child(2){height:146px;margin-inline:-6px;z-index:1}
/* l'entete : trois rangs de cases, la piece et le texte sur la meme ligne de sol */
.top{--q:clamp(97px,25vw,112px)}#list .top{overflow-x:clip;overflow-y:visible;padding-bottom:0!important}#list .top .in,#list .top.home .in,#list .top.long .in{min-height:calc(3*var(--q) - 60px);padding-bottom:20px}
#list .top::before{inset:-60vh 0 0;background:linear-gradient(var(--d1),var(--d1)) 100% calc(100% - 2*var(--q)),linear-gradient(var(--d3),var(--d3)) calc(100% - 2*var(--q)) calc(100% - 2*var(--q)),linear-gradient(var(--d2),var(--d2)) calc(100% - var(--q)) calc(100% - var(--q)),linear-gradient(var(--d3),var(--d3)) calc(100% - 3*var(--q)) calc(100% - var(--q)),linear-gradient(var(--d2),var(--d2)) 100% 100%,linear-gradient(var(--d3),var(--d3)) calc(100% - 2*var(--q)) 100%,linear-gradient(var(--d3),var(--d3)) calc(100% - var(--q)) calc(100% - 3*var(--q)),linear-gradient(var(--d3),var(--d3)) 100% calc(100% - 4*var(--q))!important;background-size:calc(var(--q) + .5px) calc(var(--q) + .5px)!important;background-repeat:no-repeat!important}
#list .top .pct{height:278px!important;width:auto;right:12px!important;bottom:-3px!important;z-index:-1;animation:none}#list .top .pcn{right:-22px!important}#list .cvb{bottom:-15px;height:290px}
#list .top h1{max-width:calc(100% - 172px);overflow-wrap:normal}#list .top:not(.home) p{max-width:calc(100% - 178px)}#list .top:not(.home) .xpb{width:calc(100% - 178px);max-width:260px}
#list .top+.g>.in,#list .in.hq{padding-top:16px}#list .top+.g>.in>h2.sec:first-child{padding-top:10px}
/* les actions : la premiere en grand, les autres en tuiles */
.acts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-bottom:14px}.acts>*{grid-column:1/-1;min-width:0}#list .acts>.act{margin:0;min-height:54px;width:100%;font-size:17px;border-radius:16px}#list .acts>.act:first-child:not(.rcg){min-height:60px;background:var(--za);color:var(--zi);font:800 20px/1.2 Gabarito,Figtree,sans-serif}#list .acts>.act.sec2:not(:first-child){grid-column:auto;background:var(--z1);color:var(--zx)}#list .acts>.act.sec2:nth-child(2):last-of-type,#list .acts>.act.sec2:nth-child(even):last-child{grid-column:1/-1}.cl #list .acts>.act.sec2:not(:first-child){background:#eef2f8}
.rcc [aria-pressed=true] em{background:#fff!important;color:#111217!important;border-color:#fff!important}.fd:has(#nw){display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px}#nw{grid-column:1/-1}.acts .rct{margin:0}.acts h2.sec{padding-top:12px}.acts .chips{padding-block:0}.acts p:empty{display:none}.dam{padding-top:12px!important}.nsh{padding-bottom:0}
#jt{margin:0 0 10px}#jt>#jtb{width:100%;min-height:60px;background:var(--za)!important;color:var(--zi)!important;font:800 20px/1.2 Gabarito,Figtree,sans-serif;border-radius:16px}#list:has(#res) #jt>#jtb{background:var(--z1)!important;color:var(--zx)!important}.cl #list:has(#res) #jt>#jtb{background:#eef2f8!important}
.xgo{bottom:calc(var(--sab,env(safe-area-inset-bottom,0px)) + 67px)!important;margin-inline:-20px;padding:12px 20px;background:var(--zg)}.xgo .act{max-width:none!important}#dw .dj b:only-child{display:block;line-height:1.3}
#list .in>.rct:first-child{margin-top:0}#list .cft0+.g h2+*:not(p){margin-top:12px}@media(max-width:699px){#list .in>.act,#list .cfd>.act{width:100%}}
#list .home h1{white-space:nowrap;max-width:none}@media(max-width:359px){#list .top .pct{height:226px!important}#list .cvb{height:236px!important;bottom:-12px!important}#list .top:not(.home) h1{max-width:calc(100% - 142px)}}@media(min-width:700px){.rct:has(>:nth-child(4):last-child){grid-template-columns:repeat(4,minmax(0,1fr))}.rct:has(>:nth-child(2):last-child){grid-template-columns:repeat(2,minmax(0,1fr))}}
#re,#rob{padding:0}@media(max-aspect-ratio:1/1){.sol .main #board{margin-top:9px}}@media(max-width:699px){#list .bkb .act,#cp,#im{width:100%}.fd:has(#cp){display:grid;gap:10px}}
@media(min-width:1000px){.xgo{bottom:0!important}}@media(min-width:760px){#list .top .pct{right:4%!important}#list .top h1{max-width:60%}#list .top:not(.home) p{max-width:min(52ch,60%)}}
"""+h[i:]
# le menu : une fermeture en cours n'eteint plus un menu rouvert, le focus ne se perd plus, la page garde sa place
r("function drawer(o){const D=$('#dw'),l=$('#list'),Y=scrollY,on=document.body.classList;if(o){closeAll();","let dwN=0,dwL=0;const dwFond=o=>{for(const x of['#tabs','#hb'])if($(x))$(x).inert=o;const b=$('#hb button');if(b&&b.getAttribute('aria-label')!='Retour')b.setAttribute('aria-expanded',o)};\nfunction drawer(o){const D=$('#dw'),l=$('#list'),Y=scrollY,on=document.body.classList,n=++dwN;if(o)closeAll();for(const a of l.getAnimations())if(!a.animationName)a.cancel();window.rbZero&&!on.contains('dw')&&rbZero();dwFond(!!o);if(o){dwL=innerWidth;")
r("f=()=>{l.style.clipPath='';l.style.transformOrigin='';D.hidden=true};m?m.onfinish=f:f();scY=Y}}","f=()=>{if(n!=dwN)return;l.style.clipPath='';l.style.transformOrigin='';D.hidden=true};m?m.onfinish=f:f();scY=Y;const b=$('#hb button');if(b)b.focus({preventScroll:true})}}\naddEventListener('resize',()=>{if(document.body.classList.contains('dw')&&innerWidth!=dwL)drawer(0)});")
r("if(document.body.classList.contains('dw')){document.body.classList.remove('dw');","if(document.body.classList.contains('dw')){dwN++;document.body.classList.remove('dw');document.documentElement.classList.remove('dwl');dwFond(false);")
r('D.innerHTML=`<button class="who" data-a="profil">','D.innerHTML=`<div class="dwt"><button class="who" data-a="profil">')
r("<small>Niveau ${lv}${P.hid?'':`, ${EL()} Elo`}</small>","<small>Niveau ${lv}</small>")
r('</span></span></button><div class="dmt">','</span></span></button><button class="dwx" aria-label="Fermer le menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><div class="dmt">')
r("${rel('aR')}${rel('aN')}${rel('aQ')}</div>`;D.hidden=false}","${['R','N','Q'].map(k=>pcTop(k).replace('art pct','dwp')).join('')}</div>`;D.hidden=false;D.scrollTop=0;D.querySelector('.dwx').onclick=()=>drawer(0)}")
# coins en squircle : la courbe native la ou elle existe, l'arrondi d'avant ailleurs. A rayon egal un squircle parait plus carre, d'ou --sq
j=h.rindex('</style>\n<svg width');css=h[:j]
def ray(m):
    return m.group(1)+re.sub(r'(?<![\w.(*-])(\d+(?:\.\d+)?)px',lambda x:f'calc({x.group(1)}px*var(--sq,1))' if float(x.group(1))>=8 else x.group(0),m.group(2))
css=re.sub(r'(border(?:-(?:top|bottom)-(?:left|right))?-radius:)([^;}"\']+)',ray,css)
h=css+"""@supports(corner-shape:squircle){:root{--sq:1.45}*,*::before,*::after{corner-shape:squircle}.xpb,.xpb *,.cqo,#board *,.nth,.bars u,.bars i{corner-shape:round}}
"""+h[j:]
open('studio/app.html','w').write(h)
