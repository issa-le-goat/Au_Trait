/* L'ouverture reconnue dans une partie est-elle toujours de la bonne couleur ? node outils/ouvertures.js */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),js=fs.readFileSync('data.js','utf8').split('if(typeof module')[0]+fs.readFileSync('data2.js','utf8'),parse=t=>t.trim().split('\n').filter(l=>l.trim()).map(l=>{const i=l.indexOf(' ');return[l.slice(0,i),l.slice(i+1)]});
const{OPENINGS,leave}=eval('(()=>{'+js+h.match(/^function leave\(.*$/m)[0]+';return{OPENINGS,leave}})()');for(const o of OPENINGS)for(const v of o.vars)v.mv=[...parse(o.trunk),...parse(v.line)];
let ko=0,n=0;const ok=(t,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',t,x)},cote=id=>OPENINGS.find(o=>o.id==id).side;
/* toutes les lignes de l'appli, et leurs debuts, jouees par les deux camps */
let faux=0;for(const o of OPENINGS)for(const v of o.vars)for(const me of'wb')for(let k=2;k<=v.mv.length;k++){n++;const l=leave({me,m:v.mv.slice(0,k).map(x=>x[0]).join(' ')+' a3'});if(cote(l.o)!=me)faux++}
ok(n+' débuts de partie, jamais une ouverture de l\'autre couleur',!faux,faux);
const I='e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d3 h6';ok('l\'italienne avec les Blancs',leave({me:'w',m:I}).o=='italienne',leave({me:'w',m:I}).o);ok('contrer l\'italienne avec les Noirs',leave({me:'b',m:I}).o=='contre-italienne',leave({me:'b',m:I}).o);
ok('les Blancs face au gambit Evans ne reçoivent pas « Contrer »',!OPENINGS.find(o=>o.id==leave({me:'w',m:'e4 e5 Nf3 Nc6 Bc4 Bc5 b4 Bxb4 c3 Ba5 d4 exd4'}).o).vs);
for(const g of JSON.parse(fs.readFileSync('demo.json')))if(cote(leave(g).o)!=g.me)ok('démo '+g.o,false);ok('les parties de démonstration',true);process.exit(ko?1:0);
