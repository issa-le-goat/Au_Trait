"""« En prise ? » : la premiere position est tres facile, la consigne tient en une phrase, et la regle passe derriere « C'est quoi, en danger ? »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# une seule piece en danger, attaquee, sans defenseur, et peu de pieces sur l'echiquier
r("function epNeuve(){","""/* les positions les plus simples du niveau 0, la plus simple d'abord */
let epSm=null;const epSimples=()=>epSm=epSm||EPR.map((e,i)=>{if(e[1])return null;const g=new Chess(e[0]+' - 0 1'),X=epCib(g,g.turn()),K=X.filter(x=>x.ok);return K.length==1&&K[0].a.length&&!K[0].d.length&&epPerd(g,K[0].s)?[i,X.length*8+e[0].split(' ')[0].replace(/[^a-z]/gi,'').length]:null}).filter(Boolean).sort((a,b)=>a[1]-b[1]).slice(0,6).map(x=>x[0]);
function epNeuve(){""")
r("l.push(f[Math.random()*f.length|0])}z.c=","l.push(f[Math.random()*f.length|0])}if(!z.d){const s=epSimples(),k=s.find(i=>!vu.has(i))??s[(z.n||0)%s.length];const j=l.indexOf(k);if(j>0)l[j]=l[0];l[0]=k}z.c=")
r("""<p class="s10t">Touche ${niv==2?'toutes les pièces, les tiennes et les siennes,':`toutes tes pièces ${me=='w'?'blanches':'noires'}`} qui sont attaquées ou que rien ne défend.</p><p class="foot">Les pions et les rois ne comptent pas.</p>""","""<p class="s10t">${niv==2?'Touche les pièces en danger, les tiennes et les siennes.':'Touche tes pièces en danger.'}</p><p class="foot">Tu as les ${me=='w'?'blancs':'noirs'}.</p><details class="pq1"><summary>C'est quoi, en danger ?</summary><div><p class="say">Une pièce attaquée, ou que rien ne défend. Les pions et les rois ne comptent pas.</p></div></details>""")
open('studio/app.html','w').write(h)
