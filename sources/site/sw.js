/* Garde l'appli sur le telephone : elle s'ouvre tout de suite, meme sans internet. Fichier fabrique par sources/publier.py.
   Chaque fichier a son empreinte. A une mise a jour, seuls les fichiers qui ont change sont telecharges. */
const N = 'au-trait-fichiers', BASE = @@BASE@@, LOURD = @@LOURD@@;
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
