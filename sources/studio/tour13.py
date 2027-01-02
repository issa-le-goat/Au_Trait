# tour 13 : jouer a deux. Le meme telephone (prenoms, pendule, score, revanche, bilan), et deux telephones sur le meme Wi-Fi, sans serveur. Passe apres tour12.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- la pendule sait servir hors de la partie contre un bot. o.noms : deux prenoms ; o.h : la page ; o.dur : elle ne s'arrete pas quand l'ecran est cache
r("${c==o.me?'Toi':o.nom}</span><b role=\"timer\">","${o.noms?esc(o.noms[c]):c==o.me?'Toi':o.nom}</span><b role=\"timer\">")
r("n.setAttribute('aria-label',`${c==o.me?'Il te reste':'Il lui reste'} ${x}`)","n.setAttribute('aria-label',o.noms?`Il reste ${x} à ${o.noms[c]}`:`${c==o.me?'Il te reste':'Il lui reste'} ${x}`)")
r("e.classList.toggle('bas',c==o.me&&r<=2e4)","e.classList.toggle('bas',(c==o.me||!!o.noms)&&r<=2e4)")
r("if(tour==o.me&&!D.av&&reste(o.me)<=2e4)","if(!o.noms&&tour==o.me&&!D.av&&reste(o.me)<=2e4)")
r("if(G.m.length&&!tour&&!document.hidden)lance(c)","if(G.m.length&&!tour&&(o.dur||!document.hidden))lance(c)")
r("if(document.hidden){stop();rawSave();peint()}else va()}","if(document.hidden){if(!o.dur)stop();rawSave();peint()}else va()}")
r("quitte=()=>{if(location.hash!='#partie')","quitte=()=>{if(location.hash!=(o.h||'#partie'))")

# ---- le meme telephone
i=h.index("/* ==== a deux sur ce telephone ====");j=h.index("/* ==== un coup par lien ====")
h=h[:i]+r"""/* ==== a deux sur ce telephone ==== P.duo {m: coups, r: 1 si l'echiquier se retourne, n: les deux prenoms, w: celui qui a les blancs, sc: [lui, l'autre, nulles], p: minutes, pd: la pendule, f: la fin {g: gagnant 'w', 'b' ou '', t: phrase}} */
const dxPd=p=>p?{b:p*6e4,i:p==15?1e4:0,t:{w:p*6e4,b:p*6e4}}:null,
/* les fins lues sur l'echiquier. nom(camp) rend le prenom, ou rien */
dxIssue=(g,nom)=>{const c=g.turn()=='w'?'b':'w',n=nom(c);return g.in_checkmate()?{g:c,t:n?`Mat ! ${n} gagne.`:`Mat ! Les ${c=='w'?'blancs':'noirs'} gagnent.`}:g.in_stalemate()?{g:'',t:'Pat : partie nulle.'}:g.insufficient_material()?{g:'',t:'Nulle : plus assez de pièces.'}:g.in_threefold_repetition()?{g:'',t:'Nulle : trois fois la même position.'}:g.in_draw()?{g:'',t:'Nulle : cinquante coups sans prise.'}:null},
dxTemps=(g,c,nom)=>{const a=c=='w'?'b':'w',n=nom(a);return xMat(g,a)?{g:a,t:`Temps écoulé. ${n?`${n} gagne.`:`Les ${a=='w'?'blancs':'noirs'} gagnent.`}`}:{g:'',t:'Temps écoulé, mais l\'autre ne peut plus mater : nulle.'}},
dxLit=D=>{const g=new Chess();let l=null;D.m=D.m.filter(s=>{const m=typeof s=='string'&&g.move(s);if(m)l=m;return m});return[g,l]},
duNom=(D,c)=>D.n[c=='w'?D.w:1-D.w],
/* le bilan d'une partie a deux, du cote choisi. Rien n'est garde, et les erreurs ne vont pas dans les revisions */
dxRl=id=>{const di=id=='kd',D=di?P.dir:P.duo;if(!D||!D.f||!D.m)return null;const me=di?D.me:id=='kw'?'w':'b',o=di?D.n||'ton pote':duNom(D,me=='w'?'b':'w')||(me=='w'?'les noirs':'les blancs'),m=D.m.join(' '),x=rbC.get(id);if(x&&x.m==m&&x.o==o)return x;const y={id:'k'+id[1]+rbId({m,d:'',o}),me,r:!D.f.g?'n':D.f.g==me?'g':'p',o,d:jJour(),m,L:{k:0,i:0},bl:[]};rbC.set(id,y);return y};
function pageDuo(){const D=P.duo=P.duo&&Array.isArray(P.duo.m)?P.duo:{m:[],r:0};if(!Array.isArray(D.n)||D.n.length!=2)Object.assign(D,{n:['',''],w:0,sc:[0,0,0],p:0});const T1=T;let[g,l]=dxLit(D),menu=0,H=null;const nom=c=>duNom(D,c),dit=c=>nom(c)||(c=='w'?'Blancs':'Noirs'),L2=()=>D.n[0]&&D.n[1];
 shell('À deux','Sur ce téléphone','jouer');B.flip=false;B.init();
 const score=()=>L2()&&D.sc[0]+D.sc[1]+D.sc[2]?`<p class="say o sco">${esc(D.n[0])} ${D.sc[0]}, ${esc(D.n[1])} ${D.sc[1]}${D.sc[2]?`, ${D.sc[2]} nulle${ajS(D.sc[2])}`:''}.</p>`:'',
 fin=f=>{if(T!=T1||D.f)return;D.f=f;D.sc[!f.g?2:f.g=='w'?D.w:1-D.w]++;if(H)H.stop();save();journal('duo_fini',{coups:D.m.length});menu=0;d()},
 neuf=x=>{Object.assign(D,{m:[],f:null,pd:dxPd(D.p),...x});save();T++;pageDuo()},
 pose=()=>{if(H)H.stop();document.querySelector('#play .pdb')?.remove();H=pdPose(D,{me:'w',op:'b',noms:{w:dit('w'),b:dit('b')},h:'#duo',tour:()=>g.turn(),fini:()=>!!D.f,tombe:c=>fin(dxTemps(g,c,nom))})};
 if(!D.m.length)D.pd=dxPd(D.p);const i0=!D.f&&dxIssue(g,nom);if(i0){D.f=i0;save()}pose();
 function d(){const f=D.f;if(D.r&&!f){const x=g.turn()=='b';if(B.flip!=x){B.flip=x;B.init()}}B.show(g,l,f||menu?null:m=>{lus();l=g.move(m);D.m.push(l.san);if(D.pd&&D.m.length==1)pose();const i=dxIssue(g,nom);save();if(i)return fin(i);H.va();if(D.r)return B.show(g,l,null),wait(d,calm()?0:450);d()});strip('w',D.m,D.m.length);H.va();const pan=$('#panel'),t=g.turn(),neu=!D.m.length;
  if(f){pan.innerHTML=`<h2 class="${/^Mat/.test(f.t)?'good':''}" role="status">${esc(f.t)}</h2>${score()}`;return ctl([['Terminer',()=>{neuf({});go('jouer')}],...(D.m.length>9?[['Bilan',bilan]]:[]),['Revanche',()=>neuf({w:1-D.w}),'pri']])}
  if(menu){pan.innerHTML=`<p class="s10t">Finir la partie ?</p><div class="mn">${[['w',`${dit('w')} : abandon`],['b',`${dit('b')} : abandon`],['n','Nulle, vous êtes d\'accord'],['z','Recommencer sans compter']].map(([k,t])=>`<button data-k="${k}"><span><b>${esc(t)}</b></span></button>`).join('')}</div>`;pan.scrollTop=0;
   pan.querySelector('.mn').onclick=e=>{const b=e.target.closest('[data-k]');if(!b)return;const k=b.dataset.k,a=k=='w'?'b':'w';if(k=='z'){const m=D.m.slice(),p=D.pd;neuf({});return avis('Nouvelle partie.',()=>{D.m=m;D.pd=p;save();if(location.hash=='#duo'){T++;pageDuo()}})}fin(k=='n'?{g:'',t:'Nulle, d\'un commun accord.'}:{g:a,t:`Abandon. ${nom(a)?nom(a)+' gagne.':`Les ${a=='w'?'blancs':'noirs'} gagnent.`}`})};return ctl([['Continuer la partie',()=>{menu=0;d()},'pri']])}
  pan.innerHTML=`<p class="s10t" role="status">${nom(t)?`À ${esc(nom(t))} de jouer, avec les ${t=='w'?'blancs':'noirs'}.`:`Aux ${t=='w'?'blancs':'noirs'} de jouer.`}${g.in_check()?' Échec !':''}</p>${ajR50(g.fen())}${neu?`${score()}<div class="duq">${['w','b'].map(c=>`<label class="lb0">${c=='w'?'Blancs':'Noirs'}<input class="dn" data-c="${c}" maxlength="20" autocomplete="off" placeholder="Prénom" value="${esc(nom(c))}"></label>`).join('')}</div><p class="lb0" id="dulp">Pendule</p><div class="chips" id="dup" role="group" aria-labelledby="dulp">${PDL.map(([v,t])=>`<button data-v="${v}" aria-pressed="${v==D.p}">${t}</button>`).join('')}</div>`:''}<button class="txj" id="dur" aria-pressed="${!!D.r}">Retourner l'échiquier à chaque coup : <b>${D.r?'oui':'non'}</b></button><p class="foot">${neu?'Posez le téléphone entre vous. Les blancs jouent, et la partie commence.':'La partie reste là si vous quittez.'}</p>`;
  $('#dur').onclick=()=>{lus();D.r=D.r?0:1;save();if(!D.r&&B.flip){B.flip=false;B.init()}d()};
  if(neu){pan.querySelectorAll('.dn').forEach(x=>x.onchange=()=>{lus();pose();H.va()});$('#dup').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;lus();D.p=+b.dataset.v;D.pd=dxPd(D.p);save();pose();d()}}
  ctl(neu?[]:[['Reprendre un coup',()=>{D.m.pop();save();[g,l]=dxLit(D);if(!D.m.length)D.pd=dxPd(D.p);d()},'',!!D.pd],['Finir',()=>{menu=1;d()}]])}
 /* les prenoms, lus au premier coup. Un prenom change : le score repart de zero */
 function lus(){const I=[...document.querySelectorAll('.duq .dn')];if(!I.length)return;const a=D.n.slice();for(const x of I)D.n[x.dataset.c=='w'?D.w:1-D.w]=ajNom(x.value);if(D.n[0]!=a[0]||D.n[1]!=a[1])D.sc=[0,0,0];save()}
 function bilan(){$('#panel').innerHTML=`<p class="s10t">Le bilan de qui ?</p><p>L'appli relit la partie et montre les erreurs d'un des deux.</p>`;ctl([[dit('w'),()=>go('relire-kw')],[dit('b'),()=>go('relire-kb')],['Retour',()=>{menu=0;d()}]])}
 d()}
"""+h[j:]
r("rlDe=id=>id[0]=='b'?rbDe(id):","rlDe=id=>/^k[wbd]$/.test(id)?dxRl(id):id[0]=='b'?rbDe(id):")
r("ou=id[0]=='b'?'parties':'importer';","ou=id[0]=='b'?'parties':id=='kd'?'direct':id[0]=='k'?'duo':'importer';")

# ---- deux telephones, le meme Wi-Fi
r("/* ==== le devoir ==== dix positions",r"""/* ==== un QR code ==== norme ISO 18004, octets, correction L, versions 1 a 20. Rend le dessin SVG */
const QRC=[7,10,15,20,26,18,20,24,30,18,20,24,26,30,22,24,28,30,28,28],QRB=[1,1,1,1,1,2,2,2,2,4,4,4,4,4,6,6,6,6,7,8];
function qrMat(txt){const by=[...new TextEncoder().encode(txt)],brut=v=>{let n=(16*v+128)*v+64;if(v>1){const a=(v/7|0)+2;n-=(25*a-10)*a-55;if(v>6)n-=36}return n},cap=v=>(brut(v)>>3)-QRC[v-1]*QRB[v-1];
 let v=1;while(v<=20&&by.length*8+4+(v<10?8:16)>cap(v)*8)v++;if(v>20)return null;const N=4*v+17,bits=[],met=(x,n)=>{for(let i=n-1;i>=0;i--)bits.push(x>>>i&1)};
 met(4,4);met(by.length,v<10?8:16);by.forEach(b=>met(b,8));const C=cap(v)*8;met(0,Math.min(4,C-bits.length));met(0,(8-bits.length%8)%8);for(let p=236;bits.length<C;p^=236^17)met(p,8);const da=[];for(let i=0;i<C;i+=8)da.push(parseInt(bits.slice(i,i+8).join(''),2));
 /* Reed-Solomon sur GF(256) */
 const mul=(x,y)=>{let z=0;for(let i=7;i>=0;i--){z=z<<1^(z>>>7)*285;z^=(y>>>i&1)*x}return z},ec=QRC[v-1],nb=QRB[v-1],div=Array(ec).fill(0);div[ec-1]=1;for(let i=0,e=1;i<ec;i++){for(let j=0;j<ec;j++){div[j]=mul(div[j],e);if(j+1<ec)div[j]^=div[j+1]}e=mul(e,2)}
 const tot=brut(v)>>3,court=nb-tot%nb,lc=(tot/nb|0)-ec,bl=[];for(let i=0,k=0;i<nb;i++){const d=da.slice(k,k+=lc+(i<court?0:1)),q=Array(ec).fill(0);for(const b of d){const f=b^q.shift();q.push(0);div.forEach((c,j)=>q[j]^=mul(c,f))}bl.push([d,q])}
 const su=[];for(let i=0;i<=lc;i++)for(const[d]of bl)if(i<d.length)su.push(d[i]);for(let i=0;i<ec;i++)for(const[,q]of bl)su.push(q[i]);
 const M=Array.from({length:N},()=>Array(N).fill(0)),F=Array.from({length:N},()=>Array(N).fill(0)),pt=(x,y,b)=>{M[y][x]=b?1:0;F[y][x]=1};
 for(let i=0;i<N;i++){pt(6,i,i%2==0);pt(i,6,i%2==0)}for(const[a,b]of[[3,3],[N-4,3],[3,N-4]])for(let y=-4;y<5;y++)for(let x=-4;x<5;x++){const s=Math.max(Math.abs(x),Math.abs(y)),X=a+x,Y=b+y;if(X>=0&&X<N&&Y>=0&&Y<N)pt(X,Y,s!=2&&s!=4)}
 const al=[];if(v>1){const n=(v/7|0)+2,p=Math.ceil((v*4+4)/(n*2-2))*2;for(let q=N-7;al.length<n-1;q-=p)al.unshift(q);al.unshift(6)}al.forEach((a,i)=>al.forEach((b,j)=>{const d=al.length-1;if(!i&&!j||!i&&j==d||i==d&&!j)return;for(let y=-2;y<3;y++)for(let x=-2;x<3;x++)pt(a+x,b+y,Math.max(Math.abs(x),Math.abs(y))!=1)}));
 const fo=m=>{const d=8|m;let e=d;for(let i=0;i<10;i++)e=e<<1^(e>>>9)*1335;const b=(d<<10|e)^21522,t=i=>b>>>i&1;for(let i=0;i<6;i++)pt(8,i,t(i));pt(8,7,t(6));pt(8,8,t(7));pt(7,8,t(8));for(let i=9;i<15;i++)pt(14-i,8,t(i));for(let i=0;i<8;i++)pt(N-1-i,8,t(i));for(let i=8;i<15;i++)pt(8,N-15+i,t(i));pt(8,N-8,1)};fo(0);
 if(v>6){let e=v;for(let i=0;i<12;i++)e=e<<1^(e>>>11)*7973;const b=v<<12|e;for(let i=0;i<18;i++){const a=N-11+i%3,c=i/3|0;pt(a,c,b>>>i&1);pt(c,a,b>>>i&1)}}
 let k=0;for(let d=N-1;d>0;d-=2){if(d==6)d=5;for(let z=0;z<N;z++)for(let j=0;j<2;j++){const x=d-j,y=(d+1&2)?z:N-1-z;if(!F[y][x]&&k<su.length*8){M[y][x]=su[k>>3]>>>7-(k&7)&1;k++}}}
 const MA=[(x,y)=>(x+y)%2,(x,y)=>y%2,x=>x%3,(x,y)=>(x+y)%3,(x,y)=>((x/3|0)+(y/2|0))%2,(x,y)=>x*y%2+x*y%3,(x,y)=>(x*y%2+x*y%3)%2,(x,y)=>((x+y)%2+x*y%3)%2],ma=m=>{for(let y=0;y<N;y++)for(let x=0;x<N;x++)if(!F[y][x]&&!MA[m](x,y))M[y][x]^=1};
 /* le masque qui laisse le moins de paquets de la meme couleur */
 const no=()=>{let s=0,n=0;for(let a=0;a<N;a++)for(const f of[i=>M[a][i],i=>M[i][a]])for(let i=1,c=1;i<=N;i++){if(i<N&&f(i)==f(i-1))c++;else{if(c>4)s+=c-2;c=1}}for(let y=0;y<N;y++)for(let x=0;x<N;x++){n+=M[y][x];if(x&&y&&M[y][x]==M[y-1][x]&&M[y][x]==M[y][x-1]&&M[y][x]==M[y-1][x-1])s+=3}return s+Math.abs(n/N/N-.5)*200};
 let b=0,bn=1e9;for(let m=0;m<8;m++){ma(m);fo(m);const s=no();if(s<bn){bn=s;b=m}ma(m)}ma(b);fo(b);return M}
const qrSvg=(t,nom)=>{const M=qrMat(t);if(!M)return'';const N=M.length+8;return`<svg class="qr" viewBox="0 0 ${N} ${N}" role="img" aria-label="${nom}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h${N}v${N}H0z"/><path fill="#000" d="${M.map((r,y)=>r.map((c,x)=>c?`M${x+4} ${y+4}h1v1h-1z`:'').join('')).join('')}"/></svg>`};
/* ==== deux telephones, le meme Wi-Fi ==== les deux navigateurs se parlent directement (WebRTC, sans aucun serveur, ni STUN ni TURN). Il faut juste echanger deux codes : l'invitation, puis la reponse.
   Un code : sens . ufrag . mot de passe . empreinte . adresses . (reponse : ufrag de l'invitation) . prenom. Rien n'y est garde en clair que l'adresse de l'appareil sur le reseau local.
   P.dir {i: partie, m: coups, me, n: son prenom, sc: [moi, lui, nulles], p: minutes, pd, f: la fin} */
const dxU=s=>s.replace(/\+/g,'-').replace(/\//g,'_'),dxS=s=>s.replace(/-/g,'+').replace(/_/g,'/'),dxB=a=>dxU(b64(a)).replace(/=+$/,''),dxN=s=>{try{return ajNom(new TextDecoder().decode(Uint8Array.from(atob(dxS(s)),c=>c.charCodeAt(0))))}catch(e){return''}},
dxOui=()=>typeof RTCPeerConnection=='function',
dxCode=(sdp,sens,tag,nom)=>{const x=k=>(sdp.match(new RegExp('a='+k+':(\\S+)'))||[])[1]||'',fp=(sdp.match(/a=fingerprint:sha-256 ([\dA-F:]{95})/i)||[])[1];if(!fp)return'';const A=[];for(const m of sdp.matchAll(/a=candidate:\S+ 1 udp \d+ (\S+) (\d+) typ host/gi)){const a=m[1],ip=/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/.exec(a),md=/^([\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12})\.local$/i.exec(a),z=ip?ip.slice(1).map(n=>(+n).toString(16).padStart(2,'0')).join(''):md?md[1].replace(/-/g,'').toLowerCase():'';if(z&&A.length<3)A.push(z+'p'+m[2])}
 return A.length?[sens,dxU(x('ice-ufrag')),dxU(x('ice-pwd')),dxB(Uint8Array.from(fp.split(':'),h=>parseInt(h,16))).slice(0,43),A.join('_'),tag||'0',nom?dxB(new TextEncoder().encode(nom)):'0'].join('.'):''},
/* tout est verifie avant d'entrer dans la description de connexion */
dxLis=t=>{const m=/(?:^|#direct-)([ir])\.([\w-]{4,256})\.([\w-]{22,256})\.([\w-]{43})\.([\da-fp_]{9,160})\.([\w-]{1,256})\.([\w-]{1,120})$/.exec(String(t||'').trim());if(!m)return null;const A=m[5].split('_').map(a=>/^([\da-f]{8}|[\da-f]{32})p(\d{1,5})$/.exec(a));if(A.some(a=>!a||+a[2]>65535)||A.length>3)return null;
 const fp=[...atob(dxS(m[4])+'=')].map(c=>c.charCodeAt(0).toString(16).padStart(2,'0').toUpperCase()).join(':'),ad=a=>a.length==8?a.match(/../g).map(h=>parseInt(h,16)).join('.'):a.replace(/^(.{8})(.{4})(.{4})(.{4})(.{12})$/,'$1-$2-$3-$4-$5')+'.local';
 return{k:m[1],u:m[2],tag:m[6],n:m[7]=='0'?'':dxN(m[7]),sdp:['v=0','o=- 1 2 IN IP4 127.0.0.1','s=-','t=0 0','a=group:BUNDLE 0','m=application 9 UDP/DTLS/SCTP webrtc-datachannel','c=IN IP4 0.0.0.0',...A.map((a,i)=>`a=candidate:${i+1} 1 udp ${2113937151-i} ${ad(a[1])} ${a[2]} typ host`),'a=ice-ufrag:'+dxS(m[2]),'a=ice-pwd:'+dxS(m[3]),'a=fingerprint:sha-256 '+fp,'a=setup:'+(m[1]=='i'?'actpass':'active'),'a=mid:0','a=sctp-port:5000','a=max-message-size:16384',''].join('\r\n')}};
let DX=null;const dxOk=()=>!!DX&&DX.ok,dxDit=o=>{try{if(dxOk())DX.ch.send(JSON.stringify(o))}catch(e){}},dxVue=()=>{if(location.hash=='#direct'){T++;pageDirect()}},
dxFerme=()=>{const x=DX;DX=null;if(x){x.pc.onconnectionstatechange=null;x.ch.onclose=null;try{x.pc.close()}catch(e){}}if(x&&x.veille)x.veille.release().catch(()=>{})},
dxVal=D=>D&&Array.isArray(D.m)&&/^[wb]$/.test(D.me)&&AJID.test(D.i||'')&&Array.isArray(D.sc);
/* ouvre la connexion. inv : l'invitation lue, si c'est moi qui reponds. Rend le code a montrer */
async function dxOuvre(inv,hote){dxFerme();const pc=new RTCPeerConnection({iceServers:[]}),ch=pc.createDataChannel('autrait',{negotiated:true,id:0}),x=DX={pc,ch,ok:0,hote,code:''};
 ch.onopen=()=>{if(DX!=x)return;x.ok=1;const D=dxVal(P.dir)?P.dir:null;dxDit({t:'moi',v:1,n:A.dn||'',...(D&&!D.f?{i:D.i,m:D.m}:{})});journal('direct_ouvert');snd('ok',.1);if(navigator.wakeLock)navigator.wakeLock.request('screen').then(w=>{if(DX==x)x.veille=w;else w.release()}).catch(()=>{})};
 ch.onmessage=e=>{if(DX==x&&typeof e.data=='string'&&e.data.length<2e4){let o;try{o=JSON.parse(e.data)}catch(y){return}if(o&&typeof o=='object')dxRecu(o)}};
 const coupe=()=>{if(DX!=x)return;const av=x.ok;dxFerme();if(av){avis('La connexion est coupée.');dxVue()}};ch.onclose=coupe;
 pc.onconnectionstatechange=()=>{if(DX!=x)return;const s=pc.connectionState;if(s=='closed'||s=='failed'&&x.ok)return coupe();const f=x.ok&&s=='disconnected'?1:0;if(f!=(x.faible||0)){x.faible=f;if(location.hash=='#direct'&&$('#dxf'))$('#dxf').hidden=!f}};
 if(inv)await pc.setRemoteDescription({type:'offer',sdp:inv.sdp});await pc.setLocalDescription(inv?await pc.createAnswer():await pc.createOffer());
 await new Promise(y=>{if(pc.iceGatheringState=='complete')return y();pc.onicegatheringstatechange=()=>pc.iceGatheringState=='complete'&&y();setTimeout(y,2500)});if(DX!=x)return'';
 return x.code=dxCode(pc.localDescription.sdp,inv?'r':'i',inv?inv.u:'',A.dn||'')}
const dxLien=c=>duLien('').replace(/#.*$/,'')+'#direct-'+c,
/* la reponse de l'autre. Elle doit repondre a l'invitation affichee ici */
dxPrend=async t=>{const r=dxLis(t);if(!r||r.k!='r')return'Ce n\'est pas une réponse. Copie le lien affiché sur son téléphone.';if(!DX||!DX.hote)return'Cette invitation n\'est plus ouverte. Refais-en une.';if(r.tag!=dxLis(DX.code).u)return'Cette réponse va avec une autre invitation.';if(DX.pris)return'';DX.pris=1;try{await DX.pc.setRemoteDescription({type:'answer',sdp:r.sdp});return''}catch(e){DX&&(DX.pris=0);return'Cette réponse est abîmée. Recommence.'}},
/* sa reponse, ouverte par l'appareil photo, arrive dans un autre onglet : il la passe a celui qui attend */
dxCanal=typeof BroadcastChannel=='function'?new BroadcastChannel('autrait-direct'):null,
dxCol=async()=>{let x;try{x=JSON.parse(localStorage.getItem('autrait-dr')||'null')}catch(e){}if(!x||!DX||!DX.hote||DX.pris)return;const r=dxLis(x.c);if(r&&DX.code&&r.tag==dxLis(DX.code).u){localStorage.removeItem('autrait-dr');await dxPrend(x.c);if(dxCanal)dxCanal.postMessage({ok:x.c});dxAtt()}};
if(dxCanal)dxCanal.onmessage=e=>{const d=e.data||{};if(typeof d.c=='string')dxCol();if(typeof d.ok=='string'&&A.dxc==d.ok&&$('#dxr')){$('#dxr').innerHTML='<h2 class="sec">C\'est connecté.</h2><p>Retourne dans l\'onglet où tu attendais. Tu peux fermer celui-ci.</p>'}};
addEventListener('storage',e=>{if(e.key=='autrait-dr')dxCol()});document.addEventListener('visibilitychange',()=>{if(!document.hidden)dxCol()});addEventListener('pagehide',e=>{if(!e.persisted)dxDit({t:'bye'})});
function dxAtt(){const s=$('#ajs');if(!s||!DX)return;s.textContent='Connexion…';const x=DX;setTimeout(()=>{if(DX==x&&!x.ok&&$('#ajs')){$('#ajs').textContent='';if($('#dxe'))$('#dxe').hidden=false}},15e3)}
/* une partie commence, ou reprend : l'hote decide, l'autre suit */
function dxGo(x={}){const D=P.dir;dxDit({t:'go',i:D.i,m:D.m,c:D.me=='w'?'b':'w',sc:[D.sc[1],D.sc[0],D.sc[2]],p:D.p,pd:D.pd,...x});save();if(location.hash=='#direct')dxVue();else go('direct')}
const dxNeuf=(me,o={})=>{const D=dxVal(P.dir)?P.dir:null;P.dir={i:ajId(),m:[],me,n:D?D.n:'',sc:D?D.sc:[0,0,0],p:D&&D.p||0,f:null,...o};P.dir.pd=dxPd(P.dir.p)},
dxMoi=()=>({w:P.dir.me=='w'?'':P.dir.n,b:P.dir.me=='b'?'':P.dir.n}),
dxFin=f=>{const D=P.dir;if(D.f)return;D.f=f;D.sc[!f.g?2:f.g==D.me?0:1]++;if(DX)DX.rv=DX.nu=0;save();journal('direct_fini',{coups:D.m.length})},
dxMat=g=>{const i=dxIssue(g,()=>'');if(i&&i.g)i.t=i.g==P.dir.me?'Mat ! Tu gagnes.':`Mat ! ${P.dir.n||'Ton pote'} gagne.`;return i},
dxTp=c=>{const D=P.dir,x=dxTemps(dxLit(D)[0],c,()=>'');if(x.g)x.t=`Temps écoulé. ${x.g==D.me?'Tu gagnes.':`${D.n||'Ton pote'} gagne.`}`;return x};
function dxRecu(o){const D=dxVal(P.dir)?P.dir:null,x=DX,san=L=>Array.isArray(L)&&L.length<=600&&L.every(s=>typeof s=='string'&&/^[\w+#=-]{2,9}$/.test(s));
 if(o.t=='bye'){dxFerme();avis('Ton pote a quitté la partie.');return dxVue()}
 if(o.t=='moi'){const n=ajNom(o.n);x.n=n;if(!x.hote){if(D){D.n=n;save()}return}
  if(D&&!D.f&&!x.neuf){/* un coup a pu se perdre a la coupure : on garde la plus longue des deux */if(o.i==D.i&&san(o.m)&&o.m.length>D.m.length&&D.m.every((s,i)=>s==o.m[i]))D.m=o.m;D.n=n;dxLit(D);const i=dxMat(dxLit(D)[0]);dxGo();if(i){dxFin(i);dxVue()}return}
  const sc=D&&D.n==n?D.sc:[0,0,0],me=x.c=='?'||!x.c?(Math.random()<.5?'w':'b'):x.c;dxNeuf(me,{n,sc,p:x.p||0});return dxGo()}
 if(o.t=='go'){if(x.hote||!AJID.test(o.i||'')||!san(o.m)||!/^[wb]$/.test(o.c)||!Array.isArray(o.sc)||o.sc.length!=3||!o.sc.every(v=>ajInt(v,0,9999)))return;const p=[0,5,10,15].includes(o.p)?o.p:0,t=o.pd&&o.pd.t,pd=dxPd(p);if(pd&&t)for(const c of'wb')if(t[c]>=0&&t[c]<=36e5)pd.t[c]=t[c];
  P.dir={i:o.i,m:o.m,me:o.c,n:x.n||'',sc:o.sc,p,pd,f:null};dxLit(P.dir);const i=dxMat(dxLit(P.dir)[0]);if(i)dxFin(i);x.rv=x.nu=x.rvl=0;save();return location.hash=='#direct'?dxVue():go('direct')}
 if(!D)return;
 if(o.t=='c'&&!D.f&&o.k===D.m.length&&typeof o.s=='string'&&o.s.length<10){const[g]=dxLit(D);if(g.turn()==D.me)return;const m=g.move(o.s);if(!m)return;if(D.pd&&o.r>=0&&o.r<=36e5){x.r=[D.me=='w'?'b':'w',+o.r]}D.m.push(m.san);x.nu=0;const i=dxMat(g);if(i)dxFin(i);save();if(x.coup&&location.hash=='#direct')return x.coup(m);if(D.pd&&x.r){D.pd.t[x.r[0]]=x.r[1];x.r=0;save()}return avis(`${D.n||'Ton pote'} a joué ${fr(m.san)}.`,()=>go('direct'),6000,'Voir')}
 if(o.t=='ab'&&!D.f)dxFin({g:D.me,t:`${D.n||'Ton pote'} abandonne. Tu gagnes.`});else if(o.t=='tps'&&!D.f)dxFin(dxTp(D.me=='w'?'b':'w'));else if(o.t=='nu'&&!D.f)x.nu=2;else if(o.t=='nuo'&&!D.f&&x.nu==1)dxFin({g:'',t:'Nulle, d\'un commun accord.'});else if(o.t=='nun'&&x.nu==1){x.nu=0;avis('Nulle refusée.')}
 else if(o.t=='rv'&&D.f){x.rvl=1;if(x.rv)return dxRev()}else return;
 dxVue()}
/* la revanche : quand les deux l'ont demandee. L'hote distribue, couleurs inversees */
function dxRev(){if(!DX.hote)return;const D=P.dir;DX.rv=DX.rvl=0;dxNeuf(D.me=='w'?'b':'w');dxGo()}
function pageDirect(code){if(code!==undefined)return pageDirCode(code);const D=dxVal(P.dir)?P.dir:null;if(D&&(dxOk()||D.f&&A.dxv))return playDir();A.dxv=0;
 if(!dxOui()){list('jouer',top_('Deux téléphones','Ce navigateur ne sait pas le faire.','<button class="back" data-go="jouer">‹ Jouer</button>','aK')+`</div></header><div class="g"><div class="in">${ajMn([['pote','Un coup par lien','Ça marche partout'],['duo','À deux sur ce téléphone','Chacun son tour']])}</div></div>`);return}
 const enc=D&&!D.f;A.dxp=A.dxp||{p:0,c:'?'};
 list('jouer',top_('Deux téléphones','Chacun son écran, en direct. Mettez-vous sur le même Wi-Fi.','<button class="back" data-go="jouer">‹ Jouer</button>','aK')+`</div></header><div class="g"><div class="in" id="dxz">${ajPre('Ton prénom')}${enc?`<p class="trap" style="margin-top:20px">Partie en cours contre ${esc(D.n||'ton pote')}, coup ${(D.m.length>>1)+1}.</p><div class="fd"><button class="act" id="dxg" style="margin:0">Se reconnecter</button></div>${ajMn([['@dxl','Continuer par lien','Un coup à la fois, sans Wi-Fi commun']])}`:''}<h2 class="sec">${enc?'Ou une nouvelle partie':'Tes couleurs'}</h2><div class="chips" id="dxc" role="group" aria-label="Tes couleurs">${[['?','Au hasard'],['w','Blancs'],['b','Noirs']].map(([v,t])=>`<button data-v="${v}" aria-pressed="${v==A.dxp.c}">${t}</button>`).join('')}</div><h2 class="sec">La pendule</h2><div class="chips" id="dxp" role="group" aria-label="Pendule">${PDL.map(([v,t])=>`<button data-v="${v}" aria-pressed="${v==A.dxp.p}">${t}</button>`).join('')}</div><div class="fd"><button class="act${enc?' sec2':''}" id="dxn" style="margin:0">Inviter un pote</button></div><p class="foot">En essai. Certains Wi-Fi, surtout à l'école ou à l'hôtel, empêchent deux téléphones de se parler. Rien ne passe par internet : les coups vont d'un téléphone à l'autre.</p></div></div>`);
 for(const k of'cp')$('#dx'+k).onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;A.dxp[k]=k=='p'?+b.dataset.v:b.dataset.v;$('#dx'+k).querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x==b))};
 const T1=T,inv=async neuf=>{ajPreLit();const z=$('#dxz');z.innerHTML='<p role="status" style="margin-top:20px">Je prépare l\'invitation…</p>';let c='';try{c=await dxOuvre(null,1)}catch(e){}if(T!=T1)return;if(!c){dxFerme();z.innerHTML='<p class="trap" style="margin-top:20px">Ce téléphone ne trouve pas son réseau. Active le Wi-Fi, puis réessaie.</p><div class="fd"><button class="act" id="dxx" style="margin:0">Réessayer</button></div>';$('#dxx').onclick=dxVue;return}
  Object.assign(DX,{neuf,c:A.dxp.c,p:A.dxp.p});journal('direct_invite');z.innerHTML=`<h2 class="sec">1. Ton pote scanne ce code</h2><p>Avec son appareil photo, sur le même Wi-Fi.</p>${qrSvg(dxLien(c),'Code d\'invitation')}<div class="fd"><button class="act sec2" id="dxs" style="margin:0">Ou envoyer le lien</button></div><p class="foot" id="dx1" role="status"></p><div id="ajz"></div><h2 class="sec">2. Toi, tu scannes sa réponse</h2><p>Son téléphone affiche un code à son tour. Scanne-le avec ton appareil photo, puis reviens ici. Ou colle le lien qu'il t'envoie.</p><label for="dxi" class="lb0">Sa réponse</label><input id="dxi" class="dn" autocomplete="off" autocapitalize="off" spellcheck="false"><div class="fd"><button class="act" id="dxk" style="margin:0">Connecter</button></div><p class="foot" id="ajs" role="status">Garde cette page ouverte.</p><div id="dxe" hidden><p class="trap">Vos téléphones ne se trouvent pas. Vérifiez qu'ils sont sur le même Wi-Fi, puis recommencez. Sinon, jouez un coup par lien.</p>${ajMn([['@dxn','Recommencer','Une nouvelle invitation'],['pote','Un coup par lien','Ça marche partout']])}</div>`;
  $('#dxs').onclick=()=>ajEnvoi(dxLien(c),'On joue aux échecs ? Ouvre ce lien sur le même Wi-Fi que moi.',t=>{if($('#dx1'))$('#dx1').textContent=t},$('#ajz'),'direct_lien');
  $('#dxk').onclick=async()=>{const e=await dxPrend($('#dxi').value);if(e)ajDit(e);else dxAtt()};$('#dxi').oninput=()=>{if(dxLis($('#dxi').value))$('#dxk').click()};$('[data-go="@dxn"]').onclick=x=>{x.stopPropagation();dxFerme();T++;pageDirect()};z.scrollIntoView({block:'start'});scrollTo(0,0);dxCol()};
 $('#dxn').onclick=()=>inv(1);if(enc){$('#dxg').onclick=()=>inv(0);$('[data-go="@dxl"]').onclick=x=>{x.stopPropagation();potG(D.i,{m:D.m.join(' '),me:D.me,...(D.n?{n:D.n}:{})});P.dir=null;save();journal('direct_par_lien');go('pote-'+D.i)}}}
/* un lien #direct-… : une invitation a accepter, ou une reponse a passer a l'onglet qui attend */
async function pageDirCode(code){const r=dxLis(code);if(!r)return ajAbime('jouer','Deux téléphones');const T1=T,ba='<button class="back" data-go="direct">‹ Deux téléphones</button>';
 if(r.k=='r'){if(DX&&DX.hote){const e=await dxPrend(code);history.replaceState(null,'','#direct');if(!e){list('jouer',top_('Deux téléphones','Connexion…',ba,'aK')+'</div></header><div class="g"><div class="in"><p class="foot" id="ajs" role="status"></p><div id="dxe" hidden><p class="trap">Vos téléphones ne se trouvent pas. Vérifiez qu\'ils sont sur le même Wi-Fi, puis recommencez.</p></div></div></div>');return dxAtt()}avis(e);return dxVue()}
  A.dxc=code;list('jouer',top_('Deux téléphones',`Réponse de ${esc(r.n||'ton pote')}.`,'','aK')+`</div></header><div class="g"><div class="in" id="dxr"><h2 class="sec">Retourne dans l'onglet où tu attends.</h2><p>La connexion se fait toute seule. Si rien ne bouge, copie la réponse et colle-la là-bas.</p><div class="fd"><button class="act" id="dxq" style="margin:0">Copier la réponse</button></div><p class="foot" id="ajs" role="status"></p><div id="ajz"></div></div></div>`);
  $('#dxq').onclick=()=>navigator.clipboard.writeText(dxLien(code)).then(()=>ajDit('Copiée. Colle-la dans l\'onglet où tu attends.')).catch(()=>{$('#ajz').innerHTML='<label for="ajt" class="vh">Réponse à copier</label><textarea id="ajt" readonly></textarea>';$('#ajt').value=dxLien(code);$('#ajt').select()});
  try{localStorage.setItem('autrait-dr',JSON.stringify({c:code}))}catch(e){}if(dxCanal)dxCanal.postMessage({c:code});return}
 const nom=esc(r.n||'Ton pote');if(!dxOui())return pageDirect();list('jouer',top_('Deux téléphones',`${nom} t'invite à jouer en direct.`,'','aK')+`</div></header><div class="g"><div class="in" id="dxz">${ajPre('Ton prénom, si tu veux')}<div class="fd"><button class="act" id="dxa" style="margin:0">Accepter</button></div><p class="foot">Il faut être sur le même Wi-Fi.</p></div></div>`);
 $('#dxa').onclick=async()=>{ajPreLit();const z=$('#dxz');z.innerHTML='<p role="status" style="margin-top:20px">Je prépare ta réponse…</p>';let c='';try{c=await dxOuvre(r,0)}catch(e){}if(T!=T1)return;if(!c){dxFerme();z.innerHTML='<p class="trap" style="margin-top:20px">Ça n\'a pas marché. Active le Wi-Fi, puis rouvre l\'invitation.</p>';return}journal('direct_accepte');
  z.innerHTML=`<h2 class="sec">Montre ce code à ${esc(r.n||'ton pote')}</h2><p>Il le scanne avec son appareil photo, et la partie commence.</p>${qrSvg(dxLien(c),'Code de réponse')}<div class="fd"><button class="act sec2" id="dxs" style="margin:0">Ou envoyer le lien</button></div><p class="foot" id="ajs" role="status">Garde cette page ouverte.</p><div id="ajz"></div>`;$('#dxs').onclick=()=>ajEnvoi(dxLien(c),'Voici ma réponse. Ouvre-la, puis reviens à ton invitation.',ajDit,$('#ajz'),'direct_lien')}}
function playDir(){const D=P.dir,T1=T,me=D.me,op=me=='w'?'b':'w',nom=D.n||'Ton pote';let[g,l]=dxLit(D),ab=0;const on=()=>dxOk();shell(esc(nom),'En direct, même Wi-Fi','jouer');B.flip=me=='b';B.init();
 /* l'heure tourne aussi quand je vais voir une autre page */
 if(D.q){if(on()&&D.pd&&!D.f&&D.q[1]==g.turn())D.pd.t[D.q[1]]=Math.max(0,D.pd.t[D.q[1]]-(Date.now()-D.q[0]));D.q=null}
 const H=pdPose(D,{me,op,nom:esc(nom),h:'#direct',dur:1,tour:()=>g.turn(),fini:()=>!!D.f||!on(),tombe:c=>{if(c==me){dxDit({t:'tps'});dxFin(dxTp(me));return d()}/* a lui d'annoncer sa chute. S'il se tait, on tranche */const n=D.m.length;setTimeout(()=>{if(P.dir==D&&!D.f&&D.m.length==n){dxFin(dxTp(op));dxVue()}},2500)}});
 const part=()=>{removeEventListener('hashchange',part);if(P.dir==D&&!D.f&&D.pd&&D.m.length){D.q=[Date.now(),g.turn()];rawSave()}if(DX)DX.coup=0};addEventListener('hashchange',part);
 const score=()=>D.sc[0]+D.sc[1]+D.sc[2]?`<p class="say o sco">Toi ${D.sc[0]}, ${esc(nom)} ${D.sc[1]}${D.sc[2]?`, ${D.sc[2]} nulle${ajS(D.sc[2])}`:''}.</p>`:'';
 if(DX)DX.coup=m=>{if(T!=T1)return;l=m;g=dxLit(D)[0];H.va();if(D.pd&&DX&&DX.r){/* son heure fait foi */H.stop();D.pd.t[DX.r[0]]=DX.r[1];DX.r=0;H.va()}d()};
 function d(){const my=on()&&!D.f&&g.turn()==me,x=DX||{};B.show(g,l,my?m=>{l=g.move(m);D.m.push(l.san);H.va();x.nu=0;const i=dxMat(g);if(i)dxFin(i);save();dxDit({t:'c',k:D.m.length-1,s:l.san,...(D.pd?{r:Math.round(D.pd.t[me])}:{})});d()}:null);strip('w',D.m,D.m.length);H.va();const pan=$('#panel');
  if(D.f){A.dxv=1;pan.innerHTML=`<h2 class="${D.f.g==me&&/^Mat/.test(D.f.t)?'good':''}" role="status">${esc(D.f.t)}</h2>${score()}${!on()?'<p>La connexion est fermée.</p>':x.rv?`<p role="status">J'attends la réponse de ${esc(nom)}…</p>`:x.rvl?`<p role="status"><b>${esc(nom)}</b> veut une revanche.</p>`:''}`;
   return ctl([['Terminer',()=>{A.dxv=0;dxDit({t:'bye'});setTimeout(dxFerme,200);go('jouer')}],...(D.m.length>9?[['Bilan',()=>go('relire-kd')]]:[]),...(on()?[['Revanche',()=>{x.rv=1;dxDit({t:'rv'});if(x.rvl&&x.hote)return dxRev();d()},'pri',!!x.rv]]:[['Rejouer',()=>{A.dxv=0;dxVue()},'pri']])])}
  pan.innerHTML=`<p class="s10t" role="status">${my?`${D.m.length?`${esc(nom)} a joué ${fr(D.m[D.m.length-1])}. À toi.`:'À toi de commencer, avec les blancs.'}${g.in_check()?' Tu es en échec.':''}`:`C'est à ${esc(nom)} de jouer.`}</p><p class="trap" id="dxf" ${x.faible?'':'hidden'}>La connexion est faible. J'attends…</p>${x.nu==2?`<p class="say"><b>${esc(nom)}</b> propose la nulle.</p>`:x.nu==1?'<p class="foot">Nulle proposée. J\'attends sa réponse.</p>':''}${ajR50(g.fen())}${D.m.length?'':score()+'<p class="foot">Garde l\'appli ouverte pendant la partie.</p>'}`;
  ctl(x.nu==2?[['Refuser',()=>{x.nu=0;dxDit({t:'nun'});d()}],['Accepter la nulle',()=>{dxDit({t:'nuo'});dxFin({g:'',t:'Nulle, d\'un commun accord.'});d()},'pri']]:[['Abandonner',()=>{if(!ab){ab=1;const b=$('#ctl').firstChild;b.textContent='Sûr ?';wait(()=>{ab=0;if(b.isConnected)b.textContent='Abandonner'},2500);return}dxDit({t:'ab'});dxFin({g:op,t:`Tu abandonnes. ${nom} gagne.`});d()}],['Proposer nulle',()=>{x.nu=1;dxDit({t:'nu'});d()},'',!D.m.length||x.nu==1]])}
 d()}
/* ==== le devoir ==== dix positions""")
r("if(h=='duo'){pageDuo();return 1}","if(h=='duo'){pageDuo();return 1}if(h=='direct'){pageDirect();return 1}if(a[0]=='direct'){pageDirect(s);return 1}")
r("ajMn([['duo','À deux sur ce téléphone','Chacun son tour, sans compte'],","ajMn([['duo','À deux sur ce téléphone',P.duo&&P.duo.m&&P.duo.m.length&&!P.duo.f?'Partie en cours':'Prénoms, pendule et score'],['direct','Deux téléphones, même Wi-Fi',dxOk()||dxVal(P.dir)&&!P.dir.f?'Partie en cours':'En direct, chacun son écran. En essai'],")
r("${li('Les liens qu","${li('Deux téléphones, même Wi-Fi.','Les coups, ton prénom et ta pendule vont d\\'un téléphone à l\\'autre, sans serveur. L\\'invitation contient l\\'adresse de ton téléphone sur ce Wi-Fi : donne-la seulement à ton pote.')}${li('Les liens qu")
# ces parties restent sur l'appareil
r("const{imp,em,cx,dp,ps:_p,...Q}=P;","const{imp,em,cx,dp,duo,dir,ps:_p,...Q}=P;")
r(".pdb{padding-top:10px}",".duq{display:grid;grid-template-columns:1fr 1fr;gap:12px}.duq .lb0{margin-top:10px;min-width:0}.qr{display:block;width:min(300px,100%);margin:14px 0;border-radius:8px}#dxz p{max-width:60ch}\n.pdb{padding-top:10px}")

# ---- une zone qui defile de cote garde le doigt : la page ne change pas (la ligne des bots, par exemple)
r("if(e.touches.length>1||(e.target.closest&&e.target.closest(no)))return;const x=","if(e.touches.length>1||(e.target.closest&&e.target.closest(no))||defX(e.target))return;const x=")
r("let g=null;const no='#board,.sw10,","let g=null;const defX=n=>{for(;n&&n.nodeType==1&&n!=document.body;n=n.parentElement)if(n.scrollWidth>n.clientWidth+4&&/auto|scroll/.test(getComputedStyle(n).overflowX))return true;return false},no='#board,.sw10,")
r(".aje ol{display:flex;",".aje ol{overscroll-behavior-x:contain;display:flex;")

open('studio/app.html','w').write(h)
