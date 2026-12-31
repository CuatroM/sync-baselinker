"""Diagnóstico: ¿ML informa qué plan de cuotas tiene cada publicación? Solo lectura."""
import json
import os
import sys
sys.path.insert(0, os.getcwd())
from ml.cliente import ML

ml = ML("")
uid = ml.user_id


def show(nombre, r, n=1200):
    try:
        t = json.dumps(r.json(), ensure_ascii=False)
    except Exception:
        t = r.text
    print(f"\n### {nombre} -> {r.status_code}\n{t[:n]}")


ids = ml.ids_publicaciones(status="active")[:400]
prem = None
for i in ids:
    it = ml.pedir("GET", f"/items/{i}", params={"attributes": "id,listing_type_id"}).json()
    if it.get("listing_type_id") == "gold_pro":
        prem = i; break
cla = ids[0]
for iid in [x for x in (prem, cla) if x]:
    r = ml.pedir("GET", f"/items/{iid}", params={"include_attributes": "all"})
    j = r.json()
    print(f"\n======== {iid} {j.get('listing_type_id')} claves: {sorted(j.keys())}")
    for k in ("installments", "sale_terms", "tags", "differential_pricing", "deal_ids", "channels", "catalog_listing"):
        print(f"  {k}: {json.dumps(j.get(k), ensure_ascii=False)[:400]}")
    for path in (f"/items/{iid}/installments", f"/items/{iid}/payment_methods", f"/items/{iid}/financing",
                 f"/items/{iid}/sale_price", f"/items/{iid}/sale_price?context=channel_marketplace"):
        show(path, ml.pedir("GET", path), 700)
    show("search por item", ml.pedir("GET", "/sites/MLA/search", params={"seller_id": uid, "q": iid}), 900)
r = ml.pedir("GET", "/sites/MLA/search", params={"seller_id": uid, "limit": 3})
show("search seller", r, 300)
try:
    for x in r.json().get("results", [])[:3]:
        print("  ", x.get("id"), x.get("listing_type_id"), "installments:", x.get("installments"))
except Exception as e:
    print(e)
show("users/{uid}/installments_campaigns", ml.pedir("GET", f"/users/{uid}/installments_campaigns"), 500)
show("seller-promotions candidates pcj", ml.pedir("GET", f"/seller-promotions/users/{uid}", params={"app_version": "v2", "promotion_type": "PRE_NEGOTIATED"}), 500)
