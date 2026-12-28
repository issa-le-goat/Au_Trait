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
console.log(n,'ecarts,',ko,'rates');process.exit(ko?1:0);
