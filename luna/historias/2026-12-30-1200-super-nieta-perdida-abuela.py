"""30 dic 12:00 · EMOCIONAL narrada: «Perdí a mi nieta en el súper». 17 s. Fotograma 0 = primer plano de la abuela en PÁNICO (ojos y boca abiertos, sudor, manos en las mejillas),
al borde un carrito con el asiento infantil vacío. Busca en el congelador y en su bolso; la nieta llega corriendo con un osito «para ti»; abrazo. Último plano = encuadre del
fotograma 0, ahora aliviada, con la nieta en brazos. Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2026-12-30-1200-super-nieta-perdida-abuela.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 17.0
NAME = '2026-12-30-1200-super-nieta-perdida-abuela'
INKC = '#3a2630'
SA = 1.5; AX = 540; HCA = -338 * SA
LINES = [
    (1.15, 3.05, 'ABUELA', 'Perdí a mi nieta en el súper.', 'primer plano de la abuela en pánico, sudando, manos en las mejillas; el carrito vacío al borde', 'seca, asustada pero sin gritar'),
    (3.55, 5.35, 'ABUELA', 'Miré en el congelador.', 'se asoma al congelador abierto, sale vaho frío', 'seca, rápida'),
    (5.85, 7.45, 'ABUELA', 'Y hasta en mi bolso.', 'abre su bolso y mira dentro con cara de agobio', 'pícara, un poco absurda'),
    (8.95, 10.35, 'NIETA', '¡Abuela, para ti!', 'la nieta llega corriendo con un osito en la mano y se lo ofrece', 'alegre, de niña pequeña'),
    (11.40, 13.00, 'ABUELA', 'Casi me da algo.', 'la abuela se agacha, la abraza y le caen lágrimas de alivio', 'seca, con la voz algo temblona'),
    (14.00, 15.60, 'ABUELA', 'Ya no la suelto.', 'primer plano final (encuadre del fotograma 0): aliviada, con la nieta en brazos', 'tierna pero seca, sonriendo'),
]

def rr(ctx, x, y, w, h, r, col, lw=0):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve() if lw else ctx.fill()
    if lw: ctx.set_line_width(lw); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()

COLS = ['#ff6b6b', '#ffd84d', '#4ab5ff', '#7bd88f', '#ff9ad5', '#ffa24d']
def market(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR); g.add_color_stop_rgba(0, *hexc('#f4f0e6')); g.add_color_stop_rgba(1, *hexc('#e3dccb'))
    ctx.rectangle(-900, -800, W + 1800, FLOOR + 800); ctx.set_source(g); ctx.fill()
    for i in range(-3, 9):  # luces del techo
        rr(ctx, i * 260 - 40, 120, 180, 22, 8, '#ffffff')
    for sx in range(-700, 1500, 430):  # estanterías del fondo
        rr(ctx, sx, 420, 380, 780, 14, '#c9d3e0', 5)
        for row in range(4):
            y = 470 + row * 180; rr(ctx, sx + 10, y + 150, 360, 12, 4, '#8fa0b5')
            for k in range(6):
                c = COLS[(k * 2 + row * 3 + sx // 430) % 6]; h = 90 + ((k * 37 + row * 11) % 40)
                rr(ctx, sx + 22 + k * 58, y + 150 - h, 48, h, 8, c, 3)
    ctx.rectangle(-900, FLOOR - 40, W + 1800, 600); ctx.set_source_rgba(*hexc('#d9d2c0')); ctx.fill()
    for i in range(-8, 24):
        limb(ctx, [(i * 160, FLOOR - 40), (i * 160 - 80, FLOOR + 400)], 3, '#c4bca6')
    limb(ctx, [(-900, FLOOR - 40), (1900, FLOOR - 40)], 6, '#b9b19b')

def carrito(ctx, x):
    rr(ctx, x - 20, FLOOR - 300, 140, 12, 6, '#8a94a5', 3); limb(ctx, [(x + 120, FLOOR - 294), (x + 160, FLOOR - 400)], 10, '#8a94a5')
    for i in range(4): limb(ctx, [(x + i * 32, FLOOR - 290), (x + 4 + i * 32, FLOOR - 190)], 4, '#8a94a5')
    rr(ctx, x - 20, FLOOR - 200, 150, 100, 16, '#b9c2cc', 4)
    for wx in (x + 10, x + 110): circle(ctx, wx, FLOOR - 70, 22, hexc('#3a2630')); circle(ctx, wx, FLOOR - 70, 9, hexc('#b9c2cc'))
    rr(ctx, x + 2, FLOOR - 370, 76, 60, 10, '#ff6b6b', 4)  # asiento infantil vacío

def congelador(ctx, x, t, open_k):
    rr(ctx, x - 160, FLOOR - 300, 320, 300, 18, '#eaf6ff', 5)
    rr(ctx, x - 140, FLOOR - 288, 280, 70 + 150 * open_k, 12, '#9ed8ff', 4)
    if open_k > 0.2:
        for i in range(6):
            q = ((t * 0.7) + i / 6) % 1.0; circle(ctx, x - 100 + i * 40 + math.sin(q * 6 + i) * 14, FLOOR - 300 - q * 120, 30 + q * 20, (1, 1, 1, 0.5 * (1 - q)))
        for k in range(4): rr(ctx, x - 120 + k * 62, FLOOR - 250, 48, 62, 8, COLS[k], 3)

def osito(ctx, x, y, r=34, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for sx in (-1, 1): circle(ctx, sx * r * 0.7, -r * 0.8, r * 0.38, hexc('#b8793a'))
    circle(ctx, 0, 0, r, hexc('#c98a46')); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    circle(ctx, 0, r * 0.28, r * 0.4, hexc('#f1c98f'))
    for sx in (-1, 1): circle(ctx, sx * r * 0.34, -r * 0.2, 4.5, hexc(INKC))
    circle(ctx, 0, r * 0.14, 5, hexc(INKC)); ctx.restore()

def bolso(ctx, x, y, k):
    rr(ctx, x - 55, y - 10, 110, 80, 18, '#e8455f', 4)
    ctx.move_to(x - 40, y - 8); ctx.curve_to(x - 40, y - 70, x + 40, y - 70, x + 40, y - 8); ctx.set_line_width(8); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    rr(ctx, x - 55, y - 10, 110, 12 + 10 * k, 6, '#a82a40', 3)

def cam(ctx, z, cx, ys=720, hc=HCA):
    camera(ctx, z, cx, ys - z * hc)

def abuela(ctx, t, **kw):
    P = dict(kind='abuela', x=AX, s=SA, rel=False); P.update(kw)
    return person(ctx, P)

def f0(ctx, t, ok):
    """Encuadre del fotograma 0 / bucle."""
    carrito(ctx, 625)
    if not ok:
        hs = abuela(ctx, t, face='wow', sweat=t * 0.8, shake=math.sin(t * 40) * 2, hL=(-62, -296), hR=(62, -296))
    else:
        abuela(ctx, t, face='happy', blink=blinkat(t, 2.6, 0.5), hL=(-70, -250), hR=(70, -250))
        osito_x = AX + 150
        pn = dict(kind='nieta', x=AX + 125, s=1.0, y=FLOOR, lift=235, dangle=t * 4, face='happy', blink=blinkat(t, 2.3), look=-0.5, hL=(-30, -240), hR=(34, -240), rel=False)
        hn = person(ctx, pn)
        osito(ctx, hn[1][0] + 6, hn[1][1] - 22, 22, 0.3)
        for i in range(5):
            q = ((t - 14.8) * 0.5 + i / 5) % 1.0; heart(ctx, AX - 130 + i * 55, FLOOR - 880 - q * 220, 14, hexc('#ff4f7a', 1 - q))

def frame(ctx, t):
    ctx.save()
    if t < 3.4:
        z = lerp(3.2, 2.5, seg(t, 0.8, 3.4)); ys = lerp(540, 620, seg(t, 0.8, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.45)
        cam(ctx, z, AX + sh, ys); market(ctx, t); f0(ctx, t, False)
    elif t < 5.6:  # congelador
        lt = t - 3.4; ap = seg(lt, 0.2, 0.9)
        cam(ctx, 1.7, 700, 800); market(ctx, t)
        congelador(ctx, 900, t, seg(lt, 0.0, 0.4))
        abuela(ctx, t, x=lerp(AX, 690, ap), crouch=0.25 * ap, face='wow' if lt < 1.6 else 'strain', sweat=t * 0.8, look=1, walk=(t * 8 if 0.2 < lt < 0.9 else None),
               hL=(-60, -190), hR=(lerp(60, 110, ap), lerp(-250, -190, ap)))
    elif t < 8.4:  # bolso
        lt = t - 5.6; back = seg(lt, 0.0, 0.5)
        cam(ctx, 1.9, 600, 780); market(ctx, t)
        hs = abuela(ctx, t, x=lerp(690, 560, back), crouch=0.0, face='strain', sweat=t * 0.8, look=0.0, walk=(t * 8 if lt < 0.5 else None), blink=blinkat(t, 1.9),
                    hL=(-66, -210), hR=(70, -200 + math.sin(lt * 8) * 8))
        bolso(ctx, hs[1][0] + 10, hs[1][1] + 20, seg(lt, 0.6, 1.0))
        if lt > 1.4:
            for i in range(3): star(ctx, hs[1][0] + math.cos(i * 2.1 + t * 4) * 50, hs[1][1] - 60 + math.sin(i * 2.1 + t * 4) * 20, 10, hexc('#ffd84d', 0.8))
    elif t < 11.3:  # la nieta llega corriendo con un osito
        lt = t - 8.4; nx = lerp(1260, 700, ease(lt / 2.0)) if lt < 2.0 else 700
        cam(ctx, 1.6, 760, 800); market(ctx, t)
        run = lt < 2.0
        see = seg(lt, 0.25, 0.55)
        abuela(ctx, t, x=560, face='happy' if lt > 0.6 else 'wow', look=1, blink=blinkat(t, 2.4, 0.5) if lt > 0.8 else False, tear=(lt * 1.2 if lt > 0.8 else 0),
               hL=(-70, lerp(-230, -300, see)), hR=(70, lerp(-230, -300, see)))
        hn = person(ctx, dict(kind='nieta', x=nx, s=1.5, walk=(t * 11 if run else None), face='happy', blink=blinkat(t, 2.3), look=-1, hL=(-40, -140), hR=(46, -190 if run else -200), rel=False))
        osito(ctx, hn[1][0] + 8, hn[1][1] - 28, 30, math.sin(t * 11) * 0.2)
        if lt > 2.0 and lt < 2.5:
            for i in range(5): star(ctx, nx + math.cos(i * 1.26) * 80 * seg(lt, 2.0, 2.3), FLOOR - 220 + math.sin(i * 1.26) * 60 * seg(lt, 2.0, 2.3), 10, hexc('#ffd84d', 1 - seg(lt, 2.3, 2.5)))
    elif t < 14.6:  # abrazo
        lt = t - 11.3; kn = seg(lt, 0.2, 0.7) * (1 - seg(lt, 2.6, 3.2))
        cam(ctx, 1.7, 630, 790); market(ctx, t)
        abuela(ctx, t, x=560, crouch=0.5 * kn, face='happy', tear=t * 1.3, blink=blinkat(t, 2.6, 0.5), look=0.5, hL=(60, -170), hR=(86, -150))
        lift = 130 * seg(lt, 2.6, 3.2)
        hn = person(ctx, dict(kind='nieta', x=lerp(690, 640, seg(lt, 0, 0.4)), s=1.4, lift=lift, dangle=(t * 6 if lift > 40 else None), face='happy', blink=blinkat(t, 2.3), look=-1,
                              hL=(-30, -190), hR=(34, -190), rel=False))
        osito(ctx, hn[1][0] + 4, hn[1][1] - 28, 26, 0.25)
        if lt > 0.6:
            for i in range(6):
                q = ((lt - 0.6) * 0.6 + i / 6) % 1.0; heart(ctx, 520 + i * 40, FLOOR - 640 - q * 260, 15, hexc('#ff4f7a', 1 - q))
    else:  # BUCLE: encuadre del fotograma 0, aliviada y con la nieta en brazos
        lt = t - 14.6; z = lerp(2.6, 3.2, seg(lt, 0, 0.7))
        cam(ctx, z, AX + 50, lerp(620, 540, seg(lt, 0, 0.7))); market(ctx, t); f0(ctx, t, True)
    ctx.restore()
    flash(ctx, t, (3.4, 5.6, 8.4, 11.3, 14.6)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=23)
    s.song(mood='calm', chords='warm', bpm=84, t0=0, dur=8.4)
    s.song(mood='tender', chords='hope', bpm=90, t0=8.4, dur=6.2)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=14.6)
    voz.duck(s, LINES)
    for n, at, g in (('thud', 0.05, .2), ('swoosh', 3.5, .08), ('pop', 3.9, .12), ('pop', 6.4, .12), ('sparkle', 7.4, .1), ('swoosh', 8.5, .08), ('sparkle', 10.5, .14),
                     ('pop', 11.4, .14), ('chime', 11.7, .16), ('sparkle', 13.2, .12), ('chime', 14.7, .2)):
        s.sfx(n, at, g)
    for k in range(5): s.sfx('step', 8.7 + k * 0.38, 0.07)
    s.save(path)

def write_script(base):
    voz.guion(base, 'EMOCIONAL narrada · «Perdí a mi nieta en el súper»', DUR, LINES,
              {'ABUELA': 'voz de CHICA, seca y pícara (como en la demo aprobada)', 'NIETA': 'voz de NIÑA pequeña, alegre'},
              'MÚSICA: calm/warm 84 bpm → tender 90 bpm → upbeat 100 bpm desde 14,6 s; baja 8 dB en cada frase. Efectos: golpe 0,05; congelador 3,5-3,9; bolso 6,4; nieta llega 8,5; abrazo 11,4-11,7; chime 14,7.',
              'GANCHO: fotograma 0 (primer plano en pánico). GIRO: segundo 8,9 (llega la nieta con el osito). FINAL: segundo 14,6 (mismo encuadre del 0, aliviada y con la nieta en brazos). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/su', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_su.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/su')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
