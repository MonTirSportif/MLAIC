/* MonTirSportif – site MLAIC : fonctionnement hors connexion (application installable).
   À chaque modification importante du site, augmenter VERSION pour que les téléphones récupèrent la nouvelle version. */
var VERSION = 'mts-mlaic-2026-12-24-langues-sans-activite';
var PARTAGE = [
  "https://pistol.montirsportif.com/css/mts-commun.css",
  "https://pistol.montirsportif.com/js/footer-commun.js",
  "https://pistol.montirsportif.com/js/voix-commune.js?v=1",
  "https://pistol.montirsportif.com/fonts/luciole-latin-400-normal.woff2",
  "https://pistol.montirsportif.com/fonts/luciole-latin-700-normal.woff2"
];
var PRECACHE = PARTAGE.concat([
  "js/timer-commun.js?v=1",
  "./",
  "index.html",
  "plan-du-site.html",
  "a-propos.html",
  "epreuves.html",
  "comptage-des-points.html",
  "outils.html",
  "minuterie.html",
  "carnet-de-match.html",
  "commandements.html",
  "videotheque.html",
  "securite.html",
  "armes.html",
  "chargement.html",
  "epreuve-cominazzo.html",
  "epreuve-kuchenreuter.html",
  "epreuve-colt.html",
  "epreuve-mariette.html",
  "epreuve-tanzutsu.html",
  "epreuve-miquelet.html",
  "epreuve-tanegashima.html",
  "epreuve-hizadai.html",
  "epreuve-vetterli.html",
  "epreuve-pennsylvania.html",
  "epreuve-lamarmora.html",
  "epreuve-donald-malson.html",
  "epreuve-maximilien.html",
  "epreuve-minie.html",
  "epreuve-whitworth.html",
  "epreuve-walkyrie.html",
  "epreuve-manton.html",
  "epreuve-lorenzoni.html",
  "offline.html",
  "en/",
  "en/minuterie.html",
  "en/carnet-de-match.html",
  "en/commandements.html",
  "en/offline.html",
  "de/",
  "de/minuterie.html",
  "de/carnet-de-match.html",
  "de/commandements.html",
  "de/offline.html",
  "es/",
  "es/minuterie.html",
  "es/carnet-de-match.html",
  "es/commandements.html",
  "es/offline.html",
  "it/",
  "it/minuterie.html",
  "it/carnet-de-match.html",
  "it/commandements.html",
  "it/offline.html",
  "pt/",
  "pt/minuterie.html",
  "pt/carnet-de-match.html",
  "pt/commandements.html",
  "pt/offline.html",
  "js/i18n-en.js?v=20261224lang1",
  "js/i18n-de.js?v=20261224lang1",
  "js/i18n-es.js?v=20261224lang1",
  "js/i18n-it.js?v=20261224lang1",
  "js/i18n-pt.js?v=20261224lang1",
  "img/icones.svg",
  "css/site.css?v=20261217mlaic1",
  "fonts/barlow-condensed-latin-600-normal.woff2",
  "fonts/barlow-condensed-latin-700-normal.woff2",
  "fonts/inter-latin-400-normal.woff2",
  "fonts/inter-latin-500-normal.woff2",
  "fonts/inter-latin-600-normal.woff2",
  "img/app/apple-touch-icon.png",
  "img/app/icone-192.png",
  "img/app/icone-512.png",
  "img/logo.webp",
  "img/picto-mlaic.webp",
  "img/favicon-mlaic.png",
  "img/favicon-mlaic.svg",
  "js/listen.js?v=20261224lang1",
  "js/nav.js?v=20261224lang1",
  "js/search.js?v=20261224lang1",
  "js/search-index.js",
  "js/share.js?v=20261224lang1",
  "manifest.webmanifest"
]);

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) {
    return Promise.all(PRECACHE.map(function (u) {
      return c.add(new Request(u, { cache: 'reload' })).catch(function () {});
    }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf('mts-mlaic-') === 0 && k !== VERSION; })
      .map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function fromCache(req) {
  return caches.match(req).then(function (r) { return r || caches.match(req, { ignoreSearch: true }); });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  /* Socle partagé des sites MonTirSportif (style, police, voix) : réseau d'abord, copie enregistrée au stand sans réseau */
  if (url.origin === 'https://pistol.montirsportif.com' && PARTAGE.indexOf(req.url) >= 0) {
    e.respondWith(fetch(req).catch(function () { return caches.match(req.url).then(function (r) { return r || Response.error(); }); }));
    return;
  }
  if (url.origin !== location.origin) return; /* Google, YouTube… : jamais interceptés */

  /* Pages : réseau d'abord (pour avoir la dernière version), sinon la copie enregistrée */
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(VERSION).then(function (c) { c.put(req, copy); }); }
      return res;
    }).catch(function () {
      return fromCache(req).then(function (r) { if (r) return r;
        var l = /\/(en|de|es|it|pt)\//.exec(url.pathname); return caches.match(l ? l[1] + '/offline.html' : 'offline.html'); });
    }));
    return;
  }

  /* Fichiers (CSS, JS, images, polices) : la copie enregistrée tout de suite, mise à jour en arrière-plan */
  if (/\.(pdf|mp4)$/i.test(url.pathname)) return; /* gros documents : pas enregistrés */
  /* Une adresse exacte déjà enregistrée sert tout de suite. Une nouvelle adresse (ex. site.css?v=nouvelle)
     passe par le réseau : changer le ?v= d'un fichier le met donc à jour immédiatement. */
  e.respondWith(caches.match(req).then(function (cached) {
    var net = fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(VERSION).then(function (c) { c.put(req, copy); }); }
      return res;
    });
    if (cached) { net.catch(function () {}); return cached; }
    return net.catch(function () { return caches.match(req, { ignoreSearch: true }); });
  }));
});
