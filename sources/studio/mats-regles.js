/* ==== reconnaitre un mat ==== regles pures, testees par outils/succes.js. g : position mate, v : dernier coup (verbeux). Rend la liste des motifs */
function matTypes(g,v){if(!g.in_checkmate())return[];const F='abcdefgh',c=g.turn(),o=c=='w'?'b':'w',sq=(x,y)=>x<0||x>7||y<0||y>7?null:F[x]+(y+1),P=[];for(let x=0;x<8;x++)for(let y=0;y<8;y++){const p=g.get(sq(x,y));if(p)P.push({x,y,t:p.type,c:p.color})}
 const at=(x,y)=>x<0||x>7||y<0||y>7?null:g.get(sq(x,y)),K=P.find(p=>p.t=='k'&&p.c==c),A=P.filter(p=>p.c==o);
 /* la piece p attaque-t-elle (X,Y) ? le roi mate est transparent */
 const vise=(p,X,Y)=>{const dx=X-p.x,dy=Y-p.y,a=Math.abs(dx),b=Math.abs(dy);if(!a&&!b)return false;if(p.t=='n')return a*b==2;if(p.t=='k')return a<2&&b<2;if(p.t=='p')return a==1&&dy==(p.c=='w'?1:-1);const d=a==b,l=!a||!b;if(!(d&&'bq'.includes(p.t)||l&&'rq'.includes(p.t)))return false;const sx=Math.sign(dx),sy=Math.sign(dy);for(let x=p.x+sx,y=p.y+sy;x!=X||y!=Y;x+=sx,y+=sy){const q=at(x,y);if(q&&!(q.type=='k'&&q.color==c))return false}return true};
 const E=A.filter(p=>vise(p,K.x,K.y)),e=E[0],V=[];for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)if((i||j)&&sq(K.x+i,K.y+j))V.push({x:K.x+i,y:K.y+j,dx:i,dy:j,q:at(K.x+i,K.y+j)});
 const sien=V.filter(s=>s.q&&s.q.color==c),def=(p,t)=>A.some(q=>q!=p&&(!t||t.includes(q.t))&&vise(q,p.x,p.y)),pres=e&&Math.max(Math.abs(e.x-K.x),Math.abs(e.y-K.y))==1,bordY=K.y==0||K.y==7,bordX=K.x==0||K.x==7,bout=c=='w'?0:7,R=[];if(!e)return R;
 const seul=E.length==1,bouge=E.some(p=>sq(p.x,p.y)==v.to);
 if(/[kq]/.test(v.flags))R.push('roque');if(E.length>1)R.push('double');if(seul&&!bouge&&!/[kq]/.test(v.flags))R.push('decouverte');if(v.promotion&&bouge)R.push('promotion');if(seul&&e.t=='p')R.push('pion');
 if(seul&&e.t=='n'&&V.every(s=>s.q&&s.q.color==c))R.push('etouffe');
 if(seul&&e.t=='q'&&pres&&def(e))R.push('baiser');
 const dev=V.filter(s=>s.dy==(K.y==0?1:-1));
 if(seul&&K.y==bout&&'rq'.includes(e.t)&&e.y==K.y&&dev.length&&dev.every(s=>s.q&&s.q.color==c))R.push('couloir');
 /* escalier : deux pieces lourdes, une sur le bord, l'autre ferme la ligne d'a cote, sans pion noir qui aide */
 if(seul&&'rq'.includes(e.t)&&!pres){const L=(bordY&&e.y==K.y)?dev:(bordX&&e.x==K.x)?V.filter(s=>s.dx==(K.x==0?1:-1)):null;if(L&&A.some(p=>p!=e&&'rq'.includes(p.t)&&(L==dev?p.y==L[0].y:p.x==L[0].x)&&L.every(s=>(p.x==s.x&&p.y==s.y)||vise(p,s.x,s.y))))R.push('escalier')}
 if(seul&&e.t=='r'&&pres&&K.y==bout&&e.y==K.y&&def(e,'b'))R.push('opera');
 if(seul&&e.t=='r'&&pres&&bordX&&bordY&&def(e,'n'))R.push('arabe');
 if(seul&&'rq'.includes(e.t)&&bordX&&e.x==K.x&&!pres){const L=V.filter(s=>s.dx==(K.x==0?1:-1)&&!(s.q&&s.q.color==c));if(L.length&&sien.some(s=>s.dx)&&A.some(p=>p.t=='n'&&L.some(s=>vise(p,s.x,s.y))))R.push('anastasie')}
 if(seul&&e.t=='b'&&A.some(p=>p!=e&&p.t=='b'&&V.some(s=>!(s.q&&s.q.color==c)&&vise(p,s.x,s.y))))R.push('boden');
 if(seul&&e.t=='q'){const l=e.x==K.x?[[-1,0],[1,0]]:e.y==K.y?[[0,-1],[0,1]]:null,r=e.x==K.x?bordY:bordX;if(l&&r&&!pres||l&&r&&pres){if(l.every(([a,b])=>{const q=at(K.x+a,K.y+b);return q&&q.color==c}))R.push('epaulettes')}}
 if(seul&&'nb'.includes(e.t)&&!R.includes('etouffe')&&A.filter(p=>p.t=='n').length>1&&A.some(p=>p.t=='b')&&V.every(s=>s.q&&s.q.color==c||A.some(p=>'nb'.includes(p.t)&&vise(p,s.x,s.y))))R.push('legal');
 if(e.t=='q'&&seul&&(c=='b'?sq(e.x,e.y)=='f7':sq(e.x,e.y)=='f2')&&K.x==4&&K.y==bout&&def(e,'b')&&(+g.fen().split(' ')[5])<=8)R.push('berger');
 return R}
