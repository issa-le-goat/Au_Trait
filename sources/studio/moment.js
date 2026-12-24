/* ==== moment cle : rejouer le coup qui a fait basculer la partie ==== */
const moPlus=G=>(G.g||[]).slice().sort((a,b)=>b.l-a.l)[0];
function playMo(){const M=A.mo;if(!M)return go('reviser');const e=M.e,me=M.me,b=bots().find(x=>x.id==M.b);let g=new Chess(e.f),done=0,hint=0,miss=0,txt='',busy=0;const id=()=>(ERR().find(x=>x.f==e.f)||{}).i;
 shell('Moment clé',b?'Contre '+esc(b.n):'Ta partie','jouer');B.flip=me=='b';B.init();const bad=new Chess(e.f).move(e.y),fg=new Chess();for(const m of M.m)fg.move(m);
 const tag=()=>{document.querySelector('.joue')?.remove();if(done||hint)return;const t=document.createElement('span');t.className='joue';t.textContent='joué';B.put(t,bad.to);$('#board').append(t)};
 function draw(){B.show(g,done||null,done||busy?null:played);const y=new Chess(e.f).move(e.b);let h;
  if(done)h=`<h2 class="good">Voilà.</h2><p class="say"><b>${fr(done.san)}</b> ${expl(e.f,done,true)}</p><p class="say o"><b>${fr(e.y)}</b> permettait ${fr(e.x)}.</p>`;
  else{B.arrow(hint>1?[y.from,y.to]:hint?[y.from]:[bad.from,bad.to,'#c22a1c']);h=`${txt||`<p class="say">Ici, la partie a basculé. Tu avais joué <b>${fr(e.y)}</b></p>`}<p class="ask">Trouve mieux.</p>`}
  $('#panel').innerHTML=h;ctl(done?[['Terminer',()=>go('jouer')],['Mes gaffes',()=>go('reviser')],['Reprendre la partie d\'ici',reprend,'pri']]:[['Terminer',()=>go('jouer')],[hint?'Montrer le coup':'Indice',()=>{hint++;miss++;draw()},'',hint>1||busy]]);tag()}
 function reprend(){P.game={b:M.b,me,m:[...M.m.slice(0,e.n),done.san],rp:1};save();journal('moment_repris');go('partie')}
 async function played(m){const t=T,c=new Chess(e.f),v=c.move(m);let ok=v.san==e.b;
  if(!ok&&v.san!=e.y){busy=1;B.show(c,v,null);$('#panel').innerHTML='<p class="say">Je regarde ton idée…</p>';ctl([]);const a=await ask({fen:e.f,t:350}),r=c.in_checkmate()?{s:-29000}:await ask({fen:c.fen(),t:350});if(t!=T)return;busy=0;ok=!!(a&&r&&a.s+r.s<70);if(!ok&&r&&r.m){const z=new Chess(c.fen()).move({...r.m,promotion:'q'});txt=`<p class="say"><b>${fr(v.san)}</b> ne règle pas tout : ${fr(z.san)}. ${expl(c.fen(),z,false)}</p>`}}
  else if(!ok)txt=`<p class="say"><b>${fr(v.san)}</b>, c'est le coup de la partie. Regarde ce que ${fr(e.x)} attaque.</p>`;
  if(ok){g=c;done=v;journal('moment_reussi',{essais:miss+1,indice:hint>0});gain(miss?8:15,'p');const i=id();if(i)miss?srKo('e:'+i):srOk('e:'+i)}else{miss++;B.shake()}draw()}
 journal('moment_vu');B.show(fg,null,null);strip('w',M.m,e.n);$('#panel').innerHTML='<p class="say">Je reviens au tournant…</p>';ctl([]);wait(draw,calm()?0:320)}

