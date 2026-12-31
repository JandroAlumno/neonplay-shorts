"""1 ene 21:00 · EMOCIONAL narrada: «El helado». 17 s. Fotograma 0 = primer plano de la hija LLORANDO (zoom 3,9, lágrimas); en el borde su cono con la bola resbalando y la mano de su madre.
GOLPE a 0,6 s: la bola se estampa en el suelo (splat). La madre se arrodilla, se pone el cono vacío en la frente (unicornio) y le da su helado; ella ríe y la abraza.
Último plano = encuadre del fotograma 0, ahora feliz, con el helado entero y una manchita en la nariz.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-01-2100-helado-madre-hija.py [stills t... | hoja | final]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
DUR = 17.0
NAME = '2027-01-01-2100-helado-madre-hija'
INKC = '#3a2630'
HX, MX0, MXB, MXK = 500, 330, 340, 430
SH = 1.2
LINES = [
    (0.85, 2.45, 'HIJA', '¡Se me cayó el helado!', 'primer plano de la hija llorando; la bola de su cono se acaba de estampar en el suelo (splat a 0,6 s)', 'llorona, con hipo, voz de niña'),
    (3.60, 5.00, 'MADRE', 'Toma el mío, cariño.', 'la madre se arrodilla, le quita el cono vacío y le acerca el suyo, entero', 'dulce, cercana, voz de mujer'),
    (6.00, 7.75, 'HIJA', 'Se puso mi cono de cuerno.', 'la madre lleva el cono vacío en la frente como un cuerno; la hija ya no llora, boquiabierta', 'sorprendida, ya sin llorar'),
    (8.60, 10.00, 'MADRE', 'Soy un unicornio.', 'la hija salta de alegría con el helado; la madre sonríe con su cuerno', 'pícara, muy en serio, voz de mujer'),
    (11.20, 12.70, 'HIJA', 'Me reí un montón.', 'la hija se lanza hacia su madre arrodillada y se abraza a ella', 'alegre, voz de niña'),
    (14.10, 15.80, 'HIJA', 'Mi mamá es unicornio.', 'primer plano final (encuadre del fotograma 0): feliz, con el helado entero y una manchita en la nariz', 'tierna, orgullosa'),
]

def cam(ctx, z, cx, ys=720, hc=-246):
    camera(ctx, z, cx, ys - z * hc)

def helado(ctx, x, y, s=1.0, rot=0.0, scoop=True, col='#ff9ccf', a=1.0):
    """Cono (x,y = borde superior); con rot=pi queda con la punta hacia arriba (cuerno)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-17, 0); ctx.line_to(17, 0); ctx.line_to(0, 58); ctx.close_path()
    ctx.set_source_rgba(*hexc('#e2a85a', a)); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC, a)); ctx.stroke()
    limb(ctx, [(-9, 8), (5, 40)], 3, '#b9772f'); limb(ctx, [(9, 8), (-5, 40)], 3, '#b9772f')
    if scoop:
        circle(ctx, 0, -12, 22, hexc(col, a)); ctx.arc(0, -12, 22, 0, 2 * math.pi); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC, a)); ctx.stroke()
        circle(ctx, -7, -20, 6, (1, 1, 1, 0.55 * a))
    ctx.restore()

def splat(ctx, x, y, t, t0, col='#ff9ccf'):
    k = seg(t, t0, t0 + 0.12)
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 0, 38 * k, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(col)); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    for sx in (-1, 1): circle(ctx, x + sx * 48 * k, y - 4, 10 * k, hexc(col))
    circle(ctx, x - 10, y - 12 * k, 16 * k, hexc('#ffffff', 0.5))

def hw(P):
    c = cfg(P); s = P.get('s', 1.0)
    return (P['x'], P.get('y', FLOOR) + (c['hc'] + P.get('crouch', 0) * 55 * 1.1) * s), c['hr'] * s

def hija(ctx, t, **kw):
    P = dict(kind='nieta', x=HX, s=SH, rel=False); P.update(kw)
    return person(ctx, P), P

def nose_dab(ctx, P):
    (hx, hy), hr = hw(P); circle(ctx, hx + hr * 0.08, hy + hr * 0.22, 9, hexc('#9be8cf')); circle(ctx, hx + hr * 0.05, hy + hr * 0.19, 3, (1, 1, 1, 0.7))

def f0_scene(ctx, t, happy):
    """Encuadre del fotograma 0 (y del bucle): hija en primer plano; la madre la agarra de la mano izquierda por el borde izquierdo."""
    hand_h = (HX - 62, FLOOR - 134)
    person(ctx, dict(kind='madre', x=MX0, face='happy' if happy else 'wow', look=0.7, hR=(hand_h[0] - MX0, -134), rel=False))
    hs, P = hija(ctx, t, face='happy' if happy else 'sad', blink=blinkat(t, 2.4, 0.3) if happy else False,
                 tear=0 if happy else t * 1.4 + 0.2, shake=0 if happy else math.sin(t * 9) * 3, hL=(-52, -112), hR=(98, -150), rel=False)
    cx_, cy_ = hs[1][0], hs[1][1] - 54
    if not happy:
        (hx, hy), hr = hw(P); tear2(ctx, hx - 26, hy + hr * 0.45, t * 1.4 + 0.6)
        k = t - 0.2                      # la bola resbala del cono y cae al suelo
        if k < 0:
            helado(ctx, cx_, cy_, 1.0, 0.0)
        else:
            helado(ctx, cx_, cy_, 1.0, 0.0, scoop=False)
            fall = min(1.0, k / 0.38); sx_ = lerp(cx_, HX + 40, fall)
            sy_ = cy_ - 12 + (FLOOR - 16 - (cy_ - 12)) * fall * fall
            if k < 0.38: circle(ctx, sx_, sy_, 22, hexc('#ff9ccf')); ctx.arc(sx_, sy_, 22, 0, 2 * math.pi); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
        splat(ctx, HX + 40, FLOOR - 8, t, 0.58)
    else:
        helado(ctx, cx_, cy_, 1.0, 0.0, col='#8fe3c9'); nose_dab(ctx, P)
    return hs

def tear2(ctx, x, y, ph):
    ph %= 1.0
    ctx.move_to(x, y - 14 + ph * 40); ctx.curve_to(x + 8, y + ph * 40, x + 8, y + 10 + ph * 40, x, y + 10 + ph * 40)
    ctx.curve_to(x - 8, y + 10 + ph * 40, x - 8, y + ph * 40, x, y - 14 + ph * 40); ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()

def frame(ctx, t):
    ctx.save()
    if t < 3.4:           # GANCHO: llanto en primer plano; la bola se estampa a 0,6 s
        z = lerp(3.9, 2.7, seg(t, 0.7, 3.4)); ys = lerp(400, 560, seg(t, 0.7, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - (t - 0.58) / 0.4) if 0.58 < t < 0.98 else 0
        cam(ctx, z, HX + sh, ys); park(ctx, t)
        f0_scene(ctx, t, False)
    elif t < 6.4:         # la madre se arrodilla, se pone el cono vacío de cuerno y le da su helado
        cam(ctx, lerp(2.4, 2.1, seg(t - 3.4, 0, 3)), 450, lerp(600, 720, seg(t - 3.4, 0, 1.8))); park(ctx, t)
        mx = lerp(lerp(MX0, MXK, seg(t, 3.4, 4.0)), MXB, seg(t, 5.9, 6.4)); kneel = seg(t, 3.5, 4.2)
        P0 = dict(x=HX, s=SH, kind='nieta'); (hx, hy), hr = hw(P0)
        PM = dict(x=mx, kind='madre', crouch=0.5 * kneel); (mhx, mhy), mhr = hw(PM)
        palm = (HX + 34, FLOOR - 125)
        take = seg(t, 4.0, 4.5); horn = seg(t, 4.7, 5.2)
        tgt = (lerp(palm[0], mhx + mhr * 0.55, horn), lerp(palm[1] - 54, mhy - mhr * 1.35, horn))
        hrp = (HX - 62 - mx) if t < 3.9 else (lerp(HX - 62 - mx, palm[0] - mx, take) if take < 1 and horn == 0 else tgt[0] - mx)
        hr_y = -134 if t < 3.9 else (lerp(-134, palm[1] - FLOOR, take) if take < 1 and horn == 0 else tgt[1] - FLOOR + 54)
        if t >= 5.25: hrp, hr_y = (50, -140)
        give = seg(t, 5.0, 5.5) * (1 - seg(t, 5.6, 5.9))
        hl_ = (lerp(-60, palm[0] - 40 - mx, give), lerp(-110, palm[1] - FLOOR - 20, give))
        hm = person(ctx, dict(kind='madre', x=mx, crouch=0.5 * kneel, face='determined' if 4.0 < t < 5.4 else 'happy' if t > 5.4 else 'wow', look=0.8,
                              blink=blinkat(t, 2.7, 0.8) if t > 5.6 else False, hL=hl_, hR=(hrp, hr_y) if isinstance(hrp, float) else (hrp, hr_y), rel=False))
        stop_cry = t >= 5.2
        hs, P = hija(ctx, t, face='wow' if stop_cry else 'sad', tear=(t * 1.3 if not stop_cry else 0), look=-0.8 if stop_cry else 0.0,
                     hL=(-52, -112), hR=(lerp(lerp(98, 34, seg(t, 3.4, 3.9)), 100, seg(t, 5.5, 5.9)), lerp(lerp(-150, -125, seg(t, 3.4, 3.9)), -120, seg(t, 5.5, 5.9))), rel=False)
        if t < 4.4 + 0.1 and take < 0.3: helado(ctx, hs[1][0], hs[1][1] - 54, 1.0, 0.0, scoop=False)
        elif horn == 0 and take >= 0.3: helado(ctx, hm[1][0], hm[1][1] - 54, 1.0, 0.0, scoop=False)
        elif horn > 0 and t < 5.25: helado(ctx, hm[1][0], hm[1][1] - 6, 1.0, math.pi, scoop=False)
        if t >= 5.25: helado(ctx, mhx + mhr * 0.1, mhy - mhr * 0.92, 1.0, math.pi + 0.18, scoop=False)
        if t < 5.5: helado(ctx, hm[0][0], hm[0][1] - 54, 1.0, 0.0, col='#8fe3c9')
        else: helado(ctx, hs[1][0], hs[1][1] - 54, 1.0, 0.0, col='#8fe3c9')
        if 5.2 <= t < 6.2:
            for i in range(6): star(ctx, mhx + math.cos(i * 1.05 + t * 3) * 90 * seg(t, 5.2, 5.5), mhy - mhr * 1.6 + math.sin(i * 1.05 + t * 3) * 40 * seg(t, 5.2, 5.5), 10, hexc('#ffd84d', 1 - seg(t, 5.7, 6.2)))
    elif t < 10.6:        # ella ríe y salta de alegría con el helado
        lt = t - 6.4
        cam(ctx, 2.6, 450, 700); park(ctx, t)
        PM = dict(x=MXB, kind='madre', crouch=0.5); (mhx, mhy), mhr = hw(PM)
        person(ctx, dict(kind='madre', x=MXB, crouch=0.5, face='happy', look=0.8, blink=blinkat(t, 2.7, 0.8), hL=(-82, -100), hR=(70, -100), rel=False))
        helado(ctx, mhx + mhr * 0.1, mhy - mhr * 0.92, 1.0, math.pi + 0.18, scoop=False)
        jump = abs(math.sin((lt - 1.0) * 6.0)) * 55 * (seg(lt, 1.0, 1.2) * (1 - seg(lt, 3.6, 4.0)))
        hs, P = hija(ctx, t, y=FLOOR - jump, face='happy', blink=blinkat(t, 2.2, 0.3), tear=0, look=-0.6, hL=(-52, -112), hR=(lerp(60, 98, seg(lt, 0, 0.5)), -150), rel=False)
        helado(ctx, hs[1][0], hs[1][1] - 54, 1.0, 0.0, col='#8fe3c9')
        if lt > 1.0:
            for i in range(4): star(ctx, HX + math.cos(i * 1.6 + t * 4) * 120, FLOOR - 400 - jump + math.sin(i * 1.6 + t * 4) * 60, 9, hexc('#ffd84d', 0.8))
    elif t < 14.2:        # corre hacia su madre y la abraza
        lt = t - 10.6
        cam(ctx, 2.5, lerp(470, 420, seg(lt, 0, 2.5)), 710); park(ctx, t)
        PM = dict(x=MXB, kind='madre', crouch=0.5); (mhx, mhy), mhr = hw(PM)
        hx_ = lerp(HX, MXB + 105, ease((lt - 0.2) / 1.1)); moving = 0.2 < lt < 1.3
        hug = seg(lt, 1.3, 1.6)
        person(ctx, dict(kind='madre', x=MXB, crouch=0.5, face='happy', tear=0, look=0.7, blink=blinkat(t, 2.7, 0.8),
                         hL=(lerp(-45, 20, hug), lerp(-110, -150, hug)), hR=(lerp(45, 85, hug), lerp(-120, -170, hug)), rel=False))
        helado(ctx, mhx + mhr * 0.1, mhy - mhr * 0.92, 1.0, math.pi + 0.18, scoop=False)
        hs, P = hija(ctx, t, x=hx_, walk=(t * 9 if moving else None), face='happy', blink=blinkat(t, 2.2, 0.3), look=-1,
                     hL=(lerp(-52, -62, hug), lerp(-112, -150, hug)), hR=(lerp(98, 70, hug), lerp(-150, -120, hug)), rel=False)
        helado(ctx, hs[1][0] + 6 * hug, hs[1][1] - 54, 1.0, 0.0, col='#8fe3c9')
        if hug > 0.9:
            for i in range(6):
                q = ((lt - 1.6) * 1.1 + i / 6) % 1.0; heart(ctx, MXB - 60 + i * 34, FLOOR - 460 - q * 220, 14, hexc('#ff4f7a', 1 - q))
    else:                 # BUCLE: encuadre del fotograma 0, ahora feliz, con el helado entero y una manchita en la nariz
        lt = t - 14.2
        z = lerp(2.7, 3.9, seg(lt, 0, 0.7)) - 0.15 * seg(lt, 1.0, 2.8); cam(ctx, z, HX, lerp(560, 400, seg(lt, 0, 0.7))); park(ctx, t)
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
    for n, at, g in (('swoosh', 0.3, .08), ('pop', 0.58, .2), ('step', 3.6, .1), ('pop', 4.5, .1), ('sparkle', 5.3, .16), ('chime', 5.5, .14), ('pop', 7.4, .1), ('sparkle', 8.0, .12),
                     ('pop', 8.9, .1), ('pop', 9.5, .1), ('step', 11.0, .08), ('step', 11.4, .08), ('step', 11.8, .08), ('pop', 12.0, .1), ('sparkle', 12.3, .12), ('chime', 14.3, .18), ('sparkle', 15.6, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'EMOCIONAL narrada · «El helado»', DUR, LINES,
              {'HIJA': 'voz de NIÑA pequeña (llorona al principio, luego alegre)', 'MADRE': 'voz de MUJER, dulce y un poco pícara'},
              'MÚSICA: calm/warm 82 bpm → tender 90 bpm (desde 6,4 s) → upbeat 100 bpm desde 14,2 s; baja 8 dB en cada frase. Efectos: splat del helado 0,58 (pop); pasos 3,6; cono de cuerno 5,3-5,5 (sparkle+chime); saltitos 7,4-9,5; carrera y abrazo 11,0-12,3; chime 14,3.',
              'GANCHO: fotograma 0 (primer plano llorando). GOLPE: segundo 0,58 (la bola se estampa). GIRO: segundo 5,3 (la madre se pone el cono de cuerno). FINAL: segundo 14,2 (mismo encuadre del 0, feliz con el helado). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/di', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_di.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/di')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
