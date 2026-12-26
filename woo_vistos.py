"""Exporta a la rama web-fotos los productos más vistos (datos/web_mas_vistos.json, en orden) con su foto, para armar la portada."""
import concurrent.futures
import html
import io
import json
import os

import requests
from PIL import Image

from woo_catalogo import Woo, log

os.makedirs("salida", exist_ok=True)
woo, skus = Woo(), json.load(open("datos/web_mas_vistos.json"))
hallados = {}
for i in range(0, len(skus), 40):
    r = woo.pedir("GET", "/products", params={"sku": ",".join(skus[i:i + 40]), "per_page": 100, "_fields": "id,sku,name,images,categories,permalink,price"})
    for p in r.json():
        hallados[p["sku"]] = p


def bajar(s):
    p = hallados.get(s)
    if not p:
        return
    img = next((i for i in p["images"] if i["name"] != "Caja_FEMA" and "Producto FEMA" != i.get("alt")), None)
    if not img:
        return
    r = requests.get(img["src"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    if r.status_code != 200:
        return
    im = Image.open(io.BytesIO(r.content)).convert("RGB")
    o = im.size
    im.thumbnail((700, 700))
    im.save(f"salida/{p['id']}.jpg", quality=84)
    return {"id": p["id"], "sku": s, "n": html.unescape(p["name"]), "cats": [html.unescape(c["name"]) for c in p["categories"]], "w": o[0], "h": o[1], "u": p["permalink"]}


with concurrent.futures.ThreadPoolExecutor(5) as ex:
    out = [x for x in ex.map(bajar, skus) if x]
json.dump(out, open("salida/fotos.json", "w"), ensure_ascii=False, indent=0)
log(f"{len(skus)} pedidos, {len(hallados)} en la web, {len(out)} con foto")
