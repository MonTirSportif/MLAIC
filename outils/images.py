"""Images du site MLAIC (armes anciennes) : picto, favicon, icônes d'application, image de partage.
Usage : python3 outils/images.py <dossier du site>
Nécessite cairosvg, fonttools, brotli et Pillow. Le pistolet est dessiné dans outils/pistolet.py."""
import os, subprocess, sys
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pistolet

OUT = sys.argv[1]
TMP = os.environ.get('TMP', '/tmp')
fd = os.path.expanduser('~/.fonts'); os.makedirs(fd, exist_ok=True)
for n in ['barlow-condensed-latin-700-normal', 'inter-latin-500-normal']:
    f = TTFont(OUT + '/fonts/' + n + '.woff2'); f.flavor = None; f.save(fd + '/' + n + '.ttf')
subprocess.run(['fc-cache', '-f'], check=False)
import cairosvg
from PIL import Image

NAVY = '#1B3D8F'
ACC = '#6B7A2A'       # couleur d'identité du site MLAIC (vert bronze)
ACCF = '#556B2F'      # variante foncée (textes)
METAL = '#2B2F36'


def png(svg, path, w, h):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=w, output_height=h)


def picto_svg(fond=None):
    """Cercle ouvert (comme les pictos des autres sites) et pistolet à percussion."""
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
    if fond: s += '<rect width="100" height="100" fill="%s"/>' % fond
    s += '<path d="M71.5 12.8 A43 43 0 1 1 41 7.9" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % NAVY
    s += pistolet.svg(col=METAL, bois=ACC, trait=3, x=11, y=27, s=0.67)
    s += '<circle cx="76" cy="73" r="5.5" fill="%s"/><circle cx="74.3" cy="71.3" r="1.6" fill="#fff" opacity=".6"/>' % METAL
    return s + '</svg>'


os.makedirs(OUT + '/img/app', exist_ok=True); os.makedirs(OUT + '/img/partage', exist_ok=True)
open(OUT + '/img/favicon-mlaic.svg', 'w').write(picto_svg())
png(picto_svg(), OUT + '/img/picto-mlaic.png', 256, 256)
Image.open(OUT + '/img/picto-mlaic.png').save(OUT + '/img/picto-mlaic.webp', quality=90)
png(picto_svg(), OUT + '/img/favicon-mlaic.png', 96, 96)


def app_svg(maskable=False):
    k = 0.8 if maskable else 1.0
    cy = 45 if maskable else 43; r = 27 * k
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="%s"/>' % ACCF
    s += '<circle cx="50" cy="%g" r="%g" fill="#fff"/>' % (cy, r)
    sc = 0.42 * k
    s += pistolet.svg(col=METAL, bois=ACC, trait=3, x=50 - 60 * sc, y=cy - 34 * sc, s=sc)
    s += ('<text x="50" y="%g" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" '
          'font-size="%g" fill="#fff">MLAIC</text>' % (cy + r + 13 * k, 11 * k))
    return s + '</svg>'


png(app_svg(), OUT + '/img/app/icone-192.png', 192, 192)
png(app_svg(), OUT + '/img/app/icone-512.png', 512, 512)
png(app_svg(True), OUT + '/img/app/icone-maskable-512.png', 512, 512)
png(app_svg(), OUT + '/img/app/apple-touch-icon.png', 180, 180)


def partage(path, kicker, lignes):
    import base64
    logo = base64.b64encode(open(OUT + '/img/logo.png', 'rb').read()).decode()
    s = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 630">'
         '<rect width="1200" height="630" fill="#E9ECF0"/><rect width="28" height="630" fill="%s"/>'
         '<rect x="80" y="70" width="1050" height="490" rx="36" fill="#fff"/>' % ACC)
    s += '<image x="130" y="105" width="180" height="115" xlink:href="data:image/png;base64,%s"/>' % logo
    s += '<svg x="880" y="95" width="200" height="200" viewBox="0 0 100 100">' + picto_svg()[picto_svg().find('>') + 1:]
    s += '<text x="130" y="300" font-family="Inter" font-weight="500" font-size="27" fill="%s">%s</text>' % (ACCF, kicker)
    for i, l in enumerate(lignes):
        s += '<text x="130" y="%d" font-family="Barlow Condensed" font-weight="700" font-size="78" fill="#1B2430">%s</text>' % (390 + i * 82, l)
    s += '<text x="1075" y="530" text-anchor="end" font-family="Inter" font-size="27" fill="#5A6676">mlaic.montirsportif.com</text></svg>'
    png(s, TMP + '/partage.png', 1200, 630)
    Image.open(TMP + '/partage.png').convert('RGB').save(path, quality=88)


partage(OUT + '/img/partage/index.jpg', 'MLAIC · ARMES ANCIENNES · MONTIRSPORTIF', ['Le tir aux armes anciennes'])
for lg, k, ti in [('en', 'MUZZLE-LOADING', 'Muzzle-loading shooting'), ('de', 'VORDERLADER', 'Das Vorderladerschießen'), ('es', 'AVANCARGA', 'El tiro de avancarga'),
                  ('it', 'AVANCARICA', 'Il tiro ad avancarica'), ('pt', 'ANTECARGA', 'O tiro de antecarga')]:
    partage(OUT + '/img/partage/index-%s.jpg' % lg, 'MLAIC · %s · MONTIRSPORTIF' % k, [ti])
