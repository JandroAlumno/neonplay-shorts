"""26 dic 12:00 · EMOCIONAL. Gancho: problema instantáneo con LLANTO en la cara (se escapa el globo): cara enorme de la nieta llorando y el globo rojo subiendo en el fotograma 0.
La abuela corre y salta sin alcanzarlo, saca un globo amarillo arrugado, lo infla soplando, se lo da y abrazo. Último plano = encuadre del fotograma 0, ahora con el globo amarillo con corazón."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
SKY = ('#7fd3ff', '#d9f3ff')
AX, NX = 420, 570          # abuela y nieta en el encuadre del fotograma 0

def globo(ctx, x, y, r, col='#e8455f', tail=0.0, t=0.0, heartk=0.0, flat=0.0):
    """Globo centrado en (x, y), radio r; tail = largo de cuerda libre que cuelga; flat > 0: globo arrugado (flácido)."""
    if tail > 0:
        ctx.move_to(x, y + r * 1.25); ctx.curve_to(x + math.sin(t * 5) * 30, y + r * 1.25 + tail * 0.4, x - math.sin(t * 4) * 30, y + r * 1.25 + tail * 0.7, x + math.sin(t * 3) * 14, y + r * 1.25 + tail)
        ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.2 - flat * 0.5)
    circle(ctx, 0, 0, r, hexc(col)); circle(ctx, -r * 0.32, -r * 0.35, r * 0.18, (1, 1, 1, 0.55)); ctx.restore()
    ctx.move_to(x, y + r * 1.12); ctx.line_to(x - r * 0.14, y + r * 1.32); ctx.line_to(x + r * 0.14, y + r * 1.32); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    if heartk > 0: heart(ctx, x, y, r * 0.42 * heartk, (1, 1, 1, 0.95))

def frame(ctx, t):
    ctx.save(); fl = 0.0
    if t < 3.2:         # GANCHO: la nieta llora, el globo se escapa
        z = lerp(2.9, 2.5, seg(t, 0, 0.5)); sh = math.sin(t * 60) * 8 * clamp(1 - t / 0.5)
        camera(ctx, z, 540 + sh, 1560); park(ctx, t, SKY)
        person(ctx, dict(kind='abuela', x=AX, face='wow', sweat=t, look=0.8, blink=False, hL=(-55, -335), hR=(60, -345 + math.sin(t * 25) * 10), rel=False))
        hs = person(ctx, dict(kind='nieta', x=NX, s=1.2, face='sad', tear=t * 1.3 + 0.35, look=0.3, shake=math.sin(t * 40) * 2, hL=(-60, -110), hR=(120, -290), rel=False))
        by = hs[1][1] - 190 - t * 330; bx = hs[1][0] + 25 + math.sin(t * 3) * 26
        globo(ctx, bx, by, 70, tail=250, t=t)
    elif t < 7.4:       # corre y salta sin alcanzarlo
        lt = t - 3.2; q = lt / 4.2
        camera(ctx, lerp(1.7, 1.55, q), 580, 1500); park(ctx, t, SKY)
        gb = (700 + math.sin(t * 1.6) * 40, lerp(FLOOR - 640, FLOOR - 1000, q))
        globo(ctx, gb[0], gb[1], lerp(60, 36, q), tail=140, t=t)
        jump = max(0.0, math.sin((lt - 1.4) * 3.2)) * 150 if 1.4 < lt < 1.4 + math.pi / 3.2 else (max(0.0, math.sin((lt - 2.7) * 3.2)) * 170 if 2.7 < lt < 2.7 + math.pi / 3.2 else 0)
        ax = lerp(AX, 690, seg(lt, 0, 1.2)); tired = lt > 3.6
        person(ctx, dict(kind='abuela', x=ax, y=FLOOR - jump, walk=t * 13 if (lt < 1.2) else None, crouch=0.45 if tired else 0, face='sad' if tired else 'strain', sweat=t,
                         look=1, hL=(-40, -330 if not tired else -110), hR=(50, -345 if not tired else -110), rel=False))
        person(ctx, dict(kind='nieta', x=NX + math.sin(lt * 2) * 10, s=1.2, y=FLOOR - abs(math.sin(lt * 5)) * 20, face='sad', tear=t * 1.2, look=0.6, hL=(-60, -110), hR=(52, -330), rel=False))
    elif t < 11.6:      # giro: saca un globo amarillo arrugado y lo infla
        lt = t - 7.4; q = lt / 4.2
        camera(ctx, lerp(1.7, 2.05, q), 530, 1560); park(ctx, t, SKY)
        ax = 470
        idea = seg(lt, 1.0, 1.4); puff = seg(lt, 2.0, 4.0)
        pocket = lt < 1.6
        face_a = 'sad' if lt < 1.0 else ('wow' if lt < 1.8 else 'strain')
        hr = (60, -130) if pocket else (80, -270)
        hs = person(ctx, dict(kind='abuela', x=ax, face=face_a, sweat=t if lt > 1.8 else 0, blink=blinkat(t) if lt < 1 else False, look=0.4 if lt < 1.8 else 0.8,
                              tear=lt if lt < 1.0 else 0, hL=(-60, -130), hR=hr, rel=False))
        if lt > 1.5:
            r = 14 + 86 * puff + (math.sin(lt * 14) * 5 if puff < 1 else 0)
            gx = hs[1][0] + 8 + r * 0.45; gy = hs[1][1] - 40 - r * 0.2 - (0 if puff < 1 else 0)
            globo(ctx, gx, gy, r, '#ffd84d', flat=1 - seg(lt, 1.5, 2.6), heartk=seg(lt, 3.8, 4.1))
        if 1.0 < lt < 1.8:
            k = seg(lt, 1.0, 1.2) * (1 - seg(lt, 1.6, 1.8)); circle(ctx, ax - 30, FLOOR - 560, 34 * k, hexc('#ffe36b'))
            for i in range(8): a = i * math.pi / 4; limb(ctx, [(ax - 30 + math.cos(a) * 48 * k, FLOOR - 560 + math.sin(a) * 48 * k), (ax - 30 + math.cos(a) * 66 * k, FLOOR - 560 + math.sin(a) * 66 * k)], 6, '#ffe36b')
        nsad = lt < 1.8
        person(ctx, dict(kind='nieta', x=670, s=1.2, face='sad' if nsad else 'wow', tear=t * 1.1 if nsad else 0, look=-0.9, blink=blinkat(t) if not nsad else False,
                         hL=(-60, -110), hR=(30, -120) if nsad else (30, -150), rel=False))
    elif t < 15.2:      # se lo da y abrazo
        lt = t - 11.6
        camera(ctx, lerp(2.0, 2.2, lt / 3.6), 560, 1560); park(ctx, t, SKY)
        give = seg(lt, 0.2, 1.3); hug = seg(lt, 2.0, 2.8)
        ax = 470; nxx = lerp(lerp(670, NX + 40, seg(lt, 0, 1.3)), ax + 95, hug)
        person(ctx, dict(kind='abuela', x=ax, crouch=0.5 * hug, face='happy', blink=blinkat(t), look=0.7, hL=(-80, -200) if hug < 0.5 else (-95, -250),
                         hR=(lerp(80, 150, give), lerp(-270, -250, give)) if hug < 0.5 else (95, -250), rel=False))
        hn = person(ctx, dict(kind='nieta', x=nxx, y=FLOOR - (abs(math.sin(lt * 7)) * 35 if 1.3 < lt < 2.0 else 0), s=1.2, walk=t * 11 if give < 1 else None,
                              face='happy', hL=(-60, -110), hR=(52, -320) if hug < 0.5 else (30, -150), rel=False))
        bx = lerp(ax + 80 + 95, hn[1][0] + 25, give); by = lerp(FLOOR - 640, hn[1][1] - 230, give)
        globo(ctx, bx, by + math.sin(lt * 4) * 8, 95 - 25 * give, '#ffd84d', tail=40 + 180 * give, t=t, heartk=1)
        if lt > 1.3:
            for i in range(5): star(ctx, bx + math.cos(i * 1.26 + t * 3) * 150 * seg(lt, 1.3, 1.8), by + math.sin(i * 1.26 + t * 3) * 140 * seg(lt, 1.3, 1.8), 15 * (1 - seg(lt, 2.2, 3.0)), hexc('#ffd84d'))
        if lt > 2.2:
            for (dx, ph, r) in HEARTS:
                k = ((lt - 2.2) * 0.5 + ph) % 1.0; heart(ctx, 540 + dx * 0.9, FLOOR - 250 - k * 520, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - k) * seg(lt, 2.2, 2.7)))
    else:               # BUCLE: encuadre del fotograma 0, resuelto
        lt = t - 15.2
        camera(ctx, lerp(2.5, 2.9, seg(lt, 0, 4.8)), 540, 1560); park(ctx, t, SKY)
        globo(ctx, 660 + lt * 3, FLOOR - 520, 12, '#e8455f')
        person(ctx, dict(kind='abuela', x=AX, face='happy', blink=blinkat(t), look=0.8, tear=lt * 0.4 if lt < 2 else 0, hL=(-55, -335), hR=(60, -345 + math.sin(lt * 5) * 8), rel=False))
        hs = person(ctx, dict(kind='nieta', x=NX, s=1.2, y=FLOOR - abs(math.sin(lt * 5)) * 15, face='happy', blink=blinkat(t), look=-0.3, hL=(-60, -110), hR=(52, -330), rel=False))
        globo(ctx, hs[1][0] + 25 + math.sin(lt * 2) * 10, hs[1][1] - 230, 70, '#ffd84d', tail=250, t=t, heartk=1)
        for i in range(4):
            k = (lt * 0.4 + i / 4) % 1.0; heart(ctx, AX - 100 + i * 120 + math.sin(k * 6 + i) * 20, FLOOR - 120 - k * 360, 24, hexc('#ff4f7a', 1 - k))
    ctx.restore()
    flash(ctx, t, (3.2, 7.4, 11.6, 15.2)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=7.4)
    s.song(mood='tender', chords='warm', bpm=76, t0=7.4, dur=4.2)
    s.song(mood='tender', chords='hope', bpm=88, t0=11.6)
    for n, at, g in (('swoosh', 0.1, .22), ('thud', 4.9, .2), ('thud', 6.2, .2), ('pop', 8.5, .15), ('pop', 9.7, .12), ('pop', 10.5, .12),
                     ('chime', 11.5, .2), ('pop', 12.9, .2), ('sparkle', 13.0, .2), ('chime', 14.6, .22), ('sparkle', 16.8, .18)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 0.6, 4.6, 6.8, 9.0, 10.8, 12.5, 14.2, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
