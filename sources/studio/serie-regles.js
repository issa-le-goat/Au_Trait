/* ==== la serie de jours : regles pures ====
   S {n: jours joues dans la serie, d: dernier jour joue, m: record, w: lundi de la semaine en cours, k: repos deja pris cette semaine, j: jours joues, x: 1 masquee}
   Chaque semaine a droit a des jours de repos : ils ne cassent rien et ne comptent pas. repos(lundi) dit combien. */
const serL=j=>{const[y,m,d]=j.split('-').map(Number),t=new Date(y,m-1,d,12);return serJ(new Date(y,m-1,d-(t.getDay()+6)%7,12))},
serJ=t=>t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0'),
serP=(j,n)=>{const[y,m,d]=j.split('-').map(Number);return serJ(new Date(y,m-1,d+n,12))},
/* les jours vides entre le dernier jour joue et j : la serie tient-elle ? */
serTient=(S,j,repos)=>{let w=S.w,k=S.k||0;for(let i=serP(S.d,1),g=0;i<j;i=serP(i,1)){if(++g>40)return null;const l=serL(i);if(l!=w){w=l;k=0}if(++k>repos(l))return null}return{w,k}},
serJoue=(S,j,repos)=>{const n0=S.n||0;if(S.d&&j<=S.d)return S;const t=S.d&&n0?serTient(S,j,repos):null,l=serL(j);S.n=t?n0+1:1;S.k=t&&t.w==l?t.k:0;S.w=l;S.d=j;S.m=Math.max(S.m||0,S.n);S.j=[...new Set([...(S.j||[]),j])].sort().slice(-60);return S},
/* n affiche aujourd'hui : 0 si la serie est finie. reste : repos encore disponibles cette semaine */
serEtat=(S,j,repos)=>{if(!S.d||!S.n)return{n:0,fait:false,reste:repos(serL(j))};if(S.d>=j)return{n:S.n,fait:true,reste:Math.max(0,repos(serL(j))-(S.w==serL(j)?S.k:0))};const t=serTient(S,j,repos),l=serL(j);return t?{n:S.n,fait:false,reste:Math.max(0,repos(l)-(t.w==l?t.k:0))}:{n:0,fait:false,reste:repos(l)}};
/*FIN*/
