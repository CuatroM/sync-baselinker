"""Carga en Abasto Market la descripción, la ficha técnica y el resumen para Google de cada producto (woo_textos.py).
Parte de la copia original (rama web-textos-original). Solo toca descripción y descripción corta: nunca precio, stock, fotos ni títulos.
Si alguien cambió a mano la descripción de un producto, ese producto no se toca.
DRY_RUN=1 no escribe | GRUPO = listos (no dependen de la lectura de FEMA) | todos | LIMITE | MINUTOS"""
import collections, concurrent.futures, html, json, os, re, threading, time

import woo_textos as wt
from sync import log
from woo_catalogo import Woo

dry, lim = os.environ.get("DRY_RUN", "1") != "0", int(os.environ.get("LIMITE") or 0)
fin, grupo = time.time() + 60 * int(os.environ.get("MINUTOS") or 300), os.environ.get("GRUPO") or "listos"
orig = json.load(open("web_textos.json", encoding="utf-8"))
fema = wt.cargar_fema()
pend = set(json.load(open("pendientes_fema.json"))) if grupo == "listos" else set()
wt.aprender(orig)
norm = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).strip()
woo, cuenta, traba = Woo(), collections.Counter(), threading.Lock()
vivo = {p["id"]: p for p in woo.todos("/products", "id,sku,description,short_description", status="publish")}
plan = []
for p in orig:
    v = vivo.get(p["id"])
    if not v or v["sku"] != p["sku"]:
        cuenta["ya no está o cambió el código"] += 1; continue
    if p["sku"].split("#")[0].upper() in pend and p["sku"].upper().endswith("#FEMA"):
        cuenta["espera la ficha de FEMA"] += 1; continue
    d, r = wt.armar(p, fema.get(p["sku"].split("#")[0].upper()))
    if norm(v["description"]) == norm(d) and norm(v["short_description"]) == norm(r):
        cuenta["ya estaba al día"] += 1; continue
    if norm(v["description"]) != norm(p["d"]) and norm(v["description"]) != norm(d) and os.environ.get("REGENERAR") != "1":
        cuenta["editado a mano, no se toca"] += 1; continue
    plan.append({"id": p["id"], "description": d, "short_description": r})
plan = plan[:lim] if lim else plan
log(f"{'SIMULACIÓN' if dry else 'REAL'} | a cargar {len(plan)} | {dict(cuenta)}")


def lote(l):
    if time.time() > fin:
        with traba: cuenta["pendientes por tiempo"] += len(l)
        return
    r = woo.pedir("POST", "/products/batch", json={"update": l}, params={"_fields": "update"})
    ok = [x for x in (r.json().get("update") or []) if not x.get("error")] if r is not None and r.status_code == 200 else []
    with traba:
        cuenta["cargados"] += len(ok); cuenta["con error"] += len(l) - len(ok)
        if cuenta["cargados"] // 1000 != (cuenta["cargados"] - len(ok)) // 1000: log(str(dict(cuenta)))
    if not ok: log(f"lote con error: {r.status_code if r is not None else 'sin respuesta'} {r.text[:200] if r is not None else ''}")


if not dry:
    with concurrent.futures.ThreadPoolExecutor(2) as ex:
        list(ex.map(lote, [plan[i:i + 40] for i in range(0, len(plan), 40)]))
log(f"Listo: {dict(cuenta)}")
