"""Títulos legibles a partir de los nombres abreviados de Base ("CARBURADOR MOTOS. FEMA P/MOTOR" -> "Carburador Motosierra FEMA para Motor")."""
import collections
import functools
import glob
import json
import re
import unicodedata

MAX = 90


def plano(t):
    return unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower().strip()


# Abreviatura (en mayúsculas, sin punto) -> palabra. Solo se aplica si en el nombre termina en punto.
CON_PUNTO = {
    "AUTOPERF": "Autoperforante", "CAB": "Cabeza", "HIDROLA": "Hidrolavadora", "HIDROLAV": "Hidrolavadora", "COMBUS": "Combustible", "COMB": "Combustible",
    "COMPR": "Compresor", "COMPRE": "Compresor", "ACEL": "Acelerador", "ACELER": "Acelerador", "ACELERA": "Acelerador", "ELECTROBO": "Electrobomba",
    "ELECTROB": "Electrobomba", "SOLDA": "Soldadora", "SOLD": "Soldadora", "SUMER": "Sumergible", "SUMERG": "Sumergible", "SUM": "Sumergible",
    "ELEC": "Eléctrico", "ELECTR": "Eléctrico", "ELC": "Eléctrico", "ALUM": "Aluminio", "AUTOELEV": "Autoelevador", "AUTOE": "Autoelevador", "DIAM": "Diámetro",
    "ALT": "Altura", "VERT": "Vertical", "COMPL": "Completo", "COMPLE": "Completo", "COMP": "Completo", "VEL": "Velocidades", "VELOC": "Velocidad", "PIST": "Pistola",
    "CENTR": "Central", "PLATAF": "Plataforma", "HIDRA": "Hidráulica", "TRAC": "Tracción", "SIL": "Silencioso", "CORT": "Cortadora", "TRANS": "Transmisión", "IZQ": "Izquierdo", "UNI": "Unidades",
    "UN": "Unidades", "GENER": "Generador", "GEN": "Generador", "FLEX": "Flexible", "EXHIB": "Exhibidor", "ARRAN": "Arranque", "ARRA": "Arranque", "ARR": "Arranque",
    "DER": "Derecho", "CORTAC": "Cortacésped", "CESP": "Césped", "ANTIV": "Antivibratorio", "CIL": "Cilindro", "CILIN": "Cilindro", "INOX": "Inoxidable", "BAT": "Batería",
    "UNIV": "Universal", "ALTER": "Alternador", "HORM": "Hormigonera", "BORDEA": "Bordeadora", "BORD": "Bordeadora", "INTERR": "Interruptor", "PLAST": "Plástico", "PROF": "Profesional",
    "TRENZ": "Trenzado", "DIAF": "Diafragma", "SUP": "Superior", "INFER": "Inferior", "INF": "Inferior", "PZ": "Piezas", "TURB": "Turbina", "MAX": "Máx", "MIN": "Mín", "REGUL": "Regulable",
    "MOD": "Modelo", "JGO": "Juego", "RODAM": "Rodamiento", "MOT": "Motor", "CUCHI": "Cuchilla", "MOTOCUL": "Motocultivador", "POD": "Podadora", "PEGAM": "Pegamento", "CARB": "Carburador",
    "PULV": "Pulverizador", "NEUMA": "Neumático", "DESMA": "Desmalezadora", "DESM": "Desmalezadora", "ASPIR": "Aspiradora", "ASPI": "Aspiradora", "HERR": "Herramienta", "AUTOM": "Automático",
    "BICIL": "Bicilíndrico", "ACCES": "Accesorio", "EXCA": "Excavadora", "REMACHA": "Remachadora", "CAD": "Cadena", "APAR": "Aparejo", "ENG": "Engranaje", "EXP": "Expelente", "AMP": "Amperes",
    "NAC": "Nacional", "CAP": "Capacidad", "TRIM": "Bordeadora", "ARN": "Arnés", "MONOF": "Monofásico", "TRIF": "Trifásico", "VENT": "Ventilador", "REFORZ": "Reforzado", "REC": "Recolector", "TERM": "Térmico",
}
# Se reemplazan siempre, aunque no tengan punto.
SIEMPRE = {
    "JGO": "Juego", "MOTOGUADANA": "Motoguadaña", "CIGUENAL": "Cigüeñal", "ELECTRICO": "Eléctrico", "ELCTRICO": "Eléctrico", "ELECTRICA": "Eléctrica", "CORTACESPED": "Cortacésped", "CARTER": "Cárter", "CATER": "Cárter",
    "VALVULA": "Válvula", "RETEN": "Retén", "PISTON": "Pistón", "CANO": "Caño", "BUJIA": "Bujía", "PINON": "Piñón", "BULON": "Bulón", "ORING": "O-Ring", "HIDRAULICO": "Hidráulico", "HIDRAULICA": "Hidráulica", "HIDRAULI": "Hidráulica",
    "RAPIDO": "Rápido", "RAPIDA": "Rápida", "MECANICO": "Mecánico", "PLASTICO": "Plástico", "PLASTICA": "Plástica", "NEUMATICA": "Neumática", "NEUMATICO": "Neumático", "PRESION": "Presión", "BATERIA": "Batería", "TRANSMISION": "Transmisión",
    "RETENCION": "Retención", "MOTOHORADORA": "Motohoyadora", "TRACCION": "Tracción", "BICILINDRICO": "Bicilíndrico", "ANALOGICO": "Analógico", "VOLTIMETRO": "Voltímetro", "ADMISION": "Admisión", "BALANCIN": "Balancín", "TAPON": "Tapón",
    "UNION": "Unión", "BIDON": "Bidón", "CAPUCHON": "Capuchón", "ESPARRAGO": "Espárrago", "ARBOL": "Árbol", "CONICO": "Cónico", "CILINDRICO": "Cilíndrico", "TRIFASICO": "Trifásico", "MONOFASICO": "Monofásico", "FIJACION": "Fijación",
    "MULTIFUNCION": "Multifunción", "MECANISMO": "Mecanismo", "AUTOMATICO": "Automático", "UNIDADES": "Unidades", "DIAMETRO": "Diámetro", "CABEZAL": "Cabezal", "GIRO0": "Giro 0", "PRESURIZACION": "Presurización",
    "COMPRESION": "Compresión", "ACCION": "Acción", "TELESCOPICO": "Telescópico", "TELESCOPICA": "Telescópica", "ELECTRONICO": "Electrónico", "MAGNETICO": "Magnético", "CERAMICA": "Cerámica", "NUCLEO": "Núcleo",
    "MASTIL": "Mástil", "DOLBLE": "Doble", "TRITURDORA": "Trituradora", "TRACION": "Tracción", "POCISIONES": "Posiciones", "REGULACION": "Regulación", "ERGONOMETRICO": "Ergonómico", "ERGONOMETRICA": "Ergonómica", "MARMOL": "Mármol",
    "RUSTICA": "Rústica", "CONICA": "Cónica", "CILINDRICA": "Cilíndrica", "MOSQUETON": "Mosquetón", "ELASTIZADA": "Elastizada", "ELASTICO": "Elástico", "VALLOBE": "Vallorbe", "MINIMA": "Mínima", "MAXIMA": "Máxima",
    "SURT": "Surtidor", "DESTOR": "Destornillador", "CARBURA": "Carburador", "SERV": "Servicio", "CONCR": "Concreto", "SOLINOIDE": "Solenoide", "DESMALEZAEDORA": "Desmalezadora", "ENGRANJE": "Engranaje",
    "EMBREGUE": "Embrague", "ELEC": "Eléctrico", "REGULAROR": "Regulador", "TERMICA": "Térmica", "TERMICO": "Térmico", "QUIMICOS": "Químicos", "QUIMICO": "Químico", "JAPON": "Japón", "ROTULA": "Rótula", "ESLABON": "Eslabón",
    "NAUTICO": "Náutico", "MAQUINA": "Máquina", "AUTOMATICA": "Automática", "MOTOHOYADORA": "Motohoyadora", "MOTOHORADORA": "Motohoyadora", "BUTACA": "Butaca", "PALE": "Pale", "PIÑON": "Piñón", "ESTATICA": "Estática", "LIQUIDO": "Líquido",
    "PLATAFORMA": "Plataforma", "AUTOELEVADOR": "Autoelevador", "SEMIAUTOMATICA": "Semiautomática", "INYECCION": "Inyección", "GCV": "GCV", "PCR": "PCR", "FOR": "for", "VOLT": "V", "INTERRUPTO": "Interruptor", "ANTIESTATICO": "Antiestático",
    "LAMINA": "Hoja", "SERRA": "Sierra", "HUTER": "Hüter", "HUSQVARNA": "Husqvarna", "ACROBAT": "Acrobat", "NAFTA": "Nafta",
    "FEPA": "Grano", "STD": "STD", "BIMETALICA": "Bimetálica", "TITANIO": "Titanio", "MANOMETRO": "Manómetro", "PRESOSTATO": "Presostato", "POLICARBONATO": "Policarbonato", "CINTURON": "Cinturón", "SELECTOR": "Selector",
}
SIGLAS = set("FEMA WEG DUCA BP GX GXV GP SDS HSS HSS-G HSS-CO LED PVC PRO ECO AVR ATS DPW BC DBC MS FS BR RM ST JPC IGBT MIG TIG MMA AWG IP NPT BSP GNC GLP UV PCD TCT USB OHV RPM HP PSI KVA KW CV KG CC NBR EPDM GPS AC DC VTB IE1 IE2 IE3 EEXD SKF FAG NGK YDD FPK T8 AG EC CPM TR JS QB CP SE BW ZF ZH ZE ZL ZM ZB PZ PH HEX TORX".split())
MINUS = {"de", "del", "con", "sin", "para", "por", "y", "a", "o", "en", "el", "la", "los", "las", "al", "x"}
UNIDADES = {"MM": "mm", "CM": "cm", "MT": "m", "MTS": "m", "LT": "L", "LTS": "L", "CC": "cc", "HP": "HP", "KG": "kg", "KGS": "kg", "KVA": "kVA", "KW": "kW", "BAR": "bar", "PSI": "PSI", "W": "W", "V": "V", "AH": "Ah", "GR": "g", "ML": "ml", "RPM": "rpm", "PZ": "piezas", "PZS": "piezas", "UNI": "unidades", "L": "L", "A": "A", "TN": "Tn", "M": "m", "LB": "lb"}


@functools.lru_cache(None)
def vocabulario():
    """Forma correcta (tildes y mayúsculas) de cada palabra, según los títulos ya revisados."""
    v = collections.defaultdict(collections.Counter)
    for f in glob.glob("datos/fichas_*.json") + ["datos/titulos_fema.json", "datos/xp_fichas.json", "datos/jolden_fichas.json", "datos/delfabro_fichas.json"]:
        if "viejos" in f:
            continue
        d = json.load(open(f, encoding="utf-8"))
        for x in d if isinstance(d, list) else []:
            for p in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{3,}", (x.get("titulo") or "") if isinstance(x, dict) else ""):
                v[plano(p)][p] += 1
    return {k: c.most_common(1)[0][0] for k, c in v.items() if sum(c.values()) >= 3}


def palabra(p, punto=False):
    """Una palabra solo de letras."""
    u = plano(p).upper()
    if punto and u in CON_PUNTO:
        return CON_PUNTO[u]
    if u in SIEMPRE:
        return SIEMPRE[u]
    if u in SIGLAS:
        return u
    if u.lower() in MINUS:
        return u.lower()
    v = vocabulario().get(u.lower())
    if v and not v.isupper():
        return v[:1].upper() + v[1:]
    if len(u) > 5 and re.search(r"[CST]ION$", u):
        return (p[:1].upper() + p[1:].lower())[:-2] + "ón"
    if len(u) <= 3 and p.isupper():
        return p
    return p[:1].upper() + p[1:].lower()


def bosch(t):
    t = re.sub(r"^\s*1\s*(x|unidad(es)?|pieza)?\s+(de\s+)?(?=[A-Za-zÁ-ú])", "", t, flags=re.I)
    t = re.sub(r"L[âa]mina de serra", "Hoja de Sierra", t, flags=re.I)
    t = re.sub(r"\bc/\s*", "con ", t)
    t = re.sub(r"\bp/\s*", "para ", t)
    return t


def titulo_base(nombre):
    t = re.split(r"\s{2,}(?=C[oó]digo:|PESO:|Descripci|Observaciones|Conducto)|C[oó]digo:|PESO:|Observaciones", nombre or "", flags=re.I)[0]
    t = re.sub(r"\s{3,}\d+\s+\d+\s*$", "", t)                                  # cantidades por caja al final
    letras = [c for c in t if c.isalpha()]
    grito = letras and sum(c.isupper() for c in letras) / len(letras) > 0.55
    t = t.replace("``", '"').replace("´´", '"').replace("''", '"').replace("`", "'")
    if not grito:
        t = bosch(t)
    else:
        t = re.sub(r"-{2,}|\s-|-\s|=|\*(?=\s)|\s\*", "  ", " " + t + " ")
        t = re.sub(r"(?<=\d),\.(?=\d)", ",", t)
        t = re.sub(r"\bC/\s*(?=[A-Z])", "CON ", t)
        t = re.sub(r"\bP/\s*(?=[A-Z])", "PARA ", t)
        t = re.sub(r"\bS/\s*(?=[A-Z])", "SIN ", t)
        t = re.sub(r"\bD\.\s*(?=\d)", "Ø", t)
        t = re.sub(r"([A-Z]{3,})\.-?(?=[A-Z0-9])", r"\1. ", t)                   # AUTOE.ELEC. -> AUTOE. ELEC.
        t = re.sub(r"([A-Z]{4,})[-/](?=[A-Z]{3,})", r"\1 ", t)                 # TRIPLE-MASTIL
        t = re.sub(r"(?<=\d)-(?=[A-Z]{4,})", " ", t)                            # 3-UNIDADES
        t = re.sub(r"([A-Z]{4,})-(?=\d)", r"\1 ", t)
        t = re.sub(r"(\d)(?:\s*)(MM|CM|MTS?|LTS?|CC|KGS?|KVA|KW|PSI|BAR|AH|ML|RPM|HP|TN|UNI|PZS?|W|V)\b\.?(?![a-z])", lambda m: f"{m[1]} {UNIDADES[m[2]]} ", t)
        t = re.sub(r"(?<=\d)\s*X\s*(?=[\d.])", " x ", t)
        sal = []
        for w in t.split():
            if re.search(r"\d", w) or (w in UNIDADES.values() and w != "A"):
                sal.append(w)
                continue
            m = re.fullmatch(r"([^\wÁÉÍÓÚÜÑ]*)([A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)(.*)", w)
            if not m:
                sal.append(w)
                continue
            resto = m[3]
            pal = palabra(m[2], resto.startswith("."))
            if resto.startswith("."):
                resto = resto[1:]
            resto = re.sub(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,}", lambda x: palabra(x.group()), resto)
            sal.append(m[1] + pal + resto)
        t = " ".join(sal)
        t = re.sub(r"(?<=[A-Za-z]) -(?=\w)", " ", t)
    t = re.sub(r"\s+", " ", t).strip(" -.,;:*/+(")
    t = re.sub(r"\(\s*\)|\(\s*$", "", t)
    t = re.sub(r"\s+([,.;)])", r"\1", t)
    t = re.sub(r"\b(\w{4,})( \1\b)+", r"\1", t, flags=re.I)
    if t.count("(") > t.count(")"):
        t = t.rsplit("(", 1)[0]
    if len(t) > MAX:
        t = t[:MAX].rsplit(" ", 1)[0]
    t = re.sub(r"(\s+(de|en|con|para|y|a|x|sin|por|la|el|\+|-))+$", "", t.strip(" -.,;:*/+("), flags=re.I)
    return (t[:1].upper() + t[1:]).strip()
