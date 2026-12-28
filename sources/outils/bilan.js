/* 20 parties contre les bots : chaque phrase du bilan est-elle vraie ? node outils/bilan.js [graine] */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('../node_modules/chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);return h.slice(i,h.indexOf(b,i)+b.length)};
const E=eval('('+M('function ENG(){','return{think,load,perft}}')+')')(),LVL=eval(h.match(/const LVL=(\[.*?\]),LNM/)[1]);
let s=+process.argv[2]||7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;
const ask=async o=>E.think({...o,t:Math.min(o.t,120)}),fr=x=>x,PM={p:'ton pion',n:'ton cavalier',b:'ton fou',r:'ta tour',q:'ta dame',k:'ton roi'},P={};
const rlAsk=async(f,t,sauf)=>{const a=E.think({fen:f,t:Math.min(t,120),...(sauf?{sauf:new Chess(f).move(sauf)}:{})});return{s:a.s,san:new Chess(f).move({...a.m,promotion:a.m.promotion||'q'}).san}},src=fs.readFileSync('studio/bilan-regles.js','utf8')+fs.readFileSync('studio/bilan.js','utf8')+h.match(/^function bascule\(.*$/m)[0],{biCalcul,biNote,biCouts,biTient}=eval('(()=>{'+src+';return{biCalcul,biNote,biCouts,biTient}})()');
(async()=>{let ko=0,beau=0,nb=0,ph={};for(let k=0;k<20;k++){const G={me:k%2?'b':'w',m:[]},g=new Chess(),a=LVL[[1,3,4,5][k%4]],b=LVL[[2,3,3,4,5][k%5]];while(!g.game_over()&&G.m.length<160){const f=g.fen(),moi=g.turn()==G.me;if(moi&&Math.random()<.7)biNote(G,G.m.length,f,await ask({fen:f,t:100}));const r=E.think({fen:f,...(moi?a:b),t:200});G.m.push(g.move({...r.m,promotion:r.m.promotion||'q'}).san)}
 const mat=g.in_checkmate(),r=mat?(g.turn()==G.me?'l':'w'):g.game_over()?'n':'l',R=await biCalcul(G,r,mat?'mat':g.game_over()?'nulle':'abandon','Dia',()=>true),v=G.me=='w'?1:-1,S=R.E.map(x=>x.s*v),t=R.t,coup=(t.match(/au coup (\d+)/g)||[]).map(x=>+x.slice(8));let ok=true,x;nb++;ph[t.replace(/\d+|[a-h][1-8]/g,'#').slice(0,34)]=1;
 if(/a tout décidé/.test(t))ok=biTient(R.E,R.fort.k+1,v,150)&&R.fort.second<150&&R.E[R.fort.k].m==R.E[R.fort.k].b;
 if(x=/ouverture : (\d+) bons/.exec(t))ok=biCouts(R.E,G.me).slice(0,Math.max(10,+x[1])).every(c=>c.p<80);
 if(R.bons!=biCouts(R.E,G.me).filter(c=>c.p<80).length)ok=false;
 if(/basculé au coup|apprend/.test(t)){const n=coup.pop();ok=ok&&R.E.some((e,i)=>e.c==G.me&&(e.i>>1)+1==n&&e.m!=e.b&&S[i]-S[i+1]>=120)}
 if(/t'a donné/.test(t))ok=R.E.some((e,i)=>e.c!=G.me&&(e.i>>1)+1==coup[0]&&S[i+1]-S[i]>=120&&S.slice(i+1).every(y=>y>=100));
 if(/petit à petit/.test(t))ok=biCouts(R.E,G.me).every(c=>c.p<120);if(/échec et mat/.test(t))ok=mat&&r=='w';if(/difficulté/.test(t))ok=Math.min(...S)<=-300;
 if(R.fort&&R.fort.beau)beau++;if(R.mo.length>3||r=='l'&&R.mo.filter(m=>m.t=='tournant'||m.t=='manque').length>1)ok=false;if(!ok)ko++;console.log(ok?'OK  ':'RATE',r,G.m.length,t,'|',R.mo.map(m=>m.t+' '+((m.k>>1)+1)).join(', '),R.bons+'/'+R.tot)}
 console.log(beau*3<nb?'OK  ':'RATE','tres beau coup :',beau,'parties sur',nb);process.exit(ko||beau*3>=nb?1:0)})();
