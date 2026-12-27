/* ==== parametres ==== tout ce qui se regle, au meme endroit. La personnalisation est une page dedans */
const paL=L=>`<div class="mn">${L.map(([h,t,p])=>`<button data-go="${h}"><span><b>${t}</b><small>${p}</small></span><i aria-hidden="true">›</i></button>`).join('')}</div>`,
 paTh=()=>okT(P.th)?'Sur mesure':(THS.find(x=>x[0]==P.th)||THS[0])[1];
function pagePerso(){list('profil',top_('Personnalisation','Les couleurs, les pièces et l\'icône.','<button class="back" data-go="parametres">‹ Paramètres</button>','aP')+`</div></header><div class="g"><div class="in"><div class="tml"><span><b class="tmx">${P.cl?'Mode clair':'Mode sombre'}</b><small>Touche la tour pour changer.</small></span>${tour()}</div>${rcT(['couleurs','icone','sets','raccourcis'])}</div></div>`)}
