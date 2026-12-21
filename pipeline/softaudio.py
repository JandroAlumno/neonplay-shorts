"""Audio suave y musical para Luna en Pánico (21 dic 2026, tras «los sonidos son muy malos»).
Sin ondas cuadradas ni dientes de sierra, sin saturación (tanh), todo filtrado y con reverberación.
Instrumentos: piano eléctrico, pad cálido, bajo redondo, marimba, batería suave (bombo filtrado, escobilla, shaker).
Efectos suaves: swoosh, pop, thud, step, chime, sparkle. Usado por pipeline/music2.py (gaming) y luna/lib2d.py (historias).
"""
import numpy as np
from scipy import signal

SR = 44100
_rng = np.random.default_rng(11)

def mf(m): return 440.0 * 2 ** ((m - 69) / 12)
def _t(d): return np.arange(max(1, int(SR * d))) / SR
def lp(x, fc, order=2): return signal.sosfilt(signal.butter(order, min(fc, SR / 2 - 100), 'low', fs=SR, output='sos'), x)
def hp(x, fc, order=2): return signal.sosfilt(signal.butter(order, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return signal.sosfilt(signal.butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def env(t, a=0.01, d=None, rel=0.05):
    e = np.minimum(1, t / max(a, 1e-4))
    if d is not None: e = e * np.exp(-t * d)
    n = len(t); r = int(rel * SR)
    if r > 0 and n > r: e[-r:] *= np.linspace(1, 0, r)
    return e

# ---------- instrumentos ----------
def epiano(f, d=0.9):
    t = _t(d)
    x = np.sin(2 * np.pi * f * t) + 0.22 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6) + 0.06 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 10)
    x *= 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)
    return lp(x * env(t, 0.006, 2.8, 0.08), 3000)

def marimba(f, d=0.6):
    t = _t(d)
    x = np.sin(2 * np.pi * f * t) + 0.12 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 25)
    return lp(x * env(t, 0.003, 7, 0.04), 4000)

def pad(freqs, d):
    t = _t(d); x = np.zeros_like(t)
    for f in freqs:
        x += np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.004 * t + 1.0) + 0.15 * np.sin(2 * np.pi * 2 * f * t)
    a = min(0.5, d / 3)
    return lp(x / max(1, len(freqs)) * env(t, a, None, min(0.6, d / 3)), 1600)

def bass(f, d=0.5):
    t = _t(d)
    return lp((np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * 2 * f * t)) * env(t, 0.012, 2.5, 0.05), 600)

def softkick():
    t = _t(0.35); f = 48 + 45 * np.exp(-t * 28)
    return lp(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9), 180)

def brush():
    t = _t(0.25); return lp(bp(_rng.standard_normal(len(t)), 900, 5000), 4500) * np.exp(-t * 14) * 0.5

def shaker():
    t = _t(0.07); return lp(hp(_rng.standard_normal(len(t)), 4000), 8000) * env(t, 0.01, 40, 0.01) * 0.35

# ---------- efectos suaves ----------
def swoosh(d=0.45, lo=350, hi=2200):
    t = _t(d); n = _rng.standard_normal(len(t)); y = np.zeros_like(n); s = 0.0
    fc = np.geomspace(lo, hi, len(t)); a = np.exp(-2 * np.pi * fc / SR)
    for i in range(len(n)): s = a[i] * s + (1 - a[i]) * n[i]; y[i] = s
    return lp(y * np.sin(np.pi * t / d) ** 2 * 4, 3000)

def pop(f=520):
    t = _t(0.12); return np.sin(2 * np.pi * np.cumsum(f + 300 * t / 0.12) / SR) * env(t, 0.004, 35, 0.02) * 0.6

def thud():
    t = _t(0.25); return lp(np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 6)) / SR) * np.exp(-t * 16) + 0.2 * _rng.standard_normal(len(t)) * np.exp(-t * 60), 400)

def step():
    t = _t(0.06); return lp(_rng.standard_normal(len(t)), 1400) * env(t, 0.002, 70, 0.01) * 0.6

def chime(m=84):
    return marimba(mf(m), 0.8) * 0.5 + marimba(mf(m + 7), 0.8) * 0.3

def sparkle(m=88):
    out = np.zeros(int(SR * 0.6))
    for k, dm in enumerate((0, 4, 7, 12)):
        x = marimba(mf(m + dm), 0.4) * 0.35; s = int(k * 0.06 * SR)
        out[s:s + len(x)] += x[:len(out) - s]
    return out

SFX = {'swoosh': swoosh, 'pop': pop, 'thud': thud, 'step': step, 'chime': chime, 'sparkle': sparkle}

# ---------- reverberación y master ----------
def reverb(x, sec=1.8, seed=1):
    r = np.random.default_rng(seed); t = _t(sec)
    ir = r.standard_normal(len(t)) * np.exp(-t * 3.2) * 0.02
    return lp(signal.fftconvolve(x, ir)[:len(x)], 5000)

def master(L, R, wet=0.35):
    """Suma reverberación, recorta graves y agudos extremos y normaliza el pico a 0,89 (sin saturar)."""
    L = L + wet * reverb(L, seed=1); R = R + wet * reverb(R, seed=2)
    L = lp(hp(L, 35), 11000); R = lp(hp(R, 35), 11000)
    m = max(np.max(np.abs(L)), np.max(np.abs(R)), 1e-9)
    return L / m * 0.89, R / m * 0.89

# ---------- canción de fondo ----------
MOODS = {  # (pad, piano, bajo, batería, melodía)
    'tender':  (0.55, 0.55, 0.35, 0.0, 0.30),
    'calm':    (0.50, 0.50, 0.40, 0.25, 0.25),
    'playful': (0.35, 0.55, 0.45, 0.45, 0.35),
    'upbeat':  (0.35, 0.50, 0.50, 0.60, 0.30),
}
PROGS = {'pop': [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)],     # Am F C G
         'warm': [(53, 57, 60), (48, 52, 55), (50, 53, 57), (55, 59, 62)],    # F C Dm G
         'hope': [(48, 52, 55), (55, 59, 62), (57, 60, 64), (53, 57, 60)]}    # C G Am F

def song(dur, bpm=96, chords='pop', mood='calm', seed=7, drums_until=None):
    """Canción de fondo estéreo (L, R) de dur segundos: pad + piano eléctrico en acordes partidos + bajo
    + batería suave a medio tiempo + melodía pentatónica sencilla cada 2 compases. chords: nombre de PROGS o lista de tríadas MIDI."""
    r = np.random.default_rng(seed)
    prog = PROGS[chords] if isinstance(chords, str) else chords
    gp, gk, gb, gd, gm = MOODS[mood]
    n = int(SR * dur) + SR; L = np.zeros(n); R = np.zeros(n)
    beat = 60 / bpm; bar = 4 * beat
    def add(buf, t0, x, g):
        i = int(t0 * SR); j = min(n, i + len(x))
        if 0 <= i < n: buf[i:j] += x[:j - i] * g
    def both(t0, x, g, pan=0.5):
        add(L, t0, x, g * (1 - pan) * 2 ** 0.5); add(R, t0, x, g * pan * 2 ** 0.5)
    nb = int(np.ceil(dur / bar)); du = dur if drums_until is None else drums_until
    for k in range(nb):
        t0 = k * bar; ch = prog[k % len(prog)]
        both(t0, pad([mf(m) for m in ch], bar + 0.4), gp * 0.5)
        for i, m in enumerate([ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1]]):  # acordes partidos
            both(t0 + i * bar / 6, epiano(mf(m + 12), 0.9), gk * 0.18, pan=0.4 + 0.2 * (i % 2))
        both(t0, bass(mf(ch[0] - 12), beat * 1.8), gb * 0.55)
        both(t0 + 2 * beat, bass(mf(ch[0] - 12 + (7 if k % 2 else 0)), beat * 1.6), gb * 0.45)
        if gd > 0 and t0 < du:
            both(t0, softkick(), gd * 0.9); both(t0 + 2.5 * beat, softkick(), gd * 0.6)
            both(t0 + 2 * beat, brush(), gd * 0.35)
            for q in range(8):
                if t0 + q * beat / 2 < du: both(t0 + q * beat / 2, shaker(), gd * (0.10 if q % 2 else 0.06), pan=0.65)
        if gm > 0 and k % 2 == 1:  # melodía: 4 notas de la pentatónica sobre el acorde
            scale = [ch[0] + 24, ch[1] + 24, ch[2] + 24, ch[0] + 36]
            for i in range(4):
                m = scale[r.integers(0, len(scale))]
                both(t0 + i * beat, marimba(mf(m), 0.7), gm * 0.22, pan=0.55)
    L = L[:int(SR * dur)]; R = R[:int(SR * dur)]
    fade = int(SR * min(0.8, dur / 6)); L[-fade:] *= np.linspace(1, 0, fade); R[-fade:] *= np.linspace(1, 0, fade)
    return L, R
