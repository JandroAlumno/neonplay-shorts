"""Voz por frases para las historias narradas: ducking de la música (-8 dB), guion para Jandrito y render final con limitador."""
import os, subprocess
import numpy as np
from lib2d import *

def duck(s, lines):
    env = np.ones(s.N); sr = s.SR; low = 10 ** (-8 / 20)
    for ln in lines:
        t0, t1 = ln[0], ln[1]
        a, b = int((t0 - 0.15) * sr), min(s.N, int((t1 + 0.15) * sr)); ramp = int(0.15 * sr)
        sg = np.full(b - a, low); sg[:ramp] = np.linspace(1, low, ramp); sg[-ramp:] = np.linspace(low, 1, ramp)
        env[a:b] = np.minimum(env[a:b], sg)
    s.L *= env; s.R *= env

def guion(base, titulo, dur, lines, voces, notas, extra=''):
    """lines: (inicio, fin, quién, texto, se ve, tono). voces: dict quién -> tipo de voz."""
    with open(base + '_guion.txt', 'w', encoding='utf-8') as f:
        f.write(f'{titulo} · {dur:.1f} s · 1080x1920 · 30 fps\n')
        f.write('El vídeo va SIN voz y SIN subtítulos: la voz la pone Jandrito con estos tiempos.\n\n')
        f.write('VOCES: ' + ' | '.join(f'{k} = {v}' for k, v in voces.items()) + '\n')
        f.write(f'SIN VOZ antes de {lines[0][0]:.2f} s (primer golpe visual). Cada frase empieza en su segundo (±0,1 s) y acaba ANTES del «fin». Sin voz entre frases. La última acaba a {lines[-1][1]:.2f} s (el vídeo dura {dur:.1f} s).\n\n')
        f.write('FRASES (quién · inicio – fin · texto · qué se ve · tono)\n')
        for t0, t1, who, txt, vis, tono in lines:
            f.write(f'{who} ({voces[who]}) · {t0:5.2f} – {t1:5.2f} s · {txt}\n                 (se ve: {vis}) · tono: {tono}\n')
        f.write('\n' + notas + '\n' + extra)

def final(frame, base, dur, audio_fn, tmp):
    audio_fn(tmp + '.wav'); render(frame, base + '.mp4', dur, wav=tmp + '.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + '.mp4', '-i', tmp + '.wav', '-map', '0:v', '-map', '1:a', '-af',
                    'volume=4.8dB,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=44100', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-shortest', tmp + '_mix.mp4'], check=True)
    os.replace(tmp + '_mix.mp4', base + '.mp4')
