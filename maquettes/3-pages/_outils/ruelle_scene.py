"""La ruelle des boutiques, dessinée en vraie perspective (une rue pavée vue d'un peu haut).

Repère : x vers la droite, h vers le haut, z = distance à nous. Point de fuite au centre (378, 440).
Chaque façade a son « mur » m(a, h, d) : a de gauche à droite à l'écran, h la hauteur, d l'avancée vers la rue
(d négatif : à l'intérieur de la boutique). La même fonction boutique() dessine donc les trois devantures.

Ce script écrit svg/ruelle-source.svg (et svg/devanture-*-source.svg) ; rendre-salle.js en fait des images,
converties en webp dans objets/.
    python3 _outils/ruelle_scene.py
    node _outils/rendre-salle.js ruelle.png 1.5 ruelle-source.svg      (puis convertir en webp)
Les lettres des enseignes (police Cinzel, licence OFL) sont projetées une par une sur les façades.
"""
import math
import random
from pathlib import Path

import salle as M
from salle import TRAIT, bois, fiole, lisse, mix, pierre, poly, pts, ton, uid

ICI = Path(__file__).resolve().parent.parent
L_, H_ = 756, 1344
F_, CX, CY, CAM = 1000, 378, 440, 420
MUR = 210          # demi-largeur de la rue, au nu des façades
ZF = 1060          # distance de la façade de Célestine
ZB = 1077          # bout des deux maisons de côté
EVASE = .085       # la rue s'évase vers nous : les boutiques de côté se présentent un peu mieux


def ev(z):
    return (ZB - z) * EVASE


def P(x, h, z):
    return CX + F_ * x / z, CY + F_ * (CAM - h) / z


class Mur:
    def __init__(self, cote):
        self.cote = cote

    def __call__(self, a, h, d=0):
        if self.cote in 'gd':              # profondeurs un peu tassées : vues de biais, elles cacheraient tout
            d *= .36 if d < 0 else .72
        if self.cote == 'g':
            return P(-MUR - ev(a) + d, h, a)
        if self.cote == 'd':
            return P(MUR + ev(-a) - d, h, -a)
        if self.cote == 'plat':            # vue de face, sans perspective (devantures détachées)
            return a + 14 + d * .12, 306 - h + d * .1
        return P(a, h, ZF - d)

    def k(self, a, d=0):
        return 1 if self.cote == 'plat' else F_ / (a if self.cote == 'g' else -a if self.cote == 'd' else ZF - d)


G, D, C = Mur('g'), Mur('d'), Mur('f')


# ------------------------------------------------------------------ volumes
def aire(l):
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(l, l[1:] + l[:1])) / 2


def rect(m, a0, a1, h0, h1, d, fill, extra=''):
    return poly([m(a0, h1, d), m(a1, h1, d), m(a1, h0, d), m(a0, h0, d)], fill, extra)


def faces(m, a0, a1, h0, h1, d0, d1):
    return {'haut': [m(a0, h1, d0), m(a1, h1, d0), m(a1, h1, d1), m(a0, h1, d1)],
            'bas': [m(a0, h0, d1), m(a1, h0, d1), m(a1, h0, d0), m(a0, h0, d0)],
            'g': [m(a0, h1, d0), m(a0, h1, d1), m(a0, h0, d1), m(a0, h0, d0)],
            'd': [m(a1, h1, d1), m(a1, h1, d0), m(a1, h0, d0), m(a1, h0, d1)]}


LUM = {'haut': 1.3, 'bas': .42, 'g': .66, 'd': .66}


def boite(m, a0, a1, h0, h1, d0, d1, c, trait=1.1, veine=0, r=None):
    """Un volume qui sort du mur, avec ses côtés visibles."""
    s = ''
    bord = f'stroke="{TRAIT}" stroke-width="{trait}" stroke-linejoin="round"' if trait else ''
    for n, f in faces(m, a0, a1, h0, h1, d0, d1).items():
        if aire(f) > .2:
            s += poly(f, ton(c, LUM[n]), bord)
    if veine:
        return s + bois(plan(m, a0, a1, h1, h0, d1), c, r, veine, noeud=0, force=.5)
    s += rect(m, a0, a1, h0, h1, d1, c, bord)
    if trait:
        (x0, y0), (x1, y1) = m(a0, h1, d1), m(a1, h1, d1)
        s += f'<path d="M{x0:.1f} {y0 + 1.2:.1f} L{x1:.1f} {y1 + 1.2:.1f}" stroke="{ton(c, 1.45)}" stroke-width="1.1" opacity=".6"/>'
    return s


def plan(m, a0, a1, h1, h0, d):
    return lambda s, t: m(a0 + (a1 - a0) * s, h1 + (h0 - h1) * t, d)


def niche(m, a0, a1, h0, h1, d0, d1, cote, fond, sol, plafond):
    """Un creux : le fond, puis les faces intérieures qu'on peut voir."""
    s = rect(m, a0, a1, h0, h1, d1, fond)
    for n, f in faces(m, a0, a1, h0, h1, d1, d0).items():
        if aire(f) < -.2:
            s += poly(f, {'haut': plafond, 'bas': sol, 'g': cote, 'd': ton(cote, .85)}[n], f'stroke="{TRAIT}" stroke-width=".8"')
    return s


def panneau(m, a0, a1, h0, h1, d, c):
    """Panneau mouluré : filet sombre en haut à gauche, clair en bas à droite."""
    s = rect(m, a0, a1, h0, h1, d, ton(c, .82), f'stroke="{ton(c, .4)}" stroke-width="1.6"')
    e = min(6, (a1 - a0) * .14, (h1 - h0) * .18)
    q = [m(a0 + e, h1 - e, d), m(a1 - e, h1 - e, d), m(a1 - e, h0 + e, d), m(a0 + e, h0 + e, d)]
    s += poly(q, ton(c, .96), f'stroke="{ton(c, .5)}" stroke-width="1.1"')
    s += f'<path d="M{q[3][0]:.1f} {q[3][1]:.1f} L{q[2][0]:.1f} {q[2][1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f}" fill="none" stroke="{ton(c, 1.5)}" stroke-width="1.1" opacity=".7"/>'
    return s


# ------------------------------------------------------------------ lettres projetées
_police = None


def lettres(texte):
    """Contours des lettres (en unités de cadratin) et largeur totale."""
    global _police
    from fontTools.pens.basePen import BasePen
    from fontTools.ttLib import TTFont
    if _police is None:
        _police = TTFont(Path(__file__).resolve().parent / 'polices' / 'cinzel-latin-700-normal.woff2')
    gs, cmap, upm = _police.getGlyphSet(), _police.getBestCmap(), _police['head'].unitsPerEm

    class Plume(BasePen):
        def __init__(self, dx):
            super().__init__(gs); self.dx = dx; self.l = []

        def _moveTo(self, p):
            self.c = [p]; self.p0 = p

        def _lineTo(self, p):
            self.c.append(p); self.p0 = p

        def _curveToOne(self, a, b, c):
            p = self.p0
            for i in range(1, 7):
                t = i / 6; u = 1 - t
                self.c.append(tuple(u**3 * p[j] + 3 * u*u*t * a[j] + 3 * u*t*t * b[j] + t**3 * c[j] for j in (0, 1)))
            self.p0 = c

        def _closePath(self):
            self.l.append([((x + self.dx) / upm, y / upm) for x, y in self.c])
        _endPath = _closePath
    x, res = 0, []
    for ch in texte:
        g = gs[cmap[ord(ch)]]
        pl = Plume(x); g.draw(pl); res += pl.l
        x += g.width + upm * .05
    return res, (x - upm * .05) / upm


def ecrire(m, texte, a0, a1, hb, hc, d, fill='url(#g-or)', ombre=True):
    """Écrit le texte sur le mur, centré entre a0 et a1, hauteur de capitale hc - hb."""
    c, larg = lettres(texte)
    k = (hc - hb) / .7
    kx = min(k * (1 if m not in (G, D) else 3.2), (a1 - a0) / larg)   # vues de biais, les lettres sont étirées
    dep = (a0 + a1) / 2 - larg * kx / 2
    def trace(da=0, dh=0):
        return ''.join('M' + ' L'.join('{:.2f} {:.2f}'.format(*m(dep + x * kx + da, hb + y * k + dh, d)) for x, y in q) + 'Z' for q in c)
    s = f'<path d="{trace(1.2, -1.4)}" fill="#120A0A" opacity=".75"/>' if ombre else ''
    return s + f'<path d="{trace()}" fill="{fill}"/>'


# ------------------------------------------------------------------ petits objets (origine : au milieu, au sol)
def g_(x, y, k, corps, miroir=False, rot=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({-k if miroir else k:.3f} {k:.3f}) rotate({rot})">{corps}</g>'


def sur(m, a, h, d, corps, ech=1, **kw):
    x, y = m(a, h, d)
    return g_(x, y, m.k(a, d) * ech, corps, **kw)


def face(m, a, h, d, corps, ech=1):
    """Un dessin plaqué sur un plan parallèle au mur : il est donc tourné vers la rue, et non vers nous."""
    e = 12
    (x, y), (x1, y1), (x0, y0) = m(a, h, d), m(a + e, h, d), m(a - e, h, d)
    (u1, v1), (u0, v0) = m(a, h - e, d), m(a, h + e, d)
    q = [ech * v / (2 * e) for v in (x1 - x0, y1 - y0, u1 - u0, v1 - v0)]
    return f'<g transform="matrix({q[0]:.4f} {q[1]:.4f} {q[2]:.4f} {q[3]:.4f} {x:.1f} {y:.1f})">{corps}</g>'


def loin(m, l):
    """Range des positions de la plus lointaine à la plus proche."""
    return sorted(l, reverse=m.cote == 'g')


def au_sol(x, z, corps, ech=1, h=0, **kw):
    if h == HTR:            # sur un trottoir : on suit la rue qui s'évase
        x += math.copysign(ev(z), x)
    X, Y = P(x, h, z)
    return g_(X, Y, F_ / z * ech, corps, **kw)


def ombre(rx, ry=None, y=0, o=.5):
    return f'<ellipse cx="2" cy="{y}" rx="{rx}" ry="{ry or rx * .24:.1f}" fill="#0A0610" opacity="{o}" filter="url(#flou2)"/>'


T_ = f'stroke="{TRAIT}" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"'


def tige(d, w, c, lum=1.35):
    """Une barre (bois tourné, fer) : contour, couleur, reflet."""
    return (f'<path d="{d}" fill="none" stroke="{TRAIT}" stroke-width="{w + 1.8}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{ton(c, lum)}" stroke-width="{w * .28:.1f}" stroke-linecap="round" opacity=".7" transform="translate({-w * .2:.1f} {-w * .15:.1f})"/>')


def fleurs(r, w, h, couleurs, n=26, feuilles=30, y0=0):
    """Un buisson fleuri, tout en feuilles et en corolles."""
    s = [f'<ellipse cx="0" cy="{y0 - h * .45:.1f}" rx="{w * .46:.1f}" ry="{h * .46:.1f}" fill="#1E3A24"/>']
    for _ in range(feuilles):
        a, q = r.uniform(0, 6.283), r.uniform(.3, 1) ** .6
        x, y = math.cos(a) * w * .5 * q, y0 - h * .48 + math.sin(a) * h * .5 * q
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w * .075:.1f}" ry="{w * .035:.1f}" transform="rotate({r.uniform(-80, 80):.0f} {x:.1f} {y:.1f})" fill="{r.choice(("#3E6E3A", "#558A48", "#2E5630", "#6A9A52"))}" stroke="#16241A" stroke-width=".4"/>')
    for _ in range(n):
        a, q = r.uniform(0, 6.283), r.uniform(0, 1) ** .55
        x, y = math.cos(a) * w * .46 * q, y0 - h * .55 + math.sin(a) * h * .44 * q
        c = r.choice(couleurs); e = r.uniform(.75, 1.15) * w * .062
        s.append(''.join(f'<circle cx="{x + e * .75 * math.cos(1.2566 * p):.1f}" cy="{y + e * .75 * math.sin(1.2566 * p):.1f}" r="{e * .62:.1f}" fill="{ton(c, r.uniform(.85, 1.15))}"/>' for p in range(5))
                 + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{e * .36:.1f}" fill="#F6D66A"/>')
    return ''.join(s)


def pot_terre(w=26, h=24):
    return (ombre(w * .75, y=0) + f'<path d="M{-w * .42:.1f} {-h} L{-w * .32:.1f} -1 Q0 3 {w * .32:.1f} -1 L{w * .42:.1f} {-h}Z" fill="url(#g-pot)" {T_}/>'
            f'<path d="M{-w * .5:.1f} {-h - 1} V{-h - 7} H{w * .5:.1f} V{-h - 1} Q0 {-h + 3} {-w * .5:.1f} {-h - 1}Z" fill="url(#g-pot)" {T_}/><ellipse cx="0" cy="{-h - 7}" rx="{w * .5:.1f}" ry="3" fill="#3A2218" {T_}/>')


def pot_fleuri(r, cs, w=30):
    return pot_terre(w * .92, w * .8) + fleurs(r, w * 1.5, w * 1.15, cs, 24, 34, -w * .8)


def buis(r):
    s = pot_terre(26, 22) + tige('M0 -26 V-34', 3, '#6A4A30')
    s += '<circle cx="0" cy="-52" r="20" fill="#24482A"/>'
    for _ in range(130):
        a, q = r.uniform(0, 6.283), r.uniform(0, 1) ** .5 * 20
        x, y = q * math.cos(a), -52 + q * math.sin(a)
        l = .55 + .5 * (1 - (x + 20) / 40) + .35 * (-(y + 52) / 20)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2.6" ry="1.6" transform="rotate({r.uniform(0, 180):.0f} {x:.1f} {y:.1f})" fill="{ton("#4E8A48", max(.45, min(1.4, l)))}"/>'
    return s


def plante(r):
    s = pot_terre(30, 26)
    for k in range(15):
        a = -1.5708 + (k - 7) * .19 + r.uniform(-.05, .05); l = r.uniform(34, 46)
        x, y = l * math.cos(a), -30 + l * math.sin(a) * .95
        nx, ny = -math.sin(a) * 7, math.cos(a) * 7
        mx, my = x * .5, (-30 + y) / 2
        s += (f'<path d="M0 -30 Q{mx + nx:.1f} {my + ny:.1f} {x:.1f} {y:.1f} Q{mx - nx:.1f} {my - ny:.1f} 0 -30Z" fill="{ton("#3E7A3E", r.uniform(.75, 1.3))}" stroke="#14261A" stroke-width=".8"/>'
              f'<path d="M0 -30 L{x * .9:.1f} {-30 + (y + 30) * .9:.1f}" stroke="#9AC07A" stroke-width=".7" opacity=".7"/>')
    return s


def lanterne(w=1.0):
    """Lanterne de fer forgé (origine : le haut de la cage), avec son verre allumé."""
    return ('<circle cx="0" cy="20" r="46" fill="url(#g-halo)" opacity=".6"/>'
            f'<path d="M-13 8 L-8.5 36 H8.5 L13 8Z" fill="url(#g-verre)" stroke="#120C10" stroke-width="2.4" stroke-linejoin="round"/>'
            '<ellipse cx="0" cy="24" rx="4.6" ry="8" fill="#FFFBE0"/><path d="M-4.4 8 L-3 36 M4.4 8 L3 36" stroke="#120C10" stroke-width="1.5"/>'
            '<path d="M-15 8 H15 L9 -1 H-9Z" fill="#2A2228" stroke="#120C10" stroke-width="1.6" stroke-linejoin="round"/><path d="M-6 -1 Q0 -9 6 -1Z" fill="#3A3036" stroke="#120C10" stroke-width="1.4"/><circle cx="0" cy="-8" r="2.2" fill="#2A2228" stroke="#120C10" stroke-width="1"/>'
            '<path d="M-9.5 36 H9.5 L7 41 H-7Z" fill="#2A2228" stroke="#120C10" stroke-width="1.5" stroke-linejoin="round"/><path d="M-13 6 H12" stroke="#8A7A70" stroke-width="1" opacity=".7"/>')


def bras(sens, l=30):
    """Potence à volute : part du mur (à x = sens * l) et porte la lanterne à l'origine."""
    x = sens * l
    return (tige(f'M{x} 4 V-26 M{x} -16 Q{x * .5:.1f} -34 0 -26 V-10', 3, '#2E262C', 2.2)
            + tige(f'M{x} -2 Q{x * .6:.1f} -4 {x * .55:.1f} -14 Q{x * .52:.1f} -21 {x * .7:.1f} -20 Q{x * .8:.1f} -18 {x * .72:.1f} -14', 1.8, '#2E262C', 2.2))


# --- mobilier
BOIS, ACAJOU = '#7E5232', '#6A3222'


def chaise(cousin='#C8A060', rempaille=True):
    s = ombre(25, 6, -2)
    s += tige('M-15 -40 L-19 -1', 3.6, BOIS) + tige('M15 -42 L19 -5', 3.4, BOIS)
    s += tige('M-15 -42 Q-19 -70 -14 -92 M15 -42 Q19 -70 14 -92', 4, BOIS)
    s += tige('M-14 -92 Q0 -101 14 -92', 5, BOIS) + tige('M-15 -72 Q0 -78 15 -72', 3, BOIS)
    s += f'<path d="M-7 -76 Q0 -86 7 -76 Q4 -58 0 -52 Q-4 -58 -7 -76Z" fill="{ton(BOIS, .9)}" {T_}/>'
    s += f'<path d="M-22 -40 Q0 -31 22 -40 L17 -50 Q0 -54 -17 -50Z" fill="{cousin}" {T_}/><path d="M-22 -40 Q0 -31 22 -40 V-35 Q0 -26 -22 -35Z" fill="{BOIS}" {T_}/>'
    if rempaille:
        s += ''.join(f'<path d="M{-18 + k * 4} -47 L{-12 + k * 4} -38" stroke="#8A6430" stroke-width=".6"/><path d="M{18 - k * 4} -47 L{12 - k * 4} -38" stroke="#8A6430" stroke-width=".6"/>' for k in range(8))
    s += tige('M-16 -36 Q-20 -18 -17 -1 M16 -36 Q21 -18 18 -3', 4, BOIS) + tige('M-17 -17 H17', 2.2, BOIS)
    return s


def pile_tissus(cs=('#8A5AA0', '#D8B8A0', '#4A8A7A', '#C06A5A', '#E0C890')):
    s = ''
    for k, c in enumerate(cs):
        y = -k * 6
        s += f'<path d="M-17 {y} Q-20 {y - 3.5} -17 {y - 7} H15 Q19 {y - 3.5} 15 {y}Z" fill="{c}" {T_}/><path d="M-15 {y - 2.4} H15 M-15 {y - 4.6} H15" stroke="{ton(c, .6)}" stroke-width=".7"/>'
    return s


def rouleau(l, d, c, c2, motif=0):
    """Un rouleau de tissu debout, haut de l, diamètre d."""
    i = uid('r')
    s = f'<linearGradient id="{i}" x1="0" x2="1"><stop offset="0" stop-color="{ton(c, .5)}"/><stop offset=".35" stop-color="{ton(c, 1.22)}"/><stop offset="1" stop-color="{ton(c, .45)}"/></linearGradient>'
    s += f'<path d="M{-d / 2} {-l} V0 Q0 {d * .3:.1f} {d / 2} 0 V{-l}Z" fill="url(#{i})" {T_}/>'
    for k in range(int(l / 7)):
        y = -5 - k * 7
        s += (f'<path d="M{-d / 2 + .8} {y} q{d * .25:.1f} 2.6 {d / 2 - .8:.1f} 2.4 t{d / 2 - .8:.1f} -2.4" stroke="{c2}" stroke-width="1.3" fill="none" opacity=".8"/>' if motif == 0
              else f'<circle cx="{(-.2 if k % 2 else .22) * d:.1f}" cy="{y}" r="1.5" fill="{c2}" opacity=".9"/>')
    return s + f'<ellipse cx="0" cy="{-l}" rx="{d / 2}" ry="{d * .24:.1f}" fill="{ton(c, 1.15)}" {T_}/><ellipse cx="0" cy="{-l}" rx="{d * .26:.1f}" ry="{d * .12:.1f}" fill="none" stroke="{ton(c, .45)}" stroke-width="1"/><ellipse cx="0" cy="{-l}" rx="{d * .1:.1f}" ry="{d * .05:.1f}" fill="#2A1810"/>'


def rouleaux_couches(r, cs, l=64, d=15):
    """Pile de rouleaux couchés : on voit le bout enroulé en spirale."""
    s = ''
    for x, y, c in cs:
        i = uid('r')
        s += (f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ton(c, .8)}"/><stop offset=".3" stop-color="{ton(c, 1.25)}"/><stop offset="1" stop-color="{ton(c, .4)}"/></linearGradient>'
              f'<path d="M{x} {y - d / 2:.1f} L{x + l} {y - d / 2 - 11:.1f} A{d * .3:.1f} {d / 2} 0 0 1 {x + l} {y + d / 2 - 11:.1f} L{x} {y + d / 2:.1f}Z" fill="url(#{i})" {T_}/>')
        for k in range(6):
            a = x + 8 + k * 9.5; b = y - (a - x) / l * 11
            s += f'<path d="M{a:.1f} {b - d * .42:.1f} q3.4 {d * .4:.1f} 0 {d * .8:.1f}" stroke="{ton(c, 1.5)}" stroke-width="1.1" fill="none" opacity=".55"/>'
        s += (f'<ellipse cx="{x}" cy="{y}" rx="{d * .34:.1f}" ry="{d / 2}" fill="{ton(c, 1.2)}" {T_}/><ellipse cx="{x}" cy="{y}" rx="{d * .2:.1f}" ry="{d * .32:.1f}" fill="none" stroke="{ton(c, .5)}" stroke-width="1.1"/>'
              f'<ellipse cx="{x}" cy="{y}" rx="{d * .08:.1f}" ry="{d * .14:.1f}" fill="#2A1810"/>')
    return s


def panier(r):
    s = ombre(27, 7)
    for x, l, c, c2, a in ((-10, 38, '#D07A8A', '#F6E0D0', -5), (10, 38, '#7A5AA0', '#E8D8F0', 5), (0, 42, '#4E8A8E', '#E6D090', 0)):
        s += g_(x, -14, 1, rouleau(l, 10, c, c2, int(l) % 2), rot=a)
    s += '<path d="M-22 -30 Q0 -22 22 -30 L18 -2 Q0 5 -18 -2Z" fill="#A87A44" ' + T_ + '/>'
    for j in range(5):
        for k in range(10):
            x = -20 + k * 4.4 + (2.2 if j % 2 else 0); y = -25 + j * 5.2
            if abs(x) < 20 - j * .8:
                s += f'<path d="M{x - 2:.1f} {y:.1f} q2 2.4 4 0" stroke="{("#6E4A24", "#D8AC6A")[(j + k) % 2]}" stroke-width="1.5" fill="none"/>'
    return s + tige('M-23 -30 Q0 -21 23 -30', 3.4, '#B88A50')


def caisse(w=44, h=28, p=9):
    s = ombre(w * .6, 7)
    s += f'<path d="M{-w / 2} {-h} l{p} -8 H{w / 2 + p} l{-p} 8Z" fill="#A87A4C" {T_}/><path d="M{w / 2} {-h} l{p} -8 V-7 L{w / 2} 0Z" fill="#5E3E26" {T_}/>'
    for k in range(3):
        s += f'<rect x="{-w / 2}" y="{-h + k * h / 3:.1f}" width="{w}" height="{h / 3:.1f}" fill="{ton("#8E6238", (1.05, .95, 1)[k])}" {T_}/><path d="M{-w / 2 + 6} {-h + (k + .4) * h / 3:.1f} q10 2 20 0 t14 1" stroke="#4E321C" stroke-width=".7" fill="none"/>'
    return s + ''.join(f'<rect x="{x}" y="{-h}" width="5" height="{h}" fill="#9A6E42" {T_}/>' for x in (-w / 2, w / 2 - 5))


def pendule():
    """Petite pendule de cheminée dorée."""
    return ('<path d="M-13 0 H13 V-5 H-13Z M-11 -5 V-26 Q0 -40 11 -26 V-5Z" fill="url(#g-laiton)" ' + T_ + '/><path d="M-3 -36 Q0 -45 3 -36" fill="none" stroke="#C89A40" stroke-width="2.2"/>'
            '<circle cx="0" cy="-21" r="8" fill="#FBF2D8" ' + T_ + '/><path d="M0 -21 V-26.5 M0 -21 L4 -19" stroke="#2A1810" stroke-width="1.3"/>'
            + ''.join(f'<circle cx="{6.4 * math.cos(k * .5236):.1f}" cy="{-21 + 6.4 * math.sin(k * .5236):.1f}" r=".5" fill="#2A1810"/>' for k in range(12)) + '<rect x="-6" y="-11" width="12" height="4" fill="#8A6224" ' + T_ + '/>')


def comtoise():
    c = '#7A4426'
    return (ombre(17, 4) + f'<path d="M-15 0 V-14 H15 V0Z" fill="{c}" {T_}/><path d="M-12 -14 V-78 H12 V-14Z" fill="{ton(c, 1.1)}" {T_}/><path d="M-16 -78 V-112 Q0 -128 16 -112 V-78Z" fill="{ton(c, 1.15)}" {T_}/>'
            '<circle cx="0" cy="-97" r="12" fill="#FBF2D8" stroke="#C89A40" stroke-width="2.4"/><circle cx="0" cy="-97" r="12" fill="none" ' + T_ + '/><path d="M0 -97 V-105 M0 -97 L6 -94" stroke="#2A1810" stroke-width="1.5"/>'
            '<path d="M-7 -20 V-70 H7 V-20Z" fill="#2E1810" ' + T_ + '/><path d="M0 -70 V-36" stroke="#C89A40" stroke-width="1.4"/><circle cx="0" cy="-34" r="5" fill="url(#g-laiton)" ' + T_ + '/><path d="M-6 -68 L-2 -24" stroke="#fff" stroke-width="1.4" opacity=".25"/>')


def cadre(w, h, fond, incl=0):
    i = uid('k')
    return (f'<g transform="skewY({incl})"><rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="url(#g-laiton)" {T_}/><rect x="{-w / 2 + 3}" y="{-h + 3}" width="{w - 6}" height="{h - 6}" fill="none" stroke="#7A5420" stroke-width="1"/>'
            f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ton(fond, 1.4)}"/><stop offset="1" stop-color="{ton(fond, .6)}"/></linearGradient><rect x="{-w / 2 + 5}" y="{-h + 5}" width="{w - 10}" height="{h - 10}" fill="url(#{i})" {T_}/></g>')


def tableau(w, h, r):
    x0, y0 = -w / 2 + 5, -h + 5
    s = cadre(w, h, '#8AA8B8')
    return s + (f'<path d="M{x0} {y0 + (h - 10) * .55:.1f} q{w * .2:.1f} -8 {w * .4:.1f} -1 t{w * .5 - 10 + w * .1:.1f} -2 V{-5} H{x0}Z" fill="#6A8A5A"/><path d="M{x0 + w * .3:.1f} -5 q2 {-h * .22:.1f} {w * .14:.1f} {-h * .3:.1f}" stroke="#E0D0A0" stroke-width="2.4" fill="none"/><circle cx="{w * .2:.1f}" cy="{y0 + 8}" r="3" fill="#FFF0C0"/>')


def lampe():
    """Lampe à abat-jour de verre coloré."""
    s = '<circle cx="0" cy="-40" r="34" fill="url(#g-halo)"/>' + tige('M0 0 V-34', 3, '#8A6A30') + f'<path d="M-9 0 Q0 -7 9 0Z" fill="#8A6A30" {T_}/>'
    s += f'<path d="M-19 -32 Q-17 -52 0 -56 Q17 -52 19 -32 Q9 -28 0 -30 Q-9 -28 -19 -32Z" fill="#E8C870" {T_}/>'
    for k, c in enumerate(('#5AA07A', '#E8A850', '#C85A5A', '#5AA07A', '#E8A850')):
        x = -15 + k * 7.5
        s += f'<path d="M{x:.1f} -31.5 Q{x * .8:.1f} -46 {x * .15:.1f} -55" stroke="#3A2A18" stroke-width=".9" fill="none"/><ellipse cx="{x + 1:.1f}" cy="-37" rx="2.6" ry="3" fill="{c}" opacity=".9"/>'
    return s


def gueridon():
    return ombre(18, 4) + tige('M0 -2 V-30 M0 -10 Q-10 -6 -13 0 M0 -10 Q10 -6 13 0', 3, ACAJOU) + f'<ellipse cx="0" cy="-32" rx="20" ry="4.6" fill="{ton(ACAJOU, 1.4)}" {T_}/><path d="M-20 -32 a20 4.6 0 0 0 40 0 v3 a20 4.6 0 0 1 -40 0Z" fill="{ACAJOU}" {T_}/>'


def fauteuil(r):
    """Bergère tapissée d'un tissu à fleurs."""
    t = '#E8D8B8'
    s = ombre(34, 7) + tige('M-24 -16 Q-28 -8 -26 -1 M24 -16 Q28 -8 26 -1 M-13 -18 L-14 -5 M13 -18 L14 -5', 4, BOIS)
    corps = [('M-25 -30 Q-32 -72 -22 -88 Q0 -104 22 -88 Q32 -72 25 -30Z', 1), ('M-24 -34 Q0 -44 24 -34 L28 -20 Q0 -10 -28 -20Z', 1.08),
             ('M-36 -50 Q-34 -58 -26 -55 Q-22 -40 -26 -18 Q-34 -18 -34 -30Z', .92), ('M36 -50 Q34 -58 26 -55 Q22 -40 26 -18 Q34 -18 34 -30Z', .86)]
    i = uid('f')
    s += f'<clipPath id="{i}">' + ''.join(f'<path d="{d}"/>' for d, _ in corps) + '</clipPath>'
    s += ''.join(f'<path d="{d}" fill="{ton(t, q)}" {T_}/>' for d, q in corps)
    s += f'<g clip-path="url(#{i})">'
    for _ in range(44):
        x, y = r.uniform(-34, 34), r.uniform(-94, -16)
        c = r.choice(('#B84A5A', '#D88A8A', '#4E7A5A', '#C89A4A'))
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(1.4, 2.6):.1f}" fill="{c}"/><path d="M{x:.1f} {y:.1f} q3 2 5 0" stroke="#4E7A5A" stroke-width="1" fill="none"/>'
    s += '<path d="M20 -90 Q34 -60 26 -18 L40 -10 V-96Z" fill="#5A3A2A" opacity=".25"/></g>'
    s += tige('M-24 -32 Q-32 -72 -22 -88 Q0 -106 22 -88 Q32 -72 24 -32', 3, BOIS) + tige('M-28 -19 Q0 -9 28 -19', 3.4, BOIS)
    return s


def cage():
    o = '#B8904A'
    s = ombre(20, 5) + f'<path d="M-18 -4 V-1 Q0 5 18 -1 V-4Z" fill="{o}" {T_}/>'
    for x in (-18, -13.5, -9, -4.5, 0, 4.5, 9, 13.5, 18):
        s += f'<path d="M{x} -4 V-34 Q{x * .9:.1f} -52 0 -56" stroke="{TRAIT}" stroke-width="2" fill="none"/><path d="M{x} -4 V-34 Q{x * .9:.1f} -52 0 -56" stroke="{o}" stroke-width="1.1" fill="none"/>'
    for y in (-5, -20, -34):
        s += f'<ellipse cx="0" cy="{y}" rx="18" ry="4" fill="none" stroke="{TRAIT}" stroke-width="2.4"/><ellipse cx="0" cy="{y}" rx="18" ry="4" fill="none" stroke="{ton(o, 1.2)}" stroke-width="1.4"/>'
    return s + f'<circle cx="0" cy="-60" r="4" fill="none" stroke="{TRAIT}" stroke-width="3"/><circle cx="0" cy="-60" r="4" fill="none" stroke="{o}" stroke-width="1.6"/>' + tige('M-9 -22 H9', 1.4, o)


def vase(c, h=26):
    i = uid('v')
    return (f'<linearGradient id="{i}" x1="0" x2="1"><stop offset="0" stop-color="{ton(c, .7)}"/><stop offset=".35" stop-color="{ton(c, 1.4)}"/><stop offset="1" stop-color="{ton(c, .5)}"/></linearGradient>'
            f'<path d="M-4 0 H4 Q11 {-h * .35:.1f} 7 {-h * .62:.1f} Q3 {-h * .78:.1f} 5 {-h} H-5 Q-3 {-h * .78:.1f} -7 {-h * .62:.1f} Q-11 {-h * .35:.1f} -4 0Z" fill="url(#{i})" {T_}/><path d="M-7 {-h * .5:.1f} Q0 {-h * .44:.1f} 7 {-h * .5:.1f}" stroke="{ton(c, .4)}" stroke-width="1.2" fill="none"/>')


CADRAN = ('<circle r="11.5" fill="#FBF2D8" stroke="#C89A40" stroke-width="3"/><circle r="13" fill="none" stroke="#1C1220" stroke-width="1"/>'
          '<path d="M0 0 V-8 M0 0 L5.6 3" stroke="#2A1810" stroke-width="1.8" stroke-linecap="round"/>'
          + ''.join(f'<circle cx="{8.8 * math.cos(k * .5236):.1f}" cy="{8.8 * math.sin(k * .5236):.1f}" r=".9" fill="#2A1810"/>' for k in range(12)))


def comtoise_v(m, a, h, d):
    """Horloge comtoise adossée au mur, tournée vers la rue."""
    c = '#7E4628'
    s = boite(m, a - 17, a + 17, h, h + 16, d, d + 26, c) + boite(m, a - 13, a + 13, h + 16, h + 60, d + 3, d + 22, ton(c, 1.08))
    s += rect(m, a - 8, a + 8, h + 21, h + 55, d + 22.3, '#3A1E12', f'stroke="{ton(c, 1.5)}" stroke-width="1"')
    s += face(m, a, h + 55, d + 22.6, '<path d="M0 1 V22" stroke="#E0B050" stroke-width="1.6"/><circle cy="25" r="5" fill="url(#g-laiton)" stroke="#1C1220" stroke-width=".8"/>')
    s += boite(m, a - 17, a + 17, h + 60, h + 90, d, d + 26, ton(c, 1.12)) + boite(m, a - 20, a + 20, h + 90, h + 95, d - 2, d + 30, ton(c, 1.25))
    return s + face(m, a, h + 75, d + 26.4, CADRAN)


def commode_v(m, a0, a1, h, d, c='#8A5230'):
    """Commode à tiroirs, de face pour qui passe dans la rue."""
    s = ''.join(boite(m, a, a + 5, h, h + 7, e, e + 5, ton(c, .8), .8) for a in loin(m, (a0 + 1, a1 - 6)) for e in (d + 2, d + 24))
    s += boite(m, a0, a1, h + 6, h + 34, d, d + 30, c) + boite(m, a0 - 3, a1 + 3, h + 34, h + 38, d - 1, d + 33, ton(c, 1.25))
    n = 3
    for k in range(n):
        b0, b1 = a0 + (a1 - a0) * k / n + 2.5, a0 + (a1 - a0) * (k + 1) / n - 2.5
        for t in (0, 1):
            s += rect(m, b0, b1, h + 9 + t * 12.5, h + 19 + t * 12.5, d + 30.3, ton(c, 1.12), f'stroke="{ton(c, .45)}" stroke-width="1.2"')
            x, y = m((b0 + b1) / 2, h + 14 + t * 12.5, d + 32); q = m.k((b0 + b1) / 2)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.7 * q:.1f}" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width=".6"/>'
    return s


def pendule_v(m, a, h, d):
    return (boite(m, a - 12, a + 12, h, h + 4, d, d + 14, '#C89A48', .9) + boite(m, a - 9, a + 9, h + 4, h + 24, d + 2, d + 12, '#D8AE58', .9)
            + boite(m, a - 11, a + 11, h + 24, h + 27, d, d + 14, '#E0BC68', .9) + face(m, a, h + 14, d + 12.4, CADRAN, .62))


def tableau_v(m, a, h, d, w, ht, r):
    """Un tableau pendu par deux cordons au rail du mur."""
    return face(m, a, h, d, f'<path d="M{-w * .36:.1f} {-ht} L0 {-ht - 13} L{w * .36:.1f} {-ht}" fill="none" stroke="#5A3A20" stroke-width="1.3"/><circle cy="{-ht - 13}" r="2" fill="url(#g-laiton)" {T_}/>' + tableau(w, ht, r))


def chaise_v(m, a, h, c='#8A5A36'):
    """Une chaise cannée, le dos contre la boutique, tournée vers la rue."""
    l, d0, d1 = 19, 26, 62
    p = lambda b, e, h0, h1, q=c: boite(m, b - 2.2, b + 2.2, h + h0, h + h1, e - 2.4, e + 2.4, q, .9)
    x, y = m(a, h, (d0 + d1) / 2)
    s = f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="{27 * m.k(a):.1f}" ry="{9 * m.k(a):.1f}" fill="#0A0610" opacity=".45" filter="url(#flou2)"/>'
    lo, pr = loin(m, (a - l + 2, a + l - 2))
    s += p(lo, d0, 0, 42) + p(lo, d1, 0, 42) + boite(m, min(lo, pr), max(lo, pr), h + 14, h + 17, d0 - 1, d0 + 1, c, .8)
    s += boite(m, lo - 1, lo + 1, h + 18, h + 21, d0, d1, c, .8) + p(pr, d0, 0, 42) + boite(m, pr - 1, pr + 1, h + 18, h + 21, d0, d1, c, .8) + p(pr, d1, 0, 42)
    # dossier
    s += p(lo, d0, 42, 92) + boite(m, a - 5, a + 5, h + 50, h + 86, d0 - 1, d0 + 1, ton(c, 1.05), .9)
    s += boite(m, a - l + 2, a + l - 2, h + 52, h + 56, d0 - 1.4, d0 + 1.4, c, .8) + boite(m, a - l - 1, a + l + 1, h + 84, h + 94, d0 - 2, d0 + 2.4, ton(c, 1.15), .9) + p(pr, d0, 42, 86)
    # assise cannée
    s += boite(m, a - l, a + l, h + 40, h + 45, d0 - 2, d1 + 3, ton(c, 1.1), .9)
    b = lambda u, v: m(a - l + 3 + (2 * l - 6) * u, h + 45.4, d0 + 2 + (d1 - d0 - 2) * v)
    s += poly([b(0, 0), b(1, 0), b(1, 1), b(0, 1)], '#E0BC78', f'stroke="{TRAIT}" stroke-width=".7"')
    for k in range(1, 7):
        for u0, v0, u1, v1 in ((k / 7, 0, k / 7, 1), (0, k / 7, 1, k / 7)):
            (xa, ya), (xb, yb) = b(u0, v0), b(u1, v1)
            s += f'<path d="M{xa:.1f} {ya:.1f} L{xb:.1f} {yb:.1f}" stroke="#9A7038" stroke-width=".8" opacity=".8"/>'
    return s


def pile_v(m, a, h, d, cs, l=36, p=24):
    """Tissus pliés, bien empilés, la tranche vers la rue."""
    s = ''
    for k, c in enumerate(cs):
        y = h + k * 7
        s += boite(m, a - l / 2, a + l / 2, y, y + 6.6, d, d + p, c, .9)
        for t in (2.2, 4.4):
            s += rect(m, a - l / 2 + 1, a + l / 2 - 1, y + t, y + t + .6, d + p + .3, ton(c, .6))
    return s


def charrette(r):
    """Le petit chariot de livres devant chez Célestine."""
    s = ombre(46, 8, 1)
    cs = ('#9E3346', '#3B6FB5', '#C9A04A', '#3E7C59', '#7A4E9A', '#C8693E', '#4E8A8A', '#D8C8A0')
    x = -33
    k = 0
    while x < 30:
        w, h = r.uniform(5, 8), r.uniform(12, 19)
        s += f'<rect x="{x:.1f}" y="{-32 - h:.1f}" width="{w:.1f}" height="{h + 6:.1f}" fill="{cs[k % 8]}" {T_}/><path d="M{x + 1:.1f} {-29 - h:.1f} h{w - 2:.1f} M{x + 1:.1f} {-36:.1f} h{w - 2:.1f}" stroke="#F0D890" stroke-width="1"/>'
        x += w; k += 1
    s += g_(4, -48, 1, '<rect x="-12" y="-5" width="24" height="5" fill="#8A3A4A" ' + T_ + '/><rect x="-10" y="-10" width="21" height="5" fill="#C9A04A" ' + T_ + '/><path d="M-11 -2.4 h22" stroke="#F0E4C0" stroke-width="1.4"/>', rot=-4)
    for j in range(3):
        s += f'<rect x="-40" y="{-33 + j * 8}" width="78" height="8" fill="{ton("#8A5C34", (1.1, .98, 1.04)[j])}" {T_}/><path d="M-34 {-29 + j * 8} q18 2 36 0 t30 1" stroke="#4E321C" stroke-width=".8" fill="none"/>'
    s += ''.join(f'<rect x="{x}" y="-34" width="5" height="26" fill="#9A6A3E" {T_}/>' for x in (-40, -3, 33)) + tige('M38 -30 L54 -38', 3, '#8A5C34')
    for x in (-25, 24):
        s += f'<circle cx="{x}" cy="-9" r="10.5" fill="none" stroke="{TRAIT}" stroke-width="5"/><circle cx="{x}" cy="-9" r="10.5" fill="none" stroke="#7A5230" stroke-width="3"/>'
        s += ''.join(f'<path d="M{x} -9 L{x + 10 * math.cos(q * .7854):.1f} {-9 + 10 * math.sin(q * .7854):.1f}" stroke="#7A5230" stroke-width="1.8"/>' for q in range(8)) + f'<circle cx="{x}" cy="-9" r="3" fill="#4A3020" {T_}/>'
    return s


def chat():
    """Le chat noir endormi, tout en rondeur."""
    n = '#241E2A'
    return ('<ellipse cx="0" cy="1" rx="30" ry="3" fill="#0A0610" opacity=".5"/>'
            f'<path d="M-24 0 Q-32 -8 -25 -15 Q-12 -25 6 -21 Q18 -18 22 -8 Q24 0 16 0Z" fill="{n}" {T_}/><path d="M-24 -13 Q-12 -22 4 -19" stroke="#6A5E78" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-24 -2 Q-34 4 -20 5 Q-6 6 4 3" fill="none" stroke="{TRAIT}" stroke-width="7" stroke-linecap="round"/><path d="M-24 -2 Q-34 4 -20 5 Q-6 6 4 3" fill="none" stroke="{n}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M9 -17 L10 -27 L16 -21 Q21 -22 25 -20 L30 -26 L31 -15 Q33 -3 21 -2 Q9 -3 9 -17Z" fill="{ton(n, 1.12)}" {T_}/><path d="M12 -22 L12.4 -25 L14.6 -21Z M27 -20 L29 -23 L29 -18Z" fill="#8A5A6A"/>'
            '<path d="M13 -11 q2.4 2 4.8 0 M23 -11 q2.4 2 4.8 0" stroke="#E8C870" stroke-width="1.3" fill="none" stroke-linecap="round"/><path d="M19.4 -7 h2.4 l-1.2 1.4Z" fill="#C07A8A"/>'
            f'<path d="M12 0 Q18 -4 26 0" fill="{n}" {T_}/>')


# ------------------------------------------------------------------ murs de pierre et fenêtres
def maconnerie(m, a0, a1, h0, h1, r, coul, rang=31, larg=(66, 104)):
    s = [rect(m, a0, a1, h0, h1, 0, ton(coul, .8))]
    h, k = h0, 0
    while h < h1:
        a = a0 - r.uniform(0, larg[0])
        while a < a1:
            w = r.uniform(*larg)
            x0, x1 = max(a, a0), min(a + w, a1)
            if x1 - x0 > 5:
                c = ton(coul, r.uniform(.93, 1.07))
                q = [m(x0 + .8, h + rang - .7), m(x1 - .8, h + rang - .7), m(x1 - .8, h + .7), m(x0 + .8, h + .7)]
                s.append(poly(q, c))
                s.append(f'<path d="M{q[3][0]:.1f} {q[3][1]:.1f} L{q[0][0]:.1f} {q[0][1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f}" fill="none" stroke="{ton(c, 1.25)}" stroke-width=".9" opacity=".6"/>')
                if r.random() < .3:
                    x, y = m(r.uniform(x0, x1), h + rang * r.uniform(.3, .7))
                    s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r.uniform(5, 14):.1f}" ry="{r.uniform(3, 6):.1f}" fill="{ton(coul, r.choice((.8, 1.14)))}" opacity=".35"/>')
            a += w
        h += rang; k += 1
    return ''.join(s)


def corniche(m, a0, a1, h, coul):
    return boite(m, a0, a1, h - 5, h, 0, 5, ton(coul, 1.02)) + boite(m, a0, a1, h, h + 6, 0, 9, ton(coul, 1.12))


VOLET = '#2F6A5C'


def fenetre(m, ac, h0, h1, r, w=24, vol=22, bac=None, balcon=False, rideau='#FFF0C0', keystone=True, allumee=True):
    """Fenêtre allumée : encadrement de pierre, rideaux, petits bois, volets à lames, bac de géraniums ou balcon."""
    a0, a1 = ac - w, ac + w
    P0 = '#CDB692'
    s = [boite(m, a0 - 7, a1 + 7, h0 - 5, h1 + 8, 0, 2.5, P0)]
    if keystone:
        s.append(boite(m, ac - 7, ac + 7, h1 - 1, h1 + 13, 0, 5, ton(P0, 1.08)))
    s.append(niche(m, a0, a1, h0, h1, 2.5, -9, '#7E6A58', '#F2BE62', '#C8B090', '#4A3A34'))
    s.append(rect(m, a0, a1, h0, h1, -9, 'url(#g-fenetre)' if allumee else '#38426A'))
    if not allumee:
        rideau = '#8088A8'
    # rideaux : deux pans froncés
    for sens in (-1, 1):
        for k in range(4):
            b = ac + sens * w * (1 - k * .13)
            e = ac + sens * w * (1 - (k + 1) * .13)
            bas = ac + sens * w * (1 - (k + 1) * .1)
            s.append(poly([m(b, h1, -8), m(e, h1, -8), m(bas, h0, -8), m(b, h0, -8)], ton(rideau, (.78, .96, .84, 1.0)[k]), 'opacity=".92"'))
    BC = '#E8DCC0'
    for x in (a0 + 1.5, ac, a1 - 1.5):
        s.append(rect(m, x - (1.8 if x == ac else 1.5), x + (1.8 if x == ac else 1.5), h0, h1, -6, BC, f'stroke="{TRAIT}" stroke-width=".7"'))
    for t in (.36, .7):
        hh = h0 + (h1 - h0) * t
        s.append(rect(m, a0, a1, hh - 1.2, hh + 1.2, -6, BC, f'stroke="{TRAIT}" stroke-width=".6"'))
    # volets
    for c0, c1 in ((a0 - vol - 1, a0 - 1), (a1 + 1, a1 + vol + 1)):
        s.append(boite(m, c0, c1, h0 - 1, h1 + 1, 2.5, 6.5, VOLET))
        for b0, b1 in ((h0 + 4, (h0 + h1) / 2 - 2.5), ((h0 + h1) / 2 + 2.5, h1 - 4)):
            s.append(rect(m, c0 + 3, c1 - 3, b0, b1, 6.5, ton(VOLET, .55), f'stroke="{ton(VOLET, .35)}" stroke-width=".8"'))
            n = 10
            for k in range(n):
                y0 = b0 + (b1 - b0) * k / n
                s.append(rect(m, c0 + 3.4, c1 - 3.4, y0 + (b1 - b0) / n * .3, y0 + (b1 - b0) / n, 7, ton(VOLET, 1.12 if k % 2 else 1.02)))
    # appui
    s.append(boite(m, a0 - 9, a1 + 9, h0 - 10, h0 - 4, 0, 10, ton(P0, 1.1)))
    if balcon:
        f = '#1E1A22'
        hb = h0 + (h1 - h0) * .3
        pr = 13
        s.append(boite(m, a0 - 5, a1 + 5, h0 - 7, h0 - 3, 0, pr + 2, P0))
        tr = lambda l, w_: ('<path d="M' + ' L'.join('{:.1f} {:.1f}'.format(*m(a, h, pr)) for a, h in l) + f'" fill="none" stroke="{f}" stroke-width="{w_}" stroke-linecap="round"/>')
        s.append(tr([(a0 - 5, hb), (a1 + 5, hb)], 2.6) + tr([(a0 - 5, h0), (a1 + 5, h0)], 2))
        n = 5
        for k in range(n + 1):
            a = a0 - 5 + (a1 - a0 + 10) * k / n
            s.append(tr([(a, h0), (a, hb)], 1.8))
            if k < n:
                q = (a1 - a0 + 10) / n; b = a + q / 2; hm = (h0 + hb) / 2; e = (hb - h0) * .4
                for sg in (-1, 1):
                    s.append(tr([(b + sg * q * .1 + sg * q * .3 * math.sin(t * .6) , hm - e + 2 * e * t / 10) for t in range(11)], 1.2))
                s.append(tr([(b + q * .18 * math.cos(t * .7), hm + e * .3 * math.sin(t * .7)) for t in range(10)], 1.1))
    if bac:
        s.append(boite(m, a0 - 4, a1 + 4, h0 - 5, h0 + 8, 3, 17, '#8A5632'))
        n = 7
        for k in range(n):
            a = a0 + (a1 - a0) * (k + .5) / n
            s.append(sur(m, a, h0 + 5, 12, fleurs(r, 17, 19, bac, 6, 12), 1))
        for k in range(5):      # retombées
            a = r.uniform(a0, a1); x, y = m(a, h0 + 3, 18); q = m.k(a)
            for j in range(4):
                s.append(f'<ellipse cx="{x + r.uniform(-3, 3) * q:.1f}" cy="{y + j * 4 * q:.1f}" rx="{2.8 * q:.1f}" ry="{1.7 * q:.1f}" transform="rotate({r.uniform(-60, 60):.0f} {x:.1f} {y + j * 4 * q:.1f})" fill="{r.choice(("#4E8046", "#6A9A52", "#38603A"))}"/>')
    return ''.join(s)


# ------------------------------------------------------------------ les boutiques
def boutique(m, A0, A1, coul, nom, contenu, r, vit, porte, pilastres, ouverte=False, interieur=None):
    """Devanture ancienne en bois peint : soubassement, vitrine profonde, imposte, porte, pilastres, bandeau, corniche."""
    c, f, cl = coul, ton(coul, .55), ton(coul, 1.25)
    HV0, HV1, HI, HB0, HB1, HT = 60, 190, 222, 234, 272, 288
    s = ['<g filter="url(#peint)">']
    s.append(boite(m, A0, A1, 0, HT, 0, 8, c, r=r))
    s.append('</g>')
    v0, v1 = vit
    # l'intérieur éclairé de la vitrine
    i = uid('c')
    ouv = [m(v0, HV1, 8), m(v1, HV1, 8), m(v1, HV0, 8), m(v0, HV0, 8)]
    s.append(f'<clipPath id="{i}"><polygon points="{pts(ouv)}"/></clipPath><g clip-path="url(#{i})">')
    s.append(niche(m, v0, v1, HV0, HI, 8, -78, '#B07A46', '#D89A50', '#9A6236', '#5A3420'))
    s.append(rect(m, v0, v1, HV0, HI, -78, 'url(#g-vitrine)'))
    s.append(contenu(m, v0, v1, HV0, HI, r))
    s.append('</g>')
    # reflets de la glace
    w = v1 - v0
    s.append(f'<g clip-path="url(#{i})" fill="#FFFFFF">' + ''.join(poly([m(v0 + w * a, HV1, 7), m(v0 + w * (a + b), HV1, 7), m(v0 + w * (a + b - .14), HV0, 7), m(v0 + w * (a - .14), HV0, 7)], '#FFFFFF', f'opacity="{o}"') for a, b, o in ((.2, .07, .1), (.3, .025, .1), (.78, .1, .07))) + '</g>')
    s.append('<g filter="url(#peint)">')
    # châssis, imposte à petits carreaux, appui
    s.append(boite(m, v0 - 5, v0, HV0 - 2, HI + 4, 8, 13, cl) + boite(m, v1, v1 + 5, HV0 - 2, HI + 4, 8, 13, cl))
    n = max(3, round((v1 - v0) / 50)) if m.cote != 'f' else 6
    s.append(rect(m, v0, v1, HV1, HI, 8.4, ton(c, .7)))
    for k in range(n):
        a, b = v0 + w * k / n + 2.4, v0 + w * (k + 1) / n - 2.4
        s.append(rect(m, a, b, HV1 + 4, HI - 1, 8.6, ('#F0C274', '#E6B262', '#F4CC84')[k % 3], f'stroke="{f}" stroke-width="1.4"'))
        (xa, ya), (xb, yb), (xc, yc) = m(a + 1, HI - 3, 8.7), m(b - 1, HI - 3, 8.7), m(a + 1, HV1 + 6, 8.7)
        s.append(f'<polygon points="{xa:.1f},{ya:.1f} {(xa + xb) / 2:.1f},{(ya + yb) / 2:.1f} {xc:.1f},{yc:.1f}" fill="#FFF6D8" opacity=".35"/>')
    s.append(boite(m, v0 - 5, v1 + 5, HI, HI + 6, 8, 13, cl) + boite(m, v0 - 5, v1 + 5, HV1 - 4, HV1 + 3, 8, 14, cl))
    if m.cote in 'gd':
        a = v0 + w * .5
        s.append(boite(m, a - 2, a + 2, HV0, HV1, 8, 13, cl, .9))
    s.append(boite(m, v0 - 9, v1 + 9, HV0 - 8, HV0, 8, 20, cl))
    n = 2 if m.cote == 'f' else 3
    for k in range(n):
        s.append(panneau(m, v0 + w * k / n + 4, v0 + w * (k + 1) / n - 4, 12, HV0 - 15, 8.2, c))
    s.append(boite(m, A0, A1, 0, 9, 8, 13, f))
    s.append('</g>')
    # la porte
    p0, p1 = porte
    pc = (p0 + p1) / 2
    if ouverte:
        j = uid('c')
        s.append(f'<clipPath id="{j}"><polygon points="{pts([m(p0, 178, 8), m(p1, 178, 8), m(p1, 3, 8), m(p0, 3, 8)])}"/></clipPath><g clip-path="url(#{j})">')
        s.append(niche(m, p0, p1, 3, 178, 8, -78, '#8A5632', '#E0A858', '#9A6A40', '#4A2C1C') + rect(m, p0, p1, 3, 178, -78, 'url(#g-vitrine)'))
        s.append(interieur(m, p0, p1, r) if interieur else '')
        s.append('</g>')
    else:
        s.append(niche(m, p0, p1, 3, 178, 8, -8, f, c, f, ton(f, .6)))
        s.append(rect(m, p0 + 8, p1 - 8, 62, 168, -8, 'url(#g-vitrine)', f'stroke="{TRAIT}" stroke-width="1.6"'))
        for q in range(5):       # voilage
            a = p0 + 8 + (p1 - p0 - 16) * q / 5
            s.append(rect(m, a, a + (p1 - p0 - 16) / 5, 62, 168, -7.6, ton('#FFF0CC', (.86, 1, .9, 1, .84)[q]), 'opacity=".55"'))
        s.append(panneau(m, p0 + 8, p1 - 8, 12, 54, -7.8, c))
        x, y = m(p0 + 5 if m.cote == 'd' else p1 - 5, 84, -4)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 * m.k(pc):.1f}" fill="url(#g-laiton)" {T_}/>')
    # imposte de la porte, à losanges
    s.append(niche(m, p0, p1, 184, HI, 8, -4, f, '#F2C070', f, f) + rect(m, p0 + 2, p1 - 2, 186, HI - 2, -4, 'url(#g-fenetre)'))
    los = lambda l: '<path d="M' + ' L'.join('{:.1f} {:.1f}'.format(*m(a, h, -3)) for a, h in l) + f'" fill="none" stroke="{ton(c, .8)}" stroke-width="{2.2 * m.k(pc):.1f}"/>'
    s.append(los([(p0 + 2, 203), (pc, HI - 2), (p1 - 2, 203), (pc, 186), (p0 + 2, 203)]) + los([(p0, 186), (p1, HI)]) + los([(p0, HI), (p1, 186)]))
    s.append('<g filter="url(#peint)">')
    s.append(boite(m, p0 - 5, p0, 0, HI + 4, 8, 13, cl) + boite(m, p1, p1 + 5, 0, HI + 4, 8, 13, cl) + boite(m, p0 - 5, p1 + 5, 177, 185, 8, 14, cl))
    # pilastres cannelés
    for a0, a1 in pilastres:
        s.append(boite(m, a0, a1, 0, HB0, 8, 17, c))
        s.append(panneau(m, a0 + 4, a1 - 4, 30, 176, 17.2, c))
        s.append(boite(m, a0 - 3, a1 + 3, 0, 20, 8, 21, f) + boite(m, a0 - 2, a1 + 2, 186, 192, 8, 20, cl))
        s.append(boite(m, a0 - 2, a1 + 2, HB0 - 14, HB0, 8, 22, cl))
        x, y = m((a0 + a1) / 2, 207, 17.4); q = m.k((a0 + a1) / 2)
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{(4 if m.cote == "f" else 3) * q:.1f}" ry="{6 * q:.1f}" fill="{cl}" stroke="{f}" stroke-width="1"/>')
    # bandeau de l'enseigne, denticules, corniche
    s.append(boite(m, A0 - 2, A1 + 2, HB0, HB1, 8, 19, ton(c, .92)))
    n = int((A1 - A0) / 9)
    for k in range(n):
        a = A0 + (A1 - A0) * k / n
        s.append(boite(m, a, a + 5, HB1, HB1 + 5, 19, 23, cl, .5))
    s.append(boite(m, A0 - 4, A1 + 4, HB1 + 5, HB1 + 11, 8, 28, cl) + boite(m, A0 - 6, A1 + 6, HB1 + 11, HT + 3, 8, 34, ton(c, 1.1)))
    s.append('</g>')
    e0, e1 = nom[1]
    s.append(rect(m, e0, e1, HB0 + 4.5, HB1 - 4, 19.4, ton(c, .62), f'stroke="{ton(c, .35)}" stroke-width="1"'))
    s.append(rect(m, e0 + 3, e1 - 3, HB0 + 7, HB1 - 6.5, 19.6, 'none', 'stroke="#D8AE5A" stroke-width="1.3"'))
    s.append(ecrire(m, nom[0], e0 + (e1 - e0) * .06, e1 - (e1 - e0) * .06, HB0 + 11.5, HB1 - 11, 20))
    return ''.join(s)


# --- ce qu'il y a dans les vitrines
def livres_rang(m, a0, a1, h, haut, d, r, k0=0):
    cs = ('#9E3346', '#2F5A8A', '#3E7C59', '#7A4E9A', '#C9A04A', '#B85A36', '#26335E', '#8A5A3A', '#4E8A8A', '#D8C8A0', '#6A2436')
    s, a, k = [], a0, k0
    while a < a1 - 2:
        w = r.uniform(3.2, 6)
        hh = haut * r.uniform(.66, .97)
        c = cs[r.randrange(len(cs))]
        if r.random() < .1 and a < a1 - 14:
            s.append(poly([m(a + 4, h + hh, d), m(a + 8.6, h + hh - 1, d), m(a + 14, h, d), m(a + 9, h, d)], c, f'stroke="{TRAIT}" stroke-width=".8"'))
            a += 13
        else:
            e = min(a + w, a1)
            s.append(rect(m, a, e, h, h + hh, d, c, f'stroke="{TRAIT}" stroke-width=".8"') + rect(m, a, a + w * .3, h, h + hh, d, ton(c, 1.35), 'opacity=".6"'))
            for t in (.14, .8):
                s.append(rect(m, a + .4, e - .4, h + hh * t, h + hh * t + 1.4, d, '#F0D078'))
            a = e + .3
        k += 1
    return ''.join(s)


def vit_livres(m, v0, v1, h0, h1, r):
    s = []
    for h, b in ((h0 + 4, 30), (h0 + 46, 32), (h0 + 90, 30)):
        s.append(rect(m, v0 - 10, v1 + 10, h - 5, h + 38, -76, '#5A2E16', 'opacity=".4"'))
        if h < h0 + 80:
            s.append(livres_rang(m, v0 - 8, v0 + (v1 - v0) * r.uniform(.4, .5), h, b, -52, r) + livres_rang(m, v0 + (v1 - v0) * .54, v1 + 8, h, b, -52, r, 5))
        else:
            s.append(livres_rang(m, v0 - 8, v0 + 34, h, b, -52, r) + livres_rang(m, v1 - 42, v1 + 8, h, b, -52, r, 3))
            s.append(sur(m, (v0 + v1) / 2 - 4, h, -48, vase('#5A8AB8', 24)) + sur(m, (v0 + v1) / 2 + 20, h, -48, pendule(), .6))
        s.append(boite(m, v0 - 10, v1 + 10, h - 5, h, -60, -40, '#9A6236', .8))
    # un livre ouvert sur un présentoir, d'où sortent des étincelles
    a = v0 + (v1 - v0) * .5
    s.append(sur(m, a, h0 + 1, -8, f'<path d="M-20 0 L-15 -10 H15 L20 0Z" fill="#6A4028" {T_}/><path d="M0 -8 Q-10 -15 -21 -10 L-18 -25 Q-8 -28 0 -22 Q8 -28 18 -25 L21 -10 Q10 -15 0 -8Z" fill="#FFF2CC" {T_}/><path d="M0 -8 V-22 M-15 -15 q6 -3 11 0 M-14 -19 q6 -3 11 0 M4 -15 q6 -3 11 0 M4 -19 q6 -3 11 0" stroke="#8A6A40" stroke-width=".9" fill="none"/>'))
    for _ in range(16):
        x, y = m(a + r.gauss(0, 13), h0 + 28 + r.uniform(0, 44), -6); q = r.uniform(1.6, 4)
        s.append(f'<path d="M{x:.1f} {y - q:.1f} L{x + q * .22:.1f} {y - q * .22:.1f} L{x + q:.1f} {y:.1f} L{x + q * .22:.1f} {y + q * .22:.1f} L{x:.1f} {y + q:.1f} L{x - q * .22:.1f} {y + q * .22:.1f} L{x - q:.1f} {y:.1f} L{x - q * .22:.1f} {y - q * .22:.1f}Z" fill="#FFF6C8"/>')
    return ''.join(s)


def vu(m, v0, v1):
    """t de 0 à 1 sur la partie du fond visible depuis la rue (le pilier le plus proche en cache un bout)."""
    a, b = {'g': (.27, 1), 'd': (0, .73)}.get(m.cote, (0, 1))
    return lambda t: v0 + (v1 - v0) * (a + (b - a) * t)


def mur_du_fond(m, v0, v1, h0, papier, raie, bois_):
    """Le mur au fond de la vitrine : lambris en bas, papier peint rayé au-dessus."""
    w = v1 - v0
    s = [rect(m, v0 - 60, v1 + 60, h0, h0 + 140, -77.5, papier)]
    for k in range(0, 26, 2):
        a = v0 - 60 + (w + 120) * k / 26
        s.append(rect(m, a, a + (w + 120) / 26, h0, h0 + 140, -77, raie))
    s.append(rect(m, v0 - 60, v1 + 60, h0, h0 + 34, -76.5, bois_, f'stroke="{TRAIT}" stroke-width=".8"'))
    for k in range(9):
        a = v0 - 30 + (w + 60) * k / 9
        s.append(rect(m, a + 4, a + (w + 60) / 9 - 4, h0 + 6, h0 + 28, -76, ton(bois_, 1.1), f'stroke="{ton(bois_, .5)}" stroke-width="1"'))
    return ''.join(s) + boite(m, v0 - 60, v1 + 60, h0 + 34, h0 + 38, -77, -72, ton(bois_, 1.25), .8)


def vit_tapissier(m, v0, v1, h0, h1, r):
    """Les tissus bien rangés : une rangée de rouleaux debout, trois piles pliées devant."""
    f = vu(m, v0, v1)
    s = [mur_du_fond(m, v0, v1, h0, '#F2D29A', '#E8BE84', '#8E5A36')]
    s.append(boite(m, v0 - 30, v1 + 30, h0, h0 + 12, -70, -40, '#A06C42', .9))
    cs = (('#B8404E', '#F6DCC0'), ('#D8874A', '#FFF0D0'), ('#D8B050', '#8A5A2A'), ('#6A9A64', '#EAF2D0'), ('#3E8A8E', '#E6E0B8'), ('#3E6AA0', '#E0E8F4'), ('#7E5AA6', '#F0E0F6'))
    for a, k in loin(m, [(f(.07 + k * .143), k) for k in range(7)]):
        s.append(sur(m, a, h0 + 12, -55, rouleau(74, 23 if m.cote == 'plat' else 20, *cs[k], k % 2)))
    for a, k in loin(m, [(f(.16 + k * .33) - (14 if m.cote == 'g' else 0), k) for k in range(3)]):
        s.append(pile_v(m, a, h0, -26, (('#7E5AA6', '#D8A0B0', '#F0DCC0'), ('#3E6AA0', '#8AB4C8', '#F0E4C8'), ('#6A9A64', '#C8D098', '#F4E8C8'))[k], 42, 26))
    return ''.join(s)


def vit_brocanteur(m, v0, v1, h0, h1, r):
    """Trois beaux meubles, le dos au mur, tournés vers la rue : l'horloge, la commode et sa lampe, le guéridon."""
    f = vu(m, v0, v1)
    s = [mur_du_fond(m, v0, v1, h0, '#E8CE9C', '#DDBB84', '#7A4C30')]
    s.append(tableau_v(m, f(.56), h0 + 58, -75, 50, 30, r))
    s.append(comtoise_v(m, f(.12), h0, -72))
    s.append(commode_v(m, f(.29), f(.69), h0, -72))
    s.append(sur(m, f(.37), h0 + 38, -56, lampe(), .74) + sur(m, f(.61), h0 + 38, -54, vase('#4A7AB0', 24)))
    s.append(sur(m, f(.87), h0 + 1, -46, gueridon(), .95) + pendule_v(m, f(.87), h0 + 32, -54))
    return ''.join(s)


def dedans_livres(m, p0, p1, r):
    ZM = ZF + 330                      # le mur du fond
    dm = ZF - ZM
    s = [rect(m, -140, 140, 0, 240, dm, '#C08A50'), rect(m, -140, 140, 0, 240, dm, 'url(#g-vitrine)', 'opacity=".7"')]
    # parquet : des lames qui fuient, plus sombres au fond
    s.append(poly([m(-140, 1, dm), m(140, 1, dm), m(140, 1, 8), m(-140, 1, 8)], '#A8713F'))
    for k in range(20):
        a = -20 + k * 8
        s.append(poly([m(a, 1, dm), m(a + 8, 1, dm), m(a + 8, 1, 8), m(a, 1, 8)], ton('#B07A46', r.uniform(.86, 1.12)), 'stroke="#5E3A20" stroke-width=".7"'))
    for k in range(5):
        z = -40 - k * 62
        s.append('<path d="M{:.1f} {:.1f} L{:.1f} {:.1f}" stroke="#5E3A20" stroke-width=".6" opacity=".6"/>'.format(*m(p0 - 20, 1, z), *m(p1 + 20, 1, z)))
    # au fond, une bibliothèque plus petite, dans la pénombre
    s.append(boite(m, 30, 128, 0, 150, dm, dm + 18, '#6E4226', .8))
    for h in (8, 46, 84):
        s.append(rect(m, 34, 124, h, h + 33, dm + 18.2, '#3E2214') + livres_rang(m, 35, 123, h, 27, dm + 18.6, r))
    s.append(rect(m, 28, 130, 0, 150, dm + 19, '#5A3018', 'opacity=".22"'))
    # tapis rouge dans l'allée
    t = lambda e: [m(50 + e, 1.6, dm + 70 + e * 2), m(80 - e, 1.6, dm + 70 + e * 2), m(80 - e, 1.6, -50 - e * 2), m(50 + e, 1.6, -50 - e * 2)]
    s.append(poly(t(0), '#8E2A38', f'stroke="{TRAIT}" stroke-width=".8"') + poly(t(4), 'none', 'stroke="#E0B45E" stroke-width="1"'))
    # un petit guéridon de lecture avec quelques livres
    table = (ombre(15, 4) + tige('M0 -2 V-26 M0 -8 Q-8 -5 -10 0 M0 -8 Q8 -5 10 0', 3, '#6A3E22') + f'<ellipse cx="0" cy="-28" rx="17" ry="4.4" fill="#A06A3C" {T_}/>'
             + f'<rect x="-10" y="-35" width="19" height="5" fill="#2F5A8A" {T_}/><rect x="-8" y="-40" width="17" height="5" fill="#B8404E" {T_}/><rect x="-9" y="-45" width="16" height="5" fill="#C9A04A" {T_}/>')
    s.append(sur(m, 97, 1, -150, table, 1.0))
    # une petite suspension au milieu de la pièce
    x, y = m(74, 118, -210)
    s.append(f'<path d="M{x:.1f} {y - 60:.1f} V{y - 7:.1f}" stroke="#2A1810" stroke-width="1.2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="url(#g-halo)"/><path d="M{x - 7:.1f} {y:.1f} Q{x:.1f} {y - 13:.1f} {x + 7:.1f} {y:.1f}Z" fill="#2E6A50" {T_}/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="1.8" fill="#FFF6C8"/>')
    # le jour entre par la porte : seuil clair
    s.append(poly([m(p0, 2, 8), m(p1, 2, 8), m(p1 - 6, 2, -46), m(p0 - 6, 2, -46)], '#FFE0A0', 'opacity=".22"'))
    return ''.join(s)


# ------------------------------------------------------------------ lierre
def lierre(chemin, r, dens=1.0, taille=6.5, etal=9):
    """Du lierre qui suit un chemin (points écran), avec ses feuilles en cœur."""
    s = [f'<path d="{lisse(chemin, False)}" fill="none" stroke="#2E2418" stroke-width="2.6" stroke-linecap="round"/><path d="{lisse(chemin, False)}" fill="none" stroke="#5A4A30" stroke-width="1.2"/>']
    f = []
    for (x0, y0), (x1, y1) in zip(chemin, chemin[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6.2 * dens))
        for _ in range(n):
            t = r.random()
            x, y = x0 + (x1 - x0) * t + r.gauss(0, etal * .8), y0 + (y1 - y0) * t + r.gauss(0, etal * .7)
            f.append((x, y))
    for x, y in f:
        e = taille * r.uniform(.42, .95); a = r.uniform(-70, 70) + 180 * (r.random() < .15)
        c = r.choice(('#3E6E3E', '#2E5634', '#52864A', '#6A9A56', '#3A6A44'))
        s.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({e / 10:.2f})"><path d="M0 -6 Q3 -9 7 -7 Q10 -2 6 3 Q3 7 0 10 Q-3 7 -6 3 Q-10 -2 -7 -7 Q-3 -9 0 -6Z" fill="{c}" stroke="#14221A" stroke-width="1"/><path d="M0 -5 V7 M0 0 L4 -4 M0 0 L-4 -4" stroke="{ton(c, 1.5)}" stroke-width=".9" opacity=".6"/></g>')
    return ''.join(s)


# ------------------------------------------------------------------ la scène
def scene():
    r = random.Random(23)
    o = []
    A = o.append
    A(f'<rect width="{L_}" height="{H_}" fill="url(#g-ciel)"/>')
    for _ in range(46):
        x, y = r.choice((r.uniform(176, 262), r.uniform(496, 584))), r.uniform(0, 200)
        A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.choice((.7, .9, 1.3))}" fill="#FFF8E8" opacity="{r.uniform(.5, 1):.2f}"/>')
    A(fond_gauche(r))
    A(fond_droite(r))
    A(sol(r))
    A(maison_celestine(r))
    A(maisons_cotes(r))
    for x, y, k in lanternes():
        A(g_(x, y, k, lanterne()))
    A(devant(r))
    A(lumieres())
    A(apres(r))
    return ''.join(o)


def petite_maison(x0, x1, y0, y1, r, c, etages, cheminee, sens):
    """Une maison lointaine, de face, en coordonnées écran."""
    s = [f'<g filter="url(#taille)"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{c}"/>']
    y = y0
    while y < y1:
        x = x0 - r.uniform(0, 14)
        while x < x1:
            w = r.uniform(13, 24)
            s.append(f'<rect x="{max(x, x0):.1f}" y="{y:.1f}" width="{max(0, min(x + w, x1) - max(x, x0) - .8):.1f}" height="9.2" fill="{ton(c, r.uniform(.9, 1.1))}"/>')
            x += w
        y += 10
    s.append('</g><g filter="url(#peint)">')
    # toit d'ardoises ou de tuiles
    yt = y0 - 62
    s.append(f'<polygon points="{x0 - 6},{y0} {x0 + 10},{yt} {x1 - 4},{yt} {x1 + 10},{y0}" fill="#4A2E30" {T_}/>')
    for k in range(9):
        yy = yt + 4 + k * 6.6
        for q in range(15):
            x = x0 - 4 + q * 7 + (3.5 if k % 2 else 0)
            if x0 + 10 * (y0 - yy) / 62 - 6 < x < x1 + 8:
                s.append(f'<path d="M{x:.1f} {yy:.1f} h6.4 v4 q-3.2 3 -6.4 0Z" fill="{ton("#6E4440", r.uniform(.7, 1.15))}" stroke="#2A181C" stroke-width=".4"/>')
    s.append(f'<rect x="{x0 - 8}" y="{y0 - 2}" width="{x1 - x0 + 18}" height="5" fill="#6A5A58" {T_}/></g>')
    # cheminée et lucarne
    s.append(f'<g filter="url(#taille)"><rect x="{cheminee}" y="{yt - 34}" width="20" height="52" fill="#8A7268" {T_}/><rect x="{cheminee - 3}" y="{yt - 38}" width="26" height="7" fill="#9A8278" {T_}/></g>'
             + ''.join(f'<rect x="{cheminee + 2 + q * 9}" y="{yt - 49}" width="6.4" height="11" rx="1" fill="#A85A3A" {T_}/>' for q in (0, 1)))
    lx = cheminee + (-16 if sens > 0 else 6)
    s.append(f'<path d="M{lx} {y0 - 14} V{y0 - 32} L{lx + 9} {y0 - 42} L{lx + 18} {y0 - 32} V{y0 - 14}Z" fill="#8A7A74" {T_}/><rect x="{lx + 4.5}" y="{y0 - 30}" width="9" height="12" fill="#FFD98A" {T_}/><path d="M{lx - 2} {y0 - 31} L{lx + 9} {y0 - 44} L{lx + 20} {y0 - 31}" fill="none" stroke="#3A2226" stroke-width="3"/>')
    for x, y, allume in etages:
        s.append(f'<rect x="{x - 2}" y="{y - 2}" width="21" height="33" fill="#8E7E76" {T_}/><rect x="{x}" y="{y}" width="17" height="29" fill="{"url(#g-fenetre)" if allume else "#2E3450"}" {T_}/><path d="M{x + 8.5} {y} v29 M{x} {y + 10} h17 M{x} {y + 19} h17" stroke="#4A3A34" stroke-width="1.2"/>')
        for vx in (x - 12, x + 19):
            s.append(f'<rect x="{vx}" y="{y - 1}" width="10" height="31" fill="{ton(VOLET, .8)}" {T_}/>' + ''.join(f'<path d="M{vx + 1.6} {y + 3 + q * 3.4:.1f} h6.8" stroke="{ton(VOLET, .5)}" stroke-width="1"/>' for q in range(8)))
        s.append(f'<rect x="{x - 4}" y="{y + 31}" width="25" height="3.4" fill="#A8968A" {T_}/>')
        if allume:
            s.append(f'<ellipse cx="{x + 8}" cy="{y + 15}" rx="30" ry="34" fill="url(#g-halo)" opacity=".4"/>')
    return ''.join(s)


def fond_gauche(r):
    s = [petite_maison(150, 270, 238, 640, r, '#6E5E66', ((193, 266, False), (193, 344, True), (193, 420, False)), 214, 1)]
    # mur du haut des marches, avec son passage voûté
    s.append('<g filter="url(#taille)">')
    for k in range(15):
        y = 500 + k * 14
        x = 168 - r.uniform(0, 20)
        while x < 268:
            w = r.uniform(22, 38)
            s.append(pierre([(x + 1, y + 1), (x + w - 1, y + 1), (x + w - 1, y + 13), (x + 1, y + 13)], ton('#8A7468', r.uniform(.84, 1.12)), r))
            x += w
    s.append('</g>')
    s.append(f'<path d="M198 700 V562 Q198 520 226 518 Q256 520 256 562 V700Z" fill="#A08A78" {T_}/>')
    for k in range(9):
        a = math.pi * k / 8
        s.append(f'<path d="M{227 - 21 * math.cos(a):.1f} {558 - 30 * math.sin(a):.1f} L{227 - 29 * math.cos(a):.1f} {558 - 41 * math.sin(a):.1f}" stroke="#4A3A38" stroke-width="1"/>')
    s.append(f'<path d="M206 700 V564 Q206 528 227 527 Q250 528 250 564 V700Z" fill="#2A2036" {T_}/><path d="M212 700 V570 Q212 540 230 538 Q250 540 250 570 V700Z" fill="url(#g-passage)"/>')
    # l'escalier, marche après marche
    s.append(f'<clipPath id="c-esc"><rect x="150" y="560" width="120" height="300"/></clipPath><g clip-path="url(#c-esc)"><g filter="url(#taille)">')
    n = 12
    for k in reversed(range(n)):
        z0, z1, h0, h1 = 1078 + k * 25, 1078 + (k + 1) * 25, k * 15, (k + 1) * 15
        e = k * 1.2
        xa, xb = -330, -100
        s.append(poly([P(xa, h1, z1), P(xb, h1, z1), P(xb, h1, z0), P(xa, h1, z0)], ton('#C2AC92', 1.02 - k * .02), f'stroke="{TRAIT}" stroke-width=".8"'))
        s.append(poly([P(xa, h1, z0), P(xb, h1, z0), P(xb, h0, z0), P(xa, h0, z0)], ton('#8E7A6C', 1.05 - k * .03), f'stroke="{TRAIT}" stroke-width=".8"'))
        x0, y0 = P(xa, h1, z0); x1, _ = P(xb, h1, z0)
        s.append(f'<path d="M{x0:.1f} {y0 + 1:.1f} H{x1:.1f}" stroke="#E8D8BC" stroke-width="1.3" opacity=".75"/>')
        for q in range(3):
            a = 186 + (q * 27 + k * 17) % 66
            s.append(f'<path d="M{a} {y0 + 2:.1f} v{F_ * 13 / z0:.1f}" stroke="#5E4E48" stroke-width=".8" opacity=".6"/>')
    s.append('</g></g>')
    # rampe, plantes sur les marches, lanternes
    s.append(tige('M190 786 L212 626 M190 786 V812 M197 736 V768 M204 684 V712 M212 626 V652', 2.4, '#2A2430', 2))
    s.append(g_(228, 668, .5, pot_fleuri(r, ('#A08AD8', '#C8B0F0'))))
    s.append(lierre([(182, 470), (206, 462), (226, 476), (246, 470)], r, 1.3, 7, 13) + lierre([(190, 474), (186, 510), (194, 548)], r, .9, 6, 7))
    return ''.join(s)


def fond_droite(r):
    s = [petite_maison(492, 612, 238, 790, r, '#6A5C68', ((510, 262, False), (510, 342, True), (510, 420, False), (510, 520, False)), 548, -1)]
    # maison plus proche sur la droite, porte voûtée
    s.append(f'<path d="M540 800 V672 Q540 640 562 638 Q586 640 586 672 V800Z" fill="#9A8478" {T_}/><path d="M546 800 V676 Q546 648 564 646 Q586 648 586 676 V800Z" fill="#4A2E22" {T_}/>')
    s.append(''.join(f'<path d="M{551 + k * 7} {656 - (k > 0) * 6} V800" stroke="#2A1810" stroke-width="1.2"/>' for k in range(5)) + '<path d="M546 700 h30 M546 760 h30" stroke="#1E1A22" stroke-width="3"/><circle cx="570" cy="732" r="2.6" fill="#C9A04A"/>')
    # la rue pavée qui file derrière
    s.append('<clipPath id="c-ven"><polygon points="488,772 600,762 600,880 488,880"/></clipPath><g clip-path="url(#c-ven)">' + paves(r, 1064, 1330, 100, 330, 24) + '</g>')
    return ''.join(s)


# ------------------------------------------------------------------ la rue
PAV = ('#8E7C78', '#9C8A82', '#83747A', '#A59186', '#786A72', '#8A7A80')


def paves(r, z0, z1, xa, xb, dz=21, evase=False):
    """Pavés un par un : arrondis, bombés, en rangées décalées."""
    x0, x1 = xa - (ev(z0) if evase else 0), xb + (ev(z0) if evase else 0)
    s = [poly([P(x0 - 6, 0, z1), P(x1 + 6, 0, z1), P(x1 + 6, 0, z0), P(x0 - 6, 0, z0)], '#43363C')]
    z, k = z1, 0
    while z > z0:
        za, zb = z, max(z - dz, z0 - 4)
        if evase:
            x0, x1 = xa - ev(zb), xb + ev(zb)
        x = x0 - (16 if k % 2 else 0) - r.uniform(0, 4)
        while x < x1:
            w = r.uniform(27, 36)
            a, b = max(x, x0), min(x + w, x1)
            if b - a > 7:
                j = .7
                q = [P(a + j, 0, za - j), P(b - j, 0, za - j), P(b - j, 0, zb + j), P(a + j, 0, zb + j)]
                s.append(pave(q, ton(r.choice(PAV), r.uniform(.86, 1.12)), r))
            x += w
        z -= dz; k += 1
    return ''.join(s)


def pave(q, c, r):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = q
    w, h = (x2 - x3), (y3 - y0)
    e, b = min(w * .2, h * .4), h * .3
    j = lambda: r.uniform(-.025, .025) * h
    q = [(x + j(), y + j()) for x, y in q]
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = q
    dl, dr = (x3 - x0) / (y3 - y0), (x2 - x1) / (y2 - y1)
    d = (f'M{x0 + e:.1f} {y0:.1f} Q{(x0 + x1) / 2:.1f} {y0 - h * .03:.1f} {x1 - e:.1f} {y1:.1f} Q{x1:.1f} {y1:.1f} {x1 + b * dr:.1f} {y1 + b:.1f} L{x2 - b * dr:.1f} {y2 - b:.1f} Q{x2:.1f} {y2:.1f} {x2 - e:.1f} {y2:.1f} '
         f'Q{(x2 + x3) / 2:.1f} {y2 + h * .03:.1f} {x3 + e:.1f} {y3:.1f} Q{x3:.1f} {y3:.1f} {x3 - b * dl:.1f} {y3 - b:.1f} L{x0 + b * dl:.1f} {y0 + b:.1f} Q{x0:.1f} {y0:.1f} {x0 + e:.1f} {y0:.1f}Z')
    cx, cy = (x0 + x1 + x2 + x3) / 4, (y0 + y3) / 2
    s = f'<path d="{d}" fill="{c}" stroke="{ton(c, .4)}" stroke-width="{max(.5, h * .035):.1f}"/>'
    s += f'<ellipse cx="{cx - w * .06:.1f}" cy="{cy - h * .16:.1f}" rx="{w * .36:.1f}" ry="{h * .24:.1f}" fill="{ton(c, 1.26)}" opacity=".5"/>'
    s += f'<path d="M{x0 + e * 1.1:.1f} {y0 + h * .13:.1f} Q{cx:.1f} {y0 + h * .05:.1f} {x1 - e * 1.1:.1f} {y1 + h * .13:.1f}" stroke="{ton(c, 1.6)}" stroke-width="{max(.5, h * .045):.1f}" fill="none" stroke-linecap="round" opacity=".55"/>'
    if h > 15:
        s += f'<path d="M{x3 + e:.1f} {y3 - h * .1:.1f} Q{cx:.1f} {y3 - h * .02:.1f} {x2 - e:.1f} {y2 - h * .1:.1f}" stroke="{ton(c, .55)}" stroke-width="{h * .08:.1f}" fill="none" stroke-linecap="round" opacity=".55"/>'
        for _ in range(3):
            s += f'<circle cx="{cx + r.uniform(-.32, .32) * w:.1f}" cy="{cy + r.uniform(-.3, .3) * h:.1f}" r="{r.uniform(.6, 1.5):.1f}" fill="{ton(c, r.choice((.6, 1.35)))}" opacity=".6"/>'
    return s


BORD, HTR = 156, 10


def sol(r):
    s = []
    mx, mz, mr = 2, 566, 47          # plaque d'égout
    s.append('<g filter="url(#pave)">')
    s.append(paves(r, 452, 1056, -BORD, BORD, 21, True))
    s.append(poly([P(mx + (mr + 4) * math.cos(6.2832 * k / 48), 0, mz + (mr + 4) * math.sin(6.2832 * k / 48)) for k in range(48)], '#43363C'))
    # couronne de pierres autour de la plaque
    n = 18
    for k in range(n):
        a0, a1 = 6.2832 * k / n + .02, 6.2832 * (k + 1) / n - .02
        q = [P(mx + ra * math.cos(a), 0, mz + ra * math.sin(a)) for ra, a in ((mr, a0), (mr, a1), (mr - 13, a1), (mr - 13, a0))]
        c = ton('#9A8880', r.uniform(.85, 1.1))
        s.append(f'<path d="{lisse(q, t=.4)}" fill="{c}" stroke="{ton(c, .4)}" stroke-width="1.2"/>')
    s.append('</g>')
    rond = lambda ra, dh=0: [P(mx + ra * math.cos(6.2832 * k / 64), dh, mz + ra * math.sin(6.2832 * k / 64)) for k in range(64)]
    s.append('<g filter="url(#fonte)">' + poly(rond(34), '#1A1418') + poly(rond(32.4), '#5A4C48', f'stroke="{TRAIT}" stroke-width="1"'))
    for ra in (29, 22, 14, 6):
        s.append(poly(rond(ra), 'none', 'stroke="#2A2022" stroke-width="2.2"') + poly([(x, y - 1.4) for x, y in rond(ra)], 'none', 'stroke="#A08A7A" stroke-width=".9" opacity=".7"'))
    for k in range(24):
        a = 6.2832 * k / 24
        (x0, y0), (x1, y1) = P(mx + 23.5 * math.cos(a), 0, mz + 23.5 * math.sin(a)), P(mx + 27.6 * math.cos(a), 0, mz + 27.6 * math.sin(a))
        s.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#A08A7A" stroke-width="2.4" opacity=".75"/>')
        if k % 3 == 0:
            for t in range(6):
                b = a + .1 * math.sin(t); ra = 15.4 + t
                x, y = P(mx + ra * math.cos(b + t * .05), 0, mz + ra * math.sin(b + t * .05))
                s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="#A08A7A" opacity=".8"/>')
    s.append('</g>')
    # trottoirs : bordure, dalles
    T1 = '#8E8082'
    s.append('<g filter="url(#pave)">')
    for sg in (-1, 1):
        s.append(poly([P(sg * (e + ev(zz)), hh, zz) for e, hh, zz in ((BORD, 0, 440), (BORD, 0, ZB), (222, HTR, ZB), (222, HTR, 440))], '#43363C'))
        z = 440
        while z < ZB:
            l = min(r.uniform(52, 78), ZB - z)
            c = ton(T1, r.uniform(.9, 1.08))
            b = lambda q, e=0: P(sg * (BORD + e + ev(q[1])), q[0], q[1])
            s.append(poly([b((HTR, z + 1)), b((HTR, z + l - 1)), b((0, z + l - 1)), b((0, z + 1))], ton(c, .55), f'stroke="{TRAIT}" stroke-width=".9"'))
            s.append(poly([b((HTR, z + 1)), b((HTR, z + l - 1)), b((HTR, z + l - 1), 13), b((HTR, z + 1), 13)], ton(c, 1.2), f'stroke="{ton(c, .4)}" stroke-width="1"'))
            z += l
        z = 440
        while z < ZB:
            l = min(r.uniform(36, 60), ZB - z)
            c = ton(T1, r.uniform(.84, 1.02))
            s.append(poly([P(sg * (e + ev(zz)), HTR, zz) for e, zz in ((BORD + 14, z + 1), (BORD + 14, z + l - 1), (222, z + l - 1), (222, z + 1))], c, f'stroke="{ton(c, .45)}" stroke-width="1"'))
            z += l
    # devant chez Célestine
    x = -BORD
    while x < BORD:
        w = min(r.uniform(44, 66), BORD - x)
        c = ton(T1, r.uniform(.95, 1.12))
        s.append(poly([P(x, 8, ZF), P(x + w - 1.4, 8, ZF), P(x + w - 1.4, 8, 1030), P(x, 8, 1030)], ton(c, 1.1), f'stroke="{ton(c, .45)}" stroke-width=".9"') + poly([P(x, 8, 1030), P(x + w - 1.4, 8, 1030), P(x + w - 1.4, 0, 1030), P(x, 0, 1030)], ton(c, .6), f'stroke="{TRAIT}" stroke-width=".8"'))
        x += w
    s.append('</g>')
    # herbes et mousse entre les pierres
    for _ in range(60):
        sg = r.choice((-1, 1)); z = 470 + 560 * r.random() ** 1.3
        x, y = P(sg * (BORD + ev(z) - r.uniform(0, 5)), 0, z); k = F_ / z
        s.append(''.join(f'<path d="M{x:.1f} {y:.1f} q{r.uniform(-3, 3) * k:.1f} {-3 * k:.1f} {r.uniform(-5, 5) * k:.1f} {-r.uniform(3, 7) * k:.1f}" stroke="{r.choice(("#5A7A44", "#46643A", "#7A9654"))}" stroke-width="{.8 * k:.1f}" fill="none"/>' for _ in range(3)))
    # ombres au pied des façades
    for sg in (-1, 1):
        s.append(poly([P(sg * (e + ev(zz)), HTR, zz) for e, zz in ((214, 440), (214, ZB), (184, ZB), (184, 440))], '#0E0814', 'opacity=".5" filter="url(#flou4)"'))
    return ''.join(s)


# ------------------------------------------------------------------ la maison de Célestine
PIER = '#BCA07C'


def maison_celestine(r):
    s = ['<g filter="url(#taille)">' + maconnerie(C, -130, 130, 280, 900, r, PIER, 29, (52, 84))]
    s.append(''.join(boite(C, *((-130, -112) if g else (112, 130)), 292 + k * 29, 292 + k * 29 + 27.4, 0, 3, ton(PIER, 1.1 if k % 2 else 1.02), .8) for g in (0, 1) for k in range(21)))
    s.append(corniche(C, -134, 134, 486, PIER) + corniche(C, -134, 134, 672, PIER) + '</g>')
    s.append('<g filter="url(#peint)">')
    s.append(fenetre(C, 2, 342, 456, r, 25, 27, balcon=True) + fenetre(C, 2, 524, 640, r, 25, 27, balcon=True) + fenetre(C, 2, 706, 822, r, 25, 27, balcon=True))
    s.append('</g>')
    # descente de gouttière
    x0, x1 = 487, 496
    s.append(f'<rect x="{x0}" y="0" width="{x1 - x0}" height="566" fill="url(#g-zinc)" {T_}/>' + ''.join(f'<rect x="{x0 - 2}" y="{y}" width="{x1 - x0 + 4}" height="7" fill="#8A8898" {T_}/>' for y in (108, 246, 372, 500)))
    s.append(boutique(C, -121, 121, '#1F5E40', ('CÉLESTINE', (-90, 90)), vit_livres, r, (-91, 27), (45, 94), ((-121, -101), (101, 121)), ouverte=True, interieur=dedans_livres))
    # le battant ouvert, tourné vers nous
    q = [P(95, 176, ZF - 14), P(119, 176, ZF - 52), P(119, 5, ZF - 52), P(95, 5, ZF - 14)]     # grand ouvert, rabattu contre le pilastre
    f = lambda a, t: tuple(q[1][i] * (1 - a) * (1 - t) + q[0][i] * a * (1 - t) + q[2][i] * (1 - a) * t + q[3][i] * a * t for i in (0, 1))
    sub = lambda a0, a1, t0, t1: [f(a0, t0), f(a1, t0), f(a1, t1), f(a0, t1)]
    s.append('<g filter="url(#peint)">' + poly(sub(0, 1, 0, 1), '#2A7250', f'stroke="{TRAIT}" stroke-width="1.6"') + poly(sub(.16, .84, .06, .62), '#4E8A72', f'stroke="{TRAIT}" stroke-width="1.2"')
             + poly(sub(.24, .42, .09, .6), '#FFF4D8', 'opacity=".4"') + poly(sub(.5, .58, .09, .6), '#FFF4D8', 'opacity=".3"') + poly(sub(.16, .84, .69, .95), '#1A4E36', 'stroke="#0E2E20" stroke-width="1.2"') + poly(sub(.26, .74, .73, .91), '#2A7250', 'stroke="#4A9A70" stroke-width=".8"') + '</g>')
    x, y = f(.1, .54)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="url(#g-laiton)" {T_}/>')
    # le chat noir sur le balcon, lierre
    s.append('<g filter="url(#taille)">' + boite(C, -4, 6, 312, 322, 0, 9, PIER) + boite(C, 62, 72, 312, 322, 0, 9, PIER) + boite(C, -8, 78, 321, 329, 0, 16, ton(PIER, 1.12)) + '</g>')
    s.append(g_(412, 526, .98, chat()))
    s.append(lierre([(262, 556), (256, 500), (262, 440), (256, 390), (270, 350), (264, 318)], r, 1.15, 7.5, 9) + lierre([(262, 390), (284, 376), (314, 370)], r, 1.0, 6.5, 6) + lierre([(262, 552), (290, 546), (322, 552), (354, 544)], r, 1.1, 7, 7) + lierre([(262, 440), (280, 452), (288, 474)], r, .8, 6, 5))
    s.append(lierre([(505, 588), (506, 552), (500, 470), (506, 380), (500, 290), (494, 230), (470, 204), (436, 196), (412, 192)], r, 1.35, 8, 9)
             + lierre([(500, 392), (474, 376), (440, 370)], r, 1.0, 6.5, 6) + lierre([(502, 556), (478, 542), (452, 548)], r, 1.0, 6.5, 6))
    return ''.join(s)


# ------------------------------------------------------------------ les deux maisons de côté
def maisons_cotes(r):
    s = []
    geran = ('#D84A54', '#E87A7A', '#F0A0A0')
    mauve = ('#8A9AE0', '#F6E8F0', '#C8B0F0', '#F0D060')
    for m, a0, a1, c in ((G, 440, ZB, PIER), (D, -ZB, -440, PIER)):
        g = m.cote == 'g'
        s.append('<g filter="url(#taille)">' + maconnerie(m, a0, a1, 280, 900, r, c, 31))
        q0, q1 = (ZB - 24, ZB) if g else (-ZB, -ZB + 24)
        for k in range(20):
            e = 0 if k % 2 else 10
            s.append(boite(m, *((q0 - e, q1) if g else (q0, q1 + e)), 292 + k * 31, 292 + k * 31 + 29.4, 0, 3, ton(c, 1.1 if k % 2 else 1.0), .8))
        s.append(rect(m, *((ZB - 26, ZB) if g else (-ZB, -ZB + 26)), 0, 292, 0, ton(c, .82)))
        for k in range(9):
            s.append(boite(m, *((q0, q1)), 4 + k * 31, 4 + k * 31 + 29.4, 0, 3, ton(c, 1.04 if k % 2 else .96), .8))
        s.append(corniche(m, a0, a1, 486, c) + corniche(m, a0, a1, 672, c) + '</g><g filter="url(#peint)">')
        z1, z2 = (848, 660)
        sg = 1 if g else -1
        s.append(fenetre(m, sg * z1, 342, 456, r, 37, 41, bac=geran) + fenetre(m, sg * z1, 524, 640, r, 37, 41, bac=mauve if g else geran))
        s.append(fenetre(m, sg * z2, 342, 456, r, 37, 41, bac=mauve if g else geran, allumee=False) + fenetre(m, sg * z2, 524, 640, r, 37, 41, balcon=True))
        s.append(fenetre(m, sg * z1, 706, 822, r, 37, 41, bac=geran) + '</g>')
    s.append(lierre([(0, 268), (24, 262), (40, 284), (38, 320), (30, 344)], r, 1.0, 8, 9) + lierre([(716, 0), (722, 40), (712, 92)], r, 1.2, 9, 11) + lierre([(6, 0), (30, 26), (48, 40)], r, 1.0, 9, 10))
    s.append(boutique(G, 440, 1048, '#8E1C2A', ('LE TAPISSIER', (664, 1036)), vit_tapissier, r, (704, 1004), (566, 676), ((684, 696), (1014, 1048))))
    s.append(boutique(D, -1048, -440, '#1D4A8C', ('LE BROCANTEUR', (-1036, -664)), vit_brocanteur, r, (-1004, -704), (-676, -566), ((-1048, -1014), (-696, -684))))
    return ''.join(s)


# ------------------------------------------------------------------ devant les boutiques
def devant(r):
    s = []
    rose, rouge = ('#F0A0B0', '#F6D8D8', '#E8C060'), ('#D8404A', '#F0787A', '#F6B0A8')
    # chez Célestine
    s.append(au_sol(-112, 1036, plante(r), 1.0, 8))
    s.append(au_sol(141, 1036, buis(r), 1.0, 8))
    s.append(au_sol(-52, 1020, charrette(r), .98, 0))
    ard = lambda a, h, d=0: (a * .94 + h * .1, -h)
    s.append(au_sol(18, 1018, ombre(20, 5) + tige('M12 -50 L25 -1', 3, BOIS) + f'<path d="M-18 -2 L-12 -58 L17 -62 L14 -5Z" fill="#8A5C34" {T_}/><path d="M-14 -8 L-9 -54 L13.4 -57.4 L10.6 -11Z" fill="#26302E" {T_}/>'
                    + ecrire(lambda a, h, d: (a * .96 + (h - 30) * .1, -h - a * .1), 'LIVRES', -9, 11, 40, 45.5, 0, '#F4EEDC', False) + '<path d="M0 -36 l1.4 3.2 l3.4 .3 l-2.6 2.2 l.9 3.4 l-3 -1.8 l-3 1.8 l.9 -3.4 l-2.6 -2.2 l3.4 -.3Z" fill="#F0D070"/>'
                    + ecrire(lambda a, h, d: (a * .96 + (h - 30) * .1, -h - a * .1), 'DU JOUR', -11, 10, 17, 21.5, 0, '#F4EEDC', False), .98, 0))
    # un pot de fleurs au bout de chaque trottoir ; un panier de tissus d'un côté, une chaise de l'autre
    H = HTR
    s.append(au_sol(-184, 962, pot_fleuri(r, rouge, 32), 1.02, H) + au_sol(-182, 822, panier(r), .94, H))
    s.append(au_sol(180, 962, pot_fleuri(r, rose, 32), 1.02, H) + chaise_v(D, -822, H))
    return ''.join(s)


# ------------------------------------------------------------------ la lumière
LANT = [(G, 690), (G, 1031), (C, -111), (C, 111), (D, -1031), (D, -690)]      # une sur chaque pilastre


def lanternes():
    """(x, y, échelle) de chaque lanterne : même modèle, même hauteur, donc un rythme régulier le long de la rue."""
    return [(*m(a, 214, 27 if m is C else 30), m.k(a) * .68) for m, a in LANT]


def lumieres():
    R = f'<rect width="{L_}" height="{H_}" '
    s = [R + 'fill="url(#g-nuit)" style="mix-blend-mode:multiply"/>', R + 'fill="url(#g-coin)" style="mix-blend-mode:multiply"/>']
    s.append('<g style="mix-blend-mode:soft-light">')
    for x, y, rx, ry in ((380, 800, 250, 230), (92, 850, 170, 220), (664, 850, 170, 220)):
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#g-chaud)"/>')
    s.append('</g><g style="mix-blend-mode:screen">')
    for x, y, rx, ry, op in ((380, 900, 170, 70, .36), (150, 950, 100, 100, .28), (606, 950, 100, 100, .28), (348, 700, 100, 80, .24), (100, 850, 90, 110, .18), (660, 850, 90, 110, .18)):
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#g-halo2)" opacity="{op}"/>')
    # fenêtres allumées
    for m, a, hs in ((C, 2, (399, 582, 764)), (G, 848, (399, 582, 764)), (G, 660, (582,)), (D, -848, (399, 582, 764)), (D, -660, (582,))):
        for h in hs:
            x, y = m(a, h)
            if y > -40:
                s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{50 * m.k(a):.0f}" ry="{70 * m.k(a):.0f}" fill="url(#g-halo2)" opacity=".2"/>')
    s.append('</g>')
    return ''.join(s)


def apres(r):
    """Par-dessus la nuit : les flammes des lanternes, les lettres d'or qui accrochent la lumière."""
    s = ['<g style="mix-blend-mode:screen">']
    for x, y, k in lanternes():
        s.append(f'<circle cx="{x:.1f}" cy="{y + 22 * k:.1f}" r="{62 * k:.0f}" fill="url(#g-halo2)" opacity=".5"/><circle cx="{x:.1f}" cy="{y + 22 * k:.1f}" r="{17 * k:.0f}" fill="url(#g-coeur)" opacity=".8"/>')
    s.append('</g>')
    return ''.join(s)


def defs():
    loc, rad, flou, relief = M.loc, M.rad, M.flou, M.relief
    lin = lambda n, st, x2=0, y2=1: f'<linearGradient id="{n}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in st) + '</linearGradient>'
    return ('<defs>' + flou('flou1', .7) + flou('flou2', 1.8) + flou('flou4', 4) + flou('flou8', 8) + flou('flou14', 16)
            + relief('taille', 235, .5, .9, .1, '.12', 2.2, .7, graine=5) + relief('peint', 235, .8, .8, .1, '.08 .3', 1.7, .6, graine=9)
            + relief('pave', 250, .5, 1.5, .07, '.12', 3.2, .7, graine=15) + relief('fonte', 240, .6, .8, .2, '.3', 3, .8, graine=18)
            + lin('g-ciel', ((0, '#2A3A72'), (.08, '#4A4E92'), (.17, '#9A7CB4'), (1, '#8A7AA8')))
            + lin('g-pot', ((0, '#8A4428'), (.35, '#D07E50'), (1, '#6E3420')), 1, 0) + lin('g-laiton', ((0, '#F0CC74'), (.5, '#C08E38'), (1, '#7A541C')), 1, 1)
            + lin('g-or', ((0, '#FFF0B8'), (.5, '#E8BE64'), (1, '#C08E3A'))) + lin('g-zinc', ((0, '#4A4858'), (.35, '#9A98A8'), (1, '#3A3848')), 1, 0)
            + lin('g-fenetre', ((0, '#FFDF8E'), (.5, '#FFCB6A'), (1, '#E89A40'))) + lin('g-passage', ((0, '#6A4A4A'), (.5, '#E0A060'), (1, '#8A6048')))
            + lin('g-verre', ((0, '#FFD070'), (.5, '#FFF2B8'), (1, '#F0A840')))
            + '<radialGradient id="g-vitrine" cx=".5" cy=".12" r="1.05"><stop offset="0" stop-color="#FFF0B4"/><stop offset=".4" stop-color="#FFCE74"/><stop offset=".8" stop-color="#D88C42"/><stop offset="1" stop-color="#9A5628"/></radialGradient>'
            + loc('g-halo', [(0, '#FFE6A0', .7), (.3, '#FFC060', .28), (1, '#FF9A40', 0)]) + loc('g-halo2', [(0, '#FFC468', .75), (.35, '#F08A3A', .34), (1, '#A04A20', 0)])
            + loc('g-coeur', [(0, '#FFFBE0', 1), (.5, '#FFE08A', .6), (1, '#FFB040', 0)]) + loc('g-chaud', [(0, '#FFD890', .9), (.5, '#FFB060', .45), (1, '#FF9A50', 0)])
            + rad('g-nuit', 378, 800, 900, [(0, '#FFF4E4', 1), (.35, '#EEDCD4', 1), (.7, '#BCA8BE', 1), (1, '#8E80A8', 1)])
            + rad('g-coin', 378, 760, 860, [(0, '#FFFFFF', 1), (.6, '#FFFFFF', 1), (.86, '#CCBED2', 1), (1, '#8C7CA0', 1)])
            + '</defs>')


def ecrire_svg():
    corps = scene()
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L_} {H_}" width="{L_}" height="{H_}">{defs()}{corps}</svg>\n'
    (ICI / 'svg' / 'ruelle-source.svg').write_text(s, encoding='utf-8')
    return len(s)


def ecrire_devantures():
    """Les trois devantures seules, de face, sur fond transparent (pièces réutilisables)."""
    m = Mur('plat')
    pil = lambda a, b: ((a, a + 22), (b - 22, b))
    for nom, a in (('celestine', (0, 262, '#1F5E40', ('CÉLESTINE', (36, 226)), vit_livres, random.Random(3), (32, 160), (180, 232), pil(0, 262))),
                   ('tapissier', (0, 380, '#8E1C2A', ('LE TAPISSIER', (70, 310)), vit_tapissier, random.Random(4), (120, 348), (34, 98), pil(0, 380))),
                   ('brocanteur', (0, 380, '#1D4A8C', ('LE BROCANTEUR', (60, 320)), vit_brocanteur, random.Random(5), (32, 260), (282, 346), pil(0, 380)))):
        w, h = a[1] + 32, 322
        corps = boutique(m, *a)
        (ICI / 'svg' / f'devanture-{nom}-source.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 2}" height="{h * 2}">{defs()}{corps}</svg>\n', encoding='utf-8')


if __name__ == '__main__':
    print('svg/ruelle-source.svg', ecrire_svg(), 'caractères')
    ecrire_devantures()
