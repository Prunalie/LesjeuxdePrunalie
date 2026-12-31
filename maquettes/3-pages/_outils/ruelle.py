"""Proposition 3 : Mon village, « La ruelle des boutiques ».

Le décor est une image (objets/ruelle.webp) dessinée en perspective par ruelle_scene.py ; ici, la page :
les zones à toucher par-dessus le décor, et l'intérieur des trois boutiques (Célestine et ses livres,
la Boutique de motifs, le Brocanteur). Les intérieurs sont dessinés par celestine_scene.py et motifs_scene.py. Appelé par generer.py : ruelle.construire(globals()).
"""

ENCRE = '#3A2620'          # contours brun foncé
T = f'stroke="{ENCRE}" stroke-width="1.6" stroke-linejoin="round"'
T2 = f'stroke="{ENCRE}" stroke-width="2.2" stroke-linejoin="round"'


# ------------------------------------------------------------------ la ruelle
def titre_svg():
    """« La ruelle des boutiques » dans son cadre doré à volutes."""
    coin = lambda x, y, a: f'<g transform="translate({x} {y}) scale({a})"><path d="M0 26 V14 Q0 0 14 0 H26" /><circle cx="11" cy="11" r="6"/><path d="M11 17 Q19 17 19 10 Q18 5 13 7"/></g>'
    volute = lambda y, k: f'<g transform="translate(310 {y}) scale(1 {k})"><path d="M-58 0 Q-34 0 -26 -7 Q-18 -12 -14 -6 Q-13 -1 -18 -2 M58 0 Q34 0 26 -7 Q18 -12 14 -6 Q13 -1 18 -2 M-10 0 Q-6 -10 0 -13 Q6 -10 10 0"/><circle cx="0" cy="-4" r="2.6" fill="#F0CC74" stroke="none"/></g>'
    return ('<svg class="ru-titre" viewBox="0 0 620 104" aria-hidden="true"><defs><linearGradient id="ru-or" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6D0"/><stop offset=".5" stop-color="#F0CC80"/><stop offset="1" stop-color="#C08E3A"/></linearGradient>'
            '<linearGradient id="ru-nuit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1E46"/><stop offset="1" stop-color="#2C2452"/></linearGradient></defs>'
            '<path d="M36 14 H584 Q584 32 606 32 V72 Q584 72 584 90 H36 Q36 72 14 72 V32 Q36 32 36 14Z" fill="url(#ru-nuit)" fill-opacity=".9" stroke="#120E22" stroke-width="7"/>'
            '<g fill="none" stroke="#E0B75E" stroke-width="2.6" stroke-linecap="round"><path d="M36 14 H252 M368 14 H584 Q584 32 606 32 V72 Q584 72 584 90 H368 M252 90 H36 Q36 72 14 72 V32 Q36 32 36 14"/>'
            '<path d="M44 21 H576 Q578 37 599 39 V65 Q578 67 576 83 H44 Q42 67 21 65 V39 Q42 37 44 21Z" stroke-width="1.2" opacity=".75"/>'
            + volute(14, 1) + volute(90, -1)
            + ''.join(f'<circle cx="{x}" cy="{y}" r="5.5" stroke-width="2"/><circle cx="{x}" cy="{y}" r="1.6" fill="#F0CC74" stroke="none"/>' for x in (20, 600) for y in (20, 84)) + '</g>'
            '<text x="310" y="66" text-anchor="middle" textLength="520" lengthAdjust="spacingAndGlyphs">LA RUELLE DES BOUTIQUES</text></svg>')


def ruelle_svg():
    """Le décor (image) et, par-dessus, les trois boutiques à toucher, leurs pastilles et les lumières qui vacillent."""
    def boutique(cle, nom, sous, zone, pastille):
        return (f'<a class="ru-zone" href="#vue-{cle}" data-ouvrir="vue-{cle}" role="button" aria-label="Entrer : {nom}, {sous}">'
                f'<polygon points="{zone}"/>{pastille}</a>')
    nouveau = '<g transform="translate(458 560) rotate(6)"><rect x="-47" y="-17" width="94" height="33" rx="9" fill="#C0394F" stroke="#FFF3D6" stroke-width="2.4"/><text y="6.5" text-anchor="middle" class="ru-pastille">Nouveau</text></g>'
    deux = '<circle cx="172" cy="548" r="17" fill="#C0394F" stroke="#FFF3D6" stroke-width="2.4"/><text x="172" y="555" text-anchor="middle" class="ru-pastille">2</text>'
    lueurs = ''.join(f'<circle class="ru-lueur" style="animation-delay:{-d}s" cx="{x}" cy="{y}" r="{q}" fill="url(#ru-lum)"/>'
                     for x, y, q, d in ((57, 760, 58, 0), (191, 654, 40, 1.1), (270, 653, 40, 2.2), (485, 653, 40, .6), (565, 654, 40, 1.7), (699, 760, 58, 2.8)))
    return f"""<svg class="place ruelle-dessin" viewBox="0 0 756 1344" preserveAspectRatio="xMidYMid slice" aria-labelledby="v-t">
  <defs><radialGradient id="ru-lum"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".45"/><stop offset=".4" stop-color="#FFB850" stop-opacity=".22"/><stop offset="1" stop-color="#FF9A3A" stop-opacity="0"/></radialGradient></defs>
  <image href="objets/ruelle.webp" width="756" height="1344" preserveAspectRatio="none"/>
  <g aria-hidden="true">{lueurs}<g class="ru-zz"><text x="436" y="496">z</text><text x="445" y="484">z</text><text x="456" y="470">z</text></g></g>
  {boutique('celestine', 'La Boutique de Célestine', 'livres du jour', '252,556 504,556 504,852 252,852', nouveau)}
  {boutique('motifs', 'La Boutique de motifs', 'tissus pour murs et sols', '0,634 192,560 196,820 208,860 150,940 122,1006 0,1100', deux)}
  {boutique('brocanteur', 'Le Brocanteur', 'dénicher un objet', '756,634 564,560 560,820 548,860 606,950 652,1026 756,1100', '')}
</svg>"""


# ------------------------------------------------------------------ personnages
def brocanteur_svg(pied=False):
    """Le brocanteur : vieux monsieur sympathique, grosse moustache blanche, tablier, loupe."""
    bas = ''
    if pied:
        bas = (f'<path d="M66 300 V372 H96 V300Z M104 300 V372 H134 V300Z" fill="#5A4A3A" {T2}/>'
               f'<ellipse cx="80" cy="376" rx="18" ry="7" fill="#3A2620"/><ellipse cx="120" cy="376" rx="18" ry="7" fill="#3A2620"/>')
    return f"""<svg class="perso-brocanteur" viewBox="0 0 200 {390 if pied else 240}" aria-hidden="true">
  {bas}
  <path d="M42 {300 if pied else 240} Q40 156 74 140 H126 Q160 156 158 {300 if pied else 240}Z" fill="#7A5E4A" {T2}/>
  <path d="M68 160 H132 V{300 if pied else 240} H68Z" fill="#C8A070" {T2}/>
  <path d="M68 160 L80 140 M132 160 L120 140" stroke="#8A6A40" stroke-width="3"/>
  <rect x="84" y="196" width="32" height="24" rx="3" fill="#B08858" {T}/>
  <path d="M90 196 v-8 h8" fill="none" stroke="#C9A04A" stroke-width="2"/>
  <rect x="90" y="122" width="20" height="22" fill="#E8B898" {T}/>
  <path d="M90 140 L100 150 L110 140 L100 136Z" fill="#9E3346" {T}/>
  <ellipse cx="100" cy="94" rx="34" ry="36" fill="#F2C6A4" {T2}/>
  <path d="M66 86 Q66 60 84 56 M134 86 Q134 60 116 56" fill="none" stroke="#E8E4DC" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="66" cy="96" rx="6" ry="9" fill="#F2C6A4" {T}/><ellipse cx="134" cy="96" rx="6" ry="9" fill="#F2C6A4" {T}/>
  <path d="M84 84 q6 -5 12 -1 M104 83 q6 -4 12 1" fill="none" stroke="#E8E4DC" stroke-width="4" stroke-linecap="round"/>
  <circle cx="89" cy="93" r="3" fill="{ENCRE}"/><circle cx="111" cy="93" r="3" fill="{ENCRE}"/>
  <circle cx="90" cy="92" r="1" fill="#fff"/><circle cx="112" cy="92" r="1" fill="#fff"/>
  <ellipse cx="100" cy="104" rx="7" ry="6" fill="#E8A088" {T}/>
  <path d="M100 110 Q86 106 72 118 Q82 124 100 116 Q118 124 128 118 Q114 106 100 110Z" fill="#F4F0E8" {T}/>
  <path d="M94 122 Q100 126 106 122" fill="none" stroke="#B85A60" stroke-width="2" stroke-linecap="round"/>
  <circle cx="80" cy="108" r="5" fill="#F2A090" opacity=".5"/><circle cx="120" cy="108" r="5" fill="#F2A090" opacity=".5"/>
  <path d="M150 150 L168 120" stroke="#8A5A3A" stroke-width="6" stroke-linecap="round"/>
  <circle cx="174" cy="108" r="15" fill="#BFE3F5" fill-opacity=".7" stroke="#C9A04A" stroke-width="4"/>
  <path d="M166 102 q4 -5 10 -4" stroke="#fff" stroke-width="2" fill="none"/>
  <path d="M142 168 Q156 160 152 146" fill="none" stroke="#7A5E4A" stroke-width="14" stroke-linecap="round"/>
  <circle cx="152" cy="146" r="8" fill="#F2C6A4" {T}/>
</svg>"""


# ------------------------------------------------------------------ la page
def construire(g):
    img, S, ICO, page, ICI = g['img'], g['S'], g['ICO'], g['page'], g['ICI']
    O = 'objets/'

    def tete(cle, nom, sous, retour='vue-place', libelle='‹ La ruelle'):
        attr = 'data-retour' if retour == 'vue-place' else f'data-ouvrir="{retour}"'
        return (f'<div class="vue-tete"><button class="vue-retour" type="button" {attr}>{libelle}</button>'
                f'<div class="vue-titre"><span><b>{nom}</b><small>{sous}</small></span></div></div>')

    # (clé, nom, nouveau) puis les 2 couleurs : la couverture et la reliure
    TEINTES = {'constellation': ('#25407e', '#f0cc78'), 'champignons': ('#b23a48', '#f6dcc0'), 'chambre-de-fee': ('#7fb98e', '#f0a0b8'),
               'sorciere': ('#6a4798', '#a6dc74'), 'cottage-anglais': ('#e8a0ad', '#fff2dc'), 'conte-oriental': ('#1f7680', '#f2a65a')}
    LIVRES = [('constellation', 'Constellation', True), ('champignons', 'Champignons', False), ('chambre-de-fee', 'Chambre de fée', False),
              ('sorciere', 'Sorcière', False), ('cottage-anglais', 'Cottage anglais', False), ('conte-oriental', 'Conte oriental', True)]
    RUBAN = ('<svg class="cel-ruban" viewBox="0 0 64 34" aria-hidden="true"><path d="M2 4 L56 2 L62 30 L10 31 L14 18Z" fill="#8A2032" transform="translate(1.5 2)" opacity=".55"/>'
             '<path d="M2 4 L56 2 L62 30 L10 31 L14 18Z" fill="#D03A4A" stroke="#1C1220" stroke-width="2" stroke-linejoin="round"/><text x="36" y="22.5" text-anchor="middle">NEW</text></svg>')
    def livre(cle, n, neuf):
        action = 'data-ouvrir="vue-livre"' if cle == 'constellation' else f'data-demo="Ouvre le livre « {n} » (même écran que Constellation)."'
        return (f'<button class="cel-livre" type="button" {action} aria-label="Ouvrir le livre {n}{", nouveau" if neuf else ""}">'
                f'<span data-livre2="{n}" data-c1="{TEINTES[cle][0]}" data-c2="{TEINTES[cle][1]}"></span>{RUBAN if neuf else ""}</button>')
    rayons = ''.join(f'<div class="cel-rayon">{"".join(livre(*l) for l in rang)}</div>' for rang in (LIVRES[:3], LIVRES[3:]))
    lueurs = ''.join(f'<circle class="ru-lueur" style="animation-delay:{-d}s" cx="{x}" cy="{y}" r="{q}" fill="url(#cel-lum)"/>'
                     for x, y, q, d in ((118, 290, 84, 0), (638, 290, 84, 1.3), (170, 276, 30, .5), (242, 322, 24, 2), (572, 260, 30, 1), (530, 304, 26, 2.6)))

    eclats = ''.join(f'<path class="cel-eclat" style="animation-delay:{-d}s;transform-origin:{x}px {y}px" d="M{x} {y - q} l{q * .22:.1f} {q * .78:.1f} l{q * .78:.1f} {q * .22:.1f} l{-q * .78:.1f} {q * .22:.1f} l{-q * .22:.1f} {q * .78:.1f} l{-q * .22:.1f} {-q * .78:.1f} l{-q * .78:.1f} {-q * .22:.1f} l{q * .78:.1f} {-q * .22:.1f}Z" fill="#FFF3C4"/>'
                     for x, y, q, d in ((520, 408, 11, 0), (418, 340, 9, 1.7), (676, 430, 11, 3.1), (600, 560, 9, 4.2), (356, 420, 8, 2.4), (76, 560, 10, 5)))
    PAGE = [('mve68l2an7mb44', 'Loveuse', 'common', True), ('mve68nedmi6qd0', 'Canapé', 'common', True), ('mve68ilwn4r9q5', 'Table', 'rare', True),
            ('mve68fa8zgoaug', 'Armoire', 'epic', False), ('mve68rbpq91xj9', 'Tapis', 'common', True), ('mve68u7xurv2t3', 'Lit', 'rare', False),
            ('mve6oc8201rfvo', 'Chaise', 'common', True), ('mve6o46x6qgo02', 'Globe', 'common', True), ('mve6o8fh17i8gr', 'Lunette', 'common', True),
            ('mveah0yh120ek9', 'Spa', 'common', False), ('mveah439apzeku', 'Télé', 'common', False), ('mveah9f5eepjq5', 'Coiffeuse', 'common', False)]
    def case(i, n, r, a):
        rare = {'rare': '<span class="rarete">Rare</span>', 'epic': '<span class="rarete epique">Épique</span>'}.get(r, '')
        cls = 'objet-livre' + ('' if a else ' manquant') + (' precieux' if r != 'common' else '')
        etat = '' if a else '<span class="sr"> (pas encore à toi)</span>'
        return f'<div class="{cls}">{img(O + i + ".webp", "", n)}{rare}<span class="objet-nom">{n}{etat}</span></div>'
    gauche = ''.join(case(*x) for x in PAGE[:6]); droite = ''.join(case(*x) for x in PAGE[6:])

    MOTIFS = [('vichy-cerise', 'Vichy cerise', 80), ('toile-de-jouy', 'Toile de Jouy', 150), ('velours-mousse', 'Velours mousse', 110), ('etoiles-douces', 'Étoiles douces', 120),
              ('carreaux-d-antan', 'Carreaux d’antan', 100), ('lin-naturel', 'Lin naturel', 80), ('petits-pois', 'Petits pois', 90), ('oiseaux-d-or', 'Oiseaux d’or', 150),
              ('fleurs-poudrees', 'Fleurs poudrées', 120), ('rayures-nuit', 'Rayures nuit', 0), ('patchwork-rustique', 'Patchwork rustique', 130), ('fleurs-champetres', 'Fleurs champêtres', 120)]
    COCHE = '<svg class="mot-coche" viewBox="0 0 40 34" aria-hidden="true"><path d="M5 18 L15 28 L35 5" fill="none" stroke="#5A3410" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M5 18 L15 28 L35 5" fill="none" stroke="#FFD98A" stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    def tissu(cle, n, prix):
        return (f'<button class="mot-tissu{"" if prix else " a-toi"}" type="button" data-tissu="{n}" data-prix="{prix}" aria-label="{n}, {f"{prix} pièces" if prix else "déjà à toi"}">'
                f'<img src="objets/motifs-tissu-{cle}.webp" alt="" width="413" height="326">{"" if prix else COCHE}<span>{n}</span></button>')
    etal = ''.join(f'<div class="mot-rang">{"".join(tissu(*m) for m in MOTIFS[k:k + 4])}</div>' for k in (0, 4, 8))

    CHAISES = [('mve6oc8201rfvo', 'Chaise constellation', 'Constellation', 'common', '80 🪙', '×2'),
               ('mvfrzl8myxn4ey', 'Fauteuil pomme', 'Verger', 'rare', '1 ⭐', ''),
               ('mvh4dvglnb6wpv', 'Fauteuil champignon', 'Champignons', 'common', '90 🪙', ''),
               ('mvhwvea27w7ya6', 'Bascule de fée', 'Chambre de fée', 'common', '90 🪙', 'déjà à toi'),
               ('mvigtu5nb9t5qf', 'Fauteuil sorcière', 'Sorcière', 'common', '90 🪙', ''),
               ('mvji8kh0vj7f2r', 'Chaise cerisier', 'Cerisier', 'common', '70 🪙', ''),
               ('mvk0b8n1tfbt2h', 'Rocking-chair bohème', 'Bohème', 'common', '90 🪙', ''),
               ('mvk0bomcoiax73', 'Chaise bord de mer', 'Bord de mer', 'common', '70 🪙', ''),
               ('mvl84tyyqb3jo8', 'Rocking-chair chalet', 'Chalet montagne', 'common', '90 🪙', ''),
               ('mvnndsu2hsgojm', 'Chaise japon zen', 'Japon zen', 'common', '70 🪙', ''),
               ('mwcfqfq1lr04hu', 'Fauteuil cottage', 'Cottage anglais', 'common', '90 🪙', ''),
               ('mwcfqlmp5c4ga9', 'Fauteuil conte oriental', 'Conte oriental', 'common', '90 🪙', '')]
    def chaise(i, n, livre, r, prix, deja):
        rar = '<span class="rarete">Rare</span>' if r == 'rare' else ''
        d = f'<span class="deja">{deja}</span>' if deja else ''
        return (f'<article class="bro-res{" precieux" if r != "common" else ""}">{d}{img(O + i + ".webp", "", n)}{rar}'
                f'<b>{n}</b><small>du livre {livre}</small>'
                f'<button class="btn-or e-petit" type="button" data-demo="Acheter « {n} » pour {prix} ?">{prix}</button></article>')
    chaises = ''.join(chaise(*c) for c in CHAISES)
    genres = ''.join(f'<button class="genre{" actif" if gnr == "Chaises" else ""}" type="button"{"" if gnr == "Chaises" else f" data-demo=\"Le brocanteur sort tous ses {gnr.lower()}.\""}>{gnr}</button>'
                     for gnr in ('Chaises', 'Tables', 'Lits', 'Lampes', 'Plantes', 'Tapis', 'Cadres', 'Rangements'))

    tampons = ''.join(f'<span class="{"fait" if i < 7 else ""}"></span>' for i in range(10))
    c = f"""<h1 class="sr">Mon village</h1>
<section class="village ruelle vue vue-place" id="vue-place" aria-labelledby="v-t">
  <h2 class="sr" id="v-t">La ruelle des boutiques</h2>
  {titre_svg()}
  <button class="village-tampons" type="button" data-feuille="feuille-tampons" aria-label="Carte de tampons : 7 sur 10">
    <span class="vt-tampon" aria-hidden="true"></span><span class="vt-compte">7/10</span>
  </button>
  {ruelle_svg()}
</section>

<div class="feuille-voile" id="feuille-tampons" hidden>
  <div class="feuille" role="dialog" aria-modal="true" aria-labelledby="ft-titre">
    <h2 id="ft-titre">Carte de tampons</h2>
    <div class="b-tampons vue-tampons" role="img" aria-label="7 tampons sur 10">{tampons}</div>
    <p class="vue-note" style="margin:10px 0 14px">Tu as <b style="color:#F7E9C4">7 tampons sur 10</b>. Chaque objet que Célestine fait sortir d’un livre donne un tampon. À 10 tampons, tu gagnes 1 ★.</p>
    <button type="button" class="btn-bord" style="width:100%" data-fermer>Fermer</button>
  </div>
</div>

<section class="vue vue-celestine" id="vue-celestine" hidden aria-label="La Boutique de Célestine">
  <div class="cel-salle">
    <svg class="cel-decor" viewBox="0 0 756 782" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
      <defs><radialGradient id="cel-lum"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".5"/><stop offset=".4" stop-color="#FFB850" stop-opacity=".2"/><stop offset="1" stop-color="#FF9A3A" stop-opacity="0"/></radialGradient></defs>
      <image href="objets/celestine-salle.webp" width="756" height="782" preserveAspectRatio="none"/>{lueurs}{eclats}
    </svg>
    <button class="cel-biblio" type="button" aria-label="Les bibliothèques : voir tous les livres" data-demo="Ouvre la bibliothèque : tous les livres de Célestine, rangés par collections."></button>
    <button class="cel-retour" type="button" data-retour aria-label="Retour à la ruelle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 L8 12 L15 19"/></svg></button>
    <h2 class="cel-enseigne"><img src="objets/celestine-enseigne.webp" alt="La Boutique de Célestine" width="896" height="230"></h2>
  </div>
  <div class="cel-comptoir">
    <img class="cel-bois" src="objets/celestine-comptoir.webp" alt="">
    <div class="cel-perso"><img src="objets/celestine.webp" alt="Célestine, la renarde libraire"><img class="cel-paupieres" src="objets/celestine-paupieres.webp" alt=""></div>
    <p class="bulle cel-bulle">Mes livres sont bien réveillés ce matin&nbsp;!</p>
    <img class="cel-pile" src="objets/celestine-pile.webp" alt="">
    <h3 class="cel-plaque"><img src="objets/celestine-plaque.webp" alt="Livres du jour" width="594" height="101"></h3>
    {rayons}
  </div>
</section>

<section class="vue vue-boutique vue-livre" id="vue-livre" hidden aria-label="Le livre Constellation">
  {tete('livre', 'Constellation', '7 objets sur 12 · touche « Demander » pour en faire sortir un', 'vue-celestine', '‹ Célestine')}
  <div class="livre-ouvert">
    <div class="page page-g">{gauche}</div>
    <div class="page page-d">{droite}</div>
  </div>
  <p class="vue-note">En couleurs : tes objets. Au crayon : ceux qui manquent. Liseré doré : objets rares. C’est le livre qui choisit l’objet.</p>
  <div class="livre-boutons">
    <button class="btn-or" type="button" data-animation>Demander à Célestine · 50 🪙</button>
    <button class="btn-bord" type="button" data-demo="Célestine fait sortir 5 objets d’un coup (250 🪙).">5 objets · 250 🪙</button>
  </div>
  <button class="marque-page" type="button" data-demo="Marque-page : utilise une étoile pour choisir toi-même l’objet que tu veux.">🔖 Marque-page · 1 ⭐</button>
</section>

<div class="anim-voile" id="anim" hidden aria-live="polite">
  <div class="anim-livre" aria-hidden="true">
    <div class="anim-page fixe-g"></div><div class="anim-page fixe-d"></div>
    {''.join(f'<div class="anim-page tourne" style="--i:{k}"></div>' for k in range(6))}
    <div class="anim-lueur"></div>
    {img(O + 'mve68u7xurv2t3.webp', 'anim-objet', '')}
    {''.join(f'<span class="anim-etincelle" style="--a:{k * 45}deg"></span>' for k in range(8))}
  </div>
  <div class="anim-texte">
    <p class="anim-etape">Les pages défilent…</p>
    <div class="anim-resultat">
      <b>Nouvel objet&nbsp;!</b>
      <span>Lit constellation</span>
      <span class="rarete">Rare</span>
      <button class="btn-or" type="button" data-fin-animation>Ranger dans mon grimoire</button>
    </div>
  </div>
</div>

<section class="vue vue-celestine vue-motifs" id="vue-motifs" hidden aria-label="La Boutique de motifs">
  <div class="cel-salle">
    <svg class="cel-decor" viewBox="0 0 756 782" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
      <image href="objets/motifs-salle.webp" width="756" height="782" preserveAspectRatio="none"/>
      <circle class="ru-lueur" cx="118" cy="290" r="84" fill="url(#cel-lum)"/><circle class="ru-lueur" style="animation-delay:-1.3s" cx="638" cy="290" r="84" fill="url(#cel-lum)"/>
    </svg>
    <button class="cel-retour" type="button" data-retour aria-label="Retour à la ruelle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 L8 12 L15 19"/></svg></button>
    <h2 class="cel-enseigne"><img src="objets/motifs-enseigne.webp" alt="Boutique de motifs" width="896" height="230"></h2>
  </div>
  <div class="cel-comptoir">
    <div class="mot-etal" tabindex="0" role="group" aria-label="L’étal de tissus, à faire glisser">
      <div class="mot-rangs"><img class="mot-planches" src="objets/motifs-etal.webp" alt="">{etal}</div>
    </div>
    <img class="mot-plateau" src="objets/motifs-plateau.webp" alt="">
    <div class="cel-perso mot-souris"><img src="objets/motifs-souris.webp" alt="La souris couturière"><img class="cel-paupieres" src="objets/motifs-paupieres.webp" alt=""></div>
    <p class="bulle cel-bulle mot-bulle">Touche un tissu pour l’essayer chez toi&nbsp;!</p>
    <img class="cel-pile" src="objets/motifs-bobines.webp" alt="">
    <h3 class="cel-plaque mot-plaque"><img src="objets/motifs-plaque.webp" alt="Nos tissus" width="594" height="101"></h3>
  </div>
</section>

<div class="feuille-voile" id="feuille-tissu" hidden>
  <div class="feuille" role="dialog" aria-modal="true" aria-labelledby="fm-titre">
    <div class="mot-fiche"><img id="fm-image" src="" alt=""><div><h2 id="fm-titre"></h2><p class="vue-note">Pour tes murs, tes sols et tes murets.</p><p class="mot-prix" id="fm-prix"></p></div></div>
    <div class="mot-actions"><button type="button" class="btn-bord" id="fm-essayer">Essayer</button><button type="button" class="btn-or" id="fm-acheter"></button></div>
    <button type="button" class="btn-bord mot-fermer" data-fermer>Fermer</button>
  </div>
</div>

<section class="vue vue-boutique vue-brocanteur" id="vue-brocanteur" hidden aria-label="Le Brocanteur">
  {tete('brocanteur', 'Le Brocanteur', 'dis-lui ce que tu cherches')}
  <div class="bro-scene">
    {brocanteur_svg()}
    <p class="bulle bulle-d">J’ai 12 chaises pour toi, fais ton choix&nbsp;!</p>
  </div>
  <label class="bro-recherche"><span class="sr">Que cherches-tu ?</span>{ICO['loupe']}<input type="search" id="bro-q" value="chaise" placeholder="Que cherches-tu ?"></label>
  <div class="genres">{genres}</div>
  <div class="bro-resultats">{chaises}</div>
</section>"""
    page('p3-village.html', 'Mon village · la ruelle', 'boutique', c)
    h = (ICI / 'p3-village.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique page-village page-ruelle">')
    # les livres du jour sont dessinés sur place, à partir de leurs 2 couleurs (une seconde fois quand la police est arrivée)
    h = h.replace('<script src="app.js"></script>', '''<script src="app.js"></script>
<script src="livres-2-couleurs.js"></script>
<script>
{
  const livres = () => document.querySelectorAll('[data-livre2]').forEach((e) => { e.innerHTML = Livres2.dessine({ design: 'medaillon', c1: e.dataset.c1, c2: e.dataset.c2, nom: e.dataset.livre2 }); });
  livres();
  document.fonts?.load('700 20px Cinzel').then(livres, () => {});

  // l'étal de tissus : toucher un rouleau ouvre sa fiche
  const $ = (i) => document.getElementById(i);
  document.querySelectorAll('[data-tissu]').forEach((b) => b.addEventListener('click', () => {
    const n = b.dataset.tissu, prix = +b.dataset.prix;
    $('fm-image').src = b.querySelector('img').src; $('fm-titre').textContent = n;
    $('fm-prix').textContent = prix ? prix + ' 🪙' : 'À toi ✓';
    $('fm-essayer').dataset.demo = 'Essaie « ' + n + ' » dans ta pièce : murs, sols ou murets.';
    $('fm-acheter').textContent = prix ? 'Acheter' : 'Le poser';
    $('fm-acheter').dataset.demo = prix ? 'Achète « ' + n + ' » pour ' + prix + ' pièces. Le motif est à toi pour toujours.' : 'Ouvre ta pièce pour poser « ' + n + ' ».';
    $('feuille-tissu').hidden = false; $('fm-essayer').focus();
  }));
}
</script>''')
    (ICI / 'p3-village.html').write_text(h.replace('href="boutique.html"', 'href="p3-village.html"'), encoding='utf-8')

    # pièces détachées réutilisables ; Célestine et ses livres sont dans objets/celestine*.webp, la souris et ses tissus dans objets/motifs-*.webp ; les devantures de face sont dans objets/devanture-*.webp
    dos = ICI / 'svg' / 'ruelle'; dos.mkdir(parents=True, exist_ok=True)
    def svg_seul(nom, w, h, contenu):
        (dos / nom).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{contenu}</svg>\n', encoding='utf-8')
    def sans_classe(s):
        return s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    svg_seul('brocanteur.svg', 200, 390, sans_classe(brocanteur_svg(True)))
    svg_seul('livre-ouvert.svg', 360, 230, f'''<path d="M10 20 Q100 4 180 20 Q260 4 350 20 V214 Q260 198 180 214 Q100 198 10 214Z" fill="#8A4A2A" {T2}/>
<path d="M18 22 Q100 10 180 26 V206 Q100 192 18 206Z" fill="#FFF8EF" {T}/><path d="M342 22 Q260 10 180 26 V206 Q260 192 342 206Z" fill="#FFF8EF" {T}/>
<path d="M180 26 V206" stroke="#C9B89A" stroke-width="3"/>''')
