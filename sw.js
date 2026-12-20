/* ==========================================================================
   Seinely — service worker (fichier unique à la racine, portée « / »)
   --------------------------------------------------------------------------
   GitHub Pages n'envoie pas Service-Worker-Allowed : la portée est donc le
   dossier du script, d'où l'obligation de servir ce fichier à la racine.

   Deux jetons sont remplacés par build.py :
     __BUILD_VERSION__  empreinte du contenu source (nom de cache)
     __PRECACHE__       tableau JSON des URL à précacher

   Stratégies :
     · documents HTML  → réseau d'abord, cache en secours (jamais de HTML
       périmé quand le réseau répond), puis /offline.html ;
     · /assets/        → cache d'abord (immuable : le nom de cache change à
       chaque build, donc aucun risque de servir un CSS d'une version morte) ;
     · origine tierce  → jamais interceptée (api.arliai.com : clé personnelle,
       réponse non reproductible) ;
     · /gen/           → jamais mise en cache : la page embarque une clé d'API
       dans l'URL et son intérêt hors ligne est nul.

   Interrupteur d'arrêt (kill-switch) : si ce fichier disparaît du déploiement,
   l'enregistrement échoue côté page (voir /assets/pwa.js), les navigateurs qui
   avaient déjà un worker le désinstallent au bout de 24 h au plus tard, et le
   site continue de fonctionner en pur réseau. Aucune page ne dépend du worker.
   ========================================================================== */
'use strict';

const VERSION = "e63950d8c2a3";
const PRECACHE = [
  "/",
  "/offline.html",
  "/outils/",
  "/sauvegarde/",
  "/manifest.webmanifest",
  "/outils/manifest.webmanifest",
  "/assets/ui.css",
  "/assets/tool.js",
  "/assets/style.css",
  "/assets/app.js",
  "/assets/pwa.js",
  "/assets/backup.js",
  "/assets/favicon.svg",
  "/assets/icon-192.png",
  "/assets/icon-512.png",
  "/assets/icon-maskable-512.png",
  "/assets/fonts/archivo-expanded-400-normal-latin-ext.woff2",
  "/assets/fonts/archivo-expanded-400-normal-latin.woff2",
  "/assets/fonts/archivo-expanded-500-normal-latin-ext.woff2",
  "/assets/fonts/archivo-expanded-500-normal-latin.woff2",
  "/assets/fonts/archivo-expanded-700-normal-latin-ext.woff2",
  "/assets/fonts/archivo-expanded-700-normal-latin.woff2",
  "/assets/fonts/fraunces-400-italic-latin-ext.woff2",
  "/assets/fonts/fraunces-400-italic-latin.woff2",
  "/assets/fonts/fraunces-400-normal-latin-ext.woff2",
  "/assets/fonts/fraunces-400-normal-latin.woff2",
  "/assets/fonts/ibm-plex-mono-400-normal-latin-ext.woff2",
  "/assets/fonts/ibm-plex-mono-400-normal-latin.woff2",
  "/assets/fonts/instrument-sans-400-italic-latin-ext.woff2",
  "/assets/fonts/instrument-sans-400-italic-latin.woff2",
  "/assets/fonts/instrument-sans-400-normal-latin-ext.woff2",
  "/assets/fonts/instrument-sans-400-normal-latin.woff2",
  "/outils/video/",
  "/outils/video/manifest.webmanifest",
  "/outils/images/",
  "/outils/images/manifest.webmanifest",
  "/outils/depenses/",
  "/outils/depenses/manifest.webmanifest",
  "/outils/reunions/",
  "/outils/reunions/manifest.webmanifest",
  "/outils/factures/",
  "/outils/factures/manifest.webmanifest",
  "/outils/analytics/",
  "/outils/analytics/manifest.webmanifest",
  "/outils/crm/",
  "/outils/crm/manifest.webmanifest",
  "/outils/tendances/",
  "/outils/tendances/manifest.webmanifest",
  "/outils/espace/",
  "/outils/espace/manifest.webmanifest",
  "/outils/restauration/",
  "/outils/restauration/manifest.webmanifest",
  "/outils/contrats/",
  "/outils/contrats/manifest.webmanifest"
];

const CACHE = 'seinely-' + VERSION;          // précache : versionné
const RUNTIME = 'seinely-rt-' + VERSION;     // runtime : mêmes règles d'éviction
const OFFLINE_URL = '/offline.html';

/* ------------------------------------------------------------------ install */
self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    // addAll() échoue en bloc au premier 404 : on précache entrée par entrée
    // pour qu'une icône manquante ne prive pas l'utilisateur du hors-ligne.
    await Promise.all(PRECACHE.map(async url => {
      try {
        const res = await fetch(new Request(url, { cache: 'reload' }));
        if (res && res.ok) await cache.put(url, res);
      } catch (e) { /* ressource absente : on continue */ }
    }));
    await self.skipWaiting();
  })());
});

/* ----------------------------------------------------------------- activate */
self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(
      keys.filter(k => k.startsWith('seinely-') && k !== CACHE && k !== RUNTIME)
          .map(k => caches.delete(k))
    );
    await self.clients.claim();
  })());
});

/* ------------------------------------------------------------------- helpers */
function cacheable(res) {
  // On ne stocke que du same-origin complet et réussi : une redirection ou une
  // réponse opaque empoisonnerait le cache pour toutes les visites suivantes.
  return res && res.ok && res.type === 'basic';
}


/* Variantes d'URL d'une même page. PURE et SYNCHRONE : findInCaches l'utilise
   dans un `for…of`. La déclarer `async` renvoyait une Promise, le `for…of`
   jetait « not iterable » et networkFirst échouait : hors ligne, une route absente
   du cache affichait une erreur réseau au lieu de /offline.html. */
function alternateUrls(pathname) {
  const out = [];
  if (pathname.endsWith('/')) {
    out.push(pathname + 'index.html');   // /outils/depenses/ -> /outils/depenses/index.html
    out.push(pathname.slice(0, -1));     // /outils/depenses/ -> /outils/depenses
  } else {
    out.push(pathname + '/');            // /outils/depenses -> /outils/depenses/
    out.push(pathname + '/index.html');  // /outils/depenses -> /outils/depenses/index.html
  }
  return out;
}

async function findInCaches(request) {
  for (const name of [CACHE, RUNTIME]) {
    const cache = await caches.open(name);
    const hit = await cache.match(request, { ignoreSearch: false });
    if (hit) return hit;
    for (const alt of alternateUrls(new URL(request.url).pathname)) {
      const h2 = await cache.match(new Request(alt, { cache: 'no-cache' }));
      if (h2) return h2;
    }
  }
  return null;
}

async function networkFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  try {
    const res = await fetch(request);
    if (cacheable(res)) {
      try { await cache.put(request, res.clone()); } catch (e) { /* quota */ }
    }
    return res;
  } catch (e) {
    const hit = await findInCaches(request);
    if (hit) return hit;
    const off = await caches.match(OFFLINE_URL);
    if (off) return off;
    return new Response('Hors ligne — page non disponible sans réseau.',
      { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  }
}

async function cacheFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  const hit = await cache.match(request);
  if (hit) return hit;
  const res = await fetch(request);
  if (cacheable(res)) {
    try { await cache.put(request, res.clone()); } catch (e) { /* quota */ }
  }
  return res;
}

/* --------------------------------------------------------------------- fetch */
self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);

  // 1. Origine tierce : api.arliai.com et tout le reste. On ne touche à rien.
  if (url.origin !== self.location.origin) return;

  // 2. Le worker lui-même : jamais mis en cache par lui-même.
  if (url.pathname === '/sw.js') return;

  // 3. Atelier d'images : clé d'API, une seule requête réseau, aucun intérêt
  //    hors ligne. Aucune lecture ni écriture de cache.
  if (url.pathname === '/gen' || url.pathname.startsWith('/gen/')) return;

  // 4. Documents : le réseau fait foi.
  const isDocument = request.mode === 'navigate' ||
    (request.headers.get('accept') || '').indexOf('text/html') !== -1;
  if (isDocument) {
    event.respondWith(networkFirst(request, RUNTIME));
    return;
  }

  // 5. Ressources statiques et manifestes : cache d'abord.
  if (url.pathname.startsWith('/assets/') ||
      /\.(css|js|woff2|png|svg|webmanifest|json)$/.test(url.pathname)) {
    event.respondWith(cacheFirst(request, CACHE));
    return;
  }

  // 6. Tout le reste (favicon.ico, etc.) : comportement natif du navigateur.
});
