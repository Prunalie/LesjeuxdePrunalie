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


# ------------------------------------------------------------------ devantures anciennes (boiserie peinte en applique)
def texte_sur(m, nom, cls, taille, y=27, W=200, H=40):
    """Du texte posé à plat sur une zone du mur : il suit l'angle de la façade."""
    (x0, y0), (x1, y1), (x2, y2) = m.p(0, 0), m.p(1, 0), m.p(0, 1)
    mat = f'matrix({(x1-x0)/W:.4f} {(y1-y0)/W:.4f} {(x2-x0)/H:.4f} {(y2-y0)/H:.4f} {x0:.1f} {y0:.1f})'
    return f'<text transform="{mat}" x="{W/2}" y="{y}" text-anchor="middle" class="{cls}" style="font-size:{taille}px">{nom}</text>'


def devanture_ancienne(m, bois, fonce, clair, nom, sous, vitrine, porte='droite'):
    """Une jolie boutique ancienne : corniche, bandeau peint avec le nom en lettres d'or, pilastres à chapiteau,
    vitrine à petits carreaux en imposte, porte vitrée, soubassement à panneaux moulurés."""
    OR = '#E6B85C'
    s = [m.rect(0, 0, 1, 1, f'fill="{bois}" {T2}')]
    # corniche et bandeau
    s.append(m.rect(-.02, 0, 1.02, .05, f'fill="{fonce}" {T}'))
    s.append(m.rect(-.01, .05, 1.01, .07, f'fill="{clair}" {T}'))
    s.append(m.rect(.07, .085, .93, .2, f'fill="{fonce}" {T}'))
    s.append(m.rect(.085, .095, .915, .19, f'fill="none" stroke="{OR}" stroke-width="1.2"'))
    s.append(texte_sur(m.sous(.07, .085, .93, .2), nom, 'ens-nom', 20, 28))
    for k in range(18):
        u = .04 + k * .052
        s.append(m.rect(u, .205, u + .025, .225, f'fill="{clair}" stroke="{ENCRE}" stroke-width=".5"'))
    # pilastres
    for (u0, u1) in ((0, .065), (.935, 1)):
        s.append(m.rect(u0, .07, u1, 1, f'fill="{bois}" {T}'))
        s.append(m.rect(u0 + .012, .3, u1 - .012, .92, f'fill="none" stroke="{clair}" stroke-width="1"'))
        s.append(m.rect(u0 - .006, .07, u1 + .006, .13, f'fill="{clair}" {T}'))
        s.append(m.rect(u0 - .006, .94, u1 + .006, 1, f'fill="{fonce}" {T}'))
    # porte
    pu0, pu1 = (.68, .9) if porte == 'droite' else ((.1, .32) if porte == 'gauche' else (.39, .61))
    vu0, vu1 = (.1, .64) if porte == 'droite' else ((.36, .9) if porte == 'gauche' else (.1, .9))
    s.append(m.rect(pu0, .25, pu1, 1, f'fill="{fonce}" {T}'))
    s.append(m.poly([(pu0, .25), (pu0 + .018, .27), (pu0 + .018, 1), (pu0, 1)], 'fill="#000" opacity=".35"'))
    s.append(m.poly([(pu1, .25), (pu1 - .018, .27), (pu1 - .018, 1), (pu1, 1)], 'fill="#fff" opacity=".12"'))
    s.append(m.rect(pu0 + .02, .27, pu1 - .02, .35, f'fill="#FFE3A3" {T}'))
    s.append(m.ligne((pu0 + pu1) / 2, .27, (pu0 + pu1) / 2, .35, f'stroke="{ENCRE}" stroke-width=".8"'))
    s.append(m.rect(pu0 + .03, .39, pu1 - .03, .66, f'fill="#FFD98A" {T}'))
    s.append(m.rect(pu0 + .03, .39, pu1 - .03, .47, 'fill="#FFF1C4" opacity=".55"'))
    s.append(m.rect(pu0 + .035, .71, pu1 - .035, .93, f'fill="none" stroke="{clair}" stroke-width="1.2"'))
    s.append(m.rond(pu1 - .05, .69, .01, f'fill="{OR}" {T}'))
    if porte != 'centre':
        # vitrine : imposte à petits carreaux, grande glace éclairée, appui, soubassement
        s.append(m.rect(vu0, .25, vu1, .76, f'fill="{fonce}" {T}'))
        s.append(m.rect(vu0 + .015, .27, vu1 - .015, .35, 'fill="#FFE3A3"'))
        for k in range(1, 6):
            uu = vu0 + .015 + (vu1 - vu0 - .03) * k / 6
            s.append(m.ligne(uu, .27, uu, .35, f'stroke="{fonce}" stroke-width="1.6"'))
        g = m.sous(vu0 + .02, .37, vu1 - .02, .73)
        s.append(vitrine_profonde(g, vitrine, fonce))
        s.append(texte_sur(g.sous(.1, .02, .9, .22), sous, 'ens-vitre', 15, 26))
        s.append(m.rect(vu0 - .01, .76, vu1 + .01, .79, f'fill="{clair}" {T}'))
        for (a, b2) in ((vu0, (vu0 + vu1) / 2 - .01), ((vu0 + vu1) / 2 + .01, vu1)):
            s.append(m.rect(a + .01, .81, b2 - .01, .95, f'fill="none" stroke="{clair}" stroke-width="1.2"'))
            s.append(m.rect(a + .03, .835, b2 - .03, .925, f'fill="none" stroke="{fonce}" stroke-width="1"'))
    return ''.join(s)


def vitrine_profonde(g, contenu, fonce):
    """Une vitrine qui a de l'épaisseur : on voit le plafond, les côtés et le plancher de l'étalage,
    le fond éclairé avec les étagères, des objets posés devant avec leur ombre, et le reflet de la vitre."""
    s = []
    i_u, i_v = .13, .14                      # renfoncement vers le fond
    s.append(g.poly([(0, 0), (1, 0), (1 - i_u, i_v), (i_u, i_v)], 'fill="#5A3A28"'))                      # plafond
    s.append(g.poly([(0, 0), (i_u, i_v), (i_u, 1 - i_v * .9), (0, 1)], 'fill="#C9935A"'))                  # côté gauche (éclairé)
    s.append(g.poly([(1, 0), (1 - i_u, i_v), (1 - i_u, 1 - i_v * .9), (1, 1)], 'fill="#9A6A40"'))           # côté droit (ombre)
    s.append(g.poly([(0, 1), (i_u, 1 - i_v * .9), (1 - i_u, 1 - i_v * .9), (1, 1)], 'fill="#B07A48"'))      # plancher
    for k in range(1, 5):                                                                                # lames du plancher
        f = k / 5
        s.append(g.ligne(f, 1, i_u + (1 - 2 * i_u) * f, 1 - i_v * .9, 'stroke="#8A5A34" stroke-width=".7"'))
    fond = g.sous(i_u, i_v, 1 - i_u, 1 - i_v * .9)
    s.append(fond.rect(0, 0, 1, 1, 'fill="url(#ru-vitrine)"'))
    s.append(contenu(fond))
    s.append(fond.rect(0, 0, 1, .22, 'fill="#000" opacity=".12"'))                                        # ombre du plafond
    # petite lampe au plafond et sa lumière
    s.append(g.ligne(.5, 0, .5, .08, f'stroke="{ENCRE}" stroke-width=".8"'))
    s.append(g.rond(.5, .1, .03, 'fill="#FFF1C4" stroke="#3A2620" stroke-width=".6"'))
    s.append(g.poly([(.44, .12), (.56, .12), (.8, 1), (.2, 1)], 'fill="#FFF1C4" opacity=".14"'))
    # objets posés devant sur le plancher, avec leur ombre
    s.append(g.rond(.24, .97, .09, 'fill="#000" opacity=".22"'))
    s.append(g.rect(.16, .84, .32, .96, f'fill="#7A4E9A" stroke="{ENCRE}" stroke-width=".7"'))
    s.append(g.rect(.17, .76, .31, .84, f'fill="#3E7C59" stroke="{ENCRE}" stroke-width=".7"'))
    s.append(g.rect(.18, .7, .3, .76, f'fill="#C9A04A" stroke="{ENCRE}" stroke-width=".7"'))
    s.append(g.rond(.78, .97, .08, 'fill="#000" opacity=".22"'))
    s.append(g.poly([(.72, .96), (.74, .82), (.78, .78), (.82, .82), (.84, .96)], f'fill="#E58CA0" stroke="{ENCRE}" stroke-width=".7"'))
    # menuiserie : épaisseur du cadre (côté clair en haut à gauche, sombre en bas à droite), petit bois central
    s.append(g.rect(0, 0, 1, 1, f'fill="none" stroke="{fonce}" stroke-width="3"'))
    s.append(g.ligne(0, 0, 1, 0, 'stroke="#000" stroke-width="2" opacity=".35"'))
    s.append(g.ligne(.5, 0, .5, 1, f'stroke="{fonce}" stroke-width="2.4"'))
    s.append(g.ligne(.5, 0, .5, 1, 'stroke="#fff" stroke-width=".6" opacity=".3"'))
    # reflets sur la vitre
    s.append(g.poly([(.05, 0), (.17, 0), (.03, .7), (0, .7), (0, .3)], 'fill="#fff" opacity=".13"'))
    s.append(g.poly([(.6, 0), (.66, 0), (.56, .5), (.52, .5)], 'fill="#fff" opacity=".1"'))
    return ''.join(s)


def vitrine_livres(g):
    """Vitrine de la librairie : étagères de vieux livres, un livre ouvert d'où s'échappent des étincelles."""
    s = []
    couleurs = ('#9E3346', '#3B6FB5', '#3E7C59', '#7A4E9A', '#C9A04A', '#C8693E', '#26335E', '#8A5A3A', '#4E8A8A')
    for rang, (v0, v1) in enumerate(((.18, .44), (.5, .74))):
        u, k = .02, rang * 4
        while u < .97:
            w = .03 + (k * 7 % 5) * .006
            h = (v1 - v0) * (.72 + (k * 5 % 4) * .08)
            if k % 9 == 4:
                s.append(g.poly([(u, v1), (u + w * 2, v1 - h * .9), (u + w * 2.6, v1 - h * .85), (u + w * .6, v1)], f'fill="{couleurs[k % 9]}" stroke="{ENCRE}" stroke-width=".7"'))
                u += w * 2.7; k += 1; continue
            s.append(g.rect(u, v1 - h, min(u + w, .98), v1, f'fill="{couleurs[k % 9]}" stroke="{ENCRE}" stroke-width=".7"'))
            s.append(g.ligne(u, v1 - h * .85, min(u + w, .98), v1 - h * .85, 'stroke="#E6B85C" stroke-width=".8" opacity=".8"'))
            u += w + .004; k += 1
        s.append(g.rect(0, v1, 1, v1 + .035, f'fill="#6E4428" stroke="{ENCRE}" stroke-width=".8"'))
    s.append(g.poly([(.32, .96), (.5, .9), (.68, .96), (.68, .86), (.5, .8), (.32, .86)], f'fill="#FFF8EF" {T}'))
    s.append(g.ligne(.5, .8, .5, .9, f'stroke="{ENCRE}" stroke-width=".8"'))
    for (u, v, r) in ((.42, .72, .012), (.55, .66, .016), (.62, .74, .01), (.48, .6, .01), (.36, .78, .008)):
        s.append(g.etoile(u, v, r, '#FFFFFF'))
    return ''.join(s)


def vitrine_brocante(g):
    """Vitrine de la brocante : horloge, lampe à abat-jour, théière, vase, cadres, chaise."""
    s = [g.rect(0, .76, 1, .8, f'fill="#6E4428" stroke="{ENCRE}" stroke-width=".8"')]
    s.append(g.rond(.16, .34, .1, f'fill="#FFF8EF" {T}'))
    s.append(g.ligne(.16, .34, .16, .26, f'stroke="{ENCRE}" stroke-width="1.2"'))
    s.append(g.ligne(.16, .34, .21, .37, f'stroke="{ENCRE}" stroke-width="1.2"'))
    s.append(g.rect(.08, .44, .24, .76, f'fill="#8A5A3A" {T}'))
    s.append(g.rect(.12, .5, .2, .7, 'fill="#C9A04A" opacity=".8"'))
    s.append(g.poly([(.3, .42), (.46, .42), (.42, .2), (.34, .2)], f'fill="#F2C6D0" {T}'))
    s.append(g.ligne(.38, .42, .38, .74, f'stroke="{ENCRE}" stroke-width="1.6"'))
    s.append(g.rect(.33, .72, .43, .76, f'fill="#C9A04A" {T}'))
    s.append(g.poly([(.52, .76), (.5, .62), (.55, .56), (.67, .56), (.72, .62), (.7, .76)], f'fill="#7FB0E0" {T}'))
    s.append(g.ligne(.72, .62, .78, .58, f'stroke="{ENCRE}" stroke-width="1.6"'))
    s.append(g.rond(.61, .54, .02, f'fill="#E6B85C" {T}'))
    s.append(g.rect(.52, .14, .7, .4, f'fill="#C9A04A" {T}'))
    s.append(g.rect(.55, .18, .67, .36, 'fill="#8FAE8B"'))
    s.append(g.poly([(.82, .76), (.8, .5), (.84, .36), (.88, .5), (.86, .76)], f'fill="#3E7C59" {T}'))
    s.append(g.rond(.84, .3, .04, 'fill="#E58CA0" stroke="#3A2620" stroke-width=".6"'))
    s.append(g.rond(.8, .34, .03, 'fill="#FFF8EF" stroke="#3A2620" stroke-width=".6"'))
    return ''.join(s)


def vitrine_tissus(g):
    """Vitrine du magasin de tissus : coupons roulés empilés, rouleaux de papier peint, carreaux de sol."""
    s = []
    rouleaux = (('#E58CA0', '#FFF8EF'), ('#7FB0E0', '#FFFFFF'), ('#E6B85C', '#9E3346'), ('#8FAE8B', '#FFF8EF'), ('#B58AD6', '#FFFFFF'))
    for k, (c, c2) in enumerate(rouleaux):
        u0 = .04 + k * .085
        s.append(g.rect(u0, .16, u0 + .07, .74, f'fill="{c}" stroke="{ENCRE}" stroke-width=".8"'))
        for j in range(5):
            vv = .22 + j * .11
            s.append(g.ligne(u0 + .008, vv, u0 + .062, vv + (.03 if k % 2 else 0), f'stroke="{c2}" stroke-width="1.3"'))
        s.append(g.rond(u0 + .035, .16, .035, f'fill="#FFF8EF" stroke="{ENCRE}" stroke-width=".8"'))
    # coupons roulés couchés en pyramide
    pos = ((.56, .7), (.68, .7), (.8, .7), (.62, .56), (.74, .56), (.68, .42))
    cols = ('#C0394F', '#F4D58A', '#3B6FB5', '#E58CA0', '#8FAE8B', '#FFF8EF')
    for (u, v), c in zip(pos, cols):
        s.append(g.rond(u, v, .055, f'fill="{c}" {T}'))
        s.append(g.rond(u, v, .02, f'fill="none" stroke="{ENCRE}" stroke-width=".7"'))
    s.append(g.rect(.5, .76, .96, .8, f'fill="#6E4428" stroke="{ENCRE}" stroke-width=".8"'))
    for i in range(4):
        c = '#E9D3B0' if i % 2 else '#8A5A3A'
        s.append(g.rect(.5 + i * .05, .84, .55 + i * .05, .96, f'fill="{c}" stroke="{ENCRE}" stroke-width=".6"'))
    return ''.join(s)


def taille_pave(y):
    """Hauteur d'un pavé à la hauteur y (la même partout, pour que la rue et la venelle se raccordent)."""
    return max(2.4, 3.2 + 17 * (y - 470) / 250)


def paves_realistes(y_haut, y_bas, x_g, x_d, graine=7):
    """Des pavés un par un, qui rapetissent vers le fond, en rangées décalées, avec des teintes variées.
    x_g(y), x_d(y) : bords de la rue à la hauteur y."""
    import random
    rnd = random.Random(graine)
    tons = ('#9C8C7A', '#A89684', '#8E7E6E', '#B3A290', '#968676', '#AC9A86', '#8A7A6A')
    s = []
    y, rang = y_bas, 0
    while y > y_haut + 1:
        h = taille_pave(y)
        w = h * 1.55
        xa, xb = x_g(y), x_d(y)
        x = xa - (w / 2 if rang % 2 else 0) - rnd.uniform(0, w * .3)
        while x < xb:
            ww = w * rnd.uniform(.85, 1.15)
            s.append(f'<rect x="{x + .8:.1f}" y="{y - h + .8:.1f}" width="{max(ww - 1.6, 1):.1f}" height="{max(h - 1.6, 1):.1f}" rx="{h*.35:.1f}" fill="{rnd.choice(tons)}"/>')
            if h > 6:
                s.append(f'<path d="M{x + ww*.2:.1f} {y - h + h*.28:.1f} H{x + ww*.7:.1f}" stroke="#D8C8B4" stroke-width="{h*.12:.1f}" opacity=".45" stroke-linecap="round"/>')
            x += ww
        y -= h; rang += 1
    return f'<rect x="-60" y="{y_haut}" width="520" height="{y_bas - y_haut + 10}" fill="#4E4038"/>' + ''.join(s)


def passage(L, R, yT, yG, marches=True, lierre=False):
    """Une ruelle qui s'enfonce entre deux maisons : murs latéraux qui se rapprochent, sol (ou escalier)
    qui monte vers le fond, arche de pierre, lanterne, porte éclairée tout au bout, et un bout de ciel."""
    c = (L + R) / 2
    bw = (R - L) * .34                     # largeur au fond
    yB = yG - (92 if marches else 34)      # niveau du sol au fond
    yBT = yT + 70                           # haut des murs au fond
    bl, br = c - bw / 2, c + bw / 2
    def bord(t, cote, y_front, y_back):
        x = (L + (bl - L) * t) if cote == 'g' else (R + (br - R) * t)
        return x, y_front + (y_back - y_front) * t
    s = []
    uid = f'p{int(L)}'
    s.append(f'<defs><linearGradient id="{uid}-ombre" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#1B1030" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#1B1030" stop-opacity=".55"/></linearGradient>'
             f'<radialGradient id="{uid}-lum" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD98A" stop-opacity=".55"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs>')
    # un bout de ciel étoilé en haut, entre les toits
    s.append(f'<polygon points="{L},{yT} {R},{yT} {br},{yBT} {bl},{yBT}" fill="#20142E"/>')
    s.append(f'<circle cx="{c - 3}" cy="{yT + 20}" r="1" fill="#FFF8EF"/><circle cx="{c + 5}" cy="{yT + 40}" r=".8" fill="#FFF8EF"/>')
    # murs latéraux de la ruelle
    s.append(f'<polygon points="{L},{yT} {bl},{yBT} {bl},{yB} {L},{yG}" fill="#8E7A62" stroke="{ENCRE}" stroke-width="1"/>')
    s.append(f'<polygon points="{R},{yT} {br},{yBT} {br},{yB} {R},{yG}" fill="#6E5C4A" stroke="{ENCRE}" stroke-width="1"/>')
    for k in range(1, 12):  # assises de pierre qui fuient vers le fond
        f = k / 12
        s.append(f'<path d="M{L} {yT + (yG - yT) * f:.1f} L{bl} {yBT + (yB - yBT) * f:.1f}" stroke="#6E5A44" stroke-width=".8" opacity=".7"/>')
        s.append(f'<path d="M{R} {yT + (yG - yT) * f:.1f} L{br} {yBT + (yB - yBT) * f:.1f}" stroke="#4E3E32" stroke-width=".8" opacity=".7"/>')
    # petite fenêtre allumée sur le mur de gauche
    x0, y0 = bord(.3, 'g', yT, yBT); x1, y1 = bord(.45, 'g', yT, yBT)
    s.append(f'<polygon points="{x0:.1f},{y0 + 70:.1f} {x1:.1f},{y1 + 62:.1f} {x1:.1f},{y1 + 84:.1f} {x0:.1f},{y0 + 96:.1f}" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".8"/>')
    # le fond : une maison avec une porte en arc éclairée
    s.append(f'<rect x="{bl:.1f}" y="{yBT}" width="{bw:.1f}" height="{yB - yBT:.1f}" fill="#A8957A" stroke="{ENCRE}" stroke-width=".8"/>')
    dw = bw * .55
    s.append(f'<path d="M{c - dw/2:.1f} {yB} V{yB - 18:.1f} Q{c:.1f} {yB - 28:.1f} {c + dw/2:.1f} {yB - 18:.1f} V{yB}Z" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".8"/>')
    s.append(f'<ellipse cx="{c:.1f}" cy="{yB - 10:.1f}" rx="{bw:.1f}" ry="22" fill="url(#{uid}-lum)"/>')
    s.append(f'<rect x="{bl + 2:.1f}" y="{yBT + 10}" width="{bw * .3:.1f}" height="8" fill="#FFD98A" opacity=".85"/>')
    # le sol : escalier qui monte, ou pavés qui fuient
    n = 11 if marches else 9
    ts = [(1 - .84 ** k) / (1 - .84 ** n) for k in range(n + 1)]
    for k in range(n):
        t0, t1 = ts[k], ts[k + 1]
        (xa0, ya0), (xb0, _) = bord(t0, 'g', yG, yB), bord(t0, 'd', yG, yB)
        (xa1, ya1), (xb1, _) = bord(t1, 'g', yG, yB), bord(t1, 'd', yG, yB)
        if marches:
            hm = (ya0 - ya1)
            # contremarche (face éclairée) puis giron (dessus clair et étroit)
            s.append(f'<polygon points="{xa0:.1f},{ya0:.1f} {xb0:.1f},{ya0:.1f} {xb0:.1f},{ya0 - hm*.72:.1f} {xa0:.1f},{ya0 - hm*.72:.1f}" fill="#9C8A72" stroke="#5E4E40" stroke-width=".7"/>')
            s.append(f'<polygon points="{xa0:.1f},{ya0 - hm*.72:.1f} {xb0:.1f},{ya0 - hm*.72:.1f} {xb1:.1f},{ya1:.1f} {xa1:.1f},{ya1:.1f}" fill="#D8C8A8" stroke="#5E4E40" stroke-width=".7"/>')
            s.append(f'<path d="M{xa0:.1f} {ya0 - hm*.72:.1f} H{xb0:.1f}" stroke="#F0E4CC" stroke-width="1" opacity=".8"/>')
        else:
            s.append(f'<polygon points="{xa0:.1f},{ya0:.1f} {xb0:.1f},{ya0:.1f} {xb1:.1f},{ya1:.1f} {xa1:.1f},{ya1:.1f}" fill="{("#9C8C7A", "#A89684")[k % 2]}" stroke="#5E5046" stroke-width=".7"/>')
            for q in (1, 2):
                xm0 = xa0 + (xb0 - xa0) * (q / 3 + (.15 if k % 2 else 0)); xm1 = xa1 + (xb1 - xa1) * (q / 3 + (.15 if k % 2 else 0))
                s.append(f'<path d="M{xm0:.1f} {ya0:.1f} L{xm1:.1f} {ya1:.1f}" stroke="#5E5046" stroke-width=".6"/>')
    if marches:  # rampe en fer forgé le long du mur de gauche
        (xr0, yr0), (xr1, yr1) = bord(0, 'g', yG, yB), bord(.85, 'g', yG, yB)
        s.append(f'<path d="M{xr0 + 4:.1f} {yr0 - 26:.1f} L{xr1 + 2:.1f} {yr1 - 16:.1f}" stroke="#2A2A3A" stroke-width="1.8"/>')
        for t in (.1, .35, .6, .85):
            (xq, yq) = bord(t, 'g', yG, yB)
            s.append(f'<path d="M{xq + 3:.1f} {yq - 2:.1f} V{yq - 26 + 10 * t:.1f}" stroke="#2A2A3A" stroke-width="1.2"/>')
    # arche de pierre qui enjambe la ruelle, à mi-profondeur
    t = .42
    (xg_, yg_), (xd_, _) = bord(t, 'g', yT, yBT), bord(t, 'd', yT, yBT)
    ya = yg_ + 46
    s.append(f'<path d="M{xg_:.1f} {ya + 30:.1f} Q{(xg_ + xd_) / 2:.1f} {ya - 8:.1f} {xd_:.1f} {ya + 30:.1f} V{ya - 14:.1f} H{xg_:.1f}Z" fill="#B9A383" stroke="{ENCRE}" stroke-width="1"/>')
    s.append(f'<path d="M{xg_:.1f} {ya + 30:.1f} Q{(xg_ + xd_) / 2:.1f} {ya - 8:.1f} {xd_:.1f} {ya + 30:.1f}" fill="none" stroke="#D8C8A8" stroke-width="2"/>')
    # lanterne suspendue sous l'arche, qui éclaire le sol
    lx, ly = (xg_ + xd_) / 2, ya + 10
    s.append(f'<ellipse cx="{lx:.1f}" cy="{ly + 30:.1f}" rx="{(R - L) * .5:.1f}" ry="40" fill="url(#{uid}-lum)"/>')
    s.append(f'<path d="M{lx:.1f} {ya + 6:.1f} V{ly + 4:.1f}" stroke="#2A2A3A" stroke-width="1"/>')
    s.append(f'<path d="M{lx - 4:.1f} {ly + 4:.1f} H{lx + 4:.1f} L{lx + 3:.1f} {ly + 14:.1f} H{lx - 3:.1f}Z" fill="#FFE3A3" stroke="{ENCRE}" stroke-width=".8"/>')
    if lierre:
        import random
        rnd = random.Random(3)
        s.append(f'<path d="M{L + 2} {yG} Q{L + 8} {yG - 120} {L + 4} {yT + 60}" fill="none" stroke="#2E5A3A" stroke-width="1.4"/>')
        for k in range(26):
            f = rnd.random()
            x = L + 2 + (bl - L) * f * .6 + rnd.uniform(-2, 4)
            y = yT + 50 + (yG - yT - 60) * rnd.random() * (1 - f * .4)
            sz = 5.5 * (1 - f * .6)
            s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{sz:.1f}" ry="{sz*.7:.1f}" fill="{rnd.choice(("#3E7C59", "#4E9A6C", "#2E6A48"))}" stroke="{ENCRE}" stroke-width=".5"/>')
    # la profondeur : on assombrit vers le fond
    s.append(f'<polygon points="{L},{yT} {R},{yT} {br},{yBT} {br},{yB} {R},{yG} {L},{yG} {bl},{yB} {bl},{yBT}" fill="url(#{uid}-ombre)" opacity=".9"/>')
    return ''.join(s)


def passage_tournant(L, R, yT, yG, marches=True, lierre=False):
    """Une ruelle qui monte puis tourne à droite derrière la maison d'angle : on ne voit pas le bout,
    mais d'autres maisons plus loin. Les murs des maisons de devant (dessinés après) cachent ce qui dépasse."""
    uid = f't{int(L)}'
    s = [f'<defs><linearGradient id="{uid}-o" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#1B1030" stop-opacity="0"/><stop offset="1" stop-color="#1B1030" stop-opacity=".45"/></linearGradient>'
         f'<radialGradient id="{uid}-l"><stop offset="0" stop-color="#FFD98A" stop-opacity=".6"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs>']
    yP = yG - (78 if marches else 30)          # niveau du palier / du tournant
    # ciel au-dessus
    s.append(f'<rect x="{L - 20}" y="{yT - 20}" width="{R - L + 40}" height="160" fill="#20142E"/>')
    s.append(f'<circle cx="{L + 9}" cy="{yT + 14}" r=".9" fill="#FFF8EF"/>')
    # au loin : une maison plus haute avec son toit, une autre devant, de face
    s.append(f'<polygon points="{L - 30},{yT + 36} {L - 10},{yT + 8} {R + 50},{yT + 8} {R + 60},{yT + 36}" fill="#6E3A2E" stroke="{ENCRE}" stroke-width="1"/>')
    s.append(f'<rect x="{L - 30}" y="{yT + 36}" width="{R - L + 90}" height="{yP - yT - 36}" fill="#A08A6E" stroke="{ENCRE}" stroke-width="1"/>')
    for k in range(1, 12):
        y = yT + 36 + k * 12
        if y < yP:
            s.append(f'<path d="M{L - 30} {y} H{R + 60}" stroke="#7E6A52" stroke-width=".7" opacity=".7"/>')
    # fenêtres à volets de la maison du fond
    def fen(x, y, w=9, h=15):
        return (f'<rect x="{x - w*.55:.1f}" y="{y}" width="{w*.5:.1f}" height="{h}" fill="{VOLET}" stroke="{ENCRE}" stroke-width=".6"/>'
                f'<rect x="{x + w + w*.05:.1f}" y="{y}" width="{w*.5:.1f}" height="{h}" fill="{VOLET}" stroke="{ENCRE}" stroke-width=".6"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".7"/>'
                f'<path d="M{x + w/2:.1f} {y} V{y + h} M{x} {y + h/2:.1f} H{x + w}" stroke="{ENCRE}" stroke-width=".5"/>'
                f'<rect x="{x - 1.5:.1f}" y="{y + h}" width="{w + 3}" height="2" fill="#D8C8A8"/>')
    s.append(fen(L + 6, yT + 52) + fen(R + 14, yT + 52) + fen(L + 6, yT + 92) + fen(R + 14, yT + 92) + (fen(L + 22, yT + 128, 8, 13) if not marches else ''))
    # l'angle d'une autre maison, un peu plus près, sur la droite (le tournant passe devant elle)
    s.append(f'<polygon points="{R - 6},{yT + 60} {R + 40},{yT + 50} {R + 40},{yP + 6} {R - 6},{yP + 2}" fill="#8E7A62" stroke="{ENCRE}" stroke-width="1"/>')
    s.append(f'<polygon points="{R - 10},{yT + 62} {R + 44},{yT + 48} {R + 44},{yT + 42} {R - 10},{yT + 56}" fill="#6E3A2E" stroke="{ENCRE}" stroke-width=".8"/>')
    s.append(f'<rect x="{R - 2}" y="{yT + 82}" width="7" height="12" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".6"/>')
    # lanterne sur la maison du fond, qui éclaire le tournant
    lx, ly = L + 14, yP - 44
    s.append(f'<ellipse cx="{lx + 6}" cy="{yP - 6}" rx="34" ry="26" fill="url(#{uid}-l)"/>')
    s.append(f'<path d="M{lx - 6} {ly - 4} H{lx} V{ly}" fill="none" stroke="#2A2A3A" stroke-width="1.2"/>'
             f'<path d="M{lx - 3.5} {ly + 1} H{lx + 3.5} L{lx + 2.5} {ly + 10} H{lx - 2.5}Z" fill="#FFE3A3" stroke="{ENCRE}" stroke-width=".7"/>')
    if marches:
        # Une volée droite sur toute la largeur de la ruelle jusqu'à un palier assez bas, puis l'escalier
        # tourne à droite : on voit la volée suivante de profil, qui monte vers la droite derrière la librairie.
        n, yP2 = 8, yG - 58
        for k in range(n):
            ya = yG - k * (yG - yP2) / n; yb = yG - (k + 1) * (yG - yP2) / n
            hm = (ya - yb) * .68
            s.append(f'<polygon points="{L - 2},{ya:.1f} {R + 2},{ya:.1f} {R + 2},{ya - hm:.1f} {L - 2},{ya - hm:.1f}" fill="#9C8A72" stroke="#5E4E40" stroke-width=".6"/>')
            s.append(f'<polygon points="{L - 2},{ya - hm:.1f} {R + 2},{ya - hm:.1f} {R + 2},{yb:.1f} {L - 2},{yb:.1f}" fill="#E0D0B0" stroke="#5E4E40" stroke-width=".6"/>')
            s.append(f'<path d="M{L - 2} {ya - hm:.1f} H{R + 2}" stroke="#F4EAD4" stroke-width=".8" opacity=".8"/>')
        # palier sur toute la largeur
        s.append(f'<polygon points="{L - 2},{yP2} {R + 2},{yP2} {R + 2},{yP2 - 10} {L - 2},{yP2 - 10}" fill="#D8C8A8" stroke="#5E4E40" stroke-width=".6"/>')
        # volée suivante, de profil : elle part vers la droite et passe derrière la maison d'angle
        w, h, m = (R - L + 6) / 5.5, 7.5, 7
        pts = [(L - 2, yP2 - 10)]
        for i in range(m):
            x = L - 2 + i * w; y = yP2 - 10 - (i + 1) * h
            pts += [(x, y), (x + w, y)]
        pts += [(R + 60, pts[-1][1]), (R + 60, yP2 - 10)]
        s.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#A8957A" stroke="#5E4E40" stroke-width=".8"/>')
        for i in range(m):   # dessus des marches, vus en fuite, et joints des pierres du limon
            x = L - 2 + i * w; y = yP2 - 10 - (i + 1) * h
            s.append(f'<polygon points="{x:.1f},{y:.1f} {x + w:.1f},{y:.1f} {x + w + 3:.1f},{y - 2.5:.1f} {x + 3:.1f},{y - 2.5:.1f}" fill="#E0D0B0" stroke="#5E4E40" stroke-width=".5"/>')
            s.append(f'<path d="M{x:.1f} {y:.1f} V{yP2 - 10:.1f}" stroke="#7E6A52" stroke-width=".6" opacity=".7"/>')
        s.append(f'<polygon points="{L - 2},{yP2 - 10} {R + 60},{yP2 - 10} {R + 60},{yP2 - 4} {L - 2},{yP2 - 4}" fill="#000" opacity=".15"/>')
        # rampe en fer forgé : le long du mur, puis le long de la volée qui tourne
        rp = [(L + 3, yG - 22), (L + 3, yP2 - 30)] + [(L - 2 + i * w + w * .5, yP2 - 10 - (i + 1) * h - 20) for i in range(0, m, 2)]
        s.append('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in rp) + '" fill="none" stroke="#2A2A3A" stroke-width="1.8"/>')
        for x, y in rp[1:]:
            s.append(f'<path d="M{x:.1f} {y:.1f} V{y + 18:.1f}" stroke="#2A2A3A" stroke-width="1.1"/>')
        s.append(buis(R - 6, yP2 - 10, .26))
    else:
        # la rue continue (mêmes pavés) puis tourne à droite derrière la maison de droite
        sol = f'{L},{yG + 2} {R + 80},{yG + 2} {R + 80},{yP - 10} {L + 12},{yP - 10} {L + 4},{yP + 2}'
        s.append(f'<clipPath id="{uid}-sol"><polygon points="{sol}"/></clipPath>')
        s.append(f'<g clip-path="url(#{uid}-sol)">{paves_realistes(yP - 12, yG + 4, lambda y: L - 4, lambda y: R + 80, 11)}</g>')
        s.append(f'<path d="M{L + 4} {yP + 2} Q{L + 8} {yP - 9} {L + 26} {yP - 10} H{R + 80}" fill="none" stroke="#D8C8A8" stroke-width="1.6"/>')
        # décor : une porte en arc avec sa marche, une petite fenêtre à barreaux, une jardinière, une plaque de rue
        dx, dy = L + 13, yP - 10
        s.append(f'<rect x="{dx - 2}" y="{dy - 2}" width="17" height="3" fill="#C9B48E" stroke="#5E4E40" stroke-width=".5"/>')
        s.append(f'<path d="M{dx} {dy - 2} V{dy - 22} Q{dx + 6.5} {dy - 31} {dx + 13} {dy - 22} V{dy - 2}Z" fill="#D8C8A8" stroke="{ENCRE}" stroke-width=".7"/>')
        s.append(f'<path d="M{dx + 1.5} {dy - 2} V{dy - 21} Q{dx + 6.5} {dy - 28} {dx + 11.5} {dy - 21} V{dy - 2}Z" fill="#3B6FB5" stroke="{ENCRE}" stroke-width=".6"/>')
        s.append(f'<path d="M{dx + 6.5} {dy - 26} V{dy - 2} M{dx + 1.5} {dy - 12} H{dx + 11.5}" stroke="#2A4A80" stroke-width=".6"/><circle cx="{dx + 9.5}" cy="{dy - 11}" r=".9" fill="#E6B85C"/>')
        s.append(f'<rect x="{dx + 2}" y="{dy - 27}" width="9" height="3.5" rx="1.5" fill="#FFD98A"/>')
        s.append(f'<rect x="{L + 2}" y="{yP - 48}" width="8" height="10" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".6"/><path d="M{L + 4.7} {yP - 48} V{yP - 38} M{L + 7.3} {yP - 48} V{yP - 38}" stroke="#2A2A3A" stroke-width=".8"/>')
        s.append(f'<rect x="{R - 10}" y="{yP - 62}" width="12" height="14" fill="#FFD98A" stroke="{ENCRE}" stroke-width=".6"/>'
                 f'<rect x="{R - 16}" y="{yP - 62}" width="5" height="14" fill="{VOLET}" stroke="{ENCRE}" stroke-width=".5"/>'
                 f'<rect x="{R - 11}" y="{yP - 48}" width="14" height="4" fill="#8A5A3A" stroke="{ENCRE}" stroke-width=".5"/>'
                 + ''.join(f'<circle cx="{R - 9 + i * 3}" cy="{yP - 49}" r="1.6" fill="{c}"/>' for i, c in enumerate(("#E58CA0", "#FFFFFF", "#F4D58A", "#E58CA0"))))
        s.append(f'<rect x="{R - 30}" y="{yP - 34}" width="14" height="6" rx="1" fill="#26335E" stroke="#FFF8EF" stroke-width=".6"/>')
        s.append(buis(R - 2, yP - 8, .28))
    if lierre:
        import random
        rnd = random.Random(3)
        s.append(f'<path d="M{L + 2} {yG} Q{L + 7} {yG - 120} {L + 3} {yT + 40}" fill="none" stroke="#2E5A3A" stroke-width="1.4"/>')
        for k in range(24):
            x = L + 1 + rnd.uniform(-1, 7); y = yT + 40 + (yG - yT - 50) * rnd.random()
            s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3.5" fill="{rnd.choice(("#3E7C59", "#4E9A6C", "#2E6A48"))}" stroke="{ENCRE}" stroke-width=".5"/>')
    # un peu plus sombre vers le haut et le fond
    s.append(f'<rect x="{L - 30}" y="{yT}" width="{R - L + 90}" height="{yG - yT}" fill="url(#{uid}-o)"/>')
    return ''.join(s)


def ruelle_svg():
    """Une petite place de village en pierre : la librairie de Célestine dans la maison d'angle au fond,
    la brocante à gauche, le magasin de tissus du Tapissier à droite."""
    G = Mur((-30, 30), (94, 118), (-30, 676), (94, 472))            # maison de gauche (vue moins de biais)
    D = Mur((296, 118), (420, 30), (296, 472), (420, 676))            # maison de droite
    F = Mur((132, 134), (258, 134), (132, 466), (258, 466))           # maison d'angle du fond
    G_rdc, G_haut = G.sous(0, .56, 1, 1), G.sous(0, 0, 1, .56)
    D_rdc, D_haut = D.sous(0, .56, 1, 1), D.sous(0, 0, 1, .56)
    F_rdc, F_haut = F.sous(0, .55, 1, 1), F.sous(0, 0, 1, .55)
    bro = G_rdc.sous(.05, .05, .95, 1)
    tap = D_rdc.sous(.05, .05, .95, 1)
    cel = F_rdc.sous(.03, .06, .97, 1)

    ruelle_g = passage_tournant(94, 132, 118, 472, marches=True)
    ruelle_d = passage_tournant(258, 296, 118, 472, marches=False, lierre=True)
    murs = (G.rect(0, 0, 1, 1, f'fill="{PIERRE_OMBRE}" {T2}') + pierres(G, 22)
            + D.rect(0, 0, 1, 1, f'fill="{PIERRE_OMBRE}" {T2}') + pierres(D, 22, 1)
            + F.rect(0, 0, 1, 1, f'fill="{PIERRE}" {T2}') + pierres(F, 20))
    # chaînages d'angle (grosses pierres claires) et soubassements
    for m, u0, u1 in ((G, .94, 1), (D, 0, .06), (F, 0, .05), (F, .95, 1)):
        for k in range(14):
            v0 = k / 14
            du = (u1 - u0) * (1.4 if k % 2 else 1)
            a, b2 = (u0, u0 + du) if u0 == 0 or (m is F and u0 == 0) else (u1 - du, u1)
            murs += m.rect(a, v0 + .004, b2, v0 + 1 / 14 - .004, 'fill="#CDBA98" stroke="#8A7458" stroke-width=".8"')
    murs += ''.join(m.rect(-.01, v, 1.01, v + .014, 'fill="#D8C8A8" stroke="#6E5A44" stroke-width=".8"') for m in (G, D) for v in (.28, .54))
    murs += ''.join(F.rect(-.02, v, 1.02, v + .016, 'fill="#D8C8A8" stroke="#6E5A44" stroke-width=".8"') for v in (.27, .54))
    # gouttière et descente d'eau
    murs += '<path d="M253 138 V466" stroke="#5A5A64" stroke-width="3.4"/><path d="M254 138 V466" stroke="#8A8A94" stroke-width="1"/>'
    fen = (fenetre(G_haut.sous(0, .05, 1, .46), .24, .2, .4, .86, balcon=True) + fenetre(G_haut.sous(0, .05, 1, .46), .68, .2, .8, .86)
           + fenetre(G_haut.sous(0, .52, 1, .95), .24, .16, .4, .84, fleurs=True) + fenetre(G_haut.sous(0, .52, 1, .95), .68, .16, .8, .84)
           + fenetre(D_haut.sous(0, .05, 1, .46), .2, .2, .32, .86) + fenetre(D_haut.sous(0, .05, 1, .46), .6, .2, .76, .86, balcon=True)
           + fenetre(D_haut.sous(0, .52, 1, .95), .2, .16, .32, .84) + fenetre(D_haut.sous(0, .52, 1, .95), .6, .16, .76, .84, fleurs=True)
           + fenetre(F_haut.sous(0, .03, 1, .47), .42, .16, .58, .88)
           + fenetre(F_haut.sous(0, .52, 1, .97), .42, .14, .58, .82, balcon=True))
    toit = (f'<polygon points="120,138 142,78 248,78 270,138" fill="#8A4A3A" {T2}/>'
            + ''.join(f'<path d="M{120 + k*2.75:.1f} {138 - k*7.5:.1f} H{270 - k*2.75:.1f}" stroke="#6E3A2E" stroke-width="1.2"/>' for k in range(1, 8))
            + ''.join(f'<path d="M{142 + k*10.6:.1f} 78 L{120 + k*15:.1f} 138" stroke="#6E3A2E" stroke-width=".7" opacity=".6"/>' for k in range(11))
            + f'<rect x="222" y="40" width="16" height="50" fill="#B9A383" {T}/><rect x="219" y="36" width="22" height="7" fill="#9C8668" {T}/>'
            + f'<polygon points="178,98 178,64 195,48 212,64 212,98" fill="#D8C8A8" {T}/>'
            + f'<polygon points="173,66 195,44 217,66 212,68 195,51 178,68" fill="#8A4A3A" {T}/>'
            + f'<rect x="185" y="66" width="20" height="27" fill="#FFD98A" {T}/><path d="M195 66 V93 M185 79 H205" stroke="{ENCRE}" stroke-width="1"/>'
            + f'<polygon points="-30,30 94,118 100,106 -30,8" fill="#6E3A2E" {T}/><polygon points="420,30 296,118 290,106 420,8" fill="#6E3A2E" {T}/>'
            + ''.join(f'<path d="M{-30 + k*14.8:.1f} {30 + k*10.4 - 22:.1f} l6 13" stroke="#5A2E24" stroke-width="1"/>' for k in range(10))
            + ''.join(f'<path d="M{420 - k*14.8:.1f} {30 + k*10.4 - 22:.1f} l-6 13" stroke="#5A2E24" stroke-width="1"/>' for k in range(10)))
    # la rue : trottoirs dallés, bordures, pavés
    def xg(y):  # bord gauche de la chaussée (entre la bordure du trottoir et la rue)
        return 14 + (112 - 14) * (676 - y) / (676 - 470) if y <= 676 else 14 - (y - 676) * .48
    def xd(y):
        return 390 - xg(y)
    rue_pts = f'-60,720 -30,676 94,472 296,472 420,676 450,720'
    chaussee = f'{xg(720):.0f},720 {xg(470):.0f},470 {xd(470):.0f},470 {xd(720):.0f},720'
    rue = (f'<polygon points="{rue_pts}" fill="#A8977E"/>'
           + f'<clipPath id="ru-rue"><polygon points="{chaussee}"/></clipPath>'
           + f'<g clip-path="url(#ru-rue)">{paves_realistes(470, 720, xg, xd)}</g>'
           + f'<clipPath id="ru-entree"><polygon points="256,470 298,470 {xd(500):.1f},500 {xd(500) - 34:.1f},500"/></clipPath>'
           + f'<g clip-path="url(#ru-entree)">{paves_realistes(468, 504, lambda y: 240, lambda y: 320, 11)}</g>'
           + f'<path d="M{xg(720):.1f} 720 L{xg(470):.1f} 470 M{xd(720):.1f} 720 L{xd(500):.1f} 500 Q{xd(486) + 6:.1f} 484 298 472" fill="none" stroke="#D8C8A8" stroke-width="3"/>'
           + f'<path d="M{xg(720)+3:.1f} 720 L{xg(470)+1:.1f} 470 M{xd(720)-3:.1f} 720 L{xd(500)-2:.1f} 500" stroke="#5E5046" stroke-width="1.6"/>'
           + ''.join(f'<path d="M{-30 + 130 * t:.1f} {676 - 206 * t:.1f} L{xg(676 - 206 * t):.1f} {676 - 206 * t:.1f}" stroke="#8A7A66" stroke-width="1"/>' for t in (.15, .32, .48, .62, .74, .84, .92))
           + ''.join(f'<path d="M{420 - 130 * t:.1f} {676 - 206 * t:.1f} L{xd(676 - 206 * t):.1f} {676 - 206 * t:.1f}" stroke="#8A7A66" stroke-width="1"/>' for t in (.15, .32, .48, .62, .74, .84, .92))
           + '<rect x="186" y="640" width="24" height="9" rx="1" fill="#3A2A2E" opacity=".8"/><path d="M190 641 V648 M195 641 V648 M200 641 V648 M205 641 V648" stroke="#6E6070" stroke-width="1"/>'
           + '<polygon points="-30,676 94,472 94,478 -30,690" fill="#000" opacity=".25"/><polygon points="420,676 296,472 296,478 420,690" fill="#000" opacity=".25"/>'
           + '<rect x="132" y="464" width="126" height="6" fill="#000" opacity=".25"/>'
           + '<ellipse cx="195" cy="520" rx="130" ry="40" fill="url(#ru-halo-sol)"/>')
    nuit = '<rect x="-60" y="-60" width="520" height="800" fill="url(#ru-nuit)" style="mix-blend-mode:multiply"/>'
    ciel = ('<rect x="-300" y="-400" width="1000" height="900" fill="url(#ru-ciel)"/>'
            + ''.join(f'<circle cx="{(i * 73) % 390}" cy="{-30 + (i * 37) % 110}" r="{1 + i % 2 * .6}" fill="#FFF8EF"/>' for i in range(22))
            + '<circle cx="320" cy="44" r="15" fill="#FFF8EF"/><circle cx="327" cy="38" r="13" fill="#20142E"/>')
    lumieres = (lanterne(*G.p(.5, .5), .85) + lanterne(*D.p(.5, .5), .85))
    deco = (buis(140, 484, .5) + buis(250, 484, .5) + pot(26, 690, 1.5) + pot(364, 690, 1.5, ('#B58AD6', '#FFFFFF', '#E58CA0'))
            + pot(96, 506, .9, ('#F4D58A', '#E58CA0', '#FFFFFF')) + pot(296, 506, .9)
            + chat(*[a + b for a, b in zip(F_haut.sous(0, .52, 1, .97).p(.62, .86), (0, -2))], .8)
            + f'<path d="M318 628 h52 M322 628 v20 M366 628 v20 M318 614 h52" stroke="#2A2A3A" stroke-width="3"/><rect x="316" y="617" width="56" height="9" fill="#8A5A3A" {T}/>')
    pastille_cel = (f'<g transform="translate(240 322) rotate(10)"><rect x="-26" y="-9" width="52" height="17" rx="4" fill="#C0394F" {T}/>'
                    f'<text x="0" y="3.5" text-anchor="middle" class="ens-pastille">Nouveau</text></g>')
    pastille_tap = f'<circle cx="{D_rdc.p(.9, .05)[0]:.1f}" cy="{D_rdc.p(.9, .05)[1]:.1f}" r="10" fill="#C0394F" {T}/><text x="{D_rdc.p(.9, .05)[0]:.1f}" y="{D_rdc.p(.9, .05)[1] + 4:.1f}" text-anchor="middle" class="ens-pastille" style="font-size:11px">2</text>'
    def boutique(cle, nom, sous, dessin, plus=''):
        return (f'<a class="place-stand" href="#vue-{cle}" data-ouvrir="vue-{cle}" role="button" aria-label="Entrer : {nom}, {sous}">'
                f'{dessin}{plus}</a>')
    return f"""<svg class="place ruelle-dessin" viewBox="0 0 390 704" preserveAspectRatio="xMidYMax slice" aria-labelledby="v-t">
  <defs>
    <linearGradient id="ru-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140A26"/><stop offset="1" stop-color="#2A1B3D"/></linearGradient>
    <radialGradient id="ru-nuit" cx=".5" cy=".64" r=".75"><stop offset="0" stop-color="#F0E4EE"/><stop offset=".5" stop-color="#A894BC"/><stop offset="1" stop-color="#4A3A6A"/></radialGradient>
    <linearGradient id="ru-vitrine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7B0"/><stop offset="1" stop-color="#E9B26A"/></linearGradient>
    <radialGradient id="ru-halo"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".6"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
    <radialGradient id="ru-halo-sol"><stop offset="0" stop-color="#FFD76A" stop-opacity=".3"/><stop offset="1" stop-color="#FFD76A" stop-opacity="0"/></radialGradient>
  </defs>
  {ciel}
  {ruelle_g}{ruelle_d}
  {murs}
  {fen}
  {toit}
  {rue}
  {nuit}
  {boutique('celestine', 'La Boutique de Célestine', 'livres du jour', devanture_ancienne(cel, '#3E6A4A', '#2A4A34', '#7FA07A', 'Célestine', 'livres du jour', vitrine_livres), pastille_cel)}
  {boutique('brocanteur', 'Le Brocanteur', 'dénicher un objet', devanture_ancienne(bro, '#2F5A7A', '#1E3E58', '#6E9AB8', 'Le Brocanteur', 'dénicher un objet', vitrine_brocante, 'gauche'))}
  {boutique('tapissier', 'Le Tapissier', 'tissus et motifs', devanture_ancienne(tap, '#8E2E3A', '#5E1E28', '#C8707A', 'Le Tapissier', 'tissus et motifs', vitrine_tissus, 'droite'), pastille_tap)}
  {deco}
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
    defs = ('<defs><linearGradient id="ru-vitrine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7B0"/><stop offset="1" stop-color="#E9B26A"/></linearGradient>'
            '<style>.ens-nom{font:700 20px Cinzel,serif;fill:#FFD76A}.ens-vitre{font:italic 700 15px "Cormorant Garamond",serif;fill:#E6B85C}</style></defs>')
    for nom, args in (('devanture-celestine.svg', ('#3E6A4A', '#2A4A34', '#7FA07A', 'Célestine', 'livres du jour', vitrine_livres, 'droite')),
                      ('devanture-brocanteur.svg', ('#2F5A7A', '#1E3E58', '#6E9AB8', 'Le Brocanteur', 'dénicher un objet', vitrine_brocante, 'gauche')),
                      ('devanture-tapissier.svg', ('#8E2E3A', '#5E1E28', '#C8707A', 'Le Tapissier', 'tissus et motifs', vitrine_tissus, 'droite'))):
        svg_seul(nom, 308, 248, defs + devanture_ancienne(Mur((4, 4), (304, 4), (4, 244), (304, 244)), *args))
    def sans_classe(s):
        return s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    svg_seul('celestine.svg', 200, 390, sans_classe(celestine_svg(True)))
    svg_seul('brocanteur.svg', 200, 390, sans_classe(brocanteur_svg(True)))
    for c1, c2, n, nv in LIVRES:
        svg_seul(f'livre-{n.lower().replace(" ", "-").replace("é", "e").replace("è", "e")}.svg', 100, 132, sans_classe(livre_ferme(c1, c2, n, nv)).replace('<foreignObject', '<!--').replace('</foreignObject>', '-->'))
    svg_seul('livre-ouvert.svg', 360, 230, f'''<path d="M10 20 Q100 4 180 20 Q260 4 350 20 V214 Q260 198 180 214 Q100 198 10 214Z" fill="#8A4A2A" {T2}/>
<path d="M18 22 Q100 10 180 26 V206 Q100 192 18 206Z" fill="#FFF8EF" {T}/><path d="M342 22 Q260 10 180 26 V206 Q260 192 342 206Z" fill="#FFF8EF" {T}/>
<path d="M180 26 V206" stroke="#C9B89A" stroke-width="3"/>''')
