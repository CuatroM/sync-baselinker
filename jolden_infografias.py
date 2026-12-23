"""
JOLDEN: arma las 2 imágenes informativas (ficha técnica + usos) de cada publicación y deja la lista para ml_infografias.py.
- Datos: datos/jolden_info.json (título corto, filas de ficha, usos, foto de la web, publicación de ML).
- Baja la foto principal de la web de JOLDEN, la pone sobre fondo blanco y dibuja las imágenes en infografias/tj/.
- Saltea las publicaciones que ya tienen las imágenes (registro datos/infografias_subidas.json).
- DESDE / LIMITE: para hacerlo por partes. En simulación dibuja solo MUESTRA (12) y las deja en salida/ para revisar.
Salida: lista_jolden.json (la usa ml_infografias.py).
"""
import io
import json
import os
import shutil
from concurrent.futures import ThreadPoolExecutor

import requests
from PIL import Image

from infografia_html import render

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
desde = int(os.environ.get("DESDE") or 0)
limite = int(os.environ.get("LIMITE") or 0)
MUESTRA = int(os.environ.get("MUESTRA") or 12)
REG = "datos/infografias_subidas.json"

L = json.load(open("datos/jolden_info.json", encoding="utf-8"))
registro = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}
L = [p for p in L if not any(i in registro for i in p["items"])]
print(f"{len(L)} publicaciones JOLDEN sin imágenes informativas", flush=True)
L = L[desde:]
if limite:
    L = L[:limite]
if dry and len(L) > MUESTRA:   # muestra variada: productos repartidos en toda la lista
    paso = len(L) / MUESTRA
    L = [L[int(i * paso)] for i in range(MUESTRA)]

os.makedirs("fotos_jolden", exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0"


def bajar(p):
    dst = f"fotos_jolden/{p['id']}.png"
    for intento in range(3):
        try:
            r = S.get(p["foto_url"], timeout=40)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content))
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, "white")
            bg.paste(im, mask=im.split()[3])
            # recorta el blanco sobrante y agranda las fotos chicas de la web (para que el producto se vea grande)
            gris = bg.convert("L").point(lambda v: 255 if v < 245 else 0)
            caja = gris.getbbox()
            if caja:
                x0, y0, x1, y1 = caja
                m = int(max(x1 - x0, y1 - y0) * 0.04)
                bg = bg.crop((max(0, x0 - m), max(0, y0 - m), min(bg.width, x1 + m), min(bg.height, y1 + m)))
            if max(bg.size) < 900:
                k = 900 / max(bg.size)
                bg = bg.resize((round(bg.width * k), round(bg.height * k)), Image.LANCZOS)
            bg.save(dst)
            p["foto"] = os.path.basename(dst)
            return p
        except Exception as e:
            err = e
    print("SIN FOTO", p["sku"], err, flush=True)
    return None


with ThreadPoolExecutor(8) as ex:
    listos = [p for p in ex.map(bajar, L) if p]
print(f"fotos bajadas: {len(listos)} de {len(L)}", flush=True)

hechos = render(listos, "fotos_jolden", "infografias/tj", archivo=lambda p, suf: f"{p['id']}_{suf}.jpg")
print(f"imágenes dibujadas: {len(hechos)} publicaciones", flush=True)
json.dump([{k: p[k] for k in ("id", "sku", "items", "fotos")} for p in hechos],
          open("lista_jolden.json", "w", encoding="utf-8"), ensure_ascii=False)
if dry:
    os.makedirs("salida", exist_ok=True)
    for p in hechos:
        for f in p["fotos"]:
            shutil.copy(os.path.join("infografias", f), os.path.join("salida", os.path.basename(f)))
