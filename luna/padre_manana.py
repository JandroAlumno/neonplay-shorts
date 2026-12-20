"""Piloto B (20 dic 2026): montaje con 4 imágenes Pixar de Jandrito (padre agotado por la mañana).
Movimiento de cámara por plano (zoom, paneo, temblor, barrido) + música y efectos sintetizados. 21 s, 1080x1920, 30 fps.
Uso: python3 padre_manana.py <dir_imagenes> <salida.mp4>   (imágenes 1.webp..4.webp)
"""
import sys, math, subprocess, wave
import numpy as np, cv2
from PIL import Image

W, H, FPS, DUR, SR = 1080, 1920, 30, 21.0, 44100
D = sys.argv[1]; OUT = sys.argv[2]
IMGS = [cv2.cvtColor(np.array(Image.open(f"{D}/{i}.webp").convert("RGB")), cv2.COLOR_RGB2BGR) for i in range(1, 5)]
IH, IW = IMGS[0].shape[:2]
BASE = max(W / IW, H / IH)

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a))
def lerp(a, b, k): return a + (b - a) * k

def view(img, cx, cy, z, dx=0.0, dy=0.0):
    s = BASE * z
    vw, vh = W / s, H / s
    x = clamp(cx * IW, vw / 2, IW - vw / 2); y = clamp(cy * IH, vh / 2, IH - vh / 2)
    M = np.float32([[s, 0, W / 2 - s * x + dx], [0, s, H / 2 - s * y + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def shot(t):
    if t < 5.3:  # 1. padre agotado con la niña dormida: acercamiento lento con balanceo al andar
        k = seg(t, 0, 5.3)
        return view(IMGS[0], lerp(0.5, 0.47, k), lerp(0.5, 0.33, k) + 0.004 * math.sin(t * 6.0), lerp(1.0, 1.4, k))
    if t < 10.0:  # 2. zapatos: de su cara de sueño a sus manos, y golpe de zoom
        lt = t - 5.0; k = seg(lt, 0.4, 3.4); p = seg(lt, 3.9, 4.25)
        return view(IMGS[1], lerp(0.33, 0.43, k), lerp(0.38, 0.73, k), lerp(1.45, 1.55, k) + 0.35 * p)
    if t < 14.8:  # 3. ¡tarde! sale corriendo: temblor, se abre el plano y vamos al autobús
        lt = t - 10.0; o = seg(lt, 0.1, 1.6); b = seg(lt, 3.2, 4.3)
        sh = (1 - 0.6 * o) * 14
        dx = math.sin(lt * 47) * sh; dy = math.cos(lt * 39) * sh
        cx = lerp(lerp(0.45, 0.55, o), 0.86, b); cy = lerp(lerp(0.35, 0.5, o), 0.34, b)
        z = lerp(lerp(1.7, 1.06, o), 1.9, b)
        return view(IMGS[2], cx, cy, z, dx, dy)
    lt = t - 14.5  # 4. alivio en el sofá: se abre despacio desde su sonrisa
    k = seg(lt, 0.2, 6.0)
    return view(IMGS[3], lerp(0.74, 0.5, k), lerp(0.43, 0.5, k), lerp(1.65, 1.0, k))

def frame(t):
    if 4.7 <= t < 5.3:  # fundido 1→2
        a = (t - 4.7) / 0.6
        return cv2.addWeighted(view(IMGS[0], 0.47, 0.33, 1.4), 1 - a, shot(t if t >= 5.0 else 5.0), a, 0)
    if 9.78 <= t < 10.22:  # barrido rápido 2→3
        a = (t - 9.78) / 0.44
        f = shot(9.77 if a < 0.5 else max(10.0, t))
        off = (a if a < 0.5 else a - 1) * 2 * W * 0.9
        M = np.float32([[1, 0, -off], [0, 1, 0]])
        f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        kx = int(9 + 90 * (1 - abs(a - 0.5) * 2)) | 1
        return cv2.blur(f, (kx, 1))
    if 14.5 <= t < 15.1:  # fundido 3→4
        a = (t - 14.5) / 0.6
        return cv2.addWeighted(shot(14.49), 1 - a, shot(t), a, 0)
    return shot(t)

# ---------- audio ----------
def audio(path):
    N = int(SR * DUR); out = np.zeros(N); rng = np.random.default_rng(5)
    def add(s, t0, g=1.0):
        i = int(t0 * SR); j = min(N, i + len(s))
        if i < N: out[i:j] += s[:j - i] * g
    def nf(m): return 440 * 2 ** ((m - 69) / 12)
    def tone(f, d, dec, h=0.3):
        t = np.arange(int(SR * d)) / SR
        return (np.sin(2 * np.pi * f * t) + h * np.sin(4 * np.pi * f * t)) * np.exp(-t * dec)
    def bell(f, d=1.4):
        t = np.arange(int(SR * d)) / SR
        return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 5)) * np.exp(-t * 2.8)
    def pad(ms, d):
        t = np.arange(int(SR * d)) / SR
        s = sum(np.sin(2 * np.pi * nf(m) * t) + 0.4 * np.sin(2 * np.pi * nf(m) * 1.004 * t) for m in ms) / len(ms)
        return s * np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    def kick():
        t = np.arange(int(SR * 0.25)) / SR
        return np.sin(2 * np.pi * (50 + 100 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    def click(dec=400):
        n = np.diff(rng.standard_normal(int(SR * 0.04)), prepend=0); return n * np.exp(-np.arange(len(n)) / SR * dec)
    def whoosh(d=0.45):
        n = np.convolve(rng.standard_normal(int(SR * d)), np.ones(30) / 30, 'same'); t = np.arange(len(n)) / SR
        return n * np.sin(np.pi * t / d) ** 2 * 3
    # 1-2: nana somnolienta + reloj
    for ms, t0 in [([57, 60, 64], 0.0), ([53, 57, 60], 2.5), ([55, 59, 62], 5.0), ([52, 55, 59], 7.5)]:
        add(pad(ms, 2.9), t0, 0.35)
    mel = [(72, 0.2), (71, 0.9), (69, 1.6), (67, 2.6), (69, 3.3), (64, 4.3), (65, 5.2), (67, 5.9), (69, 6.6), (64, 7.6), (62, 8.3)]
    for m, t0 in mel: add(bell(nf(m)), t0, 0.16)
    for k in range(18): add(click(500), 0.5 + k * 0.5, 0.10 if k % 2 else 0.07)  # tic-tac
    # alarma: ¡llegamos tarde!
    t = np.arange(int(SR * 0.7)) / SR
    alarm = np.sign(np.sin(2 * np.pi * 1400 * t)) * (np.sin(2 * np.pi * 18 * t) > 0) * 0.25
    add(alarm, 9.15, 0.5)
    add(whoosh(), 9.78, 0.45)
    # 3: carrera
    bt = 60 / 150; t0 = 10.0
    prog = [[62, 65, 69], [60, 64, 67], [58, 62, 65], [57, 61, 64]]
    for bar in range(3):
        ch = prog[bar % 4]
        for k in range(8):
            add(tone(nf(ch[k % 3] + 12), 0.18, 18), t0 + k * bt / 2, 0.2)
        for k in range(4): add(kick(), t0 + k * bt, 0.55)
        add(tone(nf(ch[0] - 12), 0.4, 6), t0, 0.35)
        t0 += bt * 4
    for k in range(14): add(click(250), 10.1 + k * 0.22, 0.18)  # pasos rápidos
    tt = np.arange(int(SR * 0.45)) / SR
    horn = (np.sign(np.sin(2 * np.pi * 330 * tt)) + np.sign(np.sin(2 * np.pi * 415 * tt))) * 0.12 * np.minimum(1, tt / 0.02)
    add(horn, 13.4, 0.5); add(horn, 13.95, 0.5)  # bocina del autobús
    add(whoosh(0.6), 14.3, 0.35)
    # 4: alivio
    nz = np.convolve(rng.standard_normal(int(SR * 1.2)), np.ones(60) / 60, 'same')
    add(nz * np.exp(-np.arange(len(nz)) / SR * 2.5) * 2, 14.8, 0.35)  # suspiro (ruido suave)
    for ms, t0 in [([53, 57, 60, 65], 14.9), ([48, 55, 60, 64], 16.5), ([50, 53, 57, 62], 18.1), ([48, 52, 55, 60], 19.5)]:
        add(pad(ms, 1.9), t0, 0.45)
    for m, t0 in [(76, 15.2), (77, 15.8), (79, 16.4), (77, 17.5), (76, 18.1), (74, 18.7), (72, 19.6)]:
        add(bell(nf(m), 1.8), t0, 0.17)
    out[-int(SR * 0.7):] *= np.linspace(1, 0, int(SR * 0.7))
    out /= np.max(np.abs(out)) * 1.1
    st = (np.stack([out, out], 1) * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[3] == 'stills':
        for t in [0.5, 4.9, 5.6, 8.9, 9.95, 10.4, 12.0, 14.2, 15.0, 20.5]:
            cv2.imwrite(f"{OUT}_{t:05.2f}.jpg", frame(t))
        sys.exit()
    audio(OUT + ".wav")
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + ".video.mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        t = i / FPS; f = frame(t)
        if t > 20.2:
            a = seg(t, 20.2, 21.0) * 0.45
            f = cv2.addWeighted(f, 1 - a, np.full_like(f, (200, 235, 255)), a, 0)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
