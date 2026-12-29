"""Le fond de toute l'appli, au choix : les cases (par defaut) ou la trame de points, qui part du coin en haut a droite. Dessinee une fois au demarrage, elle prend la couleur choisie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== premiers pas : du tout premier regard","""/* la trame : une grille en biais, un point tous les 13 px, de plus en plus gros vers le coin. Quelques traces seulement, une par taille */
const ptFond=()=>{if(ptFond.k)return;ptFond.k=1;const S=13,L=560,H=640,C=S*Math.SQRT1_2,o={};for(let i=-80;i<80;i++)for(let j=-80;j<80;j++){const x=L-195+(i-j)*C,y=H-150+(i+j)*C;if(x<-9||y<-9||x>L+9||y>H+9)continue;const d=Math.max(0,(x-L+390+(H-y)*1.1)/720)**1.2*1.5-.29,q=Math.round(Math.min(.8,Math.min(d,1.3)*.62*Math.min(1,(H-y)/30))*S*4)/2;if(q>=1)(o[q]=o[q]||[]).push(`M${x.toFixed(1)} ${y.toFixed(1)}h0`)}
 document.documentElement.style.setProperty('--pts',`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${L}" height="${H}" fill="none" stroke="#000" stroke-linecap="round">${Object.entries(o).map(([q,p])=>`<path stroke-width="${q}" d="${p.join('')}"/>`).join('')}</svg>`)}")`)},
ptChoix=()=>`<h2 class="sec">Fond de l'appli</h2><div class="fac" role="group" aria-label="Fond de l'appli">${[['Échiquier','c'],['Points','p']].map(([t,c],i)=>`<button data-pts="${i}" aria-pressed="${!!P.pts==!!i}"><span class="fn${c}" aria-hidden="true">${trPc('wB','n')}</span><b>${t}</b><small>${!!P.pts==!!i?'Choisi':'Essayer'}</small></button>`).join('')}</div>`;
/* ==== premiers pas : du tout premier regard""")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""html.ptz body #list header.top.home::before{background:linear-gradient(200deg,var(--za) 45%,color-mix(in srgb,var(--za) 62%,#0c1a54))!important;-webkit-mask:var(--pts) 100% 100%/560px 640px no-repeat;mask:var(--pts) 100% 100%/560px 640px no-repeat}
/* les autres pages : la meme trame, deux fois plus fine, parce que leur haut est bas */
html.ptz body #list header.top:not(.home)::before{background:linear-gradient(200deg,var(--za) 45%,color-mix(in srgb,var(--za) 62%,#0c1a54))!important;-webkit-mask:var(--pts) 100% calc(100% + 38px)/280px 320px no-repeat;mask:var(--pts) 100% calc(100% + 38px)/280px 320px no-repeat}
/* le menu de gauche, le haut des lecons et des parties, l'ouverture */
html.ptz body:is(.dw,.hz)::before{background:var(--za)!important;opacity:.5;-webkit-mask:var(--pts) calc(min(300px,72vw) - 560px) -340px/560px 640px no-repeat;mask:var(--pts) calc(min(300px,72vw) - 560px) -340px/560px 640px no-repeat}
html.ptz #play .bar{position:relative;isolation:isolate}html.ptz #play .bar::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:var(--za);opacity:.6;-webkit-mask:var(--pts) 100% 100%/280px 320px no-repeat;mask:var(--pts) 100% 100%/280px 320px no-repeat}
html.ptz .lgb u{border-radius:50%}
html.ptz #list .top :is(.lvb,.srb,h1,p){text-shadow:0 0 3px var(--zg),0 0 7px var(--zg)}
.fac{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}.fac button{padding:8px 8px 12px;text-align:left;border-radius:calc(18px*var(--sq,1));background:rgb(var(--zxr)/.1);color:inherit;border:2px solid transparent}.fac button[aria-pressed=true]{border-color:var(--za)}.fac b,.fac small{display:block;margin:0 5px}.fac b{margin-top:10px;font-size:17px}.fac small{font-size:14px}
.fac span{position:relative;display:block;height:112px;overflow:hidden;border-radius:calc(12px*var(--sq,1));background:var(--zg)}.fac span::before{content:"";position:absolute;inset:0}.fac svg{position:absolute;right:10px;bottom:-14px;width:86px;height:auto}
.fac .fnc::before{background:conic-gradient(color-mix(in srgb,var(--za) 45%,var(--zg)) 25%,transparent 0 50%,color-mix(in srgb,var(--za) 45%,var(--zg)) 0 75%,transparent 0) 100% 0/56px 56px;-webkit-mask:linear-gradient(255deg,#000 30%,transparent 85%);mask:linear-gradient(255deg,#000 30%,transparent 85%)}.fac .fnp::before{background:var(--za);-webkit-mask:var(--pts) 100% 100%/210px 240px no-repeat;mask:var(--pts) 100% 100%/210px 240px no-repeat}
"""+h[i:]
# le reglage : page Personnalisation, garde dans P.pts
r("document.documentElement.classList.toggle('cl',!!P.cl);MB.reset();","document.documentElement.classList.toggle('cl',!!P.cl);if(P.pts)ptFond();document.documentElement.classList.toggle('ptz',!!P.pts);MB.reset();")
r("${rcT(['couleurs','icone','sets','raccourcis'])}</div></div>`)}","${rcT(['couleurs','icone','sets','raccourcis'])}${ptChoix()}</div></div>`);ptFond();$('.fac').onclick=v=>{const b=v.target.closest('[data-pts]');if(!b)return;P.pts=+b.dataset.pts;save();setTh();document.querySelectorAll('[data-pts]').forEach(x=>{const o=x==b;x.setAttribute('aria-pressed',o);x.querySelector('small').textContent=o?'Choisi':'Essayer'})}}")
r("un('cl',x=>int(x,0,1));","un('cl',x=>int(x,0,1));un('pts',x=>int(x,0,1));")
r("'sem','nc','cl',","'sem','nc','cl','pts',")
r("P.ls={...(P.ls||{}),...(R.ls||{})};","P.ls={...(P.ls||{}),...(R.ls||{})};if(R.rpl)P.rpl={...R.rpl,...(P.rpl||{})};")
r("['pas','Premiers pas, apprendre les règles depuis zéro'","['personnalisation','Fond de l\\'appli, points ou échiquier','Paramètres','wQ'],['pas','Premiers pas, apprendre les règles depuis zéro'")
open('studio/app.html','w').write(h)
