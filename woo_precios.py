"""Control previo de precios web (solo lectura): cruza los productos de Abasto Market con BaseLinker por SKU
y cuenta cuáles tienen precio, IVA y stock. No muestra costos: el repositorio es público."""
import collections

from sync import BaseLinker, log
from woo_catalogo import INVENTARIOS, Woo, inventario_bl
import os

CON_IVA = {"FEMA", "TORREON"}      # el precio de Base ya incluye IVA; al resto se le suma
bl, woo = BaseLinker(os.environ["BL_TOKEN"]), Woo()
grupos = {str(g["price_group_id"]): g["name"] for g in bl.llamar("getInventoryPriceGroups", {}).get("price_groups") or []}
invs = {int(i["inventory_id"]): i for i in bl.llamar("getInventories", {}).get("inventories") or []}
log(f"Grupos de precio: {grupos}")
web = collections.defaultdict(set)
for p in woo.todos("/products", "id,sku", status="publish"):
    s = (p["sku"] or "").strip().upper()
    web[s.rsplit("#", 1)[-1] if "#" in s else "?"].add(s)
log("Web: " + str({k: len(v) for k, v in web.items()}))
for prov in INVENTARIOS:
    cat, inv = inventario_bl(bl, prov)
    if not inv:
        continue
    i = invs[inv]
    g = "65271" if prov in ("FEMA", "EXTRAPOWER", "JYA") else str(i.get("default_price_group"))
    en = [k for k in web.get(prov, ()) if k in cat]
    iva, sin, malos, stock = collections.Counter(), [], [], 0
    ids = [cat[k][0] for k in en]
    for n in range(0, len(ids), 100):
        d = bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": [int(x) for x in ids[n:n + 100]]})
        for p in (d.get("products") or {}).values():
            t = p.get("tax_rate")
            iva[str(t)] += 1
            if not float((p.get("prices") or {}).get(g) or 0) > 0:
                sin.append(p.get("sku"))
            elif prov not in CON_IVA and str(t) not in ("21", "10.5", "21.0"):
                malos.append(p.get("sku"))
            stock += sum(float(x or 0) for x in (p.get("stock") or {}).values()) > 0
    log(f"{prov} inv {inv} | grupos {[grupos.get(str(x), x) for x in i.get('price_groups') or []]} usa {grupos.get(g, g)} | depósitos {i.get('warehouses')} | en web {len(web.get(prov, ()))}, vinculables {len(en)}, "
        f"no están en Base {len(web.get(prov, ())) - len(en)} | IVA {dict(iva)} | sin precio {len(sin)} {sin[:5]} | IVA a revisar {len(malos)} {malos[:5]} | con stock {stock}")
