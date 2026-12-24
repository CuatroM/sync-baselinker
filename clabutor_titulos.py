"""
Cambia el título de las publicaciones de Clabutor por el título de la ficha del catálogo (datos/fichas_*.json),
para los SKU de LISTA (datos/<archivo>.json, lista de SKU sin #FEMA). Solo publicaciones sin ventas
(Mercado Libre no deja cambiar el título si ya vendió). No toca nada más. DRY_RUN=1 solo informa.
"""
import csv
import glob
import json
import os
import sys
from collections import Counter

from ml.cliente import ML, log

dry = os.environ.get("DRY_RUN", "1") != "0"
lista = json.load(open(f"datos/{(os.environ.get('LISTA') or 'clabutor_titulos_weg').lstrip('@')}.json", encoding="utf-8"))
F = {}
for a in sorted(glob.glob("datos/fichas_*.json")):
    for f in json.load(open(a, encoding="utf-8")):
        F.setdefault(f["sku"].upper(), f)
ml = ML(os.environ.get("ML_CODIGO"))
filas = []
for sku in lista:
    f = F.get(sku.upper())
    nuevo = (f or {}).get("titulo")
    if not nuevo:
        filas.append([sku, "", "", "", "SIN FICHA"])
        continue
    ids = []
    for est in ("active", "paused"):
        ids += ml.get(f"/users/{ml.user_id}/items/search", seller_sku=sku + "#FEMA", status=est).get("results") or []
    for iid in ids:
        it = ml.get(f"/items/{iid}")
        viejo = it.get("title")
        if viejo == nuevo:
            res = "YA ESTABA"
        elif it.get("sold_quantity"):
            res = "TIENE VENTAS: no se puede cambiar"
        elif dry:
            res = "SIMULADO"
        else:
            r = ml.put(f"/items/{iid}", {"title": nuevo})
            res = "OK" if r.status_code == 200 else f"ERROR {r.status_code}: {r.text[:200]}"
        filas.append([sku, iid, viejo, nuevo, res])
os.makedirs("salida", exist_ok=True)
with open("salida/clabutor-titulos.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "publicacion", "titulo_anterior", "titulo_nuevo", "resultado"])
    w.writerows(filas)
log("Resultados: " + " | ".join(f"{k}: {v}" for k, v in Counter(x[4].split(':')[0] for x in filas).items()))
