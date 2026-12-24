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
        if viejo == nuevo or (viejo or "").lower() == nuevo.lower():
            res = "YA ESTABA"
        elif it.get("sold_quantity"):
            res = "TIENE VENTAS: no se puede cambiar"
        elif dry:
            res = "SIMULADO"
        else:
            r = ml.put(f"/items/{iid}", {"title": nuevo})
            if r.status_code == 400 and "family_name" in r.text:
                # "producto de usuario": ML arma el título desde el family_name (+ datos de variante); se cambia ese nombre
                import re as _re, time as _t
                fam_actual = (it.get("family_name") or "").strip()
                agregado = viejo[len(fam_actual):].strip() if fam_actual and viejo.lower().startswith(fam_actual.lower()) else ""
                fam = nuevo
                for pedazo in sorted(agregado.split(), key=len, reverse=True):
                    fam = _re.sub(rf"(?i)(^|\s){_re.escape(pedazo)}(?=\s|$)", " ", fam, count=1)
                fam = _re.sub(r"\s+", " ", fam).strip()
                r = ml.put(f"/items/{iid}/family_name", {"family_name": fam})
                if r.status_code in (200, 201):
                    _t.sleep(1)
                    nuevo_ml = ml.get(f"/items/{iid}").get("title")
                    res = f"OK (ML armó: {nuevo_ml})"
                else:
                    res = f"ERROR {r.status_code}: {r.text[:200]}"
            else:
                res = "OK" if r.status_code == 200 else f"ERROR {r.status_code}: {r.text[:200]}"
        filas.append([sku, iid, viejo, nuevo, res])
os.makedirs("salida", exist_ok=True)
with open("salida/clabutor-titulos.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "publicacion", "titulo_anterior", "titulo_nuevo", "resultado"])
    w.writerows(filas)
log("Resultados: " + " | ".join(f"{k}: {v}" for k, v in Counter(x[4].split(':')[0] for x in filas).items()))
