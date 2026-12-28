/* ==== ce qu'un mauvais coup coute, en une phrase ==== regles pures, testees par outils/consequence.js
   f : position avant, san : mon coup, rep : la reponse du moteur ({from, to, san}), ap : note apres, vue de l'autre, mieux : le coup conseille.
   Chaque phrase se lit sur l'echiquier ou vient du moteur. Sinon, on montre la reponse adverse */
const csQui=t=>/[rq]/.test(t),csCap=t=>t[0].toUpperCase()+t.slice(1),
/* la meme position, au tour de c */
csTour=(g,c)=>{const p=g.fen().split(' ');if(p[1]!=c){p[1]=c;p[3]='-'}const h=new Chess();return h.load(p.join(' '))?h:null},
/* combien de coups a la piece posee en s */
csMob=(g,s,c)=>{const h=csTour(g,c);return h?h.moves({verbose:true}).filter(m=>m.from==s).length:0},
csListe=L=>enSuite(L);
function consequence(f,san,rep,ap,mieux){const g0=new Chess(f),g=new Chess(f),m=g.move(san);if(!m||g.game_over())return'';const c=m.color,e=c=='w'?'b':'w',r=rep?new Chess(g.fen()).move({from:rep.from,to:rep.to,promotion:rep.promotion||'q'}):null,R=r?` après <b>${fr(r.san)}</b>`:'',tot=ALL.filter(s=>g.get(s)).length,ply=(+f.split(' ')[5]-1)*2+(c=='b'?1:0),at=s=>PM[g.get(s).type]+' en '+s;
 /* 1. le mat */
 if(ap>=29000){const n=Math.ceil((3e4-ap)/2);return n<=1&&r?`L'autre te mate tout de suite avec <b>${fr(r.san)}</b>.`:`L'autre peut te mater en ${Math.max(2,n)} coups.`}
 if(r){/* 2. la fourchette : deux pieces de plus grande valeur, ou sans defense, attaquees par une piece qu'on ne reprend pas. La capture compte aussi */
  const h=new Chess(g.fen());h.move(r.san);const sur=!h.moves({verbose:true}).some(x=>x.to==r.to&&x.captured),T=hits(h,r.to).filter(s=>{const p=h.get(s);return p&&p.color==c&&p.type!='p'&&(p.type=='k'||PVV[p.type]>PVV[r.promotion||r.piece]||!by(h,s,c).length)});
  if(sur&&T.length>1&&ap>=80){const N=T.sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type]).slice(0,2).map(s=>PM[h.get(s).type]);return`Fourchette${R} : ${PN[r.piece]} attaque ${N[0]} et ${N[1]}.`}
  /* 3. une piece ou un pion en prise */
  const pe=perdu(f,san,r);if(pe)return`<b>${fr(r.san)}</b>, et t${perduTxt(pe).slice(1)}`;
  if(r.captured){const[v]=echange(new Chess(g.fen()),r.to),don=m.captured?PVV[m.captured]:0;if(v-don>=1){const d=by(g,r.to,c).length;return`${csCap(PM[r.captured])} en ${r.to} ${d?"n'a pas assez de défenseurs":'est sans défense'} : <b>${fr(r.san)}</b> ${r.captured=='p'?'le gagne':'gagne du matériel'}.`}}}
 const K=ALL.find(s=>{const p=g.get(s);return p&&p.type=='k'&&p.color==c}),droits=x=>(x.split(' ')[2].match(c=='w'?/[KQ]/g:/[kq]/g)||[]).length,D0=droits(f),D1=droits(g.fen()),echec=g0.in_check(),L=[];
 /* 4. les pieces que ce coup enferme : elles avaient des coups, elles n'en ont plus */
 const enf=[],gen=[];if(!echec&&!g.in_check()&&tot>12)for(const s of ALL){const p=g.get(s);if(!p||p.color!=c||!/[brq]/.test(p.type)||s==m.to||m.flags.match(/[kq]/))continue;const a=csMob(g0,s,c),b=csMob(g,s,c);if(a&&!b)enf.push(s);else if(m.piece=='k'&&b<a&&PVV[p.type]>1&&hits(g0,s).includes(m.to))gen.push(s)}
 if(m.piece=='k'&&D0&&!/[kq]/.test(m.flags)&&tot>16){const q=enf.map(s=>PM[g.get(s).type]),z=gen.map(s=>PM[g.get(s).type]);if(q.length)L.push(`enferme ${csListe(q)}`);if(z.length)L.push(`gêne ${csListe(z)}`);const ro=`tu ne peux plus roquer`;return echec?`Ton roi a bougé : ${ro}.`:L.length?`Ton roi ${L.join(', ')}, et ${ro}.`:`Ton roi a bougé, et ${ro}.`}
 if(D0&&!D1&&m.piece=='r'&&tot>16)return'Ta tour a bougé : tu ne peux plus roquer.';
 if(enf.length&&ply<40)return`${csCap(PM[m.promotion||m.piece])} en ${m.to} enferme ${csListe(enf.map(s=>PM[g.get(s).type]))}.`;
 const nu=ALL.filter(s=>{const p=g.get(s);return p&&p.color==c&&p.type!='k'&&!by(g,s,c).length&&g.moves({verbose:true}).some(x=>x.to==s&&x.captured)}).sort((a,b)=>PVV[g.get(b).type]-PVV[g.get(a).type])[0];if(nu)return`${csCap(at(nu))} est attaqué${csQui(g.get(nu).type)?'e':''}, et rien ne ${csQui(g.get(nu).type)?'la':'le'} défend.`;
 /* 5. le roi expose : un pion devant lui a bouge */
 const fil=s=>s.charCodeAt(0),dev=m.piece=='p'&&Math.abs(fil(m.from)-fil(K))<2&&(c=='w'?m.from[1]>K[1]:m.from[1]<K[1])&&Math.abs(m.from[1]-K[1])<=2,dq=ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'&&p.color==e});if(dev&&dq&&tot>14&&(K[1]==(c=='w'?1:8)||K[1]==(c=='w'?2:7))&&(!/^[de]/.test(K)||/^f/.test(m.from)))return`Ce pion protégeait ton roi, qui est maintenant plus exposé.`;
 /* 6. le coup rate : il prenait quelque chose pour rien */
 if(mieux){const x=new Chess(f).move(mieux);if(x&&x.captured&&x.san!=san){const h=new Chess(f);h.move(x.san);const[v]=echange(h,x.to),w=PVV[x.captured]-v;if(w>=1)return`Tu pouvais prendre ${PN[x.captured]} en ${x.to}${w>=PVV[x.captured]?', sans rien perdre':''}.`}}
 /* 7. le developpement : la meme piece rejoue, ou la dame sort, alors que les autres attendent */
 if(ply<24){const dort=(g,k)=>(k=='w'?['b1','g1','c1','f1']:['b8','g8','c8','f8']).filter(s=>{const p=g.get(s);return p&&p.color==k&&/[nb]/.test(p.type)}).length,a=dort(g,c),b=dort(g,e),cha=m.from[1]!=(c=='w'?'1':'8');if(a>=2&&a>b&&(m.piece=='q'||cha&&/[nb]/.test(m.piece)||m.piece=='p'&&!/[c-f]/.test(m.to[0])))return`${m.piece=='p'?'Ce pion':csCap(PM[m.piece])} joue, mais ${a} de tes cavaliers et fous n'ont pas encore bougé.`}
 /* 8. sinon, la reponse adverse */
 if(r){const t=expl(g.fen(),r,false).split(/(?<=[.!])\s/).find(x=>/fourchette|attaque|échec|se transforme|Il prend/.test(x)&&!/valeur égale|Attention|était attaqué/.test(x));return`L'autre répond <b>${fr(r.san)}</b>.${t?' '+t:''}`}return''}
/*FINC*/
