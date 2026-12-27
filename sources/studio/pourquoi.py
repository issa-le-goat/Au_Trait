"""Non-stop : « Pourquoi ? » est un bouton, et l'explication se joue sur l'echiquier."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/pourquoi.js').read()+"function coachCard(){")
r("const S=P.ns,T1=T,p=nsDe(S.k)","let T1=T,pqx=null;const S=P.ns,p=nsDe(S.k)")
r("if(p.why&&p.why.length>(p.court||'').length+20)pan.insertAdjacentHTML('beforeend',`<details class=\"nsp\"><summary>Pourquoi ?</summary><p>${esc(p.why)}</p></details>`);bt()}});","""pan.insertAdjacentHTML('beforeend','<button class="nsq"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>Pourquoi ?</button>');bt();
  /* l'explication en images ; pour une ouverture, celle de sa lecon quand elle existe */
  const H=pan.innerHTML,fg=new Chess(p.start);let fl=null;for(const m of p.mv)fl=mk(fg,m[0]);const ferme=()=>{T1=T;pqx=null;B.cells=[];B.show(fg,fl,null);nsBarre();pan.innerHTML=H;pan.scrollTop=0;bt();const b=pan.querySelector('.nsq');if(b)b.focus({preventScroll:true})};
  pan.onclick=e=>{if(!e.target.closest('.nsq'))return;journal('pourquoi_ouvert',{apres_erreur:!r.ok});const u=p.ouv&&/^o:(.+)-(\\d+)@/.exec(p.k),O=u&&OPENINGS.find(x=>x.id==u[1]);if(O&&IDEES[u[1]+'-'+u[2]])return jouerIdee(u[1]+'-'+u[2],O,O.vars[+u[2]],ferme);pqx=pbMontre(p,{fin:ferme,suite:()=>{pqx=null;av()},nom:'Problème suivant'})}}});""")
r("dire(nsCons(p));const E=S.p","pan.onclick=null;dire(nsCons(p));const E=S.p")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".nsq{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:50px;margin-top:14px;padding:0 18px;border-radius:calc(16px*var(--sq,1));background:var(--z1);color:var(--zx);font-size:17px;font-weight:700;transition:transform .15s var(--e),background-color .2s}.nsq svg{width:22px;height:22px;fill:var(--zl)}.nsq:active{transform:scale(.97)}@media(hover:hover){.nsq:hover{background:var(--z5)}}.cl .nsq{background:#eef2f8}.cl .nsq svg{fill:var(--za)}
"""+h[i:]
open('studio/app.html','w').write(h)
