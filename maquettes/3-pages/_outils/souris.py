"""La souris couturière de la Boutique de motifs, dans le même style que Célestine : de trois quarts, élégante et posée.

Foulard noué entre deux oreilles rondes, robe en patchwork vieux rose et terre cuite, mètre ruban au cou ; elle coud,
l'aiguille à la main. Tracée en grand (mêmes repères que Célestine) puis réduite. Le bord du comptoir
est à y = BORD : la robe et la queue s'arrêtent là, les bras sont posés dessus. Appelé par motifs_scene.py.
"""
import math
import random

from salle import lisse, poly

LM, HM = 420, 426
ECH = 'translate(-4.8 -289) scale(.4)'
BORD = 1688
ENCRE = '#3B1F16'
POIL, CREME, PEAU = '#B9A496', '#F4E5D3', '#D9A093'
OMB = '#5E1F28'
BRIQUE, TERRE, ROSE, OR_ = '#A94F55', '#C9703E', '#D48F98', '#D9B25C'
INCLINE = 'rotate(-3 590 1300)'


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


def rond(cx, cy, rx, ry, a=0, n=28):
    """Une ellipse penchée, en chemin lisse."""
    a = math.radians(a)
    return lisse([(cx + rx * math.cos(k * 2 * math.pi / n) * math.cos(a) - ry * math.sin(k * 2 * math.pi / n) * math.sin(a),
                   cy + rx * math.cos(k * 2 * math.pi / n) * math.sin(a) + ry * math.sin(k * 2 * math.pi / n) * math.cos(a)) for k in range(n)])


# ------------------------------------------------------------------ les tissus de la robe : vieux rose, terre cuite, abricot, crème
def fleurette(x, y, q, c, coeur='#E8C070'):
    return ''.join(f'<circle cx="{x + q * math.cos(k * 1.2566 - .3):.1f}" cy="{y + q * math.sin(k * 1.2566 - .3):.1f}" r="{q * .7:.1f}" fill="{c}"/>' for k in range(5)) + f'<circle cx="{x}" cy="{y}" r="{q * .5:.1f}" fill="{coeur}"/>'


def tissus():
    feuille = lambda x, y, a: f'<ellipse cx="{x}" cy="{y}" rx="5.4" ry="2.4" transform="rotate({a} {x} {y})" fill="#8C9468"/>'
    m = lambda n, w, c, a=0: f'<pattern id="{n}" width="{w}" height="{w}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})">{c}</pattern>'
    f = lambda w, c: f'<rect width="{w}" height="{w}" fill="{c}"/>'
    return (m('t-vichy', 26, f(26, '#F3DDD6') + '<rect width="13" height="26" fill="#C56E7A" opacity=".5"/><rect width="26" height="13" fill="#C56E7A" opacity=".5"/>', 6)
            + m('t-pois', 28, f(28, TERRE) + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#F6E2CA"/>' for x, y in ((7, 7), (21, 21))), 12)
            + m('t-raies', 20, f(20, '#F3E1CB') + '<rect width="8" height="20" fill="#D98A54"/>', -12)
            + m('t-fleurs', 46, f(46, '#F4E3D0') + fleurette(13, 13, 4.8, '#C9707E') + fleurette(35, 36, 4.8, '#D2834C') + feuille(22, 19, 25) + feuille(25, 40, -30) + feuille(41, 9, 60) + '<circle cx="35" cy="13" r="1.8" fill="#C9707E"/><circle cx="12" cy="35" r="1.8" fill="#D2834C"/>', 8)
            + m('t-fleurs-rose', 40, f(40, '#C26C78') + fleurette(10, 11, 4, '#F6E2D6') + fleurette(30, 31, 4, '#F6E2D6') + '<circle cx="30" cy="10" r="1.7" fill="#EFC2BE"/><circle cx="10" cy="31" r="1.7" fill="#EFC2BE"/>', -8)
            + m('t-rose', 30, f(30, ROSE) + '<path d="M0 8H30M0 23H30" stroke="#C47E88" stroke-width="1.2" opacity=".6"/>', 24)
            + m('t-abricot', 30, f(30, '#E3A06C') + '<path d="M8 0V30M23 0V30" stroke="#D08C56" stroke-width="1.2" opacity=".6"/>', -18)
            + m('t-foulard', 30, f(30, '#B4583A') + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#F6E2CA"/>' for x, y in ((7.5, 7.5), (22.5, 22.5))), 20))


def couture(a, b, courbe=0):
    """Une couture discrète : le creux entre deux morceaux et une ligne de petits points crème."""
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / d, (x1 - x0) / d
    c = lambda e: f'M{x0 + nx * e:.1f} {y0 + ny * e:.1f} Q{(x0 + x1) / 2 + nx * (e + courbe):.1f} {(y0 + y1) / 2 + ny * (e + courbe):.1f} {x1 + nx * e:.1f} {y1 + ny * e:.1f}'
    return l(c(0), '#6E2A2C', 3.4, .7) + f'<path d="{c(5.4)}" fill="none" stroke="#FBEBD6" stroke-width="2.2" stroke-dasharray="6.5 6" stroke-linecap="round" opacity=".8"/>'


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


# ------------------------------------------------------------------ la tête
TETE = ('M378 1052 C364 1086 356 1118 352 1142 C346 1156 338 1166 328 1174 C340 1182 354 1186 368 1186 C362 1196 356 1203 348 1209 C362 1215 376 1216 390 1213 '
        'C432 1254 492 1284 556 1300 C602 1312 646 1312 682 1296 C730 1274 770 1238 792 1196 C800 1194 810 1190 818 1183 C810 1178 804 1172 801 1164 C806 1156 808 1148 808 1138 C800 1132 794 1122 791 1108 '
        'C786 1040 752 976 688 944 L540 926 L402 1004Z')


def oreille(cx, cy, rx, ry, a, sg):
    e = rond(cx, cy, rx, ry, a)
    ix, iy = cx + 8 * sg, cy + 12
    i_ = rond(ix, iy, rx * .76, ry * .78, a)
    s = t(e, 'url(#m-poil)') + dans(e, (f'M{cx - rx * 1.2 * sg} {cy + ry * .1} C{cx - rx * 1.1 * sg} {cy + ry} {cx} {cy + ry * 1.2} {cx + rx * sg} {cy + ry} V{cy + ry * 1.5} H{cx - rx * 1.5 * sg}Z', '#5E4A42', .55, 1),
                                        (f'M{cx - rx * sg} {cy} C{cx - rx * 1.02 * sg} {cy - ry * .8} {cx - rx * .3 * sg} {cy - ry * 1.05} {cx + rx * .4 * sg} {cy - ry * .95} L{cx + rx * .3 * sg} {cy - ry * .82} C{cx - rx * .3 * sg} {cy - ry * .86} {cx - rx * .84 * sg} {cy - ry * .5} {cx - rx * .86 * sg} {cy}Z', '#F2E6DB', .6, 1))
    s += t(i_, 'url(#m-oreille)', 4.4) + dans(i_, (f'M{ix - rx * sg} {iy - ry * .1} C{ix - rx * .9 * sg} {iy - ry * .8} {ix - rx * .1 * sg} {iy - ry} {ix + rx * .6 * sg} {iy - ry * .75} L{ix + rx * .4 * sg} {iy - ry * .5} C{ix - rx * .1 * sg} {iy - ry * .64} {ix - rx * .5 * sg} {iy - ry * .36} {ix - rx * .5 * sg} {iy + ry * .2}Z', '#8E4A48', .5, 1),
                                                    (rond(ix + rx * .16 * sg, iy + ry * .16, rx * .3, ry * .36, a), '#F0C6B8', .7, 1))
    return s


def tete():
    joues = 'M290 1206 C352 1200 398 1174 444 1176 C486 1180 532 1196 574 1180 C602 1168 620 1152 630 1138 C638 1158 648 1170 662 1177 L702 1172 C716 1158 738 1150 764 1152 L850 1160 V1330 H290Z'
    s = t(TETE, 'url(#m-tete)') + dans(TETE, ('M340 1010 C366 1100 346 1160 320 1190 H440 C408 1140 402 1080 440 1010Z', '#6E584C', .42, 1), (joues, CREME, 1, 0), ('M336 1214 C424 1284 566 1306 700 1270 C762 1246 802 1206 830 1160 V1340 H336Z', '#A67E68', .5, 1),
                                       ('M360 1062 C440 1030 560 996 650 990 C720 986 770 1010 800 1060 V900 H360Z', '#6E584C', .5, 1), ('M560 1050 C600 1012 644 1020 660 1060 C644 1110 624 1130 600 1120 C576 1106 560 1080 560 1050Z', '#DCCDC0', .55, 1),
                                       ('M610 1206 C620 1184 720 1176 742 1198 C752 1232 720 1256 676 1258 C634 1256 606 1236 610 1206Z', '#FFF8EC', .75, 1),
                                       '<ellipse cx="446" cy="1198" rx="42" ry="20" fill="#E08478" opacity=".42" filter="url(#m-fondu)"/><ellipse cx="766" cy="1182" rx="30" ry="18" fill="#E08478" opacity=".42" filter="url(#m-fondu)"/>')
    s += t(TETE, 'none') + l('M368 1186 q16 -1 27 -8 M352 1142 q12 0 20 -6 M801 1164 q-10 0 -17 -5', '#6E564A', 4, .5)
    s += l('M606 1010 C608 1024 612 1034 618 1042 M622 1006 C624 1018 626 1028 630 1036 M638 1008 C638 1018 640 1026 642 1032', '#7E685C', 3.6, .55) + l('M622 1276 C638 1284 660 1281 674 1271', '#A87A5C', 5, .7)
    return s


def foulard():
    """Un foulard de coton à pois, noué sur le dessus de la tête."""
    b = 'M320 1090 C388 1000 470 936 580 922 C680 914 766 958 830 1064 L822 1094 C756 1006 676 972 584 976 C492 984 424 1024 392 1072 C376 1094 354 1112 322 1124Z'
    s = dans(TETE, t(b, 'url(#t-foulard)', 6) + dans(b, ('M360 1110 C420 1020 500 984 590 980 C690 976 760 1010 800 1080 L800 1030 C750 976 680 950 590 954 C490 960 410 1010 370 1090Z', OMB, .5, 1), ('M400 1010 C460 956 540 930 620 932 L610 944 C540 944 470 970 420 1020Z', '#F2B48A', .4, 1)))
    s += dans(TETE, l('M340 1132 C372 1116 392 1100 408 1078 C440 1032 500 1000 586 990 C672 984 744 1016 806 1094', '#5E463A', 9, .32)) + t(TETE, 'none') + l('M470 950 C478 962 482 972 482 986 M700 944 C692 956 688 966 688 980', '#5E2418', 4.4, .6)
    g = 'M530 936 C506 900 474 868 432 862 C428 884 444 910 474 930 C494 942 514 946 530 944Z'
    d = 'M546 932 C548 890 570 850 612 834 C626 858 616 892 590 918 C576 932 560 940 546 942Z'
    s += t(g, 'url(#t-foulard)', 6) + dans(g, ('M534 950 C500 930 470 916 440 900 L440 950Z', OMB, .45, 1)) + l('M522 932 C500 906 478 888 454 880', '#5E2418', 4, .55)
    s += t(d, 'url(#t-foulard)', 6) + dans(d, ('M546 950 C570 924 596 900 622 850 L640 940Z', OMB, .45, 1)) + l('M552 930 C560 900 576 874 598 858', '#5E2418', 4, .55)
    return s + t('M516 926 C522 910 552 906 564 918 C572 932 568 950 556 958 C540 964 520 960 514 946 C512 938 513 932 516 926Z', 'url(#t-foulard)', 6) + l('M530 916 C526 930 528 944 534 956 M550 914 C554 928 552 942 546 956', '#5E2418', 4, .6)


def visage(ouverts=True):
    s = ''
    yeux = (('M474 1132 C482 1106 502 1096 528 1099 C552 1102 564 1126 568 1157 C544 1168 506 1165 487 1148Z', 523, 1131, 27, 35, 'M464 1122 C482 1097 508 1088 534 1094 C552 1100 564 1120 569 1150', 'M479 1107 L459 1099 M472 1117 L451 1115 M490 1098 L475 1085', 'M470 1134 C490 1160 544 1164 568 1140', 'M482 1148 L467 1160 M497 1156 L486 1171 M474 1138 L456 1144'),
            ('M668 1140 C668 1108 685 1092 706 1090 C727 1091 736 1106 733 1128 C730 1147 710 1157 694 1155 C680 1155 670 1151 668 1140Z', 692, 1123, 23, 32, 'M663 1130 C667 1102 687 1086 708 1086 C723 1087 733 1096 738 1108', 'M731 1099 L748 1088 M736 1108 L753 1102 M722 1090 L734 1077', 'M664 1132 C680 1152 716 1150 734 1128', 'M722 1140 L735 1151 M734 1129 L750 1134 M708 1147 L715 1161'))
    for k, (blanc, x, y, a, b, paup, cils, ferme, cf) in enumerate(yeux):
        if not ouverts:
            s += l(ferme, ENCRE, 9) + l(cf, ENCRE, 5.2)
            continue
        s += (f'<clipPath id="so-o{k}"><path d="{blanc}"/></clipPath><path d="{blanc}" fill="#FFFBF0"/><g clip-path="url(#so-o{k})"><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#4A2A16"/><ellipse cx="{x}" cy="{y + b * .42:.0f}" rx="{a * .76:.0f}" ry="{b * .48:.0f}" fill="#A8692E"/>'
              f'<ellipse cx="{x}" cy="{y - 2}" rx="{a * .58:.0f}" ry="{b * .62:.0f}" fill="#1E0E0A"/><path d="{paup}" fill="none" stroke="#6E564A" stroke-width="24" opacity=".32"/></g>'
              f'<circle cx="{x + 7}" cy="{y - 11}" r="{8.5 - k}" fill="#fff"/><circle cx="{x - 9}" cy="{y + 14}" r="3.8" fill="#fff" opacity=".75"/>' + l(paup, ENCRE, 9.5) + l(cils, ENCRE, 5.2))
        s += l(('M482 1086 C500 1072 526 1068 548 1078', 'M680 1072 C694 1066 714 1066 726 1076')[k], '#8A6E60', 3.4, .6)
    s += l('M480 1056 C500 1038 530 1036 550 1048', '#6E5446', 8, .95) + l('M676 1046 C692 1032 712 1032 728 1045', '#6E5446', 8, .95)
    s += t('M650 1183 C653 1171 670 1170 682 1172 C694 1169 703 1175 701 1187 C697 1199 687 1206 677 1206 C664 1205 652 1197 650 1183Z', '#C8707A', 4.4) + '<ellipse cx="672" cy="1180" rx="10" ry="3.6" fill="#fff" opacity=".6"/>'
    s += l('M677 1206 L674 1224 M604 1219 C620 1241 652 1245 674 1224 C686 1233 702 1232 711 1222', ENCRE, 6.6)
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#8A6A58" opacity=".7"/>' for x, y in ((590, 1194), (604, 1202), (586, 1207), (728, 1192), (738, 1200)))
    mo = 'M584 1192 C526 1178 462 1178 398 1194 M578 1204 C522 1200 462 1212 408 1238 M582 1214 C538 1222 494 1242 458 1272 M732 1190 C776 1176 828 1170 882 1178 M740 1200 C788 1194 836 1201 880 1219 M734 1210 C774 1214 814 1231 846 1258'
    return s + l(mo, '#FFF8EC', 4.4, .75) + l(mo, '#6E5446', 2.2, .85)


# ------------------------------------------------------------------ la souris
def souris():
    couche = lambda x, f='m-doux': f'<g filter="url(#{f})"><g transform="{ECH}">{x}</g></g>'
    s = [f'<defs>{tissus()}</defs><clipPath id="so-bord"><rect x="-50" y="600" width="1200" height="{BORD - 600}"/></clipPath>']

    # ---- la queue, fine et souple
    q = 'M330 1690 C220 1716 118 1676 104 1580 C94 1500 150 1446 206 1466 C250 1484 246 1540 208 1546 C184 1548 172 1528 182 1512'
    queue = l(q, ENCRE, 28) + l(q, '#C98E84', 17) + l('M310 1686 C220 1702 130 1668 114 1580 C106 1512 152 1462 200 1474', '#E8BCB0', 5, .7)
    for x, y, a in ((262, 1700, 4), (206, 1692, 20), (158, 1664, 44), (122, 1622, 66), (106, 1574, 88), (116, 1520, 112), (150, 1478, 142), (232, 1488, 220), (232, 1530, 300)):
        queue += f'<path d="M-2 -8 Q3 0 -2 8" transform="translate({x} {y}) rotate({a})" fill="none" stroke="#8E5650" stroke-width="2.6" opacity=".6"/>'

    # ---- la robe : corsage ajusté et jupe, en patchwork
    robe = 'M484 1312 C450 1328 420 1340 396 1352 L438 1480 L450 1604 C440 1640 430 1670 424 1706 H800 C784 1664 750 1640 716 1604 C746 1556 760 1500 749 1420 L734 1340 C716 1328 700 1322 684 1318Z'
    g = [[(384, 1300), (480, 1300), (580, 1300), (680, 1300), (770, 1300)], [(410, 1420), (498, 1430), (590, 1440), (676, 1430), (764, 1410)], [(430, 1514), (512, 1528), (594, 1534), (670, 1526), (766, 1504)], [(440, 1606), (520, 1626), (596, 1630), (664, 1624), (730, 1602)], [(400, 1716), (500, 1716), (600, 1716), (700, 1716), (820, 1716)]]
    corps = t(robe, ROSE) + patchwork(robe, g, ('rose', 'fleurs', 'abricot', 'fleurs-rose', 'pois', 'vichy', 'rose', 'raies', 'fleurs', 'fleurs-rose', 'raies', 'pois', 'abricot', 'fleurs', 'rose', 'vichy'),
                                      ('M440 1524 C530 1586 680 1580 766 1504 L742 1624 H430Z', OMB, .5, 1), ('M420 1640 H800 V1710 H420Z', OMB, .42, 1), ('M392 1350 C450 1400 468 1500 454 1620 H416 L376 1360Z', OMB, .5, 1), ('M508 1432 C566 1424 696 1440 726 1494 C680 1530 566 1530 508 1494Z', '#FFE6D0', .36, 1), ('M700 1330 C752 1400 766 1480 748 1560 L790 1540 V1330Z', OMB, .4, 1)) + t(robe, 'none')
    corps += l('M512 1656 C506 1674 504 1690 502 1706 M606 1664 L608 1700 M690 1650 C704 1668 712 1686 718 1704', '#5E1F28', 5, .5)
    cein = 'M438 1588 C522 1644 640 1640 722 1596 L728 1630 C640 1674 510 1676 432 1622Z'
    corps += t(cein, BRIQUE) + dans(cein, ('M430 1620 C520 1676 650 1672 730 1626 V1690 H430Z', '#4E1420', .5, 1)) + l('M446 1604 C526 1654 640 1652 716 1610', '#DE9A98', 4, .65)
    # le décolleté : le pelage crème, un liseré de dentelle
    col = 'M468 1276 L478 1330 L488 1360 L504 1388 L526 1412 L556 1429 L588 1435 L621 1430 L650 1413 L671 1388 L684 1358 L690 1330 L672 1276Z'
    corps += t(col, CREME, 2) + dans(col, ('M466 1270 H690 V1330 C630 1362 550 1358 488 1318Z', '#8E6654', .55, 1), ('M466 1276 C474 1316 482 1346 500 1370 L520 1350 C508 1326 506 1306 506 1276Z', POIL, .9, 1), ('M650 1360 C666 1370 670 1390 652 1416 L700 1410 V1340Z', '#C89A80', .5, 1))
    corps += l('M590 1396 l-8 -14 M598 1406 l10 -20 M584 1408 l-7 18', '#C09078', 3, .7)
    bordure = lisse([(478, 1330), (488, 1360), (504, 1388), (526, 1412), (556, 1429), (588, 1435), (621, 1430), (650, 1413), (671, 1388), (684, 1358), (690, 1330)], False)
    festons = [(486, 1372), (500, 1396), (519, 1418), (543, 1435), (571, 1445), (600, 1445), (628, 1437), (652, 1421), (672, 1399), (685, 1373)]
    corps += ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="#FBF0DE" stroke="{ENCRE}" stroke-width="4"/>' for x, y in festons) + l(bordure, ENCRE, 16) + l(bordure, '#F6E6CE', 8.5)
    # le ruban au cou et son petit bouton doré
    corps += l('M490 1322 C536 1348 606 1350 654 1326', ENCRE, 17) + l('M490 1322 C536 1348 606 1350 654 1326', BRIQUE, 9.5) + f'<circle cx="586" cy="1354" r="13" fill="url(#g-laiton)" stroke="{ENCRE}" stroke-width="4.4"/>' + ''.join(f'<circle cx="{586 + a}" cy="{1354 + b}" r="1.9" fill="{ENCRE}"/>' for a in (-3.4, 3.4) for b in (-3.4, 3.4))
    # le mètre ruban, posé comme une écharpe
    def metre(p, w=24):
        d = lisse(p, False)
        x = l(d, ENCRE, w + 9).replace('round"', 'butt"', 1) + l(d, '#E0B24C', w).replace('round"', 'butt"', 1)
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            n = 4
            for k in range(n):
                a, b = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
                u = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / u, (x1 - x0) / u
                e = w * (.5 if k == 0 else .22)
                x += f'<path d="M{a + nx * w * .5:.1f} {b + ny * w * .5:.1f} L{a + nx * (w * .5 - e):.1f} {b + ny * (w * .5 - e):.1f}" stroke="#5A3410" stroke-width="2.6"/>'
        return x
    m1 = [(506, 1266), (478, 1314), (456, 1372), (456, 1432), (470, 1486), (474, 1540), (466, 1590)]
    m2 = [(664, 1272), (692, 1318), (716, 1374), (722, 1430), (716, 1484), (704, 1532), (700, 1574)]
    metres = metre(m1) + metre(m2)
    for (x, y), a in ((m1[-1], 10), (m2[-1], 6)):
        metres += f'<rect x="{x - 15}" y="{y - 4}" width="30" height="13" rx="2" transform="rotate({a} {x} {y})" fill="#D8CFC4" stroke="{ENCRE}" stroke-width="4"/>'

    # ---- le bras du fond : manche, poignet, main à plat sur l'ouvrage
    md = 'M698 1324 C742 1336 764 1366 786 1420 C810 1480 842 1546 890 1594 C902 1606 908 1616 906 1626 C880 1636 858 1662 848 1700 L772 1704 C768 1664 748 1640 730 1606 C752 1560 758 1500 744 1412 C736 1382 720 1350 698 1324Z'
    gd = [[(690, 1306), (780, 1316)], [(738, 1412), (806, 1398)], [(740, 1500), (842, 1470)], [(736, 1590), (884, 1546)], [(760, 1716), (930, 1620)]]
    bras_d = t('M838 1700 C848 1662 874 1640 908 1636 L934 1650 L886 1704Z', 'url(#m-poil)', 5.5)
    bras_d += t(md, ROSE) + patchwork(md, gd, ('vichy', 'pois', 'fleurs', 'rose'), ('M700 1330 C752 1390 776 1470 764 1560 L790 1660 L760 1710 H700Z', OMB, .5, 1), ('M744 1340 C786 1390 818 1480 880 1570 L860 1580 C806 1510 770 1420 730 1350Z', '#FFE6D0', .42, 1)) + t(md, 'none')
    pdg = 'M836 1706 C848 1658 876 1626 912 1614 L920 1636 C890 1646 866 1672 858 1708Z'
    bras_d += t(pdg, '#F6E6CE', 5.5) + l('M846 1700 C858 1664 880 1638 910 1626', BRIQUE, 2.6, .8, 'stroke-dasharray="6 6"')
    main_d = ('M878 1690 C882 1666 898 1652 922 1650 C950 1645 978 1652 1000 1667 C1024 1684 1040 1700 1037 1712 C1034 1720 1025 1719 1018 1713 C1020 1727 1008 1731 995 1726 C981 1722 970 1713 959 1702 '
              'C962 1717 958 1731 945 1731 C925 1731 905 1715 892 1704 C883 1697 877 1695 878 1690Z')
    bras_d2 = f'<ellipse cx="962" cy="1726" rx="82" ry="11" fill="#1A0A06" opacity=".38" filter="url(#m-fondu)"/>' + t(main_d, 'url(#m-peau)') + l('M957 1703 C949 1691 940 1684 929 1680 M1018 1713 C1011 1697 1000 1684 986 1676 M995 1726 C990 1711 981 1700 969 1692', '#7A3E38', 4.4) + l('M902 1664 C924 1657 948 1657 970 1664', '#F6D2C6', 5, .7)

    # ---- l'ouvrage : un carré de patchwork en cours de couture
    ouv = 'M560 1716 C620 1690 700 1700 770 1688 C830 1680 890 1688 936 1704 C952 1724 938 1748 900 1754 C820 1768 700 1772 616 1762 C566 1756 540 1734 560 1716Z'
    ouvrage = f'<ellipse cx="750" cy="1756" rx="200" ry="13" fill="#1A0A06" opacity=".4" filter="url(#m-fondu)"/>' + t(ouv, CREME) + patchwork(ouv, [[(530, 1670), (660, 1674), (780, 1668), (960, 1676)], [(530, 1728), (656, 1732), (786, 1726), (960, 1722)], [(530, 1790), (650, 1790), (790, 1790), (960, 1790)]], ('fleurs', 'abricot', 'vichy', 'fleurs-rose', 'raies', 'rose'),
                                                                                                     ('M540 1744 C640 1770 820 1772 950 1738 V1800 H540Z', OMB, .42, 1), ('M640 1700 C700 1694 760 1696 800 1690 C780 1716 700 1722 640 1716Z', '#FFFFFF', .3, 1)) + t(ouv, 'none')
    ouvrage += l('M690 1706 C700 1722 698 1740 688 1754 M846 1692 C856 1710 856 1732 846 1752', '#6E2A2C', 4, .4)

    # ---- le bras de devant, accoudé, la main qui tient l'aiguille
    mg = 'M398 1344 C350 1376 304 1444 280 1524 C260 1586 250 1634 262 1676 C276 1724 328 1756 386 1766 L456 1650 C446 1618 452 1588 462 1556 C474 1500 470 1420 442 1374 C430 1356 414 1344 398 1344Z'
    gg = [[(372, 1330), (430, 1330), (490, 1346)], [(300, 1428), (392, 1432), (490, 1430)], [(248, 1536), (368, 1540), (486, 1530)], [(226, 1640), (350, 1628), (476, 1604)], [(270, 1790), (400, 1730), (470, 1640)]]
    ppg = 'M376 1770 C392 1722 420 1672 452 1638 L476 1650 C446 1686 422 1728 410 1772Z'
    bras_g = f'<ellipse cx="380" cy="1764" rx="130" ry="15" fill="#1A0A06" opacity=".45" filter="url(#m-fondu)"/>'
    poignet = 'M396 1762 L462 1650 C486 1640 508 1640 526 1646 L510 1730 C480 1752 436 1768 396 1762Z'
    bras_g += t(poignet, 'url(#m-poil)') + dans(poignet, ('M390 1770 C440 1764 490 1744 520 1720 V1780 H390Z', '#5E4A42', .5, 1))
    bras_g += t(mg, ROSE) + patchwork(mg, gg, ('fleurs-rose', 'fleurs', 'raies', 'pois', 'rose', 'vichy', 'fleurs', 'abricot'), ('M424 1350 C456 1400 466 1500 448 1610 L500 1600 V1340Z', OMB, .5, 1), ('M236 1580 C270 1660 300 1720 400 1780 H236Z', OMB, .5, 1), ('M290 1560 C340 1576 420 1576 462 1600 L470 1550 L320 1520Z', OMB, .3, 1),
                                                ('M396 1356 C356 1400 312 1480 290 1560 L322 1556 C344 1480 384 1410 424 1376Z', '#FFE6D0', .42, 1)) + t(mg, 'none')
    bras_g += l('M452 1578 C420 1580 388 1588 358 1602 M446 1598 C424 1604 406 1612 390 1624 M426 1366 C420 1384 412 1398 402 1410', '#5E1F28', 5, .55)
    bras_g += t(ppg, '#F6E6CE', 5.5) + l('M392 1764 C406 1722 432 1678 462 1648', BRIQUE, 2.6, .8, 'stroke-dasharray="6 6"')
    # la main, l'aiguille et son fil
    main_g = ('M494 1730 C486 1696 496 1664 520 1650 C544 1634 576 1624 604 1622 C626 1618 648 1620 653 1630 C656 1640 646 1646 634 1648 C650 1650 654 1662 644 1669 C636 1674 626 1674 618 1673 '
              'C628 1680 626 1692 614 1696 C606 1699 596 1698 590 1696 C592 1706 584 1714 572 1715 C548 1722 520 1732 504 1738Z')
    fil = 'M612 1654 C640 1690 664 1650 700 1664 C730 1676 716 1704 742 1712'
    main = l(fil, '#7A2E2A', 4.6, .5) + l(fil, '#D2604E', 3) + t(main_g, 'url(#m-peau)') + dans(main_g, ('M490 1740 C540 1730 590 1716 620 1690 V1760 H490Z', '#8E4A44', .45, 1)) + l('M634 1648 C618 1648 602 1652 590 1658 M618 1673 C604 1672 592 1676 582 1682 M590 1696 C580 1695 570 1698 562 1704', '#7A3E38', 4.4)
    main += l('M604 1654 L706 1540', ENCRE, 8) + l('M604 1654 L706 1540', '#E6E2E8', 4.2) + l('M690 1558 L704 1542', '#FFFFFF', 3)
    main += t('M542 1650 C558 1618 592 1598 624 1599 C640 1601 641 1615 628 1620 C608 1626 590 1638 578 1656 C566 1670 540 1668 542 1650Z', 'url(#m-peau)', 5.5) + l('M560 1640 C574 1622 594 1612 614 1608', '#F6D2C6', 5, .7)
    # ---- la tête : les oreilles rondes, une perle à l'oreille
    og, od = oreille(398, 890, 124, 128, -20, 1), oreille(748, 878, 98, 117, 16, -1)
    tuf = lambda x, y, sg, k=1: ''.join(f'<path d="M{x - 9 * sg * k:.0f} {y} Q{x + (a * .4) * sg * k:.0f} {y + b * .5 * k:.0f} {x + a * sg * k:.0f} {y + b * k:.0f} Q{x + (a * .4 + 12) * sg * k:.0f} {y + b * .4 * k:.0f} {x + 14 * sg * k:.0f} {y + 2}Z" fill="{CREME}" stroke="#B98A7A" stroke-width="2.2" stroke-linejoin="round"/>' for a, b in ((-58, -44), (-40, -72), (-14, -86), (10, -70)))
    perle = f'<circle cx="304" cy="972" r="15" fill="none" stroke="{ENCRE}" stroke-width="9"/><circle cx="304" cy="972" r="15" fill="none" stroke="#E0B24C" stroke-width="4.4"/><circle cx="301" cy="994" r="9.5" fill="#F8EEDF" stroke="{ENCRE}" stroke-width="3.6"/><circle cx="298" cy="991" r="2.8" fill="#fff"/>'
    s += [couche(f'<g clip-path="url(#so-bord)">{queue}{corps}{metres}</g>'), couche(bras_d), couche(ouvrage + bras_d2), couche(bras_g + main),
          couche(f'<g transform="{INCLINE}">{od}{tuf(706, 966, -1, .8)}{og}{tuf(446, 990, 1)}{perle}{tete()}{foulard()}</g>'), f'<g transform="{ECH}"><g transform="{INCLINE}">{visage()}</g></g>']
    return ''.join(s)


def paupieres():
    """Les yeux fermés, posés un instant par-dessus : le même visage, découpé autour des yeux."""
    trous = '<ellipse cx="512" cy="1121" rx="78" ry="58"/><ellipse cx="708" cy="1112" rx="60" ry="55"/>'
    return (f'<defs>{tissus()}</defs><mask id="so-m" maskUnits="userSpaceOnUse" x="0" y="0" width="{LM}" height="{HM}"><g transform="{ECH}"><g transform="{INCLINE}" fill="#fff" filter="url(#m-flou)">{trous}</g></g></mask>'
            f'<g mask="url(#so-m)"><g filter="url(#m-doux)"><g transform="{ECH}"><g transform="{INCLINE}">{tete()}{foulard()}</g></g></g><g transform="{ECH}"><g transform="{INCLINE}">{visage(False)}</g></g></g>')


def degrades(relief, lin):
    """Les dégradés et les matières propres à la souris."""
    return (relief('m-doux', 235, .5, 1.6, .05, '.09', 2.4, .5, graine=7, el=56)
            + '<filter id="m-fondu" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9"/></filter><filter id="m-flou"><feGaussianBlur stdDeviation="3"/></filter>'
            + '<radialGradient id="m-oreille" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#E9B9AA"/><stop offset=".55" stop-color="#D59A90"/><stop offset="1" stop-color="#A9675F"/></radialGradient>'
            + '<linearGradient id="m-poil" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#CDBBAD"/><stop offset=".5" stop-color="#B9A496"/><stop offset="1" stop-color="#947E71"/></linearGradient>'
            + '<radialGradient id="m-tete" cx=".55" cy=".45" r=".7"><stop offset="0" stop-color="#CBB9AB"/><stop offset=".6" stop-color="#B7A294"/><stop offset="1" stop-color="#937C6F"/></radialGradient>'
            + lin('m-peau', ((0, '#E6B3A6'), (1, '#C07F76')), .3, 1))
