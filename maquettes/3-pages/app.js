/* Petites interactions des maquettes (aucune donnée réelle, aucune connexion). */
(function () {
  var message = document.getElementById('message');
  var minuteur;
  function dire(texte) {
    if (!message) return;
    message.textContent = texte;
    message.hidden = false;
    clearTimeout(minuteur);
    minuteur = setTimeout(function () { message.hidden = true; }, 2600);
  }

  // Boutons de démonstration : ils disent ce qu'ils feront dans le vrai jeu.
  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-demo]');
    if (!el) return;
    e.preventDefault();
    dire(el.getAttribute('data-demo'));
  });

  // Paramètres (avec l'emplacement discret du Menu admin).
  var voile = document.getElementById('parametres');
  var ouvrir = document.getElementById('btnParametres');
  if (voile && ouvrir) {
    ouvrir.addEventListener('click', function () { voile.hidden = false; voile.querySelector('button, a').focus(); });
    voile.addEventListener('click', function (e) { if (e.target === voile || e.target.closest('[data-fermer]')) { voile.hidden = true; ouvrir.focus(); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !voile.hidden) { voile.hidden = true; ouvrir.focus(); } });
  }

  // La chouette : ouvrir la bourse fait passer la carte à l'état « fait ».
  var chouette = document.querySelector('.chouette.attend, .e-chouette.attend');
  if (chouette) {
    chouette.querySelector('[data-ouvrir-bourse]').addEventListener('click', function (e) {
      if (e) e.preventDefault();
      chouette.querySelectorAll('.etat-attend').forEach(function (n) { n.hidden = true; });
      chouette.querySelectorAll('.etat-fait').forEach(function (n) { n.hidden = false; });
      var oi = chouette.querySelector('.chouette-oiseau'), dodo = '../../stickers-iso/manoir/accueil/chouette-sieste.svg';
      if (oi.hasAttribute('data-fixe')) { /* salle des potions : la chouette endormie est déjà là, le style l'affiche */ }
      else if (oi.tagName.toLowerCase() === 'image') oi.setAttribute('href', dodo); else oi.src = dodo;
      chouette.classList.remove('attend'); chouette.classList.add('faite');
      var ing = document.querySelector('.ingredient[data-ingredient="bourse"]');
      var pasDeListe = !ing && document.querySelector('.potion-compte') && !chouette.dataset.compte;
      if (pasDeListe) chouette.dataset.compte = '1';
      if ((ing && !ing.classList.contains('fait')) || pasDeListe) {
        if (ing) { ing.classList.add('fait'); ing.querySelector('img').src = 'svg/ingredient-bourse.svg'; }
        var c = document.querySelector('.potion-compte');
        if (c) { var n = parseInt(c.textContent, 10) + 1; document.querySelectorAll('.potion-compte').forEach(function (x) { x.textContent = n + ' / 4'; }); var fl = document.querySelector('.potion-flacon'), u = 'svg/potion-' + n + '.svg'; if (fl) { if (fl.tagName.toLowerCase() === 'image') fl.setAttribute('href', u); else fl.src = u; } document.querySelectorAll('[data-niveau]').forEach(function (x) { x.setAttribute('data-niveau', n); }); }
      }
      dire('+300 🪙 · la chouette fait la sieste jusqu’à demain matin');
    });
  }

  // La fée : fermer la bulle.
  var bulle = document.querySelector('.fee-bulle');
  if (bulle) {
    var fermer = function () {
      document.querySelectorAll('.fee-voile, .fee-bulle').forEach(function (n) { n.remove(); });
      document.querySelectorAll('.fee-cible').forEach(function (n) { n.classList.remove('fee-cible'); });
      document.querySelectorAll('.verrou-doux').forEach(function (n) { n.classList.remove('verrou-doux'); });
    };
    bulle.querySelectorAll('[data-fermer-fee]').forEach(function (b) { b.addEventListener('click', fermer); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermer(); });
    var cible = document.querySelector('.fee-cible');
    if (cible) cible.scrollIntoView({ block: 'center' });
  }
})();

/* Mon village : toucher une cabane fait entrer dans la boutique ; « ‹ La place » fait ressortir. */
(function () {
  var place = document.getElementById('vue-place');
  if (!place) return;
  function montrer(id) {
    document.querySelectorAll('.vue').forEach(function (v) { v.hidden = v.id !== id; });
    window.scrollTo(0, 0);
    var t = document.getElementById(id);
    var f = t && t.querySelector('[data-retour]');
    if (f) f.focus();
  }
  document.addEventListener('click', function (e) {
    var o = e.target.closest('[data-ouvrir]');
    if (o) { e.preventDefault(); montrer(o.getAttribute('data-ouvrir')); return; }
    if (e.target.closest('[data-retour]')) montrer('vue-place');
  });
})();

/* Petites fenêtres ouvertes par un bouton [data-feuille] (ex. la carte de tampons du village). */
(function () {
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-feuille]');
    if (b) { e.preventDefault(); var f = document.getElementById(b.getAttribute('data-feuille')); if (f) { f.hidden = false; var c = f.querySelector('[data-fermer]'); if (c) c.focus(); } return; }
    var v = e.target.closest('.feuille-voile');
    if (v && v.id !== 'parametres' && (e.target === v || e.target.closest('[data-fermer]'))) v.hidden = true;
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.feuille-voile:not(#parametres)').forEach(function (v) { v.hidden = true; });
  });
})();

/* Chez Célestine : « Demander » lance l'animation (les pages défilent, ralentissent, un dessin sort du livre). */
(function () {
  var voile = document.getElementById('anim');
  if (!voile) return;
  var etape = voile.querySelector('.anim-etape');
  var minuteurs = [];
  function plus_tard(f, ms) { minuteurs.push(setTimeout(f, ms)); }
  function lancer() {
    minuteurs.forEach(clearTimeout); minuteurs = [];
    voile.className = 'anim-voile'; voile.hidden = false;
    var doux = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (doux) { voile.classList.add('sort', 'fini'); return; }
    etape.textContent = 'Célestine feuillette le livre à toute vitesse…';
    voile.classList.add('defile');
    plus_tard(function () { voile.classList.remove('defile'); voile.classList.add('ralentit'); etape.textContent = 'Les pages ralentissent…'; }, 1500);
    plus_tard(function () { voile.classList.add('sort'); etape.textContent = 'Un dessin s’illumine et sort de la page !'; }, 2700);
    plus_tard(function () { voile.classList.add('fini'); var b = voile.querySelector('[data-fin-animation]'); if (b) b.focus(); }, 3900);
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-animation]')) { lancer(); return; }
    if (e.target.closest('[data-fin-animation]')) { voile.hidden = true; voile.className = 'anim-voile'; }
  });
})();

/* Menu de la potion : « J'y vais » de la bourse referme le menu et montre la chouette. */
(function () {
  document.addEventListener('click', function (e) {
    if (!e.target.closest('[data-vers-chouette]')) return;
    var salle = document.querySelector('.salle');
    if (!salle) return;
    salle.classList.remove('montre'); void salle.offsetWidth; salle.classList.add('montre');
    var o = salle.querySelector('[data-ouvrir-bourse]'); if (o && o.focus) o.focus();
  });
})();
