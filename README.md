# neonplay-shorts
Vídeos del canal de YouTube LUNA EN PÁNICO (antes NEON PLAY, @lunaenpanico).

## Guía rápida
- Gaming: `pipeline/make_short.sh <carpeta_trabajo> guiones/s_<nombre>.py videos/<nombre>.mp4` (opciones en `pipeline/scenes_example.py`); guion con `python3 pipeline/guion_txt.py guiones/s_<nombre>.py videos/<nombre>_guion.txt`.
- Historias 2D: guía en `luna/README.md`, librería `luna/lib2d.py`, guiones en `luna/historias/`, vídeos en `videos/luna/`.
- URL pública: `https://raw.githubusercontent.com/JandroAlumno/neonplay-shorts/main/videos/<archivo>.mp4`. Claude produce; Jandrito sube y programa.

## CAMBIO 29 dic 2026 (decisión de Alejandro: «quiero que todos los vídeos tengan voz… los vídeos gaming… sube uno al día solo»)
- Historias: las 3 diarias llevan voz desde las historias del 30 dic (ejecución de las 12:17 del 29 dic). El vídeo sale sin voz ni subtítulos; Claude entrega el guion exacto con tiempos por frase y Jandrito pone la voz. Abuela siempre con voz de chica; el resto, con voz acorde. Detalle en «TODAS CON VOZ» de `luna/README.md`.
- Gaming: 1 al día, comparación con cifra, preferiblemente de GTA 6. Aplica desde la ejecución de las 10:43 del 30 dic (vídeos del 31 dic). Los 2 gaming del 30 dic, hechos el 29 por la mañana, no se rehacen: Jandrito publica 1. Desde el 30 dic las dos cifras van seguidas en la primera frase de voz.
- YouTube queda en 3 historias + 1 gaming al día; TikTok, 3 historias. Sin extras.

## PRUEBA 7 DÍAS «3 historias + 2 gaming» (hasta el 29-30 dic; desde el 31 dic, 3 + 1) (vídeos del 27 dic 2026 al 2 ene 2027; aprobada por Alejandro el 26 dic)
- YouTube: 3 historias + 2 gaming al día; TikTok: 3 historias. Sin vídeos extra.
- Los 5 gaming del 27 dic no se rehacen: Jandrito elige 2.
- Desde los vídeos del 28 dic, solo 2 gaming al día (al menos 1 de GTA 6), ambos COMPARACIÓN CON CIFRA:
  - tarjeta 1 y primera frase de VOICE con las dos cifras y la diferencia (p. ej. «6 M vs 1,7 M · ×3,5» / «¿Seis millones contra uno coma siete? Tres veces y media más»);
  - la voz dice exactamente la cifra de pantalla (420 M → «cuatrocientos veinte millones», nunca «cuatrocientos»);
  - antes del commit, comparar voz, subtítulo y tarjeta en el `_guion.txt`; si no coinciden, corregir y volver a renderizar.
- Historias: el esfuerzo ahorrado va al fotograma 0 emocional (ver «PRUEBA 7 DÍAS» en `luna/README.md`).
- Cierre: el informe del 3 ene (preliminar) y del 4 ene (definitivo) compara con la semana anterior (vídeos del 20 al 26 dic). Decide Alejandro.
