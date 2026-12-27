"""
Campaña propia del vendedor "DSTO 10% OFF" (SELLER_CAMPAIGN, porcentaje flexible) para las publicaciones
marcadas SI en «Promos - Decidir» que NO quedaron adheridas a ninguna promoción de ML.
- Precio en la campaña = precio actual de la publicación − 10 % (si ML informa un rango para el ítem, se respeta).
- Fechas: DESDE (por defecto, lo antes posible respetando HASTA y los 14 días) hasta HASTA (por defecto 2027-01-10). ML permite como máximo 14 días:
  si se pasa, se acorta el final y se avisa.
- Solo publicaciones activas (ML no acepta pausadas en campañas del vendedor).
- DRY_RUN=1 (por defecto): no crea la campaña ni cambia nada; solo cuenta.
"""
import datetime as dt
import os
import time
from concurrent.futures import ThreadPoolExecutor

import yaml

from ml.cliente import ML, log
from promos_sheet import Hoja, T_DEC

DRY = os.environ.get("DRY_RUN", "1").strip() != "0"
TODAS = os.environ.get("TODAS", "0").strip() == "1"
QUITAR_NO = os.environ.get("QUITAR_NO", "0").strip() == "1"
SI_REPORTE = os.environ.get("SI_REPORTE", "0").strip() == "1"
RECREAR = os.environ.get("RECREAR", "0").strip() == "1"   # 1 = borrar la campaña con ese nombre, crearla de nuevo y sumar las SI de «Reporte DSTO»
if RECREAR:
    SI_REPORTE = True   # 1 = volver a sumar las marcadas SI en «Reporte DSTO» que no estén en la campaña   # 1 = sacar de la campaña las marcadas NO en «Reporte DSTO»   # 1 = todas las publicaciones activas, no solo las marcadas SI
NOMBRE = (os.environ.get("NOMBRE") or "DSTO 10% OFF").strip()
PCT = float(os.environ.get("PORCENTAJE") or 10)
hoy = dt.date.today()
HASTA = dt.date.fromisoformat(os.environ.get("HASTA") or "2027-01-10")
# sin fecha de inicio: lo antes posible sin pasar los 14 días que permite ML, respetando la fecha de fin
DESDE = dt.date.fromisoformat(os.environ.get("DESDE") or str(max(hoy + dt.timedelta(days=1), HASTA - dt.timedelta(days=13))))
if (HASTA - DESDE).days + 1 > 14:
    nuevo = DESDE + dt.timedelta(days=13)
    log(f"ML permite como máximo 14 días: el final pasa de {HASTA} a {nuevo}")
    HASTA = nuevo

cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
h = Hoja(cfg["planilla_ml"]["sheet_id"])
ml = ML(os.environ.get("ML_CODIGO"))

# ---------------- sacar de la campaña las marcadas NO en «Reporte DSTO»
if QUITAR_NO:
    v = h.leer("'Reporte DSTO'")
    if not v or "PARTICIPA (SI/NO)" not in v[0]:
        log("No encontré la columna PARTICIPA (SI/NO) en «Reporte DSTO»"); raise SystemExit(1)
    ip, im = v[0].index("PARTICIPA (SI/NO)"), v[0].index("MLA")
    no = [r[im] for r in v[1:] if len(r) > ip and str(r[ip]).strip().upper() == "NO"]
    pr = ml.pedir("GET", f"/seller-promotions/users/{ml.user_id}", reintentos=2, params={"app_version": "v2"}).json().get("results") or []
    camp = next((p for p in pr if p.get("type") == "SELLER_CAMPAIGN" and p.get("name") == NOMBRE), None)
    if not camp:
        log(f"No encontré la campaña «{NOMBRE}»"); raise SystemExit(1)
    log(f"Marcadas NO en «Reporte DSTO»: {len(no)} | {'PRUEBA' if DRY else 'REAL'}")
    ok, err, mot = 0, 0, {}
    for mla in no:
        if DRY:
            ok += 1; continue
        r = ml.pedir("DELETE", f"/seller-promotions/items/{mla}", reintentos=2,
                     params={"promotion_type": "SELLER_CAMPAIGN", "promotion_id": camp["id"], "app_version": "v2"})
        if r.status_code in (200, 204):
            ok += 1
        else:
            err += 1; m = r.text[:140]; mot[m] = mot.get(m, 0) + 1
        time.sleep(0.2)
    log(f"Resultado: {'se sacarían' if DRY else 'sacadas'} {ok} | errores {err}")
    for m, c in sorted(mot.items(), key=lambda x: -x[1])[:8]:
        log(f"   {c} × {m}")
    raise SystemExit(0)

# ---------------- publicaciones marcadas SI
val = h.leer(f"'{T_DEC}'")
enc = val[0]
iM, iD, iS, iT = (enc.index(k) for k in ("MLA", "DECISIÓN (SI/NO)", "SKU", "TÍTULO"))
si = {}
for r in val[1:]:
    r = r + [""] * (len(enc) - len(r))
    if str(r[iD]).strip().upper() == "SI" and r[iM]:
        si[r[iM]] = (r[iS], r[iT])
if SI_REPORTE:   # en vez de la planilla de promociones, la columna PARTICIPA del reporte
    v = h.leer("'Reporte DSTO'")
    ip, im, isk, it_ = (v[0].index(k) for k in ("PARTICIPA (SI/NO)", "MLA", "SKU", "Título"))
    si = {r[im]: (r[isk] if len(r) > isk else "", r[it_] if len(r) > it_ else "") for r in v[1:]
          if len(r) > ip and str(r[ip]).strip().upper() == "SI"}
    TODAS = False
    log(f"«Reporte DSTO»: {len(si)} marcadas SI")
log(f"Planilla: {len(si)} publicaciones marcadas SI")
if TODAS:
    for _m in ml.ids_publicaciones(status="active"):
        si.setdefault(_m, ("", ""))
    log(f"Modo TODAS: {len(si)} publicaciones activas en total")

# ---------------- cuáles ya están adheridas a alguna promoción
promos = ml.pedir("GET", f"/seller-promotions/users/{ml.user_id}", reintentos=2, params={"app_version": "v2"}).json().get("results") or []


def items_de(pid, tipo, estado=None):
    out, sa = {}, None
    while True:
        params = {"promotion_type": tipo, "app_version": "v2", "limit": 50}
        if estado:
            params["status"] = estado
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


adheridas = set()
campana = None
for p in promos:
    if p.get("type") == "SELLER_CAMPAIGN" and p.get("name") == NOMBRE:
        campana = p
    if p.get("type") in ("SELLER_COUPON_CAMPAIGN",):
        continue
    for est in ("started", "pending"):
        adheridas |= {i for i in items_de(p["id"], p["type"], est) if i in si}
ya_en_campana = set()
if campana:
    ya_en_campana = set(items_de(campana["id"], "SELLER_CAMPAIGN", "started")) | set(items_de(campana["id"], "SELLER_CAMPAIGN", "pending"))
obj = [m for m in si if m not in adheridas]
log(f"Ya adheridas a alguna promoción: {len(adheridas)} | para la campaña «{NOMBRE}»: {len(obj)}")

# ---------------- recrear: se borra la campaña actual (todas sus publicaciones pierden el descuento) y se crea de nuevo
if RECREAR and campana:
    if DRY:
        log(f"Prueba: se borraría la campaña {campana['id']} «{NOMBRE}» y se crearía de nuevo")
    else:
        r = ml.pedir("DELETE", f"/seller-promotions/promotions/{campana['id']}",
                     params={"promotion_type": "SELLER_CAMPAIGN", "app_version": "v2"})
        if r.status_code not in (200, 204):
            log(f"ERROR al borrar la campaña: {r.status_code} {r.text[:300]}"); raise SystemExit(1)
        log(f"Campaña {campana['id']} borrada")
        time.sleep(5)
    campana = None
    adheridas = set()
    for p in promos:   # sin la campaña borrada: solo cuentan las promociones de ML
        if p.get("type") in ("SELLER_COUPON_CAMPAIGN",) or (p.get("type") == "SELLER_CAMPAIGN" and p.get("name") == NOMBRE):
            continue
        for est in ("started", "pending"):
            adheridas |= {i for i in items_de(p["id"], p["type"], est) if i in si}
    obj = [m for m in si if m not in adheridas]
    log(f"Después de recrear: ya en promociones de ML {len(adheridas)} | para la campaña nueva: {len(obj)}")

# ---------------- campaña
if not campana and not DRY:
    cuerpo = {"promotion_type": "SELLER_CAMPAIGN", "name": NOMBRE, "sub_type": "FLEXIBLE_PERCENTAGE",
              "start_date": f"{DESDE}T00:00:00", "finish_date": f"{HASTA}T00:00:00"}
    r = ml.pedir("POST", "/seller-promotions/promotions", params={"app_version": "v2"}, json=cuerpo)
    if r.status_code not in (200, 201):
        log(f"ERROR al crear la campaña: {r.status_code} {r.text[:300]}")
        raise SystemExit(1)
    campana = r.json()
    log(f"Campaña creada: {campana.get('id')} «{NOMBRE}» del {DESDE} al {HASTA}")
elif campana:
    log(f"Campaña existente: {campana['id']} «{NOMBRE}» ({campana.get('status')}, {campana.get('start_date')} a {campana.get('finish_date')})")
else:
    log(f"Prueba: se crearía la campaña «{NOMBRE}» del {DESDE} al {HASTA} (−{PCT:g} %)")

cand = items_de(campana["id"], "SELLER_CAMPAIGN") if campana else {}
n = {"ok": 0, "pausada": 0, "error": 0, "fuera": 0, "ya": 0}
motivos = {}


def uno(mla):
    if mla in ya_en_campana:
        return "ya", None, None
    it = ml.pedir("GET", f"/items/{mla}", params={"attributes": "id,price,status"})
    if it.status_code != 200:
        return "error", "no se pudo leer", None
    it = it.json()
    if it.get("status") != "active":
        return "pausada", None, None
    precio = round(float(it["price"]) * (1 - PCT / 100), 2)
    c = cand.get(mla) or {}
    mn, mx = c.get("min_discounted_price"), c.get("max_discounted_price")
    if mx and precio > mx:
        precio = mx
    if mn and precio < mn:
        return "fuera", "precio por debajo del mínimo de ML", None
    if DRY:
        return "ok", None, (it["price"], precio)
    r = ml.pedir("POST", f"/seller-promotions/items/{mla}", params={"app_version": "v2"},
                 json={"promotion_id": campana["id"], "promotion_type": "SELLER_CAMPAIGN", "deal_price": precio})
    return ("ok", None, None) if r.status_code in (200, 201) else ("error", r.text[:140], None)


with ThreadPoolExecutor(4) as ex:
    for k, (mla, (res, mot, ej)) in enumerate(zip(obj, ex.map(uno, obj)), 1):
        n[res] += 1
        if mot:
            motivos[mot] = motivos.get(mot, 0) + 1
        if ej and n["ok"] <= 5:
            log(f"   {mla} {si[mla][0]} | ${ej[0]} -> ${ej[1]}")
        if k % 500 == 0:
            log(f"   {k}/{len(obj)} ...")
log(f"Resultado: {'se sumarían' if DRY else 'sumadas'} {n['ok']} | pausadas (no entran) {n['pausada']} | "
    f"fuera de rango {n['fuera']} | ya estaban en la campaña {n['ya']} | errores {n['error']}")
for m, c in sorted(motivos.items(), key=lambda x: -x[1])[:10]:
    log(f"   {c} × {m}")
