/* ==== premiere victoire ==== une seule fois dans la vie. P.v1 : deja fetee */
const vic1=()=>{if(P.v1||PG().w>0||Object.keys(P.bw||{}).length){P.v1=1;return}P.v1=A.v1=1;A.fet=Date.now()+(calm()?1200:3400)},
/* rien ne passe devant la fete, et un moment attend que l'ecran soit libre */
ecLibre=()=>!(A.fet>Date.now())&&!document.querySelector('#sheet,.unl,#sua,#cqs,#emp'),quandLibre=(vif,f)=>{if(!vif())return;ecLibre()&&!A.ulp?f():setTimeout(quandLibre,400,vif,f)},
fete=()=>{if(!A.v1)return;A.v1=0;journal('premiere_victoire');snd('ouv',1.55,1);const b=$('#board'),t=$('#panel h2');if(calm()||!b)return;
 if(t)an(t,[{transform:'scale(.5)',opacity:0},{transform:'scale(1.14)',opacity:1,offset:.55},{transform:'none'}],{duration:520,easing:'ease-out'});
 const e=document.createElement('div'),C=['var(--za)','var(--zw)','#fff'];e.className='fet';e.setAttribute('aria-hidden','true');b.append(e);
 for(let i=0;i<30;i++){const c=document.createElement('i'),x=4+(i*37)%92,z=8+(i*5)%9;c.style.cssText=`left:${x}%;width:${z}px;height:${z}px;background:${C[i%3]}`;e.append(c);an(c,[{transform:'translateY(-30px) rotate(0)',opacity:1},{transform:`translate(${(i%7-3)*12}px,${b.clientHeight*(.72+(i%5)*.07)}px) rotate(${(i%2?-1:1)*(220+i*9)}deg)`,opacity:1,offset:.82},{transform:`translate(${(i%7-3)*13}px,${b.clientHeight+10}px) rotate(${(i%2?-1:1)*320}deg)`,opacity:0}],{duration:1150+(i%6)*90,delay:(i%10)*35,easing:'cubic-bezier(.3,.1,.6,1)',fill:'both'})}
 setTimeout(()=>e.remove(),2200)},
/* un seul coup fort du joueur, confirme deux fois par le moteur : le meilleur de la position, et loin devant les autres. Sinon le mat, s'il l'a donne */
unFort=async(M,me,dep,vif)=>{const E=await biLire(M,null,vif,dep);if(!E)return null;const v=me=='w'?1:-1,B3=x=>Math.max(-3e3,Math.min(3e3,x)),
 C=E.map((x,k)=>({x,k})).filter(({x,k})=>x.c==me&&x.m&&x.m==x.b&&!/#/.test(x.m)&&!biReprise(E,k)&&x.s*v>-300&&(k<1||B3(E[k+1].s*v)-B3(E[k-1].s*v)>=150||/x/.test(x.m))).sort((a,b)=>(B3(E[b.k+1].s*v)-B3(E[Math.max(0,b.k-1)].s*v))-(B3(E[a.k+1].s*v)-B3(E[Math.max(0,a.k-1)].s*v))).slice(0,4);
 for(const{x,k}of C){const m=new Chess(x.f).move(x.m),a=await biAsk({fen:x.f,t:220}),b=await biAsk({fen:x.f,t:220,sauf:m});if(!vif())return null;if(a&&b&&a.m.from==m.from&&a.m.to==m.to&&B3(a.s)-B3(b.s)>=120)return{k,f:x.f,m,t:'fort'}}
 const k=M.length-1,d=E[k];return d&&d.c==me&&/#/.test(d.m)?{k,f:d.f,m:new Chess(d.f).move(d.m),t:'mat'}:null},
/* la partie contre Pepin : le moment s'affiche tout seul, et un bouton rend la position finale */
prMoment=(M,dep,g,ls)=>{const z=$('#prm'),t=T,t0=Date.now(),vif=()=>T==t&&z.isConnected;if(!z||M.length<8)return;unFort(M,'w',dep,vif).then(r=>{if(!r||!vif())return;setTimeout(()=>quandLibre(vif,()=>{
 z.innerHTML=`<div class="bim"><button aria-pressed="false"><b>${r.t=='mat'?'Ton mat':'Ton coup fort'}</b><small>Coup ${(r.k>>1)+1}</small></button></div><p id="bit" role="status"></p>`;let on=0;const q=z.querySelector('button');q.onclick=()=>{on=!on;q.setAttribute('aria-pressed',!!on);if(!on){B.show(g,ls,null);$('#bit').textContent='';return}B.show(new Chess(r.f),null,null);B.arrow([r.m.from,r.m.to,'var(--zw)']);$('#bit').innerHTML=`<b>${fr(r.m.san)}</b> ${r.t=='mat'?'Le roi n\'a plus aucune case.':(expl(r.f,r.m,true).match(/^.*?[.!?](?= |$)/)||[''])[0]}`};q.click();journal('bilan_moment',{type:r.t})}),Math.max(0,1900-(Date.now()-t0)))}).catch(()=>{})};
/* ==== coffrets et succes en attente ==== gardes dans la sauvegarde : fermer l'appli ne fait rien perdre */
Object.defineProperty(A,'ul',{get:()=>P.cof&&P.cof<lvOf(P.xp)?P.cof:0,set:v=>{if(v)P.cof=v;else delete P.cof;rawSave()}});
const enNs=()=>location.hash=='#nonstop'&&!$('#play').hidden,suGarde=()=>{if(suFile.length)P.suf=[...suFile];else delete P.suf;rawSave()};
