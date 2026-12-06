"""Solo lectura: busca en las publicaciones propias de ML cada SKU (con y sin sufijo) y dice si ya está publicado."""
import csv
import json
import os

from ml.cliente import ML, log

ml = ML(os.environ.get("ML_CODIGO"))
suf = (os.environ.get("SUFIJO") or "#FEMA").strip()
skus = [s.strip() for s in (os.environ.get("SKUS") or "").replace("\n", ",").split(",") if s.strip()]
filas = []
for s in skus:
    base = s.split("#")[0]
    ids = []
    for q in dict.fromkeys([s if "#" in s else base + suf, base]):   # con sufijo propio (#EXTRAPOWER, #CARISIO...) se respeta
        r = ml.pedir("GET", f"/users/{ml.user_id}/items/search", params={"seller_sku": q})
        if r.status_code == 200:
            ids += [i for i in r.json().get("results") or [] if i not in ids]
    if not ids:
        filas.append([base, "", "NO PUBLICADO", "", ""])
        log(f"{base}: no publicado")
        continue
    for it in ml.publicaciones(ids, atributos="id,title,status,sub_status,price,available_quantity,sold_quantity,catalog_listing,last_updated,date_created,variations,attributes"):
        sku_ml = next((a.get("value_name") for a in it.get("attributes") or [] if a.get("id") == "SELLER_SKU"), "")
        filas.append([base, it["id"], it.get("status"), ",".join(it.get("sub_status") or []), it.get("title"), it.get("price"),
                      it.get("available_quantity"), it.get("sold_quantity"), sku_ml, it.get("catalog_listing"), it.get("last_updated"), it.get("date_created")])
        log(f"{base}: {it['id']} {it.get('status')} {it.get('sub_status')} | stock ML {it.get('available_quantity')} | vendidas {it.get('sold_quantity')} | "
            f"SKU {sku_ml} | catálogo {it.get('catalog_listing')} | actualizada {it.get('last_updated')} | {it.get('title')} | ${it.get('price')}")
    # últimas ventas de esas publicaciones
    for iid in ids:
        r = ml.pedir("GET", "/orders/search", params={"seller": ml.user_id, "item": iid, "sort": "date_desc", "limit": 5})
        if r.status_code == 200:
            for o in r.json().get("results") or []:
                q = sum(int(x.get("quantity") or 0) for x in o.get("order_items") or [])
                log(f"   venta {o.get('id')} | {iid} | {o.get('date_created')} | {q} u. | {o.get('status')}")
os.makedirs("salida", exist_ok=True)
with open("salida/buscar_sku.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["SKU", "MLA", "ESTADO", "SUB ESTADO", "TITULO", "PRECIO", "STOCK ML", "VENDIDAS", "SKU EN ML", "CATALOGO", "ULTIMA ACTUALIZACION", "CREADA"])
    w.writerows(filas)
log(f"Listo: {sum(1 for f in filas if f[1])} publicaciones encontradas para {len(skus)} SKU")
