/* ==== la pendule contre les bots ==== facultative. P.pd : 0 (sans), 5, 10 ou 15. P.game.pd {b: ms au depart, i: ms ajoutees par coup, t: {w, b} ms restantes, av: alerte donnee}.
   Elle ne tourne que quand la partie est a l'ecran : quitter ou changer d'appli l'arrete */
const PDL=[[0,'Sans'],[5,'5 min'],[10,'10 min'],[15,'15 + 10']],pdNeuf=()=>pdDe({pd:P.pd?{b:P.pd*6e4,i:P.pd==15?1e4:0}:null}),pdDe=G=>G.pd?{pd:{b:G.pd.b,i:G.pd.i,t:{w:G.pd.b,b:G.pd.b}}}:{},
pdChoix=()=>`<h2 class="sec">La pendule</h2><div class="chips" id="pdc" role="group" aria-label="Pendule">${PDL.map(([v,t])=>`<button data-v="${v}" aria-pressed="${v==(P.pd||0)}">${t}</button>`).join('')}</div>`,
pdBind=()=>{if($('#pdc'))$('#pdc').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.pd=+b.dataset.v;save();document.querySelectorAll('#pdc button').forEach(x=>x.setAttribute('aria-pressed',x==b))}};
/* branche la pendule sur une partie. o : {me, op, nom, tour(), fini(), tombe(camp)} */
function pdPose(G,o){const D=G.pd,T1=T;if(!D)return{va(){},stop(){}};const z=document.createElement('div');z.className='pdb xho g';z.innerHTML=[o.op,o.me].map(c=>`<div class="xh${c==o.me?' moi':''}" data-c="${c}"><span>${c==o.me?'Toi':o.nom}</span><b role="timer"></b></div>`).join('')+'<span class="vh" role="status" id="pds"></span>';$('#panel').before(z);
 let tour=null,t0=0,ti=0,to=0,lg=G.m.length;const reste=c=>Math.max(0,D.t[c]-(tour==c&&t0?performance.now()-t0:0)),
 peint=()=>{for(const e of z.querySelectorAll('.xh')){const c=e.dataset.c,r=reste(c),x=xTps(r),n=e.querySelector('b');if(n.textContent!=x){n.textContent=x;n.setAttribute('aria-label',`${c==o.me?'Il te reste':'Il lui reste'} ${x}`)}e.classList.toggle('bas',c==o.me&&r<=2e4);e.classList.toggle('va',tour==c)}if(tour==o.me&&!D.av&&reste(o.me)<=2e4){D.av=1;snd('pas',0,-4);$('#pds').textContent='Il te reste 20 secondes.'}},
 stop=()=>{clearInterval(ti);clearTimeout(to);if(tour&&t0)D.t[tour]=reste(tour);t0=0;tour=null},
 lance=c=>{tour=c;t0=performance.now();ti=setInterval(()=>{if(T!=T1)return fin();peint()},100);to=setTimeout(()=>{if(T==T1&&tour==c&&!o.fini()){stop();D.t[c]=0;peint();o.tombe(c)}},D.t[c])},
 /* appele a chaque dessin : si un coup vient d'etre joue, on rend l'increment et on passe la main */
 va=()=>{if(o.fini()){stop();return peint()}const c=o.tour();if(G.m.length>lg){const j=tour||(c=='w'?'b':'w');stop();if(G.m.length>1)D.t[j]+=D.i;lg=G.m.length;rawSave()}if(G.m.length&&!tour&&!document.hidden)lance(c);peint()},
 vue=()=>{if(T!=T1)return fin();if(document.hidden){stop();rawSave();peint()}else va()},sort=()=>{if(T==T1){stop();rawSave()}},quitte=()=>{if(location.hash!='#partie'){if(!o.fini()){stop();rawSave()}fin()}},
 fin=()=>{clearInterval(ti);clearTimeout(to);document.removeEventListener('visibilitychange',vue);removeEventListener('pagehide',sort);removeEventListener('hashchange',quitte)};
 document.addEventListener('visibilitychange',vue);addEventListener('pagehide',sort);addEventListener('hashchange',quitte);return{va,stop}}
