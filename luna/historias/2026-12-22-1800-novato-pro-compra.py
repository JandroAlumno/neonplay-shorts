"""22 dic 18:00 · NOVATO vs PRO: llevar la compra. El novato carga 6 bolsas; la pro usa un carrito."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
ORANGE = '#ff9d2e'

def bag(ctx, x, y, s=1.0, ang=0.0):
    """Bolsa de papel; (x, y) = asa."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.arc(0, 20, 18, math.pi, 2 * math.pi); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#8a5a3c')); ctx.stroke()
    limb(ctx, [(10, 24), (26, -4)], 14, '#3fae6a'); circle(ctx, -18, 16, 13, hexc('#e8455f')); limb(ctx, [(-2, 26), (-8, -6)], 12, '#e8c27a')
    ctx.move_to(-34, 22); ctx.line_to(34, 22); ctx.line_to(42, 98); ctx.line_to(-42, 98); ctx.close_path()
    ctx.set_source_rgba(*hexc('#d9a86c')); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*hexc('#8a5a3c')); ctx.stroke()
    ctx.restore()

def orange(ctx, x, y, r=17):
    circle(ctx, x, y, r, hexc(ORANGE)); circle(ctx, x - r * 0.3, y - r * 0.3, r * 0.25, hexc('#ffd27a'))

def burst(ctx, x, y, q, n=16):
    """Naranjas que salen disparadas y quedan en el suelo."""
    for i, (dx, sp, col, ph) in enumerate(CONF[:n]):
        ox = x + dx * 150 * min(q, 0.9)
        oy = y - 420 * sp * q + 800 * q * q
        if q > 0.3 and oy > FLOOR - 16: oy = FLOOR - 16 + (i % 3) * 12
        orange(ctx, ox, oy)

def cart(ctx, x, t, roll=True):
    ctx.save(); ctx.translate(x, FLOOR)
    for dx, s in ((-28, 0.85), (30, 0.85), (2, 0.95)): bag(ctx, dx, -215 - (25 if dx == 2 else 0), s)
    ctx.move_to(-72, -165); ctx.line_to(72, -165); ctx.line_to(56, -62); ctx.line_to(-56, -62); ctx.close_path()
    ctx.set_source_rgba(*hexc('#4ab5ff', 0.92)); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#1f5f8a')); ctx.stroke()
    for i in range(-2, 3): limb(ctx, [(i * 25, -160), (i * 21, -66)], 4, '#1f5f8a')
    limb(ctx, [(-68, -165), (-104, -210)], 10, '#1f5f8a')
    for wx in (-42, 42):
        circle(ctx, wx, -26, 26, hexc('#2b2b33')); circle(ctx, wx, -26, 9, hexc('#c9ced8'))
        a = t * 9 if roll else 0
        limb(ctx, [(wx - 18 * math.cos(a), -26 - 18 * math.sin(a)), (wx + 18 * math.cos(a), -26 + 18 * math.sin(a))], 4, '#c9ced8')
    ctx.restore()

def street(ctx, t, speed=0):
    ctx.save(); ctx.translate(-(t * speed) % 200, 0); park(ctx, t); ctx.restore()

def novato(ctx, t):
    ctx.save()
    if t < 6.5:
        z = 1.6 + 0.55 * (1 - seg(t, 0, 0.5))
        sh = math.sin(t * 70) * 12 * clamp(1 - abs(t - 0.55) / 0.35)
        camera(ctx, z, 540 + sh, 1500); park(ctx, t)
        broke = t > 0.5
        down = seg(t, 2.4, 3.2)
        grab = math.sin(t * 7) * 40
        hands = person(ctx, dict(kind='hombre', x=540, crouch=0.2 + 0.7 * down, face='wow' if t < 2.6 else 'strain',
                                 sweat=t, shake=math.sin(t * 40) * 4,
                                 hL=(-82, -215 + math.sin(t * 9) * 14) if down < 0.5 else (-90, -60 + grab),
                                 hR=(82, -215 - math.sin(t * 9) * 14) if down < 0.5 else (90, -60 - grab)))
        for k, h in enumerate(hands):
            sx = -1 if k == 0 else 1
            if not broke or k == 0:
                for j in (2, 1, 0): bag(ctx, h[0] + sx * j * 17, h[1] - 8 + j * 20, 0.9, sx * j * 0.14 + math.sin(t * 8 + j) * 0.08)
            else:
                bag(ctx, h[0] + 10, h[1] - 8, 0.9, 0.9)
        if broke: burst(ctx, 640, FLOOR - 190, t - 0.5)
    elif t < 11.0:   # intenta con la cabeza y la boca: torre tambaleante
        lt = t - 6.5
        camera(ctx, lerp(1.5, 1.65, seg(lt, 0, 4.5)), 540, 1500); park(ctx, t)
        wob = math.sin(lt * 6) * (0.06 + 0.12 * seg(lt, 1.5, 3.2))
        fall = seg(lt, 3.2, 3.8)
        x = 540 + math.sin(lt * 6) * 45 * (1 - fall)
        for i in range(10): orange(ctx, 400 + i * 31, FLOOR - 16 + (i % 3) * 12)
        hands = person(ctx, dict(kind='hombre', x=x, walk=t * 8 if lt < 3.2 else None, crouch=fall * 0.9,
                                 face='strain' if lt < 2.6 else 'wow', sweat=lt, hL=(-85, -250), hR=(85, -250)))
        for k, h in enumerate(hands):
            sx = -1 if k == 0 else 1
            bag(ctx, h[0] + sx * 90 * fall, lerp(h[1] - 8, FLOOR - 100, fall), 0.95, sx * (wob + fall * 1.3))
        px, py = x, FLOOR - 418 + 50 * fall
        for i in range(3):
            tx = px + math.sin(lt * 6 - i * 0.6) * (10 + i * 24 * seg(lt, 0.8, 3)) + fall * (i + 1) * 62
            ty = lerp(py - 98 - i * 80, FLOOR - 98 - (i % 2) * 20, fall)
            bag(ctx, tx, ty, 0.85, wob * (i + 1) + fall * (i + 1) * 0.8)
        if lt > 3.2: burst(ctx, x + 40, FLOOR - 300, lt - 3.2)
    else:            # rendido en el suelo
        lt = t - 11.0
        camera(ctx, lerp(1.75, 2.0, seg(lt, 0, 4)), 540, 1500); park(ctx, t)
        for i, dx in enumerate((-105, 100)): bag(ctx, 540 + dx, FLOOR - 90, 0.95, (-1) ** i * 1.3)
        for i in range(12): orange(ctx, 395 + i * 27, FLOOR - 16 + (i % 3) * 12)
        person(ctx, dict(kind='hombre', x=540, crouch=1.0, y=FLOOR + 20, shake=math.sin(t * 25) * 3, face='sad', tear=lt * 0.9, sweat=lt,
                         look=1 if lt > 1.8 else 0, hL=(-60, -70), hR=(24, -285) if lt < 1.8 else (80, -80)))
        q = (lt % 1.8) * 1.1
        orange(ctx, 545, min(FLOOR - 325, FLOOR - 800 + 700 * min(q, 0.8)) - (abs(math.sin(q * 5)) * 45 if q > 0.8 else 0), 22)
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 1.55 if t < 11 else lerp(1.55, 1.7, seg(t, 11, 15))
    camera(ctx, z, 535, 1500)
    stop = t >= 11.0
    street(ctx, t, 0 if stop else 90)
    bob = math.sin(t * 8)
    cart(ctx, 600, t, not stop)
    person(ctx, dict(kind='mujer', x=450, walk=None if stop else t * 8, face='happy' if (t % 3.4) > 1.7 else 'smile',
                     look=-1 if stop else 0.6, thumb=2.5 < t < 4.5,
                     hL=(-78, -200 + bob * 25) if not stop else (-85 + math.sin(t * 9) * 25, -320),
                     hR=(46, -208), rel=False))
    if not stop:
        for i in range(3):
            q = (t * 0.55 + i / 3) % 1.0
            x = 400 - 40 * q + math.sin(q * 9) * 14; y = FLOOR - 400 - 190 * q
            circle(ctx, x, y, 10, hexc('#8e5bd6', 1 - q)); limb(ctx, [(x + 9, y), (x + 9, y - 34)], 5, '#8e5bd6')
    ctx.restore()

def final(ctx, t):
    lt = t - 15.0
    ctx.save()
    camera(ctx, lerp(1.95, 2.2, seg(lt, 0, 5)), 540, 1520)
    go = seg(lt, 2.4, 3.0)
    street(ctx, t, 110 * go)
    for i in range(6): orange(ctx, 300 + i * 90, FLOOR - 16 + (i % 3) * 12)
    share = seg(lt, 0.4, 1.8)
    cx = lerp(760, 570, share)
    cart(ctx, cx, t, lt < 1.8 or go > 0)
    person(ctx, dict(kind='mujer', x=lerp(840, 690, share), walk=t * 8 if lt < 1.8 or go > 0.3 else None, face='happy', look=-1,
                     thumb=1.8 < lt < 3.0, hL=(-90, -190), hR=(70, -260 if 1.8 < lt else -120)))
    person(ctx, dict(kind='hombre', x=cx - 150, walk=t * 8 if go > 0.3 else None, crouch=0.8 * (1 - seg(lt, 0.8, 1.6)),
                     face='sad' if lt < 0.7 else ('wow' if lt < 1.8 else 'happy'), look=1, hL=(-70, -130), hR=(48, -210) if lt > 1.6 else (80, -130)))
    if lt > 2.0:
        q = lt - 2.0
        for i, (dx, sp, col, ph) in enumerate(CONF):
            x = 540 + dx * 330 * min(1, q * 1.5); y = FLOOR - 450 - 250 * sp * q + 260 * q * q
            ctx.save(); ctx.translate(x, y); ctx.rotate(ph + q * 6); ctx.rectangle(-5, -9, 10, 18); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
    ctx.restore()

def frame(ctx, t):
    if t < 15.0: split_screen(ctx, t, novato, pro)
    else: final(ctx, t)
    flash(ctx, t, (6.5, 11.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=108, t0=0, dur=11.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=11.0, dur=4.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.55, .3), ('pop', 0.75, .22), ('thud', 3.0, .2), ('swoosh', 6.5, .2), ('thud', 10.1, .3),
                     ('pop', 11.9, .22), ('chime', 16.6, .22), ('sparkle', 17.1, .2)):
        s.sfx(n, at, g)
    s.save(path)
