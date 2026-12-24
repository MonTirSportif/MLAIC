"""Découpe une page en segments traduisibles (blocs de texte avec leurs balises en ligne numérotées).
Sert à outils/traduire.py ; aucun texte n'est écrit ici."""
import re, html
INLINE = {'b', 'i', 'em', 'strong', 'a', 'span', 'br', 'time', 'sup', 'code', 'kbd', 'u', 'output'}
VIDES = {'br', 'img', 'input', 'meta', 'link', 'hr', 'wbr', 'line', 'path', 'circle', 'rect', 'polygon', 'polyline', 'use', 'ellipse'}
ATTR = re.compile(r'(\s(?:alt|title|aria-label|placeholder|data-label|content)=")([^"]*)(")')
TOK = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)
LET = re.compile(r'[A-Za-zÀ-ÿ]')

def nom(t):
    m = re.match(r'</?([a-zA-Z0-9]+)', t); return m.group(1).lower() if m else ''

def paires(run):
    """indice de la balise fermante de chaque ouvrante du groupe (et inversement)"""
    p, pile = {}, []
    for k, t in enumerate(run):
        if t[:1] != '<' or nom(t) in VIDES: continue
        if t[1] != '/': pile.append(k)
        elif pile and nom(run[pile[-1]]) == nom(t): o = pile.pop(); p[o] = k; p[k] = o
    return p

def decoupe(run):
    """rend (avant, coeur, après) : on ôte les balises de bord non appariées ou qui entourent tout"""
    a, z = 0, len(run)
    while a < z:
        p = paires(run[a:z]); n = z - a
        f, l = run[a], run[z - 1]
        if not f.strip(): a += 1; continue
        if not l.strip(): z -= 1; continue
        if f[0] == '<' and (0 not in p or p[0] == n - 1 or not LET.search(''.join(x for x in run[a:a + p[0] + 1] if x[0] != '<'))):
            if 0 in p and p[0] == n - 1: a += 1; z -= 1; continue
            if 0 not in p: a += 1; continue
            a += p[0] + 1; continue
        if l[0] == '<' and (n - 1 not in p or not LET.search(''.join(x for x in run[a + p[n - 1]:z] if x[0] != '<'))):
            z = a + p[n - 1] if n - 1 in p else z - 1; continue
        break
    return run[:a], run[a:z], run[z:]

def coder(coeur):
    """balises en ligne -> <1>…</1> ; rend le texte source et la liste des balises"""
    p, num, tags, s = paires(coeur), {}, [], ''
    for k, t in enumerate(coeur):
        if t[:1] != '<': s += t; continue
        n = nom(t)
        if t in ('<b>', '</b>', '<br>', '<i>', '</i>'): s += t; continue
        if k in p and p[k] < k: s += '</%d>' % num[p[k]]
        else:
            tags.append(t); num[k] = len(tags); s += '<%d>' % len(tags) if k in p else '<%d/>' % len(tags)
    return re.sub(r'\s+', ' ', html.unescape(s) if False else s).strip(), tags, {v: coeur[p[k]] for k, v in num.items() if k in p}

def passer(t, trad, attr=None):
    """applique trad(source) à chaque segment de la page t et rend la page"""
    attr = attr or trad
    out, run = [], []
    def vider():
        if not run: return
        s = ''.join(run)
        if LET.search(re.sub(r'<[^>]+>', '', s)):
            av, co, ap = decoupe(run)
            src, tags, fin = coder(co)
            if LET.search(re.sub(r'<[^>]+>', '', src)):
                tete = re.match(r'\s*', ''.join(co)).group(0); queue = re.search(r'\s*$', ''.join(co)).group(0)
                r = trad(src)
                r = re.sub(r'<(\d+)/?>', lambda m: tags[int(m[1]) - 1], r); r = re.sub(r'</(\d+)>', lambda m: fin[int(m[1])], r)
                s = ''.join(av) + tete + r + queue + ''.join(ap)
        out.append(s); run.clear()
    for tok in TOK.split(t):
        if not tok: continue
        if tok[0] == '<' and (tok.startswith(('<!--', '<script', '<style')) or nom(tok) not in INLINE): vider(); out.append(tok)
        else: run.append(tok)
    vider()
    def at(m):
        v = m[2]
        return m[1] + (attr(v) if LET.search(v) else v) + m[3]
    fini = []
    for tok in TOK.split(''.join(out)):
        if tok[:1] == '<' and not tok.startswith(('<!--', '<script', '<style')):
            if nom(tok) == 'meta':
                if re.search(r'(name="description"|og:title"|og:description"|og:image:alt"|apple-mobile-web-app-title")', tok): tok = ATTR.sub(at, tok)
            else: tok = ATTR.sub(at, tok)
        fini.append(tok)
    return ''.join(fini)
