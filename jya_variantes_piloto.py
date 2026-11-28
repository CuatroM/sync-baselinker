"""J&A: pasa publicaciones a VARIANTES por color/modelo (prueba con pocas; SKUS = códigos separados por coma).

Por cada código:
  1. Lee las variantes en la web de J&A (nombre y stock de cada una).
  2. BaseLinker: crea una variante por color dentro del producto CÓDIGO#JYA, con SKU CÓDIGO-COLOR#JYA,
     el mismo precio y su stock (regla: variante con menos de 2 unidades -> 0).
  3. Mercado Libre: agrega a la publicación las variaciones por COLOR (o el atributo de variación que acepte
     la categoría), con las mismas fotos en todas, el mismo precio y el stock de cada color.
DRY_RUN=1 (por defecto): no cambia nada, muestra lo que haría.
"""
import json
import os
import re
import time
import unicodedata
from collections import Counter

import requests
import yaml

from ml.cliente import ML, log, sku_de
from sync import BaseLinker, normalizar_codigo

DRY = (os.environ.get("DRY_RUN") or "1").strip() != "0"
SKUS = [s.strip().upper() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()]
MINIMO = 2
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
b = cfg["jya"]
inv, grupo = int(b["inventory_id"]), str(b["price_group_id"])
ml = ML(os.environ.get("ML_CODIGO"))
bl = BaseLinker(os.environ["BL_TOKEN"])
log(f"Prueba de variantes J&A: {SKUS} | {'SIMULACIÓN' if DRY else 'REAL'}")


def sin_acentos(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def codigo_color(nombre):
    return re.sub(r"[^A-Z0-9]+", "", sin_acentos(nombre).upper())[:16]


# ---------------- web: variantes de cada producto
fichas = {}
for arch in ("datos/jya_fichas.json", "datos/jya_fichas_1611.json"):
    if os.path.exists(arch):
        for f in json.load(open(arch, encoding="utf-8")):
            fichas.setdefault(f["sku"].split("#")[0].upper(), f)
web = requests.Session()
web.headers["User-Agent"] = "Mozilla/5.0 (variantes J&A)"
RE_STOCK = re.compile(r"var\s+stock\s*=\s*(\[.*?\]);\s*\n", re.S)


def variantes_web(cod):
    f = fichas.get(cod)
    if not f or not f.get("web"):
        return None
    time.sleep(1.5)
    r = web.get(f["web"], timeout=40)
    m = RE_STOCK.search(r.text) if r.status_code == 200 else None
    if not m:
        return None
    out = []
    for v in json.loads(m.group(1)):
        nom = " / ".join(str((a.get("valor") or {}).get("vat_valor") or "").strip().title()
                         for a in (v.get("valoratributo") or [])) or "Único"
        st = 99 if v.get("s_ilimitado") else max(int(v.get("s_cantidad") or 0), 0)
        out.append({"nombre": nom, "stock_web": st, "stock": st if st >= MINIMO else 0})
    return out


# ---------------- BaseLinker
catalogo = bl.catalogo(inv)
depositos = Counter(d for p in catalogo.values() for d in (p.get("stock") or {}))
deposito = depositos.most_common(1)[0][0]
por_sku = {normalizar_codigo(p.get("sku")): (pid, p) for pid, p in catalogo.items()}
log(f"BaseLinker: {len(catalogo)} productos | depósito {deposito} | grupo de precio {grupo}")

# ---------------- Mercado Libre: publicaciones J&A con esos SKU
ids = []
for cod in SKUS:
    d = ml.get(f"/users/{ml.user_id}/items/search", seller_sku=f"{cod}#JYA")
    ids += d.get("results") or []
items = {x["id"]: x for x in ml.publicaciones(list(dict.fromkeys(ids)),
                                              atributos="id,title,status,price,category_id,pictures,variations,"
                                                        "available_quantity,sold_quantity,seller_custom_field,attributes")}
cat_attr = {}


def atributo_variacion(cid):
    if cid not in cat_attr:
        at = ml.get(f"/categories/{cid}/attributes")
        ok = [a["id"] for a in at if (a.get("tags") or {}).get("allow_variations")]
        cat_attr[cid] = next((x for x in ("COLOR", "MAIN_COLOR", "PATTERN_NAME", "FABRIC_DESIGN") if x in ok), None)
    return cat_attr[cid]


for cod in SKUS:
    log(f"===== {cod}")
    var = variantes_web(cod)
    if not var or len(var) < 2:
        log(f"   la web no tiene variantes para {cod}: se saltea")
        continue
    log("   web: " + ", ".join(f"{v['nombre']} {v['stock_web']} -> {v['stock']}" for v in var))
    padre = por_sku.get(normalizar_codigo(f"{cod}#JYA"))
    if not padre:
        log(f"   {cod}#JYA no está en BaseLinker: se saltea")
        continue
    pid, p = padre
    precio = float((p.get("prices") or {}).get(grupo) or 0)
    # 1) BaseLinker: variantes
    for v in var:
        v["sku"] = f"{cod}-{codigo_color(v['nombre'])}#JYA"
        ya = por_sku.get(normalizar_codigo(v["sku"]))
        cuerpo = {"inventory_id": inv, "parent_id": int(pid), "sku": v["sku"],
                  "prices": {grupo: precio}, "stock": {deposito: v["stock"]},
                  "text_fields": {"name": f"{v['nombre']}"}}
        if ya:
            cuerpo["product_id"] = int(ya[0])
        if DRY:
            log(f"   BaseLinker: {'actualizaría' if ya else 'crearía'} la variante {v['sku']} | stock {v['stock']} | ${precio:,.0f}")
        else:
            r = bl.llamar("addInventoryProduct", cuerpo)
            v["bl_id"] = r.get("product_id")
            log(f"   BaseLinker: variante {v['sku']} -> {r.get('status')} id {r.get('product_id')} {r.get('error_message') or ''}")
    # 2) Mercado Libre: variaciones
    for it in [x for x in items.values() if (sku_de(x) or "").upper().split("#")[0] == cod]:
        if it.get("variations"):
            log(f"   {it['id']} ya tiene variaciones: no se toca")
            continue
        at = atributo_variacion(it["category_id"])
        if not at:
            log(f"   {it['id']}: la categoría {it['category_id']} no acepta variantes por color/modelo: se saltea")
            continue
        fotos = [x["id"] for x in it.get("pictures") or []]
        variaciones = [{"attribute_combinations": [{"id": at, "value_name": v["nombre"]}],
                        "price": it["price"], "available_quantity": v["stock"], "picture_ids": fotos,
                        "attributes": [{"id": "SELLER_SKU", "value_name": v["sku"]}]} for v in var]
        if DRY:
            log(f"   ML {it['id']} ({it['status']}, {it.get('sold_quantity') or 0} ventas): agregaría {len(variaciones)} variantes "
                f"por {at}: " + ", ".join(f"{v['nombre']}={v['stock']}" for v in var))
            continue
        r = ml.pedir("PUT", f"/items/{it['id']}", reintentos=2, json={"variations": variaciones})
        if r.status_code != 200 and "quantity" in r.text:   # ML no acepta variantes en 0 al crearlas: se agregan solo las con stock
            con = [x for x in variaciones if x["available_quantity"] > 0]
            log(f"   ML no aceptó variantes en 0 ({r.status_code}); reintento con las {len(con)} que tienen stock")
            r = ml.pedir("PUT", f"/items/{it['id']}", reintentos=2, json={"variations": con})
        log(f"   ML {it['id']}: {r.status_code} {'OK' if r.status_code == 200 else r.text[:400]}")
        if r.status_code == 200:
            for x in r.json().get("variations") or []:
                log(f"      variación {x.get('id')}: {x.get('attribute_combinations', [{}])[0].get('value_name')} "
                    f"stock {x.get('available_quantity')}")
log("Listo.")
