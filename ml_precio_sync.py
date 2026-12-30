"""
Sincroniza SOLO el PRECIO de Mercado Libre desde la pestaña «Costos ML» de la planilla de promociones.
- COLUMNA: la columna con tu precio nuevo (letra, p. ej. "N", o el título del encabezado).
- Se toma el MLA de la columna A. Solo se tocan las filas con un número mayor a 0 en esa columna.
- Se cambia solo si la diferencia con el precio actual de ML es de al menos $1.
- Seguridad: si el cambio supera MAX_CAMBIO % (por defecto 50 %) no se aplica y se informa (para frenar errores de fórmula).
- No toca stock, títulos ni nada más. BaseLinker debe quedar sincronizando solo el stock, si no pisa estos precios.
DRY_RUN=1 (por defecto): solo informa qué cambiaría.
"""
import os
import time
from concurrent.futures import ThreadPoolExecutor

import yaml

from ml.cliente import ML, log
from promos_sheet import Hoja

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
COL = (os.environ.get("COLUMNA") or "").strip()
MAX = float(os.environ.get("MAX_CAMBIO") or 50)
TAB = os.environ.get("PESTANA") or "Costos ML"
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
h = Hoja(cfg["planilla_ml"]["sheet_id"])
ml = ML(os.environ.get("ML_CODIGO"))

v = h.leer(f"'{TAB}'")
if not v:
    log(f"La pestaña «{TAB}» está vacía o no existe"); raise SystemExit(1)
enc = [str(x).strip() for x in v[0]]
if len(COL) <= 2 and COL.isalpha():
    ic = 0
    for ch in COL.upper():
        ic = ic * 26 + (ord(ch) - 64)
    ic -= 1
else:
    if COL not in enc:
        log(f"No encontré la columna «{COL}». Encabezados: {', '.join(e for e in enc if e)}"); raise SystemExit(1)
    ic = enc.index(COL)
log(f"Columna de precio: {chr(65 + ic) if ic < 26 else ic + 1} «{enc[ic] if ic < len(enc) else ''}» | {'SIMULACIÓN' if dry else 'REAL'} | máximo {MAX:g} % de cambio")


def num(x):
    if isinstance(x, (int, float)):
        return float(x)
    try:
        return float(str(x).replace("$", "").replace(".", "").replace(",", ".").strip())
    except ValueError:
        return None


filas = []
for r in v[1:]:
    if len(r) > ic and r and str(r[0]).startswith("MLA"):
        p = num(r[ic])
        if p and p > 0:
            filas.append((r[0], round(p, 2)))
log(f"Filas con precio nuevo: {len(filas)}")
n = {"cambia": 0, "igual": 0, "frenado": 0, "error": 0}
PRECIOS = {}
if os.environ.get("PRECIOS_FILE") and os.path.exists(os.environ["PRECIOS_FILE"]):   # precios leídos recién en el paso anterior
    import json
    PRECIOS = json.load(open(os.environ["PRECIOS_FILE"]))
    log(f"Precios actuales tomados del paso anterior: {len(PRECIOS)}")
ej = []


def uno(par):
    iid, nuevo = par
    if iid in PRECIOS:   # sin volver a leer la publicación (ya se leyó hace minutos)
        it = {"title": ""}
        actual = float(PRECIOS[iid] or 0)
    else:
        r = ml.pedir("GET", f"/items/{iid}", params={"attributes": "id,price,status,title"})
        if r.status_code != 200:
            return "error", iid, (None, nuevo, f"no se pudo leer ({r.status_code})")
        it = r.json()
        actual = float(it.get("price") or 0)
    if abs(nuevo - actual) < 1:
        return "igual", iid, (actual, nuevo, 0.0)
    var = (nuevo / actual - 1) * 100 if actual else 999
    if abs(var) > MAX:
        return "frenado", iid, (actual, nuevo, var)
    if dry:
        return "cambia", iid, (actual, nuevo, var)
    p = ml.put(f"/items/{iid}", {"price": nuevo})
    if p.status_code in (200, 201):
        return "cambia", iid, (actual, nuevo, var)
    return "error", iid, (actual, nuevo, f"{p.status_code} {p.text[:150]}")


# El detalle (precios) va a una pestaña privada de la planilla, no al registro público de GitHub
det_filas = []
with ThreadPoolExecutor(4) as ex:
    for k, (res, iid, det) in enumerate(ex.map(uno, filas), 1):
        n[res] += 1
        if res != "igual":
            act, nue, var = det
            det_filas.append([iid, {"cambia": "CAMBIARÍA" if dry else "CAMBIADO", "frenado": f"FRENADO (más de {MAX:g} %)",
                                    "error": "ERROR"}[res], act if act is not None else "", nue,
                              round(var, 1) if isinstance(var, float) else "", var if isinstance(var, str) else ""])
            if res == "error":
                log(f"   {iid} ERROR")
        if k % 1000 == 0:
            log(f"   {k}/{len(filas)} ...")
try:
    TABR = "Simulación precios" if dry else "Cambios de precio"
    h.asegurar(TABR, len(det_filas) + 5, 6)
    h.escribir(TABR, [["MLA", "Resultado", "Precio actual ML", "Precio nuevo (G)", "Cambio %", "Detalle"]]
               + sorted(det_filas, key=lambda x: (x[1], -abs(x[4]) if isinstance(x[4], float) else 0)))
    log(f"Detalle en la pestaña «{TABR}» de la planilla ({len(det_filas)} filas)")
except Exception as e:
    log(f"AVISO: no se pudo escribir el detalle en la planilla ({e})")
log(f"Resultado: {'cambiarían' if dry else 'cambiados'} {n['cambia']} | sin cambio {n['igual']} | "
    f"frenados por superar {MAX:g} % {n['frenado']} | errores {n['error']}")
