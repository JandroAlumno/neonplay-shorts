"""PILOTO RUBBISH CONTENT (26 dic 2026, tras el feedback de Alejandro al piloto de las galletas: «muy lenta… tipo que lo veas, te rías y te olvides»).
«El moño cohete»: la abuela estornuda y el moño sale disparado; cae en la cabeza de su nieta; la nieta estornuda y le devuelve
el moño… y sus dos coletas. 15,4 s, gag en el segundo 0,5, frases cortas de la abuela para voz en off.
Reutiliza la cocina, la cámara y el estilo del piloto narrado (2026-12-26-piloto-narrado-galletas-abuela.py).
Render:  python3 "luna/pilotos/2026-12-26-piloto-rubbish-mono-abuela.py" [stills t... | hoja | final]
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
# funciona igual desde luna/pilotos/ o copiado a luna/historias/ (cocina, cámara y estilo salen siempre del piloto de las galletas)
spec = importlib.util.spec_from_file_location('gall', os.path.join(HERE, '..', 'pilotos', '2026-12-26-piloto-narrado-galletas-abuela.py'))
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
track, spline, eio, eout, ein, eback = G.track, G.spline, G.eio, G.eout, G.ein, G.eback
face_at, walker, world_to_local, word_times = G.face_at, G.walker, G.world_to_local, G.word_times
INK, fill = G.INK, G.fill

DUR = 15.4
NAME = '2026-12-26-piloto-rubbish-mono-abuela'

LINES = [
    (1.15, 2.55, 'Estornudé. Adiós, moño.'),
    (4.85, 6.05, 'Aterrizó en mi nieta.'),
    (6.45, 8.25, 'Le dije: «Devuélvemelo».'),
    (10.70, 13.20, 'Y me lo devolvió… con intereses.'),
    (13.50, 15.00, 'Ahora soy tendencia.'),
]
WORDS = [w for l in LINES for w in word_times(*l)]

S_AB, S_NI = 1.6, 1.8
GX = 470
X_NI = [(2.3, 1300), (3.9, 730), (15.4, 730)]

def head_world(P):
    """Centro y radio de la cabeza en el mundo (igual que person())."""
    c = cfg(P); s = P['s']; wph = P.get('walk'); amp = P.get('walk_amp', 1.0)
    bob = -abs(math.sin(wph)) * 7 * amp if wph is not None else 0
    hcy = c['hc'] + P.get('crouch', 0) * 55 * 1.1 + bob - P.get('lift', 0)
    return (P['x'] + P.get('shake', 0), P.get('y', FLOOR) + hcy * s), c['hr'] * s

def bun(ctx, x, y, r, rot=0.0, squash=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1 / squash ** 0.5, squash)
    circle(ctx, 0, 0, r + 4, hexc(INK)); circle(ctx, 0, 0, r, hexc('#d9dde6'))
    ctx.arc(0, 0, r * 0.62, math.pi * 1.1, math.pi * 1.7); ctx.set_line_width(r * 0.16); ctx.set_source_rgba(*hexc('#b9bfcc')); ctx.stroke()
    ctx.restore()

def pigtail(ctx, x, y, r, rot=0.0, squash=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1 / squash ** 0.5, squash)
    circle(ctx, 0, 0, r + 4, hexc(INK)); circle(ctx, 0, 0, r, hexc('#6b3e26'))
    circle(ctx, -r * 0.25, -r * 0.3, r * 0.28, hexc('#8a5636')); ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); rrect_band(ctx, r); ctx.restore()

def rrect_band(ctx, r):   # gomita rosa
    ctx.rectangle(-r * 0.25, -r * 1.05, r * 0.5, r * 0.32); ctx.set_source_rgba(*hexc('#ff4fa3')); ctx.fill()

def styled2(ctx, P, z, behind=None, front=None):
    """Como styled() del piloto anterior, pero con extras (moño, coletas) dentro del mismo grupo para que lleven contorno."""
    ctx.push_group()
    if behind: behind(ctx)
    hands = person(ctx, P)
    if front: front(ctx)
    pat = ctx.pop_group()
    ctx.save(); ctx.translate(-40, -8); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.06); ctx.mask(pat); ctx.restore()
    s = P.get('s', 1); fx = P['x']
    ctx.save(); ctx.translate(fx - 20, FLOOR + 6); ctx.scale(1, 0.16)
    g = cairo.RadialGradient(0, 0, 10, 0, 0, 140 * s); g.add_color_stop_rgba(0, 0.2, 0.1, 0.05, 0.32); g.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0)
    ctx.arc(0, 0, 140 * s, 0, 2 * math.pi); ctx.set_source(g); ctx.fill(); ctx.restore()
    o = 5.5 / z
    for k in range(8):
        a = k * math.pi / 4
        ctx.save(); ctx.translate(math.cos(a) * o, math.sin(a) * o); ctx.set_source_rgba(*hexc(INK, 0.9)); ctx.mask(pat); ctx.restore()
    ctx.set_source(pat); ctx.paint()
    g = cairo.LinearGradient(fx - 160 * s, 0, fx + 160 * s, 0)
    g.add_color_stop_rgba(0, 0.15, 0.08, 0.25, 0.18); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 1, 0.85, 0.6, 0.14)
    ctx.set_source(g); ctx.mask(pat)
    return hands

def burst(ctx, x, y, t, t0, size):
    """Estallido de cómic del estornudo (sin texto)."""
    k = (t - t0) / 0.38
    if not 0 <= k <= 1: return
    r = size * eout(k); a = 1 - k ** 2
    ctx.save(); ctx.translate(x, y); ctx.rotate(k * 0.4)
    for i in range(24):
        ang = i * math.pi / 12; rr = r if i % 2 == 0 else r * 0.62
        (ctx.move_to if i == 0 else ctx.line_to)(math.cos(ang) * rr, math.sin(ang) * rr)
    ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.92 * a); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INK, a)); ctx.stroke()
    for i in range(7):   # gotitas
        ang = -0.9 + i * 0.3; d = r * (1.1 + 0.5 * k)
        circle(ctx, math.cos(ang) * d, math.sin(ang) * d * 0.6, 7 * (1 - k) + 2, hexc('#8fd8ff', a))
    ctx.restore()

def speed_lines(ctx, x, y, vx, vy, n=5, L=120, a=0.8):
    ang = math.atan2(-vy, -vx)
    for i in range(n):
        off = (i - (n - 1) / 2) * 16
        px, py = x + math.cos(ang + math.pi / 2) * off, y + math.sin(ang + math.pi / 2) * off
        limb(ctx, [(px + math.cos(ang) * 62, py + math.sin(ang) * 62), (px + math.cos(ang) * (62 + L), py + math.sin(ang) * (62 + L))], 6, '#ffffff')
        ctx.set_source_rgba(1, 1, 1, a)

def puff(ctx, x, y, t, t0, r0=50):
    k = (t - t0) / 0.7
    if not 0 <= k <= 1: return
    for i in range(6):
        ang = i * math.pi / 3 + 0.3; d = r0 * 0.8 * eout(k)
        circle(ctx, x + math.cos(ang) * d, y + math.sin(ang) * d, r0 * (0.5 + 0.5 * k), (0.95, 0.93, 0.9, 0.75 * (1 - k)))

def arc_path(k, a, b, h):
    """Punto de una parábola de a a b con altura h (k 0-1)."""
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k) - h * 4 * k * (1 - k))

CAM = [(0.0, (2.6, 470, 930)), (0.45, (2.75, 470, 925)), (1.15, (1.75, 520, 1000)), (2.6, (1.55, 610, 1025)),
       (4.7, (1.7, 640, 1045)), (6.3, (1.65, 595, 1040)), (8.6, (2.0, 690, 1085)), (9.7, (1.55, 600, 1030)),
       (11.0, (1.9, 520, 985)), (13.2, (2.4, 480, 945)), (15.4, (2.6, 470, 930))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz)
    sh = 0
    for t0, amp in ((0.5, 16), (9.4, 10)):
        if t0 <= t < t0 + 0.45: sh += amp * (1 - (t - t0) / 0.45) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.7, 'sad'), (4.75, 'wow'), (6.35, 'determined'), (9.3, 'wow'), (11.6, 'happy')]
F_NI = [(0, 'smile'), (4.7, 'wow'), (5.5, 'happy'), (7.3, 'sad'), (8.55, 'strain'), (9.45, 'wow'), (10.9, 'happy')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    lift = track(t, [(0, 0), (0.42, 14, eio), (0.5, 0, ein), (13.5, 0)]) + (abs(math.sin((t - 13.5) * 7)) * 9 if 13.5 < t < 15.0 else 0)                       # se estira antes del estornudo
    crouch = track(t, [(0, 0), (0.5, 0), (0.6, 0.22, eout), (1.0, 0, eio), (9.4, 0), (9.5, 0.15, eout), (9.9, 0)])
    fa, bl = face_at(t, F_AB)
    PA = dict(kind='abuela', x=GX, s=S_AB, crouch=max(0, crouch + breath), lift=lift, face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False,
              look=track(t, [(0, 0), (1.0, 0), (1.4, 0.3), (2.6, 0.3), (3.0, 0.9), (15.4, 0.9)]), sweat=t + 0.3 if 1.0 < t < 2.6 else 0)
    (hx, hy), hr = head_world(PA)
    rest = [(GX - 100, 1262), (GX + 100, 1262)]
    hl = track(t, [(0, rest[0]), (1.05, rest[0]), (1.4, (GX - 50, hy - hr + 12), eback), (2.5, (GX - 50, hy - hr + 12)), (2.9, rest[0]),
                   (11.0, rest[0]), (11.4, (GX - 70, hy - 20), eback), (12.6, (GX - 70, hy - 20)), (13.0, rest[0])])
    hrr = track(t, [(0, rest[1]), (6.3, rest[1]), (6.65, (GX + 135, 1175), eback), (8.1, (GX + 135, 1175)), (8.5, rest[1]), (15.4, rest[1])])
    PA['hL'] = world_to_local(PA, hl); PA['hR'] = world_to_local(PA, hrr)
    s = S_AB; c = cfg(PA)
    def ab_front(cx_):
        lx, ly = 0, 0
        top = (hx, hy - hr - 16 * s)
        if t < 0.5: bun(cx_, *top, 28 * s)
        if t >= 10.3:   # el moño vuelve (y llegan las coletas)
            k = clamp((t - 10.3) / 0.25); bun(cx_, *top, 28 * s, squash=1 - 0.3 * math.sin(k * math.pi))
        for i, sx in enumerate((-1, 1)):
            tl = 10.42 + i * 0.12
            if t >= tl:
                k = clamp((t - tl) / 0.25)
                pigtail(cx_, hx + sx * (hr + 20 * s), hy - 14 * s, 22 * s, rot=sx * 0.2, squash=1 - 0.3 * math.sin(k * math.pi))
    styled2(ctx, PA, z, front=ab_front)
    burst(ctx, hx + hr * 1.25, hy + hr * 0.55, t, 0.5, 120)
    puff(ctx, hx, hy - hr - 30, t, 0.5, 60)
    # moño en vuelo: sale disparado hacia arriba y luego cae sobre la nieta
    if 0.5 <= t < 1.1:
        k = ein((t - 0.5) / 0.6); y = lerp(hy - hr - 16 * s, cy - 900 / z - 200, k)
        if y < hy - hr - 260: speed_lines(ctx, hx + 20 * k, y, 0, -1, L=min(160, hy - hr - 100 - y - 62))
        bun(ctx, hx + 20 * k, y, 28 * s, rot=t * 10)
    # ---------- nieta ----------
    if t > 2.25:
        XN, ph, amp = walker(t, X_NI)
        crouchN = track(t, [(0, 0), (4.66, 0), (4.75, 0.25, eout), (5.0, 0, eio), (8.55, 0), (9.3, 0.12), (9.4, 0), (9.5, 0.2, eout), (9.9, 0)])
        liftN = track(t, [(0, 0), (5.45, 0), (5.7, 34, eout), (5.95, 0, ein), (6.1, 18, eout), (6.3, 0, ein), (8.7, 0), (9.3, 10, eio), (9.4, 0, ein), (10.9, 0), (11.15, 40, eout), (11.4, 0, ein), (11.6, 0)])
        fn, bln = face_at(t, F_NI)
        PN = dict(kind='nieta', x=XN, s=S_NI, walk=ph, walk_amp=amp, crouch=crouchN + breath, lift=liftN, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
                  colors={'hair_style': 'plain'}, rel=False, look=track(t, [(0, -0.8), (4.4, -0.8), (4.6, 0), (5.4, 0), (5.8, -0.8)]))
        (nx, ny), nr = head_world(PN)
        restNL, restNR = (XN - 72, 1255), (XN + 72, 1255)
        hlN = track(t, [(0, restNL), (7.3, restNL), (7.6, (XN - 25, ny + nr + 40), eio), (8.4, (XN - 25, ny + nr + 40)), (8.7, restNL)])
        hrN = track(t, [(0, restNR), (7.3, restNR), (7.6, (XN + 25, ny + nr + 40), eio), (8.4, (XN + 25, ny + nr + 40)), (8.7, restNR)])
        PN['hL'] = world_to_local(PN, hlN); PN['hR'] = world_to_local(PN, hrN)
        sN = S_NI
        tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
        def ni_behind(cx_):
            if t < 9.4:
                for (px, py), sx in zip(tails, (-1, 1)): pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
        def ni_front(cx_):
            if 4.66 <= t < 9.4:
                k = clamp((t - 4.66) / 0.25); bun(cx_, nx, ny - nr - 14 * sN, 28 * S_AB, squash=1 - 0.35 * math.sin(k * math.pi))
        styled2(ctx, PN, z, behind=ni_behind, front=ni_front)
        if 4.0 <= t < 4.66:   # el moño cae del cielo
            k = ein((t - 4.0) / 0.66); y = lerp(cy - 900 / z - 150, ny - nr - 14 * sN, k)
            speed_lines(ctx, nx, y, 0, 1, n=3, L=90); bun(ctx, nx, y, 28 * S_AB, rot=t * 8)
        burst(ctx, nx - nr * 1.2, ny + nr * 0.55, t, 9.4, 100)
        # vuelo de vuelta: moño + 2 coletas hacia la abuela
        (ahx, ahy), ahr = (hx, hy), hr
        targets = [((ahx, ahy - ahr - 16 * S_AB), (nx, ny - nr - 14 * sN), 10.3, 'bun'),
                   ((ahx - (ahr + 20 * S_AB), ahy - 14 * S_AB), tails[0], 10.42, 'tail'),
                   ((ahx + (ahr + 20 * S_AB), ahy - 14 * S_AB), tails[1], 10.54, 'tail')]
        for tgt, src, tl, kind in targets:
            if 9.4 <= t < tl:
                k = (t - 9.4) / (tl - 9.4); p = arc_path(eio(k) * 0.15 + k * 0.85, src, tgt, 260)
                (bun if kind == 'bun' else pigtail)(ctx, p[0], p[1], 28 * S_AB if kind == 'bun' else 22 * S_AB, rot=t * 9)
        if 10.95 < t < 12.5:
            k = (t - 10.95) / 1.55
            for i in range(5):
                a = i * 1.26 + k * 2; star(ctx, ahx + math.cos(a) * (ahr * 1.9 + 50 * k), ahy - 40 + math.sin(a) * (ahr * 1.6 + 40 * k), 16 * (1 - k) + 5, hexc('#ffd84d', 1 - k))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=33)
    s.song(mood='playful', chords='pop', bpm=124, t0=0.0, dur=DUR, gain=0.75)
    env = np.ones(s.N); sr = s.SR; low = 10 ** (-8 / 20)
    for t0, t1, _ in LINES:
        a, b = int((t0 - 0.15) * sr), min(s.N, int((t1 + 0.15) * sr)); ramp = int(0.15 * sr)
        seg_ = np.full(b - a, low); seg_[:ramp] = np.linspace(1, low, ramp); seg_[-ramp:] = np.linspace(low, 1, ramp)
        env[a:b] = np.minimum(env[a:b], seg_)
    s.L *= env; s.R *= env
    for name, tt, g in (('swoosh', 0.45, 0.1), ('pop', 0.5, 0.18), ('swoosh', 4.05, 0.08), ('pop', 4.66, 0.17),
                        ('swoosh', 9.38, 0.08), ('pop', 9.42, 0.16), ('pop', 10.3, 0.15), ('pop', 10.42, 0.14), ('pop', 10.54, 0.14),
                        ('sparkle', 10.95, 0.22), ('chime', 13.5, 0.15)):
        s.sfx(name, tt, g)
    for k in range(4): s.sfx('step', 2.45 + k * 0.38, 0.08)
    s.save(path)

def write_script(base):
    what = ['la abuela, ya sin moño, se toca la cabeza (el estornudo y el moño cohete son en 0,5 s)',
            'el moño cae del cielo y aterriza en la cabeza de la nieta (4,66 s)',
            'la abuela la señala muy seria; la nieta se toca el moño, contenta, y luego hace pucheros',
            'la nieta estornuda (9,4 s): el moño y sus dos coletas vuelan a la cabeza de la abuela (10,3-10,54 s)',
            'primer plano final de la abuela con moño y dos coletas, haciendo «te lo dije» con la mano']
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write('PILOTO RUBBISH CONTENT · «El moño cohete» · abuela en primera persona · 15,4 s · 1080x1920 · 30 fps\n')
        f.write('NO PUBLICAR: demo para Alejandro. El vídeo va SIN voz y SIN subtítulos: los pone Jandrito con estos tiempos.\n\n')
        f.write('VOZ: abuela pícara y seca, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas.\n')
        f.write('No hay voz antes de 1,15 s: el gag (estornudo + moño cohete en 0,5 s) va solo con el sonido.\n')
        f.write('Empieza cada frase en su segundo (±0,1 s) y acaba antes del «fin». «…» = pausa de ~0,3 s.\n\n')
        f.write('FRASES (inicio – fin · texto · qué se ve)\n')
        for (t0, t1, txt), w in zip(LINES, what): f.write(f'{t0:5.2f} – {t1:5.2f} s · {txt}\n                 ({w})\n')
        f.write('\nSUBTÍTULOS PALABRA A PALABRA (inicio – fin · palabra); también en _palabras.srt y _frases.srt\n')
        for t0, t1, w in WORDS: f.write(f'{t0:5.2f} – {t1:5.2f}  {w}\n')
        f.write('\nZONA SEGURA DE SUBTÍTULOS: franja y 1450-1650 px, centrados, máximo 3 palabras a la vez.\n')
        f.write('Si la voz grabada va a otro ritmo, sincroniza con el audio real (p. ej., transcriptor de CapCut), no con esta tabla.\n')
        f.write('\nMÚSICA: playful/pop 124 bpm, baja 8 dB en cada frase. Efectos: estornudo 0,45-0,55 (swoosh+pop), caída 4,05 y aterrizaje 4,66,\n')
        f.write('estornudo de la nieta 9,38-9,42, tres «pop» al llegar moño y coletas 10,30 · 10,42 · 10,54, sparkle 10,95, chime 13,5, pasos 2,45-3,6.\n')
        f.write('PORTADA: segundo 0,62 (estallido del estornudo con el moño saliendo disparado).\n')
    def srt(items, path):
        def ts(x): m = int(x // 60); s_ = x % 60; return f'00:{m:02d}:{int(s_):02d},{int(round((s_ % 1) * 1000)) % 1000:03d}'
        with open(path, 'w', encoding='utf-8') as f:
            for i, (a, b, txt) in enumerate(items, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n')
    srt(LINES, base + '_frases.srt'); srt(WORDS, base + '_palabras.srt')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna', 'pilotos'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/rb', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
        contact_sheet(frame, DUR, '/tmp/hoja_rb.jpg', n=n, cols=6 if n > 12 else 4)
    else:
        write_script(base); audio('/tmp/rb.wav'); render(frame, base + '.mp4', DUR, wav='/tmp/rb.wav')
        # la batería playful tiene mucho pico: se remezcla con limitador (no saturación) a ~-14 LUFS y pico ~-2,3 dBFS
        import subprocess
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.mp4', '-i', '/tmp/rb.wav', '-map', '0:v', '-map', '1:a', '-af',
                        'volume=4.4dB,alimiter=limit=0.72:attack=4:release=80:level=false,aresample=44100', '-c:v', 'copy', '-c:a', 'aac',
                        '-b:a', '192k', '-shortest', '/tmp/rb_mix.mp4'], check=True); os.replace('/tmp/rb_mix.mp4', base + '.mp4')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.62, base + '_portada.jpg')
