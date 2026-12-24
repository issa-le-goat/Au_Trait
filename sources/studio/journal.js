/* ==== journal : quelques lignes gardees sur l'appareil, jamais envoyees sans accord ====
   Une entree : {n: nom, j: jour local, h: heure locale, d: donnees}. Jamais de pseudo ni de texte saisi.
   Le journal vit a part : ni dans P, ni dans la sauvegarde, ni dans le code de transfert. */
const MESURE_URL='',J_CLE='journal',J_MAX=500,J_JOURS=90;
const jJour=(t=new Date())=>t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0');
const jLire=()=>{try{const L=JSON.parse(localStorage.getItem(J_CLE)||'[]');return Array.isArray(L)?L.filter(e=>e&&typeof e.n=='string'&&typeof e.j=='string'):[]}catch(e){return[]}};
const jAccord=()=>{try{return localStorage.getItem('mesure')}catch(e){return null}};
function journal(nom,donnees={}){try{const t=new Date(),lim=jJour(new Date(t.getFullYear(),t.getMonth(),t.getDate()-J_JOURS)),e={n:nom,j:jJour(t),h:String(t.getHours()).padStart(2,'0')+':'+String(t.getMinutes()).padStart(2,'0'),d:donnees};localStorage.setItem(J_CLE,JSON.stringify([...jLire().filter(x=>x.j>lim),e].slice(-J_MAX)));
 if(MESURE_URL&&jAccord()=='oui')fetch(MESURE_URL,{method:'POST',keepalive:true,credentials:'omit',referrerPolicy:'no-referrer',body:JSON.stringify({n:e.n,j:e.j,d:e.d})}).catch(()=>{})}catch(x){}}

/* ==== page Confidentialite ==== */
function pageV(){const li=(t,p)=>`<li><b>${t}</b> ${p}</li>`,nb=()=>{const L=jLire();return L.length?`${L.length} ligne${L.length>1?'s':''}, depuis le ${new Date(L[0].j+'T12:00').toLocaleDateString('fr-FR',{day:'numeric',month:'long'})}.`:"Rien d'enregistré pour l'instant."},on=CL.db;
 list('profil',top_('Confidentialité',on?"Ici, ta progression est aussi enregistrée en ligne, dans ton espace privé.":'Ta progression reste sur ton téléphone.','<button class="back" data-go="profil">‹ Profil</button>','aK','cft0')+`</div></header><div class="g"><div class="in cfd">
<h2 class="sec">Ce qui est gardé</h2><ul>${li('Ta progression.','Ton niveau, tes variantes, tes problèmes, tes parties, tes gaffes, et ton pseudo si tu en as mis un.')}${li('Tes réglages.','Les couleurs, le volume et les animations.')}${li('Ton journal.',`Une ligne quand tu ouvres l'appli ou que tu finis une leçon, un problème, une partie ou une révision. Jamais ton pseudo, jamais ce que tu écris. ${J_MAX} lignes et ${J_JOURS} jours au maximum.`)}</ul>
<h2 class="sec">Où ça se trouve</h2><p>Dans ce navigateur, sur cet appareil. Si tu effaces les données du site, tout s'en va : copie ton code dans Profil avant.</p>
<h2 class="sec">Ce qui sort de l'appareil</h2><p>Rien n'est envoyé sans ton accord.</p><ul>${li('Import de parties.','Quand tu le demandes, l\'appli contacte Chess.com ou Lichess avec le pseudo que tu tapes.')}${li('Vidéos et liens.','Ils ouvrent YouTube ou un autre site, avec ses propres règles.')}${li('Le site lui-même.','Il est hébergé par GitHub, qui voit passer les visites comme tout hébergeur.')}</ul>
${MESURE_URL?`<h2 class="sec">Aider à améliorer l'appli</h2><p>Tu peux envoyer ton journal, sans ton pseudo. Rien ne change si tu refuses.</p><div class="chips" id="jok">${[['oui','Oui, j\'accepte'],['non','Non merci']].map(([v,t])=>`<button data-v="${v}" aria-pressed="${jAccord()==v}">${t}</button>`).join('')}</div>`:''}
<h2 class="sec">Mon journal</h2><p id="jnb">${nb()}</p><div class="fd"><button class="act sec2" id="jcp">Copier mon journal</button><button class="act sec2" id="jef">Effacer mon journal</button></div><p class="foot" id="jst" role="status"></p><div id="jz"></div></div></div>`);
 const vide=()=>{const v=!jLire().length;$('#jcp').disabled=$('#jef').disabled=v;$('#jnb').textContent=nb()};vide();
 $('#jcp').onclick=async()=>{const t=JSON.stringify(jLire(),null,1);let ok=1;try{await navigator.clipboard.writeText(t)}catch(e){ok=0}$('#jst').textContent=ok?'Journal copié.':'Copie le texte ci-dessous.';$('#jz').innerHTML=ok?'':'<label for="jtx" class="vh">Mon journal</label><textarea id="jtx" readonly></textarea>';if(!ok){$('#jtx').value=t;$('#jtx').select()}};
 $('#jef').onclick=()=>{try{localStorage.removeItem(J_CLE)}catch(e){}$('#jz').innerHTML='';vide();$('#jst').textContent=jLire().length?'Impossible d\'effacer. Réessaie.':'Journal effacé.';$('#jst').tabIndex=-1;$('#jst').focus({preventScroll:true})};
 if($('#jok'))$('#jok').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;try{localStorage.setItem('mesure',b.dataset.v)}catch(x){}document.querySelectorAll('#jok button').forEach(x=>x.setAttribute('aria-pressed',x==b))}}

