"""Exporta SKU y nombre de los inventarios FEMA y EXTRAPOWER de Base (sin costos ni stock), para mejorar los títulos de la web."""
import csv
import os

import sync
import woo_catalogo as w

bl = sync.BaseLinker(os.environ["BL_TOKEN"])
os.makedirs("salida", exist_ok=True)
with open("salida/nombres.csv", "w", newline="", encoding="utf-8") as fh:
    c = csv.writer(fh, delimiter=";")
    c.writerow(["sku", "nombre"])
    for prov in ("FEMA", "EXTRAPOWER", "JOLDEN"):
        for _, sku, nombre in w.inventario_bl(bl, prov)[0].values():
            c.writerow([sku, nombre])
