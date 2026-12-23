"""24 dic 12:00 · NOVATO vs PRO: envolver un regalo de Nochebuena. Gancho: el novato ya sufre en el fotograma 0 (cinta pegada a todo, papel torcido, cara enorme).
La pro mete la caja en el papel que cae como cortina, una tira de cinta y un lazo que salta; remate: él copia el truco y el último plano repite el encuadre inicial, ahora con el regalo perfecto."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
Z = 1.55
BX = 585           # la caja
NX = 480           # novato
BS = 0.7          # escala de la caja

def head(kind, x, y, crouch):
    return x, y + KINDS[kind]['hc'] + crouch * 55 * 1.1

def lazo(ctx, x, y, k):
    if k <= 0: return
    ov = min(1, k) * (1 + 0.3 * math.sin(min(k, 1) * math.pi))
    ctx.save(); ctx.translate(x, y); ctx.scale(ov, ov)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 32, -16); ctx.rotate(sx * 0.5); ctx.scale(1, 0.7)
        circle(ctx, 0, 0, 32, hexc('#ffd84d')); circle(ctx, 0, 0, 15, hexc('#e8455f')); ctx.restore()
    circle(ctx, 0, 0, 15, hexc('#ffb81c')); ctx.restore()

def paquete(ctx, x, p, rib=0.0, bow=0.0, s=BS):
    """Regalo ordenado: el papel cae sobre la caja (p 0-1), tira de cinta, lazo."""
    ctx.save(); ctx.translate(x, FLOOR); ctx.scale(s, s)
    ctx.rectangle(-85, -150, 170, 150); ctx.set_source_rgba(*hexc('#c8955a')); ctx.fill()
    if p > 0:
        h = 158 * p
        ctx.save(); ctx.rectangle(-90, -158, 180, h); ctx.clip()
        ctx.rectangle(-90, -158, 180, 158); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
        for i in range(5):
            for j in range(4): circle(ctx, -70 + i * 35 + (j % 2) * 17, -135 + j * 38, 6, hexc('#ffffff', 0.9))
        ctx.restore()
    if p >= 1:
        ctx.save(); ctx.translate(0, -158); ctx.rotate(-0.05); ctx.rectangle(-34, -8, 68, 18); ctx.set_source_rgba(*hexc('#f6ecb8', 0.8)); ctx.fill(); ctx.restore()
    if rib > 0:
        ctx.rectangle(-11, -158, 22, 158 * rib); ctx.set_source_rgba(*hexc('#ffd84d')); ctx.fill()
        ctx.rectangle(-90 * rib, -95, 180 * rib, 22); ctx.fill()
    lazo(ctx, 0, -164, bow)
    ctx.restore()

def lio(ctx, x, t, shake=0.0):
    """Regalo del novato: papel torcido que no llega, cinta por todas partes."""
    ctx.save(); ctx.translate(x + shake, FLOOR); ctx.scale(BS, BS)
    ctx.rectangle(-85, -150, 170, 150); ctx.set_source_rgba(*hexc('#c8955a')); ctx.fill()
    ctx.save(); ctx.translate(26, -78); ctx.rotate(0.3 + 0.03 * math.sin(t * 18))
    ctx.rectangle(-110, -88, 190, 130); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
    for i in range(4):
        for j in range(3): circle(ctx, -88 + i * 42, -64 + j * 40, 6, hexc('#ffffff', 0.9))
    ctx.restore()
    for (tx, ty, a) in ((-60, -140, 0.5), (50, -60, -0.8), (-30, -40, 1.2), (70, -120, 0.2), (0, -95, -0.4)):
        ctx.save(); ctx.translate(tx, ty); ctx.rotate(a); ctx.rectangle(-30, -9, 60, 18); ctx.set_source_rgba(*hexc('#f6ecb8', 0.85)); ctx.fill(); ctx.restore()
    ctx.restore()

def bits(ctx, x, y, q, n=16):
    for i in range(n):
        dx, sp, col, ph = CONF[i]
        ox = x + dx * 230 * min(q * 1.5, 1.0); oy = y - 520 * sp * q + 900 * q * q
        if q > 0.35 and oy > FLOOR - 18: oy = FLOOR - 14 + (i % 3) * 14
        ctx.save(); ctx.translate(ox, oy); ctx.rotate(ph + q * 5); ctx.rectangle(-16, -11, 32, 22)
        ctx.set_source_rgba(*hexc(['#e8455f', '#ffffff'][i % 2])); ctx.fill(); ctx.restore()

def restos(ctx, x):
    bits(ctx, x - 40, FLOOR, 1.0, 16)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(x + sx * 58, FLOOR - 6); ctx.rotate(sx * 0.5); ctx.rectangle(-48, -30, 96, 30); ctx.set_source_rgba(*hexc('#c8955a')); ctx.fill(); ctx.restore()

def tape_face(ctx, hx, hy, k=1.0):
    for (dx, dy, a) in ((-34, -6, 0.6), (30, 14, -0.5), (0, -52, 0.1)):
        if k > 0: ctx.save(); ctx.translate(hx + dx, hy + dy); ctx.rotate(a); ctx.rectangle(-32, -9, 64, 18); ctx.set_source_rgba(*hexc('#f6ecb8', 0.9)); ctx.fill(); ctx.restore()

def bulb(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b')); ctx.rectangle(x - 14 * k, y + 28 * k, 28 * k, 18 * k); ctx.set_source_rgba(*hexc('#8a8fa3')); ctx.fill()
    for i in range(8):
        a = i * math.pi / 4
        limb(ctx, [(x + math.cos(a) * 50 * k, y + math.sin(a) * 50 * k), (x + math.cos(a) * 70 * k, y + math.sin(a) * 70 * k)], 7, '#ffe36b')

def novato(ctx, t):
    ctx.save()
    punch = (1 - seg(t, 0, 0.4)) * 0.45
    sh = math.sin(t * 70) * 10 * clamp(1 - t / 0.5)
    if t < 5.0:        # GANCHO: pelea con papel y cinta, cara enorme
        camera(ctx, 2.0 + punch * 0.6 + 0.1 * seg(t, 0, 5), 520 + sh, 1430); living(ctx, t)
        a = math.sin(t * 9)
        hs = person(ctx, dict(kind='hombre', x=NX, crouch=0.5, face='strain' if t % 1.8 < 1.2 else 'wow', sweat=t, shake=math.sin(t * 36) * 3,
                              hL=(70 + a * 30, -100 - abs(a) * 40), hR=(140 - a * 25, -90 + abs(a) * 30), rel=False))
        lio(ctx, BX, t)
        for h in hs: limb(ctx, [h, ((h[0] + BX - 40) / 2, FLOOR - 120 + math.sin(t * 12) * 18), (BX - 40, FLOOR - 110)], 11, '#f1e6b0')
        hx, hy = head('hombre', NX, FLOOR, 0.5); tape_face(ctx, hx, hy, seg(t, 1.0, 1.5))
        if 1.0 < t < 1.9: bits(ctx, BX, FLOOR - 150, t - 1.0, 4)
        if 3.1 < t < 4.0: bits(ctx, NX + 30, FLOOR - 150, t - 3.1, 4)
    elif t < 10.0:     # aprieta con todo el cuerpo: explota el regalo
        lt = t - 5.0; pop = lt > 3.2
        camera(ctx, 1.9, 520, 1430); living(ctx, t)
        jump = abs(math.sin(lt * 5)) * 30 * (not pop)
        y0 = FLOOR if not pop else FLOOR + 15 * seg(lt, 3.2, 3.6)
        cr = 0.8 if not pop else lerp(0.8, 1.0, seg(lt, 3.2, 3.8))
        person(ctx, dict(kind='hombre', x=NX + 10 if not pop else NX, y=y0, crouch=cr, face='strain' if not pop else 'wow', sweat=t, shake=math.sin(lt * 40) * 3 * (not pop),
                         hL=(85, -120 - jump), hR=(125, -110 + jump), rel=False))
        hx, hy = head('hombre', NX + 10 if not pop else NX, y0, cr); tape_face(ctx, hx, hy)
        if not pop: lio(ctx, BX, t, shake=math.sin(lt * 50) * 3 * (lt > 2.6))
        else: restos(ctx, BX); bits(ctx, BX, FLOOR - 160, lt - 3.2, 16)
    elif t < 15.0:     # derrotado entre los restos
        lt = t - 10.0
        camera(ctx, lerp(1.8, 2.05, seg(lt, 0, 5)), 520, 1430); living(ctx, t)
        restos(ctx, BX)
        person(ctx, dict(kind='hombre', x=NX, crouch=1.0, y=FLOOR + 15, face='sad', tear=lt * 0.9, sweat=0, shake=math.sin(lt * 9) * 2,
                         hL=(60, -70), hR=(100, -270) if lt < 3.0 else (100, -80), look=1, thumb=False, rel=False))
    else:              # BUCLE: copia el truco; último plano = encuadre del fotograma 0, resuelto
        lt = t - 15.0
        camera(ctx, lerp(1.9, 2.1, seg(lt, 2.5, 5.0)), 520, 1430); living(ctx, t)
        rise = seg(lt, 0.2, 0.9)
        p = seg(lt, 0.9, 2.2); rib = seg(lt, 2.2, 2.7); bow = seg(lt, 2.7, 3.2)
        paquete(ctx, BX, p, rib, bow)
        yy = lerp(FLOOR + 15, FLOOR, rise)
        wiggle = math.sin(lt * 12) * 18 * (1 - seg(lt, 2.0, 2.4)) * (lt > 0.9)
        person(ctx, dict(kind='hombre', x=NX, y=yy, crouch=lerp(1.0, 0.5, rise), face='sad' if lt < 0.5 else ('wow' if lt < 3.0 else 'happy'),
                         blink=blinkat(t), look=0.6, thumb=lt > 3.6,
                         hL=(85, -130 - abs(wiggle)) if lt < 3.0 else (70, -100), hR=(125, -120 + wiggle) if lt < 3.0 else (100, -230), rel=False))
        if 3.0 < lt < 4.4:
            q = lt - 3.0
            for i in range(14):
                dx, sp, col, ph = CONF[i]
                ctx.save(); ctx.translate(BX + dx * 200 * min(1, q * 1.4), FLOOR - 200 - 260 * sp * q + 300 * q * q); ctx.rotate(ph + q * 6)
                ctx.rectangle(-6, -10, 12, 20); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
        if lt > 2.7 and lt < 3.6:
            for i in range(5): star(ctx, BX + math.cos(i * 1.26 + t * 3) * 100, FLOOR - 170 + math.sin(i * 1.26 + t * 3) * 90, 16 * (1 - seg(lt, 2.7, 3.6)), hexc('#ffd84d'))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    camera(ctx, 1.85 + 0.15 * (1 - seg(t, 0, 0.4)), 515, 1430); living(ctx, t)
    p = seg(t, 0.5, 3.6); rib = seg(t, 3.6, 4.2); bow = seg(t, 4.2, 4.9)
    if t < 5.0:        # el truco: la caja bajo el papel que cae, una tira de cinta, el lazo
        hy = lerp(-215, -70, p)
        hs = person(ctx, dict(kind='mujer', x=470, crouch=0.3, face='smile' if t < 1.5 else 'happy', look=0.4, blink=blinkat(t),
                              hL=(100, hy + math.sin(t * 6) * 6), hR=(135, hy - 20 - math.sin(t * 6) * 6), rel=False))
        paquete(ctx, BX, p, rib, bow)
        bulb(ctx, 470, FLOOR - 640, seg(t, 0.2, 0.6) * (1 - seg(t, 1.6, 2.0)))
        if 4.2 < t < 5.2:
            for i in range(5): star(ctx, BX + math.cos(i * 1.26 + t * 3) * 100, FLOOR - 170 + math.sin(i * 1.26 + t * 3) * 90, 16 * (1 - seg(t, 4.2, 5.2)), hexc('#ffd84d'))
    elif t < 15.0:     # pasea con su regalo y anima al novato con la mano
        lt = t - 5.0
        px = 470 + 25 * math.sin(lt * 0.9)
        wave = math.sin(lt * 7) * 30 * (lt > 4.0)
        person(ctx, dict(kind='mujer', x=px, walk=t * 7 if lt < 3.6 else None, face='happy', look=-1 if lt > 4.0 else 0.4, blink=blinkat(t), thumb=2.0 < lt < 3.0,
                         hL=(-60, -150), hR=(80, -230 - wave) if lt > 4.0 else (70, -150), rel=False))
        paquete(ctx, BX, 1, 1, 1)
    else:              # aplaude al ver que él lo consigue
        lt = t - 15.0
        clap = abs(math.sin(lt * 9)) * (lt < 3.6)
        person(ctx, dict(kind='mujer', x=470, face='happy', look=0.5, blink=blinkat(t), thumb=lt > 3.6,
                         hL=(lerp(-60, 10, clap), -230 + (1 - clap) * 10) if lt < 3.6 else (-60, -150), hR=(lerp(60, 0, clap), -230 + (1 - clap) * 10) if lt < 3.6 else (70, -240), rel=False))
        paquete(ctx, BX, 1, 1, 1)
        if lt > 3.2:
            for i in range(6):
                q = ((lt - 3.2) * 0.6 + i / 6) % 1.0
                heart(ctx, 470 - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 420 - q * 330, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.0, .2), ('pop', 3.1, .18), ('swoosh', 0.9, .15), ('chime', 4.4, .2), ('sparkle', 4.5, .15),
                     ('thud', 8.2, .3), ('pop', 8.25, .22), ('swoosh', 15.9, .15), ('pop', 17.9, .22), ('chime', 18.1, .22), ('sparkle', 18.2, .2)):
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
