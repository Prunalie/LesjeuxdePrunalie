"""L'intérieur de la Boutique de motifs : la même pièce que chez Célestine, remplie de tissus pliés, la souris couturière,
et l'étal de rouleaux. Même méthode : des dessins SVG (svg/mot-*-source.svg) transformés en images par rendre-salle.js.
    python3 _outils/motifs_scene.py          (affiche chaque morceau et l'échelle à donner à rendre-salle.js)
"""
import math
import random
from pathlib import Path

import celestine_scene as S
import salle as M
import souris as Souris
from ruelle_scene import T_, boite, face, g_, loin, plan, rect
from salle import TRAIT, bois, lisse, poly, pts, ton, uid

ICI = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------ la pièce : des tissus à la place des livres
FAMILLES = (('#5E7FA6', '#7F9FC0', '#A9C1D6', '#3F5E86'), ('#6E9A7E', '#8FB596', '#B9D0B4', '#4E7A60'), ('#E8DCC4', '#F2EADA', '#D9C6A2', '#CDB48A'),
            ('#8E7AAE', '#AE9CC8', '#CDBFDD', '#6E5A92'), ('#C99A4E', '#DDB872', '#EBD29C', '#A87A36'), ('#4E8A8E', '#7CB0B0', '#A8CDC8', '#386C72'), ('#B87A86', '#D09AA2', '#E4BFC2', '#985E6C'))


def bout_de_rouleau(c, q=1.0):
    return (f'<circle r="{15 * q:.1f}" fill="{c}" {T_}/>' + ''.join(f'<circle r="{15 * q * k:.1f}" fill="none" stroke="{ton(c, .62)}" stroke-width="1"/>' for k in (.8, .6, .42)) + f'<circle r="{4 * q:.1f}" fill="#E8D2A8" {T_}/><circle r="{1.8 * q:.1f}" fill="#5A3A24"/>')


def rangee(m, a0, a1, h, haut, d0, d1, r, wmin, wmax, f=1.0, or_=True):
    """Une tablette de tissus : des piles bien pliées, et de temps en temps une petite pyramide de rouleaux."""
    n = max(1, round((a1 - a0) / 56))
    w = (a1 - a0) / n
    s = []
    for a, k in loin(m, [(a0 + w * k, k) for k in range(n)]):
        fam = r.choice(FAMILLES)
        c0, c1 = a + 3.5, a + w - 3.5
        if r.random() < .2 and w > 40:
            q = min(1, w / 62)
            for x, y in ((-15.4, 15), (15.4, 15), (0, 41.5)):
                s.append(face(m, (c0 + c1) / 2 + x * q, h + y * q, d1, bout_de_rouleau(ton(r.choice(fam), f), q)))
            continue
        y, k_ = h, r.randrange(4)
        cible = h + haut * r.uniform(.66, .92)
        while y < cible:
            e = r.uniform(9, 12.5)
            c = ton(fam[k_ % 4], f * r.uniform(.95, 1.04))
            j = r.uniform(0, 2.4)
            s.append(boite(m, c0 + j, c1 - j, y, y + e, d0, d1 - j, c, .8))
            s.append(rect(m, c0 + j, c1 - j, y + e * .44, y + e * .56, d1 - j + .2, ton(c, .66), 'opacity=".8"') + rect(m, c0 + j, c1 - j, y + e * .74, y + e * .86, d1 - j + .2, ton(c, 1.35), 'opacity=".5"'))
            y += e; k_ += 1
    return ''.join(s)


def coupon(m, a, h, d, c, w=52, ht=70, motif=0):
    """Un coupon de tissu présenté de face, au bord cranté."""
    s = boite(m, a - w / 2, a + w / 2, h, h + ht, d - 5, d, ton('#F2E6D0', .9), 1)
    n = 5
    for k in range(n):
        if motif % 3 == 0:
            s += rect(m, a - w / 2 + w * k / n, a - w / 2 + w * (k + .5) / n, h, h + ht, d + .3, c)
        elif motif % 3 == 1:
            s += rect(m, a - w / 2, a + w / 2, h + ht * k / n, h + ht * (k + .5) / n, d + .3, c)
    if motif % 3 == 2:
        s += face(m, a, h + ht / 2, d + .3, ''.join(f'<circle cx="{x}" cy="{y}" r="4.6" fill="{c}"/>' for x, y in ((-14, -24), (6, -24), (-6, -8), (14, -8), (-14, 8), (6, 8), (-6, 24), (14, 24))), w / 52)
    return s


FANIONS = ('#F2EADA', '#7F9FC0', '#E8A9B2', '#DDB872', '#8FB596', '#F0B27A')


def fanions(r):
    """Une guirlande de petits drapeaux cousus."""
    s, k = '', 0
    for a, b, c in S.GUIRLANDES:
        l = S.chainette(a, b, c * .9, 60)
        long_ = [0]
        for p, q in zip(l, l[1:]):
            long_.append(long_[-1] + math.dist(p, q))
        n = max(2, int(long_[-1] / 36))
        def point(d):
            i = next(i for i in range(len(l) - 1) if long_[i + 1] >= d or i == len(l) - 2)
            t = (d - long_[i]) / (long_[i + 1] - long_[i])
            return l[i][0] + (l[i + 1][0] - l[i][0]) * t, l[i][1] + (l[i + 1][1] - l[i][1]) * t
        for j in range(n):
            (x0, y0), (x1, y1) = point(long_[-1] * (j + .1) / n), point(long_[-1] * (j + .9) / n)
            cx, cy = (x0 + x1) / 2 - (y1 - y0) * .5, (y0 + y1) / 2 + 31
            co = FANIONS[k % 6]; i = uid('fa')
            t = f'M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f} L{cx:.1f} {cy:.1f}Z'
            s += f'<clipPath id="{i}"><path d="{t}"/></clipPath><path d="{t}" fill="{co}"/><g clip-path="url(#{i})">'
            if k % 3 == 0:
                s += ''.join(f'<circle cx="{x0 + 5 + 8 * u + (4 if v % 2 else 0):.1f}" cy="{min(y0, y1) + 5 + v * 7:.1f}" r="1.7" fill="{ton(co, .62)}"/>' for u in range(5) for v in range(4))
            elif k % 3 == 1:
                s += ''.join(f'<path d="M{x0 + 3 + u * 7:.1f} {min(y0, y1) - 4:.1f} v44" stroke="{ton(co, 1.5)}" stroke-width="2.4"/>' for u in range(5))
            s += f'</g><path d="{t}" fill="none" stroke="{TRAIT}" stroke-width="1.6" stroke-linejoin="round"/><path d="M{x0 + (cx - x0) * .16 + 2:.1f} {y0 + 5:.1f} L{cx:.1f} {cy - 7:.1f} L{x1 - (x1 - cx) * .16 - 2:.1f} {y1 + 5:.1f}" fill="none" stroke="#FFF6E6" stroke-width=".9" stroke-dasharray="3 2.4" opacity=".85"/>'
            k += 1
        s += f'<path d="{lisse(l, False)}" fill="none" stroke="#3A2414" stroke-width="3.4"/><path d="{lisse(l, False)}" fill="none" stroke="#EAD2A8" stroke-width="1.8"/>'
    return s


def salle():
    garde = {n: getattr(S, n) for n in ('rangee', 'couverture', 'pile', 'BRUN', 'CLAIR')}
    S.rangee, S.couverture, S.BRUN, S.CLAIR = rangee, coupon, '#9A6440', '#B87E50'
    S.pile = lambda m, a, h, d0, d1, r, n=3, l=54: rangee(m, a - l / 2, a + l / 2, h, 60, d0, d1, r, 20, 30, .8)
    r = random.Random(29)
    try:
        s = [f'<rect width="{S.LS}" height="{S.HS}" fill="#2A1810"/>', S.charpente(r), S.biblio_fond(r), S.arc(S.ZB - 62, 254, S.HT + 4, 168, 24, 0, r, '#7A4C2E'), S.plancher(r), S.biblio_cote(S.G, r), S.biblio_cote(S.D, r),
             S.arc(830, 288, 490, 282, 38, 50, r), S.corbeaux(r), S.lumiere_salle(), fanions(r), S.lanternes()]
    finally:
        for n, v in garde.items():
            setattr(S, n, v)
    return ''.join(s)


# ------------------------------------------------------------------ un rouleau de tissu à moitié déroulé
LR, HR = 172, 136
C0, C1 = (45, 101), (79, 23)             # le bout du rouleau, devant ; le même, au fond
RX, RY = 37, 21.5
S1, S2, TT = 88, 152, 92                 # largeur du tissu sur le rouleau, puis jusqu'au bord du pan déroulé ; longueur
PAN = ((78, 119), (143, 122), (166, 33), (113, 28))


def sur_rouleau(s, t):
    hors = max(0, s - S1) - max(0, -s)          # ce qui passe derrière l'arrondi sort du cadre, au lieu de revenir devant
    u, k = math.pi * min(S1, max(0, s)) / S1, t / TT
    e = 1 - .12 * k
    return (C0[0] + (C1[0] - C0[0]) * k - RX * e * math.cos(u) + hors, C0[1] + (C1[1] - C0[1]) * k - RY * e * math.sin(u) + abs(hors) * .4)


def sur_pan(s, t):
    u, v = (s - S1) / (S2 - S1), t / TT
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = PAN
    x = (ax + (bx - ax) * u) * (1 - v) + (dx + (cx - dx) * u) * v
    y = (ay + (by - ay) * u) * (1 - v) + (dy + (cy - dy) * u) * v
    return x + 1.3 * math.sin(v * 7 + 1) * u, y + 1.5 * math.sin(u * 5.4) * (v if v > .5 else .3) - 2 * math.sin(math.pi * u) * v


def forme(f, l, fill, x=''):
    return f'<path d="M{" L".join("{:.1f} {:.1f}".format(*f(a, b)) for a, b in l)}Z" fill="{fill}" {x}/>'


def bande_(f, s0, s1, t0, t1, fill, x='', n=8):
    l = [(s0 + (s1 - s0) * k / n, t0) for k in range(n + 1)] + [(s1, t0 + (t1 - t0) * k / n) for k in range(n + 1)] + [(s1 - (s1 - s0) * k / n, t1) for k in range(n + 1)] + [(s0, t1 - (t1 - t0) * k / n) for k in range(n + 1)]
    return forme(f, l, fill, x)


def trace(f, l, c, w, o=1):
    return f'<path d="M{" L".join("{:.1f} {:.1f}".format(*f(a, b)) for a, b in l)}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>'


def disque(f, x, y, q, c, qy=None, a=0, n=12):
    qy = qy or q
    ca, sa = math.cos(a), math.sin(a)
    return forme(f, [(x + q * math.cos(k * 6.2832 / n) * ca - qy * math.sin(k * 6.2832 / n) * sa, y + q * math.cos(k * 6.2832 / n) * sa + qy * math.sin(k * 6.2832 / n) * ca) for k in range(n)], c)


def fleur(f, x, y, q, c, coeur='#F6C84E', n=5, a=0):
    return ''.join(disque(f, x + q * .62 * math.cos(a + k * 6.2832 / n), y + q * .62 * math.sin(a + k * 6.2832 / n), q * .5, c, q * .34, a + k * 6.2832 / n, 8) for k in range(n)) + disque(f, x, y, q * .3, coeur, n=8)


def semis(r, ps, pt, jeu=0.0):
    """Des positions en quinconce sur tout le tissu."""
    l, j = [], 0
    t = pt * .4
    while t < TT + pt:
        s = ps * (.5 if j % 2 else 0) + 2
        while s < S2 + ps:
            l.append((s + r.uniform(-jeu, jeu), t + r.uniform(-jeu, jeu))); s += ps
        t += pt; j += 1
    return l


def m_vichy(f, r):
    c = '#D9434C'
    return ''.join(bande_(f, k * 15, k * 15 + 7.5, 0, TT, c, 'opacity=".5"') for k in range(11)) + ''.join(bande_(f, 0, S2, k * 15, k * 15 + 7.5, c, 'opacity=".5"', 24) for k in range(7))


def m_jouy(f, r):
    c, s = '#5479AC', ''
    for i, (x, y) in enumerate(semis(r, 27, 23)):
        if i % 3 == 0:       # un arbre sur son îlot
            s += trace(f, [(x, y - 7), (x + .6, y + 2), (x - .4, y + 8)], c, 1.5) + ''.join(disque(f, x + a, y + b, q, c, n=9) for a, b, q in ((-4.4, 7, 3.6), (4, 8, 4), (0, 12, 4.2))) + ''.join(disque(f, x + a, y + b, 1, '#F4F0E8', n=6) for a, b in ((-4, 8), (3.6, 9.4), (0, 13)))
            s += trace(f, [(x - 9, y - 7), (x - 3, y - 8.6), (x + 4, y - 7.4), (x + 10, y - 8.4)], c, 1.4)
        elif i % 3 == 1:     # un petit mouton
            s += disque(f, x, y, 5, c, 3.4) + disque(f, x, y + .4, 3.6, '#E4EAF2', 2.2) + disque(f, x + 5.4, y + 1.6, 1.9, c) + ''.join(trace(f, [(x + a, y - 3), (x + a, y - 6)], c, 1.1) for a in (-3, -1, 2, 4)) + trace(f, [(x - 8, y - 6.4), (x + 9, y - 6.6)], c, 1)
        else:                # un bouquet
            s += fleur(f, x, y + 3, 4.6, c, '#F4F0E8') + trace(f, [(x, y), (x - 1, y - 6), (x - 4, y - 9)], c, 1.1) + disque(f, x - 3.6, y - 4, 2.6, c, 1.1, .8) + disque(f, x + 2.6, y - 5, 2.6, c, 1.1, -.8)
    return s


def m_velours(f, r):
    return ''.join(trace(f, [(x, 4), (x + r.uniform(-4, 6), 40), (x + r.uniform(-3, 5), 88)], c, w, o) for x, c, w, o in ((20, '#A9C060', 6, .35), (34, '#4E6620', 5, .3), (104, '#A9C060', 7, .4), (116, '#4E6620', 6, .4), (130, '#B6CB70', 5, .35), (144, '#4E6620', 4, .3)))


def m_etoiles(f, r):
    s = ''
    for i, (x, y) in enumerate(semis(r, 17, 13, 1.4)):
        q = (3.9, 2.4, 3.1)[i % 3]; a = r.uniform(-.4, .4)
        s += forme(f, [(x + (q if k % 2 == 0 else q * .45) * math.sin(a + k * .6283), y + (q if k % 2 == 0 else q * .45) * math.cos(a + k * .6283)) for k in range(10)], '#DFAE48')
    return s


def m_ecossais(f, r):
    s = ''
    for c, w, d, o in (('#5A3420', 9, 0, .62), ('#B4482C', 3, 13, .8), ('#F0D08A', 1.6, 18, .9), ('#7E4A24', 4, 21, .5)):
        s += ''.join(bande_(f, k * 26 + d, k * 26 + d + w, 0, TT, c, f'opacity="{o}"') for k in range(6)) + ''.join(bande_(f, 0, S2, k * 26 + d, k * 26 + d + w, c, f'opacity="{o * .8:.2f}"', 24) for k in range(4))
    return s


def m_lin(f, r, c='#8A7050', dens=1.0):
    return ''.join(trace(f, [(x + r.uniform(-.4, .4), 0), (x, TT)], r.choice((c, '#F0E2C6')), .7, r.uniform(.25, .6)) for x in [k * 2.6 / dens for k in range(int(59 * dens))]) + ''.join(trace(f, [(a, y) for a in range(0, 153, 8)], r.choice((c, '#F0E2C6')), .7, r.uniform(.25, .6)) for y in [k * 2.6 / dens for k in range(int(36 * dens))])


def m_pois(f, r):
    return ''.join(disque(f, x, y, 2.5, '#FBF4FF') for x, y in semis(r, 15, 9.4))


def m_oiseaux(f, r):
    s = ''
    for i, (x, y) in enumerate(semis(r, 27, 17)):
        k = 1 if i % 2 else -1
        q = lambda *l: [(x + a * k, y + b) for a, b in l]
        s += forme(f, q((-8, 1), (-4, -1.6), (1, -3), (5, -.6), (8.4, .8), (5.6, 2.4), (3, 3), (0, 3)), '#F9E2A6') + forme(f, q((-1, 1), (-5, 9), (1, 6.4), (4, 2)), '#F9E2A6') + forme(f, q((-7, 1), (-12, 3.4), (-10, -.6), (-12, -3)), '#F9E2A6')
        s += trace(f, q((-2, 2), (-3, 6)), '#C98A34', .8, .8)
    return s


def m_poudrees(f, r):
    s = ''.join(bande_(f, 0, S2, k * 15, k * 15 + 7, '#FCD5DE', 'opacity=".85"', 24) for k in range(7))
    for x, y in semis(r, 30, 23, 2):
        s += ''.join(disque(f, x + a, y + b, 3, '#8FB07E', 1.3, c) for a, b, c in ((-6, -2, .6), (6, 2, .5), (2, -6, 1.5))) + fleur(f, x, y, 5.6, '#E0607E', '#FBE0A0') + fleur(f, x + 7, y - 4, 3.2, '#FFF1EC', '#F0A060')
    return s


def m_rayures(f, r):
    return ''.join(bande_(f, k * 11 + 3, k * 11 + 4.7, 0, TT, '#E2BE72') for k in range(14))


def m_patchwork(f, r):
    c = ('#C9B08A', '#9C6A42', '#E2D3B4', '#B5552E', '#8A7A5C', '#D9A560')
    s = ''
    for i in range(6):
        for j in range(3):
            s += bande_(f, i * 26, i * 26 + 26, j * 31, j * 31 + 31, c[(i * 2 + j * 5) % 6])
    s += m_lin(f, r, '#5A3E26', .8)
    for i in range(1, 6):
        s += ''.join(trace(f, [(i * 26 - 2, t), (i * 26 + 2, t + 1.4)], '#3E2616', 1.1) for t in range(3, 92, 6))
    for j in (31, 62):
        s += ''.join(trace(f, [(x, j - 2), (x + 1.4, j + 2)], '#3E2616', 1.1) for x in range(3, 152, 6))
    return s


def m_champetres(f, r):
    s = ''
    for i, (x, y) in enumerate(semis(r, 23, 17, 2)):
        s += disque(f, x + 7, y + 3, 3.6, '#4E7A4A', 1.4, .7) + disque(f, x - 7, y - 3, 3.6, '#A9C78E', 1.4, .5)
        s += fleur(f, x, y, 6.4 if i % 2 else 5, '#FFF7E4' if i % 3 else '#F8CFA0', '#EDB23E', 6, r.uniform(0, 1)) + disque(f, x + 9, y - 5, 1.2, '#FFF0C8', n=6)
    return s


# (clé, nom, couleur de fond, couleur du bout, dessin)
TISSUS = (('vichy-cerise', '#FFF3EC', '#E07A7C', m_vichy), ('toile-de-jouy', '#F8F2E6', '#7F9CC2', m_jouy), ('velours-mousse', '#76923A', '#5E7A2A', m_velours), ('etoiles-douces', '#FCF3DC', '#D9C49A', m_etoiles),
          ('carreaux-d-antan', '#D28E42', '#8E5426', m_ecossais), ('lin-naturel', '#C9B08C', '#A88E6A', m_lin), ('petits-pois', '#AE8EC6', '#8668A2', m_pois), ('oiseaux-d-or', '#D2882A', '#A8641C', m_oiseaux),
          ('fleurs-poudrees', '#F6AFC2', '#D9809A', m_poudrees), ('rayures-nuit', '#2B3A70', '#1E2A54', m_rayures), ('patchwork-rustique', '#C9B08A', '#8E6A46', m_patchwork), ('fleurs-champetres', '#7FA077', '#567A54', m_champetres))


def rouleau(cle, fond, bout, motif):
    r = random.Random(len(cle) * 7 + 1)
    frange = cle in ('lin-naturel', 'patchwork-rustique')
    cote = [(S2 + (r.uniform(-1.6, 1.8) if frange else 0), t) for t in range(0, 93, 2 if frange else 6)]
    cont_p = [(S1, 0)] + [(S1 + k * 8, 0) for k in range(1, 8)] + cote + [(S2 - k * 8, TT) for k in range(1, 8)] + [(S1, TT)]
    chemin = lambda f, l: 'M' + ' L'.join('{:.1f} {:.1f}'.format(*f(a, b)) for a, b in l) + 'Z'
    p = chemin(sur_pan, cont_p)
    n = 20
    av, ar = [sur_rouleau(S1 * k / n, 0) for k in range(n + 1)], [sur_rouleau(S1 * k / n, TT) for k in range(n + 1)]
    b = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in av + ar[::-1]) + 'Z'
    # la partie basse du bout (sous l'axe) : le corps y touche aussi
    cp, cb = uid('rp'), uid('rb')
    s = f'<path d="M12 112 C40 130 120 132 150 124 L164 40 L60 60Z" fill="#120806" opacity=".45" filter="url(#flou4)"/><g filter="url(#toile)">'
    s += f'<clipPath id="{cp}"><path d="{p}"/></clipPath><path d="{p}" fill="{fond}"/><g clip-path="url(#{cp})">{motif(sur_pan, random.Random(3))}<path d="M70 126 L108 24 L124 26 L96 126Z" fill="#1A0A06" opacity=".42" filter="url(#flou4)"/><path d="M112 124 L136 30 L144 31 L124 124Z" fill="#fff" opacity=".22" filter="url(#flou2)"/><path d="M134 126 L156 30 L170 32 L150 128Z" fill="#1A0A06" opacity=".16" filter="url(#flou2)"/></g>'
    s += f'<path d="{p}" fill="none" stroke="{TRAIT}" stroke-width="{1.4 if frange else 2.2}" stroke-linejoin="round"/>'
    s += f'<clipPath id="{cb}"><path d="{b}"/></clipPath><path d="{b}" fill="{fond}"/><g clip-path="url(#{cb})">{motif(sur_rouleau, random.Random(3))}<path d="{b}" fill="url(#r-ombre)"/></g><path d="{b}" fill="none" stroke="{TRAIT}" stroke-width="2.2" stroke-linejoin="round"/>'
    # le bout : les épaisseurs enroulées autour de la planchette
    e = lambda k, x='': f'<ellipse cx="{C0[0]}" cy="{C0[1]}" rx="{RX * k:.1f}" ry="{RY * k:.1f}" {x}/>'
    s += e(1, f'fill="{bout}" stroke="{TRAIT}" stroke-width="2.4"') + ''.join(e(k, f'fill="none" stroke="{ton(bout, .55 if i % 2 == 0 else 1.35)}" stroke-width="1.3" opacity=".9"') for i, k in enumerate((.89, .8, .71, .62, .53)))
    x, y = C0
    s += f'<rect x="{x - 16}" y="{y - 5}" width="32" height="10" rx="4.6" fill="#7A5232" stroke="{TRAIT}" stroke-width="1.8"/><path d="M{x - 13} {y - 2.4} H{x + 13} V{y + 1.6} H{x - 13}Z" fill="#E2C294"/></g>'
    # la ficelle de l'étiquette
    s += f'<path d="M{x + 2} {y} Q{x - 6} {y + 14} {x - 3} {y + 31}" fill="none" stroke="{TRAIT}" stroke-width="3.6" stroke-linecap="round"/><path d="M{x + 2} {y} Q{x - 6} {y + 14} {x - 3} {y + 31}" fill="none" stroke="#C49A66" stroke-width="1.8" stroke-linecap="round"/>'
    return s


# ------------------------------------------------------------------ l'étal : trois tablettes inclinées
LE, HE = 1200, 600


def etal():
    r = random.Random(6)
    s = [f'<rect width="{LE}" height="{HE}" fill="#2E1810"/>']
    q = lambda y0, y1: (lambda a, t: (-10 + (LE + 20) * a, y0 + (y1 - y0) * t))
    h = HE / 3
    for k in range(3):
        y = h * k
        s.append('<g filter="url(#planche2)">')
        for i in range(3):
            s.append(bois(q(y + 8 + i * 48, y + 56 + i * 48), ton('#8A5636', (.86, 1, 1.12)[i]), r, 8, i > 0, .9, .8))
        s.append(bois(q(y + 152, y + 188), '#A46C42', r, 7, True, .6, .9) + bois(q(y + 188, y + 201), '#54301C', r, 3, True, 0, .6) + f'<rect x="-10" y="{y + 153}" width="{LE + 20}" height="3.4" fill="#F0C48A" opacity=".55"/></g>')
        s.append(f'<rect y="{y}" width="{LE}" height="76" fill="url(#c-ombre)"/>')
    return ''.join(s)


# ------------------------------------------------------------------ trois bobines et une pelote, sur le comptoir
def bobines():
    s = '<ellipse cx="102" cy="112" rx="92" ry="9" fill="#0A0406" opacity=".5" filter="url(#flou4)"/><g filter="url(#cuir)">'
    def bob(x, y, w, h, c):
        i = uid('bo')
        o = f'<linearGradient id="{i}" x1="0" x2="1"><stop offset="0" stop-color="{ton(c, .6)}"/><stop offset=".35" stop-color="{ton(c, 1.3)}"/><stop offset="1" stop-color="{ton(c, .55)}"/></linearGradient>'
        o += f'<path d="M{x - w / 2 - 5} {y - 9} Q{x} {y - 2} {x + w / 2 + 5} {y - 9} V{y - 3} Q{x} {y + 6} {x - w / 2 - 5} {y - 3}Z" fill="#C08A54" {T_}/><path d="M{x - w / 2} {y - h + 8} Q{x} {y - h + 14} {x + w / 2} {y - h + 8} V{y - 8} Q{x} {y - 1} {x - w / 2} {y - 8}Z" fill="url(#{i})" {T_}/>'
        o += ''.join(f'<path d="M{x - w / 2} {yy} Q{x} {yy + 6} {x + w / 2} {yy}" fill="none" stroke="{ton(c, .6)}" stroke-width="1" opacity=".8"/>' for yy in range(int(y - h + 13), int(y - 9), 5))
        return o + f'<ellipse cx="{x}" cy="{y - h + 5}" rx="{w / 2 + 5}" ry="7.4" fill="#D9A468" {T_}/><path d="M{x - w / 2 - 5} {y - h + 5} a{w / 2 + 5} 7.4 0 0 0 {w + 10} 0 v4 a{w / 2 + 5} 7.4 0 0 1 {-w - 10} 0Z" fill="#A8703E" {T_}/><ellipse cx="{x}" cy="{y - h + 5}" rx="5" ry="2.4" fill="#4A2A18"/>'
    s += bob(66, 94, 36, 62, '#4E8A8E') + bob(30, 108, 36, 54, '#EE8C46') + bob(98, 110, 34, 46, '#EC7F98')
    s += f'<path d="M124 104 C122 82 140 70 158 70 C178 70 194 84 192 104 C188 116 128 116 124 104Z" fill="#D9524A" {T_}/><path d="M158 70 C150 82 148 100 152 113 M140 76 C132 88 132 102 136 111 M176 76 C184 88 184 102 180 111" fill="none" stroke="#8E2A2A" stroke-width="1.6"/><path d="M134 88 Q142 76 156 75" fill="none" stroke="#FFB4A4" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
    s += ''.join(f'<path d="M{a} {b} L{x} {y}" stroke="#D8D4DC" stroke-width="1.8"/><circle cx="{x}" cy="{y}" r="4" fill="{c}" {T_}/>' for a, b, x, y, c in ((146, 80, 139, 54, '#F6C84E'), (160, 78, 162, 48, '#8AB6D8'), (172, 82, 184, 58, '#FFF3E0')))
    return s + '</g>'


# ------------------------------------------------------------------ sorties
def defs_():
    lin = lambda n, st, x2=0, y2=1: f'<linearGradient id="{n}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in st) + '</linearGradient>'
    x0, y0 = C0[0] - RX, C0[1]
    return (S.defs_()[:-len('</defs>')] + Souris.degrades(M.relief, lin) + M.relief('toile', 235, .5, .7, .1, '.6', 1.5, .5, graine=11)
            + M.relief('planche2', 235, .8, .8, .1, '.05 .22', 1.9, .6, graine=4).replace(f'width="{M.L_ + 20}"', f'width="{LE + 20}"')
            + f'<linearGradient id="r-ombre" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x0 + 61}" y2="{y0 + 25}"><stop offset="0" stop-color="#1A0A06" stop-opacity=".5"/><stop offset=".22" stop-color="#1A0A06" stop-opacity=".05"/><stop offset=".4" stop-color="#fff" stop-opacity=".32"/><stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1A0A06" stop-opacity=".5"/></linearGradient></defs>')


def morceaux():
    m = {'salle': (S.LS, S.HS, salle(), 1.5), 'souris': (Souris.LM, Souris.HM, Souris.souris(), 1.8), 'paupieres': (Souris.LM, Souris.HM, Souris.paupieres(), 1.8), 'plateau': (S.LK, 126, S.comptoir(), 1.5),
         'etal': (LE, HE, etal(), 1.2), 'enseigne': (560, 144, S.enseigne('BOUTIQUE DE MOTIFS', 440), 1.6), 'plaque': (330, 56, S.plaque('NOS TISSUS', 200), 1.8), 'bobines': (200, 122, bobines(), 1.8)}
    for t in TISSUS:
        m['tissu-' + t[0]] = (LR, HR, rouleau(*t), 2.4)
    return m


def ecrire():
    d = defs_()
    for n, (w, h, corps, e) in morceaux().items():
        (ICI / 'svg' / f'mot-{n}-source.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{d}{corps}</svg>\n', encoding='utf-8')
        print(n, e)


if __name__ == '__main__':
    ecrire()
