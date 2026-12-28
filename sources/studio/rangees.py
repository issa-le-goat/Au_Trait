"""Lecons : trois conseils en haut, le reste range par theme et ferme derriere « Voir tout ». Pour un debutant, les finales avancees attendent dans « Plus tard »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("function pageM(){");j=h.index("\n\n/* bande de coups */",i)
h=h[:i]+"""/* l'ordre des conseils, par niveau. l- : lecon, m- : mat de base. Seules celles qui ne sont pas faites sont proposees */
const LCO=[['m-Q','l-20','m-RR','l-7','l-15','l-6','l-14','l-0','l-16','l-11','l-10','l-9','l-5','l-1','l-4','l-17'],['l-20','l-14','l-15','l-0','m-R','l-17','l-16','l-6','l-5','l-4','l-10','l-11','l-21','l-22','l-12','l-13','l-18'],['l-17','l-18','l-13','l-12','l-21','l-22','l-23','l-8','l-3','l-2','l-1','l-24'],['l-24','l-25','l-26','l-23','l-13','l-12','l-22','l-21','l-18','l-8']],
lcF=k=>k[0]=='m'?!!P.m[k.slice(2)]:!!(P.ls||{})[k.slice(2)],lcT=k=>k[0]=='m'?'Mater avec : '+(n=>n[0].toLowerCase()+n.slice(1))(MATES.find(m=>m.id==k.slice(2)).name):LESS[+k.slice(2)].t,
lcConseil=()=>{const L=[...new Set([...LCO[debutant()?0:P.lvl||0],...LESS.map((_,i)=>'l-'+i),...MATES.map(m=>'m-'+m.id)])],N=L.filter(k=>!lcF(k));return[...N,...L.filter(lcF)].slice(0,3)},
lcItem=k=>{if(k[0]=='m'){const m=MATES.find(m=>m.id==k.slice(2));return item(k,mini(m.fin),m.name,m.idea,P.m[m.id]?`Réussi, écart le plus faible : ${P.m[m.id]-1} coup${P.m[m.id]>2?'s':''}`:`Mat en ${m.max} coups au plus`,P.m[m.id])}
 const i=+k.slice(2),l=LESS[i],s=l.s.find(s=>s.f)||l.s[0];return item(k,mini(s.f||fenOf(s.m.split(' ').map(m=>[m]),999),!!s.m),l.t,l.d,l.jeu&&(P.fle||{})[i-FIN0]?'Position réussie':(P.ls||{})[i]?'Terminée':'À faire',l.jeu?(P.fle||{})[i-FIN0]:(P.ls||{})[i])};
/* [titre, lecons, note]. Chaque lecon est dans un groupe et un seul */
const lcGroupes=()=>{const L=fi=>LESS.map((l,i)=>[l.fi||0,'l-'+i]).filter(x=>x[0]==fi).map(x=>x[1]),fin='Chaque leçon finit par une position à jouer contre le moteur.',M=['Mats de base',MATES.map(m=>'m-'+m.id),'Le roi noir se défend parfaitement. Les cases surlignées montrent sa cage.'];
 return debutant()?[M,['Stratégie',L(0)],['Finales de pions',L(1),fin],['Plus tard',[...L(2),...L(3)],'Des finales plus difficiles. Elles t\\'attendent, tu peux les ouvrir quand tu veux.','av']]:[['Stratégie',L(0)],['Finales de pions',L(1),fin],['Finales de tours',L(2),fin],['Finales avancées',L(3),fin,'av'],M]};
function pageM(){const C=lcConseil(),G=lcGroupes(),n=G.reduce((a,g)=>a+g[1].length,0),nf=lcF(C[0]);
 list('mats',top_('Leçons','Trois leçons pour toi, et tout le reste en dessous.','','aB')+`</div></header><div class="g"><div class="in">${rcG(C[0],nf?'Revoir':'Pour toi',lcT(C[0]))}<h2 class="sec">Ensuite</h2><div class="grid lcd">${C.slice(1).map(lcItem).join('')}</div>${rcT(['repertoire','pas'])}<button class="act sec2 lcv" id="lcv" aria-expanded="${!!A.lct}" aria-controls="lct">${A.lct?'Refermer':`Voir tout (${n})`}</button><div id="lct"${A.lct?'':' hidden'}>${G.map(([t,L,x,av])=>`<details class="ovd"${av?' id="fav3"':''}${(A.lco||[]).includes(t)?' open':''} data-t="${t}"><summary>${t}<small>${L.filter(lcF).length} sur ${L.length}</small></summary>${x?`<p class="foot">${x}</p>`:''}<div class="grid">${L.map(lcItem).join('')}</div></details>`).join('')}${vdeb()}</div></div></div>`);
 $('#lcv').onclick=()=>{A.lct=!A.lct;$('#lct').hidden=!A.lct;$('#lcv').setAttribute('aria-expanded',!!A.lct);$('#lcv').textContent=A.lct?'Refermer':`Voir tout (${n})`};
 document.querySelectorAll('#lct details').forEach(d=>d.addEventListener('toggle',()=>{A.lco=[...document.querySelectorAll('#lct details[open]')].map(x=>x.dataset.t)}))}"""+h[j:]
r("if(h=='finales-avancees'){pageM();$('#fav3').scrollIntoView();return}","if(h=='finales-avancees'){A.lct=1;pageM();$('#fav3').open=true;$('#fav3').scrollIntoView();return}")
# la recherche connait aussi les derniers ajouts
r("['nonstop','Non-stop','Problèmes à la chaîne','wQ'],","['nonstop','Non-stop','Problèmes à la chaîne','wQ'],['enprise','En prise ? pièces en danger','Problèmes','wQ'],['menaces','Menaces adverses','Problèmes','wQ'],['serie10','Série de 10','Problèmes','wQ'],['calcul','Calcul','Pour les avancés','wQ'],['critique','Position critique','Pour les avancés','wQ'],['finales-avancees','Finales avancées','Leçons','wB'],")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".ovd summary small{margin-left:10px;font-size:14px;font-weight:500;color:var(--soft)}#list .lcv{width:100%;margin-top:22px}
"""+h[i:]
open('studio/app.html','w').write(h)
