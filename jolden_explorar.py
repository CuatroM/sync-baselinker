"""Baja (solo lectura) las páginas de familia de Jolden (LACATUS, EKRON, AIRON) y algunas de producto, para ver
cómo vienen el código, las fotos y la ficha. Guarda el HTML en salida/html/ y un resumen en salida/jolden_links.json."""
import json
import os
import re

import requests

FAM = ["https://lacatus.joldensa.com.ar/productos/familia/catalogo-general",
       "https://ekron.joldensa.com.ar/productos/familia/lista-general",
       "https://ekron.joldensa.com.ar/productos/familia/ruedas-macizas",
       "https://ekron.joldensa.com.ar/productos/familia/ruedas-neumaticas",
       "https://airon.joldensa.com.ar/productos/familia/herram-neumaticas-insumos",
       "https://airon.joldensa.com.ar/productos/familia/herram-hidraulicas"]
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}
os.makedirs("salida/html", exist_ok=True)
links = {}
for u in FAM:
    r = requests.get(u, headers=H, timeout=60)
    base = re.match(r"https://[^/]+", u).group(0)
    nom = u.split("/")[2].split(".")[0] + "_" + u.rstrip("/").split("/")[-1]
    open(f"salida/html/fam_{nom}.html", "w", encoding="utf-8").write(r.text)
    ls = sorted({(base + h if h.startswith("/") else h) for h in re.findall(r'href="([^"]*/productos/producto/[^"]+)"', r.text)})
    links[u] = ls
    print(f"{u}: {r.status_code} {len(r.text)} bytes, {len(ls)} productos")
json.dump(links, open("salida/jolden_links.json", "w"), indent=1)
muestras = [links[FAM[0]][:2], links[FAM[3]][:2], links[FAM[4]][:2]]
for grupo in muestras:
    for u in grupo:
        r = requests.get(u, headers=H, timeout=60)
        open(f"salida/html/prod_{u.rstrip('/').split('/')[-1][:60]}.html", "w", encoding="utf-8").write(r.text)
        print(f"  {u}: {r.status_code} {len(r.text)} bytes | imgs: {re.findall(r'<img[^>]+src=\"([^\"]+)\"', r.text)[:6]}")
print("total productos:", len({x for v in links.values() for x in v}))
