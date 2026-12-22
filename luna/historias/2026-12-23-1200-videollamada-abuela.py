"""23 dic 12:00 · EMOCIONAL. Gancho: problema instantáneo (videollamada congelada, modelo wifi).
La abuela con la tablet congelada y cara enorme; la busca por la casa; suena el timbre: la nieta estaba en la puerta. Abrazo y bucle."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
from lib2d import camera as cam_base
DUR = 20.0
CX = 540

def camera(ctx, z, cx, floor_screen=1500):
    cam_base(ctx, z, cx, floor_screen)

def wifi(ctx, x, y, s, ok, t):
    col = hexc('#2fbf9b') if ok else hexc('#e8455f', 0.55 + 0.45 * (math.sin(t * 14) > 0))
    for i, r in enumerate((26, 48, 70)):
        ctx.arc(x, y, r * s, math.pi * 1.25, math.pi * 1.75); ctx.set_line_width(11 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*col); ctx.stroke()
    circle(ctx, x, y, 8 * s, col)
    if not ok: limb(ctx, [(x - 40 * s, y - 70 * s), (x + 40 * s, y + 6 * s)], 9 * s, '#e8455f')

def tablet(ctx, hands, t, state, glitch=1.0):
    """Tablet entre las dos manos. state: 'frozen' (cara congelada + ruedita) | 'ok' (corazón)."""
    if len(hands) == 1: cx, cy = hands[0][0], hands[0][1] - 40; w, h = 150, 150
    else:
        (x0, y0), (x1, y1) = hands
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 8
        w, h = 150, 150
    ctx.save(); ctx.translate(cx, cy)
    ctx.rectangle(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgba(*hexc('#ffe9f1' if state == 'frozen' else '#fff4e6')); ctx.fill()
    if state == 'frozen':
        circle(ctx, 0, -6, 44, hexc('#f6cfb2'))
        for sx in (-1, 1): circle(ctx, sx * 16, -14, 6, hexc('#2b1d1d')); circle(ctx, sx * 30, -4 + 8, 8, hexc('#ff8a9a', 0.6))
        ctx.arc(0, 14, 11, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('#7a2e3a')); ctx.fill()
        for i in range(4):
            by = -60 + i * 38 + (math.floor(t * 9) * 17 % 23) * glitch
            ctx.rectangle(-w / 2, by, w, 7); ctx.set_source_rgba(*hexc(['#4ab5ff', '#ff4fa3'][i % 2], 0.55 * glitch)); ctx.fill()
        a = t * 8
        ctx.arc(w / 2 - 28, h / 2 - 26, 15, a, a + 4.4); ctx.set_line_width(7); ctx.set_source_rgba(*hexc('#8e5bd6')); ctx.stroke()
    else:
        heart(ctx, 0, -2, 38, hexc('#ff4f7a'))
        circle(ctx, w / 2 - 24, -h / 2 + 22, 9, hexc('#2fbf9b'))
    ctx.restore()

def tab_fall(ctx, x, q):
    y = FLOOR - 190 + 170 * min(1, q * q * 2.6)
    ctx.save(); ctx.translate(x, min(y, FLOOR - 14)); ctx.rotate(q * 3.2 if q < 0.65 else 0.2)
    ctx.rectangle(-75, -52, 150, 104); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()
    ctx.rectangle(-65, -42, 130, 84); ctx.set_source_rgba(*hexc('#fff4e6')); ctx.fill(); heart(ctx, 0, -4, 24, hexc('#ff4f7a'))
    ctx.restore()

def hold(t, amp=1.0):
    return math.sin(t * 38) * 7 * amp

def frame(ctx, t):
    ctx.save()
    if t < 3.4:        # GANCHO: tablet congelada, cara enorme, golpe de zoom
        punch = 1 - seg(t, 0, 0.4)
        z = lerp(2.55, 2.8, seg(t, 0, 3.4)) + 0.45 * punch
        camera(ctx, z, CX + math.sin(t * 60) * 8 * clamp(1 - t / 0.5), 1720); living(ctx, t)
        jit = hold(t)
        hands = person(ctx, dict(kind='abuela', x=CX, face='wow' if t % 1.6 < 1.0 else 'strain', sweat=t, shake=math.sin(t * 30) * 3,
                                 blink=False, hL=(-58, -190 + jit), hR=(58, -190 - jit)))
        tablet(ctx, hands, t, 'frozen')
        wifi(ctx, CX + 150, FLOOR - 520 - 20 * math.sin(t * 3), 0.8, False, t)
    elif t < 8.4:      # busca la señal por la casa
        lt = t - 3.4
        x = lerp(CX, 790, seg(lt, 0.2, 2.2)) if lt < 3.0 else lerp(790, 330, seg(lt, 3.0, 5.0))
        camera(ctx, lerp(1.75, 1.95, seg(lt, 0, 5)), lerp(CX, x, 0.8), 1500); living(ctx, t)
        up = seg(lt, 1.8, 2.5) * (1 - seg(lt, 2.9, 3.4))
        hy = -205 - 150 * up + math.sin(lt * 10) * 12
        hands = person(ctx, dict(kind='abuela', x=x, walk=t * 9 if (0.2 < lt < 2.2 or 3.0 < lt < 5.0) else None, lift=40 * up,
                                 face='strain' if up > 0.5 else 'wow', sweat=t, look=0.6,
                                 hL=(-70, hy), hR=(70, hy - math.sin(lt * 10) * 14)))
        tablet(ctx, hands, t, 'frozen')
        wifi(ctx, x + 40, FLOOR - 640 - 20 * up, 0.8, False, t)
    elif t < 12.0:     # se rinde; suena el timbre; mira a la puerta
        lt = t - 8.4
        camera(ctx, lerp(1.9, 2.15, seg(lt, 0, 3.6)), 420, 1540); living(ctx, t)
        drop = seg(lt, 0, 0.9); look = seg(lt, 2.3, 2.7)
        hands = person(ctx, dict(kind='abuela', x=330, crouch=0.35 * drop * (1 - look), face='sad' if lt < 2.3 else 'wow', tear=lt * 1.1 if lt < 2.3 else 0,
                                 look=1 if look > 0.5 else 0, hL=(-68, lerp(-205, -90, drop)), hR=(68, lerp(-205, -90, drop)), sweat=0))
        tablet(ctx, hands, t, 'frozen', glitch=0.4 * (1 - drop))
        if 2.3 < lt < 3.2:       # timbre: ondas
            for k in range(3):
                q = (lt - 2.3) / 0.9 - k * 0.15
                if 0 < q < 1: ctx.arc(690, FLOOR - 640, 40 + 90 * q, 0, 6.3); ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#ffd84d', 1 - q)); ctx.stroke()
    elif t < 15.4:     # entra la nieta corriendo, la abuela suelta la tablet y la abraza
        lt = t - 12.0
        camera(ctx, lerp(1.65, 2.0, seg(lt, 0, 3.4)), lerp(560, 480, seg(lt, 0, 3.4)), 1520); living(ctx, t)
        nx = lerp(900, 520, seg(lt, 0, 1.1)); met = seg(lt, 1.4, 1.9)
        ax = 330 + 70 * seg(lt, 0.5, 1.5)
        tab = max(0, lt - 0.45)
        person(ctx, dict(kind='abuela', x=ax, walk=t * 9 if 0.5 < lt < 1.5 else None, face='happy' if lt > 1.3 else 'wow',
                         hL=(-95, -250), hR=(95, -250) if lt < 1.5 else (80, -210), tear=(lt - 1.6) if lt > 1.6 else 0))
        if lt < 1.45: tab_fall(ctx, ax - 40, tab / 0.9) if tab > 0 else None
        else: tab_fall(ctx, ax - 40, 1.2)
        hop = lift_h = 120 * met
        person(ctx, dict(kind='nieta', x=lerp(nx, ax + 78, met), s=1.2, y=FLOOR - lift_h, walk=t * 12 if lt < 1.1 else None, dangle=(t * 5 if met > 0.5 else None),
                         face='happy', hL=(-70, -190) if lt < 1.4 else (-67, -142), hR=(70, -190) if lt < 1.4 else (-20, -170), rel=False))
        if lt > 1.7:
            for (dx, ph, r) in HEARTS:
                q = ((lt - 1.7) * 0.5 + ph) % 1.0
                heart(ctx, 440 + dx, FLOOR - 250 - q * 480, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 1.7, 2.2)))
    else:              # BUCLE: mismo encuadre que el fotograma 0, ahora resuelto
        lt = t - 15.4
        z = lerp(2.3, 2.5, seg(lt, 0, 4.6))
        camera(ctx, z, CX + 70, 1640); living(ctx, t)
        sway = math.sin(lt * 2.2) * 6
        person(ctx, dict(kind='nieta', x=CX + 140, s=1.2, y=FLOOR - 120 + sway, dangle=t * 4, face='happy', look=-1,
                         hL=(-67, -142), hR=(-20, -170), rel=False))
        hands = person(ctx, dict(kind='abuela', x=CX - 10, face='happy', blink=blinkat(t), look=0.5, tear=(lt * 0.4) if lt < 2 else 0,
                                 hL=(-70, -140 + math.sin(lt * 5) * 6), hR=(78, -165)))
        tablet(ctx, [hands[0]], t, 'ok')
        wifi(ctx, CX - 90, FLOOR - 700, 0.8, True, t)
        for i in range(4):
            q = (lt * 0.4 + i / 4) % 1.0
            heart(ctx, CX - 60 + i * 80 + math.sin(q * 6 + i) * 20, FLOOR - 700 - q * 300, 24, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 8.4, 12.0, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=104, t0=0, dur=8.4)
    s.song(mood='tender', chords='warm', bpm=76, t0=8.4, dur=3.6)
    s.song(mood='tender', chords='hope', bpm=88, t0=12.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.6, .18), ('swoosh', 3.4, .2), ('step', 4.4, .15), ('step', 5.0, .15),
                     ('chime', 10.7, .25), ('pop', 13.3, .25), ('thud', 13.5, .2), ('sparkle', 14.2, .22), ('chime', 16.8, .2)):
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
