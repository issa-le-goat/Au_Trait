"""Ergonomie : un mode de probleme en avant, « Mes parties » a un seul endroit, entetes courts, Indice sous l'echiquier, vraie mise en page sur ordinateur."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# --- Problemes : Non-stop d'abord, les autres modes ensemble, chacun avec sa phrase
r(":'Non-stop')}${rcT(['serie10','course','potes','positions'])}<h2 class=\"sec\">Difficulté</h2>",":'Non-stop')}<p class=\"foot\">Les problèmes s'enchaînent, et la difficulté suit ton niveau.</p><h2 class=\"sec\">Difficulté</h2>")
r("""<h2 class="sec g nsh">Par thème</h2><div class="dam fix">""","""<div class="g"><h2 class="sec">Autres façons de jouer</h2>${paL([['serie10','Série de 10',s10Rep()?'À reprendre là où tu en étais':'Dix problèmes, puis c\\'est fini'],['course','Course','De plus en plus dur. Trois erreurs, et stop'],['potes','Défi du jour',(P.df||{})[dkey()]?'Déjà fait. Le prochain arrive demain':'Cinq problèmes, les mêmes pour tout le monde'],['positions','Mes positions',favN()?rcV(favN(),'gardée')+', à rejouer quand tu veux':'Celles que tu gardes pour plus tard']])}</div><h2 class="sec g nsh">Par thème</h2><div class="dam fix">""")
# --- Mes parties : dans Jouer. L'accueil le montre seulement si le joueur l'a choisi, ou s'il a des erreurs a rejouer
r("['mats','repertoire','jouer','jour','serie10','nonstop']:['repertoire','jouer','nonstop','importer','jour','serie10'],\nrcL","['mats','repertoire','jouer','jour','serie10','nonstop']:['repertoire','jouer','nonstop','mats','jour','serie10'],\nrcL")
r("rcT(['progres','serie','reviser','importer','positions','parametres'])","rcT(['progres','serie','reviser','positions','sets','parametres'])")
r("rcT(['express','importer','defier','mon-bot'])","rcT(['importer','express','defier','mon-bot'])")
r("[['parametres','Paramètres'],['personnalisation','Personnalisation'],['importer','Mes vraies parties'],['potes','Entre potes']]","[['parametres','Paramètres'],['personnalisation','Personnalisation'],['potes','Entre potes']]")
r("['mon-bot',P.bot?'Modifier mon bot':'Créer mon bot']],()","['importer','Mes vraies parties'],['mon-bot',P.bot?'Modifier mon bot':'Créer mon bot']],()")
r("['importer','Mes parties Chess.com et Lichess','Profil','wK']","['importer','Mes parties Chess.com et Lichess','Jouer','wK']")
i=h.index("top_('Mes parties',vrai?");b="<button class=\"back\" data-go=\"profil\">‹ Profil</button>";j=h.index(b,i);assert j-i<600
h=h[:j]+"<button class=\"back\" data-go=\"jouer\">‹ Jouer</button>"+h[j+len(b):]
k=h.rindex("list('profil',",0,i);assert i-k<30;h=h[:k]+"list('jouer',"+h[k+len("list('profil',"):]
# --- ecran de probleme : les boutons juste sous l'echiquier
r("$('#play').classList.toggle('pt',","$('#play').classList.toggle('pz',/^#(p-|e-|serie10|nonstop|course-|derniere|defi|position|vendredi|reviser|jour)/.test(location.hash));$('#play').classList.toggle('pt',")
# --- ordinateur : onglets sur le cote, sans glisser ni se reduire
r("L.onpointerdown=e=>{if(A.sm)return;","L.onpointerdown=e=>{if(A.sm||innerWidth>=1024)return;")
r("if(!$('#sheet')&&!$('#hold')&&Date.now()","if(innerWidth<1024&&!$('#sheet')&&!$('#hold')&&Date.now()")
r("m.style.bottom=innerHeight-r.top+14+'px';m.style.transformOrigin=`${r.left+r.width/2-x}px 100%`;","m.style.bottom=innerHeight-r.top+14+'px';m.style.transformOrigin=`${r.left+r.width/2-x}px 100%`;if(innerWidth>=1024){m.style.left=r.right+10+'px';m.style.top=r.top+'px';m.style.bottom='auto';m.style.transformOrigin='0 20px'}")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""/* entete court partout sauf sur l'accueil : le titre a cote des boutons du haut */
#list .top:not(.home){--q:56px;padding-top:0}
#list .top:not(.home) .in{min-height:0;display:block;padding-top:calc(var(--sat,env(safe-area-inset-top,0px)) + 6px);padding-bottom:12px}
#list .top:not(.home) h1{display:flex;align-items:center;min-height:44px;margin:0 0 0 88px;max-width:none;padding-right:84px;font-size:25px;line-height:1.05}
#list .top:not(.home):has(.back) h1{margin-left:42px}
#list .top:not(.home) p{margin:2px 0 0;font-size:15px;line-height:1.35;max-width:calc(100% - 92px)}
#list .top:not(.home) .xpb{margin-top:8px;width:calc(100% - 100px)}
#list .top:not(.home) .pct{height:min(106px,calc(100% - 8px))!important;right:10px!important;bottom:-2px!important}
#list .top:not(.home) .pcn{right:2px!important}
#list .top+.g>.in{padding-top:14px}
@media(max-height:620px){#list .top:not(.home) .pct{display:none}#list .top:not(.home) h1{padding-right:0}#list .top:not(.home) p{max-width:none;margin:0;font-size:14px;line-height:1.3}#list .top:not(.home) .in{padding-top:calc(var(--sat,env(safe-area-inset-top,0px)) + 4px);padding-bottom:7px}#list .top:not(.home) .xpb{margin-top:5px}}
@media(max-height:480px) and (min-width:600px){#list .top:not(.home) .in{display:flex;flex-wrap:wrap;align-items:center;column-gap:16px;padding-bottom:6px}#list .top:not(.home) h1{flex:none}#list .top:not(.home) p{flex:1;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#list .top:not(.home) .xpb{display:none}}
/* probleme : Indice et compagnie collent au plateau, le texte prend la place dessous */
.pz #ctl{order:-1;border-top:0;padding-block:12px 4px}
.pz #moves:empty{display:none}
.pz #panel{padding-top:10px}
.pz .s10t,.pz #panel h2{font-size:clamp(20px,5.4vw,24px)}
@media(max-height:620px) and (max-aspect-ratio:1/1){.pz #ctl{padding-block:8px 2px}.pz #ctl button{min-height:46px}}
@media(max-aspect-ratio:1/1) and (min-height:760px){.pz .main{padding-top:14px}}
/* ordinateur */
@media(min-width:1024px){
body:has(#tabs:not([hidden])) #list{margin-left:232px}
body:has(#tabs:not([hidden])) #hb{left:232px}
#list{padding-bottom:48px}
#tabs,body #tabs.sm{left:0;top:0;bottom:0;transform:none;width:232px;padding:22px 14px;display:block;background:var(--z1);pointer-events:auto;box-shadow:inset -1px 0 0 rgb(var(--zxr)/.08)}
.dw #tabs{transform:translateX(-240px)}
#tabs::before{content:"Au trait";display:block;padding:0 12px 20px;font:800 27px/1 Gabarito,Figtree,sans-serif;letter-spacing:-.02em;color:var(--zx)}
body #tabs>.pil,body #tabs.sm>.pil{width:100%;flex-direction:column;gap:4px;padding:0;background:none!important;box-shadow:none!important;border-radius:0}
#tabs .nth{display:none}
body #tabs .pil button,body #tabs.sm .pil button:not([aria-current]),body #tabs.sm .pil [aria-current]{display:flex;align-items:center;justify-content:flex-start;gap:12px;width:100%;max-width:none;min-height:52px;padding:0 12px;opacity:1;flex:none;font-size:16px;border-radius:calc(14px*var(--sq,1))}
body #tabs .pil [aria-current]{background:var(--za)}
#tabs .pil button:not([aria-current]):hover{background:var(--z5)}
#list :is(.act,.sec2):not(.rcg){max-width:360px}
#list .rcg{max-width:520px}
#list .mn,#list .rv,#list #une>*{max-width:760px}
#list .top:not(.home) h1{font-size:30px}
#list .top:not(.home) .pct{right:4%!important}
}
"""+h[i:]
open('studio/app.html','w').write(h)
