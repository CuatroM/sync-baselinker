"""Lista el contenido de las carpetas de Drive (fotos y fichas) para ver qué hay: PDFs, imágenes, subcarpetas."""
import collections
import json
import os

from drive.carpeta import listar

out = {}
for nombre, link in (("fichas", os.environ["DRIVE_FICHAS"]), ("fotos", os.environ["DRIVE_FOTOS"])):
    l = listar(link, profundidad=3)
    out[nombre] = l
    ext = collections.Counter(x["nombre"].rsplit(".", 1)[-1].lower() for x in l if not x["carpeta"])
    print(nombre, len(l), dict(ext.most_common(10)))
    for x in l:
        if x["carpeta"] or x["nombre"].lower().endswith(".pdf"):
            print("  ", "[carpeta]" if x["carpeta"] else "[pdf]", x["ruta"])
os.makedirs("salida", exist_ok=True)
json.dump(out, open("salida/drive_listado.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
