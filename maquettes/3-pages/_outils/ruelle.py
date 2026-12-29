"""Proposition 3 : Mon village, « La ruelle des boutiques ».

Le décor est une image (objets/ruelle.webp) dessinée en perspective par ruelle_scene.py ; ici, la page :
les zones à toucher par-dessus le décor, et l'intérieur des trois boutiques (Célestine et ses livres,
le Tapissier, le Brocanteur). Appelé par generer.py : ruelle.construire(globals()).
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
                     for x, y, q, d in ((115, 582, 78, 0), (640, 582, 78, 1.1), (270, 652, 52, .6), (486, 652, 52, 1.9), (209, 628, 52, 2.3), (526, 726, 50, 1.5), (227, 553, 42, .9)))
    return f"""<svg class="place ruelle-dessin" viewBox="0 0 756 1344" preserveAspectRatio="xMidYMid slice" aria-labelledby="v-t">
  <defs><radialGradient id="ru-lum"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".6"/><stop offset=".4" stop-color="#FFB850" stop-opacity=".22"/><stop offset="1" stop-color="#FF9A3A" stop-opacity="0"/></radialGradient></defs>
  <image href="objets/ruelle.webp" width="756" height="1344" preserveAspectRatio="none"/>
  <g aria-hidden="true">{lueurs}<g class="ru-zz"><text x="436" y="496">z</text><text x="445" y="484">z</text><text x="456" y="470">z</text></g></g>
  {boutique('celestine', 'La Boutique de Célestine', 'livres du jour', '252,556 504,556 504,852 252,852', nouveau)}
  {boutique('tapissier', 'Le Tapissier', 'motifs pour murs et sols', '0,634 192,560 196,820 208,860 150,940 122,1006 0,1100', deux)}
  {boutique('brocanteur', 'Le Brocanteur', 'dénicher un objet', '756,634 564,560 560,820 548,860 606,950 652,1026 756,1100', '')}
</svg>"""


# ------------------------------------------------------------------ personnages
def celestine_svg(pied=False):
    """Célestine : magicienne douce d'âge mûr, cheveux argentés en chignon avec une étoile,
    lunettes rondes, robe bleu nuit brodée d'étoiles dorées."""
    corps_bas = ''
    if pied:
        corps_bas = (f'<path d="M58 210 Q50 300 40 372 H160 Q150 300 142 210Z" fill="#26335E" {T2}/>'
                     + ''.join(f'<path d="M{x} {y} l2 -5 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2Z" fill="#E6B85C"/>' for x, y in ((70, 260), (110, 300), (130, 250), (80, 330), (124, 345), (96, 240)))
                     + f'<path d="M40 372 Q100 384 160 372" fill="none" stroke="#E6B85C" stroke-width="3"/>'
                     + f'<ellipse cx="80" cy="376" rx="14" ry="6" fill="#3A2620"/><ellipse cx="122" cy="376" rx="14" ry="6" fill="#3A2620"/>')
    return f"""<svg class="perso-celestine" viewBox="0 0 200 {390 if pied else 230}" aria-hidden="true">
  {corps_bas}
  <path d="M40 230 Q42 150 70 136 H130 Q158 150 160 230Z" fill="#26335E" {T2}/>
  <path d="M70 136 Q100 176 130 136" fill="#1B2548" {T}/>
  <path d="M86 140 L100 168 L114 140" fill="none" stroke="#E6B85C" stroke-width="2.4"/>
  {''.join(f'<path d="M{x} {y} l2 -5 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2Z" fill="#E6B85C"/>' for x, y in ((60, 180), (132, 172), (76, 210), (120, 205), (146, 214), (52, 214)))}
  <path d="M44 200 Q30 150 52 120" fill="none" stroke="#B58AD6" stroke-width="10" stroke-linecap="round" opacity=".55"/>
  <rect x="90" y="118" width="20" height="22" fill="#F2C9A8" {T}/>
  <ellipse cx="100" cy="96" rx="34" ry="38" fill="#F7D4B6" {T2}/>
  <path d="M64 96 Q60 50 100 46 Q140 50 136 96 Q132 70 112 66 Q96 76 74 72 Q66 80 64 96Z" fill="#D8D8E4" {T2}/>
  <circle cx="100" cy="40" r="18" fill="#D8D8E4" {T2}/>
  <path d="M90 34 Q100 28 110 34" fill="none" stroke="#B8B8C8" stroke-width="1.6"/>
  <path d="M116 28 l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3Z" fill="#FFD76A" {T}/>
  <circle cx="86" cy="98" r="10" fill="#FFF8EF" fill-opacity=".35" stroke="#C9A04A" stroke-width="2"/>
  <circle cx="114" cy="98" r="10" fill="#FFF8EF" fill-opacity=".35" stroke="#C9A04A" stroke-width="2"/>
  <path d="M96 98 H104" stroke="#C9A04A" stroke-width="2"/>
  <path d="M81 99 q5 -4 10 0 M109 99 q5 -4 10 0" fill="none" stroke="{ENCRE}" stroke-width="2" stroke-linecap="round"/>
  <path d="M80 84 q6 -3 12 0 M108 84 q6 -3 12 0" fill="none" stroke="#A8A8B8" stroke-width="2" stroke-linecap="round"/>
  <path d="M100 102 q-3 8 1 10" fill="none" stroke="#D89A80" stroke-width="1.6"/>
  <path d="M90 118 Q100 126 110 118" fill="none" stroke="#B85A60" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="78" cy="112" r="6" fill="#F2A8A8" opacity=".55"/><circle cx="122" cy="112" r="6" fill="#F2A8A8" opacity=".55"/>
  <circle cx="64" cy="106" r="3" fill="#FFD76A" {T}/><circle cx="136" cy="106" r="3" fill="#FFD76A" {T}/>
</svg>"""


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


def livre_ferme(coul, coul_fonce, nom, nouveau=False):
    """Un livre fermé debout : couverture, dos, tranche des pages, coins dorés, cachet de cire, étiquette."""
    ruban = ('<g transform="translate(70 6) rotate(30)"><rect x="-18" y="-7" width="44" height="14" fill="#C0394F" stroke="#3A2620" stroke-width="1.2"/>'
             '<text x="4" y="4" text-anchor="middle" class="livre-new">NEW</text></g>' if nouveau else '')
    return f"""<svg class="livre-dessin" viewBox="0 0 100 132" aria-hidden="true">
  <ellipse cx="52" cy="128" rx="44" ry="4" fill="#000" opacity=".3"/>
  <path d="M86 8 H92 Q96 8 96 12 V122 Q96 126 92 126 H86Z" fill="#FFF8EF" {T}/>
  <path d="M88 14 V120 M91 14 V120" stroke="#E0D4C0" stroke-width="1"/>
  <rect x="8" y="4" width="82" height="122" rx="5" fill="{coul}" {T2}/>
  <rect x="8" y="4" width="14" height="122" rx="4" fill="{coul_fonce}" {T}/>
  <path d="M10 22 H22 M10 108 H22" stroke="#E6B85C" stroke-width="2.4"/>
  <rect x="27" y="10" width="57" height="110" rx="3" fill="none" stroke="#E6B85C" stroke-width="1.4"/>
  <path d="M76 4 H90 V18 Z M76 126 H90 V112 Z" fill="#E6B85C" {T}/>
  <rect x="31" y="40" width="49" height="24" rx="3" fill="#FFF8EF" {T}/>
  <foreignObject x="31" y="40" width="49" height="24"><div xmlns="http://www.w3.org/1999/xhtml" class="livre-nom">{nom}</div></foreignObject>
  <circle cx="56" cy="92" r="11" fill="#9E3346" {T}/><circle cx="56" cy="92" r="7" fill="none" stroke="#C0475B" stroke-width="1.6"/>
  <path d="M56 86 l1.6 4 l4 1.6 l-4 1.6 l-1.6 4 l-1.6 -4 l-4 -1.6 l4 -1.6Z" fill="#E6B85C"/>
  <path d="M50 102 l-3 9 l5 -3 l3 4 l1 -10Z" fill="#9E3346" {T}/>
  {ruban}
</svg>"""


# ------------------------------------------------------------------ la page
def construire(g):
    img, S, ICO, page, ICI = g['img'], g['S'], g['ICO'], g['page'], g['ICI']
    O = 'objets/'

    def tete(cle, nom, sous, retour='vue-place', libelle='‹ La ruelle'):
        attr = 'data-retour' if retour == 'vue-place' else f'data-ouvrir="{retour}"'
        return (f'<div class="vue-tete"><button class="vue-retour" type="button" {attr}>{libelle}</button>'
                f'<div class="vue-titre"><span><b>{nom}</b><small>{sous}</small></span></div></div>')

    LIVRES = [('#26335E', '#1B2548', 'Constellation', True), ('#9E3346', '#6A2436', 'Champignons', False),
              ('#3E7C59', '#24503A', 'Chambre de fée', False), ('#5A3E78', '#3A2650', 'Sorcière', False),
              ('#C8693E', '#8A4A2A', 'Cottage anglais', False), ('#1F6B70', '#134548', 'Conte oriental', True)]
    livres = ''.join(f'<button class="livre" type="button" data-ouvrir="vue-livre" aria-label="Ouvrir le livre {n}">{livre_ferme(c, cf, n, nv)}</button>'
                     if n == 'Constellation' else
                     f'<button class="livre" type="button" data-demo="Ouvre le livre « {n} » (même écran que Constellation)." aria-label="Livre {n}">{livre_ferme(c, cf, n, nv)}</button>'
                     for c, cf, n, nv in LIVRES)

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

    MOTIFS = [('Fleurs poudrées', 'repeating-linear-gradient(45deg,#F2C6D0 0 9px,#F7A8B8 9px 12px)', '120 🪙'),
              ('Rayures nuit', 'repeating-linear-gradient(90deg,#26335E 0 10px,#E6B85C 10px 12px)', 'À toi ✓'),
              ('Damier crème', 'conic-gradient(#FFF8EF 25%,#C99A64 0 50%,#FFF8EF 0 75%,#C99A64 0) 0 0/24px 24px', '90 🪙'),
              ('Pluie d’étoiles', 'radial-gradient(#FFD76A 2px,transparent 3px) 0 0/16px 16px,#2A1B3D', '150 🪙'),
              ('Écailles sauge', 'radial-gradient(circle at 50% 100%,#8FAE8B 0 9px,#6E9A6A 9px 10px,transparent 11px) 0 0/20px 12px,#FFF8EF', '110 🪙'),
              ('Parquet miel', 'repeating-linear-gradient(90deg,#C99A64 0 18px,#A8794C 18px 20px)', 'À toi ✓'),
              ('Pois roses', 'radial-gradient(#F7A8B8 3px,transparent 4px) 0 0/14px 14px,#FFF8EF', '80 🪙'),
              ('Tomettes', 'conic-gradient(from 45deg,#C8693E 25%,#D9804E 0 50%,#C8693E 0 75%,#D9804E 0) 0 0/22px 22px', '100 🪙')]
    motifs = ''.join(f'''<article class="carte motif-carte"><div class="motif-apercu" style="background:{bg}"></div>
      <b>{n}</b><span class="{"motif-a-toi" if "✓" in p else "motif-prix"}">{p}</span>
      <button class="btn-bord motif-essayer" type="button" data-demo="Essaie « {n} » dans ta pièce : murs, sols ou murets.">👁 Essayer</button></article>''' for n, bg, p in MOTIFS)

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

<section class="vue vue-boutique vue-celestine" id="vue-celestine" hidden aria-label="La Boutique de Célestine">
  {tete('celestine', 'La Boutique de Célestine', 'les livres changent à minuit')}
  <div class="cel-scene">
    <div class="cel-fond" aria-hidden="true"></div>
    {celestine_svg()}
    <div class="cel-comptoir" aria-hidden="true"></div>
    <p class="bulle">Mes livres sont bien réveillés ce matin&nbsp;!</p>
  </div>
  <h3 class="titre-section">Les livres du jour</h3>
  <div class="etagere-livres">{livres}</div>
  <button class="btn-or" type="button" data-demo="Ouvre la bibliothèque : tous les livres de Célestine, rangés par collections.">Voir tous les livres</button>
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

<section class="vue vue-boutique vue-tapissier" id="vue-tapissier" hidden aria-label="Le Tapissier">
  {tete('tapissier', 'Le Tapissier', 'motifs pour murs, sols et murets')}
  <div class="tap-scene" aria-hidden="true">{''.join(f'<span class="rouleau" style="--c:{c1};--c2:{c2}"></span>' for c1, c2 in (('#F7A8B8', '#fff'), ('#7FB0E0', '#FFF8EF'), ('#E6B85C', '#9E3346'), ('#8FAE8B', '#FFF8EF'), ('#B58AD6', '#fff'), ('#C8693E', '#FFE3A3'), ('#26335E', '#E6B85C')))}<span class="echantillons"></span></div>
  <p class="vue-note">Les motifs se posent partout : murs, sols et murets. Touche « Essayer » pour le voir dans ta pièce.</p>
  <div class="motifs-grille">{motifs}</div>
</section>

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
    (ICI / 'p3-village.html').write_text(h.replace('href="boutique.html"', 'href="p3-village.html"'), encoding='utf-8')

    # pièces détachées réutilisables (personnages, livres) ; les devantures de face sont dans objets/devanture-*.webp
    dos = ICI / 'svg' / 'ruelle'; dos.mkdir(parents=True, exist_ok=True)
    def svg_seul(nom, w, h, contenu):
        (dos / nom).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{contenu}</svg>\n', encoding='utf-8')
    def sans_classe(s):
        return s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    svg_seul('celestine.svg', 200, 390, sans_classe(celestine_svg(True)))
    svg_seul('brocanteur.svg', 200, 390, sans_classe(brocanteur_svg(True)))
    for c1, c2, n, nv in LIVRES:
        svg_seul(f'livre-{n.lower().replace(" ", "-").replace("é", "e").replace("è", "e")}.svg', 100, 132, sans_classe(livre_ferme(c1, c2, n, nv)).replace('<foreignObject', '<!--').replace('</foreignObject>', '-->'))
    svg_seul('livre-ouvert.svg', 360, 230, f'''<path d="M10 20 Q100 4 180 20 Q260 4 350 20 V214 Q260 198 180 214 Q100 198 10 214Z" fill="#8A4A2A" {T2}/>
<path d="M18 22 Q100 10 180 26 V206 Q100 192 18 206Z" fill="#FFF8EF" {T}/><path d="M342 22 Q260 10 180 26 V206 Q260 192 342 206Z" fill="#FFF8EF" {T}/>
<path d="M180 26 V206" stroke="#C9B89A" stroke-width="3"/>''')
