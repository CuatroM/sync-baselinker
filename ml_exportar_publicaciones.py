"""Exporta (solo lectura) todas las publicaciones de la cuenta autorizada: SKU, título, precio, stock, estado, etc."""
import csv
import os

from ml.cliente import ML, log, sku_de

ml = ML(os.environ.get("ML_CODIGO"))
yo = ml.get("/users/me")
log(f"Cuenta: {yo.get('nickname')} (id {yo.get('id')})")
ATR = ("id,title,status,price,available_quantity,sold_quantity,category_id,listing_type_id,"
       "permalink,seller_custom_field,attributes,shipping,catalog_listing,date_created")
filas = []
for estado in ("active", "paused", "under_review", "inactive", "closed"):
    ids = ml.ids_publicaciones(status=estado)
    log(f"{estado}: {len(ids)} publicaciones")
    for it in ml.publicaciones(ids, atributos=ATR):
        filas.append([it["id"], sku_de(it), it.get("title"), it.get("status"), it.get("price"),
                      it.get("available_quantity"), it.get("sold_quantity"), it.get("category_id"),
                      it.get("listing_type_id"), (it.get("shipping") or {}).get("mode"),
                      "si" if it.get("catalog_listing") else "no", it.get("date_created"),
                      it.get("permalink")])
os.makedirs("salida", exist_ok=True)
nombre = f"salida/publicaciones-{yo.get('nickname', 'ml')}.csv"
with open(nombre, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["item_id", "sku", "titulo", "estado", "precio", "stock", "vendidos", "categoria",
                "tipo_publicacion", "envio", "catalogo", "creada", "link"])
    w.writerows(filas)
log(f"Total exportado: {len(filas)} -> {nombre}")
