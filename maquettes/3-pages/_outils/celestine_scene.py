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


def porte_placard(m, a0, a1, h0, h1, d, c, bouton, r):
    """Une jolie porte de placard fermée : cadre mouluré, panneau à fronton cintré, petite étoile sculptée, bouton de laiton."""
    w, k = a1 - a0, m.k((a0 + a1) / 2, d)
    s = boite(m, a0, a1, h0, h1, d - 4, d, ton(c, 1.06), 1.1)
    b = min(11, w * .17)
    def cintre(e, dd):
        x0, x1, y0, y1 = a0 + b + e, a1 - b - e, h0 + b + e, h1 - b - e - 9
        cr = [((x0 + x1) / 2 - (x1 - x0) / 2 * math.cos(math.pi * q / 14), y1 + 9 * math.sin(math.pi * q / 14)) for q in range(15)]
        return [m(x0, y0, dd)] + [m(x, y, dd) for x, y in cr] + [m(x1, y0, dd)]
    s += poly(cintre(0, d), ton(c, .66), f'stroke="{ton(c, .36)}" stroke-width="1.5" stroke-linejoin="round"')
    s += poly(cintre(b * .38, d + .4), ton(c, 1.12), f'stroke="{ton(c, .5)}" stroke-width="1" stroke-linejoin="round"')
    q = cintre(b * .38, d + .5)
    s += f'<path d="M' + ' L'.join(f'{x:.1f} {y + .9:.1f}' for x, y in q[1:-1]) + f'" fill="none" stroke="{ton(c, 1.6)}" stroke-width="1" opacity=".7"/>'
    s += face(m, (a0 + a1) / 2, (h0 + h1) / 2 + 2, d + .8, f'<path d="M0 -13 L2.6 -2.6 L13 0 L2.6 2.6 L0 13 L-2.6 2.6 L-13 0 L-2.6 -2.6Z" fill="{ton(c, 1.45)}" stroke="{ton(c, .5)}" stroke-width="1.4"/>', min(1, w / 62))
    x, y = m(a1 - b * .5 if bouton > 0 else a0 + b * .5, (h0 + h1) / 2 + 4, d + 3)
    s += f'<circle cx="{x:.1f}" cy="{y + 1:.1f}" r="{3.9 * k:.1f}" fill="#1A0C06" opacity=".5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{3.3 * k:.1f}" fill="url(#g-laiton)" stroke="{TRAIT}" stroke-width=".8"/><circle cx="{x - k:.1f}" cy="{y - k:.1f}" r="{k:.1f}" fill="#FFF2C0"/>'
    return s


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
    # le bas : des placards fermés, au même nu que les étagères
    s.append(boite(C, x0, x1, 0, 142, 48, 50, ton(BRUN, .84)) + boite(C, x0, x1, 0, 13, 48, 54, ton(BRUN, .6)))
    for k in range(6):
        t = k // 2
        a0 = x0 + w * t + 9 + (k % 2) * (w - 18) / 2
        s.append(porte_placard(C, a0 + 1.5, a0 + (w - 18) / 2 - 1.5, 17, 138, 54, ton(BRUN, .98), 1 if k % 2 == 0 else -1, r))
    for k in range(4):
        a = x0 + w * k
        s.append(boite(C, a - 8, a + 8, 0, 144, 50, 56, ton(BRUN, .95)))
    s.append(boite(C, x0 - 2, x1 + 2, 140, 150, 50, 57, ton(BRUN, 1.08)) + '</g>')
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
    # le bas : des placards fermés, au même nu que les étagères
    s.append(boite(m, A0, A1, 0, 142, 48, 50, ton(BRUN, .8)) + boite(m, A0, A1, 0, 13, 48, 54, ton(BRUN, .58)))
    for q0, q1 in ((1204, 1322), (1020, 1188), (836, 1004), (ZN, 820)):
        a0, a1 = z(q0 + 2, q1 - 2)
        c = ton(BRUN, .98 * (f_z(q0) + .08))
        for u in ((1, 0) if g else (0, 1)):
            b0, b1 = a0 + (a1 - a0) * u / 2, a0 + (a1 - a0) * (u + 1) / 2
            s.append(porte_placard(m, b0 + 1.5, b1 - 1.5, 17, 138, 54, c, 1 if u == 0 else -1, r))
        s.append(boite(m, *z(q1, q1 + 16), 0, 144, 50, 56, ton(BRUN, .94 * f_z(q0))) if q1 < 1322 else '')
    s.append(boite(m, A0, A1, 140, 150, 50, 57, ton(BRUN, 1.0)) + '</g>')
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
    s += [biblio_cote(G, r), biblio_cote(D, r), echelle(-1, r), echelle(1, r)]
    s += [arc(830, 288, 490, 282, 38, 50, r), corbeaux(r), lumiere_salle(), guirlandes(r), lanternes()]
    return ''.join(s)


# ------------------------------------------------------------------ Célestine
LC, HC = 420, 458
ECH = 'translate(-4.8 -257) scale(.4)'       # le dessin est tracé en grand, puis réduit
BORD_C = 1688                                # le bord du comptoir : la robe et la queue s'arrêtent là, les pattes sont posées dessus
ENCRE_C = '#3B1F16'


def etoile_facettes(cx, cy, ra, inc):
    """La broche du chapeau : une étoile taillée à facettes."""
    p = [(cx + (ra if k % 2 == 0 else ra * .47) * math.cos(-math.pi / 2 + inc + k * math.pi / 5), cy + (ra if k % 2 == 0 else ra * .47) * math.sin(-math.pi / 2 + inc + k * math.pi / 5)) for k in range(10)]
    s = f'<polygon points="{pts(p)}" fill="#E0B048" stroke="{ENCRE_C}" stroke-width="9" stroke-linejoin="round"/>'
    for k in range(10):
        s += poly([(cx, cy), p[k], p[(k + 1) % 10]], ('#F8DC82', '#D8A23C')[k % 2] if k < 6 else ('#E8BE58', '#FBE79A')[k % 2])
    return s + f'<polygon points="{pts(p)}" fill="none" stroke="#FFF0B0" stroke-width="2" stroke-linejoin="round" opacity=".6"/>'


def celestine():
    """La renarde libraire, de trois quarts : grand chapeau prune, lunettes rondes, robe verte à étoiles, les pattes sur le comptoir."""
    ROUX, CREME, PATTE, OR_ = '#D87A36', '#F6E0BC', '#5E3524', '#D9B25C'
    t = lambda d, f, w=6.5, x='': f'<path d="{d}" fill="{f}" stroke="{ENCRE_C}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
    l = lambda d, c, w, o=1: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
    n = [0]

    def dans(forme, *taches):
        """Des ombres et des lumières, découpées dans une forme."""
        n[0] += 1
        return (f'<clipPath id="ce{n[0]}"><path d="{forme}"/></clipPath><g clip-path="url(#ce{n[0]})">'
                + ''.join(f'<path d="{d}" fill="{c}" opacity="{o}"{" filter=" + chr(34) + "url(#c-fondu)" + chr(34) if fl else ""}/>' for d, c, o, fl in taches) + '</g>')
    galon = lambda d, w=15: l(d, ENCRE_C, w + 10) + l(d, OR_, w) + l(d, '#F6DE98', w * .3, .8)
    br = lambda x, y, q=1: f'<path transform="translate({x} {y}) scale({q})" d="M0 -16 Q1.6 -1.6 14 0 Q1.6 1.6 0 16 Q-1.6 1.6 -14 0 Q-1.6 -1.6 0 -16Z" fill="#EED489"/>'
    pt = lambda x, y, q=3: f'<circle cx="{x}" cy="{y}" r="{q}" fill="#EED489" opacity=".85"/>'
    couche = lambda f, x: f'<g filter="url(#{f})"><g transform="{ECH}">{x}</g></g>'
    coupe = f'<clipPath id="ce-bord"><rect x="-50" y="600" width="1200" height="{BORD_C - 600}"/></clipPath>'

    # ---- la queue
    q = ('M88 1700 C60 1664 42 1636 46 1610 C52 1624 60 1634 70 1642 C50 1600 44 1560 52 1520 C58 1490 68 1462 72 1436 C74 1424 73 1412 68 1400 C76 1406 82 1414 84 1426 '
         'C86 1390 66 1356 18 1341 C48 1320 82 1312 118 1322 C110 1317 102 1314 92 1312 C132 1310 168 1326 202 1354 C198 1342 194 1334 188 1326 C242 1352 274 1412 285 1480 C290 1530 288 1570 282 1610 L300 1700Z')
    pointe = ('M0 1290 H310 V1462 C278 1456 256 1444 240 1428 C246 1450 246 1468 238 1486 C220 1472 206 1454 199 1434 C198 1466 190 1494 177 1516 C158 1496 147 1476 142 1454 '
              'C138 1486 126 1512 109 1532 C101 1516 95 1502 92 1486 C88 1510 80 1528 68 1544 L20 1530Z')
    queue = t(q, 'url(#c-queue)') + dans(q, ('M20 1500 C90 1560 90 1640 130 1710 H20Z', '#8E3C1A', .45, 1), ('M90 1640 C150 1690 220 1690 300 1660 V1720 H80Z', '#8E3C1A', .4, 1), ('M150 1520 C190 1560 200 1600 196 1650 C226 1620 236 1560 226 1500Z', '#FFB868', .5, 1),
                                          (pointe, CREME, 1, 0), ('M18 1341 C74 1352 108 1404 104 1462 C100 1500 86 1530 68 1544 L10 1530 V1330Z', '#A88474', .55, 1), ('M150 1330 C220 1360 250 1410 258 1470 L300 1480 V1320Z', '#FFF6DE', .6, 1))
    queue += l('M142 1454 C138 1486 126 1512 109 1532 C101 1516 95 1502 92 1486 M199 1434 C198 1466 190 1494 177 1516 C158 1496 147 1476 142 1454 M240 1428 C246 1450 246 1468 238 1486 C220 1472 206 1454 199 1434', '#B86A3A', 3, .5)
    queue += l('M96 1356 C116 1376 126 1396 130 1420 M150 1342 C176 1362 192 1388 200 1412 M118 1570 C122 1604 134 1640 156 1668 M212 1540 C216 1574 210 1610 198 1640', '#8A5A40', 3, .4) + t(q, 'none')

    # ---- la patte droite, posée au loin
    md2 = 'M748 1534 L812 1506 C836 1554 868 1588 906 1608 C922 1616 932 1626 936 1641 C902 1640 874 1660 861 1700 L776 1704 C768 1662 742 1650 720 1620Z'
    pd = ('M876 1688 C880 1664 896 1650 922 1648 C952 1644 980 1652 1002 1668 C1026 1686 1040 1702 1036 1714 C1034 1723 1026 1723 1020 1717 C1021 1731 1010 1736 996 1732 C980 1728 968 1718 957 1706 '
          'C960 1720 957 1734 944 1735 C924 1735 902 1716 890 1704 C881 1697 875 1694 876 1688Z')
    bras_d = t(md2, 'url(#c-manche)') + dans(md2, ('M720 1560 C770 1580 800 1640 800 1710 H700Z', '#17402E', .5, 1), ('M812 1506 C836 1554 868 1588 930 1622 L900 1640 C850 1620 810 1580 790 1530Z', '#6AA878', .4, 1))
    bras_d += l('M768 1580 C790 1572 806 1566 822 1566 M772 1604 C790 1600 804 1596 818 1596', '#1E4E38', 5, .8) + l('M822 1690 C832 1652 862 1624 908 1613', OR_, 10) + br(806, 1626, .95) + pt(846, 1616) + pt(776, 1642) + pt(840, 1660, 2.4)
    patte_d = f'<ellipse cx="960" cy="1728" rx="86" ry="13" fill="#1A0A06" opacity=".4" filter="url(#c-fondu)"/>' + t('M850 1698 C858 1664 884 1644 920 1641 L934 1654 L888 1702Z', '#E89A62', 5)
    patte_d += t(pd, 'url(#c-patte)') + l('M954 1706 C946 1693 937 1685 926 1681 M1020 1717 C1013 1700 1001 1686 986 1677 M994 1730 C990 1714 981 1702 968 1693', ENCRE_C, 5) + l('M900 1664 C922 1656 948 1656 970 1663', '#A8705A', 5, .55)

    # ---- le corps
    robe = 'M480 1306 C446 1326 418 1338 394 1350 L436 1480 L446 1610 L432 1704 H786 C772 1664 744 1642 722 1614 C750 1560 762 1500 750 1420 L734 1338 C716 1326 700 1320 684 1316Z'
    corps = t(robe, 'url(#c-robe)') + dans(robe, ('M440 1530 C530 1590 680 1584 764 1510 L740 1624 H430Z', '#143A2A', .5, 1), ('M430 1640 H790 V1710 H430Z', '#143A2A', .4, 1), ('M396 1350 C450 1400 466 1500 452 1620 H420 L380 1360Z', '#143A2A', .45, 1), ('M500 1430 C560 1420 700 1440 730 1500 C680 1540 560 1540 500 1500Z', '#5E9E72', .4, 1))
    corps += l('M560 1666 V1690 M640 1668 L646 1690 M712 1650 L724 1690', '#143A2A', 5, .7)
    corps += ''.join(br(*b) for b in ((561, 1473, 1.15), (520, 1514, .9), (694, 1454, 1.1), (570, 1546, .6), (604, 1688, .6))) + ''.join(pt(*b) for b in ((500, 1451, 4), (486, 1413, 4), (476, 1386, 3), (590, 1458, 3), (604, 1516, 4), (676, 1510, 4), (707, 1528, 4), (536, 1601, 3), (604, 1598, 3), (694, 1590, 3), (664, 1588, 4), (548, 1580, 2.6)))
    corps += l('M606 1488 L668 1540 M666 1476 L618 1542 M643 1546 V1614 M626 1558 L643 1580 L662 1556', '#2A1810', 9, .35) + l('M606 1486 L668 1538 M666 1474 L618 1540 M643 1544 V1612 M626 1556 L643 1578 L662 1554', OR_, 6)
    ceint = 'M430 1586 C520 1646 640 1642 724 1604 L727 1634 C640 1668 510 1670 430 1616Z'
    corps += t(ceint, '#8A5A3A') + l('M438 1602 C520 1654 640 1652 720 1616', '#C08A5E', 4, .7)
    col = 'M484 1280 C490 1318 502 1356 520 1404 C562 1406 610 1416 634 1456 C646 1424 664 1406 688 1402 C688 1372 678 1346 662 1326 C650 1312 642 1298 640 1276Z'
    corps += t(col, CREME, 5) + dans(col, ('M470 1270 H660 V1318 C620 1352 540 1350 490 1310Z', '#A8705A', .5, 1), ('M480 1270 C486 1310 480 1330 470 1336 L508 1366 C524 1340 522 1300 520 1270Z', ROUX, .95, 0), ('M640 1360 C660 1370 670 1390 660 1420 L700 1420 V1340Z', '#D8AE88', .5, 1))
    corps += l('M628 1386 l-8 -14 M634 1398 l12 -20 M622 1396 l-6 20', '#C89A74', 3, .7)
    corps += galon('M477 1312 C494 1344 507 1374 516 1411 C562 1412 610 1420 635 1467 C646 1434 667 1413 695 1407 C695 1376 687 1344 671 1318', 17)

    # ---- la manche courte de droite
    cd = 'M700 1322 C742 1336 762 1366 785 1420 C801 1456 820 1484 840 1505 C828 1513 814 1511 806 1516 C796 1532 776 1543 752 1548 C757 1500 755 1450 743 1410 C735 1380 720 1350 700 1322Z'
    corps_d = t(cd, 'url(#c-manche)') + dans(cd, ('M700 1330 C750 1380 780 1470 762 1560 H740 V1330Z', '#143A2A', .45, 1), ('M740 1340 C780 1390 800 1450 836 1500 L810 1500 C786 1460 764 1400 730 1350Z', '#78B486', .5, 1))
    corps_d += galon('M834 1504 C820 1506 808 1508 801 1516 C790 1529 774 1537 756 1541', 11) + br(787, 1462, .95) + br(769, 1494, .7) + pt(745, 1404) + pt(790, 1432, 2.6)

    # ---- le bras gauche, appuyé sur le comptoir
    mg = 'M296 1516 C268 1566 250 1620 256 1664 C264 1712 330 1750 396 1768 C430 1766 462 1752 488 1734 L450 1716 C470 1682 492 1664 526 1657 C500 1632 472 1610 446 1596 L450 1530Z'
    bras_g = f'<ellipse cx="400" cy="1760" rx="140" ry="16" fill="#1A0A06" opacity=".45" filter="url(#c-fondu)"/>' + t(mg, 'url(#c-manche)')
    bras_g += dans(mg, ('M240 1560 C290 1640 290 1700 400 1780 H240Z', '#143A2A', .5, 1), ('M290 1540 C340 1560 420 1560 460 1590 L440 1540 L300 1500Z', '#143A2A', .6, 1), ('M340 1640 C380 1620 440 1620 480 1650 C440 1680 410 1720 390 1750 C350 1720 330 1680 340 1640Z', '#62A074', .45, 1), ('M420 1768 C450 1740 470 1720 488 1734 V1780Z', '#102E22', .6, 1))
    bras_g += l('M442 1600 C404 1600 366 1606 334 1622 M430 1614 C404 1620 388 1630 374 1642', '#1E4E38', 6, .8) + l('M392 1758 C410 1718 440 1662 510 1648', OR_, 11) + br(404, 1668, 1.15) + pt(316, 1652, 4) + pt(360, 1636, 3) + pt(368, 1724, 4.4) + pt(312, 1608, 3) + pt(330, 1702, 3)
    pg = ('M492 1716 C493 1690 510 1673 536 1672 C566 1667 602 1668 628 1681 C650 1696 663 1717 661 1733 C659 1743 651 1743 645 1738 C648 1752 637 1759 624 1755 C621 1764 608 1766 596 1759 '
          'C580 1750 560 1745 540 1745 C518 1745 495 1740 492 1716Z')
    patte_g = f'<ellipse cx="584" cy="1756" rx="86" ry="12" fill="#1A0A06" opacity=".45" filter="url(#c-fondu)"/>' + t('M446 1722 C460 1690 488 1665 524 1660 L540 1680 L504 1740Z', '#E89A62', 5)
    patte_g += t(pg, 'url(#c-patte)') + l('M624 1755 C617 1737 604 1724 586 1716 M645 1738 C639 1719 625 1703 608 1696', ENCRE_C, 5) + l('M514 1690 C540 1680 572 1678 600 1686', '#A8705A', 5.5, .55)
    cg = 'M400 1340 C372 1370 340 1420 310 1464 C296 1484 282 1500 266 1516 C286 1536 312 1541 328 1529 C340 1520 347 1508 348 1494 C352 1532 368 1553 396 1559 C420 1563 440 1571 455 1588 C464 1540 470 1480 463 1440 C456 1400 436 1366 400 1340Z'
    manche_g = t(cg, 'url(#c-manche)') + dans(cg, ('M420 1350 C450 1400 460 1500 440 1590 H480 V1340Z', '#143A2A', .4, 1), ('M396 1346 C360 1390 320 1460 280 1510 L310 1510 C350 1450 390 1400 420 1370Z', '#78B486', .5, 1), ('M340 1500 C370 1540 420 1540 460 1570 V1600 H340Z', '#143A2A', .3, 1))
    manche_g += galon('M273 1513 C291 1529 313 1533 327 1521 C340 1511 345 1499 347 1480 C351 1522 367 1545 396 1551 C420 1555 438 1562 451 1576', 12)
    manche_g += l('M348 1482 C350 1462 370 1462 370 1476 C370 1488 354 1488 356 1478 M344 1480 C338 1464 322 1470 326 1482 C330 1490 340 1486 336 1480', OR_, 5) + br(386, 1406, 1) + br(424, 1516, 1.2) + pt(374, 1464, 4) + pt(434, 1433, 3) + pt(312, 1486, 3) + pt(396, 1528, 3) + pt(412, 1370, 3)

    # ---- la tête : dessous du chapeau, oreille du fond, visage
    dessous = 'M170 1150 C176 1184 236 1199 340 1200 L430 1040 L700 940 L930 942 C952 952 956 976 944 1002 C916 1052 858 1082 780 1106 L600 1010Z'
    tete0 = t(dessous, 'url(#c-dessous)')
    od = 'M656 866 C690 836 728 806 756 789 C774 802 787 842 787 900 C789 950 777 1000 750 1046 L680 1000Z'
    odi = 'M706 926 C716 884 736 842 763 814 C776 842 782 880 780 930 C776 980 763 1008 746 1028 L700 980Z'
    tete0 += t(od, 'url(#c-oreille)') + t(odi, '#E8D2BC', 4) + dans(odi, ('M690 900 C720 900 740 960 740 1040 H680Z', '#A88474', .5, 1)) + t('M704 940 L728 896 L727 916 L742 884 L744 908 L752 892 C756 940 750 990 742 1010 L700 990Z', CREME, 3.4)
    tete = ('M372 1050 C373 1090 362 1118 334 1147 L354 1149 C344 1160 328 1171 314 1178 C324 1193 342 1205 372 1212 L348 1222 C384 1257 440 1281 516 1297 C570 1307 620 1305 664 1291 '
            'C730 1271 784 1236 813 1181 L790 1179 C804 1171 816 1161 826 1148 C804 1138 790 1120 778 1098 C774 1040 750 980 690 946 L540 926 L400 1000Z')
    joues = 'M290 1196 C344 1184 388 1159 430 1158 C474 1160 520 1178 560 1160 C580 1151 590 1145 597 1136 C606 1160 621 1174 640 1184 L690 1176 C702 1160 724 1146 752 1140 C782 1136 808 1146 850 1144 V1330 H290Z'
    visage = t(tete, 'url(#c-tete)') + dans(tete, ('M360 1000 C360 1110 330 1160 300 1190 H430 C400 1140 400 1080 440 1020Z', '#A84A1C', .4, 1), (joues, CREME, 1, 0), ('M330 1216 C420 1280 560 1296 700 1262 C760 1246 800 1210 830 1160 V1330 H330Z', '#B88868', .5, 1),
                                               ('M360 1080 C460 1062 560 1010 640 976 C700 954 740 960 790 1010 V900 H360Z', '#8A3412', .5, 1), ('M560 1040 C600 1000 640 1010 660 1050 C640 1090 600 1090 560 1040Z', '#F8B068', .55, 1),
                                               ('M410 1182 a40 20 0 1 0 80 0 a40 20 0 1 0 -80 0Z', '#EE8A74', .5, 1), ('M742 1172 a32 18 0 1 0 64 0 a32 18 0 1 0 -64 0Z', '#EE8A74', .5, 1))
    visage += t(tete, 'none') + l('M340 1206 C356 1212 372 1212 384 1206 M360 1150 C352 1160 342 1168 332 1174', ENCRE_C, 4, .6)
    visage += l('M632 982 C634 996 640 1006 646 1014 M646 976 C648 990 650 1002 654 1010 M660 980 C660 990 660 998 662 1006', '#8A3E18', 4, .7) + l('M598 1268 C616 1277 638 1274 652 1263', '#A87A5C', 5, .8)

    # ---- le chapeau
    cal = ('M244 796 C280 799 306 780 326 752 C350 716 384 676 412 664 C430 657 452 666 476 682 C540 716 590 762 632 818 C656 850 678 884 698 914 L480 954 L450 902 C430 882 402 868 386 862 '
           'C390 840 392 820 390 800 C360 804 334 818 308 823 C282 827 254 818 244 796Z')
    calotte = t(cal, 'url(#c-chapeau)') + dans(cal, ('M386 790 C410 760 420 760 426 750 C412 800 430 860 470 910 L380 880Z', '#2A2032', .6, 1), ('M250 800 C300 812 340 790 372 750 L396 800 C350 804 320 826 280 830Z', '#2A2032', .5, 1), ('M470 690 C540 730 600 800 660 880 L620 860 C570 790 520 740 450 700Z', '#A892AC', .5, 1))
    calotte += l('M392 798 C382 780 378 762 382 744 M402 792 C408 776 416 766 426 754 M396 740 C392 726 394 716 398 708', '#2E2236', 5, .85) + br(546, 776, .9).replace('#EED489', '#C89A5E') + pt(570, 790, 3) + pt(528, 762, 2.4)
    og = 'M334 1034 C308 980 298 900 311 836 C326 820 346 826 362 838 C410 862 450 880 472 908 C488 930 498 948 502 962 L440 1014Z'
    ogi = 'M378 1016 C342 982 320 912 326 858 C336 848 354 864 374 881 C406 908 426 946 435 982 L402 1014Z'
    oreille = t(og, 'url(#c-oreille)') + dans(og, ('M306 960 C320 1000 330 1030 350 1040 L300 1050Z', '#8A3412', .5, 1)) + t(ogi, '#E4CDBA', 4) + dans(ogi, ('M330 850 C390 880 430 940 440 1000 L410 1000 C400 940 370 900 326 880Z', '#9A7668', .5, 1))
    oreille += t('M392 1020 L352 994 L374 992 L344 968 L370 966 L356 928 C388 934 420 952 438 980 L420 1016Z', '#FFF2D8', 3.6)
    bande_ = 'M450 902 C500 870 560 850 610 847 C634 848 652 856 664 868 L696 912 C620 912 540 930 482 956 C474 932 464 914 450 902Z'
    ruban = t(bande_, '#A56C3E') + dans(bande_, ('M450 940 C540 890 620 890 700 900 V960 H450Z', '#5A3018', .45, 1)) + l('M470 902 C520 878 570 864 612 861 M486 930 C530 912 570 902 600 898', '#D8A068', 3.4, .6)
    bord = ('M169 1150 C184 1120 250 1076 330 1030 C420 968 520 926 640 911 C760 902 884 911 938 944 C952 953 956 966 950 977 C936 957 900 943 850 941 C760 934 680 954 600 983 '
            'C520 1014 440 1044 370 1066 C300 1088 218 1112 169 1150Z')
    aile = t(bord, 'url(#c-chapeau)') + dans(bord, ('M169 1150 C280 1090 420 1070 560 1010 C660 960 780 930 950 970 V1000 H160Z', '#A08CA6', .3, 1), ('M160 1160 C200 1110 280 1060 380 1010 L330 1010 L150 1130Z', '#2A2032', .4, 1), ('M440 950 C540 914 640 906 760 910 L700 930 C620 934 540 950 470 980Z', '#2A2032', .35, 1))
    aile += l('M200 1122 C280 1082 440 1032 560 984 C660 948 760 926 850 929 C890 932 916 940 934 950', '#C0AEC6', 4, .5)

    s = [coupe, couche('doux', f'<g clip-path="url(#ce-bord)">{queue}{bras_d}{corps}{corps_d}</g>'), couche('doux', patte_d + bras_g + patte_g + manche_g),
         couche('doux', tete0 + visage), couche('feutre', calotte), couche('doux', oreille + ruban), couche('feutre', aile), f'<g transform="{ECH}">{etoile_facettes(578, 884, 62, -.12)}{regard(l, t)}</g>']
    return ''.join(s)


def regard(l, t):
    """Les yeux, les lunettes, la truffe et le sourire : nets, sans texture."""
    s = ''
    yeux = (('M474 1122 C480 1096 500 1086 526 1089 C550 1092 562 1116 567 1149 C542 1160 504 1156 486 1138Z', 521, 1122, 27, 36, 'M466 1108 C482 1086 508 1078 532 1084 C550 1090 562 1110 567 1140', 'M480 1096 L460 1086 M474 1106 L454 1102 M490 1088 L476 1074'),
            ('M664 1130 C663 1098 680 1081 702 1079 C724 1080 734 1096 730 1118 C727 1137 706 1147 690 1145 C676 1145 666 1141 664 1130Z', 689, 1113, 23, 33, 'M660 1120 C663 1092 684 1076 705 1076 C720 1077 730 1086 735 1097', 'M728 1088 L745 1077 M733 1097 L750 1090 M718 1080 L730 1066'))
    for k, (blanc, x, y, a, b, paup, cils) in enumerate(yeux):
        s += (f'<clipPath id="ce-o{k}"><path d="{blanc}"/></clipPath><path d="{blanc}" fill="#FFFBF0"/><g clip-path="url(#ce-o{k})"><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#3E1E12"/><ellipse cx="{x}" cy="{y + b * .5:.0f}" rx="{a * .7:.0f}" ry="{b * .4:.0f}" fill="#7A3E20"/>'
              f'<ellipse cx="{x}" cy="{y - 2}" rx="{a * .66:.0f}" ry="{b * .68:.0f}" fill="#1E0E0A"/><path d="{paup}" fill="none" stroke="#8A6A60" stroke-width="20" opacity=".28"/></g>'
              f'<circle cx="{x + 6}" cy="{y - 12}" r="{8.5 - k}" fill="#fff"/><circle cx="{x - 9}" cy="{y + 14}" r="4" fill="#fff" opacity=".75"/>' + l(paup, ENCRE_C, 9.5) + l(cils, ENCRE_C, 5.5))
    s += l('M489 1041 C508 1025 536 1024 553 1035', '#6A2E14', 9) + l('M671 1032 C686 1017 706 1017 720 1029', '#6A2E14', 9)
    for x, y, a, b in ((519, 1124, 71, 72), (713, 1111, 63, 67)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#FFF6DC" opacity=".05"/><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="none" stroke="{ENCRE_C}" stroke-width="10.5"/><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="none" stroke="#A86E34" stroke-width="4.4"/>'
        s += l(f'M{x - a + 14} {y - 26} C{x - a + 20} {y - 46} {x - 34} {y - b + 16} {x - 18} {y - b + 12}', '#FFF6DC', 5, .75)
    for d in ('M589 1126 C604 1110 633 1107 651 1119', 'M449 1116 C428 1113 408 1110 388 1105'):
        s += l(d, ENCRE_C, 9.5) + l(d, '#A86E34', 3.8)
    s += t('M621 1185 C625 1172 644 1172 660 1174 C673 1171 681 1178 679 1190 C675 1203 664 1209 652 1209 C638 1207 624 1199 621 1185Z', '#3A1E18', 4) + '<ellipse cx="646" cy="1182" rx="13" ry="4.4" fill="#fff" opacity=".6"/>'
    return s + l('M652 1209 L648 1227 M567 1215 C584 1241 620 1249 648 1227 C660 1236 676 1236 685 1228 C697 1216 695 1196 680 1181', ENCRE_C, 7) + l('M562 1217 C565 1213 569 1211 573 1212', ENCRE_C, 6)


def paupieres():
    """Les paupières fermées, posées un instant par-dessus les yeux : Célestine cligne des yeux."""
    l = lambda d, c, w: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<g transform="{ECH}"><ellipse cx="515" cy="1116" rx="65" ry="55" fill="#E48E48"/><ellipse cx="710" cy="1106" rx="55" ry="54" fill="#E48E48"/><path d="M468 1140 C500 1164 548 1162 572 1142 C566 1164 540 1168 519 1167 C496 1167 474 1156 468 1140Z" fill="#F9E4BF"/>'
            + l('M470 1122 C488 1146 540 1148 564 1128 M480 1134 L464 1144 M496 1142 L486 1156', ENCRE_C, 8.5) + l('M662 1118 C676 1138 714 1138 732 1116 M722 1128 L736 1138 M708 1134 L716 1148', ENCRE_C, 8.5) + '</g>')


# ------------------------------------------------------------------ le comptoir
LK, HK = 756, 700


def comptoir():
    r = random.Random(12)
    q = lambda x0, x1, y0, y1: (lambda s_, t: (x0 + (x1 - x0) * s_, y0 + (y1 - y0) * t))
    v = lambda x0, x1, y0, y1: (lambda s_, t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * s_))
    s = [f'<rect width="{LK}" height="{HK}" fill="#3A2014"/><g filter="url(#planche)">']
    # le plateau : trois longues planches, puis le chant
    for k, (y0, y1) in enumerate(((0, 13), (13, 32), (32, 58))):
        s.append(bois(q(-10, 766, y0, y1), ton('#B87A48', (.94, 1.02, 1.1)[k]), r, 6, k > 0, .5, .8))
    s.append(bois(q(-10, 766, 58, 80), '#965E36', r, 8, True, .3, .9))
    s.append(bois(q(-10, 766, 80, 88), '#6E4226', r, 3, True, 0, .6))
    s.append('<rect x="-10" y="58" width="776" height="3" fill="#E8B880" opacity=".6"/>')
    # traverse haute et montants
    s.append(bois(q(-10, 766, 88, 122), '#85532F', r, 8, True, .4, .8))
    s.append('</g>')
    # les deux niches : fond de lambris, côtés, tablette
    for y0, y1 in ((122, 356), (380, 632)):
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
        s.append(bois(v(x0, x1, 88, 700), '#8E5932', r, 7, True, .3, .8))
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


def pile_comptoir():
    """Quatre beaux livres anciens empilés un peu de travers, le dos vers nous. 230 x 200."""
    PI = math.radians(23)
    si, co = math.sin(PI), math.cos(PI)
    X0, Y0 = 114, 160

    def livre_(l, p, e, h, ang, c, titre, embleme, dx=0):
        """l = longueur du dos, p = profondeur, e = épaisseur, h = hauteur où il est posé, ang = de combien il est tourné."""
        an = math.radians(ang)
        def Q(x, y, z_):
            xx, yy = x * math.cos(an) - y * math.sin(an) + dx, x * math.sin(an) + y * math.cos(an)
            return X0 + xx, Y0 + yy * si - (h + z_) * co
        a, b, t = l / 2, p / 2, 3.2
        k = f'stroke="{TRAIT}" stroke-width="2" stroke-linejoin="round"'
        s = poly([Q(-a - 3, -b, 0), Q(a + 5, -b, 0), Q(a + 7, b + 6, 0), Q(-a - 5, b + 6, 0)], '#0A0406', 'opacity=".5" filter="url(#flou2)"')
        sg = -1 if ang > 0 else 1                     # le petit côté que l'on voit
        X = sg * a
        # plat du dessous, tranche des pages, plat du dessus
        s += poly([Q(-a, -b, t), Q(a, -b, t), Q(a, b, t), Q(-a, b, t)], ton(c, .7), k)
        s += poly([Q(X, -b, 0), Q(X, b, 0), Q(X, b, t), Q(X, -b, t)], ton(c, .6), k)
        Xi = sg * (a - 4)
        s += poly([Q(Xi, -b + 4, t), Q(Xi, b - 3, t), Q(Xi, b - 3, e - t), Q(Xi, -b + 4, e - t)], '#F4E2BC', k)
        for q in range(1, 6):
            z_ = t + (e - 2 * t) * q / 6
            (x0, y0), (x1, y1) = Q(Xi, -b + 5, z_), Q(Xi, b - 4, z_)
            s += f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{("#C4A472", "#DCC494")[q % 2]}" stroke-width="1"/>'
        s += poly([Q(Xi, -b + 4, e - t), Q(Xi, b - 3, e - t), Q(Xi, b - 3, e - t - 4), Q(Xi, -b + 4, e - t - 4)], '#6A4422', 'opacity=".35"')
        s += poly([Q(X, -b, e - t), Q(X, b, e - t), Q(X, b, e), Q(X, -b, e)], ton(c, .78), k)
        i = uid('p')
        s += f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ton(c, 1.4)}"/><stop offset="1" stop-color="{ton(c, 1.02)}"/></linearGradient>'
        s += poly([Q(-a, -b, e), Q(a, -b, e), Q(a, b, e), Q(-a, b, e)], f'url(#{i})', k)
        # filets et emblème sur le plat
        for m_, w, cc in ((8, 1.8, OR), (12, .9, OR2)):
            s += poly([Q(-a + m_, -b + m_, e), Q(a - m_, -b + m_, e), Q(a - m_, b - m_, e), Q(-a + m_, b - m_, e)], 'none', f'stroke="{cc}" stroke-width="{w}" stroke-linejoin="round"')
        (ox, oy), (ux, uy), (vx, vy) = Q(0, 0, e), Q(1, 0, e), Q(0, 1, e)
        if embleme:
            s += f'<g transform="matrix({ux - ox:.3f} {uy - oy:.3f} {vx - ox:.3f} {vy - oy:.3f} {ox:.1f} {oy:.1f})">{embleme}</g>'
        for sx in (-1, 1):                              # coins de laiton
            s += poly([Q(sx * a, -b, e), Q(sx * (a - 13), -b, e), Q(sx * a, -b + 13, e)], 'url(#g-laiton)', f'stroke="{TRAIT}" stroke-width="1.2" stroke-linejoin="round"')
        # le dos arrondi, ses nerfs dorés, la pièce de titre
        j = uid('p')
        s += f'<linearGradient id="{j}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ton(c, .92)}"/><stop offset=".35" stop-color="{ton(c, 1.34)}"/><stop offset="1" stop-color="{ton(c, .46)}"/></linearGradient>'
        n = 8
        arr = lambda x, q: Q(x, b + 6 * math.sin(math.pi * q / n), e * (1 - q / n))
        s += poly([arr(-a, q) for q in range(n + 1)] + [arr(a, q) for q in range(n, -1, -1)], f'url(#{j})', k)
        for x in (-a + 7, -a + l * .24, a - l * .24, a - 7):
            pp = [arr(x, q) for q in range(n + 1)]
            d = 'M' + ' L'.join(f'{u:.1f} {v:.1f}' for u, v in pp)
            s += f'<path d="{d}" fill="none" stroke="{TRAIT}" stroke-width="6.4"/><path d="{d}" fill="none" stroke="{OR2}" stroke-width="4.2"/><path d="{d}" fill="none" stroke="#FFEFB4" stroke-width="1.2" opacity=".8" transform="translate(-.9 0)"/>'
        l0 = l * .2
        s += poly([arr(-l0, 1.4), arr(l0, 1.4), arr(l0, 6.6), arr(-l0, 6.6)], ton(c, .42), f'stroke="{OR}" stroke-width="1.3" stroke-linejoin="round"')
        (ox, oy), (ux, uy) = arr(0, 4), arr(1, 4)
        s += f'<g transform="matrix({ux - ox:.4f} {uy - oy:.4f} 0 1 {ox:.1f} {oy:.1f})">{texte(titre, 0, e * .15, e * .42, "#FFE9A8", l0 * 1.74, ombre=None, espace=.03)}</g>'
        for x in (-l * .335, l * .335):
            x_, y_ = arr(x, 4)
            s += ec(x_, y_, e / 30)
        return s, Q
    et = f'<path d="M0 -22 L5 -6 L22 0 L5 6 L0 22 L-5 6 L-22 0 L-5 -6Z" fill="{OR}" stroke="#7A541C" stroke-width="1"/><circle r="29" fill="none" stroke="{OR}" stroke-width="1.6"/>' + ''.join(ec(37 * sx, 18 * sy, .9) for sx in (-1, 1) for sy in (-1, 1))
    s = '<ellipse cx="116" cy="178" rx="104" ry="12" fill="#0A0406" opacity=".55" filter="url(#flou4)"/><g filter="url(#cuir)">'
    h = 0
    for l, p, e, ang, c, titre, emb, dx in ((184, 112, 36, 5, '#93313F', 'CONTES', '', 0), (166, 104, 31, -9, '#2C6A72', 'ASTRES', '', 5), (150, 98, 28, 8, '#B87A34', 'HERBIER', '', -4), (128, 88, 25, -13, '#5E4290', 'RÊVES', et, 3)):
        d, Q = livre_(l, p, e, h, ang, c, titre, emb, dx)
        s += d
        if titre == 'HERBIER':                           # un ruban marque-page
            x, y = Q(-l / 2 + 4, 14, e * .45)
            s += f'<path d="M{x:.1f} {y:.1f} q-9 6 -8 20 q1 12 -4 23 l7 -4 l5 6 q5 -14 3 -26 q-1 -12 5 -17Z" fill="#C8394A" stroke="{TRAIT}" stroke-width="1.6" stroke-linejoin="round"/><path d="M{x - 5:.1f} {y + 9:.1f} q-2 10 0 18" stroke="#F08A90" stroke-width="1.5" fill="none" opacity=".8"/>'
        h += e
    return s + '</g>'


# ------------------------------------------------------------------ sorties
def defs_():
    lin = lambda n, st, x2=0, y2=1: f'<linearGradient id="{n}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in st) + '</linearGradient>'
    d = R.defs()[:-len('</defs>')]
    return (d + M.relief('planche', 235, .8, .8, .1, '.05 .22', 1.9, .6, graine=4) + M.relief('cuir', 235, .4, .8, .12, '.5', 1.5, .55, graine=12)
            + M.relief('doux', 235, .5, 1.6, .05, '.09', 2.4, .5, graine=7, el=56) + M.relief('feutre', 235, .5, 1.5, .16, '.35', 2.4, .6, graine=8, el=54)
            + lin('c-queue', ((0, '#E8924A'), (.55, '#D87832'), (1, '#AA4E1F')), .4, 1) + lin('c-robe', ((0, '#467E5C'), (.5, '#326A4C'), (1, '#224E38')), .4, 1)
            + lin('c-manche', ((0, '#4A8462'), (1, '#285C42')), .4, 1) + lin('c-chapeau', ((0, '#77627A'), (.55, '#5A4A60'), (1, '#41344A')), .6, 1) + lin('c-dessous', ((0, '#2E2438'), (1, '#41344C')), 1, 0)
            + lin('c-patte', ((0, '#7A4A34'), (1, '#4A281C')), .3, 1) + lin('c-oreille', ((0, '#4A2A1C'), (.3, '#6A3A20'), (.52, '#D8773A'), (1, '#C8622A')), .15, 1)
            + '<radialGradient id="c-tete" cx=".55" cy=".45" r=".7"><stop offset="0" stop-color="#EA954E"/><stop offset=".6" stop-color="#DA7C36"/><stop offset="1" stop-color="#C05E26"/></radialGradient>'
            + '<filter id="c-fondu" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>'
            + lin('g-etoile', ((0, '#FFF6C0'), (.5, '#FFD766'), (1, '#E8A030')))
            + '<linearGradient id="c-ombre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E0604" stop-opacity=".75"/><stop offset="1" stop-color="#0E0604" stop-opacity="0"/></linearGradient>'
            + M.rad('c-nuit', 378, 420, 620, [(0, '#FFF6E6', 1), (.45, '#F0D8C0', 1), (.8, '#B08E88', 1), (1, '#7A5C66', 1)])
            + M.rad('c-coin', 378, 330, 560, [(0, '#FFFFFF', 1), (.6, '#FFF4E4', 1), (1, '#B89A8C', 1)]) + '</defs>')


def morceaux():
    m = {'salle': (LS, HS, salle()), 'renarde': (LC, HC, celestine()), 'paupieres': (LC, HC, paupieres()), 'comptoir': (LK, HK, comptoir()), 'enseigne': (560, 170, enseigne()), 'plaque': (330, 56, plaque()),
         'pile': (230, 196, pile_comptoir())}
    for n, (c, d, l, ty) in LIVRES.items():
        m['livre-' + n] = (170, 200, livre(n, c, d, l, ty))
    return m


ECHELLES = {'salle': 1.5, 'comptoir': 1.5, 'renarde': 1.8, 'paupieres': 1.8, 'enseigne': 1.6, 'plaque': 1.8, 'pile': 1.8}


def ecrire():
    d = defs_()
    for n, (w, h, corps) in morceaux().items():
        (ICI / 'svg' / f'cel-{n}-source.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{d}{corps}</svg>\n', encoding='utf-8')
        print(n, ECHELLES.get(n, 2))


if __name__ == '__main__':
    ecrire()
