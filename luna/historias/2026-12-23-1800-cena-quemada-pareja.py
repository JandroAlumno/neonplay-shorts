"""23 dic 18:00 · EMOCIONAL. Gancho: problema instantáneo (se quema la cena de aniversario), cara enorme entre humo.
Ella llega con una pizza de repuesto; beso, risas y final en el mismo encuadre del fotograma 0, ahora con una vela en la sartén."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
CX = 540

def pan(ctx, x, y, ang=0.0, flame=0.0, t=0.0, candle=False, s=1.0):
    """Sartén con mango; (x, y) = centro del fondo. flame 0-1 llamas; candle = vela encendida sobre el carbón."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    limb(ctx, [(60, 0), (170, -8)], 18, '#2b2b33')
    ctx.save(); ctx.scale(1, 0.32); circle(ctx, 0, 0, 90, hexc('#3a3a46')); ctx.restore()
    circle(ctx, 0, -6, 56, hexc('#14121a')) if False else None
    ctx.save(); ctx.translate(0, -8); ctx.scale(1, 0.4); circle(ctx, 0, 0, 74, hexc('#1b1822')); ctx.restore()
    for dx, dy, r in ((-24, -16, 18), (14, -20, 22), (36, -10, 14)): circle(ctx, dx, dy, r, hexc('#0c0b10'))
    if candle:
        ctx.rectangle(-8, -70, 16, 56); ctx.set_source_rgba(*hexc('#fff4e6')); ctx.fill()
        f = 1 + 0.15 * math.sin(t * 17)
        ctx.move_to(0, -112 * f); ctx.curve_to(16, -90, 13, -74, 0, -72); ctx.curve_to(-13, -74, -16, -90, 0, -112 * f)
        ctx.set_source_rgba(*hexc('#ffb02e')); ctx.fill()
    for i in range(5):
        if flame > 0:
            fx = -48 + i * 24; fh = (50 + 38 * abs(math.sin(t * 13 + i * 1.7))) * flame
            ctx.move_to(fx - 14, -14); ctx.curve_to(fx - 16, -14 - fh * 0.6, fx + 2, -14 - fh * 0.7, fx, -14 - fh)
            ctx.curve_to(fx + 18, -14 - fh * 0.6, fx + 16, -14 - fh * 0.2, fx + 14, -14); ctx.close_path()
            ctx.set_source_rgba(*hexc('#ff7a1a' if i % 2 else '#ffb02e')); ctx.fill()
    ctx.restore()

def smoke(ctx, x, y, t, k=1.0, n=9, spread=170):
    """Humo oscuro que sube y se ensancha; k = intensidad 0-1."""
    for i in range(n):
        q = (t * 0.45 + i / n) % 1.0
        r = (46 + 120 * q) * (0.6 + 0.4 * k)
        cx = x + math.sin(i * 2.3 + q * 4) * spread * q; cy = y - 140 - q * 760
        circle(ctx, cx, cy, r, hexc('#3a3844', 0.78 * k * (1 - q * 0.55)))

def soot(ctx, x, hy, r=60, k=1.0):
    for dx, dy, rr in ((-40, 22, 13), (42, 24, 12), (4, -40, 10), (0, 44, 9)):
        circle(ctx, x + dx * r / 60, hy + dy * r / 60, rr * r / 60, hexc('#2b2530', 0.55 * k))

def table(ctx, x, t, lit=False, pizza=False):
    ctx.rectangle(x - 190, FLOOR - 230, 380, 26); ctx.set_source_rgba(*hexc('#6b3a22')); ctx.fill()
    for sx in (-1, 1): ctx.rectangle(x + sx * 160 - 9, FLOOR - 204, 18, 204); ctx.fill()
    ctx.rectangle(x - 190, FLOOR - 236, 380, 8); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
    for dx in (-110, 110):
        ctx.save(); ctx.translate(x + dx, FLOOR - 236); ctx.scale(1, 0.3); circle(ctx, 0, 0, 56, hexc('#ffffff')); ctx.restore()
    ctx.rectangle(x - 7, FLOOR - 300, 14, 64); ctx.set_source_rgba(*hexc('#ff4fa3')); ctx.fill()
    if lit:
        f = 1 + 0.18 * math.sin(t * 15)
        circle(ctx, x, FLOOR - 340, 40 * f, hexc('#ffd84d', 0.22))
        ctx.move_to(x, FLOOR - 332 * f); ctx.curve_to(x + 12, FLOOR - 318, x + 10, FLOOR - 304, x, FLOOR - 302)
        ctx.curve_to(x - 10, FLOOR - 304, x - 12, FLOOR - 318, x, FLOOR - 332 * f); ctx.set_source_rgba(*hexc('#ffb02e')); ctx.fill()
    if pizza: pizzabox(ctx, x + 110, FLOOR - 240)

def pizzabox(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-70, -22, 140, 22); ctx.set_source_rgba(*hexc('#d9a86c')); ctx.fill()
    ctx.save(); ctx.translate(0, -26); ctx.scale(1, 0.28); circle(ctx, 0, 0, 62, hexc('#ffcf5a')); circle(ctx, 0, 0, 52, hexc('#ffb02e', 0.5)); ctx.restore()
    for dx, dy in ((-24, -30), (14, -34), (30, -24), (-6, -22)): circle(ctx, dx, dy, 9, hexc('#e8455f'))
    ctx.restore()

def frame(ctx, t):
    ctx.save()
    if t < 3.4:        # GANCHO: sartén en llamas, humo, cara enorme
        punch = 1 - seg(t, 0, 0.4)
        z = lerp(2.5, 2.7, seg(t, 0, 3.4)) + 0.45 * punch
        camera(ctx, z, CX + math.sin(t * 60) * 8 * clamp(1 - t / 0.5), 1700); living(ctx, t)
        table(ctx, 800, t)
        smoke(ctx, CX, FLOOR - 300, t, 1.0)
        jit = math.sin(t * 36) * 8
        hands = person(ctx, dict(kind='hombre', x=CX, face='wow' if t % 1.4 < 0.9 else 'strain', sweat=t, shake=math.sin(t * 30) * 3,
                                 hL=(-70, -150 + jit), hR=(68, -150 - jit)))
        pan(ctx, (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 + 20, flame=1.0, t=t, s=1.15)
        soot(ctx, CX, FLOOR - 362, 56, 0.6 + 0.4 * seg(t, 0, 2))
    elif t < 8.4:      # pánico: abanica el humo, la mesa de aniversario se ve al fondo
        lt = t - 3.4
        x = lerp(CX, 650, seg(lt, 0, 2.2)) + math.sin(lt * 5) * 20 * (1 - seg(lt, 2.2, 3.0))
        camera(ctx, lerp(1.85, 1.65, seg(lt, 0, 5)), lerp(CX, 700, seg(lt, 0, 3.5)), 1500); living(ctx, t)
        table(ctx, 830, t, lit=True)
        smoke(ctx, x, FLOOR - 200, t, 1.0 - 0.45 * seg(lt, 2, 5), n=10, spread=240)
        fan = math.sin(lt * 14) * 60
        panshow = lt < 2.6
        hands = person(ctx, dict(kind='hombre', x=x, walk=t * 9 if lt < 2.2 else None, face='wow' if lt < 3.4 else 'sad', sweat=t if lt < 3.4 else 0,
                                 tear=(lt - 3.4) * 1.2 if lt > 3.4 else 0, look=0.5,
                                 crouch=0.3 * seg(lt, 3.2, 4.0), hL=(-90 + fan * 0.5, -230 + fan), hR=(70, -150) if panshow else (30, -90)))
        if panshow: pan(ctx, hands[1][0] + 10, hands[1][1] + 20, flame=1 - seg(lt, 1.8, 2.6), t=t, s=1.0)
        else: pan(ctx, x + 110, FLOOR - 28, flame=0, t=t, s=0.9)
        soot(ctx, x, FLOOR - 362 + 0.3 * 55 * seg(lt, 3.2, 4.0), 56, 1.0)
    elif t < 12.2:     # entra ella con la pizza
        lt = t - 8.4
        camera(ctx, lerp(1.75, 1.95, seg(lt, 0, 3.8)), lerp(640, 700, seg(lt, 0, 3.8)), 1520); living(ctx, t)
        table(ctx, 860, t, lit=True)
        wx = lerp(1150, 840, seg(lt, 0, 1.3)); show = seg(lt, 1.6, 2.1)
        smoke(ctx, 600, FLOOR - 200, t, 0.35, n=6)
        person(ctx, dict(kind='hombre', x=560, crouch=0.35 * (1 - seg(lt, 2.3, 2.8)), face='sad' if lt < 2.2 else 'wow', look=1,
                         tear=lt * 1.1 if lt < 2.2 else 0, hL=(-60, -110), hR=(60, -120)))
        soot(ctx, 560, FLOOR - 362 + 19 * (1 - seg(lt, 2.3, 2.8)), 56)
        pan(ctx, 450, FLOOR - 24, flame=0, t=t, s=0.9)
        hands = person(ctx, dict(kind='mujer', x=wx, walk=t * 9 if lt < 1.3 else None, face='wow' if lt < 1.6 else 'happy', look=-1,
                                 hL=(-70, -150), hR=(lerp(60, 90, show), lerp(-150, -230, show))))
        pizzabox(ctx, hands[1][0] - 16, hands[1][1] + 6, 1.0, -0.1 * show)
        if lt > 2.3:
            for i in range(5):
                q = ((lt - 2.3) * 0.6 + i / 5) % 1.0
                heart(ctx, 700 + math.sin(i * 2 + q * 5) * 110, FLOOR - 420 - q * 360, 18, hexc('#ff4f7a', 1 - q))
    elif t < 15.6:     # ella le limpia el hollín, beso, ríen
        lt = t - 12.2
        camera(ctx, lerp(2.0, 2.45, seg(lt, 0, 3.4)), 620, 1620); living(ctx, t)
        ctx.rectangle(-900, -900, 2900, 3400); ctx.set_source_rgba(0.12, 0.05, 0.2, 0.22); ctx.fill()
        table(ctx, 900, t, lit=True, pizza=True)
        kiss = seg(lt, 1.8, 2.5)
        bob = abs(math.sin(lt * 9)) * 16 * (lt < 1.8)
        person(ctx, dict(kind='hombre', x=560, face='happy', y=FLOOR - bob, look=1, hL=(-60, -120), hR=(60, -120)))
        soot(ctx, 560, FLOOR - 362 - bob, 56)
        wipe = math.sin(lt * 10) * 14 * (lt < 1.8)
        person(ctx, dict(kind='mujer', x=lerp(740, 690, seg(lt, 0, 0.8)), face='happy', look=-1, y=FLOOR - bob,
                         hL=(-60, -150), hR=(lerp(-96, -92, 0) + wipe, -300 if lt < 1.8 else -250)))
        if kiss > 0.3:
            heart(ctx, 625, FLOOR - 470 - 120 * kiss, 26, hexc('#ff4f7a', 1 - 0.4 * kiss))
        for i, (dx, ph, r) in enumerate(HEARTS):
            q = ((lt) * 0.45 + ph) % 1.0
            heart(ctx, 620 + dx, FLOOR - 200 - q * 560, r * 0.7, hexc('#ff4f7a', 0.8 * (1 - q) * seg(lt, 1.4, 2.0)))
    else:              # BUCLE: mismo encuadre que el fotograma 0, sin humo, vela en la sartén, ella besa su mejilla
        lt = t - 15.6
        z = lerp(2.5, 2.7, seg(lt, 0, 4.4))
        camera(ctx, z, CX + 50, 1700); living(ctx, t)
        ctx.rectangle(-900, -900, 2900, 3400); ctx.set_source_rgba(0.12, 0.05, 0.2, 0.2 * seg(lt, 0, 0.8)); ctx.fill()
        person(ctx, dict(kind='mujer', x=CX + 150, s=1.0, face='happy', look=-1, blink=blinkat(t), hL=(-60, -140), hR=(-30, -140)))
        hands = person(ctx, dict(kind='hombre', x=CX, face='happy', blink=blinkat(t, 2.9, 0.3), look=0.8,
                                 hL=(-70, -150), hR=(68, -150)))
        soot(ctx, CX, FLOOR - 362, 56)
        pan(ctx, (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 + 20, flame=0, t=t, candle=True, s=1.15)
        for i in range(5):
            q = (lt * 0.4 + i / 5) % 1.0
            heart(ctx, CX - 130 + i * 90 + math.sin(q * 6 + i) * 20, FLOOR - 640 - q * 340, 24, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 8.4, 12.2, 15.6)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=8.4)
    s.song(mood='calm', chords='warm', bpm=80, t0=8.4, dur=3.8)
    s.song(mood='tender', chords='hope', bpm=88, t0=12.2)
    for n, at, g in (('thud', 0.05, .28), ('pop', 0.9, .18), ('swoosh', 3.4, .2), ('step', 4.2, .15), ('step', 4.8, .15),
                     ('chime', 9.8, .22), ('pop', 10.5, .22), ('sparkle', 14.1, .22), ('pop', 14.6, .2), ('chime', 16.8, .2)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.5, 6.5, 9.5, 11.0, 13.0, 14.5, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
