function ENG(){
const V=[0,100,320,335,500,950,0],DN=[-33,-31,-18,-14,14,18,31,33],DB=[-17,-15,15,17],DR=[-16,-1,1,16],DK=[...DB,...DR];
const T={1:[0,0,0,0,0,0,0,0,50,50,50,50,50,50,50,50,12,12,22,32,32,22,12,12,6,6,12,27,27,12,6,6,0,0,2,24,24,2,0,0,5,-4,-8,2,2,-8,-4,5,5,10,10,-22,-22,10,10,5,0,0,0,0,0,0,0,0],
2:[-50,-40,-30,-30,-30,-30,-40,-50,-40,-20,0,0,0,0,-20,-40,-30,0,10,15,15,10,0,-30,-30,5,15,20,20,15,5,-30,-30,0,15,20,20,15,0,-30,-30,5,12,15,15,12,5,-30,-40,-20,0,5,5,0,-20,-40,-50,-35,-30,-30,-30,-30,-35,-50],
3:[-20,-10,-10,-10,-10,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,10,10,5,0,-10,-10,5,5,10,10,5,5,-10,-10,0,10,10,10,10,0,-10,-10,10,10,10,10,10,10,-10,-10,8,0,0,0,0,8,-10,-20,-10,-14,-10,-10,-14,-10,-20],
4:[0,0,0,0,0,0,0,0,8,12,12,12,12,12,12,8,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,0,0,3,8,8,4,0,0],
5:[-20,-10,-10,-5,-5,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,5,5,5,0,-10,-5,0,5,5,5,5,0,-5,0,0,5,5,5,5,0,-5,-10,5,5,5,5,5,0,-10,-10,0,5,0,0,0,0,-10,-20,-10,-10,-5,-5,-10,-10,-20],
6:[-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-20,-30,-30,-40,-40,-30,-30,-20,-10,-20,-20,-20,-20,-20,-20,-10,15,15,-5,-12,-12,-5,15,15,15,32,14,0,0,8,34,18]},
KE=[-50,-40,-30,-20,-20,-30,-40,-50,-30,-20,-10,0,0,-10,-20,-30,-30,-10,20,30,30,20,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,20,30,30,20,-10,-30,-30,-30,0,0,0,0,-30,-30,-50,-30,-30,-30,-30,-30,-30,-50];
const b=new Int8Array(128);let S=1,ca=0,ep=-1,K={1:0,'-1':0},st=[],hz=0,nodes=0,end=0,stop=false,reps=[];
let sd=1234567;const rn=()=>{sd^=sd<<13;sd^=sd>>>17;sd^=sd<<5;return sd|0};const Z=[];for(let i=0;i<13*128;i++)Z.push(rn());const ZS=rn(),ZC=[...Array(16)].map(rn),ZE=[...Array(129)].map(rn);
const z=(p,s)=>Z[(p+6)*128+s];
function key(){let h=S>0?ZS:0;for(let s=0;s<128;s++)if(!(s&136)&&b[s])h^=z(b[s],s);return h^ZC[ca]^ZE[ep+1]}
function load(f){const p=f.split(' ');b.fill(0);let s=0;for(const c of p[0]){if(c=='/')s+=8;else if(+c)s+=+c;else{const t='pnbrqk'.indexOf(c.toLowerCase())+1,q=c<'a'?t:-t;b[s]=q;if(t==6)K[q>0?1:-1]=s;s++}}
 S=p[1]=='w'?1:-1;ca=0;for(const c of p[2])ca|={K:1,Q:2,k:4,q:8}[c]||0;ep=p[3]=='-'?-1:(8-p[3][1])*16+p[3].charCodeAt(0)-97;st=[];hz=key()}
function att(s,c){for(const d of DN){const q=s+d;if(!(q&136)&&b[q]==2*c)return true}for(const d of DB){let q=s+d,f=1;while(!(q&136)){const p=b[q];if(p){if(p==3*c||p==5*c||(f&&p==6*c))return true;break}q+=d;f=0}}for(const d of DR){let q=s+d,f=1;while(!(q&136)){const p=b[q];if(p){if(p==4*c||p==5*c||(f&&p==6*c))return true;break}q+=d;f=0}}
 const o=c>0?16:-16;for(const e of[-1,1]){const q=s+o+e;if(!(q&136)&&b[q]==c)return true}return false}
/* coup : from | to<<7 | promo<<14 | flag<<17 (1 ep,2 roque) */
function gen(cap){const m=[];for(let s=0;s<128;s++){if(s&136){s+=7;continue}const p=b[s]*S;if(p<=0)continue;
 if(p==1){const f=S>0?-16:16,r=s>>4,l=S>0?1:6;const add=(t,g)=>{if(r==l){m.push(s|t<<7|5<<14);if(!cap)for(const x of[2,4,3])m.push(s|t<<7|x<<14)}else m.push(s|t<<7|g<<17)};let t=s+f;if(!b[t]&&(!cap||r==l)){add(t,0);if(!cap&&r==(S>0?6:1)&&!b[t+f])m.push(s|(t+f)<<7)}for(const e of[-1,1]){t=s+f+e;if(t&136)continue;if(b[t]*S<0)add(t,0);else if(t==ep&&ep>=0)m.push(s|t<<7|1<<17)}}
 else{const D=p==2?DN:p==3?DB:p==4?DR:DK;for(const d of D){let t=s+d;while(!(t&136)){const q=b[t]*S;if(q>0)break;if(q<0){m.push(s|t<<7);break}if(!cap)m.push(s|t<<7);if(p==2||p==6)break;t+=d}}
  if(p==6&&!cap&&ca&(S>0?3:12)&&!att(s,-S)){if(ca&(S>0?1:4)&&!b[s+1]&&!b[s+2]&&!att(s+1,-S)&&!att(s+2,-S))m.push(s|(s+2)<<7|2<<17);if(ca&(S>0?2:8)&&!b[s-1]&&!b[s-2]&&!b[s-3]&&!att(s-1,-S)&&!att(s-2,-S))m.push(s|(s-2)<<7|2<<17)}}}return m}
const CM={0:7,4:3,7:11,112:13,116:12,119:14};
function mk(m){const f=m&127,t=m>>7&127,r=m>>14&7,g=m>>17,p=b[f],c=b[t];st.push([m,c,ca,ep,hz]);hz^=z(p,f)^ZC[ca]^ZE[ep+1]^ZS;if(c)hz^=z(c,t);b[f]=0;const q=r?r*S:p;b[t]=q;hz^=z(q,t);
 if(g==1){const e=t+(S>0?16:-16);hz^=z(b[e],e);b[e]=0}if(g==2){const a=t>f?f+3:f-4,d=t>f?f+1:f-1;b[d]=b[a];b[a]=0;hz^=z(b[d],a)^z(b[d],d)}if(p*S==6)K[S]=t;if(f in CM)ca&=CM[f];if(t in CM)ca&=CM[t];ep=p*S==1&&Math.abs(t-f)==32?(f+t)/2:-1;hz^=ZC[ca]^ZE[ep+1];S=-S;if(att(K[-S],S)){un();return false}return true}
function un(){const[m,c,a,e,h]=st.pop(),f=m&127,t=m>>7&127,r=m>>14&7,g=m>>17;S=-S;const p=r?S:b[t];b[f]=p;b[t]=c;if(g==1)b[t+(S>0?16:-16)]=-S;if(g==2){const x=t>f?f+3:f-4,d=t>f?f+1:f-1;b[x]=b[d];b[d]=0}if(p*S==6)K[S]=f;ca=a;ep=e;hz=h}
function ev(){let e=0,ph=0,B={1:0,'-1':0};const kk=[];for(let s=0;s<128;s++){if(s&136){s+=7;continue}const p=b[s];if(!p)continue;const c=p>0?1:-1,t=p*c,i=c>0?(s>>4)*8+(s&7):(7-(s>>4))*8+(s&7);if(t==6){kk.push([c,i]);continue}e+=c*(V[t]+T[t][i]);if(t>1)ph+=t==5?4:t==4?2:1;if(t==3)B[c]++;if(t>2&&t<5){let n=0;for(const d of t==3?DB:DR){let q=s+d;while(!(q&136)){n++;if(b[q])break;q+=d}}e+=c*n*2}
  if(t==1){let ps=1;for(let r=s-16*c;!(r&136)&&ps;r-=16*c)for(const d of[-1,0,1])if(!((r+d)&136)&&b[r+d]==-c)ps=0;if(ps){const r=c>0?6-(s>>4)+0:(s>>4)-1;e+=c*[0,8,14,26,48,85,0][Math.max(0,r)]}}}
 const w=Math.min(1,ph/24);for(const[c,i]of kk)e+=c*(T[6][i]*w+KE[i]*(1-w));if(B[1]>1)e+=30;if(B[-1]>1)e-=30;return Math.round(e*S)+8}
let TT=new Map(),kl=[],hh=new Int32Array(1<<14);
const sc=(m,h,y)=>{if(m==h)return 1e9;const c=b[m>>7&127];if(c||m>>17==1)return 1e6+(c?V[Math.abs(c)]:100)*10-V[Math.abs(b[m&127])];if(m>>14&7)return 9e5;if(kl[y]&&(kl[y][0]==m||kl[y][1]==m))return 8e5;return hh[m&16383]};
const ord=(a,h,y)=>a.map(m=>[sc(m,h,y),m]).sort((x,y)=>y[0]-x[0]).map(x=>x[1]);
function qs(a,B,d){if(!(++nodes&1023)&&Date.now()>end)stop=true;if(stop)return 0;const e=ev();if(e>=B)return e;if(e>a)a=e;if(d<-7)return a;for(const m of ord(gen(1),0,99)){if(e+V[Math.abs(b[m>>7&127])]+200<a&&!(m>>14&7))continue;if(!mk(m))continue;const v=-qs(-B,-a,d-1);un();if(v>=B)return v;if(v>a)a=v}return a}
function ab(d,a,B,y,nl){if(!(++nodes&1023)&&Date.now()>end)stop=true;if(stop)return 0;if(y&&reps.includes(hz))return 0;const ck=att(K[S],-S);if(ck)d++;if(d<=0)return qs(a,B,0);const t=TT.get(hz);if(t&&y&&t[0]>=d){if(t[2]==0||(t[2]==1&&t[1]>=B)||(t[2]==2&&t[1]<=a))return t[1]}
 if(nl&&!ck&&d>=3&&y){const o=[ep,hz];hz^=ZS^ZE[ep+1]^ZE[0];ep=-1;S=-S;const v=-ab(d-3,-B,-B+1,y+1,false);S=-S;ep=o[0];hz=o[1];if(stop)return 0;if(v>=B)return v}
 let n=0,bm=0,a0=a,bs=-1e6;for(const m of ord(gen(0),t?t[3]:0,y)){if(!mk(m))continue;n++;let v;const qt=!st[st.length-1][1]&&!(m>>14&7);if(n==1)v=-ab(d-1,-B,-a,y+1,true);else{const R=d>=3&&n>5&&qt&&!ck?1:0;v=-ab(d-1-R,-a-1,-a,y+1,true);if(v>a&&(R||v<B))v=-ab(d-1,-B,-a,y+1,true)}un();if(stop)return 0;if(v>bs){bs=v;bm=m}if(v>a)a=v;if(a>=B){if(qt){(kl[y]=kl[y]||[]).unshift(m);kl[y].length=2;hh[m&16383]+=d*d}break}}
 if(!n)return ck?-30000+y:0;if(TT.size>4e5)TT.clear();TT.set(hz,[d,bs,bs>=B?1:bs<=a0?2:0,bm]);return bs}
const sq=s=>'abcdefgh'[s&7]+(8-(s>>4)),U=m=>({from:sq(m&127),to:sq(m>>7&127),promotion:m>>14&7?'..nbrq'[m>>14&7]:undefined});
/* o: {fen,d,t,n(bruit),b(gaffe),h: fens precedents} */
function think(o){reps=(o.h||[]).map(f=>{load(f);return hz});load(o.fen);stop=false;nodes=0;kl=[];hh.fill(0);TT.clear();end=Date.now()+(o.t||400);const ms=gen(0).filter(m=>{if(mk(m)){un();return true}});if(!ms.length)return null;let r=ms.map(m=>[0,m]),best=[-1e6,ms[0]],dp=0;
 if(o.n){for(let d=1;d<=o.d&&!stop;d++){const x=[];for(const[,m]of r){mk(m);const v=-ab(d-1,-1e6,1e6,1,false);un();if(stop)break;x.push([v,m])}if(!stop){r=x.sort((a,b)=>b[0]-a[0]);dp=d}}
  const top=r[0][0];if(Math.random()<o.b){const l=r.filter(x=>x[0]>top-o.g);best=l[Math.random()*l.length|0]}else best=r.map(x=>[x[0]+(Math.abs(x[0])>2e4?0:(Math.random()-.5)*o.n),x[1]]).sort((a,b)=>b[0]-a[0])[0];return{m:U(best[1]),s:top,dp}}
 for(let d=1;d<=(o.d||30);d++){const v=ab(d,-1e6,1e6,0,false),t=TT.get(hz);if(stop)break;best=[v,t[3]];dp=d;if(Math.abs(v)>29000)break}return{m:U(best[1]),s:best[0],dp,nodes}}
function perft(d){if(!d)return 1;let n=0;for(const m of gen(0))if(mk(m)){n+=perft(d-1);un()}return n}
return{think,load,perft}}
if(typeof module!='undefined')module.exports=ENG;
