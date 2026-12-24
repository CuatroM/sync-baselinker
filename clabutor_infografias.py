"""
CLABUTOR: arma las 2 imágenes informativas (ficha técnica + usos, rojo y negro sobre blanco) de cada publicación
#FEMA que tiene ficha del catálogo, y deja la lista para ml_infografias.py (que las sube como fotos 2 y 3).
- Datos: fichas revisadas de datos/fichas_*.json (no las automáticas de fichas_clabutor_viejos.json ni repuestos),
  armadas con ml/info_clabutor.py. Se saltean las fichas con menos de 3 datos (la placa quedaría vacía).
- Foto: la portada de la propia publicación. Si la portada es una imagen genérica (la misma foto en 4 o más
  productos distintos, como la Caja FEMA), no se hacen placas para ese producto.
- Saltea las de catálogo y las que ya tienen las imágenes (registro datos/clabutor_infografias_subidas.json).
- DRY_RUN=1: dibuja solo MUESTRA (12) y las deja en salida/ para revisar. DESDE / LIMITE: por partes.
Salida: lista_clabutor.json (la usa ml_infografias.py).
"""
import glob
import hashlib
import io
import json
import os
import shutil
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import requests
from PIL import Image

from ml.cliente import ML, log, sku_de
from ml.info_clabutor import info_de

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
desde = int(os.environ.get("DESDE") or 0)
limite = int(os.environ.get("LIMITE") or 0)
MUESTRA = int(os.environ.get("MUESTRA") or 12)
REG = os.environ.get("INFO_REG") or "datos/clabutor_infografias_subidas.json"
FOTOS = "fotos_clabutor"

F = {}
for a in sorted(glob.glob("datos/fichas_*.json")):
    if a.endswith("fichas_clabutor_viejos.json"):
        continue
    for f in json.load(open(a, encoding="utf-8")):
        F.setdefault(f["sku"].upper(), f)
registro = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}

ml = ML(os.environ.get("ML_CODIGO"))
log(f"Cuenta: {ml.get('/users/me').get('nickname')} | fichas: {len(F)} | {'SIMULACIÓN' if dry else 'REAL'}")
ids = []
for est in ("active", "paused"):
    ids += ml.ids_publicaciones(status=est)
log(f"{len(ids)} publicaciones activas y pausadas")

por_sku = defaultdict(lambda: {"items": [], "foto_url": None})
sin_ficha = otras = catalogo = ya = 0
for it in ml.publicaciones(ids, atributos="id,status,seller_custom_field,attributes,pictures,catalog_listing"):
    sku = (sku_de(it) or "").upper()
    if not sku.endswith("#FEMA"):
        otras += 1
        continue
    if sku[:-5] not in F:
        sin_ficha += 1
        continue
    if it.get("catalog_listing"):
        catalogo += 1
        continue
    if it["id"] in registro:
        ya += 1
        continue
    pics = it.get("pictures") or []
    if not pics:
        continue
    d = por_sku[sku]
    d["items"].append(it["id"])
    d["foto_url"] = d["foto_url"] or pics[0].get("secure_url") or pics[0].get("url")
log(f"#FEMA con ficha y sin imágenes informativas: {sum(len(d['items']) for d in por_sku.values())} publicaciones "
    f"({len(por_sku)} productos) | sin ficha: {sin_ficha} | de catálogo: {catalogo} | ya tenían: {ya} | otras: {otras}")

L, poca = [], 0
for sku, d in sorted(por_sku.items()):
    p = info_de(F[sku[:-5]])
    if not p:
        poca += 1
        continue
    p.update(id=f"c_{sku[:-5]}", sku=sku, items=d["items"], foto_url=d["foto_url"])
    L.append(p)
log(f"Con datos suficientes para la placa: {len(L)} productos | ficha con menos de 3 datos: {poca}")
L = L[desde:]
if limite:
    L = L[:limite]

os.makedirs(FOTOS, exist_ok=True)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0"


def huella(im):
    """Huella de la imagen (8x8 en grises): igual para la misma foto aunque ML la haya vuelto a comprimir."""
    g = im.convert("L").resize((9, 8), Image.LANCZOS)
    px = list(g.tobytes())
    bits = "".join("1" if px[r * 9 + c] > px[r * 9 + c + 1] else "0" for r in range(8) for c in range(8))
    return hashlib.md5(bits.encode()).hexdigest()[:12]


def bajar(p):
    dst = f"{FOTOS}/{p['id']}.png"
    url = (p["foto_url"] or "").replace("http://", "https://")
    err = None
    for intento in range(3):
        try:
            r = S.get(url, timeout=40)
            r.raise_for_status()
            im = Image.open(io.BytesIO(r.content)).convert("RGBA")
            bg = Image.new("RGB", im.size, "white")
            bg.paste(im, mask=im.split()[3])
            p["huella"] = huella(bg)
            gris = bg.convert("L").point(lambda v: 255 if v < 245 else 0)   # recorta el blanco sobrante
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
# genérica = la misma foto en 4 o más productos de familias distintas (la Caja FEMA). Una misma foto en varios
# productos de la misma familia (colores de aerosol, medidas de perfiles o mangueras) es una foto real: se usa.
grupos = defaultdict(list)
for p in listos:
    grupos[p["huella"]].append(p)
genericas = set()
for h, ps in grupos.items():
    fams = {(F[p["sku"][:-5]].get("familia") or p["titulo"].split(" ")[0]).lower() for p in ps}
    if len(ps) >= 4 and len(fams) >= 3:
        genericas.add(h)
        log(f"  foto repetida en {len(ps)} productos de {len(fams)} familias (genérica): {', '.join(sorted(fams))[:200]}")
saltear = [p for p in listos if p["huella"] in genericas]
listos = [p for p in listos if p["huella"] not in genericas]
log(f"fotos bajadas: {len(listos) + len(saltear)} de {len(L)} | portada genérica (Caja FEMA u otra repetida), "
    f"sin placas: {len(saltear)} | para dibujar: {len(listos)}")
for p in saltear[:40]:
    log(f"  portada genérica: {p['sku']} {p['titulo']}")

if dry and len(listos) > MUESTRA:   # muestra variada: productos repartidos en toda la lista
    paso = len(listos) / MUESTRA
    listos = [listos[int(i * paso)] for i in range(MUESTRA)]

import infografia_clabutor  # noqa: E402  (importa playwright recién acá)

hechos = infografia_clabutor.render(listos, FOTOS, "infografias/tc", archivo=lambda p, suf: f"{p['id']}_{suf}.jpg")
for p in hechos:
    p["fotos"] = [f"tc/{p['id']}_1_ficha.jpg", f"tc/{p['id']}_2_usos.jpg"]
log(f"imágenes dibujadas: {len(hechos)} productos ({sum(len(p['items']) for p in hechos)} publicaciones)")
json.dump([{k: p[k] for k in ("id", "sku", "items", "fotos")} for p in hechos],
          open("lista_clabutor.json", "w", encoding="utf-8"), ensure_ascii=False)
if dry:
    os.makedirs("salida", exist_ok=True)
    for p in hechos:
        for f in p["fotos"]:
            shutil.copy(os.path.join("infografias", f), os.path.join("salida", os.path.basename(f)))
