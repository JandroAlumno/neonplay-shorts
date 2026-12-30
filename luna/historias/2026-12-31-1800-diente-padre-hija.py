"""31 dic 18:00 · EMOCIONAL narrada: «Se me cayó un diente». 17 s. Fotograma 0 = primer plano de la hija LLORANDO (zoom 3,9, lágrimas, boca abierta); en el borde su mano
sostiene un dientecito y la mano de su padre la agarra. El padre se arrodilla, se lleva el diente «para el ratoncito» y le saca una moneda de la oreja; ella deja de llorar,
salta con la moneda y abraza a su padre. Último plano = encuadre del fotograma 0, ahora feliz y con la moneda en la mano.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2026-12-31-1800-diente-padre-hija.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 17.0
NAME = '2026-12-31-1800-diente-padre-hija'
INKC = '#3a2630'
HX, MX0, MXB = 500, 330, 360
SH = 1.2
LINES = [
    (1.15, 2.75, 'HIJA', 'Se me cayó un diente.', 'primer plano de la hija llorando, con el dientecito en la mano y su padre agarrándola', 'llorona, con hipo, voz de niña'),
    (3.60, 5.00, 'PADRE', 'Dámelo, tranquila.', 'el padre se arrodilla y le coge el diente con suavidad', 'suave, cercano, voz de hombre'),
    (6.00, 7.60, 'HIJA', 'Sacó algo de mi oreja.', 'el padre le acaba de sacar una moneda dorada de detrás de la oreja; ella deja de llorar, boquiabierta', 'sorprendida, ya sin llorar'),
    (8.60, 10.00, 'PADRE', 'Pasó el ratoncito.', 'ella sostiene la moneda y salta de alegría; el padre sonríe', 'pícaro, guiñando la voz'),
    (11.20, 12.70, 'HIJA', 'Dejé de llorar.', 'la hija corre hacia su padre arrodillado y se abraza a él', 'alegre, voz de niña'),
    (14.10, 15.80, 'HIJA', 'Mi papá es un mago.', 'primer plano final (encuadre del fotograma 0): feliz, con la moneda en la mano', 'tierna, orgullosa'),
]

def cam(ctx, z, cx, ys=720, hc=-246):
    camera(ctx, z, cx, ys - z * hc)

def tooth(ctx, x, y, r=14, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-r, -r * 0.4); ctx.curve_to(-r, -r * 1.3, r, -r * 1.3, r, -r * 0.4)
    ctx.curve_to(r, r * 0.5, r * 0.55, r * 0.5, r * 0.45, r * 1.5); ctx.curve_to(r * 0.2, r * 1.6, 0.1, r * 0.7, 0, r * 0.6)
    ctx.curve_to(-0.1, r * 0.7, -r * 0.2, r * 1.6, -r * 0.45, r * 1.5); ctx.curve_to(-r * 0.55, r * 0.5, -r, r * 0.5, -r, -r * 0.4); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC, a)); ctx.stroke(); ctx.restore()

def coin(ctx, x, y, r=18, t=0.0, a=1.0):
    w = abs(math.cos(t * 6)) * 0.8 + 0.2
    ctx.save(); ctx.translate(x, y); ctx.scale(w, 1)
    circle(ctx, 0, 0, r, hexc('#ffd84d', a)); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC, a)); ctx.stroke()
    ctx.arc(0, 0, r * 0.6, 0, 2 * math.pi); ctx.set_line_width(2.5); ctx.set_source_rgba(*hexc('#c99a1a', a)); ctx.stroke(); ctx.restore()

def hw(P):
    c = cfg(P); s = P.get('s', 1.0)
    return (P['x'], P.get('y', FLOOR) + (c['hc'] + P.get('crouch', 0) * 55 * 1.1) * s), c['hr'] * s

def hija(ctx, t, **kw):
    P = dict(kind='nieta', x=HX, s=SH, rel=False); P.update(kw)
    return person(ctx, P), P

def f0_scene(ctx, t, happy):
    """Encuadre del fotograma 0 (y del bucle): hija en primer plano; el padre la agarra de la mano izquierda por el borde izquierdo."""
    hand_h = (HX - 62, FLOOR - 134)
    person(ctx, dict(kind='padre', x=MX0, face='happy' if happy else 'wow', look=0.7, hR=(hand_h[0] - MX0, -134), rel=False))
    hs, P = hija(ctx, t, face='happy' if happy else 'sad', blink=blinkat(t, 2.4, 0.3) if happy else False,
                 tear=0 if happy else t * 1.4 + 0.2, shake=0 if happy else math.sin(t * 9) * 3, hL=(-52, -112), hR=(52, -150), rel=False)
    if not happy:
        (hx, hy), hr = hw(P); tear2(ctx, hx - 26, hy + hr * 0.45, t * 1.4 + 0.6); tooth(ctx, hs[1][0] + 4, hs[1][1] - 16, 14)
    else:
        coin(ctx, hs[1][0] + 4, hs[1][1] - 18, 18, 0.0)
    return hs

def tear2(ctx, x, y, ph):
    ph %= 1.0
    ctx.move_to(x, y - 14 + ph * 40); ctx.curve_to(x + 8, y + ph * 40, x + 8, y + 10 + ph * 40, x, y + 10 + ph * 40)
    ctx.curve_to(x - 8, y + 10 + ph * 40, x - 8, y + ph * 40, x, y - 14 + ph * 40); ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()

def frame(ctx, t):
    ctx.save()
    if t < 3.4:           # GANCHO: llanto en primer plano
        z = lerp(3.9, 2.7, seg(t, 0.7, 3.4)); ys = lerp(400, 560, seg(t, 0.7, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - t / 0.45)
        cam(ctx, z, HX + sh, ys); living(ctx, t)
        f0_scene(ctx, t, False)
    elif t < 6.4:         # el padre se arrodilla, se lleva el diente y le saca una moneda de la oreja
        lt = t - 3.4
        cam(ctx, lerp(2.4, 2.1, seg(lt, 0, 3)), 450, lerp(600, 720, seg(lt, 0, 1.8))); living(ctx, t)
        mx = lerp(MX0, MXB, seg(t, 3.4, 4.0)); kneel = seg(t, 3.5, 4.2)
        P0 = dict(x=HX, s=SH, kind='nieta'); (hx, hy), hr = hw(P0)
        ear = (hx - hr * 1.02, hy + hr * 0.1)          # oreja del lado del padre
        palm = (HX + 62, FLOOR - 180)                  # donde está el diente
        take = seg(t, 4.0, 4.5); toear = seg(t, 4.7, 5.2); out = seg(t, 5.3, 5.9)
        tgt = (lerp(lerp(palm[0], ear[0], toear), HX - 120, out), lerp(lerp(palm[1], ear[1], toear), hy + hr * 0.7, out))
        hrp = (HX - 62 - mx, -134) if t < 3.9 else ((palm[0] - mx, palm[1] - FLOOR) if take < 1 and toear == 0 else (tgt[0] - mx, tgt[1] - FLOOR))
        if t >= 3.9 and take < 1: hrp = (lerp(HX - 62 - mx, palm[0] - mx, take), lerp(-134, palm[1] - FLOOR, take))
        hm = person(ctx, dict(kind='padre', x=mx, crouch=0.5 * kneel, face='determined' if 4.0 < t < 5.4 else 'happy' if t > 5.4 else 'wow', look=0.8,
                              blink=blinkat(t, 2.7, 0.8) if t > 5.6 else False, hL=(-60, -110), hR=hrp, rel=False))
        stop_cry = t >= 5.2
        hs, P = hija(ctx, t, face='wow' if stop_cry else 'sad', tear=(t * 1.3 if not stop_cry else 0), look=-0.8 if stop_cry else 0.0,
                     hL=(-52, -112), hR=(52, -150) if take < 0.5 else (52, -120))
        if take < 0.2 and t < 4.4: tooth(ctx, hs[1][0] + 4, hs[1][1] - 16, 14)
        elif 4.4 <= t < 5.2: pass
        if 5.3 <= t < 6.4: coin(ctx, hm[1][0] + 4, hm[1][1] - 10, 20, t)
        if 5.2 <= t < 6.2:
            for i in range(6): star(ctx, hm[1][0] + math.cos(i * 1.05 + t * 3) * 56 * seg(t, 5.2, 5.5), hm[1][1] + math.sin(i * 1.05 + t * 3) * 48 * seg(t, 5.2, 5.5), 10, hexc('#ffd84d', 1 - seg(t, 5.7, 6.2)))
    elif t < 10.6:        # ella coge la moneda y salta de alegría
        lt = t - 6.4
        cam(ctx, 2.6, 450, 700); living(ctx, t)
        take = seg(lt, 0.2, 0.7)
        person(ctx, dict(kind='padre', x=MXB, crouch=0.5, face='happy', look=0.8, blink=blinkat(t, 2.7, 0.8), hL=(-45, -110), hR=(lerp(HX - 120 - MXB, 40, take), lerp(-300, -110, take)), rel=False))
        jump = abs(math.sin((lt - 1.0) * 6.0)) * 55 * (seg(lt, 1.0, 1.2) * (1 - seg(lt, 3.6, 4.0)))
        hs, P = hija(ctx, t, y=FLOOR - jump, face='happy', blink=blinkat(t, 2.2, 0.3), tear=0, look=-0.6,
                     hL=(-52, -112), hR=(lerp(-40, 72, take), lerp(-250, -205, seg(lt, 0.8, 1.2))))
        coin(ctx, hs[1][0] + 4, hs[1][1] - 18, 20, t)
        if lt > 1.0:
            for i in range(4): star(ctx, HX + math.cos(i * 1.6 + t * 4) * 120, FLOOR - 400 - jump + math.sin(i * 1.6 + t * 4) * 60, 9, hexc('#ffd84d', 0.8))
    elif t < 14.2:        # corre hacia su padre y le abraza
        lt = t - 10.6
        cam(ctx, 2.5, lerp(470, 420, seg(lt, 0, 2.5)), 710); living(ctx, t)
        hx_ = lerp(HX, MXB + 78, ease((lt - 0.2) / 1.1)); moving = 0.2 < lt < 1.3
        hug = seg(lt, 1.3, 1.6)
        person(ctx, dict(kind='padre', x=MXB, crouch=0.5, face='happy', tear=0, look=0.7, blink=blinkat(t, 2.7, 0.8),
                         hL=(lerp(-45, 20, hug), lerp(-110, -150, hug)), hR=(lerp(40, 85, hug), lerp(-110, -170, hug)), rel=False))
        hs, P = hija(ctx, t, x=hx_, walk=(t * 9 if moving else None), face='happy', blink=blinkat(t, 2.2, 0.3), look=-1,
                     hL=(lerp(-52, -62, hug), lerp(-112, -150, hug)), hR=(lerp(72 if lt < 0.4 else 56, -28, hug), lerp(-205 if lt < 0.4 else -112, -165, hug)))
        if lt < 0.4: coin(ctx, hs[1][0] + 4, hs[1][1] - 18, 20, t)
        if hug > 0.9:
            for i in range(6):
                q = ((lt - 1.6) * 1.1 + i / 6) % 1.0; heart(ctx, MXB - 60 + i * 34, FLOOR - 460 - q * 220, 14, hexc('#ff4f7a', 1 - q))
    else:                 # BUCLE: encuadre del fotograma 0, ahora feliz y con la moneda en la mano
        lt = t - 14.2
        z = lerp(2.7, 3.9, seg(lt, 0, 0.7)) - 0.15 * seg(lt, 1.0, 2.8); cam(ctx, z, HX, lerp(560, 400, seg(lt, 0, 0.7))); living(ctx, t)
        f0_scene(ctx, t, True)
        if lt > 0.8:
            for i in range(5):
                q = ((lt - 0.8) * 0.55 + i / 5) % 1.0; heart(ctx, HX + 92 + (i % 2) * 24, FLOOR - 120 - q * 230, 14, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 6.4, 10.6, 14.2)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=37)
    s.song(mood='calm', chords='warm', bpm=82, t0=0, dur=6.4)
    s.song(mood='tender', chords='hope', bpm=90, t0=6.4, dur=7.8)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=14.2)
    voz.duck(s, LINES)
    for n, at, g in (('thud', 0.05, .2), ('step', 3.6, .1), ('pop', 4.5, .1), ('sparkle', 5.3, .16), ('chime', 5.5, .14), ('pop', 7.4, .1), ('sparkle', 8.0, .12),
                     ('pop', 8.9, .1), ('pop', 9.5, .1), ('step', 11.0, .08), ('step', 11.4, .08), ('step', 11.8, .08), ('pop', 12.0, .1), ('sparkle', 12.3, .12), ('chime', 14.3, .18), ('sparkle', 15.6, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'EMOCIONAL narrada · «Se me cayó un diente»', DUR, LINES,
              {'HIJA': 'voz de NIÑA pequeña (llorona al principio, luego alegre)', 'PADRE': 'voz de HOMBRE, suave y un poco pícaro'},
              'MÚSICA: calm/warm 82 bpm → tender 90 bpm (desde 6,4 s) → upbeat 100 bpm desde 14,2 s; baja 8 dB en cada frase. Efectos: golpe 0,05; pasos 3,6; truco de la moneda 5,3-5,5 (sparkle+chime); saltitos 7,4-9,5; carrera y abrazo 11,0-12,3; chime 14,3.',
              'GANCHO: fotograma 0 (primer plano llorando). GIRO: segundo 5,3 (la moneda sale de la oreja). FINAL: segundo 14,2 (mismo encuadre del 0, feliz con la moneda). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/di', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_di.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/di')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
