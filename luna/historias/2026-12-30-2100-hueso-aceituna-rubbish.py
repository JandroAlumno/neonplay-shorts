"""30 dic · RUBBISH NARRADA de la abuela: «El hueso de aceituna». 15,4 s, gag a los 0,5 s (modelo: «El moño cohete»).
La abuela escupe un hueso de aceituna que rebota en el reloj, en la nevera y en la cabeza de su nieta; la nieta se venga escupiendo una aceituna ENTERA
que se le queda pegada a la abuela en la frente. Fotograma 0 = primer plano de la abuela con los mofletes hinchados justo antes del gag; el último plano
repite el encuadre (mofletes hinchados otra vez, con la aceituna en la frente).
Sin voz ni subtítulos: la voz la pone Jandrito con los tiempos de _guion.txt.
Render:  python3 luna/historias/2026-12-30-2100-hueso-aceituna-rubbish.py [stills t... | hoja | final]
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
INK, fill = G.INK, G.fill
styled2, burst, speed_lines, arc_path, head_world, puff = RB.styled2, RB.burst, RB.speed_lines, RB.arc_path, RB.head_world, RB.puff

DUR = 15.4
NAME = '2026-12-30-2100-hueso-aceituna-rubbish'
LINES = [
    (1.15, 3.05, 'Escupí un hueso. Error.'),
    (3.55, 5.55, 'Rebotó hasta mi nieta.'),
    (6.05, 7.55, 'Ella quiso vengarse.'),
    (9.75, 11.95, 'Me clavó una aceituna.'),
    (12.90, 14.30, 'Revancha.'),
]
S_AB, S_NI = 1.6, 1.8
GX, XN0 = 470, 860
X_NI = [(1.1, 1450), (2.3, XN0), (15.4, XN0)]
T_SPIT, T_CLOCK, T_FRIDGE, T_HEAD, T_SPIT2, T_STICK = 0.5, 1.0, 1.4, 2.45, 8.9, 9.45
CLOCK, FRIDGE = (1030, 300), (1272, 700)

def pit(ctx, x, y, rot, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#d9b27a')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    limb(ctx, [(-10, -3), (8, -3)], 3, '#b88a52'); ctx.restore()

def olive(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.save(); ctx.scale(1.12, 0.9); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#8fae3d')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    circle(ctx, r * 0.62, 0, r * 0.34, hexc('#e8455f')); ctx.arc(r * 0.62, 0, r * 0.34, 0, 2 * math.pi); ctx.set_line_width(3.5); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    ctx.save(); ctx.translate(-r * 0.4, -r * 0.35); ctx.rotate(-0.5); ctx.scale(r * 0.2, r * 0.11); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill(); ctx.restore()

def cheek_ball(ctx, x, y, r, sx, col):
    circle(ctx, x, y, r, hexc(col))
    ctx.arc(x, y, r, -0.9 if sx > 0 else math.pi - 0.2 - 0.0, 0.9 if sx > 0 else math.pi + 0.9 + 0.2) if False else None
    a0, a1 = (-1.0, 1.0) if sx > 0 else (math.pi - 1.0, math.pi + 1.0)
    ctx.arc(x, y, r, a0, a1); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#b9805c', 0.8)); ctx.stroke()

def ballistic(t, t0, p0, v0, g, yf):
    dt = max(0.0, t - t0); vy = v0[1]
    land = (-vy + math.sqrt(max(0.0, vy * vy - 2 * g * (p0[1] - yf)))) / g
    d = min(dt, land)
    return (p0[0] + v0[0] * d, min(yf, p0[1] + vy * d + 0.5 * g * d * d)), dt >= land

CAM = [(0.0, (3.1, 470, 960)), (0.45, (3.25, 470, 955)), (0.95, (2.1, 650, 900)), (1.6, (1.15, 860, 850)), (2.9, (1.2, 860, 880)),
       (3.6, (1.7, 770, 1000)), (5.0, (1.9, 800, 1010)), (6.0, (2.2, 810, 1020)), (8.3, (2.3, 815, 1015)), (8.85, (1.55, 665, 1000)),
       (9.8, (1.55, 640, 960)), (10.5, (2.2, 500, 940)), (11.8, (2.5, 480, 945)), (13.0, (2.9, 472, 950)), (13.6, (3.1, 470, 960)), (15.4, (3.1, 470, 960))]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM); z = math.exp(lz); sh = 0
    for t0, amp in ((T_SPIT, 16), (T_FRIDGE, 8), (T_HEAD, 10), (T_STICK, 14)):
        if t0 <= t < t0 + 0.4: sh += amp * (1 - (t - t0) / 0.4) * math.sin((t - t0) * 70)
    return z, x + sh / z, y + sh * 0.6 / z

F_AB = [(0, 'strain'), (0.55, 'wow'), (2.5, 'sad'), (4.0, 'wow'), (6.0, 'determined'), (9.5, 'wow'), (10.8, 'sad'), (12.6, 'determined'), (13.7, 'strain')]
F_NI = [(0, 'smile'), (2.5, 'wow'), (4.0, 'sad'), (4.55, 'determined'), (9.0, 'happy')]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    G.kitchen(ctx, t, 0.0, 0.5)
    if t >= T_CLOCK:   # el reloj se agrieta
        for a in (-0.4, 1.3, 2.6):
            limb(ctx, [(CLOCK[0], CLOCK[1]), (CLOCK[0] + math.cos(a) * 30, CLOCK[1] + math.sin(a) * 30), (CLOCK[0] + math.cos(a + 0.4) * 52, CLOCK[1] + math.sin(a + 0.4) * 52)], 4, INK)
    if t >= T_FRIDGE:  # abolladura en la nevera
        circle(ctx, FRIDGE[0] + 10, FRIDGE[1], 24, hexc('#c9d3da')); ctx.arc(FRIDGE[0] + 10, FRIDGE[1], 24, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*hexc('#8b97a1')); ctx.stroke()
    breath = 0.015 * math.sin(t * 2.4)
    # ---------- abuela ----------
    fa, bl = face_at(t, F_AB)
    cheek = track(t, [(0, 1.0), (0.46, 1.0, ein), (0.5, 0), (12.9, 0), (13.5, 1.0, eout), (15.4, 1.0)])
    crouch = track(t, [(0, 0), (T_STICK, 0), (T_STICK + 0.08, 0.16, eout), (T_STICK + 0.5, 0, eio), (15.4, 0)])
    PA = dict(kind='abuela', x=GX, s=S_AB, crouch=max(0, crouch + breath), face=fa, blink=bl or blinkat(t, 3.3, 1.6),
              colors={'hair_style': 'plain'}, rel=False, look=track(t, [(0, 0), (2.3, 0), (2.7, 0.9), (15.4, 0.9)]),
              sweat=t + 0.3 if 2.4 < t < 5.5 else 0)
    (hx, hy), hr = head_world(PA)
    rest_l, rest_r = (GX - 100, 1262), (GX + 100, 1262)
    side = (hx - hr - 46, hy - 10)
    hand_l = track(t, [(0, rest_l), (T_STICK + 0.4, rest_l), (T_STICK + 0.8, side, eback), (11.9, side), (12.4, rest_l)]) if t > T_STICK else rest_l
    PA['hL'] = world_to_local(PA, hand_l); PA['hR'] = world_to_local(PA, rest_r)
    s = S_AB
    def ab_front(cx_):
        RB.bun(cx_, hx, hy - hr - 16 * s, 28 * s)
        if cheek > 0:
            for sx in (-1, 1): cheek_ball(cx_, hx + sx * hr * 0.8, hy + hr * 0.34, hr * (0.2 + 0.14 * cheek), sx, '#f3c6a5')
        if t >= T_STICK: olive(cx_, hx + 6, hy - hr * 0.70, 23, rot=0.15)
    styled2(ctx, PA, z, front=ab_front)
    if 0.5 <= t < 0.95: puff(ctx, hx + hr * 1.5, hy - hr * 0.2, t, 0.5, 34)
    # ---------- nieta ----------
    XN, ph, amp = walker(t, X_NI)
    crouchN = track(t, [(0, 0), (T_HEAD, 0), (T_HEAD + 0.08, 0.22, eout), (T_HEAD + 0.5, 0, eio), (4.5, 0), (4.6, 0.1, eout), (4.9, 0, eio), (T_SPIT2 - 0.05, 0), (T_SPIT2 + 0.05, 0.14, eout), (T_SPIT2 + 0.4, 0, eio)])
    fn, bln = face_at(t, F_NI)
    PN = dict(kind='nieta', x=XN, s=S_NI, walk=ph if amp > 0.05 else None, walk_amp=amp, crouch=crouchN + breath, face=fn,
              blink=bln or blinkat(t, 2.9, 0.4), colors={'hair_style': 'plain'}, rel=False,
              look=track(t, [(0, -0.2), (2.4, -0.2), (3.0, 0.0), (4.4, 0.0), (4.7, -0.9), (15.4, -0.9)]))
    (nx, ny), nr = head_world(PN)
    restNL, restNR = (XN - 72, 1255), (XN + 72, 1255)
    pocket = (XN + 62, 1330); mouth_c = (nx + 4, ny + nr * 0.5)
    hand_n = track(t, [(0, restNR), (4.4, restNR), (4.65, pocket, eio), (5.0, mouth_c, eio), (5.12, mouth_c), (5.5, restNR, eio), (15.4, restNR)])
    PN['hL'] = world_to_local(PN, restNL); PN['hR'] = world_to_local(PN, hand_n)
    sN = S_NI
    tails = [(nx + sx * (nr + 6 * sN), ny - 10 * sN) for sx in (-1, 1)]
    blow = seg(t, 5.2, 8.7) - seg(t, T_SPIT2, T_SPIT2 + 0.1)
    def ni_behind(cx_):
        for (px, py), sx in zip(tails, (-1, 1)): RB.pigtail(cx_, px, py, 20 * sN, rot=sx * 0.2)
    def ni_front(cx_):
        if blow > 0:
            for sx in (-1, 1): cheek_ball(cx_, nx + sx * nr * 0.8, ny + nr * 0.3, nr * (0.16 + 0.12 * blow), sx, '#f6cfb2')
    if t > 1.0: styled2(ctx, PN, z, behind=ni_behind, front=ni_front)
    if 4.65 <= t < 5.12: olive(ctx, hand_n[0], hand_n[1] - 8, 16, rot=t * 3)
    if T_HEAD <= t < 4.2:   # estrellitas sobre la cabeza
        for i in range(3):
            a = t * 5 + i * 2.1; star(ctx, nx + math.cos(a) * nr * 0.9, ny - nr - 16 + math.sin(a) * 14, 14, hexc('#ffd84d', 1 - seg(t, 3.6, 4.2)))
    # ---------- el hueso: reloj, nevera, cabeza de la nieta, suelo ----------
    S0 = (hx + hr * 0.55, hy + hr * 0.42); HEADTOP = (nx + 6, ny - nr * 0.9)
    pp = None
    if T_SPIT <= t < T_CLOCK: pp = (lerp(S0[0], CLOCK[0], (t - T_SPIT) / (T_CLOCK - T_SPIT)), lerp(S0[1], CLOCK[1], (t - T_SPIT) / (T_CLOCK - T_SPIT)))
    elif T_CLOCK <= t < T_FRIDGE: k = (t - T_CLOCK) / (T_FRIDGE - T_CLOCK); pp = (lerp(CLOCK[0], FRIDGE[0], k), lerp(CLOCK[1], FRIDGE[1], k))
    elif T_FRIDGE <= t < T_HEAD: pp = arc_path((t - T_FRIDGE) / (T_HEAD - T_FRIDGE), FRIDGE, HEADTOP, 150)
    elif T_HEAD <= t: pp, landed = ballistic(t, T_HEAD, HEADTOP, (-150, -520), 2600, FLOOR - 14)
    if pp is not None:
        if T_SPIT <= t < T_HEAD:
            prev = pp
            ang = -t * 25
            speed_lines(ctx, pp[0], pp[1], 1, -0.3, n=3, L=60) if 0.8 < t < T_CLOCK else None
        pit(ctx, pp[0], pp[1], t * 14 if (t < T_HEAD or not landed) else 0.3, 1.0)
    burst(ctx, CLOCK[0], CLOCK[1] + 90, t, T_CLOCK, 80)
    burst(ctx, FRIDGE[0] + 70, FRIDGE[1], t, T_FRIDGE, 80)
    burst(ctx, nx + nr * 1.1, ny - nr * 0.9, t, T_HEAD, 70)
    # ---------- aceituna entera: sale de la boca de la nieta y se clava en la frente de la abuela ----------
    if T_SPIT2 <= t < T_STICK:
        k = (t - T_SPIT2) / (T_STICK - T_SPIT2)
        M = (nx - nr * 0.4, ny + nr * 0.42); F = (hx + 6, hy - hr * 0.76)
        p = arc_path(eio(k) * 0.2 + k * 0.8, M, F, 60)
        speed_lines(ctx, p[0], p[1], -1, 0, n=4, L=110)
        olive(ctx, p[0], p[1], 25, rot=t * 16)
        puff(ctx, nx - nr * 0.6, ny + nr * 0.4, t, T_SPIT2, 40)
    if T_STICK <= t < T_STICK + 0.4: burst(ctx, hx + hr * 1.15, hy - hr * 0.95, t, T_STICK, 90)
    G.light_beam(ctx, t)
    G.foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.05); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.05)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=51)
    s.song(mood='playful', chords='pop', bpm=124, t0=0.0, dur=DUR, gain=0.75)
    env = np.ones(s.N); sr = s.SR; low = 10 ** (-8 / 20)
    for t0, t1, _ in LINES:
        a, b = int((t0 - 0.15) * sr), min(s.N, int((t1 + 0.15) * sr)); ramp = int(0.15 * sr)
        seg_ = np.full(b - a, low); seg_[:ramp] = np.linspace(1, low, ramp); seg_[-ramp:] = np.linspace(low, 1, ramp)
        env[a:b] = np.minimum(env[a:b], seg_)
    s.L *= env; s.R *= env
    for name, tt, g in (('swoosh', 0.45, 0.1), ('pop', 0.5, 0.18), ('pop', T_CLOCK, 0.12), ('thud', T_FRIDGE, 0.14), ('swoosh', 1.7, 0.07), ('thud', T_HEAD, 0.18),
                        ('sparkle', 2.55, 0.12), ('pop', 4.65, 0.12), ('swoosh', T_SPIT2 - 0.02, 0.1), ('pop', T_SPIT2, 0.16), ('thud', T_STICK, 0.2), ('pop', T_STICK + 0.02, 0.14),
                        ('chime', 13.0, 0.13)):
        s.sfx(name, tt, g)
    for k in range(3): s.sfx('step', 1.3 + k * 0.36, 0.08)
    s.save(path)

def write_script(base):
    what = ['(solo suena el gag: a 0,5 s la abuela escupe un hueso de aceituna que rebota en el reloj 1,0 s y en la nevera 1,4 s; cae sobre la nieta que acaba de entrar)',
            'el hueso le da en la cabeza a la nieta (2,45 s): estrellitas sobre su cabeza, cara de enfado; saca una aceituna del bolsillo (4,65 s)',
            'la nieta, con la aceituna en la boca, hincha los mofletes cada vez más y apunta a su abuela',
            'a 8,9 s la nieta escupe la aceituna ENTERA y se le clava a la abuela en la frente a 9,45 s; la abuela se toca el lado de la cabeza',
            'primer plano final de la abuela con la aceituna en la frente, mofletes hinchados otra vez y mirada decidida (mismo encuadre que el fotograma 0)']
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write('RUBBISH NARRADA · «El hueso de aceituna» · la ABUELA cuenta en primera persona · 15,4 s · 1080x1920 · 30 fps\n')
        f.write('El vídeo va SIN voz y SIN subtítulos: la voz la pone Jandrito con estos tiempos.\n\n')
        f.write('VOZ (una sola): ABUELA = voz de CHICA, seca y pícara, como quien cuenta una tontería muy en serio; frases cortas, sin alargarlas, sin risa.\n')
        f.write('SIN VOZ antes de 1,15 s: el gag (hueso disparado a 0,5 s, rebote en el reloj y la nevera) va solo con el sonido.\n')
        f.write('Empieza cada frase en su segundo (±0,1 s) y acaba ANTES del «fin» (nunca después). Sin voz entre frases. La última acaba a 14,30 s (el vídeo dura 15,4 s).\n\n')
        f.write('FRASES (quién · inicio – fin · texto · qué se ve · tono)\n')
        tonos = ['seca, resignada', 'seca, con un suspiro', 'pícara, bajando la voz', 'seca, incrédula', 'una sola palabra, pícara y desafiante']
        for (t0, t1, txt), w, to in zip(LINES, what, tonos): f.write(f'ABUELA (voz de chica) · {t0:5.2f} – {t1:5.2f} s · {txt}\n                 (se ve: {w}) · tono: {to}\n')
        f.write('\nMÚSICA: playful/pop 124 bpm, baja 8 dB en cada frase. Efectos: swoosh+pop del gag 0,45-0,5, golpes en el reloj 1,0 y la nevera 1,4, bonk en la nieta 2,45,\n')
        f.write('sparkle 2,55, pop del bolsillo 4,65, escupitajo 8,9 (swoosh+pop), clavada 9,45, chime 13,0, pasos 1,3-2,3.\n')
        f.write('GAG: segundo 0,5 (el hueso sale disparado). REMATE: segundos 8,9-9,45 (la aceituna entera se le clava en la frente). PORTADA: segundo 0,9 (mejor, ver nota).\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/w/ol', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        contact_sheet(frame, DUR, '/tmp/w/hoja_ol.jpg', n=n, cols=6 if n > 12 else 4)
    else:
        write_script(base); audio('/tmp/w/ol.wav'); render(frame, base + '.mp4', DUR, wav='/tmp/w/ol.wav')
        import subprocess
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.mp4', '-i', '/tmp/w/ol.wav', '-map', '0:v', '-map', '1:a', '-af',
                        'volume=4.8dB,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=44100', '-c:v', 'copy', '-c:a', 'aac',
                        '-b:a', '192k', '-shortest', '/tmp/w/ol_mix.mp4'], check=True); os.replace('/tmp/w/ol_mix.mp4', base + '.mp4')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.9, base + '_portada.jpg')
