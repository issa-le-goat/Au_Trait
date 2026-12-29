/* ==== « Pourquoi ? » en images : la solution d'un probleme rejouee, avec ses phrases ====
   Rien n'est invente : chaque scene reprend une phrase du probleme. On allume les cases qu'elle nomme, et on fleche ce que la piece jouee attaque */
const PQB=/^((Ton|Son) \S+ (avance en|va en) [a-h][1-8]\.( C'est le seul bon coup ici\.)?|Son roi était en échec : il va en [a-h][1-8]\.|Il tient comme il peut\.|Le pion avance\.)$/,PQL={Q:'Regarde',D:'Ton coup',S:'Sa réponse',R:'À retenir'},
pqCases=(t,g)=>[...new Set(t.match(/\b[a-h][1-8]\b/g)||[])].filter(c=>g.get(c)),
/* la piece en a voit-elle la case b ? */
pqVoit=(g,a,b)=>{const p=g.get(a);if(!p||a==b)return false;const x=b.charCodeAt(0)-a.charCodeAt(0),y=b[1]-a[1],X=Math.abs(x),Y=Math.abs(y);if(p.type=='n')return X*Y==2;if(p.type=='k')return X<2&&Y<2;if(p.type=='p')return X==1&&y==(p.color=='w'?1:-1);if(!(X==Y&&p.type!='r'||!(X&&Y)&&p.type!='b'))return false;for(let i=1;i<Math.max(X,Y);i++)if(g.get(String.fromCharCode(a.charCodeAt(0)+Math.sign(x)*i)+(+a[1]+Math.sign(y)*i)))return false;return true};
/* les scenes : la position de depart si l'explication en parle, puis les coups (les coups sans histoire passent avec le suivant), puis ce qu'il faut retenir */
function pqScenes(p){const L=p.mv,g=new Chess(p.start),W=(p.why||'').split(/(?<=[.!?])\s+/).filter(Boolean),S=[],k1=new Chess(p.start),m1=mk(k1,L[0][0]),w=W[0]||'',q=w.match(/\b[a-h][1-8]\b/g)||[];
 if(q.length&&!/^Après|^Avec|ne peut pas (la |le )?prendre/.test(w)&&q.every(c=>g.get(c))&&!q.includes(m1.to))S.push({n:0,t:'Q',x:W.shift()});
 /* « Le fou en d4 touche le roi en g1 et le cavalier en b6 » : c'est le premier coup qu'elle explique, on la dit a ce moment-la */
 const x1=q.includes(m1.to)&&q.every(c=>k1.get(c))&&!/^Après|^Avec|^Il est promu/.test(w)?W.shift():null;
 const dense=L.filter(m=>!PQB.test(m[1])).length>9;L.forEach((m,i)=>{const mien=i%2==0;if(i<L.length-1&&(PQB.test(m[1])||dense&&!mien)&&!(x1&&!i))return;S.push({n:i+1,t:mien?'D':'S',x:!i&&x1||m[1],s:m[0]})});
 if(W.length)S.push({n:L.length,t:'R',x:W.join(' ')});return S}
function pbMontre(p,o){const S=pqScenes(p),N=S.length,T0=T,me=p.side;let g=new Chess(p.start),l0=p.l?{from:p.l.slice(0,2),to:p.l.slice(2)}:null,l=l0,i=0,fait=0,pret=0,pause=false,susp=null,tok=0;
 const att=(f,ms)=>{const n=tok;setTimeout(()=>{if(n!=tok||T!=T0)return;if(pause)susp=f;else if(document.hidden||document.querySelector('#sua,.unl,.cof,.srp'))att(f,500);else f()},ms)},stop=()=>{tok++;susp=null;$('#board').classList.remove('idc');B.cells=[];B.arr=[]},
 btn=()=>{const d=i==N-1;ctl([['Fermer',()=>{stop();o.fin()}],...(d&&pret?[['Revoir',()=>va(0)],[o.nom,()=>{stop();o.suite()},'pri']]:[['Précédent',()=>va(i-1),'',!i],...(calm()?[]:[[pause?'Lire':'Pause',()=>{pause=!pause;const f=susp;susp=null;btn();if(!pause&&f)f()}]]),['Suivant',()=>va(i+1),'pri',d]])])},
 montre=()=>{const s=S[i],C=pqCases(s.x,g),to=l&&fait?l.to:null,V=s.t=='D'||s.t=='S'?C.filter(c=>g.get(c).color!=g.get(to).color&&pqVoit(g,to,c)):[];B.last=s.t=='Q'?null:l;B.cells=C.filter(c=>c!=to||s.t=='R').map(n8);B.paint();if(V.length)B.arrow(...V.map(c=>s.t=='S'?[to,c,'#c22a1c']:[to,c,'var(--zw)']));pret=1;$('#board').classList.add('idc');btn();if(!calm()&&i<N-1)att(()=>va(i+1),1500+s.x.length*50)};
 function va(n){tok++;susp=null;pause=false;pret=0;i=n;const s=S[n],vite=calm(),de=n&&S[n-1]?S[n-1].n:0;$('#board').classList.remove('idc');B.cells=[];B.arr=[];if(fait!=de){g=new Chess(p.start);l=l0;for(fait=0;fait<de;fait++)l=mk(g,p.mv[fait][0])}
  $('#panel').innerHTML=`<div class="idp" role="img" aria-label="Scène ${n+1} sur ${N}">${S.map((_,k)=>`<i class="${k<=n?'f':''}"></i>`).join('')}</div><p class="say pqs"><b class="id${s.t}">${PQL[s.t]}</b> ${s.s?`<b>${fr(s.s)}</b> `:''}${esc(s.x)}</p>`;$('#panel').scrollTop=0;B.show(g,l,null);btn();
  const joue=()=>{if(fait>=s.n)return vite?montre():att(montre,260);const jeu=()=>{l=mk(g,p.mv[fait][0]);fait++;B.show(g,l,null);joue()};if(vite)return jeu();const m=mk(new Chess(g.fen()),p.mv[fait][0]);B.arrow(fait%2?[m.from,m.to,'#c22a1c']:[m.from,m.to]);att(jeu,s.n-fait>3?380:640)};vite?joue():att(joue,n?200:450)}
 va(0);return stop}
