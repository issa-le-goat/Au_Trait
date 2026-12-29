/* ==== balayer vers la suite ==== quand des choses s'enchainent (gaffes, erreurs d'une partie, revisions, lecons, ouvertures, problemes), le doigt vers le haut sous l'echiquier fait la meme chose que le bouton « suivant ». Non-stop et la serie de 10 ont deja leur geste
   P.bh : le nombre de fois ou l'astuce a ete montree (2 au plus, plus jamais des que le geste a servi) */
const enNX=/(suivante?$|^Erreur$|^Continuer$|^Voir (ce qui revient|le résumé|mon score|mon bilan)$)/i,
enSuiv=()=>{const p=$('#play');if(!p||p.hidden||p.classList.contains('s10')||document.body.classList.contains('dw')||$('#lx')||document.querySelector('.unl,#sheet,#hold'))return null;
 const f=$('#fin');if(f&&!f.hidden){const b=f.querySelector('#fio');return b&&!b.dataset.x&&f.querySelector('#fpl').hidden?{z:f,s:f.querySelector('.fic'),f:()=>b.click(),b}:null}
 const M=p.querySelector('.main'),s=$('#panel'),B1=[...document.querySelectorAll('#ctl button:not([disabled])')],b=B1.find(x=>enNX.test(x.textContent)&&!/^Coup/.test(x.textContent));if(b)return{z:M,s,f:()=>b.click(),b};
 /* rien de fini : on peut quand meme passer. Dans les revisions, ce qu'on saute revient a la fin */
 if(A.nx)return{z:M,s,f:A.nx};const q=location.hash.startsWith('#derniere')&&B1.find(x=>x.textContent=='Passer');if(q)return{z:M,s,f:()=>q.click()};
 if(A.rev&&A.rev.length&&A.rvk&&A.rvh==location.hash&&A.rvk[0]!='o')return{z:M,s,f:()=>{const k=A.rvk;A.rev.push(k);nextRev();avis('Gardé pour la fin.',null,2200)}};return null},
enVa=(o,d)=>{if(P.bh!==9){P.bh=9;save()}document.querySelectorAll('.enh').forEach(e=>e.remove());const z=o.z,calme=calm(),h=z.offsetHeight||innerHeight,suite=()=>{o.f();if(calme){z.style.transform='';return}
  /* l'ecran suivant arrive par le bas, qu'il soit pose tout de suite ou apres le changement d'adresse */
  setTimeout(()=>{z.style.transform='';const n=$('#fin')&&!$('#fin').hidden?$('#fin'):!$('#play').hidden?document.querySelector('#play .main'):$('#list');an(n,[{transform:'translateY(38%)',opacity:0},{transform:'none',opacity:1}],{duration:230,easing:'cubic-bezier(.2,.8,.2,1)'})},0)};
 if(calme)return suite();const m=an(z,[{transform:`translateY(${d}px)`,opacity:1},{transform:`translateY(${-h*.7}px)`,opacity:0}],{duration:150,easing:'ease-in'});let fait=0;const t=T,f=()=>{if(fait)return;fait=1;if(T==t)suite();else z.style.transform=''};m?m.onfinish=m.oncancel=f:f()},
/* l'astuce, une fois que c'est fini */
enAstuce=()=>{if(P.bh>=2||!matchMedia('(pointer:coarse)').matches)return;const o=enSuiv(),p=$('#panel');if(!o||!o.b||$('#fin')||!p||p.querySelector('.enh')||enAstuce.h==location.hash)return;enAstuce.h=location.hash;const e=document.createElement('p');e.className='foot enh';e.textContent='Balaye vers le haut pour la suite.';const tient=p.scrollHeight<=p.clientHeight+2;p.append(e);if(tient&&p.scrollHeight>p.clientHeight+2)e.remove();else{P.bh=(P.bh||0)+1;save()}};
(()=>{let g=null,w0=0,lock=0;const bas=s=>!s||s.scrollHeight-s.clientHeight-s.scrollTop<6;
 addEventListener('touchstart',e=>{g=null;if(e.touches.length>1||!e.target.closest)return;if(!e.target.closest('#play .side,#fin')||e.target.closest('#moves,input,textarea,select'))return;const o=enSuiv();if(!o||e.target.closest('#panel,.fic')&&!bas(o.s))return;g={x:e.touches[0].clientX,y:e.touches[0].clientY,o,d:0,on:0,t:Date.now(),T}},{passive:true,capture:true});
 addEventListener('touchmove',e=>{if(!g)return;if(e.touches.length>1||A.hz||g.T!=T){if(g.on)lache(0);g=null;return}const X=e.touches[0].clientX-g.x,Y=e.touches[0].clientY-g.y;if(!g.on){if(Math.abs(X)>10&&Math.abs(X)>Math.abs(Y)||Y>10){g=null;return}if(Y>-10){if(Y<0)e.stopPropagation();return}g.on=1}
  if(e.cancelable)e.preventDefault();e.stopPropagation();g.d=Math.min(0,Y);if(!calm())g.o.z.style.transform=`translateY(${g.d}px)`},{passive:false,capture:true});
 const lache=ok=>{const q=g;g=null;if(!q||!q.on)return;if(ok&&q.T==T&&(q.d<-60||q.d<-34&&Date.now()-q.t<220))return enVa(q.o,q.d);q.o.z.style.transform='';an(q.o.z,[{transform:`translateY(${q.d}px)`},{transform:'none'}],{duration:180})};
 addEventListener('touchend',()=>lache(1),true);addEventListener('touchcancel',()=>lache(0),true);
 /* molette et clavier : seulement quand c'est fini, jamais pour passer */
 addEventListener('wheel',e=>{const n=Date.now(),neuf=n-w0>250;w0=n;if(e.deltaY<30||!neuf||n<lock||!e.target.closest||!e.target.closest('#play .side,#fin'))return;const o=enSuiv();if(!o||!o.b||!bas(o.s))return;lock=n+800;enVa(o,0)},{passive:true});
 addEventListener('keydown',e=>{if(e.key!='PageDown'||e.target.closest&&e.target.closest('input,textarea,select'))return;const o=enSuiv();if(!o||!o.b||!bas(o.s))return;e.preventDefault();enVa(o,0)})})();
