"""
Reemplaza la descripción de TODAS las publicaciones (activas y pausadas) de los SKU indicados,
con el formato vigente de ml/fichas_map.descripcion(). No toca nada más.
"""
import csv
import json
import os
import sys

from ml.cliente import ML, log, sku_de
from ml import fichas_map as fm

PROV = (os.environ.get("PROVEEDOR") or "FEMA").upper()   # FEMA (por defecto), TORREON o ADV3
SUFIJO = "#" + PROV
ARCH = {"FEMA": "datos/fichas_fema.json", "TORREON": "datos/torreon_fichas.json", "ADV3": "datos/adv3_fichas.json"}[PROV]
dry = os.environ.get("DRY_RUN", "1") == "1"
_s = (os.environ.get("SKUS") or "").strip()
if _s.lstrip("@").endswith(("_todos", "_publicadas")) or _s.startswith("@"):   # @torreon_todos, @adv3_todos
    _d = json.load(open(f"datos/{_s.lstrip('@')}.json", encoding="utf-8"))
    skus = [x.split("#")[0] for x in (_d if isinstance(_d, list) else _d.keys())]
else:
    skus = [s.strip().split("#")[0] for s in _s.split(",") if s.strip()]
F = {f["sku"]: f for f in json.load(open(ARCH, encoding="utf-8"))}


def texto_ml(t):
    for a, b in (("⁻¹", "-1"), ("⁻", "-"), ("¹", "1"), ("²", "2"), ("³", "3"), ("−", "-"), ("…", "..."),
                 ("\u200b", ""), ("\xa0", " ")):
        t = t.replace(a, b)
    for a, b in (("≤", "hasta "), ("≥", "desde "), ("±", "+/-"), ("’", "'"), ("“", '"'), ("”", '"'),
                 ("–", "-"), ("—", "-"), ("×", "x")):
        t = t.replace(a, b)
    # ML solo acepta texto plano: se descarta cualquier símbolo raro (emojis, flechas, etc.)
    return "".join(c for c in t if c in "\n\t•" or (" " <= c <= "~") or ("\xa1" <= c <= "\xff"))


ml = ML(os.environ.get("ML_CODIGO"))
res = []
for sku in skus:
    if sku not in F:
        res.append([sku, "", "SIN FICHA"])
        continue
    texto = texto_ml(fm.descripcion(F[sku]))
    ids = []
    for est in ("active", "paused"):
        ids += ml.get(f"/users/{ml.user_id}/items/search", seller_sku=sku + SUFIJO, status=est).get("results") or []
    if not ids:   # respaldo: el registro de publicaciones creadas (por si ML no la encuentra por SKU)
        _pub = f"datos/{PROV.lower()}_publicadas.json"
        if os.path.exists(_pub):
            _m = json.load(open(_pub, encoding="utf-8")).get(sku + SUFIJO) or json.load(open(_pub, encoding="utf-8")).get(sku)
            ids = [_m] if _m else []
    if not ids:
        res.append([sku, "", "SIN PUBLICACIÓN"])
    for iid in ids:
        if dry:
            res.append([sku, iid, "SIMULADO"])
            continue
        r = ml.pedir("PUT", f"/items/{iid}/description", params={"api_version": 2}, json={"plain_text": texto})
        if r.status_code == 404:
            r = ml.pedir("POST", f"/items/{iid}/description", json={"plain_text": texto})
        if r.status_code == 400 and "catalog_listing" in r.text:
            res.append([sku, iid, "OMITIDA: publicación de catálogo (ML no deja cambiar la descripción)"])
            continue
        res.append([sku, iid, "OK" if r.status_code in (200, 201) else f"ERROR {r.status_code}: {r.text[:250]}"])
    log(f"{sku}: {len(ids)} publicaciones")
os.makedirs("salida", exist_ok=True)
with open("salida/ml-descripciones-resultado.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "publicacion", "resultado"])
    w.writerows(res)
for r in res:
    print("   ", r)
ok = sum(1 for r in res if r[2] == "OK")
log(f"Listo. OK: {ok} | Total: {len(res)}")
sys.exit(1 if any(r[2].startswith("ERROR") for r in res) else 0)
