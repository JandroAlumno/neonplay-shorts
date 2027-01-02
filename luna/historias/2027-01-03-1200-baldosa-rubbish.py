"""3 ene 12:00 · RUBBISH NARRADA de la abuela: «La baldosa suelta». 15,4 s, gag a los 0,5 s.
La abuela pisa una baldosa suelta: sale un chorro (géiser) de debajo y la lanza al aire, donde se queda flotando con las piernas colgando. Baja y se sienta encima: el chorro se tapona.
REMATE a 7,9 s: su nieta pisa otra baldosa suelta y el chorro la lanza por el tejado (sale por arriba); vuelve a caer a 10,0 s sobre su propio chorro y se queda flotando feliz.
Fotograma 0 = primer plano de la abuela con esfuerzo justo antes del gag; el último plano repite el encuadre (de pie sobre la baldosa, «ni me muevo»).
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2027-01-03-1200-baldosa-rubbish.py [stills t... | hoja | final]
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
track, spline, eio, eout, ein = G.track, G.spline, G.eio, G.eout, G.ein
rrect = G.rrect
face_at, world_to_local = G.face_at, G.world_to_local
INK = G.INK
styled2, speed_lines, arc_path, head_world, puff = RB.styled2, RB.speed_lines, RB.arc_path, RB.head_world, RB.puff

DUR = 15.4
NAME = '2027-01-03-1200-baldosa-rubbish'
LINES = [
    (1.15, 2.85, 'ABUELA', 'Pisé una baldosa suelta.', 'la abuela flota en el aire sobre un chorro de agua que ha salido del suelo (a 0,5 s); la baldosa vuela por el aire', 'seca, como quien da un parte'),
    (3.30, 4.90, 'ABUELA', 'Me subió un chorro.', 'la abuela sigue flotando con las piernas colgando, moviendo los brazos', 'seca, resignada'),
    (5.80, 7.20, 'ABUELA', 'Me senté encima.', 'la abuela ha bajado y está sentada sobre el agujero: el chorro se ha taponado y solo salen hilillos por los lados; su nieta entra por la derecha', 'pícara, orgullosa de su idea'),
    (8.30, 9.80, 'ABUELA', 'Mi nieta, por el tejado.', 'la nieta ha pisado otra baldosa suelta (7,9 s) y el chorro la ha lanzado fuera de cuadro por arriba; la abuela mira hacia arriba', 'seca, de reojo'),
    (10.90, 12.40, 'ABUELA', 'Se quedó flotando.', 'la nieta ha vuelto a caer (10,0 s) sobre su chorro y flota feliz con los brazos en alto', 'pícara, sonriendo'),
    (13.00, 14.60, 'ABUELA', 'Yo, ni me muevo.', 'primer plano final (mismo encuadre que el fotograma 0): la abuela de pie sobre su baldosa, tiesa y con esfuerzo', 'seca, muy en serio'),
]
S_AB, S_NI = 1.6, 1.8
GX, GN = 1130, 1480
T_ER, T_DOWN, T_SIT = 0.5, 4.9, 5.4
T_ER2, T_FALL2 = 7.9, 10.0
H1, H2 = 430.0, 420.0
WATER = '#bfeaff'


def sway1(t): return H1 + 26 * math.sin((t - 1.05) * 3.2)

def lift1(t):
    if t < T_ER: return 0.0
    if t < 1.05: return H1 * eout((t - T_ER) / 0.55)
    if t < T_DOWN: return sway1(t)
    if t < T_SIT: return sway1(T_DOWN) * (1 - ein((t - T_DOWN) / (T_SIT - T_DOWN)))
    return 0.0

def lift2(t):
    if t < T_ER2: return 0.0
    if t < T_ER2 + 0.62: k = (t - T_ER2) / 0.62; return 1800 * k * k
    if t < T_FALL2: return 1800.0
    if t < T_FALL2 + 0.7: k = (t - T_FALL2) / 0.7; return lerp(1800, H2, ein(k))
    q = t - T_FALL2 - 0.7
    return H2 + 70 * math.exp(-q * 4.5) * math.cos(q * 10) + 20 * math.sin(t * 3) * seg(t, T_FALL2 + 1.0, T_FALL2 + 1.8)

def tile(ctx, x, y, rot=0.0, a=1.0, lit=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1, 0.62)
    rrect(ctx, -48, -48, 96, 96, 8); ctx.set_source_rgba(*hexc('#f3e2c0' if lit else '#e3c08c', a)); ctx.fill_preserve()
    ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INK, a)); ctx.stroke(); ctx.restore()

def geyser(ctx, x, top, t, w=120):
    """Columna de agua desde el suelo hasta top (y del mundo), con salpicaduras."""
    base = FLOOR + 24
    if top > base - 30: return
    ctx.save(); ctx.translate(x, base); ctx.scale(1, 0.22); circle(ctx, 0, 0, w * 1.9, hexc(WATER, 0.7)); ctx.restore()
    wob = 6 * math.sin(t * 22)
    ctx.move_to(x - w * 0.5 - wob, base); ctx.line_to(x - w * 0.42 + wob, top); ctx.line_to(x + w * 0.42 - wob, top); ctx.line_to(x + w * 0.5 + wob, base); ctx.close_path()
    ctx.set_source_rgba(*hexc(WATER, 0.92)); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#6fc0ec')); ctx.stroke()
    limb(ctx, [(x - w * 0.18, base - 20), (x - w * 0.14 + wob, top + 20)], 8, '#ffffff')
    for i in range(16):
        ph = (t * 2.3 + i / 16) % 1.0; sg = 1 if i % 2 else -1
        dx = sg * (30 + 120 * ph) * (0.6 + 0.4 * ((i * 7) % 5) / 4); dy = -170 * ph + 330 * ph * ph
        circle(ctx, x + dx, top + 10 + dy, 10 * (1 - 0.3 * ph), hexc(WATER, 1 - 0.5 * ph))

def cork_leaks(ctx, x, t):
    for sg in (-1, 1):
        for i in range(5):
            ph = (t * 2.6 + i / 5) % 1.0
            circle(ctx, x + sg * (60 + 100 * ph), FLOOR + 6 - 120 * ph * (1 - ph) * 4, 8, hexc(WATER, 1 - 0.6 * ph))

CAM = [(0.0, (3.1, GX, 960)), (0.45, (3.25, GX, 955)), (0.85, (1.35, GX + 190, 880)), (2.0, (1.3, GX + 200, 880)), (4.8, (1.3, GX + 210, 890)),
       (5.6, (1.6, GX + 110, 1020)), (7.0, (1.3, GX + 250, 900)), (7.6, (1.25, GX + 330, 860)), (10.2, (1.25, GX + 330, 880)),
       (12.0, (1.4, GX + 250, 930)), (12.6, (2.2, GX + 80, 960)), (13.3, (3.1, GX, 960)), (15.4, (3.1, GX, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((T_ER, 16), (T_SIT, 12), (T_ER2, 10), (T_FALL2 + 0.7, 10)):
        if t0 <= t < t0 + 0.4: sh += amp * (1 - (t - t0) / 0.4) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (4.6, 'wow'), (5.4, 'sad'), (6.2, 'determined'), (7.9, 'wow'), (9.6, 'determined'), (10.5, 'smile'), (12.6, 'determined'), (14.6, 'strain')]
F_NI = [(0, 'smile'), (6.0, 'smile'), (7.6, 'wow'), (10.7, 'happy')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    # baldosas sueltas (antes del gag) y agujeros
    if t < T_ER: tile(ctx, GX, FLOOR + 34, 0.0, lit=True)
    if t < T_ER2: tile(ctx, GN, FLOOR + 34, 0.0, lit=True)
    # baldosa de la abuela: sale disparada a 0,5 s y cae a la derecha
    if t >= T_ER:
        k = (t - T_ER) / 1.3
        if k < 1: p = arc_path(k, (GX + 10, FLOOR + 30), (GX + 420, FLOOR + 36), 900); tile(ctx, p[0], p[1], k * 11)
        else: tile(ctx, GX + 420, FLOOR + 36, 0.0)
    if t >= T_ER2:
        k = (t - T_ER2) / 1.3
        if k < 1: p = arc_path(k, (GN + 10, FLOOR + 30), (GN + 330, FLOOR + 36), 800); tile(ctx, p[0], p[1], -k * 9)
        else: tile(ctx, GN + 330, FLOOR + 36, 0.0)
    # charco
    pw = 330 * seg(t, 0.7, 2.6)
    if pw > 0:
        ctx.save(); ctx.translate(GX + 80, FLOOR + 70); ctx.scale(1, 0.16); circle(ctx, 0, 0, pw, hexc(WATER, 0.55)); ctx.restore()
    # géiser de la abuela (detrás de ella)
    L1 = lift1(t)
    if T_ER <= t < T_SIT: geyser(ctx, GX, FLOOR - L1 - 70, t)
    L2 = lift2(t)
    if t >= T_ER2: geyser(ctx, GN, FLOOR - L2 - 80, t)
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    fa, bl = face_at(t, F_AB)
    sat = T_SIT <= t < 12.5
    up = seg(t, 12.4, 13.0)
    cr = max(0, breath) if t < T_ER else (0.0 if t < T_DOWN else (0.0 if t < T_SIT else (1.0 * (1 - up) + breath if t >= T_SIT else 0.0)))
    PA = dict(kind='abuela', x=GX, y=FLOOR - L1 + (34 * (1 - up) if t >= T_SIT else 0), s=S_AB, crouch=cr, face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, look=0.6 if t < T_ER2 + 1.0 else 0.0, sweat=t + 0.3 if t < 5.4 or t > 12.5 else 0, walk=None)
    if T_ER < t < T_SIT: PA['dangle'] = t * 6
    (hx, hy), hr = head_world(PA)
    flail = t * 7
    if t < T_ER + 0.05 or t > 13.0:
        PA['hR'] = world_to_local(PA, (hx + 175, hy + 300)); PA['hL'] = world_to_local(PA, (hx - 70, hy + 310))
    elif t < T_SIT:
        PA['hL'] = (-(105 + 18 * math.sin(flail)), -372 + 44 * math.sin(flail * 1.3)); PA['hR'] = (105 + 18 * math.sin(flail + 1.5), -372 + 44 * math.sin(flail * 1.3 + 2))
    else:
        PA['hL'] = (-112, -40); PA['hR'] = (112, -40)
    def ab_front(c_): RB.bun(c_, hx, hy - hr - 16 * S_AB, 28 * S_AB)
    styled2(ctx, PA, z, front=ab_front)
    if T_ER <= t < T_ER + 0.5: puff(ctx, GX, FLOOR + 10, t, T_ER, 70)
    if T_ER + 0.05 <= t < 1.05: speed_lines(ctx, GX, FLOOR - L1 - 120, 0, -1, n=5, L=130)
    if T_SIT <= t < T_SIT + 0.8:
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, hx + math.cos(a) * hr * 0.9, hy - hr - 40 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, T_SIT + 0.4, T_SIT + 0.8)))
    if T_SIT <= t < 12.5: cork_leaks(ctx, GX, t)
    # ---------- nieta ----------
    XN = track(t, [(0, 1900), (6.0, 1900), (7.5, GN, eio), (15.4, GN)])
    walkN = 6.0 < t < 7.5
    fn, bln = face_at(t, F_NI)
    PN = dict(kind='nieta', x=XN, y=FLOOR - L2, s=S_NI, walk=(t * 9 if walkN else None), crouch=breath, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
              colors={'hair_style': 'plain'}, rel=False, look=-0.8)
    if t >= T_ER2: PN['dangle'] = t * 6
    (nx, ny), nr = head_world(PN)
    if t >= T_ER2:
        fl = t * 8; PN['hL'] = (-(60 + 10 * math.sin(fl)), -170 + 20 * math.sin(fl * 1.2)); PN['hR'] = (60 + 10 * math.sin(fl + 1), -170 + 20 * math.sin(fl * 1.2 + 1))
    else:
        PN['hL'] = (-46 / S_NI * S_NI, -100); PN['hR'] = (46, -100)
    tails = [(nx + sx * (nr + 6 * S_NI), ny - 10 * S_NI) for sx in (-1, 1)]
    def ni_behind(c_):
        for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(c_, px, py, 20 * S_NI, rot=sx * 0.2)
    if XN < 1850: styled2(ctx, PN, z, behind=ni_behind)
    if T_ER2 <= t < T_ER2 + 0.5: puff(ctx, GN, FLOOR + 10, t, T_ER2, 66)
    if T_FALL2 + 0.7 <= t < T_FALL2 + 1.3:
        for i in range(6): circle(ctx, GN + math.cos(i * 1.05) * 150 * seg(t, T_FALL2 + 0.7, T_FALL2 + 1.0), FLOOR - 480 + math.sin(i * 1.05) * 60 * seg(t, T_FALL2 + 0.7, T_FALL2 + 1.0), 11, hexc(WATER, 1 - seg(t, T_FALL2 + 1.0, T_FALL2 + 1.3)))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=83)
    s.song(mood='playful', chords='pop', bpm=120, t0=0.0, dur=DUR, gain=0.75)
    voz.duck(s, [(a, b) for a, b, *_ in LINES])
    for name, tt, g in (('swoosh', 0.42, 0.08), ('pop', T_ER, 0.14), ('swoosh', 0.7, 0.06), ('sparkle', 2.4, 0.06), ('sparkle', 4.0, 0.06), ('swoosh', 5.0, 0.06),
                        ('thud', T_SIT, 0.14), ('sparkle', 5.6, 0.07), ('step', 6.3, 0.05), ('step', 6.7, 0.05), ('step', 7.1, 0.05),
                        ('pop', T_ER2, 0.16), ('swoosh', T_ER2 + 0.05, 0.08), ('thud', T_FALL2 + 0.7, 0.1), ('chime', T_FALL2 + 0.75, 0.15), ('sparkle', 11.2, 0.07), ('chime', 13.0, 0.1)):
        s.sfx(name, tt, g * 0.7)
    s.save(path)

def write_script(base):
    voz.guion(base, 'RUBBISH NARRADA · «La baldosa suelta» · la ABUELA cuenta en primera persona', DUR, LINES,
              {'ABUELA': 'voz de CHICA, seca y pícara, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa'},
              'SIN VOZ antes de 1,15 s: el gag (la baldosa sale disparada y un chorro lanza a la abuela al aire a 0,5 s) va solo con el sonido.\n'
              'MÚSICA: playful/pop 120 bpm, baja 8 dB en cada frase. Efectos: swoosh+pop del chorro 0,42-0,5, thud al sentarse 5,4, pasos de la nieta 6,3-7,1,\n'
              'pop+swoosh del chorro de la nieta 7,9, plaf + chime cuando ella vuelve a caer 10,7, chime 13,0.',
              'GAG: segundo 0,5 (la baldosa sale disparada y el chorro lanza a la abuela). REMATE: segundos 7,9-8,5 (el chorro lanza a la nieta fuera de cuadro; vuelve a caer a 10,0 s). PORTADA: segundo 1,0.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/w/ba', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        contact_sheet(frame, DUR, '/tmp/w/hoja_ba.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/ba')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 1.0, base + '_portada.jpg')
