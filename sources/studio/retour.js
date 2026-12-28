/* ==== le mot d'accueil suit la situation ==== lendemain, retour apres une pause, serie en cours, serie finie. Jamais de reproche */
const retMot=()=>{serInit();const S=P.ser||{},j=jJour();if(!S.d||S.d>j)return'';const E=serE(),cache=S.x,n=S.n||0,m=S.m||n,k=Math.round((new Date(j+'T12:00')-new Date(S.d+'T12:00'))/864e5);
 if(E.fait)return n>1&&!cache?`${serS(n)}. Bien joué.`:'';
 if(!cache&&!E.n&&n>1)return`${k>2?'Content de te revoir.':'Te revoilà !'} Série arrêtée à ${n} jours, ${m>n?`record : ${m}.`:'ton record !'}`;
 if(k>2)return'Content de te revoir. On reprend quand tu veux.';
 if(!cache&&E.n>1)return k>1?`Ta série tient toujours : ${serS(E.n)}.`:`${serS(E.n)}. On continue ?`;
 return k==1?'Te revoilà ! On continue ?':'Te revoilà.'};
