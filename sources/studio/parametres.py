"""Parametres : tout ce qui se regle quitte Profil pour une page a part, avec la Personnalisation dedans."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("function pageU(){const l=lvOf(P.xp)");j=h.index("\n\n/* ==== journal",i);u=h[i:j]
def c(a,b):
    """decoupe u entre deux reperes"""
    global u
    x=u.index(a);y=u.index(b,x);s=u[x:y];u=u[:x]+u[y:];return s
pq=c("\n <h3 style=\"margin-top:18px\">Pourquoi ces problèmes ?</h3>","\n ${txSet()}")
corps=c("\n ${txSet()}","</div></div>`);stat();")
lie=u[u.index("stat();rcPiedB();"):]
u=u[:u.index("stat();rcPiedB();")]+"}"
def d(a,b):
    global u
    assert u.count(a)==1,(a[:80],u.count(a));u=u.replace(a,b)
d("rcT(['progres','serie','reviser','sets','couleurs','icone'])","rcT(['progres','serie','reviser','importer','positions','parametres'])")
d("!['progres','serie','reviser','sets','couleurs'].includes(x[0])","['films','empreintes','potes'].includes(x[0])")
lie=lie.replace("save();pushRank();pageU()}","save();pushRank();pageParam();$('#cst').textContent=P.ps?'Pseudo enregistré.':'Pseudo effacé.'}")
p="function pageParam(){list('profil',top_('Paramètres','Tout ce qui se règle.','<button class=\"back\" data-go=\"profil\">‹ Profil</button>','aK')+`</div></header><div class=\"g\"><div class=\"in\">${paL([['personnalisation','Personnalisation',paTh()+', icône et pièces'],['semaine','Ma semaine',smOn()?smTxt():'Choisir mon rythme'],['rappels','Mes rappels',rapPhr()],['pourquoi','Choix des problèmes','Ce que je te propose, et pourquoi'],['confidentialite','Confidentialité','Ce que l\\'appli garde, et où']])}"+corps+"</div></div>`);"+lie
h=h[:i]+u+"\n"+open('studio/parametres.js').read()+p+h[j:]
r("if(h=='couleurs')return pageTh();","if(h=='couleurs')return pageTh();if(h=='parametres')return pageParam();if(h=='personnalisation')return pagePerso();")
# le retour mene la d'ou l'on vient
B="<button class=\"back\" data-go=\"profil\">‹ Profil</button>"
for t,v,n in (("top_('Sets',","personnalisation","Personnalisation"),("top_('Mon icône',","personnalisation","Personnalisation"),("top_('Mes couleurs',","personnalisation","Personnalisation"),("top_('Ma semaine',","parametres","Paramètres"),("top_('Mes rappels',","parametres","Paramètres"),("top_('Confidentialité',","parametres","Paramètres")):
    assert h.count(t)==1,t;x=h.index(t);y=h.index(B,x);assert y-x<500,(t,y-x)
    h=h[:y]+f'<button class="back" data-go="{v}">‹ {n}</button>'+h[y+len(B):]
R="<path d=\"M4 7h9M17 7h3M4 17h3M11 17h9\"/><circle cx=\"15\" cy=\"7\" r=\"2\"/><circle cx=\"9\" cy=\"17\" r=\"2\"/>"
r("icone:['Mon icône','<rect","parametres:['Paramètres','"+R+"',()=>'Couleurs, sons'],\nicone:['Mon icône','<rect")
r("const rcT=(L,n='')=>","const RCX={raccourcis:['Raccourcis','<rect x=\"3.500\" y=\"3.500\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"13.500\" y=\"3.500\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"3.500\" y=\"13.500\" width=\"7\" height=\"7\" rx=\"2\"/><path d=\"M17 14v6M14 17h6\"/>',()=>'Sur l\\'accueil']};\nconst rcT=(L,n='')=>")
i=h.index("const rcT=(L,n='')=>");j=h.index("\n",i);l=h[i:j];assert l.count("RAC[k]")==3 and l.count("rcI(k)")==1
l=l.replace("L.map(k=>`","L.map(k=>{const R=RAC[k]||RCX[k];return`").replace("RAC[k]","R").replace("const R=R||","const R=RAC[k]||").replace("rcI(k)","<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\">${R[1]}</svg>").replace("${<svg","<svg").replace("</svg>}","</svg>").replace("</small></span></button>`).join","</small></span></button>`}).join")
h=h[:i]+l+h[j:]
# menu, appui long, recherche
r("['sets','Mes sets',lv+'/'+SETS.length,'R'],['couleurs','Mes couleurs','','P'],['mon-bot',P.bot?'Mon bot':'Créer mon bot','','Q']]","['mon-bot',P.bot?'Mon bot':'Créer mon bot','','Q'],['personnalisation','Personnalisation','','P'],['parametres','Paramètres','','R']]")
r("[['couleurs','Mes couleurs'],['sets','Mes sets'],['importer','Mes vraies parties'],['potes','Entre potes']]","[['parametres','Paramètres'],['personnalisation','Personnalisation'],['importer','Mes vraies parties'],['potes','Entre potes']]")
r("['profil','Compte et sauvegarde','Profil','wK']","['parametres','Paramètres, sons, animations','Profil','wR'],['parametres','Compte et sauvegarde','Paramètres','wK'],['personnalisation','Personnalisation','Paramètres','wP'],['couleurs','Mes couleurs, mode clair','Personnalisation','wP'],['rappels','Mes rappels','Paramètres','wK'],['confidentialite','Confidentialité','Paramètres','wK']")
r("['icone','Mon icône d\\'appli','Profil','wN']","['icone','Mon icône d\\'appli','Personnalisation','wN']")
r("['sets','Sets d\\'échiquier','Profil','wR']","['sets','Sets d\\'échiquier','Personnalisation','wR']")
r("colle le lien dans Profil, «","colle le lien dans Profil, Paramètres, «")
r("Son icône est débloquée dans Profil.","Son icône est débloquée dans Personnalisation.")
i=h.index("top_('Pourquoi ces problèmes&nbsp;?'");b="<button class=\"back\" data-go=\"problemes\">‹ Problèmes</button>'";j=h.index(b,i);assert j-i<900
h=h[:j-1]+"A.pq?'<button class=\"back\" data-go=\"parametres\">‹ Paramètres</button>':'"+h[j:]
r("function pageParam(){","function pageParam(){A.pq=1;");r("function pageP(){","function pageP(){A.pq=0;")
open('studio/app.html','w').write(h)
