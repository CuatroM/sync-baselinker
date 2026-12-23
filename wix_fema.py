"""
Crea y actualiza en la tienda Wix (Alexis Nalbandian) los productos del inventario FEMA de BaseLinker.

Por cada SKU del inventario "INVENTARIO COMPLETO FEMA 2026 MATIAS":
  - Título y descripción nuevos para la web, armados con las fichas técnicas (datos/fichas_*.json).
  - Categoría y subcategoría de la web de FEMA (datos_wix/fema_web_categorias.json, de fema_web_categorias.py);
    si el producto no está en la web, la sección de la ficha ("REPUESTOS > Honda") o su familia.
  - Fotos de la web de FEMA (hasta 3); si no hay, las de BaseLinker. Sin foto -> no se carga.
  - Solo productos con ficha técnica (los de los PDF de FEMA). FASE=equipos (todo menos repuestos) o repuestos.
  - Si el SKU ya existe en Wix: actualiza título, descripción, marca y categorías (no toca precio ni stock;
    las fotos solo se cargan si el producto no tiene ninguna).
  - Si no existe: lo crea con el precio y el stock de BaseLinker (después los mantiene la sincronización de Base).

Variables:
  WIX_API_KEY, WIX_SITE_ID, BL_TOKEN (secrets)
  DRY_RUN=1   -> no escribe nada en Wix; arma salida/wix_fema_vista_previa.csv
  SOLO        -> todos | nuevos | existentes
  DESDE, LIMITE -> para correr por tandas (sobre la lista de SKU ordenada)
  FOTOS       -> url (Wix toma la foto del link) | importar (la sube primero a la Biblioteca de medios)
"""
import csv
import glob
import html
import json
import os
import re
import time

import requests

import sync
from foto_cuadrada import cuadrar, descargar, nombre_archivo, subir_a_wix

SUFIJO = "#FEMA"
BL_INVENTARIO = int(os.environ.get("BL_INVENTARIO") or 61608)        # INVENTARIO COMPLETO FEMA 2026 MATIAS
BL_GRUPO_PRECIO = str(os.environ.get("BL_GRUPO_PRECIO") or 65271)    # GRUPO DE PRECIO COMPLETO FEMA 2026 MATIAS
BL_DEPOSITO = os.environ.get("BL_DEPOSITO") or "bl_75994"            # ALMACEN COMPLETO FEMA 2026 MATIAS
STORES_APP = "215238eb-22a5-4c36-9e7b-e7c08025e04e"
API = "https://www.wixapis.com"
TREE = {"appNamespace": "@wix/stores"}
MAX_FOTOS = 3
CATEGORIA_RESTO = "OTROS PRODUCTOS"

# Textos fijos de la descripción (tienda Alexis Nalbandian)
GARANTIA = ("Producto nuevo, con 6 meses de garantía oficial de FEMA, fabricante e importador "
            "con respaldo de repuestos y servicio técnico.")
POR_QUE = [
    "Asesoramiento técnico antes y después de la compra.",
    "Servicio técnico propio para que tu equipo siga trabajando.",
    "Envíos a todo el país.",
    "Atención directa por WhatsApp: 351 547 8486.",
]

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
solo = (os.environ.get("SOLO") or "todos").strip().lower()
desde = int(os.environ.get("DESDE") or 0)
limite = int(os.environ.get("LIMITE") or 0)
modo_fotos = (os.environ.get("FOTOS") or "cuadrar").strip().lower()   # cuadrar (1200x1200 fondo blanco) | url | importar
fase = (os.environ.get("FASE") or "equipos").strip().lower()      # equipos | repuestos
log = sync.log


# ----------------------------------------------------------------------------
# Wix
# ----------------------------------------------------------------------------
class Wix:
    def __init__(self, key, site):
        self.s = requests.Session()
        self.s.headers.update({"Authorization": key, "wix-site-id": site, "Content-Type": "application/json"})

    def pedir(self, metodo, ruta, body=None, reintentos=5):
        url = ruta if ruta.startswith("http") else API + ruta
        for i in range(1, reintentos + 1):
            try:
                r = self.s.request(metodo, url, json=body, timeout=120)
            except requests.RequestException as e:
                log(f"Wix {ruta}: error de conexión ({e}), intento {i}")
                time.sleep(5 * i)
                continue
            if r.status_code == 429 or r.status_code >= 500:
                log(f"Wix {ruta}: {r.status_code}, reintento {i}")
                time.sleep(10 * i)
                continue
            if r.status_code >= 400:
                raise RuntimeError(f"Wix {metodo} {ruta} -> {r.status_code}: {r.text[:800]}")
            time.sleep(0.25)
            return r.json() if r.text else {}
        raise RuntimeError(f"Wix {metodo} {ruta}: sin respuesta")

    def variantes(self):
        """{sku: product_id} de toda la tienda."""
        out, cursor = {}, None
        while True:
            paging = {"limit": 100, "cursor": cursor} if cursor else {"limit": 100}
            d = self.pedir("POST", "/stores/v3/products/query-variants", {"query": {"cursorPaging": paging}})
            for v in d.get("variants") or []:
                pid = (v.get("productData") or {}).get("productId") or v.get("productId")
                if v.get("sku") and pid:
                    out[v["sku"].strip().upper()] = pid
            cursor = ((d.get("pagingMetadata") or {}).get("cursors") or {}).get("next")
            if not cursor or not d.get("variants"):
                return out

    def productos(self, ids):
        """{id: producto} (revision, media) de una lista de ids."""
        out = {}
        for k in range(0, len(ids), 100):
            d = self.pedir("POST", "/stores/v3/products/query",
                           {"query": {"filter": {"id": {"$in": ids[k:k + 100]}}, "cursorPaging": {"limit": 100}}})
            for p in d.get("products") or []:
                out[p["id"]] = p
        return out

    def arbol(self):
        d = self.pedir("POST", "/categories/v1/categories/query",
                       {"treeReference": TREE, "returnNonVisibleCategories": True,
                        "query": {"cursorPaging": {"limit": 1000}}})
        return d.get("categories") or []

    def crear_categoria(self, nombre, padre=None):
        cat = {"name": nombre[:80]}
        if padre:
            cat["parentCategory"] = {"id": padre}
        return self.pedir("POST", "/categories/v1/categories", {"category": cat, "treeReference": TREE})["category"]["id"]

    def agregar_a_categoria(self, cat_id, pids):
        fallas = []
        for k in range(0, len(pids), 100):
            items = [{"catalogItemId": p, "appId": STORES_APP} for p in pids[k:k + 100]]
            d = self.pedir("POST", f"/categories/v1/bulk/categories/{cat_id}/add-items", {"items": items, "treeReference": TREE})
            for r in d.get("results") or []:
                md = r.get("itemMetadata") or {}
                if not md.get("success") and ((md.get("error") or {}).get("code") != "ALREADY_EXISTS"):
                    fallas.append(((md.get("item") or {}).get("catalogItemId"), (md.get("error") or {}).get("code")))
        return fallas

    def importar_foto(self, url, nombre):
        ext = url.lower().rsplit(".", 1)[-1]
        mime = "image/png" if ext == "png" else "image/webp" if ext == "webp" else "image/jpeg"
        d = self.pedir("POST", "/site-media/v1/files/import",
                       {"url": url, "mimeType": mime, "displayName": nombre[:80], "mediaType": "IMAGE"})
        return (d.get("file") or {}).get("url")


# ----------------------------------------------------------------------------
# Datos
# ----------------------------------------------------------------------------
def base_sku(s):
    return re.sub(r"#FEMA$", "", (s or "").strip(), flags=re.I).upper()


def cargar_fichas():
    fichas = {}
    for f in sorted(glob.glob("datos/fichas_*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(d, list):
            continue
        for x in d:
            if not isinstance(x, dict) or not x.get("sku"):
                continue
            k = base_sku(str(x["sku"]))
            if k not in fichas or len(x.get("specs") or {}) >= len(fichas[k].get("specs") or {}):
                fichas[k] = x
    return fichas


def cargar_bl():
    bl = sync.BaseLinker(os.environ["BL_TOKEN"])
    ids = list(bl.catalogo(BL_INVENTARIO))
    out = {}
    for k in range(0, len(ids), 100):
        d = bl.llamar("getInventoryProductsData", {"inventory_id": BL_INVENTARIO, "products": [int(x) for x in ids[k:k + 100]]})
        for pid, p in (d.get("products") or {}).items():
            sku = (p.get("sku") or "").strip()
            if not re.match(r"^[A-Za-z0-9][A-Za-z0-9\-\./ ]*#FEMA$", sku, re.I):
                continue   # SKU vacío, "-" o sin el sufijo #FEMA
            tf = p.get("text_fields") or {}
            precios = p.get("prices") or {}
            precio = precios.get(BL_GRUPO_PRECIO)
            if precio in (None, "") and precios:
                precio = list(precios.values())[0]
            stock = p.get("stock") or {}
            out[base_sku(sku)] = {
                "sku": sku, "nombre": tf.get("name") or "", "descripcion": tf.get("description") or "",
                "features": tf.get("features") or {}, "precio": float(precio or 0),
                "stock": int(float(stock.get(BL_DEPOSITO, sum(float(v or 0) for v in stock.values())) or 0)),
                "fotos": [u for _, u in sorted((p.get("images") or {}).items(), key=lambda x: int(x[0]))],
            }
        if k and k % 1000 == 0:
            log(f"BaseLinker: {k} productos leídos")
    log(f"BaseLinker: {len(out)} productos FEMA")
    return out


# ----------------------------------------------------------------------------
# Textos
# ----------------------------------------------------------------------------
def titulo_web(sku, ficha, bl):
    t = (ficha or {}).get("titulo") or (ficha or {}).get("nombre") or bl.get("nombre") or sku
    t = re.sub(rf"(?<![A-Za-z0-9]){re.escape(sku)}(?![A-Za-z0-9])", "", t, flags=re.I)   # sin código interno
    t = re.sub(r"\s+", " ", t).strip(" -–,")
    letras = [c for c in t if c.isalpha()]
    if letras and sum(c.isupper() for c in letras) / len(letras) > 0.8:   # TODO EN MAYÚSCULAS -> Tipo Título
        t = " ".join("-".join(x.upper() if any(ch.isdigit() for ch in x) else x.capitalize() for x in w.split("-"))
                     for w in t.lower().split(" "))
        t = re.sub(r"\bfema\b", "FEMA", t, flags=re.I)
    if len(t) > 80:
        t = t[:80].rsplit(" ", 1)[0].strip(" -–,")
    return t


def e(x):
    return html.escape(str(x), quote=False)


def descripcion_web(titulo, ficha, bl, categoria):
    f = ficha or {}
    marca = (f.get("marca") or "").strip()
    uso = (f.get("uso_pdf") or "").strip()
    rubros = (f.get("rubros") or "").strip()
    specs = f.get("specs") or {}
    if not specs and isinstance(bl.get("features"), dict):
        specs = bl["features"]
    if not specs and isinstance(bl.get("features"), list):
        specs = {a: b for a, b in bl["features"] if a}

    partes = []
    intro = f"<strong>{e(titulo)}</strong>"
    if marca and marca.lower() not in titulo.lower():
        intro += f", marca {e(marca)}"
    intro += "."
    if uso:
        intro += " " + e(uso if uso.endswith(".") else uso + ".")
    elif categoria == "REPUESTOS":
        intro += " Repuesto para mantenimiento y reparación de máquinas y equipos, con la calidad y el respaldo de FEMA."
    else:
        intro += " Producto con la calidad y el respaldo de FEMA, para uso profesional y en el hogar."
    partes.append(f"<p>{intro}</p>")

    filas = [(k, v) for k, v in specs.items() if str(v).strip() and k.lower() not in ("descripción", "producto")]
    if filas:
        partes.append("<h3>Características técnicas</h3><ul>" +
                      "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in filas) + "</ul>")
    if rubros:
        partes.append(f"<h3>Ideal para</h3><p>{e(rubros[0].upper() + rubros[1:])}.</p>")
    partes.append(f"<h3>Garantía</h3><p>{e(GARANTIA)}</p>")
    partes.append("<h3>¿Por qué comprarnos?</h3><ul>" + "".join(f"<li>{e(x)}</li>" for x in POR_QUE) + "</ul>")
    return "".join(partes)[:15500]


# ----------------------------------------------------------------------------
# Categorías
# ----------------------------------------------------------------------------
def norm(t):
    return re.sub(r"\s+", " ", (t or "")).strip().lower()


def ubicacion(sku, ficha, web, tops_web):
    """(categoria, subcategoria|None)"""
    w = web.get(sku)
    if w:
        return w["categoria"], w.get("subcategoria")
    sec = (ficha or {}).get("seccion") or ""
    if ">" in sec:
        a, b = [x.strip() for x in sec.split(">", 1)]
        return tops_web.get(norm(a), a), b
    for cand in (sec, (ficha or {}).get("familia")):
        if cand and norm(cand) in tops_web:
            return tops_web[norm(cand)], None
    fam = (ficha or {}).get("familia")
    return CATEGORIA_RESTO, (fam.strip() if fam else None)


class Categorias:
    def __init__(self, wix):
        self.wix = wix
        self.idx = {}
        if wix:
            for c in wix.arbol():
                padre = (c.get("parentCategory") or {}).get("id")
                self.idx[(padre, norm(c["name"]))] = c["id"]
        self.creadas = []

    def id(self, cat, sub):
        top = self._obtener(None, cat)
        return self._obtener(top, sub) if sub else top

    def _obtener(self, padre, nombre):
        k = (padre, norm(nombre))
        if k not in self.idx:
            self.idx[k] = self.wix.crear_categoria(nombre, padre)
            self.creadas.append(nombre)
            log(f"Categoría creada: {nombre}")
        return self.idx[k]


# ----------------------------------------------------------------------------
def main():
    fichas = cargar_fichas()
    log(f"Fichas técnicas FEMA: {len(fichas)}")
    web = {}
    if os.path.exists("datos_wix/fema_web_categorias.json"):
        web = {base_sku(k): v for k, v in json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8")).items()}
    menu = json.load(open("datos_wix/fema_web_menu.json", encoding="utf-8")) if os.path.exists("datos_wix/fema_web_menu.json") else []
    tops_web = {norm(c): c for c, _, _ in menu}
    log(f"SKU con categoría de la web de FEMA: {len(web)}")
    bl = cargar_bl()

    wix = Wix(os.environ["WIX_API_KEY"], os.environ["WIX_SITE_ID"])
    existentes = wix.variantes()
    log(f"Wix: {len(existentes)} variantes con SKU")

    def es_repuesto(s):
        x = fichas.get(s) or {}
        return "REPUESTO" in ((x.get("seccion") or "") + " " + (x.get("familia") or "") + " " +
                              (web.get(s, {}).get("categoria") or "")).upper()

    # Solo productos con ficha técnica (los de los PDF de FEMA); por fases: primero equipos, después repuestos
    omitidos = [{"sku": bl[s]["sku"], "motivo": "sin ficha técnica"} for s in sorted(bl) if s not in fichas]
    skus = sorted(s for s in bl if s in fichas and (es_repuesto(s) if fase == "repuestos" else not es_repuesto(s)))
    log(f"Con ficha técnica: {sum(1 for s in bl if s in fichas)} | fase {fase}: {len(skus)} | sin ficha (no se cargan): {len(omitidos)}")
    if solo == "nuevos":
        skus = [s for s in skus if bl[s]["sku"].upper() not in existentes]
    elif solo == "existentes":
        skus = [s for s in skus if bl[s]["sku"].upper() in existentes]
    skus = skus[desde:]
    if limite:
        skus = skus[:limite]
    log(f"A procesar: {len(skus)} (solo={solo}, desde={desde}, límite={limite or '-'}, simulación={dry})")

    plan = []
    for s in skus:
        b, f = bl[s], fichas.get(s)
        t = titulo_web(s, f, b)
        cat, sub = ubicacion(s, f, web, tops_web)
        fotos = (web.get(s, {}).get("fotos") or []) or b["fotos"]
        pid = existentes.get(b["sku"].upper())
        plan.append({"sku": b["sku"], "base": s, "accion": "actualizar" if pid else "crear", "product_id": pid,
                     "titulo": t, "categoria": cat, "subcategoria": sub or "", "fotos": fotos[:MAX_FOTOS],
                     "precio": b["precio"], "stock": max(b["stock"], 0), "marca": ((f or {}).get("marca") or "")[:50],
                     "con_ficha": bool(f), "descripcion": descripcion_web(t, f, b, cat)})

    # Sin foto no se agrega (los que ya están en Wix igual se actualizan: conservan su foto)
    for p in [p for p in plan if p["accion"] == "crear" and not p["fotos"]]:
        omitidos.append({"sku": p["sku"], "motivo": "sin foto"})
    plan = [p for p in plan if not (p["accion"] == "crear" and not p["fotos"])]

    os.makedirs("salida", exist_ok=True)
    with open("salida/wix_fema_omitidos.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["sku", "motivo"], delimiter=";")
        w.writeheader()
        w.writerows(omitidos)
    campos = ["sku", "accion", "titulo", "categoria", "subcategoria", "fotos", "precio", "stock", "marca", "con_ficha", "descripcion"]
    with open("salida/wix_fema_vista_previa.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for p in plan:
            w.writerow({**p, "fotos": len(p["fotos"])})
    resumen = {"crear": sum(p["accion"] == "crear" for p in plan), "actualizar": sum(p["accion"] == "actualizar" for p in plan),
               "omitidos_sin_foto": sum(o["motivo"] == "sin foto" for o in omitidos),
               "sin_precio": sum(p["accion"] == "crear" and p["precio"] <= 0 for p in plan),
               "con_categoria_web": sum(p["base"] in web for p in plan)}
    log(f"Plan: {resumen}")
    if dry:
        log("Simulación: no se escribió nada en Wix. Ver salida/wix_fema_vista_previa.csv")
        return

    resultado = []
    from wix_arbol import Arbol   # mismo árbol que la web de FEMA (nombres prolijos)
    cats = Arbol(wix)
    a_categoria = {}      # cat_id -> [product ids]

    def fotos_wix(p):
        items = []
        for u in p["fotos"]:
            if modo_fotos == "cuadrar":
                try:
                    fid = subir_a_wix(wix.s, cuadrar(descargar(u)), nombre_archivo(p["titulo"]))
                    items.append({"id": fid, "altText": p["titulo"][:1000]})
                except Exception as ex:
                    log(f"{p['sku']}: no pude preparar la foto {u}: {ex}")
                continue
            if modo_fotos == "importar":
                try:
                    u = wix.importar_foto(u, p["titulo"])
                except Exception as ex:
                    log(f"{p['sku']}: no pude importar la foto {u}: {ex}")
                    u = None
            if u:
                items.append({"url": u, "altText": p["titulo"][:1000]})
        return {"itemsInfo": {"items": items}} if items else None

    # --- actualizar existentes
    act = [p for p in plan if p["accion"] == "actualizar"]
    actuales = wix.productos([p["product_id"] for p in act]) if act else {}
    for k in range(0, len(act), 50):
        lote, cuerpo = act[k:k + 50], []
        for p in lote:
            prod = actuales.get(p["product_id"])
            if not prod:
                resultado.append({"sku": p["sku"], "accion": "actualizar", "ok": False, "detalle": "no encontrado en Wix"})
                continue
            nuevo = {"id": prod["id"], "revision": prod["revision"], "name": p["titulo"], "plainDescription": p["descripcion"]}
            if p["marca"]:
                nuevo["brand"] = {"name": p["marca"]}
            if not (prod.get("media") or {}).get("main"):
                m = fotos_wix(p)
                if m:
                    nuevo["media"] = m
            cuerpo.append({"product": nuevo})
        if not cuerpo:
            continue
        try:
            d = wix.pedir("POST", "/stores/v3/bulk/products/update", {"products": cuerpo, "returnEntity": False})
            res = d.get("results") or []
        except Exception as ex:
            res = []
            for c in cuerpo:
                resultado.append({"sku": next(p["sku"] for p in lote if p["product_id"] == c["product"]["id"]),
                                  "accion": "actualizar", "ok": False, "detalle": str(ex)[:300]})
        for c, r in zip(cuerpo, res):
            md = r.get("itemMetadata") or {}
            p = next(x for x in lote if x["product_id"] == c["product"]["id"])
            resultado.append({"sku": p["sku"], "accion": "actualizar", "ok": bool(md.get("success")),
                              "detalle": json.dumps(md.get("error") or "", ensure_ascii=False)[:300], "product_id": p["product_id"]})
            if md.get("success"):
                for cid in {cats.id(p["categoria"]), cats.id(p["categoria"], p["subcategoria"] or None)}:
                    a_categoria.setdefault(cid, []).append(p["product_id"])
        log(f"Actualizados: {min(k + 50, len(act))}/{len(act)}")

    # --- crear nuevos
    nuevos = [p for p in plan if p["accion"] == "crear"]
    for p in nuevos:
        if p["precio"] <= 0:
            resultado.append({"sku": p["sku"], "accion": "crear", "ok": False, "detalle": "sin precio en BaseLinker"})
    nuevos = [p for p in nuevos if p["precio"] > 0]
    for k in range(0, len(nuevos), 25):
        lote, cuerpo = nuevos[k:k + 25], []
        for p in lote:
            m = fotos_wix(p)
            prod = {
                "name": p["titulo"], "plainDescription": p["descripcion"], "productType": "PHYSICAL",
                "physicalProperties": {}, "visible": True,
                "variantsInfo": {"variants": [{
                    "sku": p["sku"], "visible": True, "physicalProperties": {},
                    "price": {"actualPrice": {"amount": f"{p['precio']:.2f}"}},
                    "inventoryItem": {"quantity": int(p["stock"])},
                }]},
            }
            if m:
                prod["media"] = m
            if p["marca"]:
                prod["brand"] = {"name": p["marca"]}
            cuerpo.append(prod)
        try:
            d = wix.pedir("POST", "/stores/v3/bulk/products-with-inventory/create", {"products": cuerpo, "returnEntity": True})
            res = (d.get("productResults") or {}).get("results") or []
            err_inv = (d.get("inventoryResults") or {}).get("error")
            if err_inv:
                log(f"Aviso de inventario en el lote {k}: {json.dumps(err_inv)[:300]}")
        except Exception as ex:
            res = [{"itemMetadata": {"success": False, "error": str(ex)[:300], "originalIndex": i}} for i in range(len(lote))]
        for i, r in enumerate(res):
            md = r.get("itemMetadata") or {}
            p = lote[md.get("originalIndex", i)]
            pid = (r.get("item") or {}).get("id") or md.get("id")
            resultado.append({"sku": p["sku"], "accion": "crear", "ok": bool(md.get("success")),
                              "detalle": json.dumps(md.get("error") or "", ensure_ascii=False)[:300], "product_id": pid})
            if md.get("success") and pid:
                for cid in {cats.id(p["categoria"]), cats.id(p["categoria"], p["subcategoria"] or None)}:
                    a_categoria.setdefault(cid, []).append(pid)
        log(f"Creados: {min(k + 25, len(nuevos))}/{len(nuevos)}")

    # --- categorías
    fallas_cat = []
    for cid, pids in a_categoria.items():
        fallas_cat += wix.agregar_a_categoria(cid, pids)
    if fallas_cat:
        log(f"Productos que no se pudieron categorizar: {len(fallas_cat)} (ej. {fallas_cat[:5]})")

    with open("salida/wix_fema_resultado.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=["sku", "accion", "ok", "detalle", "product_id"], delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(resultado)
    ok = sum(r["ok"] for r in resultado)
    log(f"Listo: {ok} OK / {len(resultado) - ok} con error | categorías nuevas: {len(cats.creadas)}")
    if len(resultado) - ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
