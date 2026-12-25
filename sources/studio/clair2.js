/* le curseur : une tour noire la nuit, une tour blanche le jour. Pour changer, elle prend la dame d'a cote */
const trPc=(k,c)=>`<svg class="${c}" viewBox="0 0 45 45"><use href="#a${k}"/></svg>`,
tour=()=>`<button class="tour" role="switch" aria-checked="${!!P.cl}" aria-label="Mode clair"><i class="ca"></i><i class="cb"></i><span class="rn">${trPc('bQ','n')+trPc('wQ','b')}</span><span class="tr0">${trPc('bR','n')+trPc('wR','b')}</span></button>`;
/* le pied avance, le sommet suit comme au bout d'un ressort : l'ecart entre les deux donne l'inclinaison */
const TRJ=(()=>{const N=54,T=900,pied=t=>{const u=Math.min(1,Math.max(0,(t-40)/400));return u<.5?4*u*u*u:1-(2-2*u)**3/2},F=[];let x=0,v=0;for(let i=0;i<=N;i++){const t=i*T/N,b=pied(t);F.push([b,x]);for(let k=0;k<8;k++){const h=T/N/8/1000;v+=(260*(pied(t+k*T/N/8)-x)-12*v)*h;x+=v*h}}return F})();
function modeMet(b){const vers=P.cl?0:1,fin=()=>{P.cl=vers;save();setTh();document.querySelectorAll('.tour').forEach(e=>e.setAttribute('aria-checked',!!vers));document.querySelectorAll('.tcs [data-th]').forEach(e=>e.style.cssText=thCss(e.dataset.th));const m=$('.tmx');if(m)m.textContent=vers?'Mode clair':'Mode sombre'};journal('mode_clair',{clair:!!vers});
 if(calm()||!b.animate)return fin();if(b.dataset.jeu)return;b.dataset.jeu=1;
 const S=b.querySelector('.cb').offsetLeft-b.querySelector('.ca').offsetLeft,H=S*.8,R=b.querySelector('.tr0'),Q=b.querySelector('.rn'),D=vers?1:-1,n=TRJ.length-1,E={duration:900,easing:'linear'};
 b.classList.add('va');b.setAttribute('aria-checked',!!vers);
 /* la dame prise s'envole, une autre prend place derriere la tour */
 const z=Q.cloneNode(true);z.classList.add('pr');z.style.left=vers?S+'px':'0';b.append(z);z.querySelector(vers?'.b':'.n').style.opacity=1;z.querySelector(vers?'.n':'.b').style.opacity=0;
 z.animate([{transform:'none',opacity:1},{transform:`translate(${D*S*.34}px,${-S*.3}px) rotate(${D*48}deg)`,opacity:1,offset:.5},{transform:`translate(${D*S*.62}px,${S*.16}px) rotate(${D*105}deg)`,opacity:0}],{duration:380,delay:285,fill:'both',easing:'ease-out'});
 Q.animate([{opacity:0,transform:'scale(.5)'},{opacity:1,transform:'none'}],{duration:220,delay:640,fill:'backwards',easing:'cubic-bezier(.2,.8,.2,1)'});
 R.animate(TRJ.map(([p,t],i)=>{const a=Math.atan((p-t)*S/H)*D,w=Math.abs(p-t);return{offset:i/n,transform:`translateX(${((p-1)*S*D).toFixed(2)}px) skewX(${a.toFixed(4)}rad) scaleY(${(1-w*.1).toFixed(3)})`}}),E);
 /* la nouvelle couleur monte par-dessus l'ancienne, qui reste pleine : la tour n'est jamais transparente */
 const nv=R.querySelector(vers?'.b':'.n'),an0=R.querySelector(vers?'.n':'.b');nv.style.zIndex=1;nv.animate([{opacity:0},{opacity:1}],{duration:150,delay:180,fill:'backwards'});an0.animate([{opacity:1},{opacity:1,offset:.99},{opacity:0}],{duration:330});
 snd('pas',.12,1);buzz(12);
 /* les couleurs du site fondent pendant que la tour avance : elle reste nette, au-dessus du fondu */
 setTimeout(()=>{if(!document.startViewTransition)return fin();const L=document.documentElement.classList;L.add('fdt');b.style.viewTransitionName='tour';const v=document.startViewTransition(fin);v.finished.catch(()=>{}).then(()=>{L.remove('fdt');b.style.viewTransitionName=''})},90);
 setTimeout(()=>{z.remove();nv.style.zIndex='';b.classList.remove('va');delete b.dataset.jeu},930)}
document.addEventListener('click',e=>{const b=e.target.closest?.('.tour');if(b){e.preventDefault();e.stopPropagation();modeMet(b)}},true);
const trTop=f=>(...a)=>f(...a).replace('<div class="in">',tour()+'<div class="in">');
