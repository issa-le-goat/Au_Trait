"""La piece de l'accueil change tous les dix niveaux, et la nouvelle ecrase l'ancienne."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index('const cvS=x=>');j=h.index('function openCav(){',i);h=h[:i]+open('studio/rang.js').read()+h[j:]
# la page de la piece
r("d.setAttribute('aria-label','Ton cavalier');","d.setAttribute('aria-label',cvMaj(cvTon(cvD(now))));")
r("l==now?`Ton cavalier, niveau ${l}`:`Au niveau ${l}`","l==now?`${cvMaj(cvTon(cvD(l)))}, niveau ${l}`:`Au niveau ${l}, ${cvLe(cvD(l))}`")
i=h.index('const cvHome=()=>');j=h.index('\n',i)
h=h[:i]+"""const cvHome=()=>{const D=cvS(P.xp).D;return`<button class="cvb" aria-label="Voir les pièces des autres niveaux. En ce moment : ${D.n}">${cav(P.xp)}</button>`};"""+h[j:]
# l'introduction montre la piece de ton niveau ; a la toute premiere visite, le pion entier
r("need(SETS.length):P.xp;\n const mark","need(10)-.01:P.xp;\n const mark")
r("<path d=\"${B0}${M0}\"/>","<path d=\"${cvS(X0()).D.o}\"/>")
i=h.index(' const B0="M97.3');j=h.index('first=!P.ob&&!P.xp;',i);h=h[:i]+' const '+h[j:]
r('<div class="obk">${cav(need(SETS.length))}</div>','<div class="obk">${cav(need(10)-.01)}</div>')
r("Ton cavalier vient de gagner un trait. Plus tu joues, plus il se dessine, et tu débloques des échiquiers.","Plus tu joues, plus tu montes, et tu débloques des échiquiers. Tous les dix niveaux, une pièce plus forte prend la place de ton pion.")
r("Plus tu joues, plus ton cavalier se dessine, et tu débloques des échiquiers.","Plus tu joues, plus tu montes, et tu débloques des échiquiers. Tous les dix niveaux, une pièce plus forte prend la place de ton pion.")
# un palier passe : l'activite se finit, puis on passe par l'accueil
r("const b=lvOf(P.xp);save();if(q)return","const b=lvOf(P.xp);if(cvI(b)>cvI(a))A.cqd=1;save();if(q)return")
# le coffre attend que la nouvelle piece ait fini son entree
r("A.ul=0;setTimeout(()=>{if(A.ch||enSea()","A.ul=0;setTimeout(function att(){if($('#cqs')||cqIci()&&P.cq<cvI(lvOf(P.xp)))return setTimeout(att,500);if(A.ch||enSea()")
r("function route(){","function route(){if(A.cqd){const d=location.hash.slice(1);A.cqd=0;A.cqm=A.mix;A.cqh=/^(o-|p-|e-|l-|m-|declic|pas|partie|serie10|course|premiere|moment)/.test(d)?d:null;if(d&&d!='ouvertures')history.replaceState(null,'','#ouvertures')}")
r("bkCBind();cxBind();","cqGuette();bkCBind();cxBind();")
r(".unl,.cof,#emp,#ob,#moi,#fvd,.srp,#sua')",".unl,.cof,#emp,#ob,#moi,#fvd,.srp,#sua,#cqs')")
r("un('ser',serVal);","un('ser',serVal);un('cq',x=>int(x,0,5));")
r("gouFusion(R);","gouFusion(R);if(P.cq==null&&R.cq!=null)P.cq=R.cq;")
# plus de traits de construction : ni sur l'accueil, ni dans l'introduction, ni en haut des autres pages
import re
h,k=re.subn(r'<g class="pq">.*?</g>','',h);assert k==2,k
r("W=v.lastElementChild,C=v.children[1],F=v.children.length>3?v.children[2]:null,","W=v.lastElementChild,F=v.children[1],")
r("  const gh=C.querySelector('.gh'),g2=gh.cloneNode();gh.replaceWith(grp('lgg','lgh',gh.cloneNode()),grp('lat','lgl',g2));C.querySelectorAll('.cg>*').forEach(e=>e.classList.add('lac'));C.querySelector('.ct').classList.add('lat');\n","")
r("  if(F){const z=","  {const z=")
r("a('.lgg',[{opacity:0},{opacity:1}],{duration:300,delay:340});","")
i=h.index("  m.querySelectorAll('.r2')");h=h[:i]+h[h.index('\n',i)+1:]
i=h.index("  d.querySelectorAll('.lac')");j=h.index("d.querySelectorAll('.lat')",i);h=h[:i]+'  '+h[j:]
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#cqs{position:fixed;inset:0;z-index:30;display:grid;grid-template-rows:minmax(0,1fr) auto;gap:18px;justify-items:center;color:var(--zx);padding:calc(env(safe-area-inset-top,0px) + 40px) 20px calc(env(safe-area-inset-bottom,0px) + 34px);overflow:hidden}.cqb{position:absolute;inset:0;background:var(--zg)}.cqp{position:relative;align-self:end;height:min(50vh,400px);height:min(50dvh,400px);aspect-ratio:276/336}.cq1,.cq2{position:absolute;inset:0;transform-origin:50% 94.600%}.cqp svg{display:block;width:100%;height:100%;overflow:visible}.cqo{position:absolute;left:-6%;right:-6%;bottom:1%;height:9%;border-radius:50%;background:#000;opacity:0}.cql{position:absolute;left:-30%;right:-30%;bottom:3.600%;height:6px;border-radius:3px;background:var(--za);opacity:0}.cqp>b{position:absolute;left:50%;bottom:6%;border-radius:2px}
/* partout le meme dessin que pendant l'ecrasement : contours nets */
.cvf{stroke:var(--zg);stroke-width:2.500}html.cl #cqs svg>g,html.cl .cvf{stroke:#14161c;stroke-width:2.500}
.cqx{position:relative;width:min(100%,420px);text-align:center;display:grid;gap:10px}.cqx h2{font-size:38px;line-height:1;outline:none;margin:0}.cqx p{font-size:19px;margin:0 0 8px}.cqx .act{margin:0;width:100%}
"""+h[i:]
open('studio/app.html','w').write(h)
