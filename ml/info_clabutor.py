"""Datos de las 2 imágenes informativas de Clabutor (ficha técnica + usos), armados con la ficha del catálogo FEMA."""
import re

from ml import fichas_map as fm
from ml.desc_clabutor import ETIQUETAS, _orden

PIE = "6 meses de garantía · Envíos a todo el país"
NO_VA = re.compile(r"^(marca|presentaci[oó]n de venta|producto|c[oó]digo|descripci[oó]n|observaciones|caracter[ií]sticas|detalle|uso|"
                   r"aplicaci[oó]n|compatible|funci[oó]n|tama[nñ]o caja|medidas del embalaje|peso bruto|modelo comercial|nota)", re.I)
ICONOS = [  # (patrón de la etiqueta, ícono)
    (r"potencia|watts|\bhp\b|kva|tensi[oó]n|voltaje|fases|frecuencia|bater|amper|autonom|aliment|consumo el", "rayo"),
    (r"velocidad|rpm|revoluc|giro", "curva"),
    (r"\bpeso|capacidad|carga|kg\)", "peso"),
    (r"presi[oó]n|bar\b|psi|aire|fuerza|impacto", "presion"),
    (r"caudal|litros|contenido|tanque|l/min|gota|agua", "gota"),
    (r"largo|longitud|alcance|recorrido|carrera", "largo"),
    (r"ancho|alto|altura|medida|di[aá]metro|espesor|dimensi|calibre|grano|granulo|tama[nñ]o|apertura|corte|placa|plato|disco|mesa|base", "medida"),
    (r"material|carcasa|composici|terminaci|cuerpo|hoja|alma|estructura|mango|lona", "capas"),
    (r"protecci|aislaci|seguridad|freno", "escudo"),
    (r"combustible|cilindrada|motor|nafta|gas", "llama"),
    (r"mandril|rosca|eje|punta|boquilla|encastre|v[aá]stago|cadena|polos", "herramienta"),
    (r"color|tipo|modelo|l[ií]nea|presentaci", "tipo"),
    (r"piezas|cantidad|unidades|incluye", "caja"),
]
USO_ICONOS = [
    (r"auto|gomer|veh[ií]cul|moto", "auto"),
    (r"jard|campo|agro|vivero|quinta|parque|verde|riego|paisaj|forraj|agr[ií]col|granja|huert", "hoja"),
    (r"pozo|cisterna|tanque|bomba|desagot|agua|piscina|pileta|plomer|sanitari", "gota"),
    (r"constru|obra|alba[nñ]il|techo|muro|cimiento|revoque|hormig|seco|steel|tabique|cielorraso|tinglado", "casco"),
    (r"industri|f[aá]brica|metal|galp[oó]n|dep[oó]sito|empresa|log[ií]stic", "fabrica"),
    (r"hogar|vivienda|casa|domic|oficina|comercio|decoraci", "casa"),
    (r"taller|manten|mec[aá]nic|herrer|electric|reparac|carpinter|servicio", "herramienta"),
    (r"pintur|pintor", "gota"),
    (r"soldad|calor|fundic", "llama"),
]
RELLENO = ["Uso profesional", "Talleres", "Industria", "Hogar"]
CONECTORES = {"de", "del", "con", "para", "y", "e", "x", "a", "en", "-", "·", "/", "+", "sin", "por", "la", "el", "uso"}


def _icono(texto, tabla, defecto):
    for pat, ic in tabla:
        if re.search(pat, texto, re.I):
            return ic
    return defecto


def titulo_corto(f, maximo=40):
    t = re.sub(r"\s+", " ", f.get("titulo") or f.get("nombre") or "").strip()
    marca = (f.get("marca") or "FEMA").strip()
    for m in {marca, "FEMA"}:   # la marca va en el sello de la derecha
        t2 = re.sub(rf"\b{re.escape(m)}\b", "", t, flags=re.I)
        if len(t2.strip()) >= 8:
            t = re.sub(r"\s+", " ", t2).strip()
    if len(t) <= maximo:
        return t
    pal = t.split(" ")
    UNID = re.compile(r"^(rpm|v|w|hp|cv|kw|kva|mm|cm|m|mts|kg|tn|t|l|lts|litros|bar|psi|a|ah|cc|pulg|\"|g|ml|°)$", re.I)
    sacadas = []
    while pal and len(" ".join(pal)) > maximo:
        sacadas.insert(0, pal.pop())
    if sacadas and UNID.match(sacadas[0]) and pal and re.match(r"^[\d.,/x-]+$", pal[-1]):
        pal.pop()   # no dejar un número sin su unidad
    if len(pal) > 3 and re.match(r"^[\d.,/x-]+$", pal[-1]) and pal[-2].lower() in CONECTORES:
        pal = pal[:-2]   # "... Acero Con 3" -> "... Acero"
    while len(pal) > 2 and pal[-1].lower().strip(",.") in CONECTORES:
        pal.pop()
    return " ".join(pal).rstrip(",.-·/")


def filas_ficha(f, maximo=6):
    filas, vistos = [], set()
    specs = [(k, v) for k, v in (f.get("specs") or {}).items()
             if v not in (None, "", "-") and not NO_VA.match(k.strip())]
    for k, v in sorted(specs, key=lambda kv: _orden(kv[0])):
        et = ETIQUETAS.get(k.lower().strip(), k.strip())
        val = str(fm.fmt_valor(v)).strip()
        m = re.match(r"^(.*?)\s*\(([^)]+)\)$", et)
        if m and re.search(r"\d", val) and not re.search(r"[A-Za-zµ°]", val):   # "Peso (kg): 55" -> "Peso: 55 kg"
            et, val = m.group(1), f"{val} {m.group(2)}"
        elif m:
            et = m.group(1)
        if val.lower() in ("si", "sí"):
            val = "Sí"
        elif val.lower() == "no":
            continue
        if re.search(r"embalaje|caja master|bulto", et, re.I):
            continue
        if not et or len(et) > 26 or len(val) > 30 or et.lower() in vistos:
            continue
        vistos.add(et.lower())
        filas.append((_icono(et, ICONOS, "check"), et[:1].upper() + et[1:], val[:1].upper() + val[1:]))
        if len(filas) == maximo:
            break
    return filas


def usos(f):
    rub = f.get("rubros") or fm.RUBROS_FAM.get(f.get("familia")) or (fm.USOS.get(f.get("familia"), ("", ""))[1])
    partes = re.split(r",|;|\by\b|\be\b(?= industria)", rub or "")
    salida, vistos = [], set()
    for p in partes:
        p = p.strip(" .")
        if not p or len(p) > 30:
            continue
        p = p[:1].upper() + p[1:]
        if p.lower() in vistos:
            continue
        vistos.add(p.lower())
        salida.append((_icono(p, USO_ICONOS, "check"), p))
    for p in RELLENO:
        if len(salida) >= 4:
            break
        if p.lower() not in vistos and not any(p.lower() in x[1].lower() for x in salida):
            salida.append((_icono(p, USO_ICONOS, "check"), p))
    return salida[:4]


def es_repuesto(f):
    sp = {k.lower() for k in (f.get("specs") or {})}
    return "código de repuesto" in sp or "repuesto" in (f.get("familia") or "").lower()


def info_de(f, minimo=3):
    """Datos para infografia_clabutor.render, o None si la ficha no alcanza para una placa prolija."""
    if es_repuesto(f):
        return None
    filas = filas_ficha(f)
    if len(filas) < minimo:
        return None
    t = titulo_corto(f)
    return {"sku": f["sku"], "marca": ("FEMA" if (f.get("marca") or "").strip().lower() in ("", "genérica", "generica", "genérico", "generico")
                                         else f["marca"].strip().upper()[:12]), "titulo": t, "titulo2": t,
            "pie": PIE, "ficha": filas, "usos": usos(f)}
