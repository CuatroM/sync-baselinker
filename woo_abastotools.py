"""
Actualiza precio y stock de la web de Abasto Market (WooCommerce) con los datos de BaseLinker.

- Solo toca productos que YA están en la web, vinculados por SKU (con sufijo #FEMA). No crea ni borra.
- Precio web = costo con IVA + MARGEN (35 %). El costo FEMA de BaseLinker ya incluye IVA.
- REDONDEO=1: hacia arriba, a múltiplos de $500 (de $100 si el precio es menor a $20.000).
- Stock: solo «hay / no hay» (no se publica la cantidad).
- Si falta el costo o el SKU no está en BaseLinker, el producto no se modifica.

Variables: BL_TOKEN, WOO_KEY, WOO_SECRET (secrets) | WOO_URL | DRY_RUN=1 (por defecto) no escribe nada en la web.
"""
import math
import os
import time
from decimal import ROUND_HALF_UP, Decimal

import requests

import sync

BL_INVENTARIO = 61608        # INVENTARIO COMPLETO FEMA 2026 MATIAS
BL_GRUPO_PRECIO = "65271"    # GRUPO DE PRECIO COMPLETO FEMA 2026 MATIAS
BL_DEPOSITO = "bl_75994"     # ALMACEN COMPLETO FEMA 2026 MATIAS
SUFIJO = "#FEMA"

log = sync.log


def precio_web(costo_con_iva, margen, redondeo):
    p = Decimal(str(costo_con_iva)) * (1 + Decimal(str(margen)) / 100)
    if redondeo:
        paso = 100 if p < 20000 else 500
        return math.ceil(p / paso) * paso
    return int(p.quantize(Decimal(1), rounding=ROUND_HALF_UP))


class Woo:
    def __init__(self, url, clave, secreto):
        self.base = url.rstrip("/") + "/wp-json/wc/v3"
        self.s = requests.Session()
        self.s.auth = (clave, secreto)
        self.s.headers["User-Agent"] = "sync-baselinker"

    def pedir(self, metodo, ruta, **kw):
        for i in range(1, 5):
            r = self.s.request(metodo, self.base + ruta, timeout=90, **kw)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(5 * i)
                continue
            if r.status_code >= 400:
                raise SystemExit(f"WooCommerce {metodo} {ruta} -> {r.status_code}: {r.text[:300]}")
            return r
        raise SystemExit(f"WooCommerce {metodo} {ruta}: sin respuesta")

    def productos(self):
        out, pagina = [], 1
        while True:
            r = self.pedir("GET", "/products", params={"per_page": 100, "page": pagina, "orderby": "id", "order": "asc", "status": "any"})
            out += r.json()
            if pagina >= int(r.headers.get("X-WP-TotalPages") or 1):
                return out
            pagina += 1


def datos_bl(token, skus):
    """{SKU en mayúsculas: (costo, stock)} de los SKU pedidos."""
    bl = sync.BaseLinker(token)
    catalogo = bl.catalogo(BL_INVENTARIO)
    ids = [pid for pid, p in catalogo.items() if ((p.get("sku") if isinstance(p, dict) else p) or "").strip().upper() in skus]
    out = {}
    for k in range(0, len(ids), 100):
        d = bl.llamar("getInventoryProductsData", {"inventory_id": BL_INVENTARIO, "products": [int(x) for x in ids[k:k + 100]]})
        for p in (d.get("products") or {}).values():
            costo = float((p.get("prices") or {}).get(BL_GRUPO_PRECIO) or 0)
            stock = float((p.get("stock") or {}).get(BL_DEPOSITO) or 0)
            out[(p.get("sku") or "").strip().upper()] = (costo, stock)
    return out


def main():
    dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
    margen = float(os.environ.get("MARGEN") or 35)
    redondeo = (os.environ.get("REDONDEO") or "1").strip() == "1"
    faltan = [v for v in ("BL_TOKEN", "WOO_KEY", "WOO_SECRET", "WOO_URL") if not (os.environ.get(v) or "").strip()]
    if faltan:
        raise SystemExit("Faltan estos secrets o variables: " + ", ".join(faltan))
    woo = Woo(os.environ["WOO_URL"].strip(), os.environ["WOO_KEY"].strip(), os.environ["WOO_SECRET"].strip())
    web = [p for p in woo.productos() if (p.get("sku") or "").upper().endswith(SUFIJO)]
    log(f"Productos FEMA en la web: {len(web)}")
    bl = datos_bl(os.environ["BL_TOKEN"], {p["sku"].strip().upper() for p in web})

    cambios, omitidos = [], []
    log("SKU | precio exacto | precio redondeado | stock | producto")
    for p in web:
        costo, stock = bl.get(p["sku"].strip().upper(), (None, None))
        if not costo or costo <= 0:
            omitidos.append(p["sku"])
            log(f"{p['sku']} | OMITIDO: {'no está en BaseLinker' if costo is None else 'sin costo'} | {p['name']}")
            continue
        exacto, redondo = precio_web(costo, margen, False), precio_web(costo, margen, True)
        estado = "instock" if stock > 0 else "outofstock"
        log(f"{p['sku']} | {exacto} | {redondo} | {'sí' if stock > 0 else 'NO'} | {p['name']}")
        nuevo = str(redondo if redondeo else exacto)
        if p.get("regular_price") != nuevo or p.get("stock_status") != estado:
            cambios.append({"id": p["id"], "regular_price": nuevo, "stock_status": estado})
    log(f"A actualizar: {len(cambios)} | omitidos: {len(omitidos)} | margen {margen:g} % | redondeo {'sí' if redondeo else 'no'}")
    if dry:
        log("Simulación: no se escribió nada en la web.")
        return
    errores = 0
    for k in range(0, len(cambios), 50):
        for x in woo.pedir("POST", "/products/batch", json={"update": cambios[k:k + 50]}).json().get("update") or []:
            if x.get("error"):
                errores += 1
                log(f"ERROR producto {x.get('id')}: {x['error'].get('message')}")
    log(f"Listo: {len(cambios) - errores} actualizados, {errores} con error.")
    if errores:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
