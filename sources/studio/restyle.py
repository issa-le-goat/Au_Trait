h=open('studio/app-avant.html').read()
def r(a,b):
    global h
    assert h.count(a)==1,(a[:80],h.count(a));h=h.replace(a,b)
def cut(a,z,b):
    global h
    i=h.index(a);j=h.index(z,i);h=h[:i]+b+h[j:]
r("family=Gabarito:wght@600;700&","family=Gabarito:wght@700;800&")
r("Échiquier vert pétrole, flèches corail.","Grandes pièces éclairées sur fond pétrole, page des thèmes en damier, animation d'ouverture avec un saut de cavalier, flèches corail.")
cut(":root{color-scheme:light dark;","\n:root[data-theme=light]",""":root{color-scheme:light dark;--bg:light-dark(#fff,#081719);--ink:light-dark(#0b2224,#e8f1ee);--soft:light-dark(#466062,#a3bbb9);--top:light-dark(#0c3a3e,#0c2c2f);--card:light-dark(#e6efec,#12292c);--line:light-dark(#c9d9d5,#24464a);--acc:light-dark(#c93818,#ff8a6d);--btn:light-dark(#0c3a3e,#cfe5df);--bti:light-dark(#fff,#081719);--ok:light-dark(#0b6b50,#6fd6b0);--t1:light-dark(#edf4f1,#cddcd8);--t2:light-dark(#86b9b7,#6fa3a2);--sql:#e6eee8;--sqd:#4f8b8d;--co:#ff7d5e;--e:cubic-bezier(.2,.8,.2,1)}""")
cut("/* listes */","/* jeu */","""/* haut de page */
#list{padding-bottom:calc(112px + env(safe-area-inset-bottom,0px))}
.top{background:radial-gradient(120% 90% at 85% 20%,#1c5f63,transparent 65%),var(--top);color:#fff;position:relative;overflow:hidden;margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 26px);padding-bottom:28px;isolation:isolate}
.top .in{position:relative;min-height:200px;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start}
.top h1{font-weight:800;letter-spacing:-.02em;font-size:clamp(38px,10.5vw,68px);line-height:.95;max-width:8.5ch}.top p{margin-top:12px;max-width:min(44ch,64%);color:#d5e6e2;font-size:15px;line-height:1.45}
.fl{position:absolute;z-index:-1;left:-30%;right:-30%;bottom:-46px;height:210px;background:conic-gradient(#0a3033 25%,#2a7175 0 50%,#0a3033 0 75%,#2a7175 0) 50% 0/112px 112px;transform:perspective(260px) rotateX(58deg);transform-origin:50% 100%;mask-image:linear-gradient(transparent 4%,#000 70%);-webkit-mask-image:linear-gradient(transparent 4%,#000 70%)}
.art{position:absolute;z-index:-1;right:-34px;bottom:-34px;height:min(300px,112%);pointer-events:none}
.home .in{min-height:330px;padding-bottom:62px}.home .art{height:372px;right:-112px;bottom:-22px}.home p{max-width:47%}.long .art{right:-104px}.long p{max-width:66%}@media(min-width:760px){.home .art,.long .art,.art{right:3%}.top p{max-width:46ch}}
.act{display:inline-flex;align-items:center;justify-content:center;min-height:48px;margin-top:18px;padding:0 20px;border-radius:14px;background:var(--co);color:#1d0d08;font-weight:700;transition:transform .15s var(--e)}
.act:active,.it:active,.th:active,.cont:active,#ctl button:active{transform:scale(.97)}
.back{min-height:44px;color:#fff;font-weight:600;margin:-14px 0 auto;padding:0 8px 0 0}
/* reprendre */
.cont{position:relative;z-index:2;display:grid;grid-template-columns:76px minmax(0,1fr) 48px;gap:14px;align-items:center;width:100%;margin-top:-54px;padding:12px;border-radius:20px;background:light-dark(#fff,#17363a);text-align:left;box-shadow:0 14px 34px -14px rgb(4 30 33/.55),0 0 0 1px var(--line);transition:transform .15s var(--e)}
.cont svg{display:block;width:100%;border-radius:8px}.cont small{font-size:14px;color:var(--soft)}.cont b{display:block;font:700 19px/1.15 Gabarito,Figtree,sans-serif}.cont i{width:48px;height:48px;border-radius:50%;background:var(--co);display:grid;place-items:center}.cont i::before{content:"";border:solid transparent;border-width:9px 0 9px 15px;border-left-color:#1d0d08;margin-left:4px}
.nums{display:grid;grid-template-columns:repeat(3,1fr);margin:22px 0 4px}.nums div{font-size:13px;color:var(--soft);line-height:1.3;padding-right:8px}.nums b{display:block;font:800 30px/1 Gabarito,Figtree,sans-serif;color:var(--ink);margin-bottom:4px}
/* choix du camp */
.seg{position:sticky;top:calc(env(safe-area-inset-top,0px) + 8px);z-index:4;display:grid;grid-template-columns:repeat(3,1fr);background:var(--card);border-radius:16px;padding:4px;margin-top:20px;box-shadow:0 0 0 6px var(--bg)}
.seg button{min-height:46px;border-radius:12px;font-weight:600;position:relative;z-index:1;color:var(--soft)}.seg [aria-pressed=true]{color:var(--bti)}
.seg::before{content:"";position:absolute;inset:4px auto 4px 4px;width:calc((100% - 8px)/3);border-radius:12px;background:var(--btn);transform:translateX(calc(var(--i)*100%));transition:transform .28s var(--e)}
/* cartes */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(158px,45%),1fr));gap:22px 14px;padding-block:20px}
@media(min-width:760px){.grid{grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:30px 22px}}
.it{display:block;padding:0;align-self:start;text-align:left;width:100%;transition:transform .15s var(--e)}
.it svg{width:100%;display:block;border-radius:10px;box-shadow:0 10px 22px -14px rgb(4 30 33/.7)}.it h3{font-size:18px;margin-top:11px}.it p{font-size:14px;line-height:1.35;color:var(--soft);margin-top:3px}
.pips{display:flex;gap:4px;margin-top:8px}.pips i{height:7px;flex:0 1 26px;border-radius:2px;background:light-dark(#c3d5d1,#2a4d50)}.pips .v{background:linear-gradient(90deg,var(--ok) 50%,light-dark(#c3d5d1,#2a4d50) 0)}.pips .s{background:var(--ok)}
.it .st{display:block;font-size:13px;font-weight:600;color:var(--soft);margin-top:4px}.st.done{color:var(--ok)!important}
h2.sec{font-size:26px;font-weight:800;letter-spacing:-.01em;padding-top:26px}
/* damier des themes */
.dam{display:grid;grid-template-columns:1fr 1fr}
.th{aspect-ratio:1/1.12;padding:14px max(12px,3vw) 14px;text-align:left;display:flex;flex-direction:column;color:#0b2224;background:var(--t1);transition:transform .15s var(--e)}
.th:nth-child(4n+2),.th:nth-child(4n+3){background:var(--t2)}
.th svg{flex:1;min-height:0;width:100%;overflow:visible}.th h3{font-size:19px;margin-top:8px}.th small{font-size:13px;font-weight:600;margin-top:3px}
.th i{display:block;height:5px;border-radius:3px;background:rgb(11 34 36/.16);margin-top:8px;overflow:hidden}.th i::before{content:"";display:block;height:100%;width:var(--w);background:#0b2224}
@media(min-width:760px){.dam{grid-template-columns:repeat(5,1fr)}.th:nth-child(n){background:var(--t1)}.th:nth-child(2n){background:var(--t2)}}
/* onglets */
#tabs{position:fixed;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);width:min(360px,calc(100% - 32px));background:#0c3a3e;border-radius:24px;padding:6px;display:grid;grid-template-columns:repeat(3,1fr);z-index:5;box-shadow:0 16px 36px -12px rgb(4 20 22/.7),0 0 0 1px rgb(255 255 255/.12)}
#tabs button{min-height:56px;border-radius:18px;color:#c5dbd6;font-weight:600;display:grid;place-items:center;align-content:center;font-size:13px;transition:background .2s}
#tabs svg{width:28px;height:28px}#tabs [aria-current]{color:#1d0d08;background:var(--co)}
/* entree des pages */
@keyframes up{from{transform:translateY(18px)}}
.in>.grid>*,.dam>*{animation:up .34s var(--e) backwards}
.grid>:nth-child(2),.dam>:nth-child(2){animation-delay:.03s}.grid>:nth-child(3),.dam>:nth-child(3){animation-delay:.06s}.grid>:nth-child(4),.dam>:nth-child(4){animation-delay:.09s}.grid>:nth-child(n+5),.dam>:nth-child(n+5){animation-delay:.12s}
/* ouverture */
#intro{position:fixed;inset:0;z-index:20;overflow:hidden;display:grid;grid-template-columns:repeat(var(--c),var(--k));grid-auto-rows:var(--k);justify-content:center;cursor:pointer;touch-action:none}
#intro i{background:#0c3a3e}#intro i.d{background:#124b4f}
#intro svg{position:absolute;left:0;top:0;overflow:visible}
#intro .sh{position:absolute;left:0;top:0;border-radius:50%;background:rgb(2 18 20/.5)}
#intro p{position:absolute;left:0;right:0;text-align:center;color:#fff;font:800 clamp(34px,10vw,64px)/1 Gabarito,Figtree,sans-serif;letter-spacing:-.02em}
""")
r("#panel h2{font-size:21px}.say b{font-weight:700}","#panel h2{font-size:23px;font-weight:800}.say{line-height:1.5}.say b{display:inline-block;font:700 15px/1.6 Figtree,sans-serif;padding:0 9px;border-radius:7px;background:var(--btn);color:var(--bti);margin-right:4px}.say.o b{background:var(--card);color:var(--ink)}")
r(".ask{font-weight:700;color:var(--acc)}",".ask{font-weight:700;color:light-dark(#7a2210,#ffd3c6);background:light-dark(#ffe6de,#45241b);border-radius:12px;padding:10px 14px}")
r("#ctl button{flex:1 1 auto;min-height:46px;padding:0 12px;border-radius:10px;","#ctl button{flex:1 1 auto;min-height:50px;padding:0 12px;border-radius:14px;transition:transform .15s var(--e);")
r(".trap{background:var(--card);border-radius:10px;padding:10px 12px}",""".trap{background:var(--card);border-radius:12px;padding:12px 14px}
@keyframes ring{from{transform:scale(.1);opacity:.9}to{transform:scale(1.5);opacity:0}}
#board.win{overflow:hidden}#board.win::after{content:"";position:absolute;inset:0;border-radius:50%;border:26px solid var(--co);animation:ring .8s var(--e) forwards;pointer-events:none}""")
r("@media(prefers-reduced-motion:reduce){.pc{transition:none}}","@media(prefers-reduced-motion:reduce){*,::before,::after{animation:none!important;transition:none!important}#board.win::after{display:none}}")
r(".bar{background:var(--top);",".bar{background:#0c3a3e;")
r(".top .act+.act{background:none;color:#fff;box-shadow:inset 0 0 0 2px #fff;margin-left:8px}\n","")
# pieces dessinees + intro markup
r('<div id="list"></div>','''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="iv" gradientUnits="userSpaceOnUse" x1="40" x2="225" y1="0" y2="60"><stop offset="0" stop-color="#d9e9e5"/><stop offset=".3" stop-color="#fff"/><stop offset=".62" stop-color="#b4d0cc"/><stop offset="1" stop-color="#4c8184"/></linearGradient><linearGradient id="ib" x1="0" x2="1"><stop offset="0" stop-color="#c4dad6"/><stop offset=".28" stop-color="#fff"/><stop offset=".65" stop-color="#a3c4c0"/><stop offset="1" stop-color="#417679"/></linearGradient></defs>
<g id="socle"><path d="M52 300q-6-26 14-32h138q20 6 14 32q-83 18-166 0z" fill="url(#ib)"/><path d="M66 268q69 14 138 0l-10-20q-59 12-118 0z" fill="url(#ib)"/><path d="M66 268q69 14 138 0" fill="none" stroke="#2f6467" stroke-width="3" opacity=".6"/></g>
<symbol id="aN" viewBox="20 20 240 306"><use href="#socle"/><g transform="translate(-6 14) scale(6.1)"><path d="M22 10C32.5 11 38.5 18 38 39H15C15 30 25 32.500 23 18z" fill="url(#ivn)"/><path d="M24 18C24.380 20.910 18.450 25.370 16 27 13 29 13.180 31.340 11 31 9.958 30.060 12.410 27.960 11 28 10 28 11.190 29.230 10 30 9 30 5.997 31 6 26 6 24 12 14 12 14S13.890 12.100 14 10.500C13.270 9.506 13.500 8.500 13.500 7.500 14.500 6.500 16.500 10 16.500 10H18.500S19.280 8.008 21 7C22 7 22 10 22 10L30 14 26 26z" fill="url(#ivn)"/><path d="M24.550 10.400C31 11.500 37.600 18 37.500 39H33C34 26 31 16 24 12z" fill="#2f6467" opacity=".55"/><path d="M23.500 18C24.400 21.500 18.500 25.500 16 27.200 20 26.500 26 24 25.500 17z" fill="#2f6467" opacity=".4"/><path d="M16.500 10 18.500 10 17.300 13z" fill="#2f6467" opacity=".5"/><ellipse cx="14.600" cy="15.700" rx=".8" ry="1.300" transform="rotate(30 14.600 15.700)" fill="#0b2224"/><circle cx="8.700" cy="25.600" r=".6" fill="#0b2224"/><path d="M27 13c4 3 6.500 9 7 20M29.500 13.500c4 4 6 9 6.500 18" fill="none" stroke="#e8f3f0" stroke-width=".35" opacity=".5"/></g><path d="M80 252q60 12 146 0" fill="none" stroke="#2f6467" stroke-width="3" opacity=".5"/></symbol>
<linearGradient id="ivn" gradientUnits="userSpaceOnUse" x1="7" x2="37" y1="10" y2="16"><stop offset="0" stop-color="#d9e9e5"/><stop offset=".32" stop-color="#fff"/><stop offset=".64" stop-color="#b4d0cc"/><stop offset="1" stop-color="#4c8184"/></linearGradient>
<symbol id="aQ" viewBox="20 -30 240 356"><use href="#socle"/><path d="M88 250Q112 190 108 106H162Q158 190 182 250Q135 262 88 250z" fill="url(#ib)"/><path d="M84 106q51 16 102 0l-6-14q-45 10-90 0z" fill="url(#ib)"/><path d="M92 92 74 26 104 50 114 10 135 44 156 10 166 50 196 26 178 92Q135 104 92 92z" fill="url(#ib)"/><path d="M92 92q43 12 86 0" fill="none" stroke="#2f6467" stroke-width="3" opacity=".6"/><g fill="url(#ib)"><circle cx="74" cy="22" r="8"/><circle cx="114" cy="4" r="8"/><circle cx="156" cy="4" r="8"/><circle cx="196" cy="22" r="8"/><circle cx="135" cy="-8" r="13"/></g></symbol>
<symbol id="aK" viewBox="20 -50 240 376"><use href="#socle"/><path d="M88 250Q112 190 108 106H162Q158 190 182 250Q135 262 88 250z" fill="url(#ib)"/><path d="M82 106q53 16 106 0l-6-14q-47 10-94 0z" fill="url(#ib)"/><path d="M96 92 80 26Q135 4 190 26L174 92Q135 104 96 92z" fill="url(#ib)"/><path d="M80 26q55 16 110 0q-55-22-110 0z" fill="#eef7f4"/><path d="M129 14V-8H112V-20H129V-38H141V-20H158V-8H141V14z" fill="url(#ib)"/></symbol></svg>
<div id="list"></div>''')
# pages
r("function list(tab,html){","const last=()=>{const L=P.last;if(L){if(L.p){const p=PUZZLES.find(p=>p.k==L.p);if(p){const q=P.p[p.k]?inC(p.c).find(x=>!P.p[x.k]):p;if(q)return{go:'p-'+q.i,t:CATS.find(c=>c[0]==q.c)[1]+', n° '+(inC(q.c).indexOf(q)+1),s:'Reprendre le problème',m:mini(q.start,q.side=='b')}}}else{const a=L.h.split('-');if(a[0]=='m'){const m=MATES.find(m=>m.id==a[1]);if(m)return{go:L.h,t:m.name,s:'Reprendre le mat',m:mini(m.fin)}}else{let n=+a.pop();const o=OPENINGS.find(o=>o.id==a.slice(1).join('-'));if(o){const s=P.o[o.id+'-'+n]==2&&o.vars[n+1];if(s)n++;const v=o.vars[n];if(v)return{go:'o-'+o.id+'-'+n,t:v.name,s:(s?'Variante suivante, ':'Reprendre, ')+o.name,m:mini(fenOf(v.mv,99),o.side=='b')}}}}}const o=OPENINGS[0];return{go:'o-'+o.id+'-0',t:o.name,s:'Ta première leçon',m:mini(fenOf(o.vars[0].mv,5))}};\nfunction list(tab,html){")
r("$('#ctl').append(b)}};","$('#ctl').append(b)}const w=$('#panel h2.good');$('#board').classList.toggle('win',!!w)};")
cut("const item=","\nfunction route(){","""const item=(go,svg,t,p,st,done)=>`<button class="it" data-go="${go}">${svg}<h3>${t.replace(/ ([:?!])/g,'\u00a0$1')}</h3>${p?`<p>${p}</p>`:''}<span class="st ${done?'done':''}">${st}</span></button>`;
const top_=(h,p,x,a,c='')=>`<header class="top g ${c}"><div class="in"><div class="fl"></div><svg class="art" viewBox="${{aN:'0 0 240 312',aQ:'0 0 240 362',aK:'0 0 240 382'}[a]}" aria-hidden="true"><ellipse cx="126" cy="${{aN:290,aQ:340,aK:360}[a]}" rx="118" ry="15" fill="#031517" opacity=".55"/><use href="#${a}" width="240" height="${{aN:306,aQ:356,aK:376}[a]}"/></svg>${x||''}<h1>${h}</h1><p>${p}</p>`;
""")
r("if(o&&o.vars[n])return playO(","if(o&&o.vars[n]){P.last={h};save();return playO(")
r("A.next||'learn')}","A.next||'learn')}}")
r("const p=PUZZLES[a[1]];return p.c","const p=PUZZLES[a[1]];P.last={p:p.k};save();return p.c")
r("if(m)return playM(m)}","if(m){P.last={h};save();return playM(m)}}")
cut("function homeO(){","const mix=","""const SG=[['w','Blancs'],['b','Noirs'],['x','Contrer']];
function homeO(){const all=OPENINGS.flatMap(o=>o.vars.map((v,i)=>o.id+'-'+i)),k=all.filter(x=>P.o[x]==2).length,c=last();P.seg=P.seg||'w';
 const sec=s=>OPENINGS.filter(o=>s=='x'?o.vs:!o.vs&&o.side==s).map(o=>{const st=o.vars.map((v,i)=>P.o[o.id+'-'+i]||0),d=st.filter(x=>x==2).length;return`<button class="it" data-go="o-${o.id}">${mini(fenOf(o.vars[0].mv,parse(o.trunk).length),o.side=='b')}<h3>${o.name}</h3><span class="pips" aria-hidden="true">${st.map(x=>`<i class="${['','v','s'][x]}"></i>`).join('')}</span><span class="st ${d==st.length?'done':''}">${d} sur ${st.length} par cœur</span></button>`}).join('');
 list('ouvertures',top_("Atelier d'échecs",'Apprends chaque coup, et pourquoi on le joue.','','aN','home')+`</div></header><div class="g"><div class="in"><button class="cont" data-go="${c.go}">${c.m}<span><small>${c.s}</small><b>${c.t}</b></span><i aria-hidden="true"></i></button><div class="nums"><div><b>${k}</b>variante${k>1?'s':''} par cœur, sur ${all.length}</div><div><b>${Object.keys(P.p).length}</b>problème${Object.keys(P.p).length>1?'s':''} résolu${Object.keys(P.p).length>1?'s':''}</div><div><b>${Object.keys(P.m).length}</b>mat${Object.keys(P.m).length>1?'s':''} réussi${Object.keys(P.m).length>1?'s':''}, sur ${MATES.length}</div></div><h2 class="sec">Ouvertures</h2><div class="seg" role="group" aria-label="Choisir un camp">${SG.map(([v,t])=>`<button data-v="${v}">${t}</button>`).join('')}</div><p class="foot" id="sgt"></p><div class="grid" id="og"></div><button class="act" id="rnd">Réviser au hasard</button><p class="foot" style="padding-top:26px"><button id="re" style="text-decoration:underline;min-height:44px">Revoir l'animation d'ouverture</button><br>Petites pièces : Colin M.L. Burnett (licence BSD). Règles du jeu : chess.js (Jeff Hlywa). Problèmes : base ouverte de Lichess (CC0). Ta progression reste sur cet appareil.</p></div></div>`);
 const sg=()=>{$('#og').innerHTML=sec(P.seg);$('.seg').style.setProperty('--i',SG.findIndex(s=>s[0]==P.seg));document.querySelectorAll('.seg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==P.seg));$('#sgt').textContent={w:'Tu joues les blancs.',b:'Tu joues les noirs.',x:"Ton adversaire joue une de ces ouvertures : voici quoi répondre."}[P.seg]};sg();
 $('.seg').onclick=e=>{const b=e.target.closest('button');if(b){P.seg=b.dataset.v;save();sg()}};$('#re').onclick=()=>{scrollTo(0,0);intro()};
 $('#rnd').onclick=()=>{const s=all.filter(x=>P.o[x]),q=s.length?s:all;A.next=s.length?'test':'learn';go('o-'+q[Math.random()*q.length|0])}}
function pageO(o){const ot=o.vs?OPENINGS.find(x=>x.id==o.vs):OPENINGS.find(x=>x.vs==o.id);list('ouvertures',top_(o.name,o.idea,'<button class="back" data-go="ouvertures">‹ Ouvertures</button>','aN','long')+`</div></header><div class="g"><div class="in"><h2 class="sec">${o.vars.length} variantes</h2><p class="foot">Tu joues les ${o.side=='w'?'blancs':'noirs'}.</p><div class="grid">${o.vars.map((v,i)=>{const s=P.o[o.id+'-'+i];return item(`o-${o.id}-${i}`,mini(fenOf(v.mv,99),o.side=='b'),v.name,v.idea,s==2?'Sue par cœur':s?'Vue, à réviser':'À découvrir',s==2)}).join('')}</div>${ot?`<button class="act" data-go="o-${ot.id}">${o.vs?'Apprendre à la jouer':'Apprendre à la contrer'}</button>`:''}</div></div>`)}
const DG={fourchettes:[['wN',1.5,2],['bK',0,0],['bQ',3,0],[1.5,2,0,0],[1.5,2,3,0]],clouages:[['wB',0,2],['bN',1.5,1],['bK',3,0],[0,2,1.5,1]],enfilades:[['wR',0,1],['bK',1.5,1],['bQ',3,1],[0,1,1.5,1]],decouvertes:[['wR',0,2],['wB',1.5,0],['bQ',3,2],[0,2,3,2]],echanges:[['wR',.2,1],['bR',2.800,1],[.2,1,2.800,1]],avantage:[['wQ',0,2],['bB',3,0],[0,2,3,0]],promotion:[['wP',.4,2],['wQ',2.600,.3],[.4,2,2.600,.3]],pion:[['wK',.3,.6],['wP',1.500,2],['bK',2.700,.6],[1.500,2,1.500,0]],celebres:[['bK',1.5,0],['wB',0,1.6],['wN',1.5,2],['wB',3,1.6]],mats:[['bK',1.5,0],['wQ',1.5,2],[1.5,2,1.5,0]]};
const dg=c=>`<svg viewBox="-.1 -.1 4.2 3.2" aria-hidden="true">${DG[c].filter(x=>x.length==4).map(([a,b,X,Y])=>{const l=Math.hypot(X-a,Y-b),t=Math.atan2(Y-b,X-a)*180/Math.PI;return`<path transform="translate(${a+.5} ${b+.5}) rotate(${t})" d="M.45 -.06H${l-.7}V-.2L${l-.4} 0L${l-.7} .2V.06H.45z" fill="#d8431f"/>`}).join('')}${DG[c].filter(x=>x.length==3).map(([p,x,y])=>`<use href="#${p}" x="${x}" y="${y}" width="1" height="1"/>`).join('')}</svg>`;
""")
cut("function pageP(){","const pt=","""function pageP(){A.mix=false;const k=PUZZLES.filter(p=>P.p[p.k]).length;
 list('problemes',top_('Problèmes',`${k} résolu${k>1?'s':''} sur ${PUZZLES.length}. Choisis un thème, ou mélange tout comme en vraie partie.`,'','aQ')+`<button class="act" id="mix">Problème au hasard</button></div></header>${failed?'<p class="trap g">Les nouveaux problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.</p>':''}<div class="dam">${CATS.map(([c,n])=>{const l=inC(c);if(!l.length)return'';const o=l.filter(p=>P.p[p.k]).length;return`<button class="th" data-go="c-${c}">${dg(c)}<h3>${n}</h3><small>${o} sur ${l.length}</small><i style="--w:${o/l.length*100}%"></i></button>`}).join('')}</div><p class="foot g">La plupart des problèmes viennent de vraies parties jouées sur Lichess (base ouverte, licence CC0).</p>`);$('#mix').onclick=mix}
""")
r("""'<button class="back" data-go="problemes">‹ Tous les thèmes</button>')+`<button class="act" data-go="p-""","""'<button class="back" data-go="problemes">‹ Tous les thèmes</button>','aQ')+`<button class="act" data-go="p-""")
r("`${pt(p)}. Aux ${p.side=='w'?'blancs':'noirs'} de jouer.`","`${pt(p)}. Aux ${p.side=='w'?'blancs':'noirs'}.`")
r("top_('Mats de base','Seul contre un roi qui se défend parfaitement. Les cases corail montrent sa cage : ton travail est de la rétrécir.')","top_('Mats de base','Le roi noir se défend parfaitement. Les cases corail montrent sa cage : rétrécis-la.','','aK')")
r("return list('problemes',top_('Problèmes','Chargement des problèmes…')","return list('problemes',top_('Problèmes','Chargement des problèmes…','','aQ')")
# intro
r("addEventListener('hashchange',route);route();","""/* ouverture : un saut de cavalier, puis le damier s'efface depuis sa case */
function intro(){if(matchMedia('(prefers-reduced-motion:reduce)').matches||!document.body.animate||$('#intro'))return;
 const W=innerWidth,H=innerHeight,c=W<760?5:11,k=Math.ceil(W/c)+1,n=Math.ceil(H/k)+1,d=document.createElement('div');d.id='intro';d.setAttribute('aria-hidden','true');d.style.cssText=`--c:${c};--k:${k}px`;
 let q='';for(let y=0;y<n;y++)for(let x=0;x<c;x++)q+=`<i class="${(x+y)%2?'d':''}"></i>`;
 const x0=(W-c*k)/2,ex=c>>1,ey=Math.max(2,Math.floor(H/k*.42)),s=k*2.1,sw=s*240/306,px=x=>x0+(x+.5)*k-sw/2,py=y=>(y+1)*k-s*1.06;
 d.innerHTML=q+`<div class="sh" style="width:${k*.7}px;height:${k*.2}px"></div><svg viewBox="0 0 240 306" width="${sw}" height="${s}"><use href="#aN" width="240" height="306"/></svg><p style="top:${(ey+1.5)*k}px">Atelier d'échecs</p>`;
 document.body.append(d);const N=d.querySelector('svg'),S=d.querySelector('.sh'),I=d.querySelectorAll('i'),A=(e,f,o)=>e.animate(f,{fill:'both',...o});
 /* depart : une colonne a gauche, deux rangees plus bas */
 const a=[px(ex-1),py(ey+2)],b=[px(ex),py(ey)],t=(p,z='')=>`translate(${p[0]}px,${p[1]}px) ${z}`,mid=(u,h)=>[a[0]+(b[0]-a[0])*(u>.6?(u-.6)/.4:0),a[1]+(b[1]-a[1])*Math.min(1,u/.7)-h*k];
 N.style.transformOrigin='50% 100%';
 A(N,[{transform:t([a[0],a[1]-H*.5]),easing:'cubic-bezier(.5,0,.9,.6)'},{transform:t(a,'scale(1.12,.84)'),offset:.17,easing:'ease-out'},{transform:t(a),offset:.25},{transform:t(a,'scale(1.1,.86)'),offset:.36,easing:'cubic-bezier(.3,.6,.5,1)'},{transform:t(mid(.35,.55),'scale(.95,1.08) rotate(-6deg)'),offset:.5,easing:'linear'},{transform:t(mid(.75,.75),'rotate(4deg)'),offset:.63,easing:'cubic-bezier(.5,0,.8,.5)'},{transform:t(b,'scale(1.16,.8)'),offset:.8,easing:'ease-out'},{transform:t(b,'scale(.97,1.04)'),offset:.9},{transform:t(b)}],{duration:1050});
 const sh=(p,z)=>`translate(${p[0]+sw/2-k*.35}px,${p[1]+s*.94-k*.08}px) scale(${z})`;
 A(S,[{transform:sh(a,.2),opacity:0},{transform:sh(a,1.1),opacity:1,offset:.17},{transform:sh(a,1),opacity:1,offset:.36},{transform:sh([(a[0]+b[0])/2,(a[1]+b[1])/2],.55),opacity:.5,offset:.58},{transform:sh(b,1.15),opacity:1,offset:.8},{transform:sh(b,1),opacity:1}],{duration:1050});
 const L=ey*c+ex;A(I[L],[{background:getComputedStyle(I[L]).backgroundColor},{background:'#ff7d5e'}],{duration:120,delay:800});
 A(d.querySelector('p'),[{transform:'translateY(26px)',opacity:0},{transform:'none',opacity:1}],{duration:260,delay:830,easing:'cubic-bezier(.2,.8,.2,1)'});
 let out=false;const bye=()=>{if(out)return;out=true;d.style.pointerEvents='none';A(d.querySelector('p'),[{opacity:1},{opacity:0,transform:'translateY(-14px)'}],{duration:150});A(S,[{opacity:1},{opacity:0}],{duration:120});
  I.forEach((e,i)=>{const r=Math.hypot(i%c-ex,(i/c|0)-ey);A(e,[{transform:'none',opacity:1},{transform:'scale(.2) rotate(35deg)',opacity:0}],{duration:300,delay:r*48,easing:'cubic-bezier(.5,0,.9,.6)'})});
  const h=document.querySelector('.home .art');if(h&&scrollY<40){const z=h.getBoundingClientRect();h.style.visibility='hidden';const m=A(N,[{transform:t(b),easing:'cubic-bezier(.3,0,.1,1)'},{transform:`translate(${z.left+z.width/2-sw/2}px,${z.bottom-s}px) scale(${z.height/s})`}],{duration:560});m.onfinish=()=>{h.style.visibility='';d.remove()}}
  else{A(N,[{opacity:1},{opacity:0}],{duration:200});setTimeout(()=>d.remove(),200+48*Math.hypot(c,n)+300)}
  setTimeout(()=>{h&&(h.style.visibility='');d.remove()},1500)};
 d.onpointerdown=bye;setTimeout(bye,1420)}
addEventListener('hashchange',route);route();if(!window.claude?.hot?.data)intro();""")
r("if(/^#(p|c)/.test(location.hash))route()","if(/^#(p|c)/.test(location.hash)||(P.last&&P.last.p&&!/^#[om]/.test(location.hash)&&!$('#list').hidden&&scrollY<40&&!$('#intro')))route()")

# ---- animations supplementaires
r("/* ouverture */","""/* mouvements */
@keyframes drop{0%{transform:translateY(-120%)}55%{transform:translateY(0) scale(1.05,.93)}75%{transform:translateY(-4%) scale(.98,1.03)}100%{transform:none}}
@keyframes tit{from{transform:translateX(-26px)}}
@keyframes hop{30%{transform:translateY(-9px) scale(.95,1.08)}65%{transform:scale(1.12,.86)}}
@keyframes ar{from{transform:scaleX(.05)}}
@keyframes nudge{50%{transform:translateX(.09px)}}
@keyframes ck{from{transform:scale(2.2);opacity:0}}
.top .art{animation:drop .62s cubic-bezier(.3,.1,.3,1) backwards;transform-origin:50% 100%;pointer-events:auto}
.top h1{animation:tit .38s var(--e)}.top p{animation:tit .46s var(--e)}
#tabs [aria-current] svg{animation:hop .42s ease-out}
.ar path{transform-box:fill-box;transform-origin:0 50%}.ar.new path{animation:ar .3s var(--e)}.ar.new{animation:none}
.th .ar path{animation:ar .45s var(--e) calc(.2s + var(--n)*.07s) backwards}
.ck{transform-box:fill-box;transform-origin:50% 50%}.ck.new{animation:ck .32s var(--e)}
#panel>.ask,#panel>h2.good,#panel>.say.o{animation:up .26s var(--e)}
.pips i{animation:ar .35s var(--e) .15s backwards;transform-origin:0 50%}
.bit{position:absolute;z-index:5;pointer-events:none;left:0;top:0;border-radius:2px}
@keyframes card{from{transform:translateY(34px) scale(.9)}}
@supports(animation-timeline:view()){.in>.grid>:nth-child(n+5){animation:card linear backwards;animation-timeline:view();animation-range:entry 0% entry 70%}}
::view-transition-group(bd){animation-duration:.36s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}::view-transition-old(root),::view-transition-new(root){animation-duration:.2s}
/* ouverture */""")
r("@media(prefers-reduced-motion:reduce){*,","@media(prefers-reduced-motion:reduce){::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none!important}*,")
r("transition:left .22s,top .22s;","transition:left .26s cubic-bezier(.3,.1,.2,1),top .26s cubic-bezier(.3,.1,.2,1);")
# pieces
r("const B={flip:false,","""const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches||!document.body.animate;
const an=(e,k,o)=>{if(e&&!calm())return e.animate(k,{easing:'cubic-bezier(.2,.8,.2,1)',...o})};
const B={flip:false,""")
r("const want={};for(let i=0;i<64;i++)","const first=!Object.keys(this.ps).length;if(this.fall){this.fall.cancel();this.fall=null}const want={};for(let i=0;i<64;i++)")
r("let p;if(best>=0)p=free.splice(best,1)[0][1];else{","let p;if(best>=0){const[f0,q]=free.splice(best,1)[0];p=q;if(last&&f0==last.from&&s==last.to&&!q.dragged){const n=want[s][1]=='N';an(q.e.firstChild,[{transform:'none'},{transform:`translateY(${n?-62:-20}%) scale(${n?1.16:1.1})`,offset:.45},{transform:'scale(1.13,.86)',offset:.8},{transform:'none'}],{duration:n?380:320,easing:'ease-out'})}q.dragged=0}else{")
r("$('#board').insertBefore(e,this.o);p={k:want[s],e}}","$('#board').insertBefore(e,this.o);p={k:want[s],e};if(first){const[x,y]=xy(s);an(e.firstChild,[{transform:'translateY(-70%) scale(.8)',opacity:0},{transform:'translateY(4%) scale(1.06,.94)',opacity:1,offset:.7},{transform:'none',opacity:1}],{duration:320,delay:x*16+(y>3?7-y:y)*34,fill:'backwards'})}else if(last&&s==last.to){an(e.firstChild,[{transform:'scale(.2) rotate(-25deg)'},{transform:'scale(1.35)',offset:.6},{transform:'none'}],{duration:420});this.bits(s,12)}}")
r("free.forEach(([,p])=>p.e.remove());","""free.forEach(([f,p])=>{if(last&&f==last.to&&!calm()){an(p.e.firstChild,[{transform:'none',opacity:1},{transform:'scale(.3) rotate(50deg)',opacity:0}],{duration:240,delay:90,fill:'both'});setTimeout(()=>p.e.remove(),340);this.bits(f,9)}else p.e.remove()});
  if(last&&g.in_checkmate())for(const s in this.ps)if(this.ps[s].k==g.turn()+'K')this.fall=an(this.ps[s].e.firstChild,[{transform:'none'},{transform:'rotate(-7deg)',offset:.2},{transform:'rotate(96deg)',offset:.75},{transform:'rotate(84deg)',offset:.88},{transform:'rotate(90deg)'}],{duration:760,delay:330,fill:'forwards',easing:'ease-in'});this.nc=1;""")
r(" /* g: position, last:{from,to}",""" /* eclats de cases depuis une case */
 bits(s,n,far=1){if(calm())return;const b=$('#board'),w=b.clientWidth/8;let[x,y]=xy(s);if(this.flip)x=7-x;else y=7-y;for(let i=0;i<n;i++){const e=document.createElement('div'),z=w*(.1+Math.random()*.13),a=Math.PI*2*i/n+Math.random()*.6,d=w*(.6+Math.random()*.9)*far;e.className='bit';e.style.cssText=`width:${z}px;height:${z}px;background:${['#ff7d5e','#fff','#0c3a3e','#ffd23f'][i%4]}`;b.append(e);const X=(x+.5)*w-z/2,Y=(y+.5)*w-z/2,m=an(e,[{transform:`translate(${X}px,${Y}px)`,opacity:1},{transform:`translate(${X+Math.cos(a)*d}px,${Y+Math.sin(a)*d}px) rotate(${200*(i%2?1:-1)}deg)`,opacity:1,offset:.6},{transform:`translate(${X+Math.cos(a)*d*1.15}px,${Y+Math.sin(a)*d*1.15+w*.7*far}px) rotate(${320*(i%2?1:-1)}deg)`,opacity:0}],{duration:far>1?1000:520,delay:far>1?120:100,fill:'both'});m.onfinish=()=>e.remove()}},
 shake(){an($('#board'),[0,-9,8,-6,4,0].map(x=>({transform:`translateX(${x}px)`})),{duration:320,easing:'ease-out'})},
 /* g: position, last:{from,to}""")
r("const t=e.type=='pointerup'&&at(e);","const t=e.type=='pointerup'&&at(e);c.p.dragged=1;setTimeout(()=>c.p.dragged=0,60);")
r('h+=`<circle cx="${x}" cy="${y}" r=".48" fill="#e0321c" opacity=".75"/>`}}\n  this.u','h+=`<circle class="ck ${this.nc?\'new\':\'\'}" cx="${x}" cy="${y}" r=".48" fill="#e0321c" opacity=".75"/>`}}this.nc=0;\n  this.u')
r('h+=`<g transform="translate(${x} ${y}) rotate(${t})" fill','h+=`<g class="ar ${this.na?\'new\':\'\'}" transform="translate(${x} ${y}) rotate(${t})" fill')
r("arrow(...a){this.arr=a;this.paint()}","arrow(...a){this.arr=a;this.na=1;this.paint();this.na=0}")
r("$('#board').classList.toggle('win',!!w)};","if(w&&!$('#board').classList.contains('win')&&B.last)B.bits(B.last.to,30,2.6);$('#board').classList.toggle('win',!!w)};")
# mauvais coups
r("err++;tries++;const pre","err++;tries++;B.shake();const pre")
r("if(p.soft&&!x.in_stalemate()){warn","if(p.soft&&!x.in_stalemate()){B.shake();warn")
r("if(!v){state='perdu';","if(!v){state='perdu';B.shake();")
r("if(g.in_stalemate()){state='perdu';note","if(g.in_stalemate()){state='perdu';B.shake();note")
r("if(cap||!me){state='perdu';draw();","if(cap||!me){state='perdu';draw();B.shake();")
r("B.show(x,w,null);if(r)B.arrow([r.from,r.to,'#10282a']);","B.show(x,w,null);if(r)B.arrow([r.from,r.to,'#10282a']);B.shake();")
# damier : fleches qui se dessinent
r('return`<path transform="translate(${a+.5} ${b+.5}) rotate(${t})" d="M.45','return`<g class="ar" transform="translate(${a+.5} ${b+.5}) rotate(${t})"><path d="M.45')
r('H.45z" fill="#d8431f"/>`','H.45z" fill="#d8431f"/></g>`')
r("${CATS.map(([c,n])=>{const l=inC(c);if(!l.length)return'';","${CATS.map(([c,n],j)=>{const l=inC(c);if(!l.length)return'';")
r('<button class="th" data-go="c-${c}">','<button class="th" style="--n:${j}" data-go="c-${c}">')
# la miniature devient l'echiquier
r("const b=e.target.closest('[data-go]');if(b)go(b.dataset.go)});","""const q=e.target.closest('.art');if(q)an(q,[{transform:'none'},{transform:'scale(1.06,.92)',offset:.18},{transform:'translateY(-16%) rotate(-5deg)',offset:.5},{transform:'scale(1.07,.9)',offset:.82},{transform:'none'}],{duration:620,easing:'ease-out'});
 const b=e.target.closest('[data-go]');if(!b)return;const m=b.matches('.it,.cont')&&b.querySelector('svg');if(!document.startViewTransition||calm()||!m||!/^(o-.*-\\d+|p-\\d+|m-)/.test(b.dataset.go))return go(b.dataset.go);
 m.style.viewTransitionName='bd';const v=document.startViewTransition(()=>{m.style.viewTransitionName='';skip=true;go(b.dataset.go);route();const x=$('#board');if(x)x.style.viewTransitionName='bd'});v.finished.finally(()=>{const x=$('#board');if(x)x.style.viewTransitionName=''})});""")
r("let T=0,A={};","let T=0,A={},skip=false;")
r("addEventListener('hashchange',route);route();","addEventListener('hashchange',()=>{if(skip){skip=false;return}route()});route();")
# compteurs
r("$('#re').onclick=()=>{","if(!calm())document.querySelectorAll('.nums b').forEach(b=>{const n=+b.textContent;if(n<2)return;let t0;const f=t=>{t0=t0||t;const u=Math.min(1,(t-t0)/600);b.textContent=Math.round(n*(1-(1-u)**3));if(u<1)requestAnimationFrame(f)};requestAnimationFrame(f)});$('#re').onclick=()=>{")
r("#play{height:100%;","#play{overflow:hidden;position:relative;height:100%;")
open('studio/app.html','w').write(h)
