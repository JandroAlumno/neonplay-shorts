"""26 dic 18:00 · EMOCIONAL. Gancho: problema instantáneo con SUSTO en la cara (tormenta y paraguas vuelto del revés): hombre con cara enorme y paraguas invertido en el fotograma 0, ella llorando a su lado.
El viento los arrastra y pierden el paraguas; ella se ríe, lo recoge, lo da la vuelta (¡pop!) y lo comparten bajo la lluvia, que escampa con arcoíris. Último plano = encuadre del fotograma 0, resuelto."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
HX, MX = 560, 720          # hombre y mujer en el encuadre del fotograma 0
STORM, SUN = ('#5f6f8a', '#aab4c6'), ('#7fd3ff', '#d9f3ff')

def hx(a, b, k):
    c = mix(hexc(a), hexc(b), k); return '#%02x%02x%02x' % tuple(int(255 * v) for v in c[:3])
def sky(k): return (hx(STORM[0], SUN[0], k), hx(STORM[1], SUN[1], k))

def paraguas(ctx, x, y, inv=0.0, ang=0.0, s=1.0, col='#e8455f'):
    """Paraguas con el mango en (x, y). inv=1: vuelto del revés por el viento."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    limb(ctx, [(0, 0), (0, -125 if inv < 0.5 else -190)], 9, '#3b2b3a')
    if inv < 0.5:
        ctx.move_to(-150, -125); ctx.curve_to(-150, -290, 150, -290, 150, -125); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        for dx in (-75, 0, 75): limb(ctx, [(dx * 0.4, -265), (dx, -128)], 4, '#b82c44')
        circle(ctx, 0, -272, 7, hexc('#3b2b3a'))
    else:
        ctx.move_to(-150, -270); ctx.curve_to(-130, -110, 130, -110, 150, -270); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        for sx in (-1, 1): limb(ctx, [(sx * 150, -270), (sx * 190, -320)], 6, '#cfd3dc'); limb(ctx, [(sx * 80, -190), (sx * 105, -300)], 5, '#cfd3dc')
        limb(ctx, [(0, -150), (0, -330)], 5, '#cfd3dc')
    ctx.restore()

def lluvia(ctx, t, k):
    if k <= 0: return
    ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.5 * k)
    for i in range(int(120 * k)):
        x = (i * 97 - t * 380) % (W + 240) - 120; y = (i * 211 + i * i * 7 + t * 1700) % (H + 160) - 80
        ctx.move_to(x, y); ctx.line_to(x - 16, y + 64); ctx.stroke()

def arcoiris(ctx, k):
    if k <= 0: return
    for i, c in enumerate(['#e8455f', '#ff8a3d', '#ffd84d', '#2fbf9b', '#4ab5ff', '#8e5bd6']):
        ctx.arc(700, FLOOR - 60, 640 - i * 34, math.pi, 2 * math.pi); ctx.set_line_width(36); ctx.set_source_rgba(*hexc(c, 0.75 * k)); ctx.stroke()

def charco(ctx, x, t, k=1.0):
    ctx.save(); ctx.translate(x, FLOOR + 40); ctx.scale(1, 0.16); circle(ctx, 0, 0, 170, hexc('#7fa6d6', 0.7)); ctx.restore()

def frame(ctx, t):
    ctx.save(); rain = 1.0; sk = 0.0; rb = 0.0
    if t < 3.6:         # GANCHO: el paraguas se da la vuelta
        z = lerp(2.5, 2.2, seg(t, 0, 0.5)); sh = math.sin(t * 55) * 8 * clamp(1 - t / 0.5)
        camera(ctx, z + 0.0, 620 + sh, 1796); park(ctx, t, sky(0)); charco(ctx, 640, t)
        gust = math.sin(t * 14) * 0.18
        hs = person(ctx, dict(kind='hombre', x=HX, face='wow' if t % 1.6 < 1.1 else 'strain', sweat=t, shake=math.sin(t * 30) * 4, look=0.4, hL=(-15, -405), hR=(35, -425), rel=False))
        paraguas(ctx, hs[1][0], hs[1][1] + 10, 1.0, gust)
        person(ctx, dict(kind='mujer', x=MX, face='sad', tear=t * 1.2 + 0.3, look=-0.6, shake=math.sin(t * 33) * 3, hL=(-40, -385), hR=(40, -385), rel=False))
    elif t < 8.0:       # el viento los arrastra y suelta el paraguas
        lt = t - 3.6; q = lt / 4.4
        camera(ctx, 1.65, 600, 1560); park(ctx, t, sky(0)); charco(ctx, 420, t); charco(ctx, 760, t)
        let = lt > 3.0
        hxp = lerp(470, 700, seg(lt, 0, 3.0)); mxp = hxp - 140 + math.sin(lt * 9) * 6
        inv = 1.0 if math.sin(lt * 5) > -0.2 else 0.0
        hs = person(ctx, dict(kind='hombre', x=hxp, walk=t * 14 if not let else None, face='sad' if let else 'strain', sweat=t if not let else 0, look=1, shake=math.sin(t * 28) * 3,
                              hL=(-15, -405 if not let else -330), hR=(35, -425 if not let else -330), rel=False))
        person(ctx, dict(kind='mujer', x=mxp, walk=t * 14 if not let else None, face='strain' if not let else 'sad', tear=lt if let else 0, look=1,
                         hL=(70, -250), hR=(110, -230), rel=False) if not let else dict(kind='mujer', x=mxp, face='sad', tear=lt, look=0.5, hL=(-40, -330), hR=(40, -330), rel=False))
        if not let: paraguas(ctx, hs[1][0], hs[1][1] + 10, inv, 0.2 * math.sin(lt * 9))
        else:
            r = lt - 3.0; ux = lerp(hs[1][0], 880, seg(r, 0, 0.9)); uy = lerp(hs[1][1], FLOOR - 40, seg(r, 0, 0.9))
            paraguas(ctx, ux, uy, 1.0, lerp(0.2, 1.7, seg(r, 0, 0.9)) + math.sin(t * 20) * 0.05 * (1 - seg(r, 0, 0.9)), 0.9)
    elif t < 11.4:      # giro: ella se ríe, recoge el paraguas y lo da la vuelta (pop)
        lt = t - 8.0
        camera(ctx, lerp(1.7, 2.0, lt / 3.4), 700, 1560); park(ctx, t, sky(0)); charco(ctx, 760, t)
        walk = seg(lt, 1.0, 2.2); mxp = lerp(560, 830, walk); popk = lt > 2.6
        face_m = 'sad' if lt < 0.8 else 'happy'
        hom_face = 'sad' if lt < 2.4 else ('wow' if lt < 2.9 else 'happy')
        person(ctx, dict(kind='hombre', x=700, face=hom_face, tear=lt if lt < 2.4 else 0, look=1, blink=blinkat(t) if lt > 2.9 else False, hL=(-40, -250), hR=(40, -250), rel=False))
        hs = person(ctx, dict(kind='mujer', x=mxp, walk=t * 12 if 1.0 < lt < 2.2 else None, y=FLOOR - (abs(math.sin(lt * 9)) * 22 if lt < 1.0 else 0),
                              crouch=0.5 * (seg(lt, 2.0, 2.3) * (1 - seg(lt, 2.3, 2.6))), face=face_m, blink=blinkat(t) if lt > 0.8 else False,
                              hL=(-40, -250) if lt < 2.2 else (60, -150), hR=(40, -250) if lt < 2.2 else (110, -110) if lt < 2.6 else (80, -330), rel=False))
        if lt < 2.2: paraguas(ctx, 880, FLOOR - 40, 1.0, 1.7, 0.9)
        else:
            paraguas(ctx, hs[1][0], hs[1][1] + 10, 0.0 if popk else 1.0, 0.0 if popk else 1.2, 1.0)
        if 2.6 < lt < 3.4:
            for i in range(7): star(ctx, hs[1][0] + math.cos(i * 0.9 + t * 3) * 190 * seg(lt, 2.6, 2.9), hs[1][1] - 220 + math.sin(i * 0.9 + t * 3) * 120 * seg(lt, 2.6, 2.9), 16 * (1 - seg(lt, 2.9, 3.4)), hexc('#ffd84d'))
    elif t < 15.4:      # bajo el paraguas: escampa y sale el arcoíris
        lt = t - 11.4
        rain = 1 - seg(lt, 1.8, 3.4); sk = seg(lt, 1.6, 3.6); rb = seg(lt, 2.2, 3.8)
        camera(ctx, lerp(1.9, 2.1, lt / 4.0), 680, 1560); park(ctx, t, sky(sk)); arcoiris(ctx, rb); charco(ctx, 700, t)
        wk = seg(lt, 0, 3.0) * (1 - seg(lt, 3.0, 3.4))
        hop = abs(math.sin(lt * 5.5)) * 40 if 1.0 < lt < 2.6 else 0
        mxp = 640 + math.sin(lt * 1.4) * 10; hxp = mxp + 100
        hs = person(ctx, dict(kind='mujer', x=mxp, y=FLOOR - hop, face='happy', blink=blinkat(t), look=0.4, hL=(-60, -150), hR=(60, -420), rel=False))
        person(ctx, dict(kind='hombre', x=hxp, y=FLOOR - hop * 0.9, face='happy', blink=blinkat(t, 3.1), look=-0.5, hL=(-60, -190), hR=(60, -190), rel=False))
        paraguas(ctx, hs[1][0], hs[1][1] + 10, 0.0, 0.03 * math.sin(lt * 4), 1.35)
        if 1.0 < lt < 2.7 and abs(math.sin(lt * 5.5)) < 0.15:
            for i in range(8): circle(ctx, mxp + 30 + math.cos(i * 0.8) * 90, FLOOR + 30 - abs(math.sin(i * 1.7)) * 70, 8, hexc('#bfe3ff', 0.9))
        for (dx, ph, r) in HEARTS:
            k = (lt * 0.4 + ph) % 1.0; heart(ctx, 680 + dx * 0.8, FLOOR - 300 - k * 420, r * 0.7, hexc('#ff4f7a', 0.9 * (1 - k) * seg(lt, 1.8, 2.4)))
    else:               # BUCLE: encuadre del fotograma 0, resuelto
        lt = t - 15.4; rain = 0.0; sk = 1.0; rb = 1.0
        camera(ctx, lerp(2.2, 2.5, seg(lt, 0, 4.6)), 620, 1796); park(ctx, t, sky(1)); arcoiris(ctx, 1)
        hs = person(ctx, dict(kind='hombre', x=HX, face='happy', blink=blinkat(t), look=0.6, hL=(-15, -405), hR=(35, -425), rel=False))
        paraguas(ctx, hs[1][0], hs[1][1] + 10, 0.0, 0.02 * math.sin(lt * 3))
        person(ctx, dict(kind='mujer', x=MX - 25, y=FLOOR - abs(math.sin(lt * 5)) * 10, face='happy', blink=blinkat(t, 3.3), look=-0.6, hL=(-40, -230), hR=(40, -230), rel=False))
        for i in range(5):
            k = (lt * 0.4 + i / 5) % 1.0; heart(ctx, 420 + i * 85 + math.sin(k * 6 + i) * 18, FLOOR - 640 - k * 220, 26, hexc('#ff4f7a', 1 - k))
    ctx.restore()
    lluvia(ctx, t, rain); flash(ctx, t, (3.6, 8.0, 11.4, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=118, t0=0, dur=8.0)
    s.song(mood='tender', chords='warm', bpm=72, t0=8.0, dur=3.4)
    s.song(mood='tender', chords='hope', bpm=90, t0=11.4)
    for n, at, g in (('thud', 0.05, .28), ('swoosh', 3.5, .2), ('thud', 7.0, .2), ('pop', 8.9, .15), ('pop', 10.6, .26), ('sparkle', 10.65, .22),
                     ('pop', 12.6, .15), ('chime', 13.6, .22), ('sparkle', 17.0, .15)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.5, 7.4, 9.0, 10.8, 12.5, 14.5, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
