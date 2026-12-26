/* ==== relire une vraie partie : regles pures, testees par outils/relire.js ====
   g.m : les coups. g.ev [[note vue des blancs, meilleur coup]…] : une note par position. g.br : rangs des coups brillants */
const RLN={br:['Brillant','q0'],me:['Meilleur coup','q0'],th:['Théorie','q0'],se:['Seul coup possible','q1'],ex:['Excellent','q0'],bo:['Bon coup','q1'],im:['Imprécision','q2'],er:['Erreur','q3'],ga:['Gaffe','q4']},RLO=['br','me','ex','bo','th','se','im','er','ga'],rlB=x=>Math.max(-1e3,Math.min(1e3,x)),
/* ce que le coup k a coute a celui qui le joue, en centiemes de pion */
rlPerte=(E,k)=>{const v=E[k].c=='w'?1:-1;return E[k].m==E[k].b?0:Math.max(0,rlB(E[k].s*v)-rlB(E[k+1].s*v))},
rlSorte=(E,k,x)=>{const p=rlPerte(E,k);if(x.br)return'br';if(x.seul)return'se';if(x.th&&p<80)return'th';if(E[k].m==E[k].b)return'me';return p<30?'ex':p<80?'bo':p<170?'im':p<330?'er':'ga'},
/* la note telle qu'on la lit, vue du joueur */
rlNote=(s,me)=>{const x=me=='w'?s:-s;return Math.abs(x)>9e3?(x>0?'mat pour toi':'mat pour l\'autre'):Math.abs(x)<30?'égalité':`${x>0?'+':'−'}${(Math.abs(x)/100).toFixed(1).replace('.',',')}`};
/*FIN*/
