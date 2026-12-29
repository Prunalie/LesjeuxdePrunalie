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
def salle_svg():
    """La pièce : mur de pierre sombre, plancher, cheminée allumée à gauche (la chouette sur le manteau),
    étagères de potions en haut à droite, le chaudron au milieu, des herbes qui sèchent, un tapis."""
    flammes = ('<path d="M58 262 Q52 238 66 222 Q64 238 74 240 Q72 222 86 206 Q86 228 98 232 Q100 218 110 214 Q108 236 118 244 Q124 232 128 236 Q130 252 124 262Z" fill="#F08A3A"/>'
               '<path d="M70 262 Q66 246 76 236 Q78 248 86 248 Q86 234 96 224 Q98 242 106 246 Q110 240 114 244 Q116 256 110 262Z" fill="#FFC85A"/>'
               '<path d="M82 262 Q80 252 88 246 Q90 254 96 252 Q98 246 102 250 Q104 258 100 262Z" fill="#FFF1A8"/>')
    buches = (f'<rect x="56" y="258" width="78" height="10" rx="5" fill="#6E4428" {T}/><rect x="66" y="252" width="60" height="9" rx="4.5" fill="#8A5A3A" {T}/>'
              '<circle cx="60" cy="263" r="3" fill="#C9935A"/><circle cx="130" cy="263" r="3" fill="#C9935A"/>')
    briques = ''.join(f'<path d="M{x} {y} h18" stroke="#2A1A3A" stroke-width="1" opacity=".5"/>' for y in range(20, 290, 16) for x in range((y // 16 % 2) * 12 - 10, 400, 30))
    herbes = ''.join(f'<path d="M{x} 18 V{30 + (x % 3) * 4}" stroke="#8A6A40" stroke-width="1"/><path d="M{x - 6} {30 + (x % 3) * 4} Q{x} {58 + (x % 2) * 6} {x + 6} {30 + (x % 3) * 4}Z" fill="{("#6E9A62", "#8FAE6A", "#B58AD6")[x % 3]}" stroke="{ENCRE}" stroke-width=".8"/>'
                     for x in (34, 52, 70, 88, 106, 124, 142))
    def fiole(x, y, nom, w=30):
        return f'<image href="{M}potions/{nom}.svg" x="{x}" y="{y}" width="{w}" height="{w * 1.3:.0f}"/>'
    etageres = (f'<rect x="196" y="86" width="186" height="9" rx="2" fill="#8A5A3A" {T}/><rect x="196" y="156" width="186" height="9" rx="2" fill="#8A5A3A" {T}/>'
                f'<path d="M206 95 l8 10 M372 95 l-8 10 M206 165 l8 10 M372 165 l-8 10" stroke="#6E4428" stroke-width="4"/>'
                + fiole(204, 48, 'fiole-1-rond') + fiole(248, 48, 'fiole-2-haut') + fiole(292, 48, 'fiole-3-fiole') + fiole(336, 48, 'fiole-vide')
                + fiole(226, 118, 'fiole-vide') + fiole(270, 118, 'fiole-vide') + fiole(314, 118, 'fiole-vide')
                + f'<rect x="248" y="170" width="82" height="20" rx="3" fill="#A86E44" {T}/><text x="289" y="184.5" text-anchor="middle" class="sp-plaque">Étagère 3/7</text>')
    return f"""<svg class="salle-dessin" viewBox="0 0 390 330" aria-hidden="true">
  <defs>
    <radialGradient id="sp-feu" cx=".25" cy=".8" r=".6"><stop offset="0" stop-color="#FFB45A" stop-opacity=".55"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
    <radialGradient id="sp-vert" cx=".62" cy=".72" r=".35"><stop offset="0" stop-color="#9FE8A8" stop-opacity=".35"/><stop offset="1" stop-color="#9FE8A8" stop-opacity="0"/></radialGradient>
    <linearGradient id="sp-sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3A28"/><stop offset="1" stop-color="#7A5034"/></linearGradient>
  </defs>
  <rect width="390" height="330" fill="#3A2650"/>
  {briques}
  <rect y="286" width="390" height="44" fill="url(#sp-sol)"/>
  {''.join(f'<path d="M{x} 286 L{x - 30 + x * .1:.0f} 330" stroke="#4A2E1E" stroke-width="1.2"/>' for x in range(20, 400, 40))}
  <path d="M0 286 H390" stroke="#2A1A14" stroke-width="3"/>
  <ellipse cx="250" cy="314" rx="110" ry="14" fill="#9E3346" {T}/><ellipse cx="250" cy="314" rx="96" ry="10" fill="none" stroke="#E6B85C" stroke-width="1.6" stroke-dasharray="6 4"/>
  <!-- herbes qui sèchent -->
  <path d="M24 18 H152" stroke="#6E4428" stroke-width="3"/>
  {herbes}
  <!-- cheminée -->
  <rect x="10" y="132" width="170" height="156" fill="#8E7E70" {T2}/>
  {''.join(f'<path d="M10 {y} H180" stroke="#6E5E54" stroke-width="1"/>' for y in (160, 188, 216, 244, 272))}
  <path d="M40 288 V214 Q95 168 150 214 V288Z" fill="#1B0F14" {T2}/>
  <ellipse cx="95" cy="262" rx="60" ry="40" fill="url(#sp-feu)"/>
  {buches}{flammes}
  <rect x="2" y="118" width="186" height="16" rx="3" fill="#8A5A3A" {T2}/>
  <rect x="24" y="96" width="8" height="22" fill="#FFF8EF" {T}/><path d="M28 96 q-3 -6 0 -10 q3 4 0 10" fill="#FFC85A"/>
  <rect x="160" y="100" width="8" height="18" fill="#FFF8EF" {T}/><path d="M164 100 q-3 -6 0 -10 q3 4 0 10" fill="#FFC85A"/>
  <rect x="0" y="0" width="390" height="330" fill="url(#sp-feu)"/>
  <!-- étagères de potions -->
  {etageres}
  <rect x="0" y="0" width="390" height="330" fill="url(#sp-vert)"/>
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
  {salle_svg()}
  <button class="sp-chouette" type="button" data-ouvrir-bourse aria-label="Ouvrir la bourse de la chouette : 300 pièces">
    {img(M + 'accueil/chouette.svg', 'chouette-oiseau', '')}
  </button>
  <p class="sp-bulle etat-attend">Ta bourse t’attend&nbsp;! <b>300 🪙</b></p>
  <p class="sp-bulle etat-fait" hidden>Bourse récoltée · à demain&nbsp;!</p>
  <button class="sp-chaudron" type="button" data-demo="Le chaudron : verse tes 7 potions pour faire un vœu et recevoir un nouvel objet (3/7).">
    {img(M + 'potions/chaudron.svg', '', 'Le chaudron')}
  </button>
  <span class="sp-voeu" aria-hidden="true">7 potions = 1 vœu</span>
</section>
<section class="carte pt-carte" aria-labelledby="pt-t">
  <div class="pt-tete">
    {img(S + 'potion-0.svg', 'potion-flacon', '')}
    <div><h2 class="e-titre" id="pt-t">Potion du jour</h2><span class="pt-sous"><span class="potion-compte">0 / 4</span> ingrédients · série de 3 jours</span></div>
  </div>
  <ul class="pt-liste">{lignes}</ul>
  <p class="pt-note">Potion terminée : elle rejoint ton étagère, et ta bourse passe à 340 🪙 demain.</p>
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
