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
    'atelier': f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 5 C30 5 36 11 36 18 C36 24 31 25 28 24 C25 23 23 25 24 28 C25 32 22 35 18 35 C10 35 4 28 4 20 C4 11 11 5 20 5Z" fill="#E9C48A" {TRAIT}/><circle cx="12" cy="17" r="3" fill="#9E3346"/><circle cx="18" cy="11" r="3" fill="#3B6FB5"/><circle cx="26" cy="12" r="3" fill="#3E7C59"/><circle cx="12" cy="26" r="3" fill="#F2B84B"/><path d="M30 34 L38 20" stroke="#8A5A3A" stroke-width="3.4" stroke-linecap="round"/><path d="M28.6 36.4 L30.4 33.2" stroke="#1B0F14" stroke-width="4" stroke-linecap="round"/></svg>',
    'village': f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M8 18 V35 H32 V18" fill="#8A5A3A" {TRAIT}/><path d="M3 19 L20 6 L37 19Z" fill="#9E3346" {TRAIT}/><path d="M6 19 Q9.5 23 13 19 Q16.5 23 20 19 Q23.5 23 27 19 Q30.5 23 34 19" fill="#F4D58A" {TRAIT}/><rect x="11" y="24" width="18" height="5" fill="#C99A64" {TRAIT}/><rect x="13" y="20.5" width="4" height="3.5" fill="#E06A7E"/><rect x="19" y="20.5" width="4" height="3.5" fill="#7FB0E0"/><rect x="25" y="21.5" width="3" height="2.5" fill="#7FD1A3"/></svg>',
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

PROPOSITION_2 = False   # True : onglets « Mon atelier · Mon manoir · Mon village »
PROPOSITION_3 = False   # idem, pages de la proposition 3 (la ruelle)

def onglets(actif):
    if PROPOSITION_3:
        return onglets_2(actif, 'p3-')
    if PROPOSITION_2:
        return onglets_2(actif)
    def o(cle, href, nom, pastille=''):
        cur = ' aria-current="page"' if cle == actif else ''
        p = f'<span class="pastille" aria-label="{pastille} à faire">{pastille}</span>' if pastille else ''
        return f'<a class="onglet" href="{href}"{cur}><span class="onglet-ico">{ICO[cle]}</span>{nom}{p}</a>'
    return f'''<nav class="onglets" aria-label="Pages du jeu"><div class="onglets-rang">
  {o('aujourdhui', 'aujourdhui-matin.html', 'Aujourd’hui')}
  {o('manoir', 'manoir-cases.html', 'Mon manoir')}
  {o('boutique', 'boutique.html', 'Boutique')}
</div></nav>'''

def onglets_2(actif, pfx='p2-'):
    def o(cle, ico, href, nom):
        cur = ' aria-current="page"' if cle == actif else ''
        return f'<a class="onglet" href="{href}"{cur}><span class="onglet-ico">{ICO[ico]}</span>{nom}</a>'
    return f'''<nav class="onglets" aria-label="Pages du jeu"><div class="onglets-rang">
  {o('aujourdhui', 'atelier', pfx + 'atelier.html', 'Mon atelier')}
  {o('manoir', 'manoir', pfx + 'manoir.html', 'Mon manoir')}
  {o('boutique', 'village', pfx + 'village.html', 'Mon village')}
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
  {raccourci(img(S + 'chaudron.svg'), 'Potions', 'Ouvre l’étagère des potions et le chaudron : 3 sur 7.')}
  {raccourci(img(S + 'coupe.svg'), 'Récompenses', 'Ouvre les récompenses de collection (thèmes complétés).')}
  {raccourci(ICO['palmares'], 'Victoires', 'Ouvre le palmarès : podiums, tes victoires et l’historique des concours.')}
  {raccourci(img(M + 'evenements/tiroir-du-jour.svg'), 'Avent', 'Ouvre le cabinet de l’Avent : le tiroir du 19 t’attend.', '1')}
  {raccourci(ICO['crayon'], 'Sticker', 'Proposer un sticker : envoie ton propre dessin ; s’il est accepté, il entre dans une enveloppe.', '2')}
  {raccourci(ICO['retouche'], 'Retouches', 'Objets à retoucher : retouche un objet du jeu signalé par l’administratrice.', '3')}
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
    """La grande maison telle qu'elle est dans le jeu : un grand espace isométrique ouvert
    (deux murs à lambris roses, un parquet de 5 × 5), posé sur l'herbe sous un ciel clair."""
    B, G, D, F = (415, 352), (186, 467), (644, 467), (415, 583)   # fond, gauche, droite, devant (sol)
    H = 134                                                        # hauteur des murs
    def pt(u, v):  # point du sol : u vers la gauche, v vers la droite (0 à 5)
        return (B[0] + (G[0] - B[0]) * u / 5 + (D[0] - B[0]) * v / 5, B[1] + (G[1] - B[1]) * u / 5 + (D[1] - B[1]) * v / 5)
    def ligne(p, q, coul, ep, op=1):
        return f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}" stroke="{coul}" stroke-width="{ep}" opacity="{op}"/>'
    lambris = ''
    for i in range(1, 5):
        x = G[0] + (B[0] - G[0]) * i / 5; y = G[1] + (B[1] - G[1]) * i / 5
        lambris += ligne((x, y - H), (x, y), '#5A3A3A', 1.3)
        x = B[0] + (D[0] - B[0]) * i / 5; y = B[1] + (D[1] - B[1]) * i / 5
        lambris += ligne((x, y - H), (x, y), '#5A3A3A', 1.3)
    parquet = ''
    for k in range(1, 5):
        parquet += ligne(pt(k, 0), pt(k, 5), '#6E4428', 1.4) + ligne(pt(0, k), pt(5, k), '#6E4428', 1.4)
    for k in range(5):
        for f in (.33, .66):
            parquet += ligne(pt(k + f, 0), pt(k + f, 5), '#A87A4E', .8, .7)
    poly = lambda *pts: ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f"""<svg class="gm-dessin" viewBox="96 170 580 450" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Ta grande maison : un grand espace à aménager">
  <rect x="-3000" y="-3000" width="7000" height="3283" fill="#CFE6EE"/>
  <rect x="-3000" y="283" width="7000" height="4000" fill="#A8CE8A"/>
  <ellipse cx="415" cy="470" rx="250" ry="130" fill="#8FBF72" opacity=".35"/>
  <polygon points="{poly((G[0], G[1] - H), (B[0], B[1] - H), B, G)}" fill="#C27B7C" stroke="#5A3A3A" stroke-width="1.6" stroke-linejoin="round"/>
  <polygon points="{poly((B[0], B[1] - H), (D[0], D[1] - H), D, B)}" fill="#E8A8A0" stroke="#5A3A3A" stroke-width="1.6" stroke-linejoin="round"/>
  {lambris}
  <path d="M{G[0]} {G[1] - H} L{B[0]} {B[1] - H} L{D[0]} {D[1] - H}" fill="none" stroke="#B07860" stroke-width="5" stroke-linejoin="round"/>
  <path d="M{G[0]} {G[1] - H} L{B[0]} {B[1] - H} L{D[0]} {D[1] - H}" fill="none" stroke="#5A3A3A" stroke-width="1.2" transform="translate(0 -2.5)"/>
  <polygon points="{poly(G, F, (F[0], F[1] + 8), (G[0], G[1] + 8))}" fill="#A0705A" stroke="#5A3A3A" stroke-width="1.4"/>
  <polygon points="{poly(F, D, (D[0], D[1] + 8), (F[0], F[1] + 8))}" fill="#8A5A44" stroke="#5A3A3A" stroke-width="1.4"/>
  <polygon points="{poly(B, D, F, G)}" fill="#C4986A" stroke="#5A3A3A" stroke-width="1.6" stroke-linejoin="round"/>
  {parquet}
  <rect x="{G[0]-4}" y="{G[1]-H}" width="4" height="{H+8}" fill="#A0705A" stroke="#5A3A3A" stroke-width="1"/>
  <rect x="{D[0]}" y="{D[1]-H}" width="4" height="{H+8}" fill="#A0705A" stroke="#5A3A3A" stroke-width="1"/>
</svg>"""

def manoir_maison():
    """Mon manoir : on arrive directement devant sa maison ; les menus sont de petits boutons en haut."""
    def bouton(src, nom, demo, avenir=False):
        r = '<span class="b-tag gm-avenir">Bientôt</span>' if avenir else ''
        return f'<a class="gm-btn" href="#" data-demo="{demo}"><span class="gm-btn-rond">{src}{r}</span><span class="gm-btn-nom">{nom}</span></a>'
    c = f"""<h1 class="sr">Mon manoir</h1>
<section class="gm-maison" aria-labelledby="gm-t">
  <h2 class="sr" id="gm-t">Ma grande maison</h2>
  <nav class="gm-menu" aria-label="Menus de la maison">
    {bouton(img(S + 'cadre-piece.svg'), 'Pièces', 'Ouvre « Mes pièces » : toutes tes pièces, en créer une, exporter une image.')}
    {bouton(img(S + 'grimoire-objets.svg'), 'Grimoire', 'Ouvre le grimoire des objets : collection, récompenses et doublons.')}
    {bouton(img(S + 'grimoire-sortileges.svg'), 'Sortilèges', 'Le grimoire des sortilèges arrive bientôt.', True)}
  </nav>
  <a class="gm-scene" href="#" data-demo="Entre dans ta maison : touche une alcôve pour y placer une de tes pièces, ou le « + » pour en ajouter une.">{maison_svg()}</a>
  <a class="btn-or gm-amenager" href="#" data-demo="Ouvre la personnalisation de ta maison : placer tes pièces, ajouter des étages, le jardin, la taille, le décor (en étoiles).">Aménager ma maison</a>
</section>"""
    page('manoir-maison.html', 'Mon manoir · la grande maison', 'manoir', c)
    h = (ICI / 'manoir-maison.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique page-maison">')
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
    tampons = ''.join(f'<span class="{"fait" if i < 7 else ""}"></span>' for i in range(10))
    c = f"""<h1 class="sr">Boutique</h1>
<section class="carte b-jour" aria-labelledby="b-t-jour">
  <div class="b-jour-tete"><h2 class="e-titre m-grand" id="b-t-jour">La boutique du jour</h2><span class="puce">⏳ minuit</span></div>
  <div class="b-vitrine">{img(S + 'boutique-porcelaine.svg', 'b-porcelaine', 'La petite boutique en porcelaine')}</div>
  <div class="b-etal">
    <div class="b-envs">
      {env('enveloppe-noel.svg', 'Noël', 200, 'Nouvelle')}
      {env('enveloppe-bleue.svg', 'Cinéma', 180, 'Thème')}
      {env('enveloppe-rose.svg', 'Plantes', 150)}
      {env('enveloppe-verte.svg', 'Potager', 150)}
    </div>
  </div>
</section>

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

<section class="carte b-bloc" aria-labelledby="b-t-decor">
  <div class="m-tete"><h2 class="e-titre m-grand" id="b-t-decor">Décor</h2><span class="b-note">murs et sols</span></div>
  <div class="b-tuiles">
    {tuile(ICO['papier-peint'], 'Papiers peints', '42 motifs', 'Ouvre les papiers peints.')}
    {tuile(ICO['sol'], 'Sols', '18 sols', 'Ouvre les sols.')}
    {tuile(ICO['sur-mesure'], 'Sur mesure', 'ton motif', 'Crée un papier peint ou un sol sur mesure.')}
  </div>
</section>"""
    page('boutique-ecran.html', 'Boutique · sur un écran', 'boutique', c)
    h = (ICI / 'boutique-ecran.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique">')
    (ICI / 'boutique-ecran.html').write_text(h, encoding='utf-8')

# ---------------------------------------------------------------- Proposition 2 : Mon atelier · Mon manoir · Mon village
def cabane(cle, toit, toit_fonce, marchandises, etagere, cote=False):
    """Une cabane de marché en bois, avec du relief : toit épais éclairé par la gauche, intérieur dans l'ombre,
    comptoir en saillie, poteaux arrondis. cote=True montre aussi le flanc gauche (cabanes de côté)."""
    T = 'stroke="#1B0F14" stroke-width="2.2" stroke-linejoin="round"'
    festons = ''.join(f'Q{24 + i*16 + 8} {75} {24 + (i+1)*16} 67 ' for i in range(10))
    flanc = ''
    if cote:
        flanc = (f'<polygon points="32,64 2,44 2,164 32,182" fill="#4A2A18" {T}/>'
                 '<path d="M12 50.7 V170 M22 57.3 V176" stroke="#3A1E10" stroke-width="1.4"/>'
                 '<polygon points="2,44 32,64 32,182 2,164" fill="url(#flanc-' + cle + ')"/>'
                 '<polygon points="32,126 4,108 4,118 20,138" fill="#B8885A" stroke="#1B0F14" stroke-width="1.6" stroke-linejoin="round"/>'
                 f'<polygon points="10,68 -16,48 74,-6 100,10" fill="{toit_fonce}" {T}/>'
                 '<path d="M-3 58 L87 2 M-10 53 L80 -2" stroke="#000" stroke-width="1.2" opacity=".25"/>')
    return f"""<svg class="cabane-dessin" viewBox="0 0 200 196" aria-hidden="true">
  <defs>
    <linearGradient id="lum-{cle}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A3"/><stop offset="1" stop-color="#C98B4A"/></linearGradient>
    <linearGradient id="ombre-{cle}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B0F14" stop-opacity=".6"/><stop offset="1" stop-color="#1B0F14" stop-opacity="0"/></linearGradient>
    <linearGradient id="toit-{cle}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{toit}"/><stop offset=".5" stop-color="{toit}"/><stop offset="1" stop-color="{toit_fonce}"/></linearGradient>
    <linearGradient id="bois-{cle}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9A6A42"/><stop offset="1" stop-color="#6E4428"/></linearGradient>
    <linearGradient id="flanc-{cle}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient>
    <linearGradient id="poteau-{cle}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A5034"/><stop offset=".4" stop-color="#5A3520"/><stop offset="1" stop-color="#3A1E10"/></linearGradient>
  </defs>
  <ellipse cx="96" cy="184" rx="104" ry="13" fill="#000" opacity=".38"/><ellipse cx="100" cy="185" rx="80" ry="6" fill="#000" opacity=".35"/>
  {flanc}
  <rect x="32" y="62" width="136" height="120" fill="#6E4428" {T}/>
  <path d="M50 62 V182 M68 62 V182 M86 62 V182 M104 62 V182 M122 62 V182 M140 62 V182" stroke="#5A3520" stroke-width="1.5"/>
  <rect x="42" y="76" width="116" height="56" rx="2" fill="#3A2214" {T}/>
  <rect x="56" y="84" width="88" height="44" fill="url(#lum-{cle})"/>
  <polygon points="43,77 56,84 56,128 43,131" fill="#8A5A3A"/><polygon points="157,77 144,84 144,128 157,131" fill="#6E4428"/>
  <polygon points="43,77 157,77 144,84 56,84" fill="#2A160E"/>
  <path d="M43 77 L56 84 M157 77 L144 84 M56 84 V128 M144 84 V128" stroke="#1B0F14" stroke-width="1" opacity=".6"/>
  <path d="M50 100 H150" stroke="#8A5A3A" stroke-width="4"/><path d="M50 102.5 H150" stroke="#1B0F14" stroke-width="1.2" opacity=".35"/>
  {etagere}
  <rect x="43" y="77" width="114" height="24" fill="url(#ombre-{cle})"/>
  <polygon points="10,68 190,68 182,76 18,76" fill="#3A1E14" {T}/>
  <path d="M10 68 L100 10 L190 68Z" fill="url(#toit-{cle})" {T}/>
  <path d="M30 56 L100 18 M170 56 L100 18 M52 62 L100 34 M148 62 L100 34 M76 66 L100 50 M124 66 L100 50" stroke="{toit_fonce}" stroke-width="1.4" opacity=".6"/>
  <path d="M14 66 L100 12" stroke="#fff" stroke-width="2.4" opacity=".28" stroke-linecap="round"/>
  <path d="M10 68 L100 10 L190 68" fill="none" stroke="#1B0F14" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M24 72 {festons.replace(' 67 ', ' 72 ').replace(' 75 ', ' 80 ')}V75 H24Z" fill="#F4D58A" {T}/>
  <path d="M24 80 H176" stroke="#1B0F14" stroke-width="0" />
  <rect x="24.5" y="74" width="7" height="108" rx="3.5" fill="url(#poteau-{cle})" stroke="#1B0F14" stroke-width="1.4"/>
  <rect x="168.5" y="74" width="7" height="108" rx="3.5" fill="url(#poteau-{cle})" stroke="#1B0F14" stroke-width="1.4"/>
  <circle cx="100" cy="38" r="9" fill="#F4D58A" {T}/><circle cx="100" cy="38" r="4" fill="{toit_fonce}"/><circle cx="97" cy="35" r="2" fill="#fff" opacity=".6"/>
  <path d="M40 80 v6" stroke="#1B0F14" stroke-width="1.5"/><rect x="35" y="86" width="10" height="13" rx="3" fill="#FFD76A" {T}/><circle cx="40" cy="92" r="9" fill="#FFD76A" opacity=".25"/>
  <path d="M160 80 v6" stroke="#1B0F14" stroke-width="1.5"/><rect x="155" y="86" width="10" height="13" rx="3" fill="#FFD76A" {T}/><circle cx="160" cy="92" r="9" fill="#FFD76A" opacity=".25"/>
  {marchandises}
  <polygon points="36,124 164,124 182,138 18,138" fill="#D9AE78" {T}/>
  <polygon points="36,124 164,124 166,127 34,127" fill="#1B0F14" opacity=".25"/>
  <rect x="18" y="138" width="164" height="9" fill="#A8794C" {T}/>
  <rect x="32" y="145" width="136" height="37" fill="url(#bois-{cle})" {T}/>
  <rect x="32" y="145" width="136" height="6" fill="#1B0F14" opacity=".35"/>
  <path d="M32 158 H168 M32 170 H168" stroke="#5A3520" stroke-width="1.6"/>
  <path d="M34 159.5 H166 M34 171.5 H166" stroke="#B88A5C" stroke-width=".8" opacity=".7"/>
</svg>"""

def enveloppe_svg(x, y, w, h, coul, cachet, angle=0):
    return (f'<g transform="rotate({angle} {x + w/2} {y + h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="{coul}" stroke="#1B0F14" stroke-width="1.6"/>'
            f'<path d="M{x} {y} L{x + w/2} {y + h*0.6} L{x + w} {y}" fill="none" stroke="#1B0F14" stroke-width="1.3"/>'
            f'<circle cx="{x + w/2}" cy="{y + h*0.6}" r="{h*0.16}" fill="{cachet}" stroke="#1B0F14" stroke-width="1"/></g>')

def cabanes(cote=False):
    T = 'stroke="#1B0F14" stroke-width="1.8" stroke-linejoin="round"'
    # La papeterie : enveloppes du jour en éventail sur le comptoir, piles sur l'étagère
    pap_et = (enveloppe_svg(52, 84, 22, 14, '#F2C6D0', '#9E3346') + enveloppe_svg(56, 80, 22, 14, '#BFE3F5', '#3B6FB5')
              + enveloppe_svg(124, 84, 22, 14, '#BFE3CF', '#3E7C59') + enveloppe_svg(128, 80, 22, 14, '#F4D58A', '#9E3346')
              + f'<rect x="88" y="80" width="24" height="18" rx="2" fill="#FBEFD2" {T}/><circle cx="94" cy="86" r="2.4" fill="#9E3346"/><circle cx="100" cy="86" r="2.4" fill="#9E3346"/><circle cx="106" cy="86" r="2.4" fill="none" stroke="#9E3346"/><circle cx="94" cy="92" r="2.4" fill="none" stroke="#9E3346"/>')
    pap_m = (enveloppe_svg(40, 108, 34, 23, '#9E3346', '#F4D58A', -10) + enveloppe_svg(72, 106, 34, 23, '#BFE3F5', '#3B6FB5', -3)
             + enveloppe_svg(104, 106, 34, 23, '#F2C6D0', '#9E3346', 4) + enveloppe_svg(134, 108, 34, 23, '#BFE3CF', '#3E7C59', 10))
    # Le tapissier : rouleaux de papier peint debout, carreaux de sol et pot de peinture
    def rouleau(x, coul, motif):
        return (f'<rect x="{x}" y="78" width="13" height="22" rx="2" fill="{coul}" {T}/><ellipse cx="{x+6.5}" cy="78" rx="6.5" ry="2.5" fill="#FBEFD2" {T}/>'
                f'<path d="{motif.format(x=x)}" stroke="#fff" stroke-width="1.4" fill="none" opacity=".8"/>')
    tap_et = (rouleau(48, '#E58CA0', 'M{x} 86 h13 M{x} 92 h13') + rouleau(63, '#7FB0E0', 'M{x} 84 l13 6 M{x} 92 l13 6')
              + rouleau(78, '#7FD1A3', 'M{x} 88 h13') + rouleau(110, '#F2B84B', 'M{x} 84 h13 M{x} 90 h13 M{x} 96 h13')
              + rouleau(125, '#B58AD6', 'M{x} 86 l13 4') + rouleau(140, '#E9C48A', 'M{x} 90 h13'))
    tap_m = (f'<path d="M40 124 L60 114 L80 124 L60 134Z" fill="#C99A64" {T}/><path d="M50 119 L70 129 M50 129 L70 119" stroke="#8A5A3A" stroke-width="1.4"/>'
             f'<path d="M42 118 L62 108 L82 118 L62 128Z" fill="#E9D3B0" {T}/><path d="M52 113 L72 123 M52 123 L72 113" stroke="#C99A64" stroke-width="1.4"/>'
             f'<g transform="rotate(-18 112 118)"><rect x="92" y="106" width="40" height="13" rx="6.5" fill="#F2C6D0" {T}/><path d="M100 106 v13 M108 106 v13 M116 106 v13 M124 106 v13" stroke="#fff" stroke-width="1.4"/></g>'
             f'<path d="M140 112 H164 L161 132 H143Z" fill="#7FB0E0" {T}/><ellipse cx="152" cy="112" rx="12" ry="3.5" fill="#3B6FB5" {T}/><path d="M146 104 Q152 96 158 104" fill="none" stroke="#1B0F14" stroke-width="1.8"/>')
    # Le brocanteur : objets uniques (lampe, horloge, théière, vase, cadre)
    bro_et = (f'<circle cx="64" cy="88" r="10" fill="#FBEFD2" {T}/><path d="M64 88 V82 M64 88 L69 90" stroke="#1B0F14" stroke-width="1.6"/>'
              f'<rect x="88" y="78" width="24" height="20" rx="2" fill="#E6B85C" {T}/><rect x="92" y="82" width="16" height="12" fill="#7FB0E0"/>'
              f'<path d="M128 98 Q124 86 132 80 Q140 86 136 98Z" fill="#7FD1A3" {T}/><path d="M131 80 Q128 72 124 74 M133 80 Q136 70 140 74" stroke="#3E7C59" stroke-width="1.8" fill="none"/>')
    bro_m = (f'<path d="M50 131 V116 M44 131 H56" stroke="#1B0F14" stroke-width="2"/><path d="M40 116 L45 100 H55 L60 116Z" fill="#F2B84B" {T}/>'
             f'<path d="M78 131 Q70 116 82 110 H100 Q112 116 104 131Z" fill="#F2C6D0" {T}/><path d="M104 116 Q114 112 112 104" fill="none" stroke="#1B0F14" stroke-width="2"/><path d="M78 118 Q70 116 68 110" fill="none" stroke="#1B0F14" stroke-width="2"/><ellipse cx="91" cy="109" rx="8" ry="3" fill="#E58CA0" {T}/><circle cx="91" cy="105" r="2.6" fill="#F4D58A" {T}/>'
             f'<path d="M124 131 Q116 118 124 108 Q122 102 128 100 H136 Q142 102 140 108 Q148 118 140 131Z" fill="#3B6FB5" {T}/><path d="M122 118 H142" stroke="#F4D58A" stroke-width="2"/>'
             f'<circle cx="160" cy="114" r="9" fill="#BFE3F5" stroke="#1B0F14" stroke-width="2.4"/><path d="M166 120 L173 128" stroke="#8A5A3A" stroke-width="4" stroke-linecap="round"/>')
    return {
        'papeterie': cabane('pap', '#C0475B', '#6A2436', pap_m, pap_et, cote),
        'tapissier': cabane('tap', '#4E9A6C', '#24503A', tap_m, tap_et, cote),
        'brocanteur': cabane('bro', '#4E68B0', '#26335E', bro_m, bro_et, cote),
    }

def deco_place():
    """Lampadaires, pots de fleurs et guirlande de lumières pour la place du marché."""
    T = 'stroke="#1B0F14" stroke-width="1.8" stroke-linejoin="round"'
    def lampadaire(x, y, h=118):
        return (f'<ellipse cx="{x}" cy="{y}" rx="46" ry="14" fill="url(#pl-halo-sol)"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="12" ry="4" fill="#000" opacity=".35"/>'
                f'<path d="M{x-7} {y} H{x+7} L{x+4} {y-10} H{x-4}Z" fill="#2A2A3A" {T}/>'
                f'<rect x="{x-2.5}" y="{y-h}" width="5" height="{h-10}" fill="#2A2A3A" {T}/>'
                f'<circle cx="{x}" cy="{y-h-10}" r="26" fill="url(#pl-halo)"/>'
                f'<path d="M{x-10} {y-h} H{x+10} L{x+8} {y-h-18} H{x-8}Z" fill="#FFE3A3" {T}/>'
                f'<path d="M{x} {y-h} V{y-h-18}" stroke="#1B0F14" stroke-width="1.2"/>'
                f'<path d="M{x-12} {y-h-18} L{x} {y-h-27} L{x+12} {y-h-18}Z" fill="#2A2A3A" {T}/>'
                f'<circle cx="{x}" cy="{y-h-29}" r="2.5" fill="#2A2A3A"/>')
    def pot(x, y, k=1, fleurs=('#E58CA0', '#F4D58A', '#B58AD6')):
        w, h = 16 * k, 14 * k
        f = ''.join(f'<circle cx="{x + dx*k}" cy="{y - h - dy*k}" r="{3.2*k:.1f}" fill="{fleurs[i % len(fleurs)]}" stroke="#1B0F14" stroke-width=".8"/>'
                    for i, (dx, dy) in enumerate(((-6, 9), (0, 14), (6, 9), (-3, 4), (4, 5))))
        return (f'<ellipse cx="{x}" cy="{y+1}" rx="{w*.7}" ry="{3*k}" fill="#000" opacity=".3"/>'
                f'<ellipse cx="{x-4*k}" cy="{y - h - 6*k}" rx="{7*k}" ry="{6*k}" fill="#3E7C59" {T}/>'
                f'<ellipse cx="{x+5*k}" cy="{y - h - 7*k}" rx="{7*k}" ry="{6*k}" fill="#4E9A6C" {T}/>'
                f'<ellipse cx="{x}" cy="{y - h - 10*k}" rx="{6*k}" ry="{6*k}" fill="#5AAE78" {T}/>{f}'
                f'<path d="M{x-w/2} {y-h} H{x+w/2} L{x+w/2-3*k} {y} H{x-w/2+3*k}Z" fill="#C8693E" {T}/>'
                f'<rect x="{x-w/2-1.5*k}" y="{y-h-3*k}" width="{w+3*k}" height="{4*k}" rx="1" fill="#D9804E" {T}/>')
    def guirlande(p0, c, p1, n=9):
        pts = [((1-t)**2*p0[0] + 2*(1-t)*t*c[0] + t*t*p1[0], (1-t)**2*p0[1] + 2*(1-t)*t*c[1] + t*t*p1[1]) for t in (i/(n+1) for i in range(1, n+1))]
        cols = ('#FFD76A', '#FFB86A', '#FFE9A8')
        b = ''.join(f'<circle cx="{x:.1f}" cy="{y+3:.1f}" r="7" fill="url(#pl-halo)"/>'
                    f'<path d="M{x:.1f} {y:.1f} v2" stroke="#1B0F14" stroke-width="1.2"/><ellipse cx="{x:.1f}" cy="{y+5:.1f}" rx="2.6" ry="3.4" fill="{cols[i % 3]}" stroke="#1B0F14" stroke-width=".9"/>'
                    for i, (x, y) in enumerate(pts))
        return f'<path d="M{p0[0]} {p0[1]} Q{c[0]} {c[1]} {p1[0]} {p1[1]}" fill="none" stroke="#1B0F14" stroke-width="1.3"/>{b}'
    g = guirlande((64, 160), (130, 184), (195, 150), 7) + guirlande((195, 150), (260, 184), (326, 160), 7)
    devant = (lampadaire(30, 548) + lampadaire(360, 548)
              + pot(146, 470, 1.1) + pot(244, 470, 1.1, ('#F4D58A', '#E58CA0', '#FFFFFF'))
              + pot(62, 560, 1.3, ('#B58AD6', '#FFFFFF', '#E58CA0')) + pot(328, 560, 1.3, ('#E58CA0', '#F4D58A', '#7FB0E0')))
    return g, devant

def puits_svg():
    """Un petit puits en pierre : margelle épaisse, pierres en assises décalées, eau qui brille,
    treuil avec corde enroulée et manivelle, seau cerclé, toit de bardeaux, un peu de lierre."""
    import math
    T = 'stroke="#1B0F14" stroke-width="2" stroke-linejoin="round"'
    cx, haut, bas, R, r = 195, 448, 500, 45, 12
    # assises de pierres
    pierres = ''
    rangs = [452, 464, 476, 488, 500]
    for i in range(len(rangs) - 1):
        y0, y1 = rangs[i], rangs[i + 1]
        pierres += f'<path d="M{cx-R} {y1} A{R} {r} 0 0 0 {cx+R} {y1}" fill="none" stroke="#5E504C" stroke-width="1.6"/>'
        dec = .5 if i % 2 else 0
        for k in range(6):
            t = math.pi * (k + dec + .5) / 6
            x = cx + R * math.cos(t)
            ya = y0 + r * math.sin(t); yb = y1 + r * math.sin(t)
            pierres += f'<path d="M{x:.1f} {ya:.1f} V{yb:.1f}" stroke="#5E504C" stroke-width="1.6"/>'
    joints_margelle = ''
    for k in range(10):
        t = 2 * math.pi * k / 10 + .2
        joints_margelle += (f'<path d="M{cx + 38*math.cos(t):.1f} {446 + 9*math.sin(t):.1f} L{cx + 51*math.cos(t):.1f} {446 + 14*math.sin(t):.1f}" '
                            f'stroke="#7E706C" stroke-width="1.3"/>')
    bardeaux = ''.join(f'<path d="M{148 + i*4.6:.1f} {394 - i*3.4:.1f} L{242 - i*4.6:.1f} {394 - i*3.4:.1f}" stroke="#6A2436" stroke-width="1" opacity="0"/>' for i in range(0))
    rangs_toit = ''.join(f'<path d="M{195 - (40 - j*9)} {392 - j*7.5} ' + ' '.join(f'Q{195 - (40 - j*9) + (q+.5)*w:.1f} {392 - j*7.5 + 3} {195 - (40 - j*9) + (q+1)*w:.1f} {392 - j*7.5}' for q in range(n) for w in [2*(40 - j*9)/n]) + '" fill="none" stroke="#6A2436" stroke-width="1.3"/>'
                         for j, n in ((0, 8), (1, 6), (2, 5), (3, 3)))
    return f"""
    <defs>
      <linearGradient id="pu-mur" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D2C6C0"/><stop offset=".45" stop-color="#B4A6A0"/><stop offset="1" stop-color="#7E706C"/></linearGradient>
      <linearGradient id="pu-bois" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A8794C"/><stop offset=".5" stop-color="#8A5A3A"/><stop offset="1" stop-color="#5A3520"/></linearGradient>
      <radialGradient id="pu-eau" cx=".4" cy=".4" r=".7"><stop offset="0" stop-color="#3E6A9A"/><stop offset="1" stop-color="#0E1A30"/></radialGradient>
      <linearGradient id="pu-toit" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C0475B"/><stop offset=".55" stop-color="#9E3346"/><stop offset="1" stop-color="#6A2436"/></linearGradient>
    </defs>
    <ellipse cx="{cx+6}" cy="508" rx="66" ry="15" fill="#000" opacity=".38"/>
    <ellipse cx="{cx-40}" cy="506" rx="6" ry="3.5" fill="#9A8A84" {T}/><ellipse cx="{cx+48}" cy="507" rx="5" ry="3" fill="#8E807C" {T}/>
    <path d="M{cx-R} {haut} V{bas} A{R} {r} 0 0 0 {cx+R} {bas} V{haut}Z" fill="url(#pu-mur)" {T}/>
    {pierres}
    <path d="M{cx-R+3} {bas-2} A{R} {r} 0 0 0 {cx+R-3} {bas-2}" fill="none" stroke="#000" stroke-width="5" opacity=".18"/>
    <path d="M{cx-51} 446 V452 A51 14 0 0 0 {cx+51} 452 V446" fill="#A89A94" {T}/>
    <ellipse cx="{cx}" cy="446" rx="51" ry="14" fill="#DCD0CA" {T}/>
    {joints_margelle}
    <ellipse cx="{cx}" cy="446" rx="38" ry="9" fill="#2A2224" stroke="#1B0F14" stroke-width="1.6"/>
    <ellipse cx="{cx}" cy="448" rx="35" ry="7" fill="url(#pu-eau)"/>
    <path d="M{cx-22} 446 Q{cx-10} 443 {cx+4} 445" stroke="#BFE3F5" stroke-width="1.6" fill="none" opacity=".7"/>
    <circle cx="{cx+14}" cy="449" r="1.6" fill="#F7E9C4"/>
    <path d="M{cx-44} 470 q-6 6 -2 14 q-6 4 -2 12" stroke="#3E7C59" stroke-width="2" fill="none"/>
    <g fill="#4E9A6C" stroke="#1B0F14" stroke-width="1"><ellipse cx="{cx-48}" cy="474" rx="4.5" ry="3" transform="rotate(-30 {cx-48} 474)"/><ellipse cx="{cx-46}" cy="486" rx="4.5" ry="3" transform="rotate(20 {cx-46} 486)"/><ellipse cx="{cx-47}" cy="497" rx="4.5" ry="3" transform="rotate(-20 {cx-47} 497)"/><ellipse cx="{cx-40}" cy="462" rx="4" ry="2.6" transform="rotate(10 {cx-40} 462)"/></g>
    <g stroke="#1B0F14" stroke-width=".8"><ellipse cx="{cx+38}" cy="504" rx="7" ry="4" fill="#3E7C59"/><circle cx="{cx+34}" cy="500" r="2.6" fill="#F4D58A"/><circle cx="{cx+40}" cy="498" r="2.6" fill="#E58CA0"/><circle cx="{cx+44}" cy="502" r="2.2" fill="#FFFFFF"/></g>
    <rect x="{cx-47}" y="384" width="9" height="66" rx="2" fill="url(#pu-bois)" {T}/>
    <rect x="{cx+38}" y="384" width="9" height="66" rx="2" fill="url(#pu-bois)" {T}/>
    <path d="M{cx-44} 392 V444 M{cx+41} 392 V444" stroke="#C99A64" stroke-width="1" opacity=".6"/>
    <rect x="{cx-40}" y="403" width="80" height="7" rx="3.5" fill="#6E4428" {T}/>
    <rect x="{cx-11}" y="399" width="22" height="15" rx="4" fill="#D9C08E" {T}/>
    <path d="M{cx-7} 399.5 V413.5 M{cx-2} 399.5 V413.5 M{cx+3} 399.5 V413.5 M{cx+8} 399.5 V413.5" stroke="#8A6E4A" stroke-width="1.2"/>
    <path d="M{cx+47} 406 h8 v12 h7" fill="none" stroke="#1B0F14" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M{cx+47} 406 h8 v12 h7" fill="none" stroke="#7A6A6A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M{cx+2} 414 V428" stroke="#D9C08E" stroke-width="2"/><path d="M{cx+2} 414 V428" stroke="#1B0F14" stroke-width=".6" stroke-dasharray="2 2"/>
    <path d="M{cx-7} 430 Q{cx+2} 422 {cx+11} 430" fill="none" stroke="#3A3A44" stroke-width="1.8"/>
    <path d="M{cx-9} 430 H{cx+13} L{cx+10} 446 H{cx-6}Z" fill="url(#pu-bois)" {T}/>
    <path d="M{cx-8.4} 434 H{cx+12.4} M{cx-7.2} 441 H{cx+11}" stroke="#4A4A56" stroke-width="2.2"/>
    <polygon points="{cx-56},396 {cx},360 {cx+56},396 {cx+50},400 {cx},366 {cx-50},400" fill="#4A2A18" {T}/>
    <polygon points="{cx-44},396 {cx},368 {cx+44},396" fill="#3A1E14" {T}/>
    <path d="M{cx} 368 V396 M{cx-22} 382 V396 M{cx+22} 382 V396" stroke="#5A3520" stroke-width="1.4"/>
    <polygon points="{cx-58},394 {cx},352 {cx+58},394 {cx+52},398 {cx},360 {cx-52},398" fill="url(#pu-toit)" {T}/>
    <path d="M{cx-58} 394 L{cx} 352 L{cx+58} 394" fill="none" stroke="#1B0F14" stroke-width="2" stroke-linejoin="round"/>
    <path d="M{cx-52} 390 L{cx-4} 356" stroke="#fff" stroke-width="2" opacity=".3" stroke-linecap="round"/>
    <path d="M{cx-44} 388 L{cx} 357 L{cx+44} 388 M{cx-30} 378 L{cx} 357 L{cx+30} 378" fill="none" stroke="#6A2436" stroke-width="1.2" opacity=".7"/>
    <circle cx="{cx}" cy="350" r="4" fill="#F4D58A" {T}/>
    """

def place_svg(C):
    """La place du marché vue de face : une cabane en face, une à gauche, une à droite,
    un petit puits au milieu, et derrière le village et la forêt."""
    C2 = cabanes(cote=True)
    dedans = lambda k: (C2 if k != 'papeterie' else C)[k].split('>', 1)[1].rsplit('</svg>', 1)[0]
    T = 'stroke="#1B0F14" stroke-width="2" stroke-linejoin="round"'
    def sapin(x, y, h, coul):
        w = h * .42
        return (f'<path d="M{x} {y-h} L{x+w*.7} {y-h*.55} L{x+w*.45} {y-h*.55} L{x+w} {y-h*.12} L{x+w*.25} {y-h*.12} V{y} H{x-w*.25} V{y-h*.12} '
                f'L{x-w} {y-h*.12} L{x-w*.45} {y-h*.55} L{x-w*.7} {y-h*.55}Z" fill="{coul}"/>')
    foret = ''.join(sapin(x, 236 + (x * 7) % 11, 70 + (x * 13) % 30, '#1A2E2A') for x in range(-10, 410, 26))
    foret += ''.join(sapin(x, 250 + (x * 5) % 9, 52 + (x * 11) % 22, '#22403A') for x in range(3, 400, 22))
    def maison(x, y, w, h, toit, fen):
        f = ''.join(f'<rect x="{x + fx}" y="{y - h + 10}" width="7" height="9" fill="#FFD76A" opacity=".9"/>' for fx in fen)
        return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#3A2C4A" stroke="#120A1E" stroke-width="1.5"/>'
                f'<path d="M{x-4} {y-h} L{x + w/2} {y-h-w*.55} L{x+w+4} {y-h}Z" fill="{toit}" stroke="#120A1E" stroke-width="1.5"/>{f}')
    village = (maison(14, 262, 40, 32, '#4A2436', (8, 25)) + maison(58, 258, 34, 28, '#2E3A5A', (13,))
               + maison(300, 260, 36, 30, '#2E3A5A', (6, 22)) + maison(340, 264, 44, 34, '#4A2436', (10, 28))
               + '<rect x="186" y="120" width="18" height="70" fill="#3A2C4A" stroke="#120A1E" stroke-width="1.5"/>'
               + '<path d="M182 122 L195 86 L208 122Z" fill="#2E3A5A" stroke="#120A1E" stroke-width="1.5"/><circle cx="195" cy="138" r="5" fill="#FFD76A"/>')
    # pavés de la place : anneaux concentriques de pavés, sans rien qui dépasse du rond
    import math
    cx, cy, RX, RY = 195, 425, 250, 170
    anneaux = [i / 9 for i in range(1, 10)]
    joints = ''
    for i, k0 in enumerate(anneaux[:-1]):
        k1 = anneaux[i + 1]
        n = int(10 + 16 * k0 * 2.2)
        dec = (math.pi / n) if i % 2 else 0
        for j in range(n):
            t = 2 * math.pi * j / n + dec
            x0, y0 = cx + RX * k0 * math.cos(t), cy + RY * k0 * math.sin(t)
            x1, y1 = cx + RX * k1 * math.cos(t), cy + RY * k1 * math.sin(t)
            joints += f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}'
    cercles = ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX*k:.1f}" ry="{RY*k:.1f}"/>' for k in anneaux[:-1])
    paves = (f'<g clip-path="url(#pl-rond)"><g fill="none" stroke="#4A3430" stroke-width="2.2">{cercles}<path d="{joints}"/></g>'
             f'<g fill="none" stroke="#A88A80" stroke-width="1" opacity=".45" transform="translate(0 -1.6)">{cercles}</g></g>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="none" stroke="#3A2620" stroke-width="12"/>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="none" stroke="#9A867C" stroke-width="8"/>'
             f'<ellipse cx="{cx}" cy="{cy - 2}" rx="{RX}" ry="{RY}" fill="none" stroke="#C8B8AE" stroke-width="2" opacity=".6"/>')
    def plaque(cx, y, nom, sous, w=116):
        return (f'<g class="place-plaque"><rect x="{cx - w/2}" y="{y}" width="{w}" height="34" rx="4" fill="#A86E44" {T}/>'
                f'<rect x="{cx - w/2 + 3}" y="{y + 3}" width="{w - 6}" height="28" rx="2" fill="none" stroke="#F4D58A" stroke-width=".8" opacity=".6"/>'
                f'<text x="{cx}" y="{y + 15}" text-anchor="middle">{nom}</text><text class="sous" x="{cx}" y="{y + 27}" text-anchor="middle">{sous}</text></g>')
    def stand(cle, nom, sous, transfo, pcx, py, enseigne=None):
        # enseigne : transformation qui pose la plaque à plat sur la devanture (même angle que la cabane)
        if enseigne:
            p = f'<g transform="{enseigne}">{plaque(100, 146, nom, sous, 124)}</g>'
        else:
            p = plaque(pcx, py, nom, sous)
        return (f'<a class="place-stand" href="#vue-{cle}" data-ouvrir="vue-{cle}" role="button" aria-label="Entrer : {nom}, {sous}">'
                f'<g transform="{transfo}">{dedans(cle)}</g>{p}</a>')
    lampions = ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#FFD76A" stroke="#1B0F14" stroke-width="1"/>'
                       for x, y in ((150, 258), (170, 268), (128, 252), (240, 258), (220, 268), (262, 252)))
    DECO = deco_place()
    return f"""<svg class="place" viewBox="0 0 390 660" preserveAspectRatio="xMidYMax meet" aria-labelledby="v-t">
  <defs>
    <linearGradient id="pl-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140A26"/><stop offset="1" stop-color="#3A2650"/></linearGradient>
    <radialGradient id="pl-halo"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".55"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
    <radialGradient id="pl-halo-sol"><stop offset="0" stop-color="#FFD76A" stop-opacity=".35"/><stop offset="1" stop-color="#FFD76A" stop-opacity="0"/></radialGradient>
    <clipPath id="pl-rond"><ellipse cx="195" cy="425" rx="250" ry="170"/></clipPath>
    <radialGradient id="pl-pierre" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#8E7068"/><stop offset="1" stop-color="#6B4F4A"/></radialGradient>
    <radialGradient id="pl-lueur" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="#F4D58A" stop-opacity=".28"/><stop offset="1" stop-color="#F4D58A" stop-opacity="0"/></radialGradient>
  </defs>
  <rect x="-200" y="-400" width="790" height="1200" fill="url(#pl-ciel)"/>
  <g transform="translate(0 50)">
  <g fill="#F7E9C4">{''.join(f'<circle cx="{(i*73) % 390}" cy="{20 + (i*37) % 150}" r="{1 + i % 2 * .6}"/>' for i in range(22))}</g>
  <circle cx="350" cy="86" r="16" fill="#F7E9C4"/><circle cx="357" cy="80" r="14" fill="#1E1236"/>
  {foret}
  <path d="M-200 262 Q195 246 590 262 V700 H-200Z" fill="#2E4A36"/>
  <ellipse cx="195" cy="425" rx="250" ry="170" fill="url(#pl-pierre)"/>
  {paves}
  <ellipse cx="195" cy="415" rx="230" ry="160" fill="url(#pl-lueur)" clip-path="url(#pl-rond)"/>
  {stand('papeterie', 'La papeterie', 'enveloppes du jour', 'translate(115 150) scale(.8)', 195, 266)}
  {stand('tapissier', 'Le tapissier', 'murs et sols', 'translate(-2 172) matrix(.78 -.17 0 1 0 0) scale(.84)', 0, 0, 'translate(-2 172) matrix(.78 -.17 0 1 0 0) scale(.84)')}
  {stand('brocanteur', 'Le brocanteur', 'chercher un objet', 'translate(392 172) matrix(-.78 -.17 0 1 0 0) scale(.84)', 0, 0, 'translate(260.96 143.44) matrix(.6552 .1428 0 .84 0 0)')}
  {DECO[0]}
  <g class="puits" aria-hidden="true" transform="translate(195 445) scale(.88) translate(-195 -505)">{puits_svg()}</g>
  {DECO[1]}
  </g>
</svg>"""

def village():
    C = cabanes()
    def stand(cle, nom, sous, pos):
        return (f'<button class="stand stand-{pos}" type="button" data-ouvrir="vue-{cle}" aria-label="Entrer : {nom}, {sous}">'
                f'{C[cle]}<span class="plaque bois">{nom}<small>{sous}</small></span></button>')
    def env(src, nom, prix, tag=''):
        t = f'<span class="b-tag">{tag}</span>' if tag else ''
        return f'<a class="b-env" href="#" data-demo="Enveloppe « {nom} » : Acheter (1 objet, {prix} 🪙) ou ×5.">{t}{img(S + src, "", "")}<b>{nom}</b><span>{prix} 🪙</span></a>'
    def tete(cle, nom, sous):
        return (f'<div class="vue-tete"><button class="vue-retour" type="button" data-retour>‹ La place</button>'
                f'<div class="vue-titre"><span class="vue-mini">{C[cle]}</span><span><b>{nom}</b><small>{sous}</small></span></div></div>')
    tampons = ''.join(f'<span class="{"fait" if i < 7 else ""}"></span>' for i in range(10))
    objets = [('pilea.svg', 'Pilea'), ('volubilis.svg', 'Volubilis'), ('lettres-plume.svg', 'Encrier'), ('boule-a-neige.svg', 'Boule à neige'), ('coupe.svg', 'Coupe'), ('cadre-piece.svg', 'Cadre')]
    objs = ''.join(f'<a class="bro-objet" href="#" data-demo="« {n} » : le prendre contre 1 étoile ?">{img(S + f, "", "")}<span>{n}</span><b>1 ★</b></a>' for f, n in objets)
    c = f"""<h1 class="sr">Mon village</h1>
<section class="village vue vue-place" id="vue-place" aria-labelledby="v-t">
  <h2 class="village-titre" id="v-t">La place du marché</h2>
  <button class="village-tampons" type="button" data-feuille="feuille-tampons" aria-label="Carte de tampons : 7 sur 10">
    <span class="vt-tampon" aria-hidden="true"></span><span class="vt-compte">7/10</span>
  </button>
  {place_svg(C)}
</section>

<div class="feuille-voile" id="feuille-tampons" hidden>
  <div class="feuille" role="dialog" aria-modal="true" aria-labelledby="ft-titre">
    <h2 id="ft-titre">Carte de tampons</h2>
    <div class="b-tampons vue-tampons" role="img" aria-label="7 tampons sur 10">{tampons}</div>
    <p class="vue-note" style="margin:10px 0 14px">Tu as <b style="color:#F7E9C4">7 tampons sur 10</b>. Chaque enveloppe achetée à la papeterie donne un tampon. À 10 tampons, tu gagnes 1 ★.</p>
    <button type="button" class="btn-bord" style="width:100%" data-fermer>Fermer</button>
  </div>
</div>

<section class="vue vue-boutique" id="vue-papeterie" hidden aria-label="La papeterie">
  {tete('papeterie', 'La papeterie', 'les enveloppes changent à minuit')}
  <div class="b-envs vue-envs">
    {env('enveloppe-noel.svg', 'Noël', 200, 'Nouvelle')}
    {env('enveloppe-bleue.svg', 'Cinéma', 180, 'Thème')}
    {env('enveloppe-rose.svg', 'Plantes', 150)}
    {env('enveloppe-verte.svg', 'Potager', 150)}
  </div>
  <p class="vue-note">Touche une enveloppe : Acheter (1 objet au hasard) ou ×5.</p>
  <div class="carte b-bloc"><div class="m-tete"><h3 class="e-titre">Carte de tampons</h3><span class="b-note">7 / 10</span></div>
    <div class="b-tampons vue-tampons" role="img" aria-label="7 tampons sur 10">{tampons}</div>
    <p class="vue-note" style="margin:6px 0 0">Chaque enveloppe achetée donne un tampon. 10 tampons = 1 ★.</p></div>
</section>

<section class="vue vue-boutique" id="vue-tapissier" hidden aria-label="Le tapissier">
  {tete('tapissier', 'Le tapissier', 'papiers peints et sols')}
  <div class="b-tuiles vue-tuiles">
    <a class="b-tuile" href="#" data-demo="Ouvre les 42 papiers peints."><span class="b-ico">{ICO['papier-peint']}</span><b>Papiers peints</b><span>42 motifs</span></a>
    <a class="b-tuile" href="#" data-demo="Ouvre les 18 sols."><span class="b-ico">{ICO['sol']}</span><b>Sols</b><span>18 sols</span></a>
    <a class="b-tuile" href="#" data-demo="Crée un papier peint ou un sol sur mesure."><span class="b-ico">{ICO['sur-mesure']}</span><b>Sur mesure</b><span>ton motif</span></a>
  </div>
  <h3 class="titre-section">Nouveautés</h3>
  <div class="motifs">
    <a href="#" data-demo="Papier peint « Fleurs roses » · 300 🪙" style="background:repeating-linear-gradient(45deg,#F2C6D0 0 8px,#E58CA0 8px 10px)"></a>
    <a href="#" data-demo="Papier peint « Rayures bleues » · 300 🪙" style="background:repeating-linear-gradient(90deg,#BFE3F5 0 9px,#7FB0E0 9px 14px)"></a>
    <a href="#" data-demo="Sol « Damier » · 250 🪙" style="background:conic-gradient(#E9D3B0 25%,#8A5A3A 0 50%,#E9D3B0 0 75%,#8A5A3A 0) 0 0/20px 20px"></a>
    <a href="#" data-demo="Papier peint « Étoiles » · 300 🪙" style="background:radial-gradient(#F4D58A 2px,transparent 3px) 0 0/14px 14px,#2A1840"></a>
  </div>
</section>

<section class="vue vue-boutique" id="vue-brocanteur" hidden aria-label="Le brocanteur">
  {tete('brocanteur', 'Le brocanteur', 'n’importe quel objet contre 1 ★')}
  <label class="bro-recherche"><span class="sr">Chercher un objet</span>{ICO['loupe']}<input type="search" id="bro-q" placeholder="Chercher un objet…"></label>
  <div class="bro-objets">{objs}</div>
  <p class="vue-note">Tu as 9 ★. Une étoile s’achète aussi 1 000 🪙.</p>
</section>"""
    page('p2-village.html', 'Mon village', 'boutique', c)
    h = (ICI / 'p2-village.html').read_text(encoding='utf-8').replace('<body>', '<body class="ecran-unique page-village">')
    (ICI / 'p2-village.html').write_text(h, encoding='utf-8')

def proposition_2():
    """Même contenu que la version 1, avec les onglets Mon atelier · Mon manoir · Mon village."""
    global PROPOSITION_2
    PROPOSITION_2 = True
    nav = onglets_2
    for src, dest, actif in (('aujourdhui-ecran.html', 'p2-atelier.html', 'aujourdhui'), ('manoir-maison.html', 'p2-manoir.html', 'manoir')):
        h = (ICI / src).read_text(encoding='utf-8')
        i = h.index('<nav class="onglets"'); j = h.index('</nav>', i) + len('</nav>')
        h = h[:i] + nav(actif) + h[j:]
        h = h.replace('(Boutique).', '(Mon village · le brocanteur).').replace('href="boutique.html"', 'href="p2-village.html"')
        h = h.replace('Aujourd’hui · sur un écran', 'Mon atelier')
        (ICI / dest).write_text(h, encoding='utf-8')
    village()
    v = ICI / 'p2-village.html'
    v.write_text(v.read_text(encoding='utf-8').replace('href="boutique.html"', 'href="p2-village.html"'), encoding='utf-8')
    PROPOSITION_2 = False

def proposition_3():
    """Comme la proposition 2, mais Mon village est une ruelle de boutiques (voir ruelle.py)."""
    global PROPOSITION_3
    PROPOSITION_3 = True
    for src, dest, actif in (('p2-atelier.html', 'p3-atelier.html', 'aujourdhui'), ('p2-manoir.html', 'p3-manoir.html', 'manoir')):
        h = (ICI / src).read_text(encoding='utf-8')
        i = h.index('<nav class="onglets"'); j = h.index('</nav>', i) + len('</nav>')
        h = h[:i] + onglets_2(actif, 'p3-') + h[j:]
        h = h.replace('href="p2-village.html"', 'href="p3-village.html"').replace('(Mon village · le brocanteur)', '(Mon village · le Brocanteur)')
        (ICI / dest).write_text(h, encoding='utf-8')
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ruelle, potions
    ruelle.construire(globals())
    potions.construire(globals())
    PROPOSITION_3 = False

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
    ('p2-atelier.html', 'Proposition 2 · Mon atelier', 'Les mêmes pages, avec les onglets Mon atelier · Mon manoir · Mon village.'),
    ('p2-village.html', 'Proposition 2 · Mon village', 'La place du marché : 3 cabanes, on entre dans chacune.'),
    ('p3-concours.html', 'Proposition 3 · Concours', '4 onglets : Concours, Potions, Mon manoir, Mon village.'),
    ('p3-potions.html', 'Proposition 3 · Salle des potions', 'La cheminée, la chouette et sa bourse, le chaudron, les étagères de potions.'),
    ('p3-village.html', 'Proposition 3 · La ruelle des boutiques', 'Célestine et ses livres, la Boutique de motifs, le Brocanteur.'),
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
    proposition_2()
    proposition_3()
    print('pages générées dans', ICI)
