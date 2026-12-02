"""
CARISIO: sincroniza el STOCK de BaseLinker con la web de CARISIO (Tiendanube). El precio NO se toca (sale de la lista PDF).

Stock (regla del usuario): cantidad que muestra la web − 2 (las últimas 2 unidades de CARISIO no se venden).
  - packs (bolsas o cajas de N unidades): primero se pasa la cantidad de la web a packs (unidades ÷ N) y después − 2
  - 2 o menos, "sin stock", o el producto ya no está en la web -> 0 (Mercado Libre la pausa sola)
Inventario: config.yaml sección carisio (inventory_id). Productos: datos/carisio_fichas.json (web + variante + divisor).
Si falla más del 10 % de las páginas no escribe nada. DRY_RUN=1: solo informa.
"""
import csv
import json
import os
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import yaml

from carisio_web import leer
from sync import LOTE, BaseLinker, log, normalizar_codigo

BASE = Path(__file__).parent
dry = (os.environ.get("DRY_RUN") or "0").strip() == "1"
RESERVA, MAX_FALLAS, SUFIJO = 2, 0.10, "#CARISIO"

cfg = yaml.safe_load(open(BASE / "config.yaml", encoding="utf-8"))
b = cfg.get("carisio") or {}
fichas = [f for f in json.load(open(BASE / "datos/carisio_fichas.json", encoding="utf-8")) if f.get("web")]
log(f"{len(fichas)} productos CARISIO | {'SIMULACIÓN' if dry else 'REAL'}")

paginas = {}
for url in dict.fromkeys(f["web"] for f in fichas):
    paginas[url] = leer(url)
    time.sleep(0.6)
fallas = [u for u, v in paginas.items() if v.get("error") and v["error"] != "no existe"]
log(f"Web: {len(paginas)} páginas leídas, {len(fallas)} con error")
if len(fallas) > MAX_FALLAS * len(paginas):
    log("Demasiadas páginas con error (¿web caída o bloqueada?): no se cambia nada.")
    sys.exit(1)


def stock_web(f):
    """(stock para BaseLinker, motivo) o None si la página no se pudo leer."""
    w = paginas[f["web"]]
    if f["web"] in fallas:
        return None
    if w.get("error") == "no existe":
        return 0, "ya no está en la web"
    vs = w.get("variantes") or []
    v = next((x for x in vs if f.get("var_nombre") and (x.get("nombre") or "").strip() == f["var_nombre"]), None)
    if v is None and not f.get("var_nombre"):
        v = vs[0] if vs else None
    if v is None:
        return 0, "la medida ya no está en la web"
    if not v.get("disponible") or not v.get("stock"):
        return 0, "sin stock en la web"
    packs = int(v["stock"]) // int(f.get("divisor") or 1)
    n = max(0, packs - RESERVA)
    return n, f"web {v['stock']}" + (f" u. = {packs} packs" if int(f.get("divisor") or 1) > 1 else "") + f" − {RESERVA}"


bl = BaseLinker(os.environ["BL_TOKEN"])
inv = int(b["inventory_id"])
catalogo = bl.catalogo(inv)
depositos = Counter(d for p in catalogo.values() for d in (p.get("stock") or {}))
deposito = str(b.get("warehouse_id") or (depositos.most_common(1)[0][0] if depositos else ""))
log(f"{len(catalogo)} productos en BaseLinker | depósito: {deposito}")
indice = {normalizar_codigo(p.get("sku"))[: -len(SUFIJO)]: (pid, p) for pid, p in catalogo.items()
          if normalizar_codigo(p.get("sku")).endswith(SUFIJO)}

c_stock, reporte, sin_vincular, cuenta = {}, [], [], Counter()
for f in fichas:
    r = stock_web(f)
    if r is None:
        cuenta["página con error"] += 1
        continue
    n, motivo = r
    cuenta["con stock" if n > 0 else "en 0"] += 1
    cod = normalizar_codigo(f["sku"])
    if cod not in indice:
        sin_vincular.append(f["sku"])
        continue
    pid, p = indice[cod]
    st = int((p.get("stock") or {}).get(deposito) or 0)
    if st != n:
        c_stock[pid] = {deposito: n}
        reporte.append([f["sku"] + SUFIJO, pid, "stock", st, n, motivo])
log(f"Web: {dict(cuenta)} | cambios de stock: {len(c_stock)} | no están en BaseLinker: {len(sin_vincular)}")
for r in reporte[:80]:
    log(f"  {r[0]} stock: {r[3]} -> {r[4]} ({r[5]})")

advertencias = []
if not dry:
    ids = list(c_stock)
    for i in range(0, len(ids), LOTE):
        r = bl.llamar("updateInventoryProductsStock", {"inventory_id": inv, "products": {pid: c_stock[pid] for pid in ids[i:i + LOTE]}})
        log(f"updateInventoryProductsStock: {r.get('counter', 0)} actualizados")
        advertencias += [[pid, e] for pid, e in (r.get("warnings") or {}).items()]
else:
    log("SIMULACIÓN: no se escribió nada en BaseLinker")

carpeta = BASE / "reportes"
carpeta.mkdir(exist_ok=True)
sello = datetime.now().strftime("%Y%m%d-%H%M")
with open(carpeta / f"carisio-cambios-{sello}.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["sku", "product_id", "campo", "antes", "ahora", "motivo", "(simulado)" if dry else ""])
    w.writerows(reporte)
with open(carpeta / f"carisio-sin-vincular-{sello}.csv", "w", newline="", encoding="utf-8-sig") as fh:
    csv.writer(fh, delimiter=";").writerows([["sku", "motivo"]] + [[s, "no está en BaseLinker"] for s in sorted(sin_vincular)]
                                            + [[u, paginas[u].get("error")] for u in fallas])
if advertencias:
    with open(carpeta / f"carisio-advertencias-{sello}.csv", "w", newline="", encoding="utf-8-sig") as fh:
        csv.writer(fh, delimiter=";").writerows([["product_id", "mensaje"]] + advertencias)
log("Listo.")
