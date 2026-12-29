"""
Pestaña «Costos ML» de la planilla de promociones: una fila por publicación de ML (activas y pausadas) con
MLA, SKU, título, costo sin IVA (BaseLinker), IVA, precio publicado, stock, costo de envío que paga el vendedor,
% de comisión, % de financiación (cuotas), costo fijo y estado.
Solo lee: no cambia nada en ML ni en BaseLinker. Escribe solo las columnas A a L (las tuyas, a la derecha, se conservan), ordenadas por MLA. Se escribe en Google (acceso restringido), no en el repositorio.
Costo sin IVA: FEMA en BaseLinker trae IVA (se le saca); el resto ya está sin IVA.
"""
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor

import yaml

import sync
from ml.cliente import ML, log, sku_de
from promos_sheet import Hoja

cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
ml = ML(os.environ.get("ML_CODIGO"))

# ---------------- costos de BaseLinker (igual que la planilla)
costo, pid_bl, iva = {}, {}, {}   # pid_bl: sku -> (inventario, product_id) para leer el IVA
bl = None
if os.path.exists("datos/delfabro_fichas.json"):
    for f in json.load(open("datos/delfabro_fichas.json", encoding="utf-8")):
        if float(f.get("precio_lista") or 0) > 0:
            costo[sync.normalizar_codigo(f["sku"] + "#DELFABRO")] = float(f["precio_lista"])
        if f.get("iva") not in (None, ""):
            iva[sync.normalizar_codigo(f["sku"] + "#DELFABRO")] = float(str(f["iva"]).replace(",", ".").rstrip("%"))
try:
    bl = sync.BaseLinker(os.environ["BL_TOKEN"])
    for sec in ("baselinker", "extrapower", "jya", "delfabro", "torreon", "adv3", "carisio", "jolden"):
        b = cfg.get(sec)
        if not b or not b.get("inventory_id"):
            continue
        _grupo = sync.grupo_precio(bl, b)
        for k, p in bl.catalogo(int(b["inventory_id"])).items():
            v = float((p.get("prices") or {}).get(_grupo) or 0)
            if v > 0:
                costo[sync.normalizar_codigo(p.get("sku"))] = v
            if p.get("sku"):
                pid_bl[sync.normalizar_codigo(p["sku"])] = (int(b["inventory_id"]), int(k))
except Exception as e:  # sin costos igual se arma el Excel
    log(f"AVISO: no se pudieron leer los costos de BaseLinker ({e})")
log(f"Costos cargados: {len(costo)}")


def _clave(sku, dic):
    if not sku:
        return None
    s = sync.normalizar_codigo(sku)
    base = s.split("#")[0]
    if s in dic:
        return s
    return next((base + x for x in ("#FEMA", "#EXTRAPOWER", "#JYA", "#DELFABRO", "#CALLONE") if base + x in dic),
                base if base in dic else None)


def costo_de(sku):
    k = _clave(sku, costo)
    return costo[k] if k else None


def iva_de(skus):
    """% de IVA de BaseLinker (tax_rate) para esos SKUs; Delfabro sale de la ficha."""
    falta = {}
    for s in skus:
        k = _clave(s, pid_bl)
        if k and k not in iva:
            falta.setdefault(pid_bl[k][0], {})[pid_bl[k][1]] = k
    for inv, ids in falta.items():
        lista = list(ids)
        for i in range(0, len(lista), 500):
            try:
                d = bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": lista[i:i + 500]})
            except Exception as e:
                log(f"AVISO: no se pudo leer el IVA de BaseLinker ({e})")
                return
            for k, p in (d.get("products") or {}).items():
                t = p.get("tax_rate")
                if t not in (None, "", -1):
                    iva[ids[int(k)]] = float(t)
    log(f"IVA leído de BaseLinker: {sum(len(v) for v in falta.values())} productos")


def iva_sku(sku):
    k = _clave(sku, iva)
    return iva[k] if k else None




ids = []
for est in ("active", "paused"):
    ids += ml.ids_publicaciones(status=est)
log(f"Publicaciones activas y pausadas: {len(ids)}")
ATR = "id,title,status,price,available_quantity,seller_custom_field,attributes,category_id,listing_type_id,shipping"


def fila(iid):
    r = ml.pedir("GET", f"/items/{iid}", params={"attributes": ATR})
    if r.status_code != 200:
        return [iid, "", "", None, None, None, None, None, None, None, None, "no se pudo leer"]
    it = r.json()
    precio = float(it.get("price") or 0)
    com = fin = fijo = None
    lp = ml.pedir("GET", "/sites/MLA/listing_prices", params={"price": precio, "category_id": it.get("category_id"),
                                                             "listing_type_id": it.get("listing_type_id")})
    if lp.status_code == 200:
        d = lp.json()
        d = d[0] if isinstance(d, list) and d else d
        det = (d or {}).get("sale_fee_details") or {}
        com = det.get("meli_percentage_fee", det.get("percentage_fee"))
        fin = det.get("financing_add_on_fee") or 0
        fijo = det.get("fixed_fee") or 0
    sh = it.get("shipping") or {}
    env = 0
    if sh.get("free_shipping"):
        e = ml.pedir("GET", f"/users/{ml.user_id}/shipping_options/free", params={"item_id": iid})
        try:
            env = float(e.json()["coverage"]["all_country"]["list_cost"]) if e.status_code == 200 else None
        except Exception:
            env = None
    elif sh.get("mode") != "me2":
        env = "A acordar"
    return [iid, sku_de(it) or "", it.get("title"), None, None, precio, it.get("available_quantity"), env, com, fin, fijo, it.get("status")]


with ThreadPoolExecutor(5) as ex:
    filas = []
    for k, f in enumerate(ex.map(fila, ids), 1):
        filas.append(f)
        if k % 1000 == 0:
            log(f"   {k}/{len(ids)} ...")
iva_de([f[1] for f in filas if f[1]])
enc = ["MLA", "SKU", "TÍTULO", "COSTO PRODUCTO S/IVA", "IVA DEL PRODUCTO", "PRECIO PUBLICADO ML", "STOCK",
       "COSTO DE ENVÍO ML", "ML % COMISIÓN", "ML % FINANCIACIÓN", "COSTO FIJO", "ESTADO"]
salida, sin = [enc], 0
filas.sort(key=lambda f: f[0])   # siempre en el mismo orden (por MLA): tus columnas con fórmulas quedan en su fila
for f in filas:
    sku = f[1]
    cb = costo_de(sku) if sku else None
    iv = iva_sku(sku) if sku else None
    _k = _clave(sku, costo) if sku else None
    if cb is not None and _k and _k.endswith("#FEMA"):   # FEMA: el costo de BaseLinker incluye IVA
        cb = round(cb / (1 + (iv if iv is not None else 21) / 100), 2)
    sin += cb is None
    f[3], f[4] = cb, (iv / 100 if iv is not None else None)
    f[8] = f[8] / 100 if isinstance(f[8], (int, float)) else f[8]
    f[9] = f[9] / 100 if isinstance(f[9], (int, float)) else f[9]
    salida.append(["" if v is None else v for v in f])
h = Hoja(cfg["planilla_ml"]["sheet_id"])
TAB = "Costos ML"
sid, _ = h.asegurar(TAB, len(salida) + 10, len(enc))
# se escriben solo las columnas A a L: lo que agregues a la derecha (fórmulas, precio nuevo) no se borra
ult = chr(ord("A") + len(enc) - 1)
h.gs.post(f"{h.url}/values/'{TAB}'!A:{ult}:clear").raise_for_status()
for i in range(0, len(salida), 5000):
    r = h.gs.put(f"{h.url}/values/'{TAB}'!A{i + 1}", params={"valueInputOption": "RAW"}, json={"values": salida[i:i + 5000]})
    if r.status_code != 200:
        raise RuntimeError(f"Google Sheets {r.status_code}: {r.text[:300]}")
try:   # formato: porcentajes en IVA, comisión y financiación; números en pesos
    def fmt(c0, c1, tipo, patron):
        return {"repeatCell": {"range": {"sheetId": sid, "startRowIndex": 1, "startColumnIndex": c0, "endColumnIndex": c1},
                               "cell": {"userEnteredFormat": {"numberFormat": {"type": tipo, "pattern": patron}}},
                               "fields": "userEnteredFormat.numberFormat"}}
    h.lote([fmt(3, 4, "NUMBER", "#,##0.00"), fmt(4, 5, "PERCENT", "0.0%"), fmt(5, 6, "NUMBER", "#,##0.00"),
            fmt(7, 8, "NUMBER", "#,##0.00"), fmt(8, 10, "PERCENT", "0.00%"), fmt(10, 11, "NUMBER", "#,##0.00"),
            {"updateSheetProperties": {"properties": {"sheetId": sid, "gridProperties": {"frozenRowCount": 1}},
                                       "fields": "gridProperties.frozenRowCount"}}])
except Exception as e:
    log(f"(no pude dar formato a la pestaña: {e})")
log(f"Pestaña «{TAB}» escrita: {len(filas)} publicaciones | sin costo en BaseLinker {sin}")
