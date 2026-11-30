"""ADV3: lee todos los productos de la web (Jumpseller), solo lectura.
Listado /all?page=N y cada página de producto: nombre, código, precio web, fotos, descripción y datos técnicos.
Salida: salida/adv3_web.json y salida/adv3_web.csv."""
import csv
import json
import os
import re
import time

import requests
from bs4 import BeautifulSoup

BASE = "https://www.adv3.com.ar"
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (sync-baselinker; lectura de catálogo)"


def log(m):
    print(time.strftime("[%Y-%m-%d %H:%M:%S]"), m, flush=True)


def get(url):
    for i in range(4):
        try:
            r = S.get(url, timeout=40)
            if r.status_code == 200:
                return r.text
            if r.status_code == 404:
                return ""
            log(f"  {r.status_code} {url}")
        except Exception as e:
            log(f"  error {e} {url}")
        time.sleep(3 * (i + 1))
    return ""


def foto_grande(u):
    u = "https:" + u if u.startswith("//") else u
    u = u.split("?")[0]
    return re.sub(r"/resize/\d+/\d+", "/resize/1200/1200", u) if "/resize/" in u else u


def urls_productos():
    urls = []
    for n in range(1, 40):
        h = get(f"{BASE}/all?page={n}")
        s = BeautifulSoup(h, "html.parser")
        nuevos = []
        for a in s.select("a[href]"):
            href = a["href"].split("?")[0].split("#")[0]
            if href.startswith("/"):
                href = BASE + href
            if not href.startswith(BASE + "/"):
                continue
            slug = href[len(BASE) + 1:]
            if not slug or "/" in slug or slug in ("all", "cart", "customer", "contact", "search", "login") \
                    or slug.startswith(("customer", "cart", "pages", "blog")):
                continue
            if a.find_parent(class_=re.compile(r"product", re.I)) is not None:
                nuevos.append(href)
        antes = len(set(urls))
        urls += nuevos
        log(f"página {n}: {len(set(nuevos))} productos")
        if not nuevos or len(set(urls)) == antes:
            break
    return list(dict.fromkeys(urls))


def leer(url):
    h = get(url)
    if not h:
        return {"url": url, "error": "no se pudo leer"}
    s = BeautifulSoup(h, "html.parser")
    ld = {}
    for sc in s.find_all("script", type="application/ld+json"):
        try:
            j = json.loads(sc.string or "")
        except Exception:
            continue
        for x in (j if isinstance(j, list) else [j]):
            if isinstance(x, dict) and x.get("@type") == "Product":
                ld = x
    h1 = s.find("h1")
    nombre = h1.get_text(" ", strip=True) if h1 else ld.get("name", "")
    texto = s.get_text("\n", strip=True)
    sku = ld.get("sku") or ""
    if not sku:
        m = re.search(r"(?:SKU|C[oó]digo)\s*:?\s*([A-Z0-9][A-Z0-9\-/]{2,})", texto)
        sku = m.group(1) if m else ""
    of = ld.get("offers") or {}
    of = of[0] if isinstance(of, list) and of else of
    try:
        precio = float(of.get("price"))
    except (TypeError, ValueError):
        precio = None
    # fotos: solo las de la galería del producto (no las de productos relacionados, logos, cabecera o pie)
    fotos = []
    imgs = ld.get("image") or []
    for u in ([imgs] if isinstance(imgs, str) else imgs):
        fotos.append(foto_grande(u))
    MALO = re.compile(r"related|relacionad|similar|upsell|cross|recommend|footer|header|logo|navbar|menu|brand", re.I)
    for tag in s.find_all(["img", "a", "source"]):
        u = tag.get("data-src") or tag.get("src") or tag.get("href") or (tag.get("srcset") or "").split(" ")[0]
        if not u or "cdnx.jumpseller.com/adv31/image/" not in u:
            continue
        anc = " ".join(" ".join(a_.get("class") or []) + " " + (a_.get("id") or "") for a_ in tag.parents if a_.name)
        if MALO.search(anc):
            continue
        f = foto_grande(u)
        if f not in fotos:
            fotos.append(f)
    vistos, unicas = set(), []
    for f in fotos:
        m = re.search(r"/image/(\d+)", f)
        k = m.group(1) if m else f
        if k not in vistos:
            vistos.add(k)
            unicas.append(f)
    d = s.select_one(".product-description, #product-description, [itemprop='description'], .description")
    desc = d.get_text("\n", strip=True) if d else (ld.get("description") or "")
    return {"url": url, "nombre": nombre, "sku": sku, "precio_web": precio,
            "disponible": "InStock" in str(of.get("availability", "")), "fotos": unicas[:15],
            "descripcion": desc[:5000], "fotos_ld": len([imgs] if isinstance(imgs, str) else imgs), "marca": (ld.get("brand") or {}).get("name", "") if isinstance(ld.get("brand"), dict) else ""}


def buscar(codigos):
    """Busca cada código en el buscador de la tienda, con y sin espacio (XP5200 / XP 5200)."""
    urls = []
    for c in codigos:
        variantes = {c, re.sub(r"^([A-Z]+)(\d)", r"\1 \2", c), c.replace(" ", "")}
        for q in variantes:
            s = BeautifulSoup(get(f"{BASE}/search/{requests.utils.quote(q)}") or get(f"{BASE}/search?q={requests.utils.quote(q)}"),
                              "html.parser")
            enc = [BASE + a["href"].split("?")[0] if a["href"].startswith("/") else a["href"].split("?")[0]
                   for a in s.select("a[href]") if a.find_parent(class_=re.compile(r"product", re.I)) is not None]
            enc = [u for u in enc if u.startswith(BASE + "/") and "/" not in u[len(BASE) + 1:]]
            log(f"buscar {q!r}: {len(set(enc))} resultados")
            urls += enc
            time.sleep(0.5)
    return list(dict.fromkeys(urls))


def main():
    os.makedirs("salida", exist_ok=True)
    res = []
    cods = [c.strip().upper() for c in (os.environ.get("BUSCAR") or "").replace(",", " ").split() if c.strip()]
    solo = [u.strip() for u in (os.environ.get("URLS") or "").split() if u.strip()]
    if os.environ.get("LISTA"):
        solo += open(os.environ["LISTA"], encoding="utf-8").read().split()
    lista = solo or (buscar(cods) if cods else urls_productos())
    for i, u in enumerate(lista, 1):
        p = leer(u)
        res.append(p)
        log(f"{i:3} {p.get('sku') or '-':14} | {str(p.get('nombre'))[:60]:60} | ${p.get('precio_web')} | {len(p.get('fotos') or [])} fotos")
        time.sleep(0.5)
    json.dump(res, open("salida/adv3_web.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open("salida/adv3_web.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["SKU", "NOMBRE", "PRECIO WEB", "DISPONIBLE", "FOTOS", "URL"])
        for p in res:
            w.writerow([p.get("sku"), p.get("nombre"), p.get("precio_web"), p.get("disponible"), len(p.get("fotos") or []), p.get("url")])
    log(f"Listo: {len(res)} productos | sin SKU {sum(1 for p in res if not p.get('sku'))}")


if __name__ == "__main__":
    main()
