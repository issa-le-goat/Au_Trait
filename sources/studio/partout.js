/* ==== partout : le meme entete que l'accueil, une action, des tuiles ==== */
/* la piece de l'entete : le dessin de l'accueil, posee sur le bord du damier */
const pcTop=k=>`<svg class="art pct${k=='N'?' pcn':''}" viewBox="${k=='N'?'18 -14 214 322':'50 -14 182 322'}" aria-hidden="true"><g class="cvf" stroke-linecap="round" stroke-linejoin="round">${cvPl(CVD[k])}</g></svg>`;
const rcT=(L,n='')=>`<div class="rct"${n?` role="group" aria-label="${n}"`:''}>${L.map(k=>`<button data-go="${RAC[k][3]||k}">${rcI(k)}<span><b>${RAC[k][0]}</b><small>${RAC[k][2]()}</small></span></button>`).join('')}</div>`,
rcG=(go,p,t,x='')=>`<button class="act rcg" data-go="${go}"${x}><small>${p}</small><b>${t}</b></button>`;
Object.assign(RAC,{
defier:['Défier un ami','<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',()=>'Envoie une position'],
'mon-bot':['Mon bot','<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4M9 13v2M15 13v2M2 13v3M22 13v3"/><circle cx="12" cy="3" r="1"/>',()=>P.bot?P.bot.n?esc(P.bot.n):'Le modifier':'À créer'],
pas:['Les pièces','<circle cx="12" cy="7" r="4"/><path d="M8 11h8M10 11c0 4-1.500 5.500-3 8h10c-1.500-2.500-3-4-3-8M5 21.500h14"/>',()=>ppFini()?'Terminé':'Six leçons'],
progres:['Mes progrès','<path d="M4 4v16h16M8 15l4-4 3 3 5-6"/>',()=>'Ce que tu retiens'],
serie:['Ma série','<path d="M5 4h3.500v2.500h2V4h3v2.500h2V4H19v6l-2 1.500v6l1.500 1.500v2h-13v-2L7 17.500v-6L5 10z"/>',()=>{const n=P.ser?serE().n:0;return n?serS(n):'Pas commencée'}],
sets:['Mes sets','<rect x="3.500" y="3.500" width="17" height="17" rx="3"/><path d="M12 3.500v17M3.500 12h17"/>',()=>`${lvOf(P.xp)} sur ${SETS.length}`],
couleurs:['Mes couleurs','<path d="M12 3a9 9 0 1 0 0 18c1.500 0 2-1 1.500-2.200-.6-1.500.4-2.800 2-2.800H18a3 3 0 0 0 3-3c0-5.500-4-10-9-10z"/><path d="M7.500 12h.01M10 7.500h.01M15 7.500h.01"/>',()=>okT(P.th)?'Sur mesure':(THS.find(x=>x[0]==P.th)||THS[0])[1]]});
/* les boutons de l'entete descendent sous le damier ; un titre trop long rapetisse au lieu de toucher la piece */
function tpRange(){const H=$('#list .top');if(!H)return;const p=H.querySelector('h1+p');
 if(p&&!H.classList.contains('home')){const L=[];for(let e=p.nextElementSibling;e;e=e.nextElementSibling)if(!e.matches('.xpb'))L.push(e);if(L.length){const d=document.createElement('div');d.className='acts';d.append(...L);let b=H.nextElementSibling;const i=b&&b.matches('.g')&&b.firstElementChild&&b.firstElementChild.matches('.in')?b.firstElementChild:null;if(i)i.prepend(d);else{b=document.createElement('div');b.className='g';b.innerHTML='<div class="in"></div>';b.firstChild.append(d);H.after(b)}}}
 tpTaille()}
function tpTaille(){const h=$('#list .top h1');if(!h||h.closest('.home'))return;h.style.fontSize='';const w=h.clientWidth,k=h.scrollWidth;if(k>w+1)h.style.fontSize=Math.max(24,Math.floor(parseFloat(getComputedStyle(h).fontSize)*w/k*.99))+'px'}
document.fonts&&document.fonts.ready.then(tpTaille);addEventListener('resize',tpTaille);
/* ---- effet ressort en bout de page. Il finit toujours a zero : deuxieme doigt, page qui change, appli quittee */
(()=>{if(calm())return;document.documentElement.style.overscrollBehaviorY='none';
 const S=document.scrollingElement,rub=(d,m)=>m*(1-1/(d*.55/m+1));let t=null,y0=0,x0=0,off=0,wt=0,lib=0;
 const cible=n=>{const p=n.closest&&n.closest('#panel');if(p)return{s:p,el:p};if($('#list').hidden||n.closest&&n.closest('.unl,#intro,#tabs,.chips,input,#sheet,#hold'))return null;return{s:S,el:$('#list')}},
 bout=(s,d)=>{const h=s==S?innerHeight:s.clientHeight;return d>0?s.scrollTop>=s.scrollHeight-h-1:s.scrollTop<=0},
 pose=(o,v)=>{off=v;o.el.style.transform=v?`translateY(${v}px)`:''},
 lache=o=>{const v=off;pose(o,0);t=null;if(Math.abs(v)<1||!o.el.animate)return;lib=Date.now();o.el.animate([{transform:`translateY(${v}px)`},{transform:'none'}],{duration:420,easing:'cubic-bezier(.22,.9,.3,1)'})};
 window.rbZero=()=>{clearTimeout(wt);off=0;t=null;for(const e of[$('#list'),$('#panel')])if(e&&!document.body.classList.contains('dw'))e.style.transform=''};
 addEventListener('touchstart',e=>{if(t&&off){lache(t);return}t=e.touches.length==1&&!document.body.classList.contains('dw')?cible(e.target):null;y0=e.touches[0].clientY;x0=e.touches[0].clientX},{passive:true});
 addEventListener('touchmove',e=>{if(!t)return;if(A.hz||e.touches.length>1){if(off)lache(t);t=null;return}const y=e.touches[0].clientY,d=y0-y;if(!off){if(Math.abs(e.touches[0].clientX-x0)>Math.abs(d)&&Math.abs(d)<14)return;if(Math.abs(d)<2||!bout(t.s,d)){y0=y;return}}else if(Math.sign(d)!=-Math.sign(off)){pose(t,0);y0=y;return}if(e.cancelable)e.preventDefault();pose(t,-Math.sign(d)*rub(Math.abs(d),innerHeight*.4))},{passive:false});
 const fin=()=>{if(t&&off)lache(t);t=null};addEventListener('touchend',fin);addEventListener('touchcancel',fin);addEventListener('blur',()=>rbZero());document.addEventListener('visibilitychange',()=>rbZero());
 /* l'elan : la page arrive en butee avec de la vitesse */
 let ls=0,lt=0;addEventListener('scroll',()=>{const n=performance.now(),k=S.scrollTop,v=n-lt<90?(k-ls)/Math.max(8,n-lt):0;ls=k;lt=n;if(off||t||Date.now()-lib<700||Math.abs(v)<.8||!bout(S,v)||$('#list').hidden||A.jump||A.sautS>Date.now()-900)return;lib=Date.now();$('#list').animate([{transform:'none'},{transform:`translateY(${-Math.sign(v)*Math.min(46,Math.abs(v)*16)}px)`,offset:.3,easing:'cubic-bezier(.3,0,.2,1)'},{transform:'none'}],{duration:480,easing:'ease-out'})},{passive:true});
 addEventListener('wheel',e=>{if(document.body.classList.contains('dw')||Math.abs(e.deltaY)<4||Date.now()-lib<450)return;const o=cible(e.target);if(!o||!bout(o.s,e.deltaY))return;const v=off-e.deltaY*.3;pose(o,Math.sign(v)*rub(Math.min(240,Math.abs(v)),180));clearTimeout(wt);wt=setTimeout(()=>lache(o),70)},{passive:true})})();

