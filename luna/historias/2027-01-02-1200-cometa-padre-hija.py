"""2 ene 12:00 · EMOCIONAL narrada: «La cometa». 17 s. Fotograma 0 = primer plano de la hija LLORANDO (zoom 3,9, lágrimas) con el hilo de su cometa tenso hacia el borde derecho.
GOLPE a 0,58 s: la cometa se estampa contra un árbol fuera de cuadro, el hilo pega un tirón y la levanta del suelo; el hilo queda flojo. Su padre lanza una pelota y luego su gorra: las dos se quedan en el árbol.
GIRO a 10,0 s: una ráfaga sacude el árbol; la pelota y la gorra le caen en la cabeza a su padre y la cometa baja planeando a las manos de la hija. Último plano = encuadre del fotograma 0, feliz, con la cometa en brazos.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-02-1200-cometa-padre-hija.py [stills t... | hoja | final]"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
sp = importlib.util.spec_from_file_location('hel', os.path.join(HERE, '2027-01-01-2100-helado-madre-hija.py'))
HE = importlib.util.module_from_spec(sp); sp.loader.exec_module(HE)
hw, hija, tear2, INKC, SH = HE.hw, HE.hija, HE.tear2, HE.INKC, HE.SH
DUR = 17.0
NAME = '2027-01-02-1200-cometa-padre-hija'
HX, PXP = 500, 735
TREE = 880
KITE_S = (TREE - 25, FLOOR - 500)     # donde queda la cometa en el árbol
BALL_S = (TREE + 30, FLOOR - 430)
CAP_S = (TREE - 70, FLOOR - 450)
LINES = [
    (0.85, 2.40, 'HIJA', '¡Se fue mi cometa!', 'primer plano de la hija llorando; el hilo de su cometa acaba de dar un tirón hacia el borde y la ha levantado del suelo (tirón a 0,58 s)', 'llorona, con hipo, voz de niña'),
    (3.40, 4.80, 'PADRE', 'Tengo una pelota.', 'el padre, bajo el árbol, coge una pelota del suelo para tirarla a la cometa enganchada arriba', 'pícaro, muy seguro, voz de hombre'),
    (5.60, 7.05, 'HIJA', 'Papá, eso no ayuda.', 'la pelota se ha quedado también en el árbol; el padre se quita la gorra para tirarla', 'llorona pero con guasa, voz de niña'),
    (8.40, 9.85, 'PADRE', 'Me quedé sin munición.', 'la gorra está en el árbol también; el padre, despeinado, se palpa los bolsillos vacíos', 'resignado, voz de hombre'),
    (11.30, 12.80, 'HIJA', '¡Bajó la cometa!', 'la cometa ha bajado planeando a sus manos; a su padre le han caído la pelota y la gorra en la cabeza', 'feliz, voz de niña'),
    (14.30, 16.30, 'HIJA', 'Mi papá, el mejor lanzador.', 'primer plano final (encuadre del fotograma 0): feliz, abrazada a su cometa', 'tierna, orgullosa'),
]

def camw(ctx, z, cx, floor_screen): camera(ctx, z, cx, floor_screen)

def kite(ctx, x, y, s=1.0, rot=0.0, t=0.0, tail=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if tail:
        ctx.move_to(0, 70)
        for i in range(1, 7): ctx.line_to(math.sin(t * 6 + i) * 16, 70 + i * 24)
        ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
        for i in (2, 4, 6): circle(ctx, math.sin(t * 6 + i) * 16, 70 + i * 24, 9, hexc('#ff4f7a' if i % 4 else '#ffd84d'))
    for pts, col in (([(0, -52), (36, 0), (0, 0)], '#ff4f7a'), ([(0, -52), (-36, 0), (0, 0)], '#ffd84d'), ([(36, 0), (0, 72), (0, 0)], '#ffd84d'), ([(-36, 0), (0, 72), (0, 0)], '#ff4f7a')):
        ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2]); ctx.close_path(); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.move_to(0, -52); ctx.line_to(36, 0); ctx.line_to(0, 72); ctx.line_to(-36, 0); ctx.close_path(); ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    limb(ctx, [(0, -52), (0, 72)], 4, INKC); limb(ctx, [(-36, 0), (36, 0)], 4, INKC)
    ctx.restore()

def ball(ctx, x, y, r=30, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); circle(ctx, 0, 0, r, hexc('#ffffff'))
    for dx, dy in ((0, 0), (r * 0.62, -r * 0.3), (-r * 0.62, -r * 0.3), (r * 0.38, r * 0.58), (-r * 0.38, r * 0.58)): circle(ctx, dx, dy, r * 0.26, hexc('#3a2630'))
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke(); ctx.restore()

def cap(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.arc(0, 0, 46, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgba(*hexc('#2f8fbf')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.32); ctx.translate(46, 0); ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc('#2f8fbf')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    circle(ctx, 0, -46, 6, hexc('#ffd84d')); ctx.restore()

def arc(a, b, h, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k) - h * 4 * k * (1 - k))

def string_slack(ctx, p0, p1, sag, col=INKC, w=4):
    mx, my = (p0[0] + p1[0]) / 2, max(p0[1], p1[1]) + sag
    ctx.move_to(*p0); ctx.curve_to(p0[0] + (mx - p0[0]) * 0.6, my, p1[0] - (p1[0] - mx) * 0.6, my, *p1)
    ctx.set_line_width(w); ctx.set_source_rgba(*hexc(col)); ctx.stroke()

def sparks(ctx, x, y, t, t0, n=6, R=90):
    k = seg(t, t0, t0 + 0.3)
    if k <= 0 or t > t0 + 0.6: return
    for i in range(n): star(ctx, x + math.cos(i * 6.283 / n) * R * k, y + math.sin(i * 6.283 / n) * R * k, 12, hexc('#ffd84d', 1 - seg(t, t0 + 0.3, t0 + 0.6)))

def f0_scene(ctx, t, happy):
    """Encuadre del fotograma 0 (y del bucle): hija en primer plano con la cometa por el borde derecho."""
    jump = 0.0
    if not happy and 0.58 < t < 0.9: jump = 34 * math.sin(math.pi * (t - 0.58) / 0.32)
    hs, P = hija(ctx, t, y=FLOOR - jump, face='happy' if happy else 'sad', blink=blinkat(t, 2.4, 0.3) if happy else False,
                 tear=0 if happy else t * 1.4 + 0.2, shake=0 if happy else math.sin(t * 9) * 3,
                 hL=(-52, -112), hR=((56, -100) if happy else (98, -150 + (jump * 0.0))), rel=False)
    if not happy:
        (hx, hy), hr = hw(P); tear2(ctx, hx - 26, hy + hr * 0.45, t * 1.4 + 0.6)
        hand = hs[1]
        circle(ctx, hand[0], hand[1], 16, hexc('#e8455f'))
        if t < 0.58:
            far = (HX + 420, FLOOR - 470 + 0); ctx.move_to(hand[0], hand[1]); ctx.line_to(*far); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
        else:
            string_slack(ctx, hand, (HX + 330, FLOOR - 120 - 150 * (1 - seg(t, 0.6, 1.0))), 60 + 40 * math.sin(t * 7) * (1 - seg(t, 0.6, 1.6)))
        if 0.58 <= t < 1.1: sparks(ctx, HX + 150, FLOOR - 190, t, 0.58, 6, 70)
    else:
        (hx, hy), hr = hw(P)
        kite(ctx, hs[1][0] + 20, hs[1][1] - 20, 0.95, 0.35, t, tail=True)
    return hs

def body_p(ctx, t, x, **kw):
    P = dict(kind='padre', x=x, rel=False); P.update(kw)
    return person(ctx, P), P

def frame(ctx, t):
    ctx.save()
    if t < 3.4:           # GANCHO: llanto en primer plano; tirón del hilo a 0,58 s
        z = lerp(3.9, 2.7, seg(t, 0.7, 3.4)); ys = lerp(470, 560, seg(t, 0.7, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - (t - 0.58) / 0.4) if 0.58 < t < 0.98 else 0
        HE.cam(ctx, z, HX + sh, ys); park(ctx, t)
        f0_scene(ctx, t, False)
    elif t < 12.4:        # plano general: padre, hija y árbol con la cometa enganchada
        lt = t - 3.4
        z = lerp(1.85, 1.95, seg(t, 3.4, 10.0)) if t < 10.0 else lerp(1.95, 2.1, seg(t, 10.0, 11.4)); cxw = 690 if t < 10.0 else lerp(690, 640, seg(t, 10.0, 11.4))
        camw(ctx, z, cxw, 1390 if t < 10.0 else lerp(1390, 1420, seg(t, 10.0, 11.4))); park(ctx, t)
        if not (t >= 10.0): string_slack(ctx, (HX + 98, FLOOR - 150), (KITE_S[0] - 6, KITE_S[1] + 55), 150 - 40 * seg(t, 3.4, 5.0), col='#3a2630', w=3)
        # --- tirada de pelota ---
        pick = seg(t, 3.6, 4.1); thr = t >= 4.6; landed = t >= 5.1
        cap_off = t >= 6.3                       # se quita la gorra y la lanza a 6,6
        capthr = t >= 6.7; caplanded = t >= 7.2
        gust = t >= 10.0
        shake = math.sin(t * 40) * 7 * seg(t, 10.0, 10.2) * (1 - seg(t, 10.6, 11.2)) if gust else 0
        # padre
        kneel = seg(t, 3.5, 3.9) * (1 - seg(t, 4.2, 4.5)) * 0.5
        hold_ball = 3.9 <= t < 4.6
        throw_k = seg(t, 4.45, 4.62)
        bx_w, by_w = PXP - 75, FLOOR - 35
        handR = (-75, -70) if t < 3.9 else ((0, -110) if hold_ball else None)
        if t < 3.6: hrp = (40, -170); hlp = (-50, -160)
        elif t < 3.9: hrp = (lerp(40, -75, pick), lerp(-170, -70, pick)); hlp = (-50, -140)
        elif t < 4.45: hrp = (lerp(-75, 80, seg(t, 3.9, 4.3)), lerp(-70, -320, seg(t, 3.9, 4.3))); hlp = (-50, -160)
        elif t < 4.9: hrp = (lerp(80, 120, throw_k), lerp(-320, -380, throw_k)); hlp = (-50, -170)
        elif t < 6.3: hrp = (60, -170); hlp = (-55, -165)
        elif t < 6.7: k2 = seg(t, 6.3, 6.5); hrp = (lerp(60, 10, k2), lerp(-170, -432, k2)); hlp = (-50, -165)
        elif t < 7.0: hrp = (lerp(-5, 120, seg(t, 6.6, 6.75)), lerp(-430, -390, seg(t, 6.6, 6.75))); hlp = (-50, -165)
        elif t < 8.6: hrp = (60, -170); hlp = (-55, -165)
        elif t < 9.9: pat = math.sin(t * 9) * 12; hrp = (45, -170 + pat); hlp = (-48, -170 - pat)
        else: hrp = (60, -170); hlp = (-55, -165)
        bonk = seg(t, 10.55, 10.7) * (1 - seg(t, 10.9, 11.3))
        pface = 'wow' if (t < 3.6 or 5.0 < t < 5.5) else ('determined' if t < 7.0 else ('sad' if t < 10.0 else ('wow' if t < 10.7 else ('sad' if t < 11.5 else 'happy'))))
        hp = (hrp, hlp)
        hs_p, PP = body_p(ctx, t, PXP, crouch=kneel, face=pface, look=-0.4, blink=blinkat(t, 3.1, 0.5), hR=hrp, hL=hlp)
        (pcx, pcy), pcr = hw(PP)
        if t < 6.3: cap(ctx, pcx - 2, pcy - pcr * 0.92, 1.0, 0.0)
        if t < 3.9: ball(ctx, bx_w, by_w, 30, t)
        elif hold_ball: ball(ctx, PXP + hrp[0], FLOOR + hrp[1] - 12, 30, t * 2)
        # bola en vuelo / clavada
        if 4.6 <= t < 5.1: p = arc((PXP + 110, FLOOR - 390), BALL_S, 260, (t - 4.6) / 0.5); ball(ctx, p[0], p[1], 30, t * 14)
        elif t >= 5.1 and not gust: ball(ctx, BALL_S[0] + 2 * math.sin(t * 5), BALL_S[1], 30, 0.4)
        if 6.7 <= t < 7.2: p = arc((PXP + 120, FLOOR - 390), CAP_S, 200, (t - 6.7) / 0.5); cap(ctx, p[0], p[1], 1.0, (t - 6.7) * 20)
        elif t >= 7.2 and not gust: cap(ctx, CAP_S[0], CAP_S[1], 1.0, 0.3 + 0.03 * math.sin(t * 4))
        if 5.1 <= t < 5.6: sparks(ctx, BALL_S[0], BALL_S[1], t, 5.1, 5, 60)
        if 7.2 <= t < 7.7: sparks(ctx, CAP_S[0], CAP_S[1], t, 7.2, 5, 60)
        # cometa enganchada + hilo
        hand_h = (HX - 10, FLOOR - 118)
        if not gust: kite(ctx, KITE_S[0], KITE_S[1], 1.0, -0.4 + 0.05 * math.sin(t * 3), t)
        # hija
        cry = t < 10.7
        lookh = 0.7
        hs_h, PH = hija(ctx, t, face='sad' if cry else 'wow' if t < 11.6 else 'happy', tear=(t * 1.3 if cry else 0), look=lookh, shake=shake * 0.3,
                        hL=(-52, -112), hR=(98, -150), rel=False) if t < 10.9 else (None, None)
        if PH is not None:
            circle(ctx, hs_h[1][0], hs_h[1][1], 14, hexc('#e8455f'))
        # ráfaga: cae todo
        if gust:
            kk = seg(t, 10.0, 11.0)
            kp = (lerp(KITE_S[0], HX + 20, kk) , lerp(KITE_S[1], FLOOR - 170, kk) - 220 * math.sin(math.pi * kk) * 0.0 - 170 * (1 - kk) * math.sin(kk * 3.0))
            if t >= 10.9: kp = (HX + 20, FLOOR - 170)
            kite(ctx, kp[0], kp[1], 1.0, (-0.4 * (1 - kk)) + math.sin(t * 9) * 0.25 * (1 - kk), t)
            fb = max(0.0, (t - 10.1) / 0.5)
            if fb < 1: p = (lerp(BALL_S[0], PXP + 10, fb), lerp(BALL_S[1], pcy - pcr * 1.05, fb * fb)); ball(ctx, p[0], p[1], 30, t * 10)
            elif t < 11.5: ball(ctx, PXP + 10 + (t - 10.6) * 160, pcy - pcr * 1.05 + 250 * (1 - math.cos((t - 10.6) * 5)) * 0.2 + 30 * (t - 10.6), 30, t * 9) if False else ball(ctx, PXP + 70 + (t - 10.6) * 90, FLOOR - 32 - 40 * abs(math.sin((t - 10.6) * 7)) * (1 - seg(t, 10.6, 11.6)), 30, t * 9)
            else: ball(ctx, PXP + 70 + 0.9 * 90, FLOOR - 32, 30, 0.2)
            fc = max(0.0, (t - 10.4) / 0.5)
            if fc < 1: p = (lerp(CAP_S[0], PXP - 6, fc), lerp(CAP_S[1], pcy - pcr * 0.92, fc * fc)); cap(ctx, p[0], p[1], 1.0, fc * 6)
            else: cap(ctx, PXP - 6, pcy - pcr * 0.92 + 4 * math.sin((t - 10.9) * 14) * (1 - seg(t, 10.9, 11.6)), 1.0, 0.25 * (1 - seg(t, 10.9, 11.6)))
            if t >= 10.9:
                PH2 = dict(kind='nieta', x=HX, s=SH, rel=False, face='happy' if t > 11.3 else 'wow', blink=blinkat(t, 2.2, 0.3), tear=0, look=0.6, hL=(-30, -118), hR=(42, -118))
                person(ctx, PH2)
                kite(ctx, HX + 6, FLOOR - 150, 0.85, 0.35 + 0.05 * math.sin(t * 6), t, tail=True)
            if 10.5 <= t < 11.1: sparks(ctx, pcx, pcy - pcr * 1.4, t, 10.5, 6, 80)
            # hojas por la ráfaga
            for i in range(7):
                q = ((t - 10.0) * 0.7 + i / 7) % 1.0; a = i * 0.9
                circle(ctx, TREE - 150 + q * 520 + math.sin(t * 5 + a) * 25, FLOOR - 620 + q * 260 + math.sin(t * 7 + a) * 40, 9, hexc('#3fae6a', 1 - q))
        if t >= 12.4 or False: pass
    elif t < 14.2:        # abrazo con su padre
        lt = t - 12.4
        camw(ctx, 2.0, 640, 1320); park(ctx, t)
        hx_ = lerp(HX + 20, PXP - 95, ease((lt - 0.1) / 0.9)); moving = 0.1 < lt < 1.0
        hug = seg(lt, 1.0, 1.3)
        person(ctx, dict(kind='padre', x=PXP, crouch=0.5, face='happy', look=-0.6, blink=blinkat(t, 3.1, 0.5), hL=(lerp(-50, -80, hug), lerp(-165, -150, hug)), hR=(lerp(60, 0, hug), lerp(-165, -165, hug)), rel=False))
        ball(ctx, PXP + 70 + 0.9 * 90, FLOOR - 32, 30, 0.2)
        hs, P = hija(ctx, t, x=hx_, walk=(t * 9 if moving else None), face='happy', blink=blinkat(t, 2.2, 0.3), look=1.0, hL=(lerp(-30, -58, hug), lerp(-118, -150, hug)), hR=(lerp(42, 62, hug), lerp(-118, -130, hug)), rel=False)
        kite(ctx, hs[1][0] - 20 * hug, hs[1][1] - 6, 0.8, 0.35, t, tail=True)
        if hug > 0.9:
            for i in range(6):
                q = ((lt - 1.3) * 1.1 + i / 6) % 1.0; heart(ctx, PXP - 120 + i * 40, FLOOR - 520 - q * 200, 14, hexc('#ff4f7a', 1 - q))
    else:                 # BUCLE: encuadre del fotograma 0, ahora feliz, con la cometa en brazos
        lt = t - 14.2
        z = lerp(2.7, 3.9, seg(lt, 0, 0.7)) - 0.15 * seg(lt, 1.0, 2.8); HE.cam(ctx, z, HX, lerp(560, 470, seg(lt, 0, 0.7))); park(ctx, t)
        f0_scene(ctx, t, True)
        if lt > 0.8:
            for i in range(5):
                q = ((lt - 0.8) * 0.55 + i / 5) % 1.0; heart(ctx, HX + 92 + (i % 2) * 24, FLOOR - 60 - q * 230, 14, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 12.4, 14.2)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=41)
    s.song(mood='calm', chords='warm', bpm=84, t0=0, dur=9.8)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=9.8, dur=4.4)
    s.song(mood='tender', chords='hope', bpm=88, t0=14.2)
    voz.duck(s, LINES)
    for n, at, g in (('swoosh', 0.3, .08), ('pop', 0.58, .2), ('thud', 0.9, .1), ('step', 3.6, .08), ('swoosh', 4.6, .1), ('pop', 5.1, .16), ('swoosh', 6.7, .1), ('pop', 7.2, .14),
                     ('swoosh', 10.0, .12), ('thud', 10.55, .16), ('thud', 10.85, .14), ('sparkle', 11.0, .14), ('chime', 11.1, .12), ('step', 12.6, .08), ('step', 13.0, .08), ('sparkle', 13.3, .12), ('chime', 14.3, .18), ('sparkle', 15.6, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'EMOCIONAL narrada · «La cometa»', DUR, LINES,
              {'HIJA': 'voz de NIÑA pequeña (llorona al principio, luego alegre)', 'PADRE': 'voz de HOMBRE, pícaro y seguro de sí mismo'},
              'MÚSICA: calm/warm 84 bpm → upbeat 100 bpm (desde 9,8 s) → tender 88 bpm desde 14,2 s; baja 8 dB en cada frase. Efectos: tirón del hilo 0,58 (pop); pelota 4,6-5,1; gorra 6,7-7,2; ráfaga 10,0; golpes en la cabeza del padre 10,55 y 10,85; sparkle de la cometa 11,0; abrazo 13,0; chime 14,3.',
              'GANCHO: fotograma 0 (primer plano llorando con el hilo tenso). GOLPE: segundo 0,58 (tirón del hilo). GIRO: segundo 10,0 (ráfaga: cae todo). FINAL: segundo 14,2 (mismo encuadre del 0, feliz con la cometa). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/co', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_co.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/co')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
