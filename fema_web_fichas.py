"""Baja de la web de FEMA los datos de cada producto (título, descripción, características y fotos)
para armar las fichas técnicas de los productos que todavía no tienen ficha.
Entrada: datos/clabutor_faltantes_sin_ficha.json (sku + url). Salida: salida/fema_web_fichas.json"""
import json
import os
import re
import sys
import time

from femaweb import get, texto

ENTRADA = os.environ.get("ENTRADA", "datos/clabutor_faltantes_sin_ficha.json")
lista = json.load(open(ENTRADA, encoding="utf-8"))
os.makedirs("salida", exist_ok=True)
SALIDA = "salida/fema_web_fichas.json"
hecho = json.load(open(SALIDA, encoding="utf-8")) if os.path.exists(SALIDA) else {}


def limpio(t):
    return re.sub(r"\s+", " ", texto(t or "")).strip()


def extraer(h):
    d = {}
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    d["titulo"] = limpio(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', h, re.I)
    d["meta"] = limpio(m.group(1)) if m else ""
    specs = {}
    for fila in re.findall(r"<tr[^>]*>(.*?)</tr>", h, re.S | re.I):     # tablas de características
        celdas = [limpio(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", fila, re.S | re.I)]
        if len(celdas) >= 2 and celdas[0] and celdas[1] and len(celdas[0]) < 60:
            specs[celdas[0].rstrip(":")] = celdas[1]
    for li in re.findall(r"<li[^>]*>(.*?)</li>", h, re.S | re.I):       # listas "Clave: valor"
        t = limpio(li)
        m = re.match(r"^([^:]{2,50}):\s*(.{1,200})$", t)
        if m and "$" not in t:
            specs.setdefault(m.group(1).strip(), m.group(2).strip())
    d["specs"] = specs
    # bloque de descripción: el texto más largo dentro de divs con "descrip" en la clase o id
    bloques = re.findall(r'<(?:div|section)[^>]+(?:class|id)="[^"]*descrip[^"]*"[^>]*>(.*?)</(?:div|section)>', h, re.S | re.I)
    d["descripcion"] = max((limpio(b) for b in bloques), key=len, default="")[:3000]
    cuerpo = re.sub(r"<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    i = cuerpo.lower().find("<h1")
    d["texto"] = limpio(cuerpo[i:] if i >= 0 else cuerpo)[:2500]   # respaldo: texto visible desde el título
    d["fotos"] = sorted(set(re.findall(r'(https?://[^"\']+/Model/Product/[^"\']+\.(?:jpg|jpeg|png|webp))', h, re.I)))[:8]
    return d


n = 0
for x in lista:
    sku = x["sku"]
    if sku in hecho or not x.get("url"):
        continue
    h = get(x["url"])
    if not h:
        print(f"{sku}: no se pudo abrir {x['url']}", flush=True)
        continue
    d = extraer(h)
    d.update({"sku": sku, "url": x["url"], "categoria": x.get("categoria")})
    hecho[sku] = d
    n += 1
    if n % 25 == 0:
        json.dump(hecho, open(SALIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{n} productos leídos", flush=True)
    time.sleep(0.5)
json.dump(hecho, open(SALIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
con = sum(1 for d in hecho.values() if d["specs"] or d["descripcion"])
print(f"Listo: {len(hecho)} productos ({con} con características o descripción)")
