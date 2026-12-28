"""Proposition 3 : « La ruelle des boutiques » (Mon village).

Une ruelle pavée de nuit avec trois devantures : la Boutique de Célestine (livres du jour),
le Tapissier (motifs pour murs et sols) et le Brocanteur (dénicher un objet).
On entre dans chaque boutique ; chez Célestine on ouvre un livre, et elle fait apparaître un objet.

Les façades sont dessinées « de face » dans un repère (u, v) de 0 à 1, puis projetées sur
les murs de la ruelle : la même fonction sert aussi à exporter les devantures de face.
Appelé par generer.py : ruelle.construire(globals()).
"""
import math

ENCRE = '#3A2620'          # contours brun foncé
T = f'stroke="{ENCRE}" stroke-width="1.6" stroke-linejoin="round"'
T2 = f'stroke="{ENCRE}" stroke-width="2.2" stroke-linejoin="round"'

# ------------------------------------------------------------------ projection sur un mur
class Mur:
    """Quadrilatère : coins haut-gauche, haut-droit, bas-gauche, bas-droit (u vers la droite, v vers le bas)."""
    def __init__(self, hg, hd, bg, bd):
        self.hg, self.hd, self.bg, self.bd = hg, hd, bg, bd

    def p(self, u, v):
        (a, b), (c, d), (e, f), (g, h) = self.hg, self.hd, self.bg, self.bd
        x = (1-u)*(1-v)*a + u*(1-v)*c + (1-u)*v*e + u*v*g
        y = (1-u)*(1-v)*b + u*(1-v)*d + (1-u)*v*f + u*v*h
        return x, y

    def sous(self, u0, v0, u1, v1):
        """Le même repère, restreint à un rectangle du mur."""
        return Mur(self.p(u0, v0), self.p(u1, v0), self.p(u0, v1), self.p(u1, v1))

    def ech(self, u, v):
        """Taille d'une unité de u en pixels, à cet endroit (pour les ronds)."""
        x0, y0 = self.p(u, v); x1, y1 = self.p(min(u + .01, 1), v)
        return math.hypot(x1 - x0, y1 - y0) / .01

    def pts(self, liste):
        return ' '.join(f'{x:.1f},{y:.1f}' for x, y in (self.p(u, v) for u, v in liste))

    def poly(self, liste, attrs):
        return f'<polygon points="{self.pts(liste)}" {attrs}/>'

    def rect(self, u0, v0, u1, v1, attrs):
        return self.poly([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], attrs)

    def ligne(self, u0, v0, u1, v1, attrs):
        (x0, y0), (x1, y1) = self.p(u0, v0), self.p(u1, v1)
        return f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" {attrs}/>'

    def rond(self, u, v, r, attrs):
        x, y = self.p(u, v); e = self.ech(u, v)
        return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*e:.1f}" ry="{r*e*1.05:.1f}" {attrs}/>'

    def etoile(self, u, v, r, coul):
        x, y = self.p(u, v); e = r * self.ech(u, v)
        return (f'<path d="M{x:.1f} {y-e:.1f} Q{x+e*.18:.1f} {y-e*.18:.1f} {x+e:.1f} {y:.1f} Q{x+e*.18:.1f} {y+e*.18:.1f} {x:.1f} {y+e:.1f} '
                f'Q{x-e*.18:.1f} {y+e*.18:.1f} {x-e:.1f} {y:.1f} Q{x-e*.18:.1f} {y-e*.18:.1f} {x:.1f} {y-e:.1f}Z" fill="{coul}"/>')

    def arche(self, u0, v0, u1, v1, attrs, n=10):
        """Une porte en arc : rectangle surmonté d'un demi-cercle."""
        cu, ru = (u0 + u1) / 2, (u1 - u0) / 2
        rv = ru * .9
        haut = [(cu - ru * math.cos(math.pi * k / n), v0 + rv - rv * math.sin(math.pi * k / n)) for k in range(n + 1)]
        return self.poly([(u0, v1)] + haut + [(u1, v1)], attrs)


# ------------------------------------------------------------------ devantures
def devanture_celestine(m):
    """Librairie ancienne bleu nuit et or, étoiles peintes autour de la porte, vitrine de livres
    d'où s'échappent des étincelles et des silhouettes d'objets."""
    s = [m.rect(0, 0, 1, 1, f'fill="#26335E" {T2}')]
    s.append(m.rect(0, 0, 1, .15, f'fill="#1B2548" {T}'))
    s.append(m.ligne(0, .15, 1, .15, 'stroke="#E6B85C" stroke-width="2.4"'))
    s.append(m.ligne(0, .03, 1, .03, 'stroke="#E6B85C" stroke-width="1" opacity=".7"'))
    for k in range(9):
        s.append(m.etoile(.06 + k * .11, .085, .018, '#FFD76A'))
    # porte en arc, étoiles peintes autour
    s.append(m.arche(.05, .25, .3, 1, f'fill="#E6B85C" {T}'))
    s.append(m.arche(.07, .28, .28, 1, f'fill="#1B2548" {T}'))
    s.append(m.rect(.1, .56, .25, .62, 'fill="#26335E" opacity=".6"'))
    s.append(m.rect(.1, .7, .25, .92, 'fill="#26335E" opacity=".6"'))
    s.append(m.arche(.1, .33, .25, .5, 'fill="#FFE3A3" opacity=".9"'))
    s.append(m.rond(.245, .68, .012, 'fill="#FFD76A"'))
    for (u, v, r) in ((.03, .3, .02), (.32, .32, .016), (.035, .5, .014), (.325, .55, .02), (.03, .72, .016), (.32, .78, .014), (.175, .2, .022), (.08, .2, .012), (.27, .2, .012)):
        s.append(m.etoile(u, v, r, '#FFD76A'))
    # vitrine dorée et éclairée
    s.append(m.rect(.36, .22, .96, .86, f'fill="#E6B85C" {T}'))
    s.append(m.rect(.38, .25, .94, .83, 'fill="#F7D79A"'))
    s.append(m.rect(.38, .25, .94, .36, 'fill="#C98B4A" opacity=".45"'))
    couleurs = ('#9E3346', '#3B6FB5', '#3E7C59', '#B58AD6', '#E6B85C', '#E58CA0', '#26335E', '#C8693E', '#7FB0E0')
    for rang, (v0, v1) in enumerate(((.29, .45), (.49, .63))):
        u = .395
        k = rang * 3
        while u < .93:
            w = .022 + (k * 7 % 5) * .004
            h = (v1 - v0) * (.75 + (k * 5 % 4) * .08)
            s.append(m.rect(u, v1 - h, min(u + w, .935), v1, f'fill="{couleurs[k % len(couleurs)]}" stroke="{ENCRE}" stroke-width=".8"'))
            s.append(m.ligne(u + w * .5, v1 - h + .02, u + w * .5, v1 - h + .04, 'stroke="#FFD76A" stroke-width="1"'))
            u += w + .003; k += 1
        s.append(m.rect(.38, v1, .94, v1 + .025, f'fill="#8A5A3A" {T}'))
    # livre ouvert en bas, étincelles et silhouettes qui s'en échappent
    s.append(m.poly([(.5, .8), (.65, .77), (.8, .8), (.8, .74), (.65, .71), (.5, .74)], f'fill="#FFF8EF" {T}'))
    s.append(m.ligne(.65, .71, .65, .77, f'stroke="{ENCRE}" stroke-width="1"'))
    s.append(m.poly([(.6, .7), (.63, .62), (.6, .6), (.66, .6), (.69, .62), (.66, .7)], 'fill="#FFF8EF" opacity=".55"'))
    s.append(m.ligne(.63, .7, .63, .64, 'stroke="#FFF8EF" stroke-width="1.4" opacity=".55"'))
    s.append(m.poly([(.71, .7), (.71, .64), (.74, .62), (.78, .64), (.78, .7)], 'fill="#FFF8EF" opacity=".45"'))
    for (u, v, r) in ((.56, .68, .012), (.72, .58, .01), (.62, .55, .014), (.77, .6, .008), (.68, .52, .01), (.53, .62, .008)):
        s.append(m.etoile(u, v, r, '#FFFFFF'))
    s.append(m.rect(.34, .86, .98, .9, f'fill="#E6B85C" {T}'))
    s.append(m.rect(0, .92, 1, 1, f'fill="#1B2548" {T}'))
    return ''.join(s)


def devanture_tapissier(m):
    """Façade vert sauge et crème, store festonné, vitrine de rouleaux à motifs, carrelages et coupons de tissu."""
    s = [m.rect(0, 0, 1, 1, f'fill="#8FAE8B" {T2}')]
    s.append(m.rect(0, 0, 1, .12, f'fill="#FFF8EF" {T}'))
    s.append(m.ligne(0, .12, 1, .12, 'stroke="#5E7E5A" stroke-width="2"'))
    # store rayé festonné
    n = 9
    for k in range(n):
        u0, u1 = .02 + k * .96 / n, .02 + (k + 1) * .96 / n
        coul = '#FFF8EF' if k % 2 else '#6E9A6A'
        s.append(m.poly([(u0, .14), (u1, .14), (u1, .24), ((u0 + u1) / 2, .28), (u0, .24)], f'fill="{coul}" {T}'))
    # porte à droite
    s.append(m.rect(.72, .32, .95, 1, f'fill="#FFF8EF" {T}'))
    s.append(m.rect(.745, .35, .925, 1, f'fill="#5E7E5A" {T}'))
    s.append(m.rect(.77, .39, .9, .6, 'fill="#FFE3A3" opacity=".85"'))
    s.append(m.rond(.9, .72, .012, 'fill="#E6B85C"'))
    # vitrine
    s.append(m.rect(.05, .32, .67, .86, f'fill="#FFF8EF" {T}'))
    s.append(m.rect(.08, .35, .64, .83, 'fill="#F7E3B8"'))
    motifs = (('#E58CA0', '#FFFFFF'), ('#7FB0E0', '#FFF8EF'), ('#E6B85C', '#9E3346'), ('#B58AD6', '#FFFFFF'), ('#6E9A6A', '#FFF8EF'), ('#C8693E', '#FFE3A3'))
    for k, (c, c2) in enumerate(motifs):
        u0 = .1 + k * .06
        s.append(m.rect(u0, .4, u0 + .045, .74, f'fill="{c}" stroke="{ENCRE}" stroke-width=".9"'))
        for j in range(4):
            vv = .45 + j * .075
            s.append(m.ligne(u0 + .005, vv, u0 + .04, vv + (.02 if k % 2 else 0), f'stroke="{c2}" stroke-width="1.4"'))
        s.append(m.rond(u0 + .0225, .4, .0225, f'fill="#FFF8EF" stroke="{ENCRE}" stroke-width=".9"'))
    # carreaux de sol en damier
    for i in range(3):
        for j in range(2):
            c = '#E9D3B0' if (i + j) % 2 else '#8A5A3A'
            s.append(m.rect(.48 + i * .045, .56 + j * .06, .48 + (i + 1) * .045, .56 + (j + 1) * .06, f'fill="{c}" stroke="{ENCRE}" stroke-width=".7"'))
    # coupons de tissu pliés
    for k, c in enumerate(('#F2C6D0', '#BFE3F5', '#F4D58A')):
        s.append(m.rect(.47, .7 + k * .035, .62, .73 + k * .035, f'fill="{c}" stroke="{ENCRE}" stroke-width=".8"'))
    s.append(m.rect(.03, .86, .69, .9, f'fill="#FFF8EF" {T}'))
    s.append(m.rect(0, .93, 1, 1, f'fill="#5E7E5A" {T}'))
    for u in (.2, .45):
        s.append(m.rond(u, .9, .04, 'fill="#6E9A6A" stroke="#3A2620" stroke-width="1"'))
    return ''.join(s)


def devanture_brocanteur(m):
    """Bois patiné bordeaux et laiton, porte vitrée, petites vitrines avec horloge et abat-jour."""
    s = [m.rect(0, 0, 1, 1, f'fill="#7A2F3F" {T2}')]
    for k in range(1, 12):
        s.append(m.ligne(k / 12, .12, k / 12, 1, 'stroke="#5E2230" stroke-width="1.2"'))
    s.append(m.rect(0, 0, 1, .12, f'fill="#5E2230" {T}'))
    s.append(m.ligne(0, .12, 1, .12, 'stroke="#C9A04A" stroke-width="2.4"'))
    for u in (.05, .95):
        s.append(m.rond(u, .06, .025, 'fill="#C9A04A" stroke="#3A2620" stroke-width="1"'))
    # porte vitrée au centre
    s.append(m.rect(.37, .25, .63, 1, f'fill="#C9A04A" {T}'))
    s.append(m.rect(.395, .28, .605, 1, f'fill="#5E2230" {T}'))
    s.append(m.rect(.42, .32, .58, .62, 'fill="#FFE3A3" opacity=".9"'))
    s.append(m.ligne(.5, .32, .5, .62, f'stroke="{ENCRE}" stroke-width="1"'))
    s.append(m.rond(.58, .72, .015, 'fill="#C9A04A"'))
    # deux vitrines
    for (u0, u1) in ((.05, .32), (.68, .95)):
        s.append(m.rect(u0, .3, u1, .8, f'fill="#C9A04A" {T}'))
        s.append(m.rect(u0 + .02, .33, u1 - .02, .77, 'fill="#F7D79A"'))
    # horloge dans la vitrine de gauche, abat-jour dans celle de droite
    s.append(m.rond(.185, .5, .07, f'fill="#FFF8EF" {T}'))
    s.append(m.ligne(.185, .5, .185, .44, f'stroke="{ENCRE}" stroke-width="1.4"'))
    s.append(m.ligne(.185, .5, .22, .52, f'stroke="{ENCRE}" stroke-width="1.4"'))
    s.append(m.rect(.15, .62, .22, .76, f'fill="#8A5A3A" {T}'))
    s.append(m.poly([(.74, .5), (.89, .5), (.86, .38), (.77, .38)], f'fill="#F2C6D0" {T}'))
    s.append(m.ligne(.815, .5, .815, .7, f'stroke="{ENCRE}" stroke-width="1.6"'))
    s.append(m.rect(.77, .7, .86, .74, f'fill="#C9A04A" {T}'))
    s.append(m.rect(0, .92, 1, 1, f'fill="#5E2230" {T}'))
    return ''.join(s)


def maison(m, fenetres, chat=None):
    """Étage d'une maison à colombages : enduit, poutres, fenêtres allumées avec jardinières."""
    s = [m.rect(0, 0, 1, 1, f'fill="#5A4868" {T2}')]
    for u in (0, .33, .66, 1):
        s.append(m.ligne(u, 0, u, 1, 'stroke="#3A2A30" stroke-width="3"'))
    s.append(m.ligne(0, .02, 1, .02, 'stroke="#3A2A30" stroke-width="3"'))
    s.append(m.ligne(0, .98, 1, .98, 'stroke="#3A2A30" stroke-width="3"'))
    for (u0, u1) in fenetres:
        s.append(m.rect(u0 - .015, .25, u1 + .015, .75, f'fill="#3A2A30" {T}'))
        s.append(m.rect(u0, .28, u1, .72, 'fill="#FFD76A"'))
        s.append(m.ligne((u0 + u1) / 2, .28, (u0 + u1) / 2, .72, f'stroke="{ENCRE}" stroke-width="1.2"'))
        s.append(m.ligne(u0, .5, u1, .5, f'stroke="{ENCRE}" stroke-width="1.2"'))
        s.append(m.rect(u0 - .02, .75, u1 + .02, .86, f'fill="#8A5A3A" {T}'))
        for k in range(4):
            uu = u0 + (u1 - u0) * (k + .5) / 4
            s.append(m.rond(uu, .74, .022, f'fill="{("#E58CA0", "#F4D58A", "#FFFFFF", "#B58AD6")[k]}" stroke="{ENCRE}" stroke-width=".6"'))
    return ''.join(s)


# ------------------------------------------------------------------ petits décors (en coordonnées écran)
def lanterne(x, y, k=1):
    return (f'<circle cx="{x}" cy="{y + 14*k}" r="{26*k}" fill="url(#ru-halo)"/>'
            f'<path d="M{x - 16*k} {y - 6*k} H{x} V{y}" fill="none" stroke="#2A2A3A" stroke-width="{2.4*k}"/>'
            f'<path d="M{x - 7*k} {y + 4*k} H{x + 7*k} L{x + 5*k} {y + 22*k} H{x - 5*k}Z" fill="#FFE3A3" {T}/>'
            f'<path d="M{x - 9*k} {y + 4*k} L{x} {y - 2*k} L{x + 9*k} {y + 4*k}Z" fill="#2A2A3A" {T}/>'
            f'<path d="M{x - 6*k} {y + 22*k} H{x + 6*k}" stroke="#2A2A3A" stroke-width="{3*k}"/>')


def pot(x, y, k=1, fleurs=('#E58CA0', '#F4D58A', '#FFFFFF')):
    w, h = 16 * k, 14 * k
    f = ''.join(f'<circle cx="{x + dx*k:.1f}" cy="{y - h - dy*k:.1f}" r="{3.2*k:.1f}" fill="{fleurs[i % 3]}" stroke="{ENCRE}" stroke-width=".8"/>'
                for i, (dx, dy) in enumerate(((-6, 9), (0, 14), (6, 9), (-3, 4), (4, 5))))
    return (f'<ellipse cx="{x}" cy="{y + 1}" rx="{w*.7:.1f}" ry="{3*k:.1f}" fill="#000" opacity=".3"/>'
            f'<ellipse cx="{x - 4*k:.1f}" cy="{y - h - 6*k:.1f}" rx="{7*k:.1f}" ry="{6*k:.1f}" fill="#3E7C59" {T}/>'
            f'<ellipse cx="{x + 5*k:.1f}" cy="{y - h - 7*k:.1f}" rx="{7*k:.1f}" ry="{6*k:.1f}" fill="#4E9A6C" {T}/>{f}'
            f'<path d="M{x - w/2:.1f} {y - h:.1f} H{x + w/2:.1f} L{x + w/2 - 3*k:.1f} {y} H{x - w/2 + 3*k:.1f}Z" fill="#C8693E" {T}/>'
            f'<rect x="{x - w/2 - 1.5*k:.1f}" y="{y - h - 3*k:.1f}" width="{w + 3*k:.1f}" height="{4*k:.1f}" rx="1" fill="#D9804E" {T}/>')


def chat(x, y, k=1):
    """Un chat roux endormi, roulé en boule."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="17" ry="9" fill="#E59A5A" {T}/>'
            f'<path d="M-15 2 Q-24 -2 -18 -8" fill="none" stroke="{ENCRE}" stroke-width="1.6"/><path d="M-15 2 Q-23 -2 -18 -7" fill="none" stroke="#E59A5A" stroke-width="3"/>'
            f'<circle cx="12" cy="-4" r="7.5" fill="#E59A5A" {T}/>'
            f'<path d="M7 -9 L8 -15 L12 -10 M14 -10 L17 -15 L18 -8" fill="#E59A5A" {T}/>'
            f'<path d="M9 -4 q2 1.5 4 0 M14 -4 q2 1.5 4 0" fill="none" stroke="{ENCRE}" stroke-width="1.1"/>'
            f'<path d="M-6 -6 q3 -3 6 0 M-1 -7 q3 -3 6 0" fill="none" stroke="#C8693E" stroke-width="1.4"/>'
            f'<text x="20" y="-16" font-size="8" fill="#FFF8EF" font-family="Nunito, sans-serif" font-weight="800">z</text>'
            f'<text x="25" y="-23" font-size="6" fill="#FFF8EF" font-family="Nunito, sans-serif" font-weight="800">z</text></g>')


def enseigne(x, y, w, nom, sous, bras, pastille=''):
    """Enseigne suspendue à une potence en fer forgé, tournée vers nous."""
    h = 46
    bx0, bx1 = bras
    p = ''
    if pastille == 'Nouveau':
        p = (f'<g transform="translate({x + w/2 - 18} {y - 4}) rotate(8)"><rect x="-26" y="-9" width="52" height="17" rx="4" fill="#C0394F" {T}/>'
             f'<text x="0" y="3.5" text-anchor="middle" class="ens-pastille">Nouveau</text></g>')
    elif pastille:
        p = (f'<circle cx="{x + w/2 - 4}" cy="{y - 2}" r="10" fill="#C0394F" {T}/>'
             f'<text x="{x + w/2 - 4}" y="{y + 2}" text-anchor="middle" class="ens-pastille">{pastille}</text>')
    return (f'<path d="M{bx0} {y - 16} H{bx1}" stroke="#2A2A3A" stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M{bx0} {y - 4} Q{bx0 + (bx1 - bx0) * .3} {y - 16} {bx0 + (bx1 - bx0) * .5} {y - 16}" fill="none" stroke="#2A2A3A" stroke-width="2"/>'
            f'<path d="M{x - w/2 + 14} {y - 16} V{y} M{x + w/2 - 14} {y - 16} V{y}" stroke="#2A2A3A" stroke-width="1.6"/>'
            f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{h}" rx="6" fill="#26335E" {T2}/>'
            f'<rect x="{x - w/2 + 3}" y="{y + 3}" width="{w - 6}" height="{h - 6}" rx="4" fill="none" stroke="#E6B85C" stroke-width="1.4"/>'
            f'<text x="{x}" y="{y + 21}" text-anchor="middle" class="ens-nom">{nom}</text>'
            f'<text x="{x}" y="{y + 36}" text-anchor="middle" class="ens-sous">{sous}</text>{p}')


def pavés(gauche, droite, haut, bas):
    """Rangées de pavés qui se resserrent vers le fond."""
    (xg0, xg1), (xd0, xd1) = gauche, droite          # x du bord gauche en haut/bas, idem à droite
    lignes = []
    y = bas; pas = 26
    rangs = []
    while y > haut + 2:
        rangs.append(y); y -= pas; pas = max(pas * .86, 5)
    rangs.append(haut)
    for i in range(len(rangs) - 1):
        y0, y1 = rangs[i], rangs[i + 1]
        t0, t1 = (y0 - haut) / (bas - haut), (y1 - haut) / (bas - haut)
        xa0, xb0 = xg1 + (xg0 - xg1) * (1 - t0), xd1 + (xd0 - xd1) * (1 - t0)
        xa1, xb1 = xg1 + (xg0 - xg1) * (1 - t1), xd1 + (xd0 - xd1) * (1 - t1)
        lignes.append(f'M{xa0:.1f} {y0:.1f} L{xb0:.1f} {y0:.1f}')
        n = 9
        for k in range(1, n + (i % 2)):
            f = (k - (.5 if i % 2 else 0)) / n
            if 0 < f < 1:
                lignes.append(f'M{xa0 + (xb0 - xa0) * f:.1f} {y0:.1f} L{xa1 + (xb1 - xa1) * f:.1f} {y1:.1f}')
    return f'<path d="{" ".join(lignes)}" fill="none" stroke="#3A2A2E" stroke-width="1.6" opacity=".8"/>'


def guirlande(p0, c, p1, n=9):
    pts = [((1-t)**2*p0[0] + 2*(1-t)*t*c[0] + t*t*p1[0], (1-t)**2*p0[1] + 2*(1-t)*t*c[1] + t*t*p1[1]) for t in (i / (n + 1) for i in range(1, n + 1))]
    cols = ('#FFD76A', '#FFB86A', '#FFE9A8')
    b = ''.join(f'<circle cx="{x:.1f}" cy="{y + 3:.1f}" r="7" fill="url(#ru-halo)"/><ellipse cx="{x:.1f}" cy="{y + 4:.1f}" rx="2.4" ry="3.1" fill="{cols[i % 3]}" stroke="{ENCRE}" stroke-width=".8"/>'
                for i, (x, y) in enumerate(pts))
    return f'<path d="M{p0[0]:.1f} {p0[1]:.1f} Q{c[0]:.1f} {c[1]:.1f} {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{ENCRE}" stroke-width="1.2"/>{b}'


def bric_a_brac():
    """Devant la porte du brocanteur : une horloge comtoise, une malle, une chaise ancienne, un abat-jour."""
    return (
        f'<ellipse cx="318" cy="606" rx="70" ry="8" fill="#000" opacity=".3"/>'
        f'<rect x="258" y="520" width="24" height="86" rx="4" fill="#8A5A3A" {T}/><circle cx="270" cy="538" r="9" fill="#FFF8EF" {T}/>'
        f'<path d="M270 538 V532 M270 538 L274 541" stroke="{ENCRE}" stroke-width="1.2"/><rect x="264" y="556" width="12" height="32" rx="3" fill="#C9A04A" {T}/>'
        f'<path d="M258 520 Q270 508 282 520" fill="#8A5A3A" {T}/>'
        f'<rect x="284" y="572" width="54" height="32" rx="4" fill="#9E5A3A" {T}/><path d="M284 582 H338" stroke="#C9A04A" stroke-width="3"/>'
        f'<path d="M298 572 V604 M324 572 V604" stroke="#5A3520" stroke-width="2"/><rect x="306" y="577" width="10" height="8" fill="#C9A04A" {T}/>'
        f'<path d="M346 608 V566 Q346 546 360 546 Q374 546 374 566 V578" fill="none" stroke="#5A3520" stroke-width="4.5"/>'
        f'<path d="M349 566 Q360 554 371 566" fill="#E58CA0" {T}/>'
        f'<path d="M342 578 H380 L377 585 H345Z" fill="#E58CA0" {T}/><path d="M346 585 V610 M376 585 V610" stroke="#5A3520" stroke-width="4"/>'
        f'<path d="M300 572 V540" stroke="#2A2A3A" stroke-width="2"/><path d="M288 542 H312 L307 524 H293Z" fill="#F4D58A" {T}/>'
    )


# ------------------------------------------------------------------ la place, inspirée d'un vieux village de pierre
PIERRE, PIERRE_OMBRE, JOINT = '#B9A383', '#9C8668', '#8A7458'
VOLET = '#8FAE8B'

def pierres(m, rangs=10, decal=0):
    """Murs en pierre de taille : assises horizontales et joints décalés."""
    s = []
    for r in range(1, rangs):
        v = r / rangs
        s.append(m.ligne(0, v, 1, v, f'stroke="{JOINT}" stroke-width="1" opacity=".7"'))
    for r in range(rangs):
        v0, v1 = r / rangs, (r + 1) / rangs
        n = 5
        for k in range(n):
            u = (k + (.5 if (r + decal) % 2 else 0) + .2) / n
            if 0 < u < 1:
                s.append(m.ligne(u, v0, u, v1, f'stroke="{JOINT}" stroke-width="1" opacity=".55"'))
    return ''.join(s)


def fenetre(m, u0, v0, u1, v1, balcon=False, fleurs=False):
    """Fenêtre à volets verts, encadrement de pierre claire, vitres allumées ; balcon en fer forgé ou jardinière."""
    du = (u1 - u0)
    s = [m.rect(u0 - du * .12, v0 - .03, u1 + du * .12, v1 + .03, 'fill="#D8C8A8" stroke="#6E5A44" stroke-width="1"')]
    s.append(m.rect(u0, v0, u1, v1, f'fill="#FFD98A" {T}'))
    s.append(m.rect(u0, v0, u1, v0 + (v1 - v0) * .35, 'fill="#FFF1C4" opacity=".6"'))
    s.append(m.ligne((u0 + u1) / 2, v0, (u0 + u1) / 2, v1, f'stroke="{ENCRE}" stroke-width="1.2"'))
    for f in (.33, .66):
        s.append(m.ligne(u0, v0 + (v1 - v0) * f, u1, v0 + (v1 - v0) * f, f'stroke="{ENCRE}" stroke-width=".9"'))
    for (a, b) in ((u0 - du * .55, u0 - du * .1), (u1 + du * .1, u1 + du * .55)):
        s.append(m.rect(a, v0, b, v1, f'fill="{VOLET}" {T}'))
        for k in range(1, 7):
            vv = v0 + (v1 - v0) * k / 7
            s.append(m.ligne(a, vv, b, vv, 'stroke="#6E8E6A" stroke-width=".9"'))
    if balcon:
        s.append(m.rect(u0 - du * .15, v1 - (v1 - v0) * .32, u1 + du * .15, v1 + .02, 'fill="none" stroke="#2A2A3A" stroke-width="1.6"'))
        for k in range(1, 9):
            uu = u0 - du * .15 + (du * 1.3) * k / 9
            s.append(m.ligne(uu, v1 - (v1 - v0) * .32, uu, v1 + .02, 'stroke="#2A2A3A" stroke-width="1"'))
        s.append(m.rect(u0 - du * .2, v1 + .02, u1 + du * .2, v1 + .045, f'fill="#D8C8A8" {T}'))
    else:
        s.append(m.rect(u0 - du * .15, v1 + .02, u1 + du * .15, v1 + .05, f'fill="#D8C8A8" {T}'))
    if fleurs:
        s.append(m.rect(u0, v1 - .01, u1, v1 + .04, f'fill="#8A5A3A" {T}'))
        for k in range(5):
            s.append(m.rond(u0 + du * (k + .5) / 5, v1 - .02, du * .09, f'fill="{("#E58CA0", "#FFFFFF", "#F7A8B8", "#F4D58A", "#E58CA0")[k]}" stroke="{ENCRE}" stroke-width=".5"'))
    return ''.join(s)


def arbre_fleuri(x0, y0, branches, k=1):
    """Un arbre en fleurs roses : branches sombres et grappes de fleurs."""
    s = [f'<path d="{branches}" fill="none" stroke="#4A3430" stroke-width="{4*k}" stroke-linecap="round" stroke-linejoin="round"/>']
    import random
    rnd = random.Random(int(x0 * 7 + y0))
    for _ in range(int(90 * k)):
        x = x0 + rnd.uniform(-1, 1) * 80 * k; y = y0 + rnd.uniform(-1, 1) * 70 * k
        c = rnd.choice(('#F7A8B8', '#F2C6D0', '#E58CA0', '#FFD6E0', '#D98AA8'))
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(3, 7) * k:.1f}" fill="{c}" opacity="{rnd.uniform(.75, 1):.2f}"/>')
    return ''.join(s)


def buis(x, y, k=1):
    """Pot de terre avec un buis taillé en boule."""
    return (f'<ellipse cx="{x}" cy="{y + 1}" rx="{14*k:.1f}" ry="{4*k:.1f}" fill="#000" opacity=".3"/>'
            f'<path d="M{x - 13*k:.1f} {y - 24*k:.1f} H{x + 13*k:.1f} L{x + 10*k:.1f} {y} H{x - 10*k:.1f}Z" fill="#C8693E" {T}/>'
            f'<rect x="{x - 15*k:.1f}" y="{y - 28*k:.1f}" width="{30*k:.1f}" height="{6*k:.1f}" rx="2" fill="#D9804E" {T}/>'
            f'<circle cx="{x}" cy="{y - 44*k:.1f}" r="{17*k:.1f}" fill="#4E7A48" {T}/>'
            f'<circle cx="{x - 5*k:.1f}" cy="{y - 50*k:.1f}" r="{7*k:.1f}" fill="#6E9A62" opacity=".7"/>')


def bandeau(m, nom, sous, fond, bord, pastille=''):
    """Enseigne peinte en bandeau sur le haut de la devanture, à plat sur le mur (suit son angle)."""
    W, H = 200, 40
    (x0, y0), (x1, y1), (x2, y2) = m.p(0, 0), m.p(1, 0), m.p(0, 1)
    mat = f'matrix({(x1-x0)/W:.4f} {(y1-y0)/W:.4f} {(x2-x0)/H:.4f} {(y2-y0)/H:.4f} {x0:.1f} {y0:.1f})'
    p = ''
    if pastille:
        p = (f'<circle cx="192" cy="4" r="11" fill="#C0394F" {T}/><text x="192" y="8.5" text-anchor="middle" class="ens-pastille" style="font-size:12px">{pastille}</text>')
    return (f'<g transform="{mat}"><rect x="0" y="0" width="{W}" height="{H}" rx="3" fill="{fond}" {T2}/>'
            f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="2" fill="none" stroke="{bord}" stroke-width="1.4"/>'
            f'<text x="{W/2}" y="19" text-anchor="middle" class="ens-nom" style="font-size:16px">{nom}</text>'
            f'<text x="{W/2}" y="33" text-anchor="middle" class="ens-sous" style="font-size:12px">{sous}</text>{p}</g>')


def ruelle_svg():
    """Une petite place de village en pierre : la Boutique de Célestine dans la maison d'angle au fond,
    le Tapissier à gauche, le Brocanteur à droite, une ruelle à marches entre deux maisons."""
    G = Mur((-40, -10), (74, 92), (-40, 704), (74, 488))            # maison de gauche
    D = Mur((316, 98), (430, -16), (316, 484), (430, 704))          # maison de droite
    F = Mur((112, 128), (290, 128), (112, 472), (290, 472))         # maison d'angle du fond
    G_rdc, G_haut = G.sous(0, .63, 1, 1), G.sous(0, 0, 1, .63)
    D_rdc, D_haut = D.sous(0, .63, 1, 1), D.sous(0, 0, 1, .63)
    F_rdc, F_haut = F.sous(0, .56, 1, 1), F.sous(0, 0, 1, .56)
    tap = G_rdc.sous(.06, .06, .9, 1)
    bro = D_rdc.sous(.1, .06, .94, 1)
    cel = F_rdc.sous(.04, .14, .96, 1)
    # ruelle à marches entre la maison de gauche et la maison d'angle
    marches = (f'<polygon points="74,92 112,128 112,472 74,488" fill="#6E5E4E"/>'
               f'<rect x="80" y="300" width="30" height="80" fill="#8A7A64" {T}/><rect x="86" y="312" width="18" height="30" rx="9" fill="#FFD98A" {T}/>'
               + ''.join(f'<path d="M{74 + k*1.5:.1f} {470 - k*12} H{112} " stroke="#C9B48E" stroke-width="5"/><path d="M{74 + k*1.5:.1f} {474 - k*12} H112" stroke="#6E5E4E" stroke-width="1.4"/>' for k in range(8))
               + buis(98, 384, .45))
    # petite venelle à droite, avec du lierre
    venelle = (f'<polygon points="290,128 316,98 316,484 290,472" fill="#5A4C40"/>'
               + ''.join(f'<ellipse cx="{292 + (k * 7) % 12}" cy="{240 + k * 18}" rx="7" ry="5" fill="{("#3E7C59", "#4E9A6C", "#2E6A48")[k % 3]}" stroke="{ENCRE}" stroke-width=".6"/>' for k in range(13)))
    murs = (G.rect(0, 0, 1, 1, f'fill="{PIERRE_OMBRE}" {T2}') + pierres(G_haut, 14)
            + D.rect(0, 0, 1, 1, f'fill="{PIERRE_OMBRE}" {T2}') + pierres(D_haut, 14, 1)
            + F.rect(0, 0, 1, 1, f'fill="{PIERRE}" {T2}') + pierres(F_haut, 12))
    # corniches entre les étages
    murs += ''.join(m.rect(0, v, 1, v + .012, 'fill="#D8C8A8" stroke="#6E5A44" stroke-width=".8"') for m in (G, D) for v in (.3, .62))
    murs += ''.join(F.rect(-.02, v, 1.02, v + .014, 'fill="#D8C8A8" stroke="#6E5A44" stroke-width=".8"') for v in (.27, .55))
    fen = (fenetre(G_haut.sous(0, .06, 1, .46), .28, .2, .42, .86, balcon=True) + fenetre(G_haut.sous(0, .06, 1, .46), .7, .2, .8, .86)
           + fenetre(G_haut.sous(0, .52, 1, .94), .28, .16, .42, .84, fleurs=True) + fenetre(G_haut.sous(0, .52, 1, .94), .7, .16, .8, .84)
           + fenetre(D_haut.sous(0, .06, 1, .46), .2, .2, .3, .86) + fenetre(D_haut.sous(0, .06, 1, .46), .58, .2, .72, .86, balcon=True)
           + fenetre(D_haut.sous(0, .52, 1, .94), .2, .16, .3, .84) + fenetre(D_haut.sous(0, .52, 1, .94), .58, .16, .72, .84, fleurs=True)
           + fenetre(F_haut.sous(0, .03, 1, .46), .43, .16, .57, .88)
           + fenetre(F_haut.sous(0, .52, 1, .97), .43, .14, .57, .82, balcon=True))
    toit = (f'<polygon points="98,132 126,70 276,70 304,132" fill="#8A4A3A" {T2}/>'
            + ''.join(f'<path d="M{98 + k*3.5:.1f} {132 - k*7.75:.1f} H{304 - k*3.5:.1f}" stroke="#6E3A2E" stroke-width="1.2"/>' for k in range(1, 8))
            + f'<rect x="248" y="30" width="18" height="52" fill="#B9A383" {T}/><rect x="245" y="26" width="24" height="7" fill="#9C8668" {T}/>'
            + f'<polygon points="176,96 176,62 195,44 214,62 214,96" fill="#D8C8A8" {T}/>'
            + f'<polygon points="171,64 195,40 219,64 214,66 195,47 176,66" fill="#8A4A3A" {T}/>'
            + f'<rect x="184" y="64" width="22" height="28" fill="#FFD98A" {T}/><path d="M195 64 V92 M184 78 H206" stroke="{ENCRE}" stroke-width="1"/>'
            + f'<path d="M195 40 V30" stroke="{ENCRE}" stroke-width="2"/><circle cx="195" cy="28" r="3" fill="#E6B85C"/>'
            + f'<polygon points="-40,-10 74,92 80,80 -40,-30" fill="#6E3A2E" {T}/><polygon points="430,-16 316,98 310,86 430,-36" fill="#6E3A2E" {T}/>')
    # la rue : trottoirs, bordures, pavés
    rue_pts = '-40,704 74,488 112,472 290,472 316,484 430,704'
    rue = (f'<polygon points="{rue_pts}" fill="url(#ru-pave)"/>'
           + f'<clipPath id="ru-rue"><polygon points="{rue_pts}"/></clipPath>'
           + f'<g clip-path="url(#ru-rue)">{pavés((100, 40), (300, 350), 472, 704)}</g>'
           + f'<polygon points="-40,704 74,488 92,490 10,704" fill="#A8977E" {T}/><path d="M10 704 L92 490" stroke="#D8C8A8" stroke-width="2"/>'
           + f'<polygon points="430,704 316,484 298,486 372,704" fill="#A8977E" {T}/><path d="M372 704 L298 486" stroke="#D8C8A8" stroke-width="2"/>'
           + '<polygon points="92,490 112,472 290,472 298,486" fill="#A8977E" opacity=".8"/>'
           + '<rect x="186" y="610" width="22" height="8" rx="1" fill="#3A2A2E" opacity=".7"/>'
           + '<ellipse cx="200" cy="520" rx="120" ry="34" fill="url(#ru-halo-sol)"/>')
    # la nuit : voile violet, plus doux près des lanternes
    nuit = '<rect x="-60" y="-60" width="520" height="800" fill="url(#ru-nuit)" style="mix-blend-mode:multiply"/>'
    ciel = ('<rect x="-300" y="-400" width="1000" height="900" fill="url(#ru-ciel)"/>'
            + ''.join(f'<circle cx="{(i * 73) % 390}" cy="{-30 + (i * 37) % 120}" r="{1 + i % 2 * .6}" fill="#FFF8EF"/>' for i in range(22))
            + '<circle cx="330" cy="40" r="15" fill="#FFF8EF"/><circle cx="337" cy="34" r="13" fill="#20142E"/>')
    arbres = (arbre_fleuri(30, 220, 'M-14 440 Q6 360 16 310 Q26 262 56 222 M16 310 Q-12 270 -22 232 M36 250 Q76 240 104 192 M26 282 Q56 292 86 272', 1.0)
              + arbre_fleuri(366, 236, 'M410 460 Q392 360 382 300 Q372 262 342 232 M384 320 Q410 280 420 240 M368 270 Q330 270 300 240', .95))
    lumieres = (lanterne(*F.p(-.04, .5), 1) + lanterne(*F.p(1.06, .5), 1).replace(f'M{F.p(1.06, .5)[0] - 16}', f'M{F.p(1.06, .5)[0] + 16}')
                + lanterne(*G.p(.62, .45), .85) + lanterne(*D.p(.38, .45), .85))
    deco = (buis(126, 486, .62) + buis(276, 486, .62) + pot(22, 694, 1.5) + pot(368, 694, 1.5, ('#B58AD6', '#FFFFFF', '#E58CA0'))
            + chat(*[a + b for a, b in zip(F_haut.sous(0, .52, 1, .97).p(.62, .86), (0, -2))], .8)
            + f'<path d="M330 640 h46 M334 640 v18 M372 640 v18 M330 628 h46" stroke="#2A2A3A" stroke-width="3"/><rect x="328" y="630" width="50" height="8" fill="#8A5A3A" {T}/>')
    enseigne_cel = (f'<rect x="116" y="318" width="170" height="36" rx="3" fill="#1B2548" {T2}/>'
                    f'<rect x="119" y="321" width="164" height="30" rx="2" fill="none" stroke="#E6B85C" stroke-width="1.4"/>'
                    f'<text x="201" y="335" text-anchor="middle" class="ens-nom">Boutique de Célestine</text>'
                    f'<text x="201" y="347" text-anchor="middle" class="ens-sous">livres du jour</text>'
                    f'<g transform="translate(262 314) rotate(10)"><rect x="-26" y="-9" width="52" height="17" rx="4" fill="#C0394F" {T}/>'
                    f'<text x="0" y="3.5" text-anchor="middle" class="ens-pastille">Nouveau</text></g>')
    def boutique(cle, nom, sous, dessin, ens):
        return (f'<a class="place-stand" href="#vue-{cle}" data-ouvrir="vue-{cle}" role="button" aria-label="Entrer : {nom}, {sous}">'
                f'{dessin}{ens}</a>')
    return f"""<svg class="place ruelle-dessin" viewBox="0 0 390 704" preserveAspectRatio="xMidYMax slice" aria-labelledby="v-t">
  <defs>
    <linearGradient id="ru-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140A26"/><stop offset="1" stop-color="#2A1B3D"/></linearGradient>
    <linearGradient id="ru-pave" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A7A68"/><stop offset="1" stop-color="#A8957E"/></linearGradient>
    <radialGradient id="ru-nuit" cx=".5" cy=".62" r=".75"><stop offset="0" stop-color="#E8D8E8"/><stop offset=".55" stop-color="#9A86B0"/><stop offset="1" stop-color="#4A3A6A"/></radialGradient>
    <radialGradient id="ru-halo"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".6"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
    <radialGradient id="ru-halo-sol"><stop offset="0" stop-color="#FFD76A" stop-opacity=".35"/><stop offset="1" stop-color="#FFD76A" stop-opacity="0"/></radialGradient>
  </defs>
  {ciel}
  {marches}{venelle}
  {murs}
  {fen}
  {toit}
  {rue}
  {nuit}
  {boutique('celestine', 'La Boutique de Célestine', 'livres du jour', devanture_celestine(cel), enseigne_cel)}
  {boutique('tapissier', 'Le Tapissier', 'motifs pour murs et sols', devanture_tapissier(tap),
            enseigne(64, 336, 118, 'Le Tapissier', 'motifs murs et sols', (0, 110), '2'))}
  {boutique('brocanteur', 'Le Brocanteur', 'dénicher un objet', devanture_brocanteur(bro),
            enseigne(326, 336, 118, 'Le Brocanteur', 'dénicher un objet', (390, 280)))}
  {deco}
  {arbres}
  {lumieres}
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
  <h2 class="village-titre ruelle-titre" id="v-t">La ruelle des boutiques</h2>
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

    # pièces détachées réutilisables (devantures de face, personnages, livres)
    dos = ICI / 'svg' / 'ruelle'; dos.mkdir(parents=True, exist_ok=True)
    def svg_seul(nom, w, h, contenu):
        (dos / nom).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{contenu}</svg>\n', encoding='utf-8')
    for nom, f, (w, h) in (('devanture-celestine.svg', devanture_celestine, (300, 230)), ('devanture-tapissier.svg', devanture_tapissier, (300, 230)),
                           ('devanture-brocanteur.svg', devanture_brocanteur, (260, 200))):
        svg_seul(nom, w + 8, h + 8, f(Mur((4, 4), (w + 4, 4), (4, h + 4), (w + 4, h + 4))))
    def sans_classe(s):
        return s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    svg_seul('celestine.svg', 200, 390, sans_classe(celestine_svg(True)))
    svg_seul('brocanteur.svg', 200, 390, sans_classe(brocanteur_svg(True)))
    for c1, c2, n, nv in LIVRES:
        svg_seul(f'livre-{n.lower().replace(" ", "-").replace("é", "e").replace("è", "e")}.svg', 100, 132, sans_classe(livre_ferme(c1, c2, n, nv)).replace('<foreignObject', '<!--').replace('</foreignObject>', '-->'))
    svg_seul('livre-ouvert.svg', 360, 230, f'''<path d="M10 20 Q100 4 180 20 Q260 4 350 20 V214 Q260 198 180 214 Q100 198 10 214Z" fill="#8A4A2A" {T2}/>
<path d="M18 22 Q100 10 180 26 V206 Q100 192 18 206Z" fill="#FFF8EF" {T}/><path d="M342 22 Q260 10 180 26 V206 Q260 192 342 206Z" fill="#FFF8EF" {T}/>
<path d="M180 26 V206" stroke="#C9B89A" stroke-width="3"/>''')
