"""Solo lectura: cuántos productos de Abasto Market tienen texto, ficha técnica y resumen, por proveedor,
y qué hay en Base (descripción y características) para completar los que no."""
import collections, os, re
from sync import BaseLinker, log
from woo_catalogo import INVENTARIOS, Woo, inventario_bl

limpio = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h or "")).strip()
bl, woo = BaseLinker(os.environ["BL_TOKEN"]), Woo()
web = collections.defaultdict(dict)
for p in woo.todos("/products", "id,sku,name,description,short_description,images,categories,tags", status="publish"):
    s = (p["sku"] or "").strip().upper()
    d = p["description"] or ""
    intro = limpio(re.split(r"<h2|<table", d)[0])
    web[s.rsplit("#", 1)[-1]][s] = dict(n=p["name"], intro=len(intro), filas=len(re.findall(r"<tr", d)), uso="Dónde se usa" in d,
        corta=len(limpio(p["short_description"])), foto=len(p["images"]), rep=any(c["name"] == "Repuestos" for c in p["categories"]))
for prov, w in web.items():
    v = list(w.values()); c = lambda f: sum(map(bool, map(f, v)))
    log(f"{prov}: {len(v)} | con texto {c(lambda x: x['intro'] > 30)} | ficha 1+ {c(lambda x: x['filas'])} | ficha 3+ {c(lambda x: x['filas'] >= 3)} | uso {c(lambda x: x['uso'])} | resumen {c(lambda x: x['corta'])} | "
        f"sin nada {c(lambda x: not x['filas'] and x['intro'] <= 30)} | repuestos {c(lambda x: x['rep'])}, repuestos sin nada {c(lambda x: x['rep'] and not x['filas'] and x['intro'] <= 30)} | título repetido {len(v) - len({x['n'] for x in v})}")
for prov in INVENTARIOS:
    cat, inv = inventario_bl(bl, prov)
    if not inv: continue
    en = [k for k in web.get(prov, {}) if k in cat]; n = collections.Counter(); ej = []
    ids = [int(cat[k][0]) for k in en]
    for a in range(0, len(ids), 100):
        d = bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": ids[a:a + 100]})
        for p in (d.get("products") or {}).values():
            t = p.get("text_fields") or {}
            w = web[prov].get((p.get("sku") or "").strip().upper()) or {}
            desc, feat = limpio(t.get("description")), t.get("features") or {}
            pobre = w and w["filas"] < 3 and w["intro"] <= 30
            n["desc 80+"] += len(desc) >= 80; n["caract 1+"] += len(feat) >= 1; n["caract 3+"] += len(feat) >= 3
            n["ean"] += bool(p.get("ean")); n["peso"] += float(p.get("weight") or 0) > 0; n["medidas"] += float(p.get("height") or 0) > 0
            n["marca"] += bool(p.get("manufacturer_id")); n["pobres en la web"] += bool(pobre)
            n["pobres con dato en Base"] += bool(pobre and (len(desc) >= 80 or len(feat) >= 3))
            if len(ej) < 2 and pobre: ej.append((p.get("sku"), w["n"][:60], desc[:160], list(feat.items())[:4]))
    log(f"BASE {prov} ({len(en)}): {dict(n)} | ejemplos {ej}")
