"""Pasa el «% IVA» de «Promos - Decidir» a porcentaje (21 -> 21,0 %, 10,5 -> 10,5 %) en el momento, sin recalcular
la planilla. Ubica la columna por su título. Solo toca esa columna."""
import yaml

from promos_sheet import Hoja, T_DEC, _col, ubicar

cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
h = Hoja(cfg["planilla_ml"]["sheet_id"])
r = h.gs.get(f"{h.url}/values/'{T_DEC}'", params={"valueRenderOption": "UNFORMATTED_VALUE"})
r.raise_for_status()
filas = r.json().get("values") or []
j = ubicar(filas[0])[32]
print(f"Columna «{filas[0][j]}»: {_col(j)} | filas: {len(filas) - 1}")
nuevos, cambios = [], 0
for f in filas[1:]:
    v = f[j] if len(f) > j else ""
    if isinstance(v, (int, float)) and v > 1:
        v = round(v / 100, 4)
        cambios += 1
    nuevos.append([v])
w = h.gs.put(f"{h.url}/values/'{T_DEC}'!{_col(j)}2:{_col(j)}{len(filas)}", params={"valueInputOption": "RAW"},
             json={"values": nuevos})
w.raise_for_status()
sid = h.props()[T_DEC]["properties"]["sheetId"]
h.lote([{"repeatCell": {"range": {"sheetId": sid, "startRowIndex": 1, "startColumnIndex": j, "endColumnIndex": j + 1},
                        "cell": {"userEnteredFormat": {"numberFormat": {"type": "PERCENT", "pattern": "0.0%"}}},
                        "fields": "userEnteredFormat.numberFormat"}}])
from collections import Counter
print(f"Pasadas a porcentaje: {cambios} | valores: {Counter(x[0] for x in nuevos).most_common(5)}")
