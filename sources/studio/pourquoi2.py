"""« Pourquoi ? » montre la menace, la suite et la regle, sans repeter le resume. Aussi dans la serie de 10 et les themes."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
import json
r("function pbMontre(p,o){",open('studio/pourquoi2.js').read().replace('@@SUITES@@',json.dumps(json.load(open('studio/suites.json')),ensure_ascii=False,separators=(',',':')))+"function pbMontre(p,o){")
r("PQL={Q:'Regarde',D:'Ton coup',S:'Sa réponse',R:'À retenir'}","PQL={Q:'Regarde',D:'Ton coup',S:'Sa réponse',R:'À retenir',M:'La menace',F:'La suite'}")
r(" if(W.length)S.push({n:L.length,t:'R',x:W.join(' ')});return S}",""" const rs=pbCourt(p),M=pqMenace(p),F2=pqSuite(p);S.forEach(s=>{if(s.t!='Q'&&pqPareil(s.x,rs)){const g2=new Chess(p.start);for(let i=0;i<s.n-1;i++)mk(g2,L[i][0]);const f=g2.fen(),m=mk(g2,L[s.n-1][0]);s.x=g2.in_checkmate()?'Échec et mat.':expl(f,m,s.t=='D','sac')}});if(M){const i=S.findIndex(s=>s.n>=1);if(i>=0&&S[i].n==1)S.splice(i+1,0,{n:1,t:'M',x:M.x,a:M.a})}
 const N0=L.length;if(F2)S.push({n:N0+F2.s.length,t:'F',x:F2.x,m:F2.s});const Q2=S.filter(s=>!(s.t=='Q'&&pqPareil(s.x,rs)));
 Q2.push({n:F2?N0+F2.s.length:N0,t:'R',x:PQR[p.c]||PQR.avantage});return Q2}""")
r("let g=new Chess(p.start),l0=p.l?{from:p.l.slice(0,2),to:p.l.slice(2)}:null,l=l0,i=0,fait=0,pret=0","const MV=[...p.mv,...((S.find(s=>s.t=='F')||{}).m||[]).map(s=>[s,''])];let g=new Chess(p.start),l0=p.l?{from:p.l.slice(0,2),to:p.l.slice(2)}:null,l=l0,i=0,fait=0,pret=0")
r("l=mk(g,p.mv[fait][0])}\n","l=mk(g,MV[fait][0])}\n")
r("const jeu=()=>{l=mk(g,p.mv[fait][0]);","const jeu=()=>{l=mk(g,MV[fait][0]);")
r("const m=mk(new Chess(g.fen()),p.mv[fait][0]);","const m=mk(new Chess(g.fen()),MV[fait][0]);")
r("if(V.length)B.arrow(...V.map(","if(s.a){B.cells=[];B.paint();B.arrow([...s.a,'var(--zw)'])}else if(V.length&&s.t!='F')B.arrow(...V.map(")
# --- le bouton, partout ou un probleme se resout
r("const s10Plus=(p,e,r)=>{","""const PQBT='<button class="nsq"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>Pourquoi ?</button>';
function pqOuvre(p,o){const pan=$('#panel'),H=pan.innerHTML,g=new Chess(p.start);let l=null;for(const m of p.mv)l=mk(g,m[0]);const mvs=$('#moves').innerHTML;journal('pourquoi_ouvert',{apres_erreur:false});return pbMontre(p,{nom:o.nom,suite:o.suite,fin:()=>{B.cells=[];B.show(g,l,null);$('#moves').innerHTML=mvs;pan.innerHTML=H;pan.scrollTop=0;o.fin()}})}
const s10Plus=(p,e,r)=>{""")
r("s10Plus(p,pan,rz);const i=$('.s10p .ici');if(i)i.classList.add('fa');bt(1,1)}","pan.insertAdjacentHTML('beforeend',PQBT);s10Plus(p,pan,rz);const i=$('.s10p .ici');if(i)i.classList.add('fa');bt(1,1);pan.onclick=e=>{if(e.target.closest('.nsq'))pqOuvre(p,{nom:'Suivant',suite:av,fin:()=>bt(1,1)})}}")
r("else{dire(pbCons(p));S.c={k,","else{pan.onclick=null;dire(pbCons(p));S.c={k,")
r("${txPq(`${p.soft?`<p>${p.th}</p>`:''}<p>${p.why}</p>${txt}`,help||miss)}","${PQBT}<details class=\"pq1\"><summary>Les coups</summary><div>${p.soft?`<p>${p.th}</p>`:''}${txt}</div></details>")
r("$('#panel').innerHTML=h;$('#panel').scrollTop=done?0:1e4;","$('#panel').innerHTML=h;$('#panel').scrollTop=done?0:1e4;$('#panel').onclick=done?e=>{if(e.target.closest('.nsq'))pqOuvre(p,{nom:'Terminer',suite:draw,fin:draw})}:null;")
open('studio/app.html','w').write(h)
