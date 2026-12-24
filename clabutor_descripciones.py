"""
Reemplaza la descripción de las publicaciones #FEMA de Clabutor (activas y pausadas) por la armada con la ficha
del catálogo (ml/desc_clabutor.py). Usa solo fichas revisadas (no las armadas de forma automática desde tablas,
datos/fichas_clabutor_viejos.json, cuyos nombres no están cuidados). No toca nada más. DRY_RUN=1 solo informa
y guarda ejemplos. LIMITE=N para probar.
"""
import csv
import glob
import json
import os
from collections import Counter

from ml.cliente import ML, log, sku_de
from ml.desc_clabutor import descripcion_clabutor

dry = os.environ.get("DRY_RUN", "1") != "0"
limite = int(os.environ.get("LIMITE") or 0)
SOLO = {x.strip(" .").upper().split("#")[0] for x in (os.environ.get("SKUS") or "").replace(";", ",").split(",") if x.strip()}
F = {}
for a in sorted(glob.glob("datos/fichas_*.json")):
    if a.endswith("fichas_clabutor_viejos.json"):
        continue
    for f in json.load(open(a, encoding="utf-8")):
        F.setdefault(f["sku"].upper(), f)
ml = ML(os.environ.get("ML_CODIGO"))
yo = ml.get("/users/me")
log(f"Cuenta: {yo.get('nickname')} | fichas: {len(F)} | {'SIMULACIÓN' if dry else 'REAL'}")
ids = []
for est in ("active", "paused"):
    ids += ml.ids_publicaciones(status=est)
filas, ejemplos, n = [], {}, 0
for it in ml.publicaciones(ids, atributos="id,title,seller_custom_field,attributes"):
    sku = (sku_de(it) or "").upper()
    if not sku.endswith("#FEMA") or sku[:-5] not in F or (SOLO and sku[:-5] not in SOLO):
        continue
    n += 1
    if limite and n > limite:
        break
    texto = descripcion_clabutor(F[sku[:-5]])
    if len(ejemplos) < 15 and sku not in ejemplos:
        ejemplos[sku] = texto
    if dry:
        filas.append([sku, it["id"], "SIMULADO"])
        continue
    r = ml.put(f"/items/{it['id']}/description", {"plain_text": texto})
    filas.append([sku, it["id"], "OK" if r.status_code in (200, 201) else f"ERROR {r.status_code}: {r.text[:200]}"])
    if n % 200 == 0:
        log(f"  {n} descripciones")
os.makedirs("salida", exist_ok=True)
with open("salida/clabutor-descripciones.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "publicacion", "resultado"])
    w.writerows(filas)
with open("salida/clabutor-descripciones-ejemplos.txt", "w", encoding="utf-8") as fh:
    for k, t in ejemplos.items():
        fh.write(f"===== {k}\n{t}\n\n")
log(f"Publicaciones: {len(filas)} | " + " | ".join(f"{k}: {v}" for k, v in Counter(x[2].split(':')[0] for x in filas).items()))
