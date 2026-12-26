# Piloto narrado · «Las galletas quemadas» (26 dic 2026)

**DEMO para Alejandro. No se publica ni se programa.** No forma parte de la prueba 3+2 ni de la tanda diaria.

- Vídeo: `videos/luna/pilotos/2026-12-26-piloto-narrado-galletas-abuela.mp4`. Dura 27,5 s, en 1080x1920 a 30 fps. Lleva música y efectos suaves, sin voz ni subtítulos.
- Guion con tiempos por frase y por palabra: `…_guion.txt`.
- Subtítulos listos para importar: `…_frases.srt` (por frase) y `…_palabras.srt` (palabra a palabra).
- Código: `luna/pilotos/2026-12-26-piloto-narrado-galletas-abuela.py`. Hoja de revisión: `…_check.jpg`. Portada: `…_portada.jpg`.

## Por qué hay un piloto nuevo
Alejandro vio el globo con narración añadida encima y lo rechazó entero. Dijo: «Mala voz, malos gráficos, los subtítulos van mal, hay que mejorarlo todo. Tanto el ritmo del vídeo como el propio movimiento, la historia queda un poco rara contada así».

El fallo de fondo era que aquel vídeo estaba hecho para ir sin palabras: la narración se puso después y no tenía huecos donde caer. Este piloto se ha escrito pensando desde el principio en la voz.

## Qué cambia frente a las historias diarias
| Queja | Antes (globo y diarias) | En este piloto |
|---|---|---|
| Historia rara contada así | Gags sin palabras y cambios bruscos de plano | Historia sencilla y natural, contada por la abuela en primera persona en 7 frases. Tiene principio (se queman las galletas), giro (la nieta se come una y le encanta) y frase final de la abuela («Las cosas buenas no tienen que salir perfectas»). |
| Ritmo | 4-5 planos en 20 s, con destellos en cada corte | Un solo plano continuo de 27,5 s. Cada frase tiene su hueco y hay pausas sin voz en la acción clave: el mordisco va de 12,7 a 16,0 s en silencio. La acción ocurre primero y la voz la comenta después. |
| Movimiento | Interpolación con frenazos, pasos que patinan y caras que saltan de golpe | La cámara sigue una curva suave sin frenazos y tiene una ligera respiración. Los gestos llevan easing con anticipación y rebote: la abuela sube un poco antes de agacharse y la nieta se agacha antes de saltar. Los pasos van al ritmo del desplazamiento y arrancan y paran poco a poco. Cada cambio de cara ocurre durante un parpadeo. Los personajes respiran. |
| Gráficos | Personajes medianos y fondos planos | Personajes más grandes (abuela ×1,55 y nieta ×1,8) con contorno, luz cálida desde la ventana, sombra en el suelo y sombra suave en la pared. La cocina tiene detalle: azulejos, armarios, horno con brillo, ventana con jardín y cortinas que se mueven, reloj con agujas, nevera con un dibujo infantil, suelo en perspectiva y un rayo de luz con polvo. Una mesa en primer plano se mueve más rápido que el fondo y da profundidad. |
| Subtítulos | Jandrito los ajustaba a ojo sobre un vídeo sin huecos | Tiempos exactos por frase y por palabra en los .srt. Hay una franja libre para los subtítulos (y 1450-1650 px). |
| Voz | Narración pegada sobre la música | La música va más baja y cae otros 9 dB durante cada frase. Hay pocos efectos, y suaves. |

Se mantiene que el fotograma 0 muestra la cara enorme de la abuela, agobiada, con humo y gotas de sudor. El último plano vuelve a ese mismo encuadre, ya feliz y con una lágrima, para que el vídeo enlace en bucle.

## Para Jandrito: voz y subtítulos
1. Graba las 7 frases del `_guion.txt` con voz cálida y tranquila. Empieza cada frase en su segundo, con ±0,15 s de margen, y termina antes del «fin».
2. Coloca la voz sobre el MP4 (la música ya baja sola en cada frase).
3. Para los subtítulos palabra a palabra, importa `_palabras.srt`. Si tu voz real va más rápida o más lenta, sincroniza con el audio grabado (por ejemplo, con el transcriptor automático de CapCut) y usa la tabla como guía. Pon como máximo 3 palabras a la vez, centradas en la franja y 1450-1650.

## Cambio técnico en la librería
`luna/lib2d.py`: `person()` acepta `walk_amp` (de 0 a 1, por defecto 1) para que el paso arranque y pare sin saltos. Sin ese parámetro dibuja exactamente igual que antes: lo he comprobado con fotogramas de una historia del 27 dic, que salen idénticos. Las historias diarias no cambian.

## Coste
Un render de 27,5 s y dos pasadas de revisión, con código nuevo para la cocina y el estilo. Ver «AVISO USO» en historial.md.
