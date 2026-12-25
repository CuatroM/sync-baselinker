"""Exporta a la rama web-fotos una muestra de fotos de la web, por rubro, para armar el diseño."""
import concurrent.futures
import html
import io
import json
import os

import requests
from PIL import Image

from woo_catalogo import Woo, log

os.makedirs("salida", exist_ok=True)
woo, out = Woo(), []
CAMPOS = "id,sku,name,images,categories,permalink"


def bajar(p, rubro, n):
    img = next((i for i in p["images"] if i["name"] != "Caja_FEMA" and "Producto FEMA" != i.get("alt")), None)
    if not img:
        return
    r = requests.get(img["src"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    if r.status_code != 200:
        return
    im = Image.open(io.BytesIO(r.content)).convert("RGB")
    im.thumbnail((900, 900))
    f = f"{p['id']}.jpg"
    im.save("salida/" + f, quality=86)
    out.append({"f": f, "id": p["id"], "sku": p["sku"], "n": html.unescape(p["name"]), "rubro": rubro, "o": n, "w": im.width, "h": im.height, "u": p["permalink"]})


tareas = [(p, "DESTACADOS", i) for i, p in enumerate(woo.pedir("GET", "/products", params={"featured": True, "per_page": 30, "_fields": CAMPOS}).json())]
for c in woo.todos("/products/categories", "id,name,parent,count", parent=0):
    if c["count"] < 20:
        continue
    ps = woo.pedir("GET", "/products", params={"category": c["id"], "per_page": 40, "orderby": "menu_order", "order": "asc", "_fields": CAMPOS}).json()
    tareas += [(p, html.unescape(c["name"]), i) for i, p in enumerate(ps[::3])]
with concurrent.futures.ThreadPoolExecutor(4) as ex:
    list(ex.map(lambda t: bajar(*t), tareas))
json.dump(sorted(out, key=lambda x: (x["rubro"], x["o"])), open("salida/fotos.json", "w"), ensure_ascii=False, indent=0)
log(f"{len(out)} fotos")
