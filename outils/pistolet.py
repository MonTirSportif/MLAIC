"""Le pistolet à percussion dessiné du site MLAIC (picto, icônes, visuel « en construction")."""
# Pistolet à percussion (silhouette), boîte 0 0 120 64, canon vers la droite
BOIS = "M47 23 L102 23 L102 27.5 L50 29.5 Z"
CANON = "M40 14 L114 14 L114 23 L40 23 Z"
BOUCHE = "M112 12.5 L117 12.5 L117 24.5 L112 24.5 Z"
CROSSE = "M47 12 L47 30 C47 33 44 35 41 38 C36 43 33 50 33 58 C33 61 31 63 28 63 L19 63 C16 63 14.5 61 15 58 C16 46 20 36 28 26 C32 21 35 16 39 12 Z"
CHIEN = "M42 14 C41.5 9.5 39.5 6.5 36.5 4.8 C34.6 3.8 34.8 1.2 37 1.2 C41.5 1.4 45.5 5.5 46.5 10 L46.5 14 Z"
PONTET = "M41 31 C39 42 51 44 55 30"
DETENTE = "M47.5 29.5 C48.5 34 47 37 45 38.5"
BAGUETTE = "M56 31.5 L106 31.5"
def svg(col='#6B7A2A', bois='#6B7A2A', trait=3, x=0, y=0, s=1):
    return ('<g transform="translate(%g %g) scale(%g)">' % (x, y, s) +
      f'<path d="{CROSSE}" fill="{bois}"/><path d="{BOIS}" fill="{bois}"/>'
      f'<path d="{CANON}" fill="{col}"/><path d="{BOUCHE}" fill="{col}"/><path d="{CHIEN}" fill="{col}"/>'
      f'<path d="{PONTET}" fill="none" stroke="{col}" stroke-width="{trait}" stroke-linecap="round"/>'
      f'<path d="{DETENTE}" fill="none" stroke="{col}" stroke-width="{trait*0.9}" stroke-linecap="round"/>'
      f'<path d="{BAGUETTE}" fill="none" stroke="{col}" stroke-width="{trait*0.8}" stroke-linecap="round"/></g>')
