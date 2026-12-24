# MonTirSportif – MLAIC

https://mlaic.montirsportif.com/ — le tir aux armes anciennes à poudre noire et les épreuves de la MLAIC
(Muzzle Loaders Associations International Committee).

**Site en français uniquement** pour l’instant : pas de dossiers /en/, /de/…, ni de liens hreflang.

Site statique construit sur le modèle du site QCM (lui-même issu de Juge, Pistolet et Handi), selon la
[page Chartes](https://guide.montirsportif.com/chartes.html) : même feuille de style (`css/site.css`),
feuille commune `https://pistol.montirsportif.com/css/mts-commun.css` chargée en dernier
(`data-mts-site="mlaic"` sur `<html>`), pied de page commun, mêmes scripts (`js/nav.js`, `js/search.js`,
`js/share.js`, `js/listen.js`), application installable (`sw.js`, `manifest.webmanifest`).

- Pages : `index.html` (accueil : visuel « pistolet, poire à poudre, balles, capsules et cible » dessiné en SVG, la MLAIC, ce qui arrive, la poudre noire),
  `plan-du-site.html` (le sommaire du site, exigé par la charte), `a-propos.html` (avec le tableau de l’activité des sites,
  obligatoire dès la création), `404.html`, `offline.html`.
- `comptage-des-points.html` (schémas compris) est construit par `python3 outils/comptage.py`, à partir de l’en-tête et du pied de `epreuves.html`.
- Couleur du site : vert bronze — identité #6B7A2A, textes et liens #556B2F, mode sombre #A3B550 (définie dans `pistol/css/mts-commun.css`).
- Images propres au site (picto, favicon, icônes d’application, image de partage) : `python3 outils/images.py .`
  (nécessite `cairosvg`, `fonttools`, `brotli` et `Pillow`). Le pistolet à percussion est dessiné dans `outils/pistolet.py`,
  repris par le visuel de l’accueil.
- Après l’ajout d’une page : l’ajouter au menu (`<nav id="nav">`, 5 entrées au plus), au fil d’Ariane (`js/nav.js`, liste `T`),
  au plan du site (`plan-du-site.html`), à `sitemap.xml`, à `sw.js` (liste `PRECACHE`, et changer `VERSION`)
  et à l’index de recherche `js/search-index.js`.
- Encadrés autorisés : À retenir, Attention, Bon à savoir. Aucune source citée.
