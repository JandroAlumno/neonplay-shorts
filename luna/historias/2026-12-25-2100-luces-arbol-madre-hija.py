"""25 dic 21:00 · EMOCIONAL. Gancho: problema instantáneo, LAS LUCES DEL ÁRBOL NO ENCIENDEN (chispa en el enchufe, la niña llora y la madre suda en el fotograma 0).
La madre lo prueba todo; la niña trae la estrella de papel de plata que hizo en el cole y la pone en la punta: brilla sola. Último plano = encuadre del fotograma 0, resuelto."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
MX, HX, TX = 430, 655, 775      # madre, hija, árbol
TH = 400                        # altura del árbol

def arbol(ctx, t, lit=0.0, star=0.0, dead_blink=0.0):
    ctx.save(); ctx.translate(TX, FLOOR)
    ctx.rectangle(-18, -30, 36, 40); ctx.set_source_rgba(*hexc('#6b3a22')); ctx.fill()
    for k, (w, y) in enumerate(((150, -30), (120, -150), (90, -260))):
        ctx.move_to(-w, y); ctx.line_to(w, y); ctx.line_to(0, y - 190); ctx.close_path(); ctx.set_source_rgba(*hexc('#2f9e5b')); ctx.fill()
    for i, (bx, by) in enumerate(((-60, -70), (50, -100), (-30, -170), (60, -200), (-20, -250), (25, -290), (-90, -60), (90, -70))):
        on = dead_blink > 0 and (math.sin(t * 30 + i * 2) > 0.8)
        circle(ctx, bx, by, 13, hexc('#ffe36b') if (on or lit > 0) else hexc('#7d8793'))
    if star > 0:
        ctx.save(); ctx.translate(0, -TH + 8); ctx.scale(star, star)
        circle(ctx, 0, 0, 90 * star, hexc('#fff3b0', 0.35)); circle(ctx, 0, 0, 55 * star, hexc('#fff3b0', 0.5))
        ctx.restore(); estrella(ctx, 0, -TH + 8, 44 * star, t)
    ctx.restore()

def estrella(ctx, x, y, r, t=0.0):
    """Estrella de papel de plata (hecha por la niña)."""
    ctx.save(); ctx.translate(x, y)
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(math.cos(a) * rr, math.sin(a) * rr)
    ctx.close_path(); ctx.set_source_rgba(*hexc('#e9eef5')); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc('#b8c3d4')); ctx.stroke()
    circle(ctx, -r * 0.2, -r * 0.2, r * 0.18, hexc('#ffffff', 0.5 + 0.5 * math.sin(t * 6)))
    ctx.restore()

def chispa(ctx, x, y, t, k=1.0):
    if k <= 0: return
    for i in range(3):
        pts = [(x, y)]
        for j in range(1, 5): pts.append((x + math.sin(t * 40 + i * 3 + j * 2) * 18 * j + (i - 1) * 24, y - j * 22))
        limb(ctx, pts, 7, '#ffd84d')
    circle(ctx, x, y, 22 * k, hexc('#ffffff', 0.8))

def glow(ctx, k):
    if k <= 0: return
    g = cairo.RadialGradient(TX, FLOOR - TH, 20, TX, FLOOR - TH, 900)
    g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.55 * k); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    ctx.rectangle(-800, -800, W + 1600, H + 1600); ctx.set_source(g); ctx.fill()

def frame(ctx, t):
    ctx.save()
    if t < 4.4:        # GANCHO: las luces no encienden; la niña llora, la madre sudando con el enchufe
        sh = math.sin(t * 60) * 8 * clamp(1 - t / 0.5)
        camera(ctx, lerp(2.5, 2.2, seg(t, 0, 0.5)), 570 + sh, 1700); living(ctx, t)
        arbol(ctx, t, 0, 0, dead_blink=1.0)
        hs = person(ctx, dict(kind='madre', x=MX, crouch=0.1, face='strain' if t % 1.6 < 1.1 else 'wow', sweat=t, look=0.7, blink=False,
                              hL=(70, -190 + math.sin(t * 12) * 12), hR=(110, -170 - math.sin(t * 12) * 12), rel=False))
        person(ctx, dict(kind='hija', x=HX, s=1.2, face='sad', tear=t * 1.2, look=1, hL=(-90, -190), hR=(90, -190), rel=False))
        ph = hs[1]
        limb(ctx, [ph, (ph[0] - 40, ph[1] + 120 + math.sin(t * 8) * 12), (MX - 70, FLOOR - 40)], 9, '#2b2b33')
        ctx.rectangle(ph[0] - 22, ph[1] - 16, 44, 32); ctx.set_source_rgba(*hexc('#f4f6fb')); ctx.fill()
        chispa(ctx, ph[0] + 6, ph[1] - 20, t, 1.0 if (t % 1.1) < 0.45 else 0)
    elif t < 8.8:      # la hija corre a por algo; la madre derrotada
        lt = t - 4.4
        away = seg(lt, 0.2, 1.4); back = seg(lt, 2.8, 4.0)
        hx = lerp(HX, 150, away) if lt < 2.2 else lerp(150, HX - 20, back)
        camera(ctx, lerp(1.9, 1.7, seg(lt, 0, 4.4)), lerp(560, 470, 1 - abs(2 * seg(lt, 0, 4.4) - 1)) , 1600); living(ctx, t)
        arbol(ctx, t, 0, 0)
        person(ctx, dict(kind='madre', x=MX + 40, crouch=0.6, face='sad' if lt < 2.8 else 'wow', tear=lt, look=-1 if lt < 2.8 else 0.5, hL=(60, -80), hR=(90, -70), rel=False))
        moving = (0.2 < lt < 1.4) or (2.8 < lt < 4.0)
        hs = person(ctx, dict(kind='hija', x=hx, s=1.2, walk=t * 14 if moving else None, face='determined' if 1.4 < lt < 3.6 else 'sad', tear=0 if 1.4 < lt < 3.6 else lt, look=-1 if lt < 2.2 else 1,
                              hL=(-90, -150), hR=(60, -190) if lt > 2.0 else (90, -150), rel=False))
        if lt > 2.0: estrella(ctx, hs[1][0], hs[1][1] - 20, 38, t)
    elif t < 12.0:     # la madre la levanta: estrella en la punta y brilla
        lt = t - 8.8
        camera(ctx, lerp(1.7, 2.0, seg(lt, 0, 3.2)), 650, 1620); living(ctx, t)
        up = seg(lt, 0.3, 1.2); put = seg(lt, 1.4, 2.0)
        arbol(ctx, t, 0, put if lt > 1.8 else 0)
        glow(ctx, seg(lt, 1.8, 2.6))
        mx = 600
        person(ctx, dict(kind='madre', x=mx, face='determined' if lt < 1.8 else 'happy', look=1, blink=blinkat(t) if lt > 1.8 else False, tear=(lt - 2.0) if lt > 2.0 else 0, hL=(30, lerp(-160, -240, up)), hR=(70, lerp(-160, -230, up)), rel=False))
        hs = person(ctx, dict(kind='hija', x=mx + 60, y=lerp(FLOOR, FLOOR - 230, up), s=1.2, dangle=t * 3, face='determined' if lt < 1.8 else 'happy', look=1,
                              hL=(-67, -142), hR=(50, -125) if up > 0.9 else (60, -190), rel=False))
        if lt < 1.8: estrella(ctx, hs[1][0], hs[1][1] - 10, 38, t)
        if lt > 1.8:
            for i in range(8): star(ctx, TX + math.cos(i * 0.8 + t * 3) * 130 * seg(lt, 1.8, 2.4), FLOOR - TH + math.sin(i * 0.8 + t * 3) * 110 * seg(lt, 1.8, 2.4), 14 * (1 - seg(lt, 2.6, 3.2)), hexc('#ffd84d'))
    elif t < 15.4:     # abrazo bajo la estrella
        lt = t - 12.0
        camera(ctx, lerp(1.9, 2.3, seg(lt, 0, 3.4)), 600, 1650); living(ctx, t)
        arbol(ctx, t, 0, 1.0); glow(ctx, 1.0)
        met = seg(lt, 0.4, 1.2)
        person(ctx, dict(kind='madre', x=MX + 40, crouch=0.8 * met, face='happy', blink=blinkat(t), tear=lt, hL=(-95, -250), hR=(95, -250) if lt < 1.2 else (80, -170)))
        ny = lerp(FLOOR, FLOOR - 40, met); nx = lerp(MX + 160, MX + 120, met)
        person(ctx, dict(kind='hija', x=nx, y=ny, s=1.2, face='happy', hL=(-67, -142), hR=(-20, -170), rel=False))
        if lt > 1.2:
            for (dx, ph, r) in HEARTS:
                q = ((lt - 1.2) * 0.5 + ph) % 1.0
                heart(ctx, 560 + dx * 0.9, FLOOR - 250 - q * 480, r * 0.8, hexc('#ff4f7a', 0.9 * (1 - q) * seg(lt, 1.2, 1.7)))
    else:              # BUCLE: encuadre del fotograma 0, resuelto (luces apagadas pero la estrella brilla)
        lt = t - 15.4
        camera(ctx, lerp(2.2, 2.5, seg(lt, 0, 4.6)), 570, 1700); living(ctx, t)
        arbol(ctx, t, 0, 1.0); glow(ctx, 1.0)
        person(ctx, dict(kind='madre', x=MX, crouch=0.1, face='happy', blink=blinkat(t), tear=(lt * 0.5) if lt < 2 else 0, look=0.7, hL=(70, -190), hR=(110, -170), rel=False))
        person(ctx, dict(kind='hija', x=HX, s=1.2, face='happy', blink=blinkat(t), look=1, hL=(-90, -190), hR=(90, -190 - abs(math.sin(lt * 5)) * 20), rel=False))
        for i in range(4):
            q = (lt * 0.4 + i / 4) % 1.0
            heart(ctx, MX + i * 70 + math.sin(q * 6 + i) * 20, FLOOR - 700 - q * 220, 24, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (4.4, 8.8, 12.0, 15.4)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=8.8)
    s.song(mood='tender', chords='warm', bpm=76, t0=8.8, dur=3.2)
    s.song(mood='tender', chords='hope', bpm=88, t0=12.0)
    for n, at, g in (('thud', 0.05, .28), ('pop', 1.2, .15), ('pop', 2.3, .15), ('swoosh', 4.4, .18), ('step', 5.6, .15), ('chime', 6.6, .2),
                     ('swoosh', 9.5, .15), ('chime', 10.6, .25), ('sparkle', 10.7, .22), ('pop', 12.6, .2), ('chime', 13.3, .22), ('sparkle', 16.8, .18)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 1.5, 4.5, 6.5, 8.0, 10.0, 11.0, 13.0, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
