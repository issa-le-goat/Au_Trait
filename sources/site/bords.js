/* Appli installee sur Android : si la page fait toute la hauteur de l'ecran, elle passe
   sous la barre de l'heure et celle des boutons. On laisse alors la place de ces barres. */
(() => {
  if (!/Android/.test(navigator.userAgent)) return;
  const r = document.documentElement, app = matchMedia('(display-mode: standalone)');
  const f = () => {
    const sous = app.matches && innerHeight >= screen.height - 12, debout = innerHeight > innerWidth;
    for (const [n, v] of [['--sat', '32px'], ['--sab', debout ? '48px' : '0px']]) sous ? r.style.setProperty(n, v) : r.style.removeProperty(n);
  };
  f(); addEventListener('resize', f);
})();
