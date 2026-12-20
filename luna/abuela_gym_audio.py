"""Música y efectos sintetizados para el piloto abuela_gym (21 s). Uso: python3 abuela_gym_audio.py out.wav"""
import sys, numpy as np, wave
SR = 44100; DUR = 21.0; N = int(SR * DUR)
out = np.zeros(N); rng = np.random.default_rng(3)

def note(f): return 440.0 * 2 ** ((f - 69) / 12)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i < N: out[i:j] += sig[:j - i] * gain
def pluck(f, d=0.35):
    t = np.arange(int(SR * d)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)
def bell(f, d=1.2):
    t = np.arange(int(SR * d)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * np.exp(-t * 3.2)
def pad(freqs, d):
    t = np.arange(int(SR * d)) / SR
    s = sum(np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in freqs)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)
    return s * env / len(freqs)
def kick():
    t = np.arange(int(SR * 0.3)) / SR
    return np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 12)
def noise(d, decay, hp=0.0):
    n = rng.standard_normal(int(SR * d))
    if hp: n = np.diff(n, prepend=0)
    return n * np.exp(-np.arange(len(n)) / SR * decay)
def whoosh(d=0.4):
    n = rng.standard_normal(int(SR * d)); t = np.arange(len(n)) / SR
    k = np.ones(40) / 40; n = np.convolve(n, k, 'same')
    return n * np.sin(np.pi * t / d) ** 2 * 3

C = {'C': [60, 64, 67], 'G': [55, 59, 62], 'Am': [57, 60, 64], 'F': [53, 57, 60], 'Dm': [50, 53, 57], 'E': [52, 56, 59]}
beat = 60 / 112
# A: juguetón (0-8.6)
t = 0.0; prog = ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G']
for ch in prog:
    if t > 7.4: break
    ns = C[ch]
    for k, n in enumerate([ns[0], ns[2], ns[1] + 12, ns[2]]):
        add(pluck(note(n + 12)), t + k * beat / 2, 0.22)
    add(pluck(note(ns[0] - 12), 0.6), t, 0.35)
    t += beat * 2
for k in range(8): add(noise(0.06, 60, hp=True), 0.1 + k * 0.33, 0.12)  # pasos
add(bell(note(84), 0.6), 3.0, 0.25)  # sorpresa
for k in range(6): add(pluck(note(48 + (k % 2)), 0.15), 4.9 + k * 0.42, 0.25)  # esfuerzo
add(kick() * 2.2, 7.6, 0.8); add(noise(0.4, 14), 7.6, 0.25)  # ¡pum!
add(pluck(note(55), 0.5), 7.8, 0.25); add(pluck(note(54), 0.6), 8.05, 0.25)  # trombón triste
# B: entrenamiento (8.6-13), sube
t = 8.6; prog = ['F', 'G', 'Am', 'G', 'F', 'G', 'Am', 'E']; b2 = beat * 0.75
for i, ch in enumerate(prog):
    ns = C[ch]; up = 12 if i >= 4 else 0
    for k in range(4): add(pluck(note(ns[k % 3] + 12 + up)), t + k * b2 / 2, 0.22)
    add(kick(), t, 0.5); add(kick(), t + b2, 0.5)
    add(pluck(note(ns[0] - 12), 0.4), t, 0.35)
    t += b2 * 2
# C: logro (13-15.6)
add(pad([note(n) for n in [60, 64, 67, 72]], 2.6), 13.0, 0.5)
add(kick() * 2, 13.75, 0.8); add(noise(1.2, 4, hp=True), 13.75, 0.15)
for k, n in enumerate([72, 76, 79, 84]): add(bell(note(n), 1.0), 13.75 + k * 0.08, 0.22)
add(whoosh(), 3.85, 0.3); add(whoosh(), 8.45, 0.3); add(whoosh(), 12.85, 0.3); add(whoosh(), 15.45, 0.3)
# D: ternura (15.6-21)
t = 15.6
for ch, d in [('F', 1.4), ('C', 1.4), ('Dm', 1.4), ('C', 1.2)]:
    add(pad([note(n) for n in C[ch]] + [note(C[ch][0] - 12)], d + 0.4), t, 0.45); t += d
mel = [(76, 0), (79, .35), (81, .7), (79, 1.4), (77, 1.75), (76, 2.1), (72, 2.8), (74, 3.15), (76, 3.5), (72, 4.3)]
for n, o in mel: add(bell(note(n), 1.4), 15.8 + o, 0.2)
for k in range(4): add(bell(note(88 + k * 2), 0.5), 18.4 + k * 0.12, 0.08)  # destellos al cogerla
out[-int(SR * 0.6):] *= np.linspace(1, 0, int(SR * 0.6))
out /= np.max(np.abs(out)) * 1.1
st = np.stack([out, out], 1)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
