"""
Carga un dato de la ficha técnica (un atributo) en publicaciones puntuales.
ATRIBUTO: nombre como lo muestra ML (p. ej. "Tipo de vehículo") o su ID. VALOR: el valor a poner.
Si el atributo tiene lista de opciones, se usa la opción que coincida; si no coincide ninguna y ML no acepta
texto libre, no se carga y se informan las opciones posibles.
DRY_RUN=1 (por defecto): solo informa.
"""
import os
import unicodedata

from ml.cliente import ML, log


def norm(t):
    return "".join(c for c in unicodedata.normalize("NFD", str(t).lower()) if unicodedata.category(c) != "Mn").strip()


dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
ATR = (os.environ.get("ATRIBUTO") or "").strip()
VAL = (os.environ.get("VALOR") or "").strip()
ids = [x.strip() for x in (os.environ.get("SOLO") or "").split(",") if x.strip()]
ml = ML(os.environ.get("ML_CODIGO"))
log(f"{len(ids)} publicaciones | {ATR} = {VAL} | {'SIMULACIÓN' if dry else 'REAL'}")
cats = {}
for iid in ids:
    it = ml.pedir("GET", f"/items/{iid}", params={"attributes": "id,title,category_id,attributes"}).json()
    cat = it["category_id"]
    if cat not in cats:
        cats[cat] = ml.pedir("GET", f"/categories/{cat}/attributes").json()
    a = next((x for x in cats[cat] if norm(x.get("name")) == norm(ATR) or x.get("id") == ATR.upper()), None)
    pre = f"{iid} ({it['title'][:45]})"
    if not a:
        log(f"{pre}: la categoría {cat} no tiene el dato «{ATR}»"); continue
    actual = next((x.get("value_name") for x in it.get("attributes") or [] if x.get("id") == a["id"]), None)
    opciones = [v["name"] for v in a.get("values") or []]
    elegido = next((v for v in a.get("values") or [] if norm(v["name"]) == norm(VAL)), None) \
        or next((v for v in a.get("values") or [] if norm(VAL) in norm(v["name"])), None)
    libre = a.get("value_type") == "string" and not (a.get("tags") or {}).get("fixed")
    if elegido:
        cuerpo = {"id": a["id"], "value_id": elegido["id"]}; texto = elegido["name"]
    elif libre or not opciones:
        cuerpo = {"id": a["id"], "value_name": VAL}; texto = VAL
    else:
        log(f"{pre}: «{VAL}» no es una opción de ML. Opciones: {', '.join(opciones)}"); continue
    if dry:
        log(f"{pre}: se cargaría {a['name']} = {texto} (hoy: {actual or 'vacío'})"); continue
    r = ml.put(f"/items/{iid}", {"attributes": [cuerpo]})
    log(f"{pre}: {'CARGADO ' + a['name'] + ' = ' + texto if r.status_code in (200, 201) else 'ERROR ' + str(r.status_code) + ' ' + r.text[:200]}")
