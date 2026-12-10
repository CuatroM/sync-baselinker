"""
Fotos de producto cuadradas de 1200 x 1200 px con fondo blanco, para la tienda Wix.

cuadrar(bytes) -> bytes JPEG: la imagen entra entera (sin recortar), centrada sobre blanco.
subir_a_wix(sesion, bytes, nombre) -> id del archivo en la Biblioteca de medios de Wix.
"""
import io
import re
import time

import requests
from PIL import Image, ImageOps

LADO = 1200
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}


def descargar(url, intentos=3):
    for i in range(intentos):
        try:
            r = requests.get(url, headers=UA, timeout=60)
            if r.status_code == 200 and r.content:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    raise RuntimeError(f"no pude bajar la foto {url}")


def cuadrar(datos):
    img = Image.open(io.BytesIO(datos))
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        fondo = Image.new("RGBA", img.size, (255, 255, 255, 255))
        fondo.alpha_composite(img)
        img = fondo
    img = img.convert("RGB")
    if max(img.size) > LADO:
        img.thumbnail((LADO, LADO), Image.LANCZOS)
    elif max(img.size) < LADO:   # foto chica: se agranda hasta que el lado mayor mida 1200
        f = LADO / max(img.size)
        img = img.resize((max(1, round(img.width * f)), max(1, round(img.height * f))), Image.LANCZOS)
    lienzo = Image.new("RGB", (LADO, LADO), (255, 255, 255))
    lienzo.paste(img, ((LADO - img.width) // 2, (LADO - img.height) // 2))
    out = io.BytesIO()
    lienzo.save(out, "JPEG", quality=90, optimize=True)
    return out.getvalue()


def nombre_archivo(texto):
    base = re.sub(r"[^A-Za-z0-9]+", "-", texto).strip("-")[:60] or "producto"
    return f"{base}-1200.jpg"


def subir_a_wix(sesion, datos, nombre):
    """sesion: requests.Session con Authorization y wix-site-id. Devuelve el id del archivo."""
    r = sesion.post("https://www.wixapis.com/site-media/v1/files/generate-upload-url",
                    json={"mimeType": "image/jpeg", "fileName": nombre}, timeout=60)
    r.raise_for_status()
    url = r.json()["uploadUrl"]
    for i in range(3):
        p = requests.put(url, params={"filename": nombre}, data=datos, headers={"Content-Type": "image/jpeg"}, timeout=120)
        if p.status_code < 300:
            return p.json()["file"]["id"]
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"Wix no aceptó la foto {nombre}: {p.status_code} {p.text[:300]}")


def es_cuadrada_1200(info_imagen):
    return bool(info_imagen) and info_imagen.get("width") == LADO and info_imagen.get("height") == LADO
