"""Construit les versions en, de, es, it, pt du site à partir des pages françaises.
Usage, à la racine du site :  python3 outils/traduire.py            (écrit les pages)
                              python3 outils/traduire.py --manque   (liste les textes sans traduction)
Les textes sont dans outils/textes.json : {texte français: {en:…, de:…, es:…, it:…, pt:…}}.
Après toute modification d'une page française : relancer, compléter textes.json, relancer.
Ne jamais modifier à la main les pages des dossiers en/, de/, es/, it/, pt/."""
import re, sys, glob, json, os, html
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import segments as S

LG = ['en', 'de', 'es', 'it', 'pt']
LOC = {'fr': 'fr_FR', 'en': 'en_GB', 'de': 'de_DE', 'es': 'es_ES', 'it': 'it_IT', 'pt': 'pt_PT'}
SITE = 'https://mlaic.montirsportif.com/'
VER = '20261224lang1'
TRADUITS = ('guide', 'pistol', 'prep', 'rifle', 'sq', 'iau', 'secu', 'mlaic')   # sites qui ont /en/, /de/…
FT = 'outils/textes.json'
TX = json.load(open(FT, encoding='utf-8')) if os.path.exists(FT) else {}
manque = {}
NOMS = re.compile(r'^(MLAIC|MonTirSportif|SQ|C50|C200|Colt|Cominazzo|Kuchenreuter|Mariette|Tanzutsu|Miquelet|Tanegashima|Hizadai|Vetterli|Pennsylvania|Lamarmora|Donald Malson|Maximilien|Minié|Whitworth|Walkyrie|Manton|Lorenzoni|Leipzig|Gettysburg|Trapper|Scout|Patterson|(YouTube|Facebook|Instagram|TikTok) ↗|[\w.@]+\.(com|fr)|\d+ m|1 h( 30)?|\d × \d+ = \d+|https?://\S+|MonTirSportif – https?://\S+)$')
MOIS = {'en': 'January February March April May June July August September October November December',
        'de': 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember',
        'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
        'it': 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
        'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'}
FM = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
MAJ = {'en': 'Updated {j} {m} {a}', 'de': 'Aktualisiert am {j}. {m} {a}', 'es': 'Actualizado el {j} de {m} de {a}', 'it': 'Aggiornato il {j} {m} {a}', 'pt': 'Atualizado em {j} de {m} de {a}'}
EPR = {'en': 'Event no. {n}', 'de': 'Disziplin Nr. {n}', 'es': 'Prueba n.º {n}', 'it': 'Gara n. {n}', 'pt': 'Prova n.º {n}'}
NUM = {'en': 'no. ', 'de': 'Nr. ', 'es': 'n.º ', 'it': 'n. ', 'pt': 'n.º '}
POS = {'en': ('at {d} m', 'standing', 'prone', 'kneeling'), 'de': ('auf {d} m', 'stehend', 'liegend', 'kniend'), 'es': ('a {d} m', 'de pie', 'tendido', 'de rodillas'),
       'it': ('a {d} m', 'in piedi', 'a terra', 'in ginocchio'), 'pt': ('a {d} m', 'de pé', 'deitado', 'de joelhos')}
DESC = {'en': 'The {n} event (no. {k}) of MLAIC muzzle-loading shooting: {x}. Rules, target, procedure and tools.',
        'de': 'Die Disziplin {n} (Nr. {k}) des MLAIC-Vorderladerschießens: {x}. Regeln, Scheibe, Ablauf und Werkzeuge.',
        'es': 'La prueba {n} (n.º {k}) de avancarga MLAIC: {x}. Reglas, blanco, desarrollo y herramientas.',
        'it': 'La gara {n} (n. {k}) di avancarica MLAIC: {x}. Regole, bersaglio, svolgimento e strumenti.',
        'pt': 'A prova {n} (n.º {k}) de antecarga MLAIC: {x}. Regras, alvo, desenrolar e ferramentas.'}
DP = {'en': 'The {n} clay event (no. {k}) of MLAIC muzzle-loading shooting: {x}.', 'de': 'Die Wurfscheibendisziplin {n} (Nr. {k}) des MLAIC-Vorderladerschießens: {x}.',
      'es': 'La prueba de platos {n} (n.º {k}) de avancarga MLAIC: {x}.', 'it': 'La gara al piattello {n} (n. {k}) di avancarica MLAIC: {x}.', 'pt': 'A prova de pratos {n} (n.º {k}) de antecarga MLAIC: {x}.'}

def nu(s): return re.sub(r'</?[bi]>', '', s)
def bas(s, l):
    """minuscule initiale (sauf noms communs allemands)"""
    return s if l == 'de' or s[:2].isupper() else s[:1].lower() + s[1:]

def tr(s, l):
    """traduction d'un segment ; les phrases construites sur un modèle sont composées"""
    if s in TX and l in TX[s]: return TX[s][l]
    if NOMS.match(s) or not S.LET.search(re.sub(r'<[^>]+>', '', s)): return s
    m = re.match(r'^(.*?) – (MLAIC – )?MonTirSportif$', s)
    if m: return tr(m[1], l) + ' – ' + (m[2] or '') + 'MonTirSportif'
    m = re.match(r'^Mis à jour le (\d+)(?:er)? (\S+) (\d{4})$', s)
    if m: return MAJ[l].format(j=m[1], m=MOIS[l].split()[FM.index(m[2])], a=m[3])
    m = re.match(r'^Épreuve n° (\d+) · (.+)$', s)
    if m: return EPR[l].format(n=m[1]) + ' · ' + tr(m[2], l)
    m = re.match(r'^(.+) \(n° (\d+)\)(, .+)?$', s)
    if m and NOMS.match(m[1]): return '%s (%s%s)' % (m[1], NUM[l], m[2]) + (', ' + tr(m[3][2:], l) if m[3] else '')
    m = re.match(r'^L’épreuve (.+) \(n° (\d+)\) des armes anciennes MLAIC : (.+)\. Règles, cible, déroulement et outils\.$', s)
    if m: return DESC[l].format(n=m[1], k=m[2], x=bas(tr(m[3] + '.', l)[:-1], l))
    m = re.match(r'^L’épreuve de plateaux (.+) \(n° (\d+)\) des armes anciennes MLAIC : (fusil à \w+, 1 ou 2 canons lisses non chokés), (.+)\.$', s)
    if m: return DP[l].format(n=m[1], k=m[2], x=bas(tr(m[3][0].upper() + m[3][1:], l), l) + ', ' + tr(m[4], l))
    m = re.match(r'^(Fusil à \w+, 1 ou 2 canons lisses non chokés)\. (25 .+)\.$', s)
    if m: return tr(m[1], l) + '. ' + tr(m[2], l) + '.'
    m = re.match(r'^(.+?), (percussion, silex ou mèche|percussion|silex|mèche), à (\d+) m, (debout|couché|à genou)\.$', s)
    if m:
        a, p = m[1], POS[l]
        k = next((x for x in TX if nu(x) == a), a)
        return '%s, %s, %s, %s.' % (nu(tr(k, l)), bas(tr(m[2][0].upper() + m[2][1:], l), l), p[0].format(d=m[3]), p[{'debout': 1, 'couché': 2, 'à genou': 3}[m[4]]])
    m = re.match(r'^(Lire la vidéo|Aperçu de la vidéo) : (.+)$', s)
    if m: return tr(m[1], l) + ': ' + tr(m[2], l)
    m = re.match(r'^(.+) · (<1>YouTube ↗</1>)$', s)
    if m: return tr(m[1], l) + ' · ' + m[2]
    m = re.match(r'^Timer : (.+)$', s)
    if m: return 'Timer: ' + tr(m[1], l)
    m = re.match(r'^(\d) · (N° .+)$', s)
    if m: return m[1] + ' · ' + tr(m[2], l)
    # suite de morceaux balisés : on traduit chacun
    if re.match(r'^[^<A-Za-zÀ-ÿ]*(<(\d+|b)>.*</(\d+|b)>[^<A-Za-zÀ-ÿ]*)+$', s) and not S.LET.search(re.sub(r'<(\d+|b)>.*?</\1>', '', s)):
        def un(m):
            c = m[2]; t = re.match(r'^(\s*— |<b>|⏱️ |📝 |← )?(.*?)(</b>)?$', c)
            return '<%s>%s%s%s</%s>' % (m[1], t[1] or '', tr(t[2], l), t[3] or '', m[1])
        if re.search(r'<(\d+|b)>', s): return re.sub(r'<(\d+|b)>(.*?)</\1>', un, s)
    m = re.match(r'^← (.+)$', s)
    if m: return '← ' + tr(m[1], l)
    manque.setdefault(s, set()).add(l); return s

PAGES = ['index.html', 'epreuves.html', 'comptage-des-points.html', 'armes.html', 'chargement.html', 'securite.html', 'commandements.html', 'minuterie.html',
         'carnet-de-match.html', 'outils.html', 'videotheque.html', 'a-propos.html', 'plan-du-site.html', 'offline.html'] + sorted(glob.glob('epreuve-*.html'))

JS = json.load(open('outils/textes-outils.json', encoding='utf-8'))
UI = json.load(open('outils/interface.json', encoding='utf-8'))

def url(l, p): return SITE + ('' if l == 'fr' else l + '/') + ('' if p == 'index.html' else p)
def alternates(p):
    s = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, url(l, p)) for l in ['fr'] + LG)
    return s + '<link rel="alternate" hreflang="x-default" href="%s">\n' % url('fr', p)
def avec_alternates(t, p):
    t = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', '', t)
    return re.sub(r'(<link rel="canonical" href="[^"]*">\n)', lambda m: m[1] + alternates(p), t, count=1)

def outils(t, l):
    """textes affichés par les scripts des pages (timer, carnet)"""
    def un(m):
        s = m[0]
        if 'gtm.js' in s or 'ld+json' in s[:60]: return s
        for k in sorted(JS, key=len, reverse=True):
            v = JS[k][l]
            if k[:1] in '\'"<[>' or not re.match(r'^[\wÀ-ÿ☁(].*[\wÀ-ÿ).]$', k) or len(k) > 25: s = s.replace(k, v)
            else: s = s.replace("'" + k + "'", "'" + v + "'")          # mot seul : chaîne entière uniquement
        s = re.sub(r"'([^']+?) \(n° (\d+)\), ([^']+)'", lambda x: "'%s (%s%s), %s'" % (x[1], NUM[l], x[2], tr(x[3], l)), s)
        return s.replace("GUIDE+'/mon-espace.html", "GUIDE+'/" + l + "/mon-espace.html")
    return re.sub(r'<script\b.*?</script>', un, t, flags=re.S)

def hors_index(s):
    """Traductions hors de Google (décision du 26 décembre 2026) : elles restent en ligne, mais portent « noindex » et n'entrent pas dans sitemap.xml."""
    if re.search(r'<meta[^>]*name="robots"', s): return s
    return re.sub(r'(<meta charset="?[^>]*>)', r'\1<meta name="robots" content="noindex, follow">', s, count=1, flags=re.I)

def page(p, l):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r' · <a href="https://pistol\.montirsportif\.com/bensport\.html"[^>]*>bensport</a>', '', t)
    t = S.passer(t, lambda s: tr(s, l))
    t = outils(t, l)
    t = t.replace('<html lang="fr"', '<html lang="%s"' % l, 1)
    t = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m[1] + url(l, p), t)
    t = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m[1] + url(l, p), t)
    t = t.replace('content="fr_FR"', 'content="%s"' % LOC[l]).replace('/img/partage/index.jpg', '/img/partage/index-%s.jpg' % l)
    t = t.replace('"inLanguage":"fr-FR"', '"inLanguage":"%s"' % LOC[l].replace('_', '-')).replace('"url":"%s"' % SITE, '"url":"%s"' % url(l, 'index.html')).replace(SITE + '#site', url(l, 'index.html') + '#site')
    t = t.replace('MonTirSportif – ' + SITE + p, 'MonTirSportif – ' + url(l, p))
    t = re.sub(r'((?:src|href)=")(img|css|js|fonts|manifest\.webmanifest)(?=[/"])', r'\1../\2', t)
    t = re.sub(r'https://(%s)\.montirsportif\.com/(?=["#]|(?:mentions-legales|confidentialite|a-propos|epreuves)\.html)' % '|'.join(x for x in TRADUITS if x != 'mlaic'), r'https://\1.montirsportif.com/%s/' % l, t)
    t = re.sub(r'(<script src="\.\./js/share\.js)', '<script src="../js/i18n-%s.js?v=%s"></script>\n\\1' % (l, VER), t, count=1)
    t = t.replace('data-base=""', 'data-base="../" data-index="js/search-index-%s.js"' % l)
    return hors_index(t)

UTR = """/* Interface du site MLAIC (%s) — fichier écrit par outils/traduire.py : ne pas le modifier à la main. */
(function () {
  var D = %s;
  function un(s) {
    if (D.hasOwnProperty(s)) return D[s];
    var m = /^(\\s*)([\\s\\S]*?)(\\s*)$/.exec(s);
    return D.hasOwnProperty(m[2]) ? m[1] + D[m[2]] + m[3] : s;
  }
  window.MTS_UTR = function (s) {
    s = String(s);
    if (s.indexOf('<') < 0) return un(s);
    return s.replace(/(^|>)([^<]+)/g, function (_, a, b) { return a + un(b); }).replace(/aria-label="([^"]*)"/g, function (_, a) { return 'aria-label="' + un(a) + '"'; });
  };
  window.MTS_%sD = window.MTS_UTR;
  window.MTS_TT = %s;
})();
"""
CODE = {'en': 'EN', 'de': 'DE', 'es': 'ES', 'it': 'IT', 'pt': 'PT'}

def texte(b): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(svg|script|style|select|figure)\b.*?</\1>', ' ', b, flags=re.S)))).strip()
def index(l, ecrites):
    r = []
    for p in PAGES:
        if p == 'offline.html': continue
        t = ecrites[p]; h1 = texte(re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)[1]); d = html.unescape(re.search(r'name="description" content="([^"]*)"', t)[1])
        r.append({'u': l + '/' + p, 't': h1, 'p': 'Page', 'x': d})
        for m in re.finditer(r'<section id="([^"]+)"[^>]*>(.*?)</section>', t, re.S):
            h = re.search(r'<h2[^>]*>(.*?)</h2>(.*)', m[2], re.S)
            if h: r.append({'u': l + '/' + p + '#' + m[1], 't': texte(h[1]), 'p': h1, 'x': texte(h[2])[:400]})
    return 'window.MTS_IDX=' + json.dumps(r, ensure_ascii=False) + ';\n'

def main():
    ecrites = {l: {p: page(p, l) for p in PAGES} for l in LG}
    nav = open('js/nav.js', encoding='utf-8').read()
    titres = re.findall(r"^    '([\w-]+\.html)': \['([^']+)'", nav, re.M)
    tt = {l: {k: tr(v, l) for k, v in titres} for l in LG}
    if manque:
        print('Textes sans traduction :', len(manque))
        for s, ls in manque.items(): print(' ', sorted(ls), s)
        if '--manque' not in sys.argv: sys.exit('Rien n’a été écrit : compléter outils/textes.json puis relancer.')
    if '--manque' in sys.argv: return
    ec = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
    for p in PAGES:
        if p != 'offline.html': ec(p, avec_alternates(open(p, encoding='utf-8').read(), p))
    for l in LG:
        os.makedirs(l, exist_ok=True)
        for p in PAGES: ec(l + '/' + p, ecrites[l][p] if p == 'offline.html' else avec_alternates(ecrites[l][p], p))
        d = {} if l == 'en' else {k: v[l] for k, v in UI.items() if l in v}
        ec('js/i18n-%s.js' % l, UTR % (l, json.dumps(d, ensure_ascii=False), CODE[l], json.dumps(tt[l], ensure_ascii=False)))
        ec('js/search-index-%s.js' % l, index(l, ecrites[l]))
    dates = dict(re.findall(r'montirsportif\.com/((?:[\w-]+\.html)?)</loc>.*?<lastmod>([^<]*)', open('sitemap.xml').read()))
    s = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for p in PAGES:
        if p == 'offline.html': continue
        s += '  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % (url('fr', p), dates.get('' if p == 'index.html' else p, ''))
    ec('sitemap.xml', s + '</urlset>\n')
    print('Pages écrites :', len(LG) * len(PAGES))

if __name__ == '__main__': main()
