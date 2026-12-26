/* ==== ta derniere partie : regles pures, testees par outils/derniere.js ====
   g.bl [{c: genre, l: perte, k: coup, ph, b: le bon coup, x: la punition}], g.f = 1 une fois rejouee, g.t = heure de fin */
const DPJ=14,
/* trois erreurs au plus, les plus cheres, dans l'ordre de la partie */
dpErrs=g=>(g&&g.m?g.bl:[]).filter(b=>b.b&&b.x).sort((a,b)=>b.l-a.l).slice(0,3).sort((a,b)=>a.k-b.k),
/* la partie a proposer : la plus recente avec des erreurs, sans remonter avant une partie deja rejouee */
dpChoix=(I,t)=>{if(!I||I.demo||!(I.t>t-DPJ*864e5))return null;for(const g of I.g.slice(0,10)){if(g.f)return null;if(dpErrs(g).length)return g}return null},
/* ce qui revient : au moins trois fois, dans deux parties differentes. Sinon, l'erreur la plus chere de celle-ci */
dpTheme=(G,g)=>{const L=G.slice(0,10),o={};L.forEach((p,i)=>p.bl.forEach(b=>{const x=o[b.c]=o[b.c]||{c:b.c,n:0,l:0,p:new Set()};x.n++;x.l+=b.l;x.p.add(i)}));const r=Object.values(o).filter(x=>x.n>2&&x.p.size>1).sort((a,b)=>b.n-a.n||b.l-a.l)[0];if(r)return{c:r.c,n:r.n,p:L.length};const e=dpErrs(g).sort((a,b)=>b.l-a.l)[0];return e?{c:e.c,n:0,p:0}:null},
/* la plus recente d'abord. Les anciennes n'ont que leur date */
dpTri=L=>L.map((g,i)=>[g.t||Date.parse(g.d+'T12:00:00Z')||0,i,g]).sort((a,b)=>b[0]-a[0]||a[1]-b[1]).map(x=>x[2]);
/*FIN*/
