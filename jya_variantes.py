"""Solo lectura: relevamiento para pasar J&A a VARIANTES (un stock por color/modelo dentro de la misma publicación).

Junta, por producto de J&A con más de una variante en la tienda:
  - las variantes de la web (nombre del color/modelo y stock de cada una)
  - la publicación de Mercado Libre (MLA, ventas, estado, si ya tiene variantes)
  - si la categoría de ML acepta variantes y por qué atributo (COLOR, MODEL, etc.)
Salida: salida/jya_variantes.xlsx y un resumen en el registro. No cambia nada en ML, en BaseLinker ni en la web.
"""
import json
import os
import re
import time

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from ml.cliente import ML, log, sku_de
import requests

ml = ML(os.environ.get("ML_CODIGO"))
web = requests.Session()
web.headers["User-Agent"] = "Mozilla/5.0 (relevamiento de variantes)"


def pedir(url, **kw):
    for espera in (0, 90, 180):
        if espera:
            time.sleep(espera)
        time.sleep(1.3)
        r = web.get(url, timeout=40, **kw)
        if r.status_code != 403:
            return r
    return r


# ---------------- tienda: listado completo con las variantes de cada producto
h = pedir("https://www.jyadistribuidora.ar/productos").text
tok = re.search(r'csrf_token\s*=\s*["\']([^"\']+)', h)
tienda, pag = {}, 0
while True:
    r = pedir("https://www.jyadistribuidora.ar/v4/product", params={"filter_page": pag, "filter_order": 0},
              headers={"X-CSRF-TOKEN": tok.group(1) if tok else "", "X-Requested-With": "XMLHttpRequest"})
    if r.status_code != 200:
        break
    lote = r.json().get("data") or []
    for p in lote:
        var = []
        for v in p.get("stock") or []:
            nom = " / ".join(str((a.get("valor") or {}).get("vat_valor") or "").strip().title()
                             for a in (v.get("valoratributo") or []))
            attrs = " / ".join(str((a.get("atributo") or {}).get("at_nombre") or (a.get("valor") or {}).get("at_nombre") or "")
                               for a in (v.get("valoratributo") or []))
            var.append({"nombre": nom or "(única)", "atributo": attrs, "stock": 99 if v.get("s_ilimitado") else int(v.get("s_cantidad") or 0),
                        "sku_web": v.get("s_sku") or ""})
        tienda[p["p_link"].rstrip("/").rsplit("/", 1)[-1].lower()] = {"nombre": p.get("p_nombre"), "var": var}
    if len(lote) < 12:
        break
    pag += 1
log(f"Tienda: {len(tienda)} productos | con más de una variante: {sum(1 for t in tienda.values() if len(t['var']) > 1)}")
if tienda:
    ej = next((t for t in tienda.values() if len(t["var"]) > 1), None)
    log(f"   ejemplo: {json.dumps(ej, ensure_ascii=False)[:400]}")

# ---------------- fichas (SKU <-> página de la tienda)
fichas = {}
for arch in ("datos/jya_fichas.json", "datos/jya_fichas_1611.json"):
    if os.path.exists(arch):
        for f in json.load(open(arch, encoding="utf-8")):
            if f.get("web"):
                k = f["web"].rstrip("/").rsplit("/", 1)[-1].lower()   # igual que jya_sync: último tramo de la dirección
                fichas[f["sku"].split("#")[0].upper()] = k

# ---------------- Mercado Libre: publicaciones J&A
ids = ml.ids_publicaciones()
pubs = {}
for x in ml.publicaciones(ids, atributos="id,title,status,category_id,sold_quantity,seller_custom_field,attributes,variations,available_quantity"):
    s = sku_de(x) or ""
    if "#JYA" in s.upper():
        pubs.setdefault(s.upper().split("#")[0], []).append(x)
log(f"Publicaciones J&A en ML: {sum(len(v) for v in pubs.values())}")

cat_var = {}


def variantes_cat(cid):
    """Atributos por los que la categoría permite variantes (tag allow_variations)."""
    if cid not in cat_var:
        r = ml.pedir("GET", f"/categories/{cid}/attributes", reintentos=3)
        at = r.json() if r.status_code == 200 else []
        cat_var[cid] = [a["id"] for a in at if (a.get("tags") or {}).get("allow_variations")]
    return cat_var[cid]


filas, resumen = [], {"multivariante": 0, "categoria_acepta_color": 0, "con_ventas": 0, "ya_con_variantes": 0, "sin_publicacion": 0}
for cod, link in fichas.items():
    t = tienda.get(link)
    if not t or len(t["var"]) < 2:
        continue
    resumen["multivariante"] += 1
    for it in pubs.get(cod, []) or [None]:
        if it is None:
            resumen["sin_publicacion"] += 1
            filas.append([cod, t["nombre"], "", "", "", "", "", "", len(t["var"]),
                          ", ".join(f"{v['nombre']}: {v['stock']}" for v in t["var"]), t["var"][0]["atributo"]])
            continue
        cv = variantes_cat(it["category_id"])
        acepta = "COLOR" in cv or "MAIN_COLOR" in cv
        resumen["categoria_acepta_color"] += acepta
        resumen["con_ventas"] += bool(it.get("sold_quantity"))
        resumen["ya_con_variantes"] += bool(it.get("variations"))
        filas.append([cod, t["nombre"], it["id"], it["status"], it["category_id"], ", ".join(cv) or "NO ACEPTA",
                      it.get("sold_quantity") or 0, len(it.get("variations") or []), len(t["var"]),
                      ", ".join(f"{v['nombre']}: {v['stock']}" for v in t["var"]), t["var"][0]["atributo"]])

wb = Workbook()
ws = wb.active
ws.title = "Variantes J&A"
ws.append(["CÓDIGO", "PRODUCTO", "MLA", "ESTADO", "CATEGORÍA", "VARIANTES QUE ACEPTA LA CATEGORÍA", "VENTAS",
           "VARIANTES HOY EN ML", "VARIANTES EN LA WEB", "STOCK POR VARIANTE (WEB)", "ATRIBUTO EN LA WEB"])
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="02561A")
for f in filas:
    ws.append(f)
ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions
os.makedirs("salida", exist_ok=True)
wb.save("salida/jya_variantes.xlsx")
json.dump({"tienda": tienda, "fichas": fichas, "categorias": cat_var,
           "pubs": {k: [{c: it.get(c) for c in ("id", "title", "status", "category_id", "sold_quantity", "available_quantity")}
                        | {"variaciones": len(it.get("variations") or [])} for it in v] for k, v in pubs.items()}},
          open("salida/jya_variantes_datos.json", "w", encoding="utf-8"), ensure_ascii=False)
log(f"Resumen: {resumen} | categorías revisadas: {len(cat_var)}")
