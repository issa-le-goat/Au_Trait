"""T5 : envoyer une position de sa partie a un ami."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/defi.js').read()+"function coachCard(){")
r("if(h=='pourquoi')return pageGo();","if(a[0]=='position')return playPos(h.slice(9));if(h=='defier')return pageDefier();if(h=='pourquoi')return pageGo();")
# le moteur sait evaluer « tout sauf ce coup »
r(" for(let d=1;d<=(o.d||30);d++){const v=ab(d,-1e6,1e6,0,false)"," if(o.sauf){const x=ms.map(m=>[0,m]).filter(([,m])=>{const u=U(m);return!(u.from==o.sauf.from&&u.to==o.sauf.to&&(!u.promotion||u.promotion==(o.sauf.promotion||'q')))});if(!x.length)return null;let s=-3e4,bm=x[0][1];for(let d=1;d<=(o.d||30)&&!stop;d++){let b=-1e6,q=null;for(const y of x){mk(y[1]);const v=-ab(d-1,-1e6,-b,1,false);un();if(stop)break;y[0]=v;if(v>b){b=v;q=y[1]}}if(!stop){s=b;bm=q;dp=d;x.sort((a,c)=>c[0]-a[0]);if(Math.abs(b)>29000)break}}return{m:U(bm),s,dp}}\n for(let d=1;d<=(o.d||30);d++){const v=ab(d,-1e6,1e6,0,false)")
r("return{reset(){if(t)return;","return{plateau(f,r,q){if(!sheet)return null;const c=document.createElement('canvas'),x=(c.width=c.height=q*8,c.getContext('2d')),p=at(q);x.fillStyle=cols[0];x.fillRect(0,0,q*8,q*8);x.fillStyle=cols[1];for(let i=0;i<64;i++)if((i%8+(i>>3))%2)x.fillRect(i%8*q,(i>>3)*q,q,q);let i=0;for(const s of f.split(' ')[0]){if(s=='/')continue;if(s>'0'&&s<'9'){i+=+s;continue}const k=(s<'a'?0:6)+'KQRBNP'.indexOf(s.toUpperCase()),j=r?63-i:i;x.drawImage(p,k*q,0,q,q,j%8*q,(j>>3)*q,q,q);i++}return c},reset(){if(t)return;")
# en fin de partie
r("A.em=null;if(G.m.length>=12&&!G.rp){","A.dq=G.m.length>=12&&!G.rp?{m:G.m.slice(),me,g:G.g||[]}:null;A.em=null;if(G.m.length>=12&&!G.rp){")
r("'<p>Partie propre, rien à corriger.</p>')+(A.em?","'<p>Partie propre, rien à corriger.</p>')+(A.dq?'<button class=\"act sec2 dqd\" data-go=\"defier\">Créer un défi pour un ami</button>':'')+(A.em?")
# l'ami joue avant toute presentation
r("if(!window.claude?.hot?.data)intro();","if(!window.claude?.hot?.data&&!location.hash.startsWith('#position-'))intro();")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".dqd{justify-self:start;margin:0}.dqb{display:block;height:8px;border-radius:4px;background:rgb(var(--zxr)/.14);overflow:hidden;margin:14px 0 20px;max-width:420px}.dqb u{display:block;height:100%;background:var(--zx);transform:scaleX(0);transform-origin:0 0;transition:transform .2s}.dqc .mb,.dqc>svg{width:min(100%,300px);aspect-ratio:1;border-radius:10px;justify-self:center}.dqc h2{margin:6px 0 0}.dqc .chips{flex-wrap:wrap;margin:0}.dqc .chips button{min-height:44px}#dqu{width:100%;min-height:76px;font-size:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
