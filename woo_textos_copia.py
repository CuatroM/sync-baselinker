"""Copia de seguridad (solo lectura) de los textos publicados en Abasto Market: id, SKU, título, rubros y descripción."""
import json, os
from woo_catalogo import Woo
from sync import log
out = []
for p in Woo().todos("/products", "id,sku,name,slug,categories,images,description,short_description", status="publish"):
    out.append({"id": p["id"], "sku": p["sku"], "n": p["name"], "s": p["slug"], "c": [[c["id"], c["name"]] for c in p["categories"]], "f": [[i["id"], i["name"]] for i in p["images"]], "d": p["description"], "r": p["short_description"]})
os.makedirs("salida", exist_ok=True)
json.dump(out, open("salida/web_textos.json", "w", encoding="utf-8"), ensure_ascii=False)
log(f"{len(out)} productos")
