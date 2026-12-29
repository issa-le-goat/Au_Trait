/* Proposer d'installer l'appli sur l'ecran d'accueil. Sert seulement sur le site, pas dans la maquette. */
(() => {
  if ('serviceWorker' in navigator) {
    const sw = navigator.serviceWorker, deja = !!sw.controller;
    /* on garde l'appli pour le hors ligne une fois l'accueil affiche et la page calme */
    const garder = () => sw.register('sw.js').then(r => {
      /* une appli installee reste ouverte des jours : on regarde s'il y a une nouvelle version quand on y revient */
      let vu = Date.now();
      document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - vu > 36e5) { vu = Date.now(); r.update().catch(() => {}) } });
    }).catch(e => console.warn('Mode hors ligne indisponible :', e));
    addEventListener('load', () => setTimeout(() => (window.requestIdleCallback || setTimeout)(garder, { timeout: 4000 }), 1500));
    /* nouvelle version prete : elle se met en place pendant que l'appli est cachee, et seulement depuis un onglet du bas */
    let neuve = false;
    if (deja) sw.addEventListener('controllerchange', () => { neuve = true });
    document.addEventListener('visibilitychange', () => { if (document.hidden && neuve && /^#?(ouvertures|problemes|jouer|mats|profil)?$/.test(location.hash) && !document.querySelector('#ob,#sheet,.unl')) location.reload() });
  }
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

  /* QR code vers https://issa-le-goat.github.io/Au_Trait/, dessine une fois pour toutes */
  const QR = '<svg viewBox="0 0 37 37" role="img" aria-label="QR code vers issa-le-goat.github.io/Au_Trait"><path fill="#fff" d="M0 0h37v37H0z"/><path d="M4 4h7v1h-7zM12 4h1v1h-1zM14 4h1v1h-1zM16 4h1v1h-1zM20 4h5v1h-5zM26 4h7v1h-7zM4 5h1v1h-1zM10 5h1v1h-1zM12 5h2v1h-2zM15 5h1v1h-1zM18 5h1v1h-1zM21 5h1v1h-1zM26 5h1v1h-1zM32 5h1v1h-1zM4 6h1v1h-1zM6 6h3v1h-3zM10 6h1v1h-1zM15 6h6v1h-6zM22 6h1v1h-1zM24 6h1v1h-1zM26 6h1v1h-1zM28 6h3v1h-3zM32 6h1v1h-1zM4 7h1v1h-1zM6 7h3v1h-3zM10 7h1v1h-1zM12 7h1v1h-1zM14 7h1v1h-1zM17 7h5v1h-5zM26 7h1v1h-1zM28 7h3v1h-3zM32 7h1v1h-1zM4 8h1v1h-1zM6 8h3v1h-3zM10 8h1v1h-1zM14 8h1v1h-1zM17 8h7v1h-7zM26 8h1v1h-1zM28 8h3v1h-3zM32 8h1v1h-1zM4 9h1v1h-1zM10 9h1v1h-1zM13 9h1v1h-1zM15 9h1v1h-1zM17 9h1v1h-1zM20 9h1v1h-1zM22 9h2v1h-2zM26 9h1v1h-1zM32 9h1v1h-1zM4 10h7v1h-7zM12 10h1v1h-1zM14 10h1v1h-1zM16 10h1v1h-1zM18 10h1v1h-1zM20 10h1v1h-1zM22 10h1v1h-1zM24 10h1v1h-1zM26 10h7v1h-7zM12 11h3v1h-3zM16 11h1v1h-1zM20 11h2v1h-2zM23 11h1v1h-1zM4 12h1v1h-1zM6 12h2v1h-2zM9 12h3v1h-3zM13 12h1v1h-1zM15 12h1v1h-1zM18 12h1v1h-1zM21 12h2v1h-2zM26 12h1v1h-1zM29 12h1v1h-1zM31 12h2v1h-2zM6 13h4v1h-4zM12 13h1v1h-1zM15 13h2v1h-2zM18 13h6v1h-6zM25 13h2v1h-2zM28 13h1v1h-1zM32 13h1v1h-1zM5 14h1v1h-1zM8 14h3v1h-3zM14 14h1v1h-1zM20 14h2v1h-2zM24 14h3v1h-3zM30 14h2v1h-2zM6 15h3v1h-3zM11 15h1v1h-1zM14 15h4v1h-4zM19 15h1v1h-1zM23 15h4v1h-4zM32 15h1v1h-1zM4 16h4v1h-4zM10 16h2v1h-2zM14 16h1v1h-1zM16 16h2v1h-2zM20 16h2v1h-2zM24 16h1v1h-1zM29 16h2v1h-2zM7 17h1v1h-1zM9 17h1v1h-1zM11 17h2v1h-2zM14 17h5v1h-5zM20 17h4v1h-4zM26 17h1v1h-1zM30 17h3v1h-3zM4 18h2v1h-2zM9 18h2v1h-2zM18 18h1v1h-1zM22 18h4v1h-4zM27 18h2v1h-2zM30 18h3v1h-3zM5 19h1v1h-1zM12 19h1v1h-1zM14 19h1v1h-1zM16 19h1v1h-1zM18 19h3v1h-3zM25 19h1v1h-1zM28 19h1v1h-1zM31 19h1v1h-1zM4 20h1v1h-1zM6 20h6v1h-6zM14 20h3v1h-3zM18 20h1v1h-1zM20 20h1v1h-1zM22 20h1v1h-1zM24 20h2v1h-2zM28 20h2v1h-2zM31 20h1v1h-1zM7 21h1v1h-1zM11 21h2v1h-2zM14 21h2v1h-2zM17 21h1v1h-1zM19 21h1v1h-1zM24 21h1v1h-1zM27 21h1v1h-1zM29 21h3v1h-3zM4 22h1v1h-1zM6 22h2v1h-2zM10 22h4v1h-4zM15 22h1v1h-1zM19 22h4v1h-4zM24 22h1v1h-1zM27 22h1v1h-1zM30 22h1v1h-1zM6 23h4v1h-4zM11 23h1v1h-1zM14 23h1v1h-1zM16 23h1v1h-1zM18 23h1v1h-1zM21 23h1v1h-1zM23 23h1v1h-1zM25 23h1v1h-1zM27 23h1v1h-1zM30 23h1v1h-1zM5 24h1v1h-1zM7 24h1v1h-1zM10 24h1v1h-1zM15 24h1v1h-1zM17 24h1v1h-1zM20 24h2v1h-2zM24 24h7v1h-7zM12 25h2v1h-2zM16 25h2v1h-2zM19 25h4v1h-4zM24 25h1v1h-1zM28 25h5v1h-5zM4 26h7v1h-7zM12 26h1v1h-1zM14 26h1v1h-1zM16 26h2v1h-2zM20 26h1v1h-1zM22 26h3v1h-3zM26 26h1v1h-1zM28 26h2v1h-2zM31 26h1v1h-1zM4 27h1v1h-1zM10 27h1v1h-1zM12 27h5v1h-5zM19 27h1v1h-1zM24 27h1v1h-1zM28 27h2v1h-2zM32 27h1v1h-1zM4 28h1v1h-1zM6 28h3v1h-3zM10 28h1v1h-1zM13 28h1v1h-1zM16 28h1v1h-1zM18 28h1v1h-1zM21 28h1v1h-1zM24 28h5v1h-5zM30 28h3v1h-3zM4 29h1v1h-1zM6 29h3v1h-3zM10 29h1v1h-1zM12 29h2v1h-2zM17 29h3v1h-3zM23 29h1v1h-1zM28 29h2v1h-2zM32 29h1v1h-1zM4 30h1v1h-1zM6 30h3v1h-3zM10 30h1v1h-1zM12 30h2v1h-2zM15 30h1v1h-1zM17 30h2v1h-2zM27 30h1v1h-1zM30 30h1v1h-1zM32 30h1v1h-1zM4 31h1v1h-1zM10 31h1v1h-1zM13 31h3v1h-3zM17 31h1v1h-1zM20 31h1v1h-1zM24 31h1v1h-1zM26 31h4v1h-4zM31 31h1v1h-1zM4 32h7v1h-7zM12 32h1v1h-1zM14 32h6v1h-6zM22 32h4v1h-4zM27 32h2v1h-2zM31 32h1v1h-1z"/></svg>';
  /* rien a installer tant que la premiere lecon n'est pas finie */
  const fini = () => { try { const p = JSON.parse(localStorage.getItem('atelier')) || {}; return Object.keys(p.o || {}).length + Object.keys(p.ls || {}).length + ((p.pp || {}).pion ? 1 : 0) > 0 } catch (e) { return false } };

  /* ---- la fenetre : ouverte depuis le menu, et proposee une seule fois sur l'accueil d'un telephone ---- */
  let vuIci = false;
  const VU = 'installer-vu', deja = () => { try { return localStorage.getItem(VU) } catch (e) { return '1' } };
  const lance = async () => {
    if (!invite) return aide();
    const i = invite; invite = null; i.prompt();
    const r = await i.userChoice; if (r.outcome === 'accepted') { const d = document.querySelector('#pose'); if (d) d.remove() }
  };
  const fenetre = () => {
    if (document.querySelector('#ins')) return;
    const pc = !ios && !android && !invite, d = document.createElement('dialog'), avant = document.activeElement;
    d.id = 'ins'; d.setAttribute('aria-labelledby', 'insh');
    d.innerHTML = pc
      ? '<h2 id="insh">Au trait sur ton téléphone</h2>' + QR + '<p>Scanne ce code avec l\'appareil photo de ton téléphone. L\'appli s\'installe depuis là-bas.</p><button class="nn">Fermer</button>'
      : '<img src="logo/icone-180.png" alt="" width="76" height="76"><h2 id="insh">Installer Au trait ?</h2><p>Une vraie icône sur ton écran d\'accueil, en plein écran, même sans internet. C\'est gratuit, et ça se retire quand tu veux.</p><button class="go">Installer</button><button class="nn">Plus tard</button>';
    document.body.append(d);
    const fin = () => { if (d.open && d.close) d.close(); d.remove(); if (avant && avant.isConnected && avant.focus) avant.focus({ preventScroll: true }) };
    d.oncancel = e => { e.preventDefault(); fin() };
    d.onclick = e => { if (e.target === d || e.target.closest('.nn')) return fin(); if (e.target.closest('.go')) { fin(); lance() } };
    if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  };
  /* une seule fois, quand l'accueil est la et que rien d'autre ne demande l'attention */
  const proposer = () => {
    if (!(ios || android) || deja() || lu()) return;
    let calme = 0;
    const t = setInterval(() => {
      const h = location.hash, libre = /^#?(ouvertures)?$/.test(h) && !document.hidden && document.querySelector('.home') && !document.querySelector('#intro,#ob,.unl,#cqs,#sheet,#sua,#aide,#ins,dialog[open]') && !document.body.classList.contains('dw');
      calme = libre ? calme + 1 : 0;
      if (calme < 4) return;
      clearInterval(t); try { localStorage.setItem(VU, '1') } catch (e) {}
      vuIci = true; const c = document.querySelector('#pose'); if (c) c.remove(); fenetre();
    }, 500);
  };
  window.auInstaller = { dispo: () => lu() !== 'oui' || !!invite, ouvre: fenetre };

  const poser = () => {
    const c = document.querySelector('#list .hq .hl');
    if (!c || !document.querySelector('.home') || document.querySelector('#pose') || lu() === 'non' || vuIci) return;
    if (!fini()) return;
    const d = document.createElement('div');
    d.id = 'pose';
    if (!ios && !android) {
      d.className = 'qr';
      d.innerHTML = QR + '<span><b>Emmène Au trait sur ton téléphone</b><small>Scanne le code avec l\'appareil photo. Pour garder ta progression, copie ton lien dans Profil.</small></span><button class="nn">Non merci</button>';
      c.append(d);
      d.querySelector('.nn').onclick = () => { note('non'); d.remove() };
      return;
    }
    d.innerHTML = '<img src="logo/icone-180.png" alt="" width="52" height="52"><span><b>Mets Au trait sur ton téléphone</b><small>Une vraie icône, en plein écran, même sans internet.</small></span><button class="go">Installer</button><button class="nn">Non merci</button>';
    c.append(d);
    d.querySelector('.nn').onclick = () => { note('non'); d.remove() };
    d.querySelector('.go').onclick = lance;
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
    m.innerHTML = '<div><h2 id="aideh">Installer Au trait</h2><ol>' + etapes.map(e => '<li>' + e + '</li>').join('') + '</ol>' + (ios && !dansAppli ? '<p id="aidep" role="status">Sur iPhone, l\'appli installée ne reprend pas la progression de Safari. Copie ton lien, puis colle-le dedans : Profil, Paramètres, « J\'ai un code ou un lien ».</p>' + (window.auTrait ? '<button id="aidel" type="button">Copier mon lien</button>' : '') : '') + '<button>J\'ai compris</button></div>';
    const fin = () => { m.remove(); removeEventListener('keydown', k) }, k = e => { if (e.key === 'Escape') fin() };
    m.onclick = e => {
      if (e.target.id === 'aidel') {
        const p = m.querySelector('#aidep');
        window.auTrait.lien().then(() => { p.textContent = 'Lien copié. Installe l\'appli, puis colle-le dans Profil, Paramètres, « J\'ai un code ou un lien ».' }, () => { p.textContent = 'Impossible de le copier ici. Enregistre plutôt un fichier dans Profil.' });
        return;
      }
      if (e.target === m || e.target.tagName === 'BUTTON') fin();
    };
    addEventListener('keydown', k); document.body.append(m); m.querySelector('button:last-child').focus();
  };

  addEventListener('beforeinstallprompt', e => { e.preventDefault(); invite = e; poser() });
  addEventListener('appinstalled', () => { note('oui'); invite = null; const d = document.querySelector('#pose'); if (d) d.remove() });
  new MutationObserver(poser).observe(document.querySelector('#list'), { childList: true });
  poser();
  proposer();
})();
