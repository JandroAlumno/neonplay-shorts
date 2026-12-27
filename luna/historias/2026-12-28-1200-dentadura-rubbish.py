"""28 dic 12:00 · RUBBISH NARRADA de la abuela: «La dentadura cohete» (modelo: «El moño cohete»). 15,4 s, gag a los 0,5 s.
La abuela bosteza y su dentadura sale disparada; cae en la boca de su nieta (que se la queda de sonrisa); la nieta bosteza y se la devuelve… dos tallas más grande.
Fotograma 0 = primer plano de la abuela justo antes del bostezo; el último plano repite el encuadre, con la dentadura XL.
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2026-12-28-1200-dentadura-rubbish.py [stills t... | hoja | final]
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
INK = G.INK
styled2, burst, speed_lines, arc_path, bun, pigtail, head_world = RB.styled2, RB.burst, RB.speed_lines, RB.arc_path, RB.bun, RB.pigtail, RB.head_world

DUR = 15.4
NAME = '2026-12-28-1200-dentadura-rubbish'

LINES = [
    (1.15, 2.55, 'Bostecé. Adiós, dientes.'),
    (4.85, 6.05, 'Cayeron en mi nieta.'),
    (6.45, 8.25, 'Le dije: «Devuélvemelos».'),
    (10.70, 13.20, 'Me los devolvió… dos tallas más grandes.'),
    (13.50, 15.00, 'Ahora muerdo el doble.'),
]

S_AB, S_NI = 1.6, 1.8
GX = 470
X_NI = [(2.3, 1300), (3.9, 730), (15.4, 730)]
DW, DXL = 84, 112   # ancho de la dentadura normal y XL

def rr(ctx, x, y, w, h, r, col, lw=0):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve() if lw else ctx.fill()
    if lw: ctx.set_line_width(lw); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()

def dent(ctx, x, y, w, rot=0.0, gap=0.05):
    """Dentadura (encías rosas y 6 dientes por arcada); gap = apertura (0 cerrada)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    th, gh, n = w * 0.22, w * 0.11, 6; g = w * gap / 2; tw = w / n
    for sgn in (-1, 1):
        rr(ctx, -w / 2, (g + th) if sgn == 1 else -(g + th + gh), w, gh, gh * 0.45, '#ff7fa0', 4)
        for i in range(n):
            rr(ctx, -w / 2 + i * tw + 1.5, g if sgn == 1 else -(g + th), tw - 3, th, tw * 0.28, '#ffffff', 3.5)
    ctx.restore()

def mouth_of(P):
    (hx, hy), hr = head_world(P)
    return hx, hy + 34 * hr / 60

CAM = [(0.0, (3.1, 470, 930)), (0.45, (3.25, 470, 925)), (1.15, (1.75, 520, 1000)), (2.6, (1.55, 610, 1025)),
       (4.7, (1.7, 640, 1045)), (6.3, (1.65, 595, 1040)), (8.6, (2.0, 690, 1085)), (9.7, (1.55, 600, 1030)),
       (11.0, (1.9, 520, 985)), (13.2, (2.8, 480, 945)), (15.4, (3.1, 470, 930))]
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
    lift = track(t, [(0, 0), (0.42, 14, eio), (0.5, 0, ein), (13.5, 0)]) + (abs(math.sin((t - 13.5) * 7)) * 9 if 13.5 < t < 15.0 else 0)
    crouch = track(t, [(0, 0), (0.5, 0), (0.6, 0.22, eout), (1.0, 0, eio), (9.4, 0), (9.5, 0.15, eout), (9.9, 0)])
    fa, bl = face_at(t, F_AB)
    PA = dict(kind='abuela', x=GX, s=S_AB, crouch=max(0, crouch + breath), lift=lift, face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False,
              look=track(t, [(0, 0), (1.0, 0), (1.4, 0.3), (2.6, 0.3), (3.0, 0.9), (15.4, 0.9)]), sweat=t + 0.3 if 1.0 < t < 2.6 else 0)
    (hx, hy), hr = head_world(PA)
    amx, amy = mouth_of(PA)
    rest = [(GX - 100, 1262), (GX + 100, 1262)]
    side = (hx - hr - 42, hy + 12)     # mano junto a la cabeza (nunca cruza la cara)
    hl = track(t, [(0, rest[0]), (1.05, rest[0]), (1.4, side, eback), (2.5, side), (2.9, rest[0]),
                   (11.0, rest[0]), (11.4, side, eback), (12.6, side), (13.0, rest[0])])
    hrr = track(t, [(0, rest[1]), (6.3, rest[1]), (6.65, (GX + 135, 1175), eback), (8.1, (GX + 135, 1175)), (8.5, rest[1]), (15.4, rest[1])])
    PA['hL'] = world_to_local(PA, hl); PA['hR'] = world_to_local(PA, hrr)
    s = S_AB
    # dentadura de la abuela: cerrada y abriéndose (bostezo) hasta 0,5 s; XL desde 10,3 s
    def ab_front(cx_):
        bun(cx_, hx, hy - hr - 16 * s, 28 * s)
        if t < 0.5:
            dent(cx_, amx, amy, DW, gap=0.04 + 0.25 * seg(t, 0.1, 0.46))
        elif t >= 10.3:
            k = clamp((t - 10.3) / 0.2); w = DXL * (1 + 0.1 * math.sin(k * math.pi))
            dent(cx_, amx, amy + 4, w, gap=0.05 + (0.14 * abs(math.sin((t - 10.5) * 9)) if t < 12.2 or t > 13.5 else 0.05))
    styled2(ctx, PA, z, front=ab_front)
    burst(ctx, hx + hr * 1.8, hy + hr * 0.55, t, 0.5, 90)
    # dentadura en vuelo: sale disparada hacia arriba a la derecha
    if 0.5 <= t < 1.2:
        k = 1 - (1 - clamp((t - 0.5) / 0.7)) ** 2; px = lerp(amx, hx + 760, k); py = lerp(amy, hy - 900, k)
        if math.hypot(px - amx, py - amy) > 330: speed_lines(ctx, px, py, 0.65, -0.75, L=130)
        dent(ctx, px, py, DW, rot=t * 12, gap=0.3)
    # ---------- nieta ----------
    if t > 2.25:
        XN, ph, amp = walker(t, X_NI)
        crouchN = track(t, [(0, 0), (4.66, 0), (4.75, 0.25, eout), (5.0, 0, eio), (8.55, 0), (9.3, 0.12), (9.4, 0), (9.5, 0.2, eout), (9.9, 0)])
        liftN = track(t, [(0, 0), (5.45, 0), (5.7, 34, eout), (5.95, 0, ein), (6.1, 18, eout), (6.3, 0, ein), (8.7, 0), (9.3, 10, eio), (9.4, 0, ein), (10.9, 0), (11.15, 40, eout), (11.4, 0, ein), (11.6, 0)])
        fn, bln = face_at(t, F_NI)
        PN = dict(kind='nieta', x=XN, s=S_NI, walk=ph, walk_amp=amp, crouch=crouchN + breath, lift=liftN, face=fn, blink=bln or blinkat(t, 2.9, 0.4),
                  colors={'hair_style': 'plain'}, rel=False, look=track(t, [(0, -0.8), (4.4, -0.8), (4.6, 0), (5.4, 0), (5.8, -0.8)]))
        (nx, ny), nr = head_world(PN)
        nmx, nmy = mouth_of(PN)
        restNL, restNR = (XN - 72, 1255), (XN + 72, 1255)
        hlN = track(t, [(0, restNL), (7.3, restNL), (7.6, (XN - 25, ny + nr + 40), eio), (8.4, (XN - 25, ny + nr + 40)), (8.7, restNL)])
        hrN = track(t, [(0, restNR), (7.3, restNR), (7.6, (XN + 25, ny + nr + 40), eio), (8.4, (XN + 25, ny + nr + 40)), (8.7, restNR)])
        PN['hL'] = world_to_local(PN, hlN); PN['hR'] = world_to_local(PN, hrN)
        sN = S_NI
        tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
        def ni_behind(cx_):
            for (px, py), sx in zip(tails, (-1, 1)): pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
        def ni_front(cx_):
            if 4.66 <= t < 9.4:   # la dentadura de la abuela, en la boca de la nieta (castañea al llegar)
                gp = 0.04 + (0.2 * abs(math.sin((t - 4.66) * 10)) if t < 5.4 else 0.0)
                dent(cx_, nmx, nmy + 2, DW, gap=gp)
        styled2(ctx, PN, z, behind=ni_behind, front=ni_front)
        if 4.0 <= t < 4.66:   # la dentadura cae desde la derecha hasta la boca de la nieta
            k = ein((t - 4.0) / 0.66); src = (nmx + 520, nmy - 700)
            px, py = lerp(src[0], nmx, k), lerp(src[1], nmy, k)
            speed_lines(ctx, px, py, -0.6, 0.8, n=3, L=90); dent(ctx, px, py, DW, rot=-t * 9, gap=0.3)
        burst(ctx, nx - nr * 1.2, ny + nr * 0.55, t, 9.4, 100)
        # vuelo de vuelta (la nieta bosteza): de su boca a la boca de la abuela, y crece
        if 9.4 <= t < 10.3:
            k = (t - 9.4) / 0.9; p = arc_path(eio(k) * 0.15 + k * 0.85, (nmx, nmy), (amx, amy + 4), -50)
            dent(ctx, p[0], p[1], lerp(DW, DXL, k), rot=math.sin(k * 6.28) * 0.5, gap=0.2)
        if 10.95 < t < 12.5:
            k = (t - 10.95) / 1.55
            for i in range(5):
                a = i * 1.26 + k * 2; star(ctx, hx + math.cos(a) * (hr * 1.9 + 50 * k), hy - 40 + math.sin(a) * (hr * 1.6 + 40 * k), 16 * (1 - k) + 5, hexc('#ffd84d', 1 - k))
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=41)
    s.song(mood='playful', chords='pop', bpm=124, t0=0.0, dur=DUR, gain=0.75)
    env = np.ones(s.N); sr = s.SR; low = 10 ** (-8 / 20)
    for t0, t1, _ in LINES:
        a, b = int((t0 - 0.15) * sr), min(s.N, int((t1 + 0.15) * sr)); ramp = int(0.15 * sr)
        seg_ = np.full(b - a, low); seg_[:ramp] = np.linspace(1, low, ramp); seg_[-ramp:] = np.linspace(low, 1, ramp)
        env[a:b] = np.minimum(env[a:b], seg_)
    s.L *= env; s.R *= env
    for name, tt, g in (('swoosh', 0.45, 0.1), ('pop', 0.5, 0.18), ('swoosh', 4.05, 0.08), ('pop', 4.66, 0.17), ('step', 4.9, 0.1), ('step', 5.1, 0.1),
                        ('swoosh', 9.38, 0.08), ('pop', 9.42, 0.16), ('pop', 10.3, 0.17), ('sparkle', 10.95, 0.22), ('chime', 13.5, 0.15)):
        s.sfx(name, tt, g)
    for k in range(4): s.sfx('step', 2.45 + k * 0.38, 0.08)
    s.save(path)

def write_script(base):
    what = ['la abuela, ya sin dentadura (el bostezo y la dentadura cohete son en 0,5 s), se lleva la mano junto a la cabeza, alucinada',
            'la dentadura cae desde arriba y aterriza en la boca de la nieta, que la hace castañear (4,66 s)',
            'la abuela la señala muy seria; la nieta sonríe con los dientes de la abuela y luego hace pucheros',
            'la nieta bosteza (9,4 s) y la dentadura vuela a la boca de la abuela, creciendo en el aire hasta llegar (10,3 s) dos tallas más grande',
            'primer plano final de la abuela con la dentadura XL, castañeando orgullosa']
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write('RUBBISH NARRADA · «La dentadura cohete» · abuela en primera persona · 15,4 s · 1080x1920 · 30 fps\n')
        f.write('El vídeo va SIN voz y SIN subtítulos: la voz la pone Jandrito con estos tiempos.\n\n')
        f.write('TONO DE VOZ (Jandrito): abuela pícara y seca, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa.\n')
        f.write('SIN VOZ antes de 1,15 s: el gag (bostezo + dentadura cohete en 0,5 s) va solo con el sonido.\n')
        f.write('Empieza cada frase en su segundo (±0,1 s) y acaba ANTES del «fin» (nunca después). «…» = pausa de ~0,3 s. Sin voz entre frases.\n\n')
        f.write('FRASES (inicio – fin · texto · qué se ve)\n')
        for (t0, t1, txt), w in zip(LINES, what): f.write(f'{t0:5.2f} – {t1:5.2f} s · {txt}\n                 ({w})\n')
        f.write('\nMÚSICA: playful/pop 124 bpm, baja 8 dB en cada frase. Efectos: bostezo 0,45-0,5 (swoosh+pop), caída 4,05 y aterrizaje 4,66,\n')
        f.write('bostezo de la nieta 9,38-9,42, pop al llegar la dentadura XL 10,30, sparkle 10,95, chime 13,5, pasos 2,45-3,6.\n')
        f.write('GAG: segundo 0,5 (la dentadura sale disparada). PORTADA: segundo 0,7 (dentadura volando junto a la abuela).\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/dr', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        contact_sheet(frame, DUR, '/tmp/hoja_dr.jpg', n=n, cols=6 if n > 12 else 4)
    else:
        write_script(base); audio('/tmp/dr.wav'); render(frame, base + '.mp4', DUR, wav='/tmp/dr.wav')
        import subprocess
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.mp4', '-i', '/tmp/dr.wav', '-map', '0:v', '-map', '1:a', '-af',
                        'volume=4.4dB,alimiter=limit=0.72:attack=4:release=80:level=false,aresample=44100', '-c:v', 'copy', '-c:a', 'aac',
                        '-b:a', '192k', '-shortest', '/tmp/dr_mix.mp4'], check=True); os.replace('/tmp/dr_mix.mp4', base + '.mp4')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.7, base + '_portada.jpg')
