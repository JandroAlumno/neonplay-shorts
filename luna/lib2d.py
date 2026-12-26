"""Librería 2D de Luna en Pánico (historias sin palabras): personajes por piezas con cairo, escenarios,
partículas, síntesis de audio y render a MP4 a -14 LUFS. Ejemplo completo: luna/abuela_gym.py. Guía: luna/README.md.
"""
import math, random, subprocess, sys, wave, json, os
import numpy as np
import cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 30, 21.0
FLOOR = 1450

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))
def lerp(a, b, k): return a + (b - a) * k
def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def mix(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

# ---------------- personajes ----------------
KINDS = {
    'abuela': dict(hip=-130, sh=-272, hc=-338, hr=60, sdx=50, legw=26, armw=24, L1=76, L2=74, body='skirt', hair_style='bun',
                   glasses=True, legcol='skin', sleeve='top', brow='#8a7f86', buttons=True,
                   skin='#f3c6a5', top='#8e5bd6', bottom='#4a6fd1', shoe='#3b2b3a', hair='#d9dde6'),
    'chico': dict(hip=-140, sh=-300, hc=-362, hr=54, sdx=66, legw=32, armw=30, L1=80, L2=76, body='shorts', hair_style='short',
                  legcol='bottom', sleeve='skin',
                  skin='#c98d63', top='#2fbf9b', bottom='#3a3f55', shoe='#ffffff', hair='#1d1a22'),
    'nieta': dict(hip=-66, sh=-142, hc=-205, hr=60, sdx=34, legw=22, armw=19, L1=40, L2=38, body='dress', hair_style='pigtails',
                  legcol='bottom', sleeve='top', shadow=42,
                  skin='#f6cfb2', top='#ffc93c', bottom='#ff7aa8', shoe='#e8455f', hair='#6b3e26'),
    'padre': dict(hip=-140, sh=-300, hc=-362, hr=56, sdx=60, legw=30, armw=27, L1=80, L2=76, body='pants', hair_style='messy',
                  legcol='bottom', sleeve='top', stubble=True,
                  skin='#e2a98a', top='#5b7bb5', bottom='#4a6597', shoe='#d9dde6', hair='#3a2418'),
    'madre': dict(hip=-134, sh=-286, hc=-350, hr=56, sdx=50, legw=26, armw=23, L1=74, L2=72, body='pants', hair_style='long',
                  legcol='bottom', sleeve='top', lashes=True,
                  skin='#eab796', top='#e8455f', bottom='#2f3a66', shoe='#ffffff', hair='#5a3020'),
    'oficinista': dict(hip=-140, sh=-300, hc=-362, hr=55, sdx=60, legw=30, armw=26, L1=80, L2=76, body='pants', hair_style='short',
                       legcol='bottom', sleeve='top', tie='#e8455f', glasses=True,
                       skin='#d9a07a', top='#f4f6fb', bottom='#4b4f5c', shoe='#2b2b33', hair='#2b2b33'),
    'luna': dict(hip=-134, sh=-286, hc=-350, hr=58, sdx=50, legw=26, armw=24, L1=74, L2=72, body='pants', hair_style='bun',
                 legcol='bottom', sleeve='top', lashes=True, freckles=True, streak='#ff4fa3',
                 skin='#f2c4a4', top='#b9bcc6', bottom='#2a2f4a', shoe='#ff4fa3', hair='#4a2a1c'),
    'mujer': dict(hip=-134, sh=-286, hc=-350, hr=56, sdx=50, legw=26, armw=23, L1=74, L2=72, body='skirt', hair_style='long',
                  legcol='skin', sleeve='top', lashes=True,
                  skin='#b97b58', top='#2fbf9b', bottom='#ffc93c', shoe='#8a4b2f', hair='#1d1a22'),
    'hombre': dict(hip=-140, sh=-300, hc=-362, hr=55, sdx=60, legw=30, armw=27, L1=80, L2=76, body='pants', hair_style='short',
                   legcol='bottom', sleeve='top',
                   skin='#f0c3a0', top='#ff8a3d', bottom='#3a4f7a', shoe='#ffffff', hair='#c47a3a'),
}
KINDS['hija'] = KINDS['nieta']

def ik(S, T, L1, L2, bend):
    dx, dy = T[0] - S[0], T[1] - S[1]
    d = math.hypot(dx, dy); d = clamp(d, abs(L1 - L2) + 1, L1 + L2 - 0.5)
    base = math.atan2(dy, dx)
    a = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1))
    ang = base + bend * a
    E = (S[0] + L1 * math.cos(ang), S[1] + L1 * math.sin(ang))
    Hn = (S[0] + d * math.cos(base), S[1] + d * math.sin(base))
    return E, Hn

def limb(ctx, pts, w, col):
    ctx.set_source_rgba(*hexc(col)); ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def circle(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*col); ctx.fill()

def dumbbell(ctx, cx, cy, w, size=1.0, ang=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    limb(ctx, [(-w / 2, 0), (w / 2, 0)], 10 * size, '#c9ced8')
    for sx in (-1, 1):
        for i, (ph, pw) in enumerate([(70, 22), (54, 16)]):
            x = sx * (w / 2 - 8 - i * 20) - pw / 2
            ctx.rectangle(x, -ph * size / 2, pw, ph * size)
            ctx.set_source_rgba(*hexc('#2d2a35' if i == 0 else '#ff4fa3')); ctx.fill()
    ctx.restore()

def face(ctx, k, P, hc, hr):
    c = cfg(P)
    f = P.get('face', 'smile'); blink = P.get('blink', False); look = P.get('look', 0.0)
    ex = 22 * hr / 60; ey = hc - 4
    lx = look * 6
    # ojos
    for sx in (-1, 1):
        x = sx * ex + lx
        if blink and f not in ('strain', 'happy'):
            limb(ctx, [(x - 9, ey), (x + 9, ey)], 5, '#2b1d1d')
        elif f == 'strain':
            limb(ctx, [(x - sx * 9, ey - 8), (x + sx * 7, ey), (x - sx * 9, ey + 8)], 5, '#2b1d1d')
        elif f == 'happy':
            ctx.arc(x, ey + 4, 10, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(5)
            ctx.set_source_rgba(*hexc('#2b1d1d')); ctx.stroke()
        elif f == 'wow':
            circle(ctx, x, ey, 13, hexc('#ffffff')); circle(ctx, x + lx * 0.3, ey + 1, 7, hexc('#2b1d1d'))
        else:
            circle(ctx, x, ey, 8 * hr / 60, hexc('#2b1d1d')); circle(ctx, x + 3, ey - 3, 2.5, hexc('#ffffff'))
    if c.get('lashes') and not blink and f not in ('strain', 'happy'):
        for sx in (-1, 1): limb(ctx, [(sx * ex + lx + sx * 6, ey - 8), (sx * ex + lx + sx * 14, ey - 15)], 4, '#2b1d1d')
    if c.get('freckles'):
        for sx in (-1, 1):
            for j in range(3): circle(ctx, sx * (ex + 4 + j * 6) + lx, ey + 16 + (j % 2) * 5, 2.2, hexc('#b5714f', 0.8))
    if c.get('glasses'):
        for sx in (-1, 1):
            ctx.arc(sx * ex + lx, ey, 18, 0, 2 * math.pi); ctx.set_line_width(4)
            ctx.set_source_rgba(*hexc('#6b4b3a')); ctx.stroke()
        limb(ctx, [(-ex + lx + 18, ey), (ex + lx - 18, ey)], 4, '#6b4b3a')
    # cejas
    by = ey - 30 * hr / 60
    for sx in (-1, 1):
        x = sx * ex + lx
        if f in ('determined', 'strain'): pts = [(x - sx * 14, by + 5), (x + sx * 12, by - 5)]
        elif f == 'wow': pts = [(x - 12, by - 10), (x + 12, by - 10)]
        elif f == 'sad': pts = [(x - sx * 14, by - 7), (x + sx * 12, by + 4)]
        else: pts = [(x - 12, by - 2), (x + 12, by - 2)]
        limb(ctx, pts, 5, c.get('brow', '#2b1d1d'))
    # mejillas
    for sx in (-1, 1): circle(ctx, sx * (ex + 14) + lx, ey + 22, 10, hexc('#ff8a9a', 0.45))
    # boca
    my = hc + 26 * hr / 60
    if c.get('stubble'):
        ctx.arc(lx, my - 4, 26, 0.1 * math.pi, 0.9 * math.pi); ctx.set_line_width(14); ctx.set_source_rgba(0.2, 0.12, 0.1, 0.18); ctx.stroke()
    ctx.set_source_rgba(*hexc('#7a2e3a')); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if f == 'smile':
        ctx.arc(lx, my - 8, 14, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    elif f == 'wow':
        ctx.arc(lx, my, 8, 0, 2 * math.pi); ctx.fill()
    elif f == 'strain':
        ctx.rectangle(lx - 15, my - 6, 30, 12); ctx.set_source_rgba(*hexc('#ffffff')); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc('#7a2e3a')); ctx.stroke()
    elif f == 'happy':
        ctx.move_to(lx - 16, my - 6); ctx.arc(lx, my - 6, 16, 0, math.pi); ctx.close_path()
        ctx.set_source_rgba(*hexc('#7a2e3a')); ctx.fill()
    elif f == 'sad':
        ctx.arc(lx, my + 8, 12, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
    else:  # determined
        limb(ctx, [(lx - 12, my), (lx + 12, my - 2)], 5, '#7a2e3a')

def cfg(P):
    c = dict(KINDS[P['kind']]); c.update(P.get('colors', {})); return c

def hair_back(ctx, c, hr):
    st = c['hair_style']
    if st == 'long':
        ctx.move_to(-hr - 6, -10); ctx.curve_to(-hr - 14, 60, -hr - 6, 110, -hr + 10, 130)
        ctx.line_to(hr - 10, 130); ctx.curve_to(hr + 6, 110, hr + 14, 60, hr + 6, -10); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['hair'])); ctx.fill()
    elif st == 'pigtails':
        for sx in (-1, 1): circle(ctx, sx * (hr + 6), -10, 20, hexc(c['hair']))

def hair_front(ctx, c, hr, P):
    st = c['hair_style']; col = hexc(c['hair'])
    if st == 'bun':
        circle(ctx, 0, -hr - 16, 28, col)
    if st == 'messy':
        for i in range(7):
            a = math.pi * (1.1 + i * 0.13); r = hr + 12 + (i % 2) * 10
            ctx.move_to(math.cos(a - 0.12) * hr, math.sin(a - 0.12) * hr); ctx.line_to(math.cos(a) * r, math.sin(a) * r)
            ctx.line_to(math.cos(a + 0.12) * hr, math.sin(a + 0.12) * hr); ctx.close_path(); ctx.set_source_rgba(*col); ctx.fill()
    a0, a1 = (1.0, 2.0) if st == 'short' else (1.05, 1.95)
    ctx.arc(0, 0, hr + 2, math.pi * a0, math.pi * a1); ctx.close_path(); ctx.set_source_rgba(*col); ctx.fill()
    if c.get('streak'):
        ctx.arc(0, 0, hr - 4, math.pi * 1.25, math.pi * 1.45); ctx.set_line_width(9); ctx.set_source_rgba(*hexc(c['streak'])); ctx.stroke()
    if P.get('headband'):
        ctx.arc(0, 4, hr - 2, math.pi * 1.12, math.pi * 1.88); ctx.set_line_width(14)
        ctx.set_source_rgba(*hexc(P.get('headband_col', '#ff4fa3'))); ctx.stroke()

def person(ctx, P):
    """Dibuja un personaje. Claves de P: kind, x, y (pies; por defecto FLOOR), s (escala), crouch (0-1), walk (fase, o None),
    lift (px), dangle (fase: piernas colgando), face (smile|wow|strain|happy|sad|determined), blink, look (-1..1),
    hL/hR (manos, coords locales; rel=False para no seguir al cuerpo), thumb, sweat (tiempo), headband, shake (px), colors.
    Devuelve las posiciones de las dos manos en coordenadas de escena."""
    k = P['kind']; c = cfg(P)
    ctx.save(); ctx.translate(P['x'] + P.get('shake', 0), P.get('y', FLOOR)); ctx.scale(P.get('s', 1), P.get('s', 1))
    crouch = P.get('crouch', 0.0); wph = P.get('walk', None); lift = P.get('lift', 0.0)
    amp = P.get('walk_amp', 1.0)  # 0-1: amplitud del paso (para arrancar y parar sin saltos); por defecto 1 = igual que siempre
    bob = -abs(math.sin(wph)) * 7 * amp if wph is not None else 0
    drop = crouch * 55
    hipy = c['hip'] + drop + bob - lift; shy = c['sh'] + drop * 1.1 + bob - lift; hcy = c['hc'] + drop * 1.1 + bob - lift
    ctx.save(); ctx.scale(1, 0.18); circle(ctx, 0, 0, c.get('shadow', 70), (0, 0, 0, 0.25 if lift < 1 and not P.get('dangle') else 0)); ctx.restore()
    for sx in (-1, 1):
        fx = sx * 22; fy = -lift
        if wph is not None:
            fx += sx * math.sin(wph) * 26 * amp; fy -= max(0, sx * math.cos(wph)) * 14 * amp
        if P.get('dangle'):
            fy = hipy + 70 + math.sin(P['dangle'] + sx) * 6; fx = sx * 16 + math.sin(P['dangle'] * 1.3 + sx) * 10
        hx = sx * 22
        kx = (hx + fx) / 2 + sx * (crouch * 34 + 3); ky = (hipy + fy) / 2
        limb(ctx, [(hx, hipy), (kx, ky), (fx, fy - 8)], c['legw'], c[c['legcol']])
        ctx.save(); ctx.translate(fx + sx * 6, fy - 6); ctx.scale(1.5, 0.8)
        circle(ctx, 0, 0, c['legw'] * 0.6, hexc(c['shoe'])); ctx.restore()
    tw = c['sdx'] + 8; body = c['body']
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if body == 'skirt':
        ctx.move_to(-tw + 6, shy + 6); ctx.line_to(tw - 6, shy + 6); ctx.line_to(tw + 26, hipy + 74); ctx.line_to(-tw - 26, hipy + 74)
        ctx.close_path(); ctx.set_source_rgba(*hexc(c['bottom'])); ctx.fill()
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw + 10, hipy + 18); ctx.line_to(-tw - 10, hipy + 18)
        ctx.close_path(); ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(22); ctx.stroke_preserve(); ctx.fill()
    elif body == 'shorts':
        ctx.rectangle(-tw + 4, hipy - 6, tw * 2 - 8, 70); ctx.set_source_rgba(*hexc(c['bottom'])); ctx.fill()
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw - 12, hipy + 6); ctx.line_to(-tw + 12, hipy + 6); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.fill()
    elif body == 'pants':
        ctx.rectangle(-tw + 8, hipy - 10, tw * 2 - 16, 34); ctx.set_source_rgba(*hexc(c['bottom'])); ctx.fill()
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw - 4, hipy + 8); ctx.line_to(-tw + 4, hipy + 8); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(24); ctx.stroke_preserve(); ctx.fill()
    else:  # dress
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw + 12, hipy + 30); ctx.line_to(-tw - 12, hipy + 30); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.fill()
    if c.get('buttons'):
        for i in range(3): circle(ctx, 0, shy + 30 + i * 34, 6, hexc('#ffd66b'))
    if c.get('tie'):
        ctx.move_to(-10, shy + 4); ctx.line_to(10, shy + 4); ctx.line_to(14, shy + 100); ctx.line_to(0, shy + 118); ctx.line_to(-14, shy + 100)
        ctx.close_path(); ctx.set_source_rgba(*hexc(c['tie'])); ctx.fill()
    hr = c['hr']
    limb(ctx, [(0, shy), (0, hcy + hr * 0.6)], 26 * hr / 60, c['skin'])
    ctx.save(); ctx.translate(0, hcy)
    hair_back(ctx, c, hr)
    circle(ctx, 0, 0, hr, hexc(c['skin']))
    hair_front(ctx, c, hr, P)
    face(ctx, k, P, 0, hr)
    if P.get('sweat', 0) > 0:
        for i in range(2):
            ph = (P['sweat'] * 1.7 + i * 0.5) % 1.0
            sx = (-1) ** i
            x = sx * (hr + 6); y = -hr * 0.4 + ph * 70
            ctx.move_to(x, y - 16); ctx.curve_to(x + 10, y, x + 10, y + 10, x, y + 10); ctx.curve_to(x - 10, y + 10, x - 10, y, x, y - 16)
            ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()
    if P.get('tear', 0) > 0:
        ph = P['tear'] % 1.0
        x = 22 * hr / 60 + 6; y = 10 + ph * 50
        ctx.move_to(x, y - 12); ctx.curve_to(x + 8, y, x + 8, y + 8, x, y + 8); ctx.curve_to(x - 8, y + 8, x - 8, y, x, y - 12)
        ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()
    ctx.restore()
    hands = []
    for sx, key in ((-1, 'hL'), (1, 'hR')):
        S = (sx * c['sdx'], shy + 14)
        T = P.get(key, (sx * (c['sdx'] + 14), shy + 14 + c['L1'] + c['L2'] - 10))
        T = (T[0], T[1] + (shy - c['sh']) if P.get('rel', True) else T[1])
        E, Hn = ik(S, T, c['L1'], c['L2'], -sx if T[1] > S[1] else sx)
        limb(ctx, [S, E, Hn], c['armw'], c[c['sleeve']])
        circle(ctx, Hn[0], Hn[1], c['armw'] * 0.62, hexc(c['skin']))
        hands.append(Hn)
    if P.get('thumb'):
        Hn = hands[1]; limb(ctx, [(Hn[0], Hn[1]), (Hn[0], Hn[1] - 26)], 12, c['skin'])
    ctx.restore()
    s = P.get('s', 1); ox = P['x'] + P.get('shake', 0); oy = P.get('y', FLOOR)
    return [(ox + h[0] * s, oy + h[1] * s) for h in hands]

# ---------------- escenarios ----------------
def gym(ctx, t, sky=None):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *hexc('#2a2347')); g.add_color_stop_rgba(1, *hexc('#3f3466'))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    # ventana
    wx, wy, ww, wh = 600, 380, 380, 380
    if sky is None: top, bot, sun = hexc('#7fd3ff'), hexc('#d9f3ff'), ('sun', 0.35)
    else: top, bot, sun = sky
    gs = cairo.LinearGradient(0, wy, 0, wy + wh); gs.add_color_stop_rgba(0, *top); gs.add_color_stop_rgba(1, *bot)
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(gs); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    kind, p = sun
    cx = wx + ww * p; cy = wy + wh * (0.9 - math.sin(p * math.pi) * 0.7)
    if kind == 'sun': circle(ctx, cx, cy, 46, hexc('#ffd84d'))
    else:
        circle(ctx, cx, cy, 40, hexc('#f4f1de')); circle(ctx, cx + 16, cy - 10, 36, top)
        for i in range(9): circle(ctx, wx + (i * 97) % ww, wy + (i * 53) % (wh * 0.6), 3, hexc('#ffffff', 0.8))
    ctx.restore()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_line_width(18); ctx.set_source_rgba(*hexc('#1c1730')); ctx.stroke()
    limb(ctx, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 10, '#1c1730')
    # neón
    ctx.set_line_width(10); ctx.set_source_rgba(*hexc('#ff4fa3', 0.9)); ctx.move_to(-800, 860); ctx.line_to(W + 800, 860); ctx.stroke()
    ctx.set_line_width(30); ctx.set_source_rgba(*hexc('#ff4fa3', 0.15)); ctx.move_to(-800, 860); ctx.line_to(W + 800, 860); ctx.stroke()
    # estantería
    ctx.rectangle(60, 1180, 360, 22); ctx.set_source_rgba(*hexc('#16131f')); ctx.fill()
    ctx.rectangle(60, 1330, 360, 22); ctx.fill()
    for i in range(4):
        dumbbell(ctx, 110 + i * 88, 1160, 60, 0.5)
        dumbbell(ctx, 110 + i * 88, 1310, 70, 0.6)
    # suelo
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#24203a')); ctx.fill()
    for i in range(-6, 14):
        ctx.move_to(i * 160, FLOOR); ctx.line_to(i * 160 - 200, FLOOR + 600)
        ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.stroke()

def living(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *hexc('#ffcf9e')); g.add_color_stop_rgba(1, *hexc('#f4a678'))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    wx, wy, ww, wh = 560, 420, 380, 420
    gs = cairo.LinearGradient(0, wy, 0, wy + wh)
    gs.add_color_stop_rgba(0, *hexc('#ff8f6b')); gs.add_color_stop_rgba(1, *hexc('#ffd27a'))
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(gs); ctx.fill()
    circle(ctx, wx + ww * 0.55, wy + wh * 0.8, 70, hexc('#fff1b8', 0.9))
    ctx.rectangle(wx, wy, ww, wh); ctx.set_line_width(20); ctx.set_source_rgba(*hexc('#8a4b2f')); ctx.stroke()
    limb(ctx, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 10, '#8a4b2f')
    # cuadros
    for i, (fx, fy, col) in enumerate([(120, 520, '#8e5bd6'), (300, 470, '#4ab5a5'), (210, 700, '#ff7aa8')]):
        ctx.rectangle(fx, fy, 130, 150); ctx.set_source_rgba(*hexc('#6b3a22')); ctx.fill()
        ctx.rectangle(fx + 12, fy + 12, 106, 126); ctx.set_source_rgba(*hexc(col, 0.8)); ctx.fill()
        circle(ctx, fx + 65, fy + 60, 22, hexc('#f3c6a5'))
    # lámpara
    circle(ctx, 1010, 1060, 160, hexc('#fff3c4', 0.25))
    ctx.move_to(950, 1000); ctx.line_to(1070, 1000); ctx.line_to(1040, 1070); ctx.line_to(980, 1070); ctx.close_path()
    ctx.set_source_rgba(*hexc('#ffe08a')); ctx.fill()
    limb(ctx, [(1010, 1070), (1010, FLOOR)], 10, '#6b3a22')
    # sofá
    ctx.rectangle(-80, 1200, 300, 250); ctx.set_source_rgba(*hexc('#4a6fd1')); ctx.fill()
    ctx.rectangle(-80, 1130, 300, 110); ctx.set_source_rgba(*hexc('#3d5bb0')); ctx.fill()
    # suelo
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#b9784a')); ctx.fill()
    for i in range(1, 6):
        ctx.move_to(-800, FLOOR + i * 70); ctx.line_to(W + 800, FLOOR + i * 70)
        ctx.set_line_width(3); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.stroke()
    ctx.save(); ctx.translate(540, FLOOR + 60); ctx.scale(1, 0.22); circle(ctx, 0, 0, 420, hexc('#e8455f', 0.35)); ctx.restore()

def star(ctx, x, y, r, col):
    ctx.move_to(x, y - r)
    for i in range(1, 10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.42
        ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*col); ctx.fill()

def heart(ctx, x, y, r, col):
    ctx.move_to(x, y + r)
    ctx.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.4, x, y - r * 0.4)
    ctx.curve_to(x + r * 0.6, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r)
    ctx.set_source_rgba(*col); ctx.fill()

rnd = random.Random(7)
CONF = [(rnd.uniform(-1, 1), rnd.uniform(0.6, 1.4), rnd.choice(['#ff4fa3', '#ffd84d', '#4ab5ff', '#2fbf9b', '#ffffff']), rnd.uniform(0, 6.28)) for _ in range(60)]
HEARTS = [(rnd.uniform(-260, 260), rnd.uniform(0, 1), rnd.uniform(16, 34)) for _ in range(14)]


def office(ctx, t, night=0.0):
    """Oficina: pared gris azulada, ventana con ciudad (night 0-1 oscurece), mesa con monitor a la derecha."""
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *mix(hexc('#c9d6e8'), hexc('#2b3150'), night)); g.add_color_stop_rgba(1, *mix(hexc('#a9b8d0'), hexc('#1f2440'), night))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    wx, wy, ww, wh = 120, 380, 840, 460
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source_rgba(*mix(hexc('#9fd6ff'), hexc('#101538'), night)); ctx.fill()
    r = random.Random(11)
    for i in range(14):
        bx = wx + i * 62; bh = r.uniform(120, 360)
        ctx.rectangle(bx, wy + wh - bh, 54, bh); ctx.set_source_rgba(*mix(hexc('#6f86ad'), hexc('#262c55'), night)); ctx.fill()
        for j in range(int(bh // 40)):
            if r.random() < 0.3 + 0.5 * night:
                ctx.rectangle(bx + 10 + (j % 2) * 22, wy + wh - bh + 12 + j * 40, 12, 16); ctx.set_source_rgba(*hexc('#ffe08a', 0.4 + 0.6 * night)); ctx.fill()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_line_width(18); ctx.set_source_rgba(*hexc('#e8edf5')); ctx.stroke()
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*mix(hexc('#7d8aa3'), hexc('#2a2f48'), night)); ctx.fill()

def desk(ctx, x, glow=0.0):
    """Mesa con monitor (para delante del personaje si se quiere)."""
    ctx.rectangle(x - 200, FLOOR - 260, 400, 30); ctx.set_source_rgba(*hexc('#8a5a3c')); ctx.fill()
    for sx in (-1, 1): ctx.rectangle(x + sx * 180 - 10, FLOOR - 230, 20, 230); ctx.fill()
    ctx.rectangle(x - 110, FLOOR - 430, 220, 150); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()
    ctx.rectangle(x - 98, FLOOR - 418, 196, 126); ctx.set_source_rgba(*mix(hexc('#4ab5ff'), hexc('#ffffff'), glow)); ctx.fill()
    ctx.rectangle(x - 12, FLOOR - 280, 24, 20); ctx.set_source_rgba(*hexc('#2b2b33')); ctx.fill()

def park(ctx, t, sky=('#7fd3ff', '#d9f3ff')):
    """Parque: cielo, nubes que se mueven, árboles, banco a la izquierda, césped."""
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *hexc(sky[0])); g.add_color_stop_rgba(1, *hexc(sky[1]))
    ctx.rectangle(-800, -800, W + 1600, FLOOR + 800); ctx.set_source(g); ctx.fill()
    for i in range(4):
        cx = (i * 380 + t * 25) % 1700 - 300; cy = 300 + i * 90
        for dx, r in ((0, 50), (50, 64), (105, 46)): circle(ctx, cx + dx, cy, r, hexc('#ffffff', 0.85))
    for tx in (-40, 880, 1120):
        ctx.rectangle(tx - 18, FLOOR - 420, 36, 420); ctx.set_source_rgba(*hexc('#8a5a3c')); ctx.fill()
        for dx, dy, r in ((0, -480, 150), (-90, -420, 110), (90, -420, 110)): circle(ctx, tx + dx, FLOOR + dy, r, hexc('#3fae6a'))
    ctx.rectangle(80, FLOOR - 150, 300, 24); ctx.set_source_rgba(*hexc('#b5653a')); ctx.fill()
    ctx.rectangle(80, FLOOR - 220, 300, 22); ctx.fill()
    for bx in (100, 340): ctx.rectangle(bx, FLOOR - 126, 18, 126); ctx.set_source_rgba(*hexc('#3b2b3a')); ctx.fill()
    ctx.rectangle(-800, FLOOR, W + 1600, 900); ctx.set_source_rgba(*hexc('#5cc47a')); ctx.fill()
    ctx.save(); ctx.translate(540, FLOOR + 140); ctx.scale(1, 0.18); circle(ctx, 0, 0, 700, hexc('#d9c08a')); ctx.restore()

def blinkat(t, every=2.7, off=0.0): return ((t + off) % every) < 0.12

def camera(ctx, z, cx, floor_screen=1500):
    """Cámara: zoom z centrado en x=cx, con el suelo a floor_screen px de la pantalla. Llamar tras ctx.save()."""
    cy = FLOOR - (floor_screen - 960) / z
    ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cx, -cy)

def flash(ctx, t, bounds, width=0.16):
    for b in bounds:
        a = clamp(1 - abs(t - b) / width)
        if a > 0: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a * 0.85); ctx.fill()

def vignette(ctx):
    vg = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    ctx.rectangle(0, 0, W, H); ctx.set_source(vg); ctx.fill()

# ---------------- audio ----------------
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
import softaudio as sa

class Synth:
    """Audio suave (21 dic 2026): base musical + efectos suaves sincronizados con la acción.
    Uso recomendado:
        s = Synth(DUR)
        s.song(mood='tender', chords='warm', bpm=92)        # canción de fondo de todo el vídeo (o por tramos con t0/dur)
        s.sfx('swoosh', 4.0); s.sfx('thud', 7.6); s.sfx('sparkle', 13.8)   # efectos en el momento exacto
        s.save(wav)
    Moods: tender (sin batería), calm, playful, upbeat. Acordes: 'pop' (Am F C G), 'warm' (F C Dm G), 'hope' (C G Am F).
    Efectos: swoosh, pop, thud, step, chime, sparkle (ganancia por defecto baja; no subir de 0,35).
    Los métodos antiguos (pluck, bell, pad, kick, noise, whoosh) siguen existiendo, pero ya suenan suaves."""
    SR = sa.SR
    def __init__(self, dur, seed=3):
        self.dur = dur; self.N = int(self.SR * dur); self.L = np.zeros(self.N); self.R = np.zeros(self.N); self.seed = seed
        self.rng = np.random.default_rng(seed)
    def nf(self, m): return sa.mf(m)
    def add(self, sig, t0, gain=1.0, pan=0.5):
        i = int(t0 * self.SR); j = min(self.N, i + len(sig))
        if 0 <= i < self.N:
            self.L[i:j] += sig[:j - i] * gain * (1 - pan) * 2 ** 0.5; self.R[i:j] += sig[:j - i] * gain * pan * 2 ** 0.5
    def song(self, mood='calm', chords='pop', bpm=96, t0=0.0, dur=None, gain=1.0):
        d = (self.dur - t0) if dur is None else dur
        L, R = sa.song(d, bpm=bpm, chords=chords, mood=mood, seed=self.seed + int(t0 * 10))
        i = int(t0 * self.SR); j = min(self.N, i + len(L))
        self.L[i:j] += L[:j - i] * gain; self.R[i:j] += R[:j - i] * gain
    def sfx(self, name, t, gain=0.25, **kw):
        self.add(sa.SFX[name](**kw), t, min(gain, 0.35))
    # compatibilidad con guiones antiguos (ahora suaves)
    def pluck(self, f, d=0.35, dec=9): return sa.marimba(f, max(d, 0.4)) * 0.6
    def bell(self, f, d=1.2): return sa.epiano(f, d) * 0.6
    def pad(self, freqs, d): return sa.pad(freqs, d)
    def kick(self): return sa.softkick()
    def noise(self, d, decay, hp=False): return sa.lp(self.rng.standard_normal(int(self.SR * d)), 1500) * np.exp(-np.arange(int(self.SR * d)) / self.SR * decay) * 0.4
    def whoosh(self, d=0.4): return sa.swoosh(d) * 0.6
    def chord(self, name, octave=0):
        C = {'C': [60, 64, 67], 'G': [55, 59, 62], 'Am': [57, 60, 64], 'F': [53, 57, 60], 'Dm': [50, 53, 57], 'E': [52, 56, 59], 'Em': [52, 55, 59]}
        return [m + 12 * octave for m in C[name]]
    def save(self, path, fade=0.6):
        L, R = sa.master(self.L.copy(), self.R.copy())
        n = int(self.SR * fade); L[-n:] *= np.linspace(1, 0, n); R[-n:] *= np.linspace(1, 0, n)
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(self.SR)
            w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())

# ---------------- render ----------------
def render(frame, out, dur, wav=None, stills=None):
    """frame(ctx, t) dibuja un fotograma. Con stills=[t...] guarda PNG de prueba (out_t.png) y sale.
    Si no, codifica MP4 1080x1920 30 fps; con wav, mezcla el audio a -14 LUFS / pico <= -1,5 dBTP (dos pasadas)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if stills:
        for t in stills:
            ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, t); surf.write_to_png(f"{out}_{t:05.2f}.png")
        return
    vid = out + '.video.mp4' if wav else out
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    if wav:
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'],
                           capture_output=True, text=True).stderr
        d = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
        af = (f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
              f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true,aresample=44100")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wav, '-af', af, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', out], check=True)
        os.remove(vid)
        m = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        print('\n'.join(l.strip() for l in m.splitlines() if l.strip().startswith(('I:', 'Peak:')))[-60:])

# ---------------- formato NOVATO vs PRO y revisión ----------------
def label(ctx, text, x, y, col='#ff4fa3', size=64, a=1.0, pop=1.0):
    """Etiqueta en pastilla (para NOVATO / PRO). Solo palabras sueltas: las historias no llevan texto."""
    ctx.save(); ctx.translate(x, y); ctx.scale(pop, pop)
    ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    xb, yb, ew, eh, _, _ = ctx.text_extents(text); w, h = ew + size * 0.9, size * 1.45
    ctx.new_path(); r = h / 2
    ctx.arc(-w / 2 + r, 0, r, math.pi / 2, 3 * math.pi / 2); ctx.arc(w / 2 - r, 0, r, -math.pi / 2, math.pi / 2); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.move_to(-ew / 2 - xb, eh / 2); ctx.set_source_rgba(1, 1, 1, a); ctx.show_text(text)
    ctx.restore()

def caption(ctx, cues, t, y=1560, size=70):
    """Subtítulos sincronizados (solo si un vídeo lleva voz): cues = [(t0, t1, 'texto corto'), ...]; aparecen con un pequeño salto."""
    for t0, t1, txt in cues:
        if t0 <= t < t1:
            k = clamp((t - t0) / 0.12)
            ctx.save(); ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size * (0.85 + 0.15 * k))
            xb, yb, ew, eh, _, _ = ctx.text_extents(txt); x = W / 2 - ew / 2 - xb
            ctx.move_to(x, y); ctx.text_path(txt); ctx.set_line_width(12); ctx.set_source_rgba(0, 0, 0, 0.85); ctx.stroke_preserve()
            ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.restore()

def split_screen(ctx, t, left, right, labels=('NOVATO', 'PRO'), cols=('#e8455f', '#2fbf9b'), divider=True):
    """Pantalla partida: left(ctx, t) y right(ctx, t) dibujan una escena normal; de cada una se ve la franja central
    (x 270-810 de la escena, sin deformar). Centra la acción en x=540 con camera(ctx, z, 540). Etiquetas arriba con salto al empezar."""
    for i, fn in enumerate((left, right)):
        ctx.save(); ctx.rectangle(i * W / 2, 0, W / 2, H); ctx.clip()
        ctx.translate(i * W / 2 - W / 4, 0)
        fn(ctx, t); ctx.restore()
    if divider:
        limb(ctx, [(W / 2, 0), (W / 2, H)], 10, '#ffffff')
    if labels:
        pop = 0.6 + 0.4 * ease(t / 0.3) if t < 0.3 else 1.0
        label(ctx, labels[0], W / 4, 210, cols[0], pop=pop); label(ctx, labels[1], 3 * W / 4, 210, cols[1], pop=pop)

def contact_sheet(frame, dur, out, n=12, cols=4):
    """Revisión obligatoria antes de entregar: hoja de n fotogramas repartidos (con su tiempo) en out (JPG) para mirarla con Read."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    tw, th = 270, 480; rows = (n + cols - 1) // cols
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * cols, th * rows); sc = cairo.Context(sheet)
    for i in range(n):
        t = dur * (i + 0.5) / n
        ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, t); surf.flush()
        sc.save(); sc.translate((i % cols) * tw, (i // cols) * th); sc.scale(tw / W, th / H); sc.set_source_surface(surf); sc.paint(); sc.restore()
        sc.set_source_rgb(1, 1, 0); sc.set_font_size(26); sc.move_to((i % cols) * tw + 8, (i // cols) * th + 30); sc.show_text(f"{t:.1f}s")
    sheet.write_to_png(out + '.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.png', out], check=True); os.remove(out + '.png')

def portada(frame, t, out):
    """Rol miniatura/portada: guarda el fotograma del segundo t como JPG (out = videos/luna/<nombre>_portada.jpg)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, t); surf.write_to_png(out + '.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.png', '-q:v', '3', out], check=True); os.remove(out + '.png')
