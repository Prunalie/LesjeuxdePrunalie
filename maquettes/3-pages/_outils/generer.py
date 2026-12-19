"""Génère les pages HTML des maquettes « 3 pages ».

Les pages sont de simples fichiers HTML statiques : ce script évite seulement de recopier
la même barre du haut, la même barre d'onglets et les mêmes cartes dans chaque fichier.
Lancer depuis n'importe où :  python3 maquettes/3-pages/_outils/generer.py
"""
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
M = '../../stickers-iso/manoir/'   # illustrations du jeu, réutilisées telles quelles
S = 'svg/'                          # illustrations ajoutées pour les maquettes
ENCRE = '#1B0F14'
TRAIT = f'stroke="{ENCRE}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'

# ---------------------------------------------------------------- icônes
ICO = {
    'lettres': f'<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="8" width="26" height="18" rx="2.5" fill="#FBEFD2" {TRAIT}/><path d="M4 9.5 L16 18.5 L28 9.5" fill="none" {TRAIT}/><circle cx="16" cy="18.5" r="3.6" fill="#9E3346"/></svg>',
    'nouveautes': '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M14 3 Q15 12 26 14 Q15 16 14 25 Q13 16 2 14 Q13 12 14 3Z" fill="#FFE08A" stroke="#1B0F14" stroke-width="2" stroke-linejoin="round"/><path d="M25 20 Q25.6 24 29 24.5 Q25.6 25 25 29 Q24.4 25 21 24.5 Q24.4 24 25 20Z" fill="#FFE08A"/></svg>',
    'parametres': '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3 L19 6 L23 5 L24 9 L28 11 L26 15 L28 19 L24 21 L23 25 L19 24 L16 28 L13 24 L9 25 L8 21 L4 19 L6 15 L4 11 L8 9 L9 5 L13 6Z" fill="#9C84D6" stroke="#1B0F14" stroke-width="1.8" stroke-linejoin="round"/><circle cx="16" cy="15.5" r="4.5" fill="#2A1840" stroke="#1B0F14" stroke-width="1.6"/></svg>',
    'aujourdhui': f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M12 6 H28 V16 Q28 26 20 26 Q12 26 12 16Z" fill="#F2B84B" {TRAIT}/><path d="M12 9 H6 Q6 18 12.5 18 M28 9 H34 Q34 18 27.5 18" fill="none" {TRAIT}/><path d="M20 26 V30 M14 35 H26 L25 30 H15Z" fill="#C98B1B" {TRAIT}/><path d="M20 10 Q20.8 15 25 16 Q20.8 17 20 22 Q19.2 17 15 16 Q19.2 15 20 10Z" fill="#FFF1B8"/></svg>',
    'manoir': f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M7 19 H33 V35 H7Z" fill="#FBEFD2" {TRAIT}/><path d="M4 20 L20 6 L36 20Z" fill="#7A2F3F" {TRAIT}/><path d="M28 12 V6 H32 V16" fill="#8A5A3A" {TRAIT}/><path d="M17 35 V27 Q17 23 20 23 Q23 23 23 27 V35Z" fill="#8A5A3A" {TRAIT}/><rect x="10" y="23" width="5" height="5" fill="#FFD76A" {TRAIT}/><rect x="25" y="23" width="5" height="5" fill="#FFD76A" {TRAIT}/><circle cx="20" cy="15" r="2.4" fill="#FFD76A" stroke="#1B0F14" stroke-width="1.5"/></svg>',
    'boutique': f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M8 14 H32 L34 36 H6Z" fill="#9E3346" {TRAIT}/><path d="M14 14 Q14 5 20 5 Q26 5 26 14" fill="none" {TRAIT}/><path d="M20 19 Q21 25 27 26 Q21 27 20 33 Q19 27 13 26 Q19 25 20 19Z" fill="#F4D58A"/><path d="M8 14 H32 L32.4 18 H7.6Z" fill="#7A2F3F"/></svg>',
    'palmares': '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M13 4 L20 16 L27 4" fill="none" stroke="#9E3346" stroke-width="5"/><circle cx="20" cy="25" r="11" fill="#F2B84B" stroke="#1B0F14" stroke-width="2"/><circle cx="20" cy="25" r="6.5" fill="none" stroke="#C98B1B" stroke-width="2"/><path d="M20 20 L21.6 23.4 L25 23.8 L22.4 26 L23.2 29.4 L20 27.6 L16.8 29.4 L17.6 26 L15 23.8 L18.4 23.4Z" fill="#FFF1B8"/></svg>',
    'loupe': '<svg viewBox="0 0 32 32" aria-hidden="true" width="26" height="26"><circle cx="13" cy="13" r="8" fill="#BFE3F5" stroke="#1B0F14" stroke-width="2.4"/><path d="M19 19 L27 27" stroke="#8A5A3A" stroke-width="4.5" stroke-linecap="round"/><path d="M9 10 Q11 8 14 8" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
    'papier-peint': f'<svg viewBox="0 0 52 52" aria-hidden="true"><rect x="16" y="4" width="20" height="40" rx="10" fill="#F2C6D0" {TRAIT}/><path d="M20 12 l3 3 l3 -3 l3 3 M20 22 l3 3 l3 -3 l3 3 M20 32 l3 3 l3 -3 l3 3" stroke="#fff" stroke-width="1.8" fill="none"/><path d="M26 44 V48 H44 V30" fill="none" {TRAIT}/></svg>',
    'sol': f'<svg viewBox="0 0 52 52" aria-hidden="true"><path d="M4 30 L26 18 L48 30 L26 42Z" fill="#C99A64" {TRAIT}/><path d="M15 24 L37 36 M26 18 L26 18 M15 36 L37 24" stroke="#8A5A3A" stroke-width="1.6"/><path d="M4 30 V34 L26 46 V42Z M26 46 L48 34 V30" fill="#8A5A3A" {TRAIT}/></svg>',
    'sur-mesure': f'<svg viewBox="0 0 52 52" aria-hidden="true"><rect x="6" y="10" width="28" height="34" rx="2" fill="#BFE3CF" {TRAIT}/><path d="M10 16 h20 M10 24 h20 M10 32 h14" stroke="#3E7C59" stroke-width="2"/><path d="M30 44 L46 12" stroke="#E6B85C" stroke-width="7" stroke-linecap="round"/><path d="M30 44 L46 12" stroke="#1B0F14" stroke-width="1.4" stroke-dasharray="2 4"/></svg>',
    'crayon': f'<svg viewBox="0 0 52 52" aria-hidden="true"><path d="M10 42 L14 30 L36 8 L44 16 L22 38Z" fill="#F2B84B" {TRAIT}/><path d="M10 42 L14 30 L22 38Z" fill="#FBEFD2" {TRAIT}/><path d="M36 8 L44 16 L40 20 L32 12Z" fill="#E58CA0" {TRAIT}/></svg>',
    'retouche': f'<svg viewBox="0 0 52 52" aria-hidden="true"><path d="M8 40 L30 18" stroke="#8A5A3A" stroke-width="6" stroke-linecap="round"/><path d="M30 18 L40 8 L44 12 L34 22Z" fill="#B58AD6" {TRAIT}/><path d="M38 30 Q39 36 45 37 Q39 38 38 44 Q37 38 31 37 Q37 36 38 30Z" fill="#F4D58A"/><path d="M14 10 Q14.6 13 18 13.5 Q14.6 14 14 17 Q13.4 14 10 13.5 Q13.4 13 14 10Z" fill="#F4D58A"/></svg>',
}

def img(src, cls='', alt='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{src}" alt="{alt}" loading="lazy"{extra}>'

RUBAN = img(M + 'accueil/ruban-grimoire.svg', 'ruban-avenir')

# ---------------------------------------------------------------- squelette
def haut(courrier=2):
    p = f'<span class="pastille">{courrier}</span>' if courrier else ''
    return f'''<header class="haut">
  <a class="haut-solde" href="boutique.html" aria-label="9 650 pièces et 9 étoiles">9 650 <span class="piece" aria-hidden="true"></span><span class="sep" aria-hidden="true">|</span>9 <span class="etoile" aria-hidden="true">★</span></a>
  <div class="haut-boutons">
    <button class="haut-btn" type="button" aria-label="Boîte aux lettres, {courrier} nouveaux messages" data-demo="Ouvre la boîte aux lettres (messages et pièces offertes).">{ICO['lettres']}{p}</button>
    <button class="haut-btn" type="button" aria-label="Nouveautés" data-demo="Ouvre la page des nouveautés du jeu.">{ICO['nouveautes']}</button>
    <button class="haut-btn" type="button" id="btnParametres" aria-label="Paramètres" aria-haspopup="dialog">{ICO['parametres']}</button>
    <a class="haut-btn fee-btn" href="aujourdhui-nouvelle-joueuse.html" aria-label="Visite guidée avec la fée">{img(S + 'fee.svg')}<span class="q" aria-hidden="true">?</span></a>
  </div>
</header>'''

PARAMETRES = '''<div class="feuille-voile" id="parametres" hidden>
  <div class="feuille" role="dialog" aria-modal="true" aria-labelledby="param-titre">
    <h2 id="param-titre">Paramètres</h2>
    <ul>
      <li><button type="button" data-demo="Change de pseudo.">👤 Mon pseudo · Lila</button></li>
      <li><button type="button" data-demo="Choisis l'apparence du jeu.">🎨 Apparence</button></li>
      <li><button type="button" data-demo="Relance la visite guidée de la fée.">✨ Revoir la visite guidée</button></li>
      <li><button type="button" data-demo="Règle les animations.">🌙 Animations douces</button></li>
    </ul>
    <button type="button" class="btn-bord admin" style="width:100%" data-demo="Réservé à l'administratrice : ouvre le Menu admin (atelier, coffre, joueuses, concours…).">🔑 Menu admin</button>
    <button type="button" class="btn-bord" style="width:100%;margin-top:10px" data-fermer>Fermer</button>
  </div>
</div>'''

def onglets(actif):
    def o(cle, href, nom, pastille=''):
        cur = ' aria-current="page"' if cle == actif else ''
        p = f'<span class="pastille" aria-label="{pastille} à faire">{pastille}</span>' if pastille else ''
        return f'<a class="onglet" href="{href}"{cur}><span class="onglet-ico">{ICO[cle]}</span>{nom}{p}</a>'
    return f'''<nav class="onglets" aria-label="Pages du jeu"><div class="onglets-rang">
  {o('aujourdhui', 'aujourdhui-matin.html', 'Aujourd’hui')}
  {o('manoir', 'manoir-cases.html', 'Mon manoir')}
  {o('boutique', 'boutique.html', 'Boutique')}
</div></nav>'''

def page(fichier, titre, onglet, corps, apres=''):
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titre} · Mon manoir enchanté</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:wght@600;700&family=Nunito:wght@700;800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="appli">
{haut()}
<main class="contenu">
{corps}
</main>
{apres}
</div>
{onglets(onglet)}
{PARAMETRES}
<p class="message" id="message" role="status" hidden></p>
<script src="app.js"></script>
</body>
</html>
'''
    (ICI / fichier).write_text(html, encoding='utf-8')

# ---------------------------------------------------------------- Aujourd'hui
def chouette(faite):
    if faite:
        return f'''<section class="carte chouette faite" aria-label="Bourse du matin">
  <div class="chouette-fenetre">{img(M + 'accueil/scene.svg', 'scene')}{img(M + 'accueil/chouette-sieste.svg', 'chouette-oiseau', 'La chouette fait la sieste')}<span class="zz" aria-hidden="true">z</span></div>
  <div>
    <p class="chouette-bonjour">Bonjour Lila</p>
    <p class="chouette-texte">Bourse récoltée : +300 🪙.<br>La chouette revient demain matin.</p>
    <span class="puce fait">✓ Série de 4 jours</span>
  </div>
</section>'''
    return f'''<section class="carte chouette attend" aria-label="Bourse du matin">
  <div class="chouette-fenetre">{img(M + 'accueil/scene.svg', 'scene')}{img(M + 'accueil/chouette.svg', 'chouette-oiseau', 'La chouette t’attend avec ta bourse')}</div>
  <div>
    <div class="etat-attend">
      <p class="chouette-bonjour">Bonjour Lila</p>
      <p class="chouette-texte">La chouette t’apporte ta bourse : <b>300 🪙</b> · série de 3 jours.</p>
      <button class="btn-or" type="button" data-ouvrir-bourse>Ouvrir la bourse</button>
    </div>
    <div class="etat-fait" hidden>
      <p class="chouette-bonjour">Bonjour Lila</p>
      <p class="chouette-texte">Bourse récoltée : +300 🪙.<br>La chouette revient demain matin.</p>
    </div>
  </div>
</section>'''

INGR = [('bourse', 'Bourse', '#chouette'), ('conseil', 'Conseil', '#demain'), ('idee', 'Idée', '#demain'), ('duels', 'Duels', '#hier')]

def potion(etats, note):
    """etats : dict ingrédient -> 'fait' | 'offert' | ''"""
    n = sum(1 for v in etats.values() if v)
    lis = ''
    for cle, nom, ancre in INGR:
        e = etats.get(cle, '')
        src = S + f'ingredient-{cle}' + ('' if e else '-vide') + '.svg'
        etat = {'fait': ' ✓', 'offert': ' 🎁'}.get(e, '')
        aria = {'fait': 'fait', 'offert': 'offert', '': 'à faire'}[e]
        lis += f'<li class="ingredient {e}" data-ingredient="{cle}"><img src="{src}" alt="">{nom}{etat}<span class="sr"> : {aria}</span></li>'
    pleine = ' pleine' if n == 4 else ''
    return f'''<section class="carte potion{pleine}" aria-label="Potion du jour : {n} ingrédients sur 4">
  {img(S + f'potion-{n}.svg', 'potion-flacon')}
  <div>
    <div class="potion-tete"><span class="potion-titre">Potion du jour</span><span class="potion-compte">{n} / 4</span></div>
    <ul class="potion-ingredients">{lis}</ul>
    <div class="potion-pied"><span>{note}</span><a href="manoir-cases.html#potions">Étagère 3/7 ›</a></div>
  </div>
</section>'''

def frise(soir=False):
    demain = 'Atelier d’artiste' if soir else '?'
    return f'''<h2 class="titre-section">Le concours <small>un thème vit 3 jours</small></h2>
<ol class="frise" aria-label="Un thème passe par trois jours">
  <li><a href="#hier"><span class="point">1</span><span class="jour">Hier</span><span class="quoi">on vote</span><span class="theme">Château</span></a></li>
  <li class="actif"><a href="#aujourdhui" aria-current="step"><span class="point">2</span><span class="jour">Aujourd’hui</span><span class="quoi">on décore</span><span class="theme">Soirée cinéma</span></a></li>
  <li><a href="#demain"><span class="point">3</span><span class="jour">Demain</span><span class="quoi">on choisit</span><span class="theme">{demain}</span></a></li>
</ol>'''

def atelier(publiee, reste):
    tete = f'''<div class="concours-tete"><div><div class="carte-moment">Aujourd’hui · L’atelier</div><h3 class="carte-titre">Décore ta pièce du jour</h3></div><span class="puce">⏳ {reste}</span></div>
  <div class="atelier-theme">
    <div class="atelier-nom"><small>THÈME DU JOUR</small><strong>Soirée cinéma</strong></div>
    {img(S + 'piece-cinema.svg', 'atelier-vignette', 'Exemple de pièce sur le thème')}
  </div>'''
    if publiee:
        return f'''<section class="carte concours-carte atelier" id="aujourdhui" aria-labelledby="t-atelier">
  {tete.replace('<h3 class="carte-titre">', '<h3 class="carte-titre" id="t-atelier">')}
  <div class="atelier-publiee">{img(S + 'piece-cinema.svg', '', 'Ta pièce publiée')}<div><strong>✓ Publiée</strong><span>Tu peux encore la modifier jusqu’à minuit.</span></div></div>
  <div class="atelier-infos"><span class="puce fait">+50 🪙 gagnées</span><span class="puce">23 pièces publiées</span></div>
  <a class="btn-bord" href="#" data-demo="Ouvre ta pièce du concours pour la retoucher.">Modifier ma pièce</a>
</section>'''
    return f'''<section class="carte concours-carte atelier" id="aujourdhui" aria-labelledby="t-atelier">
  {tete.replace('<h3 class="carte-titre">', '<h3 class="carte-titre" id="t-atelier">')}
  <div class="atelier-infos"><span class="puce">+50 🪙 pour participer</span><span class="puce">14 pièces publiées</span></div>
  <a class="btn-or" href="#" data-demo="Ouvre une pièce vide sur le thème « Soirée cinéma », avec tous tes objets.">Décorer ma pièce</a>
</section>'''

def galerie(fait, soir=False, offert=False):
    if soir:
        return f'''<section class="carte concours-carte" id="hier" aria-labelledby="t-hier">
  <div class="concours-tete"><div><div class="carte-moment">Hier · La galerie</div><h3 class="carte-titre" id="t-hier">Le gagnant est dévoilé !</h3></div><span class="puce fait">20 h</span></div>
  <div class="gagnant">
    <div class="gagnant-cadre">{img(S + 'coupe.svg', 'couronne')}{img(S + 'piece-chateau-1.svg', '', 'Pièce gagnante')}</div>
    <div><strong>Château</strong><span>Gagnée par <b>Rose</b> avec 64 votes.<br>Ta pièce : 7<sup>e</sup> sur 31.</span>
      {('<div style="margin-top:6px"><span class="puce offert">🎁 Ingrédient offert</span></div>' if offert else '')}</div>
  </div>
  <a class="btn-bord" href="palmares.html">🏅 Voir le classement</a>
</section>'''
    pts = ''.join(f'<span class="{"fait" if i < fait else ""}"></span>' for i in range(5))
    return f'''<section class="carte concours-carte" id="hier" aria-labelledby="t-hier">
  <div class="concours-tete"><div><div class="carte-moment">Hier · La galerie</div><h3 class="carte-titre" id="t-hier">Quelle pièce préfères-tu ?</h3></div><span class="puce">⏳ 20 h</span></div>
  <div class="duel">{img(S + 'piece-chateau-2.svg', '', 'Pièce A')}<span class="duel-vs">ou</span>{img(S + 'piece-chateau-3.svg', '', 'Pièce B')}</div>
  <div class="duels-compte"><span class="duels-points" aria-hidden="true">{pts}</span><span><b>{fait} duel{"s" if fait > 1 else ""} sur 5</b> · thème « Château »</span></div>
  <a class="btn-or moyen" href="#" data-demo="Ouvre les duels : touche ta pièce préférée, jamais la tienne.">{'Continuer mes duels' if fait else 'Faire mes duels'}</a>
</section>'''

def conseil(etat):
    """etat : 'ouvert' | 'envoye' | 'connu'"""
    if etat == 'connu':
        return f'''<section class="carte concours-carte" id="demain" aria-labelledby="t-demain">
  <div class="concours-tete"><div><div class="carte-moment">Demain · Le conseil</div><h3 class="carte-titre" id="t-demain">Le thème de demain est choisi</h3></div><span class="puce fait">20 h</span></div>
  <div class="conseil-theme">{img(M + 'conseil/cachet-de-cire.svg')}<div><small>DEMAIN, ON DÉCORE</small><strong>Atelier d’artiste</strong></div></div>
  <p class="carte-sous" style="margin:0 0 12px">Choisi par 38 joueuses. Prépare tes objets !</p>
  <a class="btn-bord" href="#" data-demo="Propose une idée de thème pour les prochains jours.">💡 Proposer une idée</a>
</section>'''
    if etat == 'envoye':
        ligne = f'{img(M + "conseil/enveloppe-scellee.svg")}<div><b>Bulletin envoyé ✓</b><br><span class="carte-sous">Tu peux le modifier jusqu’à 20 h.</span></div>'
        bouton = '<a class="btn-bord" href="#" data-demo="Ouvre ton bulletin pour changer l’ordre de tes 3 favoris.">Voir mon bulletin</a>'
    else:
        ligne = f'{img(M + "conseil/enveloppe-a-remplir.svg")}<div><b>8 propositions</b> à classer<br><span class="carte-sous">Tes 3 favorites : 3, 2 et 1 ♥.</span></div>'
        bouton = '<a class="btn-or moyen" href="#" data-demo="Ouvre le classement des 8 propositions (glisser ou flèches).">Classer mes 3 favoris</a>'
    return f'''<section class="carte concours-carte" id="demain" aria-labelledby="t-demain">
  <div class="concours-tete"><div><div class="carte-moment">Demain · Le conseil</div><h3 class="carte-titre" id="t-demain">Choisis le thème de demain</h3></div><span class="puce">⏳ 20 h</span></div>
  <div class="conseil-etat">{ligne}</div>
  <div class="boutons-2" style="grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)">{bouton}<a class="btn-bord" href="#" data-demo="Ouvre le formulaire « Proposer une idée ».">💡 Une idée</a></div>
</section>'''

PALMARES = f'<a class="lien-ligne" href="palmares.html"><span style="width:38px;height:38px;flex:none">{ICO["palmares"]}</span><span><strong>Palmarès</strong><span>Résultats et historique des concours</span></span><span class="chevron" aria-hidden="true">›</span></a>'

def bandeau_avent():
    return f'''<a class="bandeau" href="#" data-demo="Ouvre le cabinet de l’Avent (25 tiroirs).">
  {img(M + 'evenements/guirlande-sapin.svg', 'bandeau-guirlande')}
  {img(M + 'evenements/tiroir-du-jour.svg', 'bandeau-tiroir')}
  <span><span class="bandeau-titre">Calendrier de l’Avent</span><br><span class="bandeau-sous">Le tiroir du 19 t’attend · encore 6 jours</span></span>
  <span class="chevron" aria-hidden="true" style="color:#F4D58A;font:700 22px Cinzel,serif">›</span>
</a>'''

def aujourdhui(fichier, titre, etat, avent=False, nouvelle=False):
    if etat == 'matin':
        corps = [chouette(False), potion({}, 'Chaque action ajoute un ingrédient.'),
                 frise(), atelier(False, '15 h'), galerie(0), conseil('ouvert')]
    elif etat == 'apres-midi':
        corps = [chouette(True), potion({'bourse': 'fait', 'conseil': 'fait'}, 'Encore 2 ingrédients.'),
                 frise(), atelier(True, '9 h'), galerie(2), conseil('envoye')]
    else:  # soir
        corps = [chouette(True), potion({'bourse': 'fait', 'conseil': 'fait', 'idee': 'fait', 'duels': 'offert'}, 'Potion prête : elle rejoint ton étagère !'),
                 frise(True), atelier(True, '3 h 40'), galerie(2, True, True), conseil('connu')]
    if avent:
        corps.insert(1, bandeau_avent())
    corps.append(PALMARES)
    html = '\n'.join(corps)
    apres = ''
    if nouvelle:
        html = html.replace('class="carte concours-carte atelier"', 'class="carte concours-carte atelier fee-cible"')
        bulle = f'''<div class="fee-bulle" role="dialog" aria-labelledby="fee-t">
  <div class="fee-bulle-tete">{img(S + 'fee.svg')}<h2 id="fee-t">Bienvenue au manoir !</h2></div>
  <p>Chaque jour, un nouveau thème. Décore une pièce sur ce thème avec tes objets, puis publie-la avant minuit. Demain, toutes les joueuses voteront !</p>
  <div class="fee-bulle-pied"><span class="compte">Demain, je te présenterai<br>la galerie, puis le conseil.</span><button class="btn-bord" type="button" data-fermer-fee>J’ai compris</button></div>
</div>'''
        i = html.index('</section>', html.index('id="aujourdhui"')) + len('</section>')
        html = html[:i] + '\n' + bulle + html[i:]
        apres = '<div class="fee-voile" aria-hidden="true"></div>'
    page(fichier, titre, 'aujourdhui', html, apres)


# ---------------------------------------------------------------- Aujourd'hui sur un seul écran
def aujourdhui_ecran():
    ingr = ''.join(f'<li class="ingredient" data-ingredient="{c}"><img src="{S}ingredient-{c}-vide.svg" alt="{n} : à faire"></li>' for c, n, _ in INGR)
    def raccourci(src, nom, demo, pastille='', href='#'):
        p = f'<span class="pastille">{pastille}</span>' if pastille else ''
        d = f' data-demo="{demo}"' if demo else ''
        return f'<a class="e-raccourci" href="{href}"{d}><span class="e-raccourci-ico">{src}</span>{nom}{p}</a>'
    c = f'''<h1 class="sr">Aujourd’hui</h1>
<div class="e-rang">
  <section class="carte e-mini e-chouette attend" aria-label="Bourse du matin">
    <div class="e-mini-tete"><span class="e-hibou">{img(M + 'accueil/chouette.svg', 'chouette-oiseau', 'La chouette')}</span>
      <div class="etat-attend"><b>Ta bourse</b><span>300 🪙</span></div>
      <div class="etat-fait" hidden><b>Récoltée ✓</b><span>À demain matin</span></div></div>
    <div class="etat-attend"><button class="btn-or e-petit" type="button" data-ouvrir-bourse>Ouvrir</button></div>
    <div class="etat-fait" hidden><span class="puce fait e-plein">+300 🪙</span></div>
  </section>
  <a class="carte e-mini potion" href="#" data-demo="Ouvre la potion du jour et l’étagère des potions (3/7).">
    <div class="e-mini-tete">{img(S + 'potion-0.svg', 'potion-flacon e-flacon', '')}<div><b>Potion du jour</b><span><span class="potion-compte">0 / 4</span> ingrédients</span></div></div>
    <ul class="e-ingredients">{ingr}</ul>
  </a>
</div>

<section class="carte e-atelier" aria-labelledby="e-t-atelier">
  <div class="e-atelier-corps">
    <div class="e-atelier-texte">
      <div class="carte-moment">Aujourd’hui · L’atelier</div>
      <h2 class="e-theme" id="e-t-atelier"><small>Thème du jour</small>Soirée cinéma</h2>
      <div class="e-puces"><span class="puce">⏳ 15 h</span><span class="puce">+50 🪙</span></div>
    </div>
    {img(S + 'piece-cinema.svg', 'e-vignette', 'Exemple de pièce sur le thème')}
  </div>
  <a class="btn-or" href="#" data-demo="Ouvre une pièce vide sur le thème « Soirée cinéma », avec tous tes objets.">Décorer ma pièce</a>
</section>

<div class="e-rang">
  <section class="carte e-demi" aria-labelledby="e-t-hier">
    <div class="carte-moment">Hier · Galerie</div>
    <h2 class="e-titre" id="e-t-hier">Vote : Château</h2>
    <div class="e-duel">{img(S + 'piece-chateau-2.svg', '', '')}<span>ou</span>{img(S + 'piece-chateau-3.svg', '', '')}</div>
    <div class="e-ligne"><span class="duels-points" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>0/5 · 20 h</span></div>
    <a class="btn-or e-petit" href="#" data-demo="Ouvre les duels : touche ta pièce préférée, jamais la tienne.">Faire mes duels</a>
  </section>
  <section class="carte e-demi" aria-labelledby="e-t-demain">
    <div class="carte-moment">Demain · Conseil</div>
    <h2 class="e-titre" id="e-t-demain">Choisis le thème</h2>
    <div class="e-conseil">{img(M + 'conseil/enveloppe-a-remplir.svg', '', '')}<span><b>8 idées</b><br>à classer</span></div>
    <div class="e-ligne"><span>3, 2, 1 ♥ · 20 h</span></div>
    <a class="btn-or e-petit" href="#" data-demo="Ouvre le classement des 8 propositions.">Classer mes 3</a>
  </section>
</div>

<nav class="e-raccourcis" aria-label="Raccourcis">
  {raccourci(img(S + 'ingredient-idee.svg'), 'Une idée', 'Ouvre le formulaire « Proposer une idée » de thème.')}
  {raccourci(ICO['palmares'], 'Palmarès', '', '', 'palmares.html')}
  {raccourci(img(M + 'evenements/tiroir-du-jour.svg'), 'Avent', 'Ouvre le cabinet de l’Avent : le tiroir du 19 t’attend.', '1')}
  {raccourci(img(S + 'cadre-piece.svg'), 'Mes pièces', 'Ouvre « Mes pièces » (dans Mon manoir).')}
  {raccourci(img(S + 'grimoire-objets.svg'), 'Grimoire', 'Ouvre le grimoire des objets (dans Mon manoir).', '', 'manoir-cases.html')}
  {raccourci(img(S + 'chaudron.svg'), 'Potions', 'Ouvre l’étagère des potions : 3 sur 7.')}
  {raccourci(img(S + 'enveloppe-noel.svg'), 'Enveloppes', '', '', 'boutique.html')}
  {raccourci(ICO['loupe'], 'Chercher · 1★', 'Choisis n’importe quel objet contre 1 étoile (Boutique).')}
</nav>'''
    page('aujourdhui-ecran.html', 'Aujourd’hui · sur un écran', 'aujourdhui', c)
    h = (ICI / 'aujourdhui-ecran.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique">')
    (ICI / 'aujourdhui-ecran.html').write_text(h, encoding='utf-8')

# ---------------------------------------------------------------- Mon manoir sur un seul écran
def manoir_ecran():
    def vignette(src, nom):
        return f'<a class="m-vignette" href="#" data-demo="Ouvre la pièce « {nom} » pour la décorer.">{img(S + src, "", "")}<span>{nom}</span></a>'
    fioles = ''.join(img(M + f'potions/{f}.svg', 'pleine') for f in ('fiole-1-rond', 'fiole-2-haut', 'fiole-3-fiole')) + ''.join(img(M + 'potions/fiole-vide.svg') for _ in range(4))
    def raccourci(src, nom, demo, href='#'):
        d = f' data-demo="{demo}"' if demo else ''
        return f'<a class="e-raccourci" href="{href}"{d}><span class="e-raccourci-ico">{src}</span>{nom}</a>'
    c = f"""<h1 class="sr">Mon manoir</h1>
<section class="carte m-pieces" aria-labelledby="m-t-pieces">
  <div class="m-tete"><h2 class="e-titre m-grand" id="m-t-pieces">Mes pièces <small>7</small></h2><a class="m-lien" href="#" data-demo="Ouvre toutes tes pièces (liste complète, exporter une image).">Tout voir ›</a></div>
  <div class="m-vignettes">
    {vignette('piece-cinema.svg', 'Cinéma')}
    {vignette('piece-chateau-4.svg', 'Salon rose')}
    {vignette('piece-chateau-1.svg', 'Château')}
    {vignette('piece-chateau-2.svg', 'Bibliothèque')}
    {vignette('piece-chateau-3.svg', 'Chambre')}
    {vignette('piece-chateau-4.svg', 'Pâtisserie')}
    {vignette('piece-chateau-2.svg', 'Jardin')}
    <a class="m-vignette m-nouvelle" href="#" data-demo="Crée une nouvelle pièce vide."><span class="m-plus" aria-hidden="true">+</span><span>Nouvelle</span></a>
  </div>
</section>

<div class="e-rang">
  <a class="carte e-demi m-carte" href="#" data-demo="Ouvre le grimoire des objets : collection par thèmes, récompenses et doublons.">
    <h2 class="e-titre">Grimoire des objets</h2>
    <div class="m-illus">{img(S + 'grimoire-objets.svg', '', '')}</div>
    <div class="m-barre" role="img" aria-label="304 objets sur 957"><span style="width:32%"></span></div>
    <div class="e-ligne"><span>304 / 957</span><span>12 doublons</span></div>
  </a>
  <a class="carte e-demi m-carte" id="potions" href="#" data-demo="Ouvre l’étagère des potions et le chaudron : à 7 potions, un objet rare.">
    <h2 class="e-titre">Étagère des potions</h2>
    <div class="m-illus m-etagere">{img(M + 'potions/chaudron.svg', 'm-chaudron', '')}<span class="m-fioles">{fioles}</span></div>
    <div class="m-barre" role="img" aria-label="3 potions sur 7"><span style="width:43%"></span></div>
    <div class="e-ligne"><span>3 / 7</span><span>objet à 7</span></div>
  </a>
</div>

<div class="e-rang">
  <a class="carte m-bientot" href="#" data-demo="La grande maison arrive bientôt : plusieurs étages à décorer.">{img(S + 'boule-a-neige.svg', 'm-bientot-img', '')}<span><b>Grande maison</b><span>À venir</span></span></a>
  <a class="carte m-bientot" href="#" data-demo="Le grimoire des sortilèges arrive bientôt.">{img(S + 'grimoire-sortileges.svg', 'm-bientot-img', '')}<span><b>Sortilèges</b><span>À venir</span></span></a>
</div>

<nav class="e-raccourcis" aria-label="Raccourcis">
  {raccourci(img(S + 'coupe.svg'), 'Récompenses', 'Ouvre les récompenses de collection (thèmes complétés).')}
  {raccourci(img(S + 'enveloppe-rose.svg'), 'Doublons', 'Ouvre tes 12 doublons : échange-les contre des pièces.')}
  {raccourci(ICO['manoir'], 'Ma maison', 'Assemble tes pièces en une maison (ancien menu « Ma maison »).')}
  {raccourci(ICO['palmares'], 'Mes victoires', '', 'palmares.html')}
</nav>"""
    page('manoir-ecran.html', 'Mon manoir · sur un écran', 'manoir', c)
    h = (ICI / 'manoir-ecran.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique">')
    (ICI / 'manoir-ecran.html').write_text(h, encoding='utf-8')

# ---------------------------------------------------------------- Mon manoir · la grande maison au centre
def maison_svg():
    """La grande maison, dessinée en coupe : chaque alcôve montre une pièce de la joueuse."""
    def alcove(x, y, w, h, piece=None, nom=''):
        fond = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#2A1840"/>'
        if piece:
            dedans = f'<image href="{S}{piece}" x="{x+3}" y="{y+2}" width="{w-6}" height="{h-4}" preserveAspectRatio="xMidYMid meet"/>'
        else:
            cx, cy = x + w / 2, y + h / 2
            dedans = (f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="#E6B85C" stroke-width="2" stroke-dasharray="4 3"/>'
                      f'<path d="M{cx-5} {cy} H{cx+5} M{cx} {cy-5} V{cy+5}" stroke="#F4D58A" stroke-width="2.4" stroke-linecap="round"/>')
        cadre = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="none" stroke="#1B0F14" stroke-width="2.5"/><rect x="{x+1.5}" y="{y+1.5}" width="{w-3}" height="{h-3}" rx="2" fill="none" stroke="#E6B85C" stroke-width="1.2" opacity=".8"/>'
        return fond + dedans + cadre
    T = 'stroke="#1B0F14" stroke-width="2.5" stroke-linejoin="round"'
    return f"""<svg class="gm-dessin" viewBox="0 0 320 236" role="img" aria-label="Ta grande maison : 2 étages et un grenier, 5 pièces placées">
  <defs>
    <linearGradient id="gm-mur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7E9C4"/><stop offset="1" stop-color="#E2C99A"/></linearGradient>
    <linearGradient id="gm-toit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E3A4C"/><stop offset="1" stop-color="#6A2436"/></linearGradient>
    <radialGradient id="gm-halo"><stop offset="0" stop-color="#F4D58A" stop-opacity=".35"/><stop offset="1" stop-color="#F4D58A" stop-opacity="0"/></radialGradient>
  </defs>
  <ellipse cx="160" cy="130" rx="170" ry="120" fill="url(#gm-halo)"/>
  <path d="M8 224 Q160 212 312 224 L312 236 L8 236Z" fill="#3E7C59" {T}/>
  <path d="M232 26 V8 H250 V44" fill="#8A5A3A" {T}/>
  <path d="M22 84 L160 14 L298 84Z" fill="url(#gm-toit)" {T}/>
  <path d="M34 80 L160 22 L286 80" fill="none" stroke="#E6B85C" stroke-width="2"/>
  <rect x="36" y="82" width="248" height="142" fill="url(#gm-mur)" {T}/>
  {alcove(130, 38, 60, 38, None)}
  <path d="M36 152 H284" stroke="#8A5A3A" stroke-width="6"/><path d="M36 152 H284" stroke="#1B0F14" stroke-width="1" opacity=".5"/>
  {alcove(48, 92, 70, 54, 'piece-cinema.svg')}
  {alcove(125, 92, 70, 54, 'piece-chateau-4.svg')}
  {alcove(202, 92, 70, 54, 'piece-chateau-1.svg')}
  {alcove(48, 160, 70, 56, 'piece-chateau-2.svg')}
  <path d="M140 224 V186 Q140 164 160 164 Q180 164 180 186 V224Z" fill="#8A5A3A" {T}/><circle cx="173" cy="196" r="2.6" fill="#F4D58A"/>
  <path d="M128 224 H192" stroke="#1B0F14" stroke-width="2.5"/>
  {alcove(202, 160, 70, 56, 'piece-chateau-3.svg')}
  <circle cx="22" cy="214" r="12" fill="#4E9A6C" {T}/><circle cx="298" cy="214" r="12" fill="#4E9A6C" {T}/>
</svg>"""

def manoir_maison():
    def vignette(src, nom):
        return f'<a class="m-vignette" href="#" data-demo="Ouvre la pièce « {nom} » pour la décorer.">{img(S + src, "", "")}<span>{nom}</span></a>'
    fioles = ''.join(img(M + f'potions/{f}.svg', 'pleine') for f in ('fiole-1-rond', 'fiole-2-haut', 'fiole-3-fiole')) + ''.join(img(M + 'potions/fiole-vide.svg') for _ in range(4))
    def raccourci(src, nom, demo, href='#', avenir=False):
        d = f' data-demo="{demo}"' if demo else ''
        r = '<span class="b-tag gm-avenir">À venir</span>' if avenir else ''
        return f'<a class="e-raccourci" href="{href}"{d}>{r}<span class="e-raccourci-ico">{src}</span>{nom}</a>'
    c = f"""<h1 class="sr">Mon manoir</h1>
<section class="carte gm" aria-labelledby="gm-t">
  <div class="gm-tete">
    <div><h2 class="e-titre gm-titre" id="gm-t">Ma grande maison</h2><span class="gm-sous">2 étages · grenier · 5 pièces placées</span></div>
    <span class="b-tag gm-nouveau">Nouveau</span>
  </div>
  <a class="gm-scene" href="#" data-demo="Entre dans ta maison : touche une alcôve pour y placer une de tes pièces, ou le « + » pour en ajouter une.">{maison_svg()}</a>
  <div class="gm-boutons">
    <a class="btn-or" href="#" data-demo="Ouvre ta maison en grand pour placer tes pièces dans les alcôves.">Aménager ma maison</a>
    <a class="btn-bord gm-etage" href="#" data-demo="Ajoute un étage à ta maison (4 étoiles, dans la Boutique · Aménagement).">+ Étage<small>4 ★</small></a>
  </div>
</section>

<section class="carte m-pieces gm-pieces" aria-labelledby="m-t-pieces">
  <div class="m-tete"><h2 class="e-titre m-grand" id="m-t-pieces">Mes pièces <small>7</small></h2><a class="m-lien" href="#" data-demo="Ouvre toutes tes pièces (liste complète, exporter une image).">Tout voir ›</a></div>
  <div class="m-vignettes">
    {vignette('piece-cinema.svg', 'Cinéma')}
    {vignette('piece-chateau-4.svg', 'Salon rose')}
    {vignette('piece-chateau-1.svg', 'Château')}
    <a class="m-vignette m-nouvelle" href="#" data-demo="Crée une nouvelle pièce vide."><span class="m-plus" aria-hidden="true">+</span><span>Nouvelle</span></a>
  </div>
</section>

<div class="e-rang">
  <a class="carte e-demi m-carte gm-demi" href="#" data-demo="Ouvre le grimoire des objets : collection par thèmes, récompenses et doublons.">
    <div class="gm-ligne">{img(S + 'grimoire-objets.svg', 'gm-mini', '')}<h2 class="e-titre">Grimoire des objets</h2></div>
    <div class="m-barre" role="img" aria-label="304 objets sur 957"><span style="width:32%"></span></div>
    <div class="e-ligne"><span>304 / 957</span><span>12 doublons</span></div>
  </a>
  <a class="carte e-demi m-carte gm-demi" id="potions" href="#" data-demo="Ouvre l’étagère des potions et le chaudron : à 7 potions, un objet rare.">
    <div class="gm-ligne">{img(M + 'potions/chaudron.svg', 'gm-mini', '')}<h2 class="e-titre">Étagère des potions</h2></div>
    <div class="m-barre" role="img" aria-label="3 potions sur 7"><span style="width:43%"></span></div>
    <div class="e-ligne"><span>3 / 7</span><span>objet à 7</span></div>
  </a>
</div>

<nav class="e-raccourcis" aria-label="Raccourcis">
  {raccourci(img(S + 'coupe.svg'), 'Récompenses', 'Ouvre les récompenses de collection (thèmes complétés).')}
  {raccourci(img(S + 'enveloppe-rose.svg'), 'Doublons', 'Ouvre tes 12 doublons : échange-les contre des pièces.')}
  {raccourci(img(S + 'grimoire-sortileges.svg'), 'Sortilèges', 'Le grimoire des sortilèges arrive bientôt.', avenir=True)}
  {raccourci(ICO['palmares'], 'Mes victoires', '', 'palmares.html')}
</nav>"""
    page('manoir-maison.html', 'Mon manoir · la grande maison', 'manoir', c)
    h = (ICI / 'manoir-maison.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique">')
    (ICI / 'manoir-maison.html').write_text(h, encoding='utf-8')

# ---------------------------------------------------------------- Mon manoir
def variantes(actif):
    v = [('manoir-cases.html', 'A · Les cases'), ('manoir-etageres.html', 'B · Les étagères'), ('manoir-scene.html', 'C · La scène')]
    return '<nav class="variantes" aria-label="Variantes de la bibliothèque (maquette)">' + ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == actif else ""}>{n}</a>' for h, n in v) + '</nav>'

MANOIR_TETE = '<h1 class="titre-section" style="margin-top:4px">Mon manoir <small>tes pièces et tes trésors</small></h1>'
FIOLES3 = ''.join(img(M + f'potions/{f}.svg') for f in ('fiole-1-rond', 'fiole-2-haut', 'fiole-3-fiole'))

def manoir_cases():
    c = f'''{MANOIR_TETE}{variantes('manoir-cases.html')}
<div class="cases">
  <a class="case case-pieces large" href="#" data-demo="Ouvre « Mes pièces » : tes pièces à décorer librement.">{img(S + 'cadre-piece.svg', 'objet')}<span class="plaque">Mes pièces<small>7 pièces</small></span></a>
  <a class="case case-grimoire" href="#" data-demo="Ouvre le grimoire des objets : collection, récompenses et doublons.">{img(S + 'grimoire-objets.svg', 'objet')}<span class="plaque">Grimoire<small>des objets · 304/957</small></span></a>
  <a class="case case-potions" id="potions" href="#" data-demo="Ouvre l’étagère des potions et le chaudron.">
    <span class="objets"><span class="etagere-fioles">{FIOLES3}</span></span>
    {img(M + 'potions/chaudron.svg', 'objet', '', ' style="height:84px"')}<span class="plaque">Potions<small>étagère 3/7</small></span></a>
  <a class="case case-maison" href="#" data-demo="La grande maison arrive bientôt.">{img(S + 'boule-a-neige.svg', 'objet')}{RUBAN}<span class="plaque">Grande maison<small>bientôt</small></span></a>
  <a class="case case-sorts" href="#" data-demo="Le grimoire des sortilèges arrive bientôt.">{img(S + 'grimoire-sortileges.svg', 'objet')}{RUBAN}<span class="plaque">Sortilèges<small>bientôt</small></span></a>
</div>'''
    page('manoir-cases.html', 'Mon manoir · A', 'manoir', c)

def manoir_etageres():
    def r(src, titre, sous, demo, avenir=False, ident=''):
        rub = RUBAN if avenir else ''
        b = ' bientot' if avenir else ''
        i = f' id="{ident}"' if ident else ''
        return f'<a class="rayon{b}"{i} href="#" data-demo="{demo}"><span class="rayon-objet">{img(src)}{rub}</span><span><strong>{titre}</strong><span>{sous}</span></span><span class="chevron" aria-hidden="true">›</span></a>'
    c = f'''{MANOIR_TETE}{variantes('manoir-etageres.html')}
<div class="etageres">
  {r(S + 'cadre-piece.svg', 'Mes pièces', '7 pièces à décorer librement', 'Ouvre « Mes pièces ».')}
  {r(S + 'grimoire-objets.svg', 'Grimoire des objets', 'Collection 304 / 957 · 12 doublons', 'Ouvre le grimoire des objets.')}
  {r(M + 'potions/chaudron.svg', 'Étagère des potions', '3 potions sur 7 · le chaudron', 'Ouvre l’étagère des potions.', ident='potions')}
  {r(S + 'boule-a-neige.svg', 'Grande maison', 'Plusieurs étages à décorer', 'La grande maison arrive bientôt.', True)}
  {r(S + 'grimoire-sortileges.svg', 'Grimoire des sortilèges', 'Tes sortilèges et éclats de cristal', 'Le grimoire des sortilèges arrive bientôt.', True)}
</div>'''
    page('manoir-etageres.html', 'Mon manoir · B', 'manoir', c)

def manoir_scene():
    def o(left, top, w, h, src, nom, sous, demo, avenir=False, ident=''):
        rub = RUBAN if avenir else ''
        i = f' id="{ident}"' if ident else ''
        return (f'<a class="objet"{i} href="#" data-demo="{demo}" style="left:{left}%;top:{top}%;width:{w}%;height:{h}%">'
                f'{img(src)}{rub}<span class="plaque bois">{nom}<small>{sous}</small></span></a>')
    c = f'''{MANOIR_TETE}{variantes('manoir-scene.html')}
<div class="scene-piece">
  <svg class="fond" viewBox="0 0 390 560" preserveAspectRatio="none" aria-hidden="true">
    <defs><pattern id="dam" width="34" height="40" patternUnits="userSpaceOnUse"><path d="M17 6 Q21 14 17 20 Q13 14 17 6Z M17 20 Q25 24 17 34 Q9 24 17 20Z" fill="#E6B85C" opacity=".08"/></pattern>
    <linearGradient id="bois" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A86E44"/><stop offset="1" stop-color="#6E4428"/></linearGradient>
    <radialGradient id="chaud"><stop offset="0" stop-color="#F4C95C" stop-opacity=".25"/><stop offset="1" stop-color="#F4C95C" stop-opacity="0"/></radialGradient></defs>
    <rect width="390" height="560" fill="#2A1840"/><rect width="390" height="560" fill="url(#dam)"/>
    <ellipse cx="195" cy="220" rx="230" ry="220" fill="url(#chaud)"/>
    <rect x="0" y="470" width="390" height="90" fill="#3A2214"/><path d="M0 470 H390" stroke="#E6B85C" stroke-width="3"/>
    <rect x="10" y="258" width="370" height="16" rx="2" fill="url(#bois)" stroke="#1B0F14" stroke-width="2"/>
    <path d="M34 274 q0 16 16 16 M356 274 q0 16 -16 16" stroke="#E6B85C" stroke-width="3" fill="none"/>
  </svg>
  {o(4, 5, 40, 41, S + 'cadre-piece.svg', 'Mes pièces', '7 pièces', 'Ouvre « Mes pièces ».')}
  {o(45, 25, 22, 21, S + 'grimoire-objets.svg', 'Grimoire', '304/957', 'Ouvre le grimoire des objets.')}
  {o(76, 25, 22, 21, S + 'grimoire-sortileges.svg', 'Sortilèges', 'bientôt', 'Bientôt.', True)}
  {o(3, 58, 46, 26, M + 'potions/chaudron.svg', 'Potions', 'étagère 3/7', 'Ouvre l’étagère des potions.', ident='potions')}
  {o(56, 55, 38, 29, S + 'boule-a-neige.svg', 'Grande maison', 'bientôt', 'Bientôt.', True)}
</div>'''
    page('manoir-scene.html', 'Mon manoir · C', 'manoir', c)

# ---------------------------------------------------------------- Boutique
def boutique():
    def env(src, nom, prix, etiquette=''):
        e = f'<span class="etiquette">{etiquette}</span>' if etiquette else ''
        return f'''<article class="carte enveloppe">{e}{img(S + src, '', 'Enveloppe ' + nom)}<strong>{nom}</strong><span class="prix">{prix} 🪙 · 1 objet</span>
  <div class="boutons-2"><a class="btn-bord" href="#" data-demo="Achète l’enveloppe « {nom} » : un objet tiré au sort.">Acheter</a><a class="btn-bord" href="#" data-demo="Achète 5 enveloppes « {nom} » d’un coup.">×5</a></div></article>'''
    def tuile(ico, titre, sous, demo):
        return f'<a class="carte tuile" href="#" data-demo="{demo}">{ICO[ico]}<strong>{titre}</strong><span>{sous}</span></a>'
    tampons = ''.join(f'<span class="{"fait" if i < 7 else ""}"></span>' for i in range(10))
    c = f'''<h1 class="titre-section" style="margin-top:4px">Boutique <small>pièces 🪙 et étoiles ★</small></h1>
<div class="carte tampons"><div class="potion-tete"><span class="potion-titre">Carte de tampons</span><span class="potion-compte">7 / 10</span></div><div class="tampons-rang" aria-label="7 tampons sur 10">{tampons}</div><span class="carte-sous">10 tampons = 1 étoile ★. Une étoile s’achète aussi 1 000 🪙.</span></div>
<a class="btn-or" href="#" data-demo="Choisis n’importe quel objet de n’importe quelle enveloppe, contre 1 étoile.">{ICO['loupe']} Rechercher un objet · 1 ★</a>

<h2 class="titre-section">Les enveloppes du jour <small>change à minuit</small></h2>
<div class="enveloppes">
  {env('enveloppe-noel.svg', 'Noël au manoir', 200, 'Nouvelle')}
  {env('enveloppe-rose.svg', 'Plantes n°1', 150)}
  {env('enveloppe-verte.svg', 'Potager', 150)}
  {env('enveloppe-bleue.svg', 'Soirée cinéma', 180, 'Thème du jour')}
</div>

<h2 class="titre-section">Le Décor <small>pour les murs et le sol</small></h2>
<div class="grille-3">
  {tuile('papier-peint', 'Papiers peints', '42 motifs', 'Ouvre les papiers peints.')}
  {tuile('sol', 'Sols', '18 sols', 'Ouvre les sols.')}
  {tuile('sur-mesure', 'Sur mesure', 'ton motif', 'Crée un papier peint sur mesure.')}
</div>

<h2 class="titre-section">Aménagement <small>en étoiles</small></h2>
<div class="carte" style="padding:6px 14px"><ul class="options">
  <li><span class="ico" aria-hidden="true">🎨</span><span><strong>Décor libre</strong><span>Papiers peints et sols</span></span><span class="debloque">✓ Débloqué</span></li>
  <li><span class="ico" aria-hidden="true">🌳</span><span><strong>Jardin</strong><span>Une pièce dehors</span></span><a class="btn-bord" href="#" data-demo="Débloque le jardin pour 4 étoiles.">4 ★</a></li>
  <li><span class="ico" aria-hidden="true">🏢</span><span><strong>Étages</strong><span>Superpose tes pièces</span></span><a class="btn-bord" href="#" data-demo="Débloque les étages pour 4 étoiles.">4 ★</a></li>
  <li><span class="ico" aria-hidden="true">📐</span><span><strong>Taille sur mesure</strong><span>Agrandis ta pièce</span></span><a class="btn-bord" href="#" data-demo="Débloque la taille sur mesure pour 4 étoiles.">4 ★</a></li>
</ul></div>

<h2 class="titre-section">Créer pour le jeu <small>gagne des pièces</small></h2>
<div class="boutons-2">
  {tuile('crayon', 'Proposer un sticker', '2 en attente', 'Envoie ton propre dessin : s’il est accepté, il entre dans une enveloppe.')}
  {tuile('retouche', 'Objets à retoucher', '3 objets', 'Retouche un objet du jeu signalé par l’administratrice.')}
</div>'''
    page('boutique.html', 'Boutique', 'boutique', c)

# ---------------------------------------------------------------- Boutique sur un seul écran
def boutique_ecran():
    def env(src, nom, prix, tag=''):
        t = f'<span class="b-tag">{tag}</span>' if tag else ''
        return f'<a class="b-env" href="#" data-demo="Enveloppe « {nom} » : Acheter (1 objet, {prix} 🪙) ou ×5.">{t}{img(S + src, "", "")}<b>{nom}</b><span>{prix} 🪙</span></a>'
    def tuile(ico, nom, sous, demo):
        return f'<a class="b-tuile" href="#" data-demo="{demo}"><span class="b-ico">{ico}</span><b>{nom}</b><span>{sous}</span></a>'
    def amen(ico, nom, etat, demo):
        e = '<span class="b-ok">✓</span>' if etat == 'ok' else '<span class="b-prix">4 ★</span>'
        return f'<a class="b-amen" href="#" data-demo="{demo}"><span class="b-emoji" aria-hidden="true">{ico}</span><b>{nom}</b>{e}</a>'
    def raccourci(src, nom, demo, pastille=''):
        p = f'<span class="pastille">{pastille}</span>' if pastille else ''
        return f'<a class="e-raccourci b-large" href="#" data-demo="{demo}"><span class="e-raccourci-ico">{src}</span>{nom}{p}</a>'
    tampons = ''.join(f'<span class="{"fait" if i < 7 else ""}"></span>' for i in range(10))
    c = f"""<h1 class="sr">Boutique</h1>
<div class="e-rang">
  <a class="carte e-demi m-carte" href="#" data-demo="Carte de tampons : chaque achat d’enveloppe donne un tampon, 10 tampons = 1 étoile. Une étoile s’achète aussi 1 000 🪙.">
    <h2 class="e-titre">Tampons</h2>
    <div class="b-tampons" role="img" aria-label="7 tampons sur 10">{tampons}</div>
    <div class="e-ligne"><span>7 / 10</span><span>= 1 ★</span></div>
  </a>
  <a class="carte e-demi m-carte b-chercher" href="#" data-demo="Choisis n’importe quel objet de n’importe quelle enveloppe, contre 1 étoile.">
    <h2 class="e-titre">Chercher un objet</h2>
    <span class="b-loupe">{ICO['loupe']}</span>
    <span class="btn-or e-petit">1 ★</span>
  </a>
</div>

<section class="carte b-bloc" aria-labelledby="b-t-env">
  <div class="m-tete"><h2 class="e-titre m-grand" id="b-t-env">Enveloppes du jour</h2><span class="b-note">⏳ minuit</span></div>
  <div class="b-envs">
    {env('enveloppe-noel.svg', 'Noël', 200, 'Nouvelle')}
    {env('enveloppe-bleue.svg', 'Cinéma', 180, 'Thème')}
    {env('enveloppe-rose.svg', 'Plantes', 150)}
    {env('enveloppe-verte.svg', 'Potager', 150)}
  </div>
</section>

<section class="carte b-bloc" aria-labelledby="b-t-decor">
  <div class="m-tete"><h2 class="e-titre m-grand" id="b-t-decor">Décor</h2><span class="b-note">murs et sols</span></div>
  <div class="b-tuiles">
    {tuile(ICO['papier-peint'], 'Papiers peints', '42 motifs', 'Ouvre les papiers peints.')}
    {tuile(ICO['sol'], 'Sols', '18 sols', 'Ouvre les sols.')}
    {tuile(ICO['sur-mesure'], 'Sur mesure', 'ton motif', 'Crée un papier peint ou un sol sur mesure.')}
  </div>
</section>

<section class="carte b-bloc" aria-labelledby="b-t-amen">
  <div class="m-tete"><h2 class="e-titre m-grand" id="b-t-amen">Aménagement</h2><span class="b-note">en étoiles</span></div>
  <div class="b-amens">
    {amen('🎨', 'Décor libre', 'ok', 'Décor libre : déjà débloqué.')}
    {amen('🌳', 'Jardin', '', 'Débloque le jardin (une pièce dehors) pour 4 étoiles.')}
    {amen('🏢', 'Étages', '', 'Débloque les étages (superpose tes pièces) pour 4 étoiles.')}
    {amen('📐', 'Taille', '', 'Débloque la taille sur mesure (agrandis ta pièce) pour 4 étoiles.')}
  </div>
</section>

<nav class="b-creer" aria-label="Créer pour le jeu">
  {raccourci(ICO['crayon'], 'Proposer un sticker', 'Envoie ton propre dessin : s’il est accepté, il entre dans une enveloppe.', '2')}
  {raccourci(ICO['retouche'], 'Objets à retoucher', 'Retouche un objet du jeu signalé par l’administratrice.', '3')}
</nav>"""
    page('boutique-ecran.html', 'Boutique · sur un écran', 'boutique', c)
    h = (ICI / 'boutique-ecran.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique">')
    (ICI / 'boutique-ecran.html').write_text(h, encoding='utf-8')

# ---------------------------------------------------------------- Palmarès
def palmares():
    hist = [('piece-chateau-1.svg', 'Château', 'jeu. 17 déc. · gagné par Rose', '7e / 31'),
            ('piece-chateau-4.svg', 'Pâtisserie', 'mer. 16 déc. · gagné par Lila 🏆', '1re / 28'),
            ('piece-chateau-3.svg', 'Tout en rose', 'mar. 15 déc. · gagné par Nora', '4e / 26'),
            ('piece-chateau-2.svg', 'Bibliothèque', 'lun. 14 déc. · gagné par Inès', '—')]
    lis = ''.join(f'<li>{img(S + s)}<span><strong>{t}</strong><span>{d}</span></span><span class="rang">{r}</span></li>' for s, t, d, r in hist)
    c = f'''<a class="retour" href="aujourdhui-soir.html">‹ Aujourd’hui</a>
<h1 class="titre-section" style="margin-top:0">Palmarès <small>les concours</small></h1>
<section class="carte">
  <div class="carte-moment">Hier · Château</div>
  <h2 class="carte-titre" style="margin-bottom:14px">Le podium</h2>
  <div class="podium">
    <figure class="p2">{img(S + 'piece-chateau-2.svg', '', 'Deuxième pièce')}<figcaption><b>Inès</b>51 votes</figcaption><span class="marche">2</span></figure>
    <figure class="p1">{img(S + 'piece-chateau-1.svg', '', 'Pièce gagnante')}<figcaption><b>Rose</b>64 votes</figcaption><span class="marche">1</span></figure>
    <figure class="p3">{img(S + 'piece-chateau-3.svg', '', 'Troisième pièce')}<figcaption><b>Mona</b>47 votes</figcaption><span class="marche">3</span></figure>
  </div>
  <p class="carte-sous" style="margin:12px 0 0;text-align:center">Ta pièce : <b style="color:#F7E9C4">7<sup>e</sup> sur 31</b> · 22 votes</p>
</section>
<section class="stats" aria-label="Tes chiffres">
  <div class="carte"><b>12</b><span>participations</span></div>
  <div class="carte"><b>1</b><span>victoire</span></div>
  <div class="carte"><b>3</b><span>fois sur le podium</span></div>
</section>
<h2 class="titre-section">Historique</h2>
<section class="carte" style="padding:6px 14px"><ul class="historique">{lis}</ul></section>
<a class="btn-bord" href="#" data-demo="Affiche les concours plus anciens.">Voir les concours plus anciens</a>'''
    page('palmares.html', 'Palmarès', 'aujourdhui', c)

# ---------------------------------------------------------------- Index
ECRANS = [
    ('aujourdhui-matin.html', '1 · Aujourd’hui, le matin', 'Bourse à ouvrir, potion vide, pièce à décorer, duels et conseil ouverts.'),
    ('aujourdhui-apres-midi.html', '2 · Aujourd’hui, l’après-midi', 'Bourse ouverte, pièce publiée, 2 duels sur 5, potion à moitié.'),
    ('aujourdhui-soir.html', '3 · Aujourd’hui, après 20 h', 'Gagnant d’hier dévoilé, thème de demain connu, potion complète (1 ingrédient offert).'),
    ('aujourdhui-nouvelle-joueuse.html', '4 · Nouvelle joueuse', 'La première bulle de la fée, sur la carte du thème du jour.'),
    ('aujourdhui-avent.html', '5 · Avec le calendrier de l’Avent', 'Le bandeau de l’évènement du moment.'),
    ('aujourdhui-ecran.html', '1bis · Aujourd’hui sur un seul écran', 'Version compacte : tout tient sans défiler, des boutons ouvrent le détail.'),
    ('manoir-ecran.html', '6bis · Mon manoir sur un seul écran', 'Version compacte : pièces, grimoire, potions, À venir et raccourcis.'),
    ('manoir-maison.html', '6ter · Mon manoir · la grande maison au centre', 'Pour la sortie de la grande maison : elle devient l’élément central de la page.'),
    ('manoir-cases.html', '6A · Mon manoir · les cases', 'Une case par trésor, grande case pour « Mes pièces ».'),
    ('manoir-etageres.html', '6B · Mon manoir · les étagères', 'Une étagère par ligne : la plus lisible sur petit iPhone.'),
    ('manoir-scene.html', '6C · Mon manoir · la scène', 'Une pièce illustrée, objets posés avec plaques en bois.'),
    ('boutique-ecran.html', '7bis · Boutique sur un seul écran', 'Version compacte : tampons, recherche, enveloppes, Décor, aménagement, Créer pour le jeu.'),
    ('boutique.html', '7 · Boutique', 'Tampons, recherche, enveloppes, Décor, aménagement, Créer pour le jeu.'),
    ('palmares.html', '8 · Palmarès', 'Podium d’hier, tes chiffres, historique.'),
]

def index():
    lis = ''.join(f'<li><a class="lien-ligne" href="{f}"><span><strong>{t}</strong><span>{d}</span></span><span class="chevron" aria-hidden="true">›</span></a></li>' for f, t, d in ECRANS)
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Maquettes · nouvelle interface en 3 pages</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:wght@600;700&family=Nunito:wght@700;800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main class="appli contenu" style="padding-bottom:40px">
  <h1 class="carte-titre" style="font-size:26px;margin-top:10px">Mon manoir enchanté</h1>
  <p class="carte-sous" style="margin:0">Maquettes de la nouvelle interface en 3 pages : Aujourd’hui, Mon manoir, Boutique. Données d’exemple, aucune connexion.</p>
  <ul style="list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px">{lis}</ul>
  <p class="carte-sous" style="margin:0">Les captures en largeur iPhone (390 px) sont dans le dossier <b>captures/</b>. Les explications sont dans <b>LISEZ-MOI.md</b>.</p>
</main>
</body>
</html>
'''
    (ICI / 'index.html').write_text(html, encoding='utf-8')

if __name__ == '__main__':
    aujourdhui('aujourdhui-matin.html', 'Aujourd’hui · le matin', 'matin')
    aujourdhui('aujourdhui-apres-midi.html', 'Aujourd’hui · l’après-midi', 'apres-midi')
    aujourdhui('aujourdhui-soir.html', 'Aujourd’hui · après 20 h', 'soir')
    aujourdhui('aujourdhui-nouvelle-joueuse.html', 'Aujourd’hui · nouvelle joueuse', 'matin', nouvelle=True)
    aujourdhui('aujourdhui-avent.html', 'Aujourd’hui · calendrier de l’Avent', 'matin', avent=True)
    aujourdhui_ecran(); manoir_ecran(); manoir_maison(); boutique_ecran()
    manoir_cases(); manoir_etageres(); manoir_scene()
    boutique(); palmares(); index()
    print('pages générées dans', ICI)
