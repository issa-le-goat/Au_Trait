"""F2 : sauvegarde sure."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== import des vraies parties ==== */",open('studio/reprise.js').read()+"/* ==== import des vraies parties ==== */")
r("if(h=='confidentialite')return pageV();","if(h=='confidentialite')return pageV();if(a[0]=='reprise')return lienOuvert(h.slice(8));")
r("\n <h3 style=\"margin-top:18px\">Changer d'appareil avec un code</h3>","\n ${bkHtml()}<h3 style=\"margin-top:18px\">Changer d'appareil avec un code</h3>")
r("J'ai un code</button>","J'ai un code ou un lien</button>")
r("Colle ton code ici. Rien n\\'est perdu : les deux progressions sont fusionnées.","Colle ton code ou ton lien ici. Rien n\\'est perdu : l\\'appli garde le meilleur des deux.")
i=h.index("$('#ok').onclick=async()=>{try{merge(JSON.parse(");j=h.index("}catch(e){$('#cm')",i)
h=h[:i]+"$('#ok').onclick=async()=>{const T0=T;try{const R=await lireRep($('#tx').value);if(T==T0)pageRep(R)"+h[j:]
r(" $('#ada').onclick="," bkBind();$('#ada').onclick=")
i=h.index("function homeO(){");a="</div><div class=\"hr\">";j=h.index(a,i);h=h[:j]+"${bkCarte()}"+h[j:]
r("\n A.th=(P.last||{}).c||null;","\n bkCBind();A.th=(P.last||{}).c||null;")
i=h.index('</style>\n<svg width')
h=h[:i]+""".bkb{display:flex;flex-wrap:wrap;gap:10px}.bkb .act{margin-top:6px}.bkp{display:flex;align-items:center;gap:10px;min-height:44px;margin-top:6px}.bkp input{width:22px;height:22px;accent-color:var(--za)}.bkv,.rok i{display:inline-grid;place-items:center;width:22px;height:22px;margin-right:8px;border-radius:50%;background:var(--za);flex:none}#bkt,.rok{display:flex;align-items:center}.bkv::before,.rok i::before{content:"";width:9px;height:5px;margin-top:-2px;border:solid var(--zi);border-width:0 0 2.5px 2.5px;transform:rotate(-45deg)}.rok{font-size:19px;font-weight:700}
#bkc{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;align-items:center;margin-top:14px;padding:14px 16px 8px;border-radius:20px;background:var(--z1);color:#fff}#bkc b{display:block;font:700 18px/1.2 Gabarito,Figtree,sans-serif}#bkc small{display:block;margin-top:3px;font-size:14px;line-height:1.35;color:rgb(255 255 255/.86)}#bkc .go{min-height:44px;padding:0 16px;border-radius:13px;background:var(--za);color:var(--zi);font-weight:700}#bkc .nn{grid-column:1/-1;justify-self:end;min-height:44px;color:rgb(255 255 255/.86);font-size:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
