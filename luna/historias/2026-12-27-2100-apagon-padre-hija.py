"""27 dic 21:00 · EMOCIONAL. Gancho: problema instantáneo con SUSTO/LLANTO en la cara (se va la luz): cara enorme de la hija llorando en la penumbra con el padre en pánico a su lado en el fotograma 0.
El padre busca el móvil, la linterna le ilumina la cara desde abajo y la asusta más; entonces apunta a la pared y mueve un puntito de luz: la hija ríe, lo persigue, lo atrapa entre las manos y se lo guarda en el bolsillo del padre; vuelve la luz y se abrazan. Último plano = encuadre del fotograma 0, ahora con luz y feliz, mejilla con mejilla."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *
DUR = 20.0
HX, PDX = 490, 600         # hija y padre en el encuadre del fotograma 0
CAM = [1.0, 540.0, 1560.0]
NIGHT = (0.03, 0.04, 0.14)

def cam(ctx, z, cx, ys=720, hc=-246):
    """Cámara con la cabeza de la hija (s=1,2) en y=ys de la pantalla; guarda los parámetros para w2s."""
    fs = ys - z * hc; CAM[:] = [z, cx, fs]; camera(ctx, z, cx, fs)

def w2s(x, y):
    z, cx, fs = CAM; cy = FLOOR - (fs - 960) / z
    return 540 + z * (x - cx), 960 + z * (y - cy)

def oscuro(ctx, a, spot=None, r=330):
    if a <= 0: return
    if spot:
        g = cairo.RadialGradient(spot[0], spot[1], r * 0.25, spot[0], spot[1], r); g.set_extend(cairo.EXTEND_PAD)
        g.add_color_stop_rgba(0, *NIGHT, a * 0.12); g.add_color_stop_rgba(1, *NIGHT, a)
        ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    else:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*NIGHT, a); ctx.fill()

def luz(ctx, phone=None, dot=None, k=1.0):
    """Luces dibujadas encima de la oscuridad (en pantalla): móvil, haz y puntito en la pared."""
    z = CAM[0]
    if phone:
        px, py = w2s(*phone)
        if dot:
            dx, dy = w2s(*dot); ang = math.atan2(dy - py, dx - px); nx, ny = -math.sin(ang), math.cos(ang)
            ctx.move_to(px + nx * 8 * z, py + ny * 8 * z); ctx.line_to(dx + nx * 58 * z, dy + ny * 58 * z); ctx.line_to(dx - nx * 58 * z, dy - ny * 58 * z); ctx.line_to(px - nx * 8 * z, py - ny * 8 * z)
            ctx.close_path(); ctx.set_source_rgba(*hexc('#fff3b0', 0.2 * k)); ctx.fill()
        ctx.rectangle(px - 9 * z, py - 20 * z, 18 * z, 34 * z); ctx.set_source_rgba(*hexc('#1d1d26')); ctx.fill()
        circle(ctx, px, py - 20 * z, 8 * z, hexc('#fffbe0', k))
    if dot:
        dx, dy = w2s(*dot)
        for rr, al in ((88, 0.18), (62, 0.3), (40, 0.55), (24, 0.95)): circle(ctx, dx, dy, rr * z * k, hexc('#fff3b0', al * k))

def bombilla(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def frame(ctx, t):
    ctx.save(); a = 0.0; spot = None; phone = None; dot = None; warm = 0.0; kd = 1.0
    if t < 3.6:         # GANCHO: se va la luz; busca el móvil; la linterna le ilumina la cara desde abajo
        z = lerp(3.7, 2.3, seg(t, 0.5, 1.5)); sh = math.sin(t * 60) * 9 * clamp(1 - t / 0.5)
        cam(ctx, z, lerp(520, 585, seg(t, 0.5, 1.5)) + sh); living(ctx, t)
        a = (0.5 + 0.15 * math.sin(t * 45)) if t < 0.6 else 0.56
        pat = t < 1.9; up = seg(t, 1.9, 2.5); chin = seg(t, 2.5, 2.9)
        hR = (lerp(75, 70, up) if t < 2.5 else lerp(70, 20, chin), (-150 + math.cos(t * 13) * 20) if pat else lerp(-250, -300, chin))
        hs_p = person(ctx, dict(kind='padre', x=PDX, face='wow', sweat=t, look=0.0, shake=math.sin(t * 40) * 2, hL=(-75, -150 + math.sin(t * 14) * 20) if pat else (-85, -230), hR=hR, rel=False))
        scream = t > 3.0
        person(ctx, dict(kind='nieta', x=HX - (20 if scream else 0), s=1.2, face='wow' if scream else 'sad', tear=t * 1.3 + 0.2, shake=math.sin(t * 45) * (4 if scream else 2), hL=(60, -110), hR=(78, -120), rel=False))
        if t > 1.9: phone = (hs_p[1][0], hs_p[1][1] - 18)
        if t > 2.5: spot = w2s(PDX, FLOOR - 340)
        elif t > 1.9: spot = w2s(*phone);
    elif t < 7.6:       # el susto pasa: idea, apunta a la pared y aparece un puntito de luz
        lt = t - 3.6
        cam(ctx, lerp(2.3, 2.1, lt / 4.0), 575, lerp(720, 850, seg(lt, 1.0, 1.8))); living(ctx, t); a = 0.56
        scare = lt < 1.2; point = seg(lt, 1.8, 2.3)
        hR = (lerp(20, 95, point), lerp(-300, -340, point))
        hs_p = person(ctx, dict(kind='padre', x=PDX, face='wow' if scare else ('sad' if lt < 1.7 else ('wow' if lt < 2.4 else 'smile')), sweat=t if lt < 1.9 else 0, blink=blinkat(t) if lt > 2.4 else False,
                                look=-0.7 if lt > 2.3 else 0, hL=(-85, -230), hR=hR, rel=False))
        fh = 'wow' if scare else ('sad' if lt < 2.5 else ('wow' if lt < 3.2 else 'smile'))
        person(ctx, dict(kind='nieta', x=HX - 20 + 20 * seg(lt, 1.2, 2.0), s=1.2, face=fh, tear=t * 1.2 if lt < 3.2 else 0, shake=math.sin(t * 45) * 4 * (1 - seg(lt, 0.8, 1.2)), look=-0.8 if lt > 2.6 else 0, hL=(60, -110), hR=(78, -120), rel=False))
        bombilla(ctx, PDX - 10, FLOOR - 540, seg(lt, 1.5, 1.7) * (1 - seg(lt, 2.1, 2.3)))
        phone = (hs_p[1][0], hs_p[1][1] - 18)
        if scare: spot = w2s(PDX, FLOOR - 340)
        else:
            spot = w2s(*phone)
            if lt > 2.3: dot = (HX + 20 + math.sin(lt * 2.0) * 40, FLOOR - 540 + math.cos(lt * 2.4) * 25); kd = seg(lt, 2.3, 2.6)
    elif t < 12.0:      # persigue el puntito por la pared y salta para atraparlo
        lt = t - 7.6
        cam(ctx, 1.9, 530, 900); living(ctx, t); a = 0.56
        dot = (470 + 150 * math.sin(lt * 1.7 + 0.4), FLOOR - 560 + 70 * math.sin(lt * 2.3 + 1.0))
        jump = max(0.0, math.sin((lt - 3.4) * 3.6)) * 150 if 3.4 < lt < 3.4 + math.pi / 3.6 else 0.0
        hx = clamp(dot[0] - 30, 360, 560); moving = jump == 0
        hs_h = person(ctx, dict(kind='nieta', x=hx, s=1.2, y=FLOOR - jump, walk=t * 11 if moving else None, face='happy', blink=blinkat(t), look=0.5,
                                hL=(-88, -195 if jump else -150), hR=(88, -195 if jump else -150), rel=False))
        hs_p = person(ctx, dict(kind='padre', x=PDX + 60, face='happy', blink=blinkat(t, 2.4), look=-0.8, hL=(-85, -230), hR=(125 + math.sin(lt * 1.7) * 15, -335), rel=False))
        phone = (hs_p[1][0], hs_p[1][1] - 18); spot = w2s(*phone)
        if jump > 60: dot = (hs_h[0][0] + 10, hs_h[0][1] - 40)
    elif t < 15.6:      # la atrapa, se la guarda en el bolsillo del padre y vuelve la luz
        lt = t - 12.0
        cam(ctx, lerp(1.9, 2.2, seg(lt, 0, 3.6)), 600, lerp(900, 820, seg(lt, 2.0, 3.6))); living(ctx, t)
        a = 0.56 * (1 - seg(lt, 2.3, 2.6))
        run = seg(lt, 1.0, 2.0); hx = lerp(500, 585, run)
        hug = seg(lt, 2.7, 3.2)
        hs_h = person(ctx, dict(kind='nieta', x=lerp(hx, 585, hug), s=1.2, y=FLOOR - (abs(math.sin(lt * 8)) * 28 if 0.2 < lt < 1.0 else 0), lift=90 * hug, walk=t * 11 if 1.0 < lt < 2.0 else None,
                                face='happy', blink=blinkat(t), look=0.7, hL=(-10, -118), hR=(14, -120), rel=False) if hug < 1 else
                         dict(kind='nieta', x=585, s=1.2, lift=90, face='happy', hL=(40, -110), hR=(60, -120), rel=False))
        hs_p = person(ctx, dict(kind='padre', x=PDX + 60 if lt < 2.7 else PDX, face='happy', blink=blinkat(t, 2.4), look=-0.5, hL=(-85, -230), hR=(60, -330) if lt < 2.4 else (80, -200), rel=False))
        pocket = (PDX + 60 + 55, FLOOR - 150)
        if lt < 2.3:
            dpos = lerp(1, 0, 0)  # (placeholder, definido abajo)
            pos = (hs_h[0][0] + 4, hs_h[0][1] - 10) if lt < 1.0 else (lerp(hs_h[0][0] + 4, pocket[0], seg(lt, 1.6, 2.3)), lerp(hs_h[0][1] - 10, pocket[1], seg(lt, 1.6, 2.3)))
            dot = pos; kd = 0.4 * (1 - seg(lt, 2.0, 2.3)) + 0.2; spot = w2s(*pos) if a > 0 else None
        warm = 0.12 * seg(lt, 2.3, 3.0)
        if lt > 2.3:
            for i in range(5): star(ctx, 640 + math.cos(i * 1.26 + t * 3) * 170 * seg(lt, 2.3, 2.9), FLOOR - 450 + math.sin(i * 1.26 + t * 3) * 120 * seg(lt, 2.3, 2.9), 15 * (1 - seg(lt, 3.0, 3.6)), hexc('#ffd84d'))
    else:               # BUCLE: encuadre del fotograma 0, ahora con luz y felices
        lt = t - 15.6
        cam(ctx, lerp(2.2, 3.7, seg(lt, 0, 1.0)) - 0.3 * seg(lt, 2.0, 4.4), lerp(600, 540, seg(lt, 0, 1.0))); living(ctx, t); warm = 0.1
        person(ctx, dict(kind='padre', x=PDX, face='happy', blink=blinkat(t), look=0.3, hL=(-85, -200), hR=(80, -200), rel=False))
        person(ctx, dict(kind='nieta', x=HX + 20, s=1.2, lift=0, face='happy', blink=blinkat(t, 2.3), look=0.2, hL=(60, -110), hR=(78, -120), rel=False))
        if lt > 0.9:
            for i in range(5):
                k = (lt * 0.45 + i / 5) % 1.0; heart(ctx, HX - 120 + i * 85 + math.sin(k * 6 + i) * 16, FLOOR - 620 - k * 280, 22, hexc('#ff4f7a', 1 - k))
    ctx.restore()
    oscuro(ctx, a, spot); luz(ctx, phone, dot, kd)
    if warm > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 0.8, 0.4, warm); ctx.fill()
    flash(ctx, t, (3.6, 7.6, 12.0, 15.6)); vignette(ctx)

def audio(path):
    s = Synth(DUR)
    s.song(mood='calm', chords='warm', bpm=66, t0=0, dur=7.6)
    s.song(mood='playful', chords='pop', bpm=104, t0=7.6, dur=4.4)
    s.song(mood='tender', chords='warm', bpm=80, t0=12.0, dur=3.6)
    s.song(mood='tender', chords='hope', bpm=90, t0=15.6)
    for n, at, g in (('thud', 0.05, .28), ('swoosh', 0.3, .12), ('pop', 1.9, .12), ('chime', 2.2, .12), ('thud', 3.1, .22), ('pop', 5.4, .18), ('sparkle', 5.9, .14),
                     ('pop', 8.6, .1), ('pop', 9.9, .1), ('thud', 11.2, .18), ('pop', 12.6, .15), ('sparkle', 12.8, .15), ('chime', 14.3, .22), ('sparkle', 14.6, .16),
                     ('chime', 16.2, .2), ('sparkle', 18.0, .14)):
        s.sfx(n, at, g)
    s.save(path)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        render(frame, out, DUR, stills=[0.0, 0.7, 2.2, 3.2, 5.0, 6.4, 9.0, 11.4, 12.9, 14.0, 14.9, 17.0, 19.8])
    elif len(sys.argv) > 2 and sys.argv[2] == 'sheet':
        contact_sheet(frame, DUR, out, n=12)
    else:
        audio(out + '.wav'); render(frame, out, DUR, wav=out + '.wav')
