/* node outils/idees.js : chaque film de « L'idee en images » a une question, un resultat, des coups bien formes et des phrases courtes */
const fs=require('fs'),D=fs.readFileSync(__dirname+'/../studio/idees.txt','utf8').trim().split('\n');let k,n=0,bad=0;const F={};
const mal=(...a)=>{bad++;console.log(k,...a)};
for(const l of D){if(l[0]=='#'){k=l.slice(1);F[k]=[];continue}const[p,t,x,m='',c='',f='']=l.split('|');n++;F[k].push(t);if(!/^(\+|\d+)$/.test(p)||!/^[QDSsPR]?$/.test(t))mal('entete',l);if(!x||x.length>115||!/[.!?]$/.test(x))mal('texte',x);for(const q of(m+' '+f).split(' ').filter(Boolean))if(!/^!?([a-h][1-8]){2}$/.test(q))mal('coup',q);for(const q of c.split(' ').filter(Boolean))if(!/^[a-h][1-8]$/.test(q))mal('case',q)}
for(k in F){if(!F[k].includes('Q'))mal('sans question');if(F[k][F[k].length-1]!='R')mal('sans resultat')}
console.log(Object.keys(F).length+' variantes, '+n+' scènes, '+bad+' en défaut');process.exit(bad?1:0);
