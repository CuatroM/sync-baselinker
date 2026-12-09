"""
Recorre las categorías de la web de FEMA (femacba.com.ar) y arma, por SKU, la categoría,
la subcategoría, la página del producto y sus fotos.

- Toma el menú de categorías de la página de inicio (categoría / subcategoría).
- Recorre cada listado (con sus páginas) y cada producto que aparece en él.
- En cada página de producto busca los códigos del inventario FEMA de BaseLinker
  (sin el sufijo #FEMA), igual que femaweb.buscar: solo vale el código exacto.
Solo lectura. Salida: datos_wix/fema_web_categorias.json  {sku: {categoria, subcategoria, url, fotos}}
"""
import html as H
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse

import requests

import sync

WEB = "https://www.femacba.com.ar/"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
NO_CATEGORIA = re.compile(r"(contacto|nosotros|empresa|login|registro|carrito|resultado-busqueda|listado-productos|"
                          r"novedades|ofertas|mi-cuenta|politica|terminos|preguntas|sucursales|trabaja)", re.I)
SALIDA = "datos_wix/fema_web_categorias.json"
MAX_PAGINAS = int(os.environ.get("MAX_PAGINAS_LISTADO") or 80)

web = requests.Session()
web.headers.update(UA)


def get(url):
    for i in range(3):
        try:
            r = web.get(url, timeout=40)
            if r.status_code == 200:
                return r.text
            if r.status_code == 404:
                return ""
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    return ""


def texto(h):
    h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", h)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", h)))


def limpio(t):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def ruta(u):
    p = urlparse(u)
    if p.netloc and "femacba.com.ar" not in p.netloc:
        return None
    return p.path.strip("/")


def menu():
    """[(nombre_categoria, nombre_subcategoria|None, url)] desde los links del inicio."""
    pag = get(WEB)
    nombres, links = {}, []
    for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', pag, re.I | re.S):
        u = urljoin(WEB, m.group(1))
        r = ruta(u)
        nombre = limpio(m.group(2))
        if r is None or not r or not nombre or "." in r or "?" in u or NO_CATEGORIA.search(r):
            continue
        partes = r.split("/")
        if len(partes) > 2:
            continue
        if r not in nombres:
            nombres[r] = nombre
            links.append(r)
    salida = []
    for r in links:
        partes = r.split("/")
        if len(partes) == 1:
            subs = [x for x in links if x.startswith(r + "/")]
            if not subs:
                salida.append((nombres[r], None, WEB + r))
        else:
            if partes[0] in nombres:
                salida.append((nombres[partes[0]], nombres[r], WEB + r))
    return salida


def productos_del_listado(url_cat):
    """URLs de productos (.html) del listado, recorriendo sus páginas."""
    vistas, productos, cola = set(), [], [url_cat]
    base = ruta(url_cat)
    while cola and len(vistas) < MAX_PAGINAS:
        u = cola.pop(0)
        if u in vistas:
            continue
        vistas.add(u)
        pag = get(u)
        for m in re.finditer(r'href="([^"#]+)"', pag):
            v = urljoin(u, H.unescape(m.group(1)))
            r = ruta(v)
            if r is None:
                continue
            if r.endswith(".html") and not NO_CATEGORIA.search(r):
                if v not in productos:
                    productos.append(v)
            elif r == base and "?" in v and re.search(r"\d", v.split("?", 1)[1]) and v not in vistas:
                cola.append(v)   # páginas siguientes del mismo listado
    return productos


def fotos_de(pag):
    og = re.search(r'property="og:image" content="([^"]+)"', pag)
    carpeta = re.search(r"Model/Product/(\d+)/", og.group(1)) if og else None
    if not carpeta:
        return [og.group(1)] if og else []
    nums = []
    for f in re.findall(rf"Model/Product/{carpeta.group(1)}/([^\"'\s)>]+?\.(?:jpe?g|png|webp)(?:\.webp)?)", pag, re.I):
        if f not in nums and not f.startswith("thumb_"):
            nums.append(f)
    return [f"{WEB}mods/html/fil/Model/Product/{carpeta.group(1)}/{f}" for f in nums][:8]


def main():
    bl = sync.BaseLinker(os.environ["BL_TOKEN"])
    inv = int(os.environ.get("BL_INVENTARIO") or 61608)
    skus = set()
    for p in bl.catalogo(inv).values():
        s = (p.get("sku") or "").strip()
        if s:
            skus.add(re.sub(r"#FEMA$", "", s, flags=re.I).upper())
    sync.log(f"SKU FEMA en BaseLinker: {len(skus)}")

    cats = menu()
    sync.log(f"Categorías/subcategorías en la web: {len(cats)}")
    if not cats:
        raise SystemExit("No encontré el menú de categorías en la web de FEMA")

    por_producto = {}     # url producto -> [(cat, sub)]
    for cat, sub, u in cats:
        lista = productos_del_listado(u)
        sync.log(f"{cat} > {sub or '-'}: {len(lista)} productos")
        for p in lista:
            por_producto.setdefault(p, [])
            if (cat, sub) not in por_producto[p]:
                por_producto[p].append((cat, sub))

    resultado, puntaje, descartadas = {}, {}, []
    token = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-\.]*[A-Za-z0-9]|[A-Za-z0-9]")
    for i, (u, ubic) in enumerate(por_producto.items(), 1):
        pag = get(u)
        if not pag:
            continue
        encontrados = {t.upper() for t in token.findall(texto(pag))} & skus
        if not encontrados:
            continue
        # El código "fuerte" es el que figura en el link, el título o el encabezado de la página.
        # Hay páginas con listas largas de códigos (equivalencias, relacionados): ahí solo vale el fuerte.
        cabecera = " ".join([u] + re.findall(r"(?is)<title[^>]*>(.*?)</title>", pag) + re.findall(r"(?is)<h1[^>]*>(.*?)</h1>", pag))
        cab = texto(cabecera).replace(".html", " ").replace("/", " ")
        en_cabecera = {t.upper() for t in token.findall(cab.replace("-", " ") + " " + cab)} & encontrados
        if en_cabecera:
            elegidos, nivel = en_cabecera, 2
        elif len(encontrados) <= 3:
            elegidos, nivel = encontrados, 1
        else:
            descartadas.append((u, len(encontrados)))
            continue
        fotos = fotos_de(pag)
        # la ubicación más específica primero (con subcategoría)
        ubic = sorted(ubic, key=lambda x: x[1] is None)
        for s in elegidos:
            if puntaje.get(s, 0) >= nivel:
                continue
            puntaje[s] = nivel
            resultado[s] = {"categoria": ubic[0][0], "subcategoria": ubic[0][1], "otras": [list(x) for x in ubic[1:]],
                            "url": u, "fotos": fotos, "codigo_en_titulo": nivel == 2}
        if i % 200 == 0:
            sync.log(f"Productos de la web revisados: {i}/{len(por_producto)} | SKU vinculados: {len(resultado)}")

    os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
    json.dump(resultado, open(SALIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump([[c, s, u] for c, s, u in cats], open("datos_wix/fema_web_menu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for u, n in descartadas:
        sync.log(f"Página con {n} códigos sin ninguno en el título, no se usa: {u}")
    sync.log(f"Listo: {len(por_producto)} productos en la web | {len(resultado)} SKU del inventario vinculados a una categoría")


if __name__ == "__main__":
    main()
