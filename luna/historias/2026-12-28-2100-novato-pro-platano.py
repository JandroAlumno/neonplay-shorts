"""28 dic 21:00 · NOVATO vs PRO: pelar un plátano. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con sudor, el plátano hecho puré entre sus manos).
La pro lo pellizca por el extremo y lo abre en tiras; el novato lo aplasta, lo tira, la ve, copia el truco y el último plano repite su encuadre inicial con el plátano pelado y feliz."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
NX, PX = 545, 520
YEL, YEL2, CREAM = '#ffd84d', '#c99a1a', '#fff1b8'

def banana(ctx, x, y, rot=0.0, peel=0.0, bite=0.0):
    """Plátano (centro x,y). peel 0-1: abre tres tiras desde el extremo izquierdo y deja ver la pulpa."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    def body(col, lw, grow=0.0):
        ctx.move_to(-78, -14); ctx.curve_to(-50, 38 + grow, 50, 38 + grow, 82, -34)
        ctx.curve_to(52, 6 - grow, -50, 8 - grow, -78, -14); ctx.close_path()
        ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_line_width(lw); ctx.set_source_rgba(*hexc(YEL2)); ctx.stroke()
    if peel > 0:
        body(CREAM, 6, 3 * peel)
        for i, a in enumerate((-0.5, 0.15, 0.8)):
            ang = a + 0.3 * peel; ln = 74 * peel
            limb(ctx, [(-70, -12), (-70 - math.sin(ang) * ln * 0.5, -12 + math.cos(ang) * ln * 0.4), (-70 - math.sin(ang) * ln * 0.9, -12 + math.cos(ang) * ln)], 16, YEL)
    else:
        body(YEL, 7); circle(ctx, 82, -34, 9, hexc('#6b4b1a')); circle(ctx, -78, -14, 7, hexc('#6b4b1a'))
    ctx.restore()

def puree(ctx, x, y, r, t, k=1.0):
    """Plátano aplastado: pulpa con trozos de piel."""
    pts = []
    for i in range(36):
        a = i / 36 * 2 * math.pi; rr = r * (1 + 0.2 * math.sin(4 * a + t * 8 * k) + 0.1 * math.sin(7 * a - t * 6 * k))
        pts.append((x + math.cos(a) * rr * 1.15, y + math.sin(a) * rr * 0.8))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*hexc(CREAM)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(YEL2)); ctx.stroke()
    for j in range(3):
        a0 = j * 2.3 + t * 0.7 * k; limb(ctx, [(x + math.cos(a0) * r * 0.9, y + math.sin(a0) * r * 0.6), (x + math.cos(a0) * r * 1.35, y + math.sin(a0) * r * 0.95 + 18)], 14, YEL)

def hace_idea(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    if t < 5.0:        # GANCHO: aprieta el plátano y se le hace puré entre las manos; sudor y trocitos volando
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        fl = math.sin(t * 13) * 14
        hs = person(ctx, dict(kind='hombre', x=NX, walk=t * 7, face='strain', sweat=t * 0.6, shake=math.sin(t * 38) * 3, hL=(-52, -255 + fl), hR=(52, -255 - fl), rel=False))
        mx, my = (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2
        puree(ctx, mx, my, 56 + 6 * math.sin(t * 20), t)
        for i in range(6):
            q = ((t * 1.6) + i / 6) % 1.0; circle(ctx, mx + math.cos(i * 1.1) * 120 * q, my + math.sin(i * 1.1) * 80 * q + 160 * q * q, 8 * (1 - q) + 3, hexc(CREAM, 1 - q))
    elif t < 10.0:     # lo tira al suelo y se sienta derrotado; un plátano nuevo asoma junto a él
        lt = t - 5.0
        cam(2.0, 760, 540); living(ctx, t)
        toss = seg(lt, 0.8, 1.4); sad = lt > 1.4
        hs = person(ctx, dict(kind='hombre', x=NX, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                              shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-52, -255), hR=(60, -120) if sad else (52, -255), rel=False))
        if toss < 1.0 and lt < 1.4:
            puree(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2, 50, t, 1.0)
        else:
            puree(ctx, lerp(NX, NX - 120, toss), FLOOR - 28 - abs(math.sin(lt * 6)) * 22 * (1 - seg(lt, 1.4, 2.4)), 48, t, 0.0)
        if lt > 1.4: banana(ctx, NX + 150, FLOOR - 30, rot=-0.2)
    elif t < 15.0:     # mira a la pro, idea, coge el plátano y lo pela con el truco
        lt = t - 10.0
        cam(lerp(1.9, 2.15, seg(lt, 0, 5)), 760, 540); living(ctx, t)
        up = seg(lt, 1.6, 2.4); pe = seg(lt, 2.8, 4.4)
        see = lt > 0.8
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if pe < 1 else 'happy'))
        hs = person(ctx, dict(kind='hombre', x=NX, crouch=0.55 * (1 - up), y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                              hL=(-45 if up > 0.6 else -60, lerp(-120, -255, up)), hR=(45 if up > 0.6 else 60, lerp(-120, -255, up)), rel=False))
        hace_idea(ctx, NX + 40, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        if up > 0.6: banana(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 - 8, rot=-0.1, peel=pe)
        else: banana(ctx, NX + 150, FLOOR - 30, rot=-0.2)
    else:              # BUCLE: encuadre del fotograma 0, ahora con el plátano pelado y feliz
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 5.0), 760, 540); living(ctx, t)
        hs = person(ctx, dict(kind='hombre', x=NX, face='happy', blink=blinkat(t), look=0.2, hL=(-52, -255), hR=(52, -255), rel=False))
        banana(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 - 8, rot=-0.1, peel=1.0)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.2 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, 540, 800 + z * 350); living(ctx, t)
    if t < 5.0:        # pellizca el extremo y abre en tiras
        pe = seg(t, 1.6, 3.6)
        hs = person(ctx, dict(kind='mujer', x=PX, face='smile' if pe < 1 else 'happy', blink=blinkat(t), look=0.0, hL=(-48, -255), hR=(48, -255 + math.sin(t * 6) * 4 * (pe < 0.1)), rel=False))
        banana(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 - 8, rot=-0.1, peel=pe)
        if t > 3.6:
            for i in range(5): star(ctx, PX + math.cos(i * 1.26 + t * 3) * 130 * seg(t, 3.6, 4.0), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 100 * seg(t, 3.6, 4.0), 14, hexc('#ffd84d'))
    elif t < 15.0:     # le da un bocado y anima con el pulgar
        lt = t - 5.0
        hs = person(ctx, dict(kind='mujer', x=PX + 15 * math.sin(lt * 0.9), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.2, thumb=lt > 1.0,
                              hL=(-85, -235 + math.sin(lt * 4) * 6), hR=(100, -330 - (abs(math.sin(lt * 8)) * 22 if lt > 5.0 else 0)), rel=False))
        banana(ctx, hs[0][0] + 20, hs[0][1] - 4, rot=-0.15, peel=1.0)
    else:
        lt = t - 15.0
        hs = person(ctx, dict(kind='mujer', x=PX, face='happy', blink=blinkat(t), look=0.4, thumb=True, hL=(-85, -235), hR=(100, -330 - abs(math.sin(lt * 9)) * 22), rel=False))
        banana(ctx, hs[0][0] + 20, hs[0][1] - 4, rot=-0.15, peel=1.0)
        if lt > 3.0:
            for i in range(6):
                q = ((lt - 3.0) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=9)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    for n, at, g in (('thud', 0.05, .24), ('pop', 1.4, .1), ('pop', 2.6, .12), ('pop', 3.4, .1), ('sparkle', 3.8, .14), ('thud', 6.4, .2), ('pop', 11.0, .18),
                     ('chime', 12.4, .15), ('pop', 12.9, .14), ('pop', 13.5, .14), ('pop', 14.1, .14), ('sparkle', 14.6, .15), ('chime', 16.4, .2), ('sparkle', 18.0, .14)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[float(x) for x in sys.argv[3:]])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=24, cols=6)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
