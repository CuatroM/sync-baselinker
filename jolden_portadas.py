"""
JOLDEN: arregla las fotos de la web que tienen fondo transparente.
Las PNG de la web de JOLDEN traen el fondo transparente, y debajo de la transparencia hay restos de la imagen
(copias corridas del producto). ML descarta la transparencia y muestra esos restos: el producto aparece "clonado" de fondo.
Arreglo: se baja cada foto de la web, se pone sobre fondo blanco (y se agranda si es chica) y se reemplaza en ML,
en la misma posición. Las fotos sin transparencia y las imágenes informativas se dejan como están (mismo ID).
DRY_RUN=1 (por defecto): solo cuenta y deja en salida/ 8 ejemplos (lo que muestra ML hoy | cómo quedaría).
Registro: datos/jolden_portadas_hechas.json (no se repiten).
"""
import io
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from PIL import Image

from ml.cliente import ML, log

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
REG = "datos/jolden_portadas_hechas.json"
PUB = json.load(open("datos/jolden_publicadas.json"))
FICHAS = {f["sku"]: f for f in json.load(open("datos/jolden_fichas.json", encoding="utf-8"))}
INF = json.load(open("datos/infografias_subidas.json", encoding="utf-8"))
hechas = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}
solo = [s.strip() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()]
limite = int(os.environ.get("LIMITE") or 0)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0"
ml = ML(os.environ.get("ML_CODIGO"))
os.makedirs("salida", exist_ok=True)


def bajar(url):
    for intento in range(3):
        try:
            r = S.get(url, timeout=40)
            r.raise_for_status()
            return Image.open(io.BytesIO(r.content))
        except Exception:
            time.sleep(2 * (intento + 1))
    return None


def transparente(im):
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        a = im.convert("RGBA").split()[3]
        return a.getextrema()[0] < 250
    return False


def blanco(im):
    im = im.convert("RGBA")
    bg = Image.new("RGB", im.size, "white")
    bg.paste(im, mask=im.split()[3])
    if max(bg.size) < 900:
        k = 900 / max(bg.size)
        bg = bg.resize((round(bg.width * k), round(bg.height * k)), Image.LANCZOS)
    b = io.BytesIO()
    bg.save(b, "JPEG", quality=92)
    return b.getvalue()


def subir(datos, nombre):
    for intento in range(3):
        up = ml.pedir("POST", "/pictures/items/upload", files={"file": (nombre, datos, "image/jpeg")})
        if up.status_code in (200, 201):
            return up.json()["id"]
        time.sleep(3 * (intento + 1))
    raise RuntimeError(f"no pude subir {nombre}: {up.status_code} {up.text[:150]}")


L = [(k, v) for k, v in PUB.items() if (not solo or k.split("#")[0] in solo or v in solo)]
if limite:
    L = L[:limite]
n = {"cambia": 0, "bien": 0, "hecha": 0, "frenada": 0, "error": 0, "fotos": 0}
ejemplos = 0
log(f"{len(L)} publicaciones JOLDEN | {'SIMULACIÓN' if dry else 'REAL'}")


def revisar(par):
    sku, iid = par
    f = FICHAS.get(sku.split("#")[0]) or {}
    urls = f.get("fotos") or []
    ims = [bajar(u) for u in urls]
    return sku, iid, urls, ims


with ThreadPoolExecutor(6) as ex:
    for i, (sku, iid, urls, ims) in enumerate(ex.map(revisar, L), 1):
        pre = f"[{i}/{len(L)}] {iid} {sku}"
        if iid in hechas:
            n["hecha"] += 1; continue
        malas = [j for j, im in enumerate(ims) if im is not None and transparente(im)]
        if not malas:
            n["bien"] += 1; continue
        r = ml.pedir("GET", f"/items/{iid}", params={"attributes": "id,status,sub_status,pictures"})
        if r.status_code != 200:
            n["error"] += 1; log(f"{pre} | ERROR al leer {r.status_code}"); continue
        it = r.json()
        estado = f"{it.get('status')}/{','.join(it.get('sub_status') or [])}"
        if it.get("status") not in ("active", "paused") or "forbidden" in estado or "under_review" in estado:
            n["frenada"] += 1; log(f"{pre} | FRENADA ({estado})"); continue
        pics = it.get("pictures") or []
        inf_ids = set(INF.get(iid, {}).get("fotos") or [])
        pos_web = [j for j, p_ in enumerate(pics) if p_["id"] not in inf_ids]   # fotos de la web, en su orden (sin las informativas)
        n_web = len(pos_web)
        malas = [j for j in malas if j < n_web]
        if not malas:
            n["bien"] += 1; continue
        n["cambia"] += 1; n["fotos"] += len(malas)
        if dry:
            log(f"{pre} | se arreglarían {len(malas)} de {n_web} fotos de la web (posiciones {', '.join(str(j + 1) for j in malas)})")
            if ejemplos < 8:
                try:
                    hoy = Image.open(io.BytesIO(S.get(pics[pos_web[malas[0]]]["secure_url"], timeout=40).content)).convert("RGB")
                    nueva = Image.open(io.BytesIO(blanco(ims[malas[0]]))).convert("RGB")
                    h = 500
                    a = hoy.resize((round(hoy.width * h / hoy.height), h)); b = nueva.resize((round(nueva.width * h / nueva.height), h))
                    lado = Image.new("RGB", (a.width + b.width + 20, h), "white"); lado.paste(a, (0, 0)); lado.paste(b, (a.width + 20, 0))
                    lado.save(f"salida/ejemplo_{sku.split('#')[0]}.jpg", quality=85); ejemplos += 1
                except Exception as e:
                    log(f"   (no pude armar el ejemplo: {e})")
            continue
        try:
            nuevas = [p["id"] for p in pics]
            for j in malas:
                nuevas[pos_web[j]] = subir(blanco(ims[j]), f"{sku.split('#')[0]}_{j + 1}.jpg")
            p = ml.put(f"/items/{iid}", {"pictures": [{"id": x} for x in nuevas]})
            if p.status_code not in (200, 201):
                n["error"] += 1; log(f"{pre} | ERROR ML {p.status_code} {p.text[:200]}"); continue
            hechas[iid] = {"sku": sku, "arregladas": [j + 1 for j in malas]}
            log(f"{pre} | LISTO: {len(malas)} foto(s) en fondo blanco")
        except Exception as e:
            n["error"] += 1; log(f"{pre} | ERROR {e}")
        if not dry and len(hechas) % 50 == 0:
            json.dump(hechas, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if not dry:
    json.dump(hechas, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log(f"Resumen: {'se arreglarían' if dry else 'arregladas'} {n['cambia']} publicaciones ({n['fotos']} fotos) | "
    f"sin transparencia {n['bien']} | ya hechas {n['hecha']} | frenadas por ML {n['frenada']} | errores {n['error']}")
