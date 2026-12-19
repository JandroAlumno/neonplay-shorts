# --- VOZ CLARA (OBLIGATORIA desde el 19 dic 2026, 15:00) ---
#   CLEAR_VOICE = True, VOICE_SPEED = 1.0, VOICE_PUNCH = False, VOICE_NAME = "em_alex": 12 tarjetas de 2,14 s + cierre
#   de 1,29 s = 27 s; la voz NUNCA se acelera; si una frase no cabe, make_short.sh se para con ERROR (acórtala).
#   Frases de 2-4 palabras en español normal; nada de nombres en inglés escritos fonéticos ("Escal and Bouns"):
#   en la voz se nombra el juego en español o se evita, y el nombre exacto va en pantalla y en SUBS.
#   Los scenes.py de cada vídeo se guardan en guiones/ del repo.
# --- ESTILO VIRAL (desde el 19 dic 2026, recomendado siempre) ---
#   VIRAL = True + FAST_CUT = True + HOOK_V2 = True: gancho con titular a tamaño máximo, subtítulos de 2-3 palabras
#   sincronizados con la voz dentro de la mitad inferior, unos 25 s y cierre en bucle.
#   SUBS = [...]: opcional, 13 textos bien escritos para los subtítulos (VOICE va escrito fonético: "Ge Te A seis" -> SUBS "GTA 6").
#   VOICE_SPEED = 1.25 por defecto en este estilo; frases cortas con ¡! y ¿? para dar energía.
#   El audio sale siempre normalizado a -14 LUFS con pico real <= -1 dBTP (make_short.sh).
# --- EXPERIMENTO DIC 2026 (opciones; sin ellas el vídeo sale como siempre: 8 escenas, 32,1 s) ---
# Día 2 (19 dic) en adelante:  HOOK_V2 = True
#   Titular completo desde t=0 en la escena 1 (sin destello, glitch ni sacudida), máx. 5 palabras con beneficio + juego
#   y la fecha en la misma tarjeta si hay plazo. Texto dentro de la zona segura (64 px izq., 160 px dcha.).
# Día 3 (20 dic) en adelante: mitad inferior con la imagen del juego:
#   GAME_IMAGES = ["/ruta/absoluta/imagen.jpg"]   IMAGE_CREDITS = ["Kit de prensa de <editora>"]
#   Si la fuente o la licencia no está clara, NO uses imagen: BOTTOM_PANEL = dict(top="GRATIS EN EPIC", big="24 DIC", tags=["PC"])
# Día 4 (21 dic) en adelante:  FAST_CUT = True   (activa también HOOK_V2)
#   12 tarjetas (4 de 1,71 s + 8 de 2,14 s) + cierre de 1,29 s que repite el gancho con el avatar: 25,3 s.
#   SCENES con 12 tarjetas y VOICE con 13 frases (12 + "Sígueme para más."). Frases de 3-4 palabras en las
#   tarjetas 1-4 y de 4-6 en las 5-12; make_short.sh avisa si una no cabe.
THEME = "synthwave"  # synthwave|ocean|lava|matrix|candy|midnight (cambiar en cada vídeo)
WHITE=(255,255,255); PINK=(255,79,163); ORANGE=(255,160,60); CYAN=(70,230,255); YEL=(255,225,80); LIME=(160,255,120)
CHORDS = [(57,60,64),(53,57,60),(48,52,55),(55,59,62)]
SEED = 5
VOICE_NAME = "em_alex"  # rotar: em_alex (hombre), ef_dora (mujer), em_santa (hombre)
VOICE_SPEED = 1.35
SCENES = [
    (3.4, "ATENCIÓN", [("GTA 6", 230, CYAN), ("¿CUÁNTO", 130, WHITE), ("CUESTA?", 190, YEL)], "precios oficiales de lanzamiento"),
    (3.4, "STANDARD", [("EDICIÓN", 120, WHITE), ("STANDARD", 150, WHITE), ("79,99 $", 230, LIME)], "la edición básica"),
    (3.4, "ULTIMATE", [("EDICIÓN", 120, WHITE), ("ULTIMATE", 150, WHITE), ("99,99 $", 230, ORANGE)], "la edición completa"),
    (3.4, "OJO", [("VERSIÓN", 140, WHITE), ("FÍSICA", 200, PINK)], "solo trae un código de descarga"),
    (3.4, "ESPACIO", [("HASTA", 130, WHITE), ("212 GB", 240, CYAN)], "en PS5"),
    (3.4, "PLATAFORMAS", [("PS5", 200, CYAN), ("Y", 90, WHITE), ("XBOX", 200, CYAN)], "en PC todavía no hay fecha"),
    (3.4, "CONSEJO", [("COMPARA", 150, WHITE), ("TIENDAS", 170, YEL)], "los precios cambian según la región"),
    (3.4, "TU TURNO", [("¿CUÁL", 150, WHITE), ("ELEGIRÍAS?", 160, PINK)], "cuéntamelo en los comentarios"),
]
VOICE = [
    "¿Cuánto cuesta Ge Te A seis? Te lo cuento.",
    "Standard: setenta y nueve con noventa y nueve dólares.",
    "Ultimate: noventa y nueve con noventa y nueve.",
    "La versión física solo trae un código de descarga.",
    "Ocupa hasta doscientos doce gigas en Pe Ese cinco.",
    "Sale en PlayStation cinco y Xbox Series.",
    "Compara tiendas antes de comprar.",
    "Cuéntame en los comentarios cuál elegirías.",
    "Sígueme para no perderte ninguna noticia gamer.",
]
