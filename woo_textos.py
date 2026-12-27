"""Textos de Abasto Market: descripción, ficha técnica y resumen para Google de cada producto.

- Conserva los textos y las fichas que ya eran propios del producto; reemplaza las frases repetidas en decenas de productos.
- La ficha suma, en este orden: lo que ya tenía, los renglones de la web de FEMA y lo que dice el propio título.
- No inventa: lo que no figura en ninguna fuente no se pone. Los repuestos piden confirmar el modelo antes de comprar.
"""
import collections, html, json, os, re

from woo_catalogo import plano
from woo_textos_def import BOLSOS, EQUIPOS, MACH, MAQUINAS, NOMBRE_J, PIEZAS

e = lambda x: html.escape(str(x), quote=False)
sin = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h or ""))).strip()
MARCAS = re.compile(r"(?<![\w])(FEMA|DUCA|Bosch|WEG|Norton|Versa Max|Versa|Black Jack|Tekbond|Weber|Mapei|Delfabro|Carisio|Torreon|VTB|Adv3|Lacatus|Ekron|Tacsa|Pampero|Vanguard|Pruner|Isolant|Isover|Airon|Power|Rucci|Castel Garden|Steel House|Carborundum|Skora|Ribot|Trendy|Oreiro|Discovery|Head)(?![\w])")
MAQ = re.compile(r"(?<![\w])(Honda|Stihl|Husqvarna|Echo|Poulan|Briggs ?&? ?Stratton|B&S|Briggs|Kohler|Loncin|Stiga|Castor|Castel(?: Garden)?|Hüter|Huter|MTD|Mtd|Murray|AYP|Ayp|Ducati|DUCA|FEMA|Mitsubishi|Robin|Yamaha|Lifan|Tecumseh|Oleo ?Mac|Efco|Shindaiwa|Jonsered|McCulloch|Ariens|Makita|Dewalt|DeWalt|Walbro|Wal|Kawasaki|Subaru|Villa|Lombardini|Craftsman|Snapper|John Deere|Z-Beast)(?![\w])")
MODELO = re.compile(r"(?<![\w/])((?:GXV?H?|GCV?|GSV|GC|G|BC|DBC|FS|MS|TS|BR|SP|DPW|SPB|WB|WL|EG|EB|EM|CPM|JPC|KM|HT|HS|IGBT) ?-?\d{2,4}(?:[A-Z]{0,2})?(?:-\d+)?)(?![\w,]*(?:mm|\"|kg| HP))")
NUM = r"\d+(?:\.\d{3})*(?:[.,]\d+)?"
GENERICAS = set()
FUERA = re.compile(r"^(iva|precio|stock|c[oó]digo|sku|ean|consult|garant|envio|env[ií]o|direcci[oó]n|descuento|bonific|descripci[oó]n|nombre|producto|art[ií]culo|observaciones?|c[oó]d)", re.I)
BOSCH = re.compile(r"^(06\d{2}[0-9A-Z]{4,6}(-\d+)?|26\d{8}|26\d{2}[0-9A-Z]{6}|1600A\w+|F016\w+)#", re.I)


def tipo(n, cats):
    n = re.sub(r"^((paquete|caja|pack|juego|set) (con|de|x) )?\d+ ?(x|u\b|un\b|unidades|piezas|uds?\b)?\.? ?(de |con )?(?=[a-z])", "", plano(n)).strip() or plano(n)
    rep = "Repuestos" in cats
    lista = PIEZAS if rep else BOLSOS if "Bolsos, bazar y regalos" in cats else EQUIPOS
    for rx, t, d in lista:
        if rx.search(n):
            return t, d
    return None, None


def del_titulo(n, cats, t, rep):
    f = collections.OrderedDict()
    x = re.sub(r"(?<=\d)\s*''", '"', n)
    if rep:
        maqs = list(dict.fromkeys(re.sub(r"^Mtd$", "MTD", re.sub(r"^Ayp$", "AYP", m)) for m in MAQ.findall(x)))
        maqs = [m for m in maqs if m != "Wal"]
        mods = list(dict.fromkeys(re.sub(r"^([A-Z]+)[ -]?(\d)", r"\1\2", m) for m in MODELO.findall(x)))
        resto = plano(x).split(" ", 1)[-1]
        m = next((b for a, b in MAQUINAS if a.search(resto) and b not in plano(t or "")), "")
        if m or maqs or mods:
            m = m or ("equipos" if maqs and not mods else "")
            v = " ".join(y for y in (m, " / ".join(maqs[:3]), ", ".join(mods[:4])) if y)
            f["Para"] = v[0].upper() + v[1:]
    else:
        g = lambda rx: re.search(rx, x, re.I)
        eq = {"Mecha", "Disco", "Disco abrasivo", "Disco de fibra", "Disco de corte", "Disco flap", "Disco de lija", "Lija", "Sierra copa", "Fresa", "Puntas para atornillar", "Tornillo", "Remache", "Clavos y grapas", "Accesorio", "Hoja de corte", "Cincel"}
        if t not in eq:
            m = g(rf"(?<![\w,.])({NUM}(?:/\d)?) ?(HP|CV|kVA|kW|W)\b")
            if m: f["Potencia"] = f"{m[1]} {dict(hp='HP', cv='CV', kva='kVA', kw='kW', w='W')[m[2].lower()]}"
            m = g(r"(?<![\w,.])(12|18|20|24|36|40|110|220|380|400)(?: ?/ ?(220|380|440|660))? ?(?:V|Volts?)\b")
            if m: f["Tensión"] = m[1] + (f"/{m[2]}" if m[2] else "") + " V"
            m = g(rf"(?<![\w,.])(\d{{2,4}}(?:[.,]\d)?) ?cc\b")
            if m: f["Cilindrada"] = m[1] + " cc"
            m = g(rf"(?<![\w,.])({NUM}) ?rpm\b")
            if m: f["Velocidad"] = m[1] + " RPM"
            m = g(rf"(?<![\w,.])({NUM}) ?(?:L|Lts?|Litros?)\b(?! ?/ ?min| por)")
            if m and t not in ("Material eléctrico", "Motor eléctrico", "Motor a explosión", "Generador"): f["Capacidad"] = m[1] + " litros"
            m = g(rf"(?<![\w,.])({NUM}) ?(?:Tn|Ton|Toneladas?)\b")
            if m: f["Capacidad"] = m[1] + (" tonelada" if m[1] == "1" else " toneladas")
            m = g(rf"(?<![\w,.])({NUM}) ?bar\b")
            if m: f["Presión"] = m[1] + " bar"
        m = g(rf"(?<![\w,.])({NUM}) ?(kg|g|gr)\b\.?")
        if m and {"Materiales", "Adhesivos y pinturas", "Soldadura", "Pinturas", "Ferretería"} & set(cats):
            f["Contenido"] = f"{m[1]} {'kg' if m[2].lower() == 'kg' else 'g'}"
        elif m and m[2].lower() == "kg" and "Movimiento de carga" in cats and t != "Malacate" and len(set(re.findall(r"(\d[\d.,]*) ?kg", x, re.I))) == 1:
            f["Capacidad de carga"] = m[1] + " kg"
        m = g(r"(?<![\w])(?:G|Grano |Gr\.? ?)(\d{2,4})\b(?! ?mm)")
        if m and t in ("Disco", "Disco abrasivo", "Disco de fibra", "Disco de lija", "Lija", "Disco flap", "Piedra abrasiva"): f["Grano"] = m[1]
    a, u = r"(?:\d+(?:[.,]\d+)?(?: ?\d?/\d+)?|\d+/\d+)", r'(?:mm|cm|m|mts?|metros)\b|"'
    m = re.search(rf"(?<![\w,./])(?:Ø ?)?({a})(?: ?({u}))? ?[xX] ?({a})(?: ?({u}))?(?: ?[xX] ?({a})(?: ?({u}))?)?", x)
    if m and (m[2] or m[4] or m[6]) and not re.search(r"\d ?[xX] ?\d+ ?(u|un|unidades)\b", m[0]):
        f["Medidas"] = re.sub(r"\s*[xX]\s*", " x ", m[0]).strip(" .")
    else:
        m = re.search(rf"(?<![\w,./-])(?<!\d )Ø? ?({NUM}(?: ?[./]?\d+/\d+)?|\d+/\d+) ?(mm|cm|\"|Mm|MM)(?!\w)", x)
        if m: f["Medida"] = f"{m[1].strip()}{'' if m[2] == chr(34) else ' '}{m[2].lower()}"
    m = re.search(r"(?:\(x ?|\bx ?|pack (?:de |x )|caja (?:con |de |x )|paquete (?:con |de )|juego x |set x ?)(\d+) ?(u\b|un\b|unidades|piezas|pzas?|uds)?(?! ?(?:kg|gr?|mm|cm|mts?|m|l|lts?|ml|cc|\"|\d|[.,]\d))", x, re.I)
    if m and (m[2] or re.match(r"\(|pack|caja|paquete|juego|set", m[0], re.I)): f["Presentación"] = f"{m[1]} {'piezas' if (m[2] or '').lower().startswith('p') else 'unidades'}"
    return f


def de_fema(l):
    """Renglones "Clave: valor" de la página del producto en la web de FEMA."""
    f, libres = collections.OrderedDict(), []
    for r in l or []:
        r = re.sub(r"\s+", " ", r).strip(" .•-*")
        if "$" in r or re.search(r"https?:|whats|suscrib|descuento|@", r, re.I):
            continue
        m = re.match(r"^([^:=]{2,38})\s*[:=]\s*(.{1,140})$", r)
        if m and not re.match(r"^\d", m[1]):
            k, v = m[1].strip(), m[2].strip(' :"').replace('"""', '"').strip()
            if FUERA.match(plano(k)) or FUERA.match(k) or not v or v in ("-", "0"):
                continue
            k = {"cap": "Capacidad", "cap.": "Capacidad", "obs": "Observaciones", "obs.": "Observaciones", "diametro": "Diámetro", "rpm": "Velocidad", "volts": "Tensión", "voltaje": "Tensión", "n cil": "", "mt": "", "hp": "", "carcaza": "Carcasa", "presion maxima": "Presión máxima", "proteccion": "Protección", "composicion": "Composición", "aislacion": "Aislación", "altura maxima": "Altura máxima", "vel. motor": "Velocidad del motor"}.get(plano(k), k)
            if not k:
                continue
            f.setdefault(k[0].upper() + k[1:] if not k.isupper() else k.capitalize(), v)
        elif 12 <= len(r) <= 220:
            libres.append(r)
    return f, libres


SINON = {"voltaje": "tension", "tension nominal": "tension", "voltios": "tension", "tension (v)": "tension", "voltaje (v)": "tension", "potencia (w)": "potencia", "potencia nominal": "potencia", "motor": "potencia", "volumen": "capacidad",
         "capacidad de tanque": "capacidad", "tanque": "capacidad", "rpm": "velocidad", "velocidad de giro": "velocidad", "medida": "medidas", "dimensiones": "medidas", "tamano": "medidas", "diametro": "medidas", "largo": "medidas",
         "cantidad de piezas": "presentacion", "unidades por pack": "presentacion", "piezas": "presentacion", "contenido neto": "contenido", "compatibilidad": "para", "compatible con": "para", "granulometria": "grano", "variante": "medidas", "capacidad de carga": "capacidad",
         "modelo compatible": "para", "aplicacion": "para", "capacidad del tanque": "capacidad"}
canon = lambda k: SINON.get(plano(k), plano(k))


def corta(t, n):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0].rstrip(" ,.;:-(/") + "…"


USO = {"Construcción": "Obras, refacciones y corralones", "Campo y jardín": "Jardines, parques, quintas y campo", "Compresores": "Talleres mecánicos, gomerías, pintura e industria", "Herramientas eléctricas": "Talleres, obras, carpinterías y hogar",
       "Herramientas manuales": "Talleres, obras, mantenimiento y hogar", "Abrasivos y corte": "Herrerías, carpinterías, talleres y obras", "Soldadura": "Herrerías, talleres metalúrgicos y montajes", "Movimiento de carga": "Depósitos, talleres, industria y logística",
       "Energía y generadores": "Obras, comercios, campo, industria y hogar", "Bombas de agua": "Viviendas, riego, campo e industria", "Taller": "Talleres mecánicos, gomerías e industria", "Ferretería": "Obras, talleres, mantenimiento y hogar",
       "Plomería y gas": "Instalaciones de agua, gas y desagüe en viviendas y comercios", "Electricidad e iluminación": "Hogar, talleres, comercios y obras", "Seguridad": "Obras, industria, talleres y campo", "Adhesivos y pinturas": "Obras, talleres y hogar", "Hogar y aire libre": "Hogar, quincho, pileta y camping",
       "Repuestos": "Talleres de servicio técnico y mantenimiento de equipos"}


def tabla(d):
    return [(sin(a), sin(b)) for a, b in re.findall(r"<tr>\s*<th[^>]*>(.*?)</th>\s*<td>(.*?)</td>", d or "", re.S)]


def aprender(productos):
    """Frases de introducción repetidas en más de 3 productos: son de relleno."""
    c = collections.Counter(intro_de(p["d"]) for p in productos)
    GENERICAS.update(k for k, v in c.items() if k and v > 3)


def intro_de(d):
    m = re.match(r"\s*<p>(.*?)</p>", d or "", re.S)
    return sin(m[1]) if m else ""


def coincide(l, titulo, cod):
    """La web de FEMA tiene páginas con la ficha de otro producto: vale solo si figura el código o una palabra propia del nombre."""
    t = plano(" ".join(l))
    if re.search(rf"c.digo\s*:\s*{re.escape(plano(cod))}\b", t):
        return True
    pal = {x[:5] for x in re.findall(r"[a-z]{4,}", plano(titulo))} - {"fema", "duca", "norto", "bosch", "weber", "mapei", "para", "acero", "alumi", "plast", "gris", "negro", "blanc", "mango", "litro", "metal", "caja"}
    return bool(pal & {x[:5] for x in re.findall(r"[a-z]{4,}", t)})


def util(x, titulo):
    """Renglón suelto que agrega algo: no repite el título ni viene con letras perdidas."""
    a, b = set(re.findall(r"\w{3,}", plano(x))), set(re.findall(r"\w{3,}", plano(titulo)))
    if not x[:1].isupper() or len(re.findall(r"\b(de|del|para|con|y|en|que|ideal|la|el)\b", x)) < 2 or re.search(r"\d ?[xX] ?\d.*\bcj ?\d", x):
        return False
    return len(x) >= 25 and len(a - b) >= 4 and len(a & b) / max(1, len(a)) < .6 and not re.search(r"[a-z]cin\b|[A-Z]CIN\b|\ufffd|\w\?\w|\b(fcil|rpido|mximo|mnimo|tcnica|elctric\w*|diseado|tamao)\b", x)


def armar(p, fema=None):
    n, cats = re.sub(r"\s+", " ", html.unescape(p["n"])).strip(), [c[1] for c in p["c"]]
    rep = "Repuestos" in cats
    jya = "Bolsos, bazar y regalos" in cats
    t, d = tipo(n, cats)
    if jya and t in ("Bolso", "Botella o vaso", "Gorro o sombrero", "Accesorio de abrigo", "Billetera", "Neceser", "Artículo de bazar", "Accesorio de mate", "Organizador", "Accesorio", "Indumentaria", "Artículo de librería", "Perfumería"):
        t = next((b for a, b in NOMBRE_J if a.search(plano(n))), t)
    if rep and t in ("Material para construcción", "Lija", "Hoja de sierra", "Cincel", "Bocallave", "Instrumento de medición"):
        rep = False
    cod = re.sub(r"#.*$", "", p["sku"])
    lineas = (fema or {}).get("l") or []
    web, libres = de_fema(lineas if coincide(lineas, n, cod) else [])
    pn = set(re.findall(r"\w+", plano(n)))
    web = {k: v for k, v in web.items() if re.match(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]", k) and "?" not in k + v and len(k.split()) <= 5 and not (len(k.split()) > 1 and len(set(re.findall(r"\w+", plano(k))) & pn) * 2 >= len(k.split()))}
    libres = [x for x in (y.lstrip("?¿•·- ").strip() for y in libres) if util(x, n)]
    filas, vistos = [], set()

    def poner(k, v):
        k, v = k.strip(" •*-:"), re.sub(r"\s+", " ", str(v)).strip(" •")
        v = v[:-1] if re.search(r"[a-z0-9]\.$", v) and v.count(".") == 1 or re.search(r"(cm|mm|kg)\.$", v, re.I) else v
        v = v.lower() if len(re.findall(r"[A-ZÁÉÍÓÚÑ]{4,}", v)) >= 1 and v.isupper() and len(v) > 8 and " " in v and plano(k) not in ("modelo", "marca", "codigo", "para") else v
        c = canon(k)
        if not k or not v or c in vistos or plano(v) in ("-", "no aplica", "n/a") or FUERA.match(plano(k)) and plano(k) != "observaciones":
            return
        vistos.add(c); vistos.add(plano(k)); filas.append((k, v))
    viejas = tabla(p["d"])
    marca = next((v for k, v in viejas if plano(k) == "marca"), "") or ("Bosch" if BOSCH.match(p["sku"]) else "")
    if not marca and not rep:
        m = MARCAS.search(n); marca = m[1].replace("Adv3", "ADV3") if m else ""
    if not marca and rep:
        m = re.search(r"(?<!\w)(Bosch|Norton|Weber|Mapei|Tekbond|WEG)(?!\w)", n); marca = m[1] if m else ""
    if t and not any(plano(k) in ("tipo", "tipo de producto") for k, _ in viejas):
        poner("Tipo", t)
    if marca: poner("Marca", marca)
    for k, v in viejas: poner(k, v)
    for k, v in web.items(): poner(k, v)
    for k, v in del_titulo(n, cats, t, rep).items(): poner(k, v)
    dic = {canon(k): v for k, v in filas}
    # --- introducción
    vieja = intro_de(p["d"])
    vieja = re.sub(r"\s*¡?\s*compr[aá] (ya|ahora)!?!?", "", vieja, flags=re.I).strip()
    vieja = re.split(r"\s*(?:FICHA T[EÉ]CNICA|Ficha t[eé]cnica|CARACTER[IÍ]STICAS)\b", vieja)[0].strip()
    vieja = re.sub(r"^[A-ZÁÉÍÓÚÑ0-9 \"'/.,()°xX+&-]{12,}? - (?:Black Jack|Versa Max|[\w&]+) (?=[A-ZÁÉÍÓÚ])", "", vieja)
    if len(vieja) > 355: vieja = vieja[:355].rsplit(". ", 1)[0].rstrip(".") + "." if ". " in vieja[:355] else corta(vieja, 350)
    if re.search(r"(\.\.\.|…)$", vieja): vieja = vieja.rstrip(".… ").rsplit(".", 1)[0].strip() + "." if "." in vieja.rstrip(".… ") else ""
    propia = vieja if vieja and vieja not in GENERICAS and len(vieja) >= 40 and not re.search(r"\$|\bIVA\b|Precio", vieja) and not re.search(r"[A-ZÁÉÍÓÚÑ]{4,} [A-ZÁÉÍÓÚÑ]{4,}", vieja[40:]) else ""
    if propia:
        intro = propia
    else:
        s = []
        if t and jya:
            s.append(f"{t} {d}.")
            if dic.get("material"): s.append(f"Material: {dic['material'].lower() if len(dic['material']) > 3 else dic['material'].upper()}.")
            if dic.get("medidas"): s.append(f"Medidas: {dic['medidas']}.")
            if dic.get("colores/modelos disponibles"): s.append(f"Colores y modelos: {corta(dic['colores/modelos disponibles'], 90)}.")
        elif t:
            para = f" para {dic['para'][0].lower() + dic['para'][1:] if re.match(r'[A-Z][a-záéíóúñ]+( de [a-z]+| [a-z]+)*( |$)', dic['para']) and not MAQ.match(dic['para']) else dic['para']}" if rep and dic.get("para") else next((f" para {MACH[c]}" for c in cats if rep and c in MACH and MACH[c] not in t.lower()), "")
            verbo = "" if d.startswith("es ") else "que "
            s.append(f"{t}{para}: {d}." if t in ("Accesorio",) or d.startswith(("es ", "se ")) else f"{t}{para} {verbo}{d}.")
        bruto = [x for x in libres if plano(x) != plano(n) and len(x) >= 25]
        if bruto and not rep and len(s) < 2:
            x = bruto[0]; x = x[0].upper() + x[1:]; x = x.capitalize() if x.isupper() else x
            if len(x) <= 180 and plano(x) not in plano(" ".join(s)): s.append(x.rstrip(".") + ".")
        if not rep and not jya:
            datos = [f"{k.lower()}{chr(58) if not re.match(chr(92)+"d", dic[c]) else ""} {dic[c]}" for c, k in (("potencia", "Potencia"), ("tension", "Tensión"), ("cilindrada", "Cilindrada"), ("capacidad", "Capacidad"), ("capacidad de carga", "Capacidad de carga"), ("velocidad", "Velocidad"), ("grano", "Grano"), ("medidas", "Medidas"), ("contenido", "Contenido"), ("presentacion", "Presentación")) if dic.get(c) and len(dic[c]) <= 40 and not (c == "potencia" and not re.search(r"\d ?(hp|cv|w|kw|kva)\b", dic[c], re.I))][:4]
            datos = [y + " V" if re.fullmatch(r"tensión:? [\d/ ]+", y) else y for y in datos]
            datos = [f"{y[13:]} piezas" if re.fullmatch(r"presentación \d+", y) else y for y in datos]
            datos = [y.replace("medidas ", "medida ", 1) if " x " not in y else y for y in datos]
            if datos: x = ", ".join(datos) + "."; s.append(x[0].upper() + x[1:])
        if rep:
            if dic.get("medidas") and len(dic["medidas"]) <= 40: s.append(f"Medida: {dic['medidas']}.")
            s.append("Pasanos el modelo de tu máquina y confirmamos que sea el indicado.")
        if not t:
            u = next((USO[c] for c in cats if c in USO), "")
            s.insert(0, f"{cats[-1]}: consultanos colores, medidas y disponibilidad por WhatsApp." if jya or not u else f"Para usar en {u[0].lower() + u[1:]}.")
        intro = " ".join(s)
    intro = re.sub(r"(?<!\.)\.\.(?!\.)", ".", re.sub(r"\s+", " ", intro)).strip()
    if re.search(r"[A-ZÁÉÍÓÚÑ ]{40,}", intro) and intro == propia: intro = intro.capitalize()
    # --- resumen para Google
    base = plano(n)
    r = n + ". " + (" ".join(x for x in re.split(r"(?<=\.) ", intro) if plano(x).rstrip(".") != base and not x.startswith("Pasanos")))
    if propia and plano(intro).split()[:2] == plano(n).split()[:2]: r = intro
    if len(r) < 120: r += " Envíos a todo el país."
    if len(r) < 135 and rep: r += f" Código {cod}."
    resumen = corta(r, 158)
    # --- descripción
    poner_cod = [(k, v) for k, v in filas] + [("Código", cod)]
    h = f"<p>{e(intro)}</p>"
    resto = [x for x in libres if x not in intro and plano(x) != base and plano(x).rstrip(".") not in plano(intro)][:8]
    if resto and not rep:
        h += "<h2>Detalles</h2><ul>" + "".join(f"<li>{e(x[0].upper() + x[1:].lower() if x.isupper() else x[0].upper() + x[1:])}</li>" for x in resto) + "</ul>"
    h += "<h2>Características técnicas</h2><table><tbody>" + "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in poner_cod) + "</tbody></table>"
    m = re.search(r"<h2[^>]*>\s*Dónde se usa\s*</h2>\s*<p>(.*?)</p>", p["d"] or "", re.S)
    uso = sin(m[1]).rstrip(".") if m else next((USO[c] for c in cats if c in USO), "")
    if uso: h += f"<h2>Dónde se usa</h2><p>{e(uso)}.</p>"
    return h, resumen


def cargar_fema(ruta="fema_web_lineas.json"):
    if not os.path.exists(ruta):
        return {}
    out = {}
    for k, v in json.load(open(ruta, encoding="utf-8")).items():
        cod = next((re.sub(r"^c.digo\s*:\s*", "", x, flags=re.I).strip().upper() for x in v["l"] if re.match(r"c.digo\s*:", x, re.I)), "")
        if k in ("133",) or cod and cod != k.upper():      # la página es de otro producto
            continue
        out[k.upper()] = v
    return out
