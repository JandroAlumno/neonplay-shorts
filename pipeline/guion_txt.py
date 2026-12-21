"""Rol voz y sonido: guarda el guion exacto de un Short gaming junto a su MP4.
Uso: python3 pipeline/guion_txt.py guiones/s_<nombre>.py videos/<nombre>_guion.txt"""
import sys, importlib.util
spec = importlib.util.spec_from_file_location("sc", sys.argv[1]); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
voice = getattr(sc, "VOICE", []); subs = getattr(sc, "SUBS", voice); scenes = getattr(sc, "SCENES", [])
with open(sys.argv[2], "w", encoding="utf-8") as f:
    f.write("GUION (voz leída / subtítulo en pantalla / tarjeta)\n\n")
    for i, v in enumerate(voice):
        s = subs[i] if i < len(subs) else ""
        card = scenes[i] if i < len(scenes) else ""
        f.write(f"{i + 1:02d}. VOZ: {v}\n    SUB: {s}\n    TARJETA: {card}\n")
print("ok", sys.argv[2])
