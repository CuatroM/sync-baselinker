"""
CARISIO: deja la galería sin fotos con datos de contacto (la web escrita en las placas de Carisio).
Galería nueva = portada en fondo blanco + las 2 infografías ya subidas + (si hay) una segunda foto en fondo blanco.
Las fotos de la web con textos se sacan. Lista: datos/portadas_carisio.json. Imágenes: rama "infografias", carpeta blanco_carisio/.
Saltea: frenadas por ML (under_review), de catálogo, con variantes y las ya hechas (datos/portadas_carisio_hechas.json).
DRY_RUN=1 (por defecto): solo muestra qué haría.
"""
import json
import os
import time

from ml.cliente import ML, log

dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
CARPETA = "infografias"
REG = "datos/portadas_carisio_hechas.json"
L = json.load(open("datos/portadas_carisio.json", encoding="utf-8"))
INF = json.load(open("datos/infografias_subidas.json", encoding="utf-8"))
hechas = json.load(open(REG, encoding="utf-8")) if os.path.exists(REG) else {}
solo = [s.strip() for s in (os.environ.get("SKUS") or "").split(",") if s.strip()]
if solo:
    L = [e for e in L if e["sku"].split("#")[0] in solo or e["item"] in solo]
ml = ML(os.environ.get("ML_CODIGO"))


def subir(ruta):
    datos = open(os.path.join(CARPETA, ruta), "rb").read()
    for intento in range(3):
        up = ml.pedir("POST", "/pictures/items/upload", files={"file": (os.path.basename(ruta), datos, "image/jpeg")})
        if up.status_code in (200, 201):
            return up.json()["id"]
        time.sleep(3 * (intento + 1))
    raise RuntimeError(f"no pude subir {ruta}: {up.status_code} {up.text[:150]}")


n = {"ok": 0, "frenada": 0, "saltada": 0, "error": 0}
log(f"{len(L)} publicaciones | {'SIMULACIÓN' if dry else 'REAL'}")
for k, e in enumerate(L, 1):
    iid = e["item"]
    pre = f"[{k}/{len(L)}] {iid} {e['sku']}"
    if iid in hechas:
        n["saltada"] += 1; log(f"{pre} | OMITIDA: ya hecha"); continue
    r = ml.pedir("GET", f"/items/{iid}", params={"attributes": "id,status,sub_status,pictures,variations,catalog_listing"})
    if r.status_code != 200:
        n["error"] += 1; log(f"{pre} | ERROR al leer {r.status_code}"); continue
    it = r.json()
    estado = f"{it.get('status')}/{','.join(it.get('sub_status') or [])}"
    if it.get("status") not in ("active", "paused") or "forbidden" in estado:
        n["frenada"] += 1; log(f"{pre} | FRENADA ({estado}): no se puede cambiar"); continue
    if it.get("catalog_listing") or it.get("variations"):
        n["saltada"] += 1; log(f"{pre} | OMITIDA: catálogo o variantes"); continue
    pics = [p["id"] for p in it.get("pictures") or []]
    # infografías: se vuelven a subir desde sus archivos (ML cambió los IDs de las fotos al desenfocarlas)
    inf_arch = INF.get(iid, {}).get("archivos") or []
    inf = inf_arch
    plan = ["portada blanca"] + [f"infografía {i + 1}" for i in range(len(inf))] + (["2ª foto blanca"] if e.get("segunda") else [])
    if dry:
        n["ok"] += 1; log(f"{pre} | fotos {len(pics)} -> {len(plan)}: {', '.join(plan)}"); continue
    try:
        nuevas = [subir(e["portada"])] + [subir(x) for x in inf_arch] + ([subir(e["segunda"])] if e.get("segunda") else [])
        p = ml.put(f"/items/{iid}", {"pictures": [{"id": x} for x in nuevas]})
        if p.status_code not in (200, 201):
            n["error"] += 1; log(f"{pre} | ERROR ML {p.status_code} {p.text[:200]}"); continue
        hechas[iid] = {"sku": e["sku"], "fotos": nuevas}
        n["ok"] += 1; log(f"{pre} | LISTO fotos {len(pics)} -> {len(nuevas)}")
    except Exception as ex:
        n["error"] += 1; log(f"{pre} | ERROR {ex}")
    time.sleep(0.3)
if not dry:
    json.dump(hechas, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log(f"Resumen: {'se cambiarían' if dry else 'cambiadas'} {n['ok']} | frenadas por ML {n['frenada']} | omitidas {n['saltada']} | errores {n['error']}")
