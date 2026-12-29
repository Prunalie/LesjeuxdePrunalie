// Transforme un décor (svg/…-source.svg) en image (PNG temporaire, converti ensuite en webp).
//   node _outils/rendre-salle.js sortie.png [echelle] [salle-potions-source.svg | ruelle-source.svg]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const src = path.resolve(__dirname, '../svg', process.argv[4] || 'salle-potions-source.svg');
  const tete = require('fs').readFileSync(src, 'utf8').slice(0, 400);
  const taille = { width: Math.ceil(+tete.match(/ width="([\d.]+)"/)[1]), height: Math.ceil(+tete.match(/ height="([\d.]+)"/)[1]) };
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: taille, deviceScaleFactor: +(process.argv[3] || 1.5) });
  await p.goto('file://' + src);
  await p.screenshot({ path: process.argv[2] || 'salle.png', omitBackground: true });
  await b.close();
})();
