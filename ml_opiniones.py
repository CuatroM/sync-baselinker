"""Solo lectura: opiniones reales que dejaron los compradores en las publicaciones con ventas. Sin nombres ni datos del comprador."""
import json
import os

from ml.cliente import ML, log, sku_de

ml = ML(os.environ.get("ML_CODIGO"))
ids = []
for est in ("active", "paused"):
    ids += ml.ids_publicaciones(status=est)
log(f"{len(ids)} publicaciones")
items = {}
for it in ml.publicaciones(list(dict.fromkeys(ids)), atributos="id,title,sold_quantity,attributes,seller_custom_field,catalog_listing"):
    if it.get("sold_quantity"):
        items[it["id"]] = it
log(f"{len(items)} con ventas")
out = []
for k, it in items.items():
    r = ml.pedir("GET", f"/reviews/item/{k}", params={"limit": 50})
    if r.status_code != 200:
        continue
    d = r.json()
    for o in d.get("reviews") or []:
        out.append({"item": k, "de": (o.get("reviewable_object") or {}).get("id"), "catalogo": bool(it.get("catalog_listing")), "sku": sku_de(it), "producto": it.get("title"),
                    "estrellas": o.get("rate"), "titulo": o.get("title"), "texto": o.get("content"), "fecha": (o.get("date_created") or "")[:10], "promedio": d.get("rating_average")})
rep = ml.get(f"/users/{ml.user_id}").get("seller_reputation") or {}
os.makedirs("salida", exist_ok=True)
json.dump({"reputacion": {"nivel": rep.get("level_id"), "medalla": rep.get("power_seller_status"), "ventas": (rep.get("transactions") or {}).get("completed")}, "opiniones": out},
          open("salida/opiniones.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log(f"{len(out)} opiniones, {sum(1 for o in out if o['texto'])} con texto")
