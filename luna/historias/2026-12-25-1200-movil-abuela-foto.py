"""25 dic 12:00 · EMOCIONAL. Gancho: problema instantáneo, MÓVIL AL 1 % (batería roja parpadeando en el fotograma 0; abuela con cara enorme intenta la foto con su nieta).
El móvil se apaga; la abuela hace un marco con las manos, «clic» y corazón; abrazo. Último plano = encuadre del fotograma 0, ahora con la batería en verde con corazón."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
SKY = ('#9ec9ff', '#eaf4ff')
AX0 = 400          # abuela en el encuadre del fotograma 0
SNOW = 760         # muñeco de nieve

def bateria(ctx, t, mode):
    ctx.save(); ctx.translate(880, 330)
    on = math.sin(t * 18) > 0
    col = {'low': '#e8455f' if on else '#ff9aa8', 'dead': '#8d8aa0', 'ok': '#2fbf9b'}[mode]
    if mode == 'low': ctx.translate(math.sin(t * 50) * 6, math.cos(t * 43) * 4)
    lvl = {'low': 0.08, 'dead': 0.0, 'ok': 1.0}[mode]
    ctx.rectangle(-120, -70, 230, 140); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    ctx.rectangle(-120, -70, 230, 140); ctx.set_line_width(14); ctx.set_source_rgba(*hexc(col)); ctx.stroke()
    ctx.rectangle(110, -28, 24, 56); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    if lvl > 0: ctx.rectangle(-106, -56, 202 * lvl, 112); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    if mode == 'ok': heart(ctx, 0, 4, 38, hexc('#ffffff'))
    if mode == 'low':
        for sx in (-1, 1):
            ctx.arc(0, 0, 175, (-0.3 if sx > 0 else math.pi - 0.3), (0.3 if sx > 0 else math.pi + 0.3))
            ctx.set_line_width(8); ctx.set_source_rgba(*hexc('#ffd84d', 0.5 + 0.5 * on)); ctx.stroke()
    ctx.restore()

def movil(ctx, x, y, mode, t, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.rectangle(-44, -82, 88, 156); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()
    ctx.rectangle(-35, -70, 70, 132); ctx.set_source_rgba(*hexc({'low': '#bfe6ff', 'dead': '#15151b', 'ok': '#bfe6ff'}[mode])); ctx.fill()
    if mode == 'low' and math.sin(t * 18) > 0:
        ctx.rectangle(-22, -10, 44, 22); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#e8455f')); ctx.stroke()
    if mode == 'ok': heart(ctx, 0, -2, 26, hexc('#ff4f7a'))
    ctx.restore()

def nieve(ctx, t):
    for i in range(36):
        x = (i * 97 + math.sin(t * 1.3 + i) * 40) % W; y = (i * 211 + t * (90 + (i % 4) * 30)) % H
        circle(ctx, x, y, 5 + i % 4, hexc('#ffffff', 0.9))

def muneco(ctx, x, wob=0.0):
    ctx.save(); ctx.translate(x, FLOOR); ctx.rotate(wob)
    circle(ctx, 0, -62, 66, hexc('#ffffff')); circle(ctx, 0, -158, 48, hexc('#ffffff')); circle(ctx, 0, -228, 34, hexc('#ffffff'))
    for sx in (-1, 1): circle(ctx, sx * 12, -236, 5, hexc('#2b2b33')); limb(ctx, [(sx * 44, -165), (sx * 100, -190)], 7, '#6b3e26')
    ctx.move_to(0, -228); ctx.line_to(46, -220); ctx.line_to(0, -214); ctx.close_path(); ctx.set_source_rgba(*hexc('#ff8a3d')); ctx.fill()
    ctx.rectangle(-30, -270, 60, 20); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill(); ctx.rectangle(-20, -306, 40, 38); ctx.fill()
    for k in range(3): circle(ctx, 0, -176 + k * 24, 5, hexc('#2b2b33'))
    ctx.restore()

def marco(ctx, a, b, k=1.0):
    if k <= 0: return
    x0, y0 = a; x1, y1 = b
    ctx.rectangle(min(x0, x1), min(y0, y1), abs(x1 - x0), abs(y1 - y0)); ctx.set_line_width(9); ctx.set_source_rgba(*hexc('#ffd84d', k)); ctx.stroke()
    for (cx, cy) in ((x0, y0), (x1, y1)): circle(ctx, cx, cy, 11, hexc('#ffffff', k))

def frame(ctx, t):
    ctx.save()
    mode = 'low'; fl = 0.0
    if t < 4.0:         # GANCHO: móvil al 1 %, cara enorme, foto con la nieta
        z = lerp(2.9, 2.5, seg(t, 0, 0.5)); jit = math.sin(t * 26) * 8
        camera(ctx, z, AX0 + 70 + math.sin(t * 60) * 8 * clamp(1 - t / 0.5), 1720); park(ctx, t, SKY)
        hs = person(ctx, dict(kind='abuela', x=AX0, face='strain' if t % 1.4 < 0.9 else 'wow', sweat=t, blink=False, look=0.6,
                              hL=(-60, -195), hR=(75, -400 + jit), rel=False))
        movil(ctx, hs[1][0], hs[1][1] - 20, 'low', t, 0.15 * math.sin(t * 9))
        person(ctx, dict(kind='nieta', x=AX0 + 150, y=FLOOR - abs(math.sin(t * 6)) * 40, s=1.2, face='happy', look=-0.6, blink=blinkat(t),
                         hL=(-95, -190), hR=(95, -190), rel=False))
    elif t < 8.4:       # busca el ángulo; el móvil se apaga
        lt = t - 4.0; dead = lt > 3.0
        ax = lerp(AX0, 520, seg(lt, 0, 3.0)); nx = lerp(AX0 + 150, 650, seg(lt, 0, 3.0))
        camera(ctx, lerp(2.1, 1.9, seg(lt, 0, 4.4)), ax + 90, 1620); park(ctx, t, SKY); muneco(ctx, SNOW)
        if not dead:
            hs = person(ctx, dict(kind='abuela', x=ax, walk=t * 13, face='strain', sweat=t, look=1, hL=(-60, -195), hR=(75, -330 + math.sin(t * 20) * 10), rel=False))
            movil(ctx, hs[1][0], hs[1][1] - 20, 'low', t, 0.2 * math.sin(t * 9))
            person(ctx, dict(kind='nieta', x=nx, y=FLOOR - abs(math.sin(t * 7)) * 45, s=1.2, face='happy', look=1, hL=(-95, -190), hR=(95, -190 + math.sin(t * 7) * 20), rel=False))
        else:
            q = lt - 3.0
            hs = person(ctx, dict(kind='abuela', x=ax, face='sad', tear=q * 1.5, look=0.3, hL=(-60, -150), hR=(75, lerp(-330, -150, seg(q, 0, 0.5))), rel=False))
            movil(ctx, hs[1][0], hs[1][1] - 20, 'dead', t, 0.15)
            person(ctx, dict(kind='nieta', x=nx, y=FLOOR, s=1.2, face='sad', look=-1, tear=q, hL=(-30, -110), hR=(30, -110), rel=False))
        mode = 'dead' if dead else 'low'
    elif t < 12.0:      # giro: marco con las manos, «clic» y corazón
        lt = t - 8.4
        camera(ctx, lerp(1.9, 2.2, seg(lt, 0, 3.6)), 610, 1620); park(ctx, t, SKY); muneco(ctx, 760)
        up = seg(lt, 1.0, 1.6); clic = lt > 2.4
        ax = 480
        if lt < 1.0: hl, hr = (-60, -150), (75, -150)
        else: hl, hr = (lerp(-60, 40, up), lerp(-150, -215, up)), (lerp(75, 170, up), lerp(-150, -330, up))
        hs = person(ctx, dict(kind='abuela', x=ax, face='sad' if lt < 1.0 else ('determined' if lt < 2.4 else 'happy'), look=1, blink=blinkat(t), tear=0 if lt > 1.2 else lt, hL=hl, hR=hr, rel=False))
        marco(ctx, hs[0], hs[1], up)
        person(ctx, dict(kind='nieta', x=640, y=FLOOR - (abs(math.sin(lt * 8)) * 30 if lt > 1.8 else 0), s=1.2, face='sad' if lt < 1.4 else 'happy', look=-0.8, blink=blinkat(t),
                         hL=(-95, -190) if lt > 1.8 else (-30, -110), hR=(95, -190) if lt > 1.8 else (30, -110), rel=False))
        if clic:
            q = lt - 2.4; fl = 0.8 * (1 - seg(q, 0, 0.35))
            heart(ctx, 610, FLOOR - 300 - q * 120, 40 * min(1, q * 4), hexc('#ff4f7a', 1 - seg(q, 0.8, 1.2)))
            for i in range(6): star(ctx, 610 + math.cos(i * 1.05 + t * 3) * 140 * min(1, q * 2), FLOOR - 280 + math.sin(i * 1.05 + t * 3) * 120 * min(1, q * 2), 16 * (1 - seg(q, 0.6, 1.2)), hexc('#ffd84d'))
        mode = 'dead'
    elif t < 15.4:      # abrazo
        lt = t - 12.0
        camera(ctx, lerp(1.9, 2.3, seg(lt, 0, 3.4)), 540, 1620); park(ctx, t, SKY); muneco(ctx, 780, 0.03 * math.sin(lt * 5))
        met = seg(lt, 0.4, 1.2); ax = 480
        person(ctx, dict(kind='abuela', x=ax, crouch=0.5 * met, face='happy', blink=blinkat(t), hL=(-95, -250), hR=(95, -250) if lt < 1.2 else (80, -210), tear=(lt - 1.2) if lt > 1.2 else 0))
        ny = lerp(FLOOR, FLOOR - 70, met); nx = lerp(640, ax + 80, met)
        person(ctx, dict(kind='nieta', x=nx, y=ny, s=1.2, dangle=t * 4 if met > 0.9 else None, walk=t * 12 if met < 0.9 else None, face='happy', hL=(-67, -142), hR=(-20, -170), rel=False))
        if lt > 1.2:
            for (dx, ph, r) in HEARTS:
                q = ((lt - 1.2) * 0.5 + ph) % 1.0
                heart(ctx, 540 + dx * 0.9, FLOOR - 250 - q * 480, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 1.2, 1.7)))
        mode = 'ok' if lt > 1.0 else 'dead'
    else:               # BUCLE: encuadre del fotograma 0, resuelto
        lt = t - 15.4
        camera(ctx, lerp(2.5, 2.9, seg(lt, 0, 4.6)), AX0 + 70, 1720); park(ctx, t, SKY)
        hs = person(ctx, dict(kind='abuela', x=AX0, face='happy', blink=blinkat(t), look=0.6, tear=(lt * 0.4) if lt < 2 else 0, hL=(-60, -195), hR=(75, -400 + math.sin(lt * 5) * 6), rel=False))
        movil(ctx, hs[1][0], hs[1][1] - 20, 'ok', t, 0.1 * math.sin(lt * 4))
        person(ctx, dict(kind='nieta', x=AX0 + 150, y=FLOOR - abs(math.sin(lt * 5)) * 25, s=1.2, face='happy', look=-0.6, blink=blinkat(t), hL=(-95, -190), hR=(95, -190), rel=False))
        for i in range(4):
            q = (lt * 0.4 + i / 4) % 1.0
            heart(ctx, AX0 - 40 + i * 90 + math.sin(q * 6 + i) * 20, FLOOR - 640 - q * 200, 24, hexc('#ff4f7a', 1 - q))
        mode = 'ok'
    ctx.restore()
    bateria(ctx, t, mode); nieve(ctx, t)
    if fl > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, fl); ctx.fill()
    flash(ctx, t, (4.0, 8.4, 12.0, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=116, t0=0, dur=8.4)
    s.song(mood='tender', chords='warm', bpm=78, t0=8.4, dur=3.6)
    s.song(mood='tender', chords='hope', bpm=88, t0=12.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.4, .15), ('swoosh', 4.0, .18), ('thud', 7.0, .28), ('chime', 9.5, .2),
                     ('pop', 10.8, .25), ('sparkle', 10.85, .22), ('pop', 12.6, .2), ('chime', 13.3, .22), ('sparkle', 16.8, .18)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.5, 6.5, 7.6, 9.6, 11.0, 13.0, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
