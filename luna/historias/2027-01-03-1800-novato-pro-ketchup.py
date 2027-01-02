"""3 ene 18:00 · NOVATO vs PRO con voces: echar ketchup a un perrito. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con esfuerzo y sudor, bote de ketchup boca abajo sobre su perrito);
a 0,5 s el bote «eructa» y lo salpica todo (chorros de ketchup hacia arriba y a los lados). La pro hace un zigzag limpio con un apretón suave; el novato se rinde, ve el truco, lo copia (poco y moviendo la mano) y le sale.
Último plano = encuadre del fotograma 0, con el perrito con su zigzag y el novato feliz. Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-03-1800-novato-pro-ketchup.py [stills t... | hoja | final]"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
sp = importlib.util.spec_from_file_location('bote', os.path.join(HERE, '2027-01-02-2100-novato-pro-bote.py'))
BO = importlib.util.module_from_spec(sp); sp.loader.exec_module(BO)
mano, hace_idea, INKC, rrect = BO.mano, BO.hace_idea, BO.INKC, BO.rrect
DUR = 18.0
NAME = '2027-01-03-1800-novato-pro-ketchup'
NX, PX = 545, 520
TIPX, TIPY = 45, -158            # boquilla del bote (local) sobre el perrito
HDX, HDY = -15, -140             # centro del perrito (local)
KRED = '#e0202e'
LINES = [
    (1.15, 2.75, 'NOVATO', '¡Se disparó el ketchup!', 'novato en primer plano, sudando; el bote acaba de escupir ketchup hacia arriba y a los lados (0,5 s)', 'quejica, sin aire'),
    (3.35, 4.75, 'PRO', 'Suave, sin drama.', 'la pro (a la derecha) ha hecho un zigzag limpio de ketchup sobre su perrito con un apretón suave y moviendo la mano', 'seca, sin mirarle'),
    (5.60, 7.30, 'NOVATO', 'Soy un volcán, lo sé.', 'el novato se deja caer al suelo con el bote y el perrito, hundido y con lágrima', 'hundido, quejica'),
    (10.40, 11.95, 'PRO', 'Apretar poco y mover.', 'el novato tiene una idea, recoge el perrito y el bote; la pro sonríe mostrando su zigzag', 'seca, sin darle importancia'),
    (14.45, 15.60, 'NOVATO', '¿Solo eso?', 'el novato sostiene su perrito con un zigzag perfecto, alucinado', 'sorprendido, alegre'),
    (16.10, 17.15, 'PRO', 'Solo eso.', 'la pro asiente con el pulgar arriba', 'seca, un punto pícara'),
]

def bottle(ctx, x, y, rot=math.pi, s=0.75, sq=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * (1 + 0.05 * sq), s * (1 - 0.06 * sq))
    rrect(ctx, -34, -62, 68, 124, 24); ctx.set_source_rgba(*hexc(KRED)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    rrect(ctx, -26, -18, 52, 44, 6); ctx.set_source_rgba(*hexc('#fff6df')); ctx.fill()
    circle(ctx, 0, 4, 9, hexc(KRED))
    rrect(ctx, -14, -90, 28, 32, 6); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    ctx.restore()

def zig(x0, x1, k, n=9):
    pts = []
    for i in range(int(n * k) + 2):
        f = min(1.0, i / n) if i / n <= k else k
        pts.append((lerp(x0, x1, f), -10 if i % 2 else 10))
        if i / n > k: break
    return pts

def hotdog(ctx, x, y, k=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -85, -20, 170, 44, 20); ctx.set_source_rgba(*hexc('#e8b064')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    rrect(ctx, -94, -14, 188, 26, 13); ctx.set_source_rgba(*hexc('#d9563c')); ctx.fill_preserve(); ctx.set_line_width(5); ctx.stroke()
    if k > 0:
        pts = zig(60, -70, k)
        ctx.move_to(pts[0][0], pts[0][1] - 1)
        for px_, py_ in pts[1:]: ctx.line_to(px_, py_ - 1)
        ctx.set_line_width(9); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hexc(KRED)); ctx.stroke()
    ctx.restore()

# partículas de ketchup del gag (semilla fija)
PARTS = []
for i in range(16):
    sg = -1 if i % 2 == 0 else 1
    PARTS.append((sg * (140 + 30 * ((i * 7) % 6)), -540 - 30 * ((i * 5) % 7), 0.5 + 0.012 * i))
def spray(ctx, x0, y0, t, floor_y):
    for vx, vy, ts in PARTS:
        q = t - ts
        if q < 0: continue
        px = x0 + vx * q; py = y0 + vy * q + 1100 * q * q
        if py < floor_y: circle(ctx, px, py, 18, hexc(KRED))
        else:
            ctx.save(); ctx.translate(px, floor_y + 10); ctx.scale(1, 0.3); circle(ctx, 0, 0, 22, hexc(KRED)); ctx.restore()

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    JX, JY = NX + TIPX, FLOOR + TIPY - 64
    HD = (NX + HDX, FLOOR + HDY)
    FLH, FLB = (NX + 120, FLOOR - 26), (NX + 240, FLOOR - 40)
    if t < 5.0:
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5) if t < 0.6 else 0
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        held = t < 4.2; x = NX + math.sin(t * 14) * 2
        wob = math.sin(t * 22) * 4 if (held and t < 0.5) else 0
        person(ctx, dict(kind='hombre', x=x, crouch=(0.1 + 0.04 * math.sin(t * 20)) if held else 0.0,
                         face='strain' if t < 0.5 else ('wow' if t < 3.0 else 'sad'), sweat=t * 0.6, shake=math.sin(t * 38) * 2 if (held and t < 0.5) else 0,
                         hL=(-80, -140) if held else (-70, -100), hR=(TIPX, -226 + wob) if held else (70, -100), rel=False))
        fall = seg(t, 4.2, 4.7)
        if held:
            hotdog(ctx, HD[0], HD[1]); bottle(ctx, JX, JY + wob, sq=0.6 if 0.45 < t < 0.7 else 0.0)
            mano(ctx, x - 80, FLOOR - 140); mano(ctx, x + TIPX, FLOOR - 226 + wob)
        else:
            hotdog(ctx, lerp(HD[0], FLH[0], fall), lerp(HD[1], FLH[1], fall * fall), rot=fall * 0.1)
            bottle(ctx, lerp(JX, FLB[0], fall), lerp(JY, FLB[1], fall * fall), rot=math.pi + fall * (1.5 - math.pi))
        spray(ctx, NX + TIPX, FLOOR + TIPY, t, FLOOR)
    elif t < 10.0:
        lt = t - 5.0
        cam(2.0, 760, 560); living(ctx, t)
        spray(ctx, NX + TIPX, FLOOR + TIPY, t, FLOOR)
        sad = lt > 1.0
        person(ctx, dict(kind='hombre', x=NX - 10, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'wow', sweat=t * 0.6, tear=lt if sad else 0,
                         hL=(-60, -120) if sad else (-70, -100), hR=(60, -120) if sad else (70, -100), rel=False))
        hotdog(ctx, FLH[0], FLH[1], rot=0.1); bottle(ctx, FLB[0], FLB[1], rot=1.5)
    elif t < 15.0:
        lt = t - 10.0
        cam(1.9, 760, 560); living(ctx, t)
        spray(ctx, NX + TIPX, FLOOR + TIPY, t, FLOOR)
        up = seg(lt, 1.6, 2.4); pick = seg(lt, 2.0, 2.7)
        kk = seg(lt, 2.9, 4.2); back = seg(lt, 4.3, 4.7)
        bx = lerp(TIPX, -85, kk) if lt < 4.3 else lerp(-85, TIPX, back)
        face = 'sad' if lt < 0.8 else ('wow' if lt < 2.4 else ('determined' if lt < 4.3 else 'happy'))
        px = NX - 10 * (1 - up)
        hl = (lerp(-60, -80, pick), lerp(-120, -140, pick)); hr = (lerp(60, bx, pick), lerp(-120, -226, pick))
        person(ctx, dict(kind='hombre', x=px, crouch=0.55 * (1 - up), y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                         hL=hl, hR=hr, rel=False))
        hace_idea(ctx, NX + 30, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        hd = (lerp(FLH[0], px + HDX, pick), lerp(FLH[1], FLOOR + HDY, pick)); bt = (lerp(FLB[0], px + bx, pick), lerp(FLB[1], FLOOR - 222, pick))
        hotdog(ctx, hd[0], hd[1], k=kk, rot=lerp(0.1, 0.0, pick))
        bottle(ctx, bt[0], bt[1], rot=lerp(1.5, math.pi, pick), sq=0.6 if 2.9 < lt < 4.2 else 0.0)
        if lt > 2.3:
            mano(ctx, px + hl[0], FLOOR + hl[1]); mano(ctx, px + hr[0], FLOOR + hr[1])
        if lt > 4.3:
            for i in range(5): star(ctx, px + math.cos(i * 1.26 + t * 3) * 150 * seg(lt, 4.3, 4.6), FLOOR - 400 + math.sin(i * 1.26 + t * 3) * 110 * seg(lt, 4.3, 4.6), 14, hexc('#ffd84d', 1 - seg(lt, 4.8, 5.0)))
    else:
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 3.0), 760, 540); living(ctx, t)
        x = NX
        person(ctx, dict(kind='hombre', x=x, face='happy', blink=blinkat(t), look=0.2, hL=(-80, -140), hR=(TIPX, -226), rel=False))
        hotdog(ctx, NX + HDX, FLOOR + HDY, k=1.0); bottle(ctx, NX + TIPX, FLOOR + TIPY - 64)
        mano(ctx, x - 80, FLOOR - 140); mano(ctx, x + TIPX, FLOOR - 226)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.0 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, 560, 800 + z * 350); living(ctx, t)
    kd = seg(t, 0.5, 2.3); back = seg(t, 2.4, 2.8)
    bx = lerp(TIPX, -85, kd) if t < 2.4 else lerp(-85, TIPX, back)
    demo = 0.5 < t < 2.4
    sq = (0.5 + 0.5 * math.sin(t * 14)) * 0.6 if demo else 0.0
    person(ctx, dict(kind='mujer', x=PX, face='smile' if t < 5 else 'happy', blink=blinkat(t), look=0.5, hL=(-80, -140), hR=(bx, -226), rel=False, thumb=False))
    hotdog(ctx, PX + HDX, FLOOR + HDY, k=kd if t < 2.4 else 1.0)
    bottle(ctx, PX + bx, FLOOR - 222, sq=sq)
    mano(ctx, PX - 80, FLOOR - 140); mano(ctx, PX + bx, FLOOR - 226)
    if t > 15.0:
        for i in range(6):
            q = ((t - 15.0) * 0.5 + i / 6) % 1.0; heart(ctx, PX - 20 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=59)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    voz.duck(s, [(a, b) for a, b, *_ in LINES])
    for n, at, g in (('swoosh', 0.45, .08), ('pop', 0.5, .2), ('pop', 0.62, .1), ('thud', 1.3, .1), ('sparkle', 1.6, .12), ('sparkle', 2.3, .12), ('thud', 4.5, .16), ('thud', 6.2, .16),
                     ('pop', 10.9, .14), ('step', 12.0, .08), ('swoosh', 12.9, .08), ('swoosh', 13.4, .06), ('sparkle', 14.3, .15), ('chime', 15.0, .18), ('sparkle', 16.4, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'NOVATO vs PRO con voces · «El ketchup»', DUR, LINES,
              {'NOVATO': 'voz de HOMBRE, presumida y luego quejica', 'PRO': 'voz de MUJER, seca y pícara'},
              'PANTALLA PARTIDA con las etiquetas NOVATO (izquierda) y PRO (derecha), únicas palabras en pantalla. MÚSICA: playful 112 bpm → calm 84 (10 s) → upbeat 108 (15 s); baja 8 dB en cada frase.\n'
              'Efectos: pop 0,5 (el bote escupe ketchup); zigzag de la pro 0,5-2,3 (sparkle 1,6 y 2,3); golpes 4,5 y 6,2; idea 10,9; zigzag del novato 12,9-14,2; sparkle 14,3; chime 15,0.',
              'GANCHO: fotograma 0 (el novato en apuros con el bote sobre su perrito; escupe ketchup a 0,5 s). REMATE: segundo 14,3 (zigzag limpio del novato). FINAL: segundo 15,0 (mismo encuadre del 0, feliz con el zigzag). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/ke', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_ke.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/ke')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
