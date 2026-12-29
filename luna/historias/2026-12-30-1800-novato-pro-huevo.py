"""30 dic 18:00 · NOVATO vs PRO con voces: pelar un huevo duro. Gancho: el novato ya está en apuros en el fotograma 0 (cara enorme con sudor, el huevo hecho un desastre entre sus manos, cascarillas volando).
La pro mete el huevo en un vaso con agua, lo agita y sale lisito; el novato lo tira, la ve, copia el truco y el último plano repite su encuadre inicial con el huevo perfecto.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2026-12-30-1800-novato-pro-huevo.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 18.0
NAME = '2026-12-30-1800-novato-pro-huevo'
NX, PX = 545, 520
INKC = '#3a2630'
LINES = [
    (1.15, 2.85, 'NOVATO', 'Esto es facilísimo.', 'novato en primer plano, sudando, apretando un huevo duro que se le deshace; cascarillas volando', 'presumido, a punto de perder la paciencia'),
    (3.35, 5.00, 'PRO', 'Ese huevo no tiene cura.', 'la pro (a la derecha) pela su huevo al instante, lisito, y la estrella', 'seca, sin mirarle'),
    (5.60, 6.90, 'NOVATO', 'Se me pega todo.', 'el novato tira el huevo hecho puré y se sienta derrotado', 'quejica, hundido'),
    (10.40, 11.90, 'PRO', 'Agua. Vaso. Agita.', 'el novato tiene una idea y la pro muestra el truco: el huevo en un vaso con agua', 'seca, tres golpes de voz'),
    (14.45, 15.65, 'NOVATO', '¿Y ya está?', 'el novato ve su huevo perfectamente pelado, boquiabierto y feliz', 'sorprendido, alegre'),
    (16.10, 17.20, 'PRO', 'Ya está.', 'la pro asiente con el pulgar arriba', 'seca, un punto pícara'),
]

def ajo(ctx, x, y, rot=0.0, peel=0.0, shake=0.0):
    """Huevo duro (centro x,y). peel 0 = con cascarón agrietado; 1 = pelado, blanco y liso."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1, 1.25)
    ctx.arc(0, 0, 46, 0, 2 * math.pi)
    col = mix(hexc('#e6c79b'), hexc('#fffaf0'), peel); ctx.set_source_rgba(*col); ctx.fill_preserve()
    ctx.set_line_width(6); ctx.set_source_rgba(*mix(hexc('#9b7a4a'), hexc('#d8d2c4'), peel)); ctx.stroke()
    if peel < 0.5:
        limb(ctx, [(-20, -20), (-6, -6), (-16, 8), (4, 22)], 4, '#9b7a4a')
    else:
        ctx.arc(-16, -18, 9, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.restore()

def lio(ctx, x, y, r, t, k=1.0):
    """Huevo hecho un desastre: puré blanco y cascarillas pegadas a los dedos."""
    for j in range(4):
        a = j * 1.6 + t * 0.7 * k
        ctx.save(); ctx.translate(x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.4); ctx.rotate(a); ctx.scale(1, 0.8)
        circle(ctx, 0, 0, 26, hexc('#fffaf0')); ctx.restore()
    circle(ctx, x, y + 6, 22, hexc('#ffd84d'))
    for j in range(5):
        a0 = j * 1.3 + t * 3 * k; px, py = x + math.cos(a0) * r * 1.05, y + math.sin(a0) * r * 0.8 + 6
        ctx.save(); ctx.translate(px, py); ctx.rotate(a0 * 2)
        ctx.move_to(-11, -6); ctx.line_to(12, -3); ctx.line_to(2, 10); ctx.close_path(); ctx.set_source_rgba(*hexc('#c9a574')); ctx.fill(); ctx.restore()

def bowls(ctx, x, y, k, t):
    """Vaso con agua que se agita alrededor del huevo en (x,y); k 0-1 = cuánto se ve."""
    if k <= 0: return
    sh = math.sin(t * 40) * 9 * k
    ctx.save(); ctx.translate(x + sh, y + 12)
    ctx.move_to(-62, -100); ctx.line_to(62, -100); ctx.line_to(50, 100); ctx.line_to(-50, 100); ctx.close_path()
    ctx.set_source_rgba(0.62, 0.85, 1.0, 0.55 * k); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hexc(INKC, k)); ctx.stroke()
    limb(ctx, [(-56, -62), (56, -62)], 4, '#ffffff'); ctx.restore()

def hace_idea(ctx, x, y, k):
    if k <= 0: return
    circle(ctx, x, y, 34 * k, hexc('#ffe36b'))
    for i in range(8):
        a = i * math.pi / 4; limb(ctx, [(x + math.cos(a) * 48 * k, y + math.sin(a) * 48 * k), (x + math.cos(a) * 68 * k, y + math.sin(a) * 68 * k)], 6, '#ffe36b')

def novato(ctx, t):
    ctx.save()
    def cam(z, ys=760, cx=540): camera(ctx, z, cx, ys + z * 362)
    if t < 5.0:        # GANCHO: aprieta el plátano y se le hace puré entre las manos; 
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.5)
        cam(lerp(3.3, 2.1, seg(t, 0.5, 1.5)), 760, 540 + sh); living(ctx, t)
        fl = math.sin(t * 13) * 14
        hs = person(ctx, dict(kind='hombre', x=NX, walk=t * 7, face='strain', sweat=t * 0.6, shake=math.sin(t * 38) * 3, hL=(-52, -255 + fl), hR=(52, -255 - fl), rel=False))
        mx, my = (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2
        lio(ctx, mx, my, 62 + 6 * math.sin(t * 20), t)
        for i in range(6):
            q = ((t * 1.6) + i / 6) % 1.0; circle(ctx, mx + math.cos(i * 1.1) * 120 * q, my + math.sin(i * 1.1) * 80 * q + 160 * q * q, 8 * (1 - q) + 3, hexc('#efe3c4', 1 - q))
    elif t < 10.0:     # lo tira al suelo y se sienta derrotado; un plátano nuevo asoma junto a él
        lt = t - 5.0
        cam(2.0, 760, 540); living(ctx, t)
        toss = seg(lt, 0.8, 1.4); sad = lt > 1.4
        hs = person(ctx, dict(kind='hombre', x=NX, y=FLOOR + (14 if sad else 0), crouch=0.55 if sad else 0.0, face='sad' if sad else 'strain', sweat=t * 0.6, tear=lt if sad else 0,
                              shake=0 if sad else math.sin(t * 30) * 2, hL=(-60, -120) if sad else (-52, -255), hR=(60, -120) if sad else (52, -255), rel=False))
        if toss < 1.0 and lt < 1.4:
            lio(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2, 56, t, 1.0)
        else:
            lio(ctx, lerp(NX, NX - 120, toss), FLOOR - 28 - abs(math.sin(lt * 6)) * 22 * (1 - seg(lt, 1.4, 2.4)), 52, t, 0.0)
        if lt > 1.4: ajo(ctx, NX + 150, FLOOR - 40, rot=-0.2)
    elif t < 15.0:     # mira a la pro, idea, coge el plátano y lo pela con el truco
        lt = t - 10.0
        cam(lerp(1.9, 2.15, seg(lt, 0, 5)), 760, 540); living(ctx, t)
        up = seg(lt, 1.6, 2.4); pe = seg(lt, 2.8, 4.4)
        see = lt > 0.8
        face = 'sad' if not see else ('wow' if lt < 2.4 else ('strain' if pe < 1 else 'happy'))
        hs = person(ctx, dict(kind='hombre', x=NX, crouch=0.55 * (1 - up), y=FLOOR + 14 * (1 - up), face=face, look=1 if lt < 2.4 else 0, blink=blinkat(t) if lt > 3 else False,
                              hL=(-45 if up > 0.6 else -60, lerp(-120, -255, up)), hR=(45 if up > 0.6 else 60, lerp(-120, -255, up)), rel=False))
        hace_idea(ctx, NX + 40, FLOOR - 560, seg(lt, 0.9, 1.1) * (1 - seg(lt, 1.6, 1.8)))
        if up > 0.6:
            cx_, cy_ = (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2
            ajo(ctx, cx_, cy_, peel=seg(lt, 3.6, 4.4))
            bowls(ctx, cx_, cy_, (1 - seg(lt, 3.6, 4.0)) * seg(lt, 2.4, 2.8), t)
        else: ajo(ctx, NX + 150, FLOOR - 40, rot=-0.2)
    else:              # BUCLE: encuadre del fotograma 0, ahora con el plátano pelado y feliz
        lt = t - 15.0
        cam(lerp(2.15, 3.3, seg(lt, 0, 0.9)) - 0.2 * seg(lt, 2.0, 5.0), 760, 540); living(ctx, t)
        hs = person(ctx, dict(kind='hombre', x=NX, face='happy', blink=blinkat(t), look=0.2, hL=(-52, -255), hR=(52, -255), rel=False))
        ajo(ctx, (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2, peel=1.0)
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
        cx_, cy_ = (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2
        ajo(ctx, cx_, cy_, peel=seg(t, 3.0, 3.6))
        bowls(ctx, cx_, cy_, (1 - seg(t, 3.0, 3.5)) * seg(t, 0.8, 1.2), t)
        if t > 3.6:
            for i in range(5): star(ctx, PX + math.cos(i * 1.26 + t * 3) * 130 * seg(t, 3.6, 4.0), FLOOR - 420 + math.sin(i * 1.26 + t * 3) * 100 * seg(t, 3.6, 4.0), 14, hexc('#ffd84d'))
    elif t < 15.0:     # le da un bocado y anima con el pulgar
        lt = t - 5.0
        hs = person(ctx, dict(kind='mujer', x=PX + 15 * math.sin(lt * 0.9), face='happy', blink=blinkat(t), look=-1 if lt > 5.0 else 0.2, thumb=lt > 1.0,
                              hL=(-85, -235 + math.sin(lt * 4) * 6), hR=(100, -330 - (abs(math.sin(lt * 8)) * 22 if lt > 5.0 else 0)), rel=False))
        ajo(ctx, hs[0][0] + 20, hs[0][1] - 4, peel=1.0)
    else:
        lt = t - 15.0
        hs = person(ctx, dict(kind='mujer', x=PX, face='happy', blink=blinkat(t), look=0.4, thumb=True, hL=(-85, -235), hR=(100, -330 - abs(math.sin(lt * 9)) * 22), rel=False))
        ajo(ctx, hs[0][0] + 20, hs[0][1] - 4, peel=1.0)
        if lt > 3.0:
            for i in range(6):
                q = ((lt - 3.0) * 0.6 + i / 6) % 1.0; heart(ctx, PX - 110 + i * 50 + math.sin(q * 6 + i) * 14, FLOOR - 560 - q * 300, 18, hexc('#ff4f7a', 1 - q))
    ctx.restore()

def frame(ctx, t):
    split_screen(ctx, t, novato, pro)
    flash(ctx, t, (5.0, 10.0, 15.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=31)
    s.song(mood='playful', chords='pop', bpm=112, t0=0, dur=10.0)
    s.song(mood='calm', chords='warm', bpm=84, t0=10.0, dur=5.0)
    s.song(mood='upbeat', chords='hope', bpm=108, t0=15.0)
    voz.duck(s, LINES)
    for n, at, g in (('thud', 0.05, .22), ('pop', 1.4, .1), ('pop', 2.6, .12), ('pop', 3.4, .1), ('sparkle', 3.8, .14), ('thud', 6.4, .18), ('pop', 11.0, .16),
                     ('swoosh', 12.4, .08), ('pop', 13.0, .12), ('pop', 13.6, .12), ('sparkle', 14.4, .15), ('chime', 15.0, .18), ('sparkle', 16.4, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'NOVATO vs PRO con voces · «El huevo duro»', DUR, LINES,
              {'NOVATO': 'voz de HOMBRE, presumida y luego quejica', 'PRO': 'voz de MUJER, seca y pícara'},
              'PANTALLA PARTIDA con las etiquetas NOVATO (izquierda) y PRO (derecha), únicas palabras en pantalla. MÚSICA: playful 112 bpm → calm 84 (10 s) → upbeat 108 (15 s); baja 8 dB en cada frase.\n'
              'Efectos: golpe 0,05; pops de cascarillas 1,4-3,4; sparkle del truco de la pro 3,8; golpe del huevo tirado 6,4; idea 11,0; vaso 12,4-13,6; sparkle huevo pelado 14,4; chime 15,0.',
              'GANCHO: fotograma 0 (el novato en apuros con el huevo hecho puré). REMATE: segundo 14,4 (huevo perfecto). FINAL: segundo 15,0 (mismo encuadre del 0, feliz). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/hu', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_hu.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/hu')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
