"""
Busca (solo lectura) fotos de fondo blanco de productos CARISIO en Mercado Libre: catálogo (/products/search)
y las publicaciones de la tienda oficial de Carisio que cuelgan de esos productos (/products/{id}/items).
No modifica nada. Salida: salida/carisio_ml.json (candidatos con sus fotos) y salida/fotos/ (miniaturas para revisar).
"""
import json
import os
import re
import time

import requests

from ml.cliente import ML, log

ml = ML(os.environ.get("ML_CODIGO"))
F = {f["sku"]: f for f in json.load(open("datos/carisio_fichas.json", encoding="utf-8"))}
P = json.load(open("datos/carisio_publicadas.json", encoding="utf-8"))
skus = [s.strip() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()] or [k.split("#")[0] for k in P]
os.makedirs("salida/fotos", exist_ok=True)
vendedores = {}


def es_carisio(seller_id):
    if seller_id not in vendedores:
        r = ml.pedir("GET", f"/users/{seller_id}")
        nick = r.json().get("nickname", "") if r.status_code == 200 else ""
        vendedores[seller_id] = nick
    return "CARISIO" in vendedores[seller_id].upper()


def consultas(f):
    t = re.sub(r"\bCarisio\b", "", f["titulo"], flags=re.I)
    t = " ".join(t.split())
    return [f"Carisio {' '.join(t.split()[:7])}", f"Carisio {' '.join(t.split()[:4])}"]


def fotos_de(lista):
    return [p.get("secure_url") or p.get("url") for p in lista or [] if p.get("secure_url") or p.get("url")]


salida = []
for k, s in enumerate(skus, 1):
    f = F[s]
    fila = {"sku": s, "titulo": f["titulo"], "candidatos": []}
    vistos = set()
    for q in consultas(f):
        r = ml.pedir("GET", "/products/search", params={"site_id": "MLA", "status": "active", "q": q, "limit": 8})
        if r.status_code != 200:
            fila["error"] = f"{r.status_code} {r.text[:150]}"
            continue
        for p in r.json().get("results") or []:
            if p["id"] in vistos:
                continue
            vistos.add(p["id"])
            marca = " ".join(a.get("value_name") or "" for a in p.get("attributes") or [] if a.get("id") == "BRAND")
            if "carisio" not in (marca + " " + (p.get("name") or "")).lower():
                continue
            pr = ml.pedir("GET", f"/products/{p['id']}")
            pj = pr.json() if pr.status_code == 200 else {}
            fila["candidatos"].append({"fuente": "catalogo", "id": p["id"], "titulo": p.get("name"),
                                       "fotos": fotos_de(pj.get("pictures") or p.get("pictures"))})
            ri = ml.pedir("GET", f"/products/{p['id']}/items", params={"limit": 20})
            for it in (ri.json().get("results") or []) if ri.status_code == 200 else []:
                if not es_carisio(it.get("seller_id")):
                    continue
                d = ml.pedir("GET", f"/items/{it['item_id']}", params={"attributes": "id,title,pictures"})
                if d.status_code == 200:
                    dj = d.json()
                    fila["candidatos"].append({"fuente": f"tienda {vendedores[it['seller_id']]}", "id": dj["id"],
                                               "titulo": dj.get("title"), "fotos": fotos_de(dj.get("pictures"))})
            time.sleep(0.2)
        if fila["candidatos"]:
            break
    # miniaturas para revisar: hasta 4 candidatos x 3 fotos
    for c_i, c in enumerate(fila["candidatos"][:4]):
        for f_i, u in enumerate(c["fotos"][:3]):
            try:
                img = requests.get(re.sub(r"-[A-Z]\.(jpg|webp|png)$", r"-I.\1", u), timeout=30)
                if img.status_code == 200:
                    open(f"salida/fotos/{s.replace('/', '_')}__{c_i}_{f_i}.jpg", "wb").write(img.content)
            except Exception as e:
                log(f"   no bajé {u}: {e.__class__.__name__}")
    salida.append(fila)
    log(f"[{k}/{len(skus)}] {s} {f['titulo'][:50]}: {len(fila['candidatos'])} candidatos {fila.get('error', '')}")
json.dump(salida, open("salida/carisio_ml.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log(f"Vendedores vistos: {vendedores}")
log(f"Listo: {sum(1 for x in salida if x['candidatos'])} de {len(salida)} con fotos en ML")
