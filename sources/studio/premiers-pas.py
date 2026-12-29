"""Lot « jamais joue » : les premiers pas repris de zero, plus longs, et un cours pour lire les coups."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("/* ==== premiers pas : comment bougent");j=h.index("/* « Je connais deja »",i);h=h[:i]+open('studio/premiers-pas.js').read()+h[j:]
# le petit test : bien repondu, tout ce qui vient avant le mat est connu
r("for(const p of PAS)if(!['mats','reg'].includes(p.k)&&!bad.includes(p.k))P.pp[p.k]=1;P.pp.saute=true;","for(const p of PAS)if(!p.s&&p.k!='mats'&&!bad.includes(p.k))P.pp[p.k]=1;P.pp.saute=true;")
r("/^(pion|tour|fou|dame|cavalier|roi|reg|","/^(plateau|valeur|echec|pat|cases|lire|signes|z|pion|tour|fou|dame|cavalier|roi|reg|")
# --- presentation : « je n'ai jamais joue », sans question sur les sites de jeu, et pas de partie avant de connaitre les pieces
r("${[['Je débute','Je connais les règles, ou presque'],['Je joue souvent','Sur mon téléphone ou avec des potes'],['Je joue en club','Je sais déjà ce que je fais'],['1800 et plus','Calcul, positions critiques et finales avancées']].map(([t,x],i)=>`<button data-n=\"${i}\">",
  "${[['Je n\\'ai jamais joué','On part de zéro, une chose à la fois',0,1],['Je débute','Je connais les règles, ou presque',0],['Je joue souvent','Sur mon téléphone ou avec des potes',1],['Je joue en club','Je sais déjà ce que je fais',2],['1800 et plus','Calcul, positions critiques et finales avancées',3]].map(([t,x,i,z])=>`<button data-n=\"${i}\"${z?' data-z=\"1\"':''}>")
r("if(b){P.lvl=+b.dataset.n;save();cxOk()?s2():sx()}","if(b){P.lvl=+b.dataset.n;zero=!!b.dataset.z;if(zero&&!ppF('plateau'))P.pp={...P.pp,z:1};save();zero||cxOk()?s2():sx()}")
r("let up=false;\n const bye=","let up=false,zero=false;\n const bye=")
r("put(2,'Vas-y, joue un coup',`<p id=\"obx\">Avance ce pion de deux cases, jusqu'au rond.</p>","put(2,zero?'Ton premier coup':'Vas-y, joue un coup',`<p id=\"obx\">${zero?'Touche le pion blanc, puis touche le rond.':'Avance ce pion de deux cases, jusqu\\'au rond.'}</p>")
r("Presque ! C\\'est le pion devant ton roi, et il va jusqu\\'au rond.'","Presque ! C\\'est le pion '+(zero?'du bas, juste sous le rond':'devant ton roi')+', et il va jusqu\\'au rond.'")
r("x.innerHTML=`Ton pion prend le centre et libère ton fou et ta dame. ${","x.innerHTML=`${zero?'Tu viens de jouer aux échecs. Maintenant, on reprend tout depuis le début, tranquillement.':'Ton pion prend le centre et libère ton fou et ta dame.'} ${zero?'':")
r("n.textContent=deb?'Jouer contre Pépin'","n.textContent=zero?'Ma première leçon':deb?'Jouer contre Pépin'")
r("n.onclick=()=>bye(deb?'premiere-jeu'","n.onclick=()=>bye(zero?'pas-'+(ppNx()||'plateau'):deb?'premiere-jeu'")
r("${deb?'Revoir les pièces':'Voir l\\'accueil'}</button>`);m.querySelector('.obs2').onclick=()=>bye(deb&&!ppFini()","${deb&&!zero?'Apprendre les règles d\\'abord':'Voir l\\'accueil'}</button>`);m.querySelector('.obs2').onclick=()=>bye(deb&&!zero&&!ppFini()")
# --- lecons, recherche, ouvertures
r("pas:['Les pièces',","pas:['Premiers pas',")
r("()=>ppFini()?'Terminé':'Six leçons'],","()=>ppTout()?'Terminé':PAS.length+' leçons, depuis zéro'],\n'pas-lire':['Lire un coup','<path d=\"M4 5h16M4 12h10M4 19h7M17 13v7M14 17l3 3 3-3\"/>',()=>'Dxe5, Cf3, O-O'],")
r("${rcT(['repertoire','pas'])}","${rcT(['repertoire','pas','pas-lire'])}")
r("${rcG(C[0],nf?'Revoir':'Pour toi',lcT(C[0]))}<h2 class=\"sec\">Ensuite","${P.lvl===0&&ppNx()?rcG('pas-'+ppNx(),'Premiers pas',PAS.find(p=>p.k==ppNx()).N):rcG(C[0],nf?'Revoir':'Pour toi',lcT(C[0]))}<h2 class=\"sec\">Ensuite")
r("['repertoire','Toutes les ouvertures','Accueil','wN'],['jour',","['repertoire','Toutes les ouvertures','Accueil','wN'],['pas','Premiers pas, apprendre les règles depuis zéro','Leçons','wN'],['pas-lire','Lire un coup, notation : Dxe5, Qxe5, Cf3','Leçons','wB'],...PAS.filter(p=>p.k!='lire').map(p=>['pas-'+p.k,p.N,'Premiers pas','wP']),['jour',")
r("if(turn&&mode=='learn')siAutre(ply-1);","if(turn&&mode=='learn')siAutre(ply-1);if(mode=='learn'&&P.lvl===0&&!ppF('lire')&&!ply)$('#panel').insertAdjacentHTML('beforeend','<button class=\"chg\" data-go=\"pas-lire\">Comment lire un coup comme Cf3 ?</button>');")
r("Revoir les pièces</button>`:''}</div>`:''}","${ppF('pion')?'Continuer les premiers pas':'Apprendre les règles'}</button>`:''}</div>`:''}")
r("${P.lvl===0&&!ppFini()?`<button class=\"chg kpi\"","${P.lvl===0&&!ppFini()&&!/^pas-/.test((last()||{}).go)?`<button class=\"chg kpi\"")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""/* premiers pas : un coup decoupe, des reponses, des valeurs */
.ppc{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 4px}.ppc span{flex:1 1 72px;min-width:0;padding:10px 8px;text-align:center;border-radius:calc(12px*var(--sq,1));background:rgb(var(--zxr)/.1);color:inherit}.ppc b{display:block;font:700 30px/1.1 Gabarito,Figtree,sans-serif;color:var(--zw)}.cl .ppc b{color:var(--zx)}.ppc small{display:block;margin-top:4px;font-size:14px;line-height:1.3}
.ppq{display:grid;gap:8px;margin:12px 0 4px}.ppq button{min-height:48px;padding:10px 14px;text-align:left;font:inherit;font-weight:600;border:2px solid transparent;border-radius:calc(12px*var(--sq,1));background:rgb(var(--zxr)/.1);color:inherit}.ppq button:disabled{opacity:1}.ppq .ok{border-color:var(--ok)}.ppq .non{text-decoration:line-through;opacity:.75!important}.ppq i{font-style:normal;font-weight:400}
.ppv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:12px 0 4px}.ppv span{display:grid;grid-template-columns:34px minmax(0,1fr);align-items:center;column-gap:8px;padding:8px;border-radius:calc(12px*var(--sq,1));background:rgb(var(--zxr)/.1);color:inherit}.ppv svg{grid-row:1/3;width:34px;height:34px}.ppv b{font-size:18px;line-height:1.2}.ppv small{font-size:13px;line-height:1.2}
#board.gros text{font-size:.29px;fill:var(--sqd)}#board.gros text:nth-of-type(odd){transform:translate(-.02px,.07px)}#board.gros text:nth-of-type(even){transform:translate(-.07px,-.01px)}#board.gros text:nth-of-type(4n+3),#board.gros text:nth-of-type(4n+2){fill:var(--sql)}
#play:has(#board.pas) #moves{min-height:0;display:block;border:0;overflow:visible}#play:has(#board.pas) .s10p{padding:8px 0 2px}
/* sur un petit ecran, l'echiquier laisse la place aux reponses */
@media(max-aspect-ratio:1/1){#play #board.pas{--s:min(100vw,max(45dvh,100dvh - 425px))}}
@media(max-aspect-ratio:1/1) and (max-height:780px){#play:has(#board.pas) #panel{padding-block:6px;gap:6px}.ppq,.ppc,.ppv{margin:4px 0 0;gap:6px}.ppq button{min-height:44px;padding:6px 12px}.ppc span{padding:6px}.ppc b{font-size:26px}.ppv span{padding:5px 8px}}
"""+h[i:]
open('studio/app.html','w').write(h)
