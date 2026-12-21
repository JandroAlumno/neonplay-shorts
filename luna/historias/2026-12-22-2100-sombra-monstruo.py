"""22 dic 21:00 · EMOCIONAL: la sombra del monstruo; el padre convierte el miedo en sombras chinas."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
SH = (0.04, 0.03, 0.12, 0.92)

def room(ctx, light=0.0):
    ctx.rectangle(-900, -900, 2900, FLOOR + 900); ctx.set_source_rgba(*mix(hexc('#3a4480'), hexc('#ffd9a8'), light)); ctx.fill()
    # ventana con luna
    ctx.rectangle(120, 500, 220, 280); ctx.set_source_rgba(*hexc('#101538')); ctx.fill_preserve()
    ctx.set_line_width(16); ctx.set_source_rgba(*hexc('#d9dde6')); ctx.stroke()
    circle(ctx, 250, 590, 40, hexc('#f4f1de')); circle(ctx, 268, 578, 36, hexc('#101538'))
    for i in range(6): circle(ctx, 140 + (i * 67) % 180, 520 + (i * 89) % 240, 3, hexc('#ffffff', 0.8))
    ctx.rectangle(-900, FLOOR, 2900, 900); ctx.set_source_rgba(*mix(hexc('#2a2348'), hexc('#a86a44'), light)); ctx.fill()

def bed(ctx, light=0.0, cover=0.0):
    """Cama: manta por delante de la niña. cover (0-1) sube la manta."""
    top = lerp(FLOOR - 150, FLOOR - 275, cover)
    ctx.move_to(290, top); ctx.curve_to(380, top - 26, 500, top - 26, 600, top); ctx.line_to(720, FLOOR - 130); ctx.line_to(720, FLOOR - 30)
    ctx.line_to(290, FLOOR - 30); ctx.close_path(); ctx.set_source_rgba(*mix(hexc('#c2517f'), hexc('#ff7aa8'), light)); ctx.fill()
    for i in range(9): star(ctx, 330 + (i % 5) * 85 + (i // 5) * 40, FLOOR - 112 + (i // 5) * 52, 13, hexc('#ffd84d', 0.9))
    limb(ctx, [(280, FLOOR - 230), (280, FLOOR - 10)], 30, '#6b3a22')
    limb(ctx, [(730, FLOOR - 140), (730, FLOOR - 10)], 30, '#6b3a22')

def pillow(ctx):
    ctx.save(); ctx.translate(410, FLOOR - 205); ctx.scale(1.5, 0.8); circle(ctx, 0, 0, 75, hexc('#e8edf5')); ctx.restore()
    limb(ctx, [(280, FLOOR - 330), (280, FLOOR - 40)], 30, '#6b3a22')

def monster(ctx, x, y, s, t, eyes=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgba(*SH)
    ctx.move_to(-150, 260); ctx.curve_to(-190, -60, -110, -200, 0, -200); ctx.curve_to(110, -200, 190, -60, 150, 260); ctx.close_path(); ctx.fill()
    for sx in (-1, 1):
        ctx.set_source_rgba(*SH)
        ctx.move_to(sx * 50, -180); ctx.line_to(sx * 150, -290); ctx.line_to(sx * 115, -130); ctx.close_path(); ctx.fill()
        a = math.sin(t * 6 + sx) * 30
        hx, hy = sx * 250, -90 + a
        ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(sx * 120, 60); ctx.line_to(hx, hy); ctx.stroke()
        for k in (-1, 0, 1):
            ctx.set_line_width(20); ctx.move_to(hx, hy); ctx.line_to(hx + sx * 30 + k * 38, hy - 70 + abs(k) * 20); ctx.stroke()
    if eyes > 0:
        for sx in (-1, 1):
            circle(ctx, sx * 55, -80, 34, hexc('#ffe066', eyes)); circle(ctx, sx * 55, -76, 11, hexc('#2b1d1d', eyes))
        ctx.move_to(-70, 0)
        for i in range(8): ctx.line_to(-70 + (i + 0.5) * 17.5, 30 if i % 2 == 0 else 4); 
        ctx.line_to(70, 0); ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, eyes); ctx.stroke()
    ctx.restore()

def coatstand(ctx, x):
    limb(ctx, [(x, FLOOR), (x, FLOOR - 430)], 18, '#8a5a3c')
    limb(ctx, [(x - 110, FLOOR - 330), (x, FLOOR - 370), (x + 110, FLOOR - 330)], 14, '#8a5a3c')
    ctx.move_to(x - 60, FLOOR - 350); ctx.line_to(x + 60, FLOOR - 350); ctx.line_to(x + 80, FLOOR - 110); ctx.line_to(x - 80, FLOOR - 110); ctx.close_path()
    ctx.set_source_rgba(*hexc('#2fbf9b')); ctx.fill()
    ctx.rectangle(x - 55, FLOOR - 470, 110, 26); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill()
    ctx.rectangle(x - 34, FLOOR - 510, 68, 44); ctx.fill()
    for sx in (-1, 1): circle(ctx, x + sx * 110, FLOOR - 310, 30, hexc('#ffc93c'))

def spot(ctx, x, y, r, a=0.8):
    circle(ctx, x, y, r * 1.12, hexc('#ffe9a8', a * 0.3)); circle(ctx, x, y, r, hexc('#ffe9a8', a))

def rabbit(ctx, x, y, t):
    ctx.set_source_rgba(*SH)
    circle(ctx, x, y + 20, 62, SH); circle(ctx, x + 55, y - 10, 36, SH)
    for dx, ph in ((-20, 0.0), (26, 1.4)):
        a = math.sin(t * 7 + ph) * 0.22
        ctx.save(); ctx.translate(x + dx, y - 30); ctx.rotate(a); ctx.scale(0.28, 1.0); circle(ctx, 0, -75, 80, SH); ctx.restore()
    circle(ctx, x + 45, y - 14, 8, hexc('#ffe9a8'))
    circle(ctx, x - 62, y + 50, 22, SH)

def bird(ctx, x, y, t):
    fl = math.sin(t * 10) * 55
    for sx in (-1, 1):
        ctx.move_to(x, y); ctx.curve_to(x + sx * 60, y - 80 - fl, x + sx * 120, y - 60 - fl, x + sx * 165, y - 20 - fl * 1.2)
        ctx.curve_to(x + sx * 110, y - 5 - fl * 0.5, x + sx * 60, y + 30, x, y + 35); ctx.close_path(); ctx.set_source_rgba(*SH); ctx.fill()
    circle(ctx, x, y - 8, 30, SH); circle(ctx, x + 10, y - 14, 6, hexc('#ffe9a8'))

def girl(ctx, t, face, x=420, up=0.0, **kw):
    P = dict(kind='nieta', x=x, s=1.2, y=FLOOR - 75 - up, face=face, hL=(-48, -100), hR=(48, -100), rel=False)
    P.update(kw); return person(ctx, P)

def frame(ctx, t):
    ctx.save()
    if t < 3.4:      # gancho: el monstruo
        punch = 1 - seg(t, 0, 0.5)
        z = lerp(1.75, 1.95, seg(t, 0.5, 3.4)) + 0.45 * punch
        camera(ctx, z, 540 + math.sin(t * 60) * 10 * punch, 1520); room(ctx)
        monster(ctx, 590, FLOOR - 470, 0.9 + 0.2 * seg(t, 0.8, 3.2), t)
        pillow(ctx)
        girl(ctx, t, 'wow', shake=math.sin(t * 55) * 5, look=1, hL=(-30, -150), hR=(36, -150), sweat=t)
        bed(ctx, 0, 0.1 + 0.6 * seg(t, 2.4, 3.3))
    elif t < 7.2:    # se esconde; entra el padre
        lt = t - 3.4
        camera(ctx, lerp(2.0, 1.75, seg(lt, 0.8, 2.6)), lerp(450, 570, seg(lt, 0.8, 2.6)), 1520); room(ctx)
        door = seg(lt, 1.0, 1.6)
        ctx.rectangle(690, FLOOR - 560, 190 * door, 560); ctx.set_source_rgba(*hexc('#ffe08a', 0.85)); ctx.fill()
        monster(ctx, 560, FLOOR - 470, 1.1, t, 1 - door)
        pillow(ctx)
        girl(ctx, t, 'sad', up=-40, shake=math.sin(lt * 45) * 6, tear=lt, look=1)
        bed(ctx, 0, 0.75)
        if lt > 1.2:
            person(ctx, dict(kind='padre', x=lerp(850, 790, seg(lt, 1.2, 2.6)), s=1.05, walk=lt * 8 if lt < 2.6 else None,
                             face='wow' if lt < 2.4 else 'smile', look=-1, hL=(-110, -250) if lt > 2.6 else (-70, -130), hR=(80, -130)))
    elif t < 10.6:   # enciende la luz: era el perchero
        lt = t - 7.2
        light = seg(lt, 0.5, 0.62)
        camera(ctx, lerp(1.55, 1.68, seg(lt, 0, 3.4)), 590, 1520); room(ctx, light)
        if light < 1: monster(ctx, 560, FLOOR - 470, 1.1, 0, 1 - light)
        if light > 0: coatstand(ctx, 620)
        limb(ctx, [(742, FLOOR - 250), (742, FLOOR)], 12, '#c9ced8')
        if light > 0: circle(ctx, 742, FLOOR - 285, 95, hexc('#fff3c4', 0.4 * light))
        ctx.move_to(718, FLOOR - 315); ctx.line_to(766, FLOOR - 315); ctx.line_to(788, FLOOR - 255); ctx.line_to(696, FLOOR - 255); ctx.close_path()
        ctx.set_source_rgba(*hexc('#ffe08a' if light > 0 else '#8a8fb5')); ctx.fill()
        pillow(ctx)
        girl(ctx, t, 'sad' if lt < 0.6 else ('wow' if lt < 1.8 else 'smile'), look=1, up=-30 * (1 - seg(lt, 0.8, 1.4)))
        bed(ctx, light, 0.7 * (1 - seg(lt, 0.8, 1.6)))
        person(ctx, dict(kind='padre', x=830, s=1.05, face='determined' if lt < 0.6 else 'happy', look=-1, shake=0,
                         hL=(-95, -240 + 40 * seg(lt, 0.4, 0.6)) if lt < 1.6 else (-120, -200 + math.sin(lt * 7) * 15),
                         hR=(80, -130)))
    elif t < 15.8:   # sombras chinas
        lt = t - 10.6
        camera(ctx, lerp(1.7, 1.9, seg(lt, 0, 5.2)), 560, 1520); room(ctx)
        sx, sy = 560, FLOOR - 560
        spot(ctx, sx, sy, 185)
        hop = abs(math.sin(lt * 5)) * 50
        if lt < 2.6: rabbit(ctx, sx - 60 + 45 * lt, sy + 40 - hop, t)
        else: bird(ctx, sx + math.sin((lt - 2.6) * 2.4) * 70, sy + 20 + math.sin((lt - 2.6) * 5) * 30, t)
        pillow(ctx)
        laugh = lt > 1.0
        girl(ctx, t, 'happy' if laugh else 'wow', look=0.8, up=abs(math.sin(lt * 7)) * 14 * laugh,
             hL=(-75, -185 + math.sin(lt * 10) * 30) if laugh else (-48, -100), hR=(75, -185 - math.sin(lt * 10) * 30) if laugh else (48, -100))
        bed(ctx)
        w = math.sin(lt * 9) * 14
        person(ctx, dict(kind='padre', x=780, s=1.05, face='happy' if lt % 2.2 > 1.1 else 'smile', look=-1, crouch=0.35,
                         hL=(-95, -300 + w), hR=(-30, -325 - w)))
    else:            # se duerme; la sombra es un corazón
        lt = t - 15.8
        camera(ctx, lerp(1.85, 2.3, seg(lt, 0, 4.2)), lerp(540, 500, seg(lt, 0, 4)), 1530); room(ctx)
        sx, sy = 530, FLOOR - 530
        spot(ctx, sx, sy, 150)
        beat = 1 + 0.08 * math.sin(lt * 6)
        heart(ctx, sx, sy + 5, 90 * seg(lt, 0.2, 0.9) * beat + 1, SH)
        pillow(ctx)
        asleep = lt > 1.2
        girl(ctx, t, 'smile' if asleep else 'happy', blink=asleep, up=-12 * seg(lt, 1.0, 1.8) + math.sin(lt * 2.2) * 4)
        bed(ctx, 0, 0.35 * seg(lt, 0.8, 2.0))
        tuck = seg(lt, 1.4, 2.4)
        person(ctx, dict(kind='padre', x=lerp(770, 640, seg(lt, 0.4, 1.6)), s=1.05, walk=lt * 6 if 0.4 < lt < 1.6 else None,
                         crouch=0.2 + 0.55 * tuck, face='happy', look=-1,
                         hL=(lerp(-90, -165, tuck), lerp(-260, -225, tuck) + math.sin(lt * 3) * 10 * tuck), hR=(70, -130)))
        if lt > 2.0:
            for i in range(5):
                q = ((lt - 2.0) * 0.35 + i / 5) % 1.0
                heart(ctx, 440 + math.sin(i * 2 + q * 5) * 60, FLOOR - 390 - q * 260, 20, hexc('#ff4f7a', (1 - q) * seg(lt, 2, 2.5)))
    ctx.restore()
    flash(ctx, t, (3.4, 7.2, 10.6, 15.8)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='calm', chords='pop', bpm=76, t0=0, dur=7.2)
    s.song(mood='playful', chords='hope', bpm=100, t0=7.8, dur=8.0)
    s.song(mood='tender', chords='warm', bpm=76, t0=15.8)
    for n, at, g in (('thud', 0.05, .3), ('swoosh', 4.5, .2), ('step', 5.0, .2), ('step', 5.5, .2), ('pop', 7.7, .3),
                     ('pop', 10.7, .2), ('swoosh', 13.2, .18), ('chime', 16.3, .2), ('sparkle', 18.0, .18)):
        s.sfx(n, at, g)
    s.save(path)
