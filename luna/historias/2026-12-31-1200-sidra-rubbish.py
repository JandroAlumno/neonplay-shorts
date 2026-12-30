"""31 dic · RUBBISH NARRADA de la abuela: «La sidra». 15,4 s, gag a los 0,5 s.
La abuela descorcha una botella de sidra: el corcho sale disparado (reloj, armario), el chorro la lanza hacia atrás patinando por la espuma y su nieta, al entrar, resbala
y se estrella contra ella. REMATE tonto: el corcho, clavado en el armario, se desclava a los 9 s y cae justo en la botella. Fotograma 0 = primer plano de la abuela con los mofletes
hinchados empujando el corcho; el último plano repite el encuadre.
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2026-12-31-1200-sidra-rubbish.py [stills t... | hoja | final]
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
spec = importlib.util.spec_from_file_location('gall', os.path.join(HERE, '..', 'pilotos', '2026-12-26-piloto-narrado-galletas-abuela.py'))
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
spec2 = importlib.util.spec_from_file_location('rub', os.path.join(HERE, '..', 'pilotos', '2026-12-26-piloto-rubbish-mono-abuela.py'))
RB = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(RB)
track, spline, eio, eout, ein, eback = G.track, G.spline, G.eio, G.eout, G.ein, G.eback
face_at, walker, world_to_local = G.face_at, G.walker, G.world_to_local
INK, fill = G.INK, G.fill
styled2, burst, speed_lines, arc_path, head_world, puff = RB.styled2, RB.burst, RB.speed_lines, RB.arc_path, RB.head_world, RB.puff

def cheek_ball(ctx, x, y, r, sx, col):
    circle(ctx, x, y, r, hexc(col))
    ctx.arc(x, y, r, -0.9 if sx > 0 else math.pi - 0.2 - 0.0, 0.9 if sx > 0 else math.pi + 0.9 + 0.2) if False else None
    a0, a1 = (-1.0, 1.0) if sx > 0 else (math.pi - 1.0, math.pi + 1.0)
    ctx.arc(x, y, r, a0, a1); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#b9805c', 0.8)); ctx.stroke()


DUR = 15.4
NAME = '2026-12-31-1200-sidra-rubbish'
LINES = [
    (1.15, 2.75, 'Abrí la sidra. Error.'),
    (3.25, 4.75, 'Salí disparada.'),
    (5.35, 7.10, 'Mi nieta vino a ayudar.'),
    (7.60, 9.00, 'El corcho, arriba.'),
    (10.30, 11.95, 'Cayó en la botella.'),
    (12.90, 14.30, 'Feliz Nochevieja.'),
]
S_AB, S_NI = 1.6, 1.8
GX, GX1 = 470, 140
T_POP, T_CLOCK, T_CAB, T_SLIP, T_CRASH, T_FALL, T_LAND = 0.5, 1.0, 1.5, 3.4, 4.5, 9.0, 9.8
CLOCK, CABT = (1030, 300), (130, 430)

def eb(t): return t

def cork(ctx, x, y, rot=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-16, -22); ctx.line_to(16, -22); ctx.line_to(12, 22); ctx.line_to(-12, 22); ctx.close_path()
    ctx.set_source_rgba(*hexc('#d6a566')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    for dx, dy in ((-5, -8), (5, 6), (-3, 10)): circle(ctx, dx, dy, 2.5, hexc('#a97a40'))
    ctx.restore()

def bottle(ctx, hand, uncorked, t):
    ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(0.35)
    ctx.move_to(-17, -150); ctx.line_to(17, -150); ctx.line_to(17, -90); ctx.curve_to(17, -72, 40, -70, 40, -40); ctx.line_to(40, 190)
    ctx.curve_to(40, 206, 36, 210, 20, 210); ctx.line_to(-20, 210); ctx.curve_to(-36, 210, -40, 206, -40, 190); ctx.line_to(-40, -40)
    ctx.curve_to(-40, -70, -17, -72, -17, -90); ctx.close_path()
    ctx.set_source_rgba(*hexc('#7fb36a')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    rr_ = (-30, 40, 60, 90)
    ctx.rectangle(*rr_); ctx.set_source_rgba(*hexc('#fff6df')); ctx.fill()
    star(ctx, 0, 85, 16, hexc('#e8455f'))
    limb(ctx, [(-26, -40), (-26, 160)], 4, '#c9efb8')
    ctx.rectangle(-18, -154, 36, 14); ctx.set_source_rgba(*hexc('#d4a63a')); ctx.fill()
    ctx.restore()

def foam(ctx, t):
    k = seg(t, 0.6, 3.2)
    if k <= 0: return
    xs = [150 + i * 70 for i in range(16)]
    for i, x in enumerate(xs):
        reach = k * 1100 + 100
        if x > reach: continue
        r = (34 + (i * 37 % 28)) * (0.4 + 0.6 * k)
        circle(ctx, x, FLOOR - 6 - (i % 3) * 5, r, (1, 1, 1, 0.92)); circle(ctx, x - 6, FLOOR - 14 - (i % 3) * 5 - r * 0.35, r * 0.6, (0.9, 0.97, 1.0, 0.9))

def ballistic(t, t0, p0, v0, g, yf):
    dt = max(0.0, t - t0); vy = v0[1]
    land = (-vy + math.sqrt(max(0.0, vy * vy - 2 * g * (p0[1] - yf)))) / g
    d = min(dt, land)
    return (p0[0] + v0[0] * d, min(yf, p0[1] + vy * d + 0.5 * g * d * d)), dt >= land

CAM = [(0.0, (3.1, 470, 960)), (0.45, (3.25, 470, 955)), (0.9, (1.3, 620, 760)), (1.8, (1.2, 500, 790)), (3.0, (1.3, 400, 880)),
       (4.3, (1.55, 340, 990)), (5.2, (2.0, 290, 1000)), (6.9, (2.0, 290, 1005)), (7.6, (1.1, 260, 780)), (9.0, (1.1, 260, 780)), (9.9, (2.3, 200, 960)),
       (10.8, (2.1, 260, 970)), (12.4, (2.6, 460, 960)), (13.3, (3.1, 470, 960)), (15.4, (3.1, 470, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((T_POP, 16), (T_CAB, 9), (T_CRASH, 14), (T_LAND, 6)):
        if t0 <= t < t0 + 0.4: sh += amp * (1 - (t - t0) / 0.4) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.7, 'sad'), (4.5, 'wow'), (5.1, 'sad'), (7.3, 'determined'), (9.0, 'wow'), (9.95, 'happy'), (12.6, 'determined'), (13.7, 'strain')]
F_NI = [(0, 'smile'), (3.4, 'wow'), (4.7, 'sad'), (7.0, 'determined')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    if t >= T_CLOCK:   # el reloj se agrieta
        for a in (-0.4, 1.3, 2.6):
            limb(ctx, [(CLOCK[0], CLOCK[1]), (CLOCK[0] + math.cos(a) * 30, CLOCK[1] + math.sin(a) * 30), (CLOCK[0] + math.cos(a + 0.4) * 52, CLOCK[1] + math.sin(a + 0.4) * 52)], 4, INK)
    foam(ctx, t)
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    XA = track(t, [(0, GX), (T_POP + 0.08, GX), (2.7, GX1, eout), (10.3, GX1), (12.6, GX)])
    walking = 10.3 < t < 12.6
    fa, bl = face_at(t, F_AB)
    cheek = track(t, [(0, 1.0), (0.46, 1.0, ein), (0.5, 0), (12.9, 0), (13.5, 1.0, eout), (15.4, 1.0)])
    PA = dict(kind='abuela', x=XA, s=S_AB, crouch=max(0, breath + (0.1 if T_POP < t < 2.7 else 0)), face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, look=track(t, [(0, 0.5), (4.3, 0.5), (4.7, -0.6), (9.0, -0.6), (10.3, 0.5), (15.4, 0.5)]),
              sweat=t + 0.3 if 2.4 < t < 6.5 else (t if t < 0.5 else 0), walk=(t * 8 if walking else None))
    (hx, hy), hr = head_world(PA)
    hand_r = (hx + 88, hy + 200)   # asa de la botella (dibujo)
    PA['hR'] = world_to_local(PA, (hx + 66, hy + 305)); PA['hL'] = world_to_local(PA, (hx + 2, hy + 335))   # manos detrás de la botella, brazos casi rectos
    s = S_AB
    uncork = t >= T_POP
    nk = (hand_r[0] + 150 * math.sin(0.35), hand_r[1] - 150 * math.cos(0.35))
    def ab_front(cx_):
        RB.bun(cx_, hx, hy - hr - 16 * s, 28 * s)
        bottle(cx_, hand_r, uncork, t)
        if cheek > 0:
            for sx in (-1, 1): cheek_ball(cx_, hx + sx * hr * 0.8, hy + hr * 0.34, hr * (0.2 + 0.14 * cheek), sx, '#f3c6a5')
        if t < T_POP:   # el corcho asoma y tiembla
            ex = 22 * seg(t, 0.0, 0.48); cork(cx_, nk[0] + ex * math.sin(0.35) + math.sin(t * 90) * 2, nk[1] - ex * math.cos(0.35) - 10, 0.35)
        elif T_LAND <= t < T_LAND + 0.3 or t >= T_LAND + 0.3:
            if t >= T_LAND: cork(cx_, nk[0] + 4 * math.sin(0.35), nk[1] - 10 + (5 * (1 - seg(t, T_LAND, T_LAND + 0.25))), 0.35)
        if T_POP <= t < 6.0:  # espuma en el cuello de la botella
            circle(cx_, nk[0], nk[1] - 8, 20 * (1 - 0.5 * seg(t, 3, 6)), (1, 1, 1, 0.95))
    styled2(ctx, PA, z, front=ab_front)
    if T_POP <= t < 3.0:   # chorro de sidra desde el cuello
        for i in range(16):
            q = ((t * 1.8) + i / 16) % 1.0
            ang = -1.15 + (i % 5) * 0.12 - 0.35 * (i % 2)
            vx, vy = math.sin(0.35 + (i % 4) * 0.1) * 420, -math.cos(0.35) * 640
            px, py = nk[0] + vx * q * 0.7, nk[1] + vy * q * 0.7 + 0.5 * 1700 * (q * 0.7) ** 2
            circle(ctx, px, py, 11 * (1 - q * 0.5), (1, 1, 1, 0.9 * (1 - seg(t, 2.4, 3.0)))) if True else None
    if T_POP <= t < 1.4:
        speed_lines(ctx, hx - hr * 0.9, hy + hr * 2.4, -1, 0, n=3, L=70)
    if T_POP <= t < T_POP + 0.45: puff(ctx, nk[0], nk[1], t, T_POP, 40)
    # ---------- nieta ----------
    XN = track(t, [(0, 1700), (2.5, 1700), (3.4, 950, eio), (T_CRASH, 490, ein), (T_CRASH + 0.35, 470, eout), (6.6, 470), (8.4, 1750, eio), (15.4, 1750)])
    sliding = T_SLIP < t < T_CRASH
    crouchN = track(t, [(0, 0), (T_SLIP, 0), (T_SLIP + 0.15, 0.55, eout), (T_CRASH, 0.55), (T_CRASH + 0.2, 0.45), (6.0, 0.45), (6.5, 0, eio), (15.4, 0)])
    fn, bln = face_at(t, F_NI)
    PN = dict(kind='nieta', x=XN, s=S_NI, walk=(t * 9 if (2.5 < t < T_SLIP or 6.6 < t < 8.4) else None), crouch=crouchN + breath, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
              colors={'hair_style': 'plain'}, rel=False, look=-0.8, y=FLOOR + (10 * seg(t, T_SLIP, T_SLIP + 0.15) if t < 6.4 else 0))
    (nx, ny), nr = head_world(PN)
    up = (XN - 60, ny - nr * 1.0) if sliding else (XN - 70, 1255)
    PN['hL'] = world_to_local(PN, (XN - 80, ny - nr * 0.8) if sliding else (XN - 72, 1255)); PN['hR'] = world_to_local(PN, (XN + 80, ny - nr * 0.8) if sliding else (XN + 72, 1255))
    sN = S_NI
    tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
    def ni_behind(cx_):
        for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
    if t > 2.4 and XN < 1600: styled2(ctx, PN, z, behind=ni_behind)
    if sliding: speed_lines(ctx, nx + nr * 1.5, ny + nr * 1.6, 1, 0, n=3, L=100)
    if T_CRASH <= t < 6.4:   # estrellitas sobre las dos cabezas
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, nx + math.cos(a) * nr * 0.9, ny - nr - 16 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, 5.6, 6.4)))
    burst(ctx, CLOCK[0], CLOCK[1] + 90, t, T_CLOCK, 80)
    burst(ctx, CABT[0], CABT[1], t, T_CAB, 80)
    burst(ctx, (XA + XN) / 2 + 30, FLOOR - 120, t, T_CRASH, 70)
    # ---------- el corcho: reloj → armario (clavado) → cae en la botella ----------
    S0 = (nk[0], nk[1]) if t < T_POP + 0.02 else None
    if T_POP <= t < T_CLOCK:
        k = (t - T_POP) / (T_CLOCK - T_POP); p0 = (nk[0] + 14, nk[1] - 18)
        pp = (lerp(p0[0], CLOCK[0], k), lerp(p0[1], CLOCK[1], k)); speed_lines(ctx, pp[0], pp[1], 1, -0.3, n=3, L=60) if t > 0.7 else None
        cork(ctx, pp[0], pp[1], t * 20)
    elif T_CLOCK <= t < T_CAB:
        pp = arc_path((t - T_CLOCK) / (T_CAB - T_CLOCK), CLOCK, CABT, 120); cork(ctx, pp[0], pp[1], t * 20)
    elif T_CAB <= t < T_FALL:
        cork(ctx, CABT[0], CABT[1], 0.4)
        if t < T_CAB + 0.6:
            for i in range(3): star(ctx, CABT[0] + math.cos(i * 2.1 + t * 6) * 36, CABT[1] - 40 + math.sin(i * 2.1 + t * 6) * 16, 11, hexc('#ffd84d', 1 - seg(t, T_CAB + 0.3, T_CAB + 0.6)))
    elif T_FALL <= t < T_LAND:
        k = (t - T_FALL) / (T_LAND - T_FALL); tgt = (nk[0] + 4 * math.sin(0.35), nk[1] - 10)
        cork(ctx, lerp(CABT[0], tgt[0], k), lerp(CABT[1], tgt[1], k * k), 0.4 - 0.4 * k)
    if T_LAND <= t < T_LAND + 0.6:
        for i in range(5): star(ctx, nk[0] + math.cos(i * 1.26) * 70 * seg(t, T_LAND, T_LAND + 0.3), nk[1] + math.sin(i * 1.26) * 60 * seg(t, T_LAND, T_LAND + 0.3), 11, hexc('#ffd84d', 1 - seg(t, T_LAND + 0.3, T_LAND + 0.6)))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=61)
    s.song(mood='playful', chords='pop', bpm=124, t0=0.0, dur=DUR, gain=0.75)
    voz.duck(s, [(a, b) for a, b, _ in LINES])
    for name, tt, g in (('swoosh', 0.45, 0.07), ('pop', T_POP, 0.12), ('pop', T_CLOCK, 0.12), ('thud', T_CAB, 0.14), ('swoosh', 0.7, 0.08), ('sparkle', 2.7, 0.08),
                        ('swoosh', T_SLIP, 0.1), ('thud', T_CRASH, 0.12), ('sparkle', 4.6, 0.1), ('pop', T_FALL, 0.12), ('swoosh', T_FALL + 0.1, 0.06), ('pop', T_LAND, 0.16),
                        ('chime', T_LAND + 0.05, 0.16), ('chime', 13.0, 0.13)):
        s.sfx(name, tt, g)
    for k in range(5): s.sfx('step', 10.5 + k * 0.4, 0.07)
    s.save(path)

LINES6 = [(a, b, 'ABUELA', txt, vis, to) for (a, b, txt), vis, to in zip(LINES, [
    'cae el corcho disparado (golpe visual a 0,5 s): el corcho sale disparado, golpea el reloj (1,0 s) y se clava en el armario (1,5 s); el chorro de sidra la lanza hacia atrás por la espuma',
    'la abuela patina hacia atrás por la espuma del suelo, con la botella chorreando, hasta pararse bajo el armario',
    'la nieta entra, resbala en la espuma, se desliza sentada y se estrella contra la abuela (4,5 s): estrellitas sobre las dos',
    'la cámara sube al armario: el corcho sigue clavado arriba; abajo, las dos mareadas',
    'a 9,0 s el corcho se desclava, cae y entra justo en el cuello de la botella (9,8 s) con destello; la abuela, boquiabierta y luego feliz',
    'primer plano final (mismo encuadre que el fotograma 0): mofletes hinchados otra vez empujando el corcho de la botella'],
    ['seca, resignada', 'seca, rápida', 'pícara, bajando la voz', 'seca, incrédula', 'seca, como sorprendida de su propia suerte', 'pícara, brindando con una sonrisa'])]

def write_script(base):
    voz.guion(base, 'RUBBISH NARRADA · «La sidra» · la ABUELA cuenta en primera persona', DUR, LINES6,
              {'ABUELA': 'voz de CHICA, seca y pícara, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa'},
              'SIN VOZ antes de 1,15 s: el gag (corcho disparado a 0,5 s, rebote en el reloj y el armario) va solo con el sonido.\n'
              'MÚSICA: playful/pop 124 bpm, baja 8 dB en cada frase. Efectos: swoosh+pop del gag 0,45-0,5, golpe en el reloj 1,0 y en el armario 1,5, patinada 0,7, resbalón 3,4,\n'
              'choque 4,5, corcho que cae 9,0, plop en la botella 9,8 (pop+chime), chime 13,0, pasos 10,5-12,5.',
              'GAG: segundo 0,5 (el corcho sale disparado). REMATE: segundos 9,0-9,8 (el corcho cae justo en la botella). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/w/si', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        contact_sheet(frame, DUR, '/tmp/w/hoja_si.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/si')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
