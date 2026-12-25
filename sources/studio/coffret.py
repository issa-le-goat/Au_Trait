"""F4 : un coffret honnete. Remplace la roulette de son.js."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("const RCO=[");j=h.index("const cofS=",i);j=h.index("</svg>`};\n",j)+len("</svg>`};\n");h=h[:i]+h[j:] # l'ancien coffre : le nouveau est dans coffret.js
i=h.index("function unlock(a,b){");j=h.index("function speak(){",i);h=h[:i]+open('studio/coffret.js').read()+h[j:]
r("const rar=n=>n<16?'Commun':n<31?'Rare':n<44?'Épique':'Légendaire';","const rar=n=>'Niveaux '+(n<16?'1 à 15':n<31?'16 à 30':n<44?'31 à 43':'44 à 50');")
r("Encore ${b-P.xp} XP avant ton prochain coffret.","Encore ${b-P.xp} XP pour «\\u00a0${SETS[l][0]}\\u00a0».")
r("'Tu as tout débloqué !'","'Tu as tous les sets.'")
r("<button class=\"it${i<l?'':' lk'}\"","<button class=\"it${i<l?'':i==l?' nx':' lk'}\"")
r("<h3>${i<l?s[0]:'Surprise'}</h3>","<h3>${s[0]}</h3>")
r("${i<l&&P.set==i?'Équipé':rar(i+1)}</span>","${i<l?(P.set==i?'Équipé':rar(i+1)):i==l?`Le prochain, niveau ${i+1}`:`Niveau ${i+1}`}</span>")
i=h.index('</style>\n<svg width')
h=h[:i]+"""#list .it.nx{outline:2px dashed var(--za);outline-offset:-2px;cursor:default}#list .it.nx .st{font-weight:700}#list .it.nx:hover{transform:none}
.cof{overflow:auto;overflow-x:hidden;--rc:var(--zl)}.cof .cfo{position:relative}.cof .cfo:active{transform:none}.cfe{position:absolute;left:50%;top:46%;border-radius:2px;pointer-events:none}.cof .two button{min-height:52px}.cof .cfw:not(.cfm){background:var(--zk)}.cfw.cfm{width:min(440px,100%);max-height:52vh;overflow:auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:12px;padding:6px;background:none;border-radius:20px}.cfm button{padding:8px 8px 10px;border-radius:18px;background:var(--z1);color:#fff;font-weight:700;border:3px solid transparent}.cfm button[aria-pressed=true]{border-color:var(--za);background:var(--z5)}.cfm button[aria-pressed=true] span::before{content:"✓ "}.cfm .pv{display:block;margin-bottom:8px}
"""+h[i:]
open('studio/app.html','w').write(h)
