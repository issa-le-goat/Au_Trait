"""Plateaux « Plein soleil » : pieces en 3D et ombres, en six couleurs."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function wear(i){P.set=i;",open('studio/soleil.js').read()+"/* neuf : un set normal vient d'etre choisi, il remplace le plateau au soleil */\nfunction wear(i,neuf){if(neuf)P.so=null;P.set=i;")
i=h.index("function wear(i,neuf)");j=h.index('\n',i);l=h[i:j];assert l.endswith('MB.reset()}');h=h[:i]+l[:-1]+';solMet()}'+h[j:]
r("st=3;wear(ch);","st=3;wear(ch,1);");r("wear(+b.dataset.set);save();","wear(+b.dataset.set,1);save();");r("const s=+b.dataset.s;wear(s);","const s=+b.dataset.s;wear(s,1);")
# la page des sets
r('<div class="grid sets">${SETS.map(','${solPage()}<div class="grid sets" id="setn">${SETS.map(')
r("aria-pressed=\"${P.set==i}\"`:'disabled'","aria-pressed=\"${!P.so&&P.set==i}\"`:'disabled'")
r("<span class=\"st ${P.set==i?'done':''}\">${i<l?(P.set==i?'Équipé'","<span class=\"st ${!P.so&&P.set==i?'done':''}\">${i<l?(!P.so&&P.set==i?'Équipé'")
r("$('.sets').onclick=e=>{const b=e.target.closest('[data-set]')","solBind();$('#setn').onclick=e=>{const b=e.target.closest('[data-set]')")
i=h.index("document.querySelectorAll('[data-set]').forEach(x=>{const o=+x.dataset.set==P.set;");j=h.index("an(b.querySelector('.pv')",i);h=h[:i]+"solMaj();"+h[j:]
# l'echiquier : chaque piece dit qui elle est, et sa rangee pour passer devant celles du fond
r("e.className='pc';e.innerHTML=`<svg>","e.className='pc';e.dataset.k=want[s];e.innerHTML=`<svg>")
r("if(u&&u.getAttribute('href')!=k)u.setAttribute('href',k)}},","if(u&&u.getAttribute('href')!=k){u.setAttribute('href',k);p.e.dataset.k=k.slice(-2)}}},")
r("e.style.left=x*12.5+'%';e.style.top=y*12.5+'%'},","e.style.left=x*12.5+'%';e.style.top=y*12.5+'%';e.style.setProperty('--y',y*8+x+1)},")
# sauvegarde
r("un('cq',x=>int(x,0,5));","un('cq',x=>int(x,0,5));un('so',x=>x===null||typeof x=='string'&&Object.hasOwn(SOL,x));")
r("for(const k of['el','en','tt','lvl','set',","for(const k of['el','en','tt','lvl','set','so',")
i=h.rindex('</style>\n<svg width');K='KQRBNP'
h=h[:i]+""".sols .pv{width:calc(100% - 5px);height:auto;object-fit:cover}
.sol #board{isolation:isolate;clip-path:inset(-14% 0 0)}.sol #board>svg:last-of-type{z-index:70}.sol .pc{z-index:var(--y,1)}.sol .pc.drag{z-index:69}.sol .pro{z-index:80}
.sol .pc>svg{position:absolute;left:-10%;bottom:0;width:120%;height:180%;transform-origin:50% 86%;background:var(--sop) var(--k,0%) var(--c,0%)/600% 200% no-repeat}.sol .pc>svg use{display:none}
.sol .pc::before{content:"";position:absolute;left:-10%;top:-10%;width:260%;height:260%;background:var(--soo) var(--k,0%) 0/600% 100% no-repeat;pointer-events:none}.sol .pc.drag::before{opacity:.45}
"""+''.join(f'.pc[data-k$={k}]{{--k:{i*20}%}}' for i,k in enumerate(K))+""".pc[data-k^=b]{--c:100%}
"""+h[i:]
open('studio/app.html','w').write(h)
