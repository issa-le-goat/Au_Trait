/* ==== petit moteur commun : un probleme a jouer sur l'echiquier de la page (accueil, serie de 10, positions gardees, defis, vendredi) ====
   p {start, side, mv: [[coup, texte]], l, alt}. o {dit(texte, genre), fin({ok, miss, ind, last}), essai(ok)} */
function pbJeu(p,o){const L=p.mv,g=new Chess(p.start),t0=T;let k=0,ind=0,miss=0,fini=false,last=p.l?{from:p.l.slice(0,2),to:p.l.slice(2)}:null;B.cr=false;B.flip=p.side=='b';B.init();
 const sol=()=>mk(new Chess(g.fen()),L[k][0]),pose=()=>B.show(g,last,fini?null:joue),bravo=()=>{fini=true;B.show(g,last,null);if(last){if(!g.in_checkmate())B.arrow([last.from,last.to,'var(--zw)']);B.bits(last.to,14)}snd('ouv',.05,1);buzz(20);o.fin({ok:!miss&&!ind,miss,ind,last})};
 const joue=m=>{const s=sol(),t=new Chess(g.fen()),w=t.move(m),juste=w.from==s.from&&w.to==s.to&&w.promotion==s.promotion;if(!k&&!miss)o.essai&&o.essai(juste||t.in_checkmate());
  if(juste||t.in_checkmate()){last=g.move(m);k++;if(k>=L.length||g.in_checkmate())return bravo();B.show(g,last,null);snd('pas',.05,k);o.dit('','attente');return wait(()=>{last=mk(g,L[k][0]);k++;if(k>=L.length)return bravo();pose();o.dit('Et ensuite ?')},calm()?200:600)}
  if(p.alt&&p.alt[k]&&p.alt[k]==w.san.replace(/[+#]/,'')){pose();return o.dit('Ce coup gagne aussi. Il y a encore mieux.')}
  miss++;pose();B.shake();o.dit('Pas celui-là.','oups')};
 pose();return{indice(){if(fini)return;ind++;const s=sol();ind>1?B.arrow([s.from,s.to]):B.arrow([s.from]);o.dit(ind>1?`Joue ${fr(s.san)}.`:'Regarde la pièce entourée.')},finie:()=>fini,mieux:()=>t0==T,etat:()=>({k,miss,ind})}}
/* un resultat compte partout pareil : niveau, revisions, XP, journal */
function pbCompte(p,r,mode){const ok=r.ok;journal('probleme_fini',{reussi:true,ecart:p.r?p.r-EL():null,premier_coup:ok,indice:r.ind>0,theme:p.c,mode});rate(p,ok);const sk='p:'+p.k;if(ok){if(SR()[sk])srOk(sk)}else srKo(sk);const n=P.p[p.k]?2:Math.round((10+10*LV(p))*(r.ind?.5:1));P.p[p.k]=1;gain(n,'p');save()}
const pbCourt=p=>p.court||TXK[p.k]||(p.why?txS(p.why,16):''),pbCons=p=>`Les ${p.side=='w'?'blancs':'noirs'} jouent. Trouve le coup.`,pbDe=k=>PUZZLES.find(p=>p.k==k);
/* un message en bas, avec un retour possible */
let avT;function avis(t,f,ms=4000,lib='Annuler'){clearTimeout(avT);document.querySelector('#avis')?.remove();const e=document.createElement('div');e.id='avis';e.innerHTML=`<span role="status"></span>${f?`<button>${lib}</button>`:''}`;document.body.append(e);setTimeout(()=>e.firstChild.textContent=t,30);an(e,[{transform:'translate(-50%,12px)',opacity:0},{transform:'translate(-50%,0)',opacity:1}],{duration:180});if(f)e.lastChild.onclick=()=>{e.remove();f()};const fin=()=>{avT=setTimeout(()=>e.contains(document.activeElement)&&document.activeElement.matches(':focus-visible')?fin():e.remove(),ms)};fin()}
