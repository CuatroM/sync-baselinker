"""
Completa y corrige la ficha técnica de Mercado Libre con los datos del catálogo FEMA (fichas datos/fichas_*.json,
armadas desde los PDF). Para cada publicación #FEMA (activa o pausada) cuyo SKU tenga ficha:
  - COMPLETAR: atributo vacío que el catálogo trae  -> se carga.
  - CORREGIR : atributo cargado distinto al catálogo -> se reemplaza (el catálogo es la fuente de verdad).
No toca título, precio, stock, fotos ni descripción. DRY_RUN=1 solo informa (salida/ml-fichas-pdf.csv).
SOLO_COMPLETAR=1 no corrige, solo completa vacíos. LIMITE=N, SKUS=a,b para probar.
"""
import csv
import glob
import json
import os
import sys

from ml.cliente import ML, log, sku_de
from ml.fichas_map import atributos_para, mismo
from ml.fichas_generico import candidatos_genericos

dry = os.environ.get("DRY_RUN", "1") != "0"
solo_completar = os.environ.get("SOLO_COMPLETAR", "0") == "1"
limite = int(os.environ.get("LIMITE") or 0)
filtro = {s.strip().upper() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()}
NO_TOCAR = {"SELLER_SKU", "GTIN", "EMPTY_GTIN_REASON", "ITEM_CONDITION", "PRODUCT_FEATURES", "ADDITIONAL_INFO"}

fichas = {}
for a in sorted(glob.glob("datos/fichas_*.json")):
    for f in json.load(open(a, encoding="utf-8")):
        fichas.setdefault(f["sku"].upper(), f)
log(f"Fichas del catálogo: {len(fichas)}")

ml = ML(os.environ.get("ML_CODIGO"))
yo = ml.get("/users/me")
log(f"Cuenta: {yo.get('nickname')} ({yo.get('id')})")
ids = []
for estado in ("active", "paused"):
    lote = ml.ids_publicaciones(status=estado)
    log(f"{estado}: {len(lote)} publicaciones")
    ids += lote

cats = {}


def attrs_cat(cid):
    if cid not in cats:
        cats[cid] = ml.get(f"/categories/{cid}/attributes")
    return cats[cid]


res, n_items, primero = [], 0, True
for it in ml.publicaciones(ids, atributos="id,title,price,available_quantity,status,category_id,attributes,seller_custom_field"):
    sku = (sku_de(it) or "").upper()
    if not sku.endswith("#FEMA"):
        continue
    sku = sku[:-5]
    if filtro and sku not in filtro:
        continue
    f = fichas.get(sku)
    if not f:
        continue
    ca = attrs_cat(it["category_id"])
    cand = atributos_para(f, ca)
    curados = set(cand)   # solo estos (mapeo revisado por familia) pueden corregir; el genérico solo completa vacíos
    gen = candidatos_genericos(f, ca, ya=cand)   # mapeo por nombre (datos de ficha -> atributos de ML)
    cand.update(gen)
    tipos = {a["id"]: a.get("value_type") for a in ca}
    cand = {k: v for k, v in cand.items()            # un número con unidad tiene que tener un número ("Incluida" no sirve)
            if tipos.get(k) not in ("number_unit", "number") or any(ch.isdigit() for ch in str(v))}
    cur = {a["id"]: a.get("value_name") for a in it.get("attributes") or []}
    cambios = []
    for k, v in cand.items():
        if k in NO_TOCAR or v in (None, ""):
            continue
        antes = cur.get(k)
        if not antes:
            cambios.append((k, "", v, "COMPLETAR"))
        elif not solo_completar and k in curados and k not in ("BRAND",) and not mismo(antes, v):
            cambios.append((k, antes, v, "CORREGIR"))
    if not cambios:
        continue
    n_items += 1
    if limite and n_items > limite:
        break
    iid = it["id"]
    if dry:
        res += [[sku, iid, k, a, v, t, "SIMULADO"] for k, a, v, t in cambios]
        continue
    r = ml.put(f"/items/{iid}", {"attributes": [{"id": k, "value_name": v} for k, _, v, _ in cambios]})
    if r.status_code == 200:
        res += [[sku, iid, k, a, v, t, "OK"] for k, a, v, t in cambios]
    else:
        for k, a, v, t in cambios:   # de a uno, para salvar los que sí acepta
            r1 = ml.put(f"/items/{iid}", {"attributes": [{"id": k, "value_name": v}]})
            res.append([sku, iid, k, a, v, t, "OK" if r1.status_code == 200 else f"ERROR {r1.status_code}: {r1.text[:200]}"])
    if primero:   # control de seguridad en la primera publicación
        primero = False
        post = ml.get(f"/items/{iid}")
        raros = [c for c in ("title", "price", "available_quantity", "status") if post.get(c) != it.get(c)]
        if raros:
            log(f"PRUEBA FALLIDA en {iid}: cambió además {raros}. Me detengo.")
            res.append([sku, iid, "prueba", ",".join(raros), "", "", "DETENIDO"])
            break
        log(f"Prueba OK en {iid}: solo cambió la ficha técnica")
    if n_items % 50 == 0:
        log(f"  {n_items} publicaciones procesadas")

os.makedirs("salida", exist_ok=True)
with open("salida/ml-fichas-pdf.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "publicacion", "atributo", "antes", "ahora", "tipo", "resultado"])
    w.writerows(res)
from collections import Counter
log(f"Publicaciones con cambios: {n_items} | " + " | ".join(f"{k}: {v}" for k, v in Counter(r[5] for r in res).items()))
log("Resultados: " + " | ".join(f"{k}: {v}" for k, v in Counter(r[6].split(':')[0] for r in res).items()))
sys.exit(1 if any(r[6] == "DETENIDO" for r in res) else 0)
