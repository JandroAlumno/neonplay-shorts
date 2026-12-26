# neonplay-shorts
Vídeos del canal de YouTube LUNA EN PÁNICO (antes NEON PLAY, @lunaenpanico).

## Guía rápida
- Gaming: `pipeline/make_short.sh <carpeta_trabajo> guiones/s_<nombre>.py videos/<nombre>.mp4` (opciones en `pipeline/scenes_example.py`); guion con `python3 pipeline/guion_txt.py guiones/s_<nombre>.py videos/<nombre>_guion.txt`.
- Historias 2D: guía en `luna/README.md`, librería `luna/lib2d.py`, guiones en `luna/historias/`, vídeos en `videos/luna/`.
- URL pública: `https://raw.githubusercontent.com/JandroAlumno/neonplay-shorts/main/videos/<archivo>.mp4`. Claude produce; Jandrito sube y programa.

## PRUEBA 7 DÍAS «3 historias + 2 gaming» (vídeos del 27 dic 2026 al 2 ene 2027; aprobada por Alejandro el 26 dic)
- YouTube: 3 historias + 2 gaming al día; TikTok: 3 historias. Sin vídeos extra.
- Los 5 gaming del 27 dic no se rehacen: Jandrito elige 2.
- Desde los vídeos del 28 dic, solo 2 gaming al día (al menos 1 de GTA 6), ambos COMPARACIÓN CON CIFRA:
  - tarjeta 1 y primera frase de VOICE con las dos cifras y la diferencia (p. ej. «6 M vs 1,7 M · ×3,5» / «¿Seis millones contra uno coma siete? Tres veces y media más»);
  - la voz dice exactamente la cifra de pantalla (420 M → «cuatrocientos veinte millones», nunca «cuatrocientos»);
  - antes del commit, comparar voz, subtítulo y tarjeta en el `_guion.txt`; si no coinciden, corregir y volver a renderizar.
- Historias: el esfuerzo ahorrado va al fotograma 0 emocional (ver «PRUEBA 7 DÍAS» en `luna/README.md`).
- Cierre: el informe del 3 ene (preliminar) y del 4 ene (definitivo) compara con la semana anterior (vídeos del 20 al 26 dic). Decide Alejandro.
