"""Retrouver sa progression : un lien a envoyer, un lien a ouvrir. Le lien ne refuse plus les grosses progressions."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:110],h.count(a));h=h.replace(a,b)
def bloc(deb,fin,neuf):
    global h
    assert h.count(deb)==1,(deb,h.count(deb));i=h.index(deb);j=h.index(fin,i);h=h[:i]+neuf+h[j:]
r("RL_MAX=6000;","RL_MAX=60000;")
r("JSON.stringify({v:1,p:Q})","JSON.stringify({v:2,p:cpSerre(Q)})")
r("return propre(j&&j.p&&j.v?j.p:j)}","return propre(j&&j.p&&j.v?j.v===2?cpDesserre(j.p):j.p:j)}")
r("async function lienOuvert(c){const T0=T;","async function lienOuvert(c){const T0=T;A.cpl=c;")
r("try{const R=await lireRep(c);if(T==T0)pageRep(R)}","try{const R=await lireRep(c);if(T==T0)cpRecu(R)}")
bloc("if(T!=T0)return;history.replaceState(null,'',location.pathname+location.search);list('profil',top_('Reprendre','Ce lien n","\nconst bkTxt=","if(T==T0)cpRate()}}")
# deja une progression ici : un seul choix, puis la meme page de fin
bloc("function pageRep(R,T0=T){","\nasync function lienOuvert(","""function pageRep(R){list('profil',top_('Récupérer','Voici ce que contient ce lien.','','aK')+`</div></header><div class="g"><div class="in cfd">${cpNums(R)}<p>Tu as déjà joué ici. L'appli garde le meilleur des deux, et tu pourras annuler.</p><div class="fd"><button class="act" id="ry">Tout réunir</button><button class="act sec2" id="rn">Non merci</button></div></div></div>`);$('#rn').onclick=()=>{cpNu();go('profil');if(location.hash!='#profil')route()};$('#ry').onclick=()=>cpFait(R)}""")
r("if(k)P.bk=k;save();lvOf(P.xp);A.av=av;","if(k)P.bk=k;P.su=P.su||{};for(const id of suTous())try{const e=suEtat(id);if(P.su[id]===undefined&&e[0]>=e[1])P.su[id]=''}catch(x){}save();lvOf(P.xp);A.av=av;")
# la page : envoyer, recuperer, et le fichier plie en dessous
bloc("function pageSauv(){","function pageParam(){","""function pageSauv(){list('profil',top_('Changer d\\'appareil','Un lien, et tu retrouves tout ailleurs.','<button class="back" data-go="profil">‹ Profil</button>','aR')+`</div></header><div class="g"><div class="in"><h2 class="sec">Sur cet appareil</h2><p>Envoie-toi ton lien, par message ou par e-mail. Il contient ta progression : garde-le pour toi.</p>${P.ps?'<label class="bkp"><input type="checkbox" id="bp"> Mettre mon pseudo dans le lien</label>':''}<button class="act" id="bl">Envoyer mon lien</button><p class="foot" id="bkt" role="status">${bkTxt()}</p><div id="bz"></div><h2 class="sec">Sur le nouvel appareil</h2><p>Ouvre le lien : ta progression revient toute seule. Ou copie-le, et colle-le ici.</p>${cpRecZ()}<details class="cpd"><summary>Avec un fichier</summary><p class="foot">Le fichier garde aussi tes parties importées et tes affiches.</p><div class="fd"><button class="act sec2" id="bf" style="margin:0">Enregistrer un fichier</button><button class="act sec2" id="bo" style="margin:0">Ouvrir un fichier</button></div></details>${cpFich()}<p class="foot" id="cst" role="status"></p></div></div>`);stat();cpRecB();cpFichB(cpDit);$('#bl').onclick=()=>cpEnvoi(cpDit,$('#bz'));$('#bf').onclick=()=>bkFile(cpDit)}
""")
bloc("const bkHtml=","async function bkFile(","")
bloc("async function bkLien(","/* sur l'accueil : une fois","")
r("Copie plutôt un lien ou ton code.","Envoie plutôt ton lien.")
r("if(await bkFile(t=>s.textContent=t))","if(await cpEnvoi(t=>s.textContent=t))")
r("<button class=\"go\" id=\"bk1\">Enregistrer</button>","<button class=\"go\" id=\"bk1\">Envoyer mon lien</button>")
r("Mets-en une copie de côté, si tu veux.","Envoie-toi un lien pour la retrouver partout.")
r("['sauvegarde','Garder ma progression',bkTxt()]","['sauvegarde','Changer d\\'appareil',bkTxt()]")
r("['sauvegarde','Garder ma progression, sauvegarde, code','Paramètres','wK']","['sauvegarde','Changer d\\'appareil, récupérer ma progression, sauvegarde, code','Profil','wK']")
r("['films','empreintes','potes'].includes(x[0])","['sauvegarde','films','empreintes','potes'].includes(x[0])")
r("<div class=\"mn\">${[['importer','Mes vraies parties'","<div class=\"mn\">${[['sauvegarde','Changer d\\'appareil','Un lien, et tu retrouves tout'],['importer','Mes vraies parties'")
r("if(h=='sauvegarde')return pageSauv();","if(h=='sauvegarde')return pageSauv();if(h=='recuperer')return pageRecup();if(h=='retrouve')return cpVue();")
# la presentation : deja joue ailleurs
r("${z?' data-z=\"1\"':''}><b>${t}</b><small>${x}</small></button>`).join('')}</div>`);","${z?' data-z=\"1\"':''}><b>${t}</b><small>${x}</small></button>`).join('')}</div><button class=\"obs2\" id=\"obj\">J'ai déjà une progression</button>`);$('#obj').onclick=()=>{bye('recuperer');delete P.ob;save()};")
r("const bkTxt=",open('studio/compte.js').read()+"const bkTxt=")
r("Garde une copie avant, dan","Envoie-toi un lien avant, dan");r("dans Paramètres, « Garder ma progression »","dans Profil, « Changer d'appareil »")
i=h.rindex('</style>\n<svg width');h=h[:i]+".cpd{margin-top:30px}.cpd summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:600}.cpd summary::before{content:'›';margin-right:8px;transition:transform .15s}.cpd[open] summary::before{transform:rotate(90deg)}\n"+h[i:]
open('studio/app.html','w').write(h)
