/* avant le premier affichage : la bonne couleur de fond, pour ne pas eblouir ni clignoter */
(() => {
  const r = document.documentElement; let c = '#111217';
  try {
    const P = JSON.parse(localStorage.getItem('atelier') || '{}'), f = localStorage.getItem('fond');
    if (P && P.cl) { r.classList.add('cl'); c = '#ffffff' }
    if (/^#[0-9a-f]{6}$/i.test(f || '')) c = f;
  } catch (e) {}
  r.style.setProperty('--fond', c);
  /* l'icone choisie dans Profil, avant que le navigateur lise la fiche d'installation */
  try {
    const n = localStorage.getItem('icone'), m = (s, h) => document.querySelector('link[rel="' + s + '"]').setAttribute('href', h);
    if (/^(pion|fou|cavalier|tour|dame|roi)$/.test(n || '')) { m('manifest', 'manifest-' + n + '.webmanifest'); m('icon', 'logo/icones/' + n + '.svg'); m('apple-touch-icon', 'logo/icones/' + n + '-180.png') }
  } catch (e) {}
  /* l'appli est deja sur le telephone */
  if (navigator.serviceWorker && navigator.serviceWorker.controller) r.classList.add('vif');
})();
function amoRate() {
  const p = document.querySelector('#amorce p'), b = document.createElement('button');
  document.querySelector('#amorce i').remove();
  p.textContent = "Le site ne s'est pas chargé. Vérifie ta connexion.";
  b.textContent = 'Réessayer'; b.onclick = () => location.reload(); p.after(b);
}
