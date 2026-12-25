/* ==== zero attente ====
   Le probleme suivant est choisi pendant que le joueur reflechit : un seul d'avance, jete des qu'on change d'ecran. Rien en mode leger ni en economie de donnees */
const ECO=()=>LITE||!!(navigator.connection&&navigator.connection.saveData),libre=f=>window.requestIdleCallback?requestIdleCallback(f,{timeout:1500}):setTimeout(f,300);
function avance(k){A.nx=null;if(ECO())return;const t=T,n=A.nxn=(A.nxn||0)+1;libre(()=>{if(n!=A.nxn||!location.hash.startsWith('#p-')||!A.mix)return;const p=mixPick(0,[k]);if(p)A.nx={k:p.k,r:A.rz[p.k],de:k,n:GL().length}})}
function suivant(d){const n=A.nx;A.nx=null;if(!n||d||P.p[n.k])return null;const p=pbDe(n.k);if(p)(A.rz=A.rz||{})[n.k]=n.r;return p||null}
/* mesure : seulement les attentes de plus de 400 ms */
function attente(ecran,t0){const ms=Math.round(performance.now()-t0);if(ms>400)journal('attente',{ecran,ms})}
addEventListener('hashchange',()=>{const t0=performance.now(),e=(location.hash.slice(1)||'ouvertures').split('-')[0];requestAnimationFrame(()=>setTimeout(()=>{if(!document.hidden)attente(e,t0)}))});
/* une forme grise a la bonne taille apres 400 ms, puis Annuler apres 3 s */
function grise(sel,retour){const t=T,t0=performance.now();setTimeout(()=>{const z=$(sel);if(t!=T||!z)return;z.innerHTML='<div class="gris" aria-hidden="true"></div><p class="vh" role="status">Ça charge.</p>';setTimeout(()=>{if(t==T&&z.isConnected){z.insertAdjacentHTML('beforeend','<button class="act sec2">Annuler</button>');z.lastChild.onclick=retour}},2600)},400);A.at={t:T,t0}}
