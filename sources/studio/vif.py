"""Fluidite : le travail lourd se fait quand la page est au repos, plus au moment d'un geste."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:110],h.count(a));h=h.replace(a,b)
# les sons sont decodes a l'avance, sans attendre le premier appui
r("setTimeout(()=>{if(VOL)sLoad()},2500);","""let sPre=null;
/* une seule file, une petite tache par repos. Un geste ou un changement de page la met en pause */
let gesT=0,rpO=0;const rpF=[],rpRun=()=>{rpO=0;if(!rpF.length)return;const d=performance.now()-gesT;if(d<900&&!sVite){rpO=setTimeout(rpRun,950-d);return}const f=rpF.shift();try{f()}catch(e){}rpVa()},rpVa=()=>{if(rpO||!rpF.length)return;rpO=1;window.requestIdleCallback&&!sVite?requestIdleCallback(rpRun):setTimeout(rpRun,sVite?0:50)},repos=f=>{rpF.push(f);rpVa()},gesV=()=>{gesT=performance.now()};
for(const k of['pointerdown','hashchange','scroll'])addEventListener(k,gesV,{capture:true,passive:true});const sTot=()=>{if(sPre||SE)return;const C=window.OfflineAudioContext||window.webkitOfflineAudioContext;if(C)try{sPre=sBank(new C(1,1,48e3),1).then(b=>b&&Object.values(b).some(L=>L.length)?b:null).catch(()=>null)}catch(e){}};
setTimeout(()=>{if(VOL)sLoad().then(J=>J&&repos(sTot,4000))},2500);""")
r("sBank(X).then(b=>{if(b)SE=","(sPre||Promise.resolve(null)).then(b=>b||sBank(X)).then(b=>{if(b)SE=")
r("for(const v of d)m=Math.max(m,Math.abs(v))","for(let i=0,n=d.length;i<n;i+=2){const v=d[i];if(v>m)m=v;else if(-v>m)m=-v}")
# decodes un par un quand la page se repose. Si un son est demande avant la fin, on n'attend plus
r("async function sBank(x){","let sVite=0;async function sBank(x,doux){let Q=Promise.resolve();const pas=()=>doux?Q=Q.then(()=>sVite?0:new Promise(y=>repos(y,3000))):0;")
r("J[k].map(async t=>{try{const s=atob(t)","J[k].map(async t=>{try{await pas();const s=atob(t)")
r("(sPre||Promise.resolve(null)).then(b=>b||sBank(X))","(sPre?(sVite=1,rpRun(),sPre):Promise.resolve(null)).then(b=>{sVite=0;return b||sBank(X)})")
# l'echo du son : calcule au repos, par petits morceaux, puis simplement copie
r("function Son(x,vol,BK){","const ECH=[new Float32Array(24e3),new Float32Array(24e3)];let echK=0,echI=0,echY=0;const echPas=()=>{const d=ECH[echK],z=Math.min(24e3,echI+1500);for(;echI<z;echI++){const w=1-echI/24e3;echY+=(Math.random()*2-1-echY)*(.1+.3*w);d[echI]=echY*w*w*w*w*w}if(echI>=24e3){echK++;echI=echY=0}return echK<2},echTot=()=>repos(()=>{if(echK<2&&echPas())echTot()},4000);\nfunction Son(x,vol,BK){")
r("const N=x.sampleRate*.5|0,ir=x.createBuffer(2,N,x.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let y=0;for(let i=0;i<N;i++){const u=i/N;y+=(Math.random()*2-1-y)*(.4-.3*u);d[i]=y*(1-u)**5}}\n cv.buffer=ir;","const ir=x.createBuffer(2,24e3,x.sampleRate),echo=()=>{if(echK<2&&echPas())return setTimeout(echo,16);for(const c of[0,1])ir.getChannelData(c).set(ECH[c]);cv.buffer=ir};setTimeout(echo,60);")
r("repos(sTot,4000))},2500);","repos(()=>{sTot();echTot()},4000))},2500);")
# le lexique : les mots a chercher sont prepares au repos, quelques-uns a la fois
r("lxOn=()=>P.mo!==0,","lxOn=()=>P.mo!==0,lxPret=(i=0)=>repos(()=>{const t='Le roi blanc peut roquer, puis la dame prend en e5 avec échec : une fourchette.';for(let k=0;k<3&&i<LXR.length;k++,i++)for(const x of[t,t,t+'…',t+'…'])LXR[i].test(x);if(i<LXR.length)lxPret(i);else for(const x of[t,t+'…'])LXC.test(x)},5000),")
r("const lxPasse=" if "const lxPasse=" in h else "{let r=0;new MutationObserver(()=>{if(!r)r=requestAnimationFrame(()=>{r=0;try{lxPasse()}catch(e){}})})","setTimeout(()=>lxOn()&&lxPret(),1500);\n{let r=0;new MutationObserver(()=>{if(!r)r=requestAnimationFrame(()=>{r=0;try{lxPasse()}catch(e){}})})")
open('studio/app.html','w').write(h)
# les pieces glissent par la carte graphique (translate), plus par la mise en page : elles restent fluides meme si l'appli calcule
h=open('studio/app.html').read()
r("e.style.left=x*12.5+'%';e.style.top=y*12.5+'%';","pcPose(e,x,y);")
r("d.p.e.style.left=(e.clientX-r.left)/r.width*100-6.25+'%';d.p.e.style.top=(e.clientY-r.top)/r.height*100-6.25+'%'","pcPose(d.p.e,(e.clientX-r.left)/r.width*8-.5,(e.clientY-r.top)/r.height*8-.5)")
r("transition:left .26s cubic-bezier(.3,.1,.2,1),top .26s cubic-bezier(.3,.1,.2,1);","transition:left .26s cubic-bezier(.3,.1,.2,1),top .26s cubic-bezier(.3,.1,.2,1),translate .26s cubic-bezier(.3,.1,.2,1);")
r("const an=(e,k,o)=>","/* place une piece, en cases depuis le coin. Un vieux navigateur sans « translate » garde left et top */\nconst PCT=!!(window.CSS&&CSS.supports&&CSS.supports('translate','1% 1%')),pcPose=(e,x,y)=>{if(PCT){if(!e.style.left)e.style.left=e.style.top='0';e.style.translate=x*100+'% '+y*100+'%'}else{e.style.left=x*12.5+'%';e.style.top=y*12.5+'%'}};\nconst an=(e,k,o)=>")
open('studio/app.html','w').write(h)
