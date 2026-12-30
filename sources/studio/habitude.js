/* ==== l'habitude a garder ==== regles pures, testees par outils/habitude.js
   z : ce que cause() a trouve, f : la position avant, san : mon coup, rep : la reponse. Une phrase a l'infinitif du joueur : quoi verifier, et quand */
const HABD={n:'ton cavalier',b:'ton fou',r:'ta tour',q:'ta dame'},
habTxt=(z,f,san,rep)=>{const g=new Chess(f),m=g.move(san);if(!m||!z||!z.k)return'Avant chaque coup, regarde ses échecs, ses prises, puis ses menaces.';const r=rep?new Chess(g.fen()).move(rep.san||{from:rep.from,to:rep.to,promotion:rep.promotion||'q'}):null,N=HABD[m.piece],bouge=z.s&&z.s==m.to;
 if(z.k=='mat')return r&&r.piece=='q'?'Avant chaque coup, regarde où sa dame peut donner échec près de ton roi.':'Avant chaque coup, cherche tous les échecs qu\'il peut te donner.';
 if(z.k=='fourchette')return`Avant de jouer, regarde les cases où ${r?PN[r.piece].replace(/^le /,'son ').replace(/^la /,'sa '):'une de ses pièces'} attaquerait deux de tes pièces.`;
 if(z.k=='piege'&&z.s){const p=g.get(z.s),q=p&&HABD[p.type]||'ta pièce';return bouge?`Avant de bouger ${q}, vérifie quelles pièces peuvent l'attaquer.`:`Avant chaque coup, vérifie que ${q} garde une case pour partir.`}
 if(z.k=='double')return'Après son coup, compte tes pièces attaquées. Ne laisse jamais deux pièces en danger à la fois.';
 if(z.k=='prise'){if(bouge&&N)return m.captured?`Avant de prendre avec ${N}, regarde qui peut reprendre.`:`Avant de poser ${N}, vérifie qui peut la prendre sur sa nouvelle case.`.replace('la prendre',/[rq]/.test(m.piece)?'la prendre':'le prendre');if(m.piece=='p'&&bouge)return'Avant de pousser un pion, compte qui l\'attaque et qui le défend.';
  /* la piece perdue etait-elle gardee par celle qui est partie ? */
  if(z.s&&m.from&&hits(new Chess(f),m.from).includes(z.s))return'Avant de bouger une pièce, regarde ce qu\'elle défendait.';return'Avant chaque coup, vérifie que toutes tes pièces sont défendues.'}
 if(z.k=='perte')return m.captured||r&&r.captured?'Avant un échange, compte les prises jusqu\'à la dernière.':'Avant de jouer, cherche sa réponse la plus gênante, puis encore la suivante.';
 if(z.k=='menace')return N&&bouge?`Avant de bouger ${N}, vérifie quelles pièces peuvent l'attaquer.`:'Avant de jouer, demande-toi quelle pièce il pourra attaquer au coup suivant.';
 if(z.k=='roque')return'Garde ton roi et tes tours sur place jusqu\'au roque.';if(z.k=='roi')return'Garde les pions devant ton roi, sauf si tu as compté sa réponse.';if(z.k=='enferme')return'Avant de poser une pièce, regarde si elle bloque les autres.';if(z.k=='dev')return'Au début, sors une pièce nouvelle à chaque coup.';
 if(z.k=='carre')return'En finale, vérifie que ton roi peut encore rattraper son pion avant de t\'éloigner.';if(z.k=='echec')return'Avant chaque coup, cherche les échecs qu\'il peut donner à ton roi.';
 if(z.k=='rate')return'Avant chaque coup, regarde les échecs, puis les prises, puis les menaces.';
 return'Avant chaque coup, demande-toi quelle réponse te gênerait le plus.'};
/*FINH*/
/* ==== « Pourquoi ? » contre un bot : ma suite et la sienne sur l'echiquier, puis la regle ==== C : {f, san, pv, z, dit} */
const pqBot=C=>{/* une occasion manquee : c'est elle qu'on montre, coup par coup */if(C.z&&C.z.k=='rate'&&(C.pv0||[]).length>2){const g=new Chess(C.f),me=g.turn(),d0=pqMat(g,me),mv=[],sc=[];C.pv0.slice(0,5).forEach((s,i)=>{const f=g.fen(),m=g.move(s);if(!m)return;mv.push([m.san,'']);const e=expl(f,m,i%2==0,'sac'),d=pqMat(g,me)-d0;sc.push({n:i+1,t:i%2?'S':'D',s:m.san,x:i?/attaque|fourchette|échec|prend|transforme|protège /.test(e)&&!/valeur égale|sacrifice/.test(e)?e:d>0?`Tu as ${d} point${d>1?'s':''} de plus qu'avant.`:i%2?'Quoi qu\'il réponde, l\'idée reste.':'La suite de l\'idée.':`Voici l'occasion que tu avais : <b>${fr(m.san)}</b>. Regarde la suite.`})});sc.push({n:mv.length,t:'R',x:habTxt(C.z,C.f,C.san,null)});return{start:C.f,side:me,mv,sc}}
 const g=new Chess(C.f),me=g.turn(),d0=pqMat(g,me),v=g.move(C.san),mv=[[v.san,'']],sc=[],V=n=>`${n} point${n>1?'s':''}`;let pr=null;
 (C.pv||[]).slice(0,3).forEach((s,i)=>{const f=g.fen(),m=g.move(s);if(!m)return;mv.push([m.san,'']);const moi=i%2==1,d=pqMat(g,me)-d0;let x=g.in_checkmate()?'Échec et mat.':'';
  if(!x){const e=expl(f,m,moi,'sac');x=e&&!pqPareil(e,C.dit)&&/attaque|fourchette|échec|prend|transforme|protège /.test(e)&&!/valeur égale|sacrifice/.test(e)?e:d<0?`Tu as ${V(-d)} de moins qu'avant ton coup.`:moi?m.captured?`Tu reprends ${PN[m.captured]}.`:'C\'est ce que jouerait le moteur à ta place.':d>0?'Il attend son heure : rien n\'est encore pris.':/^(rate|calme)$/.test((C.z||{}).k)&&!i?'Il ne te prend rien ici. Mais ton coup a laissé passer une occasion.':'Il ne te prend rien ici.'}
  if(x==pr)x=moi?'C\'est ce que jouerait le moteur à ta place.':'Et la pression continue.';pr=x;sc.push({n:i+2,t:moi?'D':'S',x,s:m.san})});
 sc.push({n:mv.length,t:'R',x:habTxt(C.z,C.f,C.san,C.pv&&C.pv[0]?{san:C.pv[0]}:null)});return{start:C.f,side:me,mv,sc}};
