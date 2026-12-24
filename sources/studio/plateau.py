h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("const B={flip:false");a=h.index("  b.append(this.o);let d=null;",i);z=h.index(" pick(s){this.sel=s;this.paint()},",a)
h=h[:a]+open('studio/plateau.js').read()+h[z:]
r("tap(s){if(!this.on)return;","tap(s){if(!this.on){if(!this.pc)return;if(this.sel&&this.pm.length<12&&this.pre(this.sel).some(m=>m.to==s)){const f=this.sel,p=this.virt()[f];if((this.vk.get(p)||p.k)[1]=='P'&&/[18]/.test(s[1])){this.sel=null;this.paint();return this.askP(f,s)}return this.plan(f,s)}const p=this.virt()[s];return this.pick(p&&p.k[0]==this.pc?s:null)}")
r("ask(f,s,cb){const g=this.g,","ask(f,s,cb,col,then){const g=this.g,")
r('href="#${H(g.turn()+k.toUpperCase())}"','href="#${H((col||g.turn())+k.toUpperCase())}"')
r("d.remove();cb(g.moves(","d.remove();if(then)return then(b.dataset.k);cb(g.moves(")
# affichage d'une position
r(" show(g,last,on){document.querySelector('.pro')?.remove();this.g=g;this.on=on||null;this.sel=null;"," show(g,last,on,pre){document.querySelector('.pro')?.remove();const s0=this.pc?this.sel:null,fn=g.fen();if(fn!=this.fn&&!this.pc)this.mk=[];this.fn=fn;this.g=g;this.on=on||null;this.pc=on?null:pre||null;if(!on&&!pre)this.pm=[];for(const s in this.ps)this.ps[s].e.style.visibility='';this.sel=null;")
r("this.nc=1;this.arr=[];this.cells=[];this.paint()},","this.nc=1;this.arr=[];this.cells=[];this.ghost();if(s0&&(this.on||this.pc)){const p=(this.pc?this.virt():this.ps)[s0];if(p&&p.k[0]==(this.on?g.turn():this.pc))this.sel=s0}this.paint();const pq=this.pq;this.pq=null;if(pq&&this.pc)this.askP(pq.f,pq.s);else if(pq&&this.on&&!this.pm.length&&this.legal(pq.f).some(m=>m.to==pq.s))this.ask(pq.f,pq.s,this.on);else this.fire()},")
r("paint(){const c=(s,f,o)=>","paint(){if(!this.g)return;const c=(s,f,o)=>")
r("if(this.sel)h+=c(this.sel,'#ffd23f',.8);","for(const m of this.pm){h+=c(m.f,'#eb4b3d',.62)+c(m.t,'#eb4b3d',.82)}for(const m of[...this.mk,...this.lv?[this.lv]:[]])if(m.f==m.t)h+=c(m.f,m.c,.8);if(this.sel)h+=c(this.sel,'#ffd23f',.8);")
r("  if(this.sel)for(const m of this.legal(this.sel)){const[x,y]=ct(m.to);h+=this.ps[m.to]?","  const VV=this.pc?this.virt():this.ps;if(this.sel)for(const m of this.legal(this.sel)){const[x,y]=ct(m.to);h+=VV[m.to]?")
r("  this.o.innerHTML=h},","""  for(const m of[...this.mk,...this.lv?[this.lv]:[]])if(m.f!=m.t){const[x,y]=ct(m.f),[X,Y]=ct(m.t),dx=X-x,dy=Y-y,kn=Math.abs(dx*dy)==2;const ex=kn&&Math.abs(dx)<Math.abs(dy)||!kn?[x,y]:[x,y];
   if(kn){const v=Math.abs(dy)>Math.abs(dx),cx=v?x:X,cy=v?Y:y,ux=Math.sign(cx-x),uy=Math.sign(cy-y),wx=Math.sign(X-cx),wy=Math.sign(Y-cy);h+=`<g opacity=".82" fill="${m.c}"><path d="M${x+ux*.32} ${y+uy*.32}L${cx} ${cy}L${X-wx*.36} ${Y-wy*.36}" fill="none" stroke="${m.c}" stroke-width=".2" stroke-linejoin="miter"/><path transform="translate(${X} ${Y}) rotate(${Math.atan2(wy,wx)*180/Math.PI})" d="M-.02 0L-.38 -.27V.27z"/></g>`}
   else{const l=Math.hypot(dx,dy);h+=`<g transform="translate(${x} ${y}) rotate(${Math.atan2(dy,dx)*180/Math.PI})" fill="${m.c}" opacity=".82"><path d="M.32 -.1H${l-.38}V-.27L${l-.02} 0L${l-.38} .27V.1H.32z"/></g>`}}
  this.o.innerHTML=h},""")
h=h.replace("const ex=kn&&Math.abs(dx)<Math.abs(dy)||!kn?[x,y]:[x,y];","")
# contre les bots et dans les mats : on peut jouer pendant que l'autre reflechit
r("B.show(g,ls,my?played:null);strip('w',G.m,G.m.length);","B.show(g,ls,my?played:null,over?null:me);strip('w',G.m,G.m.length);")
r("function undo(){T++;busy=false;help++;","function undo(){T++;B.pm=[];B.pc=null;busy=false;help++;")
r("function begin(){G.m=[];","function begin(){B.pm=[];G.m=[];")
r("B.show(g,last,null);if(show){B.cells=cage(r,id);","B.show(g,last,null,demo?null:'w');if(show){B.cells=cage(r,id);")
r("function undo(){T++;const h=hist.pop();","function undo(){T++;B.pm=[];B.pc=null;const h=hist.pop();",2)
# crayon, pour dessiner au doigt
cr="""<button id="cr" aria-pressed="${!!B.cr}" aria-label="Crayon : dessiner sur l'échiquier"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1-4.500L16.500 4a1.800 1.800 0 0 1 2.500 0l1 1a1.800 1.800 0 0 1 0 2.500L8.500 19z"/><path d="M14.500 6l3.500 3.500"/></svg></button>"""
r('</p></div><button id="so"','</p></div>'+cr+'<button id="so"')
r("$('#bk').onclick=()=>go(back);$('#so')","$('#bk').onclick=()=>go(back);$('#cr').onclick=()=>{B.cr=!B.cr;$('#cr').setAttribute('aria-pressed',B.cr);$('#board').classList.toggle('cr',B.cr);if(B.sel)B.pick(null)};$('#so')")
r("function shell(title,sub,back){","function shell(title,sub,back){B.cr=false;")
r("aria-pressed=\"${P.bc==k}\">${t}</button>`).join('')}</div>`}","aria-pressed=\"${P.bc==k}\">${t}</button>`).join('')}</div><p class=\"foot\" style=\"margin-top:12px\">Pendant que l'autre réfléchit, joue déjà ton prochain coup : il partira tout seul. ${matchMedia('(pointer:fine)').matches?'Clic droit pour marquer une case, clic droit et glisser pour une flèche.':'Appui long pour marquer une case, puis glisse pour une flèche. Le crayon en haut marche partout.'}</p>`}")
r("`${LNM[b.l]}, tu joues les ${me=='w'?'blancs':'noirs'}`","`Tu as les ${me=='w'?'blancs':'noirs'}. ${LNM[b.l]}`")
i=h.index('</style>\n<svg width')
h=h[:i]+""".bar #cr{margin:0;display:grid;place-items:center;flex:none;margin-left:auto;border-radius:12px}.bar #cr~#so{margin-left:0}#cr[aria-pressed=true]{background:#eb4b3d;color:#fff}#cr[aria-pressed=true]:hover{color:#fff}@media(pointer:fine){.bar #cr{display:none}.bar #cr~#so{margin-left:auto}}.bar>div{min-width:0}.bar h1{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#board{-webkit-touch-callout:none}#board.cr{box-shadow:0 0 0 3px #eb4b3d;cursor:crosshair}#board.cr .sq{cursor:crosshair}
"""+h[i:]
r("avec des sons à chaque coup et à chaque mat","avec des sons à chaque coup et à chaque mat ; contre les bots on peut préparer ses coups d'avance (premove) et dessiner flèches et cases rouges sur l'échiquier")
open('studio/app.html','w').write(h)
