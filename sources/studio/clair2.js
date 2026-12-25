/* le curseur : une tour noire la nuit, une tour blanche le jour. Pour changer, elle saute sur le pion d'a cote */
const trPc=(k,c)=>`<svg class="${c}" viewBox="0 0 45 45"><use href="#a${k}"/></svg>`,
tour=()=>`<button class="tour" role="switch" aria-checked="${!!P.cl}" aria-label="Mode clair"><i class="ca"></i><i class="cb"></i><span class="trc"><span class="rn">${trPc('bP','n')+trPc('wP','b')}</span></span><span class="tr0">${trPc('bR','n')+trPc('wR','b')}</span></button>`;
/* elle se tasse, saute, s'ecrase. Le pied avance, le sommet suit comme au bout d'un ressort : l'ecart donne l'inclinaison */
const TR0=110,TR1=440,TRJ=(()=>{const N=66,T=1100,sm=u=>u*u*(3-2*u),bo=u=>Math.min(1,Math.max(0,u)),pied=t=>sm(bo((t-TR0)/(TR1-TR0)))**.9,F=[];let x=0,v=0;for(let i=0;i<=N;i++){const t=i*T/N,a=bo((t-TR0)/(TR1-TR0)),z=(t-TR1)/1000;
  F.push([pied(t),x,4*a*(1-a),t<TR0?1-.16*Math.sin(Math.PI/2*t/TR0):z<0?.84+.24*bo(a*5)-.02*a:1-.36*Math.exp(-8.5*z)*Math.cos(25*z)]);for(let k=0;k<8;k++){const h=T/N/8/1000;v+=(300*(pied(t+k*T/N/8)-x)-14*v)*h;x+=v*h}}return F})();
function modeMet(b){const vers=P.cl?0:1,fin=()=>{P.cl=vers;save();setTh();document.querySelectorAll('.tour').forEach(e=>e.setAttribute('aria-checked',!!vers));document.querySelectorAll('.tcs [data-th]').forEach(e=>e.style.cssText=thCss(e.dataset.th));const m=$('.tmx');if(m)m.textContent=vers?'Mode clair':'Mode sombre'};
 if(b.dataset.jeu)return;journal('mode_clair',{clair:!!vers});if(calm()||!b.animate)return fin();b.dataset.jeu=1;
 const S=b.querySelector('.cb').offsetLeft-b.querySelector('.ca').offsetLeft,H=S*.8,R=b.querySelector('.tr0'),Q=b.querySelector('.rn'),D=vers?1:-1,n=TRJ.length-1,tmp=[],pose=(c,x,css='')=>{const e=document.createElement('b');e.className=c;e.style.cssText=`left:${x}px;${css}`;b.append(e);tmp.push(e);return e},X=(vers?S:0)+1+S/2;
 b.setAttribute('aria-checked',!!vers);
 /* le pion reste droit jusqu'au choc, puis il est aplati */
 const z=Q.cloneNode(true);z.classList.add('pr');z.style.left=(vers?S:0)+3+'px';b.append(z);tmp.push(z);z.querySelector(vers?'.b':'.n').style.opacity=1;z.querySelector(vers?'.n':'.b').style.opacity=0;
 z.animate([{transform:'none',opacity:1},{transform:'scale(1.55,.14)',opacity:1,offset:.3},{transform:'scale(1.9,.05)',opacity:0}],{duration:200,delay:TR1-45,fill:'both',easing:'ease-out'});
 /* le choc : onde, eclats, et le plateau encaisse */
 pose('trw',X).animate([{transform:'scale(.2,.12)',opacity:.95},{transform:'scale(1.5,.6)',opacity:0}],{duration:380,delay:TR1-10,fill:'forwards',easing:'cubic-bezier(.1,.7,.3,1)'});
 for(let k=0;k<10;k++){const d=k%2?1:-1,l=S*(.35+(k*7%10)/16),u=S*(.2+(k*3%10)/22);pose('tre',X,`background:${vers?'#fff':'#1d2029'};border-color:${vers?'#14161c':'#dfe5eb'}`).animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:`translate(${d*l*.6}px,${-u}px) rotate(${d*140}deg)`,opacity:1,offset:.4},{transform:`translate(${d*l}px,${S*.12}px) rotate(${d*320}deg) scale(.5)`,opacity:0}],{duration:430+k%3*70,delay:TR1-15,fill:'forwards',easing:'cubic-bezier(.2,.6,.5,1)'})}
 b.animate([{transform:'none'},{transform:`translateY(6px) rotate(${D*3.5}deg) scale(1.03,.95)`,offset:.16},{transform:`translateY(-3px) rotate(${-D*1.6}deg)`,offset:.42},{transform:`translateY(1.5px) rotate(${D*.6}deg)`,offset:.7},{transform:'none'}],{duration:400,delay:TR1-10,easing:'ease-out'});
 /* un autre pion avance d'une case : il monte de la case d'avant, hors du cadre */
 Q.animate([{transform:`translateY(${S+4}px)`},{transform:'translateY(-3px)',offset:.72},{transform:'none'}],{duration:340,delay:690,fill:'backwards',easing:'cubic-bezier(.3,.1,.3,1)'});
 R.animate(TRJ.map(([p,t,y,s],i)=>({offset:i/n,transform:`translate(${((p-1)*S*D).toFixed(2)}px,${(-y*17).toFixed(2)}px) skewX(${(Math.atan((p-t)*S/H)*D).toFixed(4)}rad) scale(${(s**-.6).toFixed(3)},${s.toFixed(3)})`})),{duration:1100,easing:'linear'});
 /* la nouvelle couleur monte par-dessus l'ancienne, qui reste pleine : la tour n'est jamais transparente */
 const nv=R.querySelector(vers?'.b':'.n'),vx=R.querySelector(vers?'.n':'.b');nv.style.zIndex=1;nv.animate([{opacity:0},{opacity:1}],{duration:150,delay:210,fill:'backwards'});vx.animate([{opacity:1},{opacity:1,offset:.99},{opacity:0}],{duration:360});
 snd('prise',TR1/1000-.02);setTimeout(()=>buzz([35,30,15]),TR1-20);setTimeout(()=>snd('pas',0,1),960);
 /* les couleurs du site fondent pendant le saut : le curseur reste net, au-dessus du fondu */
 setTimeout(()=>{if(!document.startViewTransition)return fin();const L=document.documentElement.classList;L.add('fdt');b.style.viewTransitionName='tour';const v=document.startViewTransition(fin);v.finished.catch(()=>{}).then(()=>{L.remove('fdt');b.style.viewTransitionName=''})},100);
 setTimeout(()=>{tmp.forEach(e=>e.remove());nv.style.zIndex='';delete b.dataset.jeu},1130)}
document.addEventListener('click',e=>{const b=e.target.closest?.('.tour');if(b){e.preventDefault();e.stopPropagation();modeMet(b)}},true);
const trTop=f=>(...a)=>f(...a).replace('<div class="in">',tour()+'<div class="in">');
