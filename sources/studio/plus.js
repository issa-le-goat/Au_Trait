/* ---- sets d'echiquier : [nom, clair, fonce, texture, famille, blanc, contour, noir, contour, trait] */
const N0=['#fff','#111','#111','#000','#fff'],TX=['linear-gradient(transparent,transparent)',
'repeating-linear-gradient(91deg,rgb(60 25 0/.09) 0 2px,transparent 2px 9px,rgb(255 240 210/.1) 9px 11px,transparent 11px 17px)',
'linear-gradient(118deg,transparent 30%,rgb(255 255 255/.28) 31%,transparent 34%,transparent 58%,rgb(0 0 0/.08) 59%,transparent 62%),linear-gradient(64deg,transparent 42%,rgb(255 255 255/.2) 43%,transparent 45%)',
'repeating-linear-gradient(45deg,rgb(255 255 255/.09) 0 3px,transparent 3px 9px)',
'radial-gradient(rgb(0 0 0/.16) 18%,transparent 20%) 0 0/3.125% 3.125%',
'repeating-linear-gradient(0deg,rgb(255 255 255/.1) 0 1px,transparent 1px 3.125%),repeating-linear-gradient(90deg,rgb(255 255 255/.1) 0 1px,transparent 1px 3.125%)',
'radial-gradient(circle at 50% 40%,rgb(255 255 255/.24),transparent 55%,rgb(0 0 0/.28))',
'radial-gradient(1.5px 1.5px at 20% 30%,#fff,transparent),radial-gradient(1.5px 1.5px at 72% 62%,#fff,transparent),radial-gradient(1px 1px at 45% 82%,#fff,transparent),radial-gradient(2px 2px at 86% 14%,#fff,transparent),radial-gradient(1px 1px at 58% 18%,#fff,transparent)',
'repeating-radial-gradient(circle at 0 100%,rgb(255 255 255/.12) 0 2px,transparent 2px 12px)'];
const SETS=[
['Atelier','#e6eee8','#4f8b8d',0,'c'],
['Tournoi','#f2f0dc','#6d9a55',0,'c'],
['Bois de noyer','#ecd3a8','#a8713f',1,'c','#fff6e2','#3a2110','#3b2416','#1c0f07','#e9cfa6'],
['Encre','#f4f4f4','#9aa0a6',0,'c'],
['Bleu nuit','#d5e0ee','#5678a8',0,'c'],
['Pixel vert','#c9dc8b','#6d8f3a',5,'p','#f4ffd2','#24380f','#24380f','#101c05','#c9dc8b'],
['Brique','#f3dccb','#c0674a',3,'c'],
['Lettres','#eceff1','#78909c',0,'l'],
['Marbre gris','#eef0f2','#8d99a5',2,'c','#fff','#39424c','#39424c','#14191e','#dfe5ea'],
['Relief ivoire','#e9e2cf','#8a7a5c',6,'r','#fff8e6','#5d4a28','#4a3a26','#20170c','#d9c79f'],
['Lavande','#eee6f7','#9a82c4',0,'c'],
['Menthe','#e4f7ee','#5fb794',4,'c'],
['Abstrait','#f6efe4','#e0a14a',0,'g','#fff','#1c2b4a','#1c2b4a','#0b1428','#f6efe4'],
['Corail','#ffe6dd','#f0826a',0,'c'],
['Chêne clair','#f3e2c0','#c9a066',1,'c','#fffaf0','#4a3014','#5a3a1c','#2a1808','#f3e2c0'],
['Pixel océan','#bfe6ff','#3a82c4',5,'p','#fff','#0c2f56','#0c2f56','#041a33','#bfe6ff'],
['Ardoise','#cfd8dc','#546e7a',3,'c'],
['Relief glacier','#e3f3fb','#6ba6c6',6,'r','#fff','#2c6384','#24506d','#0d2838','#bfe2f4'],
['Papier journal','#f5f3ee','#c9c4b8',4,'l','#fff','#222','#222','#000','#fff'],
['Cerisier','#fbe4ea','#d2768f',1,'c','#fff','#5b1c30','#5b1c30','#2e0916','#fbe4ea'],
['Désert','#f7e3b5','#d99a4e',8,'c','#fffbef','#5d3510','#6b3d16','#331a05','#f7e3b5'],
['Néon','#2b2f55','#171a35',5,'c','#7df9ff','#0a2a3a','#ff5fa8','#4a0d2c','#ffe0ef'],
['Bauhaus','#f3ecd9','#d8402f',0,'g','#fff','#141414','#141414','#000','#f2c230'],
['Forêt','#dfe8d2','#4d7a4f',1,'c'],
['Relief acajou','#efcfae','#8c3f26',1,'r','#ffeed6','#5a2614','#3d160c','#1a0703','#e2a884'],
['Minuit étoilé','#4a5a8c','#1f2a52',7,'c','#fff','#0d1430','#10183a','#aab6e6','#aab6e6'],
['Pixel lave','#ffc48a','#b8371e',5,'p','#fff3d6','#4a1206','#3a0d05','#160300','#ffb066'],
['Jade','#d6f0e3','#2f8f73',2,'c'],
['Lettres or','#3a3f47','#23272d',3,'l','#f4d58a','#5a4210','#0d0f12','#c9a24a','#f4d58a'],
['Relief émeraude','#d4eede','#1f7a55',6,'r','#f3fff8','#1c5a3f','#0f3d2a','#041a10','#8fd8b5'],
['Bonbon','#ffe3f1','#ff8fc0',4,'c','#fff','#7a1f4c','#7a1f4c','#3d0b24','#ffe3f1'],
['Plan bleu','#3d6fb0','#2a5796',5,'c','#fff','#16355f','#0f2747','#9cc3f5','#9cc3f5'],
['Abstrait nuit','#46506b','#2a3147',0,'g','#ffd166','#1b2030','#ef476f','#1b2030','#ffe2ea'],
['Granit','#c8c8c4','#6c6c68',4,'c','#fff','#222','#222','#000','#d8d8d4'],
['Relief cuivre','#f0d8c4','#a4623c',8,'r','#ffe9d6','#7a4020','#5b2c14','#260f04','#f0b48a'],
['Aurore','#ffe0c7','#c56a8c',6,'c','#fff','#4a1a38','#4a1a38','#230a1a','#ffe0c7'],
['Pixel arcade','#4a3a78','#2a1f4e',5,'p','#ffe14d','#4a3500','#ff4f8b','#4a0822','#fff'],
['Porcelaine','#fbfcff','#8fb0e0',2,'c','#fff','#24488a','#24488a','#0e2450','#fff'],
['Tapis de jeu','#4f9a72','#2c6e4b',4,'l','#fff','#143a26','#101a15','#e9f5ee','#fff'],
['Relief onyx','#a4aab2','#666d77',2,'r','#f7f9fb','#3a3f47','#1c1f24','#000','#c4cad3'],
['Lagon','#d8fbf6','#1fa6a0',8,'c'],
['Automne','#fbe3b8','#b5532a',1,'c','#fffaf0','#4d1f0b','#4d1f0b','#240c03','#fbe3b8'],
['Mosaïque','#f1ead8','#3f7f93',5,'g','#fff','#17323b','#b5472f','#4a1508','#ffe9d0'],
['Éclipse','#4a3f58','#241b30',6,'r','#ffcf7a','#7a4d0c','#8a5cc4','#f0ddff','#f0ddff'],
['Pixel nuit','#55607a','#2b3245',7,'p','#e8f0ff','#1a2033','#0d111d','#8fa3d0','#8fa3d0'],
['Rubis','#ffd9dc','#a3182f',2,'r','#fff1f2','#7a0f22','#4a0512','#1f0006','#ff9aa8'],
['Saphir','#d6e4ff','#1e3f9c',2,'r','#f2f6ff','#1a3478','#0c1c52','#030a24','#93b1ff'],
['Galaxie','#6a4fa3','#2a1a56',7,'r','#f6e9ff','#3a2270','#e0559f','#ffd6ec','#ffe9f5'],
['Or massif','#ffeab0','#b8860b',6,'r','#fffbe8','#8a6200','#4d3500','#1f1500','#ffd85e'],
['Grand maître','#4a4238','#211c17',8,'r','#ffe7a3','#7a5608','#8d1f2b','#ffcf6a','#ffcf6a']];
const need=n=>5*(n-1)**2+10*(n-1),lvOf=x=>{let n=1;while(n<SETS.length&&x>=need(n+1))n++;return n};
const rar=n=>n<16?'Commun':n<31?'Rare':n<44?'Épique':'Légendaire';
const skin=i=>{const s=SETS[i],c=s.length>5?s.slice(5):N0;return{'--sql':s[1],'--sqd':s[2],'--tx':TX[s[3]],'--wf':c[0],'--wo':c[1],'--bf':c[2],'--bo':c[3],'--bl':c[4]}};
const skn=i=>Object.entries(skin(i)).map(([k,v])=>k+':'+v).join(';');
let PFAM='c';const H=k=>PFAM=='c'?k:PFAM+k;
/* familles de pieces */
const PX={P:'............/............/............/.....##...../....####..../....####..../.....##...../....####..../.....##...../....####..../...######.../...######...',R:'............/............/..##.##.##../..########../..########../...######.../...######.../...######.../...######.../...######.../..########../..########..',N:'............/....#..#..../....#####.../...#######../..###.#####./.#########../.###.######../......#####./.....#####../....######../..#########./..#########.',B:'............/.....##...../.....##...../....##.#..../...##.###.../...#.####.../...######.../....####..../.....##...../....####..../..########../..########..',Q:'............/.#...##...#./.#...##...#./.##.####.##./.##########./.##########./..########../...######.../...######.../..########../..########../............',K:'.....##...../....####..../.....##...../..###..###../.##########./.##########./.##########./..########../...######.../..########../..########../............'};
const GE={P:'M14 28a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z',R:'M11 11h23v24H11z',N:'M12 9h12v14h11v13H12z',B:'M22.5 7L35 36H10z',Q:'M22.500 5l5 10 11-2-5 10 5 10-11-2-5 9-5-9-11 2 5-10-5-10 11 2z',K:'M17 6h11v11h10v11H28v10H17V28H7V17h10z'};
const RL={P:[['M95 60a40 40 0 1 1 80 0a40 40 0 1 1-80 0z',60],['M92 250Q116 170 112 108H158Q154 170 178 250Q135 262 92 250z',40]],R:[['M80 250Q98 170 96 100H174Q172 170 190 250Q135 262 80 250z',0],['M72 40H98V58H121V40H149V58H172V40H198V104H72z',0]],B:[['M92 250Q116 190 110 140H160Q154 190 178 250Q135 262 92 250z',0],['M135 24Q190 78 164 136H106Q80 78 135 24z',0],['M122 18a13 13 0 1 1 26 0a13 13 0 1 1-26 0z',0]],Q:[['M88 250Q112 190 108 106H162Q158 190 182 250Q135 262 88 250z',0],['M92 104L70 28 104 52 116 12 135 46 154 12 166 52 200 28 178 104z',0]],K:[['M88 250Q112 190 108 106H162Q158 190 182 250Q135 262 88 250z',0],['M94 104L76 34Q135 12 194 34L176 104z',0],['M127 18V2H112V-14H127V-30H143V-14H158V2H143V18z',0]]};
const SOC='M52 300q-6-26 14-32h138q20 6 14 32q-83 18-166 0z';
(()=>{let o='<defs><linearGradient id="shd" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".12"/><stop offset=".3" stop-color="#fff" stop-opacity=".45"/><stop offset=".6" stop-color="#000" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".42"/></linearGradient></defs>';
 const L={P:'P',R:'T',N:'C',B:'F',Q:'D',K:'R'};
 for(const c of'wb')for(const k of'PRNBQK'){const f=`var(--${c}f)`,s=`var(--${c}o)`,l=c=='w'?'var(--wo)':'var(--bl)';
  o+=`<symbol id="p${c+k}" viewBox="-.5 -.8 13 13.300"><path shape-rendering="crispEdges" fill="${f}" stroke="${s}" stroke-width="1" paint-order="stroke" d="${PX[k].split('/').map((r,y)=>[...r].map((q,x)=>q=='#'?`M${x} ${y}h1.020v1.020h-1.020z`:'').join('')).join('')}"/></symbol>`;
  o+=`<symbol id="g${c+k}" viewBox="0 0 45 45"><path d="${GE[k]}" fill="${f}" stroke="${s}" stroke-width="2.200" stroke-linejoin="round"/>${k=='N'||k=='B'?`<circle cx="${k=='N'?18:22.500}" cy="${k=='N'?16:27}" r="2.600" fill="${l}"/>`:''}</symbol>`;
  o+=`<symbol id="l${c+k}" viewBox="0 0 45 45"><circle cx="22.500" cy="22.500" r="${k=='P'?13:18}" fill="${f}" stroke="${s}" stroke-width="2"/><text x="22.500" y="${k=='P'?28.5:31}" text-anchor="middle" font-family="Gabarito,Figtree,sans-serif" font-weight="800" font-size="${k=='P'?17:24}" fill="${l}">${L[k]}</text></symbol>`;
  const ks=k=='N'?[['M22 10C32.500 11 38.500 18 38 39H15C15 30 25 32.500 23 18z'],['M24 18C24.380 20.910 18.450 25.370 16 27 13 29 13.180 31.340 11 31 9.958 30.060 12.410 27.960 11 28 10 28 11.190 29.230 10 30 9 30 5.997 31 6 26 6 24 12 14 12 14S13.890 12.100 14 10.500C13.270 9.506 13.500 8.500 13.500 7.500 14.500 6.500 16.500 10 16.500 10H18.500S19.280 8.008 21 7C22 7 22 10 22 10L30 14 26 26z']]:RL[k],
   P=(d,w,g)=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round"${g||''}/><path d="${d}" fill="url(#shd)"/>`;
  const vb=k=='P'?'5 -14 260 330':'5 -34 260 344';
  o+=`<symbol id="r${c+k}" viewBox="${vb}">${P(SOC,8)}${P('M66 268q69 14 138 0l-10-20q-59 12-118 0z',7)}${k=='N'?`<g transform="translate(-6 8) scale(6.300)">${ks.map(z=>P(z[0],1.2)).join('')}<path d="M23.500 11C32 12.500 36.500 19 37 38" fill="none" stroke="${l}" stroke-width="1.100" opacity=".7"/><circle cx="14.600" cy="15.700" r="1.300" fill="${l}"/></g>`:ks.map(z=>P(z[0],7)).join('')}</symbol>`}
 const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('width',0);v.setAttribute('height',0);v.style.position='absolute';v.setAttribute('aria-hidden','true');v.innerHTML=o;document.body.prepend(v)})();
function wear(i){P.set=i;PFAM=SETS[i][4];for(const[k,v]of Object.entries(skin(i)))document.documentElement.style.setProperty(k,v)}
const pv=i=>{const f=SETS[i][4],h=k=>f=='c'?k:f+k;return`<span class="pv fix" style="${skn(i).replace(/"/g,"'")}">${[['bR',0,0],['bQ',1,0],['bK',2,0],['bN',3,0],['bP',1,1],['wP',2,2],['wN',0,3],['wB',1,3],['wQ',2,3],['wK',3,3]].map(([k,x,y])=>`<svg style="left:${x*25}%;top:${y*25}%"><use href="#${h(k)}"/></svg>`).join('')}</span>`};

/* ---- coach original */
const kavi=(m='ok',c='')=>`<svg class="kv0 ${c}" viewBox="0 0 48 48" aria-hidden="true"><g stroke="#0b2224" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"><path d="M9 47.200c0-8 6-11.500 14-11.500h7c8 0 12 4.500 12 11.500z" fill="#ff7d5e"/><path d="M22 10C32.500 11 38.500 18 37 38 30 42 20 41 15 38 16 30 25 32.500 23 18z" fill="#fff"/><path d="M24.550 10.400C31 11.500 38.600 18 37.500 37L33 38.500C34 26 31 16 24 12z" fill="#4f8b8d"/><path d="M24 18C24.380 20.910 18.450 25.370 16 27 13 29 13.180 31.340 11 31 10 30.500 9 30 8.500 30 6.500 30 5.997 28 6 26 6 24 12 14 12 14S13.890 12.100 14 10.500C13.270 9.506 13.500 8.500 13.500 7.500 14.500 6.500 16.500 10 16.500 10H18.500S19.280 8.008 21 7C22 7 22 10 22 10L28 14z" fill="#fff"/><path d="M17.500 8.500C22 .5 34 4 32.500 18" fill="none" stroke-width="4.200"/><path d="M17.500 8.500C22 .5 34 4 32.500 18" fill="none" stroke="#ff7d5e" stroke-width="2"/><ellipse cx="30.500" cy="20" rx="4" ry="5.500" fill="#0c3a3e"/><path d="M15 38.500q-1 4 1 8M30 38.500q1 4-.5 8" fill="none"/>${m=='yes'?'<path d="M13 16.500q2.800-3.600 5.600 0" fill="none" stroke-width="1.900"/><path d="M8 26.500q3 3.500 6.500.5" fill="#d43d1f"/>':m=='oups'?'<circle cx="16" cy="16" r="3.400" fill="#fff"/><circle cx="15.600" cy="16.600" r="1" fill="#0b2224"/><path d="M12.500 12.500l5-1.500" stroke-width="1.700"/><ellipse cx="10" cy="27.200" rx="1.400" ry="1.700" fill="#0b2224"/>':'<circle cx="16" cy="16" r="3.200" fill="#fff"/><circle cx="15" cy="16.200" r="1.700" fill="#0b2224" stroke="none"/><circle cx="14.500" cy="15.500" r=".5" fill="#fff" stroke="none"/><path d="M8 27.200q3 1.800 6-.4" fill="none"/>'}</g></svg>`;
const YES=['Propre !','Voilà, ça c\'est du jeu.','Tu progresses, ça se voit.','Exactement l\'idée.','Joli coup d\'œil !','On garde ce rythme.'],NOP=['Pas grave, regarde ce que l\'autre répond.','Presque. Cherche d\'abord les échecs.','On respire, et on reprend.','C\'est en se trompant qu\'on retient.','Compte les attaquants avant de jouer.'];
const pick=a=>a[Math.random()*a.length|0];
let mood='ok';
function coach(){const p=$('#panel');if(!p||p.querySelector('.co')){speak();return}const w=p.querySelector('h2.good'),a=p.querySelector(':scope>.ask'),y=[...p.querySelectorAll(':scope>.say')],m=w?'yes':mood;mood='ok';if(!w&&!a&&!y.length&&m!='oups')return;const d=document.createElement('div'),u=document.createElement('div');d.className='co';d.innerHTML=kavi(m,'in');u.className='bul';d.append(u);
 if(m=='oups'||w){const t=document.createElement('p');t.textContent=pick(w?YES:NOP);u.append(t)}
 if(y.length&&!w){y[0].before(d);u.append(...y)}else if(!u.firstChild&&a){a.replaceWith(d);u.replaceWith(a);a.classList.add('bul')}else if(w||!y.length)p.prepend(d);else y[0].before(d);speak()}
/* voix du telephone */
const SPK={R:'roi ',D:'dame ',T:'tour ',F:'fou ',C:'cavalier '};let sp0='';
const oral=t=>t.replace(/O-O-O/g,'grand roque').replace(/O-O/g,'petit roque').replace(/(\d+)\.(\.\.)?\s*/g,'').replace(/\b([RDTFC])([a-h]?[1-8]?)(x?)([a-h][1-8])/g,(_,k,q,x,c)=>SPK[k]+(x?'prend ':'')+c).replace(/\b([a-h])x([a-h][1-8])/g,'$1 prend $2').replace(/=([DTFC])/g,(_,k)=>' promotion '+SPK[k]).replace(/\+/g,' échec').replace(/#/g,' mat').replace(/[«»]/g,'');
function speak(){const S=window.speechSynthesis,b=document.querySelector('#panel .kv0')&&[...document.querySelectorAll('#panel .co')].filter(c=>!c.querySelector('circle[r="23"]')).map(c=>c.querySelector('.bul').textContent).join(' ');if(!P.vo||!S||!b||b==sp0)return;sp0=b;try{S.cancel();const u=new SpeechSynthesisUtterance(oral(b));u.lang='fr-FR';u.rate=1.05;u.pitch=1.15;const v=S.getVoices().find(v=>/^fr/i.test(v.lang));if(v)u.voice=v;S.speak(u)}catch(e){}}
const vicon=()=>`<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>${P.vo?'<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>':'<path d="M16 9.500l5 5M21 9.500l-5 5"/>'}</svg>`;

/* ---- expliquer un coup a partir de la position */
const PN={p:'le pion',n:'le cavalier',b:'le fou',r:'la tour',q:'la dame',k:'le roi'},PM={p:'ton pion',n:'ton cavalier',b:'ton fou',r:'ta tour',q:'ta dame',k:'ton roi'},PVV={p:1,n:3,b:3,r:5,q:9,k:100};
function hits(g,s){const p=g.get(s),[x,y]=xy(s),o=[];if(!p)return o;const add=(X,Y)=>X>=0&&Y>=0&&X<8&&Y<8&&(o.push(nm(X,Y)),!g.get(nm(X,Y)));
 if(p.type=='p'){const d=p.color=='w'?1:-1;add(x-1,y+d);add(x+1,y+d)}else if(p.type=='n')for(const[a,b]of[[1,2],[2,1],[-1,2],[-2,1],[1,-2],[2,-1],[-1,-2],[-2,-1]])add(x+a,y+b);
 else for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){if(!a&&!b)continue;const di=a&&b;if((p.type=='b'&&!di)||(p.type=='r'&&di))continue;let k=1;while(add(x+a*k,y+b*k)&&p.type!='k')k++}return o}
const ALL=[...Array(64).keys()].map(i=>nm(i%8,i>>3));
const by=(g,s,c)=>ALL.filter(q=>{const p=g.get(q);return p&&p.color==c&&hits(g,q).includes(s)});
/* f: position avant, m: coup, my: est-ce le joueur */
function expl(f,m,my){const g0=new Chess(f),g=new Chess(f),v=g.move({from:m.from,to:m.to,promotion:m.promotion});if(!v)return'';const c=v.color,e=c=='w'?'b':'w',O=my?PM:PN,own=k=>O[k],his=k=>my?PN[k]:PM[k],o=[],up=t=>t[0].toUpperCase()+t.slice(1),at=(s,h)=>(h?his:own)(g.get(s).type)+' en '+s,t=v.promotion||v.piece;
 if(g.in_checkmate())return'Échec et mat ! Le roi est attaqué, et il n\'a plus aucune case où aller.';
 if(v.promotion)o.push(`${up(own('p'))} se transforme en ${PN[v.promotion].slice(3)}.`);
 if(v.captured){const d=by(g0,v.to,e).length,L=PVV[v.captured]-PVV[v.piece];o.push(`${my?'Tu prends':'Il prend'} ${his(v.captured)} en ${v.to}`+(!d?`, que rien ne protégeait.`:L>0?', qui a plus de valeur que la pièce qui prend.':L==0?(typeof echange=='function'&&echange(g,v.to)[0]<PVV[v.captured]?`, et ${my?"l'autre":'tu'} ne peu${my?'':'x'}${my?'t':''} pas reprendre sans perdre plus.`:" : c'est un échange à valeur égale."):'.'))}
 if(/[kq]/.test(v.flags))o.push(`${up(own('k'))} se met à l'abri et la tour entre en jeu.`);
 const gA=by(g,v.to,e),gD=by(g,v.to,c),safe=!gA.length||(gD.length&&Math.min(...gA.map(s=>PVV[g.get(s).type]))>=PVV[t]);
 const T=hits(g,v.to).filter(s=>{const p=g.get(s);return p&&p.color==e&&(p.type=='k'||PVV[p.type]>PVV[t]||(p.type!='p'&&!by(g,s,e).length))}).sort((a,b)=>PVV[g.get(b).type]-PVV[g.get(a).type]);
 if(safe&&T.length>1)o.push(`C'est une fourchette : ${own(t)} attaque ${at(T[0],1)} et ${at(T[1],1)} en même temps.`);
 else{if(g.in_check())o.push("C'est échec : il faut répondre tout de suite.");else if(safe&&T.length)o.push(`${v.captured?'De là, ':''}${v.captured?own(t):up(own(t))} attaque ${at(T[0],1)}.`)}
 if(!safe&&v.captured&&PVV[v.captured]<PVV[t])o.push(`Mais ${own(t)} peut être repris${/[rq]/.test(t)?'e':''} : c'est un sacrifice.`);
 if(!safe&&!v.captured&&PVV[t]>1)o.push(`Attention, ${own(t)} peut être pris${/[rq]/.test(t)?'e':''} en ${v.to}.`);
 if(o.length<2&&!v.captured){const a0=by(g0,v.from,e);if(PVV[v.piece]>1&&v.piece!='k'&&safe&&a0.length&&(!by(g0,v.from,c).length||Math.min(...a0.map(s=>PVV[g0.get(s).type]))<PVV[v.piece]))o.push(`${up(own(v.piece))} était attaqué${/[rq]/.test(v.piece)?'e':''} et se met en sécurité.`);
  const D=hits(g,v.to).find(s=>{const p=g.get(s);return p&&p.color==c&&p.type!='k'&&by(g0,s,e).length&&!by(g0,s,c).length});if(D)o.push(`${o.length?'Et il':'Ce coup'} protège ${at(D)}.`)}
 if(!o.length){const H=v.from[1]==(c=='w'?1:8),n=g0.history().length,mid=['d4','e4','d5','e5'],ce=hits(g,v.to).filter(s=>mid.includes(s)),fl=ALL.filter(s=>s[0]==v.to[0]&&(g.get(s)||{}).type=='p');
  if(v.piece=='p'&&mid.includes(v.to))o.push(`${up(own('p'))} prend sa place au centre et ouvre le passage à d'autres pièces.`);
  else if(/[nb]/.test(v.piece)&&H)o.push(`${up(own(v.piece))} sort de sa case de départ`+(ce.length?` et surveille ${ce.slice(0,2).join(' et ')}.`:'.'));
  else if(v.piece=='r'&&!fl.length)o.push(`${up(own('r'))} se place sur une colonne sans pion : elle peut aller loin.`);
  else if(g0.in_check())o.push(v.piece=='k'?`${up(own('k'))} sort de l'échec.`:`${up(own(v.piece))} se met devant le roi pour bloquer l'échec.`);
  else if(v.piece=='k')o.push(ALL.filter(s=>g.get(s)).length<13?`${up(own('k'))} avance : quand il reste peu de pièces, le roi aussi doit participer.`:`${up(own('k'))} change de case, sans roquer.`);
  else if(v.piece=='p'){const r=c=='w'?+v.to[1]:9-v.to[1];o.push(r>5?`${up(own('p'))} avance vers la promotion : il reste ${8-r} case${8-r>1?'s':''}.`:`${up(own('p'))} avance`+(hits(g,v.to).length?` et surveille ${hits(g,v.to).slice(0,2).join(' et ')}.`:'.'))}
  else o.push(ce.length?`${up(own(v.piece))} surveille le centre : ${ce.slice(0,2).join(' et ')}.`:`${up(own(v.piece))} change de place, sans menace directe.`)}
 return o.slice(0,2).join(' ')}
/* commentaire ecrit, si la partie suit une ouverture de l'appli */
const bookSay=l=>{for(const o of OPENINGS)for(const v of o.vars)if(!o.vs&&v.mv.length>=l.length&&l.every((s,i)=>v.mv[i][0]==s))return o.name;return''};
const QL=x=>x<30?['Excellent','q0']:x<80?['Bon coup','q1']:x<170?['Imprécision','q2']:x<330?['Erreur','q3']:['Gaffe','q4'];

/* ---- experience */
const today=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const day=()=>{if(!P.day||P.day.d!=today())P.day={d:today(),v:0,p:0,m:0};return P.day};
if(P.xp==null){P.xp=Object.values(P.o).reduce((a,v)=>a+(v==2?70:20),0)+Object.keys(P.p).length*15+Object.keys(P.m).length*60}
P.set=Math.min(P.set||0,lvOf(P.xp)-1);
function gain(n,k){const a=lvOf(P.xp),b0=P.xp,D=day();D[k]++;P.xp+=n;let bonus=0;if(!D.ok&&D.v>=1&&D.p>=5&&D.m>=1){D.ok=1;bonus=50;P.xp+=50}const b=lvOf(P.xp);save();
 document.querySelector('.xpt')?.remove();const L=need(a),R=a<SETS.length?need(a+1):L+1,pc=x=>Math.max(0,Math.min(1,(x-L)/(R-L))),e=document.createElement('div');e.className='xpt';e.setAttribute('role','status');e.innerHTML=`<b>+${n+bonus} XP</b><span>${bonus?'Programme du jour terminé !':'Niveau '+a}</span><i><u style="transform:scaleX(${pc(P.xp)})"></u></i>`;document.body.append(e);an(e,[{transform:'translate(-50%,-140%) scale(.8,1.2)'},{transform:'translate(-50%,12%) scale(1.08,.9)',offset:.6},{transform:'translate(-50%,0)'}],{duration:420});an(e.querySelector('u'),[{transform:`scaleX(${pc(b0)})`},{transform:`scaleX(${pc(P.xp)})`}],{duration:700,delay:250,fill:'backwards'});
 setTimeout(()=>{const m=an(e,[{transform:'translate(-50%,0)'},{transform:'translate(-50%,-160%)'}],{duration:220,easing:'ease-in',fill:'forwards'});m?m.onfinish=()=>e.remove():e.remove()},2100);
 if(b>a&&A.ch){A.ul=A.ul||a;return}if(!A.ch&&(b>a||A.ul)){const a1=A.ul||a;A.ul=0;setTimeout(()=>unlock(a1,b),900)}}
function unlock(a,b){document.querySelector('.unl')?.remove();const e=document.createElement('div'),i=b-1;e.className='unl';e.setAttribute('role','dialog');e.setAttribute('aria-modal','true');e.setAttribute('aria-label','Set débloqué');e.innerHTML=`<div>${kavi('yes','in')}<h2>Niveau ${b}</h2><p>${b-a>1?`${b-a} sets débloqués, dont`:'Set débloqué :'} <b>${SETS[i][0]}</b></p>${pv(i)}<div class="two"><button data-x="0">Plus tard</button><button data-x="1" class="pri">Équiper</button></div></div>`;document.body.append(e);const bx=e.firstChild;an(bx,[{transform:'translateY(60px) scale(.8,1.1)',opacity:0},{transform:'translateY(-6px) scale(1.04,.96)',opacity:1,offset:.6},{transform:'none',opacity:1}],{duration:420});e.querySelector('.pri').focus();
 e.onclick=v=>{const t=v.target.closest('button');if(!t&&v.target!=e)return;if(t&&t.dataset.x=='1'){wear(i);save();if($('#board'))B.redo();else route()}e.remove()};e.onkeydown=v=>{if(v.key=='Escape')e.remove()}}
function pageS(){const l=lvOf(P.xp),a=need(l),b=l<SETS.length?need(l+1):a;
 list('sets',top_('Sets',`Niveau ${l}. ${l<SETS.length?`Encore ${b-P.xp} XP pour «\u00a0${SETS[l][0]}\u00a0».`:'Tu as tout débloqué !'}`,'','aR')+`<div class="xpb"><i style="transform:scaleX(${l<SETS.length?(P.xp-a)/(b-a):1})"></i></div></div></header><div class="g"><div class="in"><div class="co" style="padding-top:22px">${kavi('ok','in')}<p class="bul">${l} set${l>1?'s':''} sur ${SETS.length}. Une variante par cœur rapporte 50 XP, un problème de 10 à 30, un premier mat 60. Le programme du jour ajoute 50.</p></div><div class="grid sets">${SETS.map((s,i)=>`<button class="it${i<l?'':' lk'}" ${i<l?`data-set="${i}" aria-pressed="${P.set==i}"`:'disabled'}>${pv(i)}<h3>${s[0]}</h3><span class="st ${P.set==i?'done':''}">${i<l?(P.set==i?'Équipé':rar(i+1)):`Niveau ${i+1}, ${rar(i+1).toLowerCase()}`}</span></button>`).join('')}</div></div></div>`);
 $('.sets').onclick=e=>{const b=e.target.closest('[data-set]');if(!b)return;wear(+b.dataset.set);save();document.querySelectorAll('[data-set]').forEach(x=>{const o=+x.dataset.set==P.set;x.setAttribute('aria-pressed',o);const t=x.querySelector('.st');t.textContent=o?'Équipé':rar(+x.dataset.set+1);t.classList.toggle('done',o)});an(b.querySelector('.pv'),[{transform:'none'},{transform:'scale(1.08,.88)',offset:.3},{transform:'scale(.94,1.07)',offset:.6},{transform:'none'}],{duration:420})}}

/* ---- programme du coach */
const ORD=[['italienne','contre-scandinave','londres','caro-kann','scandinave','ecossaise'],['italienne','caro-kann','contre-sicilienne','londres','contre-londres','ecossaise','francaise','alien'],['espagnole','sicilienne','gambit-dame','est-indienne','moderne','contre-caro','contre-est-indienne']];
function plan(){const L=P.lvl||0,o=[...ORD[L],...OPENINGS.map(o=>o.id)];let v;for(const id of o){const O=OPENINGS.find(o=>o.id==id),i=O.vars.findIndex((_,i)=>P.o[id+'-'+i]!=2);if(i>=0){v=['o-'+id+'-'+i,O.name+' : '+O.vars[i].name];break}}
 const q=PUZZLES.filter(p=>p.c!='pion'&&!P.p[p.k]),cs=['mats','fourchettes','clouages','echanges','avantage','promotion','enfilades','decouvertes','celebres'],c=cs[new Date().getDate()%cs.length],z=q.find(p=>p.c==c&&LV(p)>=L)||q.find(p=>LV(p)>=L)||q[0]||PUZZLES[0];
 const m=['Q','RR','R','BB','BN'].map(i=>MATES.find(m=>m.id==i)).find(m=>!P.m[m.id]),kp=PUZZLES.find(p=>p.c=='pion'&&!P.p[p.k]);
 return[['v',1,v||['ouvertures','Réviser une ouverture'],'Une variante'],['p',5,['p-'+z.i,CATS.find(x=>x[0]==z.c)[1]],'Cinq problèmes'],['m',1,m?['m-'+m.id,m.name]:kp?['p-'+kp.i,'Roi et pion, sans pat']:['mats','Refaire un mat'],'Une finale']]}
function coachCard(){if(P.lvl==null)return`<div class="co big0">${kavi('ok','in')}<div class="bul"><b>Salut, moi c'est Kavi, ton coach.</b> Je te prépare un programme chaque jour. Tu joues comment ?<div class="lv">${['Je débute','Je joue souvent','Je joue en club'].map((t,i)=>`<button data-lvl="${i}">${t}</button>`).join('')}</div></div></div>`;
 const D=day(),pl=plan();return`<div class="co big0">${kavi(D.ok?'yes':'ok','in')}<div class="bul"><b>${D.ok?'Programme fini, bravo !':'Ton programme du jour'}</b> ${D.ok?'Reviens demain, ou continue pour débloquer des sets.':'+50 XP si tu fais les trois.'}</div></div><div class="pl">${pl.map(([k,n,[h,t],l])=>{const x=Math.min(n,D[k]);return`<button data-go="${h}" class="${x>=n?'ok':''}"><i aria-hidden="true"></i><span><b>${l}</b><small>${t}</small></span><em>${x}/${n}</em></button>`}).join('')}</div><button class="chg" id="chg">Changer mon niveau</button>`}

/* ---- videos : liens directs, tutos seulement. [id, titre, chaine verifiee ou serie connue, langue] */
const G='GothamChess',I='Remote Chess Academy (GM Igor Smirnov)',BF='Blitzstream Facile',BZ='Échecs - Blitzstream',JS='Julien Song',VID={
italienne:[['hLFSufXxtuI','WIN IN 8 MOVES, The Fried Liver Attack',G],['fG52OQytDxc','Learn the Evans and Nakhmanson Gambit',G]],
espagnole:[['fi0fT2Wo1_0',"Débutant aux échecs : je te donne les clés pour comprendre l'espagnol",BF,'fr'],['xD0iTgHMQVQ','Ruy Lopez Chess Opening Explained in 10 Minutes',I]],
ecossaise:[['Zj3SeQiiibo',"Apprendre facilement l'ouverture écossaise en 30 minutes",BZ,'fr'],['OoY9RCBD5JI','Apprendre sa première ouverture par la pratique : écossaise, 500-1000 Elo',BF,'fr'],['9rb0YCSwq1U',"Apprendre l'ouverture écossaise par la pratique, 1400-1800",BF,'fr']],
'gambit-dame':[['ilYlJrJ6ZTM','Le GAMBIT DAME, ma botte secrète pour monter à 1000 Elo',BF,'fr'],['DV1TrVzK01k','Comprendre les plans stratégiques de 1.d4 pour les 2 couleurs',BF,'fr'],['mtsabsZ4wG4',"How To Play The Queen's Gambit",G]],
londres:[['fn3QQ8hvsgo','Apprendre le système de Londres de 1000 à 1400 Elo',BF,'fr'],['49H728S_VjM','Learn the London System',G]],
sicilienne:[['_ywy3_uNwtw',"L'ouverture sicilienne : maîtrisez ces plans essentiels",BF,'fr'],['HItheEOwgl4',"Gagner avec la sicilienne (et l'anglaise) à 1300 Elo",BF,'fr'],['qM4e7g2RukI','The Sicilian Defense',G]],
francaise:[['5pec-u6PSvA','Learn the French Defense',G]],
'caro-kann':[['TUqLZt1s7AU',"Comprendre la Caro-Kann d'avance, 1000-1500 Elo",BF,'fr'],['rmbU97iftC8','Learn the Caro-Kann Defense',G],['HvER2idtW6M','Learn the Caro-Kann in 15 Minutes',I]],
scandinave:[['sKoBj-kL0hg','Learn the Scandinavian Defense in 15 Minutes',I]],
'est-indienne':[['rJ8LqYZZvnc',"Punish 1.d4 With The King's Indian Defense",I],['dM2AKqzRM84',"The King's Indian is actually EASY if you learn this",I]],
alien:[['S6dozy6euxc','Crush EVERYONE with the Alien Gambit!',G]],
moderne:[['slNeLTit2J8','Modern Defense: Ideas, Principles and Common Variations','Hanging Pawns']],
'contre-italienne':[['rzipGOopnKA','1.e4 e5 avec les noirs, sans théorie, que les plans, à 1200 Elo',BZ,'fr']],
'contre-espagnole':[['oJtGo8EuCn4','This TRICKY Gambit Brutally Punishes the Ruy Lopez',I]],
'contre-gambit-dame':[['cs54KXnGc-0','Learn the Slav Defense',G],['ETG8cCyvnAg',"Queen's Gambit Strategy for Black",I]],
'contre-londres':[['8o9ogMO-q0s','Comment GAGNER contre le système de Londres',BF,'fr'],['RsN0_AADrAE','Crush the LONDON System As Black with the Indian game',I]],
'contre-sicilienne':[['TAHcdM0UPrY','Attaquer contre la sicilienne : un bijou tactique et pédagogique',BZ,'fr']],
'contre-francaise':[['ntFLx-biM2Q','Une superbe IDÉE SIMPLE contre la FRANÇAISE',BZ,'fr'],['spGOTVi09Tw','How to CRUSH The French and Caro Kann','Eric Rosen']],
'contre-caro':[['U43qc4v9wC4','Un répertoire agressif contre la Caro-Kann',BZ,'fr'],['9E9eDY1jNOs','Two Knights Variation: How to CRUSH the Caro-Kann with Traps!',I]],
'contre-scandinave':[['-kC7psyKG0s','Learn to Beat the Scandinavian Defense',I]],
'contre-moderne':[['-JCU20s-7N8','Beat the Pirc Defense with This Opening Trick (la Pirc est la cousine de la moderne)',I]],
debut:[['2lVsIoSJMpk',"Mon premier répertoire d'ouvertures quand je débute",JS,'fr'],['9JM1Eo6izRo','La MEILLEURE ouverture quand on DÉBUTE aux échecs',JS,'fr'],['eu6M25QuU7Q','Une ouverture très facile contre e4 pour débutants',BZ,'fr']]};
const vrow=([id,t,c,l])=>`<a href="https://www.youtube.com/watch?v=${id}" target="_blank" rel="noopener"><i class="ply" aria-hidden="true"></i><span><b lang="${l||'en'}">${t}</b><span class="cha">${c}</span><small>YouTube, ${l?'en français':'en anglais'}</small></span></a>`;
const vids=o=>{const v=VID[o.id];return`<h2 class="sec">${o.vs?'Vidéos pour la contrer':'Tutos vidéo'}</h2>${v?`<div class="vd">${v.map(vrow).join('')}</div><p class="foot">Les vidéos s'ouvrent sur YouTube et appartiennent à leurs auteurs.</p>`:'<p class="foot">Pas encore de tuto d\'une grande chaîne sur ce sujet précis.</p>'}`};
const vdeb=()=>`<h2 class="sec">Vidéos pour débuter</h2><div class="vd">${VID.debut.map(vrow).join('')}</div>`;
/* ---- curseur qui s'ecrase et s'etire */
function slide(t,a,b){const s=Math.abs(b-a),dr=b>a;t.style.setProperty('--i',b);if(!s||calm())return;t.style.transformOrigin='50% 50%';const x=v=>`translateX(${v*100}%) `;t.getAnimations().forEach(m=>m.cancel());
 an(t,[{transform:x(a)+'scale(1,1)',easing:'ease-in'},{transform:x(a+(b-a)*.12)+'scale(.86,1.1)',offset:.14,easing:'cubic-bezier(.4,0,.3,1)'},{transform:x(a+(b-a)*.55)+`scale(${1.35+.25*s},.68)`,offset:.42},{transform:x(b+(dr?.05:-.05))+'scale(.8,1.16)',offset:.66,easing:'ease-out'},{transform:x(b)+'scale(1.09,.92)',offset:.83},{transform:x(b)+'scale(1,1)'}],{duration:520,easing:'linear'})}
function drag(el,t,n,cur,set){let d=null;el.onpointerdown=e=>{d={x:e.clientX,l:e.clientX,m:0,c:cur()}};
 el.onpointermove=e=>{if(!d)return;const w=t.offsetWidth,dx=e.clientX-d.x;if(!d.m&&Math.abs(dx)<7)return;if(!d.m){d.m=1;el.setPointerCapture(e.pointerId)}const v=Math.min(26,Math.abs(e.clientX-d.l));d.l=e.clientX;let p=d.c+dx/w,o=p<0?-p:p>n-1?p-n+1:0;p=Math.max(-.08,Math.min(n-.92,p));d.p=p;const k=calm()?0:v/26*.35+Math.min(.18,o*.4);t.style.transition='none';t.style.transform=`translateX(${p*100}%) scale(${1+k},${1-k*.6})`};
 const up=()=>{if(!d)return;const q=d;d=null;t.style.transform='';t.style.transition='';if(q.m){const b=Math.max(0,Math.min(n-1,Math.round(q.p)));el.dataset.mv=1;setTimeout(()=>delete el.dataset.mv,40);set(b,q.p)}};el.onpointerup=el.onpointercancel=up}

/* ---- bots */
const LVL=[{d:1,n:260,b:.45,g:900,t:300},{d:1,n:150,b:.28,g:600,t:300},{d:2,n:110,b:.2,g:420,t:500},{d:2,n:60,b:.1,g:300,t:500},{d:3,n:50,b:.07,g:220,t:900},{d:3,n:25,b:.03,g:150,t:900},{d:5,t:500},{t:1300},{sf:11,t:1500},{sf:13,t:1800},{sf:18,t:2500},{sf:20,t:1500},{sf:20,t:3000}],LNM=['Premier pas','Débutant','Amateur','Joueur du dimanche','Régulier','Solide, vers 1700','Fort, vers 1900','Très fort, vers 2000','Vers 2300','Vers 2500','Vers 2800','Force réelle inconnue…','Plus de 3000'];
const BOTS=[
{id:'pepin',n:'Pépin',p:'P',c:'#7fb069',l:0,bk:[],d:'Il vient d\'apprendre les règles.',hi:['Salut ! Le cheval, il fait un L, c\'est ça ?'],cap:['Oh, je peux prendre ça ?','Miam.'],chk:['Échec ! Je crois…'],bad:['Tu me le donnes ? Merci !'],w:['J\'ai gagné ? J\'ai gagné !'],x:['Bien joué, tu m\'apprends ?']},
{id:'roque',n:'Tonton Roque',p:'R',c:'#c98b4a',l:1,bk:['italienne','ecossaise'],d:'Il roque toujours, il râle souvent.',hi:['Assieds-toi. Et on roque avant le dixième coup, hein.'],cap:['De mon temps, on défendait ses pièces.'],chk:['Échec, mon grand.'],bad:['Tu as vu ce que tu laisses traîner ?'],w:['L\'expérience, que veux-tu.'],x:['Bon. C\'est le café, il était froid.']},
{id:'dia',n:'Dia la Diagonale',p:'B',c:'#b5628f',l:2,bk:['italienne','scandinave'],d:'Elle adore les fous et les pièges.',hi:['Surveille tes diagonales.'],cap:['Ça passait tout droit.','En diagonale, comme prévu.'],chk:['Échec, de loin.'],bad:['Tu avais oublié mon fou ?'],w:['Une diagonale suffit.'],x:['Tu as fermé toutes mes lignes. Respect.']},
{id:'zorg',n:'Zorg',p:'N',c:'#4aa564',l:4,bk:['alien','sicilienne'],d:'Venu d\'ailleurs, il sacrifie en f7 dès qu\'il peut.',hi:['Terrien. Montre-moi ton f7.'],cap:['Échantillon prélevé.'],chk:['Contact établi.'],bad:['Erreur détectée.'],w:['Ta planète est à moi.'],x:['Je remonte au vaisseau. Bien joué.']},
{id:'kavi',n:'Kavi',p:'K',c:'#ff7d5e',l:3,bk:['italienne','caro-kann','londres','gambit-dame'],d:'Ton coach. Contre lui aussi, chaque coup est expliqué.',hi:['On joue tranquille. Si tu te rates, je te montre.'],cap:['Je prends, regarde pourquoi c\'était possible.'],chk:['Échec. Cherche les trois parades : fuir, prendre, s\'interposer.'],bad:['Attends, regarde ce que tu laisses.'],w:['Bonne partie. On refait celle-là ensemble ?'],x:['Là, tu m\'as eu. Je suis fier de toi !']},
{id:'muraille',n:'Muraille',p:'R',c:'#5d7f99',l:5,bk:['francaise','est-indienne','londres'],d:'Solide, patiente. Elle attend ta faute.',hi:['Prends ton temps. Moi, j\'en ai.'],cap:['Un de moins.'],chk:['Échec.'],bad:['Voilà la faute que j\'attendais.'],w:['Rien ne presse, tout arrive.'],x:['Tu as trouvé la fissure.']},
{id:'ivoire',n:'Dame Ivoire',p:'Q',c:'#8a6bc9',l:6,bk:['espagnole','sicilienne','gambit-dame'],d:'Élégante et sans pitié.',hi:['Commençons, veux-tu ?'],cap:['Merci, c\'est trop aimable.'],chk:['Échec, naturellement.'],bad:['Quel dommage.'],w:['Une belle partie. Pour moi.'],x:['Je m\'incline. Remarquable.']},
{id:'onyx',n:'Maître Onyx',p:'K',c:'#2f3a40',l:7,bk:['espagnole','sicilienne','est-indienne','gambit-dame'],d:'Le boss. Il réfléchit plus d\'une seconde.',hi:['Joue.'],cap:['Prévu.'],chk:['Échec.'],bad:['C\'est terminé.'],w:['Suivant.'],x:['… Encore une.']},
{id:'volta',n:'Volta',p:'N',c:'#c9502f',l:8,bk:['sicilienne','est-indienne','ecossaise'],d:'Attaque à toute vitesse. Ton roi n\'aura pas la paix.',hi:['Attache ta ceinture.'],cap:['Une étincelle.','Et de une.'],chk:['Échec. Tu sens le courant ?'],bad:['Court-circuit.'],w:['Disjoncté.'],x:['Tu m\'as débranchée. Chapeau.']},
{id:'quartz',n:'Professeur Quartz',p:'B',c:'#3f6f9c',l:9,bk:['espagnole','gambit-dame','caro-kann'],d:'Précis, froid, sans une seule imprécision gratuite.',hi:['Vérifions ta préparation.'],cap:['Conforme au calcul.'],chk:['Échec, comme démontré.'],bad:['Réfutation immédiate.'],w:['Ce qu\'il fallait démontrer.'],x:['Je dois revoir mes équations.']},
{id:'obsi',n:'Reine Obsidienne',p:'Q',c:'#1d1626',l:10,bk:['espagnole','sicilienne','est-indienne','londres'],d:'Le niveau d\'un champion du monde. Tenir vingt coups, c\'est déjà beau.',hi:['Approche, si tu l\'oses.'],cap:['À genoux.'],chk:['Ton roi m\'intéresse.'],bad:['Tu viens de perdre, tu ne le sais pas encore.'],w:['Comme tous les autres.'],x:['Impossible.']},
{id:'odette',n:'Mamie Odette',p:'P',c:'#e6b8c4',l:11,bk:[],d:'Elle tricote et découvre les échecs. Elle est toute gentille.',hi:['Oh, un joli damier ! Tu m\'expliques, mon petit ?'],cap:['Oh pardon, elle était à toi celle-là ?','Je la mets dans mon panier.','Une maille à l\'endroit, une tour à l\'envers.'],chk:['Je crois qu\'on dit « échec », c\'est ça ?','Il a l\'air fatigué, ton roi.'],bad:['C\'est gentil de me laisser gagner.','Oh. Mon pauvre petit.'],w:['Je t\'avais fait des biscuits. Je les garde.'],x:['… Qui t\'a aidé ?']},
{id:'stockfish',n:'Stockfish 10',p:'R',c:'#2b6e4f',l:12,bk:[],d:'Le vrai moteur libre, sans aucune limite. Aucun humain ne le bat.',hi:['Moteur prêt.'],cap:['Capture.'],chk:['Échec.'],bad:['Évaluation en forte hausse.'],w:['Partie terminée.'],x:['Résultat inattendu.']}];
const face=(b,m='ok')=>b.id=='kavi'?kavi(m,'in'):`<svg class="kv0 in fix" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="${/^#[0-9a-f]{6}$/i.test(b.c)?b.c:'#4f8b8d'}"/><use href="#rw${b.p}" x="5" y="3" width="38" height="42"/>${b.id=='odette'?'<g fill="none" stroke="#0b2224" stroke-width="1.300"><circle cx="21" cy="13.500" r="3" fill="#fff"/><circle cx="28" cy="13.500" r="3" fill="#fff"/><path d="M24 13.500h1"/></g><circle cx="24.500" cy="6" r="3.600" fill="#c9ced3" stroke="#0b2224" stroke-width="1.200"/><circle cx="21" cy="13.700" r=".9"/><circle cx="28" cy="13.700" r=".9"/>':''}</svg>`;
const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const bots=()=>P.bot?[...BOTS,{...P.bot,id:'perso',mine:1,bk:[]}]:BOTS;
/* moteur dans un fil a part, sinon sur la page */
let wk,wn=0,E0;const wq={};
function ask(o){return new Promise(res=>{const loc=()=>setTimeout(()=>{E0=E0||ENG();res(E0.think(o))},30);if(wk===undefined)try{wk=new Worker(URL.createObjectURL(new Blob([`const E=(${ENG})();onmessage=e=>postMessage([e.data[0],E.think(e.data[1])])`],{type:'text/javascript'})));wk.onmessage=e=>{const f=wq[e.data[0]];delete wq[e.data[0]];if(f)f.res(e.data[1])};wk.onerror=()=>{wk=null;for(const k in wq){const f=wq[k];delete wq[k];f.loc()}}}catch(e){wk=null}
 if(wk){const k=++wn;wq[k]={res,loc};wk.postMessage([k,o])}else loc()})}
/* Stockfish 10 (GPL), charge seulement si on affronte un bot de plus de 2000 */
let sfP;const sfLoad=()=>sfP=sfP||(async()=>{const up=(post,hook)=>new Promise((ok,no)=>{const to=setTimeout(()=>no(1),15000);hook(l=>{if(/^uciok/.test(l)){clearTimeout(to);ok()}});post('uci')});
 const wrap=(post,on)=>{let f=()=>{};on(l=>f(String(l)));return{post,hook:g=>f=g}};
 const src=await fetch('stockfish.asm.js').then(r=>{if(!r.ok)throw 0;return r.text()}).catch(()=>null);
 for(const mk of[()=>new Worker(URL.createObjectURL(new Blob([src],{type:'text/javascript'}))),()=>new Worker('stockfish.asm.js')])try{if(!src)break;const w=mk(),e=wrap(c=>w.postMessage(c),g=>w.onmessage=m=>g(m.data));await Promise.race([up(e.post,e.hook),new Promise((_,no)=>w.onerror=()=>no(1))]);return e}catch(e){}
 await new Promise((ok,no)=>{const t=document.createElement('script');t.src='stockfish.asm.js';t.onload=ok;t.onerror=no;document.head.append(t)});const k=window.STOCKFISH();const e=wrap(c=>k.postMessage(c),g=>k.onmessage=m=>g(m&&m.data!=null?m.data:m));await up(e.post,e.hook);return e})().catch(e=>{sfP=null;throw e});
async function askSF(o){const e=await sfLoad();return new Promise((ok,no)=>{const to=setTimeout(()=>no(1),o.t+15000);e.hook(l=>{if(l.startsWith('bestmove')){clearTimeout(to);const u=l.split(' ')[1];ok({m:{from:u.slice(0,2),to:u.slice(2,4),promotion:u[4]}})}});e.post('setoption name Skill Level value '+o.sf);e.post('position fen '+o.fen);e.post('go movetime '+o.t)})}
function pageJ(){const f=A.from&&OPENINGS.find(o=>o.id==A.from.o),G=P.game;P.bc=P.bc||'w';
 list('jouer',top_('Jouer',f?`Tu reprends après : ${f.vars[A.from.n].name}.`:'Choisis ton adversaire. Kavi t\'explique chaque coup, les tiens et les siens.','','aK')+`${G?'<button class="act" id="res">Reprendre ma partie</button>':''}</div></header><div class="g"><div class="in">${f?`<p class="trap" style="margin-top:20px">Position de départ : <b>${f.name}</b>, tu joues les ${f.side=='w'?'blancs':'noirs'}. <button id="nof" style="text-decoration:underline;min-height:44px">Repartir de zéro</button></p>`:`<h2 class="sec">Ta couleur</h2><div class="chips" id="bc" role="group" aria-label="Couleur">${[['w','Blancs'],['b','Noirs'],['?','Au hasard']].map(([k,t])=>`<button data-c="${k}" aria-pressed="${P.bc==k}">${t}</button>`).join('')}</div>`}${[['Adversaires',b=>b.l<8],['Au-delà des 2000',b=>b.l>7]].map(([ti,ff])=>`<h2 class="sec">${ti}</h2>${ti[0]=='A'&&ti[1]=='u'?'<p class="foot">Ceux-là jouent avec Stockfish. Leur niveau Elo est celui des classements de moteurs, il ne correspond pas exactement à chess.com.</p>':''}<div class="bl">${bots().filter(ff).map(b=>`<button data-bot="${b.id}">${face(b)}<span><b>${esc(b.n)}</b><small>${esc(b.d||'Ton bot')}</small><em aria-label="${b.l<8?`Niveau ${b.l+1} sur 8`:LNM[b.l]}">${[...Array(8)].map((_,i)=>`<i class="${i<=b.l?'on':''}"></i>`).join('')}<span>${LNM[b.l]}${(P.bw||{})[b.id]?', battu':''}</span></em></span></button>`).join('')}</div>`).join('')}<p class="foot">Stockfish 10, version JavaScript de Nathan Rugg, logiciel libre sous licence GPL v3 : <a href="https://github.com/nmrugg/stockfish.js" target="_blank" rel="noopener" style="color:inherit">code source</a>, <a href="stockfish-licence.txt" target="_blank" rel="noopener" style="color:inherit">licence</a>.</p><button class="act" id="mkb">${P.bot?'Modifier mon bot':'Créer mon bot'}</button></div></div>`);
 if(G)$('#res').onclick=()=>go('partie');if(f)$('#nof').onclick=()=>{A.from=null;pageJ()};else $('#bc').onclick=e=>{const b=e.target.closest('button');if(b){P.bc=b.dataset.c;save();document.querySelectorAll('#bc button').forEach(x=>x.setAttribute('aria-pressed',x==b))}};
 $('#list>.g:not(.top)>.in').onclick=e=>{const b=e.target.closest('[data-bot]');if(!b)return;const me=f?f.side:P.bc=='?'?(Math.random()<.5?'w':'b'):P.bc;P.game={b:b.dataset.bot,me,m:f?f.vars[A.from.n].mv.map(x=>x[0]):[]};A.from=null;save();go('partie')};$('#mkb').onclick=()=>go('mon-bot')}
function pageMB(){const b=P.bot||{n:'',d:'',p:'N',c:'#4f8b8d',l:2,hi:[''],cap:[''],chk:[''],bad:[''],w:[''],x:['']},Q=[['hi','Au début de la partie'],['cap','Quand il prend une pièce'],['chk','Quand il donne échec'],['bad','Quand tu fais une gaffe'],['w','Quand il gagne'],['x','Quand il perd']];let p=b.p,c=b.c;
 list('jouer',top_('Mon bot','Donne-lui un nom, un niveau et ses phrases. Tout reste sur cet appareil.','<button class="back" data-go="jouer">‹ Adversaires</button>','aN')+`</div></header><div class="g"><form class="in fm"><div id="pvw"></div><label for="bn">Nom</label><input id="bn" maxlength="24" required value="${esc(b.n)}"><label for="bd">Description</label><input id="bd" maxlength="70" value="${esc(b.d)}"><label for="bl">Niveau : <output id="blo"></output></label><input id="bl" type="range" min="0" max="7" value="${b.l}"><span class="lb">Pièce</span><div class="chips fix" id="bp">${[...'PNBRQK'].map(k=>`<button type="button" data-p="${k}" aria-label="${{P:'Pion',N:'Cavalier',B:'Fou',R:'Tour',Q:'Dame',K:'Roi'}[k]}"><svg viewBox="0 0 45 45" width="34" height="34"><use href="#rw${k}"/></svg></button>`).join('')}</div><span class="lb">Couleur</span><div class="chips" id="bcl">${['#4f8b8d','#ff7d5e','#e0a14a','#4aa564','#3a82c4','#8a6bc9','#d2568b','#2f3a40'].map((k,i)=>`<button type="button" data-k="${k}" aria-label="Couleur ${i+1}" style="background:${k}"></button>`).join('')}</div>${Q.map(([k,t])=>`<label for="q${k}">${t}</label><input id="q${k}" maxlength="90" value="${esc(b[k][0])}">`).join('')}<p class="foot">Pour un vrai bot à l'image de quelqu'un, c'est à cette personne d'écrire ses phrases.</p><button class="act" type="submit">Enregistrer</button>${P.bot?'<button class="chg" type="button" id="dl" style="margin-left:18px">Supprimer ce bot</button>':''}</form></div>`);
 const up=()=>{$('#pvw').innerHTML=face({p,c,id:'x'});$('#blo').textContent=LNM[$('#bl').value];document.querySelectorAll('#bp button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.p==p));document.querySelectorAll('#bcl button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.k==c))};up();$('#bl').oninput=()=>{$('#blo').textContent=LNM[$('#bl').value]};$('#bp').onclick=e=>{const x=e.target.closest('button');if(x){p=x.dataset.p;up()}};$('#bcl').onclick=e=>{const x=e.target.closest('button');if(x){c=x.dataset.k;up()}};
 $('.fm').onsubmit=e=>{e.preventDefault();const v=k=>$('#'+k).value.trim();if(!v('bn'))return;P.bot={n:v('bn'),d:v('bd'),p,c,l:+v('bl')};Q.forEach(([k])=>P.bot[k]=[v('q'+k)]);save();go('jouer')};if(P.bot)$('#dl').onclick=()=>{if(P.game&&P.game.b=='perso')P.game=null;P.bot=null;save();go('jouer')}}
function playB(){const G=P.game,b=G&&bots().find(x=>x.id==G.b);if(!b){go('jouer');return}
 const me=G.me,op=me=='w'?'b':'w',L=LVL[b.l],PV={p:1,n:3,b:3,r:5,q:9,k:0};let nosf=0,his0='',bad=false,g=new Chess(),ls=null,over='',said='',note='',his='',cur=null,ht=null,busy=false,quit=false,help=0;
 const load=()=>{g=new Chess();ls=null;for(const s of G.m)ls=g.move(s)};load();
 shell(esc(b.n),`${LNM[b.l]}, tu joues les ${me=='w'?'blancs':'noirs'}`,'jouer');B.flip=me=='b';B.init();
 const ph=k=>(b[k]&&pick(b[k].filter(Boolean)))||'',hs=()=>{const x=new Chess(),o=[x.fen()];for(const s of G.m){x.move(s);o.push(x.fen())}return o.slice(-14,-1)};
 function book(){const m=[];for(const id of b.bk)for(const v of OPENINGS.find(o=>o.id==id).vars)if(v.mv.length>G.m.length&&G.m.every((s,i)=>v.mv[i][0]==s))m.push(v.mv[G.m.length][0]);return m.length?pick(m):null}
 const cnt=()=>{const c={w:0,b:0};for(let i=0;i<64;i++){const p=g.get(nm(i%8,i>>3));if(p)c[p.color]+=PV[p.type]}return c[me]-c[op]};
 function fin(){if(over)return;if(g.in_checkmate())over=g.turn()==me?'l':'w';else if(g.in_stalemate())over='p';else if(g.insufficient_material())over='n';else if(g.in_threefold_repetition())over='r';else if(g.in_draw())over='5';else return;done()}
 function done(){P.game=null;if(over=='w'){P.bw=P.bw||{};const f=!P.bw[b.id];P.bw[b.id]=1;gain(Math.round((f?40+20*b.l:10+5*b.l)*(help>2?.5:1)),'m')}else gain(over=='l'?5:15,'b')}
 function draw(){const my=g.turn()==me&&!over;B.show(g,ls,my?played:null);strip('w',G.m,G.m.length);const d=cnt();let h='';
  const row=(f,t)=>`<div class="co">${f}<p class="bul">${t}</p></div>`;
  if(over){const T={w:'Gagné !',l:'Perdu',p:'Pat, partie nulle',n:'Nulle : plus assez de pièces',r:'Nulle : trois fois la même position',5:'Nulle : cinquante coups sans prise'};h=`<h2 class="${over=='w'?'good':''}">${quit?'Partie abandonnée':T[over]}</h2>`+row(face(b,over=='l'?'yes':'ok'),esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))}
  else{if(ht)B.arrow([ht.from,ht.to]);const kt=ht?`<p class="say"><b>${fr(ht.san)}</b> C'est ce que je jouerais. ${expl(g.fen(),ht,true)}</p>`:note+his;const hb=(said||!kt?row(face(b),esc(said||(busy?'…':'À toi.'))):''),hk=kt?`<div class="co">${kavi(bad&&!ht?'oups':'ok','in')}<div class="bul">${kt}</div></div>`:'';h=bad?hk+hb:hb+hk;h+=`<p class="say o">${busy?esc(b.n)+' réfléchit…':g.in_check()&&my?'Tu es en échec.':''} ${d?`Matériel : ${d>0?'+'+d+' pour toi':-d+' de moins'}.`:'Matériel égal.'}</p>`}
  $('#panel').innerHTML=h;$('#panel').scrollTop=0;
  ctl(over?[['Revanche',()=>{P.game={b:b.id,me:op,m:[]};save();T++;playB()}],['Autre adversaire',()=>go('jouer'),'pri']]:[['Reprendre',undo,'',busy||G.m.length<2],['Indice',hint,'pri',busy||!my],['Abandonner',()=>{if(!A.ab){A.ab=1;const x=$('#ctl').lastChild;x.textContent='Sûr ?';wait(()=>{A.ab=0;if(x.isConnected)x.textContent='Abandonner'},2500);return}A.ab=0;T++;over='l';quit=true;done();draw()}]])}
 function look(){const f=g.fen(),t=T;cur=null;return ask({fen:f,t:260,h:hs()}).then(r=>{if(t==T&&g.fen()==f&&r)cur=r;return r})}
 async function hint(){if(busy)return;help++;const f=g.fen(),t=T,r=cur||await look();if(t!=T||g.fen()!=f||!r)return;const m=new Chess(f).move({...r.m,promotion:r.m.promotion||'q'});ht=m;draw()}
 function undo(){T++;busy=false;help++;G.m.pop();while(G.m.length&&(G.m.length%2==0)!=(me=='w'))G.m.pop();if(G.m.length==0&&me=='b')return begin();load();said='';note='';his='';bad=false;ht=null;save();draw();look()}
 async function played(m){const f0=g.fen(),cu0=cur;ls=g.move(m);G.m.push(ls.san);ht=null;his='';bad=false;const w0=expl(f0,ls,true),bn=bookSay(G.m),tag=(q,k)=>`<em class="${k}">${q}</em>`,mk0=(q,k,x)=>`<p class="say"><b>${fr(ls.san)}</b>${q?tag(q,k):''} ${w0}${x||''}</p>`;note=mk0(bn?'Théorie':'','q0',bn?` On suit : ${bn}.`:'');said='';save();fin();if(over)return draw();busy=true;draw();
  const f=g.fen(),t=T;let ck=null,c0=cu0;if(!c0){c0=await ask({fen:f0,t:220,h:hs().slice(0,-1)});if(t!=T)return}if(c0){ck=await ask({fen:f,t:220,h:hs()});if(t!=T)return;if(ck&&!over){const loss=c0.s+ck.s,q=QL(Math.abs(c0.s)>2500?(ck.s>-1500?400:0):loss),me0=ls.from==c0.m.from&&ls.to==c0.m.to;bad=q[1]=='q3'||q[1]=='q4';let x='';if(!me0&&q[1]!='q0'&&!bn){const y=new Chess(f0).move({...c0.m,promotion:'q'});x=` ${bad?'':'Encore mieux : '}<b>${fr(y.san)}</b>${bad?' était plus fort : ':' '}${bad?(z=>z[0].toLowerCase()+z.slice(1))(expl(f0,y,true)):''}`;if(bad){const z=new Chess(f).move({...ck.m,promotion:'q'});x=` Maintenant, ${fr(z.san)} fait mal.`+x+' Tu peux reprendre ton coup.';B.shake();mood='ok';said=ph('bad')}}note=bn&&!bad?note:mk0(me0?'Meilleur coup':q[0],me0?'q0':q[1],x);if(!busy||g.fen()==f)draw()}}
  reply(t)}
 async function reply(t){const f=g.fen(),t0=Date.now();let mv=null;const bk=book();if(bk)mv=g.moves({verbose:true}).find(m=>m.san==bk);if(!mv){let r;if(L.sf){if(!sfP){said='Je m\'installe…';draw()}try{r=await askSF({fen:f,...L})}catch(e){if(t!=T)return;if(!nosf){nosf=1;his0=`<p class="say o">Stockfish ne s'est pas chargé. ${esc(b.n)} joue avec le moteur de Maître Onyx, donc moins fort.</p>`}}}if(!r)r=await ask({fen:f,...(L.sf?LVL[7]:L),h:hs()});if(t!=T||g.fen()!=f)return;mv=g.moves({verbose:true}).find(m=>m.from==r.m.from&&m.to==r.m.to&&(!m.promotion||m.promotion==(r.m.promotion||'q')))}
  const go2=()=>{const fb=g.fen();ls=g.move(mv);his=`<p class="say o"><b>${fr(ls.san)}</b> ${expl(fb,ls,false)}</p>`+his0;his0='';G.m.push(ls.san);busy=false;if(said=='Je m\'installe…')said=ph('hi');if(!bad){said=g.in_check()?ph('chk'):ls.captured&&Math.random()<.6?ph('cap'):''}save();fin();draw();if(!over)look()};const w=750-(Date.now()-t0);w>0?wait(go2,w):go2()}
 function begin(){G.m=[];load();said=ph('hi');note='';his='';bad=false;ht=null;save();if(g.turn()!=me){busy=true;draw();reply(T)}else{draw();look()}}
 if(!G.m.length)begin();else{said=G.m.length<30&&!G.hi?ph('hi'):'';G.hi=1;fin();if(over)return draw();if(g.turn()!=me){busy=true;draw();reply(T)}else{draw();look()}}}

/* ---- rebond elastique en bout de page */
(()=>{const lim=()=>innerHeight*.5,rub=(d,m)=>m*(1-1/(d*.55/m+1));let t=null,el=null,y0=0,off=0,wh=0,wt;
 const tgt=n=>{const p=n.closest&&n.closest('#panel');if(p)return{s:p,el:p.parentNode.querySelector('#panel')};if($('#list').hidden||(n.closest&&n.closest('.unl,#intro,#tabs,.chips,input')))return null;return{s:document.scrollingElement,el:$('#list')}};
 const edge=(s,d)=>{const h=s==document.scrollingElement?innerHeight:s.clientHeight,m=s.scrollHeight-h;return d>0?s.scrollTop>=m-1:s.scrollTop<=0};
 const put=(o,v)=>{off=v;o.el.style.transform=v?`translateY(${v}px)`:'';o.el.style.willChange=v?'transform':''};
 const back=o=>{const v=off;off=0;o.el.style.transform='';o.el.style.willChange='';if(Math.abs(v)<1)return;an(o.el,[{transform:`translateY(${v}px)`},{transform:`translateY(${-v*.16}px)`,offset:.42},{transform:`translateY(${v*.06}px)`,offset:.68},{transform:`translateY(${-v*.02}px)`,offset:.86},{transform:'none'}],{duration:620,easing:'ease-out'})};
 if(calm())return;document.documentElement.style.overscrollBehaviorY='none';
 addEventListener('touchstart',e=>{t=e.touches.length==1?tgt(e.target):null;y0=e.touches[0].clientY;if(t)t.el.getAnimations().forEach(a=>{if(!a.animationName)a.cancel()})},{passive:true});
 addEventListener('touchmove',e=>{if(!t)return;const y=e.touches[0].clientY,d=y0-y;if(!off&&(Math.abs(d)<2||!edge(t.s,d))){y0=y;return}if(off&&Math.sign(d)!=-Math.sign(off)){put(t,0);y0=y;return}if(e.cancelable)e.preventDefault();put(t,-Math.sign(d)*rub(Math.abs(d),lim()))},{passive:false});
 const up=()=>{if(t&&off)back(t);t=null};addEventListener('touchend',up);addEventListener('touchcancel',up);
 /* elan : si le defilement arrive en butee avec de la vitesse */
 let ls=0,lt=0,v=0;addEventListener('scroll',()=>{const s=document.scrollingElement,n=performance.now(),k=s.scrollTop;if(n-lt<90)v=(k-ls)/Math.max(8,n-lt);else v=0;ls=k;lt=n;if(!off&&!t&&!wh&&Math.abs(v)>.7&&edge(s,v)&&!$('#list').hidden&&!A.jump){const a=-Math.sign(v)*Math.min(70,Math.abs(v)*22);wh=1;an($('#list'),[{transform:'none'},{transform:`translateY(${a}px)`,offset:.28},{transform:`translateY(${-a*.14}px)`,offset:.6},{transform:`translateY(${a*.05}px)`,offset:.8},{transform:'none'}],{duration:640,easing:'ease-out'});setTimeout(()=>wh=0,700)}},{passive:true});
 addEventListener('wheel',e=>{const o=tgt(e.target);if(!o||wh||!edge(o.s,e.deltaY)||Math.abs(e.deltaY)<4)return;const v=off-e.deltaY*.35;put(o,Math.sign(v)*rub(Math.min(260,Math.abs(v)),220));clearTimeout(wt);wt=setTimeout(()=>back(o),70)},{passive:true})})();
