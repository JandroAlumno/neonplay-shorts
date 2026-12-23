"""24 dic 21:00 · EMOCIONAL. Gancho: problema instantáneo, SE DERRAMA EL CAFÉ (papá vierte sin querer el café sobre el dibujo de Nochebuena de su hija; caras enormes en el fotograma 0).
El dibujo queda empapado; ella llora; él se arrodilla y convierte la mancha en una flor con carita; abrazo.
Último plano en el encuadre del fotograma 0, ahora con la flor en el informe y la taza derecha."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
NIGHT = 0.55
PX, DX = 410, 670            # la hija y papá

def taza(ctx, x, y, ang, fill=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(-30, -30); ctx.line_to(30, -30); ctx.line_to(22, 34); ctx.line_to(-22, 34); ctx.close_path(); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    ctx.arc(32, 0, 16, -1.4, 1.4); ctx.set_line_width(9); ctx.set_source_rgba(*hexc('#ffffff')); ctx.stroke()
    if fill > 0: ctx.rectangle(-27, -30 + 8, 54, 14 * fill); ctx.set_source_rgba(*hexc('#5a3418')); ctx.fill()
    ctx.rectangle(-30, -30, 60, 8); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
    ctx.restore()
    rx = -28 if ang < 0 else 28
    return (x + rx * math.cos(ang) + 30 * math.sin(ang), y + rx * math.sin(ang) - 30 * math.cos(ang))

def informe(ctx, cx, cy, sc, stain=0.0, flower=0.0, t=0.0, drip=0.0):
    """Informe (160x210 locales): líneas de texto, mancha de café y flor con carita."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    ctx.rectangle(-80, -105, 160, 210); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill()
    for i in range(7): ctx.rectangle(-62, -86 + i * 24, 124 - (i % 3) * 24, 8); ctx.set_source_rgba(*hexc('#c6cbd8')); ctx.fill()
    ctx.rectangle(-62, 40, 50, 40); ctx.set_source_rgba(*hexc('#8fd8ff', 0.7)); ctx.fill()
    brown = hexc('#6b3e1e', 0.92)
    if stain > 0:
        for (dx, dy, r) in ((0, -30, 40), (-22, -10, 26), (24, -4, 24), (6, 16, 22), (-8, 28, 14)):
            circle(ctx, dx * stain, -50 + (dy + 50) * stain, r * stain, brown)
        ctx.rectangle(-80, -105, 160, 1); ctx.set_source_rgba(0, 0, 0, 0); ctx.fill()
    if flower > 0:
        n = int(flower * 8 + 0.001)
        limb(ctx, [(0, -10), (4, 40), (0, 98)], 8, '#2fbf9b') if flower > 0.55 else None
        if flower > 0.7:
            for sx in (-1, 1): ctx.save(); ctx.translate(sx * 20, 66); ctx.rotate(sx * 0.7); ctx.scale(1, 0.45); circle(ctx, 0, 0, 20, hexc('#2fbf9b')); ctx.restore()
        for i in range(min(n, 8)):
            a = i * math.pi / 4; circle(ctx, math.cos(a) * 54, -26 + math.sin(a) * 54, 19, hexc('#ff7aa8'))
        circle(ctx, 0, -26, 38, hexc('#6b3e1e', 0.95)) if stain > 0 else None
        if flower > 0.95:
            for sx in (-1, 1): circle(ctx, sx * 14, -34, 4.5, hexc('#ffffff'))
            ctx.arc(0, -26, 16, 0.3, math.pi - 0.3); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#ffffff')); ctx.stroke()
    if drip > 0:
        for i in range(3):
            q = (drip * 1.5 + i / 3) % 1.0; circle(ctx, -30 + i * 30, 105 + q * 140, 7, hexc('#6b3e1e', 1 - q))
    ctx.restore()

def stream(ctx, p0, p1, k):
    if k <= 0: return
    pts = []
    for i in range(9):
        u = i / 8 * min(1, k); pts.append((lerp(p0[0], p1[0], u) + 18 * math.sin(u * 3), lerp(p0[1], p1[1], u * u * 0.6 + u * 0.4)))
    limb(ctx, pts, 14, '#6b3e1e')

def scene(ctx, t):
    office(ctx, t, NIGHT)
    desk(ctx, 800, 0.6 + 0.2 * math.sin(t * 3))

def cam(ctx, z, cx=560, fs=1700):
    camera(ctx, z, cx, fs)

def dibujo(ctx, hs, **kw):
    informe(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 - 2, 0.62, **kw)

def frame(ctx, t):
    ctx.save()
    if t < 3.6:         # GANCHO: papá vierte sin querer el café sobre el dibujo de su hija; caras enormes
        cam(ctx, lerp(2.5, 2.1, seg(t, 0, 0.5)), 540 + math.sin(t * 60) * 8 * clamp(1 - t / 0.5)); scene(ctx, t)
        st = seg(t, 0.1, 3.0)
        hh = person(ctx, dict(kind='hija', x=PX, s=1.2, face='wow', sweat=t, blink=False, shake=math.sin(t * 40) * 2, hL=(-32, -72), hR=(32, -72), rel=False))
        hs = person(ctx, dict(kind='oficinista', x=DX, face='wow' if t % 1.5 < 1.0 else 'strain', sweat=t, blink=False, hR=(-130, -215 + math.sin(t * 20) * 4), rel=False))
        dibujo(ctx, hh, stain=st, drip=st if st > 0.8 else 0)
        lip = taza(ctx, hs[1][0], hs[1][1], -1.1 + 0.1 * math.sin(t * 9), 1.0)
        stream(ctx, lip, (PX + 22 + 10 * st, FLOOR - 120 + 20 * st), 1.0)
        for i in range(5):
            q = (t * 2.2 + i / 5) % 1.0
            circle(ctx, PX + 10 + (i - 2) * 20, FLOOR - 100 - 50 * math.sin(q * math.pi), 6, hexc('#6b3e1e', 1 - q))
    elif t < 8.0:       # ella llora con el dibujo empapado; él, culpable, baja la taza
        lt = t - 3.6
        cam(ctx, lerp(2.1, 1.9, seg(lt, 0, 4.4)), 540, 1640); scene(ctx, t)
        down = seg(lt, 0.3, 1.0)
        hh = person(ctx, dict(kind='hija', x=PX, s=1.2, face='sad', tear=lt * 1.3, shake=math.sin(lt * 14) * 2, hL=(-32, -72), hR=(32, -72), rel=False))
        hs = person(ctx, dict(kind='oficinista', x=DX, face='strain' if lt < 2.2 else 'sad', sweat=t if lt < 2.2 else 0, look=-1,
                              hR=(-130, lerp(-215, -110, down)), rel=False))
        dibujo(ctx, hh, stain=1.0, drip=lt * 0.8)
        taza(ctx, hs[1][0], hs[1][1], lerp(-1.1, 0.0, down), 0.0)
    elif t < 10.5:      # papá se arrodilla y le limpia la lágrima
        lt = t - 8.0
        cam(ctx, lerp(1.75, 2.1, seg(lt, 0, 2.5)), 540, 1640); scene(ctx, t)
        px = lerp(DX, PX + 125, seg(lt, 0, 0.9)); kn = seg(lt, 0.6, 1.2)
        hh = person(ctx, dict(kind='hija', x=PX, s=1.2, face='sad' if lt < 1.8 else 'happy', tear=lt * 1.3 if lt < 1.8 else 0, hL=(-32, -72), hR=(32, -72), rel=False,
                              blink=lt > 1.8 and blinkat(t)))
        dibujo(ctx, hh, stain=1.0)
        hs = person(ctx, dict(kind='oficinista', x=px, walk=t * 8 if lt < 0.9 else None, crouch=kn, y=FLOOR + 15 * kn, face='smile' if lt < 1.6 else 'happy', look=-0.6,
                              hL=(70, lerp(-150, -90, kn)), hR=(-95, -250) if lt > 1.1 else (70, -150), rel=False))
        taza(ctx, DX + 40, FLOOR - 30, 0.0, 0.0)
        if lt > 1.4: heart(ctx, PX + 10, FLOOR - 420 - (lt - 1.4) * 60, 22, hexc('#ff4f7a', 1 - seg(lt, 1.4, 2.5)))
    elif t < 14.0:      # plano detalle: convierte la mancha en una flor con carita
        lt = t - 10.5
        ctx.save(); cam(ctx, 1.7, 540, 1560); scene(ctx, t); ctx.restore()
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
        fl = seg(lt, 0.4, 2.8); wob = math.sin(lt * 3) * 0.02
        ctx.save(); ctx.translate(540, 940); ctx.rotate(wob); ctx.translate(-540, -940)
        informe(ctx, 540, 940, 4.3, stain=1.0, flower=fl, t=t)
        n = int(fl * 8 + 0.001); a = (n % 8) * math.pi / 4
        tip = (540 + math.cos(a) * 54 * 4.3, 940 + (-26 + math.sin(a) * 54) * 4.3) if fl < 0.95 else (540 + 14 * 4.3, 940 - 26 * 4.3)
        if fl < 1.0:
            ctx.save(); ctx.translate(tip[0], tip[1]); ctx.rotate(-0.6)
            ctx.rectangle(0, -9, 190, 18); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill(); ctx.rectangle(0, -9, 40, 18); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
            circle(ctx, 200, 0, 44, hexc('#d9a07a')); ctx.restore()
        ctx.restore()
        if lt > 3.0:
            for i in range(8):
                q = ((lt - 3.0) * 1.0 + i / 8) % 1.0; star(ctx, 150 + i * 110, 300 + 700 * q, 18, hexc('#ffd84d', 1 - q))
    elif t < 15.6:      # ella se ríe y salta a sus brazos
        lt = t - 14.0
        cam(ctx, lerp(1.75, 2.0, seg(lt, 0, 1.6)), 560, 1640); scene(ctx, t)
        met = seg(lt, 0.2, 0.8); ax = DX - 30
        hh = person(ctx, dict(kind='hija', x=lerp(PX, ax + 60, met), y=lerp(FLOOR, FLOOR - 120, met), s=1.2, face='happy', dangle=t * 4 if met > 0.5 else None, hL=(-67, -142), hR=(-20, -170), rel=False))
        hs = person(ctx, dict(kind='oficinista', x=ax, face='happy', blink=blinkat(t), hL=(-95, -250), hR=(95, -260)))
        informe(ctx, ax + 190, FLOOR - 350, 0.7, stain=1.0, flower=1.0)
        for (dx, ph, r) in HEARTS[:8]:
            q = (lt * 0.7 + ph) % 1.0; heart(ctx, ax + dx * 0.7, FLOOR - 300 - q * 420, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 0.3, 0.8)))
    else:               # BUCLE: mismo encuadre que el fotograma 0, ahora resuelto
        lt = t - 15.6
        cam(ctx, lerp(1.9, 2.1, seg(lt, 0, 4.4)), 540, 1700); scene(ctx, t)
        hh = person(ctx, dict(kind='hija', x=PX, s=1.2, face='happy', blink=blinkat(t, 3.1), look=0.6, hL=(-32, -72 + math.sin(lt * 4) * 3), hR=(32, -72), rel=False))
        hs = person(ctx, dict(kind='oficinista', x=DX, face='happy', blink=blinkat(t), look=-0.6, hR=(-130, -215 + math.sin(lt * 4) * 5), rel=False))
        dibujo(ctx, hh, stain=1.0, flower=1.0)
        taza(ctx, hs[1][0], hs[1][1], 0.0, 1.0)
        for i in range(4):
            q = (lt * 0.4 + i / 4) % 1.0
            heart(ctx, PX + i * 70 + math.sin(q * 6 + i) * 20, FLOOR - 640 - q * 260, 22, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.6, 8.0, 10.5, 14.0, 15.6)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=108, t0=0, dur=8.0)
    s.song(mood='tender', chords='warm', bpm=74, t0=8.0, dur=7.6)
    s.song(mood='tender', chords='hope', bpm=86, t0=15.6)
    for n, at, g in (('thud', 0.05, .28), ('pop', 0.9, .16), ('pop', 2.2, .14), ('swoosh', 3.6, .18), ('step', 8.3, .15), ('chime', 9.7, .2),
                     ('pop', 11.1, .15), ('pop', 11.9, .15), ('pop', 12.7, .15), ('sparkle', 13.3, .22), ('pop', 14.3, .22), ('chime', 14.6, .22), ('sparkle', 17.0, .18)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 3.0, 5.0, 7.0, 9.0, 10.0, 12.0, 13.5, 15.0, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
