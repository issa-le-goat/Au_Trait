/* node outils/derniere.js */
const fs=require('fs'),R=eval('(()=>{'+fs.readFileSync('studio/derniere-regles.js','utf8')+';return{dpErrs,dpChoix,dpTheme,dpTri}})()');let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const e=(k,l,c='Mat non vu')=>({c,l,k,ph:0,b:'e4',x:'e5'}),G=(id,bl,o={})=>({id,m:'e4 e5',d:'2026-12-20',bl,...o}),t=1e12,I=(g,o)=>({g,t:t-1e6,...o});
ok('trois plus cheres, dans l\'ordre',R.dpErrs(G('a',[e(30,300),e(10,900),e(20,250),e(5,500)])).map(x=>x.k).join()=='5,10,30');
ok('sans le bon coup, rien',!R.dpErrs(G('a',[{c:'x',l:1,k:1}])).length);
ok('la plus recente avec des erreurs',R.dpChoix(I([G('a',[]),G('b',[e(1,300)])]),t).id=='b');
ok('jamais avant une partie rejouee',R.dpChoix(I([G('a',[]),G('b',[e(1,300)],{f:1}),G('c',[e(1,300)])]),t)===null);
ok('demo et vieil import : rien',!R.dpChoix(I([G('b',[e(1,300)])],{demo:1}),t)&&!R.dpChoix({g:[G('b',[e(1,300)])],t:t-20*864e5},t));
ok('ce qui revient',(x=>x.n==3&&x.p==2)(R.dpTheme([G('a',[e(1,300),e(2,300)]),G('b',[e(1,300)])],G('a',[e(1,300)]))));
ok('trois fois dans une seule partie : pas une habitude',R.dpTheme([G('a',[e(1,300),e(2,300),e(3,400,'Fourchette subie'),e(4,300)])],G('a',[e(1,300),e(3,400,'Fourchette subie')])).n===0);
ok('tri par heure',R.dpTri([{id:1,t:5},{id:2,t:9},{id:3,t:7}]).map(x=>x.id).join('')=='231');process.exit(ko?1:0);
