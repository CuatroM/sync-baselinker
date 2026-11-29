"""J&A: pasa publicaciones a VARIANTES por color/modelo (prueba con pocas; SKUS = códigos separados por coma).

Por cada código:
  1. Lee las variantes en la web de J&A (nombre y stock de cada una).
  2. BaseLinker: crea una variante por color dentro del producto CÓDIGO#JYA, con SKU CÓDIGO-COLOR#JYA,
     el mismo precio y su stock (regla: variante con menos de 2 unidades -> 0).
  3. Mercado Libre (modelo nuevo de ML, "family_name"): las publicaciones con family_name no aceptan variaciones
     adentro; cada color es una publicación propia de la MISMA FAMILIA, y ML las muestra juntas con el selector
     de color en una sola página. Entonces:
       - la publicación actual queda para el color con más stock (COLOR + SKU de esa variante + su stock)
       - por cada otro color CON stock se crea una publicación hermana (misma familia, categoría, precio, fotos,
         ficha y descripción; cambia COLOR, SKU y stock). Los colores en 0 se crean cuando tengan stock.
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
_sk = (os.environ.get("SKUS") or "").strip()
if _sk.startswith("@"):   # @archivo -> datos/archivo.json (lista de códigos)
    SKUS = [str(x).upper() for x in json.load(open(f"datos/{_sk.lstrip('@').strip()}.json", encoding="utf-8"))]
else:
    SKUS = [s.strip().upper() for s in _sk.split(",") if s.strip()]
SIN_BL = (os.environ.get("SIN_BL") or "0").strip() == "1"   # 1 = solo Mercado Libre (BaseLinker después)
SOLO_BL = (os.environ.get("SOLO_BL") or "0").strip() == "1"  # 1 = solo BaseLinker (Mercado Libre ya hecho)
if SOLO_BL:
    SIN_BL = False
LIMITE = int(os.environ.get("LIMITE") or 0)
RESULTADOS = []
MINIMO = 2
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
b = cfg["jya"]
inv, grupo = int(b["inventory_id"]), str(b["price_group_id"])
ml = ML(os.environ.get("ML_CODIGO"))
bl = BaseLinker(os.environ["BL_TOKEN"])
log(f"Variantes J&A: {len(SKUS)} códigos | {'SIMULACIÓN' if DRY else 'REAL'}{' | solo Mercado Libre' if SIN_BL else ''}{' | solo BaseLinker' if SOLO_BL else ''}")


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
    for espera in (0, 90, 180):
        if espera:
            log(f"   la web de J&A bloqueó (403): espero {espera} s")
            time.sleep(espera)
        time.sleep(1.5)
        r = web.get(f["web"], timeout=40)
        if r.status_code != 403:
            break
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
for cod in SKUS[:LIMITE or None]:
    d = ml.get(f"/users/{ml.user_id}/items/search", seller_sku=f"{cod}#JYA")
    ids += d.get("results") or []
ATR_ITEM = ("id,title,status,price,category_id,pictures,variations,family_name,available_quantity,sold_quantity,"
            "seller_custom_field,attributes,listing_type_id,condition,currency_id,buying_mode,shipping,sale_terms,user_product_id")
items = {x["id"]: x for x in ml.publicaciones(list(dict.fromkeys(ids)),
                                              atributos="id,title,status,price,category_id,pictures,variations,family_name,"
                                                        "available_quantity,sold_quantity,seller_custom_field,attributes,"
                                                        "listing_type_id,condition,currency_id,buying_mode,shipping,"
                                                        "sale_terms,user_product_id")}
cat_attr = {}


def fotos_ok(it):
    """Fotos de la publicación que cumplen el mínimo de ML (500 px de un lado y 250 del otro)."""
    out = []
    for x in it.get("pictures") or []:
        m = re.match(r"(\d+)x(\d+)", x.get("max_size") or x.get("size") or "")
        if m and max(int(m[1]), int(m[2])) >= 500 and min(int(m[1]), int(m[2])) >= 250:
            out.append({"id": x["id"]})
    return out or [{"id": x["id"]} for x in it.get("pictures") or []]


def atributo_variacion(cid):
    if cid not in cat_attr:
        at = ml.get(f"/categories/{cid}/attributes")
        ok = [a["id"] for a in at if (a.get("tags") or {}).get("allow_variations")]
        cat_attr[cid] = next((x for x in ("COLOR", "MAIN_COLOR", "PATTERN_NAME", "FABRIC_DESIGN") if x in ok), None)
    return cat_attr[cid]


for cod in SKUS[:LIMITE or None]:
    log(f"===== {cod}")
    var = variantes_web(cod)
    if not var or len(var) < 2:
        log(f"   la web no tiene variantes para {cod}: se saltea")
        continue
    log("   web: " + ", ".join(f"{v['nombre']} {v['stock_web']} -> {v['stock']}" for v in var))
    for v in var:
        v["sku"] = f"{cod}-{codigo_color(v['nombre'])}#JYA"
    padre = por_sku.get(normalizar_codigo(f"{cod}#JYA")) if not SIN_BL else ("-", {})
    if not padre:
        log(f"   {cod}#JYA no está en BaseLinker: se saltea")
        continue
    pid, p = padre
    precio = float((p.get("prices") or {}).get(grupo) or 0)
    det = {} if SIN_BL else bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": [int(pid)]}).get("products", {})
    existentes = {}
    for vid, vv in ((det.get(str(pid)) or {}).get("variants") or {}).items() if not SIN_BL else []:
        existentes.setdefault(normalizar_codigo(vv.get("sku")), []).append(int(vid))
    # variantes repetidas (mismo SKU): se deja la primera y se borran las demás
    for vsku, vids in existentes.items():
        for dup in sorted(vids)[1:]:
            if DRY:
                log(f"   BaseLinker: borraría la variante repetida {vsku} id {dup}")
            else:
                r = bl.llamar("deleteInventoryProduct", {"product_id": dup})
                log(f"   BaseLinker: variante repetida {vsku} id {dup} borrada -> {r.get('status')}")
    # 1) BaseLinker: variantes
    for v in ([] if SIN_BL else var):
        ya = [min(existentes[normalizar_codigo(v["sku"])])] if normalizar_codigo(v["sku"]) in existentes else None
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
    if SOLO_BL:
        RESULTADOS.append([cod, "", ", ".join(v["nombre"] for v in var), sum(v["stock"] for v in var), "BASELINKER", ""])
        continue
    # 2) Mercado Libre: una publicación por color dentro de la misma familia
    def buscar(sku):
        d = ml.get(f"/users/{ml.user_id}/items/search", seller_sku=sku)
        ids_ = [i for i in d.get("results") or [] if i not in items]
        for x in ml.publicaciones(ids_, atributos=ATR_ITEM):
            items[x["id"]] = x
        return [items[i] for i in d.get("results") or [] if i in items]

    base = [x for x in items.values() if (sku_de(x) or "").upper() == f"{cod}#JYA"]
    hechos = {}
    for v in var:
        for x in buscar(v["sku"]):
            hechos.setdefault(v["nombre"], x)
    if not base and not hechos:
        log("   no hay publicación en ML para este código")
        continue
    modelo = (base or list(hechos.values()))[0]
    if modelo.get("status") == "under_review":
        log(f"   {modelo['id']} está en revisión de ML: se saltea")
        RESULTADOS.append([cod, modelo["id"], "", "", "EN REVISIÓN", "se saltea"])
        continue
    if base and not hechos and max(v["stock"] for v in var) == 0:
        log(f"   ningún color tiene stock (2 o más): se deja como está hasta que haya")
        RESULTADOS.append([cod, modelo["id"], "", 0, "SIN STOCK", "se pasa cuando algún color tenga stock"])
        continue
    fam_txt = sin_acentos(modelo.get("family_name") or "").lower()
    otro_color = [v["nombre"] for v in var if re.search(rf"\b{re.escape(sin_acentos(v['nombre']).lower())}\b", fam_txt)]
    if otro_color and len(var) > 1:
        log(f"   la familia {modelo.get('family_name')!r} tiene el color {otro_color[0]} en el nombre: se saltea (se vería en todos los colores)")
        RESULTADOS.append([cod, modelo["id"], "", "", "FAMILIA CON COLOR", modelo.get("family_name")])
        continue
    at = atributo_variacion(modelo["category_id"]) or "COLOR"
    fam = modelo.get("family_name")
    orden = sorted(var, key=lambda v: -v["stock"])
    if base and not DRY:
        principal = next(v for v in orden if v["nombre"] not in hechos)
        it = base[0]
        r = ml.pedir("PUT", f"/items/{it['id']}", reintentos=2, json={
            "attributes": [{"id": at, "value_name": principal["nombre"]}, {"id": "SELLER_SKU", "value_name": principal["sku"]}],
            "available_quantity": max(principal["stock"], 0)})
        log(f"   ML {it['id']} -> {principal['nombre']}: {r.status_code} {'OK' if r.status_code == 200 else r.text[:300]}")
        if r.status_code == 200:
            hechos[principal["nombre"]] = it
        RESULTADOS.append([cod, it["id"], principal["nombre"], principal["stock"], "ACTUALIZADA" if r.status_code == 200 else f"ERROR {r.status_code}",
                           "" if r.status_code == 200 else r.text[:200]])
    elif base:
        log(f"   ML {base[0]['id']}: quedaría para {next(v for v in orden if v['nombre'] not in hechos)['nombre']}")
    faltan = [v for v in orden if v["nombre"] not in hechos and v["stock"] > 0 and not (base and DRY and v is orden[0])]
    log(f"   ML familia {fam!r} | ya publicados: " + (", ".join(f"{k} ({x['id']})" for k, x in hechos.items()) or "ninguno") +
        " | a crear: " + (", ".join(f"{v['nombre']} ({v['stock']})" for v in faltan) or "ninguno") +
        " | sin stock: " + (", ".join(v["nombre"] for v in orden if v["nombre"] not in hechos and v["stock"] == 0) or "ninguno"))
    if DRY or not faltan:
        continue
    attrs_base = [{"id": a_["id"], "value_id": a_.get("value_id"), "value_name": a_.get("value_name")}
                  for a_ in modelo.get("attributes") or []
                  if a_["id"] not in (at, "SELLER_SKU", "ITEM_CONDITION") and (a_.get("value_id") or a_.get("value_name"))]
    desc = ml.pedir("GET", f"/items/{modelo['id']}/description", reintentos=2)
    texto = desc.json().get("plain_text", "") if desc.status_code == 200 else ""
    for v in faltan:
        cuerpo = {"family_name": fam, "category_id": modelo["category_id"], "price": modelo["price"],
                  "currency_id": modelo.get("currency_id", "ARS"), "available_quantity": v["stock"],
                  "buying_mode": modelo.get("buying_mode", "buy_it_now"), "listing_type_id": modelo["listing_type_id"],
                  "condition": modelo.get("condition", "new"), "pictures": fotos_ok(modelo),
                  "attributes": attrs_base + [{"id": at, "value_name": v["nombre"]}, {"id": "SELLER_SKU", "value_name": v["sku"]}],
                  "sale_terms": [{"id": t["id"], "value_name": t.get("value_name")} for t in modelo.get("sale_terms") or []
                                 if t.get("value_name")],
                  "shipping": {k: (modelo.get("shipping") or {}).get(k) for k in ("mode", "local_pick_up", "free_shipping")
                               if (modelo.get("shipping") or {}).get(k) is not None}}
        if not fam:
            cuerpo["title"] = f"{modelo['title']} {v['nombre']}"[:60]
        r = None
        for intento in range(4):
            r = ml.pedir("POST", "/items", reintentos=1, json=cuerpo)
            if r.status_code == 409:   # "Conflict. Try again later": ML todavía procesa la anterior
                time.sleep(15 * (intento + 1))
                continue
            break
        if r.status_code in (200, 201):
            nuevo = r.json()["id"]
            if texto:
                ml.pedir("POST", f"/items/{nuevo}/description", reintentos=1, json={"plain_text": texto})
            log(f"   ML nueva {nuevo} ({v['nombre']}, stock {v['stock']}): OK | familia {r.json().get('family_name')!r}")
            RESULTADOS.append([cod, nuevo, v["nombre"], v["stock"], "CREADA", modelo["id"]])
        else:
            log(f"   ML nueva ({v['nombre']}): {r.status_code} {r.text[:400]}")
            RESULTADOS.append([cod, "", v["nombre"], v["stock"], f"ERROR {r.status_code}", r.text[:200]])
import csv
os.makedirs("salida", exist_ok=True)
with open("salida/jya_variantes_resultado.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["CÓDIGO", "MLA", "COLOR", "STOCK", "RESULTADO", "DETALLE"])
    w.writerows(RESULTADOS)
cnt = Counter(r[4].split(" ")[0] for r in RESULTADOS)
log(f"Resultado: {dict(cnt)}")
log("Listo.")
