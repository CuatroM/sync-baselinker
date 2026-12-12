"""Pasa a porcentaje, en el momento y sin recalcular la planilla, las columnas «% COMISIÓN ML», «% FINANCIACIÓN (CUOTAS)»
y «% IVA» de «Promos - Decidir» (14,3 -> 14,3 %, 21 -> 21,0 %). Ubica las columnas por su título. Solo toca esas columnas.
Los valores ya pasados (≤ 1) no se vuelven a dividir."""
from collections import Counter

import yaml

from promos_sheet import Hoja, PORCENTAJES, T_DEC, _col, ubicar

cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
h = Hoja(cfg["planilla_ml"]["sheet_id"])
r = h.gs.get(f"{h.url}/values/'{T_DEC}'", params={"valueRenderOption": "UNFORMATTED_VALUE"})
r.raise_for_status()
filas = r.json().get("values") or []
pos = ubicar(filas[0])
sid = h.props()[T_DEC]["properties"]["sheetId"]
for k in PORCENTAJES:
    j = pos[k]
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
    h.lote([{"repeatCell": {"range": {"sheetId": sid, "startRowIndex": 1, "startColumnIndex": j, "endColumnIndex": j + 1},
                            "cell": {"userEnteredFormat": {"numberFormat": {"type": "PERCENT", "pattern": "0.0%"}}},
                            "fields": "userEnteredFormat.numberFormat"}}])
    print(f"«{filas[0][j]}» ({_col(j)}): {cambios} pasadas a porcentaje | más comunes: {Counter(x[0] for x in nuevos).most_common(4)}")
