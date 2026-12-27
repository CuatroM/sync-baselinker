"""
Reporte de la campaña propia "DSTO 10% OFF" (o la que diga NOMBRE): una fila por publicación con
precio de venta, % de descuento, precio con descuento, comisión de ML, envío gratis que paga el vendedor,
cuánto queda después de ML, y el costo de BaseLinker (con su IVA) para ver la ganancia.
Solo lee: no cambia nada en ML ni en BaseLinker. Salida: pestaña «Reporte DSTO» de la planilla de promociones
(Google, acceso restringido). Los datos de costos no se guardan en el repositorio, que es público.
Columna PARTICIPA (SI/NO): la completás vos (por defecto SI); se conserva al volver a armar el reporte.
Las marcadas NO se sacan de la campaña con ml_dsto.py y QUITAR_NO=1.
Costo: FEMA en BaseLinker ya incluye IVA; el resto está sin IVA y se le suma el IVA del producto.
"""
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor

import yaml
from promos_sheet import Hoja

import sync
from ml.cliente import ML, log, sku_de

NOMBRE = (os.environ.get("NOMBRE") or "DSTO 10% OFF").strip()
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



def items_de(pid, tipo, estado):
    out, sa = {}, None
    while True:
        params = {"promotion_type": tipo, "app_version": "v2", "limit": 50, "status": estado}
        if sa:
            params["search_after"] = sa
        r = ml.pedir("GET", f"/seller-promotions/promotions/{pid}/items", reintentos=3, params=params)
        if r.status_code != 200:
            break
        d = r.json()
        for i in d.get("results") or []:
            out[i["id"]] = i
        sa = (d.get("paging") or {}).get("searchAfter")
        if not d.get("results") or not sa:
            break
    return out


promos = ml.pedir("GET", f"/seller-promotions/users/{ml.user_id}", reintentos=2, params={"app_version": "v2"}).json().get("results") or []
camp = next((p for p in promos if p.get("type") == "SELLER_CAMPAIGN" and p.get("name") == NOMBRE), None)
if not camp:
    log(f"No encontré la campaña «{NOMBRE}»"); raise SystemExit(1)
its = {}
for est in ("started", "pending"):
    its.update(items_de(camp["id"], "SELLER_CAMPAIGN", est))
log(f"Campaña {camp['id']} «{NOMBRE}» ({camp.get('status')}): {len(its)} publicaciones")

ATR = "id,title,status,price,original_price,seller_custom_field,attributes,category_id,listing_type_id,shipping"


def fila(par):
    iid, pi = par
    r = ml.pedir("GET", f"/items/{iid}", params={"attributes": ATR})
    if r.status_code != 200:
        return [iid, "", "", "", None, None, None, None, None, None, None, "no se pudo leer"]
    it = r.json()
    orig = float(pi.get("original_price") or it.get("original_price") or it.get("price") or 0)
    dp = float(pi.get("price") or it.get("price") or 0)
    if dp >= orig and pi.get("original_price") is None:
        dp = round(orig * 0.9, 2)
    pct = round((1 - dp / orig) * 100, 1) if orig else None
    com = None
    lp = ml.pedir("GET", "/sites/MLA/listing_prices", params={"price": dp, "category_id": it.get("category_id"),
                                                             "listing_type_id": it.get("listing_type_id")})
    if lp.status_code == 200:
        d = lp.json()
        d = d[0] if isinstance(d, list) and d else d
        com = d.get("sale_fee_amount") if isinstance(d, dict) else None
    env = 0.0
    sh = it.get("shipping") or {}
    if sh.get("free_shipping"):
        e = ml.pedir("GET", f"/users/{ml.user_id}/shipping_options/free", params={"item_id": iid})
        try:
            env = float(e.json()["coverage"]["all_country"]["list_cost"]) if e.status_code == 200 else None
        except Exception:
            env = None
    sku = sku_de(it) or ""
    queda = round(dp - (com or 0) - (env or 0), 2) if com is not None and env is not None else None
    return [iid, sku, it.get("title"), "Mercado Envíos gratis" if sh.get("free_shipping") else ("Mercado Envíos" if sh.get("mode") == "me2" else "A acordar"),
            orig, pct, dp, com, env, queda, None, it.get("status")]


with ThreadPoolExecutor(4) as ex:
    filas = list(ex.map(fila, its.items()))
iva_de([f[1] for f in filas if f[1]])

enc = ["MLA", "SKU", "Título", "Envío", "Precio de venta", "% descuento", "Precio con descuento", "Comisión ML",
       "Envío que pagás", "Te queda (después de ML)", "Costo BASE", "IVA %", "Costo con IVA", "Ganancia", "Ganancia / costo", "Estado", "Link", "PARTICIPA (SI/NO)"]
h = Hoja(cfg["planilla_ml"]["sheet_id"])
TAB = "Reporte DSTO"
previo = {}   # lo que ya marcaste en una corrida anterior se conserva
_v = h.leer(f"'{TAB}'")
if _v and "PARTICIPA (SI/NO)" in _v[0]:
    _ip, _im = _v[0].index("PARTICIPA (SI/NO)"), _v[0].index("MLA")
    for _r in _v[1:]:
        if len(_r) > _ip and str(_r[_ip]).strip():
            previo[_r[_im]] = str(_r[_ip]).strip().upper()
salida, sin, neg = [enc], 0, 0
for f in filas:
    sku = f[1]
    cb = costo_de(sku) if sku else None
    iv = iva_sku(sku) if sku else None
    _k = _clave(sku, costo) if sku else None
    fema = bool(_k and _k.endswith("#FEMA"))   # FEMA: el costo de BaseLinker ya trae IVA
    cci = round(cb if fema else cb * (1 + (iv if iv is not None else 21) / 100), 2) if cb is not None else None
    gan = round(f[9] - cci, 2) if f[9] is not None and cci is not None else None
    rel = round(gan / cci, 2) if gan is not None and cci else None
    sin += cb is None
    neg += gan is not None and gan < 0
    salida.append([("" if v is None else v) for v in f[:10] + [cb, iv, cci, gan, rel, f[11]]]
                  + [f"https://articulo.mercadolibre.com.ar/MLA-{f[0][3:]}", previo.get(f[0], "SI")])
# las publicaciones que ya estaban en el reporte y hoy no están en la campaña se mantienen (con su SI/NO),
# así nunca se pierde lo que marcaste aunque la campaña cambie o se cree de nuevo
if _v:
    _im = _v[0].index("MLA") if "MLA" in _v[0] else 0
    nuevas = {r[0] for r in salida[1:]}
    viejas = 0
    for _r in _v[1:]:
        if _r and _r[_im] not in nuevas:
            _r = list(_r) + [""] * (len(enc) - len(_r))
            if "Estado" in _v[0]:
                _r[_v[0].index("Estado")] = "no está en la campaña"
            salida.append(_r[:len(enc)]); viejas += 1
    log(f"Publicaciones del reporte anterior que hoy no están en la campaña (se mantienen): {viejas}")
if len(salida) <= 1:
    log("La campaña no tiene publicaciones y no hay reporte anterior: no se escribe nada"); raise SystemExit(0)
h.asegurar(TAB, len(salida) + 10, len(enc))
h.escribir(TAB, salida)
log(f"Reporte escrito en la pestaña «{TAB}» de la planilla de promociones: {len(filas)} publicaciones | "
    f"sin costo en BaseLinker {sin} | con ganancia negativa {neg} | marcadas NO {sum(1 for r in salida[1:] if r[-1] == 'NO')}")
