"""
Copia la tienda Wix actual (Alexis Nalbandian) a otra tienda Wix (el sitio nuevo de Studio Two).

Copia de cada producto: nombre, descripción, marca, slug (misma URL), SEO, fotos (las 1200x1200 ya cuadradas),
SKU, precio y stock. Después copia el árbol de categorías (mismos nombres, jerarquía, orden y visibilidad)
y vincula cada producto a las mismas categorías. Los productos que ya existen en el destino (mismo SKU)
no se duplican: se les actualiza nombre, descripción, marca y SEO.

Variables:
  WIX_API_KEY            clave de API de la cuenta (secret)
  WIX_SITE_ID            sitio de origen, el actual (secret)
  WIX_SITE_DESTINO       sitio de destino
  DRY_RUN=1              no escribe nada; solo cuenta y arma salida/wix_copiar_vista_previa.csv
  PASOS                  productos,categorias (por defecto los dos)
  LIMITE                 cantidad máxima de productos a crear en esta corrida (0 = todos)
"""
import csv
import json
import os
import time

from wix_fema import Wix, STORES_APP, TREE
import sync

log = sync.log
DRY = (os.environ.get("DRY_RUN") or "1").strip() != "0"
PASOS = [p.strip() for p in (os.environ.get("PASOS") or "productos,categorias").lower().split(",") if p.strip()]
LIMITE = int(os.environ.get("LIMITE") or 0)


def todos(w, ruta, clave, body, limite=100):
    out, cursor = [], None
    while True:
        b = json.loads(json.dumps(body))
        q = b.setdefault("query", {})
        q["cursorPaging"] = {"limit": limite, "cursor": cursor} if cursor else {"limit": limite}
        d = w.pedir("POST", ruta, b)
        items = d.get(clave) or []
        out += items
        cursor = ((d.get("pagingMetadata") or {}).get("cursors") or {}).get("next")
        if not cursor or not items:
            return out


def productos_completos(w):
    return todos(w, "/stores/v3/products/query", "products", {"fields": ["PLAIN_DESCRIPTION", "MEDIA_ITEMS_INFO"]})


def variantes_completas(w):
    return todos(w, "/stores/v3/products/query-variants", "variants", {})


def stock_por_producto(w):
    out = {}
    try:
        for it in todos(w, "/stores/v3/inventory-items/query", "inventoryItems", {}):
            pid = it.get("productId")
            q = it.get("quantity")
            if pid and q is not None:
                out[pid] = out.get(pid, 0) + int(q)
    except Exception as ex:
        log(f"Aviso: no pude leer el inventario del origen ({ex}); se crean con stock 0 y los completa BaseLinker")
    return out


def fotos(p):
    items = []
    for m in ((p.get("media") or {}).get("itemsInfo") or {}).get("items") or []:
        url = m.get("url") or (m.get("image") or {}).get("url")
        if url:
            items.append({"url": url, "altText": (m.get("altText") or p.get("name") or "")[:1000]})
    return {"itemsInfo": {"items": items}} if items else None


def limpiar_seo(seo):
    if not seo:
        return None
    seo = json.loads(json.dumps(seo))
    seo.setdefault("settings", {}).setdefault("preventAutoRedirect", False)
    return seo


def copiar_productos(orig, dest, filas):
    log("Leyendo productos del origen…")
    prods = {p["id"]: p for p in productos_completos(orig)}
    vars_o = variantes_completas(orig)
    stock = stock_por_producto(orig)
    log(f"Origen: {len(prods)} productos, {len(vars_o)} variantes")
    por_sku = {}
    for v in vars_o:
        pid = (v.get("productData") or {}).get("productId") or v.get("productId")
        sku = (v.get("sku") or "").strip()
        if pid in prods and sku:
            por_sku[sku.upper()] = (sku, pid, v)
    destino = dest.variantes()
    log(f"Destino: {len(destino)} SKU ya cargados")
    crear = [k for k in sorted(por_sku) if k not in destino]
    actualizar = [k for k in sorted(por_sku) if k in destino]
    if LIMITE:
        crear = crear[:LIMITE]
    log(f"A crear: {len(crear)} | ya existen (se actualiza texto y SEO): {len(actualizar)}")
    for k in crear:
        filas.append({"sku": por_sku[k][0], "accion": "crear", "nombre": prods[por_sku[k][1]]["name"]})
    for k in actualizar:
        filas.append({"sku": por_sku[k][0], "accion": "actualizar", "nombre": prods[por_sku[k][1]]["name"]})
    if DRY:
        return
    for i in range(0, len(crear), 25):
        cuerpo, lote = [], crear[i:i + 25]
        for k in lote:
            sku, pid, v = por_sku[k]
            p = prods[pid]
            precio = ((v.get("price") or {}).get("actualPrice") or {}).get("amount") or "0"
            var = {"sku": sku, "visible": True, "physicalProperties": {}, "price": {"actualPrice": {"amount": str(precio)}},
                   "inventoryItem": {"quantity": int(stock.get(pid, 0))}}
            cmp_ = ((v.get("price") or {}).get("compareAtPrice") or {}).get("amount")
            if cmp_:
                var["price"]["compareAtPrice"] = {"amount": str(cmp_)}
            nuevo = {"name": p["name"], "productType": "PHYSICAL", "physicalProperties": {}, "visible": p.get("visible", True),
                     "plainDescription": p.get("plainDescription") or "", "variantsInfo": {"variants": [var]}}
            if p.get("slug"):
                nuevo["slug"] = p["slug"]
            if (p.get("brand") or {}).get("name"):
                nuevo["brand"] = {"name": p["brand"]["name"]}
            if limpiar_seo(p.get("seoData")):
                nuevo["seoData"] = limpiar_seo(p["seoData"])
            m = fotos(p)
            if m:
                nuevo["media"] = m
            cuerpo.append(nuevo)
        try:
            d = dest.pedir("POST", "/stores/v3/bulk/products-with-inventory/create", {"products": cuerpo, "returnEntity": False})
            res = (d.get("productResults") or {}).get("results") or []
        except Exception as ex:
            res = [{"itemMetadata": {"success": False, "error": str(ex)[:300], "originalIndex": j}} for j in range(len(lote))]
        for j, r in enumerate(res):
            md = r.get("itemMetadata") or {}
            k = lote[md.get("originalIndex", j)]
            fila = next(f for f in filas if f["sku"] == por_sku[k][0])
            fila["ok"] = bool(md.get("success"))
            fila["detalle"] = json.dumps(md.get("error") or "", ensure_ascii=False)[:300]
        log(f"Creados: {min(i + 25, len(crear))}/{len(crear)}")
    # actualizar texto y SEO de los que ya estaban
    ids = [destino[k] for k in actualizar]
    actuales = dest.productos(ids) if ids else {}
    for i in range(0, len(actualizar), 50):
        cuerpo = []
        for k in actualizar[i:i + 50]:
            p = prods[por_sku[k][1]]
            d_ = actuales.get(destino[k])
            if not d_:
                continue
            upd = {"id": d_["id"], "revision": d_["revision"], "name": p["name"], "plainDescription": p.get("plainDescription") or ""}
            if limpiar_seo(p.get("seoData")):
                upd["seoData"] = limpiar_seo(p["seoData"])
            if (p.get("brand") or {}).get("name"):
                upd["brand"] = {"name": p["brand"]["name"]}
            cuerpo.append({"product": upd})
        if cuerpo:
            try:
                dest.pedir("POST", "/stores/v3/bulk/products/update", {"products": cuerpo, "returnEntity": False})
            except Exception as ex:
                log(f"Aviso al actualizar el lote {i}: {str(ex)[:300]}")
        log(f"Actualizados: {min(i + 50, len(actualizar))}/{len(actualizar)}")


def ruta(c, por_id):
    partes, x = [], c
    while x:
        partes.append(x["name"].strip())
        pid = (x.get("parentCategory") or {}).get("id")
        x = por_id.get(pid) if pid else None
    return tuple(reversed(partes))


def copiar_categorias(orig, dest):
    cats_o = orig.arbol()
    por_id_o = {c["id"]: c for c in cats_o}
    cats_o.sort(key=lambda c: (len(ruta(c, por_id_o)), (c.get('parentCategory') or {}).get('index', 0)))
    def mapa_dest():
        cd = dest.arbol()
        pid_ = {c["id"]: c for c in cd}
        return {ruta(c, pid_): c for c in cd}
    md = mapa_dest()
    creadas = 0
    for c in cats_o:
        r = ruta(c, por_id_o)
        if r in md:
            continue
        padre = md.get(r[:-1]) if len(r) > 1 else None
        if len(r) > 1 and not padre:
            log(f"Sin padre para {' > '.join(r)}; la salteo")
            continue
        if DRY:
            creadas += 1
            continue
        cat = {"name": c["name"][:80]}
        if c.get("description"):
            cat["description"] = c["description"]
        if c.get("slug"):
            cat["slug"] = c["slug"]
        if padre:
            cat["parentCategory"] = {"id": padre["id"]}
        try:
            nuevo = dest.pedir("POST", "/categories/v1/categories", {"category": cat, "treeReference": TREE})["category"]
        except Exception:
            cat.pop("slug", None)
            nuevo = dest.pedir("POST", "/categories/v1/categories", {"category": cat, "treeReference": TREE})["category"]
        nuevo["parentCategory"] = {"id": padre["id"]} if padre else None
        md[r] = nuevo
        creadas += 1
    log(f"Categorías creadas en el destino: {creadas}")
    if DRY:
        return
    md = mapa_dest()
    # orden: mismo orden que el origen dentro de cada padre
    for c in cats_o:
        r = ruta(c, por_id_o)
        d_ = md.get(r)
        if not d_:
            continue
        padre = md.get(r[:-1]) if len(r) > 1 else None
        try:
            dest.pedir("POST", f"/categories/v1/categories/{d_['id']}/move", {"treeReference": TREE, "parentCategoryId": padre["id"] if padre else None, "position": "LAST"})
        except Exception as ex:
            log(f"No pude ordenar {' > '.join(r)}: {str(ex)[:150]}")
    md = mapa_dest()
    for c in cats_o:
        d_ = md.get(ruta(c, por_id_o))
        if d_ and c.get("visible") is False and d_.get("visible") is not False:
            try:
                dest.pedir("PATCH", "/categories/v1/categories/visibility", {"categoryId": d_["id"], "visible": False, "treeReference": TREE, "revision": d_["revision"]})
            except Exception as ex:
                log(f"No pude ocultar {c['name']}: {str(ex)[:150]}")
    # vínculos de productos
    sku_o = {}
    for v in variantes_completas(orig):
        pid = (v.get("productData") or {}).get("productId") or v.get("productId")
        if v.get("sku") and pid:
            sku_o[pid] = v["sku"].strip().upper()
    sku_d = dest.variantes()
    total = 0
    for c in cats_o:
        if c["name"].strip().lower() == "all products":
            continue
        d_ = md.get(ruta(c, por_id_o))
        if not d_:
            continue
        items = []
        cursor = None
        while True:
            body = {"treeReference": TREE, "cursorPaging": {"limit": 100, "cursor": cursor} if cursor else {"limit": 100}}
            r_ = orig.pedir("POST", f"/categories/v1/categories/{c['id']}/list-items", body)
            items += [i.get("catalogItemId") for i in r_.get("items") or []]
            cursor = ((r_.get("pagingMetadata") or {}).get("cursors") or {}).get("next")
            if not cursor or not r_.get("items"):
                break
        pids = [sku_d[sku_o[i]] for i in items if i in sku_o and sku_o[i] in sku_d]
        if pids:
            fallas = dest.agregar_a_categoria(d_["id"], pids)
            total += len(pids) - len(fallas)
    log(f"Vínculos producto-categoría copiados: {total}")


def main():
    key = os.environ["WIX_API_KEY"]
    orig = Wix(key, os.environ["WIX_SITE_ID"])
    destino = os.environ["WIX_SITE_DESTINO"]
    if destino == os.environ["WIX_SITE_ID"]:
        raise SystemExit("El destino es el mismo sitio que el origen; no hago nada.")
    dest = Wix(key, destino)
    log(f"{'SIMULACIÓN' if DRY else 'APLICANDO'} | pasos: {', '.join(PASOS)} | destino {destino}")
    filas = []
    if "productos" in PASOS:
        copiar_productos(orig, dest, filas)
    if "categorias" in PASOS:
        copiar_categorias(orig, dest)
    os.makedirs("salida", exist_ok=True)
    with open("salida/wix_copiar_vista_previa.csv" if DRY else "salida/wix_copiar_resultado.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["sku", "accion", "nombre", "ok", "detalle"])
        w.writeheader()
        w.writerows(filas)
    errores = [f for f in filas if f.get("ok") is False]
    log(f"Listo. Filas: {len(filas)} | errores: {len(errores)}")
    for f in errores[:20]:
        log(f"  ERROR {f['sku']}: {f.get('detalle')}")


if __name__ == "__main__":
    main()
