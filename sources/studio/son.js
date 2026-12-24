/* ==== sons : tout est fabrique ici, sans aucun fichier ==== */
const HZ=n=>440*2**((n-69)/12),PEN=[0,2,4,7,9,12,14,16,19,21,24];
function Son(x,vol){
 const cp=x.createDynamicsCompressor(),out=x.createGain(),wet=x.createGain(),cv=x.createConvolver();
 cp.threshold.value=-9;cp.knee.value=8;cp.ratio.value=7;cp.attack.value=.002;cp.release.value=.16;out.gain.value=vol;
 /* petite salle : echo doux de 1,7 s */
 const N=x.sampleRate*1.7|0,ir=x.createBuffer(2,N,x.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let y=0;for(let i=0;i<N;i++){const u=i/N;y+=(Math.random()*2-1-y)*(.55-.42*u);d[i]=y*(1-u)**3.2*(i<900?i/900:1)}}
 cv.buffer=ir;wet.gain.value=.9;wet.connect(cv);cv.connect(cp);cp.connect(out);out.connect(x.destination);
 const nb=x.createBuffer(1,x.sampleRate,x.sampleRate);{const d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
 const env=(t,d,g,a,rv,pn)=>{const e=x.createGain();e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(g,t+a);e.gain.exponentialRampToValueAtTime(.0004,t+a+d);let o=e;if(pn&&x.createStereoPanner){o=x.createStereoPanner();o.pan.value=pn;e.connect(o)}o.connect(cp);if(rv){const r=x.createGain();r.gain.value=rv;o.connect(r);r.connect(wet)}return e};
 const tone=(t,f,d,g,o={})=>{const s=x.createOscillator(),a=o.a||.003;s.type=o.w||'sine';s.frequency.setValueAtTime(f,t);if(o.to)s.frequency.exponentialRampToValueAtTime(o.to,t+(o.td||d));if(o.dt)s.detune.value=o.dt;const e=env(t,d,g,a,o.rv,o.pn);if(o.lp){const l=x.createBiquadFilter();l.type='lowpass';l.frequency.value=o.lp;s.connect(l);l.connect(e)}else s.connect(e);s.start(t);s.stop(t+a+d+.03)};
 const noise=(t,f,q,d,g,o={})=>{const s=x.createBufferSource(),b=x.createBiquadFilter(),a=o.a||.001;s.buffer=nb;s.loop=true;b.type=o.w||'bandpass';b.frequency.setValueAtTime(f,t);if(o.to)b.frequency.exponentialRampToValueAtTime(o.to,t+a+d);b.Q.value=q;s.connect(b);b.connect(env(t,d,g,a,o.rv,o.pn));s.start(t,Math.random()*.8);s.stop(t+a+d+.03)};
 /* bois plein, piece lestee */
 const wood=(t,g=1,p=1)=>{noise(t,2300*p,.9,.02,.85*g);noise(t,900*p,1.6,.045,.8*g);tone(t,410*p,.085,.62*g);tone(t,985*p,.045,.32*g);tone(t,1720*p,.024,.15*g);tone(t,205*p,.1,.5*g,{to:130*p})};
 /* lame de verre et de bois, entre marimba et celesta */
 const bell=(t,n,g=.2,d=.9,pn=0)=>{const f=HZ(n);tone(t,f,d,g,{rv:.45,pn});tone(t,f*2,d*.55,g*.2,{rv:.4,pn});tone(t,f*3.93,d*.2,g*.24,{pn});if(f*9.2<15000)tone(t,f*9.2,.035,g*.12)};
 const boom=(t,g=1,f=96,d=.5)=>{tone(t,f,d,.85*g,{to:f*.38,td:d*.6});tone(t,f*3,d*.34,.34*g,{to:f*1.3,w:'triangle'});noise(t,420,.6,.09,.5*g,{w:'lowpass'})};
 const pad=(t,L,d,g,lp=1700)=>L.forEach((n,i)=>{const p=(i%2?.35:-.35);tone(t,HZ(n),d,g,{w:'sawtooth',a:.05,lp,dt:5,rv:.5,pn:p});tone(t,HZ(n),d,g*.8,{w:'triangle',a:.03,dt:-6,rv:.4,pn:-p})});
 const spark=(t,n,d,g,b=84)=>{for(let i=0;i<n;i++)tone(t+d*(i/n)**1.3+Math.random()*.03,HZ(b+PEN[Math.random()*8|0]),.22,g*(1-i/n*.7),{rv:.8,pn:Math.random()*1.6-.8})};
 return{x,out,
  /* coups */
  move(t,me=1){wood(t,me?.85:.68,(me?1:.86)*(.97+Math.random()*.06))},
  prise(t,me=1){const p=me?1:.88;wood(t,1,1.12*p);wood(t+.052,1,.76*p);noise(t+.03,3200,.7,.07,.2);tone(t+.05,170*p,.12,.3,{to:88})},
  roque(t){wood(t,.75,1.04);wood(t+.13,.9,.9)},
  echec(t){wood(t,.95,1);bell(t+.02,81,.13,.35);bell(t+.1,86,.15,.55)},
  promo(t){wood(t,.8,1);[72,76,79,84,88].forEach((n,i)=>bell(t+.05+i*.05,n,.13,.6,(i-2)*.2))},
  /* bon coup au milieu d'une suite : la note monte a chaque fois */
  pas(t,n=0){const k=PEN[n%PEN.length];bell(t+.03,72+k,.15,.5);tone(t+.03,HZ(60+k),.22,.07,{w:'triangle'})},
  non(t){noise(t,260,.8,.07,.34,{w:'lowpass'});tone(t,196,.15,.2,{w:'triangle',to:176});tone(t+.12,147,.24,.24,{w:'triangle',to:131})},
  /* LE mat : la piece claque, tout se tend, le roi tombe, tout s'ouvre */
  mat(t,h=.9){wood(t,1.15,.84);boom(t,.62,92,.32);
   if(h>.5){noise(t+.06,350,1.3,.05,.17,{a:h-.1,to:5200,rv:.25});tone(t+.05,HZ(55),.05,.1,{a:h-.08,to:HZ(67),td:h,w:'triangle'});tone(t+.05,HZ(62),.05,.06,{a:h-.08,to:HZ(74),td:h,w:'triangle'})}
   const i=t+h;boom(i,1.05,82,1);wood(i,1.2,.6);noise(i,5200,.4,.5,.07,{w:'highpass',rv:.6});wood(i+.1,.42,.72);wood(i+.185,.2,.78);
   pad(i+.015,[36,48,55,60,64,67],2.5,.05);[72,76,79,84,88,91,96].forEach((n,j)=>bell(i+.05+j*.068,n,.21-j*.012,1.5,(j%2?.4:-.4)));
   pad(i+.62,[62,71,74],1.9,.022,2600);bell(i+.62,98,.12,1.9);bell(i+.62,91,.1,1.7);spark(i+.5,16,1.5,.045)},
  /* mat subi : meme claque, mais tout se ferme */
  perdu(t,h=.9){wood(t,1.1,.8);boom(t,.6,88,.32);const i=t+h;boom(i,.8,70,.9);wood(i,1.05,.56);wood(i+.1,.35,.68);pad(i,[36,43,51,55],1.7,.04,700);[67,63,60].forEach((n,j)=>bell(i+.12+j*.2,n,.13,1.2))},
  nul(t){bell(t+.05,67,.14,.8);bell(t+.24,67,.1,1)},
  /* casse-tete resolu : s = nombre de reussites d'affilee */
  ok(t,s=0){const k=[0,1,2,3,5,7][Math.min(5,s)];tone(t,260,.07,.3,{to:950,td:.06});boom(t+.04,.42,120,.22);[60,67,72,76,79,84].forEach((n,j)=>bell(t+.04+j*.052,n+k,.2,1.15,(j%2?.3:-.3)));bell(t+.4,88+k,.17,1.5);bell(t+.4,91+k,.12,1.5);pad(t+.05,[48+k,55+k,64+k],1.1,.034,1500);spark(t+.42,8+s,.8,.035,84+k)},
  /* ouverture finie : un accord qu'on gratte. p = sans faute, de memoire */
  ouv(t,p){boom(t+.02,.4,110,.25);pad(t+.02,p?[41,53,60,65,69]:[41,53,60],p?2.3:1.2,.045,1500);[65,69,72,76,79,81].forEach((n,j)=>bell(t+.03+j*.08,n,.19,1.3,(j-2.5)*.16));
   if(p){const u=t+.66;boom(u,.75,98,.6);pad(u,[43,55,62,67],.5,.03);pad(u+.34,[36,48,55,64,67],2.2,.05,2100);boom(u+.34,.9,84,.8);[79,83,86].forEach((n,j)=>bell(u+j*.07,n,.17,.8));[84,88,91,96,100].forEach((n,j)=>bell(u+.34+j*.06,n,.18,1.7,(j-2)*.25));spark(u+.6,14,1.2,.04)}},
  /* coffret */
  secoue(t,i=0){const g=.6+i*.2;wood(t,g,.62+i*.05);[.05,.09,.13,.19].forEach((d,j)=>wood(t+d+Math.random()*.012,.24*g,1.25+Math.random()*.5+j*.05));tone(t,110+i*22,.16,.2*g,{w:'triangle'})},
  ouvre(t){noise(t,3600,2,.02,.4);wood(t+.02,.7,1.5);noise(t+.06,300,.9,.5,.24,{a:.12,to:4200,rv:.5});boom(t+.1,.8,90,.5);[60,67,72,79].forEach((n,j)=>bell(t+.12+j*.05,n,.12,.9));spark(t+.2,10,.7,.035)},
  tic(t,p=0){noise(t,3400,2,.014,.6);tone(t,900+p*700,.034,.36);tone(t,300+p*160,.036,.34)},
  trouve(t,r=0){const k=[0,2,4,5][r];boom(t,.8+r*.12,96-r*5,.5+r*.2);wood(t,.9,.8);pad(t+.01,[36+k,48+k,55+k,60+k,64+k],1.3+r*.55,.04+r*.006,1500+r*500);[72,76,79,84,88,91,96].slice(0,4+r).forEach((n,j)=>bell(t+.03+j*.06,n+k,.19,1.3+r*.2,(j%2?.4:-.4)));spark(t+.35,6+r*7,.7+r*.4,.035+r*.004,84+k);if(r>1){bell(t+.55,98+k,.12,1.8);pad(t+.5,[67+k,74+k],1.6,.02,3000)}},
  /* boutons */
  clic(t,p=1){noise(t,2600*p,1.6,.012,.24);tone(t,620*p,.038,.13,{to:470*p})}}}
let VOL=.7,SX=null,SE=null,sTm=0;try{const v=localStorage.getItem('son');if(v!==null&&isFinite(v))VOL=Math.max(0,Math.min(1,+v))}catch(e){}
function sWake(){if(!VOL)return;try{if(!SX){const C=window.AudioContext||window.webkitAudioContext;if(!C)return;SX=new C({latencyHint:'interactive'});SE=Son(SX,VOL**1.4)}if(SX.state!='running')SX.resume().catch(()=>{});clearTimeout(sTm);sTm=setTimeout(()=>{if(SX&&SX.state=='running')SX.suspend().catch(()=>{})},25000)}catch(e){}}
/* retard en secondes, puis les reglages du son */
function snd(k,dl=0,...a){if(!VOL||!SE||document.hidden)return;try{if(SX.state!='running'){SX.resume().catch(()=>{});if(SX.state=='suspended'&&SX.currentTime==0&&!navigator.userActivation?.hasBeenActive)return}SE[k](SX.currentTime+.012+dl,...a)}catch(e){}}
function setVol(v){VOL=v;try{localStorage.setItem('son',v)}catch(e){}if(SE)SE.out.gain.setTargetAtTime(v**1.4,SX.currentTime,.02);sWake()}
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
const sSet=()=>`<h2 class="sec">Sons</h2><div class="vol"><button id="snm" class="mu" aria-pressed="${!VOL}" aria-label="Couper le son">${sicon()}</button><label for="snv" class="vh">Volume</label><input type="range" id="snv" min="0" max="100" value="${Math.round(VOL*100)}"></div><div class="chips mu" id="sne">${[['mat','Le mat'],['ok','Un problème'],['ouv','Une ouverture'],['prise','Une prise']].map(([k,t])=>`<button data-k="${k}">${t}</button>`).join('')}</div>`;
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
