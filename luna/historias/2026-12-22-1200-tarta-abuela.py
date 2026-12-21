"""22 dic 12:00 · EMOCIONAL: la nieta tropieza con la tarta; la abuela convierte el desastre en juego."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
from lib2d import camera as cam_base
DUR = 20.0
CREAM, PINK = '#fff4e6', '#ff7aa8'

def camera(ctx, z, cx, floor_screen=1500):
    cam_base(ctx, z * 1.08, cx, floor_screen + 90)

def cake(ctx, x, y, ang=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-70, -10, 140, 14); ctx.set_source_rgba(*hexc('#c9ced8')); ctx.fill()
    ctx.rectangle(-58, -70, 116, 60); ctx.set_source_rgba(*hexc(PINK)); ctx.fill()
    ctx.rectangle(-58, -76, 116, 18); ctx.set_source_rgba(*hexc(CREAM)); ctx.fill()
    for i in range(6): circle(ctx, -48 + i * 19, -60, 9, hexc(CREAM))
    for i in range(3):
        cx = -30 + i * 30
        limb(ctx, [(cx, -78), (cx, -106)], 7, '#4ab5ff'); circle(ctx, cx, -116, 8, hexc('#ffd84d'))
    ctx.restore()

def splat(ctx, x, k=1.0):
    for dx, r in ((-90, 26), (-45, 44), (10, 56), (62, 38), (105, 20)):
        ctx.save(); ctx.translate(x + dx, FLOOR + 6); ctx.scale(1, 0.45); circle(ctx, 0, 0, r * k, hexc(CREAM)); ctx.restore()
    ctx.save(); ctx.translate(x, FLOOR - 8); ctx.scale(1, 0.55); circle(ctx, 0, 0, 52 * k, hexc(PINK)); ctx.restore()
    limb(ctx, [(x + 30, FLOOR - 20), (x + 62, FLOOR - 58)], 8, '#4ab5ff')

def blobs(ctx, x, y, q, n=26, spread=260):
    for i, (dx, sp, col, ph) in enumerate(CONF[:n]):
        circle(ctx, x + dx * spread * min(1, q * 1.8), y - 260 * sp * q + 420 * q * q, 7 + (i % 4) * 4,
               hexc(CREAM if i % 3 else PINK, clamp(1.6 - q)))

def nose(ctx, x, hy, r=15):
    circle(ctx, x, hy + 10, r, hexc('#ffffff')); circle(ctx, x - 4, hy + 6, r * 0.4, hexc(PINK))

def cupcake(ctx, x, y, t):
    ctx.move_to(x - 24, y - 26); ctx.line_to(x + 24, y - 26); ctx.line_to(x + 17, y + 10); ctx.line_to(x - 17, y + 10); ctx.close_path()
    ctx.set_source_rgba(*hexc('#4ab5a5')); ctx.fill()
    for dx, dy, r in ((-13, -32, 16), (13, -32, 16), (0, -45, 17)): circle(ctx, x + dx, y + dy, r, hexc(CREAM))
    limb(ctx, [(x, y - 58), (x, y - 82)], 7, '#ff4fa3')
    f = 1 + 0.18 * math.sin(t * 17)
    circle(ctx, x, y - 95, 46 * f, hexc('#ffd84d', 0.18)); circle(ctx, x, y - 95, 11 * f, hexc('#ffb02e')); circle(ctx, x, y - 92, 5, hexc('#fff1b8'))

def frame(ctx, t):
    ctx.save()
    if t < 3.2:     # gancho: la tarta vuela
        punch = 1 - seg(t, 0, 0.45)
        z = lerp(2.0, 1.85, seg(t, 0, 3.2)) + 0.55 * punch
        sh = math.sin(t * 70) * 14 * clamp(1 - abs(t - 1.15) / 0.3)
        camera(ctx, z, 540 + sh); living(ctx, t)
        fall = clamp(t / 1.15)
        person(ctx, dict(kind='abuela', x=390, face='wow' if t < 2.2 else 'sad', shake=math.sin(t * 50) * 3 * (1 - fall),
                         hL=(-95, -310 if t < 1.4 else -190), hR=(95, -310 if t < 1.4 else -190)))
        stumble = 1 - seg(t, 1.0, 1.7)
        ctx.save(); ctx.translate(690, FLOOR); ctx.rotate(-0.38 * stumble); ctx.translate(-690, -FLOOR)
        person(ctx, dict(kind='nieta', x=690, s=1.25, face='wow' if t < 1.7 else 'sad', lift=30 * stumble,
                         hL=(-80, -200 if t < 1.7 else -90), hR=(70, -210 if t < 1.7 else -90), rel=False))
        ctx.restore()
        if t < 1.15:
            cake(ctx, lerp(580, 540, fall), lerp(FLOOR - 370, FLOOR - 40, fall ** 2), -0.4 - fall * 2.4, 1.15)
        else:
            splat(ctx, 540, ease((t - 1.15) / 0.2)); blobs(ctx, 540, FLOOR - 50, t - 1.15)
    elif t < 7.4:   # la nieta llora
        lt = t - 3.2
        z = lerp(1.95, 2.2, seg(lt, 0, 4.2)); camera(ctx, z, lerp(615, 600, seg(lt, 0, 4)), 1520); living(ctx, t)
        splat(ctx, 540)
        ax = lerp(250, 500, seg(lt, 1.0, 2.6))
        person(ctx, dict(kind='abuela', x=ax, face='sad' if lt < 3.2 else 'smile', look=1, walk=t * 8 if 1.0 < lt < 2.6 else None,
                         crouch=0.25 * seg(lt, 3.2, 3.8), hL=(-70, -120), hR=(95, -170 if lt > 3.2 else -120)))
        sob = math.sin(lt * 14) * 4 * (1 - seg(lt, 3.3, 3.8))
        rub = math.sin(lt * 11) * 10
        person(ctx, dict(kind='nieta', x=690, s=1.2, y=FLOOR + abs(sob), shake=sob, face='sad', tear=lt * 1.3, look=-0.5,
                         hL=(-22 + rub, -188), hR=(22 - rub, -188), rel=False))
    elif t < 11.4:  # la abuela se pone nata en la nariz
        lt = t - 7.4
        z = lerp(2.2, 2.45, seg(lt, 0, 4)); camera(ctx, z, 560, 1520); living(ctx, t)
        dip = seg(lt, 0.2, 0.8) * (1 - seg(lt, 1.2, 1.8)); tap = seg(lt, 1.3, 1.9)
        splat(ctx, 540)
        c = 0.9 * dip + 0.25
        hand = (lerp(100, 6, tap), lerp(lerp(-120, -40, dip), -325, tap))
        person(ctx, dict(kind='abuela', x=490, crouch=c, face='happy' if lt > 2.0 else ('determined' if lt < 1.3 else 'smile'),
                         look=1 if 2.4 < lt else 0, hL=(-70, -130), hR=hand if lt < 2.5 else (80, -180 + math.sin(lt * 9) * 30)))
        hy = FLOOR - 338 + c * 60
        if lt > 1.85:
            nose(ctx, 490, hy, 17 + 4 * max(0, math.sin((lt - 1.85) * 9)) * (1 - seg(lt, 2, 2.8)))
            for i in range(4):
                a = i * 1.57 + lt * 3; star(ctx, 490 + math.cos(a) * 95, hy + math.sin(a) * 75, 16 * (1 - seg(lt, 2.4, 3.0)), hexc('#ffd84d'))
        laugh = lt > 2.3
        person(ctx, dict(kind='nieta', x=670, s=1.2, face='happy' if laugh else ('wow' if lt > 1.8 else 'sad'), look=-1,
                         tear=0 if lt > 1.8 else lt, y=FLOOR - abs(math.sin(lt * 10)) * 18 * laugh,
                         hL=(-45, -150) if laugh else (-30, -100), hR=(45, -150) if laugh else (30, -100), rel=False))
    elif t < 14.9:  # guerra de nata
        lt = t - 11.4
        z = lerp(2.15, 1.95, seg(lt, 0, 3.5)); camera(ctx, z, 560 + math.sin(lt * 3) * 18, 1500); living(ctx, t)
        splat(ctx, 540)
        hop = abs(math.sin(lt * 7)) * 30
        boop = seg(lt, 0.3, 0.8)
        person(ctx, dict(kind='abuela', x=480, face='happy', y=FLOOR - hop * 0.3, hL=(-110, -230 + math.sin(lt * 9) * 60),
                         hR=(lerp(70, 140, boop), lerp(-150, -210, boop) if lt < 1.4 else -230 - math.sin(lt * 9) * 60)))
        nose(ctx, 480, FLOOR - 338 - hop * 0.3)
        person(ctx, dict(kind='nieta', x=660, s=1.25, face='happy', y=FLOOR - hop, dangle=None,
                         hL=(-75, -210 + math.sin(lt * 11) * 40), hR=(75, -210 - math.sin(lt * 11) * 40), rel=False))
        if lt > 0.8: nose(ctx, 660, FLOOR - 205 * 1.25 - hop, 16)
        for start in (0.8, 1.9, 2.7):
            if 0 < lt - start < 1.2: blobs(ctx, 570, FLOOR - 250, lt - start, 30, 300)
    else:           # el final: una magdalena con una vela
        lt = t - 14.9
        z = lerp(2.0, 2.5, seg(lt, 0, 5)); camera(ctx, z, 560, 1540); living(ctx, t)
        ctx.rectangle(-900, -900, 2900, 3400); ctx.set_source_rgba(0.12, 0.05, 0.2, 0.38 * seg(lt, 0, 0.6)); ctx.fill()
        give = seg(lt, 0.4, 1.6)
        person(ctx, dict(kind='abuela', x=480, crouch=0.35, face='wow' if 0.8 < lt < 2.2 else 'happy', look=0.8, tear=(lt - 2.2) * 0.5 if 2.2 < lt < 3.4 else 0,
                         hL=(20 if lt > 2.4 else -60, -200 if lt > 2.4 else -120), hR=(120, -170) if lt > 1.8 else (70, -120)))
        nose(ctx, 480, FLOOR - 338 + 21)
        nx = lerp(760, 650, give)
        hands = person(ctx, dict(kind='nieta', x=nx, s=1.2, face='happy', look=-1, walk=lt * 9 if lt < 1.4 else None,
                                 hL=(-62, -125), hR=(-30, -122), rel=False))
        nose(ctx, nx, FLOOR - 205 * 1.2, 15)
        cupcake(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1] - 8, t)
        if lt > 2.0:
            for (dx, ph, r) in HEARTS:
                q = ((lt - 2.0) * 0.3 + ph) % 1.0
                heart(ctx, 565 + dx * 0.9, FLOOR - 150 - q * 420, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 2.0, 2.6)))
    ctx.restore()
    flash(ctx, t, (3.2, 7.4, 11.4, 14.9)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=104, t0=0, dur=3.2)
    s.song(mood='tender', chords='warm', bpm=80, t0=3.2, dur=6.0)
    s.song(mood='upbeat', chords='hope', bpm=104, t0=9.2, dur=5.7, gain=0.85)
    s.song(mood='tender', chords='hope', bpm=84, t0=14.9)
    for n, at, g in (('swoosh', 0.05, .25), ('thud', 1.15, .3), ('pop', 9.25, .3), ('pop', 12.2, .25), ('pop', 13.3, .2),
                     ('chime', 16.5, .2), ('sparkle', 17.0, .2)):
        s.sfx(n, at, g)
    s.save(path)
