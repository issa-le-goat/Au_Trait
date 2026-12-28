"""L'accueil : une action principale (reprendre, sinon le plan du jour), puis les raccourcis. Un seul acces a « Ma journee »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function homeO(){","""/* une ligne : le plan, quand autre chose est a reprendre */
const pjLigne=()=>{const S=seOk()?P.sea:null;return S&&S.f?pjCarte():`<div class="mn pjl"><button id="sea" data-go="seance"><span><b>Ton plan du jour</b><small>${S&&S.r.length?`Étape ${Math.min(S.l.length,S.i+1+(S.r[S.i]!==undefined?1:0))} sur ${S.l.length}`:'Environ 10 minutes'}</small></span><i aria-hidden="true">›</i></button></div>`};
function homeO(){""")
r("${X?grosB(X):dp?dpBtn(dp):rcG(","${plan1?pjCarte(1):X?grosB(X):dp?dpBtn(dp):rcG(")
r("c.go==X.go?null:c:dp||R?{...(R||c),r:R}:null;","c.go==X.go?null:c:dp||R?{...(R||c),r:R}:null,plan1=!nv&&P.lvl!=null&&!(seOk()&&P.sea.f)&&!(X?X.s=='Reprendre':R&&R.go!='seance'),Z=!plan1?null:X?X:dp?{go:'derniere',s:'Ta dernière partie',t:'Rejouer ses erreurs'}:{go:c.go,s:c.s,t:c.t};")
r("${nv||P.lvl==null?'':pjCarte()}\n","${nv||P.lvl==null||plan1?'':pjLigne()}\n")
i=h.index("<div class=\"mn\">${Y?`<button data-go=\"${Y.go}\"");j=h.index("</div></div><section class=\"ovh\"",i)
h=h[:i]+"""${(L=>L?`<div class="mn">${L}</div>`:'')((Z?`<button ${Z.rv?'id="rvb"':`data-go="${Z.go}"`}><span><b>${Z.s}</b><small>${esc(Z.t)}</small></span><i aria-hidden="true">›</i></button>`:Y&&!plan1&&Y.go!='seance'?`<button data-go="${Y.go}"${Y.r?' data-rep="1"':''}><span><b>${Y.r?'Reprendre':'Continuer'}</b><small>${Y.t}</small></span><i aria-hidden="true">›</i></button>`:'')+(rcL().includes('jour')?'':'<button data-go="jour"><span><b>Ma journée</b><small>La position du jour et tes chiffres</small></span><i aria-hidden="true">›</i></button>'))}</div><section class="ovh\""""+h[j+len("</div></div><section class=\"ovh\""):]
r("pjCarte=()=>{","pjCarte=pri=>{")
r("<button class=\"act sec2\" id=\"sea\" data-go=\"seance\">${cours?","<button class=\"act${pri?'':' sec2'}\" id=\"sea\" data-go=\"seance\">${cours?")
r("jour:['Position du jour',","jour:['Ma journée',")
r("()=>P.jbf==jJour()?'Faite':'À toi de jouer'],","()=>P.jbf==jJour()?'Position du jour : faite':'Position du jour'],")
r("if(s&&!H.querySelector('.pj')&&","if(s&&!H.querySelector('.pj,.pjl')&&")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#list .pjl{margin-top:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
