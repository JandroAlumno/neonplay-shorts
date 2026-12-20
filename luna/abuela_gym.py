"""Piloto A (20 dic 2026): animación 2D por código, sin palabras.
Historia: la abuela llega al gimnasio, no puede con la mancuerna, entrena día tras día,
la levanta... y al final coge en brazos a su nieta. 21 s, 1080x1920, 30 fps.
Uso: python3 abuela_gym.py <salida_sin_audio.mp4>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib2d import *

DUR = 21.0
# ---------------- guion ----------------
def blinkat(t, every=2.7, off=0.0): return ((t + off) % every) < 0.12

def frame(ctx, t):
    ctx.save()
    if t < 4.0:            # 1. llega al gimnasio
        z = lerp(1.38, 1.46, seg(t, 0, 4)); cam = (600, 1450 - 540 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        lifty = (math.sin(t * 5.2) * 0.5 + 0.5)
        hy = -300 - 150 * lifty
        hands = person(ctx, dict(kind='chico', x=800, s=1.15, hL=(-90, hy), hR=(90, hy), face='determined', blink=blinkat(t, 3.1)))
        dumbbell(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1], 330, 1.1)
        walking = t < 2.6
        x = lerp(-140, 380, seg(t, 0, 2.6) if True else 1)
        f = 'smile' if t < 2.8 else 'wow'
        person(ctx, dict(kind='abuela', x=x, walk=t * 9 if walking else None, face=f, look=1 if t > 2.8 else 0,
                         blink=blinkat(t, 2.3), shake=math.sin(t * 60) * 3 if 3.0 < t < 3.3 else 0,
                         hL=(-60, -110), hR=(70, -150) if walking else (60, -110)))
        if walking and int(t * 6) % 2 == 0: pass
    elif t < 8.6:          # 2. no puede con la mancuerna
        lt = t - 4.0
        z = 1.75; cam = (360, 1450 - 560 / 1.75)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        crouch = seg(lt, 0, 0.8) * (1 - seg(lt, 3.6, 4.0))
        straining = 0.8 < lt < 3.4
        up = (math.sin(lt * 9) * 0.5 + 0.5) * 18 * seg(lt, 0.9, 1.4) if straining else 0
        shake = math.sin(lt * 70) * 4 if straining else 0
        if lt < 3.6:
            barY = FLOOR - 36 - up; hand = (-50, -36 - up); handR = (50, -36 - up)
            P = dict(kind='abuela', x=360, crouch=crouch, shake=shake, face='strain' if straining else 'determined',
                     sweat=lt if straining else 0, hL=hand, hR=handR, rel=False)
            person(ctx, P)
            dumbbell(ctx, 360 + shake, barY, 220, 1.15)
        else:
            bounce = max(0, math.sin((lt - 3.4) * 20) * 10 * (1 - seg(lt, 3.4, 3.9)))
            dumbbell(ctx, 360, FLOOR - 36 - bounce, 220, 1.15)
            f = 'sad' if lt < 4.05 else 'determined'
            nod = math.sin((lt - 4.05) * 14) * 6 if lt > 4.05 else 0
            person(ctx, dict(kind='abuela', x=360, crouch=crouch, face=f, blink=blinkat(t, 2.0),
                             hL=(-80, -110), hR=(80, -110) if lt < 4.05 else (75, -150), y=FLOOR + nod * 0.3))
    elif t < 13.0:         # 3. día tras día
        lt = t - 8.6; z = 1.55; cam = (560, 1450 - 560 / 1.55)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        cyc = lt / 4.4 * 3.0; p = cyc % 1.0; day = int(cyc)
        isday = p < 0.6
        if isday: sky = (hexc('#7fd3ff'), hexc('#d9f3ff'), ('sun', p / 0.6))
        else: sky = (hexc('#1b1f4a'), hexc('#3b3170'), ('moon', (p - 0.6) / 0.4))
        gym(ctx, t, sky)
        rep = (math.sin(lt * 7.5) * 0.5 + 0.5)
        height = [0.35, 0.65, 1.0][min(day, 2)] * rep
        size = [0.7, 0.85, 1.0][min(day, 2)]
        hy = lerp(-30, -175, height)
        hands = person(ctx, dict(kind='abuela', x=560, headband=True, face='strain' if rep > 0.6 else 'determined',
                                 sweat=lt, hL=(-70, hy), hR=(70, hy), blink=False))
        for h in hands: dumbbell(ctx, h[0], h[1], 90 * size, 0.55 * size)
        # contador de días (marcas de tiza)
        for i in range(day + 1):
            limb(ctx, [(300 + i * 34, 1010), (310 + i * 34, 1090)], 8, '#ffffff')
    elif t < 15.6:         # 4. ¡lo consigue!
        lt = t - 13.0; z = lerp(1.6, 1.4, seg(lt, 0, 1)); cam = (560, 1450 - 600 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        k = seg(lt, 0.0, 0.75)
        hy = lerp(-150, -460, k)
        f = 'strain' if k < 0.9 else 'happy'
        hands = person(ctx, dict(kind='abuela', x=480, headband=True, face=f, hL=(-90, hy), hR=(90, hy),
                                 shake=math.sin(lt * 60) * 3 * (1 - k), crouch=0.3 * (1 - k)))
        dumbbell(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1], 250, 1.15)
        if lt > 0.75:
            q = lt - 0.75
            for (dx, sp, col, ph) in CONF:
                x = 480 + dx * 420 * min(1, q * 1.6); y = 700 - 300 * sp * q + 380 * q * q
                ctx.save(); ctx.translate(x, y); ctx.rotate(ph + q * 6)
                ctx.rectangle(-7, -12, 14, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
            for i in range(5):
                a = i / 5 * 6.28 + q; r = 150 + q * 60
                star(ctx, 480 + math.cos(a) * r, 700 + math.sin(a) * r * 0.6, 24 * (1 - seg(q, 1.2, 1.8)), hexc('#ffd84d'))
        gx = lerp(1250, 860, seg(lt, 0.6, 1.3))
        person(ctx, dict(kind='chico', x=gx, s=1.15, walk=lt * 9 if lt < 1.3 else None, face='happy' if lt > 1.3 else 'wow',
                         thumb=lt > 1.4, hL=(-80, -110), hR=(60, -250) if lt > 1.4 else (80, -110)))
    else:                  # 5. la nieta
        lt = t - 15.6
        z = lerp(1.4, 1.62, seg(lt, 0, 5.4)); cam = (lerp(600, 500, seg(lt, 0, 5)), 1450 - 600 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        living(ctx, t)
        gx = 430
        reach = seg(lt, 1.5, 2.0); up = seg(lt, 2.1, 2.9)
        sway = math.sin((lt - 2.9) * 2.4) * 14 * seg(lt, 2.9, 3.4)
        if lt < 2.1:
            nx = lerp(1150, 610, seg(lt, 0.15, 1.6))
            person(ctx, dict(kind='nieta', x=nx, walk=lt * 13 if lt < 1.6 else None, face='happy',
                             hL=(-30, -240), hR=(30, -240), rel=False))
            gh = lerp(-110, -40, reach)
            person(ctx, dict(kind='abuela', x=gx, face='wow' if lt < 1.0 else 'happy', blink=blinkat(t, 2.2),
                             crouch=reach * 0.6, hL=(80, gh), hR=(150, gh)))
        else:
            hy = lerp(-120, -395, up); hx = lerp(150, 115, up)
            hands = person(ctx, dict(kind='abuela', x=gx + sway, face='happy', crouch=0.6 * (1 - up),
                                     hL=(hx - 55, hy), hR=(hx + 55, hy)))
            mx = (hands[0][0] + hands[1][0]) / 2; my = (hands[0][1] + hands[1][1]) / 2
            person(ctx, dict(kind='nieta', x=mx, y=my + 70, face='happy', dangle=lt * 5, lift=0,
                             hL=(-70, -260), hR=(70, -260), rel=False))
            if lt > 3.0:
                for (dx, ph, r) in HEARTS:
                    q = ((lt - 3.0) * 0.35 + ph) % 1.0
                    heart(ctx, gx + dx, 820 - q * 520, r, hexc('#ff4f7a', 0.9 * (1 - q)))
    ctx.restore()
    # transiciones (destello) y viñeta
    for b in (4.0, 8.6, 13.0, 15.6):
        a = clamp(1 - abs(t - b) / 0.16)
        if a > 0:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a * 0.85); ctx.fill()
    vg = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    ctx.rectangle(0, 0, W, H); ctx.set_source(vg); ctx.fill()
    if t > 20.2:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 0.95, 0.85, seg(t, 20.2, 21.0) * 0.5); ctx.fill()

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[1.5, 3.4, 5.8, 8.2, 10.5, 12.3, 14.2, 17.0, 19.5])
    else:
        import subprocess as sp
        sp.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'abuela_gym_audio.py'), out + '.wav'], check=True)
        render(frame, out, DUR, wav=out + '.wav')
