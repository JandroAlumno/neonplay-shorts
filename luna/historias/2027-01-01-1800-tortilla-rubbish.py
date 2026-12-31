"""1 ene 18:00 · RUBBISH NARRADA de la abuela: «La tortilla». 15,4 s, gag a los 0,5 s.
La abuela voltea la tortilla: sale disparada hacia arriba, vuelve a caerle en la cabeza y le resbala por la cara como una máscara; anda a ciegas, choca con la encimera y su nieta lo mira de público.
REMATE a 9,0-9,8 s: la tortilla se despega sola, vuela y cae justo en la sartén, ya dorada por el otro lado. Fotograma 0 = primer plano de la abuela concentrada con la sartén abajo; el último plano repite el encuadre.
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2027-01-01-1800-tortilla-rubbish.py [stills t... | hoja | final]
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



def cheek_ball(*a, **k): pass

DUR = 15.4
NAME = '2027-01-01-1800-tortilla-rubbish'
LINES = [
    (1.15, 2.90, 'Volteé la tortilla.'),
    (3.30, 5.00, 'Aterrizó en mi cara.'),
    (5.40, 7.15, 'Choqué con la encimera.'),
    (7.40, 8.90, 'Mi nieta, de público.'),
    (10.30, 11.95, 'Cayó en la sartén.'),
    (12.90, 14.30, 'Vuelta y vuelta.'),
]
S_AB, S_NI = 1.6, 1.8
GX, GX1, GX2 = 470, 190, 640
T_FLIP, T_HAT, T_SLID, T_BUMP, T_FALL, T_LAND = 0.5, 1.45, 2.3, 4.3, 9.0, 9.8
SKIN = '#f3c6a5'

def tortilla(ctx, x, y, rx, ry, k=0.0, rot=0.0):
    """k=0 pálida (lado crudo) · k=1 dorada. (x,y) centro."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.save(); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*mix(hexc('#f6dc7a'), hexc('#e0a23a'), k)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc('#b8741f')); ctx.stroke()
    for dx, dy in ((-0.5, -0.2), (0.1, 0.35), (0.55, -0.1), (-0.15, 0.1), (0.3, -0.45)):
        circle(ctx, dx * rx * 0.8, dy * ry * 0.8, max(4, ry * 0.12), hexc('#fff2b8' if k < 0.5 else '#c4802c', 0.9))
    ctx.restore()

def pan(ctx, x, y, rot, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    limb(ctx, [(95, 0), (290, -4)], 22, INK); limb(ctx, [(95, 0), (290, -4)], 12, '#6b4a3a')
    ctx.save(); ctx.scale(1, 0.26); ctx.arc(0, 0, 128, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#4a4350')); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    ctx.restore()

def ballistic_arc(k, a, b, h):
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k) - h * 4 * k * (1 - k))

CAM = [(0.0, (3.1, 470, 960)), (0.45, (3.25, 470, 955)), (0.9, (1.3, 520, 760)), (1.8, (1.7, 470, 900)), (3.0, (1.4, 330, 880)),
       (4.3, (1.6, 230, 980)), (5.2, (1.35, 400, 880)), (7.0, (1.3, 640, 880)), (9.0, (1.3, 640, 860)), (9.9, (2.2, 620, 960)),
       (10.8, (2.1, 620, 970)), (12.4, (2.6, 500, 960)), (13.3, (3.1, 470, 960)), (15.4, (3.1, 470, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((T_FLIP, 14), (T_HAT, 10), (T_BUMP, 16), (T_LAND, 6)):
        if t0 <= t < t0 + 0.4: sh += amp * (1 - (t - t0) / 0.4) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.3, 'sad'), (4.3, 'wow'), (4.9, 'sad'), (7.2, 'determined'), (9.0, 'wow'), (9.95, 'happy'), (12.6, 'determined'), (13.7, 'strain')]
F_NI = [(0, 'smile'), (3.4, 'wow'), (5.5, 'smile'), (7.4, 'happy'), (9.0, 'wow'), (9.9, 'happy')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    XA = track(t, [(0, GX), (T_SLID, GX), (T_BUMP, GX1, eio), (5.0, GX1), (7.0, GX2, eio), (10.3, GX2), (12.6, GX, eio)])
    w1, w2, w3 = T_SLID < t < T_BUMP, 5.0 < t < 7.0, 10.3 < t < 12.6
    walking = w1 or w2 or w3
    lk = track(t, [(0, 0.5), (T_SLID, 0.5), (2.5, -0.8), (T_BUMP + 0.4, -0.8), (5.0, 0.8), (10.3, 0.8), (10.6, 0.5), (15.4, 0.5)], eio)
    fa, bl = face_at(t, F_AB)
    PA = dict(kind='abuela', x=XA, s=S_AB, crouch=max(0, breath + (0.1 if T_FLIP < t < 1.0 else 0)), face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, look=lk, sweat=t + 0.3 if 1.6 < t < 6.5 else (t if t < 0.5 else 0), walk=(t * 8 if walking else None))
    (hx, hy), hr = head_world(PA)
    s = S_AB
    panc = (hx + 30, hy + 300 + 6 * math.sin(t * 9) * (1 if walking else 0))
    prot = -0.3 * seg(t, 0.2, 0.45) if t < 0.5 else lerp(-0.3, 0.0, seg(t, 0.5, 0.9)) + (0.35 * (1 - seg(t, 0.5, 0.62)) if t < 0.62 else 0)
    PA['hR'] = world_to_local(PA, (hx + 150, panc[1] + 6)); PA['hL'] = world_to_local(PA, (hx - 70, panc[1] + 14))
    on_head = T_HAT <= t < T_FALL
    def ab_front(cx_):
        pan(cx_, panc[0], panc[1], prot, t)
        if t < T_FLIP or t >= T_LAND:
            tortilla(cx_, panc[0], panc[1] - 12, 105, 24, k=(1.0 if t >= T_LAND else 0.0), rot=prot)
        if T_LAND <= t < T_LAND + 0.25:
            pass
        for hxy in ((panc[0] + 150, panc[1] + 4), (panc[0] - 98, panc[1] + 12)):
            circle(cx_, hxy[0], hxy[1], 17, hexc(SKIN)); cx_.arc(hxy[0], hxy[1], 17, 0, 2 * math.pi); cx_.set_line_width(5); cx_.set_source_rgba(*hexc(INK)); cx_.stroke()
        RB.bun(cx_, hx, hy - hr - 16 * s, 28 * s) if not on_head else None
        if on_head:
            k = seg(t, T_HAT + 0.1, T_SLID)
            sq = 1 - 0.3 * math.exp(-(t - T_HAT) * 9) * (1 if t < T_HAT + 0.3 else 0)
            tortilla(cx_, hx + 8 * math.sin(t * 9) * (0 if t > T_SLID else 1), lerp(hy - hr * 1.0, hy - hr * 0.08, k) + (10 if t < T_HAT + 0.3 else 0),
                     lerp(84, 92, k), lerp(26, 62, k) * sq, k=0.0, rot=0.0)
            if t >= T_SLID: pass
    styled2(ctx, PA, z, front=ab_front)
    if on_head and t < T_HAT + 0.5: puff(ctx, hx, hy - hr * 0.9, t, T_HAT, 46)
    if T_FLIP <= t < T_FLIP + 0.45: puff(ctx, panc[0], panc[1] - 20, t, T_FLIP, 36)
    if T_FLIP <= t < 0.9: speed_lines(ctx, panc[0] - 20, panc[1] - 120, 0, -1, n=4, L=110)
    # ---------- la tortilla en el aire ----------
    if T_FLIP <= t < T_HAT:
        k = (t - T_FLIP) / (T_HAT - T_FLIP); p = ballistic_arc(k, (panc[0], panc[1] - 20), (hx, hy - hr * 1.0), 1500)
        tortilla(ctx, p[0], p[1], 100, 100 * abs(math.cos(k * 14)) * 0.5 + 8, k=0.0)
    elif T_FALL <= t < T_LAND:
        k = (t - T_FALL) / (T_LAND - T_FALL); p = ballistic_arc(k, (hx, hy - hr * 0.5), (panc[0], panc[1] - 12), 520)
        tortilla(ctx, p[0], p[1], 100, 100 * abs(math.cos(k * 9)) * 0.5 + 12, k=seg(k, 0.4, 0.6))
        if k < 0.5: speed_lines(ctx, p[0], p[1] + 70, 0, 1, n=3, L=70)
    if T_FALL <= t < T_FALL + 0.4: puff(ctx, hx, hy - hr * 0.9, t, T_FALL, 46)
    if T_LAND <= t < T_LAND + 0.6:
        for i in range(5): star(ctx, panc[0] + math.cos(i * 1.26) * 90 * seg(t, T_LAND, T_LAND + 0.3), panc[1] - 40 + math.sin(i * 1.26) * 60 * seg(t, T_LAND, T_LAND + 0.3), 11, hexc('#ffd84d', 1 - seg(t, T_LAND + 0.3, T_LAND + 0.6)))
    if T_BUMP <= t < 6.4:
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, hx + math.cos(a) * hr * 0.9, hy - hr - 30 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, 5.6, 6.4)))
    burst(ctx, GX1 - 130, FLOOR - 330, t, T_BUMP, 80)
    # ---------- nieta (de público) ----------
    XN = track(t, [(0, 1750), (3.2, 1750), (4.8, 940, eio), (15.4, 940)])
    walkN = 3.2 < t < 4.8
    fn, bln = face_at(t, F_NI)
    jump = abs(math.sin((t - T_FALL) * 7)) * 40 if T_FALL <= t < T_FALL + 1.1 else 0
    PN = dict(kind='nieta', x=XN, s=S_NI, walk=(t * 9 if walkN else None), crouch=breath, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
              colors={'hair_style': 'plain'}, rel=False, look=-0.8, y=FLOOR - jump)
    (nx, ny), nr = head_world(PN); sN = S_NI
    clap = 0.5 + 0.5 * math.sin(t * 16)
    if T_FALL - 0.2 < t < T_FALL + 1.4:   # aplaude con los brazos hacia delante (bajos)
        PN['hL'] = world_to_local(PN, (XN - 24 - 20 * clap, ny + nr * 2.2)); PN['hR'] = world_to_local(PN, (XN + 24 + 20 * clap - 40, ny + nr * 2.2))
    else:
        PN['hL'] = world_to_local(PN, (XN - 72, 1255)); PN['hR'] = world_to_local(PN, (XN + 72, 1255))
    tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
    def ni_behind(cx_):
        for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
    if XN < 1600: styled2(ctx, PN, z, behind=ni_behind)
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=67)
    s.song(mood='playful', chords='pop', bpm=120, t0=0.0, dur=DUR, gain=0.75)
    voz.duck(s, [(a, b) for a, b, _ in LINES])
    for name, tt, g in (('swoosh', 0.42, 0.08), ('pop', T_FLIP, 0.12), ('swoosh', 0.8, 0.06), ('thud', T_HAT, 0.14), ('sparkle', 2.3, 0.07),
                        ('thud', T_BUMP, 0.14), ('sparkle', 4.5, 0.08), ('pop', T_FALL, 0.12), ('swoosh', T_FALL + 0.15, 0.07), ('pop', T_LAND, 0.16),
                        ('chime', T_LAND + 0.05, 0.16), ('chime', 13.0, 0.13)):
        s.sfx(name, tt, g)
    for k in range(5): s.sfx('step', 10.5 + k * 0.4, 0.07)
    for k in range(4): s.sfx('step', 2.5 + k * 0.45, 0.06)
    s.save(path)

LINES6 = [(a, b, 'ABUELA', txt, vis, to) for (a, b, txt), vis, to in zip(LINES, [
    'golpe visual a 0,5 s: la abuela voltea la tortilla, sale disparada hacia arriba (fuera de cuadro) y a 1,45 s le cae en la cabeza y le resbala por la cara hasta taparle los ojos',
    'la abuela anda a ciegas con la sartén, con la tortilla como máscara, hacia la encimera; choca a 4,3 s (estrellitas)',
    'se da la vuelta (sigue sin ver) mientras su nieta entra y se queda mirando',
    'la nieta, de público, mirándola boquiabierta y luego sonriendo; la abuela parada con la tortilla en la cara',
    'a 9,0 s la tortilla se despega sola, vuela y cae justo en la sartén (9,8 s), ya dorada; la nieta salta aplaudiendo y la abuela, boquiabierta y feliz',
    'primer plano final (mismo encuadre que el fotograma 0): concentrada con la sartén y la tortilla lista para voltear otra vez'],
    ['seca, resignada', 'seca, como quien da un parte', 'pícara, bajando la voz', 'seca, de reojo', 'seca, sorprendida de su propia suerte', 'pícara, sonriendo'])]

def write_script(base):
    voz.guion(base, 'RUBBISH NARRADA · «La tortilla» · la ABUELA cuenta en primera persona', DUR, LINES6,
              {'ABUELA': 'voz de CHICA, seca y pícara, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa'},
              'SIN VOZ antes de 1,15 s: el gag (la tortilla sale disparada a 0,5 s y le cae en la cabeza a 1,45 s) va solo con el sonido.\n'
              'MÚSICA: playful/pop 120 bpm, baja 8 dB en cada frase. Efectos: swoosh+pop del volteo 0,42-0,5, plaf en la cabeza 1,45, pasos 2,5-4,0, golpe en la encimera 4,3,\n'
              'tortilla que se despega 9,0, plop en la sartén 9,8 (pop+chime), chime 13,0, pasos 10,5-12,5.',
              'GAG: segundo 0,5 (la tortilla sale volando). REMATE: segundos 9,0-9,8 (la tortilla se despega sola y cae justo en la sartén). PORTADA: segundo 1,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/w/to', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        contact_sheet(frame, DUR, '/tmp/w/hoja_to.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/to')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 1.6, base + '_portada.jpg')
