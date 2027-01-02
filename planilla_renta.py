"""
Calcula tu % de renta (columna F de «Costos ML») para que la utilidad (columna AS) quede cerca del objetivo (1 %).
No hace falta conocer tus fórmulas: se prueba un % en F, Google Sheets recalcula, se lee AS y se corrige
fila por fila (método de la secante), varias vueltas, hasta quedar dentro de la tolerancia.
- Solo cambia la columna F. No toca G ni tus columnas N en adelante (sus fórmulas recalculan solas).
- Se saltean las filas sin MLA, sin costo (columna D en 0) o con estado distinto de activa/pausada.
- DRY_RUN=1: calcula en una copia temporal de F y al final DEJA F COMO ESTABA (solo informa cuántas lograría).
No se imprime ningún precio ni costo en el registro (el repositorio es público): solo cantidades.
"""
import os

import yaml

from ml.cliente import log
from promos_sheet import Hoja

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
OBJ = float(os.environ.get("OBJETIVO") or 1) / 100
TOL = float(os.environ.get("TOLERANCIA") or 0.5) / 100
COL_F = os.environ.get("COL_RENTA") or "F"
COL_U = os.environ.get("COL_UTILIDAD") or "AS"
VUELTAS = int(os.environ.get("VUELTAS") or 15)
TAB = "Costos ML"
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
h = Hoja(cfg["planilla_ml"]["sheet_id"])


def leer(col, formula=False):
    r = h.gs.get(f"{h.url}/values/'{TAB}'!{col}2:{col}",
                 params={"valueRenderOption": "FORMULA" if formula else "UNFORMATTED_VALUE"})
    r.raise_for_status()
    return [(x[0] if x else None) for x in (r.json().get("values") or [])]


def escribir_f(vals):
    r = h.gs.put(f"{h.url}/values/'{TAB}'!{COL_F}2", params={"valueInputOption": "USER_ENTERED"}, json={"values": [[("" if v is None else v)] for v in vals]})
    if r.status_code != 200:
        raise RuntimeError(f"Google Sheets {r.status_code}: {r.text[:200]}")


def num(x):
    return float(x) if isinstance(x, (int, float)) else None


# tope de la renta: 50 = 5000 % (productos baratos donde el costo fijo y el envío de ML pesan mucho)
MAX_RENTA = float(os.environ.get("MAX_RENTA") or 50)
mla = leer("A")
costo = leer("D")
estado = leer("M")
F0 = leer(COL_F, formula=True)   # se guarda tal cual para poder dejarlo como estaba
n = len(mla)
F0 = F0 + [None] * (n - len(F0))
filas = [i for i in range(n) if str(mla[i] or "").startswith("MLA") and (num(costo[i] if i < len(costo) else None) or 0) > 0
         and str(estado[i] if i < len(estado) else "").lower() in ("activa", "pausada", "active", "paused")]
log(f"{n} filas | a calcular: {len(filas)} | objetivo utilidad {OBJ:.2%} ± {TOL:.2%} | {'SIMULACIÓN' if dry else 'REAL'}")

F = [num(F0[i]) if num(F0[i]) is not None else 1.0 for i in range(n)]   # % actual (1.0 = 100 %)
prev = {}
escribir_f([F[i] if i in set(filas) else F0[i] for i in range(n)])
ok = set()
for v in range(VUELTAS):
    U = leer(COL_U)
    U = U + [None] * (n - len(U))
    pend = 0
    for i in filas:
        u = num(U[i])
        if u is None:
            continue
        if abs(u - OBJ) <= TOL:
            ok.add(i); continue
        ok.discard(i); pend += 1
        if i in prev and prev[i][1] != u:
            f_ant, u_ant = prev[i]
            nuevo = F[i] - (u - OBJ) * (F[i] - f_ant) / (u - u_ant)
        else:
            nuevo = F[i] - (u - OBJ) * 1.5   # primer paso: aproximación (la utilidad sube un poco menos que la renta)
        prev[i] = (F[i], u)
        F[i] = round(max(-0.5, min(MAX_RENTA, nuevo)), 5)
    log(f"   vuelta {v + 1}: dentro del objetivo {len(ok)} | a corregir {pend}")
    if not pend:
        break
    escribir_f([F[i] if i in set(filas) else F0[i] for i in range(n)])
U = leer(COL_U)
fin = [num(U[i]) for i in filas if i < len(U) and num(U[i]) is not None]
dentro = sum(1 for u in fin if abs(u - OBJ) <= TOL)
neg = sum(1 for u in fin if u < 0)
if dry:
    escribir_f(F0)
    log("Simulación: se dejó la columna F como estaba")
log(f"Resultado: dentro del objetivo {dentro} de {len(filas)} | con utilidad negativa {neg} | "
    f"filas salteadas (sin costo o sin estado) {n - len(filas)}")
