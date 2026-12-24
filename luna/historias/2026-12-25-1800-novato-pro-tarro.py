"""25 dic 18:00 · NOVATO vs PRO: abrir un tarro de mermelada. Gancho: el novato ya sufre en el fotograma 0 (cara enorme, roja, venas de esfuerzo, tarro cerrado).
La pro golpea la tapa con una cuchara y pop; él lo tira al suelo, se rinde, copia el truco y el último plano repite su encuadre inicial con el tarro abierto."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
NX, PX = 545, 470

def tarro(ctx, x, y, lid=0.0, tilt=0.0, s=1.0):
    """Tarro de mermelada centrado en (x, y). lid 0 = cerrado; 0-1 = la tapa sale volando hacia arriba girando."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.rectangle(-48, -58, 96, 124); ctx.set_source_rgba(*hexc('#dff1f7', 0.95)); ctx.fill()
    ctx.rectangle(-42, -34, 84, 96); ctx.set_source_rgba(*hexc('#c62847')); ctx.fill()
    ctx.rectangle(-32, -8, 64, 40); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill(); circle(ctx, 0, 12, 13, hexc('#e8455f'))
    if lid <= 0 or lid >= 1:
        if lid <= 0:
            ctx.rectangle(-54, -80, 108, 26); ctx.set_source_rgba(*hexc('#ffb81c')); ctx.fill()
            for i in range(-4, 5): limb(ctx, [(i * 11, -78), (i * 11, -56)], 3, '#d99100')
    else:
        ctx.save(); ctx.translate(math.sin(lid * 6) * 30, -80 - 900 * lid * (1.2 - lid * 0.3)); ctx.rotate(lid * 12)
        ctx.rectangle(-54, -13, 108, 26); ctx.set_source_rgba(*hexc('#ffb81c')); ctx.fill(); ctx.restore()
    ctx.restore()

def cuchara(ctx, x, y, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    limb(ctx, [(0, 0), (0, -95)], 10, '#c9ced9'); ctx.save(); ctx.translate(0, 10); ctx.scale(0.7, 1); circle(ctx, 0, 0, 24, hexc('#c9ced9')); ctx.restore()
    ctx.restore()

def bulb(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b')); ctx.rectangle(x - 14 * k, y + 28 * k, 28 * k, 18 * k); ctx.set_source_rgba(*hexc('#8a8fa3')); ctx.fill()
    for i in range(8):
        a = i * math.pi / 4
        limb(ctx, [(x + math.cos(a) * 50 * k, y + math.sin(a) * 50 * k), (x + math.cos(a) * 70 * k, y + math.sin(a) * 70 * k)], 7, '#ffe36b')

def head(kind, x, y, crouch=0.0): return x, y + KINDS[kind]['hc'] + crouch * 55 * 1.1

def esfuerzo(ctx, hx, hy, t, k=1.0):
    """Cara roja, líneas de esfuerzo y vapor por las orejas."""
    circle(ctx, hx, hy, 52, hexc('#e8455f', 0.28 * k))
    for i in range(5):
        a = -2.5 + i * 0.5; limb(ctx, [(hx + math.cos(a) * 78, hy + math.sin(a) * 78), (hx + math.cos(a) * (100 + 10 * math.sin(t * 20 + i)), hy + math.sin(a) * (100 + 10 * math.sin(t * 20 + i)))], 6, '#e8455f')
    for sx in (-1, 1):
        for j in range(3):
            q = (t * 1.3 + j / 3) % 1.0; circle(ctx, hx + sx * 62 + sx * q * 20, hy - 10 - q * 90, 10 + 10 * q, hexc('#ffffff', 0.8 * (1 - q) * k))

def novato(ctx, t):
    ctx.save()
    punch = (1 - seg(t, 0, 0.4)) * 0.45
    if t < 5.0:        # GANCHO: no puede con el tarro
        sh = math.sin(t * 70) * 10 * clamp(1 - t / 0.5)
        camera(ctx, 2.0 + punch * 0.6 + 0.1 * seg(t, 0, 5), 540 + sh, 1430); living(ctx, t)
        a = math.sin(t * 22) * 6
        hs = person(ctx, dict(kind='hombre', x=NX, face='strain' if t % 2.0 < 1.5 else 'wow', sweat=t, shake=math.sin(t * 36) * 3,
                              hL=(-30 + a, -215), hR=(34 - a, -255), rel=False))
        tarro(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 + 20, 0, math.sin(t * 22) * 0.06)
        hx, hy = head('hombre', NX, FLOOR); esfuerzo(ctx, hx, hy, t, seg(t, 0.3, 2.0))
    elif t < 10.0:     # lo da todo, se enfada y lo estrella contra el suelo
        lt = t - 5.0; thr = lt > 3.2
        camera(ctx, 1.9, 540, 1430); living(ctx, t)
        jump = abs(math.sin(lt * 5)) * 25 * (not thr)
        if not thr:
            hs = person(ctx, dict(kind='hombre', x=NX, y=FLOOR - jump, face='strain', sweat=t, shake=math.sin(lt * 40) * 3, hL=(-30, -215 - jump * 0.3), hR=(34, -255), rel=False))
            tarro(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 + 20, 0, math.sin(lt * 20) * 0.07)
            hx, hy = head('hombre', NX, FLOOR - jump); esfuerzo(ctx, hx, hy, t)
        else:
            q = lt - 3.2
            person(ctx, dict(kind='hombre', x=NX, face='wow' if q < 0.8 else 'sad', sweat=t, hL=(-80, -330), hR=(80, -330), rel=False))
            ty = min(FLOOR - 40, 1000 + 700 * q * q * 1.0 - 700 * q * 0.5 + 120 * q); tx = NX + 60 + 240 * min(q, 1.1)
            tarro(ctx, tx, min(ty, FLOOR - 62), 0, q * 5 if ty < FLOOR - 62 else 1.4)
    elif t < 15.0:     # derrotado junto al tarro cerrado
        lt = t - 10.0
        camera(ctx, lerp(1.8, 2.05, seg(lt, 0, 5)), 540, 1430); living(ctx, t)
        tarro(ctx, 700, FLOOR - 40, 0, 1.57 + 0.04 * math.sin(lt * 3))
        person(ctx, dict(kind='hombre', x=NX, crouch=1.0, y=FLOOR + 15, face='sad', tear=lt * 0.9, shake=math.sin(lt * 9) * 2,
                         hL=(60, -70), hR=(100, -270) if lt < 3.0 else (100, -80), look=1, rel=False))
    else:              # BUCLE: copia el truco; último plano = encuadre del fotograma 0, resuelto
        lt = t - 15.0
        camera(ctx, lerp(1.9, 2.27, seg(lt, 3.0, 5.0)), 540, 1430); living(ctx, t)
        tap = lt > 0.6 and lt < 2.0
        hit = abs(math.sin(lt * 9)) if tap else 0
        popq = clamp((lt - 2.0) / 1.2) if lt > 2.0 else 0
        hs = person(ctx, dict(kind='hombre', x=NX, face='sad' if lt < 0.6 else ('wow' if lt < 3.0 else 'happy'), blink=blinkat(t) if lt > 3.0 else False, look=0.4 if lt < 3.0 else 0,
                              thumb=False, hL=(-30, -215), hR=(34, -255 + (40 * (1 - hit) if tap else 0)), rel=False))
        tarro(ctx, (hs[0][0] + 20), hs[0][1] + 10, popq if 0 < popq < 1 else (0 if lt < 2.0 else 1.0))
        if lt < 3.2: cuchara(ctx, hs[1][0], hs[1][1] + (10 if tap else 0), 0.0)
        if 2.0 < lt < 3.4:
            for i in range(6): star(ctx, hs[0][0] + 20 + math.cos(i * 1.05 + t * 3) * 100, hs[0][1] - 40 + math.sin(i * 1.05 + t * 3) * 90, 16 * (1 - seg(lt, 2.0, 3.4)), hexc('#ffd84d'))
        if lt > 3.4:
            for i in range(4):
                q = ((lt - 3.4) * 0.6 + i / 4) % 1.0; heart(ctx, NX - 60 + i * 55, FLOOR - 500 - q * 250, 20, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    camera(ctx, 1.85 + 0.15 * (1 - seg(t, 0, 0.4)), 515, 1430); living(ctx, t)
    if t < 5.0:        # el truco: tres golpecitos a la tapa con la cuchara y pop
        tap = t < 2.4; hit = abs(math.sin(t * 8)) if (0.4 < t < 2.4) else 0
        popq = clamp((t - 2.4) / 1.2) if t > 2.4 else 0
        hs = person(ctx, dict(kind='mujer', x=PX, face='smile' if t < 2.4 else 'happy', look=0.4, blink=blinkat(t),
                              hL=(70, -200), hR=(100, -300 + (50 * (1 - hit) if tap else 0)), rel=False))
        tarro(ctx, hs[0][0], hs[0][1] - 10, popq if 0 < popq < 1 else (0 if t < 2.4 else 1.0))
        if t < 3.4: cuchara(ctx, hs[1][0], hs[1][1] + 20, 0.0)
        bulb(ctx, 470, FLOOR - 640, seg(t, 0.2, 0.6) * (1 - seg(t, 1.6, 2.0)))
        if 2.4 < t < 3.8:
            for i in range(6): star(ctx, hs[0][0] + math.cos(i * 1.05 + t * 3) * 100, hs[0][1] - 60 + math.sin(i * 1.05 + t * 3) * 90, 16 * (1 - seg(t, 2.4, 3.8)), hexc('#ffd84d'))
    elif t < 15.0:     # prueba la mermelada, pasea y anima al novato
        lt = t - 5.0
        px = PX + 25 * math.sin(lt * 0.9)
        eat = (math.sin(lt * 4) > 0.3) and lt < 4.0
        wave = math.sin(lt * 7) * 30 * (lt > 4.0)
        hs = person(ctx, dict(kind='mujer', x=px, walk=t * 7 if lt < 3.6 else None, face='happy', look=-1 if lt > 4.0 else 0.4, blink=blinkat(t),
                              hL=(70, -200), hR=(60, -330) if eat else ((100, -250 - wave) if lt > 4.0 else (100, -230)), rel=False))
        tarro(ctx, hs[0][0], hs[0][1] - 10, 1.0)
        cuchara(ctx, hs[1][0], hs[1][1] + 20, 0.5 if eat else 0.0)
    else:              # aplaude al ver que lo consigue
        lt = t - 15.0
        hs = person(ctx, dict(kind='mujer', x=PX, face='happy', look=0.5, blink=blinkat(t), thumb=lt > 3.6, hL=(70, -200), hR=(100, -240 - abs(math.sin(lt * 9)) * 30), rel=False))
        tarro(ctx, hs[0][0], hs[0][1] - 10, 1.0)
        if lt > 3.2:
            for i in range(6):
                q = ((lt - 3.2) * 0.6 + i / 6) % 1.0
                heart(ctx, PX - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 420 - q * 330, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.0, .15), ('pop', 1.5, .15), ('pop', 2.0, .15), ('pop', 2.4, .18), ('sparkle', 2.6, .12),
                     ('swoosh', 4.9, .15), ('thud', 8.7, .22), ('chime', 16.4, .15), ('pop', 17.0, .18), ('sparkle', 17.2, .12), ('chime', 18.6, .22)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.0, 6.5, 8.6, 12.0, 15.8, 17.0, 18.5, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
