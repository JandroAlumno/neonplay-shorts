"""26 dic 21:00 · NOVATO vs PRO: cortar una cebolla. Gancho: el novato ya llora a chorros en el fotograma 0 (cara enorme, lágrimas en abanico, trozos de cebolla volando).
La pro corta con gafas de bucear y sin una lágrima; él se rinde, lo ve, se pone las gafas y el último plano repite su encuadre inicial, ahora seco y feliz."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
NX, PX = 545, 520
TOP = FLOOR - 200          # superficie de la encimera

def cocina(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR); g.add_color_stop_rgba(0, *hexc('#bfe8e0')); g.add_color_stop_rgba(1, *hexc('#8fd1c6'))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    for i in range(-8, 18): limb(ctx, [(i * 90, 560), (i * 90, FLOOR)], 3, '#ffffff'); ctx.new_path()
    for j in range(10): limb(ctx, [(-800, 560 + j * 90), (W + 800, 560 + j * 90)], 3, '#ffffff'); ctx.new_path()
    ctx.rectangle(-800, 560 - 20, W + 1600, 20); ctx.set_source_rgba(*hexc('#6f8f8a')); ctx.fill()
    for i, x in enumerate((140, 330, 900)):
        limb(ctx, [(x, 360), (x, 470)], 5, '#3b2b3a'); circle(ctx, x, 500, 46 - i * 6, hexc('#c9ced9')); circle(ctx, x - 12, 490, 8, (1, 1, 1, 0.6))
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#c99a6b')); ctx.fill()

def mostrador(ctx):
    ctx.rectangle(-800, TOP + 14, W + 1600, 600); ctx.set_source_rgba(*hexc('#8a5a3c')); ctx.fill()
    ctx.rectangle(-800, TOP, W + 1600, 16); ctx.set_source_rgba(*hexc('#f1e2c8')); ctx.fill()
    for i in range(-3, 5): limb(ctx, [(i * 300 + 150, TOP + 50), (i * 300 + 150, FLOOR + 60)], 4, '#6e4129'); ctx.new_path()

def tabla(ctx, x):
    ctx.rectangle(x - 150, TOP - 14, 300, 16); ctx.set_source_rgba(*hexc('#d9a56b')); ctx.fill()

def cebolla(ctx, x, y, cut=0.0, r=38):
    if cut <= 0:
        circle(ctx, x, y, r, hexc('#d9a6e8')); circle(ctx, x - r * 0.3, y - r * 0.3, r * 0.2, (1, 1, 1, 0.5))
        for dx in (-0.5, 0, 0.5): ctx.move_to(x + dx * r, y - r * 0.9); ctx.curve_to(x + dx * r * 1.4, y, x + dx * r * 1.4, y, x + dx * r * 0.4, y + r * 0.9); ctx.set_line_width(3); ctx.set_source_rgba(*hexc('#b575c9')); ctx.stroke()
        ctx.move_to(x - 8, y - r * 0.9); ctx.line_to(x, y - r * 1.4); ctx.line_to(x + 8, y - r * 0.9); ctx.close_path(); ctx.set_source_rgba(*hexc('#8fbf6a')); ctx.fill()
    else:
        for i in range(6):
            ctx.rectangle(x - r + i * (r / 3) + cut * (i - 2.5) * 5, y - r * 0.7 + abs(i - 2.5) * 3, r / 3 - 3, r * 1.4 - abs(i - 2.5) * 6); ctx.set_source_rgba(*hexc('#e9c9f2')); ctx.fill()

def cuchillo(ctx, hx, hy):
    ctx.move_to(hx, hy - 4); ctx.line_to(hx - 105, hy + 52); ctx.line_to(hx - 102, hy + 66); ctx.line_to(hx - 6, hy + 14); ctx.close_path(); ctx.set_source_rgba(*hexc('#dfe3ec')); ctx.fill()
    limb(ctx, [(hx, hy), (hx + 34, hy - 8)], 14, '#3b2b3a')

def head(kind, x, y=FLOOR): return x, y + KINDS[kind]['hc']

def gafas(ctx, hx_, hy_, hr=56):
    ex = 22 * hr / 60; ey = hy_ - 4
    for sx in (-1, 1): limb(ctx, [(hx_ + sx * (ex + 18), ey), (hx_ + sx * (hr + 2), ey + 4)], 8, '#ff8a3d')
    for sx in (-1, 1):
        circle(ctx, hx_ + sx * ex, ey, 21, hexc('#bfe9ff', 0.55)); ctx.arc(hx_ + sx * ex, ey, 21, 0, 2 * math.pi); ctx.set_line_width(7); ctx.set_source_rgba(*hexc('#ff8a3d')); ctx.stroke()
    limb(ctx, [(hx_ - ex + 20, ey), (hx_ + ex - 20, ey)], 6, '#ff8a3d')

def lagrimas(ctx, hx_, hy_, t, k=1.0):
    if k <= 0: return
    for sx in (-1, 1):
        for j in range(9):
            ph = (t * 2.0 + j / 9 + (0.05 if sx > 0 else 0)) % 1.0
            x = hx_ + sx * (22 + ph * 105); y = hy_ - 4 + (-110 * ph + 330 * ph * ph)
            circle(ctx, x, y, 11 * (1 - 0.4 * ph) * k, hexc('#8fd8ff', 0.95 * (1 - ph * 0.5)))

def trozos(ctx, x, y, t, k=1.0):
    for i in range(7):
        ph = (t * 1.6 + i / 7) % 1.0
        circle(ctx, x + (i - 3) * 38 * ph, y - 330 * ph * (1 - ph) * 2.2, 9, hexc('#e9c9f2', 1 - ph * 0.5))

def sarten(ctx, x, y, t, steam=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); circle(ctx, 0, 0, 95, hexc('#3d3a47')); circle(ctx, 0, -4, 80, hexc('#2a2832')); ctx.restore()
    limb(ctx, [(95, y * 0 - 4), (190, -16)], 14, '#3b2b3a') if False else None
    ctx.move_to(x + 90, y - 6); ctx.line_to(x + 200, y - 22); ctx.set_line_width(14); ctx.set_source_rgba(*hexc('#3b2b3a')); ctx.stroke()
    for i in range(5): circle(ctx, x - 40 + i * 20, y - 8 + math.sin(t * 9 + i) * 4, 8, hexc('#e9c9f2'))
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0; circle(ctx, x - 30 + i * 30 + math.sin(ph * 6 + i) * 14, y - 40 - ph * 220, 14 + ph * 22, hexc('#ffffff', 0.55 * (1 - ph) * steam))

def novato(ctx, t):
    ctx.save()
    punch = (1 - seg(t, 0, 0.4)) * 0.45; ob = (-80, -252)
    if t < 5.0:        # GANCHO: llora a chorros mientras corta
        sh = math.sin(t * 70) * 10 * clamp(1 - t / 0.5)
        camera(ctx, 2.0 + punch * 0.6 + 0.1 * seg(t, 0, 5), 540 + sh, 1560); cocina(ctx, t)
        up = abs(math.sin(t * 9)); hy0 = -255 - 45 * up
        hs = person(ctx, dict(kind='hombre', x=NX, face='strain', sweat=t * 0.5, shake=math.sin(t * 36) * 3, hL=(-140, -240), hR=(18, hy0), rel=False))
        hx_, hy_ = head('hombre', NX)
        mostrador(ctx); tabla(ctx, NX - 80); cebolla(ctx, NX + ob[0], FLOOR + ob[1], 1.0 if t > 2.5 else 0, 38); cuchillo(ctx, hs[1][0], hs[1][1])
        lagrimas(ctx, hx_, hy_, t); trozos(ctx, NX + ob[0], FLOOR + ob[1], t)
    elif t < 10.0:     # ciego: suelta el cuchillo, se tapa los ojos y tantea
        lt = t - 5.0
        camera(ctx, 1.9, 540, 1560); cocina(ctx, t)
        x = NX + math.sin(lt * 1.3) * 70
        person(ctx, dict(kind='hombre', x=x, walk=t * 6, face='strain', sweat=t * 0.5, shake=math.sin(t * 30) * 2, look=math.sin(lt * 2), hL=(-26, -365), hR=(26, -365), rel=False))
        hx_, hy_ = head('hombre', x)
        mostrador(ctx); tabla(ctx, NX - 80)
        fall = seg(lt, 0.8, 2.2)
        if fall < 1: cebolla(ctx, NX - 80 + lt * 20, FLOOR + ob[1] + fall * 400, 0, 38)
        lagrimas(ctx, hx_, hy_, t, 1.0)
    elif t < 15.0:     # derrotado, ve la solución a su derecha y se pone las gafas
        lt = t - 5.0 - 5.0
        camera(ctx, lerp(1.8, 2.05, seg(lt, 0, 5)), 540, 1560); cocina(ctx, t)
        see = lt > 1.6; hold = lt > 2.4; on = seg(lt, 3.4, 4.2)
        face = 'sad' if not see else ('wow' if lt < 3.4 else 'happy')
        gx = (NX + 50, FLOOR - 420) ; ghx, ghy = head('hombre', NX)
        hr_ = (60, -330) if not hold else (lerp(60, 0, on), lerp(-330, -380, on))
        person(ctx, dict(kind='hombre', x=NX, crouch=0.6 if not see else 0.0, y=FLOOR + (15 if not see else 0), face=face, tear=lt * 0.9 if not see else 0, look=1 if see and lt < 3.4 else 0,
                         hL=(-60, -120) if not see else (-60, -250), hR=hr_ if see else (60, -120), rel=False))
        mostrador(ctx); tabla(ctx, NX - 80); cebolla(ctx, NX - 80, FLOOR + ob[1], 0, 38)
        if hold and on < 1:
            gx0 = NX + hr_[0]; gy0 = FLOOR + hr_[1]; ctx.save(); ctx.translate(gx0 - ghx * 0 - (gx0 - ghx) * on, gy0 - (gy0 - ghy) * on); gafas(ctx, 0, 0, 56); ctx.restore()
        if on >= 1: gafas(ctx, ghx, ghy, 56)
        if 1.6 < lt < 2.4:
            k = seg(lt, 1.6, 1.8) * (1 - seg(lt, 2.2, 2.4)); circle(ctx, NX + 120, FLOOR - 560, 36 * k, hexc('#ffe36b'))
            for i in range(8): a = i * math.pi / 4; limb(ctx, [(NX + 120 + math.cos(a) * 50 * k, FLOOR - 560 + math.sin(a) * 50 * k), (NX + 120 + math.cos(a) * 70 * k, FLOOR - 560 + math.sin(a) * 70 * k)], 6, '#ffe36b')
    else:              # BUCLE: encuadre del fotograma 0, ahora con gafas y sin una lágrima
        lt = t - 15.0
        camera(ctx, lerp(1.9, 2.27, seg(lt, 3.0, 5.0)), 540, 1560); cocina(ctx, t)
        up = abs(math.sin(lt * 9)) if lt < 3.0 else 0; hy0 = -255 - 45 * up
        hs = person(ctx, dict(kind='hombre', x=NX, face='happy', blink=blinkat(t), look=0.2, hL=(-140, -240), hR=(18, hy0), rel=False))
        hx_, hy_ = head('hombre', NX); gafas(ctx, hx_, hy_, 55)
        mostrador(ctx); tabla(ctx, NX - 80); cebolla(ctx, NX + ob[0], FLOOR + ob[1], 1.0 if lt > 1.0 else 0, 38); cuchillo(ctx, hs[1][0], hs[1][1])
        if lt > 3.2:
            for i in range(4):
                q = ((lt - 3.2) * 0.6 + i / 4) % 1.0; heart(ctx, NX - 60 + i * 55, FLOOR - 560 - q * 250, 20, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    camera(ctx, 1.85 + 0.15 * (1 - seg(t, 0, 0.4)), 565, 1560); cocina(ctx, t)
    ob = (-80, -252); hx_, hy_ = head('mujer', PX)
    if t < 5.0:        # corta con gafas de bucear, sin una lágrima
        up = abs(math.sin(t * 7)) if t < 3.0 else 0; hy0 = -255 - 45 * up
        pan = t > 3.4
        hs = person(ctx, dict(kind='mujer', x=PX, face='smile', blink=blinkat(t), look=0.2, hL=(-140, -240) if not pan else (130, -235), hR=(18, hy0) if t < 3.2 else (110 + math.sin(t * 8) * 20, -250), rel=False))
        gafas(ctx, hx_, hy_, 56)
        mostrador(ctx); tabla(ctx, PX - 80)
        if not pan: cebolla(ctx, PX + ob[0], FLOOR + ob[1], 1.0 if t > 1.6 else 0, 38); cuchillo(ctx, hs[1][0], hs[1][1])
        else:
            sarten(ctx, PX + 150, TOP - 4, t)
    elif t < 15.0:     # sofríe y anima al novato
        lt = t - 5.0
        wave = math.sin(lt * 7) * 25 * (lt > 5.0)
        hs = person(ctx, dict(kind='mujer', x=PX + 20 * math.sin(lt * 0.9), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.3, thumb=lt > 6.5,
                              hL=(130, -235), hR=(110 + math.sin(lt * 8) * 24, -250) if lt < 5.0 else (100, -330 - wave), rel=False))
        gafas(ctx, hx_ + 20 * math.sin(lt * 0.9), hy_, 56)
        mostrador(ctx); sarten(ctx, PX + 150 + 20 * math.sin(lt * 0.9), TOP - 4, t, 1.0)
    else:
        lt = t - 15.0
        hs = person(ctx, dict(kind='mujer', x=PX, face='happy', blink=blinkat(t), look=0.5, thumb=lt > 0.4, hL=(130, -235), hR=(100, -300 - abs(math.sin(lt * 9)) * 24), rel=False))
        gafas(ctx, hx_, hy_, 56)
        mostrador(ctx); sarten(ctx, PX + 150, TOP - 4, t, 0.7)
        if lt > 3.2:
            for i in range(6):
                q = ((lt - 3.2) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 330, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=114, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .26), ('pop', 0.9, .13), ('pop', 1.7, .13), ('pop', 2.5, .13), ('swoosh', 4.9, .15), ('thud', 6.6, .2),
                     ('pop', 11.7, .18), ('chime', 12.6, .15), ('pop', 13.6, .2), ('sparkle', 13.7, .14), ('chime', 16.4, .2), ('sparkle', 18.0, .14)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.0, 6.5, 8.6, 12.0, 14.0, 15.8, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
