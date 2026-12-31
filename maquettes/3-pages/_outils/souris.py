"""La souris couturière de la Boutique de motifs : grandes oreilles, gros nœud, robe en patchwork rose et orange.

Elle est dessinée en grand (1000 x 1120) puis réduite. Le bord du comptoir est à y = BORD : la robe et la queue s'arrêtent là,
les bras et les pattes sont posés dessus. Appelé par motifs_scene.py.
"""
import math
import random

from salle import lisse, poly

LM, HM = 420, 470
ECH = 'scale(.42)'
BORD = 1030
ENCRE = '#3B1F1A'
POIL, POIL_O, POIL_C, CREME = '#CBBBB1', '#9C877E', '#E8DCD3', '#F9EADC'
ROSE, ROSE_V, ORANGE, ORANGE_V, PECHE = '#F29DB0', '#E8738F', '#F3A054', '#E67A34', '#FFE8D4'


def t(d, f, w=6.5, x=''):
    return f'<path d="{d}" fill="{f}" stroke="{ENCRE}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'


def l(d, c, w, o=1, x=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" {x}/>'


_n = [0]


def dans(forme, *taches):
    """Des dessins, des ombres et des lumières découpés dans une forme : (chemin, couleur, opacité, fondu) ou un texte SVG."""
    _n[0] += 1
    c = ''.join(q if isinstance(q, str) else f'<path d="{q[0]}" fill="{q[1]}" opacity="{q[2]}"{" filter=" + chr(34) + "url(#m-fondu)" + chr(34) if q[3] else ""}/>' for q in taches)
    return f'<clipPath id="so{_n[0]}"><path d="{forme}"/></clipPath><g clip-path="url(#so{_n[0]})">{c}</g>'


# ------------------------------------------------------------------ les tissus de la robe
def fleurette(x, y, q, c, coeur='#FFD978'):
    return ''.join(f'<circle cx="{x + q * math.cos(k * 1.2566 - .3):.1f}" cy="{y + q * math.sin(k * 1.2566 - .3):.1f}" r="{q * .72:.1f}" fill="{c}"/>' for k in range(5)) + f'<circle cx="{x}" cy="{y}" r="{q * .56:.1f}" fill="{coeur}"/>'


def tissus():
    feuille = lambda x, y, a: f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3.2" transform="rotate({a} {x} {y})" fill="#9DB87A"/>'
    m = lambda n, w, c, a=0: f'<pattern id="{n}" width="{w}" height="{w}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})">{c}</pattern>'
    f = lambda w, c: f'<rect width="{w}" height="{w}" fill="{c}"/>'
    return (m('t-vichy', 34, f(34, '#FFE6EA') + '<rect width="17" height="34" fill="#EE8AA2" opacity=".6"/><rect width="34" height="17" fill="#EE8AA2" opacity=".6"/>', 4)
            + m('t-pois', 40, f(40, ORANGE) + ''.join(f'<circle cx="{x}" cy="{y}" r="5.6" fill="#FFF3E0"/>' for x, y in ((10, 10), (30, 30))), 8)
            + m('t-pois-rose', 34, f(34, ROSE) + ''.join(f'<circle cx="{x}" cy="{y}" r="4.6" fill="#FFF6F0"/>' for x, y in ((8.5, 8.5), (25.5, 25.5))), -10)
            + m('t-raies', 30, f(30, '#FFF0DA') + f'<rect width="15" height="30" fill="{ORANGE}"/>', -14)
            + m('t-raies-rose', 26, f(26, '#FFF1EE') + f'<rect width="11" height="26" fill="{ROSE}"/>', 82)
            + m('t-fleurs', 62, f(62, PECHE) + fleurette(17, 18, 7, '#EE7F98') + fleurette(47, 48, 7, '#F08C44') + feuille(30, 24, 25) + feuille(33, 53, -30) + feuille(56, 12, 60) + '<circle cx="48" cy="18" r="2.6" fill="#EE7F98"/><circle cx="15" cy="47" r="2.6" fill="#F08C44"/>', 6)
            + m('t-fleurs-rose', 56, f(56, '#EC7F98') + fleurette(14, 15, 6, '#FFF3EC', '#F6B04C') + fleurette(42, 43, 6, '#FFF3EC', '#F6B04C') + '<circle cx="42" cy="14" r="2.6" fill="#FFD9DF"/><circle cx="14" cy="43" r="2.6" fill="#FFD9DF"/>', -8)
            + m('t-uni-orange', 40, f(40, '#EE8C46') + '<path d="M0 10H40M0 30H40" stroke="#E07A34" stroke-width="1.6" opacity=".5"/>', 20)
            + m('t-uni-rose', 40, f(40, '#F4AFBE') + '<path d="M10 0V40M30 0V40" stroke="#E790A4" stroke-width="1.6" opacity=".5"/>', -20))


def couture(a, b, courbe=0):
    """Une couture : le creux entre deux morceaux, et ses petits points crème de chaque côté."""
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / d, (x1 - x0) / d
    c = lambda e: f'M{x0 + nx * e:.1f} {y0 + ny * e:.1f} Q{(x0 + x1) / 2 + nx * (e + courbe):.1f} {(y0 + y1) / 2 + ny * (e + courbe):.1f} {x1 + nx * e:.1f} {y1 + ny * e:.1f}'
    return l(c(0), '#8A3A34', 3.4, .75) + ''.join(f'<path d="{c(e)}" fill="none" stroke="#FFF6E6" stroke-width="3" stroke-dasharray="9 8" stroke-linecap="round" opacity=".92"/>' for e in (-6.5, 6.5))


def patchwork(forme, grille, motifs, *ombres):
    """Des carrés de tissus cousus ensemble, dans une forme. grille = lignes de points ; motifs = un nom de tissu par case."""
    s, k = [], 0
    for i in range(len(grille) - 1):
        for j in range(len(grille[0]) - 1):
            s.append(poly([grille[i][j], grille[i][j + 1], grille[i + 1][j + 1], grille[i + 1][j]], f'url(#t-{motifs[k % len(motifs)]})', 'stroke-width="0"')); k += 1
    for i in range(1, len(grille) - 1):
        s += [couture(grille[i][j], grille[i][j + 1], 5) for j in range(len(grille[0]) - 1)]
    for j in range(1, len(grille[0]) - 1):
        s += [couture(grille[i][j], grille[i + 1][j], 3) for i in range(len(grille) - 1)]
    return dans(forme, *s, *ombres)


def maille(gauche, droite, ys, n, r, jeu=6, creux=0):
    """Une grille un peu irrégulière entre deux bords (fonctions de y)."""
    g = []
    for i, y in enumerate(ys):
        a, b = gauche(y), droite(y)
        g.append([(a + (b - a) * j / n + (r.uniform(-jeu, jeu) if 0 < j < n else 0), y + creux * math.sin(math.pi * j / n) + (r.uniform(-jeu, jeu) if 0 < i < len(ys) - 1 else 0)) for j in range(n + 1)])
    return g


# ------------------------------------------------------------------ la souris
OMB = '#8E2F3E'
PENCHE = 'rotate(-4 494 660)'


def rond(cx, cy, rx, ry, a=0, n=28):
    """Une ellipse penchée, en chemin lisse."""
    a = math.radians(a)
    return lisse([(cx + rx * math.cos(k * 2 * math.pi / n) * math.cos(a) - ry * math.sin(k * 2 * math.pi / n) * math.sin(a),
                   cy + rx * math.cos(k * 2 * math.pi / n) * math.sin(a) + ry * math.sin(k * 2 * math.pi / n) * math.cos(a)) for k in range(n)])


def oreilles():
    """Deux grandes oreilles bien rondes, plantées dans la tête, roses et duveteuses à l'intérieur."""
    s = ''
    for cx, cy, rx, ry, a, sg in ((262, 232, 146, 154, -20, 1), (738, 220, 138, 152, 20, -1)):
        e = rond(cx, cy, rx, ry, a)
        ix, iy = cx + 9 * sg, cy + 10
        i_ = rond(ix, iy, rx * .74, ry * .75, a)
        s += t(e, 'url(#m-poil)') + dans(e, (rond(cx + 50 * sg, cy + 110, 120, 70, a), '#6E5850', .5, 1), (f'M{cx - rx * sg} {cy + 20} C{cx - rx * sg} {cy - 110} {cx - 50 * sg} {cy - 160} {cx + 40 * sg} {cy - 150} L{cx + 30 * sg} {cy - 128} C{cx - 50 * sg} {cy - 130} {cx - 118 * sg} {cy - 80} {cx - 120 * sg} {cy + 20}Z', '#FFFFFF', .6, 1))
        s += t(i_, 'url(#m-oreille)', 4.5) + dans(i_, (f'M{ix - 120 * sg} {iy} C{ix - 110 * sg} {iy - 100} {ix - 30 * sg} {iy - 130} {ix + 60 * sg} {iy - 110} L{ix + 40 * sg} {iy - 78} C{ix - 20 * sg} {iy - 92} {ix - 72 * sg} {iy - 60} {ix - 76 * sg} {iy + 10}Z', '#C9606C', .42, 1), (rond(ix + 14 * sg, iy + 20, 46, 60, a), '#FFE9E3', .6, 1))
        x, y = cx + 74 * sg, cy + 108
        for a_, b_, q, w in ((-70, -46, -30, 15), (-46, -80, -14, 17), (-14, -92, 4, 17), (14, -74, 18, 15)):
            s += f'<path d="M{x + (22 - w) * sg:.0f} {y + 22} Q{x + (q - w) * sg:.0f} {y + b_ * .4:.0f} {x + a_ * sg:.0f} {y + b_} Q{x + (q + w) * sg:.0f} {y + b_ * .3:.0f} {x + (22 + w) * sg:.0f} {y + 18}Z" fill="#F6EAE1" stroke="#C99A92" stroke-width="2.4" stroke-linejoin="round"/>'
        s += dans(e, (rond(cx + 78 * sg, cy + 136, 46, 26, a), POIL, .9, 1)) + t(e, 'none')
    return s


TETE = ('M494 290 C584 288 652 334 684 414 C698 450 706 486 706 520 C716 526 726 528 738 528 C732 540 724 548 716 554 C724 560 732 564 742 566 C730 578 716 582 704 582 C700 592 692 602 680 612 '
        'C634 650 566 668 502 668 C438 668 368 650 324 612 C312 602 304 592 300 582 C288 582 274 578 262 566 C272 564 280 560 288 554 C280 548 272 540 266 528 C278 528 288 526 298 520 C298 486 306 450 320 414 C350 334 404 292 494 290Z')


def tete():
    d = TETE
    masque = 'M502 470 C482 500 470 540 438 556 C396 574 340 562 262 540 V700 H746 V540 C668 562 610 574 568 556 C536 540 522 500 502 470Z'
    s = f'<ellipse cx="500" cy="694" rx="150" ry="34" fill="#5A1E2A" opacity=".45" filter="url(#m-fondu)"/>' + t(d, 'url(#m-poil)')
    s += dans(d, (masque, CREME, 1, 1), (masque, CREME, .8, 0), ('M290 590 C366 652 440 672 508 672 C576 672 644 652 712 590 V700 H286Z', '#B89684', .55, 1), ('M300 430 C340 350 420 300 500 298 C580 300 660 350 700 430 C640 380 570 366 500 366 C430 366 360 380 300 430Z', '#7E6860', .42, 1),
              ('M270 480 C300 520 300 570 330 610 L280 610Z', '#8E786E', .3, 1), ('M734 480 C704 520 704 570 676 610 L724 610Z', '#8E786E', .4, 1), ('M462 366 C490 356 526 358 546 368 C540 420 524 456 502 468 C480 456 466 420 462 366Z', '#F2E8E0', .6, 1),
              '<ellipse cx="342" cy="580" rx="47" ry="28" fill="#F78E90" opacity=".66" filter="url(#m-fondu)"/><ellipse cx="662" cy="578" rx="43" ry="27" fill="#F78E90" opacity=".66" filter="url(#m-fondu)"/>')
    return s + t(d, 'none') + l('M322 584 q-10 8 -22 8 M308 552 q-10 4 -20 2 M684 584 q10 8 22 8 M698 552 q10 4 20 2', '#8A7268', 4, .55)


def noeud():
    """Un serre-tête rose et un vrai nœud de ruban, une coque à pois et une coque vichy."""
    band = 'M280 420 C370 304 614 292 726 424 L712 452 C612 330 386 342 292 452Z'
    s = dans(TETE, t(band, 'url(#t-uni-rose)', 5.5) + dans(band, ('M288 440 C384 356 606 346 716 440 V470 H288Z', OMB, .35, 1)) + l('M318 416 C392 324 602 314 690 410', '#FFF6E6', 3, .85, 'stroke-dasharray="9 8"')) + t(TETE, 'none')
    g = 'M-10 -14 C-44 -62 -112 -92 -146 -72 C-166 -58 -152 -26 -147 0 C-143 28 -160 58 -140 72 C-108 90 -46 56 -10 16Z'
    d = 'M10 -14 C40 -60 98 -92 130 -76 C150 -64 138 -30 134 -4 C131 24 146 52 128 66 C98 84 42 54 10 16Z'
    p1, p2 = 'M-14 8 C-28 44 -52 74 -84 98 L-50 98 L-40 126 C-12 96 6 56 10 14Z', 'M-6 12 C2 48 18 76 42 98 L46 66 L74 68 C50 46 30 26 16 6Z'
    b = t(p1, 'url(#t-vichy)', 6) + t(p2, 'url(#t-pois)', 6) + dans(p1, ('M-30 0 H14 V44 H-34Z', OMB, .55, 1)) + dans(p2, ('M-10 0 H24 V36 H-10Z', OMB, .55, 1))
    for f_, tis, sg in ((g, 't-pois', 1), (d, 't-vichy', -1)):
        b += t(f_, f'url(#{tis})', 6.5) + dans(f_, (f'M0 -30 C{-40 * sg} -34 {-84 * sg} -28 {-104 * sg} -10 C{-84 * sg} 4 {-40 * sg} 10 0 26Z', OMB, .55, 1), (f'M0 20 C{-50 * sg} 40 {-110 * sg} 40 {-160 * sg} 20 V100 H0Z', OMB, .3, 1), (f'M{-60 * sg} -56 C{-84 * sg} -72 {-118 * sg} -76 {-138 * sg} -62 C{-126 * sg} -44 {-100 * sg} -40 {-74 * sg} -38Z', '#FFFFFF', .5, 1))
        b += l(f'M{-16 * sg} -8 C{-46 * sg} -26 {-70 * sg} -32 {-92 * sg} -30 M{-16 * sg} 8 C{-44 * sg} 18 {-66 * sg} 24 {-88 * sg} 24', '#A8434C', 4.4, .55)
    b += t('M-20 -20 C-10 -28 12 -28 20 -20 C26 -8 26 10 20 21 C10 29 -10 29 -20 21 C-26 10 -26 -8 -20 -20Z', 'url(#t-uni-orange)', 6) + l('M-9 -17 C-12 -4 -12 6 -9 17 M9 -17 C12 -4 12 6 9 17', '#A8481C', 4, .7)
    return s + f'<g transform="translate(352 312) rotate(-23) scale(.92)">{b}</g>'


def visage(ouverts=True):
    s = ''
    for x, y, a, b, k in ((398, 502, 45, 54, -1), (598, 500, 42, 52, 1)):
        h = lambda q: x + q * k
        if ouverts:
            s += f'<ellipse cx="{x}" cy="{y}" rx="{a + 4}" ry="{b + 4}" fill="{ENCRE}"/><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="url(#m-oeil)"/>'
            s += f'<path d="M{x - a * .74:.0f} {y + b * .26:.0f} Q{x} {y + b * 1.2:.0f} {x + a * .74:.0f} {y + b * .26:.0f} Q{x} {y + b * .7:.0f} {x - a * .74:.0f} {y + b * .26:.0f}Z" fill="#C08454" opacity=".8"/>'
            s += f'<circle cx="{x + 13}" cy="{y - 20}" r="17.5" fill="#fff"/><circle cx="{x - 17}" cy="{y + 20}" r="8.4" fill="#fff" opacity=".95"/><circle cx="{x + 20}" cy="{y + 13}" r="4.6" fill="#fff" opacity=".75"/>'
            s += l(f'M{h(-a)} {y - 20} C{h(-a + 8)} {y - b - 4} {h(-14)} {y - b - 9} {h(4)} {y - b - 7} C{h(24)} {y - b - 5} {h(a - 2)} {y - b + 14} {h(a + 5)} {y - 14}', ENCRE, 9)
            s += l(f'M{h(a - 4)} {y - 38} Q{h(a + 12)} {y - 44} {h(a + 19)} {y - 58} M{h(a + 3)} {y - 20} Q{h(a + 18)} {y - 22} {h(a + 28)} {y - 33}', ENCRE, 6.5)
        else:
            s += l(f'M{h(-44)} {y + 8} Q{x} {y + 40} {h(44)} {y + 6}', ENCRE, 9.5) + l(f'M{h(38)} {y + 14} Q{h(50)} {y + 18} {h(60)} {y + 14} M{h(24)} {y + 23} Q{h(34)} {y + 34} {h(44)} {y + 36}', ENCRE, 6.5)
        s += l(f'M{h(-22)} {y - b - 34} Q{h(6)} {y - b - 44} {h(30)} {y - b - 24}', '#8A7268', 8, .8)
    s += t('M477 571 C480 559 494 558 503 562 C512 558 527 559 530 571 C530 585 514 596 503 600 C492 596 476 585 477 571Z', '#EF7F8B', 5) + '<ellipse cx="493" cy="570" rx="9" ry="4.6" fill="#fff" opacity=".8"/>'
    s += '<path d="M493 620 V633 Q493 638 498 638 H502.4 V620Z M503.6 620 V638 H508 Q513 638 513 633 V620Z" fill="#FFFFFF" stroke="#3B1F1A" stroke-width="3.6" stroke-linejoin="round"/>'
    s += l('M503 600 V613 M458 607 C463 627 492 631 503 613 C514 631 543 627 549 606', ENCRE, 6.6)
    mo = 'M314 574 C268 560 230 558 192 566 M316 592 C270 592 230 602 198 618 M326 610 C288 620 256 638 232 660 M690 574 C736 560 774 558 810 566 M688 592 C734 592 772 602 804 618 M678 610 C716 620 748 638 770 660'
    return s + l(mo, '#FFF8F0', 5.4, .85) + l(mo, '#7A645A', 2.6)


def souris():
    r = random.Random(5)
    lin = lambda a, b, y0, y1: (lambda y: a + (b - a) * (y - y0) / (y1 - y0))
    couche = lambda x, f='m-doux': f'<g filter="url(#{f})"><g transform="{ECH}">{x}</g></g>'
    fin = lambda x: f'<g transform="translate(494 0) scale(.9 1) translate(-494 0)">{x}</g>'       # un petit corps sous une grosse tête
    s = [f'<defs>{tissus()}</defs><clipPath id="so-bord"><rect x="-50" y="-50" width="1150" height="{BORD + 50}"/></clipPath>']

    # ---- la queue, qui s'enroule derrière elle, avec un petit nœud
    q = 'M340 1010 C224 1052 106 1010 88 902 C72 806 130 742 186 772 C230 798 216 858 174 858 C146 858 136 830 152 814'
    queue = l(q, ENCRE, 33) + l(q, '#E9A29E', 21) + l('M310 1006 C216 1036 114 996 98 900 C86 820 134 764 180 784', '#F8C9C2', 6, .8)
    for x, y, a in ((268, 1020, 8), (210, 1014, 24), (158, 988, 42), (100, 900, 84), (102, 852, 104), (124, 806, 132)):
        queue += f'<path d="M-3 -10 Q3 0 -3 10" transform="translate({x} {y}) rotate({a})" fill="none" stroke="#C47C7C" stroke-width="3" opacity=".7"/>'
    queue += '<g transform="translate(120 954) rotate(58)">' + t('M-4 0 C-24 -30 -56 -34 -58 -12 C-60 0 -60 14 -56 22 C-46 34 -20 24 -4 6Z', 'url(#t-pois)', 5) + t('M4 0 C24 -30 56 -34 58 -12 C60 0 60 14 56 22 C46 34 20 24 4 6Z', 'url(#t-pois)', 5) + t('M-10 -9 Q0 -14 10 -9 Q13 2 10 12 Q0 17 -10 12 Q-13 2 -10 -9Z', ORANGE_V, 5) + '</g>'

    # ---- la robe
    corsage = 'M404 660 C378 676 364 704 362 744 C360 800 364 846 358 888 L630 888 C624 846 628 800 626 744 C624 704 610 676 584 660Z'
    jupe = 'M360 880 C334 926 284 976 250 1060 H738 C704 976 654 926 628 880 Q494 906 360 880Z'
    robe = t(jupe, PECHE) + patchwork(jupe, maille(lin(358, 244, 880, 1050), lin(630, 744, 880, 1050), (880, 964, 1062), 6, r, 5, 14), ('pois', 'vichy', 'uni-orange', 'fleurs', 'pois-rose', 'raies', 'fleurs-rose', 'raies', 'pois-rose', 'uni-orange', 'fleurs', 'vichy'),
                                     ('M352 880 Q494 908 636 880 L642 922 Q494 950 346 920Z', OMB, .4, 1), ('M660 896 C684 936 712 980 744 1060 L700 1060 C690 1000 660 940 640 900Z', OMB, .4, 1)) + t(jupe, 'none')
    robe += ''.join(l(d, '#A8434C', 5, .4) for d in ('M414 908 C402 950 384 990 372 1030', 'M474 916 C470 956 464 1000 460 1030', 'M536 916 C540 956 548 1000 552 1030', 'M588 908 C604 950 620 990 632 1030'))
    robe += t(corsage, PECHE) + patchwork(corsage, maille(lin(358, 352, 640, 900), lin(630, 636, 640, 900), (640, 776, 892), 4, r, 5, 6), ('raies-rose', 'fleurs', 'vichy', 'pois', 'uni-orange', 'pois-rose', 'raies', 'fleurs-rose'),
                                          ('M350 640 H640 V738 C590 772 400 772 350 738Z', OMB, .5, 1), ('M350 720 C374 770 374 840 364 892 H340Z', OMB, .4, 1), ('M640 710 C610 770 612 836 626 892 H650Z', OMB, .5, 1), ('M440 790 C474 780 516 782 532 798 C524 838 462 846 438 830Z', '#FFFFFF', .22, 1)) + t(corsage, 'none')
    ruban = 'M354 866 Q494 896 634 866 L638 896 Q494 928 350 896Z'
    robe += t(ruban, ORANGE_V) + dans(ruban, ('M350 892 Q494 926 640 892 V940 H350Z', '#A8481C', .5, 1)) + l('M366 878 Q494 904 622 878', '#FFC48E', 5, .7)

    # ---- le col claudine, sa dentelle et son bouton
    def col(sg):
        c = lambda x: 494 + sg * x
        d = f'M{c(0)} 694 C{c(38)} 666 {c(80)} 654 {c(108)} 664 C{c(132)} 688 {c(128)} 730 {c(96)} 750 C{c(60)} 764 {c(20)} 742 {c(0)} 704Z'
        fest = [(100, 750), (80, 758), (59, 757), (39, 749), (21, 736), (8, 719), (117, 734), (128, 712), (128, 690)]
        return ''.join(f'<circle cx="{c(x)}" cy="{y}" r="10.5" fill="#FFFDF6" stroke="{ENCRE}" stroke-width="4.5"/>' for x, y in fest) + t(d, '#FFF8EC', 5.5) + dans(d, (f'M{c(0)} 640 H{c(140)} V696 C{c(100)} 708 {c(40)} 708 {c(0)} 704Z', '#B08A80', .45, 1)) + l(f'M{c(12)} 714 C{c(34)} 738 {c(66)} 749 {c(90)} 739 C{c(112)} 725 {c(118)} 700 {c(110)} 680', ROSE_V, 3.4, .85, 'stroke-dasharray="8 7"')
    cols = col(-1) + col(1) + f'<circle cx="494" cy="708" r="17" fill="{ORANGE_V}" stroke="{ENCRE}" stroke-width="5.5"/><circle cx="494" cy="708" r="10.5" fill="none" stroke="#FFC08A" stroke-width="2.4"/>' + ''.join(f'<circle cx="{494 + a}" cy="{708 + b}" r="2.5" fill="{ENCRE}"/>' for a in (-4, 4) for b in (-4, 4))

    # ---- les petites mains roses, posées l'une contre l'autre sur le comptoir
    mains = '<ellipse cx="494" cy="1086" rx="190" ry="13" fill="#1A0A06" opacity=".45" filter="url(#m-fondu)"/>'
    for sg in (1, -1):
        c = lambda x: 494 + sg * x
        d = f'M{c(120)} 1030 C{c(92)} 1012 {c(62)} 1010 {c(42)} 1020 C{c(24)} 1020 {c(6)} 1030 {c(5)} 1041 C{c(-1)} 1049 {c(2)} 1059 {c(9)} 1062 C{c(8)} 1072 {c(18)} 1080 {c(30)} 1078 C{c(38)} 1088 {c(54)} 1089 {c(64)} 1082 C{c(84)} 1090 {c(108)} 1086 {c(124)} 1076Z'
        mains += t(d, 'url(#m-peau)', 6) + l(f'M{c(9)} 1062 C{c(20)} 1056 {c(30)} 1055 {c(40)} 1057 M{c(5)} 1041 C{c(18)} 1037 {c(30)} 1037 {c(40)} 1040 M{c(30)} 1078 C{c(38)} 1072 {c(46)} 1070 {c(54)} 1071', '#B0605E', 4.4, .9) + l(f'M{c(56)} 1024 Q{c(76)} 1018 {c(96)} 1028', '#FFEDE8', 6, .85)

    # ---- les manches longues, gonflées à l'épaule, serrées au poignet par un volant de dentelle
    def cote(sg):
        c = lambda x: 494 + sg * x
        man = (f'M{c(110)} 704 C{c(170)} 676 {c(248)} 718 {c(266)} 800 C{c(282)} 872 {c(280)} 954 {c(246)} 1014 C{c(218)} 1056 {c(172)} 1080 {c(122)} 1086 L{c(114)} 1022 '
               f'C{c(142)} 1012 {c(160)} 986 {c(164)} 950 C{c(168)} 908 {c(158)} 868 {c(144)} 836 C{c(124)} 796 {c(104)} 742 {c(110)} 704Z')
        g = [[(c(a), b) for a, b in x] for x in (((84, 690), (178, 660), (296, 690)), ((108, 788), (194, 784), (300, 768)), ((140, 874), (212, 878), (306, 872)), ((146, 956), (214, 976), (300, 1006)), ((136, 1004), (176, 1040), (226, 1096)), ((96, 1006), (104, 1050), (112, 1100)))]
        mo = ('fleurs-rose', 'raies', 'uni-orange', 'vichy', 'fleurs', 'pois', 'raies-rose', 'uni-rose', 'pois', 'fleurs') if sg < 0 else ('pois', 'pois-rose', 'fleurs', 'raies-rose', 'vichy', 'uni-orange', 'raies', 'fleurs-rose', 'pois-rose', 'fleurs')
        m = f'<ellipse cx="{c(180)}" cy="1080" rx="110" ry="14" fill="#1A0A06" opacity=".4" filter="url(#m-fondu)"/>' + t(man, PECHE)
        m += patchwork(man, g, mo, (f'M{c(96)} 700 C{c(142)} 740 {c(146)} 836 {c(166)} 900 L{c(176)} 960 L{c(150)} 1010 H{c(100)}Z', OMB, .42, 1), (f'M{c(286)} 860 C{c(290)} 980 {c(240)} 1060 {c(110)} 1092 V1110 H{c(300)}Z', OMB, .42, 1), (f'M{c(180)} 702 C{c(216)} 712 {c(244)} 744 {c(250)} 784 C{c(226)} 764 {c(196)} 744 {c(170)} 736Z', '#FFFFFF', .38, 1),
                       (f'M{c(200)} 900 C{c(216)} 940 {c(206)} 986 {c(176)} 1018 L{c(200)} 1016 C{c(230)} 980 {c(236)} 940 {c(222)} 896Z', '#FFFFFF', .28, 1)) + t(man, 'none')
        m += l(f'M{c(168)} 866 C{c(182)} 872 {c(198)} 872 {c(212)} 866 M{c(172)} 892 C{c(188)} 902 {c(208)} 902 {c(224)} 892 M{c(158)} 1010 C{c(160)} 1022 {c(166)} 1034 {c(176)} 1042 M{c(140)} 1022 C{c(140)} 1038 {c(144)} 1052 {c(150)} 1062', '#A8434C', 4.6, .5)
        m += ''.join(f'<circle cx="{c(x)}" cy="{y}" r="10" fill="#FFFDF6" stroke="{ENCRE}" stroke-width="4.5"/>' for x, y in ((102, 1018), (96, 1034), (95, 1051), (98, 1068), (106, 1084)))
        poi = f'M{c(102)} 1014 C{c(94)} 1036 {c(96)} 1066 {c(110)} 1090 C{c(118)} 1092 {c(126)} 1090 {c(132)} 1086 C{c(120)} 1064 {c(118)} 1038 {c(126)} 1012 C{c(118)} 1008 {c(108)} 1009 {c(102)} 1014Z'
        return m + t(poi, ORANGE if sg < 0 else ROSE_V, 5.5)

    s += [couche(f'<g clip-path="url(#so-bord)"><g transform="translate(34 0)">{queue}</g>{fin(robe)}</g>'), couche(fin(mains)), couche(fin(cote(-1) + cote(1))), couche(fin(cols)),
          couche(f'<g transform="{PENCHE}">{oreilles()}{tete()}{noeud()}</g>'), f'<g transform="{ECH}"><g transform="{PENCHE}">{visage()}</g></g>']
    return ''.join(s)


def paupieres():
    """Les yeux fermés, posés un instant par-dessus : le même visage, découpé autour des yeux."""
    trous = '<ellipse cx="396" cy="494" rx="60" ry="70"/><ellipse cx="600" cy="492" rx="58" ry="68"/><circle cx="332" cy="460" r="22"/><circle cx="666" cy="458" r="22"/>'
    return (f'<defs>{tissus()}</defs><mask id="so-m" maskUnits="userSpaceOnUse" x="0" y="0" width="{LM}" height="{HM}"><g transform="{ECH}"><g transform="{PENCHE}" fill="#fff" filter="url(#m-flou)">{trous}</g></g></mask>'
            f'<g mask="url(#so-m)"><g filter="url(#m-doux)"><g transform="{ECH}"><g transform="{PENCHE}">{tete()}{noeud()}</g></g></g><g transform="{ECH}"><g transform="{PENCHE}">{visage(False)}</g></g></g>')


def degrades(relief, lin):
    """Les dégradés et les matières propres à la souris."""
    return (relief('m-doux', 235, .5, 1.6, .05, '.09', 2.4, .5, graine=7, el=56)
            + '<filter id="m-fondu" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="11"/></filter><filter id="m-flou"><feGaussianBlur stdDeviation="3"/></filter>'
            + '<radialGradient id="m-oreille" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#FBCFC6"/><stop offset=".55" stop-color="#F3AAA6"/><stop offset="1" stop-color="#D97F84"/></radialGradient>'
            + '<radialGradient id="m-oeil" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#24110E"/><stop offset=".6" stop-color="#3E1E16"/><stop offset="1" stop-color="#7A4428"/></radialGradient>'
            + f'<radialGradient id="m-poil" gradientUnits="userSpaceOnUse" cx="480" cy="420" r="620"><stop offset="0" stop-color="#DDD0C7"/><stop offset=".5" stop-color="{POIL}"/><stop offset="1" stop-color="#B09E94"/></radialGradient>'
            + '<linearGradient id="m-paup" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDBEB4"/><stop offset=".62" stop-color="#D9CBC1"/><stop offset="1" stop-color="#FBF1E6"/></linearGradient>'
            + lin('m-peau', ((0, '#FBC9C0'), (1, '#E99C98')), .2, 1))
