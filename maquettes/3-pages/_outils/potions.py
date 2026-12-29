"""Proposition 3, suite : 4 onglets « Concours · Potions · Mon manoir · Mon village ».

- p3-concours.html : l'ancien « Aujourd'hui » centré sur le concours (la bourse et la potion partent
  dans la salle des potions).
- p3-potions.html : la salle des potions, une pièce illustrée avec la cheminée, la chouette et sa bourse,
  le chaudron et les étagères de potions ; en dessous, la potion du jour et ses 4 ingrédients.
Appelé par generer.py : potions.construire(globals()).
"""
import re

ENCRE = '#3A2620'
T = f'stroke="{ENCRE}" stroke-width="1.6" stroke-linejoin="round"'
T2 = f'stroke="{ENCRE}" stroke-width="2.2" stroke-linejoin="round"'
M = '../../stickers-iso/manoir/'

ICO_POTION = (f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M16 5 H24 V13 Q33 17 33 26 Q33 36 20 36 Q7 36 7 26 Q7 17 16 13Z" fill="#B58AD6" {T2}/>'
              f'<path d="M9.5 25 Q20 21 30.5 25 Q31 34 20 34 Q9 34 9.5 25Z" fill="#7FD1A3"/><rect x="14.5" y="3" width="11" height="5" rx="1.5" fill="#C99A64" {T}/>'
              f'<circle cx="16" cy="28" r="2" fill="#fff" opacity=".7"/><circle cx="23" cy="25" r="1.3" fill="#fff" opacity=".7"/></svg>')


def onglets_4(actif, ICO):
    """Barre du bas à 4 onglets."""
    def o(cle, ico, href, nom, aria=''):
        cur = ' aria-current="page"' if cle == actif else ''
        a = f' aria-label="{aria}"' if aria else ''
        return f'<a class="onglet" href="{href}"{cur}{a}><span class="onglet-ico">{ico}</span>{nom}</a>'
    return f'''<nav class="onglets" aria-label="Pages du jeu"><div class="onglets-rang onglets-4">
  {o('concours', ICO['aujourdhui'], 'p3-concours.html', 'Concours')}
  {o('potions', ICO_POTION, 'p3-potions.html', 'Potions', 'Salle des potions')}
  {o('manoir', ICO['manoir'], 'p3-manoir.html', 'Mon manoir')}
  {o('village', ICO['village'], 'p3-village.html', 'Mon village')}
</div></nav>'''


def remplacer_onglets(html, actif, ICO):
    i = html.index('<nav class="onglets"'); j = html.index('</nav>', i) + len('</nav>')
    return html[:i] + onglets_4(actif, ICO) + html[j:]


# ------------------------------------------------------------------ la salle des potions
def salle_svg(S):
    """La salle des potions, d'après l'image d'inspiration : plafond à poutres, murs de pierre,
    fenêtre en arc aux rideaux rouges (la chouette sur l'appui), étagères de potions dans l'angle,
    long plan de travail à tiroirs, grande cheminée de pierre où le chaudron pend au-dessus du feu,
    plancher et tapis rond tressé."""
    import random
    rnd = random.Random(5)
    # murs : grosses pierres violet-gris
    pierres = []
    y = 70
    while y < 600:
        h = rnd.choice((18, 20, 22))
        x = -rnd.randint(0, 30)
        while x < 400:
            w = rnd.randint(26, 46)
            c = rnd.choice(('#5E4E70', '#56466A', '#665676', '#504262', '#5A4A6C'))
            pierres.append(f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" rx="3" fill="{c}"/>')
            x += w
        y += h
    murs = '<rect x="-200" y="-200" width="790" height="1100" fill="#3A2E4A"/>' + ''.join(pierres)
    # plafond en planches et poutres
    plafond = ('<polygon points="-200,-200 590,-200 590,64 -200,82" fill="#5A3A28"/>'
               + ''.join(f'<path d="M{x} -10 L{x - 30} 80" stroke="#4A2E1E" stroke-width="1.4"/>' for x in range(-20, 440, 24))
               + f'<polygon points="-200,70 590,52 590,70 -200,92" fill="#6E4428" {T}/>'
               + f'<polygon points="150,-10 186,-10 236,60 198,64" fill="#6E4428" {T}/>'
               + '<polygon points="-200,92 590,70 590,78 -200,100" fill="#000" opacity=".25"/>')
    etoiles = ''.join(f'<circle cx="{58 + (i * 37) % 100}" cy="{170 + (i * 53) % 170}" r="{.9 + (i % 3) * .4:.1f}" fill="#FFF8EF" opacity=".9"/>' for i in range(16))
    fenetre = (f'<path d="M36 412 V214 Q36 136 105 136 Q174 136 174 214 V412Z" fill="#8E7E8E" {T}/>'
               + ''.join(f'<path d="M{105 + 76 * __import__("math").cos(a):.1f} {214 - 80 * __import__("math").sin(a):.1f} L{105 + 66 * __import__("math").cos(a):.1f} {214 - 70 * __import__("math").sin(a):.1f}" stroke="#5E4E60" stroke-width="1.2"/>' for a in [k * 3.1416 / 8 for k in range(1, 8)])
               + '<clipPath id="sp-vitre"><path d="M48 404 V218 Q48 148 105 148 Q162 148 162 218 V404Z"/></clipPath>'
               + '<g clip-path="url(#sp-vitre)"><rect x="40" y="140" width="130" height="270" fill="url(#sp-ciel)"/>'
               + etoiles + '<circle cx="80" cy="200" r="15" fill="#FFF1C4"/><circle cx="87" cy="195" r="13.5" fill="#2E2266"/>'
               + ''.join(f'<path d="M{x} 404 l{w} -{h} l{w} {h}Z" fill="#1C2A3A"/>' for x, w, h in ((44, 12, 46), (64, 10, 36), (124, 13, 52), (146, 10, 40)))
               + '<rect x="40" y="380" width="130" height="30" fill="#1C2A3A"/></g>'
               + f'<path d="M48 404 V218 Q48 148 105 148 Q162 148 162 218 V404Z" fill="none" stroke="#6E4428" stroke-width="6"/>'
               + f'<path d="M48 404 V218 Q48 148 105 148 Q162 148 162 218 V404Z" fill="none" stroke="{ENCRE}" stroke-width="1.2"/>'
               + '<path d="M105 150 V404 M48 266 H162 M48 336 H162" stroke="#6E4428" stroke-width="4"/>'
               + '<path d="M58 216 Q62 176 86 160" stroke="#fff" stroke-width="3" fill="none" opacity=".22" stroke-linecap="round"/>'
               + f'<rect x="30" y="402" width="152" height="12" rx="2" fill="#8A5A3A" {T2}/><rect x="34" y="414" width="144" height="5" fill="#000" opacity=".25"/>')
    def rideau(x0, x1, sens):
        plis = ''.join(f'<path d="M{x0 + (x1 - x0) * f:.1f} 108 Q{x0 + (x1 - x0) * f + sens * 4:.1f} 220 {x0 + (x1 - x0) * f * .55 + (x1 if sens < 0 else x0) * .45 - (x0 if sens < 0 else 0) * 0:.1f} 300" stroke="#6A2436" stroke-width="1.6" fill="none"/>' for f in (.25, .5, .75))
        return (f'<path d="M{x0} 104 H{x1} Q{x1 - sens * 2} 220 {(x0 + x1) / 2 + sens * 10:.1f} 300 Q{x1 + sens * 4} 380 {x1 + sens * 6} 440 H{x0 - sens * 2} Q{x0} 360 {x0} 104Z" fill="#9E2E3E" {T}/>'
                + plis + f'<path d="M{(x0 + x1) / 2 - 10:.1f} 300 Q{(x0 + x1) / 2 + sens * 8:.1f} 306 {(x0 + x1) / 2 + 12:.1f} 300" stroke="#6A2436" stroke-width="4" fill="none"/>')
    rideaux = (f'<path d="M12 100 H196" stroke="#6E4428" stroke-width="5" stroke-linecap="round"/><circle cx="12" cy="100" r="5" fill="#C9A04A" {T}/><circle cx="196" cy="100" r="5" fill="#C9A04A" {T}/>'
               + ''.join(f'<circle cx="{x}" cy="101" r="3" fill="none" stroke="#C9A04A" stroke-width="1.4"/>' for x in (24, 36, 48, 168, 180, 190))
               + rideau(18, 52, 1) + rideau(160, 194, -1))
    def fiole(x, y, nom, w=24):
        return f'<image href="{M}potions/{nom}.svg" x="{x}" y="{y}" width="{w}" height="{w * 1.3:.0f}"/>'
    def bouteille(x, y, c, h=26, forme=0):
        if forme == 0:
            corps = f'<path d="M{x - 3} {y - h + 8} V{y - h + 14} Q{x - 9} {y - 10} {x - 9} {y - 5} Q{x - 9} {y} {x} {y} Q{x + 9} {y} {x + 9} {y - 5} Q{x + 9} {y - 10} {x + 3} {y - h + 14} V{y - h + 8}Z" fill="{c}" {T}/>'
        else:
            corps = f'<rect x="{x - 6}" y="{y - h + 10}" width="12" height="{h - 10}" rx="3" fill="{c}" {T}/><rect x="{x - 2.5}" y="{y - h + 5}" width="5" height="6" fill="{c}" {T}/>'
        return (corps + f'<rect x="{x - 2.5}" y="{y - h + 3}" width="5" height="5" rx="1" fill="#C99A64" {T}/>'
                f'<ellipse cx="{x - 3}" cy="{y - 8}" rx="1.6" ry="3" fill="#fff" opacity=".5"/>')
    def bouquet(x, y, c='#6E9A62'):
        return (f'<path d="M{x} {y} V{y + 6}" stroke="#8A6A40" stroke-width="1.2"/>'
                f'<path d="M{x - 7} {y + 6} Q{x} {y + 40} {x + 7} {y + 6}Z" fill="{c}" stroke="{ENCRE}" stroke-width=".8"/>'
                f'<path d="M{x} {y + 8} V{y + 34} M{x - 3} {y + 12} L{x - 5} {y + 26} M{x + 3} {y + 12} L{x + 5} {y + 26}" stroke="#3E6A3A" stroke-width=".8"/>')
    def planche(y):
        return (f'<rect x="196" y="{y}" width="104" height="8" rx="2" fill="#8A5A3A" {T}/>'
                f'<path d="M204 {y + 8} q0 14 12 14 M292 {y + 8} q0 14 -12 14" stroke="#6E4428" stroke-width="4" fill="none"/>')
    etageres = (planche(176) + planche(248) + planche(320)
                + fiole(198, 142, 'fiole-1-rond') + fiole(224, 142, 'fiole-2-haut') + fiole(250, 142, 'fiole-3-fiole') + fiole(274, 142, 'fiole-vide')
                + fiole(204, 214, 'fiole-vide') + fiole(232, 214, 'fiole-vide') + fiole(260, 214, 'fiole-vide')
                + bouteille(212, 320, '#3E7C59', 26, 1) + bouteille(232, 320, '#C8693E', 22) + bouteille(256, 320, '#E6E0D0', 28, 1) + bouteille(280, 320, '#9E3346', 24)
                + f'<path d="M286 248 h14 v-7 h-14Z M288 241 h12 v-6 h-12Z" fill="#F4E8D0" {T}/>'
                + bouquet(206, 184) + bouquet(284, 256, '#8FAE6A') + bouquet(262, 184, '#B58AD6')
                + f'<rect x="216" y="114" width="60" height="15" rx="3" fill="#A86E44" {T}/><text x="246" y="125" text-anchor="middle" class="sp-plaque">Étagère 3/7</text>')
    # plan de travail
    etabli = (f'<rect x="-30" y="452" width="268" height="14" rx="2" fill="#B07A48" {T2}/>'
              f'<rect x="-24" y="466" width="256" height="124" fill="#8A5A34" {T}/>'
              + ''.join(f'<rect x="{x}" y="472" width="64" height="24" rx="2" fill="#9A6A40" {T}/><path d="M{x + 24} 484 h16" stroke="#C9A04A" stroke-width="3" stroke-linecap="round"/>' for x in (-16, 54, 124))
              + f'<rect x="194" y="472" width="32" height="112" rx="2" fill="#9A6A40" {T}/><circle cx="200" cy="530" r="2.4" fill="#C9A04A"/>'
              + f'<rect x="-16" y="502" width="64" height="82" rx="2" fill="#9A6A40" {T}/><circle cx="40" cy="540" r="2.4" fill="#C9A04A"/>'
              + f'<rect x="54" y="502" width="134" height="82" fill="#5A3A22" {T}/><path d="M54 548 H188" stroke="#8A5A34" stroke-width="4"/>'
              + bouteille(74, 546, '#9E3346', 22, 1) + bouteille(92, 546, '#3E7C59', 20, 1)
              + f'<rect x="112" y="526" width="40" height="20" fill="#C99A64" {T}/><path d="M118 526 l6 -12 M128 526 l2 -14 M138 526 l-2 -12" stroke="#8A6A40" stroke-width="2.4"/>'
              + f'<rect x="60" y="566" width="20" height="18" rx="4" fill="#E9C48A" fill-opacity=".7" {T}/><rect x="84" y="568" width="16" height="16" rx="4" fill="#8FAE6A" fill-opacity=".7" {T}/>'
              # objets sur le plan de travail
              + f'<rect x="-4" y="426" width="34" height="26" fill="#8A5A34" {T}/>' + ''.join(f'<rect x="{x}" y="414" width="5" height="30" rx="2.5" fill="#E9E0F0" stroke="{ENCRE}" stroke-width=".8"/><rect x="{x}" y="432" width="5" height="12" rx="2.5" fill="{c}"/>' for x, c in ((2, '#E58CA0'), (12, '#7FB0E0'), (22, '#7FD1A3')))
              + f'<path d="M74 452 L100 444 L126 452 L126 440 L100 432 L74 440Z" fill="#FFF8EF" {T}/><path d="M100 432 V444" stroke="{ENCRE}" stroke-width=".8"/>'
              + f'<path d="M80 442 h12 M80 446 h11 M106 440 h12 M106 444 h11" stroke="#B0A090" stroke-width=".8"/>'
              + f'<ellipse cx="134" cy="452" rx="6" ry="2.5" fill="#C9A04A" {T}/>'
              + f'<rect x="146" y="380" width="40" height="72" fill="#8A5A34" {T}/>' + ''.join(f'<rect x="150" y="{y}" width="32" height="2" fill="#5A3A22"/>' for y in (398, 416, 434))
              + ''.join(bouteille(x, y, c, 12, 1) for x, y in ((156, 396), (166, 396), (176, 396), (156, 414), (166, 414), (176, 414), (156, 432), (166, 432), (176, 432)) for c in [rnd.choice(('#E58CA0', '#7FD1A3', '#E6B85C', '#B58AD6'))])
              + f'<path d="M192 452 Q194 436 208 436 Q222 436 224 452Z" fill="#B8ACA4" {T}/><path d="M212 440 L226 420" stroke="#A89C94" stroke-width="5" stroke-linecap="round"/>'
              # ustensiles accrochés au mur
              + f'<rect x="196" y="362" width="44" height="7" rx="2" fill="#6E4428" {T}/>'
              + f'<path d="M204 369 V396" stroke="#8A8A94" stroke-width="2"/><ellipse cx="204" cy="400" rx="4" ry="6" fill="#8A8A94" {T}/>'
              + f'<path d="M218 369 V404" stroke="#8A5A3A" stroke-width="2.4"/><ellipse cx="218" cy="408" rx="4.5" ry="7" fill="#A86E44" {T}/>'
              + bouquet(232, 369, '#6E9A62'))
    # cheminée
    pierres_ch = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="4" fill="{c}" {T}/>' for (x, y, w, c) in
                         [(x0 + (12 if (r % 2) else 0) + k * 30, 30 + r * 19, 28, rnd.choice(('#A8A0A8', '#9A929A', '#B4ACB4', '#8E868E'))) for r in range(14) for k in range(4) for x0 in [306 - r * 3 if r > 8 else 306] if x0 + (12 if r % 2 else 0) + k * 30 < 392])
    cheminee = (f'<polygon points="300,20 390,20 390,300 248,300 300,170" fill="#8E868E" {T2}/>'
                + f'<clipPath id="sp-hotte"><polygon points="300,20 390,20 390,300 248,300 300,170"/></clipPath><g clip-path="url(#sp-hotte)">{pierres_ch}'
                + ''.join(f'<rect x="{248 + k * 29 + (14 if r % 2 else 0)}" y="{208 + r * 20}" width="27" height="18" rx="4" fill="{rnd.choice(("#A8A0A8", "#9A929A", "#B4ACB4"))}" {T}/>' for r in range(5) for k in range(6)) + '</g>'
                + f'<rect x="236" y="300" width="160" height="16" rx="2" fill="#8A5A3A" {T2}/><path d="M246 316 q0 18 14 18 M384 316 q0 18 -14 18" stroke="#6E4428" stroke-width="5" fill="none"/>'
                + f'<rect x="250" y="316" width="146" height="262" fill="#9A929A" {T2}/>'
                + ''.join(f'<rect x="{250 + k * 30 + (15 if r % 2 else 0)}" y="{318 + r * 22}" width="28" height="20" rx="4" fill="{rnd.choice(("#A8A0A8", "#9A929A", "#B4ACB4", "#8E868E"))}" {T}/>' for r in range(12) for k in range(5))
                + f'<path d="M262 578 V430 Q262 366 324 366 Q386 366 386 430 V578Z" fill="#B4ACB4" {T2}/>'
                + f'<path d="M272 578 V436 Q272 378 324 378 Q376 378 376 436 V578Z" fill="#1B0F14" {T2}/>'
                + '<ellipse cx="324" cy="560" rx="56" ry="40" fill="url(#sp-braise)"/>'
                + f'<path d="M376 432 H340 V444" stroke="#2A2A3A" stroke-width="3" fill="none"/><path d="M370 432 l6 -6" stroke="#2A2A3A" stroke-width="2"/>'
                + f'<path d="M296 562 L352 552 M300 552 L350 562" stroke="#5A3520" stroke-width="7" stroke-linecap="round"/>'
                + '<path d="M300 560 Q296 540 308 528 Q308 542 316 542 Q314 526 326 512 Q328 530 336 534 Q340 524 346 522 Q346 540 352 548 Q356 540 358 544 Q358 556 352 560Z" fill="#F08A3A"/>'
                + '<path d="M310 560 Q308 546 316 540 Q318 548 324 548 Q324 536 332 530 Q334 544 340 548 Q344 544 346 548 Q346 556 342 560Z" fill="#FFC85A"/>'
                + f'<polygon points="236,578 396,578 396,596 226,596" fill="#A8A0A8" {T}/><path d="M236 578 H396" stroke="#C8C0C8" stroke-width="2"/>'
                # sur le manteau : bougies, sablier, potions
                + f'<rect x="242" y="268" width="9" height="32" fill="#FFF8EF" {T}/><path d="M246.5 268 q-3.5 -7 0 -12 q3.5 5 0 12" fill="#FFC85A"/><path d="M242 280 q2 6 0 10" stroke="#FFF8EF" stroke-width="3"/>'
                + f'<rect x="378" y="272" width="9" height="28" fill="#FFF8EF" {T}/><path d="M382.5 272 q-3.5 -7 0 -12 q3.5 5 0 12" fill="#FFC85A"/>'
                + f'<rect x="262" y="266" width="20" height="4" fill="#8A5A3A" {T}/><rect x="262" y="296" width="20" height="4" fill="#8A5A3A" {T}/><path d="M265 270 L279 296 M279 270 L265 296" stroke="#E9D8B0" stroke-width="1.6"/><path d="M266 270 Q272 283 278 270Z M266 296 Q272 286 278 296Z" fill="#E6B85C"/>'
                + bouteille(306, 300, '#9A5AC8', 28) + bouteille(352, 300, '#5AC87A', 30)
                + '<circle cx="246" cy="262" r="16" fill="url(#sp-bougie)"/><circle cx="382" cy="266" r="16" fill="url(#sp-bougie)"/>')
    sol = ('<rect x="-200" y="590" width="790" height="300" fill="url(#sp-sol)"/>'
           + ''.join(f'<path d="M{195 + (x - 195) * .25:.0f} 590 L{x} 700" stroke="#4A2E1E" stroke-width="1.2"/>' for x in range(-260, 660, 46))
           + ''.join(f'<path d="M-200 {y} H590" stroke="#4A2E1E" stroke-width="1" opacity=".5"/>' for y in (612, 640, 672))
           + '<path d="M-200 590 H590" stroke="#2A1A14" stroke-width="3"/>'
           + ''.join(f'<ellipse cx="214" cy="642" rx="{110 - k * 10}" ry="{30 - k * 2.8:.1f}" fill="{("#8E2A3A", "#9E3346", "#86283A")[k % 3]}" stroke="#5E1A26" stroke-width="1.2"/>' for k in range(10))
           + f'<path d="M-10 640 Q-14 600 4 594 H30 Q46 600 42 640 Q40 662 16 662 Q-8 662 -10 640Z" fill="#9A7A5A" {T}/><path d="M24 598 L40 568" stroke="#6E4428" stroke-width="4" stroke-linecap="round"/>')
    return f"""<svg class="salle-dessin" viewBox="0 0 390 693" preserveAspectRatio="xMidYMax meet">
  <defs>
    <radialGradient id="sp-feu" cx=".83" cy=".8" r=".55"><stop offset="0" stop-color="#FFB45A" stop-opacity=".45"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
    <radialGradient id="sp-braise" cx=".5" cy=".6" r=".5"><stop offset="0" stop-color="#FF9A3A" stop-opacity=".75"/><stop offset="1" stop-color="#FF9A3A" stop-opacity="0"/></radialGradient>
    <radialGradient id="sp-bougie"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".6"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
    <radialGradient id="sp-lune" cx=".27" cy=".42" r=".38"><stop offset="0" stop-color="#B8C8F0" stop-opacity=".22"/><stop offset="1" stop-color="#B8C8F0" stop-opacity="0"/></radialGradient>
    <linearGradient id="sp-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2450"/><stop offset="1" stop-color="#3A4A7A"/></linearGradient>
    <linearGradient id="sp-sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3A26"/><stop offset="1" stop-color="#7A5034"/></linearGradient>
  </defs>
  {murs}
  <polygon points="190,92 200,90 200,600 190,600" fill="#000" opacity=".18"/>
  {plafond}
  {fenetre}
  {rideaux}
  {etageres}
  {cheminee}
  {sol}
  {etabli}
  <rect x="-200" y="-200" width="790" height="1100" fill="url(#sp-lune)"/>
  <rect x="-200" y="-200" width="790" height="1100" fill="url(#sp-feu)"/>

  <!-- éléments à toucher -->
  <a class="sp-zone" href="#" data-ouvrir-bourse role="button" aria-label="Ouvrir la bourse de la chouette : 300 pièces">
    <image class="chouette-oiseau" href="{M}accueil/chouette.svg" x="56" y="296" width="98" height="108"/>
  </a>
  <a class="sp-zone" href="#" data-demo="Le chaudron : verse tes 7 potions pour faire un vœu et recevoir un nouvel objet (3/7)." role="button" aria-label="Le chaudron">
    <image href="{M}potions/chaudron.svg" x="286" y="436" width="80" height="80"/>
    <rect x="282" y="600" width="88" height="17" rx="8.5" fill="#1B1030" fill-opacity=".85" stroke="#E6B85C" stroke-width=".8"/>
    <text x="326" y="612" text-anchor="middle" class="sp-plaque" style="font-size:9.5px">7 potions = 1 vœu</text>
  </a>
  <a class="sp-zone" href="#" data-demo="La potion du jour (0/4) : ouvrir la bourse, voter au conseil, proposer une idée, voter au concours d’hier." role="button" aria-label="Potion du jour">
    <image class="potion-flacon" href="{S}potion-0.svg" x="34" y="400" width="40" height="50"/>
    <rect x="24" y="382" width="60" height="16" rx="8" fill="#C0394F" stroke="{ENCRE}" stroke-width="1"/>
    <text x="54" y="393.5" text-anchor="middle" class="sp-plaque" style="font-size:9.5px">Potion <tspan class="potion-compte">0 / 4</tspan></text>
  </a>
</svg>"""


def construire(g):
    img, S, ICO, page, ICI = g['img'], g['S'], g['ICO'], g['page'], g['ICI']

    # ---- la salle des potions
    ingredients = [
        ('bourse', 'Ouvrir la bourse du matin', 'pièce d’or · la chouette t’attend', 'Touche la chouette sur la cheminée.'),
        ('conseil', 'Voter au conseil', 'plume · classe tes 3 favoris', 'Ouvre le conseil (onglet Concours).'),
        ('idee', 'Proposer une idée', 'pétale · thème, couleur, objet', 'Ouvre le formulaire « Proposer une idée ».'),
        ('duels', 'Voter au concours d’hier', 'cristal · 0/5 duels', 'Ouvre les duels (onglet Concours).'),
    ]
    lignes = ''.join(
        f'<li class="ingredient pt-ligne" data-ingredient="{c}"><img src="{S}ingredient-{c}-vide.svg" alt="">'
        f'<span class="pt-txt"><b>{t}</b><small>{st}</small></span>'
        f'<button class="btn-or pt-btn" type="button" data-demo="{d}">J’y vais</button><span class="pt-ok" aria-label="fait">✓</span></li>'
        for c, t, st, d in ingredients)
    c = f"""<h1 class="sr">Salle des potions</h1>
<section class="salle e-chouette attend" aria-label="La salle des potions">
  {salle_svg(S)}
  <p class="sp-bulle etat-attend">Ta bourse t’attend&nbsp;! <b>300 🪙</b></p>
  <p class="sp-bulle etat-fait" hidden>Bourse récoltée · à demain&nbsp;!</p>
</section>"""
    page('p3-potions.html', 'Salle des potions', 'potions', c)
    h = (ICI / 'p3-potions.html').read_text(encoding='utf-8')
    h = remplacer_onglets(h, 'potions', ICO).replace('<body>', '<body class="ecran-unique page-potions">').replace('href="boutique.html"', 'href="p3-village.html"')
    (ICI / 'p3-potions.html').write_text(h, encoding='utf-8')

    # ---- le concours (l'ancien « Aujourd'hui », sans la bourse ni la potion)
    src = (ICI / 'aujourdhui-ecran.html').read_text(encoding='utf-8')
    debut = src.index('<section class="carte e-atelier"')
    fin = src.index('</nav>', src.index('<nav class="e-raccourcis"')) + len('</nav>')
    corps = src[debut:fin]
    corps = re.sub(r'<a class="e-raccourci" href="#" data-demo="Ouvre l’étagère des potions[^"]*">.*?</a>',
                   f'<a class="e-raccourci" href="#" data-demo="Les règles du concours : un thème vit 3 jours (on choisit, on décore, on vote).">'
                   f'<span class="e-raccourci-ico">{img(S + "coupe.svg")}</span>Règles</a>', corps, flags=re.S)
    frise = """<ol class="cc-frise" aria-label="Un thème vit trois jours">
  <li><a href="#e-t-hier"><small>Hier</small><b>On vote</b><span>Château</span></a></li>
  <li class="actif"><a href="#e-t-atelier" aria-current="step"><small>Aujourd’hui</small><b>On décore</b><span>Soirée cinéma</span></a></li>
  <li><a href="#e-t-demain"><small>Demain</small><b>On choisit</b><span>?</span></a></li>
</ol>"""
    c = f'<h1 class="sr">Concours</h1>\n{frise}\n{corps}'
    page('p3-concours.html', 'Concours', 'concours', c)
    h = (ICI / 'p3-concours.html').read_text(encoding='utf-8')
    h = remplacer_onglets(h, 'concours', ICO).replace('<body>', '<body class="ecran-unique page-concours">')
    h = h.replace('href="boutique.html"', 'href="p3-village.html"').replace('(Boutique)', '(Mon village · le Brocanteur)')
    (ICI / 'p3-concours.html').write_text(h, encoding='utf-8')

    # ---- les autres pages de la proposition 3 passent à 4 onglets
    for f, actif in (('p3-manoir.html', 'manoir'), ('p3-village.html', 'village')):
        h = (ICI / f).read_text(encoding='utf-8')
        (ICI / f).write_text(remplacer_onglets(h, actif, ICO), encoding='utf-8')
    vieux = ICI / 'p3-atelier.html'
    if vieux.exists():
        vieux.unlink()
