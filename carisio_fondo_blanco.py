"""
Prepara portadas en fondo blanco para CARISIO: baja las 2 primeras fotos de la web de cada producto publicado,
recorta el producto (rembg), saca textos/logos sueltos (piezas chicas separadas del producto) y lo centra en
1200x1200 blanco. No toca Mercado Libre ni BaseLinker. Salida: salida/fondo_blanco/{sku}_{n}.jpg + hojas de revisión.
"""
import io
import json
import os

import numpy as np
import requests
from PIL import Image, ImageDraw
from rembg import new_session, remove
from scipy import ndimage

F = {f["sku"]: f for f in json.load(open("datos/carisio_fichas.json", encoding="utf-8"))}
P = json.load(open("datos/carisio_publicadas.json", encoding="utf-8"))
skus = [s.strip() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()] or [k.split("#")[0] for k in P]
OUT = "salida/fondo_blanco"
os.makedirs(OUT, exist_ok=True)
ses = new_session("isnet-general-use")
LADO, MARGEN = 1200, 0.08


def limpiar(rgba):
    a = np.array(rgba)
    alfa = a[:, :, 3] > 40
    lab, n = ndimage.label(alfa)
    if n == 0:
        return None
    tam = ndimage.sum(alfa, lab, range(1, n + 1))
    grande = tam.max()
    # se quedan las piezas de al menos 6% de la mayor (saca letras, logos y sellos sueltos)
    keep = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t >= 0.06 * grande])
    a[:, :, 3] = np.where(keep, a[:, :, 3], 0)
    im = Image.fromarray(a)
    bb = im.getbbox()
    return im.crop(bb) if bb else None


def a_blanco(prod):
    w, h = prod.size
    k = LADO * (1 - 2 * MARGEN) / max(w, h)
    prod = prod.resize((max(1, int(w * k)), max(1, int(h * k))), Image.LANCZOS)
    lienzo = Image.new("RGB", (LADO, LADO), "white")
    lienzo.paste(prod, ((LADO - prod.width) // 2, (LADO - prod.height) // 2), prod)
    return lienzo


hechos = []
for k, s in enumerate(skus, 1):
    for n, u in enumerate(F[s]["fotos"][:2]):
        try:
            r = requests.get(u, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            orig = Image.open(io.BytesIO(r.content)).convert("RGB")
            prod = limpiar(remove(orig, session=ses))
            if prod is None:
                print(f"[{k}] {s} foto {n}: no encontré producto"); continue
            dst = f"{OUT}/{s.replace('/', '_')}_{n}.jpg"
            a_blanco(prod).save(dst, quality=92)
            hechos.append((s, n, dst))
            print(f"[{k}/{len(skus)}] {s} foto {n}: ok")
        except Exception as e:
            print(f"[{k}/{len(skus)}] {s} foto {n}: ERROR {e.__class__.__name__} {e}")

# hojas de revisión: 6 columnas x 5 filas
T = 260
for h in range(0, len(hechos), 30):
    lote = hechos[h:h + 30]
    hoja = Image.new("RGB", (6 * T, 5 * (T + 22)), (215, 225, 235))
    d = ImageDraw.Draw(hoja)
    for i, (s, n, dst) in enumerate(lote):
        im = Image.open(dst); im.thumbnail((T - 6, T - 6))
        x, y = (i % 6) * T, (i // 6) * (T + 22)
        hoja.paste(im, (x + 3, y + 3)); d.text((x + 4, y + T + 4), f"{s} #{n}", fill="black")
    hoja.save(f"salida/hoja_{h // 30 + 1:02d}.jpg", quality=85)
print(f"Listo: {len(hechos)} imágenes en fondo blanco")
