"""27 dic 12:00 · EMOCIONAL. Gancho: problema instantáneo con SUSTO en la cara (el ascensor se para): cara enorme de la abuela (zoom 4,3, ocupa más de la mitad del ancho) con las manos en las mejillas, sudor y luz roja parpadeando en el fotograma 0.
Intenta los botones y la alarma, la nieta llora; la abuela se agacha y le enseña a jugar a las palmas hasta que las dos ríen; el ascensor arranca y se abren las puertas. Último plano = encuadre del fotograma 0, ahora feliz, mejilla con mejilla con la nieta en brazos."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
AX, NX = 560, 430          # abuela y nieta en el encuadre del fotograma 0
PX = AX + 150              # panel de botones

def cam(ctx, z, cx, ys=740, hc=-338):
    camera(ctx, z, cx, ys - z * hc)      # la cabeza de la abuela queda en y=ys de la pantalla

def ascensor(ctx, t, op=0.0, stuck=1.0):
    g = cairo.LinearGradient(0, 0, 0, FLOOR); g.add_color_stop_rgba(0, *hexc('#7c88a6')); g.add_color_stop_rgba(1, *hexc('#5d6988'))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    for i in range(-6, 14):
        ctx.move_to(i * 150, -800); ctx.line_to(i * 150, FLOOR); ctx.set_line_width(4); ctx.set_source_rgba(*hexc('#6a7694')); ctx.stroke()
    ctx.rectangle(-800, FLOOR - 380, W + 1600, 14); ctx.set_source_rgba(*hexc('#dfe3ec')); ctx.fill()
    # puertas (se abren hacia los lados) con luz cálida detrás
    fx0, fx1, fy0 = 400, 680, FLOOR - 900
    gl = cairo.LinearGradient(0, fy0, 0, FLOOR); gl.add_color_stop_rgba(0, *hexc('#fff6c9')); gl.add_color_stop_rgba(1, *hexc('#ffd98a'))
    ctx.rectangle(fx0, fy0, fx1 - fx0, 900); ctx.set_source(gl); ctx.fill()
    d = 140 * op
    ctx.save(); ctx.rectangle(fx0, fy0, fx1 - fx0, 900); ctx.clip()
    for (a, b) in ((fx0 - d, 540 - d), (540 + d, fx1 + d)):
        ctx.rectangle(a, fy0, b - a, 900); ctx.set_source_rgba(*hexc('#7f8aa6')); ctx.fill()
        ctx.rectangle(a + 8, fy0 + 8, b - a - 16, 884); ctx.set_source_rgba(*hexc('#8f9ab6')); ctx.fill()
    ctx.restore()
    ctx.rectangle(fx0, fy0, fx1 - fx0, 900); ctx.set_line_width(14); ctx.set_source_rgba(*hexc('#6f788d')); ctx.stroke()
    # lámpara de aviso: roja parpadeando si está atascado, verde si se mueve
    lc = '#ff3b3b' if stuck > 0 else '#4be08a'
    pul = 0.5 + 0.5 * math.sin(t * 11) if stuck > 0 else 1.0
    circle(ctx, 700, FLOOR - 1000, 70, hexc(lc, 0.25 * pul)); circle(ctx, 700, FLOOR - 1000, 26, hexc(lc, 0.5 + 0.5 * pul))
    # panel de botones
    ctx.rectangle(PX - 38, FLOOR - 520, 76, 330); ctx.set_source_rgba(*hexc('#2b2e3a')); ctx.fill()
    for r in range(4):
        for c in range(2): circle(ctx, PX - 16 + c * 32, FLOOR - 480 + r * 44, 12, hexc('#dfe3ec'))
    circle(ctx, PX, FLOOR - 270, 15, hexc('#ff3b3b'))
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#5d6477')); ctx.fill()
    ctx.save(); ctx.translate(540, FLOOR + 90); ctx.scale(1, 0.2); circle(ctx, 0, 0, 520, hexc('#e8455f', 0.35)); ctx.restore()

def tinte(ctx, col, a):
    if a > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.fill()

def bombilla(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def frame(ctx, t):
    ctx.save(); red = 0.0; dark = 0.0; warm = 0.0
    if t < 3.6:         # GANCHO: susto, el ascensor se para; intenta los botones
        z = lerp(4.3, 2.7, seg(t, 0.45, 1.35)); sh = math.sin(t * 55) * 10 * clamp(1 - t / 0.6)
        cam(ctx, z, AX + sh, 740 + sh); ascensor(ctx, t, 0, 1)
        press = seg(t, 1.0, 1.5)
        hR = (lerp(78, 150, press), lerp(-312, -330, press) + (math.sin(t * 16) * 14 if t > 1.5 else 0))
        person(ctx, dict(kind='abuela', x=AX, face='wow', sweat=t, look=0.0, shake=math.sin(t * 50) * 3 * clamp(1 - t / 1.0), hL=(-78, -312), hR=hR, rel=False))
        person(ctx, dict(kind='nieta', x=NX - 20, s=1.2, face='sad', tear=t * 1.3 + 0.2, shake=math.sin(t * 40) * 2, hL=(70, -100), hR=(88, -112), rel=False))
        red = 0.2 * (0.5 + 0.5 * math.sin(t * 9)); dark = 0.5 if (1.3 < t < 1.45 or 2.2 < t < 2.35) else 0.0
    elif t < 7.6:       # sigue atascado: sacudida, pulsa la alarma, nadie contesta; abraza a la nieta
        lt = t - 3.6; jolt = math.sin((lt - 1.0) * 30) * 22 * math.exp(-(lt - 1.0) * 5) if lt > 1.0 else 0
        cam(ctx, lerp(2.7, 2.95, lt / 4.0), 540, 740 + jolt); ascensor(ctx, t, 0, 1)
        alarm = lt < 1.9; hug = seg(lt, 2.2, 3.0)
        hR = (150, -235 + abs(math.sin(lt * 7)) * 22) if alarm else (lerp(150, -70, hug), lerp(-235, -190, hug))
        person(ctx, dict(kind='abuela', x=AX + 20 * hug, crouch=0.25 * hug, face='strain' if alarm else 'sad', sweat=t if alarm else 0, tear=t if not alarm else 0, look=0.5,
                         hL=(-90, -290) if alarm else (lerp(-90, -105, hug), lerp(-290, -200, hug)), hR=hR, rel=False))
        person(ctx, dict(kind='nieta', x=lerp(NX, 470, hug), s=1.2, face='sad', tear=t * 1.4, shake=math.sin(t * 30) * 2, hL=(70, -100), hR=(88, -112), rel=False))
        red = 0.2 * (0.5 + 0.5 * math.sin(t * 9)); dark = 0.5 if (lt % 1.3) < 0.12 else 0.0
    elif t < 12.0:      # giro: se agacha y le enseña a jugar a las palmas
        lt = t - 7.6
        cam(ctx, lerp(2.5, 3.0, seg(lt, 0, 4.4)), 545, 760); ascensor(ctx, t, 0, 1)
        phi = max(0.0, lt - 0.6) * 3.0; c = abs(math.sin(phi * math.pi)) if lt > 0.6 else 1.0; d = 34 * c
        fa = 'wow' if lt < 0.5 else ('smile' if lt < 2.6 else 'happy')
        person(ctx, dict(kind='abuela', x=620, crouch=0.5, face=fa, blink=blinkat(t), look=-0.8, hL=(-72 - d, -218), hR=(-72 + d, -218), rel=False))
        fn = 'sad' if lt < 1.0 else ('wow' if lt < 2.3 else 'happy')
        person(ctx, dict(kind='nieta', x=470, s=1.2, face=fn, tear=t * 1.1 if lt < 1.0 else 0, blink=blinkat(t, 2.2) if lt > 1.0 else False, look=0.6,
                         hL=(62 - d * 0.8, -150), hR=(62 + d * 0.8, -150), rel=False))
        bombilla(ctx, 620, FLOOR - 560, seg(lt, 0.0, 0.2) * (1 - seg(lt, 0.4, 0.6)))
        if lt > 0.7 and c < 0.1:
            for i in range(6):
                a = -math.pi / 2 + (i - 2.5) * 0.35; limb(ctx, [(545 + math.cos(a) * 30, FLOOR - 220 + math.sin(a) * 30), (545 + math.cos(a) * 58, FLOOR - 220 + math.sin(a) * 58)], 5, '#ffd84d')
        red = 0.2 * (0.5 + 0.5 * math.sin(t * 9)) * (1 - seg(lt, 0.8, 2.0)); warm = 0.12 * seg(lt, 0.8, 2.0)
    elif t < 15.4:      # se ríen y bailan; el ascensor arranca y se abren las puertas sin que se den cuenta
        lt = t - 12.0; op = seg(lt, 1.3, 2.2); stuck = 1.0 if lt < 1.0 else 0.0
        cam(ctx, 2.7, 545, 760); ascensor(ctx, t, op, stuck)
        c = abs(math.sin(lt * 3 * math.pi + 1.2)); d = 34 * c; bounce = abs(math.sin(lt * 7)) * 30
        noticed = lt > 2.6
        person(ctx, dict(kind='abuela', x=620, y=FLOOR - bounce * 0.5, crouch=0.3, face='wow' if noticed else 'happy', look=0.0 if noticed else -0.8, blink=blinkat(t),
                         hL=(-72 - d, -225) if not noticed else (-90, -300), hR=(-72 + d, -225) if not noticed else (92, -300), rel=False))
        person(ctx, dict(kind='nieta', x=470, y=FLOOR - bounce, s=1.2, face='wow' if noticed else 'happy', look=0.6, hL=(62 - d * 0.8, -150), hR=(62 + d * 0.8, -150), rel=False))
        if lt > 1.3:
            for i in range(5): star(ctx, 540 + math.cos(i * 1.26 + t * 3) * 180 * seg(lt, 1.3, 1.9), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 120 * seg(lt, 1.3, 1.9), 15 * (1 - seg(lt, 2.6, 3.4)), hexc('#ffd84d'))
        warm = 0.14
    else:               # BUCLE: encuadre del fotograma 0, ahora feliz y con la nieta en brazos
        lt = t - 15.4
        cam(ctx, lerp(2.7, 4.3, seg(lt, 0, 1.2)) - 0.4 * seg(lt, 1.6, 4.6), lerp(545, 508, seg(lt, 0, 1.2)), 740); ascensor(ctx, t, 1.0, 0)
        person(ctx, dict(kind='abuela', x=AX + 15, face='happy', blink=blinkat(t), look=-0.3, hL=(-70, -190), hR=(60, -190), rel=False))
        person(ctx, dict(kind='nieta', x=440, s=1.2, lift=lerp(0, 92, seg(lt, 0, 0.9)), face='happy', blink=blinkat(t, 2.3), look=0.2, hL=(40, -110), hR=(60, -120), rel=False))
        if lt > 0.8:
            for i in range(5):
                k = (lt * 0.45 + i / 5) % 1.0; heart(ctx, AX - 150 + i * 80 + math.sin(k * 6 + i) * 16, FLOOR - 560 - k * 300, 22, hexc('#ff4f7a', 1 - k))
        warm = 0.1
    ctx.restore()
    tinte(ctx, (1, 0.12, 0.12), red); tinte(ctx, (0, 0, 0.05), dark); tinte(ctx, (1, 0.8, 0.4), warm)
    flash(ctx, t, (3.6, 7.6, 12.0, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='calm', chords='pop', bpm=66, t0=0, dur=7.6)
    s.song(mood='tender', chords='warm', bpm=82, t0=7.6, dur=7.8)
    s.song(mood='tender', chords='hope', bpm=90, t0=15.4)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.6, .12), ('pop', 2.1, .12), ('thud', 4.6, .22), ('pop', 5.2, .12), ('pop', 5.8, .12), ('chime', 7.9, .15),
                     ('pop', 8.2, .1), ('pop', 8.87, .1), ('pop', 9.53, .1), ('pop', 10.2, .1), ('sparkle', 11.0, .15),
                     ('chime', 13.1, .22), ('sparkle', 13.3, .18), ('chime', 16.0, .22), ('sparkle', 17.8, .16)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 0.6, 2.4, 4.6, 6.6, 8.4, 10.4, 13.6, 14.8, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
