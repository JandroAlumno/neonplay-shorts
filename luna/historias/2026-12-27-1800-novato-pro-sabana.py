"""27 dic 18:00 · NOVATO vs PRO: doblar una sábana bajera. Gancho: el novato ya está enredado en el fotograma 0 (cara enorme con sudor, el elástico de la sábana pegado a las manos y a la cabeza).
La pro dobla la suya metiendo esquina en esquina; el novato la hace un ovillo y la tira, la mira, copia el truco y el último plano repite su encuadre inicial con la sábana doblada, feliz."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
NX, PX = 545, 520
BLUE, BLUE2 = '#8fd0ff', '#4f9bd9'

def lio(ctx, x, y, r, t, k=1.0):
    """Bulto de sábana enredada con pliegues."""
    pts = []
    for i in range(40):
        a = i / 40 * 2 * math.pi; rr = r * (1 + 0.16 * math.sin(3 * a + t * 9 * k) + 0.09 * math.sin(5 * a - t * 7 * k))
        pts.append((x + math.cos(a) * rr * 1.1, y + math.sin(a) * rr * 0.9))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*hexc(BLUE)); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*hexc(BLUE2)); ctx.stroke()
    for j in range(3):
        a0 = j * 2.1 + t * 0.8 * k
        ctx.arc(x + math.cos(a0) * r * 0.2, y + math.sin(a0) * r * 0.2, r * (0.45 + 0.12 * j), a0, a0 + 1.5); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(BLUE2, 0.8)); ctx.stroke()

def lazo(ctx, x, y, r=26):
    """Esquina elástica de la sábana (aro oscuro)."""
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(11); ctx.set_source_rgba(*hexc('#3f86c6')); ctx.stroke()

def doblar(ctx, hl, hr, f):
    """Sábana colgando entre las dos manos; f 0..3: abierta, doblada en dos, en cuatro, paquete."""
    w = hr[0] - hl[0]; top = (hl[1] + hr[1]) / 2 + 8; x0 = hl[0]
    h = lerp(250, 125, clamp(f)) if f <= 1 else (125 if f <= 2 else lerp(125, 78, f - 2))
    ctx.move_to(x0, top); ctx.line_to(x0 + w, top); ctx.line_to(x0 + w - 6, top + h); ctx.curve_to(x0 + w * 0.7, top + h + 28, x0 + w * 0.3, top + h + 28, x0 + 6, top + h); ctx.close_path()
    ctx.set_source_rgba(*hexc(BLUE)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(BLUE2)); ctx.stroke()
    for cx_ in (x0 + 8, x0 + w - 8): lazo(ctx, cx_, top + h - 4, 15)
    if f > 0.4: limb(ctx, [(x0 + 10, top + h * 0.5), (x0 + w - 10, top + h * 0.5)], 4, BLUE2)

def paquete(ctx, x, y, heartk=1.0):
    ctx.rectangle(x - 55, y - 40, 110, 80); ctx.set_source_rgba(*hexc(BLUE)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(BLUE2)); ctx.stroke()
    for sx in (-1, 1): lazo(ctx, x + sx * 55, y + 40, 11)
    if heartk > 0: heart(ctx, x, y - 2, 20 * heartk, (1, 1, 1, 0.95))

def hace_idea(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    if t < 5.0:        # GANCHO: enredado hasta el cuello, el elástico en las manos y en la cabeza
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760 + (0 if t > 1.5 else 0), 540 + sh); living(ctx, t)
        fl = math.sin(t * 13) * 30; fr = math.cos(t * 11) * 30
        hs = person(ctx, dict(kind='hombre', x=NX, walk=t * 7, face='strain', sweat=t * 0.6, shake=math.sin(t * 38) * 3, hL=(-150 + fl, -330), hR=(150 - fr, -320), rel=False))
        lio(ctx, NX, FLOOR - 215, 108, t)
        for h in hs: lazo(ctx, h[0], h[1], 24)
        lazo(ctx, NX - 78 + math.sin(t * 9) * 8, FLOOR - 395 + math.cos(t * 8) * 6, 22); lazo(ctx, NX + 82 + math.cos(t * 7) * 8, FLOOR - 340, 22)
    elif t < 10.0:     # se rinde: lo hace un ovillo, lo tira al suelo y se sienta derrotado
        lt = t - 5.0
        cam(2.0, 760, 540); living(ctx, t)
        roll = seg(lt, 0, 1.4); toss = seg(lt, 1.5, 2.0)
        ball_y = lerp(lerp(FLOOR - 215, FLOOR - 330, roll), FLOOR - 40 - abs(math.sin(lt * 6)) * 30 * (1 - seg(lt, 2.0, 3.0)), toss)
        sad = lt > 2.0
        person(ctx, dict(kind='hombre', x=NX, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                         shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-70, -300), hR=(60, -120) if sad else (70, -300), rel=False))
        bx = lerp(NX, NX + 70, toss); r = lerp(108, 44, roll)
        lio(ctx, bx, ball_y if toss > 0 else lerp(FLOOR - 215, FLOOR - 330, roll), r, t, 0.4 if roll < 1 else 0.0)
        if 1.4 < lt < 2.0:
            for i in range(5): star(ctx, NX + 70 + math.cos(i * 1.3) * 90 * seg(lt, 1.9, 2.4), FLOOR - 80 - math.sin(i * 1.3) * 60 * seg(lt, 1.9, 2.4), 12, hexc('#ffd84d'))
    elif t < 15.0:     # mira a la pro, idea, recoge el ovillo y lo dobla con el truco
        lt = t - 10.0
        cam(lerp(1.9, 2.15, seg(lt, 0, 5)), 760, 540); living(ctx, t)
        f = seg(lt, 2.6, 3.4) + seg(lt, 3.6, 4.2) + seg(lt, 4.4, 4.9)
        see = lt > 0.8; up = seg(lt, 1.6, 2.4)
        hw = 100 if f <= 1 else lerp(100, 60, clamp(f - 1))
        hy = lerp(-120, -300, up)
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if f < 3 else 'happy'))
        hs = person(ctx, dict(kind='hombre', x=NX, crouch=0.55 * (1 - up), y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                              hL=(-hw if up > 0.6 else -60, hy), hR=(hw if up > 0.6 else 60, hy), rel=False))
        hace_idea(ctx, NX + 40, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        if lt < 1.8:
            lio(ctx, NX + 70, FLOOR - 40, 44, t, 0.0)
        elif f < 3.0 or lt < 4.9:
            doblar(ctx, hs[0], hs[1], f) if up > 0.6 else lio(ctx, (hs[0][0] + hs[1][0]) / 2, hs[0][1] + 20, 44, t, 0.0)
        else:
            paquete(ctx, (hs[0][0] + hs[1][0]) / 2, hs[0][1] + 40, seg(lt, 4.9, 5.0))
    else:              # BUCLE: encuadre del fotograma 0, ahora con la sábana doblada y feliz
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 5.0), 760, 540); living(ctx, t)
        hs = person(ctx, dict(kind='hombre', x=NX, face='happy', blink=blinkat(t), look=0.2, hL=(-50, -215), hR=(50, -215), rel=False))
        paquete(ctx, NX, hs[0][1] + 6, 1.0)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.2 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, 540, 800 + z * 350); living(ctx, t)
    if t < 5.0:        # dobla meta esquina en esquina
        f = seg(t, 1.4, 2.2) + seg(t, 2.6, 3.4) + seg(t, 3.8, 4.6)
        hw = 100 if f <= 1 else lerp(100, 60, clamp(f - 1)); hy = -300 + math.sin(t * 6) * 4 * (f < 0.1)
        hs = person(ctx, dict(kind='mujer', x=PX, face='smile' if f < 3 else 'happy', blink=blinkat(t), look=0.0, hL=(-hw, hy), hR=(hw, hy), rel=False))
        if f < 3 or t < 4.7: doblar(ctx, hs[0], hs[1], f)
        else: paquete(ctx, PX, hs[0][1] + 40, 1.0)
        if t > 4.6:
            for i in range(5): star(ctx, PX + math.cos(i * 1.26 + t * 3) * 130 * seg(t, 4.6, 5.0), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 100 * seg(t, 4.6, 5.0), 14, hexc('#ffd84d'))
    elif t < 15.0:     # enseña el paquete y anima con el pulgar
        lt = t - 5.0
        hs = person(ctx, dict(kind='mujer', x=PX + 15 * math.sin(lt * 0.9), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.2, thumb=lt > 1.0,
                              hL=(-95, -235 + math.sin(lt * 4) * 6), hR=(100, -330 - (abs(math.sin(lt * 8)) * 22 if lt > 5.0 else 0)), rel=False))
        paquete(ctx, hs[0][0] + 10, hs[0][1] + 8, 1.0)
    else:
        lt = t - 15.0
        hs = person(ctx, dict(kind='mujer', x=PX, face='happy', blink=blinkat(t), look=0.4, thumb=True, hL=(-95, -235), hR=(100, -330 - abs(math.sin(lt * 9)) * 22), rel=False))
        paquete(ctx, hs[0][0] + 10, hs[0][1] + 8, 1.0)
        if lt > 3.0:
            for i in range(6):
                q = ((lt - 3.0) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=114, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .26), ('pop', 1.8, .1), ('pop', 2.6, .14), ('pop', 3.0, .1), ('pop', 4.2, .1), ('sparkle', 4.7, .14), ('swoosh', 4.9, .15),
                     ('thud', 6.9, .2), ('pop', 11.0, .18), ('chime', 12.4, .15), ('pop', 13.0, .14), ('pop', 13.9, .14), ('pop', 14.6, .14), ('sparkle', 14.9, .15),
                     ('chime', 16.4, .2), ('sparkle', 18.0, .14)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 3.0, 6.0, 8.0, 11.0, 13.0, 14.8, 16.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
