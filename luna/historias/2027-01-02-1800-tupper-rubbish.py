"""2 ene 18:00 · RUBBISH NARRADA de la abuela: «El tupper». 15,4 s, gag a los 0,5 s.
La abuela abre la nevera: sale una avalancha de tuppers; uno le cae en la cabeza y se le queda de casco. Su nieta entra y aplaude.
REMATE a 9,0-9,8 s: todos los tuppers vuelan de vuelta a la nevera, menos uno, que cae en la cabeza de la nieta (casco también). Fotograma 0 = primer plano de la abuela con la mano en el tirador; el último plano repite el encuadre con el casco puesto.
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2027-01-02-1800-tupper-rubbish.py [stills t... | hoja | final]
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
rrect = G.rrect
face_at, walker, world_to_local = G.face_at, G.walker, G.world_to_local
INK, fill = G.INK, G.fill
styled2, burst, speed_lines, arc_path, head_world, puff = RB.styled2, RB.burst, RB.speed_lines, RB.arc_path, RB.head_world, RB.puff


DUR = 15.4
NAME = '2027-01-02-1800-tupper-rubbish'
LINES = [
    (1.15, 2.85, 'ABUELA', 'Abrí la nevera.', 'la nevera se ha abierto y han salido volando los tuppers; uno acaba de caer en la cabeza de la abuela y se le queda de casco', 'seca, resignada'),
    (3.30, 5.10, 'ABUELA', 'Me atacaron los tuppers.', 'tuppers rodando por el suelo; la abuela con el tupper de casco, aturdida, con estrellitas', 'seca, como quien da un parte'),
    (5.60, 7.10, 'ABUELA', 'Me quedó un casco.', 'la abuela se toca el casco; su nieta, que acaba de entrar por la puerta, la mira', 'pícara, bajando la voz'),
    (7.40, 8.90, 'ABUELA', 'Mi nieta, aplaudiendo.', 'la nieta aplaude boquiabierta; la abuela parada, de reojo', 'seca, de reojo'),
    (10.30, 11.95, 'ABUELA', 'A ella le tocó otro.', 'los tuppers han vuelto volando a la nevera menos uno, que ha caído en la cabeza de la nieta (9,8 s); ahora las dos llevan casco', 'seca, sorprendida de su propia suerte'),
    (12.90, 14.30, 'ABUELA', 'Casco doble, cero leche.', 'primer plano final (mismo encuadre que el fotograma 0): la abuela con casco y la mano otra vez en el tirador', 'pícara, sonriendo'),
]
S_AB, S_NI = 1.6, 1.8
GX = 1130
FX = 1270                                   # nevera (x del lateral izquierdo)
T_OPEN, T_HAT, T_CLAP, T_BACK, T_LAND = 0.5, 1.45, 7.4, 9.0, 9.8
SKIN = '#f3c6a5'
TUP = [('#ff7a8a', 0), ('#4ab5ff', 1), ('#ffd84d', 2), ('#5fd08f', 3), ('#b58cff', 4), ('#ff9a3c', 5), ('#8fe3e0', 6)]
# destino en el suelo (x) de cada tupper; el 0 es el del casco; el 6 acaba en la nieta
LAND_X = [None, 960, 1040, 1220, 1320, 1400, 1500]

def tupper(ctx, x, y, col, rot=0.0, s=1.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -58, -30, 116, 60, 10); ctx.set_source_rgba(*hexc(col, alpha)); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK, alpha)); ctx.stroke()
    rrect(ctx, -64, -42, 128, 20, 8); ctx.set_source_rgba(*hexc('#ffffff', 0.85 * alpha)); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK, alpha)); ctx.stroke()
    ctx.restore()

def fridge_open(ctx, t, k):
    """Puerta abierta (k=1): interior iluminado, y puerta girada a la derecha."""
    if k <= 0: return
    fx = FX
    rrect(ctx, fx, 560, 250, 890, 30); ctx.set_source_rgba(*hexc('#dff3ff')); ctx.fill()
    for y in (760, 960, 1160): ctx.rectangle(fx + 14, y, 222, 10); ctx.set_source_rgba(*hexc('#9fb8c7')); ctx.fill()
    for (ix, iy, col) in ((fx + 40, 1290, '#ffd84d'), (fx + 150, 1300, '#ff7a8a'), (fx + 60, 1140, '#5fd08f')): rrect(ctx, ix, iy - 60 if iy > 1250 else iy - 40, 60, 60, 8); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    rrect(ctx, fx, 560, 250, 890, 30); ctx.set_line_width(8); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    w = 90 * k
    ctx.move_to(fx + 250, 560); ctx.line_to(fx + 250 + w, 590); ctx.line_to(fx + 250 + w, 1420); ctx.line_to(fx + 250, 1450); ctx.close_path()
    ctx.set_source_rgba(*hexc('#eef3f6')); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()

def ballistic_arc(k, a, b, h):
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k) - h * 4 * k * (1 - k))

CAM = [(0.0, (3.1, GX, 960)), (0.45, (3.25, GX, 955)), (0.9, (1.5, GX + 140, 840)), (1.8, (1.7, GX + 140, 900)), (3.0, (1.3, GX + 230, 880)),
       (5.2, (1.3, GX + 235, 880)), (7.0, (1.3, GX + 240, 880)), (9.0, (1.3, GX + 240, 860)), (9.9, (1.45, GX + 230, 900)),
       (11.0, (1.4, GX + 250, 900)), (12.4, (2.6, GX + 60, 960)), (13.3, (3.1, GX, 960)), (15.4, (3.1, GX, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((T_OPEN, 14), (T_HAT, 10), (T_LAND, 8)):
        if t0 <= t < t0 + 0.4: sh += amp * (1 - (t - t0) / 0.4) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.3, 'sad'), (4.3, 'wow'), (4.9, 'sad'), (7.2, 'determined'), (9.0, 'wow'), (9.95, 'happy'), (12.6, 'determined'), (13.7, 'strain')]
F_NI = [(0, 'smile'), (3.4, 'wow'), (5.5, 'smile'), (7.4, 'happy'), (9.0, 'wow'), (9.9, 'happy')]

def tup_pos(i, t):
    """Posición (x, y, rot) del tupper i en el tiempo t, o None si no se ve."""
    col, _ = TUP[i]
    src = (FX + 120, 760 + i * 75)
    if i == 0:
        return None
    if t < T_OPEN: return (src[0], src[1], 0.0) if False else None
    land = (LAND_X[i], FLOOR - 32)
    if t < T_BACK:
        k = seg(t, T_OPEN, T_OPEN + 0.8 + i * 0.05); q = (t - T_OPEN) / (0.8 + i * 0.05)
        if q < 1: p = ballistic_arc(clamp(q), src, land, 260 + 70 * i); return (p[0], p[1], q * (5 + i))
        bounce = abs(math.sin((t - T_OPEN - 0.8 - i * 0.05) * 6)) * 40 * math.exp(-(t - T_OPEN - 0.8) * 1.6)
        return (land[0], land[1] - bounce, 0.0)
    # vuelta a la nevera (o a la nieta)
    dst = (FX + 120, 800 + i * 75) if i != 6 else (1610 - 6, FLOOR - 400)
    st = T_BACK + 0.06 * i if i != 6 else T_BACK + 0.2
    q = (t - st) / 0.55
    if q <= 0: return (land[0], land[1], 0.0)
    if q >= 1: return None if i != 6 else (dst[0], dst[1], 0.0)
    p = ballistic_arc(q, land, dst, 260); return (p[0], p[1], q * 8)

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    fridge_open(ctx, t, seg(t, T_OPEN - 0.02, T_OPEN + 0.18) * (1 - seg(t, T_BACK + 0.8, T_BACK + 1.0)))
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    fa, bl = face_at(t, F_AB)
    on_head = T_HAT <= t
    dazed = T_HAT < t < 6.5
    PA = dict(kind='abuela', x=GX, s=S_AB, crouch=max(0, breath + (0.1 if T_OPEN < t < 1.0 else 0)), face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, look=0.6, sweat=t + 0.3 if 0.0 < t < 6.5 else 0, walk=None)
    (hx, hy), hr = head_world(PA)
    s = S_AB
    hand_fr = (hx + 175, hy + 300)
    if t < T_OPEN + 0.1 or t > 13.0:
        PA['hR'] = world_to_local(PA, hand_fr); PA['hL'] = world_to_local(PA, (hx - 70, hy + 310))
    elif 2.4 < t < 6.5:
        kk = seg(t, 2.4, 2.9) * (1 - seg(t, 6.0, 6.5))
        PA['hR'] = world_to_local(PA, (lerp(hx + 175, hx + 120, kk), lerp(hy + 300, hy - hr * 0.5, kk))); PA['hL'] = world_to_local(PA, (hx - 70, hy + 310))
    else:
        PA['hR'] = world_to_local(PA, (hx + 110, hy + 330)); PA['hL'] = world_to_local(PA, (hx - 70, hy + 310))
    def ab_front(cx_):
        if on_head:
            sq = 1 - 0.25 * math.exp(-(t - T_HAT) * 9)
            tupper(cx_, hx + 3 * math.sin(t * 20) * math.exp(-(t - T_HAT) * 4), hy - hr * 0.78 + 8 * (1 - sq), TUP[0][0], rot=0.04 * math.sin(t * 3), s=1.32)
        else:
            RB.bun(cx_, hx, hy - hr - 16 * s, 28 * s)
    styled2(ctx, PA, z, front=ab_front)
    if on_head and t < T_HAT + 0.5: puff(ctx, hx, hy - hr * 0.95, t, T_HAT, 46)
    if T_OPEN <= t < T_OPEN + 0.45: puff(ctx, FX + 40, 880, t, T_OPEN, 50)
    if T_OPEN <= t < 0.9: speed_lines(ctx, FX + 60, 820, 1, 0, n=4, L=110)
    if T_HAT + 0.2 <= t < 2.6:
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, hx + math.cos(a) * hr * 0.9, hy - hr - 40 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, 2.0, 2.6)))
    if 3.0 <= t < 6.4:
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, hx + math.cos(a) * hr * 0.9, hy - hr - 60 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, 5.6, 6.4)))
    # ---------- tuppers ----------
    for i in range(1, 7):
        p = tup_pos(i, t)
        if p is not None: tupper(ctx, p[0], p[1], TUP[i][0], rot=p[2], s=1.0)
    if T_OPEN <= t < T_HAT:      # el del casco vuela de la nevera a la cabeza
        k = (t - T_OPEN) / (T_HAT - T_OPEN); p = ballistic_arc(k, (FX + 110, 800), (hx, hy - hr * 0.78), 300)
        tupper(ctx, p[0], p[1], TUP[0][0], rot=k * 10, s=1.0 + 0.32 * k)
    # ---------- nieta ----------
    XN = track(t, [(0, 1750), (3.2, 1750), (4.8, 1610, eio), (15.4, 1610)])
    walkN = 3.2 < t < 4.8
    fn, bln = face_at(t, F_NI)
    clapping = T_CLAP - 0.1 < t < 9.0
    PN = dict(kind='nieta', x=XN, s=S_NI, walk=(t * 9 if walkN else None), crouch=breath, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
              colors={'hair_style': 'plain'}, rel=False, look=-0.8)
    (nx, ny), nr = head_world(PN)
    clap = 0.5 + 0.5 * math.sin(t * 16)
    if clapping: PN['hL'] = world_to_local(PN, (XN - 24 - 20 * clap, ny + nr * 2.2)); PN['hR'] = world_to_local(PN, (XN + 24 + 20 * clap - 40, ny + nr * 2.2))
    else: PN['hL'] = world_to_local(PN, (XN - 46, ny + nr * 2.55)); PN['hR'] = world_to_local(PN, (XN + 46, ny + nr * 2.55))
    tails = [(nx + sx * (nr + 6 * S_NI), ny - 10 * S_NI) for sx in (-1, 1)]
    def ni_behind(cx_):
        for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(cx_, px, py, 20 * S_NI, rot=sx * 0.2)
    def ni_front(cx_):
        if t >= T_LAND: tupper(cx_, nx, ny - nr * 0.75, TUP[6][0], rot=0.05 * math.sin(t * 3), s=1.4)
    if XN < 1700: styled2(ctx, PN, z, behind=ni_behind, front=ni_front)
    if T_LAND <= t < T_LAND + 0.5: puff(ctx, nx, ny - nr * 0.9, t, T_LAND, 46)
    if T_LAND <= t < T_LAND + 0.6:
        for i in range(5): star(ctx, nx + math.cos(i * 1.26) * 100 * seg(t, T_LAND, T_LAND + 0.3), ny - nr - 20 + math.sin(i * 1.26) * 60 * seg(t, T_LAND, T_LAND + 0.3), 11, hexc('#ffd84d', 1 - seg(t, T_LAND + 0.3, T_LAND + 0.6)))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=71)
    s.song(mood='playful', chords='pop', bpm=120, t0=0.0, dur=DUR, gain=0.75)
    voz.duck(s, [(a, b) for a, b, *_ in LINES])
    for name, tt, g in (('swoosh', 0.42, 0.08), ('pop', T_OPEN, 0.14), ('swoosh', 0.8, 0.06), ('thud', T_HAT, 0.14), ('sparkle', 2.3, 0.07),
                        ('thud', 3.2, 0.08), ('thud', 3.6, 0.07), ('sparkle', 4.5, 0.08), ('pop', T_BACK, 0.12), ('swoosh', T_BACK + 0.15, 0.07),
                        ('thud', T_BACK + 0.5, 0.08), ('pop', T_LAND, 0.16), ('chime', T_LAND + 0.05, 0.16), ('chime', 13.0, 0.13)):
        s.sfx(name, tt, g * 0.7)
    for k in range(4): s.sfx('step', 3.3 + k * 0.4, 0.05)
    s.save(path)

LINES6 = LINES

def write_script(base):
    voz.guion(base, 'RUBBISH NARRADA · «El tupper» · la ABUELA cuenta en primera persona', DUR, LINES6,
              {'ABUELA': 'voz de CHICA, seca y pícara, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa'},
              'SIN VOZ antes de 1,15 s: el gag (la nevera escupe los tuppers a 0,5 s y uno le cae en la cabeza a 1,45 s) va solo con el sonido.\n'
              'MÚSICA: playful/pop 120 bpm, baja 8 dB en cada frase. Efectos: swoosh+pop de la apertura 0,42-0,5, plaf en la cabeza 1,45, golpes de tuppers 3,2-3,6,\n'
              'aplausos de la nieta 7,4-9,0, tuppers que vuelven 9,0-9,6, plop en la nieta 9,8 (pop+chime), chime 13,0, pasos de la nieta 3,3-4,8.',
              'GAG: segundo 0,5 (la nevera escupe los tuppers). REMATE: segundos 9,0-9,8 (los tuppers vuelven a la nevera menos uno, que cae en la cabeza de la nieta). PORTADA: segundo 1,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/w/tu', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        contact_sheet(frame, DUR, '/tmp/w/hoja_tu.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/tu')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 1.6, base + '_portada.jpg')
