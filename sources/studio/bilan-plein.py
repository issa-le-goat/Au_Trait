# le bilan : sous le plateau, une phrase et un bouton. Le reste s'ouvre en pleine page, avec un petit echiquier par moment. Passe apres phrases.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. la page : plus de plateau, tout l'ecran pour lire (sur grand ecran, le plateau est a cote : il reste)
r(".bip{font-size:19px;",""".bff{display:none}.bif .bff{display:grid;gap:14px}.bff>*{margin:0!important}.bff h3,.rll h3{font-size:18px;margin:0}.bls{font-size:17px;line-height:1.4;margin:6px 0 0;text-wrap:pretty}.blr{padding:12px 16px;border-radius:calc(14px*var(--sq,1));background:var(--z1);color:var(--zx);font-size:17px;line-height:1.4}.blr b{display:block;font-size:14px;opacity:.8;margin-bottom:2px}#bil .blr b{font-size:14px}
.bfc{display:grid;grid-template-columns:minmax(0,152px) minmax(0,1fr);gap:4px 14px;align-items:start;scroll-margin-top:12px}.bfc h3{grid-column:1/-1;display:flex;align-items:baseline;gap:8px}.bfc h3 small{font-size:14px;font-weight:500;opacity:.8}.bfc>svg{width:100%;border-radius:calc(8px*var(--sq,1))}.bfc p{font-size:16px;line-height:1.4}.bfc>div{display:grid;gap:6px}#bil .bfc p b{display:inline;font-size:inherit}
.bfn{display:grid;grid-template-columns:1fr 1fr;gap:10px}.bfn p{padding:10px 14px;border-radius:calc(14px*var(--sq,1));background:var(--z1);color:var(--zx);font-size:14px;line-height:1.3}.bfn b,#bil .bfn b{display:block;font:800 24px/1.15 Gabarito,Figtree,sans-serif}.bfx{display:flex;flex-wrap:wrap;gap:10px}.bfx .act{margin:0;flex:1 1 auto}#bil .bic{margin-bottom:16px}.bic small:last-of-type{bottom:-15px!important}.bic>b[data-j]{cursor:pointer}.bic>b[data-j]::before{content:"";position:absolute;inset:-14px}
@media(max-width:699px),(max-height:479px),(max-aspect-ratio:1/1){#play.bif :is(#board,#moves,.pdb,#cr){display:none}#play.bif :is(.main,.side){display:flex;flex:1;min-height:0;height:auto}}
@media(max-width:339px){.bfc{grid-template-columns:minmax(0,120px) minmax(0,1fr)}}
.bip{font-size:19px;""")
r("$('#play').classList.remove('s10');$('#play').classList.toggle('pz'","$('#play').classList.remove('s10','bif');$('#play').classList.toggle('pz'")

# ---- 2. les morceaux du bilan
r("/* fini : appele quand l'erreur a corriger est connue */","""/* le bilan prend tout l'ecran, ou rend la place au plateau */
const biPlein=x=>{$('#play').classList.toggle('bif',!!x);const p=$('#panel');if(p)p.scrollTop=0},
/* l'echiquier d'un moment : la fleche jaune est le bon coup, la rouge le coup a eviter */
biMini=(x,flip)=>{const mal=x.b&&x.b!=x.m,g=()=>new Chess(x.f),a=g().move(x.m),b=mal&&g().move(x.b),P=s=>{const c=s.charCodeAt(0)-97,l=+s[1]-1;return flip?[7.5-c,l+.5]:[c+.5,7.5-l]},F=(m,c)=>{const[x1,y1]=P(m.from),[x2,y2]=P(m.to),d=Math.hypot(x2-x1,y2-y1),u=(x2-x1)/d,v=(y2-y1)/d,n=k=>k.toFixed(2),X=x2-u*.42,Y=y2-v*.42;return`<g fill="${c}" stroke="#0007" stroke-width=".04"><path d="M${n(x1+v*.09)} ${n(y1-u*.09)}L${n(X+v*.09)} ${n(Y-u*.09)}L${n(X+v*.26)} ${n(Y-u*.26)}L${n(x2)} ${n(y2)}L${n(X-v*.26)} ${n(Y+u*.26)}L${n(X-v*.09)} ${n(Y+u*.09)}L${n(x1-v*.09)} ${n(y1+u*.09)}z"/></g>`};return miniS(x.f,flip).replace('</svg>',F(a,mal?'#c22a1c':'#fccb3d')+(b?F(b,'#fccb3d'):'')+'</svg>')},
biNom={beau:'Très beau coup',meilleur:'Meilleur coup',tournant:'Le tournant',manque:'Occasion manquée'},
/* un moment, explique : ce qui a ete joue, ce que ca change, et le meilleur coup */
biDit=(E,m,me,nom)=>{const x=E[m.k],y=E[m.k+1],mv=(f,s)=>new Chess(f).move(s),un=t=>(t.match(/^.*?[.!?](?= |$)/)||[''])[0],J=`<b>${fr(x.m)}</b>`,P=t=>`<p>${t}</p>`;
 if(m.t=='beau'||m.t=='meilleur')return P((e=>e?`${J} : ${e[0].toLowerCase()+e.slice(1)}`:J)(un(expl(x.f,mv(x.f,x.m),true))))+P(m.t=='beau'?'Tous les autres coups étaient nettement moins bons.':'C\\'était le meilleur coup de la position.');
 if(x.c!=me)return P(`${esc(nom)} joue ${J}, et ça t'aide.`)+(x.b&&x.b!=x.m?P(`<b>${fr(x.b)}</b> était mieux.`):'');
 let c='';if(m.t=='tournant'&&y&&y.b)try{const v=me=='w'?1:-1;c=cause(x.f,x.m,mv(y.f,y.b),-v*y.s,x.b,{grave:1}).t||''}catch(e){}
 return P(`Tu joues ${J}. ${c}`)+P(`<b>${fr(x.b)}</b> ${m.t=='manque'?'gagnait davantage':'était plus fort'}.`)},
/* sous le plateau : la phrase courte. La lecon a sa place dans la page */
biCoupe=t=>{const i=t.indexOf('Ce que cette partie apprend : ');if(i<0)return[t,''];let l=t.slice(i+30),s=t.slice(0,i).trim();const z=/ (Au coup \\d+, .* était plus fort\\.)$/.exec(l);if(z){l=l.slice(0,z.index);s=[s,z[1]].filter(Boolean).join(' ')}return[s,l]};
/* fini : appele quand l'erreur a corriger est connue */""")
r("<small>L'autre devant</small>","<small>Ton adversaire devant</small>")

# le point est pose sur la ligne
r("top:${p[m.k+1][1]/H*100}%","top:${p[m.k+1][1]}px")
# « Tres beau coup » reste rare : deux pions d'ecart avec tous les autres coups
r("second!==null&&biEcart(s,second)>=biBEAU&&","second!==null&&biEcart(s,second)>=200&&")

# ---- 3. la partie contre un bot
a=h.index("function bilan(G,b,r,fin,fini){");z=h.index("/* ==== la course aux problemes ====",a)
h=h[:a]+"""function bilan(G,b,r,fin,fini){const z=$('#bil'),s=$('#bis'),t=T,vif=()=>T==t;if(!z)return;const res=r=='w'?'gagne':r=='l'?'perdu':'nulle',court=G.m.length<16,dit=x=>{z.innerHTML=x},bref=x=>{s.textContent=x},lec=x=>x?`<p class="blr"><b>À retenir</b>${esc(x)}</p>`:'';A.mf=0;
 if(fin=='abandon'&&court){bref(`Partie arrêtée après ${biN(G.m.length-1)} coup${G.m.length>2?'s':''}.`);dit(biCourt(G)||'<p class="foot">Partie trop courte pour un bilan complet.</p>');journal('bilan_vu',{resultat:res});return}
 bref('Je relis ta partie…');dit('<p class="foot">Le détail arrive dans quelques secondes.</p>');
 biCalcul(G,r,fin,b.n,vif).then(R=>{if(!R||!vif()||!z.isConnected)return;const{E,mo}=R;if(R.bas&&!G.rp){const e=R.bas;A.mo={e:{l:e.l,f:e.f,y:e.m,b:e.b,x:e.x,n:e.i},b:b.id,me:G.me,m:G.m.slice()};fini()}journal('bilan_vu',{resultat:res});if(R.bas)ajLc(biHab(E,R.bas),G);
  const[ph,le]=biCoupe(R.t);bref(ph||`La partie a duré ${biN(E.length-2)} coups.`);if(court)return dit(lec(le)+ajTemps(G));
  const pz=ajPzTxt(G),pn=/Pièces données : (\\d+)\\./.exec(pz),av=pz.replace(/Pièces données : \\d+\\.\\s*/,'');
  dit(`${lec(le)}${biCourbe(E,G.me,mo)}${mo.map((m,j)=>`<section class="bfc" id="bfc${j}"><h3>${biNom[m.t]} <small>coup ${biN(m.k)}</small></h3>${biMini(E[m.k],G.me=='b')}<div>${biDit(E,m,G.me,b.n)}</div></section>`).join('')}<div class="bfn"><p><b>${R.bons} sur ${R.tot}</b>bons coups</p>${pn?`<p><b>${pn[1]}</b>pièce${pn[1]>1?'s':''} donnée${pn[1]>1?'s':''}</p>`:''}</div>${/>[^<]/.test(av)?av:''}${ajTemps(G)}`);
  z.querySelector('.bic').onclick=e=>{const q=e.target.closest('[data-j]');if(q){journal('bilan_moment',{type:mo[+q.dataset.j].t});$('#bfc'+q.dataset.j).scrollIntoView({block:'start',behavior:calm()?'auto':'smooth'})}};
 }).catch(()=>{if(vif()&&z.isConnected){bref('Le bilan complet n\\'est pas disponible cette fois.');dit(`${jeuBien(G)}${r=='l'&&A.mo?jeuErr(A.mo.e):''}`);journal('bilan_vu',{resultat:res})}})}
"""+h[z:]
# le panneau : le resultat, la phrase. Le reste attend dans .bff
r("+row(face(b,over=='l'?'yes':'ok'),esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+ajPreuve(G,over)+(ajNx?ajSuivant(ajNx):'')+(G.rp?'':'<div id=\"bil\"></div>'+(over=='l'&&!OD(b)?sortieTxt(b):'')+sugHtml(sg0))+(A.dq?","+(BF?'<p class=\"bls\" id=\"bis\" role=\"status\"></p>'+(over=='l'?sortieTxt(b):'')+'<div class=\"bff\">':'')+row(face(b,over=='l'?'yes':'ok'),esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+ajPreuve(G,over)+(BF?'<div id=\"bil\"></div>'+(G.e?`<button class=\"act sec2 dqd\" data-go=\"reviser\">Mes gaffes (${G.e})</button>`:'')+(ajNx?ajSuivant(ajNx):'')+sugHtml(sg0)+(A.dq||A.fg?'<div class=\"bfx\">':''):'')+(A.dq?")
r("Voir le film</button>':'')+(A.em?newEm(tsvg(tokens(G.m)","Voir le film</button>':'')+(BF&&(A.dq||A.fg)?'</div>':'')+(A.em?newEm(tsvg(tokens(G.m)")
r("'L\\'empreinte de cette partie',(e=>()=>openEm(emOf(e)))(A.em)):'')}\n  else{if(ht)","'L\\'empreinte de cette partie',(e=>()=>openEm(emOf(e)))(A.em)):'')+(BF?'</div>':'')}\n  else{if(ht)")
r("const ajNx=over=='w'&&!G.rp&&!OD(b)?rvSuit(b):null;if(over){","const ajNx=over=='w'&&!G.rp&&!OD(b)?rvSuit(b):null,BF=over&&!G.rp&&!G.f0&&!OD(b)&&G.m.length;if(over){")
# les boutons : le bilan d'abord, puis « Trouve mieux » et la suite dans la page
r("const cmd=()=>\n  ctl(over&&G.f0?","const bifB=L=>{const o=$('#play').classList.contains('bif'),va=x=>()=>{biPlein(x);if(x)journal('bilan_ouvert');cmd();$('#ctl .pri')?.focus({preventScroll:true})},c=over=='l'&&sortie2()&&sortieBtn(b,'l',()=>A.mo?'moment':'',0,me);if($('#bk')){const k=$('#bk');k._f=k._f||k.onclick;k.onclick=o?va(0):k._f}return o?[[$('#board').offsetWidth?'Résumé':'Plateau',va(0)],...L.filter(x=>x[0]!='Terminer'&&!/^Mes gaffes/.test(x[0]))]:c?c.map(x=>/^Comprendre/.test(x[0])?[x[0],()=>{journal('sortie_defaite',{choix:'comprendre'});va(1)()},x[2]]:x):[...L.filter(x=>x[0]!='Trouve mieux'&&!/^Mes gaffes/.test(x[0])).map(x=>[x[0],x[1]]),['Voir le bilan',va(1),'pri']]},cmd=()=>\n  ctl((BF?bifB:x=>x)(over&&G.f0?")
r(":over=='l'&&!G.rp&&sortie2()?sortieBtn(b,'l',()=>A.mo?'moment':'',0,me):over&&A.mo&&!G.rp?",":over&&A.mo&&!G.rp?")
r("A.ab=0;T++;over='l';quit=true;done();draw()}]]);cmd();","A.ab=0;T++;over='l';quit=true;done();draw()}]]));cmd();")

# ---- 4. le bilan d'une partie importee : meme place. Le plateau revient des qu'on revoit un coup
r("function bilanV(){A.nx=0;","function bilanV(){biPlein(1);A.nx=0;")
r("function pasV(k){A.nx=0;","function pasV(k){biPlein(0);A.nx=0;")
r("function rejV(k){","function rejV(k){biPlein(0);")
r('<th scope="col">L\'autre</th>','<th scope="col">Adversaire</th>')
open('studio/app.html','w').write(h)
