/* ==== la meme explication partout ==== lecons, ouvertures, revisions, bilans, finales, mats : la reponse de l'autre se joue sur l'echiquier, puis on dit ce qu'elle change */
/* c : la position apres le coup rate, v : ce coup, R : l'explication, o {tete, plus, bts : boutons, vif} */
const pnPose=(c,v,R,o)=>{const t=T,pan=$('#panel');pan.innerHTML=`${o.tete||''}<p class="say pnt" role="status">${R&&!R.egal&&R.t||o.sans||'Il y a mieux.'}</p>${R&&!R.egal?pnSuite(R):''}${o.plus||''}`;ctl(o.bts);pnSeul();pan.scrollTop=0;if(!R||R.egal)return;const f=()=>pnFilm(c,v,R,()=>T==t&&(!o.vif||o.vif())&&!!pan.querySelector('.pnr')),b=pan.querySelector('.pnv');if(b)b.onclick=f;f()},
pnAttend=(c,v,tete='')=>{B.arr=[];B.cells=[];B.show(c,v,null);$('#panel').innerHTML=`${tete}<p class="say pnt" role="status">Je regarde pourquoi…</p>`},
/* le bon coup, en case de depart et d'arrivee, devient un coup */
pnUci=u=>({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]||'q'}),
/* dans une finale perdue : lequel de mes coups a tout change ? On remonte depuis le dernier. but : la note a garder, vue de moi */
pnTournant=async(f0,san,me,but,vif)=>{const P=[],g=new Chess(f0);for(const s of san){const f=g.fen(),m=g.move(s);if(!m)break;if(m.color==me)P.push({f,m,n:P.length+1})}
 const note=async f=>{const a=await pnRace(sfPv(f,260),4e3);return a&&a.s};let bas=null;for(let i=P.length-1;i>=0&&i>=P.length-12;i--){const a=await note(P[i].f);if(!vif())return null;if(a===null)return null;if(a>=but)return P[i];bas=P[i]}return null};
