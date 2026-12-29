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
    """La pièce, de gauche à droite : la fenêtre en arc aux rideaux rouges avec la chouette sur l'appui,
    le plan de travail sous les étagères de potions, la cheminée où le chaudron chauffe."""
    briques = ''.join(f'<path d="M{x} {y} h20" stroke="#2A1A3A" stroke-width="1" opacity=".5"/>' for y in range(-140, 600, 16) for x in range((y // 16 % 2) * 13 - 12, 400, 32))
    etoiles = ''.join(f'<circle cx="{30 + (i * 37) % 100}" cy="{150 + (i * 53) % 210}" r="{1 + (i % 3) * .4:.1f}" fill="#FFF8EF" opacity=".85"/>' for i in range(14))
    def fiole(x, y, nom, w=26):
        return f'<image href="{M}potions/{nom}.svg" x="{x}" y="{y}" width="{w}" height="{w * 1.3:.0f}"/>'
    def bocal(x, y, c):
        return (f'<rect x="{x}" y="{y}" width="16" height="22" rx="4" fill="{c}" fill-opacity=".75" {T}/>'
                f'<rect x="{x + 2}" y="{y - 4}" width="12" height="5" rx="1.5" fill="#8A5A3A" {T}/><rect x="{x + 3}" y="{y + 8}" width="10" height="6" fill="#FFF8EF" opacity=".8"/>')
    flammes = ('<path d="M290 548 Q284 526 298 512 Q296 528 306 530 Q304 512 318 496 Q318 518 330 522 Q332 508 342 504 Q340 526 350 534 Q356 522 360 526 Q362 540 356 548Z" fill="#F08A3A"/>'
               '<path d="M302 548 Q298 534 308 526 Q310 536 318 536 Q318 522 328 514 Q330 530 338 534 Q342 528 346 532 Q348 542 342 548Z" fill="#FFC85A"/>')
    return f"""<svg class="salle-dessin" viewBox="0 0 390 640" preserveAspectRatio="xMidYMax meet" aria-hidden="false">
  <defs>
    <radialGradient id="sp-feu" cx=".82" cy=".84" r=".5"><stop offset="0" stop-color="#FFB45A" stop-opacity=".5"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
    <radialGradient id="sp-lune" cx=".2" cy=".35" r=".35"><stop offset="0" stop-color="#C8B8F0" stop-opacity=".35"/><stop offset="1" stop-color="#C8B8F0" stop-opacity="0"/></radialGradient>
    <linearGradient id="sp-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1B5A"/><stop offset="1" stop-color="#6A4A9A"/></linearGradient>
    <linearGradient id="sp-sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3A28"/><stop offset="1" stop-color="#7A5034"/></linearGradient>
    <clipPath id="sp-vitre"><path d="M26 420 V190 Q26 112 86 112 Q146 112 146 190 V420Z"/></clipPath>
  </defs>
  <rect x="-200" y="-200" width="790" height="1040" fill="#3A2650"/>
  {briques}
  <rect x="-200" y="586" width="790" height="300" fill="url(#sp-sol)"/>
  {''.join(f'<path d="M{x} 586 L{x - 40 + x * .14:.0f} 660" stroke="#4A2E1E" stroke-width="1.2"/>' for x in range(-20, 420, 40))}
  <path d="M-200 586 H590" stroke="#2A1A14" stroke-width="3"/>

  <!-- la fenêtre, la nuit, la lune -->
  <g clip-path="url(#sp-vitre)">
    <rect x="20" y="100" width="140" height="330" fill="url(#sp-ciel)"/>
    {etoiles}
    <circle cx="112" cy="196" r="22" fill="#FFF1C4"/><circle cx="122" cy="188" r="20" fill="#3A2A6A"/>
    <path d="M20 392 Q60 364 96 380 Q126 366 160 384 V430 H20Z" fill="#2A1E4A"/>
    <path d="M38 392 l8 -24 l8 24Z M120 390 l7 -20 l7 20Z" fill="#1E1438"/>
  </g>
  <path d="M26 420 V190 Q26 112 86 112 Q146 112 146 190 V420Z" fill="none" stroke="#C9A04A" stroke-width="7"/>
  <path d="M26 420 V190 Q26 112 86 112 Q146 112 146 190 V420Z" fill="none" stroke="{ENCRE}" stroke-width="1.4"/>
  <path d="M86 114 V420 M26 270 H146" stroke="#C9A04A" stroke-width="4"/>
  <path d="M36 186 Q40 140 70 126" stroke="#fff" stroke-width="3" fill="none" opacity=".25" stroke-linecap="round"/>
  <rect x="14" y="418" width="144" height="14" rx="3" fill="#8A5A3A" {T2}/>
  <!-- rideaux rouges et embrasses -->
  <path d="M4 86 H168" stroke="#C9A04A" stroke-width="5" stroke-linecap="round"/>
  <path d="M4 88 Q16 200 22 300 Q14 380 8 450 H-6 V88Z" fill="#9E3346" {T}/>
  <path d="M168 88 Q156 200 150 300 Q158 380 164 450 H178 V88Z" fill="#9E3346" {T}/>
  <path d="M6 110 Q14 210 16 300 M164 110 Q156 210 156 300" stroke="#6A2436" stroke-width="2" fill="none"/>
  <path d="M2 300 Q14 296 26 304 M170 300 Q158 296 146 304" stroke="#C9A04A" stroke-width="4" fill="none" stroke-linecap="round"/>
  <rect x="-10" y="-10" width="410" height="660" fill="url(#sp-lune)"/>

  <!-- étagères de potions au-dessus du plan de travail -->
  <g>
    <rect x="180" y="150" width="104" height="8" rx="2" fill="#8A5A3A" {T}/>
    <rect x="180" y="232" width="104" height="8" rx="2" fill="#8A5A3A" {T}/>
    <rect x="180" y="314" width="104" height="8" rx="2" fill="#8A5A3A" {T}/>
    <path d="M190 158 l6 8 M274 158 l-6 8 M190 240 l6 8 M274 240 l-6 8 M190 322 l6 8 M274 322 l-6 8" stroke="#6E4428" stroke-width="4"/>
    {fiole(184, 116, 'fiole-1-rond')}{fiole(212, 116, 'fiole-2-haut')}{fiole(240, 116, 'fiole-3-fiole')}{fiole(196, 198, 'fiole-vide')}{fiole(226, 198, 'fiole-vide')}{fiole(256, 198, 'fiole-vide')}{fiole(226, 280, 'fiole-vide')}
    {bocal(188, 292, '#7FD1A3')}{bocal(258, 292, '#F7A8B8')}
    <rect x="200" y="96" width="64" height="16" rx="3" fill="#A86E44" {T}/><text x="232" y="107.5" text-anchor="middle" class="sp-plaque">Étagère 3/7</text>
  </g>
  <!-- plan de travail -->
  <rect x="172" y="452" width="120" height="14" rx="2" fill="#B07A48" {T2}/>
  <rect x="178" y="466" width="108" height="120" fill="#7A5034" {T}/>
  <rect x="186" y="476" width="44" height="46" rx="2" fill="none" stroke="#5A3A28" stroke-width="1.4"/><rect x="236" y="476" width="42" height="46" rx="2" fill="none" stroke="#5A3A28" stroke-width="1.4"/>
  <rect x="186" y="530" width="92" height="48" rx="2" fill="none" stroke="#5A3A28" stroke-width="1.4"/>
  <circle cx="226" cy="500" r="2" fill="#E6B85C"/><circle cx="240" cy="500" r="2" fill="#E6B85C"/>
  <!-- sur le plan : mortier, grimoire ouvert, bouquet d'herbes -->
  <path d="M180 452 Q182 432 196 432 Q210 432 212 452Z" fill="#9A8A84" {T}/><path d="M200 436 L214 414" stroke="#8A7A74" stroke-width="5" stroke-linecap="round"/>
  <path d="M218 452 L236 444 L254 452 L254 440 L236 432 L218 440Z" fill="#FFF8EF" {T}/><path d="M236 432 V444" stroke="{ENCRE}" stroke-width=".8"/>
  <path d="M222 442 h10 M222 446 h9 M240 440 h10 M240 444 h9" stroke="#B0A090" stroke-width=".8"/>
  <path d="M262 452 l4 -24 M268 452 l2 -26 M274 452 l-2 -22" stroke="#6E9A62" stroke-width="2"/><circle cx="266" cy="426" r="4" fill="#B58AD6"/><circle cx="271" cy="424" r="3.5" fill="#8FAE6A"/>

  <!-- cheminée et chaudron -->
  <rect x="290" y="-40" width="92" height="320" fill="#7E6E62" {T}/>
  {''.join(f'<path d="M290 {y} H382" stroke="#6E5E54" stroke-width="1"/>' for y in range(0, 280, 26))}
  <rect x="278" y="270" width="118" height="20" rx="3" fill="#8A5A3A" {T2}/>
  <rect x="284" y="290" width="108" height="296" fill="#8E7E70" {T2}/>
  {''.join(f'<path d="M284 {y} H392" stroke="#6E5E54" stroke-width="1"/>' for y in range(316, 586, 28))}
  <path d="M300 586 V400 Q338 356 376 400 V586Z" fill="#1B0F14" {T2}/>
  <ellipse cx="338" cy="560" rx="50" ry="36" fill="url(#sp-feu)"/>
  <rect x="294" y="546" width="88" height="10" rx="5" fill="#6E4428" {T}/>{flammes}
  <path d="M338 404 V440" stroke="#2A2A3A" stroke-width="2"/><path d="M330 440 Q338 432 346 440" fill="none" stroke="#2A2A3A" stroke-width="2"/>
  <rect x="300" y="240" width="7" height="30" fill="#FFF8EF" {T}/><path d="M303.5 240 q-3 -6 0 -10 q3 4 0 10" fill="#FFC85A"/>
  <rect x="368" y="244" width="7" height="26" fill="#FFF8EF" {T}/><path d="M371.5 244 q-3 -6 0 -10 q3 4 0 10" fill="#FFC85A"/>
  <ellipse cx="336" cy="262" rx="18" ry="8" fill="#5A3A6A" {T}/><circle cx="336" cy="252" r="7" fill="#B58AD6" {T}/>
  <rect x="-10" y="-10" width="410" height="660" fill="url(#sp-feu)"/>
  <ellipse cx="230" cy="620" rx="120" ry="16" fill="#9E3346" {T}/><ellipse cx="230" cy="620" rx="104" ry="11" fill="none" stroke="#E6B85C" stroke-width="1.6" stroke-dasharray="6 4"/>

  <!-- éléments à toucher -->
  <a class="sp-zone" href="#" data-ouvrir-bourse role="button" aria-label="Ouvrir la bourse de la chouette : 300 pièces">
    <image class="chouette-oiseau" href="{M}accueil/chouette.svg" x="30" y="300" width="112" height="124"/>
  </a>
  <a class="sp-zone" href="#" data-demo="Le chaudron : verse tes 7 potions pour faire un vœu et recevoir un nouvel objet (3/7)." role="button" aria-label="Le chaudron">
    <image href="{M}potions/chaudron.svg" x="300" y="436" width="76" height="76"/>
    <rect x="296" y="590" width="84" height="16" rx="8" fill="#1B1030" fill-opacity=".85" stroke="#E6B85C" stroke-width=".8"/>
    <text x="338" y="601.5" text-anchor="middle" class="sp-plaque" style="font-size:9px">7 potions = 1 vœu</text>
  </a>
  <a class="sp-zone" href="#" data-demo="La potion du jour (0/4) : ouvrir la bourse, voter au conseil, proposer une idée, voter au concours d’hier." role="button" aria-label="Potion du jour">
    <ellipse cx="200" cy="452" rx="0" ry="0"/>
    <image class="potion-flacon" href="{S}potion-0.svg" x="236" y="380" width="44" height="54"/>
    <rect x="230" y="368" width="56" height="16" rx="8" fill="#C0394F" stroke="{ENCRE}" stroke-width="1"/>
    <text x="258" y="379.5" text-anchor="middle" class="sp-plaque" style="font-size:9.5px">Potion <tspan class="potion-compte">0 / 4</tspan></text>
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
