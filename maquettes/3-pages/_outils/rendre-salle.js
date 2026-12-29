// Transforme svg/salle-potions-source.svg en image (PNG temporaire, converti ensuite en webp).
//   node _outils/rendre-salle.js sortie.png [echelle]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const src = path.resolve(__dirname, '../svg/salle-potions-source.svg');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 756, height: 1344 }, deviceScaleFactor: +(process.argv[3] || 1.5) });
  await p.goto('file://' + src);
  await p.screenshot({ path: process.argv[2] || 'salle.png' });
  await b.close();
})();
