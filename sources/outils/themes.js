/* Chaque faute relevee dans une partie mene-t-elle au bon theme, et ce theme tient-il sa promesse ? node outils/themes.js */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const TH=eval('('+h.match(/^const TH=(\{.*\});$/m)[1]+')'),CATS=eval(h.match(/^const CATS=(\[.*\]);$/m)[1]),IDS=JSON.parse(fs.readFileSync('studio/prise.json')),V={p:1,n:3,b:3,r:5,q:9,k:0};
ok('« Pièce laissée en prise » ouvre les pièces en prise',TH['Pièce laissée en prise'][0]=='prise');for(const k in TH)ok(k+' : le thème existe',CATS.some(c=>c[0]==TH[k][0]),TH[k][0]);
const D={};for(const f of['../problemes.json','../problemes-2.json'])for(const p of JSON.parse(fs.readFileSync(f)))D[p.id]=p;let vus=0,faux=[];
for(const k of IDS){const p=D[k];if(!p)continue;vus++;const g=new Chess(p.fen),m=g.move(p.s[0][0]);if(!m||!m.captured||V[m.captured]<3||g.moves({verbose:true}).some(x=>x.to==m.to))faux.push(k)}
ok(vus+' exercices : le premier coup prend une pièce que rien ne reprend',vus>50&&!faux.length,faux.join(' '));process.exit(ko?1:0);
