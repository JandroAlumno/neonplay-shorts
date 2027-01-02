"""3 ene 21:00 · EMOCIONAL narrada: «El muñeco de nieve». 17 s. Fotograma 0 = primer plano de la hija LLORANDO (zoom 3,9, lágrimas) con el muñeco de nieve en el borde derecho.
GOLPE a 0,5 s: la cabeza del muñeco resbala, cae rodando y se queda en un montón de nieve. La madre se la pone otra vez, se cae otra vez (5,5 s). GIRO a 8,6-10 s: la madre saca la zanahoria de la cabeza,
se esconde detrás del cuerpo del muñeco y asoma su propia cabeza con la zanahoria de nariz. Último plano = encuadre del fotograma 0, feliz, con la madre de cabeza del muñeco.
Sin voz ni subtítulos: la voz la pone Jandrito con _guion.txt.
Render:  python3 luna/historias/2027-01-03-2100-muneco-nieve-madre-hija.py [stills t... | hoja | final]"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from lib2d import *
import voz
sp = importlib.util.spec_from_file_location('hel', os.path.join(HERE, '2027-01-01-2100-helado-madre-hija.py'))
HE = importlib.util.module_from_spec(sp); sp.loader.exec_module(HE)
hw, hija, tear2, INKC, SH, cam = HE.hw, HE.hija, HE.tear2, HE.INKC, HE.SH, HE.cam
DUR = 17.0
NAME = '2027-01-03-2100-muneco-nieve-madre-hija'
HX, SX = 500, 650
BODY_R, HEAD_R = 100, 58
MY = 80
HEAD_ON = (SX, FLOOR - 242)
PILE = (860, FLOOR - 122)
LINES = [
    (0.85, 2.45, 'HIJA', '¡Se cayó mi muñeco!', 'primer plano de la hija llorando; la cabeza del muñeco de nieve acaba de resbalar y rodar fuera de cuadro (0,5 s)', 'llorona, con hipo, voz de niña'),
    (3.60, 5.00, 'MADRE', 'Yo lo arreglo, cariño.', 'la madre llega, coge la cabeza del montón de nieve y se la lleva hacia el cuerpo', 'dulce, cercana, voz de mujer'),
    (6.00, 7.60, 'HIJA', 'Se volvió a caer.', 'la cabeza se ha vuelto a caer al montón de nieve (5,5 s); la madre la mira y le quita la zanahoria', 'llorona pero con guasa, voz de niña'),
    (8.60, 10.20, 'MADRE', 'Hoy el muñeco soy yo.', 'la madre se esconde detrás del cuerpo del muñeco y asoma su cabeza con la zanahoria de nariz', 'pícara, muy en serio, voz de mujer'),
    (11.30, 12.90, 'HIJA', '¡Nariz de zanahoria!', 'la hija ríe y se acerca al muñeco señalando la nariz', 'alegre, voz de niña'),
    (14.10, 15.90, 'HIJA', 'Mi mamá, el mejor muñeco.', 'primer plano final (encuadre del fotograma 0): feliz, con su madre de cabeza del muñeco en el borde', 'tierna, orgullosa'),
]

def snow(ctx, t):
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#f2f8ff')); ctx.fill()
    ctx.save(); ctx.translate(540, FLOOR + 140); ctx.scale(1, 0.18); circle(ctx, 0, 0, 700, hexc('#dfeaf7')); ctx.restore()
    for i in range(26):
        q = ((t * 0.18 + i * 0.137) % 1.0)
        circle(ctx, ((i * 211) % 1500) - 250 + math.sin(t * 2 + i) * 20, FLOOR - 900 + q * 1000, 5 + (i % 3) * 2, hexc('#ffffff', 0.9))

def pile(ctx):
    ctx.save(); ctx.translate(PILE[0], FLOOR + 6); ctx.scale(1, 0.62); ctx.arc(0, 0, 112, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#8fb0cf')); ctx.stroke()

def body(ctx, arms=True):
    if arms:
        for sg in (-1, 1): limb(ctx, [(SX + sg * 90, FLOOR - 130), (SX + sg * 170, FLOOR - 190), (SX + sg * 200, FLOOR - 180)], 8, '#7a4a2a')
    circle(ctx, SX, FLOOR - BODY_R, BODY_R, hexc('#ffffff'))
    ctx.arc(SX, FLOOR - BODY_R, BODY_R, 0, 2 * math.pi); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#8fb0cf')); ctx.stroke()
    for dy in (-140, -100, -60): circle(ctx, SX, FLOOR + dy, 8, hexc('#3a2630'))
    rrect_ = BO_rrect
    rrect_(ctx, SX - 80, FLOOR - 214, 160, 30, 14); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()
    rrect_(ctx, SX + 36, FLOOR - 196, 28, 84, 10); ctx.set_source_rgba(*hexc('#e8455f')); ctx.fill_preserve(); ctx.stroke()

def BO_rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def carrot(ctx, x, y, s=1.0):
    ctx.move_to(x, y - 8 * s); ctx.line_to(x + 46 * s, y + 2 * s); ctx.line_to(x, y + 9 * s); ctx.close_path()
    ctx.set_source_rgba(*hexc('#ff8a1f')); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INKC)); ctx.stroke()

def head(ctx, x, y, rot=0.0, nose=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    circle(ctx, 0, 0, HEAD_R, hexc('#ffffff')); ctx.arc(0, 0, HEAD_R, 0, 2 * math.pi); ctx.set_line_width(6); ctx.set_source_rgba(*hexc('#8fb0cf')); ctx.stroke()
    for sx in (-1, 1): circle(ctx, sx * 17, -10, 6, hexc('#3a2630'))
    for i in range(5): circle(ctx, math.cos(0.5 + i * 0.55) * 26, 22 + math.sin(0.5 + i * 0.55) * 4, 3.5, hexc('#3a2630'))
    if nose: carrot(ctx, -2, 4, 0.85)
    ctx.restore()

def head_pos(t):
    """(x, y, rot, nose) de la cabeza del muñeco."""
    if t < 0.5: return HEAD_ON[0] + 2 * math.sin(t * 26) * seg(t, 0.2, 0.5), HEAD_ON[1], 0.0, True
    if t < 1.05:
        k = (t - 0.5) / 0.55; return lerp(HEAD_ON[0], PILE[0], k), lerp(HEAD_ON[1], PILE[1], k) - 90 * 4 * k * (1 - k), k * 5, True
    if t < 4.0: return PILE[0], PILE[1] + 2 * math.sin((t - 1.05) * 9) * math.exp(-(t - 1.05) * 3), 5.0, True
    if t < 4.6: k = seg(t, 4.0, 4.6); return lerp(PILE[0], 930, k), lerp(PILE[1], FLOOR - 270, k), lerp(5.0, 0.0, k), True
    if t < 5.3: k = seg(t, 4.6, 5.3); return lerp(930, HEAD_ON[0], k), lerp(FLOOR - 270, HEAD_ON[1], k), 0.0, True
    if t < 5.5: return HEAD_ON[0], HEAD_ON[1], 0.05 * math.sin(t * 40), True
    if t < 6.05:
        k = (t - 5.5) / 0.55; return lerp(HEAD_ON[0], PILE[0], k), lerp(HEAD_ON[1], PILE[1], k) - 80 * 4 * k * (1 - k), k * 5, True
    if t < 6.9: return PILE[0], PILE[1], 5.0, True
    return PILE[0], PILE[1], 5.0, False

def mx_(t):
    if t < 3.4: return 1400
    if t < 4.0: return lerp(1400, 960, seg(t, 3.4, 4.0))
    if t < 4.6: return 960
    if t < 5.2: return lerp(960, 790, seg(t, 4.6, 5.2))
    if t < 7.3: return 790
    if t < 8.7: return lerp(790, SX, seg(t, 7.3, 8.7))
    return SX

def f0_scene(ctx, t, happy):
    hs, P = hija(ctx, t, face='happy' if happy else 'sad', blink=blinkat(t, 2.4, 0.3) if happy else False,
                 tear=0 if happy else t * 1.4 + 0.2, shake=0 if happy else math.sin(t * 9) * 3, hL=(-52, -112), hR=(60, -100), rel=False)
    if not happy:
        (hx, hy), hr = hw(P); tear2(ctx, hx - 26, hy + hr * 0.45, t * 1.4 + 0.6)
    return hs

def madre_head(ctx, t, face='smile', look=-0.8):
    """La madre escondida detrás del cuerpo: solo asoma la cabeza (recortada a la altura del suelo)."""
    ctx.save(); ctx.rectangle(-900, -900, 3000, FLOOR + 899); ctx.clip()
    PM = dict(kind='madre', x=SX, y=FLOOR + MY, face=face, look=look, blink=blinkat(t, 2.7, 0.8), hL=(-20, -100), hR=(20, -100), rel=False)
    person(ctx, PM); ctx.restore()
    (mhx, mhy), mhr = hw(PM)
    return mhx, mhy, mhr

def frame(ctx, t):
    ctx.save()
    if t < 3.4:
        z = lerp(3.9, 2.4, seg(t, 0.7, 3.4)); ys = lerp(400, 560, seg(t, 0.7, 3.4)); cx = lerp(HX + 50, 620, seg(t, 0.7, 3.4))
        sh = math.sin(t * 70) * 8 * clamp(1 - (t - 0.5) / 0.4) if 0.5 < t < 0.9 else 0
        cam(ctx, z, cx + sh, ys); park(ctx, t); snow(ctx, t); pile(ctx)
        body(ctx); hx_, hy_, hr_, nose = head_pos(t); head(ctx, hx_, hy_, hr_, nose)
        f0_scene(ctx, t, False)
        if 0.5 <= t < 0.9:
            for i in range(5): circle(ctx, SX + 20 + math.cos(i * 1.3) * 90 * seg(t, 0.5, 0.8), FLOOR - 200 + math.sin(i * 1.3) * 50 * seg(t, 0.5, 0.8), 11, (1, 1, 1, 1 - seg(t, 0.7, 0.9)))
    elif t < 11.0:
        cam(ctx, 1.7, 700, 640); park(ctx, t); snow(ctx, t); pile(ctx)
        hx_, hy_, hr_, nose = head_pos(t)
        hija_face = 'sad' if t < 7.4 else ('wow' if t < 10.3 else 'happy')
        hija(ctx, t, face=hija_face, tear=(t * 1.3 if t < 7.4 else 0), look=0.8, hL=(-52, -112), hR=(60, -100), rel=False)
        if 3.4 <= t < 8.7 or t < 3.4:
            mx = mx_(t)
            carrying = 4.0 <= t < 5.3
            bend = 0.6 * (seg(t, 3.9, 4.2) * (1 - seg(t, 4.4, 4.7))) + 0.6 * (seg(t, 6.3, 6.6) * (1 - seg(t, 7.0, 7.3)))
            hL = (-60, -120); hR = (70, -120)
            if 3.9 <= t < 5.4: hL = (hx_ - mx + 10, hy_ - FLOOR + 50)
            elif 6.3 <= t < 7.3: hR = (PILE[0] - mx - 35, PILE[1] - FLOOR + 10) if t < 6.95 else (lerp(PILE[0] - mx - 35, 60, seg(t, 6.95, 7.3)), lerp(PILE[1] - FLOOR + 10, -170, seg(t, 6.95, 7.3)))
            elif t >= 7.3: hR = (60, -170)
            face = 'wow' if 5.4 < t < 6.2 else ('determined' if 6.2 <= t < 8.0 else ('smile' if t >= 8.0 else 'happy'))
            moving = (3.4 < t < 4.0) or (4.6 < t < 5.2) or (7.3 < t < 8.7)
            person(ctx, dict(kind='madre', x=mx, crouch=bend, walk=(t * 9 if moving else None), face=face, look=-0.7, blink=blinkat(t, 2.7, 0.8),
                             hL=hL, hR=hR, rel=False))
            if t >= 6.95 and t < 8.9: carrot(ctx, mx + hR[0] - 6, FLOOR + hR[1] - 6, 0.85)
        if t >= 8.7:
            sink = seg(t, 8.7, 9.4)
            PMh = dict(kind='madre', x=SX, y=FLOOR + MY * sink, face='smile', look=-0.8, blink=blinkat(t, 2.7, 0.8), hL=(-20, -100), hR=(20, -100), rel=False)
            ctx.save(); ctx.rectangle(-900, -900, 3000, FLOOR + 899); ctx.clip(); person(ctx, PMh); ctx.restore()
        body(ctx)
        if t < 5.3 or t >= 5.3: head(ctx, hx_, hy_, hr_, nose) if t < 8.7 else None
        if t >= 8.7:
            (mhx, mhy), mhr = hw(dict(kind='madre', x=SX, y=FLOOR + MY * seg(t, 8.7, 9.4)))
            if t >= 9.4: carrot(ctx, mhx + mhr * 0.05, mhy + mhr * 0.2, 0.9)
            head(ctx, hx_, hy_, hr_, False)
        if 5.5 <= t < 6.0:
            for i in range(4): circle(ctx, PILE[0] + math.cos(i * 1.6) * 70 * seg(t, 5.9, 6.2), PILE[1] + 40 + math.sin(i * 1.6) * 20, 9, (1, 1, 1, 1 - seg(t, 6.0, 6.3)))
    elif t < 14.0:
        lt = t - 11.0
        cam(ctx, 2.2, 620, 640); park(ctx, t); snow(ctx, t); pile(ctx)
        hx_, hy_, hr_, nose = head_pos(t); head(ctx, hx_, hy_, hr_, False)
        px = lerp(HX, 505, seg(lt, 0.7, 1.6)); moving = 0.7 < lt < 1.6
        jump = abs(math.sin(lt * 7)) * 30 * (1 - seg(lt, 0.6, 0.8)) if lt < 0.8 else 0
        hija(ctx, t, x=px, y=FLOOR - jump, walk=(t * 9 if moving else None), face='happy', blink=blinkat(t, 2.2, 0.3), look=1.0,
             hL=(-52, -112), hR=(lerp(98, 70, seg(lt, 1.5, 1.9)), lerp(-150, -110, seg(lt, 1.5, 1.9))), rel=False)
        mhx, mhy, mhr = madre_head(ctx, t, 'smile', -0.8)
        body(ctx); carrot(ctx, mhx + mhr * 0.05, mhy + mhr * 0.2, 0.9)
        if lt > 1.6:
            for i in range(6):
                q = ((lt - 1.6) * 1.1 + i / 6) % 1.0; heart(ctx, HX - 40 + (i % 3) * 30, FLOOR - 470 - q * 200, 14, hexc('#ff4f7a', 1 - q))
    else:
        lt = t - 14.0
        z = lerp(2.4, 3.9, seg(lt, 0, 0.7)) - 0.15 * seg(lt, 1.0, 2.8); cam(ctx, z, lerp(620, HX + 50, seg(lt, 0, 0.7)), lerp(560, 400, seg(lt, 0, 0.7)))
        park(ctx, t); snow(ctx, t); pile(ctx)
        f0_scene(ctx, t, True)
        mhx, mhy, mhr = madre_head(ctx, t, 'smile', -0.8)
        body(ctx); carrot(ctx, mhx + mhr * 0.05, mhy + mhr * 0.2, 0.9)
        if lt > 0.8:
            for i in range(5):
                q = ((lt - 0.8) * 0.55 + i / 5) % 1.0; heart(ctx, HX - 150 + (i % 2) * 24, FLOOR - 200 - q * 230, 14, hexc('#ff4f7a', 1 - q))
    ctx.restore()
    flash(ctx, t, (3.4, 11.0, 14.0)); vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=47)
    s.song(mood='calm', chords='warm', bpm=82, t0=0, dur=8.6)
    s.song(mood='tender', chords='hope', bpm=90, t0=8.6, dur=5.6)
    s.song(mood='upbeat', chords='hope', bpm=100, t0=14.2)
    voz.duck(s, LINES)
    for n, at, g in (('swoosh', 0.3, .08), ('pop', 0.5, .18), ('thud', 1.0, .1), ('step', 3.6, .08), ('swoosh', 5.0, .08), ('pop', 5.3, .1), ('thud', 6.0, .14), ('pop', 7.2, .1),
                     ('sparkle', 9.4, .14), ('chime', 9.6, .12), ('pop', 11.5, .1), ('step', 12.0, .08), ('sparkle', 12.6, .12), ('chime', 14.3, .18), ('sparkle', 15.6, .12)):
        s.sfx(n, at, g)
    s.save(path)

def write_script(base):
    voz.guion(base, 'EMOCIONAL narrada · «El muñeco de nieve»', DUR, LINES,
              {'HIJA': 'voz de NIÑA pequeña (llorona al principio, luego alegre)', 'MADRE': 'voz de MUJER, dulce y un poco pícara'},
              'MÚSICA: calm/warm 82 bpm → tender 90 bpm (desde 8,6 s) → upbeat 100 bpm desde 14,2 s; baja 8 dB en cada frase. Efectos: cabeza que resbala 0,5 (pop); cabeza al montón 1,0 y 6,0 (thud); pasos 3,6; cabeza en su sitio 5,3;\n'
              'madre asoma con la zanahoria 9,4-9,6 (sparkle+chime); risa y pasos 11,5-12,6; chime 14,3.',
              'GANCHO: fotograma 0 (primer plano llorando). GOLPE: segundo 0,5 (la cabeza resbala). GIRO: segundo 9,4 (la madre asoma como cabeza del muñeco). FINAL: segundo 14,0 (mismo encuadre del 0, feliz). PORTADA: segundo 0,6.\n')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    os.makedirs('/tmp/w', exist_ok=True)
    outdir = os.path.join(HERE, '..', '..', 'videos', 'luna'); os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills': render(frame, '/tmp/w/mu', DUR, stills=[float(x) for x in sys.argv[2:]])
    elif mode == 'hoja': contact_sheet(frame, DUR, '/tmp/w/hoja_mu.jpg', n=24, cols=6)
    else:
        write_script(base); voz.final(frame, base, DUR, audio, '/tmp/w/mu')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.6, base + '_portada.jpg')
