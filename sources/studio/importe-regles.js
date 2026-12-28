/* ==== mes vraies parties : regles pures, testees par outils/importe.js ====
   g : parties analysees {d, o, me, r, L: {k, o, i, n, x, mine}, bl: [{c, l, k, ph}]} */
const CXN=10,CXVU=400;
/* jamais deux fois la meme : par identifiant, ou par date et adversaire pour les anciennes analyses */
const cxNeuves=(L,vus,deja)=>{const V=new Set([...vus,...deja.map(x=>x.id)]),D=new Set(deja.filter(x=>!x.id).map(x=>x.d+'|'+x.o));return L.filter(g=>!V.has(g.id)&&!D.has(g.d+'|'+g.o))},
/* ce qui coute le plus, en points perdus */
cxCher=G=>{const o={};for(const g of G)for(const b of g.bl){const x=o[b.c]=o[b.c]||{c:b.c,l:0,n:0};x.l+=b.l;x.n++}return Object.values(o).sort((a,b)=>b.l-a.l)[0]||null},
/* par ouverture : le coup ou le joueur quitte le plus souvent la ligne */
cxSorties=G=>{const o={};for(const g of G){const L=g.L;if(!L||!L.mine||L.k<2||!L.x||L.bon)continue;(o[L.o]=o[L.o]||[]).push(L)}return Object.values(o).map(l=>{const c={};l.forEach(x=>c[x.k]=(c[x.k]||0)+1);const k=+Object.keys(c).sort((a,b)=>c[b]-c[a]||a-b)[0],x=l.find(y=>y.k==k);return{o:x.o,i:x.i,nom:x.n,coup:(k>>1)+1,n:l.length}}).sort((a,b)=>b.n-a.n)},
/* un progres seulement si l'ecart est net : au moins 10 parties de chaque cote, et peu de chances que ce soit le hasard */
cxMieux=G=>{const S=G.slice().sort((a,b)=>a.d<b.d?1:a.d>b.d?-1:0),n=S.length>>1;if(n<10)return null;const A=S.slice(0,n),B=S.slice(n),f=(L,c)=>L.reduce((t,g)=>t+(c?g.bl.filter(b=>b.c==c).length:g.bl.length),0);let r=null;for(const c of['',...new Set(G.flatMap(g=>g.bl.map(b=>b.c)))]){const a=f(A,c),b=f(B,c),pa=a/A.length,pb=b/B.length,z=(pb-pa)/Math.sqrt(a/A.length**2+b/B.length**2||1);if(z>=2.3&&(!r||z>r.z))r={c,z,a:pa,b:pb}}return r};
/*FIN*/
