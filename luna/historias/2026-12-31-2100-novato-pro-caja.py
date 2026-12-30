"""31 dic 21:00 · NOVATO vs PRO con voces: mover una caja pesada. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con sudor empujando una caja que no se mueve, los pies patinando).
La pro pone una toalla debajo de la caja y la desliza con un dedo; el novato se rinde, lo ve, copia el truco y el último plano repite su encuadre inicial con la caja sobre la toalla.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2026-12-31-2100-novato-pro-caja.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 18.0
NAME = '2026-12-31-2100-novato-pro-caja'
NX, PX = 545, 520
INKC = '#3a2630'
BX = NX + 135            # centro de la caja en el suelo
BW, BH = 150, 140
LINES = [
    (1.15, 2.85, 'NOVATO', 'Yo solo la levanto.', 'novato en primer plano, sudando, abrazando una caja enorme que no puede levantar; las rodillas le tiemblan', 'presumido, sin aire'),
    (3.35, 5.00, 'PRO', 'No la levantes, campeón.', 'la pro (a la derecha) pone una toalla bajo su caja y la desliza con un dedo', 'seca, sin mirarle'),
    (5.60, 7.00, 'NOVATO', 'Me rindo, ya está.', 'el novato deja caer la caja y se sienta derrotado a su lado', 'quejica, hundido'),
    (10.40, 11.90, 'PRO', 'Una toalla debajo.', 'el novato tiene una idea y la pro muestra el truco: una toalla bajo la caja', 'seca, sin darle importancia'),
    (14.45, 15.65, 'NOVATO', '¿Con un dedo?', 'el novato empuja la caja con un dedo y se desliza sola; boquiabierto y feliz', 'sorprendido, alegre'),
    (16.10, 17.20, 'PRO', 'Con un dedo.', 'la pro asiente con el pulgar arriba', 'seca, un punto pícara'),
]

def caja(ctx, x, y, lift=0.0):
    """Caja de cartón con cinta (x,y = centro de la base)."""
    ctx.save(); ctx.translate(x, y - lift)
    ctx.rectangle(-BW / 2, -BH, BW, BH); ctx.set_source_rgba(*hexc('#c99a5b')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    ctx.rectangle(-14, -BH, 28, BH); ctx.set_source_rgba(*hexc('#e8d3a6')); ctx.fill()
    ctx.rectangle(-BW / 2 + 14, -BH * 0.42, 40, 14); ctx.set_source_rgba(*hexc('#8a5f2a')); ctx.fill()
    ctx.restore()

def toalla(ctx, x, y, w=240, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(1, 0.22); ctx.arc(0, 0, w / 2, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc('#4ab5ff', a)); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC, a)); ctx.stroke()
    for i in (-1, 0, 1): limb(ctx, [(i * w * 0.22, -10), (i * w * 0.22, 10)], 4, '#ffffff')
    ctx.restore()

def polvo(ctx, x, y, t, k=1.0):
    for i in range(4):
        q = ((t * 2.2) + i / 4) % 1.0
        circle(ctx, x + (i - 1.5) * 30 + math.sin(q * 5 + i) * 8, y - q * 50, 12 * (1 - q) + 4, (0.95, 0.9, 0.85, 0.7 * (1 - q) * k))

def hace_idea(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    if t < 5.0:        # GANCHO: abraza una caja enorme que no puede levantar; rodillas temblando
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        toalla(ctx, NX - 230, FLOOR - 6, 200)
        drop = seg(t, 4.2, 4.7); toss = seg(t, 4.2, 4.9)
        held = t < 4.2
        x = NX + math.sin(t * 14) * 3
        wob = math.sin(t * 22) * 5 if held else 0
        person(ctx, dict(kind='hombre', x=x, crouch=(0.18 + 0.05 * math.sin(t * 20)) if held else 0.0, face='strain' if t < 4.2 else 'wow', sweat=t * 0.6, shake=math.sin(t * 38) * 2 if held else 0,
                         hL=(-88, -195 + wob) if held else (-70, -100), hR=(88, -195 - wob) if held else (70, -100), rel=False))
        caja(ctx, lerp(x, BX, toss), FLOOR - 130 * (1 - drop) + (wob if held else 0))
        if held:
            circle(ctx, x - 88, FLOOR - 195 + wob, 15, hexc('#e8b992')); circle(ctx, x + 88, FLOOR - 195 - wob, 15, hexc('#e8b992'))
        polvo(ctx, x - 40, FLOOR - 4, t) if not held else None
        if t > 2.8 and held:
            for i in range(3): limb(ctx, [(x + 90 + i * 16, FLOOR - 300 - i * 6), (x + 102 + i * 16, FLOOR - 320 - i * 6)], 5, '#ffffff')
    elif t < 10.0:     # se rinde y se sienta junto a la caja
        lt = t - 5.0
        cam(2.0, 760, 560); living(ctx, t)
        toalla(ctx, NX - 230, FLOOR - 6, 200)
        caja(ctx, BX, FLOOR)
        sad = lt > 1.0
        person(ctx, dict(kind='hombre', x=NX - 10, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                         shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-70, -100), hR=(60, -120) if sad else (70, -100), rel=False))
    elif t < 15.0:     # mira a la pro, idea, desliza la toalla bajo la caja y la empuja con un dedo
        lt = t - 10.0
        cam(1.9, 760, 560 + 100 * seg(lt, 3.2, 4.8)); living(ctx, t)
        up = seg(lt, 1.6, 2.4); sl = seg(lt, 2.5, 3.3); gl = seg(lt, 3.7, 4.7)
        bx = BX + 110 * gl
        tx = lerp(NX - 230, BX, sl) + 110 * gl
        toalla(ctx, tx, FLOOR - 6, 200 + 60 * sl)
        caja(ctx, bx, FLOOR, lift=10 * sl * (1 - gl))
        see = lt > 0.8
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if sl < 1 else ('determined' if lt < 4.6 else 'happy')))
        px = NX - 10 + 110 * gl
        kneel = 0.4 * sl * (1 - seg(lt, 3.3, 3.7))
        hr_t = (bx - BW / 2 - 4 - px, -125) if gl > 0 else (50, -140)
        person(ctx, dict(kind='hombre', x=px, crouch=0.55 * (1 - up) + kneel, y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, walk=(t * 9 if 0.05 < gl < 0.98 else None),
                         blink=blinkat(t) if lt > 3 else False, hL=(-60 if up < 0.6 else -45, lerp(-120, -255, up) if lt < 2.4 else -110), hR=hr_t if lt > 3.0 else (60 if up < 0.6 else 45, lerp(-120, -255, up)), rel=False))
        hace_idea(ctx, NX + 30, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        if 3.7 < lt < 4.7:
            for i in range(3): limb(ctx, [(bx - BW / 2 - 20 - i * 26, FLOOR - 40 - i * 12), (bx - BW / 2 - 70 - i * 26, FLOOR - 40 - i * 12)], 5, '#ffffff')
    else:              # BUCLE: encuadre del fotograma 0, ahora la caja sobre la toalla, empujada con un dedo
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 3.0), 760, 540)
        living(ctx, t)
        x = NX
        person(ctx, dict(kind='hombre', x=x, face='happy', blink=blinkat(t), look=0.2, hL=(-88, -195), hR=(88, -195), rel=False))
        caja(ctx, x, FLOOR - 130)
        circle(ctx, x - 88, FLOOR - 195, 15, hexc('#e8b992')); circle(ctx, x + 88, FLOOR - 195, 15, hexc('#e8b992'))
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.0 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, lerp(550, 700, seg(t, 2.0, 3.2)), 800 + z * 350); living(ctx, t)
    PB = PX + 130
    if t < 5.0:        # toalla bajo la caja y la desliza con un dedo
        sl = seg(t, 0.5, 1.3); gl = seg(t, 2.0, 3.2)
        bx = PB + 110 * gl
        toalla(ctx, lerp(PX - 240, PB, sl) + 110 * gl, FLOOR - 6, 200 + 60 * sl)
        caja(ctx, bx, FLOOR, lift=8 * sl * (1 - gl))
        kn = 0.35 * sl * (1 - seg(t, 1.6, 2.0))
        px = PX + 130 * gl
        person(ctx, dict(kind='mujer', x=px, crouch=kn, face='smile' if gl < 1 else 'happy', blink=blinkat(t), look=0.6, walk=(t * 8 if 0.05 < gl < 0.98 else None),
                         hL=(-48, -150), hR=((bx - BW / 2 - 4 - px, -125) if t > 1.8 else (50, -140)), rel=False))
        if 2.0 < t < 3.2:
            for i in range(3): limb(ctx, [(bx - BW / 2 - 20 - i * 26, FLOOR - 40 - i * 12), (bx - BW / 2 - 70 - i * 26, FLOOR - 40 - i * 12)], 5, '#ffffff')
        if t > 3.4:
            for i in range(5): star(ctx, px + math.cos(i * 1.26 + t * 3) * 130 * seg(t, 3.4, 3.8), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 100 * seg(t, 3.4, 3.8), 14, hexc('#ffd84d', 1 - seg(t, 4.2, 5.0)))
    elif t < 15.0:     # observa y anima con el pulgar
        lt = t - 5.0
        toalla(ctx, PB + 110, FLOOR - 6, 260); caja(ctx, PB + 110, FLOOR)
        person(ctx, dict(kind='mujer', x=PX + 130 + 15 * math.sin(lt * 0.9), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.2, thumb=lt > 1.0,
                         hL=(-85, -235 + math.sin(lt * 4) * 6), hR=(100, -330 - (abs(math.sin(lt * 8)) * 22 if lt > 5.0 else 0)), rel=False))
    else:
        lt = t - 15.0
        toalla(ctx, PB + 110, FLOOR - 6, 260); caja(ctx, PB + 110, FLOOR)
        person(ctx, dict(kind='mujer', x=PX + 130, face='happy', blink=blinkat(t), look=0.4, thumb=True, hL=(-85, -235), hR=(100, -330 - abs(math.sin(lt * 9)) * 22), rel=False))
        if lt > 3.0:
            for i in range(6):
                q = ((lt - 3.0) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 20 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=43)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    voz.duck(s, LINES)
    for n, at, g in (('thud', 0.05, .22), ('step', 1.2, .08), ('step', 1.6, .08), ('swoosh', 0.7, .08), ('swoosh', 2.0, .1), ('sparkle', 3.5, .14), ('thud', 6.2, .18), ('pop', 11.0, .16),
                     ('swoosh', 12.5, .1), ('pop', 13.0, .1), ('swoosh', 13.8, .12), ('sparkle', 14.4, .15), ('chime', 15.0, .18), ('sparkle', 16.4, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'NOVATO vs PRO con voces · «La caja pesada»', DUR, LINES,
              {'NOVATO': 'voz de HOMBRE, presumida y luego quejica', 'PRO': 'voz de MUJER, seca y pícara'},
              'PANTALLA PARTIDA con las etiquetas NOVATO (izquierda) y PRO (derecha), únicas palabras en pantalla. MÚSICA: playful 112 bpm → calm 84 (10 s) → upbeat 108 (15 s); baja 8 dB en cada frase.\n'
              'Efectos: golpe 0,05; pasos que patinan 1,2-1,6; toalla de la pro 0,7 y 2,0; sparkle del truco 3,5; golpe al rendirse 6,2; idea 11,0; toalla bajo la caja 12,5-13,0; deslizamiento 13,8; sparkle 14,4; chime 15,0.',
              'GANCHO: fotograma 0 (el novato en apuros empujando la caja). REMATE: segundo 13,8-14,4 (la caja se desliza con un dedo). FINAL: segundo 15,0 (mismo encuadre del 0, feliz). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/ca', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_ca.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/ca')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
