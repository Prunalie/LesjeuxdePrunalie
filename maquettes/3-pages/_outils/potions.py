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
    """La pièce est une image (objets/salle-potions.webp, dessinée par salle.py) ; par-dessus, ce qui bouge
    ou se touche : la chouette et sa bourse, le flacon de la potion du jour, le chaudron, les étagères."""
    def etiquette(x, y, w, texte, fond, bord, h=34, t=21):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{fond}" stroke="{bord}" stroke-width="2"/>'
                f'<text x="{x + w / 2}" y="{y + h / 2 + t * .35:.1f}" text-anchor="middle" class="sp-plaque" style="font-size:{t}px">{texte}</text>')
    flacons = ''.join(f'<image class="fl fl-{n}" href="{S}flacon-{n}.svg" x="35" y="753" width="190" height="180.5"/>' for n in range(5))
    return f"""<svg class="salle-dessin" viewBox="0 0 756 1344" preserveAspectRatio="xMidYMid slice">
  <defs><radialGradient id="sp-lueur"><stop offset="0" stop-color="#FFB050" stop-opacity=".5"/><stop offset=".5" stop-color="#FF8A3A" stop-opacity=".2"/><stop offset="1" stop-color="#FF7A2A" stop-opacity="0"/></radialGradient></defs>
  <image href="objets/salle-potions.webp" width="756" height="1344" preserveAspectRatio="none"/>
  <ellipse class="sp-lueur" cx="650" cy="1050" rx="190" ry="150" fill="url(#sp-lueur)"/>

  <a class="sp-zone" href="#" data-demo="L’étagère des potions : 3 potions gagnées sur 7. À 7, tu fais un vœu avec le chaudron." role="button" aria-label="L’étagère des potions, 3 sur 7">
    <rect x="352" y="236" width="222" height="262" fill="transparent"/>
    <path d="M396 222 V242 M498 214 V242" stroke="#2A1A12" stroke-width="4"/><path d="M396 222 V242 M498 214 V242" stroke="#B08A58" stroke-width="2"/>
    <rect x="374" y="240" width="146" height="34" rx="5" fill="#6A452B" stroke="#1C1220" stroke-width="2.4"/><rect x="379" y="245" width="136" height="24" rx="3" fill="none" stroke="#C9A04A" stroke-width="1.4"/>
    <text x="447" y="264" text-anchor="middle" class="sp-plaque" style="font-size:20px">Étagère 3/7</text>
  </a>
  <a class="sp-zone" href="#" data-ouvrir-bourse role="button" aria-label="Ouvrir la bourse de la chouette : 300 pièces">
    <ellipse cx="160" cy="766" rx="62" ry="8" fill="#0A0508" opacity=".45"/>
    <image class="chouette-oiseau ch-veille" data-fixe href="{S}chouette-bourse.svg" x="76" y="583" width="165" height="187.7"/>
    <image class="ch-dort" href="{S}chouette-endormie.svg" x="76" y="583" width="165" height="187.7"/>
  </a>
  <a class="sp-zone" href="#" data-demo="Le chaudron : verse tes 7 potions pour faire un vœu et recevoir un nouvel objet (3/7)." role="button" aria-label="Le chaudron : 7 potions font un vœu">
    <rect x="560" y="790" width="164" height="330" fill="transparent"/>
    {etiquette(524, 1112, 206, '7 potions = 1 vœu', '#1B1030', '#E6B85C')}
  </a>
  <a class="sp-zone" href="#" data-niveau="0" data-demo="La potion du jour : ouvrir la bourse, voter au conseil, proposer une idée, voter au concours d’hier." role="button" aria-label="La potion du jour">
    {flacons}
    {etiquette(66, 904, 130, 'Potion <tspan class="potion-compte">0 / 4</tspan>', '#8E2136', '#E6B85C')}
  </a>
</svg>"""


def construire(g):
    img, S, ICO, page, ICI = g['img'], g['S'], g['ICO'], g['page'], g['ICI']

    # ---- la salle des potions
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
