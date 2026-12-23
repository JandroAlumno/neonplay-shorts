"""24 dic 18:00 · EMOCIONAL. Gancho: problema instantáneo, RELOJ/PRISA (llega tarde a Nochebuena con el regalo; el despertador suena en el fotograma 0).
La abuela corre con cara enorme, tropieza con una piedra y salva el regalo; su nieta la espera enfadada en el banco; dentro hay dos gorros de Papá Noel.
Abrazo con gorros y último plano en el encuadre del fotograma 0, ahora con el reloj en calma y corazón."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
SKY = ('#ff9966', '#ffe0b2')
ROCK = 520

def reloj(ctx, t, mode):
    x, y, r = 880, 330, 130
    ctx.save()
    ctx.translate(x + (math.sin(t * 50) * 7 if mode == 'ring' else 0), y + (math.cos(t * 43) * 5 if mode == 'ring' else 0))
    col = {'ring': '#e8455f', 'late': '#ffd84d', 'ok': '#2fbf9b'}[mode]
    for sx in (-1, 1): circle(ctx, sx * r * 0.7, -r * 0.88, r * 0.28, hexc('#b8bcc8'))
    circle(ctx, 0, 0, r * 1.12, hexc(col)); circle(ctx, 0, 0, r * 0.92, hexc('#ffffff'))
    for i in range(12):
        a = i * math.pi / 6; limb(ctx, [(math.sin(a) * r * 0.72, -math.cos(a) * r * 0.72), (math.sin(a) * r * 0.84, -math.cos(a) * r * 0.84)], 6, '#2b2b33')
    ha = t * 14 if mode == 'ring' else (t * 0.6 if mode == 'late' else 0.0)
    limb(ctx, [(0, 0), (math.sin(ha) * r * 0.7, -math.cos(ha) * r * 0.7)], 9, '#2b2b33')
    limb(ctx, [(0, 0), (math.sin(ha / 12 + 1) * r * 0.45, -math.cos(ha / 12 + 1) * r * 0.45)], 12, '#2b2b33')
    if mode == 'ok': heart(ctx, 0, r * 0.42, r * 0.2, hexc('#ff4f7a'))
    if mode == 'ring':
        for sx in (-1, 1):
            for k in range(2):
                ctx.arc(0, 0, r * (1.35 + 0.18 * k), (-0.35 if sx > 0 else math.pi - 0.35 - 0.0) , (0.35 if sx > 0 else math.pi + 0.35))
                ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#ffd84d', 0.5 + 0.5 * (math.sin(t * 20 + k) > 0))); ctx.stroke()
    ctx.restore()

def nieve(ctx, t):
    for i in range(36):
        x = (i * 97 + math.sin(t * 1.3 + i) * 40) % W; y = (i * 211 + t * (90 + (i % 4) * 30)) % H
        circle(ctx, x, y, 5 + i % 4, hexc('#ffffff', 0.85))

def regalo(ctx, x, y, s=1.0, lid=0.0, hats=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if hats:
        for sx in (-1, 1):
            ctx.move_to(sx * 14 - 26, -50); ctx.line_to(sx * 14 + 26, -50); ctx.line_to(sx * 14 + 6, -112 - 10 * lid); ctx.close_path(); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
            ctx.rectangle(sx * 14 - 28, -58, 56, 14); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    ctx.rectangle(-60, -50, 120, 100); ctx.set_source_rgba(*hexc('#2fbf9b')); ctx.fill()
    ctx.rectangle(-9, -50, 18, 100); ctx.set_source_rgba(*hexc('#ffd84d')); ctx.fill()
    ctx.save(); ctx.translate(0, -62 - 110 * lid); ctx.rotate(lid * 1.4)
    ctx.rectangle(-66, -12, 132, 24); ctx.set_source_rgba(*hexc('#24a583')); ctx.fill(); ctx.rectangle(-9, -12, 18, 24); ctx.set_source_rgba(*hexc('#ffd84d')); ctx.fill()
    for sx in (-1, 1): circle(ctx, sx * 20, -26, 16, hexc('#ffd84d'))
    ctx.restore(); ctx.restore()

def gorro(ctx, hx, hy, r, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(hx, hy - r * 0.55); ctx.scale(k, k)
    ctx.move_to(-r * 0.95, 0); ctx.curve_to(-r * 0.7, -r * 1.3, r * 0.3, -r * 1.5, r * 0.8, -r * 1.0); ctx.line_to(r * 0.95, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
    ctx.rectangle(-r * 1.0, -r * 0.18, r * 2.0, r * 0.4); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    circle(ctx, r * 0.85, -r * 1.0, r * 0.2, hexc('#ffffff')); ctx.restore()

def head(kind, x, y, crouch=0.0, s=1.0):
    c = KINDS[kind]; return x, y + (c['hc'] + crouch * 55 * 1.1) * s, c['hr'] * s

def frame(ctx, t):
    ctx.save()
    mode = 'ring'
    if t < 4.0:         # GANCHO: llega tarde, cara enorme y reloj sonando
        z = lerp(2.9, 2.5, seg(t, 0, 0.5)) + 0.0
        ax = 900 - 62 * t
        camera(ctx, z, ax + math.sin(t * 60) * 8 * clamp(1 - t / 0.5), 1720); park(ctx, t, SKY)
        hs = person(ctx, dict(kind='abuela', x=ax, walk=t * 13, face='strain' if t % 1.4 < 0.9 else 'wow', sweat=t, blink=False,
                              hL=(-60, -195 + math.sin(t * 26) * 8), hR=(60, -195 - math.sin(t * 26) * 8)))
        regalo(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 + 28, 0.8)
    elif t < 8.4:       # ve a su nieta esperando, tropieza con la piedra y salva el regalo
        lt = t - 4.0
        ax = lerp(650, 340, seg(lt, 0, 4.4))
        camera(ctx, lerp(2.0, 1.7, seg(lt, 0, 2)), lerp(ax + 40, 380, seg(lt, 0.5, 4.4)), 1560); park(ctx, t, SKY)
        circle(ctx, ROCK, FLOOR - 4, 40, hexc('#8d8aa0')); circle(ctx, ROCK - 14, FLOOR - 16, 18, hexc('#a7a4ba'))
        person(ctx, dict(kind='nieta', x=215, y=FLOOR - 71, s=1.2, dangle=t * 3, face='sad', look=-0.8, hL=(18, -100), hR=(-18, -100), rel=False))
        q = clamp((lt - 1.5) / 1.4); trip = 0 < q < 1
        y0 = FLOOR - 60 * math.sin(q * math.pi) * trip
        if trip:
            ax = lerp(560, 500, q)
            hs = person(ctx, dict(kind='abuela', x=ax, y=y0, crouch=0.8 * math.sin(q * math.pi), face='wow', sweat=t,
                                  hL=(-70, -330 * min(1, q * 2)), hR=(70, -330 * min(1, q * 2)), rel=False))
            regalo(ctx, ax - 10 + 20 * q, FLOOR - 260 - 420 * math.sin(min(1, q * 1.15) * math.pi * 0.95) * (1 - q * 0.2), 0.8)
        else:
            if lt >= 2.9: ax = lerp(500, 340, seg(lt, 2.9, 4.4))
            else: ax = lerp(650, 560, seg(lt, 0, 1.5))
            walking = lt < 1.5 or lt > 3.0
            hs = person(ctx, dict(kind='abuela', x=ax, walk=t * 13 if walking else None, face='strain', sweat=t, look=-1,
                                  hL=(-60, -195), hR=(60, -195)))
            regalo(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 + 28, 0.8)
        mode = 'late'
    elif t < 12.0:      # llega sin aliento, la nieta no la mira; le da el regalo y lo abre: dos gorros de Papá Noel
        lt = t - 8.4
        camera(ctx, lerp(1.9, 2.15, seg(lt, 0, 3.6)), 290, 1600); park(ctx, t, SKY)
        look = seg(lt, 1.2, 1.6); op = seg(lt, 2.0, 2.4)
        person(ctx, dict(kind='nieta', x=215, y=FLOOR - 71, s=1.2, dangle=t * 3, face='sad' if lt < 1.8 else ('wow' if lt < 2.7 else 'happy'), look=-0.9 if lt < 1.6 else 0.9,
                         hL=(18, -100) if lt < 1.8 else (-20, -150), hR=(-18, -100) if lt < 1.8 else (60, -150), tear=lt * 0.9 if lt < 1.8 else 0, rel=False))
        cr = 0.6 * (1 - seg(lt, 1.0, 1.4))
        hs = person(ctx, dict(kind='abuela', x=360, crouch=cr, face='strain' if lt < 1.0 else 'happy', sweat=t if lt < 1.4 else 0, look=-1, blink=lt > 1.4 and blinkat(t),
                              hL=(-60, lerp(-90, -170, seg(lt, 1.0, 1.4))) , hR=(60, lerp(-90, -170, seg(lt, 1.0, 1.4)))))
        gx = lerp((hs[0][0] + hs[1][0]) / 2, 290, seg(lt, 1.4, 2.0)); gy = lerp((hs[0][1] + hs[1][1]) / 2 + 28, FLOOR - 175, seg(lt, 1.4, 2.0))
        regalo(ctx, gx, gy, 0.8, lid=op, hats=op > 0)
        if op > 0.3:
            for i in range(6): star(ctx, 295 + math.cos(i * 1.05 + t * 3) * 110 * op, FLOOR - 340 + math.sin(i * 1.05 + t * 3) * 90 * op, 16 * (1 - seg(lt, 2.6, 3.6)), hexc('#ffd84d'))
        mode = 'late'
    elif t < 15.4:      # se ponen los gorros y se abrazan
        lt = t - 12.0
        camera(ctx, lerp(1.9, 2.3, seg(lt, 0, 3.4)), lerp(310, 330, seg(lt, 0, 3.4)), 1600); park(ctx, t, SKY)
        met = seg(lt, 0.6, 1.4)
        ax = 340
        person(ctx, dict(kind='abuela', x=ax, face='happy', blink=blinkat(t), hL=(-95, -250), hR=(95, -250) if lt < 1.2 else (80, -210), tear=(lt - 1.5) if lt > 1.5 else 0))
        hx, hy, hr = head('abuela', ax, FLOOR); gorro(ctx, hx, hy, hr, seg(lt, 0.2, 0.6))
        ny = lerp(FLOOR - 71, FLOOR - 120, met); nx = lerp(215, ax + 78, met)
        person(ctx, dict(kind='nieta', x=nx, y=ny, s=1.2, dangle=t * 4, face='happy', hL=(-67, -142), hR=(-20, -170), rel=False))
        gx, gy, gr = head('nieta', nx, ny, 0, 1.2); gorro(ctx, gx, gy, gr, 1.0)
        if lt > 1.2:
            for (dx, ph, r) in HEARTS:
                q = ((lt - 1.2) * 0.5 + ph) % 1.0
                heart(ctx, 340 + dx * 0.9, FLOOR - 250 - q * 480, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 1.2, 1.7)))
        mode = 'ok' if lt > 1.0 else 'late'
    else:               # BUCLE: mismo encuadre que el fotograma 0, ahora resuelto
        lt = t - 15.4
        ax = 560
        camera(ctx, lerp(2.2, 2.5, seg(lt, 0, 4.6)), ax + 20, 1720); park(ctx, t, SKY)
        sway = math.sin(lt * 2.2) * 6
        person(ctx, dict(kind='abuela', x=ax, face='happy', blink=blinkat(t), look=0.3, tear=(lt * 0.4) if lt < 2 else 0, hL=(-70, -150 + math.sin(lt * 5) * 6), hR=(78, -165)))
        hx, hy, hr = head('abuela', ax, FLOOR); gorro(ctx, hx, hy, hr)
        person(ctx, dict(kind='nieta', x=ax + 130, y=FLOOR - 120 + sway, s=1.2, dangle=t * 4, face='happy', look=-1, hL=(-67, -142), hR=(-20, -170), rel=False))
        gx, gy, gr = head('nieta', ax + 130, FLOOR - 120 + sway, 0, 1.2); gorro(ctx, gx, gy, gr)
        for i in range(4):
            q = (lt * 0.4 + i / 4) % 1.0
            heart(ctx, ax - 70 + i * 80 + math.sin(q * 6 + i) * 20, FLOOR - 620 - q * 260, 24, hexc('#ff4f7a', 1 - q))
        mode = 'ok'
    ctx.restore()
    reloj(ctx, t, mode); nieve(ctx, t)
    flash(ctx, t, (4.0, 8.4, 12.0, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=116, t0=0, dur=8.4)
    s.song(mood='tender', chords='warm', bpm=78, t0=8.4, dur=3.6)
    s.song(mood='tender', chords='hope', bpm=88, t0=12.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.4, .15), ('swoosh', 4.0, .18), ('thud', 5.5, .28), ('chime', 6.9, .2),
                     ('step', 8.0, .15), ('pop', 10.4, .25), ('sparkle', 10.5, .22), ('pop', 12.6, .2), ('chime', 13.3, .22), ('sparkle', 16.8, .18)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.5, 5.6, 7.0, 9.5, 11.0, 13.0, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
