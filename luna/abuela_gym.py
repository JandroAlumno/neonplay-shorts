"""Piloto A (20 dic 2026): animación 2D por código, sin palabras.
Historia: la abuela llega al gimnasio, no puede con la mancuerna, entrena día tras día,
la levanta... y al final coge en brazos a su nieta. 21 s, 1080x1920, 30 fps.
Uso: python3 abuela_gym.py <salida_sin_audio.mp4>
"""
import math, random, subprocess, sys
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
    'abuela': dict(hip=-130, sh=-272, hc=-338, hr=60, sdx=50, legw=26, armw=24, L1=76, L2=74,
                   skin='#f3c6a5', top='#8e5bd6', bottom='#4a6fd1', shoe='#3b2b3a', hair='#d9dde6'),
    'chico': dict(hip=-140, sh=-300, hc=-362, hr=54, sdx=66, legw=32, armw=30, L1=80, L2=76,
                  skin='#c98d63', top='#2fbf9b', bottom='#3a3f55', shoe='#ffffff', hair='#1d1a22'),
    'nieta': dict(hip=-66, sh=-142, hc=-205, hr=60, sdx=34, legw=22, armw=19, L1=40, L2=38,
                  skin='#f6cfb2', top='#ffc93c', bottom='#ff7aa8', shoe='#e8455f', hair='#6b3e26'),
}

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
    if k == 'abuela':
        for sx in (-1, 1):
            ctx.arc(sx * ex + lx, ey, 18, 0, 2 * math.pi); ctx.set_line_width(4)
            ctx.set_source_rgba(*hexc('#6b4b3a')); ctx.stroke()
        limb(ctx, [(-ex + lx + 18, ey), (ex + lx - 18, ey)], 4, '#6b4b3a')
    # cejas
    by = ey - 30 * hr / 60
    for sx in (-1, 1):
        x = sx * ex + lx
        if f in ('determined', 'strain'): pts = [(x - sx * 14, by - 6), (x + sx * 12, by + 6)]
        elif f == 'wow': pts = [(x - 12, by - 10), (x + 12, by - 10)]
        elif f == 'sad': pts = [(x - sx * 14, by + 4), (x + sx * 12, by - 6)]
        else: pts = [(x - 12, by - 2), (x + 12, by - 2)]
        limb(ctx, pts, 5, '#8a7f86' if k == 'abuela' else '#2b1d1d')
    # mejillas
    for sx in (-1, 1): circle(ctx, sx * (ex + 14) + lx, ey + 22, 10, hexc('#ff8a9a', 0.45))
    # boca
    my = hc + 26 * hr / 60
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

def person(ctx, P):
    k = P['kind']; c = KINDS[k]
    ctx.save(); ctx.translate(P['x'] + P.get('shake', 0), P.get('y', FLOOR)); ctx.scale(P.get('s', 1), P.get('s', 1))
    crouch = P.get('crouch', 0.0); wph = P.get('walk', None); lift = P.get('lift', 0.0)
    bob = -abs(math.sin(wph)) * 7 if wph is not None else 0
    drop = crouch * 55
    hipy = c['hip'] + drop + bob - lift; shy = c['sh'] + drop * 1.1 + bob - lift; hcy = c['hc'] + drop * 1.1 + bob - lift
    # sombra
    ctx.save(); ctx.scale(1, 0.18); circle(ctx, 0, 0, 70 if k != 'nieta' else 42, (0, 0, 0, 0.25 if lift < 1 else 0)); ctx.restore()
    # piernas
    for sx in (-1, 1):
        fx = sx * 22; fy = -lift
        if wph is not None:
            fx += sx * math.sin(wph) * 26; fy -= max(0, sx * math.cos(wph)) * 14
        if P.get('dangle'):
            fy = hipy + 70 + math.sin(P['dangle'] + sx) * 6; fx = sx * 16 + math.sin(P['dangle'] * 1.3 + sx) * 10
        hx = sx * 22
        kx = (hx + fx) / 2 + sx * (crouch * 34 + 3); ky = (hipy + fy) / 2
        limb(ctx, [(hx, hipy), (kx, ky), (fx, fy - 8)], c['legw'], c['skin'] if k == 'abuela' else c['bottom'])
        ctx.save(); ctx.translate(fx + sx * 6, fy - 6); ctx.scale(1.5, 0.8)
        circle(ctx, 0, 0, c['legw'] * 0.6, hexc(c['shoe'])); ctx.restore()
    # cuerpo
    tw = c['sdx'] + 8
    if k == 'abuela':
        ctx.move_to(-tw + 6, shy + 6); ctx.line_to(tw - 6, shy + 6); ctx.line_to(tw + 26, hipy + 74); ctx.line_to(-tw - 26, hipy + 74)
        ctx.close_path(); ctx.set_source_rgba(*hexc(c['bottom'])); ctx.fill()
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw + 10, hipy + 18); ctx.line_to(-tw - 10, hipy + 18)
        ctx.close_path(); ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(22); ctx.stroke_preserve(); ctx.fill()
        for i in range(3): circle(ctx, 0, shy + 30 + i * 34, 6, hexc('#ffd66b'))
    elif k == 'chico':
        ctx.rectangle(-tw + 4, hipy - 6, tw * 2 - 8, 70); ctx.set_source_rgba(*hexc(c['bottom'])); ctx.fill()
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw - 12, hipy + 6); ctx.line_to(-tw + 12, hipy + 6); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(26); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    else:
        ctx.move_to(-tw, shy); ctx.line_to(tw, shy); ctx.line_to(tw + 12, hipy + 30); ctx.line_to(-tw - 12, hipy + 30); ctx.close_path()
        ctx.set_source_rgba(*hexc(c['top'])); ctx.set_line_width(20); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    # cabeza
    hr = c['hr']
    limb(ctx, [(0, shy), (0, hcy + hr * 0.6)], 26 * hr / 60, c['skin'])
    if k == 'nieta':
        for sx in (-1, 1): circle(ctx, sx * (hr + 6), hcy - 10, 20, hexc(c['hair']))
    circle(ctx, 0, hcy, hr, hexc(c['skin']))
    ctx.save(); ctx.translate(0, hcy)
    if k == 'abuela':
        circle(ctx, 0, -hr - 16, 28, hexc(c['hair']))
        ctx.arc(0, 0, hr + 2, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); ctx.set_source_rgba(*hexc(c['hair'])); ctx.fill()
        if P.get('headband'):
            ctx.arc(0, 4, hr - 2, math.pi * 1.12, math.pi * 1.88); ctx.set_line_width(14)
            ctx.set_source_rgba(*hexc('#ff4fa3')); ctx.stroke()
    elif k == 'chico':
        ctx.arc(0, 0, hr + 2, math.pi * 1.0, math.pi * 2.0); ctx.close_path(); ctx.set_source_rgba(*hexc(c['hair'])); ctx.fill()
    else:
        ctx.arc(0, 0, hr + 2, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); ctx.set_source_rgba(*hexc(c['hair'])); ctx.fill()
    face(ctx, k, P, 0, hr)
    if P.get('sweat', 0) > 0:
        for i in range(2):
            ph = (P['sweat'] * 1.7 + i * 0.5) % 1.0
            sx = (-1) ** i
            x = sx * (hr + 6); y = -hr * 0.4 + ph * 70
            ctx.move_to(x, y - 16); ctx.curve_to(x + 10, y, x + 10, y + 10, x, y + 10); ctx.curve_to(x - 10, y + 10, x - 10, y, x, y - 16)
            ctx.set_source_rgba(*hexc('#8fd8ff', 1 - ph)); ctx.fill()
    ctx.restore()
    # brazos (encima del cuerpo)
    hands = []
    for sx, key in ((-1, 'hL'), (1, 'hR')):
        S = (sx * c['sdx'], shy + 14)
        T = P.get(key, (sx * (c['sdx'] + 14), shy + 14 + c['L1'] + c['L2'] - 10))
        T = (T[0], T[1] + (shy - c['sh']) if P.get('rel', True) else T[1])
        E, Hn = ik(S, T, c['L1'], c['L2'], -sx if T[1] > S[1] else sx)
        limb(ctx, [S, E, Hn], c['armw'], c['top'] if k != 'chico' else c['skin'])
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

# ---------------- guion ----------------
def blinkat(t, every=2.7, off=0.0): return ((t + off) % every) < 0.12

def frame(ctx, t):
    ctx.save()
    if t < 4.0:            # 1. llega al gimnasio
        z = lerp(1.38, 1.46, seg(t, 0, 4)); cam = (600, 1450 - 540 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        lifty = (math.sin(t * 5.2) * 0.5 + 0.5)
        hy = -300 - 150 * lifty
        hands = person(ctx, dict(kind='chico', x=800, s=1.15, hL=(-90, hy), hR=(90, hy), face='determined', blink=blinkat(t, 3.1)))
        dumbbell(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1], 330, 1.1)
        walking = t < 2.6
        x = lerp(-140, 380, seg(t, 0, 2.6) if True else 1)
        f = 'smile' if t < 2.8 else 'wow'
        person(ctx, dict(kind='abuela', x=x, walk=t * 9 if walking else None, face=f, look=1 if t > 2.8 else 0,
                         blink=blinkat(t, 2.3), shake=math.sin(t * 60) * 3 if 3.0 < t < 3.3 else 0,
                         hL=(-60, -110), hR=(70, -150) if walking else (60, -110)))
        if walking and int(t * 6) % 2 == 0: pass
    elif t < 8.6:          # 2. no puede con la mancuerna
        lt = t - 4.0
        z = 1.75; cam = (360, 1450 - 560 / 1.75)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        crouch = seg(lt, 0, 0.8) * (1 - seg(lt, 3.6, 4.0))
        straining = 0.8 < lt < 3.4
        up = (math.sin(lt * 9) * 0.5 + 0.5) * 18 * seg(lt, 0.9, 1.4) if straining else 0
        shake = math.sin(lt * 70) * 4 if straining else 0
        if lt < 3.6:
            barY = FLOOR - 36 - up; hand = (-50, -36 - up); handR = (50, -36 - up)
            P = dict(kind='abuela', x=360, crouch=crouch, shake=shake, face='strain' if straining else 'determined',
                     sweat=lt if straining else 0, hL=hand, hR=handR, rel=False)
            person(ctx, P)
            dumbbell(ctx, 360 + shake, barY, 220, 1.15)
        else:
            bounce = max(0, math.sin((lt - 3.4) * 20) * 10 * (1 - seg(lt, 3.4, 3.9)))
            dumbbell(ctx, 360, FLOOR - 36 - bounce, 220, 1.15)
            f = 'sad' if lt < 4.05 else 'determined'
            nod = math.sin((lt - 4.05) * 14) * 6 if lt > 4.05 else 0
            person(ctx, dict(kind='abuela', x=360, crouch=crouch, face=f, blink=blinkat(t, 2.0),
                             hL=(-80, -110), hR=(80, -110) if lt < 4.05 else (75, -150), y=FLOOR + nod * 0.3))
    elif t < 13.0:         # 3. día tras día
        lt = t - 8.6; z = 1.55; cam = (560, 1450 - 560 / 1.55)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        cyc = lt / 4.4 * 3.0; p = cyc % 1.0; day = int(cyc)
        isday = p < 0.6
        if isday: sky = (hexc('#7fd3ff'), hexc('#d9f3ff'), ('sun', p / 0.6))
        else: sky = (hexc('#1b1f4a'), hexc('#3b3170'), ('moon', (p - 0.6) / 0.4))
        gym(ctx, t, sky)
        rep = (math.sin(lt * 7.5) * 0.5 + 0.5)
        height = [0.35, 0.65, 1.0][min(day, 2)] * rep
        size = [0.7, 0.85, 1.0][min(day, 2)]
        hy = lerp(-30, -175, height)
        hands = person(ctx, dict(kind='abuela', x=560, headband=True, face='strain' if rep > 0.6 else 'determined',
                                 sweat=lt, hL=(-70, hy), hR=(70, hy), blink=False))
        for h in hands: dumbbell(ctx, h[0], h[1], 90 * size, 0.55 * size)
        # contador de días (marcas de tiza)
        for i in range(day + 1):
            limb(ctx, [(300 + i * 34, 1010), (310 + i * 34, 1090)], 8, '#ffffff')
    elif t < 15.6:         # 4. ¡lo consigue!
        lt = t - 13.0; z = lerp(1.6, 1.4, seg(lt, 0, 1)); cam = (560, 1450 - 600 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        gym(ctx, t)
        k = seg(lt, 0.0, 0.75)
        hy = lerp(-150, -460, k)
        f = 'strain' if k < 0.9 else 'happy'
        hands = person(ctx, dict(kind='abuela', x=480, headband=True, face=f, hL=(-90, hy), hR=(90, hy),
                                 shake=math.sin(lt * 60) * 3 * (1 - k), crouch=0.3 * (1 - k)))
        dumbbell(ctx, (hands[0][0] + hands[1][0]) / 2, hands[0][1], 250, 1.15)
        if lt > 0.75:
            q = lt - 0.75
            for (dx, sp, col, ph) in CONF:
                x = 480 + dx * 420 * min(1, q * 1.6); y = 700 - 300 * sp * q + 380 * q * q
                ctx.save(); ctx.translate(x, y); ctx.rotate(ph + q * 6)
                ctx.rectangle(-7, -12, 14, 24); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
            for i in range(5):
                a = i / 5 * 6.28 + q; r = 150 + q * 60
                star(ctx, 480 + math.cos(a) * r, 700 + math.sin(a) * r * 0.6, 24 * (1 - seg(q, 1.2, 1.8)), hexc('#ffd84d'))
        gx = lerp(1250, 860, seg(lt, 0.6, 1.3))
        person(ctx, dict(kind='chico', x=gx, s=1.15, walk=lt * 9 if lt < 1.3 else None, face='happy' if lt > 1.3 else 'wow',
                         thumb=lt > 1.4, hL=(-80, -110), hR=(60, -250) if lt > 1.4 else (80, -110)))
    else:                  # 5. la nieta
        lt = t - 15.6
        z = lerp(1.4, 1.62, seg(lt, 0, 5.4)); cam = (lerp(600, 500, seg(lt, 0, 5)), 1450 - 600 / z)
        ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1])
        living(ctx, t)
        gx = 430
        reach = seg(lt, 1.5, 2.0); up = seg(lt, 2.1, 2.9)
        sway = math.sin((lt - 2.9) * 2.4) * 14 * seg(lt, 2.9, 3.4)
        if lt < 2.1:
            nx = lerp(1150, 610, seg(lt, 0.15, 1.6))
            person(ctx, dict(kind='nieta', x=nx, walk=lt * 13 if lt < 1.6 else None, face='happy',
                             hL=(-30, -240), hR=(30, -240), rel=False))
            gh = lerp(-110, -40, reach)
            person(ctx, dict(kind='abuela', x=gx, face='wow' if lt < 1.0 else 'happy', blink=blinkat(t, 2.2),
                             crouch=reach * 0.6, hL=(80, gh), hR=(150, gh)))
        else:
            hy = lerp(-120, -395, up); hx = lerp(150, 115, up)
            hands = person(ctx, dict(kind='abuela', x=gx + sway, face='happy', crouch=0.6 * (1 - up),
                                     hL=(hx - 55, hy), hR=(hx + 55, hy)))
            mx = (hands[0][0] + hands[1][0]) / 2; my = (hands[0][1] + hands[1][1]) / 2
            person(ctx, dict(kind='nieta', x=mx, y=my + 70, face='happy', dangle=lt * 5, lift=0,
                             hL=(-70, -260), hR=(70, -260), rel=False))
            if lt > 3.0:
                for (dx, ph, r) in HEARTS:
                    q = ((lt - 3.0) * 0.35 + ph) % 1.0
                    heart(ctx, gx + dx, 820 - q * 520, r, hexc('#ff4f7a', 0.9 * (1 - q)))
    ctx.restore()
    # transiciones (destello) y viñeta
    for b in (4.0, 8.6, 13.0, 15.6):
        a = clamp(1 - abs(t - b) / 0.16)
        if a > 0:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, a * 0.85); ctx.fill()
    vg = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    ctx.rectangle(0, 0, W, H); ctx.set_source(vg); ctx.fill()
    if t > 20.2:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 0.95, 0.85, seg(t, 20.2, 21.0) * 0.5); ctx.fill()

def main(out, only=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if only is not None:
        for t in only:
            ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, t); surf.write_to_png(f"{out}_{t:05.2f}.png")
        return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'stills':
        main(sys.argv[1], [1.5, 3.4, 5.8, 8.2, 10.5, 12.3, 14.2, 17.0, 19.5])
    else:
        main(sys.argv[1])
