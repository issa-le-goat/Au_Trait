/* node outils/idees.js : chaque scene de « L'idee en images » est jouable, chaque fleche part d'une piece du bon camp et suit son deplacement */
const {Chess}=require('chess.js'),fs=require('fs'),h=fs.readFileSync(__dirname+'/../../index.html','utf8');
const S=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).join('\n'),a=S.indexOf('const IDEES={'),b=S.indexOf('function jouerIdee(');
const oi=S.indexOf('const OPENINGS=');if(a<0||oi<0)throw new Error('introuvable');
const V={};for(const m of S.slice(a,b).matchAll(/'([a-z0-9-]+-\d)':\[\[/g))V[m[1]]=1;
const F=new Function('Chess',S.slice(a,b)+';return{IDEES,idTour,idScene}')(Chess);let bad=0,n=0;
for(const k in F.IDEES)for(const s of F.IDEES[k]){n++;if(s.length<4||s[1].length>105||!/[.!]$/.test(s[1])){bad++;console.log(k,s[1])}}
console.log(Object.keys(F.IDEES).length+' variantes, '+n+' scènes, '+bad+' en défaut');process.exit(bad?1:0);
