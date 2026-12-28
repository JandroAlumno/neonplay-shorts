"""29 dic 21:00 · EMOCIONAL. Gancho: LLANTO en la cara (zoom 3,9, la hija llora en primer plano; la mano de su madre la agarra en el borde izquierdo).
Primer día de cole: la madre se arrodilla y le dibuja un corazón en la palma con un rotulador; la hija deja de llorar, le dibuja otro a su madre,
se va hacia la puerta, mira atrás, vuelve corriendo y la abraza. Último plano = encuadre del fotograma 0, ahora feliz y con el corazón en la mano."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
HX, MX0, MXB = 500, 340, 380
INKC = '#3a2630'
PINK = '#ff2f6a'

def cam(ctx, z, cx, ys=720, hc=-246):
    camera(ctx, z, cx, ys - z * hc)

def rr(ctx, x, y, w, h, r, col, lw=0):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve() if lw else ctx.fill()
    if lw: ctx.set_line_width(lw); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()

def backpack(ctx, x, lift=0.0):
    rr(ctx, x - 74, FLOOR - 210 - lift, 148, 150, 26, '#4ab5ff', 5)
    rr(ctx, x - 40, FLOOR - 120 - lift, 80, 44, 12, '#2f8fbf', 4)

def pen(ctx, a, b):
    limb(ctx, [a, b], 11, INKC); limb(ctx, [a, b], 6, '#ffffff')
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
    limb(ctx, [(a[0], a[1]), (a[0] + dx / n * 14, a[1] + dy / n * 14)], 8, PINK)

def tear2(ctx, x, y, ph):
    ph %= 1.0
    ctx.move_to(x, y - 14 + ph * 40); ctx.curve_to(x + 8, y + ph * 40, x + 8, y + 10 + ph * 40, x, y + 10 + ph * 40)
    ctx.curve_to(x - 8, y + 10 + ph * 40, x - 8, y + ph * 40, x, y - 14 + ph * 40); ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()

def hija(ctx, t, **kw):
    P = dict(kind='nieta', x=HX, s=1.2, rel=False); P.update(kw)
    hs = person(ctx, P)
    return hs

def f0_scene(ctx, t, happy):
    """Encuadre del fotograma 0 (y del bucle): hija en primer plano, su mano izquierda agarrada por la madre (borde izquierdo)."""
    hand_h = (HX - 62, FLOOR - 134)
    mx = MX0
    person(ctx, dict(kind='madre', x=mx, face='happy' if happy else 'sad', look=0.7, hR=(hand_h[0] - mx, -134), rel=False))
    backpack(ctx, HX)
    hs = hija(ctx, t, face='happy' if happy else 'sad', blink=blinkat(t, 2.4, 0.3) if happy else False,
              tear=0 if happy else t * 1.4 + 0.2, shake=0 if happy else math.sin(t * 9) * 3,
              hL=(-52, -112), hR=(52, -150 if happy else -112), rel=False)
    if not happy: tear2(ctx, HX - 26, FLOOR - 236, t * 1.4 + 0.6)
    else: heart(ctx, hs[1][0] + 2, hs[1][1] - 2, 9, hexc(PINK))
    return hs

def frame(ctx, t):
    ctx.save()
    if t < 3.4:           # GANCHO: llanto en primer plano
        z = lerp(3.9, 2.7, seg(t, 0.7, 3.4)); ys = lerp(400, 560, seg(t, 0.7, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.45)
        cam(ctx, z, HX + sh, ys); park(ctx, t)
        f0_scene(ctx, t, False)
    elif t < 8.4:         # la madre se arrodilla y le dibuja un corazón en la palma
        lt = t - 3.4
        cam(ctx, lerp(2.4, 2.0, seg(lt, 0, 3)), 520, lerp(600, 740, seg(lt, 0, 1.8))); park(ctx, t)
        mx = lerp(MX0, MXB, seg(t, 3.4, 4.2)); kneel = seg(t, 3.6, 4.4)
        palm = (MXB + 15, FLOOR - 132)
        hl_h = track_hand = (-52, -112) if t < 4.4 else (lerp(-52, (palm[0] - HX) / 1.2, seg(t, 4.4, 5.0)), lerp(-112, (palm[1] - FLOOR) / 1.2, seg(t, 4.4, 5.0)))
        writing = 5.0 < t < 6.2
        mh_r = (palm[0] + 28 - mx, palm[1] + 10 - FLOOR) if t > 4.8 else (HX - 62 - mx, -134)
        mh_l = (palm[0] - 40 - mx, palm[1] - 10 - FLOOR) if t > 4.8 else (-62, -110)
        mh_l = (mh_l[0], mh_l[1] + (3 * math.sin(t * 25) if writing else 0))
        hm = person(ctx, dict(kind='madre', x=mx, crouch=0.5 * kneel, face='determined' if 4.8 < t < 6.2 else 'sad', look=0.8, blink=blinkat(t, 2.7, 0.8) if t > 6.3 else False,
                              hL=mh_l, hR=mh_r, rel=False))
        backpack(ctx, HX)
        wow = t >= 5.2
        hh = hija(ctx, t, face='happy' if t >= 6.6 else ('wow' if wow else 'sad'), tear=(t * 1.3 if t < 5.4 else 0), look=-0.8 if wow else 0, blink=blinkat(t, 2.2, 0.3) if t > 6.6 else False,
                  hL=hl_h, hR=(52, -112))
        if t > 4.8:
            tip = (hh[0][0] - 3, hh[0][1] - 6)
            pen(ctx, (hm[0][0] + 6, hm[0][1] - 14), tip)
            k = seg(t, 5.2, 6.2)
            if k > 0: heart(ctx, tip[0] + 2, tip[1] - 4, 24 * k, hexc(PINK))
            if t > 6.2:
                for i in range(4): star(ctx, tip[0] + math.cos(i * 1.6 + t * 3) * 46 * seg(t, 6.2, 6.5), tip[1] - 10 + math.sin(i * 1.6 + t * 3) * 38 * seg(t, 6.2, 6.5), 9, hexc('#ffd84d', 1 - seg(t, 6.5, 7.6)))
    elif t < 12.6:        # ahora ella le dibuja otro a su madre
        lt = t - 8.4
        cam(ctx, 2.2, 520, 700); park(ctx, t)
        q = (HX - 55, FLOOR - 118)
        meet = seg(lt, 3.2, 3.9)
        mq = (lerp(q[0], HX - 50, meet), lerp(q[1], FLOOR - 190, meet))
        hq = (lerp(HX - 33, HX - 50, meet), lerp(FLOOR - 125, FLOOR - 190, meet))
        eye = seg(lt, 0.6, 1.0) * (1 - seg(lt, 1.8, 2.2))
        hm = person(ctx, dict(kind='madre', x=MXB, crouch=0.5, face='happy' if lt > 1.4 else 'wow', tear=lt * 1.2 if lt > 0.8 else 0, look=0.8, blink=blinkat(t, 2.7, 0.8),
                              hL=(-42, lerp(-110, -265, eye)), hR=(mq[0] - MXB, mq[1] - FLOOR), rel=False))
        backpack(ctx, HX)
        hh = hija(ctx, t, face='happy', blink=blinkat(t, 2.2, 0.3), look=-0.8, hL=((hq[0] - HX) / 1.2, (hq[1] - FLOOR) / 1.2), hR=(52, -112))
        wr = seg(lt, 1.0, 1.4) * (1 - meet)
        if meet < 1.0:
            pen(ctx, (hh[0][0] + 24, hh[0][1] - 6), (mq[0] + 2, mq[1] - 8))
        k = seg(lt, 1.2, 2.4)
        if k > 0: heart(ctx, mq[0] + 2, mq[1] - 8, 22 * k, hexc(PINK))
        if k > 0 and meet > 0: heart(ctx, hq[0] - 2, hq[1] - 8, 20 * k, hexc(PINK))
        if lt > 3.9:
            for i in range(6):
                a = i * 1.05 + lt * 2; star(ctx, HX - 50 + math.cos(a) * 70 * seg(lt, 3.9, 4.3), FLOOR - 190 + math.sin(a) * 60 * seg(lt, 3.9, 4.3), 10, hexc('#ffd84d', 1 - seg(lt, 4.0, 4.2)))
    elif t < 16.2:        # se va hacia la puerta, mira atrás, vuelve corriendo y la abraza
        lt = t - 12.6
        cam(ctx, 1.55, lerp(520, 620, seg(lt, 0, 1.6)) if t < 14.6 else lerp(620, 470, seg(t, 14.6, 15.4)), 780); park(ctx, t)
        hx_ = lerp(HX, 860, ease((t - 12.8) / 1.3)) if t < 14.1 else (860 if t < 14.6 else lerp(860, MXB + 60, ease((t - 14.6) / 0.8)))
        moving = 12.8 < t < 14.1 or 14.6 <= t < 15.4
        hug = seg(t, 15.3, 15.5)
        kneel = 0.5 * (1 - seg(t, 14.8, 15.3))
        back = 14.1 <= t < 14.6
        mfl = (math.sin(t * 8) * 10)
        # madre
        mh_r = (70, -262 + mfl) if t < 15.0 else (44, -135)
        mh_l = (-14, -212) if t < 15.0 else (-44, -135)
        person(ctx, dict(kind='madre', x=MXB, crouch=kneel, face='happy', tear=t * 1.1 if t < 15.0 else 0, look=0.7 if t < 15.4 else 0, blink=blinkat(t, 2.7, 0.8), hL=mh_l, hR=mh_r, rel=False))
        wk = (t * 9) if moving else None
        facing = 'wow' if back else 'happy'
        lift_h = 46 * hug
        backpack(ctx, hx_, lift_h)
        hh = hija(ctx, t, x=hx_, y=FLOOR, lift=lift_h, walk=wk, face=facing, blink=blinkat(t, 2.2, 0.3), look=-1 if (t < 14.6) else 0, dangle=(t * 7 if hug > 0.5 else None),
                  hL=((-60, -250) if t < 14.6 else ((-60, -160) if hug < 0.5 else (-34, -246))), hR=((52, -110) if t < 14.6 else ((60, -160) if hug < 0.5 else (34, -246))))
        if t < 14.6: heart(ctx, hh[0][0] - 8, hh[0][1] - 8, 11, hexc(PINK))
        if hug > 0.9:
            for i in range(6):
                q = ((t - 15.5) * 1.3 + i / 6) % 1.0; heart(ctx, MXB - 70 + i * 30, FLOOR - 420 - q * 200, 14, hexc('#ff4f7a', 1 - q))
    else:                 # BUCLE: encuadre del fotograma 0, ahora feliz y con el corazón en la palma
        lt = t - 16.2
        z = lerp(3.9, 3.7, seg(lt, 0, 3.8)); cam(ctx, z, HX, 400); park(ctx, t)
        f0_scene(ctx, t, True)
        if lt > 0.8:
            for i in range(5):
                q = ((lt - 0.8) * 0.55 + i / 5) % 1.0; heart(ctx, HX + 92 + (i % 2) * 24, FLOOR - 120 - q * 230, 14, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 8.4, 12.6, 16.2)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=17)
    s.song(mood='calm', chords='warm', bpm=82, t0=0, dur=8.4)
    s.song(mood='tender', chords='hope', bpm=88, t0=8.4, dur=7.8)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=16.2)
    for n, at, g in (('thud', 0.05, .2), ('step', 3.6, .1), ('pop', 4.5, .12), ('pop', 5.4, .1), ('sparkle', 6.3, .15), ('chime', 8.9, .15), ('pop', 9.8, .12),
                     ('sparkle', 11.8, .16), ('step', 13.0, .08), ('step', 13.4, .08), ('step', 13.8, .08), ('pop', 15.2, .12), ('chime', 16.0, .2), ('sparkle', 17.6, .14)):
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
