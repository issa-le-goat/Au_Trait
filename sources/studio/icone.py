"""Mon icone : une icone d'appli par piece, ouverte au meme niveau que sur l'accueil."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/icone.js').read()+"function coachCard(){")
r("if(h=='couleurs')return pageTh();","if(h=='couleurs')return pageTh();if(h=='icone')return pageIc();")
r("un('rac',x=>","un('ic',x=>typeof x=='string'&&Object.hasOwn(ICN,x));un('rac',x=>")
r("if(P.rac==null&&R.rac)P.rac=R.rac;","if(P.rac==null&&R.rac)P.rac=R.rac;if(P.ic==null&&R.ic)P.ic=R.ic;setTimeout(icMet);")
r("couleurs:['Mes couleurs','<path","icone:['Mon icône','<rect x=\"3.500\" y=\"3.500\" width=\"17\" height=\"17\" rx=\"5\"/><path d=\"M9 17h6M10 17c.4-3 1-4 1-5.500M14 17c-.4-3-1-4-1-5.500\"/><circle cx=\"12\" cy=\"9\" r=\"2.300\"/>',()=>{const k=icL();return k?cvMaj(CVD[k].n):'Au trait'}],\ncouleurs:['Mes couleurs','<path")
# dans Profil : a cote des sets et des couleurs ; Mes positions passe dans la liste
r("rcT(['progres','serie','reviser','sets','couleurs','positions'])","rcT(['progres','serie','reviser','sets','couleurs','icone'])")
r("!['progres','serie','reviser','sets','couleurs','positions'].includes(x[0])","!['progres','serie','reviser','sets','couleurs'].includes(x[0])")
r("['positions','Mes positions gardées','Profil','wB'],","['positions','Mes positions gardées','Profil','wB'],['icone','Mon icône d\\'appli','Profil','wN'],")
r("prend la place ${A0.f1?'de la ':'du '}${A0.n}.</p>","prend la place ${A0.f1?'de la ':'du '}${A0.n}.<br>Son icône est débloquée dans Profil.</p>")
r("BL();journal('ouverture'","icMet();BL();journal('ouverture'")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".icg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 10px;max-width:640px}
.icg button{display:grid;justify-items:center;gap:2px;padding:10px 6px 12px;border-radius:calc(20px*var(--sq,1));color:var(--zx);text-align:center;transition:background-color .2s}
.icg span{display:block;width:min(88px,100%);aspect-ratio:1;border-radius:calc(21px*var(--sq,1));overflow:hidden;margin-bottom:8px;box-shadow:0 0 0 1px rgb(var(--zxr)/.16)}
.icg svg{display:block;width:100%;height:100%}
.icg b{font-size:16px;line-height:1.2}.icg small{font-size:14px;color:var(--shs)}
.icg button:not(:disabled):hover{background:var(--sh)}
.icg [aria-pressed=true]{background:var(--sh)}.icg [aria-pressed=true] span{box-shadow:0 0 0 3px var(--zg),0 0 0 6px var(--za)}.icg [aria-pressed=true] small{color:var(--zx);font-weight:700}
.icg button:disabled{cursor:default}.icg button:disabled span{filter:grayscale(1);opacity:.38}
.icl{margin:10px 0;padding-left:22px;display:grid;gap:8px;max-width:60ch}
@media(min-width:760px){.icg{grid-template-columns:repeat(4,minmax(0,1fr))}}
"""+h[i:]
open('studio/app.html','w').write(h)
