import sys, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from timing import *
import render as r1  # reuse background + scene texts + colors
T = r1.T

W, H = 1080, 1920
SCENES = r1.SCENES
BG, HY = r1.BG, r1.HY
FB, FX = r1.FB, r1.FX
rng = np.random.default_rng(3)

# ---- Experimento dic 2026 (todo opcional en scenes.py; sin nada, el vídeo sale igual que antes)
import scenes as _S
# HOOK (HOOK_V2 = True, o FAST_CUT): titular completo desde t=0 en la 1.ª escena, sin destello, glitch ni sacudida,
# y texto dentro de la zona segura (64 px a la izquierda, 160 px a la derecha).
SAFE_L, SAFE_R = (64, 160) if HOOK else (55, 55)
CX = (SAFE_L + W - SAFE_R) / 2 if HOOK else W / 2
TXT_MAX = 720 if HOOK else W - 110  # ancho máximo del texto (deja margen para zooms y rebotes)
# MITAD INFERIOR: GAME_IMAGES = ["/ruta/abs/img.jpg", ...] (+ IMAGE_CREDITS = ["Fuente", ...]) o, si no hay imagen
# con fuente y licencia claras, BOTTOM_PANEL = dict(top="GRATIS EN EPIC", big="24 DIC", tags=["PC"]).
GAME_IMAGES = list(getattr(_S, "GAME_IMAGES", []) or [])
IMAGE_CREDITS = list(getattr(_S, "IMAGE_CREDITS", []) or [])
BOTTOM_PANEL = getattr(_S, "BOTTOM_PANEL", None)
BOTTOM = bool(GAME_IMAGES or BOTTOM_PANEL)
BOX = (SAFE_L, 1000, W - SAFE_R, 1570)  # x0, y0, x1, y1 de la mitad inferior
TEXT_CY = 540 if BOTTOM else None  # con mitad inferior, el texto sube al tercio superior
# VIRAL = True: titular del gancho a tamaño máximo y subtítulos de 2-3 palabras sincronizados con la voz dentro de la
# mitad inferior (sobre la imagen o el panel), que cambian con cada frase. SUBS (opcional) = textos bien escritos de
# los subtítulos, uno por frase de VOICE (si no, se usa VOICE).
VIRAL = bool(getattr(_S, "VIRAL", False))
if VIRAL and not BOTTOM:
    BOTTOM_PANEL = dict(top="", big="", tags=[]); BOTTOM = True; TEXT_CY = 540

def make_el(txt, font, col, glow=True):
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb = d0.textbbox((0, 0), txt, font=font)
    pad = 50
    w, h = bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pos = (pad - bb[0], pad - bb[1])
    if glow:
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(g).text(pos, txt, font=font, fill=col + (255,))
        g = g.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(g); im.alpha_composite(g)
    d.text((pos[0] + 6, pos[1] + 8), txt, font=font, fill=(0, 0, 0, 200))
    d.text(pos, txt, font=font, fill=col)
    return im, bb[3] - bb[1]

# Canal (20 dic 2026: NEON PLAY pasa a llamarse Luna en Pánico). Opcional en scenes.py: CHANNEL_TAG y AVATAR.
CH_TAG = getattr(_S, "CHANNEL_TAG", "LUNA EN PÁNICO")
AVATAR = getattr(_S, "AVATAR", "assets/avatar.png")

def build_outro():
    av = Image.open(AVATAR).convert("RGBA").resize((560, 560))
    mask = Image.new("L", (560, 560), 0); ImageDraw.Draw(mask).ellipse([0, 0, 559, 559], fill=255)
    pad = 90; size = 560 + pad * 2
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ring = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([pad - 22, pad - 22, pad + 582, pad + 582], fill=T["accent"] + (255,))
    glow = ring.filter(ImageFilter.GaussianBlur(26)); im.alpha_composite(glow); im.alpha_composite(ring)
    im.paste(av, (pad, pad), mask)
    t1, _ = make_el("SÍGUEME", ImageFont.truetype(FB, 190), r1.WHITE)
    t2, _ = make_el(CH_TAG, ImageFont.truetype(FB, 84), T["accent"])
    subim, _ = make_el("curiosidades gamer cada día", ImageFont.truetype(FX, 54), (255, 255, 255), glow=False)
    y0, y1 = 280, 1480
    plate = Image.new("RGBA", (W - 80, y1 - y0), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, plate.width - 1, plate.height - 1], radius=T["radius"], fill=T["plate"] + (175,))
    lf = ImageFont.truetype(FX, 46); lw = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength("NO TE LO PIERDAS", font=lf)
    pill = Image.new("RGBA", (int(lw + 68), 80), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([0, 0, pill.width - 1, 79], radius=min(40, T["radius"]), fill=T["accent"])
    pd.text((pill.width / 2, 40), "NO TE LO PIERDAS", font=lf, fill=r1.WHITE, anchor="mm")
    return [(plate, W / 2, (y0 + y1) / 2, -0.01, "plate"), (pill, W / 2, y0, 0, "drop"),
            (im, W / 2, 700, 0, "pop"), (t1, W / 2, 1140, 1, "pop"), (t2, W / 2, 1290, 2, "pop"), (subim, W / 2, 1400, 3, "rise")]

def build(scene):
    if scene is None:
        return build_loop_close() if FAST else build_outro()
    dur, label, lines, sub = scene
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    items = []
    for txt, sz, col in lines:
        f = ImageFont.truetype(FB, sz)
        while d0.textlength(txt, font=f) > TXT_MAX:
            sz -= 6; f = ImageFont.truetype(FB, sz)
        items.append((txt, sz, col))
    if VIRAL and scene is SCENES[0]:  # gancho: cada línea al máximo que quepa en la zona segura
        big = []
        for txt, sz, col in items:
            z = sz  # parte del tamaño que ya cabe y crece mientras quepa
            while z < 260 and d0.textlength(txt, font=ImageFont.truetype(FB, z + 6)) <= TXT_MAX: z += 6
            big.append((txt, z, col))
        items = big
    gap = 18
    def heights(its):
        return sum(d0.textbbox((0, 0), t, font=ImageFont.truetype(FB, z))[3] - d0.textbbox((0, 0), t, font=ImageFont.truetype(FB, z))[1] for t, z, _ in its)
    if BOTTOM:  # que la placa quepa entre y=100 y y=960
        while heights(items) + gap * (len(items) - 1) > 520:
            items = [(t, max(40, int(z * 0.92)), c) for t, z, c in items]
    items = [make_el(t, ImageFont.truetype(FB, z), c) for t, z, c in items]
    total = sum(h for _, h in items) + gap * (len(items) - 1)
    y = (TEXT_CY if BOTTOM else H * T["ypos"]) - total / 2
    els = []  # (img, cx, cy, appear_beat, kind)
    for k, (im, h) in enumerate(items):
        els.append((im, CX, y + h / 2, k * APPEAR_STEP, "pop"))
        y += h + gap
    y0 = els[0][2] - items[0][1] / 2 - 150; y1 = y - gap + 190
    pw = (W - SAFE_L - SAFE_R + 48) if HOOK else (W - 80)
    plate = Image.new("RGBA", (int(pw), int(y1 - y0)), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, plate.width - 1, plate.height - 1], radius=T["radius"], fill=T["plate"] + (175,))
    lf = ImageFont.truetype(FX, 46); lw = d0.textlength(label, font=lf)
    pill = Image.new("RGBA", (int(lw + 68), 80), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([0, 0, pill.width - 1, 79], radius=min(40, T["radius"]), fill=T["accent"])
    pd.text((pill.width / 2, 40), label, font=lf, fill=r1.WHITE, anchor="mm")
    sz = 54; sf = ImageFont.truetype(FX, sz)
    while HOOK and d0.textlength(sub, font=sf) > TXT_MAX and sz > 30:
        sz -= 2; sf = ImageFont.truetype(FX, sz)
    subim, _ = make_el(sub, sf, (255, 255, 255), glow=False)
    pre = [(plate, CX, (y0 + y1) / 2, -0.01, "plate"), (pill, CX, y0, 0, "drop")]
    post = [(subim, CX, y1 - 85, len(lines) * APPEAR_STEP if APPEAR_STEP < 1 else len(lines), "rise")]
    return pre + els + post

def build_loop_close():
    """Cierre corto (modo FAST_CUT): repite la tarjeta del gancho, con el avatar y SÍGUEME integrados,
    para que el corte al primer fotograma parezca continuo."""
    els = build(SCENES[0])
    av = Image.open(AVATAR).convert("RGBA").resize((150, 150))
    mask = Image.new("L", (150, 150), 0); ImageDraw.Draw(mask).ellipse([0, 0, 149, 149], fill=255)
    ring = Image.new("RGBA", (174, 174), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, 173, 173], fill=T["accent"] + (255,))
    ring.paste(av, (12, 12), mask)
    f1 = ImageFont.truetype(FB, 64); d1 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    lw = d1.textlength("SÍGUEME", font=f1); f2 = ImageFont.truetype(FX, 40); lw2 = d1.textlength(CH_TAG, font=f2)
    rw = int(ring.width + 30 + max(lw, lw2) + 50); rh = ring.height + 30
    row = Image.new("RGBA", (rw, rh), (0, 0, 0, 0)); rd = ImageDraw.Draw(row)
    rd.rounded_rectangle([0, 0, rw - 1, rh - 1], radius=rh // 2, fill=T["plate"] + (235,), outline=T["accent"] + (255,), width=5)
    row.alpha_composite(ring, (15, 15))
    tx = ring.width + 45
    rd.text((tx, rh / 2 - 26), "SÍGUEME", font=f1, fill=r1.WHITE, anchor="lm")
    rd.text((tx, rh / 2 + 36), CH_TAG, font=f2, fill=T["accent"], anchor="lm")
    cy = BOX[3] - 105 if BOTTOM else 1450
    return [(e[0], e[1], e[2], 0, "static") for e in els] + [(row, CX, cy, 0, "static")]

def _round(im, r=40):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out

_BW, _BH = BOX[2] - BOX[0], BOX[3] - BOX[1]
_FRAME = []
_BOTTOM_SRC = []  # imágenes ya recortadas a la proporción de la caja, al 112 %
def _prep_bottom():
    for k, path in enumerate(GAME_IMAGES):
        src = Image.open(path).convert("RGB")
        tw, th = int(_BW * 1.12), int(_BH * 1.12)
        sc = max(tw / src.width, th / src.height)
        src = src.resize((max(tw, int(src.width * sc)), max(th, int(src.height * sc))), Image.LANCZOS)
        l, tp = (src.width - tw) // 2, (src.height - th) // 2
        src = src.crop((l, tp, l + tw, tp + th))
        cred = IMAGE_CREDITS[k] if k < len(IMAGE_CREDITS) else ""
        _BOTTOM_SRC.append((src, cred))
    if not _BOTTOM_SRC and BOTTOM_PANEL:
        tw, th = int(_BW * 1.12), int(_BH * 1.12)
        im = Image.new("RGB", (tw, th), T["plate"]); d = ImageDraw.Draw(im)
        for yy in range(th):  # degradado suave
            a = yy / th; c = tuple(int(T["plate"][i] * (1 - a) + T["accent"][i] * 0.35 * a) for i in range(3))
            d.line([(0, yy), (tw, yy)], fill=c)
        top, big, tags = BOTTOM_PANEL.get("top", ""), BOTTOM_PANEL.get("big", ""), BOTTOM_PANEL.get("tags", [])
        y = int(th * 0.20)
        if top:
            f = ImageFont.truetype(FX, 64)
            while d.textlength(top, font=f) > _BW - 80 and f.size > 30: f = ImageFont.truetype(FX, f.size - 4)
            d.text((tw / 2, y), top, font=f, fill=(255, 255, 255), anchor="mm"); y += 70
        if big and not VIRAL:
            z = 210; f = ImageFont.truetype(FB, z)
            while d.textlength(big, font=f) > _BW - 80: z -= 6; f = ImageFont.truetype(FB, z)
            el, h = make_el(big, f, T["bar"]); im.paste(el, (int(tw / 2 - el.width / 2), int(y + 20)), el); y += h + 110
        if tags:
            if VIRAL: y = int(th * 0.80) - 38  # en modo viral las etiquetas van abajo: el centro es para los subtítulos
            f = ImageFont.truetype(FX, 48); xs = [d.textlength(tg, font=f) + 60 for tg in tags]
            x = tw / 2 - (sum(xs) + 20 * (len(xs) - 1)) / 2
            for tg, wdt in zip(tags, xs):
                d.rounded_rectangle([x, y, x + wdt, y + 76], radius=38, fill=T["accent"])
                d.text((x + wdt / 2, y + 38), tg, font=f, fill=(255, 255, 255), anchor="mm"); x += wdt + 20
        _BOTTOM_SRC.append((im, ""))

def draw_bottom(canvas, sc_i, prog):
    if not _BOTTOM_SRC: _prep_bottom()
    if not _BOTTOM_SRC: return
    src, cred = _BOTTOM_SRC[sc_i % len(_BOTTOM_SRC)]
    if sc_i == N_SCENES - 1 and FAST: src, cred = _BOTTOM_SRC[0]  # el cierre vuelve a la primera imagen
    z = 1.05 + 0.07 * min(max(prog, 0), 1)  # zoom lento 105 % -> 112 %
    cw, ch = int(_BW * 1.12 / z), int(_BH * 1.12 / z)
    l, tp = (src.width - cw) // 2, (src.height - ch) // 2
    tile = src.crop((l, tp, l + cw, tp + ch)).resize((_BW, _BH), Image.BILINEAR)
    if cred:
        d = ImageDraw.Draw(tile); f = ImageFont.truetype(FX, 28); txt = "Imagen: " + cred
        tw_ = d.textlength(txt, font=f); d.rectangle([0, _BH - 44, tw_ + 30, _BH], fill=(0, 0, 0)); d.text((15, _BH - 22), txt, font=f, fill=(230, 230, 230), anchor="lm")
    tile = _round(tile, 36)
    if not _FRAME:
        f_ = Image.new("RGBA", (_BW + 76, _BH + 76), (0, 0, 0, 0))
        ImageDraw.Draw(f_).rounded_rectangle([30, 30, _BW + 45, _BH + 45], radius=44, fill=T["accent"] + (255,))
        g_ = f_.filter(ImageFilter.GaussianBlur(14)); g_.alpha_composite(f_); _FRAME.append(g_)
    canvas.alpha_composite(_FRAME[0], (BOX[0] - 38, BOX[1] - 38))
    canvas.alpha_composite(tile, (BOX[0], BOX[1]))

_SUBS = []  # por escena: lista de (t_ini, t_fin, texto), en segundos desde el inicio de la escena
def _prep_subs():
    import json, os
    if not os.path.exists("voice_times.json"): return
    times = json.load(open("voice_times.json"))
    texts = list(getattr(_S, "SUBS", []) or []) or list(getattr(_S, "VOICE", []))
    for k, tm in enumerate(times):
        words = (texts[k] if k < len(texts) else "").split()
        chunks, cur = [], []
        for w in words:  # trozos de 2-3 palabras y unos 14 caracteres como máximo, para que se lean grandes
            if cur and (len(cur) == 3 or len(" ".join(cur + [w])) > 14):
                chunks.append(" ".join(cur)); cur = []
            cur.append(w)
        if cur:
            if chunks and len(cur) == 1 and len(chunks[-1].split()) < 3: chunks[-1] += " " + cur[0]
            else: chunks.append(" ".join(cur))
        tot = sum(len(c) for c in chunks) or 1
        t = tm["start"] - STARTS[k] * BEAT; out = []
        for c in chunks:
            d = tm["dur"] * len(c) / tot
            out.append((t, t + d, c.upper())); t += d
        _SUBS.append(out)

_SUBCACHE = {}
def draw_subs(canvas, sc_i, t):
    if not VIRAL: return
    if not _SUBS: _prep_subs()
    if sc_i >= len(_SUBS) or not _SUBS[sc_i]: return
    cur = _SUBS[sc_i][0]
    for c in _SUBS[sc_i]:
        if t >= c[0]: cur = c
    txt = cur[2]; lt = max(0.0, t - cur[0])
    d = ImageDraw.Draw(canvas); z = 120; f = ImageFont.truetype(FB, z)
    while d.textlength(txt, font=f) > _BW - 90 and z > 50: z -= 4; f = ImageFont.truetype(FB, z)
    key = (txt, z)
    if key not in _SUBCACHE:
        bb = d.textbbox((0, 0), txt, font=f, stroke_width=10)
        im = Image.new("RGBA", (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((20 - bb[0], 20 - bb[1]), txt, font=f, fill=T["bar"], stroke_width=10, stroke_fill=(0, 0, 0))
        _SUBCACHE[key] = im
    s_ = 0.8 + 0.2 * back(lt / 0.14)
    cy = BOX[3] - 130 if GAME_IMAGES else (BOX[1] + BOX[3]) / 2 + 20
    place(canvas, _SUBCACHE[key], (BOX[0] + BOX[2]) / 2, cy, s_, 1)

def back(x):  # ease out back
    c = 1.9; x = min(max(x, 0), 1)
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def place(canvas, im, cx, cy, s, a, dy=0):
    if a <= 0.01 or s <= 0.02: return
    if abs(s - 1) > 0.004:
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if a < 0.999:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2 + dy)))

def grid(im, gt, pulse):
    d = ImageDraw.Draw(im); vx = W / 2
    g0 = T["grid"]; c = tuple(min(255, int(g0[k] + (255 - g0[k]) * 0.55 * pulse)) for k in range(3))
    for i in range(-8, 9):
        d.line([(vx + i * 40, HY), (vx + i * 420, H)], fill=c, width=3)
    off = (gt / BEAT) % 1
    for k in range(14):
        z = (k + off) / 14; yy = HY + (H - HY) * z ** 2.2
        d.line([(0, yy), (W, yy)], fill=c, width=3 + int(3 * pulse * z))

def frame(sc_i, els, t, gt):
    beat_pos = gt / BEAT
    phase = beat_pos % 1
    pulse = math.exp(-phase * 6)
    sdur = SCENE_BEATS[sc_i] * BEAT
    big = sc_i in BIG
    calm = HOOK and (sc_i == 0 or (FAST and sc_i == N_SCENES - 1))  # gancho y cierre en bucle: sin animación de entrada
    im = BG.copy(); grid(im, gt, pulse); im = im.convert("RGBA")
    if BOTTOM and (FAST or sc_i < N_SCENES - 1): draw_bottom(im, sc_i, t / sdur)  # el cierre largo con avatar va sin mitad inferior
    if BOTTOM and (FAST or sc_i < N_SCENES - 1): draw_subs(im, sc_i, t)
    out_p = max(0, (t - (sdur - 0.5 * BEAT)) / (0.5 * BEAT)) if sc_i < N_SCENES - 1 else 0
    for img, cx, cy, ab, kind in els:
        if calm: ab, kind = 0, "static"
        lt = t - ab * BEAT
        if lt < 0: continue
        p = lt / 0.2
        if kind == "static": s, a, dy = 1, 1, 0
        elif kind == "pop": s, a, dy = 0.4 + 0.6 * back(p), min(p * 2, 1), 0
        elif kind == "drop": s, a, dy = 1, min(p * 2, 1), -80 * (1 - back(p))
        elif kind == "rise": s, a, dy = 1, min(p, 1), 60 * (1 - back(p))
        else: s, a, dy = 0.9 + 0.1 * back(lt / 0.15), min(lt / 0.1, 1), 0
        if kind in ("pop", "static") and not (calm and img.width > W * 0.8):
            s *= 1 + (0.02 if calm else 0.04) * pulse  # breathe on every kick
        if out_p > 0:
            s *= 1 + 0.5 * out_p; a *= 1 - out_p
        place(im, img, cx, cy, s, a, dy)
    # camera punch + shake
    z = 1 + 0.018 * pulse + (0.07 if big else 0.04) * math.exp(-t * 10)
    sh = (24 if big else 12) * math.exp(-t * 14)
    if calm: z, sh = 1 + 0.008 * pulse, 0
    ox, oy = rng.uniform(-sh, sh), rng.uniform(-sh, sh)
    if z > 1.002 or sh > 0.5:
        zw, zh = int(W * z), int(H * z)
        im = im.resize((zw, zh), Image.BILINEAR)
        l = int((zw - W) / 2 + ox); tp = int((zh - H) / 2 + oy)
        l = min(max(l, 0), zw - W); tp = min(max(tp, 0), zh - H)
        im = im.crop((l, tp, l + W, tp + H))
    arr = np.asarray(im.convert("RGB")).copy()
    # glitch on cut in/out
    g = max(math.exp(-t * 18) if (t < 0.2 and not calm) else 0, out_p ** 2)
    if g > 0.05:
        sft = int(30 * g)
        arr[:, :, 0] = np.roll(arr[:, :, 0], sft, axis=1); arr[:, :, 2] = np.roll(arr[:, :, 2], -sft, axis=1)
        for _ in range(int(6 * g)):
            y = rng.integers(0, H - 60); hh = rng.integers(10, 60)
            arr[y:y + hh] = np.roll(arr[y:y + hh], rng.integers(-60, 60), axis=1)
    # white flash on cut
    fl = 0 if calm else (0.55 if big else 0.3) * max(0, 1 - t / 0.07)
    if fl > 0: arr = (arr * (1 - fl) + 255 * fl).astype(np.uint8)
    # progress bar
    arr[0:16] = (arr[0:16] * 0.35).astype(np.uint8)
    arr[0:16, :int(W * min(gt / TOTAL, 1))] = T["bar"]
    return arr

def scene_bounds(i):
    st = STARTS[i] * BEAT
    en = STARTS[i + 1] * BEAT if i < N_SCENES - 1 else TOTAL
    return st, en

if __name__ == "__main__":
    if sys.argv[1] == "test":
        outs = []
        for i, t in ([(0, 0.0), (0, 1.0), (5, 1.0), (N_SCENES - 1, 1.0)] if FAST else [(0, 0.05), (0, 1.4), (6, 3.3), (8, 2.2)]):
            els = build((SCENES + [None])[i]); st, _ = scene_bounds(i)
            outs.append(Image.fromarray(frame(i, els, t, st + t)).resize((540, 960)))
        g = Image.new("RGB", (2160, 960)); [g.paste(o, (k * 540, 0)) for k, o in enumerate(outs)]; g.save("test2.jpg", quality=85)
    else:
        f0 = 0
        for i in range(N_SCENES):
            st, en = scene_bounds(i)
            f1 = round(en * FPS); nfr = f1 - f0
            els = build((SCENES + [None])[i]); tmp = f"p2_{i}.tmp.mp4"
            p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                  "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for k in range(nfr):
                gt = (f0 + k) / FPS
                p.stdin.write(frame(i, els, gt - st, gt).tobytes())
            p.stdin.close()
            if p.wait() == 0: os.rename(tmp, f"p2_{i}.mp4")
            f0 = f1
            print("scene", i, flush=True)
