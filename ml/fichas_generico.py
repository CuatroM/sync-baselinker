"""
Mapeo genérico ficha del catálogo -> atributos de Mercado Libre, por nombre:
une cada dato de la ficha ("Potencia", "Peso", "Capacidad", ...) con el atributo de la categoría
de nombre equivalente, y solo lo carga si el valor encaja con el tipo del atributo
(número con unidad permitida, opción de la lista o texto). No inventa: si no encaja, no se usa.
"""
import re
import unicodedata

from ml.fichas_map import nums, fmt

SIN = {   # sinónimos: dato de la ficha -> palabras del nombre del atributo en ML
    "tension": ["voltaje", "tension"], "voltaje": ["voltaje", "tension"], "potencia": ["potencia"],
    "peso": ["peso"], "capacidad": ["capacidad"], "largo": ["largo", "longitud"], "longitud": ["largo", "longitud"],
    "ancho": ["ancho"], "alto": ["alto", "altura"], "altura": ["altura", "alto"], "diametro": ["diametro"],
    "velocidad": ["velocidad"], "cilindrada": ["cilindrada"], "material": ["material"], "color": ["color"],
    "modelo": ["modelo"], "presion": ["presion"], "caudal": ["caudal"], "polos": ["polos"],
    "grado de proteccion": ["grado de proteccion", "proteccion ip"], "tanque": ["capacidad del tanque", "tanque"],
    "contenido": ["volumen", "contenido", "peso neto"], "frecuencia": ["frecuencia"], "fases": ["fases"],
    "peldanos": ["peldanos", "escalones"], "watts": ["potencia"], "cajones": ["cajones"],
}
UNIDADES = {"kg": "kg", "kgs": "kg", "g": "g", "gr": "g", "grs": "g", "mm": "mm", "cm": "cm", "m": "m", "mts": "m",
            "metros": "m", "w": "W", "watts": "W", "kw": "kW", "hp": "hp", "cv": "hp", "v": "V", "volts": "V",
            "l": "L", "lts": "L", "litros": "L", "ml": "mL", "rpm": "rpm", "bar": "bar", "psi": "psi", "cc": "cc",
            "hz": "Hz", "a": "A", "l/min": "L/min", "m³/h": "m³/h", "\"": "\"", "''": "\"", "pulg": "\""}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]+", " ", s).strip()


def _numero_unidad(valor, permitidas):
    m = re.search(r"(\d+(?:[.,]\d+)*)\s*(l/min|m³/h|kgs?|grs?|mm|cm|mts|metros|m|kw|w|watts|hp|cv|volts|v|lts|litros|l|ml|rpm|bar|psi|cc|hz|a|\"|''|pulg)\b",
                  str(valor), re.I)
    if not m:
        return None
    n = nums(m.group(1))
    u = UNIDADES.get(m.group(2).lower())
    if not n or not u:
        return None
    perm = {p.lower(): p for p in permitidas or []}
    if perm and u.lower() not in perm:
        return None
    return f"{fmt(n[0])} {perm.get(u.lower(), u)}"


def candidatos_genericos(f, cat_attrs, ya=()):
    specs = {norm(k): v for k, v in (f.get("specs") or {}).items() if v not in (None, "")}
    out = {}
    for a in cat_attrs:
        aid, nombre = a["id"], norm(a.get("name", ""))
        t = a.get("tags") or {}
        if aid in ya or t.get("read_only") or t.get("hidden") or t.get("fixed") or not nombre:
            continue
        valor = None
        CALIF = ("bateria", "cargador", "carga", "salida", "entrada", "maxim", "minim", "nominal", "neto", "bruto",
                 "embalaje", "paquete", "caja", "hoja", "cabezal", "mango", "cable", "rueda", "motor",
                 "base", "extern", "exterior", "boca de salida", "entrada", "arranque", "pico", "circuito")
        for k, v in specs.items():
            if any(q in nombre and q not in k for q in CALIF):   # "Voltaje de la batería" no es el voltaje del motor
                continue
            if nombre.startswith("tipo") and "tipo" not in k:     # "Tipo de salida" no es "Salida"
                continue
            claves = SIN.get(k, [k])
            exacto = k in ("material", "color", "modelo", "marca")   # evitar "material de las ruedas", etc.
            if any(c == nombre or (not exacto and len(c) > 4 and c in nombre and len(nombre) - len(c) <= 14) for c in claves):
                valor = v
                break
        if valor is None:
            continue
        vt = a.get("value_type")
        if vt == "number_unit":
            v = _numero_unidad(valor, [u["id"] for u in a.get("allowed_units") or []])
        elif vt == "number":
            n = nums(valor)
            v = fmt(n[0]) if n else None
        elif vt in ("list", "boolean"):
            ops = {norm(o["name"]): o["name"] for o in a.get("values") or []}
            v = ops.get(norm(valor))
            if v is None and vt == "boolean":
                v = {"si": ops.get("si"), "no": ops.get("no")}.get(norm(valor))
        else:   # string
            v = str(valor).strip() if len(str(valor)) <= 60 else None
        MEDIDA = ("voltaje", "tension", "peso", "potencia", "capacidad", "presion", "altura", "distancia", "diametro",
                  "largo", "ancho", "caudal", "velocidad", "cilindrada")
        if v and any(m in nombre for m in MEDIDA) and not any(ch.isdigit() for ch in str(v)):
            v = None                                              # "SI" no es un voltaje
        if v:
            out[aid] = v
    return out
