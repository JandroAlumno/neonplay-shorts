"""1 ene 12:00 · NOVATO vs PRO con voces: doblar una camiseta. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con sudor, sujetando una camiseta hecha un gurruño que le revienta
en las manos a los 0,5 s). La pro la dobla en 2 s con el truco del pellizco; el novato acaba con una bola de tela, se rinde, lo ve, lo copia y el último plano repite su encuadre inicial con la camiseta doblada.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-01-1200-novato-pro-camiseta.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 18.0
NAME = '2027-01-01-1200-novato-pro-camiseta'
NX, PX = 545, 520
INKC = '#3a2630'
LINES = [
    (1.15, 2.75, 'NOVATO', 'Esto se dobla solo.', 'novato en primer plano, sudando; la camiseta se le ha abierto de golpe entre las manos y se le enreda', 'presumido, sin aire'),
    (3.35, 4.95, 'PRO', 'Eso ya es un trapo.', 'la pro (a la derecha) dobla su camiseta con un pellizco y una vuelta, y la deja en la pila', 'seca, sin mirarle'),
    (5.60, 7.10, 'NOVATO', 'Ahora es una bola.', 'la camiseta del novato se ha hecho una bola; él la deja caer y se sienta derrotado', 'quejica, hundido'),
    (10.40, 11.80, 'PRO', 'Pellizca y vuelta.', 'el novato tiene una idea y la pro muestra el truco: un pellizco en el centro y una vuelta', 'seca, sin darle importancia'),
    (14.45, 15.60, 'NOVATO', '¿Dos segundos?', 'el novato sostiene su camiseta perfectamente doblada; boquiabierto y feliz', 'sorprendido, alegre'),
    (16.10, 17.20, 'PRO', 'Dos segundos.', 'la pro asiente con el pulgar arriba', 'seca, un punto pícara'),
]

SPREAD = [(-35, -95), (-15, -85), (15, -85), (35, -95), (95, -70), (115, -25), (80, -5), (55, -30), (55, 95), (-55, 95), (-55, -30), (-80, -5), (-115, -25), (-95, -70)]
FOLDED = [(-30, -35), (-12, -29), (12, -29), (30, -35), (55, -35), (55, -12), (55, 0), (55, 12), (55, 35), (-55, 35), (-55, 12), (-55, 0), (-55, -12), (-55, -35)]

def camiseta(ctx, x, y, k=0.0, rot=0.0, s=1.0, crumple=0.0, t=0.0, col='#4ab5ff'):
    """k: 0 abierta, 1 doblada; crumple: 1 = bola de tela. (x,y) = centro."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); sc = s * (1 - 0.42 * crumple); ctx.scale(sc, sc)
    pts = []
    for i, ((ax, ay), (bx, by)) in enumerate(zip(SPREAD, FOLDED)):
        px, py = lerp(ax, bx, k), lerp(ay, by, k)
        px += math.sin(t * 7 + i * 1.9) * 26 * crumple + (math.sin(i * 2.3) * 22 * crumple)
        py += math.cos(t * 6 + i * 2.7) * 22 * crumple + (math.cos(i * 1.7) * 18 * crumple)
        pts.append((px, py))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); dark = mix(hexc(col), (0, 0, 0, 1), 0.3)
    ctx.set_source_rgba(*mix(hexc(col), dark, crumple * 0.7)); ctx.fill_preserve()
    ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    if crumple > 0.3:
        for i in range(3): limb(ctx, [(-30 + i * 28, -20 + i * 8), (-10 + i * 28, 20 - i * 6)], 4, '#1f5f99')
    elif k > 0.9:
        limb(ctx, [(-55, -2), (55, -2)], 4, '#2d7fc4')
    ctx.restore()

def mano(ctx, x, y, r=15):
    circle(ctx, x, y, r, hexc('#e8b992')); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()

def cesto(ctx, x, y):
    ctx.rectangle(x - 55, y - 100, 110, 100); ctx.set_source_rgba(*hexc('#8fd1c9')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    for i in range(3): limb(ctx, [(x - 55 + 8, y - 80 + i * 28), (x + 55 - 8, y - 80 + i * 28)], 4, '#6bb3aa')

def pila(ctx, x, y, n):
    for i in range(n): camiseta(ctx, x, y - 22 - i * 26, k=1.0, s=0.8, col=['#ff7a3c', '#ffd84d', '#ff4fa3'][i % 3])

def polvo(ctx, x, y, t, k=1.0):
    for i in range(4):
        q = ((t * 2.2) + i / 4) % 1.0
        circle(ctx, x + (i - 1.5) * 30 + math.sin(q * 5 + i) * 8, y - q * 50, 12 * (1 - q) + 4, (0.95, 0.9, 0.85, 0.7 * (1 - q) * k))

def hace_idea(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

HY = -195   # altura de las manos respecto al suelo
def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    BALL = (NX + 120, FLOOR - 26)
    if t < 5.0:        # GANCHO: la camiseta le estalla entre las manos y se enreda
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        held = t < 4.2
        x = NX + math.sin(t * 14) * 2
        wob = math.sin(t * 22) * 6 if held else 0
        person(ctx, dict(kind='hombre', x=x, crouch=(0.1 + 0.04 * math.sin(t * 20)) if held else 0.0, face='strain' if t < 4.2 else 'wow', sweat=t * 0.6, shake=math.sin(t * 38) * 2 if held else 0,
                         hL=(-(55 + 25 * seg(t, 0.4, 0.75)), HY + wob) if held else (-70, -100), hR=((55 + 25 * seg(t, 0.4, 0.75)), HY - wob) if held else (70, -100), rel=False))
        open_ = seg(t, 0.4, 0.75)
        crum = (1 - open_) * 0.9 + 0.12 * abs(math.sin(t * 5)) * seg(t, 0.8, 1.3) + 0.88 * seg(t, 2.4, 4.0)
        fall = seg(t, 4.2, 4.7)
        if held:
            camiseta(ctx, x, FLOOR + HY + 62 + wob * 0.5, k=0.0, s=0.85 + 0.15 * open_, crumple=min(1.0, crum), t=t, rot=0.1 * math.sin(t * 6))
            hw_ = 55 + 25 * open_; mano(ctx, x - hw_, FLOOR + HY + wob); mano(ctx, x + hw_, FLOOR + HY - wob)
        else:
            p = (lerp(x, BALL[0], fall), lerp(FLOOR + HY + 62, BALL[1], fall * fall))
            camiseta(ctx, p[0], p[1], k=0.0, s=0.5 + 0.4 * (1 - fall), crumple=1.0, t=t, rot=fall * 4)
            polvo(ctx, x - 40, FLOOR - 4, t)
        if 0.4 < t < 0.9:
            for i in range(5): limb(ctx, [(x + math.cos(i * 1.26) * 140, FLOOR - 120 + math.sin(i * 1.26) * 90), (x + math.cos(i * 1.26) * 190, FLOOR - 120 + math.sin(i * 1.26) * 120)], 5, '#ffffff')
    elif t < 10.0:     # se rinde y se sienta junto a la bola de tela
        lt = t - 5.0
        cam(2.0, 760, 560); living(ctx, t)
        sad = lt > 1.0
        person(ctx, dict(kind='hombre', x=NX - 10, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                         shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-70, -100), hR=(60, -120) if sad else (70, -100), rel=False))
        camiseta(ctx, BALL[0], BALL[1], k=0.0, s=0.5, crumple=1.0, t=0.0)
    elif t < 15.0:     # idea: recoge la camiseta, la abre, pellizca y da la vuelta
        lt = t - 10.0
        cam(1.9, 760, 560); living(ctx, t)
        up = seg(lt, 1.6, 2.4); pick = seg(lt, 2.0, 2.7)
        opened = seg(lt, 2.3, 2.9); pinch = seg(lt, 3.1, 3.4); flip = seg(lt, 3.4, 4.1)
        see = lt > 0.8
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if flip < 1 else 'happy'))
        px = NX - 10 * (1 - up)
        hgt = lerp(-100, HY, pick)
        hl = (lerp(-60, -80, pick) + 40 * pinch, hgt) if lt > 2.0 else ((-60, -120 + 0 * up) if up < 0.6 else (-45, lerp(-120, -255, up)))
        hr = (lerp(60, 80, pick) - 40 * pinch, hgt) if lt > 2.0 else ((60, -120) if up < 0.6 else (45, lerp(-120, -255, up)))
        person(ctx, dict(kind='hombre', x=px, crouch=0.55 * (1 - up) + 0.0, y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                         hL=hl, hR=hr, rel=False))
        hace_idea(ctx, NX + 30, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        if lt < 2.0:
            camiseta(ctx, BALL[0], BALL[1], k=0.0, s=0.5, crumple=1.0, t=0.0)
        else:
            cx_ = lerp(BALL[0], px, pick); cy_ = lerp(BALL[1], FLOOR + HY + 62, pick)
            camiseta(ctx, cx_, cy_ - 30 * flip * (1 - flip) * 3, k=flip, s=lerp(0.5, 0.9, opened) + 0.3 * flip, crumple=1 - opened, t=t, rot=flip * 2 * math.pi)
            if lt > 2.3: mano(ctx, px + hl[0], FLOOR + hl[1]); mano(ctx, px + hr[0], FLOOR + hr[1])
        if 3.4 < lt < 4.1:
            for i in range(4): limb(ctx, [(px + 150 + i * 4, FLOOR - 380 + i * 40), (px + 190 + i * 4, FLOOR - 380 + i * 40)], 5, '#ffffff')
        if lt > 4.1:
            for i in range(5): star(ctx, px + math.cos(i * 1.26 + t * 3) * 150 * seg(lt, 4.1, 4.4), FLOOR - 400 + math.sin(i * 1.26 + t * 3) * 110 * seg(lt, 4.1, 4.4), 14, hexc('#ffd84d', 1 - seg(lt, 4.6, 5.0)))
    else:              # BUCLE: encuadre del fotograma 0, ahora la camiseta doblada y perfecta
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 3.0), 760, 540)
        living(ctx, t)
        x = NX
        person(ctx, dict(kind='hombre', x=x, face='happy', blink=blinkat(t), look=0.2, hL=(-62, HY), hR=(62, HY), rel=False))
        camiseta(ctx, x, FLOOR + HY + 6, k=1.0, s=1.25, t=t)
        mano(ctx, x - 62, FLOOR + HY); mano(ctx, x + 62, FLOOR + HY)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.0 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, 560, 800 + z * 350); living(ctx, t)
    PB = PX + 180
    pila_n = 1 if t < 2.5 else 2
    if t < 5.0:        # sujeta la camiseta, pellizca en el centro, vuelta y a la pila
        op = seg(t, 0.0, 0.6) if False else 1.0
        pinch = seg(t, 1.0, 1.4); flip = seg(t, 1.5, 2.3); place = seg(t, 2.4, 3.0)
        hy_ = lerp(-215, -120, place)
        hl = (lerp(-82, -30, pinch) if place < 1 else -48, hy_ if t < 2.4 else lerp(-215, -150, place)); hr = (lerp(82, 30, pinch) if place < 1 else 50, hl[1])
        person(ctx, dict(kind='mujer', x=PX, face='smile', blink=blinkat(t), look=0.5, hL=hl, hR=(lerp(hr[0], 100, place), lerp(hr[1], -150, place)), rel=False))
        cesto(ctx, PB, FLOOR)
        pila(ctx, PB, FLOOR - 100, 1 if t < 3.0 else 2)
        if t < 3.0:
            cx_ = lerp(PX, PB, place); cy_ = lerp(FLOOR - 215 + 62, FLOOR - 100 - 22 - 26 * 1, place) - 50 * math.sin(math.pi * flip) * (1 - place)
            camiseta(ctx, cx_, cy_, k=flip, s=lerp(0.9, 1.0, flip) * (0.8 if place > 0.5 else 1.0), rot=flip * 2 * math.pi * (1 - place), col='#ffd84d')
            if place < 0.6: mano(ctx, PX + hl[0], FLOOR + hl[1]); mano(ctx, PX + hr[0], FLOOR + hr[1])
        if 1.5 < t < 2.3:
            for i in range(4): limb(ctx, [(PX + 130 + i * 4, FLOOR - 380 + i * 40), (PX + 170 + i * 4, FLOOR - 380 + i * 40)], 5, '#ffffff')
        if t > 3.0:
            for i in range(5): star(ctx, PX + math.cos(i * 1.26 + t * 3) * 130 * seg(t, 3.0, 3.4), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 100 * seg(t, 3.0, 3.4), 14, hexc('#ffd84d', 1 - seg(t, 4.0, 4.8)))
    else:
        lt = t - 5.0
        cesto(ctx, PB, FLOOR); pila(ctx, PB, FLOOR - 100, 2)
        person(ctx, dict(kind='mujer', x=PX + 15 * math.sin(lt * 0.9) * (0 if t >= 15 else 1), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.2, thumb=(lt > 1.0),
                         hL=(-85, -235 + math.sin(lt * 4) * 6), hR=(100, -330 - (abs(math.sin(lt * 8)) * 22 if lt > 5.0 else 0)), rel=False))
        if t >= 15.0 and t > 18.0:
            pass
        if lt > 10.0:
            for i in range(6):
                q = ((lt - 10.0) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 20 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=47)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    voz.duck(s, [(a, b) for a, b, *_ in LINES])
    for n, at, g in (('pop', 0.5, .2), ('swoosh', 0.45, .08), ('swoosh', 1.6, .1), ('pop', 2.3, .12), ('sparkle', 3.0, .14), ('thud', 4.5, .16), ('thud', 6.2, .16), ('pop', 11.0, .16),
                     ('swoosh', 12.6, .08), ('swoosh', 13.4, .12), ('pop', 14.1, .1), ('sparkle', 14.2, .15), ('chime', 15.0, .18), ('sparkle', 16.4, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'NOVATO vs PRO con voces · «Doblar una camiseta»', DUR, LINES,
              {'NOVATO': 'voz de HOMBRE, presumida y luego quejica', 'PRO': 'voz de MUJER, seca y pícara'},
              'PANTALLA PARTIDA con las etiquetas NOVATO (izquierda) y PRO (derecha), únicas palabras en pantalla. MÚSICA: playful 112 bpm → calm 84 (10 s) → upbeat 108 (15 s); baja 8 dB en cada frase.\n'
              'Efectos: pop 0,5 (la camiseta le estalla en las manos); swoosh del pellizco 1,6 y de la vuelta 2,3 en la pro; sparkle 3,0; golpe 4,5 y 6,2; idea 11,0; sparkle del truco 14,2; chime 15,0.',
              'GANCHO: fotograma 0 (el novato en apuros con la camiseta hecha un gurruño; estalla a 0,5 s). REMATE: segundo 13,4-14,2 (el novato pellizca, da la vuelta y la camiseta queda doblada). FINAL: segundo 15,0 (mismo encuadre del 0, feliz). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/ca', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_ca.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/ca')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
