"""Tiempos del Short, sincronizados con la música (140 BPM).

Modo por defecto (base): 8 tarjetas de 8 tiempos (3,43 s) + cierre con avatar de 8 tiempos + 3 de cola = 32,1 s.
Modo FAST_CUT = True en scenes.py (experimento día 4): 12 tarjetas (4 de 4 tiempos = 1,71 s y 8 de 5 tiempos = 2,14 s)
+ cierre corto de 3 tiempos (1,29 s) que enlaza con el primer fotograma, sin cola = 25,3 s.
"""
try:
    import scenes as _S
except Exception:
    _S = None

BPM = 140
BEAT = 60 / BPM
SR = 44100
FPS = 30

CLEAR = bool(getattr(_S, "CLEAR_VOICE", False))  # voz clara (19 dic): tarjetas más largas y voz sin acelerar
FAST = bool(getattr(_S, "FAST_CUT", False)) or CLEAR
HOOK = bool(getattr(_S, "HOOK_V2", False)) or FAST  # el modo rápido siempre usa el gancho nuevo

if CLEAR:
    SCENE_BEATS = [5] * 12 + [3]  # 12 tarjetas de 2,14 s + cierre en bucle = 27 s
    TAIL_BEATS = 0
    BIG = {0, 4, 8, 12}
    FILL_SCENES = (4, 8)
    APPEAR_STEP = 0.25
elif FAST:
    SCENE_BEATS = [4, 4, 4, 4] + [5] * 8 + [3]  # 12 tarjetas + cierre en bucle
    TAIL_BEATS = 0
    BIG = {0, 4, 8, 12}
    FILL_SCENES = (4, 8)
    APPEAR_STEP = 0.25  # las líneas de una tarjeta entran casi a la vez
else:
    SCENE_BEATS = [8] * 9  # 8 escenas + cierre con avatar
    TAIL_BEATS = 3
    BIG = {0, 4, 7, 8}  # scenes with bigger hits
    FILL_SCENES = (4, 7)
    APPEAR_STEP = 1.0

BEATS_PER_SCENE = 8  # compatibilidad
_FB = int(getattr(_S, "FIRST_CARD_BEATS", 0) or 0)
if _FB > SCENE_BEATS[0]:  # opcional: alarga solo la tarjeta 1 (cifras largas) sin partir las cifras
    SCENE_BEATS[0] = _FB
N_SCENES = len(SCENE_BEATS)
STARTS = [sum(SCENE_BEATS[:i]) for i in range(N_SCENES + 1)]  # tiempo (en beats) en que empieza cada escena; el último es el final
TOTAL_BEATS = STARTS[-1] + TAIL_BEATS
TOTAL = TOTAL_BEATS * BEAT
