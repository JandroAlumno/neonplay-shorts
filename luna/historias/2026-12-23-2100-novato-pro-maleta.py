"""23 dic 21:00 · NOVATO vs PRO: hacer la maleta. Gancho: el novato ya sufre en el fotograma 0 (maleta que no cierra, ropa fuera, cara enorme).
La pro enrolla la ropa y cierra con un dedo; remate: ella le enseña el truco y el último plano repite su encuadre inicial, ahora con la maleta cerrada."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
COLS = ['#ff4fa3', '#ffd84d', '#4ab5ff', '#2fbf9b', '#ffffff', '#8e5bd6']

def cloth(ctx, x, y, ang, col, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-22, -18); ctx.line_to(-8, -22); ctx.line_to(8, -22); ctx.line_to(22, -18); ctx.line_to(34, -4); ctx.line_to(22, 4)
    ctx.line_to(16, -4); ctx.line_to(16, 22); ctx.line_to(-16, 22); ctx.line_to(-16, -4); ctx.line_to(-22, 4); ctx.line_to(-34, -4); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.stroke()
    ctx.restore()

def roll(ctx, x, y, col, r=22):
    circle(ctx, x, y, r, hexc(col)); ctx.arc(x, y, r * 0.62, 0.5, 4.8); ctx.set_line_width(4); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.stroke()
    circle(ctx, x, y, r * 0.2, hexc('#000000', 0.2))

def maleta(ctx, x, open_amt, stuff, rolls=0, shake=0.0, t=0.0):
    """Maleta azul de frente. open_amt 0 cerrada, 1 abierta (tapa levantada detrás). stuff 0-1: ropa desbordando. rolls: nº de rollos ordenados."""
    ctx.save(); ctx.translate(x + shake, FLOOR)
    for dx in (-70, 70): circle(ctx, dx, -10, 13, hexc('#2b2b33'))
    if open_amt > 0.03:
        h = 190 * open_amt
        ctx.rectangle(-100, -150 - h, 200, h); ctx.set_source_rgba(*hexc('#1f4fa3')); ctx.fill()
        ctx.rectangle(-86, -146 - h + 14, 172, max(0, h - 28)); ctx.set_source_rgba(*hexc('#3b73d9')); ctx.fill()
    for i in range(int(rolls) if open_amt > 0.15 else 0): roll(ctx, -66 + (i % 4) * 44, -150 - 18 - (i // 4) * 40, COLS[i % 6])
    if stuff > 0:
        for i in range(6):
            cloth(ctx, -75 + i * 30, -150 - 14 - stuff * (14 + (i * 7) % 22), (i - 2.5) * 0.28, COLS[i % 6], 1.15)
    ctx.rectangle(-100, -150, 200, 150); ctx.set_source_rgba(*hexc('#2d6fd6')); ctx.fill()
    for dx in (-55, 0, 55): ctx.rectangle(dx - 5, -150, 10, 150); ctx.set_source_rgba(*hexc('#1f4fa3')); ctx.fill()
    ctx.rectangle(-100, -150, 200, 14); ctx.set_source_rgba(*hexc('#1a3f86')); ctx.fill()
    if open_amt < 0.4:
        ctx.rectangle(-30, -174, 60, 24); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()
        ctx.rectangle(-18, -164, 36, 14); ctx.set_source_rgba(*hexc('#2d6fd6')); ctx.fill()
    ctx.restore()

def heap(ctx, cx, n, t0=0.0):
    for i in range(n):
        dx, sp, col, ph = CONF[i]
        cloth(ctx, cx + dx * 250, FLOOR - 10 + (i % 3) * 14, ph, COLS[i % 6], 1.1)

def burst(ctx, x, y, q, n=14):
    for i in range(n):
        dx, sp, col, ph = CONF[i]
        ox = x + dx * 230 * min(q * 1.5, 1.0); oy = y - 520 * sp * q + 900 * q * q
        if q > 0.35 and oy > FLOOR - 18: oy = FLOOR - 14 + (i % 3) * 14
        cloth(ctx, ox, oy, ph + q * 4, COLS[i % 6], 1.15)

Z = 1.55
def novato(ctx, t):
    ctx.save()
    punch = (1 - seg(t, 0, 0.4)) * 0.45
    sh = math.sin(t * 70) * 10 * clamp(1 - t / 0.5)
    if t < 5.0:        # empuja la tapa: cara enorme
        camera(ctx, Z + punch + 0.1 * seg(t, 0, 5), 540 + sh, 1560); living(ctx, t)
        push = abs(math.sin(t * 5)) * 45
        person(ctx, dict(kind='hombre', x=540, crouch=0.35 + push / 140, face='strain' if t % 1.8 < 1.2 else 'wow', sweat=t,
                         shake=math.sin(t * 36) * 3, hL=(-70, -200 + push), hR=(70, -200 + push), rel=False))
        maleta(ctx, 540, 0, 1.0, shake=math.sin(t * 36) * 2)
        if 1.0 < t < 1.9: burst(ctx, 640, FLOOR - 190, t - 1.0, 4)
        if 3.1 < t < 4.0: burst(ctx, 450, FLOOR - 190, t - 3.1, 4)
    elif t < 10.0:     # se sube y salta encima: revienta
        lt = t - 5.0
        camera(ctx, 1.6, 540, 1560); living(ctx, t)
        jump = abs(math.sin(lt * 5)) * 70 * (lt < 3.0) * seg(lt, 0, 0.5)
        pop = lt > 3.2
        person(ctx, dict(kind='hombre', x=540, y=FLOOR - 150 - jump if not pop else FLOOR - 150 + 150 * seg(lt, 3.2, 3.9), crouch=0.7 if not pop else 0.2,
                         face='strain' if not pop else 'wow', sweat=t, shake=math.sin(lt * 40) * 3 * (not pop),
                         hL=(-95, -130 - jump * 0.3), hR=(95, -130 - jump * 0.3), rel=False))
        maleta(ctx, 540, 0 if not pop else 0.8 * seg(lt, 3.2, 3.5), 1.0 if not pop else 1.0, shake=math.sin(lt * 50) * 3 * (lt > 2.6))
        if pop: burst(ctx, 540, FLOOR - 200, lt - 3.2)
    else:              # derrotado entre la ropa
        lt = t - 10.0
        camera(ctx, lerp(1.7, 2.0, seg(lt, 0, 5)), 540, 1560); living(ctx, t)
        heap(ctx, 540, 12)
        maleta(ctx, 640, 1.0, 0.3)
        person(ctx, dict(kind='hombre', x=470, crouch=1.0, y=FLOOR + 15, face='sad', tear=lt * 0.9, sweat=0, shake=math.sin(lt * 9) * 2,
                         hL=(-60, -70), hR=(24, -270) if lt < 2.4 else (60, -80), look=1))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    camera(ctx, 1.5 + 0.1 * (1 - seg(t, 0, 0.4)), 535, 1560); living(ctx, t)
    px = 440 + (40 * math.sin((t - 7.0) * 0.9) if t > 7.0 else 0)
    walking = t > 7.0 and t < 14.6
    cyc = (t % 1.0)
    n = min(5, int(t / 1.0)) if t < 5.0 else 5
    closing = seg(t, 5.0, 6.2)
    heap(ctx, 270, 4)
    if t < 5.0:        # coge un rollo del montón y lo mete en la maleta, ordenados
        pick = seg(cyc, 0, 0.35); place = seg(cyc, 0.45, 0.9)
        hx = lerp(-90, 150, place); hy = lerp(lerp(-200, -50, pick), -215, place) if cyc < 0.45 else lerp(-50, -215, place)
        hands = person(ctx, dict(kind='mujer', x=px, crouch=0.3 * pick * (1 - place), face='happy' if t > 2.5 else 'smile', look=0.3,
                                 hL=(-60, -150), hR=(hx, hy), rel=False))
        maleta(ctx, 600, 1.0, 0.0, rolls=n, t=t)
        if 0.35 < cyc < 0.95: roll(ctx, hands[1][0] + 12, hands[1][1] - 10, COLS[n % 6], 18)
    else:
        lid = 1 - closing
        hands = person(ctx, dict(kind='mujer', x=px, walk=t * 7 if walking else None, face='happy', look=0.3, blink=blinkat(t), thumb=6.4 < t < 7.2,
                                 hL=(-60, -150), hR=(lerp(120, 130, closing) if t < 7.0 else 150, lerp(-215, -245, closing) if t < 7.0 else -175), rel=False))
        maleta(ctx, 610 if t < 7.0 else px + 170, lid, 0.0, rolls=5)
        if 6.2 < t < 7.2:
            for i in range(5): star(ctx, 610 + math.cos(i * 1.26 + t * 3) * 110, FLOOR - 190 + math.sin(i * 1.26 + t * 3) * 90, 16 * (1 - seg(t, 6.2, 7.2)), hexc('#ffd84d'))
        if t > 11.0:    # espera al novato: mira hacia el otro lado y golpea el suelo con el pie
            pass
    ctx.restore()

def final(ctx, t):
    lt = t - 15.0
    ctx.save()
    camera(ctx, lerp(1.7, 2.0, seg(lt, 0, 5)), lerp(620, 600, seg(lt, 0, 5)), 1560); living(ctx, t)
    show = seg(lt, 0.9, 2.0)            # ella enseña el rollo
    copy = seg(lt, 2.0, 3.0)            # él lo copia
    close = seg(lt, 3.0, 3.6)
    nheap = max(0, int(12 * (1 - seg(lt, 1.4, 3.0))))
    heap(ctx, 540, nheap)
    # pro
    wx = lerp(1020, 760, seg(lt, 0, 0.9))
    hp = person(ctx, dict(kind='mujer', x=wx, walk=t * 9 if lt < 0.9 else None, face='happy', look=-1, thumb=lt > 3.6,
                          hL=(-70, -190 - 40 * math.sin(lt * 8) * show * (1 - copy)) if lt < 3.0 else (-60, -150),
                          hR=(-30, -210) if lt < 3.0 else (60, -230 if lt > 3.6 else -150)))
    if 0.9 < lt < 2.0: roll(ctx, (hp[0][0] + hp[1][0]) / 2, hp[0][1] - 4, COLS[2], 20)
    # novato
    ox = 520
    sad = lt < 1.4
    rise = seg(lt, 1.2, 2.0)
    hn = person(ctx, dict(kind='hombre', x=ox, crouch=lerp(1.0, 0.35 if lt < 3.0 else 0.35, rise), y=lerp(FLOOR + 15, FLOOR, rise),
                          face='sad' if sad else ('wow' if lt < 2.6 else 'happy'), tear=lt * 0.9 if sad else 0, look=1, thumb=lt > 4.0,
                          hL=(-60, -100) if lt < 2.0 else (-80, -190 + math.sin(lt * 8) * 25 * (1 - close)),
                          hR=(60, -100) if lt < 2.0 else ((80, -190) if lt < 3.0 else (75, -150)), rel=False))
    maleta(ctx, 660 if lt < 3.2 else lerp(660, 560, seg(lt, 3.2, 3.8)), 1 - close, 0.0 if close > 0 else 0.25 * (1 - copy), rolls=int(copy * 5 + 0.5))
    if lt > 3.6:
        q = lt - 3.6
        for i, (dx, sp, col, ph) in enumerate(CONF):
            x = 600 + dx * 330 * min(1, q * 1.5); y = FLOOR - 400 - 250 * sp * q + 260 * q * q
            ctx.save(); ctx.translate(x, y); ctx.rotate(ph + q * 6); ctx.rectangle(-5, -9, 10, 18); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
    ctx.restore()

def frame(ctx, t):
    if t < 15.0: split_screen(ctx, t, novato, pro)
    else: final(ctx, t)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.0, .2), ('pop', 3.1, .18), ('swoosh', 5.0, .18), ('thud', 8.2, .3), ('pop', 8.25, .22),
                     ('chime', 6.3, .2), ('sparkle', 6.4, .15), ('pop', 17.2, .2), ('chime', 18.6, .22), ('sparkle', 18.7, .2)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.0, 6.5, 8.6, 12.0, 15.8, 16.6, 17.6, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
