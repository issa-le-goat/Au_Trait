"""Accueil du debutant : quatre raccourcis s'il n'a jamais change les siens, et Kavi ne repete pas une phrase deja dite. P.kv : la derniere phrase dite."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("rcDef=()=>FORT()?['calcul','critique','repertoire','jouer','nonstop','jour']:P.lvl===0?['mats','repertoire','jouer','jour','serie10','nonstop']:","rcDef=()=>debutant()?['nonstop','jouer','course','jour']:FORT()?['calcul','critique','repertoire','jouer','nonstop','jour']:P.lvl===0?['mats','repertoire','jouer','jour','serie10','nonstop']:")
r("function homeO(){const c=last(),","""/* une phrase de Kavi sort une fois. Trois secondes de marge : l'accueil peut se redessiner juste apres */
const kvNeuf=k=>{if(P.kv===k&&!(Date.now()-(A.kvt||0)<3e3))return false;if(P.kv!==k){P.kv=k;A.kvt=Date.now();rawSave()}return true};
function homeO(){const c=last(),""")
r("""`<div id="kc"><div class="co big0">${kavi('ok','in')}<p class="bul"><b>Salut, moi""","""`<div id="kc">${kvNeuf((P.lvl===0?'d':'j')+(PG().n?1:0))?`<div class="co big0">${kavi('ok','in')}<p class="bul"><b>Salut, moi""")
r("""'On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup.'}</p></div>${P.lvl===0""","""'On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup.'}</p></div>`:''}${P.lvl===0""")
r("un('cch',","un('kv',x=>typeof x=='string'&&/^[a-z]\\\\d$/.test(x));un('cch',")
r("'qm','cch','clf','sb','clc','cri','rep','om','s10',","'qm','cch','kv','clf','sb','clc','cri','rep','om','s10',")
r("()=>P.hid?'À ton niveau':'Niveau en problèmes : '+EL()","()=>P.hid?'À ton niveau':'À ton niveau, '+EL()")
open('studio/app.html','w').write(h)
