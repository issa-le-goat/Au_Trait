/* ==== vitesse : petits echiquiers peints en une image, seulement quand ils approchent de l'ecran ==== */
const MB=(()=>{let ver=0,sheet=null,cols=null,bad=false;const K=['wK','wQ','wR','wB','wN','wP','bK','bQ','bR','bB','bN','bP'],scl={},wait=new Set();
 const src=()=>{const cs=getComputedStyle(document.documentElement),v=k=>{let x=cs.getPropertyValue(k).trim();return x},vars=['--wf','--wo','--bf','--bo','--bl'].map(k=>k+':'+v(k)).join(';');cols=[v('--sql'),v('--sqd')];
  const body=K.map((k,i)=>{const e=document.getElementById(H(k));if(!e)return'';return`<svg x="${i*96}" y="0" width="96" height="96" viewBox="${e.getAttribute('viewBox')}">${[...e.childNodes].map(n=>new XMLSerializer().serializeToString(n)).join('')}</svg>`}).join('');
  if(/url\(|<use|<image/.test(body))return null;return`<svg xmlns="http://www.w3.org/2000/svg" width="1152" height="96" viewBox="0 0 1152 96" style="${vars.replace(/"/g,'')}">${body}</svg>`};
 const load=()=>{const n=++ver,s=src();sheet=null;for(const k in scl)delete scl[k];if(!s){bad=true;swap();return}bad=false;const i=new Image();i.onload=()=>{if(n!=ver)return;sheet=i;const L=[...wait];wait.clear();L.forEach(paint)};i.onerror=()=>{if(n==ver){bad=true;swap()}};i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s)};
 const swap=()=>{document.querySelectorAll('canvas.mb').forEach(c=>{const d=document.createElement('div');d.innerHTML=miniS(c.dataset.f,c.dataset.r=='1');c.replaceWith(d.firstChild)});wait.clear()};
 /* les 12 pieces a la bonne taille, une seule fois */
 const at=q=>{if(scl[q])return scl[q];const c=document.createElement('canvas');c.width=q*12;c.height=q;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(sheet,0,0,q*12,q);return scl[q]=c};
 function paint(c){if(!c.isConnected)return;if(!sheet){wait.add(c);return}const w=+c.dataset.w||150,q=Math.max(8,Math.round(w*Math.min(devicePixelRatio||1,LITE?1.5:2)/8)),x=(c.width=c.height=q*8,c.getContext('2d')),f=c.dataset.r=='1',p=at(q);x.fillStyle=cols[0];x.fillRect(0,0,q*8,q*8);x.fillStyle=cols[1];for(let i=0;i<64;i++)if((i%8+(i>>3))%2)x.fillRect(i%8*q,(i>>3)*q,q,q);
  c.dataset.f.split('/').forEach((r,y)=>{let X=0;for(const h of r){if(+h)X+=+h;else{const k=K.indexOf((h<'a'?'w':'b')+h.toUpperCase());x.drawImage(p,k*q,0,q,q,(f?7-X:X)*q,(f?7-y:y)*q,q,q);X++}}})}
 const io=window.IntersectionObserver?new IntersectionObserver(E=>E.forEach(e=>{const c=e.target;if(e.isIntersecting){c.dataset.w=Math.round(e.boundingClientRect.width)||150;c.on=1;paint(c)}else if(c.on){c.on=0;wait.delete(c);c.width=c.height=1}}),{rootMargin:'350px 0px'}):null;
 const seen=n=>{if(n.nodeType!=1)return;const L=n.matches('canvas.mb')?[n]:n.getElementsByClassName('mb');for(const c of L)io?io.observe(c):paint(c)};
 new MutationObserver(M=>{if(bad)return swap();for(const m of M)m.addedNodes.forEach(seen)}).observe($('#list'),{childList:true,subtree:true});
 let t=0;return{reset(){if(t)return;t=1;queueMicrotask(()=>{t=0;load();document.querySelectorAll('canvas.mb').forEach(c=>{if(c.on||!io)wait.add(c)})})}}})();
/* ==== mode leger : reglage propre a chaque appareil ==== */
const RM=matchMedia('(prefers-reduced-motion:reduce)');
function setLite(v){try{localStorage.setItem('anim',v)}catch(e){}ANIM=v;LITE=v=='0'||(v==''&&slow());document.documentElement.classList.toggle('lite',LITE);
 /* « Activées » passe avant le reglage du telephone */
 for(const f of document.styleSheets){let R;try{R=f.cssRules}catch(e){continue}for(const r of R)if(r.media&&(r.mq||/reduced-motion/.test(r.media.mediaText))){r.mq=r.mq||r.media.mediaText;r.media.mediaText=v=='1'?'not all':r.mq}}}
function animTxt(){return ANIM=='1'?'Elles sont activées, même si ton téléphone demande de les réduire.':ANIM=='0'?'Elles sont coupées : c\'est ton choix.':LITE?'Elles sont coupées en ce moment, parce que ton téléphone a l\'air lent. Choisis « Activées » pour les remettre.':RM.matches?'Elles sont coupées en ce moment, parce que ton téléphone demande de réduire les animations. Choisis « Activées » pour les remettre.':'Elles sont activées en ce moment.'}
function slow(){const n=navigator;try{if(+localStorage.getItem('lents')>2)return true}catch(e){}return(n.deviceMemory&&n.deviceMemory<=2)||(/Android/.test(n.userAgent)&&n.hardwareConcurrency<=4)||!!(n.connection&&n.connection.saveData)}
