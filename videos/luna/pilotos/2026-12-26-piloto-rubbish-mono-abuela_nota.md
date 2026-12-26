# Piloto «rubbish content» · «El moño cohete» (26 dic 2026)

**DEMO para Alejandro. No se publica ni se programa.** No forma parte de la prueba 3+2 ni de la tanda diaria.

- Vídeo: `videos/luna/pilotos/2026-12-26-piloto-rubbish-mono-abuela.mp4`. Dura 15,4 s, en 1080x1920 a 30 fps. Lleva música y efectos, sin voz ni subtítulos.
- Guion con tiempos por frase y por palabra: `…_guion.txt`.
- Subtítulos listos para importar: `…_frases.srt` y `…_palabras.srt`.
- Código: `luna/pilotos/2026-12-26-piloto-rubbish-mono-abuela.py`. Reutiliza la cocina, la cámara y el estilo del piloto de las galletas.

## Por qué hay un piloto nuevo
Alejandro vio el piloto de las galletas y dijo: «la historia es muy lenta, los gráficos [algo mejor] pero tienen bastantes fallos y luego el tipo de historia tiene que ser un poco como rubbish content, tipo que lo veas, te rías y te olvides».

## La historia (15,4 s, sin moraleja)
1. **0,0-0,5 s:** la abuela, con la cara arrugada, está a punto de estornudar. Se estira antes del golpe para que se note la anticipación.
2. **0,5 s · GAG:** estornuda, la cámara tiembla y el moño sale disparado hacia arriba como un cohete.
3. **1,0-2,6 s:** se toca la cabeza, ya sin moño. Voz: «Estornudé. Adiós, moño».
4. **2,3-4,66 s:** entra la nieta y el moño cae del cielo justo sobre su cabeza, con un pequeño aplastamiento al aterrizar. Voz: «Aterrizó en mi nieta».
5. **5,5-8,3 s:** la nieta salta de alegría con el moño puesto y la abuela le pide que se lo devuelva. Voz: «Le dije: "Devuélvemelo"». La nieta hace pucheros.
6. **9,4 s · REMATE:** la nieta estornuda y salen volando el moño y sus dos coletas, que aterrizan en la cabeza de la abuela (10,3 · 10,42 · 10,54 s). Voz: «Y me lo devolvió… con intereses».
7. **13,5-15,4 s:** primer plano de la abuela con moño y dos coletas, contenta, meneándose. Voz: «Ahora soy tendencia».

Bucle: empieza y acaba en el mismo primer plano de la abuela; al final lleva coletas.

## Qué cambia frente a las galletas
| Queja | Galletas | Moño cohete |
|---|---|---|
| Muy lenta | 27,5 s, 7 frases y pausas largas | 15,4 s y 5 frases de 1,2-2,5 s. La primera llega a 1,15 s y la acción no se para. |
| Tipo de historia | Tierna, con moraleja | Absurda, un gag y un remate tonto; nada que entender. |
| Gancho | Cara agobiada con humo (lento) | Gag visual en el segundo 0,5: estornudo y moño cohete. |
| Fallos gráficos | Brazos en cruz, manos flotando, objetos dibujados encima de los cuerpos, corazones tapando caras | Revisión fotograma a fotograma: hojas de 24 fotogramas más fotogramas sueltos a tamaño completo. Lo que se corrigió está en la sección siguiente. |

## Fallos corregidos en la revisión fotograma a fotograma
- **La nieta se tocaba el moño y el brazo le cruzaba la cara:** con sus proporciones no llega a la cabeza. Ahora da un saltito de alegría en su lugar.
- **El brazo con el que la abuela señalaba quedaba detrás de la nieta:** ahora la mano queda entre las dos, a la vista.
- **Al final la abuela tenía un brazo en diagonal saliendo del cuadro:** ahora tiene los brazos quietos y se menea un poco.
- **Las coletas de la abuela tapaban el borde de las gafas:** las he movido hacia fuera.
- **El estallido del estornudo tapaba la cara entera:** ahora es más pequeño y queda junto a la boca.
- **Las líneas de velocidad del moño cruzaban la cara:** ahora solo aparecen cuando el moño ya ha salido de la cabeza.
- **El moño y las coletas no tenían contorno:** ahora se dibujan junto con el personaje y llevan contorno, sombra y luz como el resto del cuerpo.

## Para Jandrito: voz y subtítulos
Pon una voz de abuela pícara y seca, como quien cuenta una tontería muy en serio.
- No hay voz antes de 1,15 s: el gag va solo con el sonido.
- Cada frase empieza en su segundo (±0,1 s) y tiene que acabar antes del «fin».
- La música baja 8 dB en cada frase.
- Los subtítulos palabra a palabra están en `_palabras.srt`, con un máximo de 3 palabras a la vez en la franja y 1450-1650 px.
- Si tu voz va a otro ritmo, sincroniza los subtítulos con el audio grabado.

## Coste
Audio final: -13,9 LUFS, pico -2,3 dBFS (con limitador; sin saturación). Unas 6 pasadas de revisión con hojas y fotogramas sueltos, y un render de 15 s. El código nuevo es poco porque reutiliza el piloto anterior.
