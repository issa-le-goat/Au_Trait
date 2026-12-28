/* ==== un mauvais coup : la reponse qui le refute ==== le moteur la cherche (Stockfish, sinon celui de l'appli). Jamais la solution */
const rfPhrase=t=>(t.match(/^.*?[.!?](?= |$)/)||[t])[0];
async function refute(x,w){if(x.game_over())return null;const f=x.fen();let r=null;try{r=await Promise.race([rlAsk(f,300),new Promise(y=>setTimeout(()=>y(null),5e3))])}catch(e){}if(!r){const a=await biAsk({fen:f,t:300});if(!a||!a.m)return null;r={s:a.s,san:new Chess(f).move({...a.m,promotion:a.m.promotion||'q'}).san}}
 const h=new Chess(f),m=h.move(r.san),s=-r.s;if(!m)return null;const S2=fr(m.san),e=rfPhrase(expl(f,m,false)),bas=t=>t[0].toLowerCase()+t.slice(1);
 if(h.in_checkmate())return{m,h,t:`${S2}, et tu es mat.`};if(h.game_over())return{m,h,t:`${S2}, et la partie est nulle.`};if(s>=150)return{m,h,t:`Après ${S2}, tu restes devant, mais il y a beaucoup mieux.`};
 if((m.captured||/fourchette/.test(e))&&!/^Attention/.test(e))return{m,h,t:s>-120?`${S2} : ${bas(e).replace(/\.$/,'')}, et il s'en sort.`:`${S2} te punit : ${bas(e)}`};
 /* un coup calme : ce qu'il menace ensuite, si c'est net */
 let q='';if(h.in_check())q=', avec échec';else{const F2=h.fen().split(' ');F2[1]=m.color;F2[3]='-';const z=new Chess(F2.join(' ')),a=z.moves().length?await biAsk({fen:F2.join(' '),t:200}):null,n=a&&a.m&&z.move({...a.m,promotion:a.m.promotion||'q'});if(n){if(z.in_checkmate())q=', et il menace mat';else if(n.captured){z.undo();if(echange(z,n.to)[0]>1)q=`, et il menace ${PM[n.captured]} en ${n.to}`}else if(n.promotion)q=', et son pion va se transformer'}}
 return{m,h,t:q?`${S2}${q} : ${s>-120?'il s\'en sort':'c\'est lui qui a l\'avantage'}.`:s>-120?`Après ${S2}, il s'en sort : l'occasion est passée.`:`Après ${S2}, l'occasion est passée, et c'est lui qui a l'avantage.`}}
const rfBt=(nom='Réessayer')=>`<div class="fd rfb"><button class="act sec2" data-rf="1">Voir la solution</button><button class="act" data-rf="0">${nom}</button></div>`;
