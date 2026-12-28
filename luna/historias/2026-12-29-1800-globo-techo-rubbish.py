"""29 dic · RUBBISH NARRADA de la abuela: «El globo de techo». 15,2 s, gag a los 0,5 s (modelo: «El moño cohete»).
La abuela sopla un globito y el globo se hincha de golpe y se la lleva al techo; su nieta le tira un tenedor, el globo explota y la abuela cae;
remate: la nieta sopla un globito chiquitito y sale disparada como un cohete a través del techo, que queda con un agujero.
Fotograma 0 = primer plano de la abuela con las mejillas hinchadas justo antes del gag; el último plano repite el encuadre.
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2026-12-29-1800-globo-techo-rubbish.py [stills t... | hoja | final]
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
spec = importlib.util.spec_from_file_location('gall', os.path.join(HERE, '..', 'pilotos', '2026-12-26-piloto-narrado-galletas-abuela.py'))
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
spec2 = importlib.util.spec_from_file_location('rub', os.path.join(HERE, '..', 'pilotos', '2026-12-26-piloto-rubbish-mono-abuela.py'))
RB = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(RB)
track, spline, eio, eout, ein, eback = G.track, G.spline, G.eio, G.eout, G.ein, G.eback
face_at, walker, world_to_local = G.face_at, G.walker, G.world_to_local
INK, fill, rrect = G.INK, G.fill, G.rrect
styled2, burst, speed_lines, arc_path, head_world, puff = RB.styled2, RB.burst, RB.speed_lines, RB.arc_path, RB.head_world, RB.puff

DUR = 15.2
NAME = '2026-12-29-1800-globo-techo-rubbish'

LINES = [
    (1.15, 3.05, 'Soplé un globito de nada.'),
    (3.50, 5.75, 'Mi nieta, con un tenedor.'),
    (6.35, 7.75, 'Y pum. Al suelo.'),
    (9.20, 11.00, 'Ella, uno chiquitito.'),
    (12.00, 14.40, 'Ahora tengo claraboya.'),
]

S_AB, S_NI = 1.6, 1.8
GX = 470
XN0 = 860
C_Y = 24            # línea del techo
R_BIG, GAP = 200, 40
HAND_Y0 = 783       # mano levantada de la abuela en reposo (suelo): cabeza 909 - radio 96 - 30
RISE_MAX = HAND_Y0 - GAP - 2 * R_BIG - C_Y     # 319: justo hasta que el globo toca el techo
RED = '#ff3b5c'
HOLE_X = 905

X_NI = [(2.3, 1500), (3.9, XN0), (15.2, XN0)]

def rise_ab(t):
    return track(t, [(0, 0), (0.5, 0), (1.75, RISE_MAX, ein), (1.9, RISE_MAX), (6.15, RISE_MAX), (6.62, 0, ein), (15.2, 0)])
def rise_ni(t):
    return track(t, [(0, 0), (8.95, 0), (9.62, 960, ein), (9.95, 1750, eio), (15.2, 1750)])

def balloon(ctx, x, y, rx, ry, col=RED):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    ctx.move_to(-9, ry + 12); ctx.line_to(0, ry - 3); ctx.line_to(9, ry + 12); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve()
    ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    ctx.save(); ctx.translate(-rx * 0.38, -ry * 0.42); ctx.rotate(-0.5); ctx.scale(rx * 0.16, ry * 0.26); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.restore()

def fork(ctx, x, y, rot, size=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(size, size)
    for col, w in ((INK, 14), ('#d9dee6', 8)):
        limb(ctx, [(0, 52), (0, -8)], w, col)
        for dx in (-13, 0, 13): limb(ctx, [(dx, -8), (dx, -44)], w * 0.62, col)
        limb(ctx, [(-13, -8), (13, -8)], w * 0.8, col)
    ctx.restore()

def ballistic(t, t0, p0, v0, g, yf):
    """Posición de un objeto que cae desde p0 con velocidad v0 hasta el suelo yf (se queda ahí)."""
    dt = max(0.0, t - t0); vy = v0[1]
    land = (-vy + math.sqrt(max(0.0, vy * vy - 2 * g * (p0[1] - yf)))) / g
    d = min(dt, land)
    return (p0[0] + v0[0] * d, min(yf, p0[1] + vy * d + 0.5 * g * d * d)), dt >= land

SCRAPS = [(-1.0 + i * 0.33, -260 - (i % 3) * 90, i * 1.7) for i in range(7)]
CHUNKS = [(HOLE_X - 120 + i * 30, 90 + (i % 3) * 60, (i * 53 % 200) - 100, 9 + (i % 4) * 4, i * 1.3) for i in range(8)]

def rag(ctx, x, y, a=1.0, sq=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, sq)
    ctx.move_to(-24, 0); ctx.curve_to(-18, -20, -4, -8, 2, -22); ctx.curve_to(8, -8, 20, -16, 26, 0); ctx.curve_to(10, 10, -10, 10, -24, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(RED, a)); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INK, a)); ctx.stroke(); ctx.restore()

def ceiling(ctx, t):
    ctx.rectangle(-800, -900, 2900, 900 + C_Y - 24 - 40 + 40); ctx.set_source_rgba(*hexc('#2b2236')); ctx.fill()     # ático oscuro
    # molduras del techo (con agujero desde 9,55 s)
    hole = t >= 9.55
    ctx.rectangle(-800, -40, 2900, 64); fill(ctx, '#f1e6d2')
    ctx.rectangle(-800, 16, 2900, 8); fill(ctx, '#c9b79a')
    for x in range(-760, 2000, 90): limb(ctx, [(x, -34), (x, 12)], 3, '#e0d2b9')
    if hole:
        k = clamp((t - 9.55) / 0.12)
        ctx.move_to(HOLE_X - 150 * k, 24)
        pts = [(-140, 6), (-120, -30), (-70, -42), (-30, -38), (20, -44), (80, -40), (130, -28), (150, 8), (110, 26)]
        ctx.move_to(HOLE_X + pts[0][0] * k, pts[0][1])
        for px, py in pts[1:]: ctx.line_to(HOLE_X + px * k, py)
        ctx.close_path(); ctx.set_source_rgba(*hexc('#2b2236')); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
        for i in range(7):   # dientes de escayola alrededor del agujero
            a = math.pi * (0.1 + i * 0.13); px = HOLE_X + math.cos(a) * 150 * k * 0.95; py = 24 + 2
            ctx.move_to(px - 12, py - 4); ctx.line_to(px, py + 18 + (i % 3) * 5); ctx.line_to(px + 12, py - 4); ctx.close_path(); fill(ctx, '#f1e6d2')
    # lámpara
    limb(ctx, [(300, 24), (300, 70)], 5, INK); ctx.move_to(240, 120); ctx.line_to(360, 120); ctx.line_to(330, 70); ctx.line_to(270, 70); ctx.close_path()
    fill(ctx, '#ffd66b'); circle(ctx, 300, 136, 44, hexc('#fff3c4', 0.35))

CAM = [(0.0, (3.1, 470, 960)), (0.45, (3.25, 470, 955)), (0.95, (2.2, 520, 780)), (1.9, (1.2, 560, 540)), (3.0, (1.2, 640, 540)),
       (4.6, (1.2, 660, 560)), (5.95, (1.25, 660, 640)), (6.7, (1.45, 640, 960)), (7.8, (1.6, 700, 1010)), (8.8, (1.7, 740, 1010)),
       (9.3, (1.25, 760, 640)), (9.9, (1.2, 780, 470)), (10.6, (1.35, 700, 700)), (11.8, (1.9, 540, 900)), (12.9, (2.9, 478, 950)),
       (13.3, (3.1, 470, 960)), (15.2, (3.1, 470, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((0.5, 16), (6.15, 14), (9.55, 14)):
        if t0 <= t < t0 + 0.45: sh += amp * (1 - (t - t0) / 0.45) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.2, 'sad'), (3.5, 'wow'), (5.6, 'strain'), (6.7, 'sad'), (7.6, 'determined'), (9.5, 'wow'), (11.3, 'sad'), (12.6, 'smile')]
F_NI = [(0, 'smile'), (3.9, 'determined'), (6.0, 'wow'), (6.8, 'happy'), (7.6, 'strain'), (8.9, 'happy')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    ceiling(ctx, t)
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    rise = rise_ab(t)
    crouch = track(t, [(0, 0), (6.6, 0), (6.7, 0.35, eout), (7.5, 0, eio), (15.2, 0)])
    fa, bl = face_at(t, F_AB)
    PA = dict(kind='abuela', x=GX, y=FLOOR - rise, s=S_AB, crouch=max(0, crouch + breath), face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, dangle=(t * 6 if 0.9 < t < 6.65 else 0),
              look=track(t, [(0, 0), (3.4, 0), (3.8, 0.9), (15.2, 0.9)]), sweat=t + 0.3 if 2.4 < t < 5.5 else 0)
    (hx, hy), hr = head_world(PA)
    cheek = track(t, [(0, 0.25), (0.46, 1.0, ein), (0.5, 0)])
    sway = math.sin(t * 2.2) * 8 if 1.9 < t < 6.15 else 0
    up = (GX + 155 + sway, HAND_Y0 - rise)
    mouth_hand = (hx + hr + 40, hy + 30)
    hand_r = track(t, [(0, mouth_hand), (0.42, mouth_hand), (0.62, up, eback), (6.7, up), (7.1, (GX + 110, 1180), eio), (7.6, (GX + 100, 1262)), (15.2, (GX + 100, 1262))])
    rest_l = (GX - 100, 1262 - rise)
    side = (hx - hr - 42, hy + 12)
    hand_l = track(t, [(0, rest_l), (9.5, rest_l), (9.9, side, eback), (11.4, side), (11.9, rest_l)]) if t > 9.4 else rest_l
    PA['hL'] = world_to_local(PA, hand_l); PA['hR'] = world_to_local(PA, hand_r)
    s = S_AB
    def ab_front(cx_):
        RB.bun(cx_, hx, hy - hr - 16 * s, 28 * s)
        if t >= 10.55:   # un trozo de escayola cae sobre el moño y se queda
            k = ein((t - 10.55) / 0.4); ty = lerp(C_Y + 20, hy - hr - 16 * s - 28 * s - 14, k); tr = 24 * s
            cx_.save(); cx_.translate(hx + 6, ty); cx_.rotate(0.3 * k)
            cx_.move_to(-tr, 4); cx_.line_to(-tr * 0.35, -tr * 0.8); cx_.line_to(tr * 0.9, -tr * 0.5); cx_.line_to(tr, tr * 0.5); cx_.line_to(-tr * 0.3, tr * 0.6); cx_.close_path()
            cx_.set_source_rgba(*hexc('#f1e6d2')); cx_.fill(); cx_.restore()
        if cheek > 0:   # mejillas hinchadas antes del gag
            for sx in (-1, 1):
                circle(cx_, hx + sx * hr * 0.8, hy + hr * 0.34, hr * (0.2 + 0.14 * cheek), hexc('#f3c6a5'))
    styled2(ctx, PA, z, front=ab_front)
    # globo: pequeño en su mano antes del gag, gigante después; al llegar al techo se aplasta
    handp = hand_r
    r = lerp(34, R_BIG, ease((t - 0.5) / 0.45)) if t >= 0.5 else 34
    if t < 6.15:
        press = seg(t, 1.8, 2.05)
        ry = r * (1 - 0.05 * press); rx = r * (1 + 0.04 * press)
        by = handp[1] - GAP - r
        if press > 0: by = C_Y + ry if r >= R_BIG - 0.1 else by
        string_to = (handp[0] + 8, by + ry + 8)
        limb(ctx, [handp, string_to], 4, '#6b4b3a')
        wob = math.sin(t * 3) * 0.04 if t > 2 else 0
        balloon(ctx, handp[0] + 8, by, rx, ry)
        if 0.5 <= t < 1.0: puff(ctx, handp[0], handp[1] - 30, t, 0.5, 60)
        if 0.6 < t < 1.8:
            speed_lines(ctx, GX, FLOOR - rise + 20, 0, -1, n=5, L=110)
        if 1.8 <= t < 2.3:   # polvo del techo al chocar
            for i in range(5):
                q = (t - 1.8) / 0.5; circle(ctx, GX + 80 + i * 55, C_Y + 14 + q * 90 * (1 + i % 2), 7 * (1 - q) + 2, hexc('#f1e6d2', 1 - q))
    else:   # el globo ha explotado: jirón en el hilo y restos
        if t < 7.0:
            hp = handp; limb(ctx, [hp, (hp[0] + 6, hp[1] - 42)], 4, '#6b4b3a'); rag(ctx, hp[0] + 6, hp[1] - 48)
        elif t < 7.5:
            k = (t - 7.0) / 0.5; p = (GX + 100 + 50 * k, lerp(handp[1] - 20, FLOOR - 14, ein(k))); rag(ctx, p[0], p[1], sq=lerp(1, 0.4, k))
        else:
            rag(ctx, GX + 150, FLOOR - 14, sq=0.4)
    # ---------- nieta ----------
    if 2.2 < t < 9.97:
        XN, ph, amp = walker(t, X_NI)
        rn = rise_ni(t)
        crouchN = track(t, [(0, 0), (5.3, 0), (5.7, 0.12, eio), (5.85, 0, ein), (8.8, 0), (8.93, 0.25, eout), (9.0, 0)])
        liftN = track(t, [(0, 0), (5.84, 0), (6.0, 30, eout), (6.3, 0, ein), (15.2, 0)])
        fn, bln = face_at(t, F_NI)
        PN = dict(kind='nieta', x=XN, y=FLOOR - rn, s=S_NI, walk=ph if rn < 1 else None, walk_amp=amp, crouch=crouchN + breath, lift=liftN, face=fn,
                  blink=bln or blinkat(t, 2.9, 0.4), colors={'hair_style': 'plain'}, rel=False, dangle=(t * 8 if rn > 5 else 0),
                  look=track(t, [(0, -0.8), (15.2, -0.8)]))
        (nx, ny), nr = head_world(PN)
        restNL = (XN - 72, 1255 - rn)
        rest_r = (XN + 72, 1255 - rn)
        wind = (XN + 100, 1075 - rn)
        hold = (XN + 100, 1125 - rn)
        pocket = (XN + 62, 1330)
        mouth_side = (nx + nr + 34, ny + 40)
        hand_n = track(t, [(0, rest_r), (5.3, rest_r), (5.7, wind, eio), (5.86, (XN + 78, 1115), ein), (6.2, rest_r, eio), (7.0, rest_r), (7.2, pocket, eio),
                           (7.5, mouth_side, eio), (8.85, mouth_side), (8.98, hold), (15.2, hold)])
        PN['hL'] = world_to_local(PN, restNL); PN['hR'] = world_to_local(PN, hand_n)
        sN = S_NI
        tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
        blow = seg(t, 7.6, 8.8) - seg(t, 8.9, 9.0)
        def ni_behind(cx_):
            for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
        def ni_front(cx_):
            if blow > 0:
                for sx in (-1, 1): circle(cx_, nx + sx * nr * 0.8, ny + nr * 0.3, nr * (0.16 + 0.12 * blow), hexc('#f6cfb2'))
        styled2(ctx, PN, z, behind=ni_behind, front=ni_front)
        # tenedor en la mano hasta el lanzamiento
        if t < 5.86:
            fork(ctx, hand_n[0], hand_n[1] - 30, 0.2 * math.sin(t * 2), 1.0)
        # globito chiquitito: aparece con un «pop» al sacarlo del bolsillo, crece al soplar y la levanta
        if 7.28 <= t < 9.97:
            q = clamp((t - 7.28) / 0.16)
            rb = (14 + 24 * blow) * ease(q)
            bpos = (hand_n[0] + (6 if t < 8.9 else 0), hand_n[1] - 8 - rb - (30 if t >= 8.98 else 6))
            if t >= 8.98: limb(ctx, [hand_n, (bpos[0], bpos[1] + rb)], 3, '#6b4b3a')
            balloon(ctx, bpos[0], bpos[1], rb, rb * 1.08, col='#ffc93c')
            if 7.28 <= t < 7.7: puff(ctx, hand_n[0], hand_n[1], t, 7.28, 30)
        if 9.0 <= t < 9.7: speed_lines(ctx, nx, ny + 260, 0, -1, n=5, L=140)
    # tenedor volando y cayendo al suelo
    if 5.86 <= t:
        XN = XN0; rn = 0
        if t < 6.15:
            k = (t - 5.86) / 0.29; p = arc_path(k, (XN + 78, 1115), (790, 330), 90); fork(ctx, p[0], p[1], -t * 20, 1.0)
            speed_lines(ctx, p[0], p[1], -0.1, -1, n=3, L=60)
        else:
            p, landed = ballistic(t, 6.15, (790, 330), (60, -120), 2600, FLOOR - 12)
            fork(ctx, p[0], p[1], -t * 20 if not landed else 1.35, 1.0)
    # pop del globo: estallido y restos de goma
    if 6.15 <= t:
        burst(ctx, 790, 330, t, 6.15, 190)
        for i, (vx, vy, ph0) in enumerate(SCRAPS):
            p, landed = ballistic(t, 6.15, (633 + (i - 3) * 22, 300 + (i % 3) * 30), (vx * 260, vy + 120), 2200, FLOOR - 8 - (i % 3) * 5)
            ctx.save(); ctx.translate(*p); ctx.rotate(ph0 + (0 if landed else t * 6)); ctx.move_to(-15, -10); ctx.line_to(15, -8); ctx.line_to(0, 14); ctx.close_path()
            ctx.set_source_rgba(*hexc(RED)); ctx.fill_preserve(); ctx.set_line_width(3.5); ctx.set_source_rgba(*hexc(INK)); ctx.stroke(); ctx.restore()
    # agujero del techo: estallido, polvo y trozos de escayola
    if t >= 9.55:
        burst(ctx, HOLE_X + 60, 50, t, 9.55, 110); puff(ctx, HOLE_X - 40, 70, t, 9.55, 80); puff(ctx, HOLE_X + 50, 70, t, 9.6, 70)
        for i, (x0, vy0, vx, rr, ph0) in enumerate(CHUNKS):
            p, landed = ballistic(t, 9.55 + i * 0.03, (x0, 40), (vx, vy0), 2600, FLOOR - 10 - rr)
            ctx.save(); ctx.translate(*p); ctx.rotate(ph0 + (0 if landed else t * 5))
            ctx.move_to(-rr, 0); ctx.line_to(-rr * 0.3, -rr); ctx.line_to(rr, -rr * 0.4); ctx.line_to(rr * 0.8, rr * 0.7); ctx.line_to(-rr * 0.4, rr * 0.9); ctx.close_path()
            fill_col = hexc('#f1e6d2'); ctx.set_source_rgba(*fill_col); ctx.fill_preserve(); ctx.set_line_width(3.5); ctx.set_source_rgba(*hexc(INK)); ctx.stroke(); ctx.restore()
    if 10.6 < t < 14.0:   # polvillo flotando
        for i in range(9):
            q = ((t - 10.6) * 0.18 + i / 9) % 1.0
            circle(ctx, HOLE_X - 200 + i * 55 + math.sin(t * 1.5 + i) * 14, 40 + q * 900, 5, (1, 0.97, 0.9, 0.5 * (1 - q)))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=47)
    s.song(mood='playful', chords='pop', bpm=124, t0=0.0, dur=DUR, gain=0.75)
    env = np.ones(s.N); sr = s.SR; low = 10 ** (-8 / 20)
    for t0, t1, _ in LINES:
        a, b = int((t0 - 0.15) * sr), min(s.N, int((t1 + 0.15) * sr)); ramp = int(0.15 * sr)
        seg_ = np.full(b - a, low); seg_[:ramp] = np.linspace(1, low, ramp); seg_[-ramp:] = np.linspace(low, 1, ramp)
        env[a:b] = np.minimum(env[a:b], seg_)
    s.L *= env; s.R *= env
    for name, tt, g in (('swoosh', 0.45, 0.1), ('pop', 0.5, 0.18), ('swoosh', 0.9, 0.08), ('thud', 1.85, 0.2), ('pop', 6.15, 0.2), ('thud', 6.6, 0.2),
                        ('pop', 7.28, 0.15), ('thud', 10.95, 0.12), ('swoosh', 8.95, 0.1), ('thud', 9.55, 0.22), ('pop', 9.6, 0.15), ('chime', 12.0, 0.15)):
        s.sfx(name, tt, g)
    for k in range(4): s.sfx('step', 2.45 + k * 0.38, 0.08)
    s.save(path)

def write_script(base):
    what = ['la abuela, con el globo ya enorme sobre ella, está pegada al techo colgando de la mano (el gag es a 0,5 s: se le hincha el globo de golpe y sube)',
            'la nieta entra con un tenedor en la mano y mira hacia arriba; se prepara para lanzarlo',
            'el tenedor revienta el globo (6,15 s) y la abuela cae al suelo (6,6 s) con un jirón de globo en la mano',
            'la nieta saca un globito amarillo del bolsillo, lo sopla (8,9 s) y sale disparada hacia arriba como un cohete; atraviesa el techo (9,55 s)',
            'primer plano final de la abuela, con el techo roto y polvo cayendo, sonriendo de lado']
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write('RUBBISH NARRADA · «El globo de techo» · abuela en primera persona · 15,2 s · 1080x1920 · 30 fps\n')
        f.write('El vídeo va SIN voz y SIN subtítulos: la voz la pone Jandrito con estos tiempos.\n\n')
        f.write('TONO DE VOZ (Jandrito): abuela pícara y seca, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa.\n')
        f.write('SIN VOZ antes de 1,15 s: el gag (globo gigante que la sube al techo, a 0,5 s) va solo con el sonido.\n')
        f.write('Empieza cada frase en su segundo (±0,1 s) y acaba ANTES del «fin» (nunca después). Sin voz entre frases.\n\n')
        f.write('FRASES (inicio – fin · texto · qué se ve)\n')
        for (t0, t1, txt), w in zip(LINES, what): f.write(f'{t0:5.2f} – {t1:5.2f} s · {txt}\n                 ({w})\n')
        f.write('\nMÚSICA: playful/pop 124 bpm, baja 8 dB en cada frase. Efectos: globo 0,45-0,9 (swoosh+pop), choque con el techo 1,85, pop del globo 6,15,\n')
        f.write('aterrizaje 6,6, pop del globito 7,28, despegue 8,95, estallido del techo 9,55-9,6, chime 12,0, pasos 2,45-3,6.\n')
        f.write('GAG: segundo 0,5 (el globo se hincha de golpe y la sube). REMATE: segundo 8,95-9,55 (la nieta sale disparada por el techo). PORTADA: segundo 1,0.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/gl', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        contact_sheet(frame, DUR, '/tmp/hoja_gl.jpg', n=n, cols=6 if n > 12 else 4)
    else:
        write_script(base); audio('/tmp/gl.wav'); render(frame, base + '.mp4', DUR, wav='/tmp/gl.wav')
        import subprocess
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.mp4', '-i', '/tmp/gl.wav', '-map', '0:v', '-map', '1:a', '-af',
                        'volume=4.8dB,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=44100', '-c:v', 'copy', '-c:a', 'aac',
                        '-b:a', '192k', '-shortest', '/tmp/gl_mix.mp4'], check=True); os.replace('/tmp/gl_mix.mp4', base + '.mp4')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 1.0, base + '_portada.jpg')
