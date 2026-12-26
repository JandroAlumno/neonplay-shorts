"""PILOTO NARRADO (26 dic 2026, pedido por Alejandro vía Jandrito): «Las galletas quemadas», contada por la abuela en primera persona.
Pensado DESDE EL GUION para voz en off: cada frase tiene su hueco y la acción deja pausas para la voz.
Diferencias con las historias diarias (ver nota en videos/luna/pilotos/..._nota.md):
  - un solo plano continuo con cámara suave (spline Catmull-Rom en zoom y posición), sin cortes ni destellos;
  - todo el movimiento con easing, anticipación y pasos que arrancan y paran sin saltos (walk_amp);
  - los cambios de cara se hacen durante un parpadeo;
  - personajes más grandes, con contorno, luz de ventana, sombra proyectada en la pared y en el suelo;
  - cocina con detalle (azulejos, armarios, horno, ventana con cortinas, nevera con dibujo, suelo en perspectiva, mesa en primer plano);
  - música más baja y que baja aún más (-9 dB) en cada frase de la voz.
Render:  python3 luna/pilotos/2026-12-26-piloto-narrado-galletas-abuela.py [stills|hoja|final]
"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib2d import *

DUR = 27.5
NAME = '2026-12-26-piloto-narrado-galletas-abuela'

# ---------------- guion de la voz (abuela, primera persona; tiempos en s) ----------------
# (inicio, fin, texto). Las palabras llevan sus tiempos calculados por sílabas (ver WORDS); «…» = pausa de 0,3 s.
LINES = [
    (0.35, 3.05, 'Ay… se me han quemado las galletas.'),
    (5.00, 7.40, 'Eran la receta de mi madre.'),
    (7.90, 10.70, 'Y justo entonces… llegó mi nieta.'),
    (11.00, 12.70, 'Yo quise esconderlas…'),
    (16.00, 18.80, 'Pero se comió una… y sonrió.'),
    (19.20, 22.40, '«Abuela, saben a tu casa», me dijo.'),
    (23.30, 26.40, 'Las cosas buenas no tienen que salir perfectas.'),
]

def syl(w):
    w = ''.join(ch for ch in w.lower() if ch.isalpha())
    v = 'aeiouáéíóúü'; n = 0; prev = False
    for i, ch in enumerate(w):
        isv = ch in v
        if isv and not prev: n += 1
        elif isv and prev:   # hiato con vocal fuerte o tilde
            if (ch in 'aeoáéó' and w[i - 1] in 'aeoáéó') or ch in 'áéíóú' and w[i - 1] in 'iu' or w[i - 1] in 'íú': n += 1
        prev = isv
    return max(1, n)

def word_times(t0, t1, text):
    toks = text.split(); pauses = sum(1 for w in toks if w.endswith('…'))
    total = sum(syl(w) for w in toks); per = (t1 - t0 - 0.3 * pauses) / total
    out, t = [], t0
    for w in toks:
        d = syl(w) * per; out.append((round(t, 2), round(t + d, 2), w)); t += d + (0.3 if w.endswith('…') else 0)
    return out

WORDS = [w for l in LINES for w in word_times(*l)]

# ---------------- easing y pistas ----------------
def eio(x): x = clamp(x); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def ein(x): x = clamp(x); return x ** 3
def eback(x, s=1.5): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2

def track(t, keys, fn=eio):
    """keys = [(t, valor), ...]; valor número o tupla. Interpola con easing por tramo (fn o 3.er elemento de la clave)."""
    if t <= keys[0][0]: return keys[0][1]
    for (ta, va, *ea), (tb, vb, *eb) in zip(keys, keys[1:]):
        if t <= tb:
            f = (eb[0] if eb else fn); k = f((t - ta) / (tb - ta))
            if isinstance(va, tuple): return tuple(lerp(a, b, k) for a, b in zip(va, vb))
            return lerp(va, vb, k)
    return keys[-1][1]

def spline(t, keys):
    """Catmull-Rom con tiempos no uniformes: velocidad continua (la cámara nunca frena en seco)."""
    if t <= keys[0][0]: return keys[0][1]
    if t >= keys[-1][0]: return keys[-1][1]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= t)
    t0, p0 = keys[i]; t1, p1 = keys[i + 1]; h = t1 - t0; u = (t - t0) / h
    def tan(j):
        if j == 0 or j == len(keys) - 1: return tuple(0 for _ in keys[j][1])
        return tuple((b - a) / (keys[j + 1][0] - keys[j - 1][0]) for a, b in zip(keys[j - 1][1], keys[j + 1][1]))
    m0, m1 = tan(i), tan(i + 1)
    h00 = 2 * u ** 3 - 3 * u ** 2 + 1; h10 = u ** 3 - 2 * u ** 2 + u; h01 = -2 * u ** 3 + 3 * u ** 2; h11 = u ** 3 - u ** 2
    return tuple(h00 * a + h10 * h * ma + h01 * b + h11 * h * mb for a, b, ma, mb in zip(p0, p1, m0, m1))

# ---------------- cámara: un solo plano continuo ----------------
CAM = [  # (t, (log zoom, cx, cy)); el punto (cx, cy) del mundo queda en (540, 800) de la pantalla
    (0.0, (3.8, 560, 930)), (0.7, (3.6, 556, 936)), (3.0, (1.55, 500, 1090)), (4.6, (1.75, 450, 1140)),
    (6.6, (1.6, 600, 1080)), (9.6, (1.3, 800, 1090)), (12.4, (1.6, 700, 1085)), (14.6, (2.05, 820, 1085)),
    (16.6, (1.62, 720, 1075)), (19.6, (1.8, 640, 1060)), (22.4, (1.95, 600, 1010)), (26.2, (3.6, 562, 930)),
    (27.5, (3.75, 560, 928)),
]
CAM = [(t, (math.log(z), x, y)) for t, (z, x, y) in CAM]
def cam(t):
    lz, x, y = spline(t, CAM)
    return math.exp(lz), x + math.sin(t * 0.7) * 3, y + math.sin(t * 0.9 + 1) * 2   # leve respiración de cámara

# ---------------- utilidades de dibujo ----------------
def fill(ctx, h, a=1.0): ctx.set_source_rgba(*hexc(h, a)); ctx.fill()
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def vgrad(ctx, x, y, w, h, c0, c1, a0=1.0, a1=1.0):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *hexc(c0, a0)); g.add_color_stop_rgba(1, *hexc(c1, a1))
    ctx.rectangle(x, y, w, h); ctx.set_source(g); ctx.fill()
INK = '#3a2630'

R = random.Random(11)
TILE = {(i, j): R.uniform(-0.05, 0.05) for i in range(-12, 16) for j in range(6)}
SPECK = [(R.uniform(-600, 820), R.uniform(1032, 1066), R.uniform(1.5, 3.5)) for _ in range(90)]
DUST = [(R.uniform(0, 1), R.uniform(0, 1), R.uniform(0, 6.28), R.uniform(2, 4.5)) for _ in range(45)]

def tint(col, d):
    r, g, b, a = hexc(col); return (clamp(r + d), clamp(g + d), clamp(b + d), a)

def kitchen(ctx, t, door, glow):
    # pared con papel de rayas y florecitas
    vgrad(ctx, -700, -500, 2700, FLOOR + 500, '#f7e6cb', '#eccb9e')
    for x in range(-700, 2000, 72):
        ctx.rectangle(x, -500, 28, FLOOR + 500); ctx.set_source_rgba(1, 1, 1, 0.14); ctx.fill()
        for y in range(-460, int(FLOOR), 120): circle(ctx, x + 50, y + (x // 72 % 2) * 60, 5, hexc('#e3a27a', 0.35))
    # reloj de pared
    cx, cy = 1030, 300
    circle(ctx, cx + 6, cy + 8, 74, (0, 0, 0, 0.12)); circle(ctx, cx, cy, 74, hexc('#8a4b2f')); circle(ctx, cx, cy, 60, hexc('#fffaf0'))
    for i in range(12):
        a = i * math.pi / 6; limb(ctx, [(cx + math.cos(a) * 50, cy + math.sin(a) * 50), (cx + math.cos(a) * 56, cy + math.sin(a) * 56)], 4, INK)
    for ang, L, wdt in ((t * 0.05 - 1.2, 40, 6), (t * 0.6 + 0.4, 50, 4)):
        limb(ctx, [(cx, cy), (cx + math.cos(ang) * L, cy + math.sin(ang) * L)], wdt, INK)
    # armarios altos
    ctx.rectangle(-700, 340, 1520, 360); fill(ctx, '#b9784a')
    for i, x in enumerate(range(-680, 800, 250)):
        rrect(ctx, x, 360, 230, 320, 10); fill(ctx, '#cf8f5b'); rrect(ctx, x + 22, 382, 186, 276, 8); fill(ctx, '#c07f4e')
        rrect(ctx, x + 22, 382, 186, 20, 8); fill(ctx, '#e0a774', 0.6)
        circle(ctx, x + (200 if i % 2 else 30), 620, 10, hexc('#f2d28c'))
    vgrad(ctx, -700, 700, 1520, 70, '#000000', '#000000', 0.28, 0.0)
    # azulejos
    for i in range(-11, 13):
        for j in range(5):
            x, y = i * 64, 770 + j * 56
            if x > 820 - 64 or x < -700: continue
            ctx.rectangle(x + 2, y + 2, 60, 52); ctx.set_source_rgba(*tint('#e3f0f2', TILE[(i, j)])); ctx.fill()
            if (i + j) % 7 == 0: circle(ctx, x + 32, y + 28, 10, hexc('#5aa7c7', 0.55))
    vgrad(ctx, -700, 700, 1520, 60, '#000000', '#000000', 0.18, 0.0)
    # ventana con cortinas y jardín
    wx, wy, ww, wh = 880, 430, 300, 430
    vgrad(ctx, wx, wy, ww, wh, '#8fd0ff', '#fde2b8')
    circle(ctx, wx + 210, wy + 300, 46, hexc('#fff3c8', 0.95))
    ctx.move_to(wx, wy + 340); ctx.curve_to(wx + 90, wy + 290, wx + 190, wy + 320, wx + ww, wy + 300); ctx.line_to(wx + ww, wy + wh); ctx.line_to(wx, wy + wh)
    ctx.close_path(); fill(ctx, '#7cc27f')
    circle(ctx, wx + 70, wy + 330, 46, hexc('#4f9e5e')); limb(ctx, [(wx + 70, wy + 360), (wx + 70, wy + 420)], 12, '#7a5236')
    for x in range(wx, wx + ww, 18): limb(ctx, [(x, wy + wh - 40), (x + 6, wy + wh)], 3, '#5ba765')
    ctx.rectangle(wx, wy, ww, wh); ctx.set_line_width(22); ctx.set_source_rgba(*hexc('#fbf7ef')); ctx.stroke()
    limb(ctx, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 12, '#fbf7ef'); limb(ctx, [(wx, wy + wh * 0.45), (wx + ww, wy + wh * 0.45)], 12, '#fbf7ef')
    ctx.rectangle(wx - 30, wy + wh, ww + 60, 26); fill(ctx, '#f3ede2'); ctx.rectangle(wx - 30, wy + wh + 26, ww + 60, 10); fill(ctx, '#000000', 0.12)
    rrect(ctx, wx + 190, wy + wh - 60, 60, 60, 8); fill(ctx, '#d9703f')            # maceta en el alféizar
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.45 + math.sin(t * 1.2 + k) * 0.04
        ctx.save(); ctx.translate(wx + 220, wy + wh - 60); ctx.rotate(a); ctx.scale(1, 0.45); circle(ctx, 40, 0, 30, hexc('#3f9a58')); ctx.restore()
    for sx in (-1, 1):   # cortinas con pliegues que se mueven un poco
        x0 = wx - 40 if sx < 0 else wx + ww - 30; sw = math.sin(t * 0.8 + sx) * 6
        ctx.move_to(x0, wy - 40); ctx.line_to(x0 + 70, wy - 40)
        ctx.curve_to(x0 + 70 + sw, wy + 200, x0 + 60 - sw, wy + 380, x0 + 76 + sw, wy + wh + 10); ctx.line_to(x0 - 6 + sw, wy + wh + 10)
        ctx.close_path(); fill(ctx, '#e8604f')
        for f in range(3): limb(ctx, [(x0 + 18 + f * 18, wy - 30), (x0 + 16 + f * 18 + sw, wy + wh)], 4, '#c9473a')
    limb(ctx, [(wx - 60, wy - 44), (wx + ww + 60, wy - 44)], 10, '#8a4b2f')
    # nevera con dibujo infantil e imanes
    fx = 1270
    rrect(ctx, fx + 12, 560 + 14, 250, 890, 30); fill(ctx, '#000000', 0.12)
    rrect(ctx, fx, 560, 250, 890, 30); fill(ctx, '#eef3f6')
    g = cairo.LinearGradient(fx, 0, fx + 250, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0.5); g.add_color_stop_rgba(1, 0.6, 0.7, 0.8, 0.25)
    rrect(ctx, fx, 560, 250, 890, 30); ctx.set_source(g); ctx.fill()
    limb(ctx, [(fx + 6, 830), (fx + 244, 830)], 4, '#c9d3da'); limb(ctx, [(fx + 30, 640), (fx + 30, 780)], 12, '#b8c2ca'); limb(ctx, [(fx + 30, 880), (fx + 30, 1100)], 12, '#b8c2ca')
    ctx.save(); ctx.translate(fx + 150, 990); ctx.rotate(0.06)
    ctx.rectangle(-70, -90, 140, 170); fill(ctx, '#ffffff'); ctx.move_to(-40, 20); ctx.line_to(0, -20); ctx.line_to(40, 20); ctx.close_path(); fill(ctx, '#e8455f')
    ctx.rectangle(-30, 20, 60, 45); fill(ctx, '#ffc93c'); circle(ctx, 45, -60, 16, hexc('#ffb400'))
    circle(ctx, 0, -92, 9, hexc('#4ab5ff')); ctx.restore()
    for mx, my, mc in ((fx + 110, 650, '#2fbf9b'), (fx + 190, 700, '#ff7aa8'), (fx + 70, 1160, '#ffc93c')): circle(ctx, mx, my, 13, hexc(mc))
    # puerta al pasillo (por aquí entra la nieta)
    dx = 1580
    ctx.rectangle(dx, 500, 260, FLOOR - 500); fill(ctx, '#5a3a2a'); vgrad(ctx, dx + 16, 516, 228, FLOOR - 516, '#3a2b36', '#57405a')
    ctx.move_to(dx + 16, 516); ctx.line_to(dx + 120, 540); ctx.line_to(dx + 120, FLOOR - 10); ctx.line_to(dx + 16, FLOOR); ctx.close_path(); fill(ctx, '#a8693f')
    circle(ctx, dx + 100, 1000, 9, hexc('#f2d28c'))
    # encimera de mármol
    ctx.rectangle(-700, 1030, 1525, 40); fill(ctx, '#efe8dc')
    for x, y, r in SPECK: circle(ctx, x, y, r, hexc('#b9ad9a', 0.5))
    ctx.rectangle(-700, 1062, 1525, 8); fill(ctx, '#000000', 0.12)
    # objetos de la encimera: botes, bol con harina y rodillo, bote de cucharas
    for i, (x, h, c) in enumerate(((-150, 150, '#f4efe4'), (-60, 120, '#e7c38a'))):
        rrect(ctx, x, 1030 - h, 76, h, 14); fill(ctx, '#ffffff', 0.55); rrect(ctx, x + 6, 1030 - h * 0.7, 64, h * 0.7 - 6, 10); fill(ctx, c)
        rrect(ctx, x - 4, 1030 - h - 18, 84, 22, 8); fill(ctx, '#c9473a' if i == 0 else '#2f8fbf')
    ctx.save(); ctx.translate(130, 1030); ctx.scale(1, 0.5); circle(ctx, 0, -40, 95, hexc('#5aa7c7')); circle(ctx, 0, -60, 75, hexc('#f6f1e6')); ctx.restore()
    ctx.move_to(35, 1022); ctx.arc_negative(130, 1010, 95, math.pi, 0); fill(ctx, '#4a95b8')
    limb(ctx, [(10, 1005), (240, 975)], 22, '#d9a86e')
    rrect(ctx, 760, 925, 50, 105, 10); fill(ctx, '#e8604f')
    for k, a in enumerate((-0.25, 0.05, 0.3)): limb(ctx, [(785, 940), (785 + math.sin(a) * 90, 940 - math.cos(a) * 90)], 9 - k, '#b9784a')
    # muebles bajos
    ctx.rectangle(-700, 1070, 1525, FLOOR - 1070); fill(ctx, '#c9874f')
    for x in list(range(-680, 210, 222)) + [550]:
        w = 205 if x != 550 else 255
        rrect(ctx, x, 1090, w, 320, 10); fill(ctx, '#d99a62'); rrect(ctx, x + 18, 1110, w - 36, 280, 8); fill(ctx, '#cc8c56')
        limb(ctx, [(x + w / 2 - 30, 1135), (x + w / 2 + 30, 1135)], 9, '#f2d28c')
    ctx.rectangle(-700, FLOOR - 36, 1525, 36); fill(ctx, '#6b3f26')
    # horno (puerta que se abre hacia abajo, con brillo naranja dentro)
    ox0, ox1, top, hinge = 210, 530, 1130, 1420
    ctx.rectangle(ox0, 1072, ox1 - ox0, FLOOR - 1072); vgrad(ctx, ox0, 1072, ox1 - ox0, FLOOR - 1072, '#b7bec7', '#8d96a1')
    for i in range(4): circle(ctx, ox0 + 60 + i * 66, 1100, 13, hexc('#3b3f48')); circle(ctx, ox0 + 60 + i * 66, 1096, 5, hexc('#d9dde3'))
    ctx.rectangle(ox0 + 22, top + 10, ox1 - ox0 - 44, hinge - top - 20); fill(ctx, '#2a1e1e')
    gl = cairo.RadialGradient((ox0 + ox1) / 2, 1300, 10, (ox0 + ox1) / 2, 1300, 200)
    gl.add_color_stop_rgba(0, 1, 0.55, 0.2, 0.85 * glow); gl.add_color_stop_rgba(1, 1, 0.35, 0.1, 0.0)
    ctx.rectangle(ox0 + 22, top + 10, ox1 - ox0 - 44, hinge - top - 20); ctx.set_source(gl); ctx.fill()
    for y in (1250, 1340): limb(ctx, [(ox0 + 30, y), (ox1 - 30, y)], 5, '#6b5a55')
    a = door * 1.5
    ty = hinge - (hinge - top) * math.cos(a) + 0.35 * (hinge - top) * math.sin(a); spread = 24 * math.sin(a)
    ctx.move_to(ox0 + 6, hinge); ctx.line_to(ox1 - 6, hinge); ctx.line_to(ox1 - 6 + spread, ty); ctx.line_to(ox0 + 6 - spread, ty); ctx.close_path()
    g = cairo.LinearGradient(0, ty, 0, hinge); g.add_color_stop_rgba(0, *hexc('#c9d0d8')); g.add_color_stop_rgba(1, *hexc('#9aa3ad'))
    ctx.set_source(g); ctx.fill()
    if door < 0.5:   # cristal y asa
        k = (hinge - ty) / (hinge - top)
        ctx.rectangle(ox0 + 40, ty + 40 * k, ox1 - ox0 - 80, (hinge - ty) - 90 * k); fill(ctx, '#1d1416', 0.85)
        ctx.rectangle(ox0 + 40, ty + 40 * k, ox1 - ox0 - 80, (hinge - ty) - 90 * k); ctx.set_source(gl); ctx.fill()
        limb(ctx, [(ox0 + 50, ty + 18 * k), (ox1 - 50, ty + 18 * k)], 14, '#e9edf1')
    # suelo en perspectiva (baldosas) con sombra en el rodapié
    vpx, vpy = 540, 700
    rows = [FLOOR + 26 * (i ** 1.35) for i in range(0, 22)]
    for r in range(len(rows) - 1):
        y0, y1 = rows[r], rows[r + 1]; k0 = (y0 - vpy) / (FLOOR - vpy); k1 = (y1 - vpy) / (FLOOR - vpy)
        for cidx in range(-14, 22):
            xa, xb = -700 + cidx * 110, -700 + (cidx + 1) * 110
            ctx.move_to(vpx + (xa - vpx) * k0, y0); ctx.line_to(vpx + (xb - vpx) * k0, y0); ctx.line_to(vpx + (xb - vpx) * k1, y1); ctx.line_to(vpx + (xa - vpx) * k1, y1)
            ctx.close_path(); fill(ctx, '#e2c08f' if (r + cidx) % 2 else '#d3ab78')
    vgrad(ctx, -700, FLOOR, 2700, 110, '#4a2a1a', '#4a2a1a', 0.32, 0.0)
    ctx.rectangle(820, FLOOR - 26, 1100, 26); fill(ctx, '#b9784a')

def light_beam(ctx, t):
    """Rayo de luz de la ventana con polvo flotando (se pinta encima, en modo suma)."""
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    pts = [(1180, 430), (880, 860), (330, 2000), (1050, 2000)]
    g = cairo.LinearGradient(1150, 450, 600, 1900); g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.16); g.add_color_stop_rgba(1, 1, 0.85, 0.6, 0.0)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.set_source(g); ctx.fill()
    for u, v, ph, r in DUST:
        y = 600 + ((v * 1300 + t * 18) % 1300); x0 = lerp(1100, 500, (y - 500) / 1500) + (u - 0.5) * 300
        circle(ctx, x0 + math.sin(t * 0.6 + ph) * 14, y, r, (1, 0.95, 0.8, 0.25 + 0.2 * math.sin(t * 1.5 + ph)))
    ctx.restore()

def foreground(ctx, t, cx, z):
    """Mesa con mantel en primer plano (paralaje: se mueve más rápido que el fondo)."""
    ctx.save(); ctx.translate(-(cx - 700) * 0.35, 0)
    ctx.move_to(1180, 1730); ctx.line_to(2000, 1730); ctx.line_to(2000, 2300); ctx.line_to(1180, 2300); ctx.close_path(); fill(ctx, '#f3ede2')
    for i in range(0, 900, 60):
        ctx.rectangle(1180 + i, 1730, 30, 570); fill(ctx, '#e8604f', 0.55)
    for j in range(0, 570, 60):
        ctx.rectangle(1180, 1730 + j, 820, 30); fill(ctx, '#e8604f', 0.35)
    vgrad(ctx, 1180, 1730, 820, 40, '#ffffff', '#ffffff', 0.35, 0)
    ctx.save(); ctx.translate(1330, 1700); ctx.scale(1, 0.4); circle(ctx, 0, 0, 120, hexc('#5aa7c7')); circle(ctx, 0, -20, 100, hexc('#f6f1e6')); ctx.restore()
    for k, (ax, ay, ac) in enumerate(((-50, -40, '#e8455f'), (20, -55, '#ffc93c'), (70, -30, '#7cc27f'), (-10, -70, '#e8455f'))):
        circle(ctx, 1330 + ax, 1690 + ay, 42, hexc(ac)); circle(ctx, 1330 + ax - 12, 1690 + ay - 14, 10, (1, 1, 1, 0.45))
    ctx.restore()

# ---------------- personaje con contorno, luz y sombra ----------------
def styled(ctx, P, z, light_x):
    ctx.push_group(); hands = person(ctx, P); pat = ctx.pop_group()
    ctx.save(); ctx.translate(-46, -10); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.07); ctx.mask(pat); ctx.restore()   # sombra en pared/muebles
    s = P.get('s', 1); fx = P['x']
    ctx.save(); ctx.translate(fx - 30, FLOOR + 6); ctx.scale(1, 0.16)
    g = cairo.RadialGradient(0, 0, 10, 0, 0, 150 * s); g.add_color_stop_rgba(0, 0.2, 0.1, 0.05, 0.32); g.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0)
    ctx.arc(0, 0, 150 * s, 0, 2 * math.pi); ctx.set_source(g); ctx.fill(); ctx.restore()
    o = 5.5 / z
    for k in range(8):   # contorno
        a = k * math.pi / 4
        ctx.save(); ctx.translate(math.cos(a) * o, math.sin(a) * o); ctx.set_source_rgba(*hexc(INK, 0.9)); ctx.mask(pat); ctx.restore()
    ctx.set_source(pat); ctx.paint()
    g = cairo.LinearGradient(fx - 160 * s, 0, fx + 160 * s, 0)   # luz cálida desde la ventana (derecha), sombra a la izquierda
    g.add_color_stop_rgba(0, 0.15, 0.08, 0.25, 0.20); g.add_color_stop_rgba(0.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 1, 0.85, 0.6, 0.16)
    ctx.set_source(g); ctx.mask(pat)
    return hands

def world_to_local(P, w):
    s = P['s']; return ((w[0] - P['x']) / s, (w[1] - P.get('y', FLOOR)) / s)

def face_at(t, keys):
    """Cara según el tiempo; cada cambio cae dentro de un parpadeo para que no salte."""
    f = keys[0][1]
    for tk, fk in keys:
        if t >= tk: f = fk
    blink = any(abs(t - tk) < 0.07 for tk, _ in keys[1:])
    return f, blink

def walker(t, keys):
    """Posición x con easing y paso sincronizado con la distancia (sin patinar); la amplitud del paso arranca y para suave."""
    x = track(t, keys); v = abs(track(t + 0.04, keys) - track(t - 0.04, keys)) / 0.08
    return x, x * 0.055, clamp(v / 120)

# ---------------- historia ----------------
S_AB, S_NI = 1.55, 1.8
X_AB = [(0, 560), (3.0, 560), (3.9, 470), (5.6, 470), (6.5, 560)]
X_NI = [(7.4, 1760), (9.9, 860), (18.6, 860), (19.5, 700)]
F_AB = [(0, 'sad'), (3.65, 'wow'), (5.1, 'sad'), (7.9, 'wow'), (10.2, 'strain'), (12.7, 'sad'), (15.8, 'smile'), (19.1, 'happy')]
F_NI = [(0, 'smile'), (9.3, 'wow'), (10.4, 'smile'), (12.8, 'determined'), (14.45, 'wow'), (15.65, 'happy')]

def tray_world(t, hands_ab):
    if t < 4.35: return (370, 1305), 'horno'
    if t < 6.45: return ((hands_ab[0][0] + hands_ab[1][0]) / 2, (hands_ab[0][1] + hands_ab[1][1]) / 2 - 8), 'manos'
    return (700, 1024), 'encimera'

def ab_hands(t, X):
    s = S_AB; y = lambda v: v
    cheek = [(X - 66, 1000), (X + 66, 1000)]; rest = [(X - 99, 1267), (X + 99, 1267)]
    keysL = [(0, cheek[0]), (2.8, cheek[0]), (3.5, (X - 95, 1240)), (3.85, (X - 95, 1250)), (4.3, (290, 1300), eback),
             (5.0, (X - 92, 1150)), (5.6, (X - 92, 1150)), (6.45, (610, 1030)), (7.1, rest[0]), (7.9, rest[0]), (8.3, (X - 85, 1120), eback),
             (10.0, (X - 85, 1120)), (10.2, (X - 85, 1120)), (11.9, (X - 30, 1200)),
             (12.7, (X - 30, 1200)), (13.1, (X - 35, 1010), eback), (15.6, (X - 35, 1010)), (16.0, (X - 25, 1120), eback), (19.1, (X - 25, 1120)),
             (20.6, (X - 42, 958)), (21.6, (X - 42, 958)), (22.4, (X - 30, 1120)), (27.5, (X - 30, 1120))]
    keysR = [(0, cheek[1]), (2.8, cheek[1]), (3.5, (X + 95, 1240)), (3.85, (X + 95, 1250)), (4.3, (450, 1300), eback),
             (5.0, (X + 92, 1150)), (5.6, (X + 92, 1150)), (6.45, (790, 1030)), (7.1, rest[1]), (7.9, rest[1]), (8.3, (X + 85, 1120), eback),
             (10.0, (X + 85, 1120)), (10.5, (745, 1150), eio), (10.95, (650, 930), eio), (11.35, (700, 990), eout), (11.9, (X + 30, 1200)), (12.7, (X + 30, 1200)), (13.1, (X + 35, 1010), eback), (15.6, (X + 35, 1010)),
             (16.0, (X + 25, 1120), eback), (19.1, (X + 25, 1120)), (19.9, (690, 1180)), (27.5, (690, 1180))]
    return track(t, keysL), track(t, keysR)

def cloth(ctx, t, hands_ab, nieta_hand):
    """Paño de cuadros: colgado del asa del horno, lanzado con un arco y posado sobre la bandeja; la nieta levanta una esquina."""
    if t < 10.5: x, y, mode = 745, 1142, 'colgado'
    elif t < 11.35: x, y, mode = hands_ab[1][0], hands_ab[1][1], 'mano'
    else: x, y, mode = 700, 1010, 'tapado'
    ctx.save()
    if mode == 'tapado':
        k = eout((t - 11.35) / 0.45); lift = 0
        if 12.85 < t < 15.6: lift = eio((t - 12.85) / 0.4) * 46
        top = lerp(960, 1006, k)
        ctx.move_to(590, 1030); ctx.curve_to(600, top, 640, top - 6, 700, top - 4); ctx.curve_to(760, top - 6, 800, top - lift, 812, 1030 - lift * 1.2)
        for i in range(6): ctx.line_to(812 - i * 37, 1030 + (8 if i % 2 else 0))
        ctx.close_path()
    else:
        sw = math.sin(t * 6) * 6 if mode == 'mano' else math.sin(t * 1.3) * 2
        ctx.move_to(x - 40, y); ctx.line_to(x + 40, y); ctx.curve_to(x + 46 + sw, y + 60, x + 36 + sw, y + 110, x + 42 + sw, y + 150)
        ctx.line_to(x - 38 + sw, y + 150); ctx.curve_to(x - 44 + sw, y + 100, x - 34, y + 50, x - 40, y); ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source_rgba(*hexc('#fbf4ea')); ctx.fill_preserve(); ctx.clip()
    for i in range(-30, 30):
        ctx.rectangle(400 + i * 28, 900, 14, 400); ctx.set_source_rgba(*hexc('#e8455f', 0.55)); ctx.fill()
        ctx.rectangle(300, 900 + i * 28, 700, 14); ctx.set_source_rgba(*hexc('#e8455f', 0.4)); ctx.fill()
    ctx.reset_clip(); ctx.new_path(); ctx.append_path(path); ctx.set_line_width(4); ctx.set_source_rgba(*hexc(INK)); ctx.stroke()
    ctx.restore()

def cookie(ctx, x, y, r, burnt=1.0, bite=False):
    ctx.save()
    if bite:
        ctx.arc(x + r * 0.75, y - r * 0.55, r * 0.55, 0, 2 * math.pi); ctx.rectangle(x - 300, y - 300, 600, 600)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    col = mix(hexc('#d8a25e'), hexc('#4a2c1f'), burnt)
    circle(ctx, x, y, r + 3, hexc(INK)); circle(ctx, x, y, r, col)
    for dx, dy in ((-0.4, -0.2), (0.3, 0.3), (0.1, -0.45), (-0.2, 0.45)): circle(ctx, x + dx * r, y + dy * r, r * 0.16, hexc('#2a1712', 0.8))
    ctx.restore()

def tray(ctx, pos, t):
    x, y = pos
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -104, -14, 208, 26, 8); fill(ctx, INK); rrect(ctx, -100, -12, 200, 22, 7); fill(ctx, '#c2c9d1')
    for i, cx in enumerate((-68, -22, 24, 70)):
        if t > 13.6 and i == 3: continue   # la que coge la nieta
        cookie(ctx, cx, -22, 20, burnt=0.85)
    ctx.restore()

R2 = random.Random(5)
SMOKE = []
for i in range(220):
    tb = R2.uniform(-4.0, 12.0)
    if tb < 3.7 and R2.random() < 0.55: continue
    SMOKE.append((tb, R2.uniform(0, 1), R2.uniform(0, 6.28), R2.uniform(0.8, 1.3)))

def smoke(ctx, t, hands_ab):
    for tb, u, ph, sz in SMOKE:
        a = t - tb
        if a < 0 or a > 4.5: continue
        if tb < 3.7: x0, y0, life, amt = lerp(240, 520, u), 1138, 4.5, 0.7
        elif tb < 4.6: x0, y0, life, amt = lerp(240, 520, u), lerp(1150, 1380, (u * 7) % 1), 3.2, 1.0
        elif tb < 11.5:
            (tx, ty), _ = tray_world(tb, ab_hands(tb, track(tb, X_AB)))
            x0, y0, life, amt = tx + (u - 0.5) * 150, ty - 20, 2.6, 0.7 * (1 - (tb - 4.6) / 7)
        else: continue
        if a > life: continue
        k = a / life
        x = x0 + a * 18 + math.sin(a * 1.4 + ph) * 22; y = y0 - a * (95 if tb >= 3.7 else 70)
        r = (22 + a * 30) * sz; al = amt * 0.20 * (1 - k) * min(1, a * 3)
        g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0.6, 0.57, 0.6, al); g.add_color_stop_rgba(1, 0.6, 0.57, 0.6, 0)
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()

HEARTS2 = [(R.uniform(120, 300), R.uniform(0, 2.2), R.uniform(16, 28), R.uniform(0, 6.28)) for _ in range(9)]
CRUMB = [(R.uniform(-1, 1), R.uniform(0.3, 1), R.uniform(3, 6)) for _ in range(10)]

def frame(ctx, t):
    z, cx, cy = cam(t)
    ctx.save(); ctx.translate(540, 800); ctx.scale(z, z); ctx.translate(-cx, -cy)
    door = track(t, [(0, 0), (3.75, 0), (4.05, 1.0, eout), (6.0, 1.0), (6.9, 0.0)])
    glow = track(t, [(0, 0.9), (4.0, 0.9), (6.9, 0.25)])
    kitchen(ctx, t, door, glow)
    breath = 0.015 * math.sin(t * 2.1)
    # abuela
    X, ph, amp = walker(t, X_AB)
    crouch = track(t, [(0, 0), (3.55, 0), (3.7, -0.06), (4.15, 0.55, eout), (4.6, 0.55), (5.1, 0.0, eio), (27.5, 0)])
    hl, hr = ab_hands(t, X)
    fa, bl = face_at(t, F_AB)
    PA = dict(kind='abuela', x=X, s=S_AB, crouch=max(0, crouch + breath), lift=max(0, -crouch) * 60, walk=ph, walk_amp=amp, face=fa,
              blink=bl or blinkat(t, 3.1, 1.4), look=track(t, [(0, 0), (7.6, 0), (8.0, 0.9), (12.6, 0.9), (13.0, 0.6), (19.0, 0.6), (19.6, 0.3)]),
              sweat=t + 0.5 if (t < 3.6 or 10.2 <= t < 12.7) else 0, tear=(t - 19.4) * 0.45 if t > 19.4 else 0, rel=False)
    PA['hL'] = world_to_local(PA, hl); PA['hR'] = world_to_local(PA, hr)
    pos, where = tray_world(t, (hl, hr))
    if where != 'manos': tray(ctx, pos, t)
    if t < 10.5 or t >= 11.35: cloth(ctx, t, (hl, hr), None)
    hands_ab = styled(ctx, PA, z, 1100)
    if where == 'manos': tray(ctx, pos, t)
    if 10.5 <= t < 11.35: cloth(ctx, t, (hl, hr), None)
    # nieta
    if t > 7.3:
        XN, phn, ampn = walker(t, X_NI)
        jump = track(t, [(0, 0), (15.6, 0), (15.85, -0.45, eout), (16.2, 0.9, eout), (16.5, 0.0, ein), (16.7, -0.25, eout), (17.0, 0, eio)])
        reach = track(t, [(0, 0), (12.7, 0), (13.0, 1.0, eio), (13.8, 1.0), (14.2, 0, eio)])
        PN = dict(kind='nieta', x=XN, s=S_NI, walk=phn, walk_amp=ampn, crouch=max(0, -jump) + breath, lift=max(0, jump) * 70 + reach * 22,
                  rel=False, thumb=16.3 < t < 18.5, look=track(t, [(0, -0.6), (9.9, -0.6), (10.4, -1.0), (16.0, -0.3), (19.0, -1.0)]))
        fn, bln = face_at(t, F_NI); PN['face'] = fn; PN['blink'] = bln or blinkat(t, 2.8, 1.1)
        restL, restR = (XN - 70, 1255), (XN + 70, 1255)
        mouth = (XN - 12, 1450 - (205 - 26) * S_NI - reach * 22 * S_NI)
        hlN = track(t, [(0, restL), (12.75, restL), (13.2, (800, 1000), eio), (13.45, (790, 1012)), (13.75, (760, 1012), eio),
                        (14.3, (mouth[0] - 40, mouth[1] + 10), eback), (15.6, (mouth[0] - 40, mouth[1] + 20)), (16.0, (XN - 75, 1150)),
                        (18.6, (XN - 75, 1150)), (19.5, (600, 1235), eio), (27.5, (600, 1235))])
        hrN = track(t, [(0, restR), (16.1, restR), (16.4, (XN + 65, 1090), eback), (18.4, (XN + 65, 1090)), (18.8, restR), (19.0, restR),
                        (19.6, (628, 1215), eio), (27.5, (628, 1215))])
        PN['hL'] = world_to_local(PN, hlN); PN['hR'] = world_to_local(PN, hrN)
        handsN = styled(ctx, PN, z, 1100)
        if 13.6 < t < 18.6:
            hx, hy = handsN[0]; cookie(ctx, hx + 6, hy - 18, 20, burnt=0.85, bite=t > 14.4)
        if 14.4 < t < 15.6:
            for dx, sp, r in CRUMB:
                a = t - 14.4; circle(ctx, mouth[0] + 30 + dx * 60 * a, mouth[1] + 40 + 400 * a * a * sp, r, hexc('#5a3a25', 1 - a / 1.2 if a < 1.2 else 0))
        if 15.85 < t < 17.5:
            k = (t - 15.85) / 1.65
            for i in range(6):
                a = i * math.pi / 3 + k * 1.2; star(ctx, XN + math.cos(a) * (150 + 60 * k), 1060 + math.sin(a) * (140 + 60 * k), 18 * (1 - k) + 4, hexc('#ffd84d', 1 - k))
    if t > 19.3:
        for hx, d, r, ph in HEARTS2:
            a = (t - 19.3 - d) % 3.0
            if t - 19.3 < d or t - a > 22.6: continue
            heart(ctx, 630 + hx + math.sin(a * 2 + ph) * 18, 900 - a * 130, r * (0.6 + 0.4 * ease(a / 0.4)), hexc('#ff4fa3', 0.85 * (1 - a / 3)))
    smoke(ctx, t, hands_ab)
    light_beam(ctx, t)
    foreground(ctx, t, cx, z)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.8, 0.55, 0.06); g.add_color_stop_rgba(1, 0.4, 0.2, 0.1, 0.06)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    vignette(ctx)

def audio(path):
    s = Synth(DUR, seed=21)
    s.song(mood='tender', chords='warm', bpm=72, t0=0.0, dur=15.6, gain=0.8)
    s.song(mood='tender', chords='hope', bpm=80, t0=15.4, dur=DUR - 15.4, gain=0.8)
    env = np.ones(s.N); sr = s.SR
    for t0, t1, _ in LINES:   # la música baja 9 dB mientras habla la abuela
        a, b = int((t0 - 0.25) * sr), int((t1 + 0.25) * sr); ramp = int(0.25 * sr)
        seg_ = np.full(b - a, 10 ** (-9 / 20)); seg_[:ramp] = np.linspace(1, 10 ** (-9 / 20), ramp); seg_[-ramp:] = np.linspace(10 ** (-9 / 20), 1, ramp)
        env[a:b] = np.minimum(env[a:b], seg_)
    s.L *= env; s.R *= env
    for name, tt, g in (('swoosh', 0.1, 0.14), ('thud', 3.95, 0.16), ('swoosh', 4.05, 0.18), ('pop', 6.45, 0.12), ('swoosh', 10.95, 0.16),
                        ('pop', 11.4, 0.12), ('thud', 14.42, 0.22), ('pop', 14.47, 0.14), ('sparkle', 15.9, 0.22), ('chime', 19.5, 0.18)):
        s.sfx(name, tt, g)
    for k in range(int((9.9 - 7.4) / 0.42)): s.sfx('step', 7.5 + k * 0.42, 0.08)
    s.save(path)

def write_script(base):
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write('PILOTO NARRADO · «Las galletas quemadas» · abuela en primera persona · 27,5 s · 1080x1920 · 30 fps\n')
        f.write('NO PUBLICAR: demo para Alejandro. El vídeo va SIN voz y SIN subtítulos: los pone Jandrito con estos tiempos.\n\n')
        f.write('VOZ: abuela, cálida y tranquila, como contándoselo a alguien en la cocina; sonriendo en la última frase.\n')
        f.write('Empieza cada frase en su segundo exacto (tolerancia ±0,15 s) y no pases del «fin»: después viene acción sin voz.\n')
        f.write('«…» = pausa breve (~0,3 s). Ritmo aproximado: 4 sílabas por segundo.\n\n')
        f.write('FRASES (inicio – fin · texto · qué se ve)\n')
        what = ['primer plano de la abuela agobiada, humo del horno; la cámara se aleja a la cocina',
                'abre el horno (nube de humo) y saca la bandeja de galletas negras; la deja en la encimera',
                'entra la nieta por la derecha, huele y se sorprende; la abuela la mira pillada',
                'la abuela tapa la bandeja con el paño de cuadros y sonríe forzada',
                'tras la pausa del mordisco (12,7-16,0 sin voz: la nieta levanta el paño, coge una, cruje en 14,4), salta feliz con el pulgar arriba',
                'la nieta la abraza; a la abuela se le escapa una lágrima de alegría y se la seca',
                'la cámara vuelve despacio al primer plano de la abuela, ahora feliz (bucle con el principio)']
        for (t0, t1, txt), w in zip(LINES, what):
            f.write(f'{t0:5.2f} – {t1:5.2f} s · {txt}\n                 ({w})\n')
        f.write('\nSUBTÍTULOS PALABRA A PALABRA (inicio – fin · palabra); también en _palabras.srt y _frases.srt\n')
        for t0, t1, w in WORDS: f.write(f'{t0:5.2f} – {t1:5.2f}  {w}\n')
        f.write('\nZONA SEGURA DE SUBTÍTULOS: franja y 1450-1650 px, centrados, máximo 3 palabras a la vez.\n')
        f.write('Si la voz real dura más o menos, ajusta cada palabra al audio grabado (p. ej., con el transcriptor de CapCut), no a esta tabla.\n')
        f.write('\nMÚSICA: tender/warm 72 bpm (0-15,6 s) y tender/hope 80 bpm (15,4-27,5 s), baja 9 dB en cada frase. Efectos suaves: swoosh 0,1 · thud 3,95 (puerta del horno) · swoosh 4,05 (humo) · pop 6,45 · swoosh 10,95 (paño) · pop 11,4 · thud+pop 14,42 (crujido) · sparkle 15,9 · chime 19,5 · pasos 7,5-9,9.\n')
        f.write('PORTADA: segundo 0,0 (cara de la abuela agobiada con humo).\n')
    def srt(items, path):
        def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s_ = x % 60; return f'{h:02d}:{m:02d}:{int(s_):02d},{int(round((s_ % 1) * 1000)):03d}'
        with open(path, 'w', encoding='utf-8') as f:
            for i, (a, b, txt) in enumerate(items, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n')
    srt(LINES, base + '_frases.srt'); srt(WORDS, base + '_palabras.srt')

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'stills'
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); outdir = os.path.join(root, 'videos', 'luna', 'pilotos')
    os.makedirs(outdir, exist_ok=True); base = os.path.join(outdir, NAME)
    if mode == 'stills':
        render(frame, '/tmp/pil', DUR, stills=[float(x) for x in (sys.argv[2:] or ['0', '2', '4.2', '6', '9', '11.5', '13.5', '14.6', '16.2', '20', '24', '27.4'])])
    elif mode == 'hoja':
        contact_sheet(frame, DUR, '/tmp/hoja_pil.jpg', n=12)
    else:
        write_script(base); audio('/tmp/pil.wav'); render(frame, base + '.mp4', DUR, wav='/tmp/pil.wav')
        contact_sheet(frame, DUR, base + '_check.jpg', n=12); portada(frame, 0.0, base + '_portada.jpg')
