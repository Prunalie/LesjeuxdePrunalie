# Maquettes · nouvelle interface en 3 pages

Ouvrir `index.html` dans un navigateur : tout est statique, sans build ni Firebase. Les données sont des exemples.
Les captures en largeur iPhone (390 px) sont dans `captures/`.

- `style.css` : toutes les couleurs, polices et composants (noms de classes en français).
- `app.js` : quelques interactions de démo (ouvrir la bourse, fermer la bulle de la fée, paramètres, petits messages).
- `svg/` : illustrations ajoutées pour les maquettes. Les autres viennent de `stickers-iso/manoir/` (non modifié).
- `_outils/generer.py` : régénère les pages HTML (`python3 maquettes/3-pages/_outils/generer.py`). Les pages restent de simples fichiers HTML.

Aucun fichier du jeu n'a été modifié (`stickers-iso/` est intact).

## Les choix

**Barre du haut, identique partout.** Solde (pièces | étoiles, qui mène à la boutique), boîte aux lettres avec pastille, nouveautés, paramètres, fée « ? ». Pas de nom du jeu, pour laisser la place aux boutons de 44 px, même à 360 px de large.

**Aujourd'hui.** De haut en bas : la chouette (avec « Bonjour Lila »), la potion du jour, puis le concours, puis le Palmarès.
- La potion est la barre de progression de la page : 4 ingrédients (Bourse, Conseil, Idée, Duels), qui se cochent quand on fait l'action. Pas de liste de tâches à part. Un ingrédient « offert 🎁 » s'affiche en rose.
- Le concours commence par une frise *Hier → Aujourd'hui → Demain* (« on vote · on décore · on choisit ») : c'est elle qui explique en une ligne qu'un thème vit 3 jours.
- Les cartes reprennent l'ordre demandé : l'atelier (la plus grande, cadre doré lumineux, gros bouton « Décorer ma pièce »), la galerie, le conseil. Le moment (« Aujourd'hui · L'atelier ») est en petit au-dessus, le titre dit ce qu'on fait.
- Chaque carte a son heure limite en pastille (⏳ 15 h, 20 h), qui devient le résultat après 20 h.

**Nouvelle joueuse.** La page est assombrie sauf la carte de l'atelier ; la fée explique seulement le thème du jour. Sa bulle annonce qu'elle présentera la galerie puis le conseil les jours suivants.

**Mon manoir : 3 variantes**, à choisir avec les boutons en haut de page (ces boutons n'existeraient pas dans le jeu).
- **A · Les cases** : la suite de la dernière version de l'accueil. Une case décorée par trésor, « Mes pièces » en grande case, plaque dorée sous chaque objet.
- **B · Les étagères** : une étagère par ligne, l'objet à gauche, le nom et un sous-titre lisibles à droite. **La plus lisible sur petit iPhone** : gros textes, une seule colonne, aucune plaque qui se chevauche.
- **C · La scène** : une vraie pièce illustrée avec les objets posés et des plaques en bois. La plus jolie, mais les textes sont plus petits.

**Boutique.** Carte de tampons, puis « Rechercher un objet · 1 ★ » en gros bouton, les enveloppes du jour (Acheter / ×5), le Décor, l'aménagement en étoiles (Décor, Jardin, Étages, Taille sur mesure · 4 ★), et « Créer pour le jeu » tout en bas.

**Palmarès.** Podium d'hier, tes chiffres, historique. Accessible depuis Aujourd'hui (lien en bas, et bouton « Voir le classement » après 20 h).

**Aujourd'hui sur un seul écran** (`aujourdhui-ecran.html`, ajouté ensuite). Tout tient entre la barre du haut et les onglets, sans défiler : bourse et potion côte à côte, l'atelier en grand, galerie et conseil côte à côte, puis 8 raccourcis (Une idée, Palmarès, Avent, Mes pièces, Grimoire, Potions, Enveloppes, Chercher · 1 ★). Le détail s'ouvre dans d'autres pages. Sur les écrans moins hauts (iPhone SE 375 × 667, Android 360 × 740), les vignettes des duels et du conseil disparaissent et seule la première rangée de raccourcis reste.

**Mon manoir sur un seul écran** (`manoir-ecran.html`). Sans défiler : toutes les pièces en vignettes (+ « Nouvelle »), le grimoire des objets (collection, doublons) et l'étagère des potions avec leur barre de progression, la grande maison et les sortilèges « À venir », puis 4 raccourcis : Récompenses, Doublons, Ma maison (l'ancien « Assemble tes pièces ») et Mes victoires (le Palmarès). Au-delà de 8 pièces, « Tout voir » ouvre la liste complète.

**Boutique sur un seul écran** (`boutique-ecran.html`). Sans défiler : « La boutique du jour » avec la petite boutique en porcelaine en vitrine et les 4 enveloppes du jour sur son étal (toucher une enveloppe ouvre Acheter / ×5), puis tampons et « Chercher un objet · 1 ★ », puis le Décor (papiers peints, sols, sur mesure). L'aménagement en étoiles est passé dans Mon manoir ; « Proposer un sticker » et « Objets à retoucher » dans Aujourd'hui (raccourcis Sticker et Retouches).

**Mon manoir · la grande maison** (`manoir-maison.html`), pour la sortie de la grande maison. On arrive directement devant sa maison, dessinée comme dans le jeu : un grand espace isométrique ouvert (murs à lambris roses, parquet), sur l'herbe sous un ciel clair. Les menus sont 3 petits boutons en colonne, alignés à gauche, avec un seul mot : Pièces, Grimoire (collection, récompenses, doublons) et Sortilèges (bientôt). « Aménager ma maison » ouvre la personnalisation de la maison (placer les pièces, étages, jardin, taille, décor), qui sera un menu à part. Le gros bouton « Aménager ma maison » est en bas. L'étagère des potions, les récompenses et les victoires passent dans l'onglet Aujourd'hui (raccourcis Potions, Récompenses, Palmarès).

**Proposition 2** (`p2-atelier.html`, `p2-manoir.html`, `p2-village.html`). Mêmes pages, avec les onglets « Mon atelier · Mon manoir · Mon village ». Mon village est une place de marché ronde, de nuit : une cabane en face, une à gauche, une à droite, un petit puits au milieu, la forêt derrière. Sur l'étal de chaque cabane on voit ce qui est à vendre : la papeterie (enveloppes du jour, carte de tampons), le tapissier (papiers peints, sols, sur mesure) et le brocanteur (chercher un objet contre 1 ★). Toucher une cabane fait entrer dans la boutique ; « ‹ La place » fait ressortir.

**Proposition 3 · 4 onglets : Concours, Potions, Mon manoir, Mon village** (`p3-concours.html`, `p3-potions.html`, `p3-manoir.html`, `p3-village.html`, dessins dans `_outils/ruelle.py` et `_outils/potions.py`). **Concours** reprend l'ancien « Aujourd'hui » sans la bourse ni la potion, avec en haut la frise Hier · Aujourd'hui · Demain. **Salle des potions** : une pièce en perspective d'après l'image d'inspiration (même angle : fenêtre et plan de travail sur le mur de gauche, étagères et cheminée sur celui de droite). On touche la chouette (bourse), les étagères (3/7), le chaudron (7 potions = 1 vœu), et le flacon de la potion du jour ou le grimoire : ils ouvrent le menu de la potion, avec les 4 ingrédients et un bouton « J'y vais » par action (la bourse montre la chouette ; conseil, idée et duels mènent à la bonne carte de Concours). Le décor est une image, `objets/salle-potions.webp` ; pour la refaire : `python3 _outils/salle.py`, puis `node _outils/rendre-salle.js salle.png 1.5`, puis convertir en webp. La chouette est celle du jeu (`stickers-iso/manoir/accueil/`), les flacons sont des SVG à part (`svg/flacon-0…4.svg`).
- **Les livres à 2 couleurs** (`livres-2-couleurs.html`, page à part) : 6 designs de livres dessinés seulement avec les 2 couleurs déjà réglées pour une enveloppe (`color` = la couverture, `seal` = les décors), sans image : le cachet, le grimoire, la reliure à deux tons, le papier à motifs, le médaillon, le conte du soir. **Design choisi : le médaillon**, avec toute la reliure du dos dans la couleur 2 ; c'est lui qu'on voit sur les livres du jour de Célestine (les couvertures illustrées `celestine-livre-*.webp` ne sont plus utilisées, gardées au cas où). On peut y essayer ses couleurs et ses noms. Le dessin est dans `livres-2-couleurs.js` : `Livres2.dessine({ design, c1, c2, nom, id, cuir, varie })` renvoie un SVG prêt à poser dans le jeu ; les ombres, les reflets et la couleur du nom sont calculés, et la couleur 2 est éclaircie ou foncée si elle ne se voit pas sur la couleur 1.
- **La ruelle** : une rue pavée au crépuscule, en vraie perspective, d'après l'image d'inspiration (la Boutique de motifs rouge à gauche, Célestine en vert au fond, le Brocanteur bleu à droite, l'escalier et la petite rue de chaque côté de Célestine). Deux lanternes par boutique, toutes du même modèle et à la même hauteur ; vitrines rangées, meubles tournés vers la rue ; fleurs réduites (un pot par trottoir). On touche une boutique pour y entrer ; le bouton des tampons est en bas à gauche. Le décor est une image, `objets/ruelle.webp` ; pour la refaire : `python3 _outils/ruelle_scene.py`, puis `node _outils/rendre-salle.js ruelle.png 1.5 ruelle-source.svg`, puis convertir en webp. Les lettres des enseignes viennent de la police Cinzel (licence libre OFL, dans `_outils/polices/` ; il faut `pip install fonttools brotli`).
- **La Boutique de Célestine** (dans la maison d'angle au fond) : librairie ancienne verte, vitrine de livres d'où s'échappent des étincelles. Dedans, d'après l'image d'inspiration : une grande bibliothèque en perspective, Célestine (une renarde de trois quarts, chapeau prune, lunettes rondes, robe verte étoilée, d'après le modèle fourni ; elle respire et cligne des yeux grâce à `celestine-paupieres.webp`) accoudée à son comptoir, et sur la moitié basse de l'écran le comptoir avec les 6 livres du jour (design « médaillon » à 2 couleurs), ruban NEW sur les nouveaux. La flèche en haut à gauche ramène à la ruelle, toucher les bibliothèques du fond, n'importe où, ouvre tous les livres (une pancarte pendue au fond l'indique, et de petits éclats y brillent de temps en temps pour le suggérer) ; la pile de livres du comptoir est une simple décoration. Les noms sont ceux des vrais livres du jeu. Tout est dessiné par `_outils/celestine_scene.py` (il affiche chaque morceau et son échelle ; `rendre-salle.js` en fait des images, à convertir en webp dans `objets/celestine*.webp`). Un livre ouvert montre la collection (en couleurs les objets obtenus, au crayon ceux qui manquent, liseré doré pour les rares), avec « Demander à Célestine · 50 🪙 », « 5 objets · 250 🪙 » et « Marque-page · 1 ⭐ ». « Demander » joue l'animation : pages qui défilent, qui ralentissent, un dessin qui sort de la page, puis « Nouvel objet ! ».
- **La Boutique de motifs** (maison de gauche, magasin de tissus rouge ; elle s'appelait « Le Tapissier »). Même construction que chez Célestine : la pièce pleine de tissus pliés, une souris couturière dans le même style que Célestine (de trois quarts, foulard noué, mètre ruban au cou, robe patchwork vieux rose et terre cuite, l'aiguille à la main ; elle respire et cligne des yeux), et sur la moitié basse un étal de 12 rouleaux d'après la photo d'inspiration, à faire glisser sur le côté. Toucher un rouleau ouvre sa fiche : prix ou « À toi ✓ », Essayer, Acheter. Dessinée par `_outils/motifs_scene.py` et `_outils/souris.py` (images `objets/motifs-*.webp`).
- **Le Brocanteur** (maison de droite, boutique bleue) : recherche « chaise », étiquettes de genres, 12 chaises de toutes les collections avec « du livre … », rareté, prix et « ×2 / déjà à toi ».
Les objets montrés viennent du catalogue du jeu (vignettes réduites dans `objets/`). Pièces détachées réutilisables dans `objets/` : les 3 devantures de face (`devanture-*.webp`, fond transparent), Célestine (`celestine.webp`), ses 6 livres (`celestine-livre-*.webp`), et dans `svg/ruelle/` : le brocanteur en pied, un livre ouvert vide.

## Ce que j'ai placé autrement, et pourquoi

- **Bandeau de l'évènement (Avent)** : placé juste sous la chouette, et non tout en bas. En bas, personne ne le verrait pendant un évènement qui ne dure que quelques semaines. À trancher.
- **Polices** : Cinzel pour les titres, Cormorant Garamond pour le texte, **Nunito pour les petits chiffres et étiquettes** (soldes, pastilles, compteurs) : Cormorant devient difficile à lire en dessous de 15 px.
- **Ingrédients près des cartes** : la potion renvoie aux cartes (Duels → galerie, Conseil et Idée → conseil) plutôt que de répéter une liste.
- **Le conseil** : « Proposer une idée » est un bouton secondaire à côté de « Classer mes 3 favoris ».
- **Menu admin** : un bouton discret en bas des Paramètres (non maquetté au-delà).
- **« Revoir la visite guidée »** : dans les Paramètres, en plus du bouton fée « ? ».

## Où sont passés les éléments actuels (rien ne disparaît)

| Aujourd'hui dans le jeu | Dans les maquettes |
|---|---|
| Chouette, bourse | Aujourd'hui, en haut |
| Salle des potions, chaudron | Potion du jour (Aujourd'hui) + étagère des potions (Mon manoir) |
| Concours, vote, conseil, historique | Aujourd'hui (3 cartes) + Palmarès |
| Mes pièces | Mon manoir |
| Ma maison « Assemble tes pièces » | Mon manoir, dans « Mes pièces » (à confirmer) |
| Grimoire des objets, récompenses, doublons | Mon manoir → Grimoire des objets |
| Grande maison, Grimoire des sortilèges | Mon manoir, avec ruban « À venir » |
| Boutique, tampons, enveloppes, recherche, Décor, aménagement | Boutique |
| Proposer un sticker, objets à retoucher | Boutique → Créer pour le jeu |
| Calendrier de l'Avent, évènements | Bandeau sur Aujourd'hui |
| Compte à rebours « Grosse mise à jour » | Même emplacement que le bandeau d'évènement (un seul bandeau à la fois) |
| Boîte aux lettres, nouveautés, paramètres | Barre du haut |
| Menu admin | Paramètres, bouton discret |

## Questions ouvertes

1. Quelle variante de Mon manoir garder (A, B ou C) ? Ou A sur grand écran et B sur petit ?
2. Le bandeau d'évènement sous la chouette, ça te va ?
3. « Ma maison · Assemble tes pièces » : la ranger dans « Mes pièces », ou la fusionner avec la grande maison à venir ?
4. Le Palmarès suffit-il en lien depuis Aujourd'hui, ou faut-il aussi un accès depuis Mon manoir (tes victoires) ?
5. Après minuit, la carte de l'atelier passe-t-elle directement au thème suivant, ou garde-t-elle « Publiée » jusqu'au matin ?
