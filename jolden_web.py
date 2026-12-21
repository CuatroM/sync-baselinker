"""
Lee la web de Jolden (LACATUS, EKRON, AIRON): junta todos los productos de las familias, entra a cada uno y saca
código (COD. sin guion), nombre, descripción, características y fotos propias (uploads/productos/{cod}*.png).
Solo lectura. Salida: salida/jolden_web.json  [{cod, marca, url, nombre, descripcion[], caracteristicas[], fotos[], familia}]
"""
import html
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor

import requests

FAM = ["https://lacatus.joldensa.com.ar/productos/familia/catalogo-general",
       "https://ekron.joldensa.com.ar/productos/familia/lista-general",
       "https://ekron.joldensa.com.ar/productos/familia/ruedas-macizas",
       "https://ekron.joldensa.com.ar/productos/familia/ruedas-neumaticas",
       "https://airon.joldensa.com.ar/productos/familia/herram-neumaticas-insumos",
       "https://airon.joldensa.com.ar/productos/familia/herram-hidraulicas"]
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"}
ses = requests.Session()
ses.headers.update(H)


def texto(seg):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", seg, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    return [" ".join(l.split()) for l in t.splitlines() if l.strip()]


links = {}
for u in FAM:
    r = ses.get(u, timeout=90)
    base = re.match(r"https://[^/]+", u).group(0)
    for h in re.findall(r'href="([^"]*/productos/producto/[^"]+)"', r.text):
        url = (base + h if h.startswith("/") else h).strip()
        links.setdefault(url, u.split("/")[-1])
print(f"Productos únicos: {len(links)}")


def leer(item):
    url, fam = item
    for intento in range(3):
        try:
            s = ses.get(url, timeout=90).text
            break
        except Exception as e:
            err = e
    else:
        return {"url": url, "error": str(err)}
    m = re.search(r"COD\.\s*([0-9A-Za-z\-]+)", s)
    if not m:
        return {"url": url, "error": "sin COD"}
    cod = m.group(1).replace("-", "")
    i = m.start()
    lineas = texto(s[i:i + 15000])
    lineas = lineas[1:]  # saca "COD. xxx"
    fin = next((k for k, l in enumerate(lineas) if l in ("SECCIONES", "Productos relacionados")), len(lineas))
    lineas = lineas[:fin]
    if "Caracteristicas" in lineas:
        k = lineas.index("Caracteristicas")
        cab, car = lineas[:k], lineas[k + 1:]
    else:
        cab, car = lineas, []
    cab = [l.replace("CONSULTAR", "").strip() for l in cab]
    cab = [l for l in cab if l]
    fotos = []
    for f in re.findall(r"uploads/productos/([^\"' )]+)", s):
        if re.match(rf"{re.escape(cod)}(_\d+)?\.(png|jpe?g|webp)$", f, re.I) and f not in fotos:
            fotos.append(f)
    base = re.match(r"https://[^/]+", url).group(0)
    return {"cod": cod, "marca": url.split("//")[1].split(".")[0].upper(), "url": url, "familia": fam,
            "nombre": cab[0] if cab else "", "descripcion": cab[1:], "caracteristicas": car,
            "fotos": [f"{base}/uploads/productos/{f}" for f in fotos]}


with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(leer, links.items()))
ok = [r for r in res if "cod" in r]
os.makedirs("salida", exist_ok=True)
json.dump(res, open("salida/jolden_web.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"Leídos: {len(ok)} con código | errores: {len(res) - len(ok)} | con fotos: {sum(1 for r in ok if r['fotos'])}")
