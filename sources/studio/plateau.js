  b.append(this.o);let d=null,z=null,lp=0;this.pm=[];this.pc=null;this.mk=[];this.lv=null;b.classList.toggle('cr',!!this.cr);
  const at=e=>{const r=b.getBoundingClientRect();let x=Math.floor((e.clientX-r.left)/r.width*8),y=7-Math.floor((e.clientY-r.top)/r.height*8);if(this.flip){x=7-x;y=7-y}return x<0||y<0||x>7||y>7?null:nm(x,y)};
  /* reperes : clic droit, appui long, ou crayon */
  const zc=e=>e.shiftKey?['#7fb53a','#7fb53a']:e.altKey?['#3f9fd8','#3f9fd8']:e.ctrlKey&&e.button==2?['#ffaa00','#eb4b3d']:['#eb4b3d','#ffaa00'];
  const zs=(e,s)=>{z={f:s,t:s,c:zc(e),id:e.pointerId};try{b.setPointerCapture(e.pointerId)}catch(x){}this.lv=null},zd=()=>{const f=z.f,t=z.t,c=z.c[t&&t!=f?1:0];z=null;this.lv=null;if(!t)return this.paint();const i=this.mk.findIndex(m=>m.f==f&&m.t==t);if(i<0||this.mk[i].c!=c)this.mk.push({f,t,c});if(i>=0)this.mk.splice(i,1);this.paint()};
  const drop=()=>{if(!d)return;const c=d;d=null;c.p.e.classList.remove('drag');this.ghost()};
  b.oncontextmenu=e=>e.preventDefault();
  b.onpointerdown=e=>{if(e.target.closest('.pro')||z)return;const q=document.querySelector('.pro');if(q){q.remove();this.pq=null;this.sel=null;this.paint();return}const s=at(e);if(!s)return;
   if(e.button==2||(e.button==0&&e.ctrlKey&&/Mac/.test(navigator.platform))){e.preventDefault();if(d)return drop();if(this.pm.length){this.pm=[];this.sel=null;this.ghost();return this.paint()}return zs(e,s)}
   if(e.button||d)return;if(this.cr)return zs(e,s);
   const V=this.pc?this.virt():this.ps,p=V[s],mine=p&&(this.on?this.g.turn():this.pc)==p.k[0],tch=e.pointerType!='mouse'&&!mine&&!(this.sel&&this.legal(this.sel).some(m=>m.to==s)),had=this.mk.length;if(had&&!tch)this.mk=[];
   if(tch){const x=e.clientX,y=e.clientY;clearTimeout(lp);lp=setTimeout(()=>{lp=0;zs(e,s);buzz(15);this.lv={f:s,t:s,c:z.c[0]};this.paint()},330);z0={x,y}}
   if(!this.on&&!this.pc){if(had)this.paint();return}
   if(this.sel&&this.legal(this.sel).some(m=>m.to==s)){this.tap(s);return}
   if(mine){d={s,p,x:e.clientX,y:e.clientY,was:this.sel==s};this.pick(s);b.setPointerCapture(e.pointerId)}else{if(this.pm.length&&!this.on){this.pm=[];this.ghost()}this.pick(null)}};
  let z0=null;
  b.onpointermove=e=>{if(lp&&z0&&Math.hypot(e.clientX-z0.x,e.clientY-z0.y)>9){clearTimeout(lp);lp=0}
   if(z){if(e.pointerId!=z.id)return;const t=at(e);if(t!=z.t||!this.lv){z.t=t;this.lv=t?{f:z.f,t,c:z.c[t!=z.f?1:0]}:null;this.paint()}return}
   if(!d)return;if(!d.m&&Math.hypot(e.clientX-d.x,e.clientY-d.y)<8)return;d.m=1;const r=b.getBoundingClientRect();d.p.e.classList.add('drag');d.p.e.style.left=(e.clientX-r.left)/r.width*100-6.25+'%';d.p.e.style.top=(e.clientY-r.top)/r.height*100-6.25+'%'};
  b.onpointerup=b.onpointercancel=e=>{if(lp){clearTimeout(lp);lp=0;if(this.mk.length){this.mk=[];this.paint()}}if(z){if(e.pointerId!=z.id)return;if(e.type=='pointercancel'){z=null;this.lv=null;return this.paint()}return zd()}
   if(!d)return;const c=d;d=null;if(c.m){c.p.e.classList.remove('drag');const t=e.type=='pointerup'&&at(e);c.p.dragged=1;setTimeout(()=>c.p.dragged=0,60);this.ghost();const V=this.pc?this.virt():this.ps;if(t&&t!=c.s&&V[c.s]==c.p){this.sel=c.s;if(this.legal(c.s).some(m=>m.to==t))this.tap(t);else this.paint()}}else if(c.was)this.pick(null)}},
 put(e,s){let[x,y]=xy(s);if(this.flip)x=7-x;else y=7-y;e.style.left=x*12.5+'%';e.style.top=y*12.5+'%'},
 /* ---- coups d'avance ---- */
 /* l'echiquier tel qu'il sera si tous les coups d'avance passent */
 virt(){const V={...this.ps};this.vk=new Map();for(const m of this.pm){const p=V[m.f];if(!p)continue;if(m.p)this.vk.set(p,p.k[0]+m.p.toUpperCase());delete V[m.f];V[m.t]=p;if(p.k[1]=='K'&&Math.abs(xy(m.f)[0]-xy(m.t)[0])==2){const r=m.f[1],g=m.t[0]=='g',a=(g?'h':'a')+r;if(V[a]){V[(g?'f':'d')+r]=V[a];delete V[a]}}}return V},
 ghost(){const V=this.virt(),S=new Set(Object.values(V));for(const s in this.ps){const p=this.ps[s];p.e.style.visibility=S.has(p)?'':'hidden';if(!S.has(p))this.put(p.e,s)}for(const s in V){const p=V[s],k='#'+H(this.vk.get(p)||p.k),u=p.e.querySelector('use');this.put(p.e,s);if(u&&u.getAttribute('href')!=k)u.setAttribute('href',k)}},
 /* toutes les cases possibles, meme bouchees : la position peut changer entre-temps */
 pre(s){const p=this.virt()[s];if(!p||p.k[0]!=this.pc)return[];const[x,y]=xy(s),k=(this.vk.get(p)||p.k)[1],o=[],a=(i,j)=>{if(i>=0&&j>=0&&i<8&&j<8&&(i!=x||j!=y))o.push({to:nm(i,j)})},w=p.k[0]=='w';
  if(k=='P'){const v=w?1:-1;a(x,y+v);if(y==(w?1:6))a(x,y+2*v);a(x-1,y+v);a(x+1,y+v)}
  else if(k=='N')for(const[i,j]of[[1,2],[2,1],[2,-1],[1,-2],[-1,-2],[-2,-1],[-2,1],[-1,2]])a(x+i,y+j);
  else if(k=='K'){for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)a(x+i,y+j);if(x==4&&y==(w?0:7)){const c=this.g.fen().split(' ')[2];if(c.includes(w?'K':'k'))a(6,y);if(c.includes(w?'Q':'q'))a(2,y)}}
  else for(let n=1;n<8;n++){if(k!='B'){a(x+n,y);a(x-n,y);a(x,y+n);a(x,y-n)}if(k!='R'){a(x+n,y+n);a(x-n,y-n);a(x+n,y-n);a(x-n,y+n)}}return o},
 /* le choix reste ouvert meme si l'adversaire repond pendant ce temps */
 askP(f,s){this.pq={f,s};this.ask(f,s,null,this.pc,k=>{this.pq=null;if(this.pc)this.plan(f,s,k)})},
 plan(f,t,p){this.pm.push(p?{f,t,p}:{f,t});this.sel=null;this.ghost();this.paint();snd('tic',0,.2)},
 fire(){if(!this.on||!this.pm.length||this.pf)return;this.pf=1;const t=T,g=this.g;setTimeout(()=>{this.pf=0;if(t!=T||g!=this.g||!this.on||!this.pm.length)return;const n=this.pm[0],m=this.g.moves({square:n.f,verbose:true}).find(m=>m.to==n.t&&(!m.promotion||m.promotion==(n.p||'q')));if(!m){this.pm=[];this.sel=null;this.ghost();this.paint();return}const p=this.ps[n.f];if(p)p.dragged=1;this.pm.shift();this.sel=null;this.on(m)},110)},
 legal(s){return this.on?this.g.moves({square:s,verbose:true}):this.pc?this.pre(s):[]},
