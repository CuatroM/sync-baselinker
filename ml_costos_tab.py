"""
Pestaña «Costos ML» de la planilla de promociones: una fila por publicación de ML (activas y pausadas) con
MLA, SKU, título, costo sin IVA (BaseLinker), IVA, precio publicado, stock, costo de envío que paga el vendedor,
% de comisión, % de financiación (cuotas), costo fijo y estado.
Solo lee: no cambia nada en ML ni en BaseLinker. Escribe solo las columnas A a L (las tuyas, a la derecha, se conservan), ordenadas por MLA. Se escribe en Google (acceso restringido), no en el repositorio.
Costo sin IVA: FEMA en BaseLinker trae IVA (se le saca); el resto ya está sin IVA.
"""
import json
import sys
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
stock_bl = {}   # stock de BaseLinker por SKU (suma de depósitos)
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
                st = p.get("stock") or {}
                stock_bl[sync.normalizar_codigo(p["sku"])] = int(sum(float(x or 0) for x in st.values())) if isinstance(st, dict) else int(float(st or 0))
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
ATR = "id,title,status,price,available_quantity,seller_custom_field,attributes,category_id,listing_type_id,shipping,sale_terms,tags"
# % que cobra ML por plan de cuotas sin interés (panel de ML). Premium sin plan elegido = 6 cuotas; Clásica sin plan = 0.
TASAS_CUOTAS = {int(k): float(v) for k, v in ((cfg.get("planilla_ml") or {}).get("cuotas") or
                {3: 8.5, 6: 12.9, 9: 17.3, 12: 20.8}).items()}


def plan_cuotas(it):
    """Cantidad de cuotas del plan activado en la publicación (INSTALLMENTS_CAMPAIGN = 3x_campaign, 12x_campaign...)."""
    import re
    for s in it.get("sale_terms") or []:
        if s.get("id") == "INSTALLMENTS_CAMPAIGN":
            m = re.match(r"(\d+)x", str(s.get("value_name") or s.get("value_id") or ""))
            if m:
                return int(m.group(1))
    for t in it.get("tags") or []:
        m = re.match(r"(\d+)x_campaign$", t)
        if m:
            return int(m.group(1))
    return None


def fila(iid):
    r = ml.pedir("GET", f"/items/{iid}", params={"attributes": ATR})
    if r.status_code != 200:
        return [iid, "", "", None, None, None, None, None, None, None, None, "no se pudo leer", None]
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
    n_cuotas = plan_cuotas(it)
    if n_cuotas in TASAS_CUOTAS:
        fin = TASAS_CUOTAS[n_cuotas]
    elif it.get("listing_type_id") == "gold_pro" and fin is not None:
        fin = fin or TASAS_CUOTAS.get(6, fin)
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
    return [iid, sku_de(it) or "", it.get("title"), None, None, precio, it.get("available_quantity"), env, com, fin, fijo, it.get("status"), it.get("listing_type_id")]


with ThreadPoolExecutor(5) as ex:
    filas = []
    for k, f in enumerate(ex.map(fila, ids), 1):
        filas.append(f)
        if k % 1000 == 0:
            log(f"   {k}/{len(ids)} ...")
iva_de([f[1] for f in filas if f[1]])
# ---------------- escritura respetando tu planilla
# Columnas que escribe el proceso (se ubican por el título del encabezado). NO se tocan: tu % de renta (F),
# el precio a publicar con fórmula (G) ni tus columnas N en adelante. Faltantes van en 0.
import unicodedata


def _n(t):
    return "".join(c for c in unicodedata.normalize("NFD", str(t).upper()) if unicodedata.category(c) != "Mn")


CAMPOS = [  # (clave, texto que debe tener el encabezado, sin acentos). Solo se escriben columnas cuyo título coincide:
    # si un título no coincide con ninguno, esa columna NO se toca (nunca se adivina por posición).
    ("mla", "MLA"), ("sku", "SKU"), ("titulo", "TITULO"), ("tipo", "TIPO PUBLICACION"),
    ("costo_civa", "COSTO PRODUCTO C/IVA"), ("costo", "COSTO PRODUCTO S/IVA"), ("iva", "IVA DEL PRODUCTO"),
    ("stock", "STOCK"), ("envio", "ENVIO"), ("comision", "COMISION"), ("financiacion", "FINANCIACION"),
    ("fijo", "COSTO FIJO"), ("estado", "ESTADO")]
ENC_NUEVA = ["MLA", "SKU", "TÍTULO", "COSTO PRODUCTO S/IVA", "IVA DEL PRODUCTO", "MI RENTA %", "PRECIO A PUBLICAR ML",
             "STOCK", "COSTO DE ENVÍO ML", "ML % COMISIÓN", "ML % FINANCIACIÓN", "COSTO FIJO", "ESTADO"]
h = Hoja(cfg["planilla_ml"]["sheet_id"])
TAB = "Costos ML"
actual = h.leer(f"'{TAB}'")
if not actual:
    actual = [ENC_NUEVA]
    h.asegurar(TAB, len(filas) + 10, len(ENC_NUEVA))
enc = actual[0]
# Columnas FIJAS según tu planilla (A a M). F (renta), G (precio, fórmula) y de la N en adelante no se tocan.
# A MLA ID | B SKU | C TITULO | D COSTO PRODUCTO S/IVA | E IVA PRODUCTO | F MI % RENTA (no se toca) |
# G PRECIO A PUBLICAR ML (fórmula, no se toca) | H STOCK | I $ ENVIO ML | J % COMISION ML | K % FINANCIACION |
# L costo fijo | M ESTADO
pos = {"mla": 0, "sku": 1, "titulo": 2, "costo": 3, "iva": 4, "stock": 7, "envio": 8,
       "comision": 9, "financiacion": 10, "fijo": 11, "estado": 12}
# control de seguridad: si A no es el MLA o B no es el SKU, la planilla cambió de orden y no se escribe nada
if "MLA" not in _n(enc[0] if enc else "") or "SKU" not in _n(enc[1] if len(enc) > 1 else ""):
    sys.exit("La pestaña cambió de orden (A debe ser MLA y B SKU): no se escribió nada")
# El MLA (A) y el SKU (B) de las filas que ya están en la planilla NO se tocan: el SKU de la planilla es el que
# se usa para buscar en BaseLinker el costo, el IVA y el stock. Solo las publicaciones nuevas llevan el SKU de ML.
_im0 = pos.get("mla", 0)
_is0 = pos.get("sku", 1)
sku_hoja = {}
for _r in actual[1:]:
    if len(_r) > _im0 and str(_r[_im0]).startswith("MLA"):
        sku_hoja[_r[_im0]] = str(_r[_is0]).strip() if len(_r) > _is0 else ""
iva_de([v for v in sku_hoja.values() if v])
datos = {}
for f in filas:
    sku = sku_hoja.get(f[0], f[1])
    cb = costo_de(sku) if sku else None
    iv = iva_sku(sku) if sku else None
    _k = _clave(sku, costo) if sku else None
    if cb is not None and _k and _k.endswith("#FEMA"):   # FEMA: el costo de BaseLinker incluye IVA
        cb = round(cb / (1 + (iv if iv is not None else 21) / 100), 2)
    env = f[7]
    # E = costo de BaseLinker (sin IVA, en todos los proveedores) + IVA del producto
    cciva = cb * (1 + (iv or 0) / 100) if (sku and cb is not None) else None
    datos[f[0]] = {"mla": f[0], "sku": sku, "titulo": f[2], "costo": cb if cb is not None else 0,
                   "costo_civa": round(cciva, 2) if cciva is not None else 0,
                   "tipo": {"gold_special": "Clásica", "gold_pro": "Premium", "free": "Gratuita"}.get(f[12], f[12] or ""),
                   "iva": (iv / 100) if iv is not None else 0, "stock": stock_bl.get(_clave(sku, stock_bl), 0) if sku else 0,
                   "envio": env if isinstance(env, (int, float)) else 0,
                   "comision": (f[8] / 100) if isinstance(f[8], (int, float)) else 0,
                   "financiacion": (f[9] / 100) if isinstance(f[9], (int, float)) else 0,
                   "fijo": f[10] if isinstance(f[10], (int, float)) else 0,
                   "estado": {"active": "activa", "paused": "pausada"}.get(f[11], f[11] or "")}
if os.environ.get("PRECIOS_FILE"):   # deja el precio actual de cada publicación para el paso de sincronizar precio
    json.dump({f[0]: f[5] for f in filas if isinstance(f[5], (int, float))}, open(os.environ["PRECIOS_FILE"], "w"))
im = pos.get("mla", 0)
filas_hoja = [r[im] if len(r) > im else "" for r in actual[1:]]
existentes = {m: k for k, m in enumerate(filas_hoja) if m}
nuevas = sorted(m for m in datos if m not in existentes)
total = len(filas_hoja) + len(nuevas)
cols = {c: [] for c in pos}
no_esta = 0
for idx, m in enumerate(filas_hoja + nuevas):
    d = datos.get(m)
    es_nueva = idx >= len(filas_hoja)
    for c in pos:
        if c in ("mla", "sku") and not es_nueva:
            cols[c].append(None)   # MLA y SKU de filas existentes: no se tocan
        elif d:
            cols[c].append(d[c])
        elif c == "estado" and m:
            cols[c].append("no está en ML (finalizada)"); no_esta += 1 if c == "estado" else 0
        else:
            cols[c].append(None)   # fila sin MLA o finalizada: se deja como está
sid, _ = h.asegurar(TAB, total + 10, max(len(enc), 13))
if len(actual) == 1 and actual[0] is ENC_NUEVA:
    h.gs.put(f"{h.url}/values/'{TAB}'!A1", params={"valueInputOption": "RAW"}, json={"values": [ENC_NUEVA]}).raise_for_status()


def letra(j):
    s_ = ""
    j += 1
    while j:
        j, r_ = divmod(j - 1, 26)
        s_ = chr(65 + r_) + s_
    return s_


data = []
for c, j in pos.items():
    vals = cols[c]
    # se escribe por tramos contiguos para no pisar celdas que deben quedar como están (None)
    k = 0
    while k < len(vals):
        if vals[k] is None:
            k += 1; continue
        ini = k
        while k < len(vals) and vals[k] is not None:
            k += 1
        data.append({"range": f"'{TAB}'!{letra(j)}{ini + 2}:{letra(j)}{k + 1}", "values": [[x] for x in vals[ini:k]]})
for b in range(0, len(data), 200):
    r = h.gs.post(f"{h.url}/values:batchUpdate", json={"valueInputOption": "RAW", "data": data[b:b + 200]})
    if r.status_code != 200:
        raise RuntimeError(f"Google Sheets {r.status_code}: {r.text[:300]}")
# publicaciones nuevas: al final, con la fórmula de G (y el formato de A:M) copiados de la última fila existente
if nuevas and len(filas_hoja) >= 1:
    ult_fila = len(filas_hoja)   # índice 0-based de la última fila con datos (fila 1 = encabezado)
    h.lote([{"copyPaste": {"source": {"sheetId": sid, "startRowIndex": ult_fila, "endRowIndex": ult_fila + 1, "startColumnIndex": 0, "endColumnIndex": 13},
                           "destination": {"sheetId": sid, "startRowIndex": ult_fila + 1, "endRowIndex": ult_fila + 1 + len(nuevas), "startColumnIndex": 0, "endColumnIndex": 13},
                           "pasteType": "PASTE_FORMAT"}},
            {"copyPaste": {"source": {"sheetId": sid, "startRowIndex": ult_fila, "endRowIndex": ult_fila + 1, "startColumnIndex": 6, "endColumnIndex": 7},
                           "destination": {"sheetId": sid, "startRowIndex": ult_fila + 1, "endRowIndex": ult_fila + 1 + len(nuevas), "startColumnIndex": 6, "endColumnIndex": 7},
                           "pasteType": "PASTE_FORMULA"}}])
sin = sum(1 for m in datos if datos[m]["costo"] == 0)
log(f"Pestaña «{TAB}»: {len(existentes)} filas actualizadas | {len(nuevas)} publicaciones nuevas agregadas al final | "
    f"{no_esta} ya no están en ML | sin costo en BaseLinker (van en $0) {sin}")
