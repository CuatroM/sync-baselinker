"""Orden de los listados de Abasto Market: primero máquinas, después herramientas y productos, accesorios y repuestos.
Escribe solo menu_order. DRY_RUN=1 (por defecto) deja el plan en salida/orden.csv y no toca la web."""
import collections
import csv
import html
import os

from woo_catalogo import Woo, log

try:
    from woo_clases import orden
except ImportError:
    orden = None

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
woo = Woo()
cats = {c["id"]: c for c in woo.todos("/products/categories", "id,name,parent")}
filas, cambios, cuenta = [], [], collections.Counter()
for p in woo.todos("/products", "id,name,menu_order,categories,images,featured", status="publish"):
    propias = [cats[c["id"]] for c in p["categories"] if c["id"] in cats]
    top = next((html.unescape(c["name"]) for c in propias if not c["parent"]), "")
    sub = next((html.unescape(c["name"]) for c in propias if c["parent"]), "")
    foto = bool(p["images"]) and p["images"][0].get("name") != "Caja_FEMA"
    n = html.unescape(p["name"])
    clase, o = orden(n, top, sub, foto, p["featured"]) if orden else ("", p["menu_order"])
    cuenta[clase] += 1
    filas.append([p["id"], n, top, sub, int(foto), p["menu_order"], clase, o])
    if o != p["menu_order"]:
        cambios.append({"id": p["id"], "menu_order": o})
os.makedirs("salida", exist_ok=True)
csv.writer(open("salida/orden.csv", "w")).writerows(filas)
log(f"{len(filas)} productos | {dict(cuenta)} | a cambiar: {len(cambios)}")
if not dry:
    mal = 0
    for k in range(0, len(cambios), 50):
        r = woo.pedir("POST", "/products/batch", json={"update": cambios[k:k + 50]})
        if r is None or r.status_code != 200:
            mal += len(cambios[k:k + 50])
        else:
            mal += sum("error" in x for x in r.json().get("update", []))
        if k % 2500 == 0:
            log(f"{k}/{len(cambios)}")
    log(f"Listo: {len(cambios) - mal} ordenados, {mal} con error")
