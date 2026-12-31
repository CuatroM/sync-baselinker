"""Diagnóstico: busca en las publicaciones alguna marca del plan de cuotas (tags, sale_terms, atributos). Solo lectura."""
import collections
import os
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.getcwd())
from ml.cliente import ML

ml = ML("")
ids = ml.ids_publicaciones(status="active")
print("activas", len(ids))
ids = ids[::max(1, len(ids) // 4000)][:4000]
tags, st, lt, at = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
ej = {}


def uno(i):
    r = ml.pedir("GET", f"/items/{i}", params={"attributes": "id,listing_type_id,tags,sale_terms,attributes"})
    return r.json() if r.status_code == 200 else None


with ThreadPoolExecutor(6) as ex:
    for it in ex.map(uno, ids):
        if not it:
            continue
        lt[it.get("listing_type_id")] += 1
        for t in it.get("tags") or []:
            tags[(it.get("listing_type_id"), t)] += 1; ej.setdefault(t, it["id"])
        for s in it.get("sale_terms") or []:
            k = s.get("id") if s.get("id") in ("INVOICE", "WARRANTY_TYPE", "WARRANTY_TIME") else f"{s.get('id')}={s.get('value_name')}"
            st[k] += 1; ej.setdefault(k, it["id"])
        for a in it.get("attributes") or []:
            if any(w in (a.get("id") or "").upper() for w in ("INSTALL", "CUOTA", "FINANC", "PCJ")):
                at[f"{a.get('id')}={a.get('value_name')}"] += 1
print("tipos", dict(lt))
print("TAGS"); [print("  ", k, v, ej.get(k[1])) for k, v in tags.most_common()]
print("SALE_TERMS"); [print("  ", k, v, ej.get(k)) for k, v in st.most_common()]
print("ATRIBUTOS cuotas", dict(at))
