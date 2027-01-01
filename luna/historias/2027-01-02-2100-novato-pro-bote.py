"""2 ene 21:00 · NOVATO vs PRO con voces: abrir un bote de pepinillos atascado. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con sudor, agarrando un bote con las dos manos);
a 0,5 s el bote le sale disparado de las manos hacia arriba y lo recoge con cara de susto. La pro le da un cachete a la tapa y lo abre en 2 s; el novato se rinde, ve el truco, lo copia y la tapa sale volando.
Último plano = encuadre del fotograma 0, con el bote abierto y el novato feliz. Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-02-2100-novato-pro-bote.py [stills t... | hoja | final]"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
sp = importlib.util.spec_from_file_location('cam', os.path.join(HERE, '2027-01-01-1200-novato-pro-camiseta.py'))
CA = importlib.util.module_from_spec(sp); sp.loader.exec_module(CA)
mano, polvo, hace_idea, INKC = CA.mano, CA.polvo, CA.hace_idea, CA.INKC
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
DUR = 18.0
NAME = '2027-01-02-2100-novato-pro-bote'
NX, PX = 545, 520
HY = -185
LINES = [
    (1.15, 2.75, 'NOVATO', 'Este bote me odia.', 'novato en primer plano, sudando; el bote se le acaba de escapar de las manos hacia arriba y lo ha recogido', 'quejica, sin aire'),
    (3.35, 4.75, 'PRO', 'Un segundo, y sin sudar.', 'la pro (a la derecha) ha abierto su bote con un cachete a la tapa y una vuelta (pop a 1,8 s); la tapa vuela y cae de nuevo sobre el bote; ella sonríe', 'seca, sin mirarle'),
    (5.60, 7.30, 'NOVATO', 'Me rindo, es de acero.', 'el bote del novato se le cae de las manos y él se sienta derrotado junto a él', 'hundido, quejica'),
    (10.40, 11.95, 'PRO', 'Un cachete a la tapa.', 'el novato tiene una idea y la pro muestra el truco: un cachete a la tapa y una vuelta', 'seca, sin darle importancia'),
    (14.45, 15.60, 'NOVATO', '¿Un cachete?', 'el novato sostiene su bote abierto con cara de no creérselo; la tapa acaba de salir volando', 'sorprendido, alegre'),
    (16.10, 17.15, 'PRO', 'Un cachete.', 'la pro asiente con el pulgar arriba', 'seca, un punto pícara'),
]

def jar(ctx, x, yc, lid=1.0, lid_dy=0.0, lid_dx=0.0, lid_rot=0.0, s=1.0, rot=0.0):
    """Bote de pepinillos; (x,yc) = centro del cuerpo. lid=1 puesta, 0 = sin tapa; lid_dy/lid_rot solo para la tapa suelta."""
    ctx.save(); ctx.translate(x, yc); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -58, -72, 116, 150, 20); ctx.set_source_rgba(*hexc('#dff5ee', 0.9)); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    for i, (dx, dy, r) in enumerate(((-22, 16, 1.0), (10, 30, 1.0), (24, -6, 0.9), (-10, -14, 0.9))):
        ctx.save(); ctx.translate(dx, dy); ctx.rotate(0.5 + i); ctx.scale(1, 0.42); circle(ctx, 0, 0, 30 * r, hexc('#7fb83c')); ctx.restore()
    rrect(ctx, -58, -26, 116, 56, 6); ctx.set_source_rgba(*hexc('#fff6df')); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    circle(ctx, 0, 2, 12, hexc('#7fb83c'))
    ctx.restore()
    if lid > 0:
        ctx.save(); ctx.translate(x + lid_dx, yc - 72 * s - 13 * s + lid_dy); ctx.rotate(rot + lid_rot); ctx.scale(s, s)
        rrect(ctx, -64, -15, 128, 30, 8); ctx.set_source_rgba(*hexc('#f2b632')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
        for i in range(-3, 4): limb(ctx, [(i * 16, -9), (i * 16, 9)], 3, '#c98a14')
        ctx.restore()

def lid_fly(t, t0, base_y, h=620, T=1.7):
    """Tapa que sale disparada hacia arriba a t0 y vuelve a caer sobre el bote a t0+T (si T>0)."""
    k = (t - t0) / T
    if k <= 0: return 0.0, 0.0, 1.0
    if k >= 1: return 0.0, 0.0, 1.0
    return -h * 4 * k * (1 - k), k * 9, 1.0

def slap(ctx, x, y):
    for i in range(4): limb(ctx, [(x + 70 + i * 6, y - 40 + i * 24), (x + 110 + i * 6, y - 40 + i * 24)], 5, '#ffffff')

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    BALL = (NX + 120, FLOOR - 74)
    JY = FLOOR - 205                      # centro del bote en las manos
    if t < 5.0:        # GANCHO: el bote se le escapa de las manos y lo recoge
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        held = t < 4.2; x = NX + math.sin(t * 14) * 2
        fly = seg(t, 0.5, 0.62) * (1 - seg(t, 1.25, 1.32))
        yj = JY - 620 * 4 * ((t - 0.5) / 0.8) * (1 - (t - 0.5) / 0.8) if 0.5 <= t < 1.3 else JY
        wob = math.sin(t * 22) * 5 if (held and not 0.5 <= t < 1.3) else 0
        hh = HY - 50 * fly
        person(ctx, dict(kind='hombre', x=x, crouch=(0.1 + 0.04 * math.sin(t * 20)) if held else 0.0, face=('wow' if 0.5 <= t < 1.4 else 'strain') if t < 4.2 else 'wow',
                         sweat=t * 0.6, shake=math.sin(t * 38) * 2 if (held and not 0.5 <= t < 1.3) else 0,
                         hL=(-(62 + 16 * fly), hh + wob) if held else (-70, -100), hR=((62 + 16 * fly), hh - wob) if held else (70, -100), rel=False))
        fall = seg(t, 4.2, 4.7)
        if held:
            jar(ctx, x, yj + wob * 0.5, rot=0.06 * math.sin(t * 9) if not 0.5 <= t < 1.3 else (t - 0.5) * 7)
            mano(ctx, x - 62 - 16 * fly, FLOOR + hh + wob); mano(ctx, x + 62 + 16 * fly, FLOOR + hh - wob)
        else:
            jar(ctx, lerp(x, BALL[0], fall), lerp(JY, BALL[1], fall * fall), rot=fall * 1.5)
            polvo(ctx, x - 40, FLOOR - 4, t)
        if 0.4 < t < 0.9:
            for i in range(5): limb(ctx, [(x + math.cos(i * 1.26) * 140, FLOOR - 140 + math.sin(i * 1.26) * 90), (x + math.cos(i * 1.26) * 190, FLOOR - 140 + math.sin(i * 1.26) * 120)], 5, '#ffffff')
    elif t < 10.0:     # se rinde y se sienta junto al bote
        lt = t - 5.0
        cam(2.0, 760, 560); living(ctx, t)
        sad = lt > 1.0
        person(ctx, dict(kind='hombre', x=NX - 10, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                         shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-70, -100), hR=(60, -120) if sad else (70, -100), rel=False))
        jar(ctx, BALL[0], BALL[1], rot=1.5)
    elif t < 15.0:     # idea: recoge el bote, cachete a la tapa, vuelta y pop
        lt = t - 10.0
        cam(1.9, 760, 560); living(ctx, t)
        up = seg(lt, 1.6, 2.4); pick = seg(lt, 2.0, 2.7)
        s1 = math.sin(max(0.0, lt - 2.9) * 22) if 2.9 < lt < 3.1 else 0.0
        hit = (seg(lt, 2.85, 2.95) * (1 - seg(lt, 2.95, 3.05))) + (seg(lt, 3.25, 3.35) * (1 - seg(lt, 3.35, 3.45)))
        tw = seg(lt, 3.6, 4.0)
        see = lt > 0.8
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if lt < 4.1 else 'happy'))
        px = NX - 10 * (1 - up)
        jx = lerp(BALL[0], px, pick); jy = lerp(BALL[1], FLOOR + HY - 20, pick)
        hl = (lerp(-60, -62, pick), lerp(-120, HY, pick)) if lt > 2.0 else ((-60, -120) if up < 0.6 else (-45, lerp(-120, -255, up)))
        if lt <= 2.0: hr = (60, -120) if up < 0.6 else (45, lerp(-120, -255, up))
        elif lt < 2.7: hr = (62, lerp(-120, HY, pick))
        else:
            ap = seg(lt, 2.7, 2.85)
            hr = (lerp(62, 112 - 46 * hit, ap), lerp(HY, -262, ap)) if lt < 3.55 else (66 - 16 * tw, -262)
        person(ctx, dict(kind='hombre', x=px, crouch=0.55 * (1 - up), y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                         hL=hl, hR=hr, rel=False))
        hace_idea(ctx, NX + 30, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        popped = lt >= 4.1
        kk = 0.0; lid_y = 0.0
        if popped:
            kk = (lt - 4.1) / 0.9
            lid_y = -1100 * kk * (2 - kk) if kk < 1 else -1100
        jar(ctx, jx, jy, lid=0.0 if popped else 1.0, rot=0.03 * math.sin(lt * 25) * (1 if 3.6 < lt < 4.1 else 0))
        if popped and lt < 5.0:
            jar(ctx, jx, jy - 5000, lid=1.0, lid_dy=5000 + lid_y * 1.0, lid_rot=kk * 8)
        if lt > 2.3:
            mano(ctx, px + hl[0], FLOOR + hl[1]); mano(ctx, px + hr[0], FLOOR + hr[1])
        if hit > 0.5: slap(ctx, px + 0, FLOOR - 262)
        if lt > 4.1:
            for i in range(5): star(ctx, px + math.cos(i * 1.26 + t * 3) * 150 * seg(lt, 4.1, 4.4), FLOOR - 400 + math.sin(i * 1.26 + t * 3) * 110 * seg(lt, 4.1, 4.4), 14, hexc('#ffd84d', 1 - seg(lt, 4.6, 5.0)))
    else:              # BUCLE: encuadre del fotograma 0, ahora con el bote abierto y feliz
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 3.0), 760, 540); living(ctx, t)
        x = NX
        person(ctx, dict(kind='hombre', x=x, face='happy', blink=blinkat(t), look=0.2, hL=(-62, HY), hR=(62, HY), rel=False))
        jar(ctx, x, JY, lid=0.0, rot=0.04 * math.sin(t * 5))
        mano(ctx, x - 62, FLOOR + HY); mano(ctx, x + 62, FLOOR + HY)
        if lt > 1.0:
            for i in range(5):
                q = ((lt - 1.0) * 0.55 + i / 5) % 1.0; heart(ctx, NX - 90 + i * 45 + math.sin(q * 6 + i) * 12, FLOOR - 600 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def pro(ctx, t):
    ctx.save()
    z = 2.0 + 0.2 * (1 - seg(t, 0, 0.4)); camera(ctx, z, 560, 800 + z * 350); living(ctx, t)
    JX, JYP = PX - 10, FLOOR - 150
    hr = (78, -160); hit = 0.0; tw = 0.0; kk = -1.0
    for t0 in (0.5, 10.3):
        if t0 - 0.3 <= t < t0 + 2.2:
            up = seg(t, t0 - 0.3, t0)
            hit = (seg(t, t0 + 0.2, t0 + 0.3) * (1 - seg(t, t0 + 0.3, t0 + 0.4))) + (seg(t, t0 + 0.7, t0 + 0.8) * (1 - seg(t, t0 + 0.8, t0 + 0.9)))
            tw = seg(t, t0 + 1.0, t0 + 1.25)
            back = seg(t, t0 + 1.8, t0 + 2.2)
            hx_ = lerp(104, 66, hit) if t < t0 + 1.0 else lerp(66, 52, tw)
            hy = -238 if t < t0 + 1.0 else lerp(-238, -252, tw)
            hr = (lerp(lerp(78, hx_, up), 78, back), lerp(lerp(-160, hy, up), -160, back))
            kk = (t - (t0 + 1.3)) / 1.7
    person(ctx, dict(kind='mujer', x=PX, face='smile' if t < 5 else 'happy', blink=blinkat(t), look=0.5, hL=(-62, -140), hR=hr, rel=False, thumb=False))
    lid_dy, lid_rot = 0.0, 0.0
    lid_dx = 0.0
    if 0 <= kk < 1: lid_dy, lid_rot, lid_dx = -1000 * 4 * kk * (1 - kk), kk * 9, -260 * (4 * kk * (1 - kk)) ** 0.5
    jar(ctx, JX, JYP, lid=1.0, lid_dy=lid_dy, lid_dx=lid_dx, lid_rot=lid_rot, rot=0.04 * math.sin(t * 28) * (1 if 0 < tw < 1 else 0))
    mano(ctx, PX - 62, FLOOR - 140); mano(ctx, PX + hr[0], FLOOR + hr[1])
    if hit > 0.5: slap(ctx, PX + 10, FLOOR - 225)
    if 0 <= kk < 0.45:
        for i in range(5): star(ctx, PX + math.cos(i * 1.26 + t * 3) * 120 * seg(kk, 0, 0.2), FLOOR - 440 + math.sin(i * 1.26 + t * 3) * 90 * seg(kk, 0, 0.2), 12, hexc('#ffd84d', 1 - seg(kk, 0.25, 0.45)))
    if t > 15.0:
        for i in range(6):
            q = ((t - 15.0) * 0.5 + i / 6) % 1.0; heart(ctx, PX - 20 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=53)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    voz.duck(s, [(a, b) for a, b, *_ in LINES])
    for n, at, g in (('swoosh', 0.45, .08), ('pop', 0.5, .2), ('thud', 1.3, .12), ('thud', 1.8, .1), ('pop', 1.9, .14), ('sparkle', 2.2, .14), ('thud', 4.5, .16), ('thud', 6.2, .16), ('pop', 11.0, .16),
                     ('pop', 10.8, .1), ('thud', 12.9, .1), ('thud', 13.4, .1), ('pop', 14.1, .18), ('swoosh', 14.15, .08), ('sparkle', 14.3, .15), ('chime', 15.0, .18), ('sparkle', 16.4, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'NOVATO vs PRO con voces · «Abrir un bote de pepinillos»', DUR, LINES,
              {'NOVATO': 'voz de HOMBRE, presumida y luego quejica', 'PRO': 'voz de MUJER, seca y pícara'},
              'PANTALLA PARTIDA con las etiquetas NOVATO (izquierda) y PRO (derecha), únicas palabras en pantalla. MÚSICA: playful 112 bpm → calm 84 (10 s) → upbeat 108 (15 s); baja 8 dB en cada frase.\n'
              'Efectos: pop 0,5 (el bote se escapa de las manos del novato); cachetes en la pro 0,8 y 1,3; pop de su tapa 1,8; golpes 4,5 y 6,2; idea 11,0; cachetes del novato 12,9 y 13,4; pop 14,1; chime 15,0.',
              'GANCHO: fotograma 0 (el novato en apuros agarrando el bote; se le escapa a 0,5 s). REMATE: segundo 14,1 (cachete, vuelta y la tapa sale volando). FINAL: segundo 15,0 (mismo encuadre del 0, feliz con el bote abierto). PORTADA: segundo 0,3.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/bo', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_bo.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/bo')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.3, base + '_portada.jpg')
