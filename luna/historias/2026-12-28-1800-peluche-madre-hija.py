"""28 dic 18:00 · EMOCIONAL. Gancho: LLANTO en la cara (zoom 3,9, la hija llora en primer plano con el osito descosido; el brazo cuelga de un hilo en el borde inferior).
La madre llega, se arrodilla, le pide el osito y le cose el brazo con hilo rosa; la hija pasa del llanto a la curiosidad y a la risa; abrazo.
Último plano = encuadre del fotograma 0, ahora feliz, con el osito entero con un parche de corazón."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
HX = 500
CAM = [1.0, 540.0, 1560.0]
BROWN, BROWN2, INKC = '#c98a4b', '#8a5a2c', '#4a2c14'

def cam(ctx, z, cx, ys=720, hc=-246):
    fs = ys - z * hc; CAM[:] = [z, cx, fs]; camera(ctx, z, cx, fs)

def osito(ctx, x, y, r, arm=True, wave=0.0, stitch=0.0, patch=False, sway=0.0):
    """Osito de peluche (centro del cuerpo en x,y). arm=False: el brazo izquierdo (el de la derecha de la pantalla) cuelga de un hilo, con relleno."""
    ctx.save(); ctx.translate(x, y)
    for sx in (-1, 1):
        circle(ctx, sx * r * 0.62, -r * 1.85, r * 0.3, hexc(INKC)); circle(ctx, sx * r * 0.62, -r * 1.85, r * 0.24, hexc(BROWN))
    circle(ctx, 0, 0, r + 4, hexc(INKC)); circle(ctx, 0, 0, r, hexc(BROWN)); circle(ctx, 0, r * 0.1, r * 0.6, hexc('#f0cf9f'))
    circle(ctx, 0, -r * 1.35, r * 0.78 + 4, hexc(INKC)); circle(ctx, 0, -r * 1.35, r * 0.78, hexc(BROWN))
    for sx in (-1, 1): circle(ctx, sx * r * 0.28, -r * 1.45, r * 0.09, hexc('#2b1d1d'))
    circle(ctx, 0, -r * 1.22, r * 0.2, hexc('#f0cf9f')); circle(ctx, 0, -r * 1.26, r * 0.08, hexc('#2b1d1d'))
    limb(ctx, [(-r * 0.78, r * 0.2), (-r * 1.1, r * 0.6 + wave * r * 0.3)], r * 0.42, INKC); limb(ctx, [(-r * 0.78, r * 0.2), (-r * 1.1, r * 0.6 + wave * r * 0.3)], r * 0.34, BROWN)
    sh = (r * 0.78, -r * 0.1)
    if arm:
        e = (r * 1.2, r * 0.3 - wave * r * 1.0)
        limb(ctx, [sh, e], r * 0.42, INKC); limb(ctx, [sh, e], r * 0.34, BROWN)
        if stitch > 0:
            for i in range(int(5 * stitch) + 1):
                px = sh[0] - r * 0.02; py = sh[1] - r * 0.22 + i * r * 0.1
                limb(ctx, [(px - 9, py - 7), (px + 9, py + 7)], 3.5, '#ff4fa3'); limb(ctx, [(px - 9, py + 7), (px + 9, py - 7)], 3.5, '#ff4fa3')
        if patch: heart(ctx, r * 0.15, r * 0.15, r * 0.2, hexc('#ff4f7a'))
    else:   # relleno y brazo colgando de un hilo
        for i in range(4): circle(ctx, sh[0] + 4 + i * 5, sh[1] - 4 + (i % 2) * 8, r * 0.15, (1, 1, 1, 1))
        ax = sh[0] + 20 + math.sin(sway) * 14; ay = sh[1] + r * 1.0
        limb(ctx, [(sh[0] + 6, sh[1] + 6), (ax, ay - r * 0.3)], 3, '#ff4fa3')
        limb(ctx, [(ax, ay - r * 0.35), (ax + math.sin(sway) * 8, ay + r * 0.25)], r * 0.42, INKC); limb(ctx, [(ax, ay - r * 0.35), (ax + math.sin(sway) * 8, ay + r * 0.25)], r * 0.34, BROWN)
    ctx.restore()

def f0_scene(ctx, t, happy):
    """Encuadre del fotograma 0 (también el del bucle final): hija en primer plano con el osito."""
    sw = math.sin(t * 9) * 3 if not happy else 0
    face = 'happy' if happy else 'sad'
    hs = person(ctx, dict(kind='nieta', x=HX, s=1.2, face=face, blink=blinkat(t, 2.4, 0.3) if happy else False, tear=0 if happy else t * 1.4 + 0.2, shake=sw,
                          hL=(-52, -112), hR=(52, -112), rel=False))
    return hs

def frame(ctx, t):
    ctx.save()
    MX = lerp(1350, 700, seg(t, 3.0, 5.0))
    if t < 3.4:           # GANCHO: llanto en primer plano; el brazo del osito cuelga de un hilo en el borde de abajo
        z = lerp(3.9, 3.3, seg(t, 0.6, 1.6)) if t > 0.6 else 3.9
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.45)
        cam(ctx, z, HX + sh, 400 + 20 * seg(t, 0.6, 1.6)); living(ctx, t)
        f0_scene(ctx, t, False)
        osito(ctx, HX - 4, FLOOR - 128, 38, arm=False, sway=t * 6)
    elif t < 8.0:         # la madre llega, se arrodilla y le coge el osito
        lt = t - 3.4
        cam(ctx, lerp(2.6, 2.0, seg(lt, 0, 1.6)), lerp(560, 600, seg(lt, 0, 2)), lerp(560, 760, seg(lt, 0, 1.6))); living(ctx, t)
        moving = t < 5.0; kneel = seg(t, 5.0, 5.5)
        give = seg(t, 5.6, 6.2)
        face_h = 'sad' if t < 5.6 else ('wow' if t < 7.2 else 'smile')
        hs_h = person(ctx, dict(kind='nieta', x=HX, s=1.2, face=face_h, tear=t * 1.3 if t < 6.2 else 0, look=0.7 if t > 4.2 else 0.0, blink=blinkat(t) if t > 6.2 else False,
                                hL=(-52, -112) if give < 0.5 else (-48, -70), hR=(52, -112) if give < 0.5 else (48, -70), rel=False))
        hs_m = person(ctx, dict(kind='madre', x=MX, walk=t * 9 if moving else None, crouch=0.5 * kneel, face='wow' if t < 5.4 else 'smile', look=-0.6 if t > 4 else 0, blink=blinkat(t, 2.7, 0.8) if t > 5.5 else False,
                                hL=(-60, -180 + 55 * kneel) if t < 5.6 else (-36, -122), hR=(60, -170 + 50 * kneel) if t < 5.6 else (36, -122), rel=False))
        mid_h = ((hs_h[0][0] + hs_h[1][0]) / 2, (hs_h[0][1] + hs_h[1][1]) / 2 - 6); mid_m = ((hs_m[0][0] + hs_m[1][0]) / 2, (hs_m[0][1] + hs_m[1][1]) / 2 - 6)
        ox, oy = lerp(mid_h[0], mid_m[0], give), lerp(mid_h[1], mid_m[1], give) - 40 * math.sin(give * math.pi)
        osito(ctx, ox, oy, 38, arm=False, sway=t * 6)
    elif t < 12.6:        # cose el brazo: la hija mira con los ojos como platos y se le seca la lágrima
        lt = t - 8.0
        cam(ctx, lerp(2.0, 2.3, seg(lt, 0, 3)), 600, 760); living(ctx, t)
        st = seg(lt, 0.4, 3.6)
        nd = math.sin(lt * 7) * 14
        face_h = 'wow' if lt < 2.6 else 'happy'
        hs_h = person(ctx, dict(kind='nieta', x=HX, s=1.2, face=face_h, look=0.8, blink=blinkat(t, 2.2, 0.3) if lt > 2.2 else False, hL=(-48, -70), hR=(48, -70), rel=False))
        hs_m = person(ctx, dict(kind='madre', x=700, crouch=0.5, face='determined' if lt < 3.4 else 'happy', blink=blinkat(t, 2.7, 0.8), look=-0.4,
                                hL=(-36, -122), hR=(36 + nd * 0.4, -126 - abs(nd) * 0.3), rel=False))
        mid = ((hs_m[0][0] + hs_m[1][0]) / 2, (hs_m[0][1] + hs_m[1][1]) / 2 - 8)
        osito(ctx, mid[0] - 6, mid[1] - 6, 38, arm=st > 0.98, stitch=st, sway=t * 6, wave=0)
        ax, ay = hs_m[1][0] - 6, hs_m[1][1] - 4        # aguja con hilo rosa
        limb(ctx, [(ax, ay), (ax - 38, ay - 18)], 4, '#e8edf5'); limb(ctx, [(ax - 38, ay - 18), (mid[0] + 30, mid[1] - 12)], 2.5, '#ff4fa3')
        if lt > 3.4:
            for i in range(4): heart(ctx, 600 + i * 40 + math.sin(lt * 5 + i) * 8, FLOOR - 560 - (lt - 3.4) * 90 - i * 24, 12, hexc('#ff4f7a', clamp(1.6 - (lt - 3.4))))
    elif t < 16.0:        # el osito saluda; la hija salta de alegría y abraza a su madre
        lt = t - 12.6
        cam(ctx, lerp(2.3, 2.0, seg(lt, 0, 3.4)), 630, 760); living(ctx, t)
        hug = seg(lt, 1.8, 2.5); jump = abs(math.sin(lt * 8)) * 26 if 0.4 < lt < 1.6 else 0
        hxx = lerp(HX, 640, hug)
        hs_h = person(ctx, dict(kind='nieta', x=hxx, s=1.2, y=FLOOR - jump, face='happy', blink=blinkat(t), look=0.5,
                                hL=(-50, -118) if lt < 1.8 else (50, -125), hR=(50, -118) if lt < 1.8 else (80, -125), rel=False))
        hs_m = person(ctx, dict(kind='madre', x=735, crouch=0.5, face='happy', blink=blinkat(t, 2.7, 0.8), look=-0.7, hL=(-42, -112), hR=(42, -108), rel=False))
        ox, oy = (hs_h[0][0] + hs_h[1][0]) / 2, (hs_h[0][1] + hs_h[1][1]) / 2 - 8
        osito(ctx, ox, oy, 38, arm=True, wave=0.5 * abs(math.sin(lt * 9)) if lt < 1.8 else 0.0, stitch=1.0, patch=True)
        for i in range(6):
            q = ((lt + i / 6) * 0.6) % 1.0; heart(ctx, 520 + i * 55 + math.sin(q * 6 + i) * 14, FLOOR - 520 - q * 320, 16, hexc('#ff4f7a', 1 - q))
    else:                 # BUCLE: encuadre del fotograma 0, ahora feliz y con el osito entero (parche de corazón)
        lt = t - 16.0
        z = lerp(2.0, 3.9, seg(lt, 0, 0.9)); cam(ctx, z, HX, lerp(760, 400, seg(lt, 0, 0.9))); living(ctx, t)
        f0_scene(ctx, t, True)
        osito(ctx, HX - 4, FLOOR - 128, 38, arm=True, patch=True, stitch=1.0, wave=0.0)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, HX - 110 + i * 50 + math.sin(q * 6 + i) * 12, FLOOR - 420 - q * 220, 16, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 8.0, 12.6, 16.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=5)
    s.song(mood='calm', chords='warm', bpm=82, t0=0, dur=8.0)
    s.song(mood='tender', chords='hope', bpm=88, t0=8.0, dur=8.0)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=16.0)
    for n, at, g in (('thud', 0.05, .2), ('step', 3.6, .1), ('step', 4.0, .1), ('step', 4.4, .1), ('pop', 5.8, .14), ('chime', 8.6, .15), ('pop', 9.6, .1), ('pop', 10.4, .1),
                     ('pop', 11.2, .1), ('sparkle', 11.9, .15), ('pop', 12.7, .16), ('sparkle', 14.3, .15), ('chime', 16.4, .2), ('sparkle', 18.0, .14)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[float(x) for x in sys.argv[3:]])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=24, cols=6)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
