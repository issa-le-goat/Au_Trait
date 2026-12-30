/* ==== en fin de partie, une seule suggestion ==== jamais deux fois de suite la meme (P.sg : la derniere montree). La premiere qui convient, sinon rien */
const sgMat=(g,me)=>{const n={p:0,n:0,b:0,r:0,q:0,k:0},e={...n};for(const c of g.fen().split(' ')[0])if(/[a-z]/i.test(c))((c<'a'?'w':'b')==me?n:e)[c.toLowerCase()]++;const v=o=>o.p+3*o.n+3*o.b+5*o.r+9*o.q;const d=v(n)-v(e);if(d<5||(e.q||e.r)&&d<9)return null;return n.q?'m-Q':n.r>1?'m-RR':n.r?'m-R':n.b>1?'m-BB':n.b&&n.n?'m-BN':n.p?'m-Q':null},
sgOuv=(M,me)=>{if(M.length>40||M.length<6)return null;const l=leave({m:M.join(' '),me});if(!l||/* deux ou trois coups communs ne font pas une ouverture : le nom serait faux */l.k<5||l.k>=M.length||!l.x)return null;const o=OPENINGS.find(o=>o.id==l.o);return{h:`o-${l.o}-${l.i}`,o,v:o.vars[l.i]}},
/* c : {M coups, me, g position finale, r resultat, quit, od contre Odette, h avantage au depart} */
sugFin=c=>{const L=[],l=lvOf(P.xp),mq=l<SETS.length?need(l+1)-P.xp:99;
 if(c.r=='l'&&!c.od&&(!c.h||c.h=='e')){const o=sgOuv(c.M,c.me);if(o)L.push({k:'ouv',t:'Partie courte ? Revois le début.',b:`${o.o.name} : ${o.v.name}`,go:()=>{if(P.rv)P.rv.s=o.h;save();A.next='learn';go(o.h)}})}
 if(c.r!='w'){const m=sgMat(c.g,c.me),x=m&&MATES.find(z=>'m-'+z.id==m);if(x)L.push({k:'mat',t:'Tu avais largement l\'avantage.',b:`Apprends à finir : ${x.name.toLowerCase()}`,go:()=>go(m)})}
 if(c.od&&!c.quit)L.push({k:'ami',t:'Un ami tiendrait-il plus longtemps ?',b:'Lui envoyer le défi',go:()=>{const z=$('#odz');if(z&&!z.innerHTML)$('#ods').click();if($('#odk'))$('#odk').click()}});
 if(mq<=20&&!(P.cof&&P.cof<l)&&!A.ulp)L.push({k:'set',t:`Encore ${mq} XP et ce set est à toi.`,b:SETS[l][0],i:l,go:()=>go('sets')});
 const s=L.find(x=>x.k!=P.sg);P.sg=s?s.k:'';rawSave();return s},
sugHtml=s=>s?`<button class="sgf" id="sgf">${s.i===undefined?'':`<span class="sgi">${pvI(s.i)}</span>`}<span><small>${s.t}</small><b>${esc(s.b)}</b></span><i aria-hidden="true">›</i></button>`:'',
sugLie=s=>{const b=$('#sgf');if(!s||!b)return;const i=b.querySelector('.pvi');if(i)i.src=pvSrc(+i.dataset.pv);b.onclick=()=>{journal('suggestion',{type:s.k});s.go()}},
/* ==== les cartes de Non-stop ==== toutes les six positions, jamais deux fois le meme genre de suite */
nsErr=i=>{const e=ERR().find(x=>x.i==i);if(!e||!e.b)return null;return{k:'e:'+e.i,c:'gaffe',err:e.i,start:e.f,side:e.f.split(' ')[1],mv:[[e.b,`Tu avais joué ${fr(e.y)}.`]],th:'Ta gaffe',court:`Cette fois, tu l'as. Avant, tu avais joué ${fr(e.y)}.`,why:`Avant, tu avais joué ${fr(e.y)}${e.x?`, et ${fr(e.x)} faisait mal`:''}. ${fr(e.b)} était plus fort.`}},
nsCarte=(n,pris,libre)=>{const S=P.ns;if(!n||n%6)return null;const L=[];
 if(S.q>=5&&S.cg!='c')L.push(()=>({k:'c:course',g:'c'}));
 const G=(()=>{const D=Date.now(),ok=e=>e.b&&!pris.includes('e:'+e.i)&&(SR()['e:'+e.i]||{}).d<D+DAY,E=ERR().filter(ok),e=E[Math.random()*E.length|0];if(e)return{k:'e:'+e.i,g:'g'};const p=Object.keys(SR()).filter(k=>k.startsWith('p:')&&!SR()[k].b&&!pris.slice(-8).includes(k.slice(2))).map(k=>pbDe(k.slice(2))).find(p=>p&&p.c!='pion');return p&&{k:p.k,g:'g'}}), O=(()=>{const o=nsOuv()||libre(p=>p.c=='pieges',300);return o&&!pris.includes(o.k)&&{k:o.k,g:'o'}});/* entre la gaffe et l'ouverture, celle qu'on n'a pas vue depuis le plus longtemps */const U=S.cu||{};L.push(...[['g',G],['o',O]].filter(x=>x[0]!=S.cg).sort((a,b)=>(U[a[0]]||0)-(U[b[0]]||0)).map(x=>x[1]));
 for(const f of L){const c=f();if(c){S.cg=c.g;S.cu={...U,[c.g]:n};return c}}return null};
