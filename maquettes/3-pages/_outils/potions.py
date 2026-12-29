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
    flacons = ''.join(f'<image class="fl fl-{n}" href="{S}flacon-{n}.svg" x="159" y="704" width="230" height="218.5"/>' for n in range(5))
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
    <ellipse cx="160" cy="764" rx="58" ry="8" fill="#0A0508" opacity=".45"/>
    <image class="chouette-oiseau ch-veille" data-fixe href="{M}accueil/chouette.svg" x="70" y="572" width="180" height="201"/>
    <image class="ch-dort" href="{M}accueil/chouette-sieste.svg" x="70" y="572" width="180" height="201"/>
    <rect x="94" y="606" width="132" height="162" fill="transparent"/>
  </a>
  <a class="sp-zone" href="#" data-demo="Le chaudron : verse tes 7 potions pour faire un vœu et recevoir un nouvel objet (3/7)." role="button" aria-label="Le chaudron : 7 potions font un vœu">
    <rect x="560" y="790" width="164" height="330" fill="transparent"/>
    {etiquette(524, 1112, 206, '7 potions = 1 vœu', '#1B1030', '#E6B85C')}
  </a>
  <a class="sp-zone" href="#" data-feuille="menu-potion" role="button" aria-haspopup="dialog" aria-label="Le grimoire : la recette de la potion du jour">
    <polygon points="62,930 70,806 206,800 262,892 230,926" fill="transparent"/>
  </a>
  <a class="sp-zone sp-potion" href="#" data-niveau="0" data-feuille="menu-potion" role="button" aria-haspopup="dialog" aria-label="La potion du jour : voir les ingrédients et les actions à faire">
    {flacons}
    <rect x="222" y="766" width="106" height="180" fill="transparent"/>
    {etiquette(209, 906, 130, 'Potion <tspan class="potion-compte">0 / 4</tspan>', '#8E2136', '#E6B85C')}
  </a>
</svg>"""


def menu_potion(img, S):
    """La feuille qui s'ouvre quand on touche la potion (ou le grimoire) : les 4 ingrédients et les actions à faire."""
    lignes = [
        ('bourse', 'Ouvrir la bourse du matin', 'pièce d’or · auprès de la chouette',
         '<button class="btn-or pm-btn" type="button" data-fermer data-vers-chouette>J’y vais</button>'),
        ('conseil', 'Voter au conseil', 'plume · classe tes 3 favoris', '<a class="btn-or pm-btn" href="p3-concours.html#e-t-demain">J’y vais</a>'),
        ('idee', 'Proposer une idée', 'pétale · thème, couleur, objet', '<a class="btn-or pm-btn" href="p3-concours.html#une-idee">J’y vais</a>'),
        ('duels', 'Voter au concours d’hier', 'cristal · 0/5 duels', '<a class="btn-or pm-btn" href="p3-concours.html#e-t-hier">J’y vais</a>'),
    ]
    lis = ''.join(f'<li class="ingredient" data-ingredient="{c}"><img src="{S}ingredient-{c}-vide.svg" alt=""><span class="pm-txt"><b>{t}</b><small>{st}</small></span>'
                  f'{b}<span class="pm-ok">✓<span class="sr"> fait</span></span></li>' for c, t, st, b in lignes)
    fl = ''.join(f'<img class="fl fl-{n}" src="{S}flacon-{n}.svg" alt="">' for n in range(5))
    return f"""<div class="feuille-voile" id="menu-potion" hidden>
  <div class="feuille pm-feuille" role="dialog" aria-modal="true" aria-labelledby="pm-t">
    <button class="pm-croix" type="button" data-fermer aria-label="Fermer">✕</button>
    <div class="pm-tete" data-niveau="0">
      <span class="pm-flacon">{fl}</span>
      <div><small class="pm-date">Mardi 29 décembre</small><h2 id="pm-t">Potion du jour</h2>
        <p><b><span class="potion-compte">0 / 4</span> ingrédients</b> · série de 3 jours</p></div>
    </div>
    <ul class="pm-liste">{lis}</ul>
    <p class="pm-note">Potion terminée : elle rejoint ton étagère (3/7), et ta bourse passe à 340 🪙 demain.</p>
  </div>
</div>"""


def construire(g):
    img, S, ICO, page, ICI = g['img'], g['S'], g['ICO'], g['page'], g['ICI']

    # ---- la salle des potions
    c = f"""<h1 class="sr">Salle des potions</h1>
<section class="salle e-chouette attend" aria-label="La salle des potions">
  {salle_svg(S)}
  <p class="sp-bulle etat-attend">Ta bourse t’attend&nbsp;! <b>300 🪙</b></p>
  <p class="sp-bulle etat-fait" hidden>Bourse récoltée · à demain&nbsp;!</p>
</section>
{menu_potion(img, S)}"""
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
    h = h.replace('<a class="e-raccourci" href="#" data-demo="Ouvre le formulaire « Proposer une idée »', '<a class="e-raccourci" id="une-idee" href="#" data-demo="Ouvre le formulaire « Proposer une idée »', 1)
    (ICI / 'p3-concours.html').write_text(h, encoding='utf-8')

    # ---- les autres pages de la proposition 3 passent à 4 onglets
    for f, actif in (('p3-manoir.html', 'manoir'), ('p3-village.html', 'village')):
        h = (ICI / f).read_text(encoding='utf-8')
        (ICI / f).write_text(remplacer_onglets(h, actif, ICO), encoding='utf-8')
    vieux = ICI / 'p3-atelier.html'
    if vieux.exists():
        vieux.unlink()
