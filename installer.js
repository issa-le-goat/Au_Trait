/* Proposer d'installer l'appli sur l'ecran d'accueil. Sert seulement sur le site, pas dans la maquette. */
(() => {
  if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
  const posee = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
  if (posee) return;
  let invite = null;
  const lu = () => { try { return localStorage.getItem('installer') } catch (e) { return null } };
  const note = v => { try { localStorage.setItem('installer', v) } catch (e) {} };
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const android = /Android/.test(navigator.userAgent);
  const safari = ios && !/CriOS|FxiOS|EdgiOS|Instagram|FBAN|FBAV|TikTok|musical_ly|Snapchat/.test(navigator.userAgent);
  const dansAppli = /Instagram|FBAN|FBAV|TikTok|musical_ly|Snapchat/.test(navigator.userAgent);

  /* rien a installer tant que la premiere lecon n'est pas finie */
  const fini = () => { try { const p = JSON.parse(localStorage.getItem('atelier')) || {}; return Object.keys(p.o || {}).length + Object.keys(p.ls || {}).length > 0 } catch (e) { return false } };

  const poser = () => {
    const c = document.querySelector('#list .home ~ .g .cont') || document.querySelector('#list .cont');
    if (!c || !document.querySelector('.home') || document.querySelector('#pose') || lu() === 'non') return;
    if (!(invite || ios || android) || !fini()) return;
    const d = document.createElement('div');
    d.id = 'pose';
    d.innerHTML = '<img src="logo/icone-180.png" alt="" width="52" height="52"><span><b>Mets Au trait sur ton téléphone</b><small>Une vraie icône, en plein écran, même sans internet.</small></span><button class="go">Installer</button><button class="nn">Non merci</button>';
    c.after(d);
    d.querySelector('.nn').onclick = () => { note('non'); d.remove() };
    d.querySelector('.go').onclick = async () => {
      if (invite) { const i = invite; invite = null; i.prompt(); const r = await i.userChoice; if (r.outcome === 'accepted') d.remove(); return }
      aide();
    };
  };

  const aide = () => {
    if (document.querySelector('#aide')) return;
    const etapes = dansAppli
      ? ['Touche les trois points en haut de l\'écran.', 'Choisis « Ouvrir dans le navigateur ».', 'Reviens ici et touche « Installer ».']
      : ios
        ? [safari ? 'Touche le bouton Partager de Safari : un carré avec une flèche vers le haut.' : 'Touche le bouton Partager du navigateur.', 'Descends, puis choisis « Sur l\'écran d\'accueil ».', 'Touche « Ajouter ». C\'est tout.']
        : ['Ouvre le menu du navigateur, les trois points en haut.', 'Choisis « Installer l\'application » ou « Ajouter à l\'écran d\'accueil ».', 'Confirme. L\'icône apparaît avec tes autres applis.'];
    const m = document.createElement('div');
    m.id = 'aide'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('aria-labelledby', 'aideh');
    m.innerHTML = '<div><h2 id="aideh">Installer Au trait</h2><ol>' + etapes.map(e => '<li>' + e + '</li>').join('') + '</ol>' + (ios && !dansAppli ? '<p>Installe-la avant de trop avancer : sur iPhone, l\'appli installée repart de zéro. Si tu as déjà joué, copie ton code dans Profil et colle-le dans l\'appli.</p>' : '') + '<button>J\'ai compris</button></div>';
    const fin = () => { m.remove(); removeEventListener('keydown', k) }, k = e => { if (e.key === 'Escape') fin() };
    m.onclick = e => { if (e.target === m || e.target.tagName === 'BUTTON') fin() };
    addEventListener('keydown', k); document.body.append(m); m.querySelector('button').focus();
  };

  addEventListener('beforeinstallprompt', e => { e.preventDefault(); invite = e; poser() });
  addEventListener('appinstalled', () => { note('oui'); const d = document.querySelector('#pose'); if (d) d.remove() });
  new MutationObserver(poser).observe(document.querySelector('#list'), { childList: true });
  poser();
})();
