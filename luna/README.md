# Historias 2D sin palabras (Luna en Pánico)

Desde el 20 dic 2026, Claude produce **3 historias al día** con este sistema (piloto A elegido por Alejandro).
Jandrito las sube a TikTok y YouTube.

## Cómo se hace una historia
1. Copia `abuela_gym.py` (ejemplo completo) a `historias/AAAA-MM-DD-HHMM-tema.py`. Usa `from lib2d import *`.
2. Escribe `frame(ctx, t)`: por planos (`if t < ...`), cada uno con `ctx.save(); camera(ctx, z, cx)`, un escenario,
   personajes con `person(ctx, dict(kind=..., x=..., face=..., walk=..., hL=..., hR=...))` y efectos; al final
   `flash(ctx, t, [cortes])` y `vignette(ctx)`.
3. Audio: `s = Synth(DUR)`; añade `s.pluck`, `s.bell`, `s.pad`, `s.kick`, `s.noise`, `s.whoosh` con `s.add(señal, t, ganancia)`; `s.save(wav)`.
4. Prueba con `render(frame, '/tmp/x', DUR, stills=[...])` y mira los PNG; después `render(frame, salida.mp4, DUR, wav=wav)`
   (imprime I y Peak: deben salir ≈ -14 LUFS y <= -1,5).

## Piezas disponibles (lib2d.py)
- Personajes (`KINDS`): abuela (recurrente), luna (máx. 1 de 3 al día), padre, madre, hija/nieta, oficinista, mujer, hombre, chico.
  Colores con `colors={'top': '#...'}`. Caras: smile, wow, strain, happy, sad, determined; `blink`, `look`, `tear`, `sweat`, `thumb`, `headband`.
  Movimiento: `walk` (fase = t*9), `crouch`, `lift`, `dangle`, `shake`, manos por cinemática inversa (`hL`, `hR`, `rel`).
- Escenarios: `gym`, `living`, `office` (con `night`), `desk`, `park`. Se pueden añadir nuevos (cocina, coche, calle…) en lib2d.py.
- Objetos y efectos: `dumbbell`, `star`, `heart`, confeti `CONF`, corazones `HEARTS`, `flash`, `vignette`.

## Reglas
- Sin palabras ni texto en pantalla. 18-22 s, 1080x1920, 30 fps. Música y efectos solo sintetizados (sin terceros).
- Mini-historia cotidiana con planteamiento, problema, giro y final que se siente (ternura, alivio, risa). Mucho movimiento: cámara siempre en marcha, personajes que andan, gesticulan y reaccionan.
- Varía personajes y escenarios cada día; la abuela es recurrente; Luna, como mucho 1 de las 3.
- Reutiliza la librería: añadir personajes o escenarios nuevos cuesta uso; hazlo solo cuando la historia lo necesite y anótalo.
