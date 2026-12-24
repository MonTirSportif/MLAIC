"""Construit comptage-des-points.html (schémas SVG compris) à partir de l'en-tête et du pied de epreuves.html.
Usage, à la racine du site : python3 outils/comptage.py"""
import re, math
D = '2026-12-24'; DT = '24 décembre 2026'
TITRE = 'Le comptage des points'
DESC = 'Compter les points aux armes anciennes : le centre de l’impact, la jauge, les cibles C50 et C200, les doublés, les 10 meilleurs coups et les égalités.'
N, O, G, R = '#1b2430', '#e0601f', '#4f8a2f', '#c4302b'

def svg(w, h, label, corps):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="system-ui,sans-serif" '
            f'xmlns="http://www.w3.org/2000/svg" style="min-width:600px;max-width:760px">{corps}</svg>')
def tx(x, y, s, t=13, b=False, f='currentColor', a='middle'):
    return f'<text x="{x}" y="{y}" font-size="{t}" text-anchor="{a}" fill="{f}"' + (' font-weight="700"' if b else '') + f'>{s}</text>'
def c(x, y, r, f='none', s=None, w=1, plus=''):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + plus + '/>'
def fig(s, leg):
    return f'<figure class="fig vz">{s}<figcaption>{leg}</figcaption></figure>'

def cible(x, y, pas, noir, chiffres=True):
    """10 zones de même largeur ; noir = nombre de zones noires en partant du centre."""
    s = c(x, y, pas * 10, '#fff', N, 1)
    for z in range(9, 0, -1):
        s += c(x, y, pas * z, N if z == noir else 'none', '#fff' if z < noir else N, .8)
    if chiffres:
        for z in range(2, 10):
            s += tx(round(x + pas * (z - .5), 1), y + 3, 11 - z, 8, f='#fff' if z <= noir else N)
    return s

# 1. les deux cibles
f_cibles = svg(660, 304, 'La cible C50, visuel noir de 200 mm, et la cible C200, visuel noir de 400 mm, dessinées à la même échelle',
    tx(330, 22, 'Les deux cibles, à la même échelle', 14, True)
    + cible(180, 150, 6.5, 4, False) + cible(460, 150, 10.4, 5, False)
    + tx(180, 246, 'C50', 14, True) + tx(180, 264, '10 : 50 mm · noir : 200 mm (du 10 au 7)', 12)
    + tx(460, 276, 'C200', 14, True) + tx(460, 294, '10 : 80 mm · noir : 400 mm (du 10 au 6)', 12))

# 2. la règle du cordon : trois cas
def cas(x, dx, titre, verdict, ok):
    cx = x + 100 + dx; y = 130
    s = f'<rect x="{x}" y="40" width="200" height="180" rx="10" fill="{N}"/>'
    s += f'<path d="M{x+100} 40Q{x+118} 130 {x+100} 220" fill="none" stroke="#fff" stroke-width="7"/>'
    s += tx(x + 38, 64, '9', 20, True, '#fff') + tx(x + 168, 64, '8', 20, True, '#fff')
    s += c(cx + 9, y, 30, '#d9dde3', '#fff', 1) + c(cx + 9, y, 5, G if ok else R, '#fff', 1.5)
    s += tx(x + 100, 242, titre, 13) + tx(x + 100, 264, verdict, 16, True)
    return s
f_cordon = svg(660, 276, 'Trois impacts près du cordon entre le 9 et le 8 : centre à l’intérieur, il vaut 9 ; centre sur le cordon, il vaut 9 ; centre dans la zone 8, il vaut 8 même si le trou touche le cordon',
    tx(330, 22, 'On regarde où tombe le centre de l’impact (le point)', 14, True)
    + cas(10, -24, 'Centre avant le cordon', '✓ 9', True) + cas(230, 0, 'Centre sur le cordon', '✓ 9', True)
    + cas(450, 22, 'Le trou touche, pas le centre', '✗ 8', False))

# 3. l'exemple à 96
g = [(10, 20, 1), (10, 140, 1), (10, 260, 1), (9, 110, 1), (9, 170, 1), (9, 235, 1)]
d = [(10, 40, 1), (10, 170, 1), (10, 290, 1), (9, 75, 1), (9, 200, 0), (8, 95, 0), (8, 240, 0)]
def zoom(x, l):
    y = 145; s = ''
    s += f'<rect x="{x-100}" y="40" width="200" height="210" rx="8" fill="{N}"/>'
    for z, v in ((1, 10), (2, 9), (3, 8)):
        s += c(x, y, 30 * z, 'none', '#fff', 1.2)
    s += tx(x, 206, '9', 12, True, '#fff') + tx(x, 236, '8', 12, True, '#fff')
    for v, a, ok in l:
        r = 30 * (10 - v) + 15; a = math.radians(a)
        s += c(round(x + r * math.cos(a), 1), round(y - r * math.sin(a), 1), 7, O if ok else '#9aa3af', '#fff', 1.4)
    return s
f_ex = svg(660, 300, 'Deux cartons C50 : six coups à gauche, sept coups à droite ; les dix meilleurs, en orange, donnent 96 points',
    tx(330, 22, 'Les 10 meilleurs coups en orange, les 3 autres en gris', 14, True) + zoom(120, g) + zoom(350, d)
    + tx(120, 272, '6 coups : 3 × 10, 3 × 9') + tx(350, 272, '7 coups : 3 × 10, 2 × 9, 2 × 8')
    + tx(560, 110, '6 × 10 = 60', 16) + tx(560, 138, '4 × 9 = 36', 16) + f'<path d="M500 152H620" stroke="currentColor" stroke-width="1.5"/>'
    + tx(560, 186, '96', 30, True) + tx(560, 208, 'points sur 100', 12))

# 4. doublé, travers
f_db = svg(660, 230, 'Trois trous : un impact simple et rond, un doublé fait de deux ronds qui se chevauchent, une balle en travers au trou allongé',
    ''.join(f'<rect x="{x}" y="16" width="200" height="150" rx="10" fill="{N}"/>' for x in (10, 230, 450))
    + c(110, 91, 26, '#d9dde3', '#fff', 1)
    + c(318, 84, 26, '#d9dde3', '#fff', 1) + c(344, 98, 26, '#d9dde3', '#fff', 1)
    + c(318, 84, 26, 'none', O, 1.5, ' stroke-dasharray="4 3"') + c(344, 98, 26, 'none', O, 1.5, ' stroke-dasharray="4 3"')
    + '<rect x="506" y="71" width="88" height="40" rx="17" fill="#d9dde3" stroke="#fff" transform="rotate(-18 550 91)"/>'
    + tx(110, 190, 'Un impact', 14, True) + tx(110, 210, 'un seul bord rond', 12)
    + tx(330, 190, 'Un doublé', 14, True) + tx(330, 210, 'deux arrondis : deux coups', 12)
    + tx(550, 190, 'Un travers', 14, True) + tx(550, 210, 'trou allongé : un seul coup', 12))

# 5. marquage
def et(x, y, t, a): return tx(x, y, t, 13, True, a=a)
f_mq = svg(660, 250, 'Marquage du carton : numéro de série en haut à gauche, de poste en haut à droite, de tireur en bas à gauche, d’épreuve en bas à droite',
    '<rect x="220" y="15" width="220" height="220" rx="4" fill="#fff" stroke="#1b2430"/>' + cible(330, 125, 8.6, 5, False)
    + ''.join(c(x, y, 9, O) + tx(x, y + 4, n, 11, True, '#fff') for x, y, n in ((236, 31, 1), (424, 31, 2), (236, 219, 3), (424, 219, 4)))
    + et(205, 36, '1 · N° de série', 'end') + et(455, 36, '2 · N° de poste', 'start')
    + et(205, 224, '3 · N° de tireur', 'end') + et(455, 224, '4 · N° de l’épreuve', 'start'))

S = [
 ('cp-cibles', 'C50 et C200', 'Les deux cibles',
  '<ul class="check"><li><b>C50</b> : la cible pistolet ISSF à 50 m. Deux cartons côte à côte, 7 coups au plus sur l’un et 6 sur l’autre.</li>'
  '<li><b>C200</b> : la cible militaire française à 200 m, pour les mousquets (Miquelet, Tanegashima, Hizadai). Un seul carton pour les 13 coups.</li></ul>'
  + fig(f_cibles, 'Le 10 de la C200 est plus large que celui de la C50.')),
 ('cp-cordon', 'La règle', 'Le centre de l’impact décide',
  '<p>Le <b>cordon</b> est le trait qui sépare deux zones. Le coup prend la valeur supérieure si le <b>centre de l’impact</b> touche le cordon. C’est le <b>bord extérieur</b> du cordon qui fait la limite.</p>'
  + fig(f_cordon, 'À droite, le trou mord sur le cordon, mais son centre est dans la zone 8 : le coup vaut 8.')
  + '<div class="enc"><p class="enc-t">À retenir</p><p>C’est une vraie différence avec le tir ISSF sur carton, où il suffit que le bord du trou touche le cordon. Aux armes anciennes, les balles sont grosses : c’est le centre qui compte.</p></div>'),
 ('cp-jauge', 'Dans le doute', 'La jauge',
  '<p>L’œil se trompe facilement : les bords du trou sont déchirés. Dès qu’un impact est proche d’un cordon, on le jauge.</p>'
  '<ul class="check"><li><b>Au premier comptage</b>, seules les jauges qui se <b>posent sur le carton</b> sont admises : rien n’entre dans le trou.</li>'
  '<li><b>La jauge pénétrante</b>, qui entre dans le trou, est réservée au comité d’arbitrage, une seule fois par impact.</li>'
  '<li><b>Le transparent</b> porte les cercles de la cible : il aide à évaluer un coup et à départager deux tireurs.</li>'
  '<li><b>Le compte-fils</b>, une petite loupe, montre les détails du trou, surtout pour chercher les doublés.</li></ul>'),
 ('cp-doubles', 'Regarder de près', 'Les doublés et les travers',
  '<p>Deux balles passées presque au même endroit laissent un seul grand trou. À l’inverse, une balle oblongue arrivée de travers laisse un trou allongé qui ressemble à un doublé.</p>'
  + fig(f_db, 'Schémas simplifiés : sur un vrai carton, les bords sont déchirés.')
  + '<p>Le réflexe : compter d’abord les impacts des deux cartons. S’il en manque sur les 13, on cherche un doublé au compte-fils.</p>'),
 ('cp-total', 'Le score', 'Les 10 meilleurs coups',
  '<p>On tire 13 coups, on garde les 10 meilleurs : 100 points au plus.</p>'
  + fig(f_ex, 'Six 10 et cinq 9 au total : on garde les six 10 et quatre 9.')
  + '<div class="tbl-wrap"><table><thead><tr><th>Cas</th><th>Ce que l’on fait</th></tr></thead><tbody>'
  '<tr><td>Plus de 7 coups sur un des deux cartons C50</td><td>Les meilleurs coups en trop sont comptés manqués.</td></tr>'
  '<tr><td>Plus de 13 coups</td><td>On retire les coups de plus haute valeur ; les 13 plus bas restent.</td></tr>'
  '<tr><td>Coup tiré sur la cible d’un autre</td><td>Manqué pour celui qui l’a tiré. Il le signale tout de suite à l’arbitre.</td></tr>'
  '<tr><td>Tir croisé, impossible de savoir quel impact est en trop</td><td>L’impact le plus éloigné du centre est annulé.</td></tr>'
  '<tr><td>Égalité</td><td>On compare le nombre de 10, puis de 9, et ainsi de suite. Si tout est égal, celui qui a le coup le plus éloigné du centre perd.</td></tr></tbody></table></div>'
  '<p>Pas d’accord avec un résultat ? La réclamation se fait par écrit auprès de l’arbitre, dans l’heure qui suit l’affichage.</p>'),
 ('cp-marquage', 'Avant le tir', 'Le marquage des cartons',
  '<p>Quatre numéros identifient chaque carton. Ni le nom ni la nationalité du tireur n’y figurent.</p>'
  + fig(f_mq, 'Pour la C50, les quatre numéros encadrent la paire de cartons.')),
 ('cp-plateaux', 'Au fusil', 'Aux plateaux',
  '<p>C’est plus simple : l’arbitre annonce chaque plateau. Touché, il est noté <b>X</b> ; manqué, <b>O</b>.</p>'),
 ('cp-suite', 'S’entraîner', 'À lire aussi',
  '<div class="links"><a href="carnet-de-match.html"><b>Le carnet de match</b><small>Il calcule les 10 meilleurs et vérifie les cartons</small></a>'
  '<a href="epreuves.html"><b>Les épreuves</b><small>Quelle cible pour quelle épreuve</small></a>'
  '<a href="epreuves.html#ep-textes"><b>Les textes officiels</b><small>Le règlement fait foi en cas de doute</small></a></div>'),
]
def corps():
    s = (f'<div class="theme-head"><img class="th-illus" src="img/picto-mlaic.webp" alt="" width="256" height="256"><a class="back" href="epreuves.html">← Retour</a><div class="kicker">Les épreuves</div><h1>{TITRE}</h1>\n'
         f'<p class="maj" style="font-size:.85rem;color:var(--mut,#5a6676);margin:.2rem 0 .6rem"><time datetime="{D}">Mis à jour le {DT}</time></p>\n'
         '<p class="lead">Lire un carton C50 ou C200, jauger un impact douteux et trouver le bon total.</p></div>\n'
         '<nav class="somm" aria-label="Sommaire"><p class="somm-t">Sommaire</p><ul>'
         + ''.join(f'<li><a href="#{i}">{h}</a><span> — {k}</span></li>' for i, k, h, _ in S) + '</ul></nav>\n')
    for n, (i, k, h, b) in enumerate(S):
        s += f'<section id="{i}"' + (' class="first"' if n == 0 else '') + f'><div class="kicker">{k}</div><h2>{h}</h2>\n{b}</section>\n'
    return s
if __name__ == '__main__':
    t = open('epreuves.html', encoding='utf-8').read()
    vt = re.search(r'<title>(.*?) – MLAIC', t).group(1); vd = re.search(r'name="description" content="(.*?)"', t).group(1)
    a = t.index('<div class="theme-head">'); z = t.index('<p class="haut-page"')
    tete = t[:a].replace(vd, DESC).replace(vt + ' – MLAIC', TITRE + ' – MLAIC').replace('mlaic.montirsportif.com/epreuves.html', 'mlaic.montirsportif.com/comptage-des-points.html')
    if '.enc{' not in tete:
        tete = tete.replace('<style>', '<style>\n.enc{border-left:6px solid var(--acc);background:var(--bg2,#F4F5F7);border-radius:8px;padding:.7rem 1rem;margin:1rem 0;max-width:820px}.enc-t{font-weight:700;margin:0 0 .3rem}.enc p:last-child{margin-bottom:0}', 1)
    open('comptage-des-points.html', 'w', encoding='utf-8').write(tete + corps() + t[z:])
