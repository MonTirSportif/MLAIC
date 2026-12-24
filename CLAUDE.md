# Site MLAIC – règle des 6 langues

Toute modification du site s'applique aux 6 langues (fr, en, de, es, it, pt), dans la même publication (règle fixée le 24 décembre 2026).

1. Modifier la page française, à la racine. Ne jamais modifier à la main les pages de `en/`, `de/`, `es/`, `it/`, `pt/`.
   `comptage-des-points.html` se modifie dans `outils/comptage.py`.
2. `python3 outils/traduire.py --manque` liste les textes à traduire : les ajouter dans `outils/textes.json`
   (messages du timer et du carnet : `outils/textes-outils.json`).
3. `python3 outils/traduire.py`, puis changer `VERSION` dans `sw.js`, puis publier sur `main`.

Exception : la page bensport n'est liée que depuis les pages françaises.
