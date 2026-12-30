/* ==== la meme explication partout ==== lecons, ouvertures, revisions, bilans, finales, mats : la reponse de l'autre se joue sur l'echiquier, puis on dit ce qu'elle change */
/* c : la position apres le coup rate, v : ce coup, R : l'explication, o {tete, plus, bts : boutons, vif} */
const pnPose=(c,v,R,o)=>{const t=T,pan=$('#panel');pan.innerHTML=`${o.tete||''}<p class="say pnt" role="status">${R&&!R.egal&&R.t||o.sans||'Il y a mieux.'}</p>${R&&!R.egal?pnSuite(R):''}${o.plus||''}`;ctl(o.bts);pnSeul();pan.scrollTop=0;if(!R||R.egal)return;const f=()=>pnFilm(c,v,R,()=>T==t&&(!o.vif||o.vif())&&!!pan.querySelector('.pnr')),b=pan.querySelector('.pnv');if(b)b.onclick=f;f()},
pnAttend=(c,v,tete='')=>{B.arr=[];B.cells=[];B.show(c,v,null);$('#panel').innerHTML=`${tete}<p class="say pnt" role="status">Je regarde pourquoi…</p>`},
/* le bon coup, en case de depart et d'arrivee, devient un coup */
pnUci=u=>({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]||'q'}),
/* le compte du materiel, vu de c */
pnCompte=(f,c)=>{const g=new Chess(f);return ALL.reduce((n,s)=>{const p=g.get(s);return p&&p.type!='k'?n+(p.color==c?1:-1)*PVV[p.type]:n},0)},
/* quinze coups tenus : la nulle est-elle sure ? Certaines nulles connues sont notees -2, des positions perdues aussi. On compare donc au depart de la lecon. Rend 'w' tenu, 'q' perdu, 'h' on ne peut pas le dire */
pnTenu=async(f0,f,me)=>{const v=async(x,ms)=>{const a=await pnRace(sfPv(x,ms),ms+5e3);return a?(x.split(' ')[1]==me?a.s:-a.s):null},b=await v(f,1800);if(b===null)return'h';if(b<=-500)return'q';if(b>=-60)return'w';const a=await v(f0,900);return a!==null&&b>=a-60&&pnCompte(f,me)>=pnCompte(f0,me)?'w':'h'},
/* dans une finale perdue : lequel de mes coups a tout change ? On relit depuis la fin, le moteur garde ce qu'il a deja vu.
   sur : la note tombe d'un coup, et la position tenait encore juste avant. Sinon la position a glisse, et on ne designe pas de coupable. but < 0 : il fallait tenir la nulle */
pnTournant=async(f0,san,me,but,vif)=>{const P=[],g=new Chess(f0),nul=but<0;for(const s of san){const f=g.fen(),m=g.move(s);if(!m)break;if(m.color==me)P.push({f,m,n:P.length+1})}
 const N=[],note=async(f,ms=450)=>{const a=await pnRace(sfPv(f,ms),ms+4e3);return a&&a.s},mort=s=>nul?s<=-500:s<200,L=P.length,bas=Math.max(0,L-20);N[L]=nul?-1e4:-1e3;
 for(let i=L-1;i>=bas;i--){N[i]=await note(P[i].f);if(!vif()||N[i]===null)return null;if(!mort(N[i])){/* avant de designer un coup, on relit plus longtemps */const z=await note(P[i].f,1600);if(!vif()||z===null)return null;N[i]=z;if(mort(z))continue;const d=i?await note(P[0].f):N[0];if(!vif()||d===null)return null;return{...P[i],sur:nul?N[i]>=d-60&&N[i]-N[i+1]>=350:N[i]>=300}}}return null};
