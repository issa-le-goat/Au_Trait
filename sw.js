/* Garde l'appli sur le telephone : elle s'ouvre tout de suite, meme sans internet. Fichier fabrique par sources/publier.py.
   Chaque fichier a son empreinte. A une mise a jour, seuls les fichiers qui ont change sont telecharges. */
const N = 'au-trait-fichiers', BASE = {"./": "203e329333", "app.js": "d64a7be69c", "installer.js": "caf6c54443", "manifest.webmanifest": "4299203055", "problemes.json": "843024288f", "problemes-2.json": "a39bf536e0", "sons.json": "855faadded", "logo/icone.svg": "0e629f2059", "logo/icone-180.png": "0fae1ae335", "logo/icone-192.png": "c2e1b39234", "logo/icone-512.png": "0cc92c80b9", "polices/figtree-400.woff2": "8f98dd6429", "polices/figtree-600.woff2": "367d713287", "polices/figtree-700.woff2": "7ec4f08d09", "polices/gabarito-700.woff2": "1efc5d2cf0", "polices/gabarito-800.woff2": "7a58847c48"}, LOURD = {"tb-BB.txt": "a6fcc56e58", "tb-BN.txt": "4b3fb90675", "tb-P.txt": "372ba6b805", "tb-Q.txt": "696805b43e", "tb-R.txt": "40b888c2d3", "tb-RR.txt": "e054b1f510", "stockfish.asm.js": "90e3c0639d", "stockfish-licence.txt": "8ceb4b9ee5", "soleil/ardoise-v.webp": "774d201e2f", "soleil/ardoise.webp": "440b1f032b", "soleil/argile-v.webp": "620b0b5823", "soleil/argile.webp": "dfda274fa8", "soleil/ciel-v.webp": "ea565e4357", "soleil/ciel.webp": "5dd02334e9", "soleil/lilas-v.webp": "f1a3d76d59", "soleil/lilas.webp": "d426851466", "soleil/olivier-v.webp": "736b5b66c0", "soleil/olivier.webp": "e5aa8dec46", "soleil/ombres.webp": "644a26e7cb", "soleil/sable-v.webp": "17f9a9dbfb", "soleil/sable.webp": "9d04b1d313"};
const TOUT = { ...BASE, ...LOURD }, cle = f => new URL(f + '?v=' + TOUT[f], registration.scope).href;
self.addEventListener('install', e => {
  e.waitUntil(caches.open(N).then(c => Promise.all(Object.keys(BASE).map(async f => {
    if (!await c.match(cle(f))) await c.add(cle(f));
  }))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  const bons = new Set(Object.keys(TOUT).map(cle));
  e.waitUntil((async () => {
    for (const n of await caches.keys()) if (n.startsWith('au-trait-') && n !== N) await caches.delete(n);
    const c = await caches.open(N);
    for (const q of await c.keys()) if (!bons.has(q.url)) await c.delete(q);
    await self.clients.claim();
  })());
  /* le moteur et les finales, plus lourds, arrivent ensuite sans rien bloquer. Pas si le telephone economise les donnees */
  const x = self.navigator && navigator.connection;
  if (!(x && x.saveData)) caches.open(N).then(async c => { for (const f in LOURD) try { if (!await c.match(cle(f))) await c.add(cle(f)) } catch (x) {} });
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url), s = new URL(registration.scope);
  if (e.request.method !== 'GET' || u.origin !== s.origin || !u.pathname.startsWith(s.pathname)) return;
  let f = decodeURI(u.pathname.slice(s.pathname.length)) || './';
  if (f === 'index.html') f = './';
  /* un fichier demande avec l'empreinte d'une autre version ne doit pas recevoir la notre */
  const v = u.searchParams.get('v');
  if (!TOUT[f] || (v && f !== './' && v !== TOUT[f])) return;
  e.respondWith(caches.open(N).then(async c => {
    const g = await c.match(cle(f));
    if (g) return g;
    const r = await fetch(e.request);
    if (r.ok && r.status === 200) c.put(cle(f), r.clone()).catch(() => {});
    return r;
  }));
});
