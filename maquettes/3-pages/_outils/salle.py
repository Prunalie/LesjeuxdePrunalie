"""La salle des potions, dessinée en vraie perspective (deux murs qui se rejoignent dans l'angle).

Tout est placé dans un petit repère 3D puis projeté :
  u = distance à l'angle le long du mur de gauche (fenêtre, plan de travail), en venant vers nous
  v = distance à l'angle le long du mur de droite (étagères, cheminée), en venant vers nous
  h = hauteur au-dessus du sol (plafond à 830)

Ce script écrit le dessin source  svg/salle-potions-source.svg ; rendre-salle.js en fait l'image
objets/salle-potions.webp affichée dans la page (les filtres de texture sont trop lourds pour un téléphone).
    python3 _outils/salle.py && node _outils/rendre-salle.js
"""
import math
import random
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
L_, H_ = 756, 1344
TRAIT = '#1C1220'
_id = [0]


def uid(p='i'):
    _id[0] += 1
    return f'{p}{_id[0]}'


# ------------------------------------------------------------------ perspective
def P(u, v, h):
    x = -6 - .636 * u + .772 * v
    z = 1541 - .772 * u - .636 * v
    return 378 + 1541 * x / z, 622 + 1541 * (420 - h) / z


def ech(u, v):
    return 1541 / (1541 - .772 * u - .636 * v)


def pts(l):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in l)


def poly(l, fill, extra=''):
    return f'<polygon points="{pts(l)}" fill="{fill}" {extra}/>'


def poly3(l, fill, extra=''):
    return poly([P(*p) for p in l], fill, extra)


def lisse(l, ferme=True, t=.5):
    """Courbe lisse (Catmull-Rom) qui passe par tous les points."""
    n = len(l)
    d = f'M{l[0][0]:.1f} {l[0][1]:.1f}'
    for i in range(n if ferme else n - 1):
        p0 = l[(i - 1) % n] if ferme or i else l[0]
        p1, p2 = l[i], l[(i + 1) % n]
        p3 = l[(i + 2) % n] if ferme or i + 2 < n else l[-1]
        d += (f'C{p1[0] + (p2[0] - p0[0]) * t / 3:.1f} {p1[1] + (p2[1] - p0[1]) * t / 3:.1f} '
              f'{p2[0] - (p3[0] - p1[0]) * t / 3:.1f} {p2[1] - (p3[1] - p1[1]) * t / 3:.1f} {p2[0]:.1f} {p2[1]:.1f}')
    return d + ('Z' if ferme else '')


# ------------------------------------------------------------------ couleurs
def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def hexa(t):
    return '#' + ''.join(f'{max(0, min(255, round(x))):02x}' for x in t)


def mix(a, b, f):
    return hexa(x + (y - x) * f for x, y in zip(rgb(a), rgb(b)))


def ton(c, f):
    """f < 1 : plus sombre ; f > 1 : plus clair."""
    return mix(c, '#000000', 1 - f) if f <= 1 else mix(c, '#ffffff', f - 1)


# ------------------------------------------------------------------ matières
def pierre(coins, fill, r):
    """Une pierre : quadrilatère un peu irrégulier, angles arrondis, dessus clair et bas sombre."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = coins
    m = .12
    def e(a, b, f):
        return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
    c = coins
    l = []
    for i in range(4):
        a, b = c[i], c[(i + 1) % 4]
        for f in (m, .5, 1 - m):
            x, y = e(a, b, f)
            l.append((x + r.uniform(-1, 1), y + r.uniform(-1, 1)))
    d = lisse(l, t=.9)
    s = f'<path d="{d}" fill="{fill}" stroke="{ton(fill, .42)}" stroke-width="1.3"/>'
    # nuances peintes sur la pierre
    cx, cy = sum(p[0] for p in c) / 4, sum(p[1] for p in c) / 4
    w, h = abs(x1 - x0) / 2, abs(y3 - y0) / 2
    s += (f'<ellipse cx="{cx + r.uniform(-.3, .3) * w:.1f}" cy="{cy - h * .35:.1f}" rx="{w * .62:.1f}" ry="{h * .4:.1f}" fill="{ton(fill, 1.22)}" opacity=".5"/>'
          f'<ellipse cx="{cx + r.uniform(-.3, .3) * w:.1f}" cy="{cy + h * .6:.1f}" rx="{w * .7:.1f}" ry="{h * .3:.1f}" fill="{ton(fill, .6)}" opacity=".4"/>')
    if r.random() < .3:
        s += f'<path d="M{cx - w * .4:.1f} {cy + r.uniform(-.3, .3) * h:.1f} q{w * .3:.1f} {r.uniform(-4, 4):.1f} {w * .6:.1f} {r.uniform(-5, 5):.1f}" stroke="{ton(fill, .5)}" stroke-width=".9" fill="none" opacity=".6"/>'
    return s


def mur_pierres(f, a0, a1, h0, h1, couleurs, r, rang=(42, 56), larg=(62, 116), joint=1.5):
    """Assises de pierres sur une surface : f(a, h) donne le point à l'écran."""
    s = []
    h = h0
    while h < h1:
        dh = min(r.uniform(*rang), h1 - h)
        if h1 - h - dh < 14:
            dh = h1 - h
        a = a0 - r.uniform(0, larg[0])
        while a < a1:
            da = r.uniform(*larg)
            x0, x1 = max(a, a0), min(a + da, a1)
            if x1 - x0 > 9:
                j = joint
                q = [f(x0 + j, h + dh - j), f(x1 - j, h + dh - j), f(x1 - j, h + j), f(x0 + j, h + j)]
                s.append(pierre(q, ton(r.choice(couleurs), r.uniform(.86, 1.1)), r))
            a += da
        h += dh
    return ''.join(s)


def bois(f, fill, r, n=12, bord=True, noeud=.25, force=1.0):
    """Une planche : f(s, t) → écran, s le long du fil du bois (0..1), t en travers (0..1)."""
    c = [f(0, 0), f(1, 0), f(1, 1), f(0, 1)]
    s = [poly(c, fill)]
    for k in range(n):
        t0 = (k + r.uniform(.1, .9)) / n
        am = r.uniform(.2, .9) / n
        ph = r.uniform(0, 6.28)
        l = [f(q / 7, min(.98, max(.02, t0 + am * math.sin(ph + q * 1.1)))) for q in range(8)]
        sombre = r.random() < .68
        s.append(f'<path d="{lisse(l, False)}" fill="none" stroke="{ton(fill, .5) if sombre else ton(fill, 1.35)}" '
                 f'stroke-width="{r.uniform(.5, 1.5):.1f}" opacity="{r.uniform(.22, .6) * force:.2f}"/>')
    if r.random() < noeud:
        a, b = r.uniform(.2, .8), r.uniform(.35, .65)
        x, y = f(a, b)
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4.5" ry="2.4" fill="{ton(fill, .45)}" opacity=".7"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="4.4" fill="none" stroke="{ton(fill, .5)}" stroke-width=".8" opacity=".6"/>')
    if bord:
        s.append(poly(c, 'none', f'stroke="{TRAIT}" stroke-width="1.5" stroke-linejoin="round" opacity=".85"'))
        s.append(f'<path d="M{c[0][0]:.1f} {c[0][1] + 1.4:.1f} L{c[1][0]:.1f} {c[1][1] + 1.4:.1f}" stroke="{ton(fill, 1.45)}" stroke-width="1.2" opacity=".55"/>')
    return ''.join(s)


def plan_v(v, u0, u1, h1, h0):
    """Rectangle posé sur un plan parallèle au mur de gauche. s de gauche à droite à l'écran."""
    return lambda s, t: P(u0 + (u1 - u0) * s, v, h1 + (h0 - h1) * t)


def plan_u(u, v0, v1, h1, h0):
    return lambda s, t: P(u, v0 + (v1 - v0) * s, h1 + (h0 - h1) * t)


def dessus(h, u0, u1, v0, v1, long='u'):
    if long == 'u':
        return lambda s, t: P(u0 + (u1 - u0) * s, v0 + (v1 - v0) * t, h)
    return lambda s, t: P(u0 + (u1 - u0) * t, v0 + (v1 - v0) * s, h)


def debout(f):
    """Tourne une planche : le fil du bois devient vertical."""
    return lambda s, t: f(t, s)


# ------------------------------------------------------------------ verrerie
PROFILS = {
    'rond': [(0, .17), (.03, .27), (.12, .37), (.27, .42), (.42, .36), (.54, .19), (.62, .1), (.88, .085), (.92, .13), (.97, .13)],
    'poire': [(0, .2), (.04, .27), (.2, .33), (.4, .27), (.58, .13), (.7, .085), (.9, .08), (.93, .12), (.97, .12)],
    'cyl': [(0, .19), (.03, .25), (.3, .255), (.6, .25), (.69, .21), (.76, .11), (.9, .1), (.93, .14), (.97, .14)],
    'haut': [(0, .14), (.03, .18), (.3, .185), (.5, .18), (.62, .12), (.7, .07), (.9, .065), (.93, .1), (.97, .1)],
    'bocal': [(0, .25), (.04, .31), (.4, .315), (.76, .31), (.84, .25), (.9, .25), (.93, .28), (.97, .28)],
    'erl': [(0, .35), (.05, .4), (.2, .33), (.52, .13), (.64, .09), (.9, .085), (.93, .13), (.97, .13)],
}


def larg_profil(p, t):
    """Demi-largeur du verre à la hauteur t, par une courbe continue (Hermite) entre les points du profil."""
    n = len(p)
    def pente(i):
        if i in (0, n - 1):
            return 0
        (a, wa), (_, _w), (b, wb) = p[i - 1], p[i], p[i + 1]
        return (wb - wa) / (b - a)
    for i in range(n - 1):
        (a, wa), (b, wb) = p[i], p[i + 1]
        if a <= t <= b:
            d = b - a
            f = (t - a) / d
            return ((2 * f ** 3 - 3 * f ** 2 + 1) * wa + (f ** 3 - 2 * f ** 2 + f) * d * pente(i)
                    + (-2 * f ** 3 + 3 * f ** 2) * wb + (f ** 3 - f ** 2) * d * pente(i + 1))
    return p[-1][1]


def fiole(x, y, h, forme, coul, niveau=.45, etiq=False, lueur=0, bouchon=True, herbes=False, verre='#BFD0E0'):
    """Une fiole de verre posée en (x, y) : liquide lumineux, reflets, bouchon de liège."""
    p = PROFILS[forme]
    n = 44
    def bord(t0, t1):
        l = [(t0 + (t1 - t0) * k / n) for k in range(n + 1)]
        g = [(x - larg_profil(p, t) * h, y - t * h) for t in l]
        d = [(x + larg_profil(p, t) * h, y - t * h) for t in reversed(l)]
        return g + d
    corps = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in bord(0, .97)) + 'Z'
    s = []
    W = max(w for _, w in p) * h
    if lueur:
        i = uid('l')
        s.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="{coul}" stop-opacity="{lueur}"/><stop offset="1" stop-color="{coul}" stop-opacity="0"/></radialGradient>'
                 f'<circle cx="{x:.1f}" cy="{y - h * .3:.1f}" r="{h * 1.05:.1f}" fill="url(#{i})"/>')
    s.append(f'<ellipse cx="{x + 2:.1f}" cy="{y:.1f}" rx="{W * .95:.1f}" ry="{max(2, W * .16):.1f}" fill="#0A0610" opacity=".5"/>')
    s.append(f'<path d="{corps}" fill="{verre}" fill-opacity=".2"/>')
    if coul and niveau:
        liq = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in bord(.015, niveau)) + 'Z'
        i = uid('q')
        s.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x + W * .15:.1f}" cy="{y - h * niveau * .45:.1f}" r="{W * 1.25:.1f}"><stop offset="0" stop-color="{ton(coul, 1.5)}"/><stop offset=".45" stop-color="{coul}"/><stop offset="1" stop-color="{ton(coul, .42)}"/></radialGradient>'
                 f'<path d="{liq}" fill="url(#{i})" opacity=".95"/>')
        ws = larg_profil(p, niveau) * h
        s.append(f'<ellipse cx="{x:.1f}" cy="{y - h * niveau:.1f}" rx="{ws:.1f}" ry="{max(1.2, ws * .16):.1f}" fill="{ton(coul, 1.45)}" opacity=".9"/>')
        r = random.Random(int(x * 3 + y))
        for _ in range(4):
            s.append(f'<circle cx="{x + r.uniform(-.6, .6) * W:.1f}" cy="{y - h * niveau * r.uniform(.2, .85):.1f}" r="{r.uniform(.6, 1.7):.1f}" fill="#fff" opacity=".55"/>')
    if herbes:
        r = random.Random(int(x))
        for _ in range(9):
            a = x + r.uniform(-.7, .7) * W
            s.append(f'<path d="M{a:.1f} {y - 2:.1f} q{r.uniform(-6, 6):.1f} {-h * .3:.1f} {r.uniform(-5, 5):.1f} {-h * r.uniform(.4, .62):.1f}" stroke="{r.choice(("#6E8A5A", "#8A9A62", "#5A7048"))}" stroke-width="1.6" fill="none"/>')
    # reflets et contour
    s.append(f'<path d="M{x - W * .68:.1f} {y - h * .14:.1f} Q{x - W * .86:.1f} {y - h * .28:.1f} {x - W * .5:.1f} {y - h * .43:.1f}" stroke="#fff" stroke-width="{max(1.3, h * .035):.1f}" fill="none" stroke-linecap="round" opacity=".75"/>'
             f'<path d="M{x + W * .7:.1f} {y - h * .1:.1f} Q{x + W * .82:.1f} {y - h * .24:.1f} {x + W * .6:.1f} {y - h * .36:.1f}" stroke="#fff" stroke-width="1" fill="none" stroke-linecap="round" opacity=".4"/>'
             f'<path d="M{x - W * .12:.1f} {y - h * .66:.1f} V{y - h * .86:.1f}" stroke="#fff" stroke-width="1.1" opacity=".5"/>')
    if etiq:
        lw, lh = W * 1.05, h * .17
        yy = y - h * .3
        s.append(f'<path d="M{x - lw * .6:.1f} {yy - lh / 2:.1f} Q{x:.1f} {yy - lh / 2 + 2.5:.1f} {x + lw * .6:.1f} {yy - lh / 2:.1f} V{yy + lh / 2:.1f} Q{x:.1f} {yy + lh / 2 + 2.5:.1f} {x - lw * .6:.1f} {yy + lh / 2:.1f}Z" fill="#E9D7AE" stroke="#6E5230" stroke-width=".7"/>'
                 f'<path d="M{x - lw * .38:.1f} {yy:.1f} h{lw * .76:.1f} M{x - lw * .3:.1f} {yy + 3:.1f} h{lw * .5:.1f}" stroke="#8A6A40" stroke-width=".8" opacity=".8"/>')
    s.append(f'<path d="{corps}" fill="none" stroke="{TRAIT}" stroke-width="1.5" stroke-linejoin="round" opacity=".88"/>')
    if bouchon:
        wb = larg_profil(p, .95) * h * .82
        s.append(f'<path d="M{x - wb:.1f} {y - h * 1.06:.1f} h{wb * 2:.1f} l{-wb * .15:.1f} {h * .13:.1f} h{-wb * 1.7:.1f}Z" fill="#B98A56" stroke="{TRAIT}" stroke-width="1.2" stroke-linejoin="round"/>'
                 f'<path d="M{x - wb * .7:.1f} {y - h * 1.035:.1f} h{wb * .8:.1f}" stroke="#E6C08A" stroke-width="1.2" opacity=".8"/>')
    return ''.join(s)


def bougie(x, y, w, h, r):
    """Une bougie de cire qui a coulé, avec sa flamme et son halo."""
    i = uid('b')
    s = [f'<linearGradient id="{i}" x1="0" x2="1"><stop offset="0" stop-color="#FFF2CF"/><stop offset=".5" stop-color="#F0D8A6"/><stop offset="1" stop-color="#A88458"/></linearGradient>']
    b = [(x - w / 2, y), (x - w / 2 - 1.5, y - h * .4), (x - w / 2, y - h), (x - w * .1, y - h + 3), (x + w * .3, y - h - 1), (x + w / 2, y - h + 2),
         (x + w / 2 + 1, y - h * .5), (x + w / 2, y)]
    s.append(f'<path d="{lisse(b, t=.6)}" fill="url(#{i})" stroke="{TRAIT}" stroke-width="1.3"/>')
    for k in range(3):   # coulures
        a = x + r.uniform(-.45, .45) * w; lo = h * r.uniform(.25, .7)
        s.append(f'<path d="M{a:.1f} {y - h + 2:.1f} v{lo:.1f}" stroke="#FFF6DC" stroke-width="{r.uniform(2.4, 4):.1f}" stroke-linecap="round" opacity=".9"/>')
    s.append(f'<path d="M{x - w * .9:.1f} {y + 1:.1f} Q{x:.1f} {y - 6:.1f} {x + w * .9:.1f} {y + 1:.1f}Z" fill="#EBD3A2" stroke="{TRAIT}" stroke-width="1"/>')
    f = y - h
    s.append(f'<circle cx="{x}" cy="{f - 10:.1f}" r="46" fill="url(#g-bougie)"/><path d="M{x} {f:.1f} v-4" stroke="#3A2620" stroke-width="1.4"/>'
             f'<path d="M{x} {f - 1:.1f} C{x - 7} {f - 7:.1f} {x - 3} {f - 14:.1f} {x} {f - 24:.1f} C{x + 4} {f - 14:.1f} {x + 7} {f - 7:.1f} {x} {f - 1:.1f}Z" fill="#FFB545"/>'
             f'<path d="M{x} {f - 2:.1f} C{x - 4} {f - 6:.1f} {x - 2} {f - 11:.1f} {x} {f - 17:.1f} C{x + 2} {f - 11:.1f} {x + 4} {f - 6:.1f} {x} {f - 2:.1f}Z" fill="#FFF3C0"/>')
    return ''.join(s)


def bouquet(x, y, h, r, verts=('#5E7A48', '#74905A', '#48633A'), fleurs=None):
    """Bouquet d'herbes suspendu tête en bas, ficelé."""
    s = [f'<path d="M{x} {y - 9} V{y + 6}" stroke="#A8865A" stroke-width="1.6"/>']
    for _ in range(9):
        dx = r.uniform(-.24, .24) * h; lo = h * r.uniform(.72, 1)
        s.append(f'<path d="M{x} {y + 3} Q{x + dx * .3:.1f} {y + lo * .5:.1f} {x + dx:.1f} {y + lo:.1f}" stroke="#4A5E38" stroke-width="1.2" fill="none"/>')
        for q in range(6):
            f = .28 + q * .13
            px, py = x + dx * f * f + r.uniform(-2, 2), y + lo * f
            a = r.uniform(20, 70) * r.choice((-1, 1))
            c = r.choice(fleurs) if fleurs and q > 2 else r.choice(verts)
            s.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{h * .032:.1f}" ry="{h * .085:.1f}" transform="rotate({a:.0f} {px:.1f} {py:.1f})" fill="{c}" stroke="#1E2A18" stroke-width=".5"/>')
    s.append(f'<rect x="{x - 4}" y="{y + 4}" width="8" height="6" rx="2" fill="#B08A58" stroke="{TRAIT}" stroke-width=".8"/>')
    return ''.join(s)


def bocaux(x, y, w, h, coul):
    return fiole(x, y, h, 'bocal', coul, .62, etiq=False)


# ------------------------------------------------------------------ la scène
def scene():
    r = random.Random(11)
    o = []
    A = o.append

    # ---------- plafond : planches puis poutres
    A(f'<rect width="{L_}" height="{H_}" fill="#120B16"/>')
    A('<g filter="url(#bois)">')
    for k in range(12):
        u0 = k * 54
        v = r.uniform(140, 380)
        for a, b in ((-20, v), (v, 760)):
            if 1541 - .772 * (u0 + 54) - .636 * b < 500:
                b = 620
            A(bois(dessus(830, u0 + 54, u0, a, b, 'v'), ton('#5C4332', r.uniform(.9, 1.15)), r, 8, force=.9))
    A('</g>')
    def poutre_u(v0, v1, h0, u0, u1, c):
        s = '<g filter="url(#bois)">'
        s += bois(dessus(h0, u1, u0, v1, v0), ton(c, .62), r, 9)
        s += bois(plan_v(v1, u1, u0, 830, h0), c, r, 13)
        return s + '</g>'
    A(poly3([(600, 0, 830), (0, 0, 830), (0, 90, 830), (600, 90, 830)], '#000', 'opacity=".4" filter="url(#flou8)"'))
    A(poutre_u(490, 532, 782, 0, 560, '#644934'))
    A(poutre_u(214, 256, 782, 0, 640, '#644934'))

    # ---------- murs de pierre
    A(poly3([(560, 0, 0), (0, 0, 0), (0, 0, 830), (560, 0, 830)], '#3C3148'))
    A(poly3([(0, 0, 0), (0, 560, 0), (0, 560, 830), (0, 0, 830)], '#3A2F46'))
    gm = ('#5C4C6A', '#655474', '#524460', '#6C5A7A', '#584A62')
    A('<g filter="url(#pierre-g)">' + mur_pierres(lambda a, h: P(a, 0, h), 0, 560, 0, 800, gm, r) + '</g>')
    A('<g filter="url(#pierre-d)">' + mur_pierres(lambda a, h: P(0, a, h), 0, 330, 0, 800, [ton(c, .9) for c in gm], r, larg=(56, 104)) + '</g>')
    # l'angle et le haut des murs dans l'ombre
    A(poly3([(70, 0, 0), (0, 0, 0), (0, 0, 830), (70, 0, 830)], '#0A0612', 'opacity=".4" filter="url(#flou14)"'))
    A(poly3([(0, 0, 0), (0, 46, 0), (0, 46, 830), (0, 0, 830)], '#0A0612', 'opacity=".35" filter="url(#flou14)"'))
    # poutres posées en haut des deux murs
    A(poly3([(600, 0, 740), (0, 0, 740), (0, 0, 800), (600, 0, 800)], '#05030A', 'opacity=".6" filter="url(#flou14)"'))
    A(poly3([(0, 0, 740), (0, 420, 740), (0, 420, 800), (0, 0, 800)], '#05030A', 'opacity=".6" filter="url(#flou14)"'))
    A('<g filter="url(#bois)">' + bois(dessus(776, 0, 34, 0, 430, 'v'), '#38241A', r, 6) + bois(plan_u(34, 0, 430, 830, 776), '#5E4430', r, 13) + '</g>')
    A(poutre_u(0, 36, 776, 0, 620, '#664A35'))

    A(fenetre(r))
    A(etageres(r))
    A(rideaux(r))
    A(sol(r))
    A(plan_travail(r))
    A(cheminee(r))
    A(avant(r))
    A(lumieres())
    A(feu(r))
    A(chaudron(r))
    A(lueurs())
    return ''.join(o)


# ------------------------------------------------------------------ fenêtre
UC, RU, HB, HS = 267.5, 92.5, 290, 628        # centre, demi-largeur, bas, naissance de l'arc


def contour(v, marge=0, n=22, bas=HB):
    l = [P(UC + RU + marge, v, bas), P(UC + RU + marge, v, HS)]
    for k in range(1, n):
        a = math.pi * k / n
        l.append(P(UC + (RU + marge) * math.cos(a), v, HS + (RU + marge) * math.sin(a)))
    return l + [P(UC - RU - marge, v, HS), P(UC - RU - marge, v, bas)]


def fenetre(r):
    s = []
    # claveaux et pierres d'encadrement
    s.append('<g filter="url(#pierre-g)">')
    s.append(poly(contour(0, 40, bas=HB - 6), '#3C3148'))
    n = 11
    cs = ('#77688A', '#81729A', '#6C5E7E', '#857796')
    for k in range(n):
        a0, a1 = math.pi * k / n + .02, math.pi * (k + 1) / n - .02
        q = [P(UC + ra * math.cos(a), 0, HS + ra * math.sin(a)) for ra, a in ((RU + 38, a1), (RU + 38, a0), (RU + 3, a0), (RU + 3, a1))]
        s.append(pierre(q, r.choice(cs), r))
    for cote in (1, -1):
        h = HB
        while h < HS - 6:
            dh = min(r.uniform(44, 62), HS - h)
            e = r.choice((26, 40))
            u0, u1 = UC + cote * (RU + 3), UC + cote * (RU + e)
            a, b = max(u0, u1), min(u0, u1)
            s.append(pierre([P(a, 0, h + dh - 2), P(b, 0, h + dh - 2), P(b, 0, h + 2), P(a, 0, h + 2)], r.choice(cs), r))
            h += dh
    s.append('</g>')
    av, ar = contour(0), contour(-34)
    c0 = uid('c')
    s.append(f'<clipPath id="{c0}"><polygon points="{pts(av)}"/></clipPath><g clip-path="url(#{c0})">')
    s.append(poly(av, '#1A1426'))
    # la nuit dehors
    s.append('<rect x="60" y="250" width="230" height="540" fill="url(#g-nuit)"/>')
    s.append('<g filter="url(#flou8)" opacity=".5"><ellipse cx="130" cy="470" rx="80" ry="14" fill="#6A86C0"/><ellipse cx="220" cy="520" rx="70" ry="12" fill="#5A76B0"/><ellipse cx="150" cy="610" rx="90" ry="20" fill="#5E7CB4"/></g>')
    for _ in range(60):
        x, y = r.uniform(90, 255), r.uniform(280, 600)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.choice((.6, .8, .8, 1.1, 1.5))}" fill="#F4F6FF" opacity="{r.uniform(.4, 1):.2f}"/>')
    s.append('<circle cx="196" cy="368" r="62" fill="url(#g-lune)"/>'
             '<path d="M190 347 A22 22 0 1 0 212 381 A19 19 0 0 1 190 347Z" fill="#FFF6D8"/>')
    def sapin(x, y, h, c):
        l = [(x, y - h)]
        d = []
        for k in range(1, 8):
            w = h * .3 * k / 7
            yy = y - h + h * k / 7
            d.append((w, yy))
        for w, yy in d:
            l += [(x + w, yy), (x + w * .55, yy - h * .015)]
        b = [(x - (xx - x), yy) for xx, yy in l[1:]]
        return poly(l + b[::-1], c)
    s.append('<g filter="url(#flou2)">')
    for x, h in ((92, 120), (118, 150), (150, 110), (182, 130), (214, 160), (244, 140)):
        s.append(sapin(x, 730, h, '#33507A'))
    s.append('</g><rect x="60" y="640" width="230" height="140" fill="url(#g-brume)"/>')
    for x, h in ((104, 190), (136, 120), (228, 170), (204, 100), (254, 130)):
        s.append(sapin(x, 790, h, '#16263C'))
    # rayons de lune
    s.append('<g filter="url(#flou8)" opacity=".28"><polygon points="196,360 90,640 140,660" fill="#CFE0FF"/><polygon points="200,360 160,700 210,700" fill="#CFE0FF"/><polygon points="206,362 236,700 270,690" fill="#CFE0FF"/></g>')
    # menuiserie
    def barre(a, b, w, c='#5E3E28'):
        (x0, y0), (x1, y1) = a, b
        return (f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{TRAIT}" stroke-width="{w + 2.4}"/><path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="{w}"/>'
                f'<path d="M{x0 - w * .25:.1f} {y0 - w * .25:.1f} L{x1 - w * .25:.1f} {y1 - w * .25:.1f}" stroke="{ton(c, 1.35)}" stroke-width="{w * .22:.1f}" opacity=".8"/>')
    for h in (384, 482, 580):
        s.append(barre(P(UC + RU, -34, h), P(UC - RU, -34, h), 7))
    s.append(barre(P(UC, -34, HB), P(UC, -34, HS + RU), 9))
    l = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in ar)
    s.append(f'<path d="{l}" fill="none" stroke="{TRAIT}" stroke-width="21"/><path d="{l}" fill="none" stroke="#5E3E28" stroke-width="18"/><path d="{l}" fill="none" stroke="#8A6040" stroke-width="3" opacity=".7"/>')
    # épaisseur du mur (l'embrasure, visible à droite et en haut)
    s.append('<g filter="url(#pierre-g)">')
    n = len(av)
    for i in range(n - 1):
        clair = 1.25 if i > n * .55 else .7
        s.append(poly([av[i], av[i + 1], ar[i + 1], ar[i]], ton('#5A5070', clair)))
    h = HB
    while h < HS:
        dh = min(r.uniform(34, 50), HS - h)
        s.append(pierre([P(UC - RU, -33, h + dh - 1), P(UC - RU, 0, h + dh - 1), P(UC - RU, 0, h + 2), P(UC - RU, -33, h + 2)], ton('#8C93B4', r.uniform(.85, 1.1)), r))
        h += dh
    s.append('</g>')
    # reflets de vitre
    s.append('<g opacity=".13" fill="#E6F0FF"><polygon points="112,470 150,400 168,400 112,506"/><polygon points="182,610 232,520 244,524 190,626"/></g></g>')
    s.append('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in av) + f'" fill="none" stroke="{TRAIT}" stroke-width="1.8"/>')
    # appui en bois
    s.append(poly3([(392, 0, 276), (150, 0, 276), (150, 30, 250), (392, 30, 250)], '#05030A', 'opacity=".55" filter="url(#flou8)"'))
    s.append('<g filter="url(#bois)">' + bois(dessus(296, 392, 152, -20, 34), '#8A6040', r, 9) + bois(plan_v(34, 392, 152, 296, 278), '#6E482E', r, 8)
             + bois(plan_u(392, 34, 0, 296, 278), '#4A2E1E', r, 3) + '</g>')
    return ''.join(s)


# ------------------------------------------------------------------ rideaux
def drape(niveaux, plis, coul, r):
    """Un rideau : niveaux = [(y, gauche, droite)], drapé en plis arrondis ombrés."""
    ys = [n[0] for n in niveaux]
    y0, y1 = ys[0], ys[-1]
    pas = 28
    def lr(y):
        for (a, l0, r0), (b, l1, r1) in zip(niveaux, niveaux[1:]):
            if a <= y <= b:
                f = (y - a) / (b - a); f = f * f * (3 - 2 * f)
                return l0 + (l1 - l0) * f, r0 + (r1 - r0) * f
        return niveaux[-1][1:]
    bandes = plis * 14
    ph = [r.uniform(-.25, .25) for _ in range(plis + 1)]
    s = []
    for b in range(bandes):
        f0, f1 = b / bandes, (b + 1.35) / bandes
        k = f0 * plis
        i = int(k)
        c = .5 + .5 * math.cos((k - i) * 2 * math.pi + math.pi + ph[i])
        lum = .45 + .68 * c ** .9 + .1 * math.sin(i * 2.3)
        g, d = [], []
        for q in range(pas + 1):
            y = y0 + (y1 - y0) * q / pas
            l, rr = lr(y)
            on = math.sin(q / pas * 5 + ph[i] * 9) * .02 * math.sin(math.pi * f0)
            g.append((l + (rr - l) * min(1, f0 + on), y)); d.append((l + (rr - l) * min(1.0, f1 + on), y))
        s.append(poly(g + d[::-1], ton(coul, lum)))
    l = [(lr(y0 + (y1 - y0) * q / pas)[0], y0 + (y1 - y0) * q / pas) for q in range(pas + 1)]
    e = [(lr(y0 + (y1 - y0) * q / pas)[1], y0 + (y1 - y0) * q / pas) for q in range(pas + 1)]
    s.append(poly(l + e[::-1], 'none', f'stroke="{TRAIT}" stroke-width="2" stroke-linejoin="round"'))
    return ''.join(s)


def rideaux(r):
    s = []
    # ombre des rideaux sur le mur
    s.append('<path d="M44 200 H140 L96 600 L104 850 H40Z M276 250 H350 L344 600 L352 822 H300Z" fill="#05030A" opacity=".5" filter="url(#flou8)"/>')
    a, b = P(456, 24, 757), P(66, 24, 757)
    s.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{TRAIT}" stroke-width="10" stroke-linecap="round"/><path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#7A5232" stroke-width="7" stroke-linecap="round"/><path d="M{a[0]:.0f} {a[1] - 2:.0f} L{b[0]:.0f} {b[1] - 2:.0f}" stroke="#C08A58" stroke-width="1.6" opacity=".7"/>')
    for x, y in (a, b):
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#8A5E38" stroke="{TRAIT}" stroke-width="1.8"/><circle cx="{x - 3:.0f}" cy="{y - 3:.0f}" r="3" fill="#E0AE74" opacity=".8"/>')
    def y_tringle(x):
        return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
    s.append('<g filter="url(#tissu)">')
    s.append(drape([(178, 33, 131), (320, 32, 126), (470, 28, 104), (590, 24, 70), (640, 23, 74), (740, 21, 84), (842, 19, 88)], 4, '#741B2C', r))
    s.append(drape([(240, 262, 334), (380, 264, 336), (500, 280, 335), (598, 302, 334), (650, 300, 337), (730, 294, 340), (812, 290, 341)], 3, '#741B2C', r))
    s.append('</g>')
    # tête froncée et embrasses
    for x0, x1 in ((33, 131), (262, 334)):
        n = 9
        for k in range(n):
            x = x0 + (x1 - x0) * (k + .5) / n
            y = y_tringle(x)
            s.append(f'<path d="M{x - 6:.1f} {y + 16:.1f} Q{x - 7:.1f} {y - 9:.1f} {x:.1f} {y - 10:.1f} Q{x + 7:.1f} {y - 9:.1f} {x + 6:.1f} {y + 16:.1f}Z" fill="{ton("#741B2C", .82 + .26 * (k % 2))}" stroke="{TRAIT}" stroke-width="1.1"/>')
    for l in ([(18, 566), (40, 588), (66, 594), (76, 588), (74, 604), (44, 604), (20, 584)], [(342, 580), (326, 598), (302, 606), (300, 594), (322, 586), (340, 568)]):
        s.append(f'<path d="{lisse(l)}" fill="#8A2236" stroke="{TRAIT}" stroke-width="1.6"/>')
    s.append('<path d="M26 578 Q48 596 72 594 M336 578 Q322 592 304 598" stroke="#E07488" stroke-width="1.4" fill="none" opacity=".6"/>')
    return ''.join(s)


# ------------------------------------------------------------------ étagères de potions
def etageres(r):
    s = []
    def planche(h, v0, v1, objets):
        x0, y0 = P(42, v0, h)
        t = ''
        # ombre portée sur le mur
        t += poly3([(0, v0 + 4, h - 12), (0, v1 + 6, h - 12), (0, v1 + 6, h - 62), (0, v0 + 12, h - 62)], '#05030A', 'opacity=".6" filter="url(#flou8)"')
        t += objets
        t += '<g filter="url(#bois)">'
        t += bois(dessus(h - 14, 0, 42, v0, v1, 'v'), '#3A2417', r, 5)
        t += bois(plan_u(42, v0, v1, h, h - 14), '#7A5032', r, 7)
        for v in (v0 + 26, v1 - 30):     # consoles
            p = [(0, h - 14), (38, h - 14), (36, h - 22), (22, h - 30), (13, h - 44), (9, h - 60), (0, h - 62)]
            cote = [P(u, v + 9, hh) for u, hh in p]
            av = [P(u, v, hh) for u, hh in p]
            t += poly(av, '#3E2718', f'stroke="{TRAIT}" stroke-width="1.4" stroke-linejoin="round"')
            for i in range(1, 5):
                t += poly([av[i], av[i + 1], cote[i + 1], cote[i]], ton('#6A452B', 1.15 - .1 * i), f'stroke="{TRAIT}" stroke-width=".6"')
            t += poly(cote, '#6A452B', f'stroke="{TRAIT}" stroke-width="1.4" stroke-linejoin="round"')
        return t + '</g>'
    def pos(v, h, u=22):
        x, y = P(u, v, h)
        return x, y + 1
    # en haut : les 3 potions gagnées et la 1re place vide
    e = ''
    x, y = pos(36, 664); e += fiole(x, y, 68, 'rond', '#E2408A', .42, lueur=.55)
    x, y = pos(92, 664); e += fiole(x, y, 66, 'cyl', '#8A3EC8', .55, etiq=True, lueur=.45)
    x, y = pos(146, 664); e += fiole(x, y, 72, 'haut', '#2F6FD8', .5, etiq=True, lueur=.5)
    x, y = pos(200, 664); e += fiole(x, y, 62, 'rond', None, 0)
    s.append(planche(664, 5, 243, e))
    # au milieu : 3 places vides et des parchemins
    e = ''
    x, y = pos(34, 549); e += fiole(x, y, 60, 'poire', None, 0)
    x, y = pos(82, 549); e += fiole(x, y, 68, 'rond', None, 0)
    x, y = pos(132, 549); e += fiole(x, y, 66, 'cyl', None, 0)
    x, y = pos(188, 549)
    for dx, dy, a in ((-18, -7, 0), (14, -8, 2), (-2, -19, -9)):
        cx, cy = x + dx, y + dy
        e += (f'<g transform="rotate({a} {cx:.0f} {cy:.0f})"><rect x="{cx - 24:.1f}" y="{cy - 6.5:.1f}" width="48" height="13" rx="3" fill="#D8BE8C" stroke="{TRAIT}" stroke-width="1.3"/>'
              f'<rect x="{cx - 24:.1f}" y="{cy - 5:.1f}" width="48" height="4" fill="#F4E2B8" opacity=".7"/><ellipse cx="{cx + 24:.1f}" cy="{cy:.1f}" rx="3.4" ry="6.5" fill="#B89660" stroke="{TRAIT}" stroke-width="1.1"/><ellipse cx="{cx + 24:.1f}" cy="{cy:.1f}" rx="1.4" ry="3" fill="#5A4024"/>'
              f'<rect x="{cx - 5:.1f}" y="{cy - 7:.1f}" width="5" height="14" fill="#8E2136"/></g>')
    s.append(planche(549, 5, 232, e))
    # en bas : bocaux d'ingrédients
    e = ''
    x, y = pos(24, 430); e += fiole(x, y, 58, 'cyl', '#3E8A5A', .6, etiq=True)
    x, y = pos(62, 430); e += fiole(x, y, 54, 'cyl', '#C07A34', .55, etiq=True)
    x, y = pos(100, 430); e += fiole(x, y, 66, 'cyl', None, 0, herbes=True)
    x, y = pos(142, 430); e += fiole(x, y, 56, 'bocal', '#8A3A5A', .6, etiq=True)
    s.append(planche(430, 5, 172, e))
    # herbes suspendues
    s.append(bouquet(364, 372, 84, r) + bouquet(509, 350, 66, r, ('#7A7040', '#94844A', '#5E6A3A'), ('#D08A3A', '#C06A30')))
    # tringle à ustensiles
    s.append('<g filter="url(#bois)">' + bois(plan_u(5, 26, 128, 366, 352), '#6A452B', r, 5) + '</g>')
    s.append(f'<path d="M416 692 V706" stroke="#8A8A94" stroke-width="1.8"/><path d="{lisse([(416, 704), (424, 714), (421, 724), (411, 724), (408, 714)])}" fill="#D9CDBE" stroke="{TRAIT}" stroke-width="1.3"/><path d="M416 706 V723" stroke="#A8988A" stroke-width="1"/>')
    s.append(f'<path d="M436 690 V742" stroke="{TRAIT}" stroke-width="6" stroke-linecap="round"/><path d="M436 690 V742" stroke="#9A6A40" stroke-width="3.6" stroke-linecap="round"/><ellipse cx="436" cy="756" rx="8.5" ry="15" fill="#8A5C36" stroke="{TRAIT}" stroke-width="1.5"/><ellipse cx="435" cy="755" rx="5" ry="10" fill="#5E3C22"/><ellipse cx="433" cy="750" rx="1.8" ry="5" fill="#C08A58" opacity=".6"/>')
    s.append(bouquet(466, 698, 82, r))
    return ''.join(s)


# ------------------------------------------------------------------ plancher et tapis
def sol(r):
    s = [poly3([(0, 0, 0), (900, 0, 0), (900, 330, 0), (420, 900, 0), (0, 1000, 0)], '#1A0F0C')]
    s.append(f'<clipPath id="c-sol"><polygon points="{pts([P(0, 0, 0), P(560, 0, 0), (-60, 1420), (820, 1420), P(0, 470, 0)])}"/></clipPath><g clip-path="url(#c-sol)" filter="url(#bois)">')
    for k in range(18):
        u0 = k * 52
        v = -r.uniform(0, 260)
        fin = min(1010, (1541 -   .772 * (u0 + 52) - 610) / .636)
        while v < fin:
            b = min(v + r.uniform(260, 420), fin)
            if b - v > 8:
                s.append(bois(dessus(0, u0 + 1, u0 + 51.4, v + 1, b - 1, 'v'), ton('#66483A', r.uniform(.84, 1.14)), r, 13, noeud=.5))
                x, y = P(u0 + 10, v + 9, 0); x2, y2 = P(u0 + 42, v + 9, 0)
                s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="#1A0F0C"/><circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.5" fill="#1A0F0C"/>')
            v = b
    s.append('</g>')
    # ombres au pied des murs et sous le meuble
    s.append(poly3([(470, 0, 0), (0, 0, 0), (0, 190, 0), (470, 190, 0)], '#05030A', 'opacity=".75" filter="url(#flou14)"'))
    # tapis rond tressé
    uc, vc = 306, 330
    def cercle(ra, n=96, h=3, dec=0):
        return [P(uc + ra * math.cos(2 * math.pi * k / n + dec), vc + ra * math.sin(2 * math.pi * k / n + dec), h) for k in range(n)]
    s.append(poly([(x + 3, y + 8) for x, y in cercle(158)], '#05030A', 'opacity=".6" filter="url(#flou8)"'))
    s.append('<g filter="url(#tapis)">')
    for k in range(150):      # franges
        a = 2 * math.pi * k / 150 + r.uniform(-.01, .01)
        p, q = P(uc + 148 * math.cos(a), vc + 148 * math.sin(a), 1), P(uc + r.uniform(157, 164) * math.cos(a + .02), vc + r.uniform(157, 164) * math.sin(a + .02), 0)
        s.append(f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}" stroke="{ton("#8E2440", r.uniform(.7, 1.2))}" stroke-width="2.2" stroke-linecap="round"/>')
    ra, k = 154, 0
    while ra > 4:
        c = ('#74203A', '#681A32', '#7C2742', '#60182E')[k % 4]
        s.append(poly(cercle(ra), ton('#3A0C1A', 1)))
        s.append(poly(cercle(ra - 1.3), c))
        n = max(8, int(ra * .95))
        for j in range(n):
            a = 2 * math.pi * j / n + k * .3
            p, q = P(uc + (ra - 1.5) * math.cos(a), vc + (ra - 1.5) * math.sin(a), 3), P(uc + (ra - 8.6) * math.cos(a + 6 / max(ra, 8)), vc + (ra - 8.6) * math.sin(a + 6 / max(ra, 8)), 3)
            s.append(f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}" stroke="{ton(c, .62)}" stroke-width="1.2" opacity=".7"/>')
            m = P(uc + (ra - 5) * math.cos(a + .5 * 6.28 / n), vc + (ra - 5) * math.sin(a + .5 * 6.28 / n), 3)
            s.append(f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="1.5" fill="{ton(c, 1.16)}" opacity=".6"/>')
        ra -= 9.4; k += 1
    s.append('</g>')
    return ''.join(s)


# ------------------------------------------------------------------ plan de travail
def plan_travail(r):
    s = []
    V, U, HT = 125, 438, 195
    B = '#64483A'
    s.append(poly3([(452, 0, 60), (0, 0, 60), (0, 0, 240), (452, 0, 240)], '#05030A', 'opacity=".5" filter="url(#flou14)"'))
    s.append('<g filter="url(#bois)">')
    # flanc gauche (à contre-jour) et fond sombre de la façade
    s.append(bois(debout(plan_u(U, 0, V, HT - 16, 0)), '#3E281B', r, 12))
    for a in (.3, .62):
        s.append('<path d="M{:.1f} {:.1f} L{:.1f} {:.1f}" stroke="#160C08" stroke-width="2" opacity=".7"/>'.format(*P(U, V * a, HT - 16), *P(U, V * a, 4)))
    s.append(poly3([(U, V, HT - 14), (0, V, HT - 14), (0, V, 10), (U, V, 10)], '#170D0A'))
    F = lambda u1, u0, h1, h0: plan_v(V, u1, u0, h1, h0)
    def poignee(uc, h):
        x, y = P(uc, V, h); k = ech(uc, V)
        w = 15 * k
        return (f'<path d="M{x - w:.1f} {y - 3:.1f} Q{x:.1f} {y + 15 * k:.1f} {x + w:.1f} {y - 6:.1f}" fill="none" stroke="#0E0808" stroke-width="{5.2 * k:.1f}" stroke-linecap="round"/>'
                f'<path d="M{x - w:.1f} {y - 4:.1f} Q{x:.1f} {y + 13 * k:.1f} {x + w:.1f} {y - 7:.1f}" fill="none" stroke="#8E7A62" stroke-width="{2.6 * k:.1f}" stroke-linecap="round"/>'
                + ''.join(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{3.2 * k:.1f}" fill="#6E5A46" stroke="#0E0808" stroke-width="1"/>' for xx, yy in ((x - w, y - 4), (x + w, y - 7))))
    def cadre(u1, u0, h1, h0, c):
        """Panneau à cadre : moulure sombre puis panneau en retrait."""
        return bois(debout(F(u1, u0, h1, h0)), ton(c, 1.06), r, 9)
    def tiroir(u1, u0, h1, h0):
        t = bois(F(u1, u0, h1, h0), ton(B, 1.08), r, 10)
        q = [P(u, V, h) for u, h in ((u1 - 6, h1 - 6), (u0 + 6, h1 - 6), (u0 + 6, h0 + 6), (u1 - 6, h0 + 6))]
        return t + poly(q, 'none', 'stroke="#2A1810" stroke-width="1.5" opacity=".8"') + poignee((u1 + u0) / 2, (h1 + h0) / 2 + 2)
    def porte(u1, u0, h1, h0, bouton):
        t = cadre(u1, u0, h1, h0, B)
        a1, a0, b1, b0 = u1 - 14, u0 + 14, h1 - 13, h0 + 13
        t += poly3([(a1 + 2, V, b1 + 2), (a0 - 2, V, b1 + 2), (a0 - 2, V, b0 - 2), (a1 + 2, V, b0 - 2)], '#1C100B')
        n = 5
        for k in range(n):
            t += bois(debout(F(a1 - (a1 - a0) * k / n, a1 - (a1 - a0) * (k + 1) / n, b1, b0)), ton('#5E3C27', r.uniform(.88, 1.12)), r, 4, noeud=.1)
        x, y = P(bouton, V, (h1 + h0) / 2 + 12); k = ech(bouton, V)
        t += f'<circle cx="{x + 1:.1f}" cy="{y + 2:.1f}" r="{5.4 * k:.1f}" fill="#0E0808" opacity=".7"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{4.8 * k:.1f}" fill="#7A6048" stroke="#0E0808" stroke-width="1.2"/><circle cx="{x - 1.4:.1f}" cy="{y - 1.6:.1f}" r="1.6" fill="#D8B888" opacity=".8"/>'
        return t
    s.append(tiroir(414, 308, 174, 132) + tiroir(290, 128, 174, 132) + tiroir(108, 10, 174, 132))
    s.append(porte(414, 308, 126, 24, 316) + porte(108, 10, 126, 24, 98))
    for x, y0, y1 in ((409, 118, 104), (409, 48, 34)):    # charnières
        a, b = P(x, V, y0), P(x, V, y1)
        s.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="#0E0808" stroke-width="6"/><path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="#5E5450" stroke-width="3"/>')
    # la niche du milieu
    s.append(poly3([(290, V, 128), (128, V, 128), (128, V, 24), (290, V, 24)], '#120A08'))
    ni = uid('n')
    s.append(f'<clipPath id="{ni}"><polygon points="{pts([P(290, V, 128), P(128, V, 128), P(128, V, 20), P(290, V, 20)])}"/></clipPath><g clip-path="url(#{ni})">')
    s.append(bois(plan_v(8, 300, 100, 128, 20), '#2A1910', r, 9))
    s.append(poly3([(290, 8, 128), (290, V, 128), (290, V, 20), (290, 8, 20)], '#1C100B') + bois(plan_u(128, 8, V, 128, 20), '#3A2417', r, 6))
    s.append(bois(dessus(34, 290, 128, 8, V), '#5A3A26', r, 8) + '</g>')
    s.append('</g>')
    # dans la niche : caisse aux parchemins, puis bocaux devant
    s.append('<g filter="url(#bois)">')
    for k, (u, dh, a) in enumerate(((172, 40, -14), (163, 52, -5), (154, 46, 6), (146, 54, 12), (138, 40, 20))):
        x, y = P(u, 60, 60)
        s.append(f'<g transform="rotate({a} {x:.0f} {y:.0f})"><rect x="{x - 5:.1f}" y="{y - dh * .95:.1f}" width="10" height="{dh}" rx="2" fill="{("#A8906A", "#5E7850", "#B8A278", "#687E54", "#A8906A")[k]}" stroke="{TRAIT}" stroke-width="1.2"/><ellipse cx="{x:.1f}" cy="{y - dh * .95:.1f}" rx="5" ry="2.2" fill="#6E5636" stroke="{TRAIT}" stroke-width="1"/></g>')
    for h1, h0 in ((78, 58), (57, 37)):
        s.append(bois(plan_v(88, 184, 130, h1, h0), '#6E4E38', r, 5) + bois(plan_u(184, 50, 88, h1, h0), '#44301F', r, 3))
    s.append('</g>')
    x, y = P(156, 88, 58)
    s.append(f'<ellipse cx="{x:.1f}" cy="{y - 9:.1f}" rx="9" ry="3.6" fill="#1C100B"/>')
    x, y = P(246, 98, 36); s.append(fiole(x, y + 3, 66, 'bocal', '#7A3A5E', .64))
    x, y = P(214, 106, 36); s.append(fiole(x, y + 3, 50, 'bocal', '#5E7A4A', .6))
    s.append('<g filter="url(#bois)">')
    # montants, traverse basse, plateau
    for u1, u0 in ((438, 418), (304, 292), (126, 112), (9, 0)):
        s.append(bois(debout(F(u1, u0, HT - 14, 0)), ton(B, 1.14), r, 5, noeud=0))
    s.append(bois(F(418, 304, 22, 10), ton(B, .95), r, 5) + bois(F(292, 126, 22, 8), ton(B, .95), r, 5) + bois(F(112, 9, 22, 10), ton(B, .95), r, 5))
    for k in range(4):
        s.append(bois(dessus(HT, 452, 0, k * 34, (k + 1) * 34), ton('#7C5A44', r.uniform(.92, 1.08)), r, 9, noeud=.6))
    s.append(bois(plan_v(136, 452, 0, HT, HT - 15), '#6E4E3A', r, 9) + bois(plan_u(452, 0, 136, HT, HT - 15), '#4A2F1F', r, 5))
    s.append('</g>')
    s.append(poly3([(438, V + 1, HT - 16), (0, V + 1, HT - 16), (0, V + 1, HT - 34), (438, V + 1, HT - 34)], '#05030A', 'opacity=".55" filter="url(#flou4)"'))
    s.append(sur_le_plan(r, HT))
    return ''.join(s)


def sur_le_plan(r, H):
    s = []
    ombre = lambda x, y, a, b: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a}" ry="{b}" fill="#0A0508" opacity=".5" filter="url(#flou4)"/>'
    # éprouvettes dans leur support
    x, y = 70, 900
    s.append(ombre(x + 4, y + 2, 44, 7))
    for k, c in enumerate(('#B84A6A', '#8A3A8A', '#5A6AC0')):
        xx = x - 20 + k * 20
        s.append(f'<rect x="{xx - 5}" y="{y - 60}" width="10" height="54" rx="5" fill="#C8D4E4" fill-opacity=".35" stroke="{TRAIT}" stroke-width="1.3"/><path d="M{xx - 4} {y - 34} h8 v22 a4 4 0 0 1 -8 0Z" fill="{c}"/><path d="M{xx - 2} {y - 56} v40" stroke="#fff" stroke-width="1.3" opacity=".6"/><rect x="{xx - 4}" y="{y - 65}" width="8" height="8" rx="2" fill="#A87A4A" stroke="{TRAIT}" stroke-width="1"/>')
    s.append('<g filter="url(#bois)">')
    f = lambda x0, x1, y0, y1: (lambda a, t: (x0 + (x1 - x0) * a, y0 + (y1 - y0) * t + (x0 + (x1 - x0) * a - x) * -.05))
    s.append(bois(f(x - 34, x + 34, y - 44, y - 35), '#7A5032', r, 3) + bois(f(x - 34, x + 34, y - 14, y), '#7A5032', r, 4)
             + bois(debout(f(x - 34, x - 28, y - 44, y)), '#6A4329', r, 2) + bois(debout(f(x + 28, x + 34, y - 44, y)), '#6A4329', r, 2) + '</g>')
    # grimoire ouvert
    bx, by = 240, 884
    s.append(ombre(bx + 4, by + 16, 84, 12))
    s.append(f'<path d="M160 890 L232 910 L318 884 L250 862Z" fill="#5A2430" stroke="{TRAIT}" stroke-width="1.6" stroke-linejoin="round"/>')
    for k in range(4):
        s.append(f'<path d="M{164 + k} {886 - k * 2} Q200 {880 - k * 3} {232} {904 - k * 2.4:.1f} L{250} {860 - k * 2} Q212 {848 - k * 2} {186 + k} {864 - k * 1.5}Z" fill="{("#B8996A", "#D8BE8C", "#C8AC7A", "#F0DDB0")[k]}" stroke="#5E4428" stroke-width=".7"/>'
                 f'<path d="M{232} {904 - k * 2.4:.1f} Q262 {876 - k * 2} {314 - k} {880 - k * 2} L{292 - k} {860 - k * 2} Q268 {850 - k * 2} {250} {860 - k * 2}Z" fill="{("#A88A5C", "#C8AC7A", "#B8996A", "#E6CF9E")[k]}" stroke="#5E4428" stroke-width=".7"/>')
    for k in range(6):
        s.append(f'<path d="M{190 + k * 7.4:.1f} {861 - (5 - k) * -2.5 - 2:.1f} q18 -4 {30 - k} 6" stroke="#6E5230" stroke-width="1" fill="none" opacity=".75"/>')
        s.append(f'<path d="M{252 + k * -2 + 6:.1f} {862 + k * 5.2:.1f} q16 -7 34 -5" stroke="#6E5230" stroke-width="1" fill="none" opacity=".7"/>')
    s.append('<circle cx="206" cy="866" r="5" fill="none" stroke="#8E2136" stroke-width="1.2" opacity=".8"/>')
    s.append('<path d="M232 896 L250 854" stroke="#5E4428" stroke-width="1.6"/><path d="M236 888 q6 22 2 30" stroke="#8E2136" stroke-width="3" fill="none"/>')
    # pastilles, craies, petite boîte
    s.append(ombre(118, 912, 16, 4) + f'<path d="M102 906 v6 a15 5.5 0 0 0 30 0 v-6Z" fill="#5E5A54" stroke="{TRAIT}" stroke-width="1.3"/><ellipse cx="117" cy="906" rx="15" ry="5.5" fill="#8E9A84" stroke="{TRAIT}" stroke-width="1.3"/>')
    s.append(f'<rect x="146" y="908" width="12" height="4.6" rx="2" fill="#D8A0A8" stroke="{TRAIT}" stroke-width=".9" transform="rotate(-8 152 910)"/><rect x="164" y="903" width="16" height="4.6" rx="2" fill="#B8C4DC" stroke="{TRAIT}" stroke-width=".9" transform="rotate(10 172 905)"/>')
    # flacon vert, verre à pinceaux
    s.append(fiole(284, 862, 58, 'cyl', '#5E9A5A', .42))
    # casier à fioles contre le mur
    u1, u0, v0, v1 = 97, 4, 4, 40
    s.append(poly3([(u1 + 20, 0, H), (u0, 0, H), (u0, 0, H + 118), (u1 + 20, 0, H + 118)], '#05030A', 'opacity=".5" filter="url(#flou8)"'))
    s.append('<g filter="url(#bois)">' + bois(debout(plan_u(u1, v0, v1, H + 112, H)), '#4A2F1F', r, 5) + bois(debout(plan_v(v1, u1, u0, H + 112, H)), '#7A5032', r, 8) + '</g>')
    for k in range(3):
        hb = H + 6 + k * 35
        s.append(poly3([(u1 - 6, v1, hb + 29), (u0 + 6, v1, hb + 29), (u0 + 6, v1, hb), (u1 - 6, v1, hb)], '#1A0F0B', f'stroke="{TRAIT}" stroke-width="1"'))
        for q in range(3):
            x, y = P(u1 - 21 - q * 25, v1, hb + 1)
            s.append(fiole(x, y, 27, r.choice(('cyl', 'bocal')), ('#7FB08A', '#B8C07A', '#6A9AC0', '#C8708A', '#A86AC0', '#8AC08A', '#C8A060', '#C06A5A', '#7A8AC8')[k * 3 + q], .55, etiq=False))
    s.append('<g filter="url(#bois)">' + bois(dessus(H + 114, u1 + 4, u0 - 3, v0, v1 + 5), '#8A5E3E', r, 4) + bois(plan_v(v1 + 5, u1 + 4, u0 - 3, H + 114, H + 106), '#7E5434', r, 4) + '</g>')
    s.append(ombre(322, 862, 18, 4))
    for a, c, l in ((-12, '#A87A4A', 74), (3, '#8A5A3A', 82), (13, '#C09A60', 70)):
        s.append(f'<g transform="rotate({a} 320 856)"><rect x="318.4" y="{856 - l}" width="3.4" height="{l - 4}" fill="{c}" stroke="{TRAIT}" stroke-width=".8"/><path d="M317 {858 - l} q3 -12 3 -14 q3 6 4 14Z" fill="#4A3020" stroke="{TRAIT}" stroke-width=".8"/></g>')
    s.append(f'<path d="M305 818 L308 860 Q320 865 333 860 L336 818Z" fill="#C8D8E8" fill-opacity=".28" stroke="{TRAIT}" stroke-width="1.4"/><ellipse cx="320.5" cy="818" rx="15.5" ry="4" fill="none" stroke="#D8E4F0" stroke-width="1.2" opacity=".8"/><path d="M311 826 L313 854" stroke="#fff" stroke-width="2" opacity=".5"/>')
    s.append(fiole(357, 738, 34, 'erl', None, 0, bouchon=False) + '<path d="M351 706 l6 -14 M357 706 l2 -16 M362 706 l6 -12" stroke="#C8B48A" stroke-width="2"/>' + fiole(383, 736, 34, 'cyl', '#A8743A', .55))
    # cuillère, brins d'herbe, coupelle, mortier
    s.append(f'<path d="M326 872 L352 878" stroke="{TRAIT}" stroke-width="5.4" stroke-linecap="round"/><path d="M326 872 L352 878" stroke="#B8A890" stroke-width="3" stroke-linecap="round"/><ellipse cx="358" cy="879" rx="7" ry="4" fill="#D8CCB8" stroke="{TRAIT}" stroke-width="1.2"/>')
    for _ in range(10):
        x, y = r.uniform(376, 414), r.uniform(864, 878)
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="2" transform="rotate({r.uniform(-50, 50):.0f} {x:.1f} {y:.1f})" fill="{r.choice(("#5E8A4A", "#7AA45E", "#48703A"))}" stroke="#1E2A18" stroke-width=".5"/>')
    s.append(ombre(396, 860, 18, 4) + f'<path d="M379 842 Q381 861 396 861 Q411 861 413 842Z" fill="#D0C8C0" stroke="{TRAIT}" stroke-width="1.4"/><ellipse cx="396" cy="842" rx="17" ry="5" fill="#F0ECE4" stroke="{TRAIT}" stroke-width="1.3"/><ellipse cx="396" cy="843" rx="12" ry="3.2" fill="#C8E0C0"/>')
    s.append(ombre(442, 862, 30, 6))
    s.append(f'<path d="M438 840 L460 808" stroke="{TRAIT}" stroke-width="12" stroke-linecap="round"/><path d="M438 840 L460 808" stroke="#A09080" stroke-width="9" stroke-linecap="round"/><path d="M436 838 L457 807" stroke="#D8CAB8" stroke-width="2" stroke-linecap="round" opacity=".7"/>')
    s.append(f'<path d="M412 832 Q414 862 430 864 H450 Q466 860 467 832Z" fill="url(#g-mortier)" stroke="{TRAIT}" stroke-width="1.7"/><path d="M411 833 a28 7.5 0 0 0 57 0" fill="none" stroke="#C8B8A4" stroke-width="3" opacity=".7"/><path d="M411.5 832 a28 7 0 0 1 56 0" fill="none" stroke="{TRAIT}" stroke-width="1.5"/>')
    return ''.join(s)


# ------------------------------------------------------------------ cheminée
AC, AR, AS, FOY = 346, 67, 258, 20       # centre de l'arche, rayon, naissance, niveau du foyer


def cheminee(r):
    s = []
    cs = ('#676270', '#716B77', '#5C5766', '#7A747E', '#625D6A', '#6E6A68')
    s.append(poly3([(0, 150, 0), (0, 300, 0), (0, 300, 800), (0, 250, 800), (0, 236, 600), (0, 150, 440)], '#05030A', 'opacity=".55" filter="url(#flou14)"'))
    # conduit : droit en haut, évasé vers le manteau
    def bords(h):
        f = max(0, min(1, (590 - h) / (590 - 436)))
        g = f ** 1.7
        return 60 + 26 * g, 283 - 42 * g, 426 + 76 * g
    def front(a, h):
        u, v0, v1 = bords(h)
        return P(u, v0 + (v1 - v0) * a, h)
    c = [front(0, h) for h in range(436, 832, 12)] + [front(1, h) for h in range(832, 430, -12)]
    s.append(poly3([(60, 426, 832), (0, 426, 832), (0, 426, 436), (86, 502, 436)], '#221A24'))
    s.append('<g filter="url(#pierre-c)">')
    s.append(mur_pierres(lambda a, h: P(bords(h)[0] - a, bords(h)[2], h), 0, 60, 436, 832, [ton(x, .55) for x in cs], r, larg=(40, 60)))
    s.append(poly(c, '#362D36'))
    h = 436
    while h < 822:
        dh = min(r.uniform(30, 40), 832 - h)
        larg = bords(h + dh / 2); W = larg[2] - larg[1]
        a = -r.uniform(0, .2)
        while a < 1:
            da = r.uniform(40, 74) / W
            x0, x1 = max(0, a), min(1, a + da)
            if (x1 - x0) * W > 11:
                e = 2 / W
                s.append(pierre([front(x0 + e, h + dh - 2), front(x1 - e, h + dh - 2), front(x1 - e, h + 2), front(x0 + e, h + 2)], ton(r.choice(cs), r.uniform(.84, 1.12)), r))
            a += da
        h += dh
    s.append('</g>')
    # bas de la cheminée
    s.append(poly3([(60, 187, 400), (60, 540, 400), (60, 540, 0), (60, 187, 0)], '#332A30'))
    s.append('<g filter="url(#pierre-c)">')
    s.append(mur_pierres(lambda a, h: P(60, a, h), 187, 540, FOY, 398, cs, r, rang=(32, 44), larg=(34, 62), joint=2))
    s.append('</g>')
    # encadrement : piédroits et claveaux clairs
    cl = ('#7E7A85', '#8A8489', '#74707C', '#928C8E')
    s.append(poly3([(60, AC - AR - 44, FOY), (60, AC - AR - 44, AS)] + [(60, AC - (AR + 44) * math.cos(math.pi * k / 24), AS + (AR + 44) * math.sin(math.pi * k / 24)) for k in range(25)] + [(60, AC + AR + 44, FOY)], '#352C31'))
    s.append('<g filter="url(#pierre-c)">')
    for cote in (-1, 1):
        h = FOY
        while h < AS - 4:
            dh = min(r.uniform(34, 46), AS - h)
            e = r.choice((40, 45))
            a, b = AC + cote * (AR + 1), AC + cote * (AR + e)
            a, b = min(a, b), max(a, b)
            s.append(pierre([P(62, a, h + dh - 1.5), P(62, b, h + dh - 1.5), P(62, b, h + 1.5), P(62, a, h + 1.5)], ton(r.choice(cl), r.uniform(.9, 1.06)), r))
            h += dh
    n = 9
    for k in range(n):
        a0, a1 = math.pi * k / n + .018, math.pi * (k + 1) / n - .018
        q = [P(62, AC - ra * math.cos(a), AS + ra * math.sin(a)) for ra, a in ((AR + 43, a0), (AR + 43, a1), (AR + 1, a1), (AR + 1, a0))]
        s.append(pierre(q, ton(r.choice(cl), r.uniform(.94, 1.1)), r))
    s.append('</g>')
    # intérieur du foyer
    def arche(u, R=AR):
        return ([P(u, AC - R, FOY), P(u, AC - R, AS)] + [P(u, AC - R * math.cos(math.pi * k / 24), AS + R * math.sin(math.pi * k / 24)) for k in range(1, 24)]
                + [P(u, AC + R, AS), P(u, AC + R, FOY)])
    av, ar = arche(60), arche(-24)
    c1 = uid('c')
    s.append(f'<clipPath id="{c1}"><polygon points="{pts(av)}"/></clipPath><g clip-path="url(#{c1})">')
    s.append(poly(av, '#1C0E0A'))
    s.append('<g filter="url(#pierre-c)">' + mur_pierres(lambda a, h: P(-24, a, h), AC - 110, AC + 130, FOY, 350, ('#4A3028', '#54362C', '#402822'), r, rang=(20, 26), larg=(30, 44), joint=1.6))
    n = len(av)
    for i in range(n - 1):
        k = .5 if i < 2 else (.32 if i < n - 3 else .4)
        s.append(poly([av[i], av[i + 1], ar[i + 1], ar[i]], ton('#6E4636', k)))
    s.append(mur_pierres(lambda a, h: P(60 - a, AC - AR, h), 0, 84, FOY, AS, ('#6A4636', '#5E3E32', '#724C3A'), r, rang=(28, 38), larg=(36, 48), joint=1.4))
    s.append(poly3([(60, AC - AR, FOY), (60, AC + AR, FOY), (-24, AC + AR, FOY), (-24, AC - AR, FOY)], '#3A2018') + '</g>')
    # suie en haut, lueur du feu
    s.append('<ellipse cx="650" cy="750" rx="100" ry="70" fill="#050204" opacity=".7" filter="url(#flou14)"/>')
    s.append('<ellipse cx="655" cy="1050" rx="96" ry="96" fill="url(#g-braise)" opacity=".8"/></g>')
    s.append('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in av) + f'" fill="none" stroke="{TRAIT}" stroke-width="2"/>')
    # dalles du foyer
    s.append(poly3([(150, 150, 0), (150, 560, 0), (40, 560, 0), (40, 150, 0)], '#05030A', 'opacity=".6" filter="url(#flou8)"'))
    s.append('<g filter="url(#pierre-c)">')
    vs = [172, 236, 312, 392, 470, 560]
    for a, b in zip(vs, vs[1:]):
        t = ton(r.choice(cl), r.uniform(.82, .98))
        s.append(pierre([P(58, a + 1.5, FOY), P(58, b - 1.5, FOY), P(118, b - 1.5, FOY), P(118, a + 1.5, FOY)], ton(t, 1.08), r))
        s.append(pierre([P(118, a + 1.5, FOY - 1), P(118, b - 1.5, FOY - 1), P(118, b - 1.5, 0), P(118, a + 1.5, 0)], ton(t, .7), r))
    s.append('</g>')
    s.append(manteau(r))
    return ''.join(s)


def feu(r):
    s = []
    cx, cy = 648, 1078
    s.append(f'<ellipse cx="{cx}" cy="{cy + 6}" rx="80" ry="15" fill="#140806" opacity=".7" filter="url(#flou4)"/>')
    for _ in range(26):
        a, b = r.uniform(-46, 46), r.uniform(-4, 9)
        s.append(f'<circle cx="{cx + a:.1f}" cy="{cy + b:.1f}" r="{r.uniform(2, 4.6):.1f}" fill="{r.choice(("#FF7A2A", "#FFB040", "#8A2A14", "#3A1610"))}"/>')
    def buche(x0, y0, x1, y1, w):
        a = math.degrees(math.atan2(y1 - y0, x1 - x0)); lo = math.hypot(x1 - x0, y1 - y0)
        t = (f'<g transform="translate({x0} {y0}) rotate({a:.1f})"><rect x="0" y="{-w / 2}" width="{lo:.1f}" height="{w}" rx="{w * .28:.1f}" fill="url(#g-buche)" stroke="{TRAIT}" stroke-width="1.6"/>')
        for k in range(5):
            t += f'<path d="M{r.uniform(2, lo * .4):.1f} {-w * .35 + k * w * .17:.1f} h{r.uniform(.3, .55) * lo:.1f}" stroke="#2A120A" stroke-width="1.1" opacity=".75"/>'
        return t + (f'<ellipse cx="0" cy="0" rx="{w * .32:.1f}" ry="{w / 2:.1f}" fill="#D09A5E" stroke="{TRAIT}" stroke-width="1.5"/><ellipse cx="0" cy="0" rx="{w * .19:.1f}" ry="{w * .3:.1f}" fill="none" stroke="#8A5A30" stroke-width="1.1"/><ellipse cx="0" cy="0" rx="{w * .07:.1f}" ry="{w * .12:.1f}" fill="#8A5A30"/></g>')
    s.append(buche(588, 1052, 650, 1066, 17) + buche(708, 1048, 650, 1064, 17))
    def langue(x, y, w, h, p, c):
        return (f'<path d="M{x - w:.1f} {y:.1f} C{x - w * 1.25:.1f} {y - h * .38:.1f} {x - w * .1 + p * .3:.1f} {y - h * .5:.1f} {x + p:.1f} {y - h:.1f} '
                f'C{x + p + w * .25:.1f} {y - h * .62:.1f} {x + w * 1.3:.1f} {y - h * .4:.1f} {x + w:.1f} {y:.1f} Q{x:.1f} {y + w * .5:.1f} {x - w:.1f} {y:.1f}Z" fill="{c}"/>')
    s.append('<g filter="url(#flou2)" opacity=".85">')
    for x, w, h, p in ((618, 15, 56, -8), (640, 20, 96, 6), (662, 19, 84, -5), (682, 14, 58, 9), (650, 28, 70, 2)):
        s.append(langue(x, cy, w, h, p, '#F2621C'))
    s.append('</g><g filter="url(#flou1)">')
    for x, w, h, p in ((622, 11, 42, -5), (640, 14, 76, 5), (660, 14, 64, -4), (680, 10, 42, 6), (650, 20, 52, 2)):
        s.append(langue(x, cy + 1, w, h, p, '#FF9A2E'))
    for x, w, h, p in ((630, 8, 34, -3), (643, 9, 54, 3), (658, 9, 44, -2), (673, 7, 28, 3)):
        s.append(langue(x, cy + 2, w, h, p, '#FFD25E'))
    for x, w, h, p in ((643, 5, 32, 1), (657, 5, 26, -1)):
        s.append(langue(x, cy + 2, w, h, p, '#FFF6C8'))
    s.append('</g>')
    s.append(buche(596, 1080, 660, 1070, 18) + buche(706, 1078, 642, 1074, 18) + buche(622, 1094, 662, 1068, 17) + buche(682, 1094, 646, 1070, 17))
    for _ in range(26):
        x, y = cx + r.gauss(0, 34), r.uniform(1000, 1064)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.7, 1.7):.1f}" fill="#FFC060" opacity="{r.uniform(.5, 1):.2f}"/>')
    return ''.join(s)


def chaudron(r):
    s = ['<g transform="translate(641 776) scale(.93) translate(-641 -776)">']
    X, Y = 641, 938
    # potence
    s.append(f'<path d="M704 768 V846 M704 776 H622 M704 812 L672 778" stroke="#0C080C" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M704 768 V846 M704 776 H622 M704 812 L672 778" stroke="#4A444C" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M702 774 H624" stroke="#8A8490" stroke-width="1.4" opacity=".7"/>')
    for k, y in enumerate((784, 796, 808)):
        s.append(f'<ellipse cx="{632 + (k % 2)}" cy="{y}" rx="{4.5 if k % 2 else 6}" ry="8" fill="none" stroke="#0C080C" stroke-width="5"/><ellipse cx="{632 + (k % 2)}" cy="{y}" rx="{4.5 if k % 2 else 6}" ry="8" fill="none" stroke="#6A646C" stroke-width="2.4"/>')
    # vapeur verte
    s.append('<g filter="url(#flou8)" opacity=".5" fill="none" stroke="#9FE8A8" stroke-linecap="round"><path d="M622 880 Q606 840 628 812 Q640 790 626 762" stroke-width="13"/><path d="M660 880 Q680 846 660 816 Q650 794 664 770" stroke-width="11"/></g>')
    s.append(f'<ellipse cx="{X}" cy="880" rx="92" ry="60" fill="url(#g-vert)"/>')
    # anse arrière
    s.append(f'<path d="M578 884 C574 800 706 800 704 884" fill="none" stroke="#0C080C" stroke-width="7.5"/><path d="M578 884 C574 800 706 800 704 884" fill="none" stroke="#5A545C" stroke-width="4"/><path d="M582 868 C586 806 690 806 700 862" fill="none" stroke="#9FD0A0" stroke-width="1.2" opacity=".6"/>')
    # pieds
    for x, a in ((592, 14), (690, -14), (641, 0)):
        s.append(f'<path d="M{x - 8} 984 L{x - 5 - a * .3:.1f} 1008 Q{x - a * .4:.1f} 1013 {x + 5 - a * .3:.1f} 1008 L{x + 9} 984Z" fill="#1A151C" stroke="{TRAIT}" stroke-width="1.6"/>')
    # panse
    s.append(f'<path d="M576 896 C552 920 562 976 600 992 Q641 1006 682 992 C720 976 730 920 706 896Z" fill="url(#g-fonte)" stroke="#080508" stroke-width="2"/>')
    s.append('<path d="M600 992 Q641 1006 682 992 Q712 978 717 950 Q700 978 641 982 Q584 978 565 950 Q572 980 600 992Z" fill="#FF8A3A" opacity=".55" filter="url(#flou4)"/>')
    s.append('<path d="M574 918 Q568 944 580 966" stroke="#A8A2C0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".45" filter="url(#flou1)"/>')
    # anses latérales
    for x, d in ((570, -1), (712, 1)):
        s.append(f'<path d="M{x} 906 q{d * 16} -4 {d * 15} 13 q{-d * 1} 14 {-d * 14} 13" fill="none" stroke="#080508" stroke-width="8"/><path d="M{x} 906 q{d * 16} -4 {d * 15} 13 q{-d * 1} 14 {-d * 14} 13" fill="none" stroke="#4A444E" stroke-width="4.4"/>')
    # décor doré : lune, étoiles, frise
    s.append('<path d="M633 926 A16 16 0 1 0 650 952 A14 14 0 0 1 633 926Z" fill="#D8C48A"/>')
    et = lambda x, y, k: f'<path d="M{x} {y - k} Q{x + k * .16:.1f} {y - k * .16:.1f} {x + k} {y} Q{x + k * .16:.1f} {y + k * .16:.1f} {x} {y + k} Q{x - k * .16:.1f} {y + k * .16:.1f} {x - k} {y} Q{x - k * .16:.1f} {y - k * .16:.1f} {x} {y - k}Z" fill="#E6D49A"/>'
    s.append(et(672, 932, 7) + et(690, 922, 4) + et(664, 954, 4) + et(608, 928, 5) + et(598, 946, 3.4) + et(684, 950, 3))
    s.append('<path d="M578 962 q10 10 20 2 q-6 -8 -10 0 M598 966 q18 12 36 4 q-8 -9 -13 0 M704 962 q-10 10 -20 2 q6 -8 10 0 M684 966 q-18 12 -36 4 q8 -9 13 0" fill="none" stroke="#B8A470" stroke-width="1.5" opacity=".8"/>')
    # bord et potion verte
    s.append(f'<ellipse cx="{X}" cy="893" rx="71" ry="17" fill="#2E2830" stroke="#080508" stroke-width="2"/><ellipse cx="{X}" cy="890" rx="62" ry="12.5" fill="#0E1A10"/>'
             f'<ellipse cx="{X}" cy="892" rx="59" ry="10.6" fill="url(#g-potion)"/><path d="M571 896 Q600 911 641 911 Q684 911 711 896" fill="none" stroke="#8A8494" stroke-width="2" opacity=".6"/>')
    for x, y, k in ((610, 889, 5.5), (626, 893, 3.6), (648, 887, 6.6), (668, 892, 4.6), (684, 889, 3), (636, 885, 3)):
        s.append(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#7FE07A" stroke="#2A7A34" stroke-width="1"/><circle cx="{x - k * .3:.1f}" cy="{y - k * .35:.1f}" r="{k * .32:.1f}" fill="#fff" opacity=".85"/>')
    for _ in range(26):
        x, y = X + r.gauss(0, 34), r.uniform(790, 880)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.8, 2.1):.1f}" fill="#A8FF9A" opacity="{r.uniform(.4, .95):.2f}"/>')
    s.append('</g>')
    return ''.join(s)


def manteau(r):
    s = []
    h1, h0, u = 436, 397, 104
    s.append(poly3([(62, 176, h0), (62, 540, h0), (62, 540, h0 - 62), (62, 190, h0 - 62)], '#05030A', 'opacity=".7" filter="url(#flou8)"'))
    # corbeaux en bois
    s.append('<g filter="url(#bois)">')
    for v in (212, 428):
        p = [(60, h0), (98, h0), (98, h0 - 12), (90, h0 - 24), (78, h0 - 34), (74, h0 - 50), (60, h0 - 56)]
        cote, av = [P(a, v + 26, b) for a, b in p], [P(a, v, b) for a, b in p]
        for i in range(1, 6):
            s.append(poly([av[i], av[i + 1], cote[i + 1], cote[i]], ton('#6E4830', 1.16 - .13 * i), f'stroke="{TRAIT}" stroke-width=".7"'))
        s.append(poly(cote, '#4A2F1F', f'stroke="{TRAIT}" stroke-width="1.5" stroke-linejoin="round"'))
    s.append('</g>')
    # objets posés sur le manteau
    y = lambda v: P(84, v, h1)[1] + 2
    x = lambda v: P(84, v, h1)[0]
    b = random.Random(4)
    s.append(bougie(505, y(205), 15, 46, b) + bougie(524, y(222), 13, 20, b))
    # sablier
    X, Y = 562, y(262)
    s.append(f'<g><rect x="{X - 19}" y="{Y - 8:.1f}" width="38" height="8" rx="2" fill="#7A5032" stroke="{TRAIT}" stroke-width="1.5"/><rect x="{X - 19}" y="{Y - 72:.1f}" width="38" height="8" rx="2" fill="#8A5E3E" stroke="{TRAIT}" stroke-width="1.5"/>'
             f'<path d="M{X - 13} {Y - 64:.1f} H{X + 13} Q{X + 13} {Y - 44:.1f} {X + 2} {Y - 36:.1f} Q{X + 13} {Y - 28:.1f} {X + 13} {Y - 8:.1f} H{X - 13} Q{X - 13} {Y - 28:.1f} {X - 2} {Y - 36:.1f} Q{X - 13} {Y - 44:.1f} {X - 13} {Y - 64:.1f}Z" fill="#D8E0E8" fill-opacity=".3" stroke="{TRAIT}" stroke-width="1.4"/>'
             f'<path d="M{X - 10} {Y - 54:.1f} H{X + 10} Q{X + 8} {Y - 44:.1f} {X} {Y - 37:.1f} Q{X - 8} {Y - 44:.1f} {X - 10} {Y - 54:.1f}Z M{X - 11} {Y - 9:.1f} Q{X - 6} {Y - 22:.1f} {X} {Y - 24:.1f} Q{X + 6} {Y - 22:.1f} {X + 11} {Y - 9:.1f}Z" fill="#E6C88A"/><path d="M{X} {Y - 37:.1f} V{Y - 22:.1f}" stroke="#E6C88A" stroke-width="1.4"/>'
             f'<path d="M{X - 16.5} {Y - 64:.1f} V{Y - 8:.1f} M{X + 16.5} {Y - 64:.1f} V{Y - 8:.1f}" stroke="{TRAIT}" stroke-width="5"/><path d="M{X - 16.5} {Y - 64:.1f} V{Y - 8:.1f} M{X + 16.5} {Y - 64:.1f} V{Y - 8:.1f}" stroke="#8A5E3E" stroke-width="2.6"/></g>')
    # deux grandes fioles décoratives
    s.append(fiole(614, y(316), 66, 'rond', '#8A3ED0', .46, lueur=.5, bouchon=False))
    yy = y(316) - 66
    s.append(f'<path d="M614 {yy - 22:.1f} l8 10 l-4 14 h-8 l-4 -14Z" fill="#A070E0" stroke="{TRAIT}" stroke-width="1.4" stroke-linejoin="round"/><path d="M614 {yy - 22:.1f} l-2 12 l2 12" stroke="#E0C8FF" stroke-width="1.2" fill="none"/>')
    s.append(fiole(668, y(366), 74, 'rond', '#3EC05A', .42, lueur=.5))
    s.append(bougie(712, y(410), 16, 54, b) + bougie(731, y(428), 13, 26, b))
    # la poutre du manteau
    s.append('<g filter="url(#bois)">' + bois(plan_u(u, 168, 560, h1, h0), '#64483A', r, 17, noeud=1) + '</g>')
    for a, b_ in ((236, 18), (330, 12), (440, 20)):      # cire qui a coulé sur la poutre
        xx, y0 = P(u, a, h1)
        s.append(f'<path d="M{xx - 5:.1f} {y0:.1f} q1 {b_} 4 {b_} q4 0 5 {-b_}Z" fill="#EBD3A2" stroke="#6E5230" stroke-width=".8"/>')
    return ''.join(s)


# ------------------------------------------------------------------ premier plan
def avant(r):
    s = []
    X = 34
    s.append(f'<ellipse cx="{X + 6}" cy="1214" rx="50" ry="13" fill="#05030A" opacity=".7" filter="url(#flou8)"/>')
    s.append(f'<path d="M{X + 2} 1096 L{X + 22} 1052" stroke="{TRAIT}" stroke-width="13" stroke-linecap="round"/><path d="M{X + 2} 1096 L{X + 22} 1052" stroke="#7A5636" stroke-width="9.5" stroke-linecap="round"/><path d="M{X} 1092 L{X + 19} 1051" stroke="#B88A58" stroke-width="2.2" stroke-linecap="round" opacity=".7"/>')
    s.append(f'<g filter="url(#terre)"><path d="M{X - 40} 1098 C{X - 42} 1112 {X - 32} 1116 {X - 34} 1126 C{X - 52} 1150 {X - 42} 1200 {X - 22} 1212 H{X + 22} C{X + 42} 1200 {X + 50} 1150 {X + 34} 1126 C{X + 32} 1116 {X + 40} 1112 {X + 38} 1098Z" fill="url(#g-terre)" stroke="{TRAIT}" stroke-width="2"/></g>')
    s.append(f'<ellipse cx="{X - 1}" cy="1096" rx="39" ry="10" fill="#8A6E50" stroke="{TRAIT}" stroke-width="2"/><ellipse cx="{X - 1}" cy="1097" rx="31" ry="6.6" fill="#1C120E"/>')
    s.append(f'<path d="M{X + 4} 1094 L{X + 14} 1070" stroke="#7A5636" stroke-width="9.5"/>')
    for y, w in ((1136, 38), (1166, 42)):
        s.append(f'<path d="M{X - w} {y} Q{X} {y + 14} {X + w} {y}" stroke="#2E2018" stroke-width="2.2" fill="none" opacity=".7"/><path d="M{X - w} {y + 3} Q{X} {y + 17} {X + w} {y + 3}" stroke="#A88A66" stroke-width="1.2" fill="none" opacity=".5"/>')
    return ''.join(s)


def lumieres():
    """La lumière : nuit partout, clair de lune à gauche, feu à droite, bougies, chaudron."""
    R = f'<rect width="{L_}" height="{H_}" '
    return (R + 'fill="url(#g-ombre)" style="mix-blend-mode:multiply"/>'
            + R + 'fill="url(#g-vignette)" style="mix-blend-mode:multiply"/>'
            + '<g style="mix-blend-mode:soft-light">' + R + 'fill="url(#g-feu)"/>' + R + 'fill="url(#g-manteau)"/></g>'
            + '<g style="mix-blend-mode:screen">' + R + 'fill="url(#g-feu2)"/>' + R + 'fill="url(#g-lune2)"/>'
            + '<g filter="url(#flou14)" opacity=".2"><polygon points="150,740 236,720 330,900 170,930" fill="#8AA8E8"/></g>'
            + '<ellipse cx="505" cy="560" rx="90" ry="80" fill="url(#g-bougie)" opacity=".55"/><ellipse cx="712" cy="545" rx="90" ry="80" fill="url(#g-bougie)" opacity=".55"/>'
            + '<ellipse cx="655" cy="1040" rx="130" ry="110" fill="url(#g-braise)" opacity=".5"/>'
            + '<ellipse cx="560" cy="1150" rx="240" ry="70" fill="url(#g-feu-sol)"/></g>')


def lueurs():
    """Par-dessus le feu et le chaudron : reflets chauds sur la fonte, halo vert."""
    return ('<circle cx="196" cy="368" r="44" fill="url(#g-lune)" opacity=".55"/><path d="M190 347 A22 22 0 1 0 212 381 A19 19 0 0 1 190 347Z" fill="#FFF8DC"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#FFFFFF" opacity=".9"/>' for x, y, k in ((122, 452, 1.3), (166, 330, 1.2), (138, 398, 1), (172, 462, 1.5), (205, 452, 1), (118, 520, 1.1), (190, 500, 1), (160, 560, 1.1)))
            + '<g style="mix-blend-mode:screen"><ellipse cx="655" cy="1060" rx="105" ry="80" fill="url(#g-braise)" opacity=".45"/>'
            '<ellipse cx="641" cy="872" rx="96" ry="62" fill="url(#g-vert)" opacity=".5"/></g>')


def defs():
    def flou(n, d):
        return f'<filter id="{n}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{d}"/></filter>'
    def relief(n, az, deplace, flouA, bruit, freq, surf, k1, el=48, coul='#ffffff', graine=2):
        """Donne du relief à des formes : bords irréguliers, arrondis, grain de la matière, éclairés de biais."""
        return (f'<filter id="{n}" filterUnits="userSpaceOnUse" x="-10" y="-10" width="{L_ + 20}" height="{H_ + 20}" color-interpolation-filters="sRGB">'
                f'<feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="{graine}" result="o"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="o" scale="{deplace}" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                f'<feGaussianBlur in="d" stdDeviation="{flouA}" result="b"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="4" seed="{graine + 5}" result="g"/>'
                f'<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 -.3" result="ga"/>'
                f'<feComposite in="b" in2="ga" operator="arithmetic" k1="{bruit}" k2="{1 - bruit * .6:.2f}" k3="0" k4="0" result="haut"/>'
                f'<feDiffuseLighting in="haut" surfaceScale="{surf}" diffuseConstant="1.25" lighting-color="{coul}" result="lum"><feDistantLight azimuth="{az}" elevation="{el}"/></feDiffuseLighting>'
                f'<feComposite in="d" in2="lum" operator="arithmetic" k1="{k1}" k2="{1.02 - k1 * .92:.2f}" k3="0" k4="0" result="f"/>'
                f'<feComposite in="f" in2="d" operator="in"/></filter>')
    def rad(n, cx, cy, ra, st, fx=''):
        return f'<radialGradient id="{n}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{ra}" {fx}>' + ''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a, c, o in st) + '</radialGradient>'
    def loc(n, st):
        return f'<radialGradient id="{n}">' + ''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a, c, o in st) + '</radialGradient>'
    return ('<defs>'
            + flou('flou1', .7) + flou('flou2', 1.8) + flou('flou4', 4) + flou('flou8', 8) + flou('flou14', 16)
            + relief('pierre-g', 320, 3.4, 2.4, .1, '.09', 3.2, .72, graine=3) + relief('pierre-d', 340, 3.4, 2.4, .1, '.09', 3.2, .72, graine=8)
            + relief('pierre-c', 235, 3.4, 2.4, .13, '.1', 3.6, .75, graine=12)
            + relief('bois', 250, 1.6, 1.1, .12, '.05', 2.6, .75, graine=21)
            + relief('tissu', 200, 3, 1.4, .1, '.6', 1.6, .5, graine=31) + relief('tapis', 230, 1.5, .8, .5, '.5', 3, .9, graine=41)
            + relief('terre', 220, 1.5, 3, .1, '.08', 4, .5, graine=51)
            + '<linearGradient id="g-nuit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101B3E"/><stop offset=".55" stop-color="#27407A"/><stop offset="1" stop-color="#4A6CA4"/></linearGradient>'
            '<linearGradient id="g-brume" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A8CC0" stop-opacity="0"/><stop offset="1" stop-color="#7A9ACA" stop-opacity=".6"/></linearGradient>'
            '<linearGradient id="g-mortier" x1="0" x2="1"><stop offset="0" stop-color="#5A4E46"/><stop offset=".4" stop-color="#A0907F"/><stop offset="1" stop-color="#6A5848"/></linearGradient>'
            '<linearGradient id="g-terre" x1="0" x2="1"><stop offset="0" stop-color="#3A2A20"/><stop offset=".55" stop-color="#8A6A4C"/><stop offset="1" stop-color="#5A4230"/></linearGradient>'
            '<linearGradient id="g-buche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9A5E36"/><stop offset=".5" stop-color="#6A3E24"/><stop offset="1" stop-color="#2E180E"/></linearGradient>'
            + loc('g-lune', [(0, '#E8EEFF', .75), (.4, '#B8C8F0', .25), (1, '#B8C8F0', 0)])
            + loc('g-bougie', [(0, '#FFE0A0', .85), (.3, '#FFB860', .35), (1, '#FF9A40', 0)])
            + loc('g-braise', [(0, '#FFB050', .85), (.5, '#FF7A2A', .4), (1, '#FF6A20', 0)])
            + loc('g-feu-sol', [(0, '#FF9A48', .32), (1, '#FF8A3A', 0)])
            + loc('g-vert', [(0, '#8CFF8A', .75), (.5, '#4AD05A', .3), (1, '#4AD05A', 0)])
            + '<radialGradient id="g-potion" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#D4FFB8"/><stop offset=".5" stop-color="#6ADC5E"/><stop offset="1" stop-color="#2C8A3A"/></radialGradient>'
            '<radialGradient id="g-fonte" cx=".34" cy=".3" r=".85"><stop offset="0" stop-color="#6A6478"/><stop offset=".4" stop-color="#332D3C"/><stop offset="1" stop-color="#0E0A12"/></radialGradient>'
            + rad('g-ombre', 520, 800, 900, [(0, '#FFF6E8', 1), (.4, '#DDCCD0', 1), (.8, '#A496AE', 1), (1, '#786C90', 1)])
            + rad('g-vignette', 400, 740, 860, [(0, '#FFFFFF', 1), (.62, '#FFFFFF', 1), (.86, '#B8AABC', 1), (1, '#6A5C74', 1)])
            + rad('g-feu', 652, 1050, 520, [(0, '#FFC884', .9), (.3, '#FFA050', .55), (.65, '#FF9040', .22), (1, '#FF8A3A', 0)])
            + rad('g-manteau', 610, 560, 260, [(0, '#FFD08A', .55), (1, '#FFB060', 0)])
            + rad('g-feu2', 652, 1050, 460, [(0, '#FF8A3A', .24), (.4, '#C05A2A', .1), (1, '#80381A', 0)])
            + rad('g-lune2', 176, 520, 330, [(0, '#5A7ACA', .26), (.5, '#3A5AA0', .12), (1, '#3A5AA0', 0)])
            + '</defs>')


# ------------------------------------------------------------------ la chouette et le flacon (images séparées : ils changent)
def chouette(dort=False):
    """La chouette des neiges de trois quarts, plumage dessiné plume à plume ; éveillée avec sa bourse, ou endormie."""
    r = random.Random(9)
    s = []
    def plume(x, y, w, h, rot, c, b='#7E88A4', e=.7):
        return (f'<path transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" d="M{-w * .42:.1f} 0 C{-w * .66:.1f} {h * .5:.1f} {-w * .34:.1f} {h * .92:.1f} 0 {h:.1f} C{w * .34:.1f} {h * .92:.1f} {w * .66:.1f} {h * .5:.1f} {w * .42:.1f} 0Z" fill="{c}" stroke="{b}" stroke-width="{e}"/>')
    # queue
    for k, x in enumerate((30, 37, 44)):
        s.append(plume(x + 6, 138, 11, 38, 24 - k * 7, ('#B8C0D4', '#C8D0E0', '#D4DAE8')[k]))
    # corps
    corps = [(52, 66), (38, 88), (32, 116), (38, 144), (56, 160), (80, 164), (102, 158), (114, 140), (118, 114), (112, 88), (102, 68)]
    d = lisse(corps)
    s.append(f'<path d="{d}" fill="#E9EDF6" stroke="{TRAIT}" stroke-width="1.8"/><clipPath id="co"><path d="{d}"/></clipPath><g clip-path="url(#co)">')
    for row in reversed(range(12)):
        y = 60 + row * 8.6
        n = 9
        for k in range(n):
            x = 44 + (k + (.5 if row % 2 else 0)) * 9.4
            f = (x - 40) / 80
            c = mix(mix('#B4BED6', '#FFFFFF', min(1, f * 1.7)), '#FFEFD8', max(0, f - .6) * 1.1)
            s.append(plume(x + r.uniform(-1, 1), y + r.uniform(-1, 1), 10.5, 17, (x - 78) * -.2, c, '#B4BCD0', .5))
            s.append(f'<path d="M{x:.1f} {y + 5:.1f} v8" stroke="#C4CCDC" stroke-width=".6"/>')
            if r.random() < .14:
                s.append(f'<path d="M{x - 2:.1f} {y + 8:.1f} q2 2.6 4 0" stroke="#7E869C" stroke-width="1.1" fill="none" opacity=".7"/>')
    s.append('</g>')
    # aile
    aile = [(50, 74), (36, 92), (26, 118), (20, 146), (17, 163), (30, 158), (46, 146), (59, 126), (66, 102), (62, 82)]
    d = lisse(aile)
    s.append(f'<path d="{d}" fill="#C4CCDE" stroke="{TRAIT}" stroke-width="1.6"/><clipPath id="ai"><path d="{d}"/></clipPath><g clip-path="url(#ai)">')
    for k in range(7):
        s.append(plume(56 - k * 4.4, 104 + k * 3, 11, 62 - k * 2, 32 - k * 2.4, mix('#A6B0CA', '#E8ECF6', k / 7), '#6E7894', .8))
        s.append(f'<path d="M{54 - k * 4.4:.1f} {110 + k * 3} l{-22 + k * 1.4:.1f} {40 - k * 1.5:.1f}" stroke="#7E88A6" stroke-width=".6" opacity=".7"/>')
    for row in reversed(range(5)):
        for k in range(7):
            s.append(plume(64 - k * 6.2 - row * 2, 70 + row * 9 + k * 4, 10.5, 17, 24, mix('#C8D0E2', '#FFFFFF', r.uniform(.3, 1)), '#8C96B0', .6))
    s.append('</g>')
    # pattes
    for x in (74, 94):
        for q in (-6, 0, 6):
            s.append(f'<path d="M{x + q} 158 q{q * .4:.1f} 6 {q * .5:.1f} 11" stroke="{TRAIT}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M{x + q} 158 q{q * .4:.1f} 6 {q * .5:.1f} 10" stroke="#E6E2DC" stroke-width="4.8" stroke-linecap="round" fill="none"/><path d="M{x + q * 1.5:.1f} 168 q0 4 -1 6" stroke="#2A2430" stroke-width="2.2" stroke-linecap="round" fill="none"/>')
        s.append(f'<ellipse cx="{x}" cy="156" rx="13" ry="7" fill="#F4F4F6"/>' + ''.join(plume(x - 9 + k * 4.5, 151, 7, 11, 0, '#FBFBFD', '#A8B0C4', .5) for k in range(5)))
    # tête
    tete = [(80, 3), (57, 9), (43, 27), (41, 49), (51, 68), (70, 77), (92, 77), (111, 67), (120, 48), (117, 26), (103, 9)]
    d = lisse(tete)
    s.append(f'<ellipse cx="82" cy="78" rx="34" ry="8" fill="#5A6484" opacity=".45" filter="url(#ch-flou)"/>')
    s.append(f'<path d="{d}" fill="#F2F4FA" stroke="{TRAIT}" stroke-width="1.8"/><clipPath id="te"><path d="{d}"/></clipPath><g clip-path="url(#te)">')
    for _ in range(330):       # duvet
        a, q = r.uniform(0, 6.283), r.uniform(.45, 1.02)
        x, y = 82 + 41 * q * math.cos(a), 41 + 39 * q * math.sin(a)
        l = r.uniform(4, 8)
        f = (x - 42) / 78
        s.append(f'<path d="M{x:.1f} {y:.1f} l{l * math.cos(a) * .9:.1f} {l * math.sin(a) * .9:.1f}" stroke="{mix("#A4AECA", "#FFFFFF", min(1, f * 1.4 + r.uniform(-.2, .3)) if f > 0 else .1)}" stroke-width="{r.uniform(.8, 1.8):.1f}" stroke-linecap="round"/>')
    for _ in range(12):
        x, y = r.uniform(62, 106), r.uniform(8, 20)
        s.append(f'<path d="M{x:.1f} {y:.1f} q1.6 2.4 3.4 0" stroke="#8E96AC" stroke-width="1" fill="none" opacity=".7"/>')
    # disques du visage
    for x in (66, 101):
        s.append(f'<ellipse cx="{x}" cy="46" rx="18.5" ry="21" fill="#FFFFFF"/>')
        for k in range(34):
            a = 6.283 * k / 34
            s.append(f'<path d="M{x + 11 * math.cos(a):.1f} {46 + 12 * math.sin(a):.1f} L{x + r.uniform(16, 19) * math.cos(a):.1f} {46 + r.uniform(18, 21) * math.sin(a):.1f}" stroke="#C4CCDC" stroke-width=".9" opacity=".8"/>')
    s.append('</g>')
    if dort:
        for x in (66, 101):
            s.append(f'<ellipse cx="{x}" cy="46" rx="12" ry="11" fill="#EDF0F7"/><path d="M{x - 11} 45 Q{x} 55 {x + 11} 45" stroke="{TRAIT}" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M{x - 7} 49.6 l-2 3.4 M{x} 51 v4 M{x + 7} 49.6 l2 3.4" stroke="{TRAIT}" stroke-width="1.3" stroke-linecap="round"/><path d="M{x - 10} 39 Q{x} 34 {x + 10} 39" stroke="#C0C8DA" stroke-width="1.4" fill="none"/>')
    else:
        for x, k in ((66, .8), (101, -.4)):
            s.append(f'<circle cx="{x}" cy="45" r="12.4" fill="#1C1418"/><circle cx="{x}" cy="45" r="10.8" fill="url(#ch-iris)"/><circle cx="{x + k}" cy="45" r="7.4" fill="#0C080C"/><circle cx="{x - 2.6}" cy="41.4" r="2.7" fill="#fff"/><circle cx="{x + 3.4}" cy="48.4" r="1.2" fill="#fff" opacity=".8"/>'
                     f'<path d="M{x - 12} 37 Q{x} 27.5 {x + 12} 37" stroke="#A8B0C6" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"/>')
    s.append(f'<path d="M84 49 Q78 53 79 60 Q81 67 84 71 Q87 67 89 60 Q90 53 84 49Z" fill="#3A3440" stroke="{TRAIT}" stroke-width="1.3"/><path d="M82.6 53 Q81 58 82.6 63" stroke="#8E88A0" stroke-width="1.4" fill="none" stroke-linecap="round"/>')
    # lumière : lune à gauche en ombre bleue, feu à droite
    s.append('<g clip-path="url(#co)"><ellipse cx="42" cy="130" rx="34" ry="52" fill="#4A5688" opacity=".3" filter="url(#ch-flou)"/><ellipse cx="116" cy="118" rx="9" ry="40" fill="#FFB878" opacity=".38" filter="url(#ch-flou)"/><ellipse cx="80" cy="80" rx="36" ry="9" fill="#4A5688" opacity=".35" filter="url(#ch-flou)"/></g>'
             '<g clip-path="url(#te)"><ellipse cx="44" cy="54" rx="14" ry="34" fill="#4A5688" opacity=".28" filter="url(#ch-flou)"/><ellipse cx="119" cy="46" rx="6" ry="24" fill="#FFB878" opacity=".4" filter="url(#ch-flou)"/></g>')
    if not dort:       # la bourse
        s.append('<g transform="translate(118 172) scale(.86) translate(-116 -172)">')
        s.append(f'<ellipse cx="116" cy="171" rx="25" ry="5" fill="#0A0508" opacity=".5" filter="url(#ch-flou)"/>'
                 f'<path d="M108 124 Q88 138 91 156 Q94 171 116 171 Q139 171 141 155 Q143 138 124 124Z" fill="url(#ch-bourse)" stroke="{TRAIT}" stroke-width="1.8"/>'
                 '<path d="M108 128 Q99 142 101 160 M114 128 Q111 146 113 168 M120 128 Q126 144 125 166 M124 127 Q135 140 134 156" stroke="#5E0E18" stroke-width="1.5" fill="none" opacity=".75"/>'
                 '<path d="M104 134 Q95 146 97 156" stroke="#F08A8A" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".7"/>'
                 f'<path d="M106 125 Q98 113 104 110 Q109 113 112 109 Q116 113 121 109 Q124 113 129 110 Q134 113 126 125Z" fill="#B42A34" stroke="{TRAIT}" stroke-width="1.6"/>'
                 '<path d="M108 122 l-3 -9 M116 122 v-10 M123 122 l3 -9" stroke="#5E0E18" stroke-width="1.2" opacity=".8"/>'
                 f'<path d="M104 124 Q116 130 128 124" stroke="{TRAIT}" stroke-width="5.6" fill="none" stroke-linecap="round"/><path d="M104 124 Q116 130 128 124" stroke="#E0B050" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
                 '<path d="M127 125 q8 4 6 13 M125 126 q3 6 -1 12" stroke="#E0B050" stroke-width="1.9" fill="none" stroke-linecap="round"/>')
        s.append('</g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -4 160 182" width="160" height="182"><defs><filter id="ch-flou" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4"/></filter>'
            '<radialGradient id="ch-iris"><stop offset=".45" stop-color="#FFB400"/><stop offset=".8" stop-color="#FFD040"/><stop offset="1" stop-color="#B86A00"/></radialGradient>'
            '<radialGradient id="ch-bourse" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#D83A42"/><stop offset=".55" stop-color="#A81E2C"/><stop offset="1" stop-color="#560A16"/></radialGradient></defs>' + ''.join(s) + '</svg>\n')


def flacon(n):
    """Le flacon de la potion du jour : n ingrédients sur 4."""
    niv = (0, .13, .23, .33, .44)[n]
    c = ('#B45AD8', '#B45AD8', '#C050D0', '#D048C0', '#E040B0')[n]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 190" width="200" height="190">'
            + fiole(100, 150, 88, 'rond', c if n else None, niv, lueur=.18 + .12 * n if n else 0) + '</svg>\n')


def ecrire():
    dos = ICI / 'svg'
    corps = scene()
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L_} {H_}" width="{L_}" height="{H_}">{defs()}{corps}</svg>\n'
    (dos / 'salle-potions-source.svg').write_text(s, encoding='utf-8')
    (dos / 'chouette-bourse.svg').write_text(chouette(), encoding='utf-8')
    (dos / 'chouette-endormie.svg').write_text(chouette(True), encoding='utf-8')
    for n in range(5):
        (dos / f'flacon-{n}.svg').write_text(flacon(n), encoding='utf-8')
    return len(s)


if __name__ == '__main__':
    print('svg/salle-potions-source.svg', ecrire(), 'caractères')
