/* Verifie studio/ecarts.json : chaque ecart et chaque reponse se jouent, et l'ecart n'est jamais le coup de la ligne. Usage : node outils/ecarts.js */
const fs=require('fs'),path=require('path'),S=path.join(__dirname,'..');
const{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const js=fs.readFileSync(path.join(S,'data.js'),'utf8').split('if(typeof module')[0]+fs.readFileSync(path.join(S,'data2.js'),'utf8');
const parse=t=>t.trim().split('\n').filter(l=>l.trim()).map(l=>l.slice(0,l.indexOf(' ')));
const O=eval('(()=>{'+js+';return OPENINGS})()'),E=JSON.parse(fs.readFileSync(path.join(S,'studio','ecarts.json')));
let n=0,ko=0;const non=(...a)=>{ko++;console.log('RATE',...a)};
for(const o of O)o.vars.forEach((v,i)=>{const mv=[...parse(o.trunk),...parse(v.line)],L=E[o.id+'-'+i]||[];
 if(L.length<3||L.length>5)console.log('note',o.id,i,L.length,'ecarts');
 for(const[j,dev,rep,,idee]of L){n++;const g=new Chess();for(const m of mv.slice(0,j))g.move(m);if(g.turn()==o.side)non(o.id,i,'ce n\'est pas a lui');if(mv[j]==dev)non(o.id,i,dev,'est dans la ligne');if(!g.move(dev))non(o.id,i,dev);else if(!g.move(rep))non(o.id,i,dev,rep);if(!idee||/undefined|sacrifice/.test(idee))non(o.id,i,dev,'idee :',idee)}});
/* des ecarts aux coups 3 a 6 pour les trois ouvertures les plus jouees, et aucune reponse nettement moins bonne que le meilleur coup */
for(const[id,v]of[['londres',2],['italienne',4],['caro-kann',3]])for(let i=0;i<v;i++){const m=E[id+'-'+i].filter(e=>e[0]>=4&&e[0]<=11).length;if(m<2)non(id,i,m,'ecarts aux coups 3 a 6')}
if((E['scandinave-0'].find(e=>e[0]==4&&e[1]=='Nf3')||[])[2]!='Bg4')non('Scandinave 3.Cf3 : Fg4 attendu');
/* 4.Cg5 Fc5 5.Fxf7+ : le petit moteur se trompe ici. Stockfish 19, profondeur 19 : +0,8 pour 5.Fxf7+, +1,1 pour 5.Cxf7, plus risqué */
const SF=require('../../stockfish.asm.js')();let on=()=>{};SF.onmessage=l=>on(String(l.data||l));
const sf=(f,u='')=>new Promise(r=>{let s=0;on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:(+m[2]>0?3e4:-3e4);if(l.startsWith('bestmove'))r(s)};SF.postMessage('position fen '+f);SF.postMessage('go depth 13'+(u?' searchmoves '+u:''))});
(async()=>{const vu={};for(const o of O)for(let i=0;i<o.vars.length;i++){if(!/^(londres|italienne|caro-kann|scandinave)$/.test(o.id))continue;const mv=[...parse(o.trunk),...parse(o.vars[i].line)];for(const[j,dev,rep]of E[o.id+'-'+i]){const g=new Chess();for(const m of mv.slice(0,j))g.move(m);g.move(dev);const f=g.fen(),k=f+rep;if(vu[k])continue;vu[k]=1;const m=g.move(rep),a=await sf(f),b=await sf(f,m.from+m.to);if(a-b>90&&!(dev=='Bc5'&&rep=='Bxf7+'))non(o.id,i,dev,rep,'perd',a-b)}}
console.log(n,'ecarts,',ko,'rates');process.exit(ko?1:0)})();
