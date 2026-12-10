"""
Deja todas las fotos de los productos de la tienda Wix en 1200 x 1200 px, cuadradas y con fondo blanco.

Por cada producto toma sus fotos actuales (las que vinieron de la web de FEMA o de BaseLinker),
las centra sobre un fondo blanco de 1200 x 1200 sin recortarlas, las sube a la Biblioteca de medios
y reemplaza las fotos del producto en el mismo orden. Las que ya miden 1200 x 1200 no se tocan.

Si la foto actual es chica (lado mayor < 800 px) o es un logo, se usa la foto de la web de FEMA
(datos_wix/fema_web_categorias.json, por SKU) en su lugar, cuando la hay.

Variables: WIX_API_KEY, WIX_SITE_ID (secrets); DRY_RUN=1 solo cuenta; DESDE, LIMITE para tandas.
"""
import csv
import json
import os
import re
import time

from foto_cuadrada import cuadrar, descargar, es_cuadrada_1200, nombre_archivo, subir_a_wix
from wix_fema import Wix, log

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
desde = int(os.environ.get("DESDE") or 0)
limite = int(os.environ.get("LIMITE") or 0)


def todos_los_productos(wix):
    out, cursor = [], None
    while True:
        q = {"cursorPaging": {"limit": 100, "cursor": cursor} if cursor else {"limit": 100}}
        d = wix.pedir("POST", "/stores/v3/products/query", {"query": q, "fields": ["MEDIA_ITEMS_INFO"]})
        out += d.get("products") or []
        cursor = ((d.get("pagingMetadata") or {}).get("cursors") or {}).get("next")
        if not cursor or not d.get("products"):
            return out


def mala(f):
    return max(f.get("width") or 0, f.get("height") or 0) < 800 or "logo" in (f.get("filename") or "").lower()


def fotos_web():
    if not os.path.exists("datos_wix/fema_web_categorias.json"):
        return {}
    d = json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8"))
    return {k.upper(): v.get("fotos") or [] for k, v in d.items()}


def skus_por_producto(wix):
    out, cursor = {}, None
    while True:
        q = {"cursorPaging": {"limit": 100, "cursor": cursor} if cursor else {"limit": 100}}
        d = wix.pedir("POST", "/stores/v3/products/query-variants", {"query": q})
        for v in d.get("variants") or []:
            pid = (v.get("productData") or {}).get("productId")
            if pid and v.get("sku"):
                out.setdefault(pid, re.sub(r"#FEMA$", "", v["sku"].strip(), flags=re.I).upper())
        cursor = ((d.get("pagingMetadata") or {}).get("cursors") or {}).get("next")
        if not cursor or not d.get("variants"):
            return out


def main():
    wix = Wix(os.environ["WIX_API_KEY"], os.environ["WIX_SITE_ID"])
    web = fotos_web()
    skus = skus_por_producto(wix) if web else {}
    log(f"Fotos de la web de FEMA disponibles para {len(web)} SKU")
    productos = sorted(todos_los_productos(wix), key=lambda p: p["id"])
    log(f"Productos en Wix: {len(productos)}")
    productos = productos[desde:]
    if limite:
        productos = productos[:limite]

    pendientes = []
    for p in productos:
        items = (((p.get("media") or {}).get("itemsInfo") or {}).get("items")) or []
        fotos = [(it.get("image") or {}) for it in items if it.get("mediaType", "IMAGE") == "IMAGE"]
        if fotos and not all(es_cuadrada_1200(f) for f in fotos):
            pendientes.append((p, fotos))
    chicas = sum(1 for _, fs in pendientes if any(mala(f) for f in fs))
    log(f"A procesar: {len(productos)} | con fotos para cuadrar: {len(pendientes)} | con fotos chicas o logo: {chicas} | simulación={dry}")
    if dry:
        return

    resultado = []
    for i, (p, fotos) in enumerate(pendientes, 1):
        try:
            nuevas = []
            de_web = web.get(skus.get(p["id"], ""), [])
            if de_web and any(mala(f) for f in fotos):
                for u in de_web[:3]:
                    fid = subir_a_wix(wix.s, cuadrar(descargar(u)), nombre_archivo(p["name"]))
                    nuevas.append({"id": fid, "altText": p["name"][:1000]})
                fotos = [f for f in fotos if not mala(f)] if len(nuevas) < 3 else []
            for f in fotos[:10]:
                if es_cuadrada_1200(f):
                    nuevas.append({"id": f["id"]})
                    continue
                datos = cuadrar(descargar(f["url"]))
                fid = subir_a_wix(wix.s, datos, nombre_archivo(p["name"]))
                nuevas.append({"id": fid, "altText": p["name"][:1000]})
            actual = wix.pedir("GET", f"/stores/v3/products/{p['id']}")["product"]
            wix.pedir("PATCH", f"/stores/v3/products/{p['id']}",
                      {"product": {"id": p["id"], "revision": actual["revision"], "media": {"itemsInfo": {"items": nuevas}}}})
            resultado.append({"producto": p["name"], "id": p["id"], "fotos": len(nuevas), "ok": True, "detalle": ""})
        except Exception as ex:
            resultado.append({"producto": p["name"], "id": p["id"], "fotos": 0, "ok": False, "detalle": str(ex)[:300]})
            log(f"Error en {p['name']}: {ex}")
        if i % 25 == 0:
            log(f"Fotos listas: {i}/{len(pendientes)}")
        time.sleep(0.2)

    os.makedirs("salida", exist_ok=True)
    with open("salida/wix_fotos_resultado.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["producto", "id", "fotos", "ok", "detalle"], delimiter=";")
        w.writeheader()
        w.writerows(resultado)
    ok = sum(r["ok"] for r in resultado)
    log(f"Listo: {ok} productos con fotos 1200 x 1200 | {len(resultado) - ok} con error")
    if len(resultado) - ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
