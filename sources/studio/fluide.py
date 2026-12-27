"""Fluidite : moins de dessin, defilement jamais retenu, animations confiees a la carte graphique."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# --- sets : une image par set, au lieu de dix dessins, et seulement pres de l'ecran
r("const pv=i=>{const f=SETS[i][4]","""const PVP=[['bR',0,0],['bQ',1,0],['bK',2,0],['bN',3,0],['bP',1,1],['wP',2,2],['wN',0,3],['wB',1,3],['wQ',2,3],['wK',3,3]],PVC={},PVU={};
function pvSrc(i){if(PVU[i])return PVU[i];const f=SETS[i][4],B=PVC[f]=PVC[f]||PVP.map(([k,x,y])=>{const e=document.getElementById(f=='c'?k:f+k);return`<svg x="${x*100}" y="${y*100}" width="100" height="100" viewBox="${e.getAttribute('viewBox')}">${[...e.childNodes].map(n=>new XMLSerializer().serializeToString(n)).join('')}</svg>`}).join('')+(f=='r'?new XMLSerializer().serializeToString(document.getElementById('shd')):'');
 return PVU[i]='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400" style="${skn(i).replace(/"/g,"'")}">${B}</svg>`)}
/* les lettres ont besoin de la police de la page : elles restent dessinees */
const pvI=i=>SETS[i][4]=='l'?pv(i):`<span class="pv fix" style="${skn(i).replace(/"/g,"'")}"><img class="pvi" data-pv="${i}" alt="" decoding="async"></span>`;
/* remplit chaque dessin juste avant qu'il arrive a l'ecran, puis les autres pendant les temps libres */
function paresse(q,m){const L=document.querySelectorAll(q);if(!window.IntersectionObserver)return L.forEach(m);const vu=new Set(),f=e=>{if(vu.has(e))return;vu.add(e);o.unobserve(e);m(e)},o=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting)f(e.target)}),{rootMargin:'150px 0px'});L.forEach(e=>o.observe(e));
 const t=T,R=[...L],ri=window.requestIdleCallback||(g=>setTimeout(g,60)),n=()=>{let e;while((e=R.shift())&&vu.has(e));if(T==t&&e){f(e);ri(n)}};setTimeout(()=>ri(n),700)}
const pvBind=()=>paresse('.pvi',e=>{e.src=pvSrc(+e.dataset.pv)});
const pv=i=>{const f=SETS[i][4]""")
r(":'disabled'}>${pv(i)}<h3>${s[0]}</h3>",":'disabled'}>${pvI(i)}<h3>${s[0]}</h3>")
a="`Le prochain, niveau ${i+1}`:`Niveau ${i+1}`}</span></button>`).join('')}</div></div></div>`);";r(a,a+"pvBind();")
r('#setn .it{content-visibility:auto;contain-intrinsic-size:auto 170px auto 260px}','.pvi{position:absolute;inset:0;width:100%;height:100%}')
# --- dessins hors de l'ecran : pas prepares avant d'en approcher. Le texte des cartes, lui, reste lisible par les lecteurs d'ecran
r('">${SUC[id]}<b>${SUT[id][0]}</b><small>','"><span class="suv" data-l="${id}" aria-hidden="true"></span><b>${SUT[id][0]}</b><small>')
r('data-go="c-${c}">${dg(c)}<h3>','data-go="c-${c}"><span class="dgv" data-l="${c}" aria-hidden="true"></span><h3>')
r(" suBulle($('.sug'));"," paresse('.suv',e=>{e.innerHTML=SUC[e.dataset.l]});suBulle($('.sug'));")
r("(base ouverte, licence CC0). Les nouveaux ont été contrôlés coup par coup par Stockfish.</p>`);","(base ouverte, licence CC0). Les nouveaux ont été contrôlés coup par coup par Stockfish.</p>`);paresse('.dgv',e=>{e.innerHTML=dg(e.dataset.l)});")
# --- defilement : la page n'attend l'appli qu'au bord, la ou l'effet ressort peut servir
i=h.index(" addEventListener('touchmove',e=>{if(!t)return;if(A.hz");j=h.index(",{passive:false});",i)
corps=h[i+len(" addEventListener('touchmove',"):j]
h=h[:i]+" const tire="+corps+""";let att=false;
 window.rbBord=()=>{const b=$('#list').hidden||scrollY<=1||scrollY>=S.scrollHeight-innerHeight-2;if(b!=att){att=b;(b?addEventListener:removeEventListener)('touchmove',tire,{passive:false})}};rbBord();"""+h[j+len(",{passive:false});"):]
r("function ink(){tick=0;const y=Math.max(0,scrollY),","function ink(){tick=0;window.rbBord&&!A.tb&&(A.tb=1,setTimeout(()=>{A.tb=0;rbBord()},120));const y=Math.max(0,scrollY),")
r("if(h&&!calm()&&y<e+40)h.style.cssText=","if(h&&!calm()&&y<e+40&&H.classList.contains('home'))h.style.cssText=")
r("  if(e.cancelable)e.preventDefault();g.X=X;if(g.k=='d')","  g.X=X;if(g.k=='d')")
r("g.el.style.transform=`translateX(${v}px)`;g.v=v},{passive:false});","g.el.style.transform=`translateX(${v}px)`;g.v=v},{passive:true});")
r("duration:280});A.from2=0}}\ndocument.addEventListener('click'","duration:280});A.from2=0}window.rbBord&&rbBord()}\ndocument.addEventListener('click'")
r("$('#list').hidden=true;$('#tabs').hidden=true;$('#play').hidden=false;","$('#list').hidden=true;$('#tabs').hidden=true;$('#play').hidden=false;window.rbBord&&rbBord();")
r("let ls=0,lt=0;addEventListener('scroll',()=>{const n=performance.now(),k=S.scrollTop","let ls=0,lt=0,rs=0;const elan=()=>{rs=0;const n=performance.now(),k=scrollY")
r("{transform:'none'}],{duration:480,easing:'ease-out'})},{passive:true});","{transform:'none'}],{duration:480,easing:'ease-out'})};addEventListener('scroll',()=>{if(!rs)rs=requestAnimationFrame(elan)},{passive:true});")
# --- barre du bas : le curseur glisse sans recalculer la page
i=h.index("an(th,[{left:a.left+'px'");j=h.index("{duration:540,easing:'linear'})",i)
h=h[:i]+"""const K=(l,w,y=1)=>`translateX(${l-b.left}px) scale(${w/b.width},${y})`;an(th,[{transform:K(a.left,a.width)},{transform:K(r?a.left+6:a.left,a.width-6,1.1),offset:.14},{transform:K(x0,x1-x0,.66),offset:.42},{transform:K(b.left+(r?8:0),b.width-8,1.14),offset:.68},{transform:K(b.left-3,b.width+6,.94),offset:.84},{transform:'none'}],"""+h[j:]
# --- sons : lus apres le premier geste, un par un, au lieu de le retarder
r("const J=await sLoad();if(!J)return null;const o={};await Promise.all(Object.keys(J).map(async k=>{","const J=await sLoad();if(!J)return null;const o={};await new Promise(y=>setTimeout(y,250));await Promise.all(Object.keys(J).map(async(k,n)=>{await new Promise(y=>setTimeout(y,n*12));")
# --- menu : la page derriere est mise en veille apres le mouvement, pas pendant
r("l.style.transform=far;l.inert=true;","l.style.transform=far;setTimeout(()=>{if(n==dwN)l.inert=true},380);")
r("else{on.remove('dw');l.inert=false;","else{on.remove('dw');")
r("f=()=>{if(n!=dwN)return;l.style.clipPath='';","f=()=>{if(n!=dwN)return;l.inert=false;l.style.clipPath='';")
r("addEventListener('pointerup',sWake,{capture:true,passive:true})","addEventListener('pointerup',()=>requestAnimationFrame(()=>setTimeout(sWake)),{capture:true,passive:true})")
# cette regle faisait recalculer toute la page a chaque ouverture ; la barre est deja en veille (inert)
r(".dw #hb *{pointer-events:none}","")
# --- probleme : la solution n'est relue que si elle sert
r("const t=new Chess(g.fen()),m=mk(t,L[k][0]);if(k){const Q0=","const t=new Chess(g.fen()),m=k||hint?mk(t,L[k][0]):null;if(k){const Q0=")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""/* une ombre floue sous chaque carte coutait plus cher que tout le reste de la page, et ne se voyait pas */
#list .it{box-shadow:none}
#list #setn>.it:nth-child(n){animation:none}
.suv,.dgv{display:block}.suv{aspect-ratio:1;margin-bottom:9px}.sul .suv svg{margin:0}.dgv{flex:1;min-height:0;width:100%}.th .dgv svg{display:block;height:100%}
:is(.grid,.dam)>:nth-child(n+9){animation:none}
#tabs{contain:layout style}
body{touch-action:pan-y pinch-zoom}
.nth{transform-origin:0 50%}
"""+h[i:]
open('studio/app.html','w').write(h)
