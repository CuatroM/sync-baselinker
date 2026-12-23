"""
Árbol de categorías de la tienda Wix igual al de la web de FEMA, y productos vinculados.

1. Toma el menú de la web de FEMA (datos_wix/fema_web_menu.json: categoría / subcategoría).
2. En Wix busca cada categoría y subcategoría (aunque tenga el nombre ya corregido, con tildes)
   y crea las que falten, con nombre prolijo.
3. Vincula cada producto a su subcategoría Y a su categoría principal, según su página en la web
   de FEMA (datos_wix/fema_web_categorias.json, por SKU). Si el producto no está en la web,
   usa la sección de su ficha técnica ("REPUESTOS > Honda"). Si no hay dato, no se toca.
   Dentro del árbol de FEMA, lo saca de las categorías que no le corresponden. Las categorías
   que no son de FEMA (ej. "LO MEJOR EN CONSTRUCCIÓN") no se tocan.
4. Activa las categorías con productos, oculta las vacías (se activan solas cuando tengan
   productos), ordena las principales alfabéticamente y las subcategorías como en la web,
   y carga descripción y SEO a las categorías nuevas.

Variables: WIX_API_KEY, WIX_SITE_ID (secrets); DRY_RUN=1 solo muestra el plan.
"""
import csv
import json
import os
import re
import unicodedata

import wix_fema
from wix_fema import STORES_APP, TREE, Wix, base_sku, cargar_fichas, log

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"

TOP_ALIAS = {
    "ADHESIVOS - TEKBOND": "Adhesivos Tekbond", "PINTURAS - TEK BOND": "Pinturas Tekbond",
    "SENSITIVA Y AMOLADORAS DE BANCO": "Sensitivas y amoladoras de banco",
    "EQUIPOS Y ACCESORIOS PARA COMBUSTIBLE": "Equipos para combustible",
    "CONSTRUCCION": "Construcción", "CLIMATIZACION": "Climatización", "JARDINERIA": "Jardinería",
    "HERRAMIENTAS A BATERIA": "Herramientas a batería", "HERRAMIENTAS ELECTRICAS": "Herramientas eléctricas",
    "BOSCH": "Bosch",
}
SUB_ALIAS = {
    ("BOSCH", "ACCESORIOS"): "Accesorios Bosch", ("BOSCH", "HERRAMIENTAS"): "Herramientas Bosch",
    "CARBORUNDUM": "Carborundum", "DUCA": "Duca", "NORTON": "Norton", "ACOPLES": "Acoples",
    "MOTORES ELECTRICOS WEG": "Motores eléctricos WEG",
    "Carro de trslación eléctrico": "Carro de traslación eléctrico", "Iman elevador": "Imán elevador",
    "Patin de carga": "Patín de carga", "Herramientas Taller": "Herramientas de taller",
    "Cargador - Arrancador": "Cargadores y arrancadores", "Desarmadora de ruedas": "Desarmadoras de ruedas",
    "Balanceadora de Cubierta": "Balanceadoras de cubiertas",
    "Alisadoras - Discos de alisadoras": "Alisadoras y discos", "Andamio - Plataformas - Puntales": "Andamios, plataformas y puntales",
    "Corta cerámiscos": "Corta cerámicos", "Escarificador de pisos": "Escarificadores de pisos", "Fratachadora": "Fratachadoras",
    "Hormigoneras - Carretillas - Baldes": "Hormigoneras, carretillas y baldes", "Mototaladro - Rotomartillo": "Mototaladros y rotomartillos",
    "Pisonador - Placa compactadora": "Pisonadores y placas compactadoras", "Pulidora de pisos": "Pulidoras de pisos",
    "Regla vibratoria": "Reglas vibratorias", "Vibrador de concreto": "Vibradores de concreto", "Zanjeadora": "Zanjadoras",
    "Excavadora hidráulica FEMA": "Excavadoras hidráulicas", "Gerneradores a GNC": "Generadores a GNC", "Matillos": "Martillos",
    "Cortacesped": "Cortacésped", "Motocultivador": "Motocultivadores", "Plataformas hidraúlicas": "Plataformas hidráulicas",
    "Sujecion de Cargas": "Sujeción de cargas", "Electrobombas sumergible trifásicas": "Electrobombas sumergibles trifásicas", "Herramientas Naumaticas": "Herramientas neumáticas", "Baterias": "Baterías",
    ("REPUESTOS", "Construccion"): "Construcción", "Transpallet": "Transpalets", "Maquinas de Pintar": "Máquinas de pintar",
}


def clave(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def prolijo(t):
    t = (t or "").strip()
    if t and t == t.upper():
        t = t.capitalize()
    return t


def nombre_top(raw):
    return TOP_ALIAS.get(raw.strip()) or prolijo(raw)


def nombre_sub(top_raw, raw):
    raw = raw.strip()
    return SUB_ALIAS.get((top_raw.strip(), raw)) or SUB_ALIAS.get(raw) or prolijo(raw)


def menu_fema():
    """[(top_raw, [sub_raw, ...])] en el orden de la web, sin entradas que no son categorías."""
    m = json.load(open("datos_wix/fema_web_menu.json", encoding="utf-8"))
    arbol = {}
    for cat, sub, _ in m:
        if not re.search(r"[A-Za-z]", cat or "") or re.search(r"\d{3,}", cat or ""):
            continue
        arbol.setdefault(cat, [])
        if sub and sub not in arbol[cat]:
            arbol[cat].append(sub)
    return list(arbol.items())


class Arbol:
    """Resuelve nombres de FEMA a categorías de Wix (crea las que faltan)."""

    def __init__(self, wix, crear=True):
        self.wix, self.crear = wix, crear
        self.cats = wix.arbol()
        self.creadas = []
        self.por = {}
        for c in self.cats:
            self.por[((c.get("parentCategory") or {}).get("id"), clave(c["name"]))] = c["id"]

    def _buscar(self, padre, *nombres):
        for n in nombres:
            k = (padre, clave(n))
            if k in self.por:
                return self.por[k]
        return None

    def _obtener(self, padre, nombre, *alias):
        cid = self._buscar(padre, nombre, *alias)
        if cid:
            return cid
        if not self.crear:
            cid = f"nuevo:{padre}:{nombre}"
        else:
            cid = self.wix.crear_categoria(nombre, padre)
            log(f"Categoría creada: {nombre}")
        self.por[(padre, clave(nombre))] = cid
        self.creadas.append(nombre)
        return cid

    def top(self, raw):
        return self._obtener(None, nombre_top(raw), raw)

    def sub(self, top_raw, raw):
        return self._obtener(self.top(top_raw), nombre_sub(top_raw, raw), raw)

    def id(self, top_raw, sub_raw=None):
        return self.sub(top_raw, sub_raw) if sub_raw else self.top(top_raw)


def miembros(wix, pids):
    """{product_id: set(direct category ids)}"""
    out = {}
    for k in range(0, len(pids), 100):
        items = [{"catalogItemId": p, "appId": STORES_APP} for p in pids[k:k + 100]]
        d = wix.pedir("POST", "/categories/v1/categories/list-categories-for-items", {"items": items, "treeReference": TREE})
        for e in d.get("categoriesForItems") or []:
            out[(e.get("item") or {}).get("catalogItemId")] = set(e.get("directCategoryIds") or [])
    return out


def quitar_de_categoria(wix, cat_id, pids):
    for k in range(0, len(pids), 100):
        items = [{"catalogItemId": p, "appId": STORES_APP} for p in pids[k:k + 100]]
        wix.pedir("POST", f"/categories/v1/bulk/categories/{cat_id}/remove-items", {"items": items, "treeReference": TREE})


def main():
    wix = Wix(os.environ["WIX_API_KEY"], os.environ["WIX_SITE_ID"])
    menu = menu_fema()
    log(f"Web de FEMA: {len(menu)} categorías, {sum(len(s) for _, s in menu)} subcategorías")
    arbol = Arbol(wix, crear=not dry)

    # 1) árbol completo
    ids_fema, orden_subs = set(), {}
    for top_raw, subs in menu:
        t = arbol.top(top_raw)
        ids_fema.add(t)
        orden_subs[t] = [arbol.sub(top_raw, s) for s in subs]
        ids_fema.update(orden_subs[t])
    log(f"Categorías a crear: {len(arbol.creadas)} -> {', '.join(arbol.creadas[:60])}")

    # 2) a qué categorías va cada producto
    web = {base_sku(k): v for k, v in json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8")).items()}
    fichas = cargar_fichas()
    tops_raw = {clave(t): t for t, _ in menu}
    variantes = wix.variantes()                    # {SKU: product_id}
    destino, sin_dato = {}, 0
    for sku, pid in variantes.items():
        b = base_sku(sku)
        lugares = []
        w = web.get(b)
        if w:
            lugares = [(w["categoria"], w.get("subcategoria"))] + [tuple(x) for x in (w.get("otras") or [])]
        else:
            sec = (fichas.get(b) or {}).get("seccion") or ""
            a, _, s = [x.strip() for x in sec.partition(">")]
            if clave(a) in tops_raw:
                lugares = [(tops_raw[clave(a)], s or None)]
        if not lugares:
            sin_dato += 1
            continue
        ids = set()
        for c, s in lugares:
            ids.add(arbol.top(c))
            if s:
                ids.add(arbol.sub(c, s))
        destino.setdefault(pid, set()).update(ids)
    log(f"Productos en Wix: {len(set(variantes.values()))} | con categoría de FEMA: {len(destino)} | sin dato (no se tocan): {sin_dato}")

    actuales = miembros(wix, list(destino))
    agregar, quitar = {}, {}
    for pid, ids in destino.items():
        cur = actuales.get(pid, set())
        for c in ids - cur:
            agregar.setdefault(c, []).append(pid)
        for c in (cur & ids_fema) - ids:
            quitar.setdefault(c, []).append(pid)
    nombre = {c["id"]: c["name"] for c in arbol.cats}
    log(f"Vínculos a agregar: {sum(map(len, agregar.values()))} | a quitar: {sum(map(len, quitar.values()))}")

    os.makedirs("salida", exist_ok=True)
    with open("salida/wix_arbol_cambios.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["accion", "categoria", "productos"])
        for c, ps in sorted(agregar.items(), key=lambda x: -len(x[1])):
            w.writerow(["agregar", nombre.get(c, c), len(ps)])
        for c, ps in sorted(quitar.items(), key=lambda x: -len(x[1])):
            w.writerow(["quitar", nombre.get(c, c), len(ps)])
    if dry:
        log("Simulación: no se cambió nada. Ver salida/wix_arbol_cambios.csv")
        return

    for c, ps in agregar.items():
        fallas = wix.agregar_a_categoria(c, ps)
        if fallas:
            log(f"{nombre.get(c, c)}: {len(fallas)} productos no se pudieron agregar ({fallas[:3]})")
    for c, ps in quitar.items():
        quitar_de_categoria(wix, c, ps)

    # 3) visibilidad, orden, descripción y SEO
    cats = wix.arbol()
    hijos = {}
    for c in cats:
        hijos.setdefault((c.get("parentCategory") or {}).get("id"), []).append(c)
    cuenta = {c["id"]: c.get("itemCounter") or 0 for c in cats}
    for pid, ids in destino.items():          # el contador de Wix tarda: sumar lo recién agregado
        for c in ids:
            cuenta[c] = max(cuenta.get(c, 0), 1)

    def tiene(cid):
        return cuenta.get(cid, 0) > 0 or any(tiene(h["id"]) for h in hijos.get(cid, []))

    for c in sorted((x for x in cats if x["id"] in ids_fema), key=lambda x: (x.get("parentCategory") or {}).get("id") is not None):
        quiere = tiene(c["id"])
        if bool(c.get("visible")) != quiere:
            actual = next(x for x in wix.arbol() if x["id"] == c["id"])
            try:
                wix.pedir("PATCH", "/categories/v1/categories/visibility",
                          {"categoryId": c["id"], "revision": actual["revision"], "visible": quiere, "treeReference": TREE})
            except Exception as ex:
                log(f"No pude cambiar la visibilidad de {c['name']}: {ex}")

    tops = sorted((c for c in cats if not (c.get("parentCategory") or {}).get("id") and c["id"] in ids_fema), key=lambda c: clave(c["name"]))
    for c in tops:
        wix.pedir("POST", f"/categories/v1/categories/{c['id']}/move", {"treeReference": TREE, "position": "LAST"})
        for s in orden_subs.get(c["id"], []):
            if not str(s).startswith("nuevo:"):
                wix.pedir("POST", f"/categories/v1/categories/{s}/move", {"treeReference": TREE, "parentCategoryId": c["id"], "position": "LAST"})

    nuevas = {clave(n) for n in arbol.creadas}
    for c in wix.arbol():
        if c["id"] not in ids_fema or clave(c["name"]) not in nuevas:
            continue
        d = (f"{c['name']} para uso profesional, en obra, taller e industria. Productos FEMA nuevos con 6 meses de garantía, "
             f"servicio técnico propio y envío a todo el país. Consultanos por WhatsApp al 351 547 8486.")
        seo = {"tags": [{"type": "title", "children": f"{c['name']} | Alexis Nalbandian - Equipos FEMA"[:70]},
                        {"type": "meta", "props": {"name": "description", "content": d[:155].rsplit(" ", 1)[0] + "..."}}],
               "settings": {"preventAutoRedirect": False, "keywords": [{"term": c["name"].lower(), "isMain": True}]}}
        try:
            wix.pedir("PATCH", f"/categories/v1/categories/{c['id']}",
                      {"category": {"id": c["id"], "revision": c["revision"], "description": d, "seoData": seo}, "treeReference": TREE})
        except Exception as ex:
            log(f"No pude cargar la descripción de {c['name']}: {ex}")
    log(f"Listo: {len(arbol.creadas)} categorías creadas, vínculos agregados y quitados según la web de FEMA")


if __name__ == "__main__":
    main()
