/* Rejoue chaque probleme avec chess.js : position, dernier coup, solution legale. node outils/verifier.js */
const {Chess}=require('chess.js'),fs=require('fs');const D=['../problemes.json','../problemes-2.json'].flatMap(f=>JSON.parse(fs.readFileSync(f,'utf8')));let bad=[],ids=new Set();
for(const p of D){if(ids.has(p.id))bad.push([p.id,'doublon']);ids.add(p.id);if(!p.s)continue;const g=new Chess();if(!g.load(p.fen)){bad.push([p.id,'fen']);continue}
 for(const[m,c]of p.s){if(!g.move(m)&&!g.move(m+'+')&&!g.move(m+'#')){bad.push([p.id,m]);break}if(!c&&p.s.findIndex(x=>x[0]===m&&x[1]===c)%2==0)bad.push([p.id,'sans explication'])}
 if(/^Mat/.test(p.th)&&!g.in_checkmate())bad.push([p.id,'pas mat'])}
console.log(D.length+' problèmes, '+bad.length+' en défaut',bad.slice(0,5),'| sous 900 :',D.filter(p=>p.r&&p.r<900).length);process.exit(bad.length?1:0)
