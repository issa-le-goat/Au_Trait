"""Retours d'issa, un bloc par point."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# 1. aucun texte ne cite une couleur qui change avec le theme
r("vers ${last.to}, est en jaune.","vers ${last.to}, est surligné.")
r("Les cases bleues montrent sa cage","Les cases surlignées montrent sa cage")
# 2. quand on se trompe, Kavi parle de ce qu'on est en train de faire
r("const pick=a=>a[Math.random()*a.length|0];","""const pick=a=>a[Math.random()*a.length|0];
/* conseils de calcul pour les problemes, le plan pour les ouvertures, neutre ailleurs */
const NOO=['Pas celui-là. Repense au plan.','Autre coup, autre plan.','Il a l\\'air bien, mais il ne suit pas l\\'idée.','Pas si vite, on a un plan à suivre.','Même les grands maîtres révisent celui-là.'],NON=['On respire, et on reprend.','C\\'est en se trompant qu\\'on retient.','Pas grave, on le refait.'];
const nope=()=>{const m=location.hash.match(/^#([a-z])-(\\d+)?/)||[],p=m[1]=='p'&&PUZZLES[m[2]];return m[1]=='o'?NOO:p&&p.c!='pion'?NOP:NON};""")
r("t.textContent=pick(w?YES:NOP)","t.textContent=pick(w?YES:nope())")
r("msg=alt?`<p><b>${fr(m.san)}</b> est jouable : c'est la variante « ${alt.name} ». Ici, on étudie un autre coup.</p>`:`<p><b>${fr(m.san)}</b> n'est pas le coup de cette variante.</p>`;if(tries>1&&mode=='test')hint=2;draw()}","if(tries>1&&mode=='test')hint=2;msg=`<p class=\"say\"><b>${fr(m.san)}</b> ${alt?`se joue aussi : c'est la variante « ${alt.name} ». Ici, on étudie un autre coup.`:\"n'est pas le coup de cette variante.\"}</p>${mode=='test'&&hint?'':`<p class=\"say\">Voici l'idée. ${L[ply][1]}</p>`}`;draw()}")
r("   h+=msg+`<p class=\"ask\">${mode=='learn'","   if(msg)h=msg;h+=`<p class=\"ask\">${mode=='learn'")
open('studio/app.html','w').write(h)
