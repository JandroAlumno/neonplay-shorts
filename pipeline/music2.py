"""Música de los Shorts gaming (versión suave, 21 dic 2026): piano eléctrico, pad, bajo redondo, batería suave
y melodía de marimba (softaudio.py). Sin ondas cuadradas ni sierra, sin saturación; solo un swoosh suave en los
cortes grandes y una campanita al cierre. Salida: music2.wav (estéreo, TOTAL segundos)."""
import numpy as np, wave
from timing import *
import softaudio as sa

rng = np.random.default_rng(7)
chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
seed = int(rng.integers(0, 10_000))

DRUM_END = STARTS[-1] * BEAT
L, R = sa.song(TOTAL, bpm=BPM, chords=[tuple(c) for c in chords], mood='upbeat', seed=seed, drums_until=DRUM_END)

def add(buf, t0, x, g):
    i = int(t0 * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf): buf[i:j] += x[:j - i] * g
for sc in range(1, N_SCENES + 1):
    if sc in BIG:  # swoosh suave solo en los cortes grandes, terminando justo en el corte
        w = sa.swoosh(0.4); t0 = STARTS[sc] * BEAT - 0.4
        add(L, t0, w, 0.10); add(R, t0, w, 0.10)
c = sa.chime(84); add(L, STARTS[-1] * BEAT, c, 0.25); add(R, STARTS[-1] * BEAT, c, 0.25)

L, R = sa.master(L, R, wet=0.3)
mix = np.stack([L, R])[:, :int(TOTAL * SR)]
tt = np.arange(mix.shape[1]) / SR
mix *= np.clip((mix.shape[1] / SR - tt) / (0.03 if FAST else 0.9), 0, 1)
w = wave.open('music2.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
print("ok", mix.shape[1] / SR)
