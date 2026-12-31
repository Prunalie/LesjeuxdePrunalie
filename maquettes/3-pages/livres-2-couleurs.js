/* Des livres dessinés avec seulement 2 couleurs.
   Livres2.dessine({ design, c1, c2, nom, id, cuir, varie }) renvoie un <svg> (texte), sans aucune image.
     c1 = couleur principale (« Couleur » de l'enveloppe dans l'atelier, env.color)
     c2 = couleur des décors  (« Rond » de l'enveloppe, env.seal)
   Toutes les autres teintes (ombres, reflets, texte) sont calculées à partir de ces deux-là, et c2 est éclaircie ou
   foncée toute seule quand elle ne se voit pas assez sur c1. */
const Livres2 = (() => {
  const ENCRE = '#1C1220', CREME = '#FFF6E2';
  let num = 0;

  // ---- couleurs
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const hex = (t) => '#' + t.map((v) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
  const mix = (a, b, f) => { const x = rgb(a), y = rgb(b); return hex(x.map((v, i) => v + (y[i] - v) * f)); };
  const clair = (c, f) => mix(c, '#ffffff', f);
  const fonce = (c, f) => mix(c, '#1a0c18', f);
  const lum = (h) => { const [r, g, b] = rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const contraste = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  // Foncer en gardant la teinte (un bleu reste bleu, un rose reste rose) plutôt que de tirer vers le gris.
  const profond = (c, f) => { const t = rgb(c), m = (t[0] + t[1] + t[2]) / 3; return hex(t.map((v) => (m + (v - m) * (1 + f * 0.7)) * (1 - f))); };
  const encreSur = (c) => (lum(c) > 0.3 ? visible(profond(c, 0.72), c, 5) : visible(clair(c, 0.92), c, 2.8));
  const encreOr = (or, c) => (contraste(or, c) >= 3 ? or : encreSur(c));      // le nom prend la couleur 2 si elle se lit bien
  // Rend c assez visible sur fond : une couleur plus claire que le fond est éclaircie, une plus sombre est foncée ;
  // si ça ne suffit pas, on essaie l'autre sens.
  function visible(c, fond, mini) {
    if (contraste(c, fond) >= mini) return c;
    const sens = lum(c) >= lum(fond) ? [clair, profond] : [profond, clair];
    for (const vers of sens) for (let f = 0.06; f <= 0.96; f += 0.06) { const t = vers(c, f); if (contraste(t, fond) >= mini) return t; }
    return lum(fond) > 0.35 ? '#24101c' : '#ffffff';
  }
  // « Teinte cuir » : un peu plus profonde et plus soutenue, pour que les pastels ressemblent à de vraies reliures.
  function cuirer(c) {
    const [r, g, b] = rgb(c), m = (r + g + b) / 3, k = 1.35, clarte = lum(c), f = clarte > 0.5 ? 0.62 : clarte > 0.25 ? 0.74 : 0.92;
    return hex([r, g, b].map((v) => (m + (v - m) * k) * f));
  }

  // ---- petits emblèmes (centrés, taille 20)
  const EMB = {
    etoile: 'M0 -10 L2.9 -3.4 L10 -2.8 L4.7 2 L6.3 9 L0 5.3 L-6.3 9 L-4.7 2 L-10 -2.8 L-2.9 -3.4Z',
    lune: 'M3.4 -9.6 A9.8 9.8 0 1 0 8.6 5.4 A8 8 0 0 1 3.4 -9.6Z',
    feuille: 'M-7.6 8.6 C-10 -2 -3 -9.4 9 -9.6 C9.4 2.6 2.4 9.6 -5 6.6 L-7.4 9.8Z M-5 6.6 C-2 1.4 1.6 -2.4 5.4 -5.4 C1 -3.4 -3.4 .6 -6.2 5.4Z',
    fleur: 'M0 -2.4 C-4.6 -5 -3.6 -10 0 -10 C3.6 -10 4.6 -5 0 -2.4 M2.3 -.7 C3.4 -5.8 8.4 -6.2 9.5 -3.1 C10.6 .3 6.4 3.2 2.3 -.7 M1.4 1.9 C6.4 1.6 8.8 6.2 5.9 8.1 C3 10.2 -.9 7 1.4 1.9 M-1.4 1.9 C.9 7 -3 10.2 -5.9 8.1 C-8.8 6.2 -6.4 1.6 -1.4 1.9 M-2.3 -.7 C-6.4 3.2 -10.6 .3 -9.5 -3.1 C-8.4 -6.2 -3.4 -5.8 -2.3 -.7Z M0 -2 A2 2 0 1 0 .01 -2Z',
    coeur: 'M0 9 C-14 -1 -9.6 -9.4 -4.8 -9 C-2 -8.8 -.6 -7 0 -5.4 C.6 -7 2 -8.8 4.8 -9 C9.6 -9.4 14 -1 0 9Z',
    eclat: 'M0 -10.6 L2.4 -2.4 L10.6 0 L2.4 2.4 L0 10.6 L-2.4 2.4 L-10.6 0 L-2.4 -2.4Z',
  };
  const NOMS_EMB = Object.keys(EMB);
  const hache = (t) => { let h = 7; for (const c of String(t)) h = (h * 31 + c.codePointAt(0)) >>> 0; return h; };
  const emb = (k, x, y, q, fill, extra = '') => `<path transform="translate(${x} ${y}) scale(${q})" d="${EMB[k]}" fill="${fill}" ${extra}/>`;

  // ---- texte : le nom en 1 à 4 lignes, à la plus grande taille qui tient
  let ctx = null;
  function largeur(t) {
    if (!ctx && typeof document !== 'undefined') { ctx = document.createElement('canvas').getContext('2d'); }
    if (!ctx) return t.length * 0.76;
    ctx.font = '700 100px Cinzel, Georgia, serif';
    return ctx.measureText(t).width / 100;
  }
  function lignes(nom, l, h, maxi) {
    const mots = nom.toUpperCase().split(/\s+/).filter(Boolean), n = mots.length;
    let mieux = null;
    for (let m = 0; m < 1 << Math.max(0, Math.min(n, 9) - 1); m++) {        // toutes les façons de couper entre les mots
      const li = [[mots[0]]];
      for (let i = 1; i < n; i++) (m >> (i - 1)) & 1 ? li.push([mots[i]]) : li[li.length - 1].push(mots[i]);
      if (li.length > 4) continue;
      const tx = li.map((x) => x.join(' '));
      const t = Math.min(maxi, h / (tx.length * 1.04), ...tx.map((x) => (l * 1.2) / largeur(x)));   // 20 % : on resserre un peu les longs mots
      if (!mieux || t > mieux.t + 0.2) mieux = { t, tx };
    }
    return mieux;
  }
  function titre(nom, x, y, l, h, fill, { maxi = 19, sur = null } = {}) {
    const ombre = sur && lum(fill) > lum(sur) ? '#000000' : null;      // une ombre seulement sous un texte clair
    const { t, tx } = lignes(nom, l, h, maxi), pas = t * 1.04, y0 = y - ((tx.length - 1) * pas) / 2 + t * 0.35;
    const ecrit = (dy, c, o = 1) => tx.map((s, i) => {
      const w = largeur(s) * t, serre = w > l ? ` textLength="${l.toFixed(1)}" lengthAdjust="spacingAndGlyphs"` : '';
      return `<text x="${x}" y="${(y0 + i * pas + dy).toFixed(1)}" font-size="${t.toFixed(1)}" fill="${c}" opacity="${o}" text-anchor="middle"${serre}>${s.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`;
    }).join('');
    return (ombre ? ecrit(1.1, ombre, 0.7) : '') + ecrit(0, fill);
  }

  // ---- le livre nu : dos, plat, tranche
  function corps(c, dos, u) {
    const pages = [151, 153, 155, 157, 158.6].map((x, i) => `<path d="M${x} 16V185" stroke="${i % 2 ? '#C8AC7C' : '#E0CCA0'}"/>`).join('');
    return `<defs><linearGradient id="${u}p" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="${clair(c, 0.2)}"/><stop offset=".5" stop-color="${c}"/><stop offset="1" stop-color="${fonce(c, 0.24)}"/></linearGradient>`
      + `<linearGradient id="${u}d" x1="0" x2="1"><stop offset="0" stop-color="${fonce(dos, 0.42)}"/><stop offset=".4" stop-color="${clair(dos, 0.14)}"/><stop offset="1" stop-color="${fonce(dos, 0.36)}"/></linearGradient></defs>`
      + `<ellipse cx="86" cy="191" rx="78" ry="5.5" fill="#0A0406" opacity=".4"/>`
      + `<path d="M30 12H158Q165 12 165 19V183Q165 190 158 190H30Z" fill="${fonce(c, 0.45)}" stroke="${ENCRE}" stroke-width="2.4"/>`
      + `<path d="M34 15H160V186H34Z" fill="#F6E6C4" stroke="${ENCRE}" stroke-width="1.4"/>${pages}`
      + `<path d="M22 9H143Q150 9 150 16V185Q150 192 143 192H22Z" fill="url(#${u}p)" stroke="${ENCRE}" stroke-width="2.6"/>`
      + `<path d="M11 9Q5 9 5 17V184Q5 192 11 192H27V9Z" fill="url(#${u}d)" stroke="${ENCRE}" stroke-width="2.6"/>`
      + `<path d="M32 10.5V190.5" stroke="${fonce(c, 0.5)}" stroke-width="2.2"/><path d="M34.4 11V190" stroke="${clair(c, 0.45)}" opacity=".6"/>`;
  }
  const reflet = '<path d="M46 14Q80 11 118 13" stroke="#fff" stroke-width="2" opacity=".35" fill="none" stroke-linecap="round"/>';
  const nerfs = (c, ys = [28, 68, 128, 166]) => ys.map((y) => `<path d="M5 ${y}H27V${y + 7}H5Z" fill="${c}" stroke="${ENCRE}"/><path d="M6 ${y + 2}H26" stroke="${clair(c, 0.6)}" stroke-width="1.4" opacity=".8"/>`).join('');
  const metal = (c, u) => `<linearGradient id="${u}m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${clair(c, 0.5)}"/><stop offset=".5" stop-color="${c}"/><stop offset="1" stop-color="${fonce(c, 0.34)}"/></linearGradient>`;
  const X = 91.5;       // milieu du plat

  const DESIGNS = {
    /* Le cachet : l'enveloppe devenue livre. Une sangle et un cachet de cire à l'étoile, comme le rond d'aujourd'hui. */
    cachet(o, u) {
      const or = visible(o.c2, o.c1, 1.7), cire = fonce(or, 0.1), bosse = [];
      for (let k = 0; k < 40; k++) { const a = (k / 40) * 6.2832, r = 24 + 1.7 * Math.sin(k * 2.1) + 1.1 * Math.cos(k * 3.7); bosse.push(`${(X + r * Math.cos(a)).toFixed(1)} ${(137 + r * Math.sin(a)).toFixed(1)}`); }
      return corps(o.c1, o.c1, u) + `<defs>${metal(cire, u)}</defs>`
        + `<rect x="40" y="17" width="103" height="167" rx="5" fill="none" stroke="${fonce(o.c1, 0.3)}" stroke-width="1.8"/><rect x="41" y="18.4" width="103" height="167" rx="5" fill="none" stroke="${clair(o.c1, 0.4)}" opacity=".6"/>`
        + `<path d="M5 128H150V146H5Z" fill="${or}" stroke="${ENCRE}" stroke-width="1.8"/><path d="M6 131.4H149M6 142.6H149" stroke="${clair(or, 0.5)}" stroke-width="1.2" stroke-dasharray="4 3" opacity=".8"/><path d="M27 128V146M32 128V146" stroke="${fonce(or, 0.4)}" opacity=".7"/>`
        + `<path d="M${bosse.join('L')}Z" transform="translate(0 2.4)" fill="#000" opacity=".28"/><path d="M${bosse.join('L')}Z" fill="url(#${u}m)" stroke="${ENCRE}" stroke-width="2" stroke-linejoin="round"/><circle cx="${X}" cy="137" r="17" fill="none" stroke="${fonce(cire, 0.35)}" stroke-width="1.6"/>`
        + emb(o.e, X, 137.5, 1.12, visible('#ffffff', cire, 1.8)) + titre(o.nom, X, 72, 92, 66, encreSur(o.c1), { sur: o.c1 }) + reflet;
    },
    /* Le grimoire : coins, nerfs du dos et fermoir de métal dans la couleur 2. */
    grimoire(o, u) {
      const or = visible(o.c2, o.c1, 1.8), coin = (x, y, a, b) => `<path d="M${x} ${y}H${x + 28 * a}Q${x + 13 * a} ${y + 13 * b} ${x} ${y + 28 * b}Z" fill="url(#${u}m)" stroke="${ENCRE}" stroke-width="1.7" stroke-linejoin="round"/><circle cx="${x + 7.6 * a}" cy="${y + 7.6 * b}" r="2" fill="${clair(or, 0.7)}" stroke="${fonce(or, 0.5)}" stroke-width=".7"/>`;
      return corps(o.c1, o.c1, u) + `<defs>${metal(or, u)}</defs>` + nerfs(or)
        + `<rect x="41" y="18" width="101" height="165" rx="4" fill="none" stroke="${or}" stroke-width="2"/><rect x="45.4" y="22.4" width="92.2" height="156.2" rx="2.5" fill="none" stroke="${or}" stroke-width=".9" opacity=".75"/>`
        + `<circle cx="${X}" cy="132" r="25" fill="none" stroke="${or}" stroke-width="2"/><circle cx="${X}" cy="132" r="20.6" fill="${fonce(o.c1, 0.22)}" stroke="${or}" stroke-width=".9"/>` + emb(o.e, X, 132.5, 1.35, `url(#${u}m)`)
        + `<path d="M${X - 40} 132H${X - 29}M${X + 29} 132H${X + 40}" stroke="${or}" stroke-width="1.6"/>` + emb('eclat', X - 36, 132, 0.36, or) + emb('eclat', X + 36, 132, 0.36, or)
        + coin(150, 9, -1, 1) + coin(150, 192, -1, -1)
        + `<path d="M137 90H163Q168 90 168 95V107Q168 112 163 112H137Q131 101 137 90Z" fill="url(#${u}m)" stroke="${ENCRE}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="145.5" cy="99.4" r="2.6" fill="${ENCRE}"/><path d="M145.5 100V106" stroke="${ENCRE}" stroke-width="2.2" stroke-linecap="round"/>`
        + titre(o.nom, X - 2, 64, 86, 58, encreOr(or, o.c1), { sur: o.c1 }) + reflet;
    },
    /* La reliure à deux tons : dos et coins dans la couleur 2, étiquette crème. Le plus simple et le plus lisible. */
    deuxtons(o, u) {
      const or = visible(o.c2, o.c1, 1.35), et = visible(profond(o.c1, 0.5), CREME, 7);
      return corps(o.c1, or, u)
        + `<path d="M22 9H50V192H22Z" fill="${or}"/><path d="M22 9H50V192H22" fill="none" stroke="${ENCRE}" stroke-width="2"/><path d="M53 11V190" stroke="${fonce(o.c1, 0.4)}" opacity=".4" stroke-width="2.4"/><path d="M32 10.5V190.5" stroke="${fonce(or, 0.5)}" stroke-width="2.2"/><path d="M34.6 11V190" stroke="${clair(or, 0.5)}" opacity=".7"/>`
        + [[150, 1], [150, -1]].map(([x, s]) => `<path d="M${x} ${s > 0 ? 10 : 191}V${s > 0 ? 46 : 155}L${x - 36} ${s > 0 ? 10 : 191}Z" fill="${or}" stroke="${ENCRE}" stroke-width="2" stroke-linejoin="round"/>`).join('')
        + `<path d="M22 9H143Q150 9 150 16V185Q150 192 143 192H22" fill="none" stroke="${ENCRE}" stroke-width="2.6"/>`
        + [40, 150].map((y) => `<path d="M6 ${y}H26M6 ${y + 4}H26" stroke="${clair(or, 0.6)}" stroke-width="1.5" opacity=".85"/>`).join('')
        + `<path d="M61 62H139Q138 66 142 67V109Q138 110 139 114H61Q62 110 58 109V67Q62 66 61 62Z" fill="${CREME}" stroke="${ENCRE}" stroke-width="2" stroke-linejoin="round"/><path d="M65 66H135M65 110H135" stroke="${or}" stroke-width="1.6"/>`
        + titre(o.nom, 100, 88, 72, 38, et, { maxi: 17 }) + emb(o.e, 100, 144, 1.25, or, `stroke="${ENCRE}" stroke-width="1.1" stroke-linejoin="round"`) + reflet;
    },
    /* Le papier à motifs : des petits emblèmes couleur 2 semés sur toute la couverture. */
    motifs(o, u) {
      const or = visible(o.c2, o.c1, 1.45), et = visible(profond(o.c1, 0.5), CREME, 7); let semis = '';
      for (let j = 0; j < 9; j++) for (let i = 0; i < 6; i++) semis += emb(j % 2 === i % 2 ? o.e : 'eclat', 38 + i * 23 + (j % 2 ? 11.5 : 0), 21 + j * 21, j % 2 === i % 2 ? 0.62 : 0.3, or);
      return corps(o.c1, fonce(o.c1, 0.18), u) + nerfs(or, [40, 154])
        + `<clipPath id="${u}c"><path d="M36 11H143Q148.6 11 148.6 16V185Q148.6 190.4 143 190.4H36Z"/></clipPath><g clip-path="url(#${u}c)" opacity=".92">${semis}</g>`
        + `<path d="M${X} 58C${X + 14} 58 ${X + 18} 66 ${X + 40} 66Q${X + 47} 100 ${X + 40} 134C${X + 18} 134 ${X + 14} 142 ${X} 142C${X - 14} 142 ${X - 18} 134 ${X - 40} 134Q${X - 47} 100 ${X - 40} 66C${X - 18} 66 ${X - 14} 58 ${X} 58Z" fill="${CREME}" stroke="${ENCRE}" stroke-width="2.2"/>`
        + `<path d="M${X} 63C${X + 12} 63 ${X + 17} 70.6 ${X + 36.4} 70.6Q${X + 42} 100 ${X + 36.4} 129.4C${X + 17} 129.4 ${X + 12} 137 ${X} 137C${X - 12} 137 ${X - 17} 129.4 ${X - 36.4} 129.4Q${X - 42} 100 ${X - 36.4} 70.6C${X - 17} 70.6 ${X - 12} 63 ${X} 63Z" fill="none" stroke="${or}" stroke-width="1.6"/>`
        + titre(o.nom, X, 100, 72, 48, et, { maxi: 17 }) + reflet;
    },
    /* Le médaillon (design choisi) : un grand emblème rayonnant, et toute la reliure du dos dans la couleur 2. */
    medaillon(o, u) {
      const XM = 93;       // milieu du plat, à droite de la reliure
      const or = visible(o.c2, o.c1, 1.8), dos = visible(o.c2, o.c1, 1.25); let rayons = '';
      // la reliure : le dos et sa charnière, avec quatre nerfs en relief ton sur ton
      const reliure = `<path d="M22 9H36V192H22Z" fill="${dos}"/><path d="M27 9V192" stroke="${ENCRE}" stroke-width="1.6"/><path d="M29.4 11V190" stroke="${clair(dos, 0.55)}" opacity=".7"/><path d="M33.4 10.5V190.5" stroke="${fonce(dos, 0.4)}" stroke-width="2" opacity=".55"/><path d="M36 9.5V191.5" stroke="${ENCRE}" stroke-width="1.8"/><path d="M38.2 11V190" stroke="${fonce(o.c1, 0.5)}" stroke-width="2.2" opacity=".35"/>`
        + `<path d="M22 9H143Q150 9 150 16V185Q150 192 143 192H22" fill="none" stroke="${ENCRE}" stroke-width="2.6"/>`
        + [30, 72, 122, 164].map((y) => `<path d="M6.2 ${y}H26.2V${y + 6}H6.2Z" fill="${fonce(dos, 0.2)}"/><path d="M6.2 ${y}H26.2" stroke="${clair(dos, 0.6)}" stroke-width="1.4"/><path d="M6.2 ${y + 6.4}H26.2" stroke="${fonce(dos, 0.55)}" stroke-width="1.2"/>`).join('');
      for (let k = 0; k < 24; k++) { const a = (k / 24) * 6.2832, r = k % 2 ? 40 : 45; rayons += `M${(XM + 34 * Math.cos(a)).toFixed(1)} ${(72 + 34 * Math.sin(a)).toFixed(1)}L${(XM + r * Math.cos(a)).toFixed(1)} ${(72 + r * Math.sin(a)).toFixed(1)}`; }
      const vol = (sx, sy) => `<path transform="translate(${sx > 0 ? 43 : 143} ${sy > 0 ? 18 : 183}) scale(${sx} ${sy})" d="M0 26V8Q0 0 8 0H26M4 20Q5 6 20 4M6 6Q14 6 14 13Q13 18 9 16" fill="none" stroke="${or}" stroke-width="1.8" stroke-linecap="round"/>`;
      return corps(o.c1, dos, u) + reliure + `<defs>${metal(dos, u)}</defs>` + vol(1, 1) + vol(-1, 1) + `<path d="M43 60V176Q43 183 50 183H136Q143 183 143 176V60" fill="none" stroke="${or}" stroke-width="1.8"/>`
        + `<path d="${rayons}" stroke="${or}" stroke-width="1.8" stroke-linecap="round"/><circle cx="${XM}" cy="72" r="30" fill="url(#${u}m)" stroke="${ENCRE}" stroke-width="2"/><circle cx="${XM}" cy="72" r="25.4" fill="none" stroke="${fonce(dos, 0.4)}" stroke-width="1.1" opacity=".7"/>`
        + emb(o.e, XM, 73, 1.75, visible(o.c1, dos, 2)) + `<path d="M60 124H80M106 124H126" stroke="${or}" stroke-width="1.6"/>` + emb('eclat', XM, 124, 0.5, or)
        + titre(o.nom, XM, 151, 93, 43, encreOr(or, o.c1), { sur: o.c1 }) + reflet;
    },
    /* Le conte du soir : un petit paysage dans les tons de la couleur 1, la lune et les fenêtres dans la couleur 2. */
    paysage(o, u) {
      const ciel = o.c1, or = visible(o.c2, ciel, 1.5), n1 = fonce(profond(o.c1, 0.24), 0.08), n2 = fonce(profond(o.c1, 0.44), 0.12), n3 = fonce(profond(o.c1, 0.66), 0.2), feu = visible(clair(o.c2, 0.25), n2, 2.6);
      const sapin = (x, y, q, c) => `<path transform="translate(${x} ${y}) scale(${q})" d="M0 -26L7 -14H4L10 -4H-10L-4 -14H-7Z M-1.6 -4H1.6V2H-1.6Z" fill="${c}"/>`;
      const et = [[48, 34], [62, 22], [58, 58], [80, 34], [131, 26], [136, 92], [47, 84], [74, 70]].map(([x, y], i) => emb('eclat', x, y, i % 3 ? 0.24 : 0.4, or)).join('');
      return corps(o.c1, o.c1, u) + `<defs>${metal(or, u)}</defs>` + nerfs(or, [28, 166])
        + `<clipPath id="${u}c"><rect x="41" y="18" width="101" height="165" rx="5"/></clipPath><g clip-path="url(#${u}c)"><rect x="41" y="18" width="101" height="165" fill="${fonce(ciel, 0.08)}"/><circle cx="107" cy="59" r="36" fill="${or}" opacity=".14"/><circle cx="107" cy="59" r="28" fill="${or}" opacity=".2"/><circle cx="107" cy="59" r="20" fill="url(#${u}m)"/>${et}`
        + `<path d="M41 112Q62 92 86 108T142 98V183H41Z" fill="${n1}"/>` + sapin(128, 106, 0.8, n1) + sapin(137, 108, 1, n1)
        + `<path d="M61 122V98L56 98L66 84L76 98H71V92H86V122Z M86 122V88H82L91 72L100 88H96V122Z" fill="${n2}"/><path d="M64 105H68V112H64Z M75 100H79V107H75Z M89 95H93V103H89Z M89 110H93V117H89Z" fill="${feu}"/>`
        + `<path d="M41 128Q70 108 98 124T142 122V183H41Z" fill="${n2}"/>` + sapin(50, 130, 1.05, n3) + sapin(116, 130, 0.9, n3) + sapin(129, 131, 1.2, n3)
        + `<path d="M41 134Q80 124 142 136V183H41Z" fill="${n3}"/></g><rect x="41" y="18" width="101" height="165" rx="5" fill="none" stroke="${or}" stroke-width="2.2"/>`
        + titre(o.nom, X, 158.5, 88, 38, visible(clair(o.c2, 0.45), n3, 5.5), { maxi: 18 }) + reflet;
    },
  };

  function dessine({ design = 'grimoire', c1 = '#e8a0ad', c2 = '#f0658a', nom = 'Livre', id = null, cuir = false, varie = false, neuf = false } = {}) {
    const u = 'l2' + (num++) + '-', o = { c1: cuir ? cuirer(c1) : c1, c2, nom, e: varie ? NOMS_EMB[hache(id || nom) % NOMS_EMB.length] : 'etoile' };
    const ruban = neuf ? '<g transform="translate(112 -2) rotate(20)"><path d="M0 2L52 0L58 27L8 28L12 15Z" fill="#D03A4A" stroke="#1C1220" stroke-width="2" stroke-linejoin="round"/><text x="33" y="19.5" text-anchor="middle" font-size="15" style="font-family:Nunito,sans-serif;font-weight:800" fill="#FFF6E4">NEW</text></g>' : '';
    return `<svg class="livre2" viewBox="0 0 170 200" role="img" aria-label="Livre ${nom.replace(/["&<]/g, '')}" style="font-family:Cinzel,Georgia,serif;font-weight:700">${DESIGNS[design](o, u)}${ruban}</svg>`;
  }
  return { dessine, designs: Object.keys(DESIGNS), contraste };
})();
