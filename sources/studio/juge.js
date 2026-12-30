/* ==== le juge des coups ==== Stockfish note la position, puis le coup joue, depuis la meme position. Le coach et le bilan lisent ces deux notes, avec les memes seuils (QL, biBON) */
let sfQ=Promise.resolve();const /* Stockfish compte les mats en coups, le petit moteur en demi-coups : tout est garde en demi-coups */
sfMat=n=>n>0?3e4-(2*n-1):-3e4-2*n,sfTour=fn=>{const p=sfQ.then(fn,fn);sfQ=p.catch(()=>{});return p},
/* {s : note vue du camp au trait, m : son meilleur coup, r : la reponse prevue}. seul : ne regarde que ce coup */
sfPv=(f,t,seul,min)=>sfTour(async()=>{const e=await sfLoad();return new Promise((ok,no)=>{const to=setTimeout(()=>{e.post('stop');no(1)},t+9000);let s=null,pv=[],pf=0,tours=0;const lance=x=>e.post('go movetime '+x+(seul?` searchmoves ${seul.from+seul.to+(seul.promotion||'')}`:''));e.hook(l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound).* pv (.+)/.exec(l);if(m){s=m[1]=='cp'?+m[2]:sfMat(+m[2]);pv=m[3].trim().split(' ');pf=+(/ depth (\d+)/.exec(l)||[])[1]||pf}if(!l.startsWith('bestmove'))return;/* appareil lent : la reflexion est trop courte pour juger. On continue, le moteur garde ce qu'il a deja vu */if(min&&pf<min&&Math.abs(s||0)<28e3&&tours++<2)return lance(t);clearTimeout(to);if(s===null)return no(1);const g=new Chess(f),j=u=>u?g.move({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]||'q'}):null,a=j(pv[0]||l.split(' ')[1]);a?ok({s,m:a,r:j(pv[1])}):no(1)});
 e.post('setoption name Skill Level value 20');e.post('setoption name Contempt value 0');e.post('position fen '+f);lance(t)})}),
/* la position est lue pendant que le joueur reflechit */
cjM=new Map(),coPrep=f=>{if(!cjM.has(f)){if(cjM.size>5)cjM.clear();cjM.set(f,sfPv(f,900,null,13).catch(()=>null))}return cjM.get(f)},
/* c0 : avant le coup, ck : apres, vu de l'autre. null si Stockfish n'est pas la : le petit moteur prend le relais */
coJuge=async(f,m)=>{const calc=async()=>{let a=await coPrep(f);if(!a)return null;let b=a.m.san==m.san?a:await sfPv(f,400,m,12);
 /* entre un bon coup et une petite faute, on relit les deux coups a temps egal avant de reprocher quoi que ce soit */
 if(b!=a){const d=biB(a.s)-biB(b.s);if(d>=60&&d<200){const x=await sfPv(f,500,a.m,13),y=await sfPv(f,500,m,13);if(y.s>=x.s)a={...a,s:y.s,m,pv:y.pv};else a={...a,s:x.s,pv:x.pv};b=y}}let r=b.r;if(!r){const g=new Chess(f);g.move(m.san);r=(await sfPv(g.fen(),150)).m}return{c0:{s:a.s,m:a.m},ck:{s:-Math.min(a.s,b.s),m:r},sf:1}};try{return await Promise.race([calc(),new Promise(y=>setTimeout(()=>y(null),7e3))])}catch(e){return null}},
/* ce que le coup coute, borne comme dans le bilan */
/* deja perdu de sept points ou plus : une petite difference n'apprend rien */
coPerte=(a,b)=>{const d=Math.max(0,biB(a)-biB(b));return a<=-700&&d<170?0:/* je gagne encore largement : ce n'est pas une gaffe */b>=450&&b<28e3?Math.min(d,90):d};
