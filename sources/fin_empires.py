"""Illustration de fin du quiz (défaite) : l'aigle, l'ours et le dragon, hilares,
se partagent le globe au-dessus de la dernière cocarde brisée. Style affiche ancienne, gravure sur bois."""
import math

PAPIER, PAPIER2, INK, ROUGE, ROUGE2, BLEU, OR, CREME = (
    "#efe3c4", "#e2cd98", "#1e1b18", "#b8292b", "#9f2224", "#1f3a6b", "#c99a2e", "#f7f3e8")
W, H, SOL = 800, 560, 482


def f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def pts(p):
    return " ".join(f"{f(x)},{f(y)}" for x, y in p)


def rot(p, a, o=(0, 0)):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [(o[0] + x * c - y * s, o[1] + x * s + y * c) for x, y in p]


def place(p, dx, dy, k=1.0, a=0.0, flip=False):
    q = [(-x if flip else x, y) for x, y in p]
    q = rot(q, a)
    return [(dx + x * k, dy + y * k) for x, y in q]


def catmull(points, n=12):
    out = []
    P = [points[0]] + points + [points[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    out.append(points[-1])
    return out


# ───────────────────────── fond ─────────────────────────
def fond():
    cx, cy, n, r = 400, 405, 36, 900
    rays = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n
        rays.append(f'<polygon points="{cx},{cy} {f(cx + r * math.cos(a0))},{f(cy + r * math.sin(a0))} '
                    f'{f(cx + r * math.cos(a1))},{f(cy + r * math.sin(a1))}" fill="{PAPIER2}"/>')
    soleil = (f'<circle cx="400" cy="205" r="178" fill="{ROUGE}"/>'
              f'<circle cx="400" cy="205" r="178" fill="url(#trame)" opacity=".55"/>'
              f'<circle cx="400" cy="205" r="190" fill="none" stroke="{INK}" stroke-width="3"/>'
              f'<circle cx="400" cy="205" r="198" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    return f'<rect width="{W}" height="{H}" fill="{PAPIER}"/><g>{"".join(rays)}</g>{soleil}'


# ───────────────────────── globe ─────────────────────────
def globe():
    cx, cy, r = 400, 400, 112
    g = [f'<clipPath id="cg"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{OR}"/>',
         f'<g clip-path="url(#cg)" fill="none" stroke="{INK}" stroke-width="2.2" opacity=".85">']
    for k in (0.3, 0.62, 0.88):
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{f(r * k)}" ry="{r}"/>')
    g.append(f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}"/>')
    for k in (-0.66, -0.33, 0, 0.33, 0.66):
        y = cy + k * r
        g.append(f'<line x1="{cx - r}" y1="{f(y)}" x2="{cx + r}" y2="{f(y)}"/>')
    g.append('</g>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ombre-globe)"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="5"/>')
    return "".join(g)


# ───────────────────────── aigle ─────────────────────────
def plume(pivot, ang, L, w, d0=18):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    def P(t, s):
        return (pivot[0] + ux * L * t + px * w * s, pivot[1] + uy * L * t + py * w * s)
    p = [P(d0 / L, -0.5), P(0.55, -0.55), P(0.86, -0.38), P(1, 0), P(0.86, 0.38), P(0.55, 0.55), P(d0 / L, 0.5)]
    return p


def aile(cote):
    """cote = -1 gauche, +1 droite."""
    sx = 400 + cote * 30
    pivot = (sx, 176)
    out = []
    # angles pour l'aile gauche (vers le haut puis vers l'extérieur), miroir à droite
    specs = [(-96, 124, 25), (-108, 142, 26), (-121, 152, 27), (-134, 154, 27), (-147, 148, 27),
             (-160, 136, 26), (-173, 120, 25), (-186, 102, 24), (-199, 84, 23)]
    feathers = []
    for ang, L, w in specs:
        a = ang if cote < 0 else -180 - ang
        feathers.append(plume(pivot, a, L, w))
    for p in reversed(feathers):  # de l'extérieur vers l'intérieur : liserés crème
        out.append(f'<polygon points="{pts(p)}" fill="{INK}" stroke="{CREME}" stroke-width="2.6" stroke-linejoin="round"/>')
    # couvertures : masse sombre sur les bases + écailles crème
    cov = []
    for ang, L, w in specs:
        a = ang if cote < 0 else -180 - ang
        r = math.radians(a)
        cov.append((pivot[0] + math.cos(r) * L * 0.5, pivot[1] + math.sin(r) * L * 0.5))
    poly = [pivot] + cov
    out.append(f'<polygon points="{pts(poly)}" fill="{INK}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    for i, (ang, L, w) in enumerate(specs[1:-1]):
        a = ang if cote < 0 else -180 - ang
        r = math.radians(a)
        for t in (0.26, 0.4):
            x, y = pivot[0] + math.cos(r) * L * t, pivot[1] + math.sin(r) * L * t
            out.append(f'<path d="M{f(x - 6)},{f(y + 2)} q6,6 12,0" fill="none" stroke="{CREME}" stroke-width="2" stroke-linecap="round"/>')
    return "".join(out)


def aigle():
    g = [aile(-1), aile(1)]
    # queue
    for ang in (66, 78, 90, 102, 114):
        g.append(f'<polygon points="{pts(plume((400, 262), ang, 74, 22, 8))}" fill="{INK}" stroke="{CREME}" stroke-width="2.4" stroke-linejoin="round"/>')
    # pattes et serres sur le globe
    for s in (-1, 1):
        x0 = 400 + s * 16
        g.append(f'<path d="M{x0},262 L{x0 + s * 10},292" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>')
        for k in (-1, 0, 1):
            g.append(f'<path d="M{x0 + s * 10},292 q{s * 10 + k * 7},2 {s * 12 + k * 9},14" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    # corps
    g.append(f'<ellipse cx="400" cy="214" rx="40" ry="66" fill="{INK}"/>')
    for y in (190, 212, 234, 254):
        for dx in (-16, 0, 16):
            g.append(f'<path d="M{400 + dx - 7},{y} q7,7 14,0" fill="none" stroke="{CREME}" stroke-width="2" stroke-linecap="round"/>')
    # cou
    g.append(f'<path d="M400,178 C398,156 392,140 384,124" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    for p in ([(398, 150), (420, 142), (404, 132)], [(374, 150), (356, 146), (372, 136)], [(402, 168), (424, 164), (406, 154)]):
        g.append(f'<polygon points="{pts(p)}" fill="{INK}"/>')
    # tête blanche de profil (vers la gauche), bec doré grand ouvert
    T = lambda p: place(p, 382, 116, 1.5, -4)
    tr = 'translate(382 116) rotate(-4) scale(1.5)'
    # plumes blanches du cou, en pointes sur le noir
    for p in ([(4, 14), (-2, 40), (10, 24)], [(12, 14), (12, 44), (20, 24)], [(20, 10), (28, 38), (28, 16)], [(-6, 16), (-14, 36), (2, 24)]):
        g.append(f'<polygon points="{pts(T(p))}" fill="{CREME}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
    for p in ([(16, -20), (36, -12), (22, -6)], [(20, -4), (40, 4), (22, 8)], [(14, 10), (34, 22), (12, 18)]):
        g.append(f'<polygon points="{pts(T(p))}" fill="{CREME}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
    crane = [(24, 8), (26, -6), (18, -20), (4, -28), (-12, -26), (-22, -18), (-18, 2), (-14, 12), (-4, 22), (10, 24), (20, 16)]
    g.append(f'<polygon points="{pts(T(crane))}" fill="{CREME}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    g.append(f'<polygon points="{pts(T([(-18, 2), (-46, -1), (-56, 4), (-50, 18), (-28, 11)]))}" fill="{ROUGE}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
    g.append(f'<path d="M-22,6 Q-36,8 -46,14" transform="{tr}" fill="none" stroke="#e07a6a" stroke-width="4" stroke-linecap="round"/>')
    haut = [(-20, -18), (-38, -21), (-54, -13), (-63, 2), (-59, 12), (-55, 3), (-44, -1), (-26, -1), (-18, 2)]
    bas = [(-16, 5), (-30, 9), (-46, 16), (-51, 23), (-40, 22), (-24, 16), (-14, 12)]
    for p in (haut, bas):
        g.append(f'<polygon points="{pts(T(p))}" fill="{OR}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    # oeil plissé de rire, sourcil froncé
    g.append(f'<polyline points="{pts(T([(-9, -11), (-2, -16), (5, -11)]))}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    g.append(f'<polyline points="{pts(T([(-18, -19), (-4, -22), (9, -18)]))}" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>')
    return "".join(g)


# ───────────────────────── ours ─────────────────────────
def ours():
    T = lambda p: place(p, 92, 492, 0.98)
    g = []
    # bras arrière, griffes plantées dans le globe
    bras = [(40, -256), (96, -236), (150, -202), (190, -170), (206, -160), (214, -150), (212, -136), (200, -128),
            (178, -136), (140, -160), (92, -190), (44, -212)]
    g.append(f'<polygon points="{pts(T(bras))}" fill="{INK}" stroke="{CREME}" stroke-width="2.6" stroke-linejoin="round"/>')
    for c in ((214, -158), (219, -146), (216, -133)):
        g.append(f'<polygon points="{pts(T([(c[0] - 6, c[1] - 4), (c[0] + 9, c[1] + 1), (c[0] - 5, c[1] + 4)]))}" fill="{CREME}" stroke="{INK}" stroke-width="1.3"/>')
    corps = [(-48, 0), (30, 0), (30, -10), (24, -30), (28, -62), (40, -96), (46, -118), (58, -150), (64, -184), (62, -210),
             (66, -232), (78, -248), (96, -258), (120, -270), (118, -278), (100, -277), (126, -306), (130, -313),
             (122, -322), (100, -326), (86, -334), (78, -344), (77, -356), (68, -365), (57, -361), (55, -348),
             (44, -338), (28, -320), (8, -302), (-12, -288), (-30, -258), (-46, -212), (-58, -162), (-66, -122),
             (-74, -100), (-84, -98), (-78, -86), (-74, -60), (-66, -30), (-60, -10)]
    g.append(f'<polygon points="{pts(T(corps))}" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    # gueule grande ouverte : intérieur rouge, langue, crocs
    g.append(f'<polygon points="{pts(T([(98, -276), (121, -276), (127, -300), (125, -305)]))}" fill="{ROUGE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    g.append(f'<polygon points="{pts(T([(104, -278), (118, -277), (114, -284)]))}" fill="#e07a6a"/>')
    for p in ([(114, -277), (118, -283), (120, -276)], [(121, -300), (119, -293), (124, -296)], [(113, -296), (112, -289), (117, -292)]):
        g.append(f'<polygon points="{pts(T(p))}" fill="{CREME}"/>')
    # oeil plissé de rire, oreille, truffe
    g.append(f'<polyline points="{pts(T([(86, -316), (93, -321), (100, -316)]))}" fill="none" stroke="{CREME}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
    g.append(f'<path d="M{pts(T([(62, -352)]))} Q{pts(T([(68, -362)]))} {pts(T([(72, -350)]))}" fill="none" stroke="{CREME}" stroke-width="2.4" stroke-linecap="round"/>')
    g.append(f'<polygon points="{pts(T([(124, -308), (131, -313), (125, -318)]))}" fill="{CREME}"/>')
    # bras avant, lui aussi agrippé au globe
    bras2 = [(26, -232), (84, -200), (140, -150), (186, -116), (202, -108), (210, -98), (206, -84), (192, -80),
             (170, -90), (124, -122), (72, -158), (30, -176)]
    g.append(f'<polygon points="{pts(T(bras2))}" fill="{INK}" stroke="{CREME}" stroke-width="2.6" stroke-linejoin="round"/>')
    for c in ((210, -106), (214, -95), (210, -84)):
        g.append(f'<polygon points="{pts(T([(c[0] - 6, c[1] - 4), (c[0] + 9, c[1] + 1), (c[0] - 5, c[1] + 4)]))}" fill="{CREME}" stroke="{INK}" stroke-width="1.3"/>')
    # traits de gravure : fourrure
    for a, b, c in (((-18, -278), (-28, -266), (-24, -252)), ((-36, -230), (-46, -218), (-42, -204)), ((-50, -180), (-60, -166), (-56, -152)),
                    ((-60, -128), (-68, -116), (-64, -104)), ((2, -292), (-8, -282), (-4, -270)), ((8, -64), (0, -52), (4, -40)),
                    ((-40, -60), (-48, -48), (-44, -36)), ((30, -122), (24, -110), (28, -98)), ((48, -222), (42, -210), (46, -198)),
                    ((40, -318), (30, -306), (34, -294)), ((62, -306), (52, -296), (56, -284))):
        g.append(f'<path d="M{pts(T([a]))} Q{pts(T([b]))} {pts(T([c]))}" fill="none" stroke="{CREME}" stroke-width="2.2" stroke-linecap="round"/>')
    for x in (20, 28, 36):
        g.append(f'<polygon points="{pts(T([(x - 6, -7), (x + 6, -2), (x - 5, 0)]))}" fill="{CREME}" stroke="{INK}" stroke-width="1.2"/>')
    return "".join(g)


# ───────────────────────── dragon ─────────────────────────
def dragon():
    spine = catmull([(880, 472), (770, 478), (650, 470), (560, 446), (520, 392), (532, 334), (586, 304),
                     (652, 306), (704, 316), (738, 286), (728, 250), (708, 238)], 10)
    n = len(spine)
    def largeur(i):
        t = i / (n - 1)
        return 9 + 27 * math.sin(math.pi * min(1.0, t * 1.6) / 2) if t < 0.78 else 36 - (t - 0.78) * 50
    G, D, N = [], [], []
    for i, (x, y) in enumerate(spine):
        a = spine[max(0, i - 1)]; b = spine[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = largeur(i)
        N.append((nx, ny, w))
        G.append((x + nx * w, y + ny * w)); D.append((x - nx * w, y - ny * w))
    g = []
    # crête dorsale dorée (côté extérieur)
    for i in range(3, n - 4, 3):
        x, y = spine[i]; nx, ny, w = N[i]
        a = spine[i - 2]; b = spine[i + 2]
        b1 = (a[0] - nx * N[i - 2][2] * .85, a[1] - ny * N[i - 2][2] * .85)
        b2 = (b[0] - nx * N[i + 2][2] * .85, b[1] - ny * N[i + 2][2] * .85)
        tip = (x - nx * (w + 20) - (b[0] - a[0]) * .45, y - ny * (w + 20) - (b[1] - a[1]) * .45)
        g.append(f'<polygon points="{pts([b1, tip, b2])}" fill="{OR}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')
    g.append(f'<polygon points="{pts(G + D[::-1])}" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    # ventre en plaques dorées
    v1 = [(x + nx * w * .92, y + ny * w * .92) for (x, y), (nx, ny, w) in zip(spine, N)]
    v2 = [(x + nx * w * .38, y + ny * w * .38) for (x, y), (nx, ny, w) in zip(spine, N)]
    g.append(f'<polygon points="{pts(v1 + v2[::-1])}" fill="{OR}"/>')
    for i in range(2, n - 1, 2):
        g.append(f'<line x1="{f(v1[i][0])}" y1="{f(v1[i][1])}" x2="{f(v2[i][0])}" y2="{f(v2[i][1])}" stroke="{INK}" stroke-width="2"/>')
    # écailles du dos : arcs crème
    for i in range(3, n - 3, 3):
        x, y = spine[i]; nx, ny, w = N[i]
        cx, cy = x - nx * w * .35, y - ny * w * .35
        a = spine[i - 1]; b = spine[i + 1]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        r = max(3, w * .22)
        g.append(f'<path d="M{f(-r)},0 Q0,{f(r * 1.1)} {f(r)},0" transform="translate({f(cx)} {f(cy)}) rotate({f(ang + 90)})" fill="none" stroke="{CREME}" stroke-width="2" stroke-linecap="round"/>')
    # patte griffue agrippée au globe
    patte = [(512, 330), (486, 316), (472, 314), (468, 322), (476, 330), (490, 336), (508, 352)]
    g.append(f'<polygon points="{pts(patte)}" fill="{INK}" stroke="{CREME}" stroke-width="2.4" stroke-linejoin="round"/>')
    for c in ((470, 312), (464, 321), (470, 331)):
        g.append(f'<polygon points="{pts([(c[0] + 7, c[1] - 3), (c[0] - 7, c[1] + 1), (c[0] + 6, c[1] + 4)])}" fill="{CREME}" stroke="{INK}" stroke-width="1.3"/>')
    # tête (profil vers la gauche), rejetée en arrière, gueule ouverte
    O, A, K = (708, 244), 24, 1.2
    T = lambda p: place(p, O[0], O[1], K, A)
    tr = f'translate({O[0]} {O[1]}) rotate({A}) scale({K})'
    # moustaches
    for d in ("M-100,-34 C-136,-40 -128,-96 -168,-104", "M-98,-26 C-138,-12 -130,40 -174,44", "M-30,-44 C-20,-90 30,-80 24,-120"):
        g.append(f'<path d="{d}" transform="{tr}" fill="none" stroke="{OR}" stroke-width="3.4" stroke-linecap="round"/>')
    # cornes
    for dy, k in ((0, 1), (10, .85)):
        corne = [(-12, -40 + dy), (14, -66 + dy), (40, -92 * k + dy), (52, -100 * k + dy), (46, -84 * k + dy), (26, -60 + dy), (2, -32 + dy)]
        g.append(f'<polygon points="{pts(T(corne))}" fill="{OR}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')
    # crinière
    for p in ([(2, -26), (40, -42), (16, -8)], [(8, -10), (48, -12), (18, 8)], [(8, 6), (44, 22), (10, 22)], [(-4, 20), (22, 44), (-2, 34)]):
        g.append(f'<polygon points="{pts(T(p))}" fill="{INK}" stroke="{CREME}" stroke-width="1.6" stroke-linejoin="round"/>')
    tete = [(4, -30), (-14, -44), (-30, -48), (-40, -40), (-50, -38), (-72, -40), (-84, -50), (-98, -48), (-105, -36),
            (-100, -26), (-86, -24), (-66, -20), (-46, -14), (-34, -8), (-60, 8), (-84, 20), (-92, 28), (-84, 34),
            (-60, 32), (-40, 30), (-34, 42), (-26, 30), (-16, 44), (-10, 30), (0, 40), (6, 24), (14, 16)]
    g.append(f'<polygon points="{pts(T(tete))}" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    g.append(f'<polygon points="{pts(T([(-34, -8), (-98, -26), (-88, 20)]))}" fill="{ROUGE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    g.append(f'<path d="M-40,-2 Q-66,2 -80,14" transform="{tr}" fill="none" stroke="#e07a6a" stroke-width="5" stroke-linecap="round"/>')
    for x, yh, yb in ((-92, -25, 18), (-78, -23, 11), (-64, -19, 4)):
        g.append(f'<polygon points="{pts(T([(x - 4, yh), (x + 4, yh + 1), (x, yh + 9)]))}" fill="{CREME}"/>')
        g.append(f'<polygon points="{pts(T([(x - 3, yb + 3), (x + 5, yb), (x + 2, yb - 7)]))}" fill="{CREME}"/>')
    g.append(f'<polyline points="{pts(T([(-40, -30), (-33, -36), (-25, -31)]))}" fill="none" stroke="{CREME}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')
    g.append(f'<polygon points="{pts(T([(-46, -40), (-30, -52), (-22, -42)]))}" fill="{OR}" stroke="{INK}" stroke-width="1.5"/>')
    g.append(f'<circle cx="{f(T([(-96, -40)])[0][0])}" cy="{f(T([(-96, -40)])[0][1])}" r="3" fill="{OR}"/>')
    return "".join(g)


# ───────────────────────── cocarde brisée ─────────────────────────
def cocarde_brisee(cx=400, cy=462, r=30):
    disque = (f'<circle r="{r}" fill="{ROUGE}" stroke="{INK}" stroke-width="2.5"/><circle r="{r * .64:.1f}" fill="{CREME}"/>'
              f'<circle r="{r * .32:.1f}" fill="{BLEU}"/>')
    fente = "0,-40 -5,-18 6,-6 -4,6 5,18 -2,40"
    gauche = f"-40,-40 {fente} -40,40"
    droite = f"40,-40 {fente} 40,40"
    return (f'<clipPath id="cocg"><polygon points="{gauche}"/></clipPath><clipPath id="cocd"><polygon points="{droite}"/></clipPath>'
            f'<g transform="translate({cx - 7} {cy + 1}) rotate(-16)"><g clip-path="url(#cocg)">{disque}</g></g>'
            f'<g transform="translate({cx + 8} {cy + 4}) rotate(14)"><g clip-path="url(#cocd)">{disque}</g></g>')


# ───────────────────────── rires et bandeau ─────────────────────────
def rire(x, y, a, txt, taille=38):
    return (f'<text x="{x}" y="{y}" transform="rotate({a} {x} {y})" font-family="\'Alfa Slab One\', Georgia, serif" '
            f'font-size="{taille}" fill="{CREME}" stroke="{INK}" stroke-width="7" paint-order="stroke" '
            f'stroke-linejoin="round" letter-spacing="1">{txt}</text>')


def secousses():
    out = []
    for x, y, a in ((232, 160, -40), (246, 178, -15), (250, 200, 10), (360, 66, -120), (346, 80, -150), (642, 196, -150), (628, 214, -175), (630, 236, 160)):
        out.append(f'<line x1="0" y1="0" x2="16" y2="0" transform="translate({x} {y}) rotate({a})" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(out)


def bandeau():
    return (f'<rect x="0" y="{SOL}" width="{W}" height="{H - SOL}" fill="{INK}"/>'
            f'<line x1="0" y1="{SOL + 7}" x2="{W}" y2="{SOL + 7}" stroke="{OR}" stroke-width="2"/>'
            f'<text x="404" y="{H - 16}" text-anchor="middle" font-family="\'Alfa Slab One\', Georgia, serif" font-size="58" '
            f'letter-spacing="6" fill="{ROUGE}">GAME OVER</text>'
            f'<text x="400" y="{H - 20}" text-anchor="middle" font-family="\'Alfa Slab One\', Georgia, serif" font-size="58" '
            f'letter-spacing="6" fill="{CREME}">GAME OVER</text>')


DEFS = f"""<defs>
<pattern id="trame" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
  <circle cx="4.5" cy="4.5" r="1.7" fill="{ROUGE2}"/></pattern>
<radialGradient id="ombre-globe" cx="35%" cy="30%" r="75%">
  <stop offset="0" stop-color="#fff3c4" stop-opacity=".45"/><stop offset=".55" stop-color="#000" stop-opacity="0"/>
  <stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/>
  <feColorMatrix values="0 0 0 0 .12  0 0 0 0 .10  0 0 0 0 .08  0 0 0 -1.6 1.05"/></filter>
</defs>"""


def svg():
    corps = (fond() + globe() + dragon() + ours() + aigle() + cocarde_brisee()
             + rire(34, 92, -10, "HA ! HA !") + rire(600, 66, 8, "HA ! HA !") + rire(330, 44, -6, "HA !", 30)
             + bandeau())
    return (f'<svg viewBox="0 0 {W} {H}" role="img" class="allegorie" '
            f'aria-label="Game over : un aigle, un ours et un dragon éclatent de rire, agrippés au globe, au-dessus d’une cocarde brisée">'
            f'{DEFS}{corps}<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".5" style="mix-blend-mode:multiply"/>'
            f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="none" stroke="{INK}" stroke-width="2"/></svg>')


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/fin.svg"
    open(out, "w", encoding="utf-8").write(svg())
    print(out)
