/* ==== sons : de vrais enregistrements (voir la liste dans le README) ==== */
function Son(x,vol,BK){
 const cp=x.createDynamicsCompressor(),out=x.createGain(),wet=x.createGain(),cv=x.createConvolver(),dern={};
 cp.threshold.value=-8;cp.knee.value=6;cp.ratio.value=8;cp.attack.value=.003;cp.release.value=.12;out.gain.value=vol*.86;
 /* petite piece en bois, tres courte */
 const N=x.sampleRate*.5|0,ir=x.createBuffer(2,N,x.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let y=0;for(let i=0;i<N;i++){const u=i/N;y+=(Math.random()*2-1-y)*(.4-.3*u);d[i]=y*(1-u)**5}}
 cv.buffer=ir;wet.connect(cv);cv.connect(cp);cp.connect(out);out.connect(x.destination);
 /* hauteur au hasard, en demi-tons, jamais proche de la precedente */
 let J=1,av=0;const sort=(v=1.6)=>{let n,k=0;do n=(Math.random()*2-1)*v;while(Math.abs(n-av)<v*.3&&++k<9);av=n;J=2**(n/12)};
 /* un enregistrement : jamais deux fois de suite le meme */
 const j=(k,t,g=1,p=1,o={})=>{const L=BK[k];if(!L||!L.length)return;let i=Math.random()*L.length|0;if(L.length>1&&i==dern[k])i=(i+1)%L.length;dern[k]=i;const s=x.createBufferSource(),e=x.createGain(),b=L[i];s.buffer=b.b;s.playbackRate.value=p*J*(.985+Math.random()*.03);e.gain.value=g*(.9+Math.random()*.2);let n=s;if(o.lp||o.hp){const f=x.createBiquadFilter();f.type=o.lp?'lowpass':'highpass';f.frequency.value=o.lp||o.hp;s.connect(f);n=f}n.connect(e);let q=e;if(o.pn&&x.createStereoPanner){q=x.createStereoPanner();q.pan.value=o.pn;e.connect(q)}q.connect(cp);if(o.rv){const r=x.createGain();r.gain.value=o.rv;q.connect(r);r.connect(wet)}s.start(t,b.o)};
 return{x,out,
  move(t,me=1){sort();const p=me?1:.9;j('coup',t,me?1.55:1.2,p);j('bois',t,.3,p*.95,{lp:1100})},
  prise(t,me=1){sort();const p=me?1:.9;j('prise',t,1.4,p);j('bois',t+.004,.5,p*1.05);j('planche',t+.05,.45,p*1.1)},
  roque(t){sort(1);j('roque',t,.85);j('bois',t+.005,.16,1,{lp:900})},
  echec(t){sort(1);j('coup',t,1.5,.94);j('bois',t,.5,1.05);j('planche',t,.45,1.15);j('metal',t+.004,.62,1.3,{rv:.4})},
  promo(t){sort(1);j('coup',t,1);j('livre',t+.11,.5,1.15);j('loquet',t+.2,.5,1.05,{rv:.4});j('bois',t+.2,.5,1.2)},
  /* bon coup au milieu d'une suite : petit declic, un peu plus tendu a chaque fois */
  pas(t,n=0){sort(.5);const p=1+Math.min(n,9)*.03;j('loquet',t+.05,.26,p);j('jeton',t+.05,.2,p*.9);j('bois',t+.05,.22,p*1.3)},
  non(t){sort(1);j('planche',t,.75,.78,{lp:800});j('grave',t,.4,1.2);j('planche',t+.13,.6,.66,{lp:600})},
  /* LE mat : la piece claque, l'air se vide, le roi s'ecrase, rebondit, et tout se verrouille */
  mat(t,h=.9){sort(.7);const i=t+h;j('coup',t,1.1,.84);j('boisl',t,.7,.95);j('planche',t,.6,.9);j('metal',t,.25,1.1);
   if(h>.5)j('aspire',i-.5,.5,1/J*1.1,{hp:180,rv:.3});
   j('grave',i,1.1,.85,{rv:.3});j('sourd',i,.9,.9);j('boisl',i,1,.76);j('planche',i,1.1,.8,{rv:.6});j('metal',i,.85,.82,{rv:.6});j('livre',i,.9,.72,{rv:.4});j('plaque',i+.004,.45,.8,{rv:.7});
   j('coup',i+.105,.6,.74,{rv:.4});j('coup',i+.19,.36,.8,{rv:.4});j('coup',i+.245,.2,.86,{rv:.4});
   const c=i+.43;j('loquet',c,.95,.86,{rv:.7});j('bois',c,.95,1.12,{rv:.5});j('metal',c,.6,1.18,{rv:.5});j('livre',c+.004,.6,1);j('grave',c,.55,1.25);j('jeton',c+.055,.3,.9,{rv:.8})},
  /* mat subi : pareil, sans le verrou, etouffe */
  perdu(t,h=.9){sort(.7);const i=t+h;j('coup',t,1,.8);j('boisl',t,.6,.9);j('grave',i,1,.72);j('sourd',i,.9,.8);j('planche',i,1,.62,{lp:900,rv:.5});j('livre',i,.5,.6,{lp:1200});j('coup',i+.12,.4,.62,{lp:1500});j('coup',i+.22,.2,.66,{lp:1300})},
  nul(t){sort(1);j('livre',t+.04,.7,.85);j('coup',t+.2,.5,.8)},
  /* casse-tete resolu : tk-CLAC. s = reussites d'affilee, un peu plus tendu a chaque fois */
  ok(t,s=0){sort(.5);const k=1+Math.min(s,6)*.03,c=t+.095;j('coup',t,.65,1.12*k);j('jeton',t,.22,.95*k);
   j('bois',c,1.05,1.16*k,{rv:.35});j('metal',c,.72,1.22*k,{rv:.35});j('loquet',c,.72,.98*k,{rv:.6});j('livre',c+.003,.75,1.12*k);j('grave',c,.75,1.2);j('planche',c,.5,1.15*k);j('pile',c+.085,.3,1.05*k,{rv:.7})},
  /* ouverture finie : trois pieces posees, puis la boite se ferme. p = sans faute, de memoire */
  ouv(t,p){sort(.5);[0,.095,.18].forEach((d,n)=>j('coup',t+d,.55+n*.14,.92+n*.1,{pn:(n-1)*.35}));const c=t+.3;
   j('livre',c,1,.88,{rv:.4});j('bois',c,1,.98,{rv:.4});j('planche',c,.8,.95);j('grave',c,.8,1.05);j('metal',c,.5,1);j('loquet',c+.05,.7,.92,{rv:.6});
   if(p){const u=t+.68;j('aspire',u-.32,.3,1.6,{hp:250});j('grave',u,1.1,.88,{rv:.3});j('sourd',u,.8);j('boisl',u,1,.85);j('bois',u,1,1.02,{rv:.5});j('metal',u,.9,.95,{rv:.6});j('livre',u,.8,.85);j('loquet',u+.004,.9,.84,{rv:.7});j('pluie',u+.09,.42,1,{pn:-.3,rv:.6});j('pile',u+.2,.3,1.1,{pn:.35,rv:.6})}},
  secoue(t,i=0){sort(1);const g=.6+i*.18;j('planche',t,g,.85+i*.07);j('bois',t,g*.6,.8+i*.06);j('des',t+.02,g*.7,.95+i*.08,{pn:i%2?.25:-.25});j('coup',t+.09,g*.4,1.1)},
  ouvre(t){sort(.6);j('verrou',t,.7,1,{rv:.4});j('loquet',t+.09,.95,.9,{rv:.5});j('bois',t+.09,.8,1.1);j('porte',t+.12,.75,1.05,{rv:.4});j('grince',t+.13,.22,1.1);j('planche',t+.5,.7,.9,{rv:.4});j('grave',t+.5,.5,1)},
  tic(t,p=0){sort(.5);j('jeton',t,.42,.9+p*.18);j('bois',t,.24,1.5+p*.25)},
  trouve(t,r=0){sort(.4);j('grave',t,1.05,.95-r*.04,{rv:.3});j('bois',t,1.05,1.05,{rv:.4});j('metal',t,.85,1-r*.03,{rv:.5});j('loquet',t,.8,.92,{rv:.6});j('livre',t,.8,.95);if(r)j('boisl',t,.9,.85);if(r>1){j('sourd',t,1,.85);j('plaque',t,.55,.85,{rv:.8})}for(let n=0;n<=r+1;n++)j(n%2?'pile':'pluie',t+.1+n*.13,.42-n*.04,.95+n*.05,{pn:n%2?.45:-.45,rv:.6})},
  clic(t,p=1){sort(1.2);j('clic',t,.2,p);j('coup',t,.1,1.5*p)}}}
/* les enregistrements arrivent apres l'affichage, et sont lus au premier geste */
let SB=null,SK=null;const sLoad=()=>SB||(SB=fetch('sons.json').then(r=>{if(!r.ok)throw 0;return r.json()}).catch(()=>{SB=null;return null}));
async function sBank(x){const J=await sLoad();if(!J)return null;const o={};await Promise.all(Object.keys(J).map(async k=>{o[k]=(await Promise.all(J[k].map(async t=>{try{const s=atob(t),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);const b=await new Promise((y,n)=>{const p=x.decodeAudioData(a.buffer,y,n);if(p&&p.then)p.then(y,n)}),d=b.getChannelData(0);let m=0,q=0;for(const v of d)m=Math.max(m,Math.abs(v));/* saute le silence ajoute par le format */if(k!='aspire')while(q<d.length&&Math.abs(d[q])<m*.05)q++;return{b,o:Math.max(0,q/b.sampleRate-.002)}}catch(e){return null}}))).filter(Boolean)}));return o}
setTimeout(()=>{if(VOL)sLoad()},2500);
let VOL=.7,SX=null,SE=null,sTm=0;try{const v=localStorage.getItem('son');if(v!==null&&isFinite(v))VOL=Math.max(0,Math.min(1,+v))}catch(e){}
function sWake(){if(!VOL)return;try{if(!SX){const C=window.AudioContext||window.webkitAudioContext;if(!C)return;SX=new C({latencyHint:'interactive'});const X=SX;sBank(X).then(b=>{if(b)SE=Son(X,VOL**1.4,b);else throw 0}).catch(()=>{SX=null;X.close&&X.close()})}if(SX.state!='running')SX.resume().catch(()=>{});clearTimeout(sTm);sTm=setTimeout(()=>{if(SX&&SX.state=='running')SX.suspend().catch(()=>{})},25000)}catch(e){}}
/* retard en secondes, puis les reglages du son */
function snd(k,dl=0,...a){if(!VOL||!SE||document.hidden)return;try{if(SX.state!='running'){SX.resume().catch(()=>{});if(SX.state=='suspended'&&SX.currentTime==0&&!navigator.userActivation?.hasBeenActive)return}SE[k](SX.currentTime+.012+dl,...a)}catch(e){}}
function setVol(v){VOL=v;try{localStorage.setItem('son',v)}catch(e){}if(SE)SE.out.gain.setTargetAtTime(v**1.4*.86,SX.currentTime,.02);sWake()}
const buzz=p=>{try{if(VOL&&!calm()&&navigator.vibrate)navigator.vibrate(p)}catch(e){}};
addEventListener('pointerdown',sWake,{capture:true,passive:true});addEventListener('keydown',sWake,{capture:true});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&SX&&SX.state=='running')SX.suspend().catch(()=>{})});
addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button,[data-go]');if(!b||b.disabled||b.closest('#board,.mu'))return;const t=b.dataset.tab;snd('clic',0,t!=null?1+t*.09:b.matches('.pri,.act')?.82:1)},{capture:true});
/* le bon son pour le coup qu'on vient de voir : a = pieces avant, w = pieces apres */
function sMove(g,l,a,w){if(!l||!a[l.from]||!w[l.to]||w[l.from]||a[l.from][0]!=w[l.to][0]||(a[l.to]||'')==w[l.to])return;
 const c=w[l.to][0],me=c==(B.flip?'b':'w'),k=a[l.from][1],dx=Math.abs(xy(l.from)[0]-xy(l.to)[0]);
 if(g.in_checkmate()){snd(me?'mat':'perdu',0,calm()?.3:.9);if(!calm())setTimeout(()=>buzz(me?[45,60,18,40,12]:60),900);A.mt=Date.now();return}
 if(k!=w[l.to][1])return snd('promo');if(k=='K'&&dx==2)return snd('roque');if(g.in_check())return snd('echec');
 snd(a[l.to]||(k=='P'&&dx)?'prise':'move',0,me?1:0)}
/* une reussite s'affiche : ouverture, probleme, lecon, gaffe corrigee */
function sWin(){if(B.g&&B.g.in_checkmate()){A.st=(A.st||0)+1;return}const o=/^#o-/.test(location.hash),p=o&&/Sans faute/.test($('#panel').textContent);if(o)snd('ouv',.14,p?1:0);else{snd('ok',.14,A.st||0);A.st=(A.st||0)+1}buzz(p?[25,40,25,40,50]:[20,30,30])}
const sicon=()=>`<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>${VOL?'<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>':'<path d="M16 9.500l5 5M21 9.500l-5 5"/>'}</svg>`;
const sSet=()=>`<h2 class="sec">Sons</h2><div class="vol"><button id="snm" class="mu" aria-pressed="${!VOL}" aria-label="Couper le son">${sicon()}</button><label for="snv" class="vh">Volume</label><input type="range" id="snv" min="0" max="100" value="${Math.round(VOL*100)}"></div><div class="chips mu" id="sne">${[['mat','Le mat'],['ok','Un problème'],['ouv','Une ouverture'],['prise','Une prise']].map(([k,t])=>`<button data-k="${k}">${t}</button>`).join('')}</div><p class="foot">Pièces enregistrées par <a href="https://github.com/shaack/chess-console" target="_blank" rel="noopener">Stefan Haack</a> (<a href="https://creativecommons.org/licenses/by/4.0/deed.fr" target="_blank" rel="noopener">CC BY 4.0</a>, sons retouchés). Autres sons : <a href="https://kenney.nl" target="_blank" rel="noopener">Kenney</a> (CC0).</p>`;
function sBind(){let bk=VOL||.7;const up=()=>{$('#snm').innerHTML=sicon();$('#snm').setAttribute('aria-pressed',!VOL);$('#snv').value=Math.round(VOL*100)};$('#snv').oninput=e=>{setVol(e.target.value/100);if(VOL)bk=VOL;$('#snm').innerHTML=sicon()};$('#snv').onchange=()=>{sWake();snd('pas',.03,2)};$('#snm').onclick=()=>{setVol(VOL?0:bk);up();snd('pas',.05,4)};$('#sne').onclick=e=>{const b=e.target.closest('[data-k]');if(!b)return;if(!VOL){setVol(bk);up()}snd(b.dataset.k,.05,...(b.dataset.k=='ouv'?[1]:b.dataset.k=='mat'?[.9]:b.dataset.k=='ok'?[2]:[]))}}

/* ==== coffret : le nouveau set est dedans ==== */
const RCO=['#dfe5eb','#5e94ff','#b58cff','#ffd23f'],rn=i=>i<15?0:i<30?1:i<43?2:3;
const cofS=()=>{let q='';for(let r=0;r<3;r++)for(let c=0;c<8;c++)if((r+c)%2){const y=[34,48,64,82],X=(k,j)=>(46-j*9.3)+k*(148+j*18.6)/8;q+=`<path d="M${X(c,r)} ${y[r]}L${X(c+1,r)} ${y[r]}L${X(c+1,r+1)} ${y[r+1]}L${X(c,r+1)} ${y[r+1]}z"/>`}
 return`<svg viewBox="0 -40 240 260" aria-hidden="true"><defs><linearGradient id="cfg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".25" style="stop-color:var(--rc)"/><stop offset="1" style="stop-color:var(--rc);stop-opacity:0"/></linearGradient></defs><path class="cfr" d="M40 100L-30 -40H270L200 100z"/><g class="cfb"><path d="M18 96H222V176a14 14 0 0 1-14 14H32a14 14 0 0 1-14-14z" fill="var(--z2)" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="M18 118H222" stroke="#fff" stroke-width="2.500" opacity=".35"/><use href="#lK" x="103" y="122" width="34" height="58" style="--lf:#fff;--ls:var(--z2)"/></g><g class="cfl"><path d="M46 34H194L222 82V100H18V82z" fill="var(--z1)" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><g fill="var(--za)">${q}</g><path d="M46 34H194L222 82V100H18V82zM18 82H222" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><rect x="106" y="88" width="28" height="22" rx="6" fill="var(--za)" stroke="#fff" stroke-width="4"/></g></svg>`};
function unlock(a,b){document.querySelector('.unl')?.remove();const i=b-1,r=rn(i),n=b-a,bf=document.activeElement,e=document.createElement('div');let st=0,raf=0;e.className='unl cof';e.style.setProperty('--rc',RCO[r]);e.setAttribute('role','dialog');e.setAttribute('aria-modal','true');e.setAttribute('aria-label','Nouveau coffret');
 e.innerHTML=`<section><h2>Niveau ${b}</h2><p>Tu as gagné un coffret.</p><button class="cfo mu" aria-label="Ouvrir le coffret">${cofS()}</button><p class="cft">Touche-le pour l'ouvrir</p></section>`;document.body.append(e);
 const S=e.firstChild,O=S.querySelector('.cfo'),bye=()=>{cancelAnimationFrame(raf);st=9;e.remove();if(bf&&bf.isConnected)bf.focus({preventScroll:true})},aft=(f,ms)=>setTimeout(()=>e.isConnected&&f(),ms);
 an(S,[{opacity:0},{opacity:1}],{duration:200});an(O,[{transform:'translateY(-70vh) scale(.9,1.12)'},{transform:'translateY(0) scale(1.12,.84)',offset:.62,easing:'ease-out'},{transform:'translateY(-14px) scale(.97,1.04)',offset:.8},{transform:'none'}],{duration:620,easing:'cubic-bezier(.5,0,.9,.6)'});snd('secoue',calm()?0:.38,1);O.focus({preventScroll:true});
 const idle=an(O,[{transform:'none'},{transform:'none',offset:.78},{transform:'rotate(-3deg)',offset:.83},{transform:'rotate(3deg)',offset:.89},{transform:'rotate(-2deg)',offset:.94},{transform:'none'}],{duration:2200,delay:900,iterations:Infinity});
 const bits=k=>{if(calm())return;for(let j=0;j<k;j++){const z=5+Math.random()*9,t=Math.PI*2*j/k+Math.random()*.5,d=90+Math.random()*170,p=document.createElement('i');p.className='cfp';p.style.cssText=`width:${z}px;height:${z}px;background:${[RCO[r],'#fff','var(--za)'][j%3]}`;e.append(p);const m=an(p,[{transform:'translate(-50%,-50%)',opacity:1},{transform:`translate(${Math.cos(t)*d}px,${Math.sin(t)*d}px) rotate(200deg)`,opacity:1,offset:.6},{transform:`translate(${Math.cos(t)*d*1.15}px,${Math.sin(t)*d*1.1+90}px) rotate(330deg)`,opacity:0}],{duration:1100+Math.random()*400,fill:'both'});m.onfinish=()=>p.remove()}};
 function end(){if(st>=4)return;cancelAnimationFrame(raf);st=4;snd('trouve',0,r);buzz([30,40,60]);
  S.innerHTML=`<h2>${SETS[i][0]}</h2><p class="cfn"><b>${rar(b)}</b>${n>1?` et ${n-1} autre${n>2?'s':''} set${n>2?'s':''}`:''}</p><div class="cfw">${pv(i)}</div><div class="two"><button data-x="0">Plus tard</button><button data-x="1" class="pri">Équiper</button></div>`;
  an(S.querySelector('.cfw'),[{transform:'scale(.62)'},{transform:'scale(1.12)',offset:.45},{transform:'scale(.96)',offset:.72},{transform:'none'}],{duration:520});for(const q of S.querySelectorAll('h2,.cfn,.two'))an(q,[{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:320,delay:160,fill:'backwards'});bits(20+r*10);e.setAttribute('aria-label','Set gagné : '+SETS[i][0]);S.querySelector('.pri').focus({preventScroll:true})}
 function reel(){st=3;const K=21,W=136,L=[];while(L.length<K+3){const c=Math.random()*SETS.length|0;if(c!=i&&c!=L[L.length-1]&&c!=L[L.length-2])L.push(c)}L[K]=i;
  S.innerHTML=`<h2>Alors, lequel ?</h2><p class="cft">Touche l'écran pour passer</p><div class="cfz"><div class="cfx">${L.map(c=>`<span style="--rc:${RCO[rn(c)]}">${pv(c)}</span>`).join('')}</div></div>`;const X=S.querySelector('.cfx'),t0=performance.now(),D=3500,x0=1.4,x1=K+(Math.random()*.5-.25);let k=-1;
  const go2=t=>{if(st!=3||!e.isConnected)return;const u=Math.min(1,(t-t0)/D),p=x0+(x1-x0)*(1-(1-u)**3.6),f=Math.round(p);X.style.transform=`translate3d(${-(p+.5)*W}px,0,0)`;if(f!=k){if(k>=0)snd('tic',0,u);k=f}if(u<1)raf=requestAnimationFrame(go2);else aft(end,320)};go2(t0);an(S.querySelector('.cfz'),[{transform:'scaleX(.1)',opacity:0},{transform:'none',opacity:1}],{duration:260})}
 function open(){st=1;if(idle)idle.cancel();S.querySelector('.cft').textContent='';if(calm())return end();
  [0,1,2].forEach(j=>aft(()=>{snd('secoue',0,j);buzz(12+j*8);const d=5+j*4;an(O,[0,-d,d,-d*.7,d*.5,0].map(v=>({transform:`rotate(${v}deg) scale(${1+j*.04})`})),{duration:210})},j*250));
  aft(()=>{st=2;snd('ouvre');e.classList.add('op');an(S.querySelector('.cfl'),[{transform:'none'},{transform:'translateY(8px) scaleY(.9)',offset:.15},{transform:'translate(26px,-190px) rotate(38deg)',opacity:0}],{duration:560,fill:'forwards',easing:'ease-out'});an(S.querySelector('.cfr'),[{opacity:0,transform:'scaleY(.2)'},{opacity:.85,transform:'none',offset:.4},{opacity:.6}],{duration:560,fill:'forwards'});bits(16);aft(()=>an(O,[{transform:'none',opacity:1},{transform:'scale(1.5)',opacity:0}],{duration:200,fill:'forwards'}),420);aft(reel,600)},800)}
 e.onclick=v=>{const t=v.target.closest('button');if(st==0){if(t)open();return}if(st==3)return end();if(st!=4)return;if(!t)return;if(t.dataset.x=='1'){wear(i);save();if($('#board'))B.redo();else route()}bye()};
 e.onkeydown=v=>{if(v.key=='Escape'){if(st<4&&st)end();else bye()}else if(v.key=='Tab'){const q=[...S.querySelectorAll('button')];if(!q.length)return v.preventDefault();const f=q.indexOf(document.activeElement);v.preventDefault();q[(f+(v.shiftKey?q.length-1:1))%q.length].focus()}}}
