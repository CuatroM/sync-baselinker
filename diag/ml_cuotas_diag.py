"""Diagnóstico: qué devuelve ML sobre el costo de las cuotas (3, 6, 9, 12). Solo lectura; no imprime costos propios."""
import json
import os
import sys
sys.path.insert(0, os.getcwd())
from ml.cliente import ML

ml = ML("")
uid = ml.user_id


def show(nombre, r, n=1500):
    try:
        t = json.dumps(r.json(), ensure_ascii=False)
    except Exception:
        t = r.text
    print(f"\n### {nombre} -> {r.status_code}\n{t[:n]}")


ids = ml.ids_publicaciones(status="active")[:200]
vistos = {}
for i in ids:
    it = ml.pedir("GET", f"/items/{i}", params={"attributes": "id,listing_type_id,category_id,price,tags,sale_terms"}).json()
    vistos.setdefault(it.get("listing_type_id"), it)
    if len(vistos) >= 2:
        break
for lt, it in vistos.items():
    iid = it["id"]
    print(f"\n======== {iid} tipo {lt} | tags {it.get('tags')} | sale_terms {[ (s.get('id'), s.get('value_name')) for s in it.get('sale_terms') or []]}")
    for tipo in ("gold_special", "gold_pro"):
        r = ml.pedir("GET", "/sites/MLA/listing_prices", params={"price": it["price"], "category_id": it["category_id"], "listing_type_id": tipo})
        show(f"listing_prices {tipo}", r, 2500)
    for q in ("3", "6", "9", "12"):
        r = ml.pedir("GET", "/sites/MLA/listing_prices", params={"price": it["price"], "category_id": it["category_id"], "listing_type_id": lt, "installments": q})
        show(f"listing_prices installments={q}", r, 600)
    show("seller-promotions/items", ml.pedir("GET", f"/seller-promotions/items/{iid}", params={"app_version": "v2"}), 1500)
    show("items/{id}/prices", ml.pedir("GET", f"/items/{iid}/prices"), 800)
show("seller-promotions/users", ml.pedir("GET", f"/seller-promotions/users/{uid}", params={"app_version": "v2"}), 3000)
show("users/installments", ml.pedir("GET", f"/users/{uid}/installments"), 800)
show("sites/MLA/installments", ml.pedir("GET", "/sites/MLA/installments"), 800)
show("users/{uid}/financing_options", ml.pedir("GET", f"/users/{uid}/financing_options"), 800)
