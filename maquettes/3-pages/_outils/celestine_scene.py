"""L'intérieur de la boutique de Célestine : la bibliothèque en perspective, Célestine, le comptoir, les livres du jour.

Même méthode que la salle des potions et la ruelle : chaque morceau est un dessin SVG (svg/cel-*-source.svg),
transformé en image par rendre-salle.js puis converti en webp dans objets/. Les morceaux sont séparés pour que la page
s'adapte à toutes les tailles d'écran : la salle en haut, le comptoir en bas, et des livres que l'on peut toucher.
    python3 _outils/celestine_scene.py          (affiche chaque morceau et l'échelle à donner à rendre-salle.js)
"""
import math
import random
from pathlib import Path

import ruelle_scene as R
import salle as M
from ruelle_scene import T_, boite, face, g_, loin, plan, rect, tige
from salle import TRAIT, bois, lisse, poly, pts, ton, uid

ICI = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ la salle : repère
LS, HS = 756, 782            # la salle ; le comptoir passe devant, en bas
F_, CX, CY, OEIL = 1000, 378, 540, 296
W, PROF = 330, 50            # demi-largeur, profondeur des étagères
ZB = 1376                    # le mur du fond
ZN = 700                     # au plus près de nous (hors cadre)
HT = 620                     # haut des bibliothèques, là où part le toit
FA = 1040


def P(x, h, z):
    return CX + F_ * x / z, CY + F_ * (OEIL - h) / z


class Mur:
    def __init__(self, cote):
        self.cote = cote

    def __call__(self, a, h, d=0):
        if self.cote == 'g':
            return P(-W + d, h, a)
        if self.cote == 'd':
            return P(W - d, h, -a)
        return P(a, h, ZB - d)

    def k(self, a, d=0):
        return F_ / (a if self.cote == 'g' else -a if self.cote == 'd' else ZB - d)


G, D, C = Mur('g'), Mur('d'), Mur('f')

BRUN, SOMBRE, CLAIR = '#8A5632', '#4A2A1A', '#A86E42'
RELIURES = ('#8E3440', '#A24A3C', '#6E2836', '#2F4A74', '#3E6088', '#28386A', '#3E6A50', '#54805E', '#5E4480', '#7A5690', '#8A5A34', '#A87A44', '#3C6A70', '#B08A4E')


def reliure(r, f=1.0):
    return ton(r.choice(RELIURES), r.uniform(.82, 1.14) * f)


# ------------------------------------------------------------------ des livres sur une étagère
def rangee(m, a0, a1, h, haut, d0, d1, r, wmin, wmax, f=1.0, or_=True):
    """Une rangée de livres : volumes un peu inégaux, filets dorés, un livre penché ou un petit vide de temps en temps."""
    l, a = [], a0
    while a < a1 - wmin * .6:
        w = min(r.uniform(wmin, wmax), a1 - a)
        q = r.random()
        hh = haut * r.uniform(.72, .97)
        c = reliure(r, f)
        if q < .05:
            a += w * .8
            continue
        if q < .13 and a + w * 2.2 < a1:
            l.append((a, 'penche', w, hh * .94, c)); a += w * 1.9
            continue
        l.append((a, 'droit', w, hh, c)); a += w + .6
    s = []
    for a, sorte, w, hh, c in loin(m, l):
        if sorte == 'penche':
            e = w * .8
            s.append(poly([m(a + e, h + hh, d1), m(a + e + w * .95, h + hh * .985, d1), m(a + w * .95, h, d1), m(a, h, d1)], c, f'stroke="{TRAIT}" stroke-width=".8"'))
            continue
        s.append(boite(m, a, a + w, h, h + hh, d0, d1, c, .8))
        s.append(rect(m, a + w * .1, a + w * .34, h + 1, h + hh - 1, d1 + .2, ton(c, 1.4), 'opacity=".45"'))
        s.append(rect(m, a + w * .8, a + w, h, h + hh, d1 + .2, ton(c, .5), 'opacity=".5"'))
        if or_:
            for t in (.13, .2, .82):
                s.append(rect(m, a, a + w, h + hh * t, h + hh * t + max(1.2, haut * .022), d1 + .3, '#D8AE5E', 'opacity=".8"'))
    return ''.join(s)


def pile(m, a, h, d0, d1, r, n=3, l=54):
    """Une petite pile de livres couchés."""
    s, y = '', h
    for k in range(n):
        c, e, q = reliure(r, 1.15), r.uniform(13, 17), r.uniform(-4, 4)
        a0, a1 = a - l / 2 + q + k * 2, a + l / 2 + q - k * 2
        s += boite(m, a0, a1, y, y + e, d0, d1 - 2, '#F0DDB8', .8) + boite(m, a0 - 1, a1 + 1, y, y + 2.6, d0, d1, c, .8) + boite(m, a0 - 1, a1 + 1, y + e - 2.6, y + e, d0, d1, c, .8)
        s += boite(m, a0 - 2, a0 + 3, y, y + e, d0, d1, c, .8) if m.cote == 'f' else rect(m, a0, a1, y, y + e, d1 + .2, c, f'stroke="{TRAIT}" stroke-width=".9"') + rect(m, a0 + l * .12, a0 + l * .16, y, y + e, d1 + .4, '#E0B45E') + rect(m, a1 - l * .16, a1 - l * .12, y, y + e, d1 + .4, '#E0B45E')
        y += e
    return s


def couverture(m, a, h, d, c, w=52, ht=70, motif=0):
    """Un livre présenté de face sur l'étagère, avec un motif doré."""
    s = boite(m, a - w / 2, a + w / 2, h, h + ht, d - 7, d, c, 1)
    s += rect(m, a - w / 2 + 4, a + w / 2 - 4, h + 5, h + ht - 5, d + .3, 'none', 'stroke="#E0B45E" stroke-width="1.3"')
    dessins = ('<path d="M0 -15 L4 -4 L15 0 L4 4 L0 15 L-4 4 L-15 0 L-4 -4Z" fill="#E8C070"/>',
               '<path d="M5 -14 A14 14 0 1 0 5 14 A11 11 0 1 1 5 -14Z" fill="#E8C070"/>',
               '<path d="M0 16 V-6 M0 6 Q-12 2 -13 -9 Q-2 -8 0 6 M0 2 Q12 -2 13 -13 Q2 -12 0 2" fill="#E8C070" stroke="#E8C070" stroke-width="1.5"/>')
    return s + face(m, a, h + ht / 2, d + .5, dessins[motif % 3], w / 52)


# ------------------------------------------------------------------ la charpente
def pente(s_, z, cote, e=0):
    """s_ de 0 (le haut du mur) à 1 (le faîte) ; e = épaisseur sous le toit."""
    x = -W * (1 - s_)
    return P(x if cote < 0 else -x, HT + 212 * s_ - e, z)


def charpente(r):
    s = ['<g filter="url(#planche)">']
    n = 7
    for cote in (-1, 1):
        for k in range(n):
            s0, s1 = k / n, (k + 1) / n
            s.append(bois(lambda u, t, a=s0, b=s1, c=cote: pente(a + (b - a) * t, ZB + (ZN - ZB) * u, c), ton('#6A4028', r.uniform(.82, 1.05) * (.8 + .04 * k)), r, 7, True, .2, .8))
    # chevrons, du fond vers nous
    for z in range(1310, 700, -118):
        for cote in (-1, 1):
            f = lambda u, t, c=cote, z=z: pente(u, z + 24 * t, c, 20)
            s.append(poly([pente(0, z, cote, 0), pente(1, z, cote, 0), pente(1, z, cote, 22), pente(0, z, cote, 22)], '#8A5A38', f'stroke="{TRAIT}" stroke-width="1.2"'))
            s.append(bois(f, '#553220', r, 5, True, 0, .8))
    # la panne faîtière et deux pannes, qui filent vers le fond
    for s_, l in ((1, 24), (.46, 15)):
        for cote in ((-1, 1) if s_ < 1 else (1,)):
            x = -W * (1 - s_) * (-cote if s_ < 1 else 0)
            h = HT + 212 * s_ - 24
            x = (W * (1 - s_)) * cote
            q = lambda u, t: P(x - l + 2 * l * t, h - 14, ZB + (ZN - ZB) * u)
            s.append(poly([P(x - l, h + 14, ZB), P(x - l, h + 14, ZN), P(x - l, h - 14, ZN), P(x - l, h - 14, ZB)], '#7A4C2E', f'stroke="{TRAIT}" stroke-width="1"') if x > 0 else
                     poly([P(x + l, h + 14, ZB), P(x + l, h + 14, ZN), P(x + l, h - 14, ZN), P(x + l, h - 14, ZB)], '#7A4C2E', f'stroke="{TRAIT}" stroke-width="1"'))
            s.append(bois(q, '#5E3822', r, 6, True, 0, .8))
    return ''.join(s) + '</g>'


def arc(z, rx, h0, ry, ep, e_prof, r, c='#8A5836'):
    """Un grand arc de bois : face avant, dessous, et une moulure claire."""
    a = [math.pi * k / 40 for k in range(41)]
    I = lambda t, z_, q=0: P(-(rx + q) * math.cos(t), h0 + (ry + q) * math.sin(t), z_)
    s = '<g filter="url(#planche)">'
    s += poly([I(t, z) for t in a] + [I(t, z + e_prof) for t in reversed(a)], ton(c, .5), f'stroke="{TRAIT}" stroke-width="1.2"')
    s += poly([I(t, z) for t in a] + [I(t, z, ep) for t in reversed(a)], c, f'stroke="{TRAIT}" stroke-width="1.6"')
    for q in (.16, .3, .52, .7, .86):
        s += f'<path d="{lisse([I(t, z, ep * q + r.uniform(-1, 1)) for t in a], False)}" fill="none" stroke="{ton(c, r.choice((.6, .68, 1.3)))}" stroke-width="1" opacity=".55"/>'
    s += f'<path d="{lisse([I(t, z, 3) for t in a], False)}" fill="none" stroke="{ton(c, 1.5)}" stroke-width="2" opacity=".6"/>'
    # joints des claveaux
    for t in (.62, 1.18, math.pi - 1.18, math.pi - .62):
        (x0, y0), (x1, y1) = I(t, z), I(t, z, ep)
        s += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{TRAIT}" stroke-width="1.6"/>'
        x, y = I(t + .05, z, ep / 2)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="{ton(c, .45)}"/>'
    return s + '</g>'


def corbeaux(r):
    """Les deux consoles sculptées qui portent le grand arc."""
    s = '<g filter="url(#planche)">'
    for sg in (-1, 1):
        q = lambda x, h: P(sg * x, h, 829)
        l = [q(284, 492), q(284, 474), q(296, 462), q(300, 436), q(312, 420), q(316, 398), q(334, 398), q(334, 492)]
        s += poly(l, '#96603A', f'stroke="{TRAIT}" stroke-width="1.8" stroke-linejoin="round"')
        (x0, y0), (x1, y1) = q(284, 476), q(334, 476)
        s += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{TRAIT}" stroke-width="1.4"/><path d="M{x0:.1f} {y0 - 20:.1f} L{x1:.1f} {y1 - 20:.1f}" stroke="#D89A64" stroke-width="1.6" opacity=".6"/>'
    return s + '</g>'


# ------------------------------------------------------------------ les bibliothèques
NIV = (150, 244, 338, 432, 526)          # dessus des tablettes
PAS = 94


def biblio_fond(r):
    x0, x1 = -W + PROF, W - PROF
    pignon = pts([C(-W, 0), C(-W, HT), C(0, HT + 212), C(W, HT), C(W, 0)])
    s = [f'<clipPath id="c-pi"><polygon points="{pignon}"/></clipPath><polygon points="{pignon}" fill="#3A2014"/><g filter="url(#planche)"><g clip-path="url(#c-pi)">']
    for k in range(14):
        a = -W + 2 * W * k / 14
        s.append(bois(lambda u, t: C(a + 2 * W / 14 * t, 860 - 260 * u, 1), ton('#5A3520', r.uniform(.88, 1.08)), r, 4, True, .1, .6))
    s.append('</g></g>')
    # haut de l'arc : deux rangs de plus
    for h, l in ((HT + 6, 190), (HT + 88, 96)):
        s.append(rect(C, -l - 5, l + 5, h, h + 66, 2, '#2C180E') + rangee(C, -l, l, h, 60, 14, 40, r, 9, 17, .56))
        s.append(boite(C, -l - 14, l + 14, h - 8, h, 0, 46, ton(BRUN, .74), .9))
    # trois travées
    w = (x1 - x0) / 3
    for k in range(3):
        a0, a1 = x0 + w * k + 7, x0 + w * (k + 1) - 7
        s.append(rect(C, a0 - 7, a1 + 7, 150, HT, 2, '#2E1A10'))
        for j, h in enumerate(NIV):
            f = .78 - .05 * j
            if (k, j) in ((0, 3), (2, 1)):
                m_ = a0 + (a1 - a0) * .62
                s.append(rangee(C, a0, m_, h, 74, 12, 42, r, 9, 18, f) + pile(C, (m_ + a1) / 2 + 2, h, 14, 44, r, 3, 50))
            else:
                s.append(rangee(C, a0, a1, h, 74, 12, 42, r, 9, 18, f))
            s.append(boite(C, a0 - 7, a1 + 7, h - 9, h, 0, 50, ton(BRUN, .92 - .04 * j), .9))
    s.append('<g filter="url(#planche)">')
    s.append(boite(C, x0 - 4, x1 + 4, HT - 6, HT + 6, 0, 58, ton(BRUN, .86)))
    # montants
    for k in range(4):
        a = x0 + w * k
        s.append(boite(C, a - 8, a + 8, 146, HT - 6, 0, 56, ton(BRUN, .95)) + rect(C, a - 4, a + 4, 156, HT - 16, 56.3, ton(BRUN, .75), f'stroke="{ton(BRUN, .5)}" stroke-width=".8"'))
    # meuble bas à portes
    s.append(boite(C, x0, x1, 0, 142, 0, 58, ton(BRUN, .9)))
    for k in range(6):
        a0, a1 = x0 + (x1 - x0) * k / 6 + 4, x0 + (x1 - x0) * (k + 1) / 6 - 4
        s.append(R.panneau(C, a0, a1, 12, 134, 58.4, ton(BRUN, 1.0)))
        x, y = C(a1 - 9 if k % 2 == 0 else a0 + 9, 76, 60)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width=".7"/>')
    s.append(boite(C, x0 - 2, x1 + 2, 142, 151, 0, 66, CLAIR) + '</g>')
    return ''.join(s)


def biblio_cote(m, r):
    g = m.cote == 'g'
    z = lambda a, b: (a, b) if g else (-b, -a)
    A0, A1 = z(ZN, ZB - PROF)
    s = [rect(m, A0, A1, 0, HT, 1, '#2C180E')]
    f_z = lambda q: .66 + .34 * (1 - (q - ZN) / (ZB - ZN))
    planche = lambda x: f'<g filter="url(#planche)">{x}</g>'
    for q0, q1 in ((1204, 1322), (1020, 1188), (836, 1004), (ZN, 820)):
        a0, a1 = z(q1, q1 + 16)          # le montant du fond de la travée, puis ses tablettes et ses livres
        s.append(planche(boite(m, a0, a1, 146, HT - 8, 0, 56, ton(BRUN, .98 * f_z(q0)))))
        a0, a1 = z(q0, q1)
        for j, h in enumerate(NIV):
            f = f_z(q0) * (1 - .04 * j)
            s.append(boite(m, a0, a1, h - 9, h, 0, 50, ton(BRUN, 1.0 - .05 * j), .9))
            if q0 == ZN and j in (1, 2, 3):
                s.append(couverture(m, z(778, 778)[0], h, 40, ton((('#5E4480', '#3E6A50', '#A87A44'), ('#8A5A34', '#2F4A74', '#8E3440'))[0 if g else 1][j - 1], .95), 54, 76, j + (0 if g else 1)))
            else:
                s.append(rangee(m, a0, a1, h, 78, 8, 42, r, 18, 32, f))
    s.append('<g filter="url(#planche)">')
    s.append(boite(m, A0, A1, HT - 8, HT + 6, 0, 58, ton(BRUN, .85)))
    # meuble bas, plus profond : on y pose des piles de livres
    s.append(boite(m, A0, A1, 0, 142, 0, 92, ton(BRUN, .88)))
    for k in range(5):
        q0 = ZN + (ZB - PROF - ZN) * k / 5
        a0, a1 = z(q0 + 6, q0 + (ZB - PROF - ZN) / 5 - 6)
        s.append(R.panneau(m, a0, a1, 14, 132, 92.4, ton(BRUN, .96)))
    s.append(boite(m, A0, A1, 142, 152, 0, 100, CLAIR) + '</g>')
    for q, n, e in ((1150, 2, .86), (880, 3, 1.18)):
        x, y = m(z(q, q)[0], 152, 62)
        s.append(g_(x, y, e, livres_empiles(r, n)))
    return ''.join(s)


def plancher(r):
    s = ['<g filter="url(#planche)">']
    n = 13
    for k in range(n):
        x0, x1 = -W + 2 * W * k / n, -W + 2 * W * (k + 1) / n
        s.append(bois(lambda u, t: P(x0 + (x1 - x0) * t, 0, ZB + (ZN - ZB) * u), ton('#8A5A38', r.uniform(.86, 1.08)), r, 5, True, .2, .8))
    return ''.join(s) + '</g>'


def echelle(sg, r):
    """Une échelle appuyée contre les rayonnages."""
    pied, haut = -166 * -sg, 276 * sg
    pied = 166 * sg
    M_ = lambda t, z: P(pied + (haut - pied) * t, 455 * t, z)
    s = '<g filter="url(#planche)">'
    for k in range(1, 10):
        t = k * .1 + .02
        (x0, y0), (x1, y1) = M_(t, 1070), M_(t, 1180)
        s += tige(f'M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}', 4.4, '#9A6438', 1.4)
    for z, w in ((1180, 6.4), (1070, 7.6)):
        (x0, y0), (x1, y1) = M_(0, z), M_(1, z)
        s += tige(f'M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}', w, '#A46A3C', 1.35)
    return s + '</g>'


def livres_empiles(r, n):
    """Quelques livres couchés les uns sur les autres (origine : au milieu, en bas)."""
    s, yy = '', 0
    k0 = r.randrange(4)
    for k in range(n):
        w, h, c = ((46, 13, '#9A3A44'), (42, 11, '#B8843E'), (44, 13, '#35558A'), (38, 11, '#7E5A9A'), (44, 12, '#3E7A56'))[(k + k0) % 5]
        q = r.uniform(-3, 3)
        s += (f'<rect x="{-w / 2 + q:.1f}" y="{yy - h}" width="{w}" height="{h}" rx="1.5" fill="{c}" {T_}/><rect x="{w / 2 + q - 7:.1f}" y="{yy - h + 2}" width="7.6" height="{h - 4}" fill="#F0DDB8" stroke="{TRAIT}" stroke-width=".7"/>'
              f'<path d="M{-w / 2 + q + 5:.1f} {yy - h} v{h} M{-w / 2 + q + 9:.1f} {yy - h} v{h}" stroke="#E0B45E" stroke-width="1.2"/><path d="M{-w / 2 + q + 2:.1f} {yy - h + 2:.1f} h{w - 12}" stroke="{ton(c, 1.5)}" stroke-width="1" opacity=".7"/>')
        yy -= h
    return s


def tabouret(r):
    x, y = P(170, 0, 1230)
    s = R.ombre(34, 7) + tige('M-15 -84 L-24 -2 M15 -84 L24 -2 M-5 -84 L-8 4 M7 -84 L11 4', 5, '#8A5632') + tige('M-21 -34 L21 -34', 3.4, '#8A5632')
    s += f'<ellipse cx="0" cy="-86" rx="29" ry="8" fill="#A87044" {T_}/><path d="M-29 -86 V-80 Q0 -68 29 -80 V-86 Q0 -74 -29 -86Z" fill="#7A4A2C" {T_}/>'
    s += f'<g transform="translate(0 -88)">{livres_empiles(r, 4)}</g>'
    return g_(x, y, .94, s)


# ------------------------------------------------------------------ guirlandes, étoiles, lanternes
def etoile(x, y, q, a=0, c='url(#g-etoile)'):
    p = []
    for k in range(10):
        t = -math.pi / 2 + k * math.pi / 5 + a
        e = q if k % 2 == 0 else q * .5
        p.append((x + e * math.cos(t), y + e * math.sin(t)))
    return f'<polygon points="{pts(p)}" fill="{c}" stroke="#7A4A18" stroke-width="{max(.9, q * .1):.1f}" stroke-linejoin="round"/>'


def chainette(a, b, creux, n=24):
    (x0, y0), (x1, y1) = a, b
    return [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + creux * 4 * (k / n) * (1 - k / n)) for k in range(n + 1)]


GUIRLANDES = [((56, 172), (276, 214), 30), ((276, 214), (480, 214), 78), ((480, 214), (700, 172), 30)]
ETOILES = [(170, 276, 14, 222), (242, 322, 11, 208), (194, 246, 9, 226), (572, 260, 14, 224), (530, 304, 12, 208), (480, 298, 8, 216)]
LANT = [(118, 262, 1.0), (638, 262, 1.0)]


def guirlandes(r):
    s = []
    for x, y, q, y0 in ETOILES:
        s.append(f'<path d="M{x} {y0} V{y - q}" stroke="#D8B070" stroke-width="1" opacity=".8"/><circle cx="{x}" cy="{y}" r="{q * 2.4:.0f}" fill="url(#g-halo)" opacity=".55"/>' + etoile(x, y, q, r.uniform(-.15, .15)))
    for a, b, c in GUIRLANDES:
        l = chainette(a, b, c)
        s.append(f'<path d="{lisse(l, False)}" fill="none" stroke="#3A2414" stroke-width="2"/><path d="{lisse(l, False)}" fill="none" stroke="#B8904E" stroke-width=".9"/>')
        n = max(6, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 25))
        for k in range(n + 1):
            x, y = l[round(k * 24 / n)]
            s.append(f'<circle cx="{x:.1f}" cy="{y + 5:.1f}" r="11" fill="url(#g-halo)" opacity=".6"/><rect x="{x - 1.5:.1f}" y="{y:.1f}" width="3" height="3" fill="#3A2414"/><ellipse cx="{x:.1f}" cy="{y + 6:.1f}" rx="2.9" ry="3.8" fill="#FFF0B0" stroke="#C88A38" stroke-width=".7"/>')
    return ''.join(s)


def lanternes():
    s = ''
    for x, y, k in LANT:
        s += ''.join(f'<ellipse cx="{x}" cy="{yy}" rx="{2 if q % 2 else 3.2}" ry="4.6" fill="none" stroke="#1E1618" stroke-width="1.8"/>' for q, yy in enumerate(range(int(y) - 96, int(y) - 8, 7)))
        s += g_(x, y, k * 1.28, R.lanterne())
    return s


def lumiere_salle():
    R_ = f'<rect width="{LS}" height="{HS}" '
    s = [R_ + 'fill="url(#c-nuit)" style="mix-blend-mode:multiply"/>', '<g style="mix-blend-mode:soft-light">']
    for x, y, rx, ry in ((118, 300, 190, 190), (638, 300, 190, 190), (378, 330, 260, 190), (378, 640, 330, 150)):
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#g-chaud)"/>')
    s.append('</g><g style="mix-blend-mode:screen">')
    for x, y, q, o in ((118, 290, 120, .55), (638, 290, 120, .55), (378, 300, 180, .22)):
        s.append(f'<circle cx="{x}" cy="{y}" r="{q}" fill="url(#g-halo2)" opacity="{o}"/>')
    return ''.join(s) + '</g>'


def salle():
    r = random.Random(41)
    s = [f'<rect width="{LS}" height="{HS}" fill="#2A1810"/>', charpente(r), biblio_fond(r), arc(ZB - 62, 254, HT + 4, 168, 24, 0, r, '#7A4C2E'), plancher(r)]
    s += [biblio_cote(G, r), biblio_cote(D, r), echelle(-1, r), echelle(1, r), tabouret(r)]
    s += [arc(830, 288, 490, 282, 38, 50, r), corbeaux(r), lumiere_salle(), guirlandes(r), lanternes()]
    return ''.join(s)


# ------------------------------------------------------------------ Célestine
LC, HC = 410, 440


def celestine():
    """La renarde libraire : chapeau de sorcière, lunettes rondes, robe verte brodée d'étoiles."""
    ROUX, ROUX2, CREME, BRUNP, VERT, NUIT = '#E9853C', '#C9602A', '#FCEBD0', '#4E2A1E', '#2F7148', '#36404E'
    t = lambda d, f, w=2, x='': f'<path d="{d}" fill="{f}" stroke="{TRAIT}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
    l = lambda d, c, w, o=1: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
    n = [0]

    def ombre(forme, d, c, o=.35):
        n[0] += 1
        return f'<clipPath id="ce{n[0]}"><path d="{forme}"/></clipPath><path d="{d}" clip-path="url(#ce{n[0]})" fill="{c}" opacity="{o}"/>'
    br = lambda x, y, q=1: f'<path transform="translate({x} {y}) scale({q})" d="M0 -6 L1.6 -1.6 L6 0 L1.6 1.6 L0 6 L-1.6 1.6 L-6 0 L-1.6 -1.6Z" fill="#F0CC74"/>'
    mir = lambda s_: f'<g transform="translate(376 0) scale(-1 1)">{s_}</g>'
    s = ['<clipPath id="ce-c"><rect x="-10" y="-10" width="430" height="432"/></clipPath><g transform="translate(6 4)"><g filter="url(#doux)"><g clip-path="url(#ce-c)">']
    # la queue
    q = 'M136 436 C80 434 36 402 30 350 C27 312 4 292 12 254 C17 232 34 234 50 244 C90 262 116 304 116 350 C117 384 134 404 160 420Z'
    s += [t(q, 'url(#c-queue)', 2.4), ombre(q, 'M60 430 C96 420 104 380 96 330 C92 304 80 284 64 270 L130 280 L170 440Z', '#8A3A18', .28)]
    s.append(t('M29 338 C25 308 4 290 12 254 C17 232 34 234 50 244 C76 256 96 280 107 308 L96 304 L91 322 L80 308 L71 330 L60 312 L50 336 L41 318Z', CREME, 1.8))
    s += [l('M30 262 Q32 284 44 300 M46 256 Q56 272 72 284', '#D8B894', 1.6, .8), l('M44 356 Q52 390 84 410 M62 348 Q66 376 90 394', '#B85A24', 2, .7)]
    # robe, bras gauche (posé sur le comptoir)
    robe = 'M146 272 C122 280 114 306 112 346 C110 386 114 414 108 438 H268 C262 404 260 376 258 346 C256 306 248 280 226 272 Q186 262 146 272Z'
    s += [t(robe, 'url(#c-robe)', 2.4), ombre(robe, 'M226 270 C240 320 236 400 246 440 H272 V268Z M112 392 Q186 410 262 392 L262 402 Q186 422 110 402Z', '#12361F', .4)]
    s += [l('M150 398 Q146 418 144 436 M186 402 V436 M222 398 Q228 418 230 436', '#1E5232', 2, .8)]
    # col : pelage et liseré d'or
    s += [t('M150 262 L160 304 Q186 326 212 304 L222 262Z', CREME, 1.8), t('M152 250 L156 282 Q186 300 216 282 L220 250Z', ROUX, 1.6)]
    s += [ombre('M152 250 L156 282 Q186 300 216 282 L220 250Z', 'M150 250 H222 V268 Q186 288 150 268Z', '#7A3010', .45)]
    s += [l('M172 300 l4 9 l5 -7 l5 10 l5 -10 l5 7 l4 -9', '#D8B894', 1.4, .9)]
    s += [l('M147 270 L158 306 Q186 331 214 306 L225 270', TRAIT, 7), l('M147 270 L158 306 Q186 331 214 306 L225 270', '#E8BC5C', 4.4), l('M148 270 L159 304 Q186 328 213 304', '#FFE9A8', 1.2, .8)]
    # ceinture
    s += [t('M112 372 Q186 390 259 372 L261 388 Q186 406 111 388Z', '#6A3C24', 2), l('M114 376 Q186 393 257 376', '#A8704A', 1.4, .8)]
    # pendentif
    s += [l('M160 276 Q172 312 186 330 Q200 312 212 276', '#5A3018', 2), f'<ellipse cx="186" cy="339" rx="9" ry="11" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width="1.6"/><ellipse cx="186" cy="339" rx="4.6" ry="6.4" fill="#FFE08A" stroke="#8A5A1E" stroke-width="1"/><circle cx="184.6" cy="336.6" r="1.6" fill="#fff"/>']
    s += [br(134, 316, 1.1), br(140, 354, .8), br(232, 322, 1.1), br(236, 356, .8), br(166, 356, .7), br(208, 360, .8), br(132, 414, 1), br(168, 420, .8), br(208, 416, 1), br(244, 420, .8)]
    mg = 'M136 280 C104 286 88 326 88 366 C88 396 98 420 122 424 C142 427 160 424 172 416 C168 402 160 390 158 372 C156 342 152 304 136 280Z'
    s += [t(mg, 'url(#c-manche)', 2.4), ombre(mg, 'M140 290 C132 330 140 380 128 426 H180 V290Z', '#12361F', .35), l('M104 332 Q100 360 106 386 M120 326 Q116 350 120 372', '#205636', 2, .8)]
    s += [l('M122 424 C142 427 160 424 172 416 C168 404 163 396 160 384', '#E8BC5C', 4), br(112, 352, 1.1), br(126, 396, .9), br(110, 398, .7), br(134, 330, .8)]
    # bras droit : il montre les livres
    doigts = 'M342 318 Q338 308 341 299 M352 318 Q366 308 377 297 M353 322 Q374 314 389 307 M352 327 Q374 325 390 320'
    s += [l(doigts, TRAIT, 15), t('M308 334 C316 318 332 308 348 306 C362 306 366 330 356 338 C346 346 334 350 324 352Z', BRUNP, 4), l(doigts, BRUNP, 11), t('M312 334 C320 320 334 311 348 309 C360 310 362 328 354 335 C344 343 334 346 325 348Z', BRUNP, 0, 'stroke-opacity="0"')]
    s += [l('M358 311 Q367 304 375 296 M362 317 Q376 311 387 305 M362 324 Q377 322 388 318', '#8A5A44', 2, .8), l('M320 330 Q332 317 346 314', '#7A4A36', 3, .8)]
    md = 'M234 280 C258 286 270 310 274 342 C288 338 300 328 310 316 L334 350 C338 384 312 412 280 411 C254 410 244 388 242 356Z'
    s += [t(md, 'url(#c-manche)', 2.4), ombre(md, 'M274 342 C290 338 300 330 312 318 L320 330 C306 350 286 358 268 360 C250 352 240 320 236 290Z', '#4E9A68', .3), ombre(md, 'M244 372 Q276 404 334 356 V420 H240Z', '#12361F', .4)]
    s += [l('M310 316 L334 350 C336 362 334 372 330 380', '#E8BC5C', 4), l('M274 342 Q268 352 258 358', '#1E5232', 2), br(262, 322, 1), br(292, 362, 1.1), br(270, 386, .9), br(312, 376, .8), br(252, 344, .7)]
    # la patte posée sur le comptoir (elle dépasse du bas de la robe)
    s.append('</g>')
    griffe = 'M150 406 C168 398 192 400 208 410 C220 418 219 432 205 433 L152 433 C140 430 138 412 150 406Z'
    s += ['<ellipse cx="182" cy="432" rx="38" ry="5" fill="#0A0406" opacity=".4" filter="url(#flou2)"/>', t(griffe, BRUNP, 2.2), l('M192 416 Q204 417 211 423 M184 423 Q196 424 204 429', '#8A5A44', 1.8), l('M156 409 Q174 403 192 407', '#8A5640', 2.4, .7)]
    s += [l('M124 424 C142 424 160 422 172 416 C168 404 163 396 160 384', '#E8BC5C', 4)]
    s.append('</g><g transform="rotate(-5 186 268)"><g filter="url(#doux)">')
    # dessous du bord du chapeau, derrière la tête
    s += [t('M34 178 C60 128 130 112 200 112 C280 110 336 112 354 126 C350 158 316 184 266 186 H116 C78 194 40 194 34 178Z', '#1C222C', 2.4)]
    # tête : des joues touffues, un museau fin
    tete = ('M186 268 C166 268 143 257 128 243 L112 247 L116 233 L96 231 L106 217 L88 205 C102 202 108 192 110 178 C112 148 134 122 186 118 '
            'C238 122 260 148 262 178 C264 192 270 202 284 205 L266 217 L276 231 L256 233 L260 247 L244 243 C229 257 206 268 186 268Z')
    s += [t(tete, 'url(#c-tete)', 2.6)]
    joues = 'M84 206 C112 192 140 204 156 216 C168 224 178 219 186 208 C194 219 204 224 216 216 C232 204 260 192 288 206 V276 H84Z'
    s += [f'<clipPath id="ce-t"><path d="{tete}"/></clipPath><g clip-path="url(#ce-t)"><path d="{joues}" fill="{CREME}"/><path d="M96 240 Q186 292 276 240 V284 H96Z" fill="#D8A880" opacity=".42"/>'
          f'<path d="M96 110 H276 V152 Q190 134 96 172Z" fill="#7A2E10" opacity=".45"/>'
          '<ellipse cx="130" cy="216" rx="16" ry="10" fill="#F08A7A" opacity=".6" filter="url(#flou2)"/><ellipse cx="242" cy="216" rx="16" ry="10" fill="#F08A7A" opacity=".6" filter="url(#flou2)"/></g>']
    s += [t(tete, 'none', 2.6), l('M104 212 q8 2 14 0 M112 226 q8 1 13 -2 M268 212 q-8 2 -14 0 M260 226 q-8 1 -13 -2', '#C89A74', 1.8, .8), l('M118 176 l-6 5 M254 176 l6 5', '#B85A24', 2, .7)]
    s.append('</g>')
    # yeux rieurs, lunettes, museau : nets, sans filtre
    s += [l('M138 188 Q152 171 166 188', TRAIT, 4), l('M206 188 Q220 171 234 188', TRAIT, 4), l('M139 186 l-6 -3 M143 180 l-5 -4.6 M233 186 l6 -3 M229 180 l5 -4.6', TRAIT, 2.2)]
    s += [l('M142 158 Q152 152 162 157 M210 157 Q220 152 230 158', '#8A3E18', 3.4, .8)]
    for x in (152, 220):
        s.append(f'<circle cx="{x}" cy="184" r="24" fill="#FFF8E0" opacity=".14"/><circle cx="{x}" cy="184" r="24" fill="none" stroke="{TRAIT}" stroke-width="5"/><circle cx="{x}" cy="184" r="24" fill="none" stroke="#C8923E" stroke-width="2.8"/>' + l(f'M{x - 17} 173 Q{x - 12} 165 {x - 4} 163', '#FFF6D0', 2, .8))
    s += [l('M176 182 Q186 174 196 182', TRAIT, 5), l('M176 182 Q186 174 196 182', '#C8923E', 2.8), l('M128 181 L113 176 M244 181 L259 176', TRAIT, 4), l('M128 181 L113 176 M244 181 L259 176', '#C8923E', 2.2)]
    s += [t('M176 209 Q186 203 196 209 Q198 216 186 222 Q174 216 176 209Z', '#33202A', 1.6), '<ellipse cx="183" cy="210" rx="4" ry="1.8" fill="#fff" opacity=".6"/>', l('M186 222 V228 Q178 238 168 231 M186 228 Q194 238 204 231', TRAIT, 2.8)]
    # chapeau : la calotte, les oreilles devant, puis le bord
    s.append('<g filter="url(#feutre)">')
    cal = 'M116 126 C122 86 136 54 158 32 C144 30 130 36 121 50 C113 56 106 46 113 36 C128 12 164 -2 190 10 C220 26 246 74 260 118 C214 104 160 106 116 122Z'
    s += [t(cal, 'url(#c-chapeau)', 2.4), ombre(cal, 'M200 10 C216 40 226 80 222 124 H270 V10Z M158 32 C172 30 186 36 194 48 C180 40 166 40 152 44Z', '#12161E', .5), l('M150 62 Q168 54 188 62 M140 84 Q156 76 172 80', '#5A6674', 2.2, .7)]
    s += [t('M121 106 C164 90 214 90 254 103 L261 119 C214 104 160 106 115 123Z', '#7A4A2E', 2), l('M124 108 C166 94 214 94 252 106', '#B07A50', 1.4, .8), '</g><g filter="url(#doux)">']
    oreille = t('M126 140 C104 114 96 80 104 50 C132 62 160 92 170 126Z', ROUX, 2.4) + t('M130 134 C114 112 108 90 112 70 C132 82 148 102 156 122Z', '#F6DCC4', 1.4) + t('M102 66 C102 60 103 55 104 50 C113 54 121 59 129 66 C121 74 109 76 102 66Z', BRUNP, 1.4) + l('M126 124 L120 96 M134 124 L128 100 M142 122 L137 106', '#C89078', 1.6, .8)
    s += [oreille, mir(oreille), '</g><g filter="url(#feutre)">']
    bord = 'M34 178 C36 160 104 118 196 112 C268 108 344 110 354 126 C352 138 322 139 292 136 C258 131 224 131 188 135 C140 141 96 156 66 178 C50 189 34 190 34 178Z'
    s += [t(bord, 'url(#c-chapeau)', 2.6), ombre(bord, 'M30 190 C70 150 140 128 200 126 C270 122 330 130 358 130 V150 H200 L60 196Z', '#12161E', .45), l('M48 170 C84 142 140 124 198 120 C256 116 306 116 338 124', '#6E7A88', 2.4, .75), '</g>']
    s += [etoile(200, 106, 17, .12), etoile(110, 58, 10, -.2), '<circle cx="196" cy="100" r="2.4" fill="#fff" opacity=".7"/></g></g>']
    return ''.join(s)


# ------------------------------------------------------------------ le comptoir
LK, HK = 756, 700


def comptoir():
    r = random.Random(12)
    q = lambda x0, x1, y0, y1: (lambda s_, t: (x0 + (x1 - x0) * s_, y0 + (y1 - y0) * t))
    v = lambda x0, x1, y0, y1: (lambda s_, t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * s_))
    s = [f'<rect width="{LK}" height="{HK}" fill="#3A2014"/><g filter="url(#planche)">']
    # le plateau : trois longues planches, puis le chant
    for k, (y0, y1) in enumerate(((0, 9), (9, 20), (20, 36))):
        s.append(bois(q(-10, 766, y0, y1), ton('#B87A48', (.94, 1.02, 1.1)[k]), r, 6, k > 0, .5, .8))
    s.append(bois(q(-10, 766, 36, 62), '#96602F' if False else '#965E36', r, 9, True, .3, .9))
    s.append(bois(q(-10, 766, 62, 72), '#6E4226', r, 3, True, 0, .6))
    s.append('<rect x="-10" y="36" width="776" height="3" fill="#E8B880" opacity=".6"/>')
    # traverse haute et montants
    s.append(bois(q(-10, 766, 72, 108), '#85532F', r, 8, True, .4, .8))
    s.append('</g>')
    # les deux niches : fond de lambris, côtés, tablette
    for y0, y1 in ((108, 352), (378, 630)):
        s.append('<g filter="url(#planche)">')
        n = 9
        for k in range(n):
            s.append(bois(v(48 + 660 * k / n, 48 + 660 * (k + 1) / n, y0, y1 - 30), ton('#5C3520', r.uniform(.9, 1.06)), r, 4, True, .15, .6))
        for x0, x1, f in ((26, 48, .74), (730, 708, .74)):
            s.append(poly([(x0, y0), (x1, y0), (x1, y1 - 30), (x0, y1)], ton('#6E4226', f), f'stroke="{TRAIT}" stroke-width="1.6"'))
        s.append(bois(lambda a, t, y=y1: (48 - 22 * t + (660 + 44 * t) * a, y - 30 + 30 * t), '#96603A', r, 7, True, .3, .8))
        s.append('</g>')
        s.append(f'<rect x="26" y="{y0}" width="704" height="64" fill="url(#c-ombre)"/>')
        s.append(f'<ellipse cx="378" cy="{(y0 + y1) / 2 + 20:.0f}" rx="330" ry="{(y1 - y0) * .52:.0f}" fill="url(#g-halo2)" opacity=".3" style="mix-blend-mode:screen"/>')
        s.append('<g filter="url(#planche)">' + bois(q(18, 738, y1, y1 + 26), '#A46C40', r, 8, True, .4, .8) + f'<rect x="18" y="{y1 + 1}" width="720" height="2.6" fill="#F0C48A" opacity=".55"/></g>')
    s.append('<g filter="url(#planche)">')
    for x0, x1 in ((-4, 26), (730, 760)):
        s.append(bois(v(x0, x1, 72, 700), '#8E5932', r, 7, True, .3, .8))
    s.append(bois(q(-10, 766, 656, 676), '#7A4A2A', r, 5, True, .3, .8) + bois(q(-10, 766, 676, 704), '#5E3620', r, 6, True, 0, .7) + '</g>')
    s.append(f'<rect width="{LK}" height="{HK}" fill="url(#c-coin)" style="mix-blend-mode:multiply"/>')
    return ''.join(s)


# ------------------------------------------------------------------ textes gravés
_pol = {}


def contours(texte, fichier='cinzel-latin-700-normal.woff2', espace=.04):
    """Les lettres en contours : (chemin SVG en unités de cadratin, y vers le haut ; largeur)."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if fichier not in _pol:
        _pol[fichier] = TTFont(Path(__file__).resolve().parent / 'polices' / fichier)
    f = _pol[fichier]
    gs, cm, u = f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm
    x, d = 0, []
    for ch in texte:
        g = gs[cm[ord(ch)]]
        p = SVGPathPen(gs)
        g.draw(TransformPen(p, (1000 / u, 0, 0, -1000 / u, x, 0)))
        d.append(p.getCommands())
        x += g.width * 1000 / u + espace * 1000
    return ''.join(d), x - espace * 1000


def texte(t, cx, y, corps, fill, maxi=None, fichier='cinzel-latin-700-normal.woff2', ombre='#1A0E08', ecart=1.2, espace=.04, serre=1):
    """Écrit t centré en cx, ligne de base y ; maxi = largeur à ne pas dépasser."""
    d, w = contours(t, fichier, espace)
    k = corps / 1000
    kx = k * serre
    if maxi and w * kx > maxi:
        kx = maxi / w
        k = min(k, kx / max(.8, serre * .86))
    tr = lambda dx, dy: f'transform="translate({cx - w * kx / 2 + dx:.2f} {y + dy:.2f}) scale({kx:.5f} {k:.5f})"'
    return (f'<path d="{d}" {tr(0, ecart)} fill="{ombre}" opacity=".75"/>' if ombre else '') + f'<path d="{d}" {tr(0, 0)} fill="{fill}"/>'


def enseigne():
    """Le panneau de bois pendu à ses chaînes. 560 x 170."""
    r = random.Random(8)
    forme = 'M34 46 H526 Q532 58 546 60 V86 Q538 93 546 100 V126 Q532 128 526 142 H34 Q28 128 14 126 V100 Q22 93 14 86 V60 Q28 58 34 46Z'
    s = []
    for x in (86, 474):
        s.append(''.join(f'<ellipse cx="{x}" cy="{y}" rx="{2.6 if k % 2 else 4.6}" ry="6.6" fill="none" stroke="#1C1416" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="{2.6 if k % 2 else 4.6}" ry="6.6" fill="none" stroke="#7A6A66" stroke-width="1.6"/>' for k, y in enumerate(range(-2, 48, 10))))
    s.append(f'<path d="{forme}" transform="translate(0 6)" fill="#120A08" opacity=".5" filter="url(#flou4)"/>')
    s.append(f'<clipPath id="c-ens"><path d="{forme}"/></clipPath><g filter="url(#planche)"><g clip-path="url(#c-ens)">')
    for y0, y1, c in ((44, 78, '#96603A'), (78, 111, '#8C5834'), (111, 144, '#845230')):
        s.append(bois(lambda a, t: (10 + 540 * a, y0 + (y1 - y0) * t), c, r, 9, True, .6, .9))
    s.append(f'</g><path d="{forme}" fill="none" stroke="{TRAIT}" stroke-width="3.4" stroke-linejoin="round"/></g><path d="M40 50.5 H520" fill="none" stroke="#E8B47C" stroke-width="1.8" opacity=".6"/>')
    s.append(texte('LA BOUTIQUE DE CÉLESTINE', 280, 98, 37, '#FFE8B8', 470, ecart=2.2))
    s.append(texte('les livres changent à minuit', 280, 127, 21, '#FFEBC4', 330, 'nunito-latin-700-normal.woff2', espace=.01, ecart=1.4))
    for x, y, q in ((62, 120, 1.5), (90, 124, .8), (498, 120, 1.5), (470, 124, .8)):
        s.append(f'<path transform="translate({x} {y}) scale({q})" d="M0 -7 L1.8 -1.8 L7 0 L1.8 1.8 L0 7 L-1.8 1.8 L-7 0 L-1.8 -1.8Z" fill="#FFE6A8"/>')
    for x in (86, 474):
        s.append(f'<circle cx="{x}" cy="54" r="5" fill="#3A2A28" stroke="{TRAIT}" stroke-width="1.6"/>')
    return ''.join(s)


def plaque():
    """« Livres du jour », en laiton et bois clair. 330 x 56."""
    r = random.Random(3)
    f = 'M22 8 H308 Q310 18 322 20 V36 Q310 38 308 48 H22 Q20 38 8 36 V20 Q20 18 22 8Z'
    s = f'<path d="{f}" transform="translate(0 3)" fill="#120A08" opacity=".5" filter="url(#flou2)"/><clipPath id="c-pl"><path d="{f}"/></clipPath><g filter="url(#planche)"><g clip-path="url(#c-pl)">' + bois(lambda a, t: (4 + 322 * a, 6 + 44 * t), '#CE9458', r, 10, False, .3, .7)
    s += f'</g><path d="{f}" fill="none" stroke="{TRAIT}" stroke-width="2.8" stroke-linejoin="round"/></g><path d="M28 13 H302 Q305 22 316 24 V32 Q305 34 302 43 H28 Q25 34 14 32 V24 Q25 22 28 13Z" fill="none" stroke="#7A4A22" stroke-width="1.3"/>'
    s += ''.join(f'<circle cx="{x}" cy="28" r="3.6" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width="1"/>' for x in (26, 304))
    return s + texte('LIVRES DU JOUR', 165, 37, 25, '#4A2412', 236, ombre='#FFE2B0', ecart=1.1)


# ------------------------------------------------------------------ les livres du jour
OR, OR2 = '#F0CC78', '#C8943E'


def livre(nom, c, dessin, lignes, ty):
    """Un gros livre ancien debout (170 x 200) : dos à nerfs, plat orné, tranche, coins dorés."""
    f = ton(c, .55)
    s = [f'<ellipse cx="86" cy="191" rx="78" ry="6" fill="#0A0406" opacity=".6" filter="url(#flou2)"/><g filter="url(#cuir)">']
    s.append(f'<path d="M30 12 H158 Q165 12 165 19 V183 Q165 190 158 190 H30Z" fill="{f}" stroke="{TRAIT}" stroke-width="2.4"/>')
    s.append(f'<path d="M34 15 H160 V186 H34Z" fill="#F6E6C4" stroke="{TRAIT}" stroke-width="1.4"/>' + ''.join(f'<path d="M{x} 16 V185" stroke="{"#C8AC7C" if k % 2 else "#E0CCA0"}" stroke-width="1"/>' for k, x in enumerate((151, 153, 155, 157, 158.6))))
    i = uid('l')
    s.append(f'<linearGradient id="{i}" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="{ton(c, 1.22)}"/><stop offset=".5" stop-color="{c}"/><stop offset="1" stop-color="{ton(c, .74)}"/></linearGradient>')
    s.append(f'<path d="M22 9 H143 Q150 9 150 16 V185 Q150 192 143 192 H22Z" fill="url(#{i})" stroke="{TRAIT}" stroke-width="2.6"/>')
    j = uid('l')
    s.append(f'<linearGradient id="{j}" x1="0" x2="1"><stop offset="0" stop-color="{ton(c, .5)}"/><stop offset=".4" stop-color="{ton(c, 1.12)}"/><stop offset="1" stop-color="{ton(c, .56)}"/></linearGradient>')
    s.append(f'<path d="M11 9 Q5 9 5 17 V184 Q5 192 11 192 H27 V9Z" fill="url(#{j})" stroke="{TRAIT}" stroke-width="2.6"/>')
    for y in (28, 68, 128, 166):
        s.append(f'<path d="M5 {y} H27 V{y + 7} H5Z" fill="{OR2}" stroke="{TRAIT}" stroke-width="1"/><path d="M6 {y + 2} H26" stroke="#FFE9A8" stroke-width="1.4" opacity=".8"/>')
    s.append(f'<path d="M32 10 V191" stroke="{ton(c, .45)}" stroke-width="2.4"/><path d="M34.4 11 V190" stroke="{ton(c, 1.5)}" stroke-width="1" opacity=".6"/></g>')
    s.append(f'<path d="M16 88 q-5 9 0 20 q5 -11 0 -20Z M16 84 v28" fill="{OR}" stroke="{OR}" stroke-width="1"/>')
    # filets
    s.append(f'<rect x="40" y="17" width="103" height="167" rx="4" fill="none" stroke="{OR}" stroke-width="1.8"/><rect x="44" y="21" width="95" height="159" rx="2.5" fill="none" stroke="{OR2}" stroke-width=".9"/>')
    s.append(dessin())
    for k, l in enumerate(lignes):
        s.append(texte(l, 91.5, ty + k * 17, 17.5, '#FFF0C8', 90, ecart=1.3, espace=.015))
    # coins de laiton
    for x, y, a, b in ((150, 9, -1, 1), (150, 192, -1, -1)):
        s.append(f'<path d="M{x} {y} H{x + 25 * a} Q{x + 11 * a} {y + 11 * b} {x} {y + 25 * b}Z" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width="1.6" stroke-linejoin="round"/><circle cx="{x + 7 * a}" cy="{y + 7 * b}" r="1.8" fill="#FFF0B8" stroke="#7A541C" stroke-width=".6"/>')
    s.append('<path d="M46 14 Q80 11 118 13" stroke="#fff" stroke-width="2" opacity=".28" fill="none" stroke-linecap="round"/>')
    return ''.join(s)


ec = lambda x, y, q=1, c=OR: f'<path transform="translate({x} {y}) scale({q})" d="M0 -6 L1.5 -1.5 L6 0 L1.5 1.5 L0 6 L-1.5 1.5 L-6 0 L-1.5 -1.5Z" fill="{c}"/>'
TL = f'stroke="{TRAIT}" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round"'


def feuillage(x, y, sg, n=4, c='#8FBE84', pas=9):
    s = f'<path d="M{x} {y} q{sg * 9} {-n * pas * .5} {sg * 3} {-n * pas}" stroke="{c}" stroke-width="1.4" fill="none"/>'
    for k in range(n):
        yy = y - 4 - k * pas
        xx = x + sg * (2 + 3.4 * math.sin((k + .6) / n * 3.14))
        s += f'<path d="M{xx:.1f} {yy:.1f} q{sg * 9} -1 {sg * 10} -9 q{-sg * 9} 0 {-sg * 10} 9Z" fill="{c}"/><path d="M{xx:.1f} {yy:.1f} q{-sg * 7} -1 {-sg * 7.4} -8 q{sg * 7} 1 {sg * 7.4} 8Z" fill="{ton(c, .8)}"/>'
    return s


def d_constellation():
    def fig(l, liens):
        return ''.join(f'<path d="M{l[a][0]} {l[a][1]} L{l[b][0]} {l[b][1]}" stroke="#F6E2A8" stroke-width="1.1" opacity=".85"/>' for a, b in liens) + ''.join(ec(x, y, q, '#FFF0B8') for x, y, q in l)
    s = fig([(54, 48, 1), (70, 36, .8), (88, 46, 1.2), (106, 34, .8), (127, 44, 1)], [(0, 1), (1, 2), (2, 3), (3, 4)])
    s += fig([(56, 150, 1), (72, 122, 1.4), (92, 134, .8), (108, 108, 1.3), (128, 118, .9), (116, 148, 1.1), (96, 164, .9)], [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (6, 2)])
    r = random.Random(1)
    return s + ''.join(f'<circle cx="{r.uniform(50, 134):.1f}" cy="{y:.1f}" r="{r.choice((.8, 1, 1.4))}" fill="#FFF6D8"/>' for y in [r.choice((r.uniform(26, 60), r.uniform(100, 174))) for _ in range(24)])


def champi(x, y, k, c='#D8453E'):
    return g_(x, y, k, f'<path d="M-7 -20 Q-5 -8 -10 0 Q0 4 10 0 Q5 -8 7 -20Z" fill="#FFF0D4" {TL}/><path d="M-9 -20 Q0 -15 9 -20 L7 -16 Q0 -12 -7 -16Z" fill="#D8BC94"/><path d="M-22 -20 Q-20 -44 0 -45 Q20 -44 22 -20 Q0 -14 -22 -20Z" fill="{c}" {TL}/><path d="M-15 -30 Q-10 -40 -2 -41" stroke="#FFB0A0" stroke-width="2" fill="none" opacity=".7" stroke-linecap="round"/>'
              + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{q}" ry="{q * .8}" fill="#FFF4E0"/>' for a, b, q in ((-11, -26, 3.4), (1, -33, 4), (12, -26, 3.2), (3, -22, 2.4), (-5, -40, 2.2))))


def d_champignons():
    return (champi(91, 62, .72) + champi(65, 62, .44) + champi(117, 62, .44) + feuillage(58, 168, -1, 5, '#A8C88A') + feuillage(125, 168, 1, 5, '#A8C88A')
            + champi(72, 168, .72) + champi(112, 168, .66) + champi(92, 170, 1.22) + ec(54, 112, .7) + ec(129, 112, .7))


def d_fee():
    fen = lambda x, y, k: g_(x, y, k, f'<path d="M-9 0 V-16 Q-9 -27 0 -29 Q9 -27 9 -16 V0Z" fill="#FFD884" {TL}/><path d="M0 -29 V0 M-9 -12 H9" stroke="{TRAIT}" stroke-width="1.4"/><path d="M-11 0 H11" stroke="{OR}" stroke-width="3" stroke-linecap="round"/>')
    porte = (f'<path d="M-19 0 V-34 Q-18 -55 0 -58 Q18 -55 19 -34 V0Z" fill="#C8A878" {TL}/><path d="M-13.5 0 V-33 Q-13 -48 0 -51 Q13 -48 13.5 -33 V0Z" fill="#8A5630" {TL}/><path d="M-6.5 0 V-47 M0 0 V-51 M6.5 0 V-47" stroke="#4A2A16" stroke-width="1.2"/>'
             f'<path d="M-13 -12 H-2 M-13 -34 H-2" stroke="{OR}" stroke-width="2.4" stroke-linecap="round"/><circle cx="8.6" cy="-22" r="2" fill="#FFE9A8"/><path d="M-24 0 H24" stroke="{OR}" stroke-width="3" stroke-linecap="round"/>')
    s = fen(91, 60, .92) + g_(91, 172, 1.05, porte) + fen(57, 150, .8) + fen(126, 150, .8)
    s += feuillage(60, 176, -1, 2, '#A6D494', 8) + feuillage(123, 176, 1, 2, '#A6D494', 8) + feuillage(76, 58, -1, 3, '#A6D494', 8) + feuillage(106, 58, 1, 3, '#A6D494', 8)
    return s + ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#F6B8C8"/><circle cx="{x}" cy="{y}" r=".9" fill="#FFF0A8"/>' for x, y in ((66, 40), (117, 40), (52, 170), (131, 170))) + ec(56, 112, .6) + ec(127, 112, .6)


def d_sorciere():
    s = f'<path d="M96 26 A17 17 0 1 0 96 58 A14 14 0 1 1 96 26Z" fill="{OR}" {TL}/>' + ec(112, 34, 1) + ec(122, 48, .7) + ec(62, 36, .8)
    s += '<ellipse cx="91" cy="130" rx="34" ry="24" fill="url(#g-halo)" opacity=".8"/>'
    s += f'<path d="M80 118 q-8 -10 2 -16 q8 -5 4 -13 M98 118 q9 -8 1 -15 q-6 -6 0 -11" fill="none" stroke="#C8F0A0" stroke-width="3" stroke-linecap="round" opacity=".85"/>'
    s += f'<path d="M66 172 l-4 6 M116 172 l4 6" stroke="{TRAIT}" stroke-width="5" stroke-linecap="round"/><path d="M60 128 Q50 162 70 172 Q91 180 112 172 Q132 162 122 128Z" fill="#3A3446" {TL}/><path d="M64 138 Q60 156 72 165" stroke="#8A80A0" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>'
    s += f'<ellipse cx="91" cy="127" rx="35" ry="7.5" fill="#4A4258" {TL}/><ellipse cx="91" cy="126" rx="28" ry="4.6" fill="#8ED86A"/><circle cx="82" cy="125" r="3" fill="#D8FFB0"/><circle cx="96" cy="126.5" r="2.2" fill="#D8FFB0"/><circle cx="103" cy="124.6" r="1.7" fill="#D8FFB0"/>'
    return s + f'<path d="M57 136 q-7 5 -1 12 M125 136 q7 5 1 12" fill="none" stroke="{OR}" stroke-width="2.4"/>' + ec(58, 108, .8) + ec(126, 106, .9) + ec(54, 164, .6) + ec(129, 166, .6)


def d_cottage():
    s = f'<path d="M50 172 Q91 160 133 172 V176 H50Z" fill="#7EA85E"/><path d="M62 130 H121 V172 H62Z" fill="#F6E4C0" {TL}/><path d="M52 132 Q66 112 76 98 H107 Q117 112 131 132 Q91 124 52 132Z" fill="#B87A3E" {TL}/>'
    s += ''.join(f'<path d="M{60 + k * 9} 128 L{74 + k * 5} 101" stroke="#7A4A22" stroke-width="1" opacity=".8"/>' for k in range(8))
    s += f'<path d="M108 106 V88 H117 V118" fill="#C06A4A" {TL}/><path d="M112 84 q-5 -6 1 -11 q5 -5 0 -10" fill="none" stroke="#FFF0D8" stroke-width="2.4" opacity=".7" stroke-linecap="round"/>'
    s += f'<path d="M84 172 V152 Q84 144 91.5 143 Q99 144 99 152 V172Z" fill="#4E8A6A" {TL}/><circle cx="96" cy="160" r="1.4" fill="{OR}"/>'
    for x in (66, 104):
        s += f'<rect x="{x}" y="142" width="13" height="14" fill="#FFD884" {TL}/><path d="M{x + 6.5} 142 v14 M{x} 149 h13" stroke="{TRAIT}" stroke-width="1"/>'
    r = random.Random(6)
    for _ in range(30):
        x = r.choice((r.uniform(52, 82), r.uniform(101, 132))); y = r.uniform(160, 174)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(1.8, 3):.1f}" fill="{r.choice(("#E87A8A", "#F6B8C0", "#6A9A52", "#558A48", "#FFF0E0"))}"/>'
    return s + ec(56, 100, .7) + ec(128, 100, .7)


def d_oriental():
    s = f'<path d="M54 176 V128 Q54 108 72 100 Q86 94 91.5 82 Q97 94 111 100 Q129 108 129 128 V176Z" fill="#0E3A40" stroke="{OR}" stroke-width="2"/>'
    s += f'<path d="M91.5 90 V108" stroke="{OR}" stroke-width="1.4"/><ellipse cx="91.5" cy="138" rx="30" ry="34" fill="url(#g-halo)"/>'
    s += f'<path d="M84 114 Q91.5 100 99 114Z" fill="{OR2}" {TL}/><path d="M80 114 H103 L108 134 L99 154 H84 L75 134Z" fill="#FFD070" {TL}/><path d="M80 114 L84 154 M103 114 L99 154 M75 134 H108 M91.5 114 V154" stroke="#9A5A22" stroke-width="1.5"/><path d="M82 154 H101 L97 161 H86Z" fill="{OR2}" {TL}/><path d="M91.5 161 V170" stroke="{OR}" stroke-width="1.6"/><circle cx="91.5" cy="171" r="2.4" fill="{OR}"/>'
    s += ''.join(f'<path d="M{x} 170 q-6 -8 0 -16 q6 8 0 16Z" fill="{OR2}"/>' for x in (64, 119))
    return s + ec(62, 86, .8) + ec(121, 86, .8) + ec(66, 126, .6) + ec(117, 126, .6)


LIVRES = {'constellation': ('#25407E', d_constellation, ('CONSTELLATION',), 88),
          'champignons': ('#A02A3A', d_champignons, ('CHAMPIGNONS',), 92),
          'chambre-de-fee': ('#2E7A4E', d_fee, ('CHAMBRE', 'DE FÉE'), 80),
          'sorciere': ('#5E3C8A', d_sorciere, ('SORCIÈRE',), 82),
          'cottage-anglais': ('#B4642C', d_cottage, ('COTTAGE', 'ANGLAIS'), 42),
          'conte-oriental': ('#1C6A74', d_oriental, ('CONTE', 'ORIENTAL'), 44)}


def livre_couche(c, c2, w=128, e=26):
    """Un livre couché, vu de trois quarts : le plat, le dos et la tranche."""
    return (f'<path d="M10 {e + 14} L30 6 H{w} L{w - 14} {e + 14}Z" fill="{c}" {TL}/><path d="M22 {e + 9} L36 11 H{w - 8} L{w - 20} {e + 9}Z" fill="none" stroke="{OR}" stroke-width="1.6"/>'
            f'<path d="M{w - 14} {e + 14} L{w} 6 V24 L{w - 14} {e + 34}Z" fill="#F0DDB4" {TL}/><path d="M{w - 13} {e + 20} L{w} 12 M{w - 13} {e + 26} L{w} 18" stroke="#B89A6A" stroke-width="1"/>'
            f'<path d="M10 {e + 14} H{w - 14} V{e + 19} H16 V{e + 30} H{w - 14} V{e + 35} H10 Q5 {e + 24} 10 {e + 14}Z" fill="{c2}" {TL}/><path d="M17 {e + 19} H{w - 14} V{e + 30} H17Z" fill="#F6E6C4" {TL}/><path d="M18 {e + 22.6} H{w - 15} M18 {e + 26.4} H{w - 15}" stroke="#C8AC7C" stroke-width="1"/>'
            + ec((w + 10) / 2, 24, 1.3))


def pile_comptoir():
    """Trois gros livres empilés, à droite du comptoir. 170 x 120."""
    s = '<ellipse cx="86" cy="112" rx="76" ry="7" fill="#0A0406" opacity=".5" filter="url(#flou2)"/><g filter="url(#cuir)">'
    for x, y, w, c in ((6, 78, 150, '#8E3440'), (16, 48, 138, '#2F6470'), (24, 18, 128, '#A8683A')):
        s += (f'<path d="M{x} {y} L{x + 14} {y - 12} H{x + w} L{x + w - 10} {y}Z" fill="{ton(c, 1.2)}" {TL}/>'
              f'<path d="M{x + 18} {y + 4} H{x + w - 8} V{y + 26} H{x + 18}Z" fill="#F6E6C4" {TL}/><path d="M{x + 26} {y + 10} H{x + w - 9} M{x + 26} {y + 15} H{x + w - 9} M{x + 26} {y + 20} H{x + w - 9}" stroke="#C8AC7C" stroke-width="1"/>'
              f'<path d="M{x} {y} H{x + w - 6} V{y + 5.4} H{x + 24} Q{x + 18} {y + 15} {x + 24} {y + 24.6} H{x + w - 6} V{y + 30} H{x} Q{x - 6} {y + 15} {x} {y}Z" fill="{c}" {TL}/>'
              + ''.join(f'<path d="M{x + q} {y + 1} q-4 14 0 28" stroke="{OR}" stroke-width="2.4" fill="none"/>' for q in (5, 14)) + f'<path d="M{x + 3} {y + 2} H{x + w - 8}" stroke="{ton(c, 1.6)}" stroke-width="1.2" opacity=".7"/>')
    return s + '</g>'


# ------------------------------------------------------------------ sorties
def defs_():
    lin = lambda n, st, x2=0, y2=1: f'<linearGradient id="{n}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in st) + '</linearGradient>'
    d = R.defs()[:-len('</defs>')]
    return (d + M.relief('planche', 235, .8, .8, .1, '.05 .22', 1.9, .6, graine=4) + M.relief('cuir', 235, .4, .8, .12, '.5', 1.5, .55, graine=12)
            + M.relief('doux', 235, .5, 1.6, .05, '.09', 2.4, .5, graine=7, el=56) + M.relief('feutre', 235, .5, 1.5, .16, '.35', 2.4, .6, graine=8, el=54)
            + lin('c-queue', ((0, '#F6A050'), (.55, '#E8823A'), (1, '#B8501F')), .6, 1) + lin('c-robe', ((0, '#3E8A5A'), (.5, '#2F7148'), (1, '#215636')), .7, 1)
            + lin('c-manche', ((0, '#48966A'), (1, '#27623E')), .5, 1) + lin('c-chapeau', ((0, '#4E5A6A'), (.6, '#36404E'), (1, '#262E3A')), .7, 1)
            + '<radialGradient id="c-tete" cx=".42" cy=".4" r=".7"><stop offset="0" stop-color="#F6A254"/><stop offset=".6" stop-color="#E9853C"/><stop offset="1" stop-color="#C8602A"/></radialGradient>'
            + lin('g-etoile', ((0, '#FFF6C0'), (.5, '#FFD766'), (1, '#E8A030')))
            + '<linearGradient id="c-ombre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E0604" stop-opacity=".75"/><stop offset="1" stop-color="#0E0604" stop-opacity="0"/></linearGradient>'
            + M.rad('c-nuit', 378, 420, 620, [(0, '#FFF6E6', 1), (.45, '#F0D8C0', 1), (.8, '#B08E88', 1), (1, '#7A5C66', 1)])
            + M.rad('c-coin', 378, 330, 560, [(0, '#FFFFFF', 1), (.6, '#FFF4E4', 1), (1, '#B89A8C', 1)]) + '</defs>')


def morceaux():
    m = {'salle': (LS, HS, salle()), 'renarde': (LC, HC, celestine()), 'comptoir': (LK, HK, comptoir()), 'enseigne': (560, 170, enseigne()), 'plaque': (330, 56, plaque()),
         'pile': (176, 122, f'<g transform="translate(6 0)">{pile_comptoir()}</g>'), 'livre-pose': (136, 68, '<ellipse cx="66" cy="60" rx="58" ry="5" fill="#0A0406" opacity=".5" filter="url(#flou2)"/><g filter="url(#cuir)">' + livre_couche('#6A4A9A', '#46306E') + '</g>')}
    for n, (c, d, l, ty) in LIVRES.items():
        m['livre-' + n] = (170, 200, livre(n, c, d, l, ty))
    return m


ECHELLES = {'salle': 1.5, 'comptoir': 1.5, 'renarde': 1.7, 'enseigne': 1.6, 'plaque': 1.8, 'pile': 1.6, 'livre-pose': 1.6}


def ecrire():
    d = defs_()
    for n, (w, h, corps) in morceaux().items():
        (ICI / 'svg' / f'cel-{n}-source.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{d}{corps}</svg>\n', encoding='utf-8')
        print(n, ECHELLES.get(n, 2))


if __name__ == '__main__':
    ecrire()
