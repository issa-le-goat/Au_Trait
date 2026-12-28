/* ==== le juge des coups ==== Stockfish note la position, puis le coup joue, depuis la meme position. Le coach et le bilan lisent ces deux notes, avec les memes seuils (QL, biBON) */
let sfQ=Promise.resolve();const sfTour=fn=>{const p=sfQ.then(fn,fn);sfQ=p.catch(()=>{});return p},
/* {s : note vue du camp au trait, m : son meilleur coup, r : la reponse prevue}. seul : ne regarde que ce coup */
sfPv=(f,t,seul)=>sfTour(async()=>{const e=await sfLoad();return new Promise((ok,no)=>{const to=setTimeout(()=>{e.post('stop');no(1)},t+9000);let s=null,pv=[];e.hook(l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound).* pv (.+)/.exec(l);if(m){s=m[1]=='cp'?+m[2]:(+m[2]>0?3e4-+m[2]:-3e4-+m[2]);pv=m[3].trim().split(' ')}if(!l.startsWith('bestmove'))return;clearTimeout(to);if(s===null)return no(1);const g=new Chess(f),j=u=>u?g.move({from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]||'q'}):null,a=j(pv[0]||l.split(' ')[1]);a?ok({s,m:a,r:j(pv[1])}):no(1)});
 e.post('setoption name Skill Level value 20');e.post('setoption name Contempt value 0');e.post('position fen '+f);e.post('go movetime '+t+(seul?` searchmoves ${seul.from+seul.to+(seul.promotion||'')}`:''))})}),
/* la position est lue pendant que le joueur reflechit */
cjM=new Map(),coPrep=f=>{if(!cjM.has(f)){if(cjM.size>5)cjM.clear();cjM.set(f,sfPv(f,900).catch(()=>null))}return cjM.get(f)},
/* c0 : avant le coup, ck : apres, vu de l'autre. null si Stockfish n'est pas la : le petit moteur prend le relais */
coJuge=async(f,m)=>{const calc=async()=>{const a=await coPrep(f);if(!a)return null;const b=a.m.san==m.san?a:await sfPv(f,400,m);let r=b.r;if(!r){const g=new Chess(f);g.move(m.san);r=(await sfPv(g.fen(),150)).m}return{c0:{s:a.s,m:a.m},ck:{s:-Math.min(a.s,b.s),m:r},sf:1}};try{return await Promise.race([calc(),new Promise(y=>setTimeout(()=>y(null),4e3))])}catch(e){return null}},
/* ce que le coup coute, borne comme dans le bilan */
coPerte=(a,b)=>Math.max(0,biB(a)-biB(b));
