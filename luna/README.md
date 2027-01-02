# Historias 2D (Luna en Pánico)

Desde el 20 dic 2026, Claude produce **3 historias al día** con este sistema (piloto A elegido por Alejandro).
**Desde las historias del 4 ene 2027 son 4 al día (ver «4 HISTORIAS AL DÍA»). Desde las del 30 dic (ejecución de las 12:17 del 29 dic) todas llevan VOZ: 1 RUBBISH NARRADA de la abuela + 1 EMOCIONAL narrada + 1 NOVATO vs PRO con voces** (ver «TODAS CON VOZ» y «Reparto diario»). Del 28 al 29 dic la emocional y el novato iban sin palabras.
Jandrito las sube a TikTok y YouTube.

## 4 HISTORIAS AL DÍA Y SIN GAMING (decisión de Alejandro del 2 ene 2027; desde las historias del 4 ene, ejecución de las 12:17 del 3 ene)
Literal: «los vídeos gaming no llegan al engagement, no llegan a más de 50 visitas en YouTube… probar con un nuevo formato de cambiar un poco la historia, intentar cambiar a nivel gráfico algo de las historias y probar con distintas voces». Elección: «Quita gaming y mete una 4ª historia con voz distinta».
- 4 historias al día, todas con voz (la pone Jandrito), SIN subtítulos y con guion exacto de tiempos por frase. Las 3 de siempre no cambian: RUBBISH NARRADA de la abuela (voz de chica), EMOCIONAL narrada y NOVATO vs PRO con voces.
- La 4.ª es la HISTORIA DE PRUEBA:
  - Repite el FORMATO de una de las 3 del mismo día (rota: rubbish, emocional, novato vs pro), con otra historia. Así cada día tiene su control del mismo formato para comparar la retención a 24 h.
  - VOZ DE PRUEBA distinta de las habituales (abuela voz de chica, niña, mujer, hombre). Una sola por día, rotando, p. ej.: narrador tipo documental, locutor deportivo exagerado, voz de abuelo (hombre mayor), voz susurrada, voz de dibujo animado muy aguda, voz grave tipo tráiler. El guion dice qué voz es y cómo debe sonar.
  - CAMBIO GRÁFICO VISIBLE, uno solo por día, rotando, p. ej.: contorno grueso tipo cómic, paleta de color distinta (pastel o neón), fondo con textura de papel, cabezas más grandes (estilo chibi), zoom de golpe en cada gag, iluminación de noche o de atardecer. Se hace en el guion de la historia o con un parámetro nuevo en lib2d.py que no cambie las otras 3.
  - Mismas reglas que las demás: gag o golpe visual en los primeros 2 s, ritmo rápido, final que vuelve al fotograma 0 y revisión de fallos gráficos fotograma a fotograma.
  - En historial.md su fila dice «PRUEBA 4.ª», la VOZ DE PRUEBA, el CAMBIO GRÁFICO y contra qué historia del mismo día se compara.
- Nombres y horas: HHMM = hora de TikTok, 1200, 1500, 1800 y 2100 (la 4.ª puede ir en cualquiera; rota). Jandrito decide las horas reales.
- El gaming sale: no se producen más Shorts gaming.

## TODAS CON VOZ (decisión de Alejandro del 29 dic 2026; desde las historias del 30 dic)
Literal: «quiero que todos los vídeos tengan voz porque se quedan mejor». Motivo: la dentadura (primera rubbish narrada) hizo 968 vistas y 33,4 % se queda en YouTube, mejor que las sin palabras.
- Las 3 historias diarias llevan voz. El vídeo sale SIN voz y SIN subtítulos: Jandrito pone la voz desde el guion. No se generan .srt ni `caption`.
- Guion exacto en `videos/luna/<nombre>_guion.txt`: cada frase con quién la dice, su texto, su inicio y fin EXACTOS (±0,1 s), qué se ve y el tono. Nunca voz antes del primer golpe visual; la última frase acaba antes del fin.
- Voces: la ABUELA siempre con voz de chica, como en la demo aprobada (seca y pícara). El resto, con voz acorde al personaje y anotada en el guion: nieta/hija voz de niña, madre voz de mujer, padre/hombre/novato voz de hombre, pro según su muñeco (mujer u hombre).
- Frases cortas de 1,2-2,5 s (unas 4 sílabas/s), 4-6 por vídeo, que comentan lo que ya se ha visto. Música que baja 8 dB durante cada frase (como en la plantilla rubbish) y limitador final: ~-14 LUFS, pico <= -1,5 dBFS.
- Se mantiene: gag o golpe visual en los primeros 2 s, ritmo rápido, sin pausas largas, final que vuelve al encuadre del fotograma 0, y la REVISIÓN DE FALLOS GRÁFICOS fotograma a fotograma en las 3.
- EMOCIONAL narrada: 15-20 s; la cuenta en primera persona el personaje que tiene el problema (o la abuela), con frases cortas y algo de humor; ternura al final sin moraleja larga. Fotograma 0 con la emoción en la cara, como hasta ahora.
- NOVATO vs PRO con voces: 15-20 s; el novato se queja o presume en frases cortas y el pro responde seco; las etiquetas NOVATO y PRO siguen siendo las únicas palabras en pantalla.
- Plantilla para las 3: la mezcla de voz por frases de `luna/pilotos/2026-12-26-piloto-rubbish-mono-abuela.py` (LINES con inicio y fin, ducking y limitador). Lo ya producido y programado para el 29 dic no se rehace.

## PRUEBA 7 DÍAS: primer fotograma emocional (vídeos del 27 dic 2026 al 2 ene 2027; aprobada por Alejandro el 26 dic)
Siguen siendo 3 historias al día. En la rubbish narrada, el fotograma 0 es la cara de la abuela justo antes del gag. El esfuerzo que se ahorra en gaming (2 al día en vez de 5) va SOLO a mejorar el fotograma 0, no a hacer más vídeos.
- Fotograma 0 = primer plano de la cara con la emoción ya en su punto (llanto con `tear`, miedo o pánico con `sweat`, ojos y boca muy abiertos).
  La cara ocupa al menos la mitad del ancho (zoom ~3,5-4,5 sobre la cara; el 27 dic se usó 4,3 y 3,7), en el tercio superior, sin nada encima.
  El problema se intuye en un borde. El plano se abre hacia ~0,8 s.
- La emoción está en la cara, no en un objeto: un móvil, reloj o pantalla puede salir, pero nunca como protagonista del fotograma 0.
- Pasada extra solo del fotograma 0 (máximo 1 por vídeo, además de las de revisión): `render(frame, '/tmp/f0', DUR, stills=[0.0, 0.5])`,
  mírala a tamaño completo y pregúntate si la emoción se entiende en 0,3 s en un móvil. Si no: más zoom, más lágrima o sudor, más contraste en la cara.
- En historial.md anota por historia: zoom del fotograma 0, emoción y ancho aproximado de la cara.

## Roles (equipo de producción, desde el 21 dic; tabla completa en neonplay/README.md del proyecto)
Tendencias → Guionista → Voz y sonido → Animación y montaje → Miniatura → (Jandrito: publicación) → (Jandrito recoge datos, Claude los anota).
- Tendencias: antes de escribir, lee aprendizajes.md e historial.md (datos de TikTok/YouTube) y no repitas historia ni tarea.
- Guionista: gancho en el fotograma 0, historia completa en ~20 s, final que se siente.
- Voz y sonido: Synth.song + sfx suaves; guarda videos/luna/<nombre>_guion.txt con el guion escena a escena y sus tiempos.
- Animación y montaje: hoja de 12 fotogramas + una pasada «más visual».
- Miniatura: `portada(frame, t, 'videos/luna/<nombre>_portada.jpg')` con el fotograma más llamativo (cara grande, acción en el punto álgido); anota el segundo en historial.md.

## Cómo se hace una historia
1. Copia `abuela_gym.py` (ejemplo completo) a `historias/AAAA-MM-DD-HHMM-tema.py`. Usa `from lib2d import *`.
2. Escribe `frame(ctx, t)`: por planos (`if t < ...`), cada uno con `ctx.save(); camera(ctx, z, cx)`, un escenario,
   personajes con `person(ctx, dict(kind=..., x=..., face=..., walk=..., hL=..., hR=...))` y efectos; al final
   `flash(ctx, t, [cortes])` y `vignette(ctx)`.
3. Audio (SUAVE, desde el 22 dic; Alejandro: «los sonidos son muy malos»): `s = Synth(DUR)`;
   base musical con `s.song(mood=..., chords=..., bpm=...)` para todo el vídeo o por tramos (`t0`, `dur`) si cambia la emoción
   (moods: tender sin batería, calm, playful, upbeat; acordes: 'pop', 'warm', 'hope'); efectos suaves SOLO en el momento exacto de la
   acción con `s.sfx('swoosh'|'pop'|'thud'|'step'|'chime'|'sparkle', t, ganancia)` (ganancia 0,15-0,3; máximo 0,35; pocos efectos);
   `s.save(wav)`. Nada de pitidos, ondas cuadradas, sierra ni saturación (softaudio.py ya lo garantiza: piano eléctrico, pad, bajo,
   batería suave, marimba, reverberación). El render normaliza a -14 LUFS y pico <= -1,5 dBTP.
4. Prueba con `render(frame, '/tmp/x', DUR, stills=[...])` y mira los PNG; después `render(frame, salida.mp4, DUR, wav=wav)`
   (imprime I y Peak: deben salir ≈ -14 LUFS y <= -1,5).

## Piezas disponibles (lib2d.py)
- Personajes (`KINDS`): abuela (recurrente), luna (máx. 1 de 3 al día), padre, madre, hija/nieta, oficinista, mujer, hombre, chico.
  Colores con `colors={'top': '#...'}`. Caras: smile, wow, strain, happy, sad, determined; `blink`, `look`, `tear`, `sweat`, `thumb`, `headband`.
  Movimiento: `walk` (fase = t*9), `crouch`, `lift`, `dangle`, `shake`, manos por cinemática inversa (`hL`, `hR`, `rel`).
- Escenarios: `gym`, `living`, `office` (con `night`), `desk`, `park`. Se pueden añadir nuevos (cocina, coche, calle…) en lib2d.py.
- Objetos y efectos: `dumbbell`, `star`, `heart`, confeti `CONF`, corazones `HEARTS`, `flash`, `vignette`.

## Reglas
- PRIORIDAD GANCHO (desde los vídeos del 23 dic, aprobado por Alejandro): la historia empieza EN MITAD DEL PROBLEMA, sin presentación. Fotograma 0 = cara grande (zoom 1,6-2 sobre la cara), emoción exagerada (wow/strain/sad con sudor o lágrima) y el conflicto ya visible (algo se rompe, se congela, se cae, llega tarde). Situaciones cotidianas muy reconocibles con problema instantáneo (modelo: wifi congelado). Repetir patrones que funcionan en vez de variar al azar. El final enlaza con el primer plano (misma cara/encuadre, ahora resuelto) para el bucle. Anota en la nota del día el patrón de gancho usado.
- GANCHO VISUAL EN EL PRIMER SEGUNDO (desde el 22 dic, por los datos de TikTok del 21 dic: tiran los virales con impacto inmediato tipo «OMG»): el fotograma 0 ya muestra la situación más llamativa (cara de sorpresa enorme en primer plano, algo que se cae o explota, un contraste exagerado), con zoom rápido o golpe de cámara en el segundo 0-1; nada de planos de presentación tranquilos al principio. La emoción (abuela, ternura) debe leerse clara en la cara del personaje.
- Desde las historias del 30 dic las 3 llevan voz que pone Jandrito (ver «TODAS CON VOZ»): rubbish ~15 s, emocional y novato vs pro 15-20 s, 1080x1920, 30 fps, sin subtítulos ni más texto en pantalla que NOVATO/PRO. (Del 22 al 29 dic la emocional y el novato iban sin palabras, 18-22 s.) Música y efectos solo sintetizados (sin terceros).
- Mini-historia cotidiana con planteamiento, problema, giro y final que se siente (ternura, alivio, risa). Mucho movimiento: cámara siempre en marcha, personajes que andan, gesticulan y reaccionan.
- Varía personajes y escenarios cada día. La abuela es recurrente: sale siempre en la rubbish narrada y puede salir también en la emocional. Luna, como mucho 1 de las 3.
- Reutiliza la librería: añadir personajes o escenarios nuevos cuesta uso; hazlo solo cuando la historia lo necesite y anótalo.

## Reparto diario (desde las historias del 28 dic 2026; decisión de Alejandro del 26 dic: «1 rubbish narrada al día, resto como ahora»)
1 RUBBISH NARRADA de la abuela + 1 EMOCIONAL narrada + 1 NOVATO vs PRO con voces (todas con voz desde las historias del 30 dic; hasta el 29 dic la emocional iba sin palabras).

## Formato RUBBISH NARRADA (1 de las 3 historias diarias desde el 28 dic; modelo: «El moño cohete», aprobado por Alejandro el 26 dic)
Historia rápida y absurda de la abuela, «que la veas, te rías y te olvides». Sin moraleja ni ternura y sin pausas largas.
- Unos 15 s (14-16 s). El GAG visual absurdo llega en los primeros 2 s (en el modelo, el estornudo y el moño cohete a los 0,5 s). Fotograma 0: primer plano de la abuela justo antes del gag.
- La historia es gag → consecuencia → remate tonto: el gag rebota de forma más absurda todavía. En el modelo, la nieta le devuelve el moño… con sus coletas. El último plano vuelve al encuadre del fotograma 0 para el bucle.
- La abuela lo cuenta en primera persona, con voz de chica seca y pícara (como la demo aprobada): 4-6 frases cortas de 1,2-2,5 s cada una (unas 4 sílabas por segundo). La primera frase entra después del gag (hacia 1,1 s). Las frases comentan lo que ya se ha visto.
- El vídeo va SIN voz y SIN subtítulos: Jandrito pone la voz (no lleva subtítulos). Se entrega `videos/luna/<nombre>_guion.txt` con cada frase y su inicio y fin exactos (±0,1 s), lo que se ve en cada una y los efectos.
- Música playful más baja, que baja otros 8 dB durante cada frase. Efectos en el gag y en el remate. Audio final con limitador (no saturación), unos -14 LUFS y pico <= -1,5 dBFS.
- PLANTILLA: copia `luna/pilotos/2026-12-26-piloto-rubbish-mono-abuela.py` a `luna/historias/AAAA-MM-DD-HHMM-tema-rubbish.py`. Ya trae cocina, cámara continua (spline), easing con anticipación, contorno, luz y sombras, `styled2` (extras con contorno), `burst`, `puff`, `speed_lines`, `arc_path`, guion y mezcla de audio. Sale en `videos/luna/` y no en `pilotos/`, y no hace falta el `_palabras.srt`. Cambia la historia; reutiliza la cocina o los escenarios de `lib2d.py`.
- Sigue la REVISIÓN DE FALLOS GRÁFICOS de abajo.

## Revisión de fallos gráficos fotograma a fotograma (OBLIGATORIA en las 3 historias desde el 28 dic)
Además de la revisión de siempre, mira `contact_sheet(frame, DUR, '/tmp/hoja.jpg', n=24, cols=6)` y los fotogramas del gag y del remate a tamaño completo. Busca y corrige:
- Manos y brazos que cruzan la cara o el cuerpo, brazos en cruz o en diagonal sin motivo, manos que no tocan lo que agarran y brazos que no llegan. Los brazos de la nieta son cortos: no llega a su cabeza ni a la encimera.
- Objetos que atraviesan cuerpos o quedan dibujados delante cuando deberían ir detrás. El orden de dibujo importa.
- Caras tapadas por efectos (estallidos, humo, corazones, líneas de velocidad), caras cortadas por el borde y parpadeos en el fotograma 0.
- Proporciones: personajes, objetos y peinados a escala, y pelo o accesorios que tapan los ojos o las gafas.
- Cambios bruscos: caras que saltan sin parpadeo, pasos que patinan y objetos que aparecen o desaparecen de golpe.
Máximo 2 pasadas de corrección por vídeo. Anota en la nota del día qué fallos corregiste.

## Formato NOVATO vs PRO (desde el 22 dic, 1 de las 3 historias diarias)
Idea del tutorial de @martivegara.yt que pasó Alejandro. Dos muñecos hacen la MISMA tarea cotidiana a la vez en pantalla partida:
el NOVATO lo hace mal de forma cómica (se complica, se le cae todo, suda) y el PRO con un truco listo y limpio; final con
remate (el novato copia el truco y le sale, o el pro le ayuda). `split_screen(ctx, t, izquierda, derecha)` con etiquetas
NOVATO / PRO (las dos únicas palabras permitidas en pantalla). Cada mitad es una escena normal centrada en x=540.
Ejemplos de tareas: doblar una sábana bajera, llevar 6 bolsas de la compra, levantarse a las 7, montar un mueble, hacer la maleta.

## Revisión obligatoria antes de entregar (como hace el tutorial)
1. `contact_sheet(frame, DUR, '/tmp/hoja.jpg', n=12)` y mírala con Read.
2. Repasa como un editor: ¿se entiende la historia sin palabras? ¿personajes grandes y caras visibles? ¿hay movimiento en
   todos los planos? ¿algo cortado o tapado? ¿el final se siente? ¿es lo bastante visual?
3. Haz UNA pasada de correcciones («hazlo más visual»: más zoom, más gesto, más reacción, efecto en el momento clave) y
   vuelve a generar la hoja. Máximo 2 pasadas por vídeo para no disparar el uso.
4. Sin subtítulos: aunque las historias llevan voz (la pone Jandrito), no se usa `caption`.
