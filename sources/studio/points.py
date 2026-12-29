"""Accueil : la trame de points, qui part du coin en haut a droite. Dessinee une fois au demarrage, elle prend la couleur choisie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== premiers pas : du tout premier regard","""/* la trame : une grille en biais, un point tous les 13 px, de plus en plus gros vers le coin. Quelques traces seulement, une par taille */
{const S=13,L=560,H=640,C=S*Math.SQRT1_2,o={};for(let i=-80;i<80;i++)for(let j=-80;j<80;j++){const x=L-195+(i-j)*C,y=H-150+(i+j)*C;if(x<-9||y<-9||x>L+9||y>H+9)continue;const d=Math.max(0,(x-L+390+(H-y)*1.1)/720)**1.2*1.5-.29,q=Math.round(Math.min(.8,Math.min(d,1.3)*.62*Math.min(1,(H-y)/30))*S*4)/2;if(q>=1)(o[q]=o[q]||[]).push(`M${x.toFixed(1)} ${y.toFixed(1)}h0`)}
 document.documentElement.style.setProperty('--pts',`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${L}" height="${H}" fill="none" stroke="#000" stroke-linecap="round">${Object.entries(o).map(([q,p])=>`<path stroke-width="${q}" d="${p.join('')}"/>`).join('')}</svg>`)}")`)}
/* ==== premiers pas : du tout premier regard""")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""html body #list header.top.home::before{background:linear-gradient(200deg,var(--za) 45%,color-mix(in srgb,var(--za) 62%,#0c1a54))!important;-webkit-mask:var(--pts) 100% 100%/560px 640px no-repeat;mask:var(--pts) 100% 100%/560px 640px no-repeat}
#list .top.home :is(.lvb,.srb,h1,p){text-shadow:0 0 3px var(--zg),0 0 7px var(--zg)}
"""+h[i:]
open('studio/app.html','w').write(h)
