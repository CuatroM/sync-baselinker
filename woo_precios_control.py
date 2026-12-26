"""Solo lectura: qué precios ya tiene la web y a qué grupo de Base corresponden. No imprime costos (repositorio público)."""
import collections
import os

from sync import BaseLinker, log
from woo_catalogo import INVENTARIOS, Woo, inventario_bl

bl, woo = BaseLinker(os.environ["BL_TOKEN"]), Woo()
grupos = {str(g["price_group_id"]): g["name"][:70] for g in bl.llamar("getInventoryPriceGroups", {}).get("price_groups") or []}
P = woo.todos("/products", "id,sku,regular_price,sale_price,price,stock_quantity,manage_stock,stock_status,date_modified,status")
log(f"productos {len(P)} estados {dict(collections.Counter(p['status'] for p in P))}")
con = collections.defaultdict(list)
for p in P:
    if p["price"] not in ("", None):
        con[(p["sku"] or "").rsplit("#", 1)[-1].upper()].append(p)
log(f"con precio: { {k: len(v) for k, v in con.items()} } | manejan stock: {sum(bool(p['manage_stock']) for p in P)} | {dict(collections.Counter(p['stock_status'] for p in P))}")
log(f"últimos cambios: {sorted((p['date_modified'] for p in P), reverse=True)[:3]}")
for prov, ps in con.items():
    if prov not in INVENTARIOS:
        log(f"{prov}: sin inventario"); continue
    cat, inv = inventario_bl(bl, prov)
    por = {cat[p["sku"].strip().upper()][0]: p for p in ps if p["sku"].strip().upper() in cat}
    ids, coin, ratio, st = list(por), collections.Counter(), collections.Counter(), collections.Counter()
    for n in range(0, len(ids), 100):
        for pid, d in (bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": [int(x) for x in ids[n:n + 100]]}).get("products") or {}).items():
            w, pr = por[str(pid)], {str(k): float(v or 0) for k, v in (d.get("prices") or {}).items()}
            v = float(w["regular_price"] or w["price"])
            coin[next((grupos.get(g, g) for g, x in pr.items() if x and abs(v - x) <= max(1, x * .002)), "ninguno")] += 1
            if pr.get("65271"):
                ratio[round(v / pr["65271"], 2)] += 1
            s = sum(float(x or 0) for x in (d.get("stock") or {}).values())
            st["igual" if w["stock_quantity"] is not None and s == w["stock_quantity"] else "distinto o sin manejar"] += 1
    log(f"{prov}: {len(ps)} con precio | coincide con: {dict(coin)} | precio web / costo: {ratio.most_common(6)} | stock vs Base: {dict(st)}")
    log("   ejemplos: " + ", ".join(p["sku"] for p in ps[:6]))
