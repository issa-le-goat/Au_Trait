/* Garde l'appli sur le telephone pour qu'elle s'ouvre sans internet. Fichier fabrique par sources/publier.py. */
const V = 'au-trait-856db3c53a', BASE = ["./", "installer.js", "manifest.webmanifest", "problemes.json", "problemes-2.json", "sons.json", "logo/icone.svg", "logo/icone-180.png", "logo/icone-192.png", "logo/icone-512.png", "polices/figtree-400.woff2", "polices/figtree-600.woff2", "polices/figtree-700.woff2", "polices/gabarito-700.woff2", "polices/gabarito-800.woff2"], LOURD = ["tb-BB.txt", "tb-BN.txt", "tb-P.txt", "tb-Q.txt", "tb-R.txt", "tb-RR.txt", "stockfish.asm.js", "stockfish-licence.txt", "soleil/ardoise-v.webp", "soleil/ardoise.webp", "soleil/argile-v.webp", "soleil/argile.webp", "soleil/ciel-v.webp", "soleil/ciel.webp", "soleil/lilas-v.webp", "soleil/lilas.webp", "soleil/olivier-v.webp", "soleil/olivier.webp", "soleil/ombres.webp", "soleil/sable-v.webp", "soleil/sable.webp"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(BASE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('au-trait-') && n !== V).map(n => caches.delete(n)))).then(() => self.clients.claim()));
  /* le moteur et les finales, plus lourds, arrivent ensuite sans rien bloquer */
  caches.open(V).then(async c => { for (const u of LOURD) try { if (!await c.match(u)) await c.add(u) } catch (x) {} });
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (e.request.mode === 'navigate') {
    /* la derniere version si le reseau repond vite, sinon celle du telephone */
    e.respondWith((async () => {
      const c = await caches.open(V), garde = await c.match('./');
      const net = fetch(e.request).then(r => { if (r.ok) c.put('./', r.clone()); return r });
      if (!garde) return net;
      net.catch(() => {});
      return Promise.race([net.catch(() => garde), new Promise(r => setTimeout(() => r(garde), 2500))]);
    })());
    return;
  }
  e.respondWith(caches.open(V).then(async c => {
    const g = await c.match(e.request, { ignoreSearch: true });
    if (g) return g;
    const r = await fetch(e.request);
    if (r.ok) c.put(e.request, r.clone());
    return r;
  }));
});
