# Consigne : maquettes de la nouvelle interface en 3 pages de « Mon manoir enchanté »

## Ta mission

Tu dessines les **maquettes visuelles** de la nouvelle interface du jeu « Mon manoir enchanté ». Elles doivent être **cliquables**, mais elles ne sont **pas encore le jeu**.

- Travaille dans le dépôt `prunalie/lesjeuxdeprunalie`, mais **ne modifie pas le jeu**. Laisse intacts `stickers-iso/game.js`, `stickers-iso/index.html`, `stickers-iso/style.css` et `stickers-iso/manoir.css`.
- Crée tes maquettes dans un dossier à part : `maquettes/3-pages/`.
  - Une page HTML par écran.
  - Du CSS et des SVG dans le dossier.
  - Aucune donnée réelle, aucune connexion à Firebase : des données d'exemple écrites dans les pages.
- Les maquettes doivent s'ouvrir directement dans un navigateur, sans compilation.
- Elles seront ensuite intégrées dans le vrai jeu dans une autre session. **Garde des noms de classes CSS clairs et un code simple**, pour qu'on puisse les reprendre facilement.
- Lis d'abord le jeu (`stickers-iso/`) pour comprendre ce qui existe. Les illustrations du manoir sont dans `stickers-iso/manoir/` (`accueil`, `conseil`, `potions`, `evenements`, `themes`) : réutilise-les autant que possible.
- Réponds en français. Le jeu est entièrement en français.

## Le jeu en bref

« Mon manoir enchanté » est un jeu de décoration de pièces en vue isométrique, avec des stickers (objets) à collectionner. La plupart des joueuses jouent **sur téléphone**, beaucoup sur **iPhone**.

**Le cœur du jeu, c'est le concours quotidien**, qui fait vivre chaque thème sur 3 jours :
- **la veille, le conseil** : on vote pour le thème du lendemain en classant 3 propositions (3, 2 et 1 cœurs), et on peut proposer une idée. Fin du vote à 20 h ;
- **le jour J, l'atelier** : on décore une pièce sur le thème du jour et on la publie avant minuit ;
- **le lendemain, la galerie** : on départage les pièces d'hier en duels (« quelle pièce préfères-tu ? », jamais la sienne) jusqu'à 20 h. Le gagnant est dévoilé à 20 h.

**Autour du concours :**
- **la chouette** donne une bourse de pièces 🪙 chaque matin ;
- **la potion du jour** se remplit avec 4 actions : ouvrir la bourse, voter au conseil, proposer une idée, faire ses duels. 7 potions = un objet en cadeau. Après 20 h, les ingrédients des votes sont offerts aux joueuses qui n'avaient pas joué avant 20 h ;
- **la boutique** : enveloppes de stickers du jour, Décor (papiers peints, sols, papier peint sur mesure), options d'aménagement payées en étoiles, recherche d'un objet contre une étoile ;
- **le grimoire des objets** : la collection par thèmes, les récompenses de collection, les doublons à vendre ;
- **Mes pièces** : les pièces de la joueuse, qu'elle décore librement (couleurs, lumière, aménagement, export en image) ;
- **Créer pour le jeu** : proposer un sticker de sa création, retoucher des objets ;
- **les évènements** (en ce moment le calendrier de l'Avent, une case par jour, parfois une « Nouveauté ») ;
- **en haut de l'écran** : les pièces 🪙 et les étoiles ⭐, la boîte aux lettres, les nouveautés, les paramètres, et la fée « ? » qui fait la visite guidée.

**Bientôt (avec un ruban « À venir » pour l'instant) :** la grande maison (boule à neige) et le grimoire des sortilèges.

## Ce qui ne va pas aujourd'hui

L'accueil actuel est une **scène de bibliothèque** avec 9 objets à toucher, sans étiquette : chouette, fioles, grimoire des objets, grimoire des sortilèges, boule à neige, cadre, ardoise, coupe, lettre et plume.
1. **Il y a trop de portes d'entrée** (environ 15), et il faut deviner que la coupe veut dire « concours ».
2. **L'action principale, décorer sa pièce du concours, est cachée** à l'étape 2 sur 3, derrière la coupe.
3. **Le concours mélange trois jours** (demain, aujourd'hui, hier) avec des noms qui ne disent pas le moment.
4. **Deux listes de tâches du jour se recouvrent** : les 4 actions de la potion sont des actions du concours, mais elles vivent dans une autre salle.
5. **Le calendrier de l'Avent se trouve par un balayage** que personne ne devine.

**Le but : une interface la plus simple possible pour une débutante, toujours aussi belle, qui met en avant le concours.**

## La nouvelle organisation (décisions validées)

Une **barre d'onglets fixe en bas** avec **3 onglets illustrés et nommés**. On sait toujours où l'on est.

### 🏆 Onglet 1 : « Aujourd'hui » (la page qui s'ouvre au lancement)

Tout ce qu'on fait chaque jour, dans l'ordre d'importance :
1. **La chouette et sa bourse**, en haut de page. Elle attend la joueuse tant que la bourse n'est pas ouverte, puis montre que c'est fait.
2. **La potion du jour sert de barre de progression de la page** : 4 ingrédients, un par action cochée. Il n'y a plus de liste de tâches séparée.
3. **Le concours, sur une seule page qui se lit de haut en bas**, sans étapes à faire défiler avec des flèches. Une petite frise **Hier → Aujourd'hui → Demain** montre qu'un même thème passe par ces 3 jours. Les trois cartes, dans cet ordre :
   1. **« Aujourd'hui · L'atelier »**, la carte mise en avant, la plus grande : le thème du jour, avec un gros bouton « Décorer ma pièce ». Une fois la pièce publiée : « ✓ Publiée · tu peux encore la modifier jusqu'à minuit ».
   2. **« Hier · La galerie »** : vote pour les pièces d'hier, avec le nombre de duels restants (« 2 duels sur 5 »). Après 20 h : le gagnant dévoilé.
   3. **« Demain · Le conseil »** : le vote du thème de demain (jusqu'à 20 h), avec « Proposer une idée ». Après 20 h : le thème de demain est connu.

   **Les noms du concours :** le moment en titre (« Aujourd'hui », « Hier », « Demain ») et le nom du manoir en petit sous-titre (« L'atelier », « La galerie », « Le conseil »).
4. **Un lien « 🏅 Palmarès »** pour les résultats et l'historique des concours, au lieu de les afficher sur la page du jour.
5. **L'évènement du moment** (calendrier de l'Avent) en bandeau, quand il y en a un.

### 🏠 Onglet 2 : « Mon manoir »

- **On garde une bibliothèque, mais dans une nouvelle version**, et seulement sur cette page. C'est le décor de « Mon manoir ».
  - **Chaque objet porte une étiquette visible** (par exemple une petite plaque dorée) : on ne doit plus jamais deviner.
  - Il y a moins d'objets, puisque le concours et la boutique sont partis dans les autres onglets.
  - **Propose 2 ou 3 variantes** de cette bibliothèque (composition, nombre d'objets, style des étiquettes), dont au moins une très lisible sur un petit écran d'iPhone.
- **Ce qu'on y trouve :**
  - Mes pièces ;
  - le grimoire des objets (collection et doublons) ;
  - l'étagère des potions (les 7 potions et le chaudron) ;
  - la grande maison et le grimoire des sortilèges, avec le ruban « À venir » tant qu'ils ne sont pas sortis.

### 🛍️ Onglet 3 : « Boutique »

- les enveloppes du jour ;
- le bouton « 🔍 Rechercher un objet · 1 ⭐ » ;
- le Décor (papiers peints, sols, sur mesure) ;
- les options d'aménagement en étoiles ;
- « Créer pour le jeu » : proposer un sticker, objets à retoucher.

### En haut, sur toutes les pages

Les pièces 🪙 et les étoiles ⭐, la boîte aux lettres, les nouveautés, les paramètres et la fée « ? ».

## Contraintes

- **Téléphone d'abord** : tout doit être confortable de **360 à 430 px de large**. Vérifie aussi le petit iPhone (375 × 667), et sur tablette et ordinateur, une colonne centrée.
  - Pas de défilement horizontal de la page.
  - Des zones à toucher d'au moins 44 px.
  - La barre d'onglets ne doit pas être cachée par la barre d'accueil de l'iPhone (`env(safe-area-inset-bottom)`).
- **Garder l'ambiance du thème « manoir »** : nuit, violet profond et or, magique, chaleureux et un peu précieux.
  - Couleurs actuelles :
    - fond `#1B1030` ;
    - panneaux `#2A1840` et `#35204D` ;
    - texte `#F7E9C4` ;
    - texte secondaire `#D2BF93` ;
    - or `#E6B85C` (clair `#F4D58A`, foncé `#8A6425`).
  - Polices actuelles : **Cinzel** pour les titres, **Cormorant Garamond** pour le texte. Le jeu charge aussi Fredoka et Nunito. Garde ou ajuste, mais reste lisible sur un petit écran : le texte courant ne doit pas être trop fin ni trop petit.
- **Rubans « À venir »** sur ce qui n'est pas encore sorti.
- **Une nouvelle joueuse** doit comprendre en quelques secondes quoi faire. La fée présente d'abord seulement la carte du thème du jour ; le vote et le conseil se découvrent ensuite.
- **Les outils de l'administratrice** (Menu admin) ne font pas partie des maquettes. Prévois seulement un emplacement discret, par exemple un bouton dans les paramètres.
- **Rien ne doit disparaître** : tout ce qui existe aujourd'hui doit rester accessible dans la nouvelle organisation. Si tu ne sais pas où placer quelque chose, propose un endroit et signale-le.

## Écrans et états à montrer

1. **Aujourd'hui**, le matin : bourse pas encore ouverte, potion vide, pièce pas publiée, duels à faire, vote du conseil ouvert.
2. **Aujourd'hui**, dans l'après-midi : bourse ouverte, pièce publiée, 2 duels sur 5, potion à moitié remplie.
3. **Aujourd'hui**, après 20 h : gagnant d'hier dévoilé, thème de demain connu, potion complète (avec un ingrédient « offert 🎁 »).
4. **Aujourd'hui**, pour une nouvelle joueuse : la première bulle de la fée sur la carte du thème du jour.
5. **Aujourd'hui** avec le bandeau du calendrier de l'Avent.
6. **Mon manoir** : les 2 ou 3 variantes de bibliothèque.
7. **Boutique**.
8. **Palmarès**.

Ajoute une page `maquettes/3-pages/index.html` qui liste tous les écrans, avec un lien vers chacun.

## Ce que tu me rends

- Les maquettes dans `maquettes/3-pages/`, avec la page d'index.
- **Des captures d'écran** de chaque écran en largeur iPhone (390 px), pour que je puisse les regarder sans rien installer.
- **Un court texte en français** qui explique :
  - tes choix ;
  - les variantes de bibliothèque ;
  - ce que tu as placé autrement que dans cette consigne, et pourquoi ;
  - les questions qui restent.
- **Pousse ton travail sur une branche à part** (pas sur `main`), et dis-moi son nom.
