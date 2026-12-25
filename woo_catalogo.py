"""
Carga en la web de Abasto Market (WooCommerce) los productos de todos los proveedores, SIN precio ni stock:
eso lo completa después la sincronización de Base, por SKU (con sufijo #FEMA, #JYA, etc.).

- Solo productos con ficha y foto que además existan en su inventario de BaseLinker.
- Solo crea los que faltan (por SKU): se puede cortar y volver a correr. No modifica ni borra los que ya están.
- Primero equipos y herramientas; los repuestos de FEMA van al final.

Variables: BL_TOKEN, WOO_KEY, WOO_SECRET, WOO_URL | PROVEEDOR = todos | FEMA | JYA | ... | LIMITE por proveedor (0 = todos)
           MINUTOS = corta prolijo al llegar a ese tiempo | HILOS | DRY_RUN=1 (por defecto) solo muestra el plan.
"""
import collections
import concurrent.futures
import glob
import hashlib
import html
import json
import os
import re
import threading
import time
import unicodedata
from urllib.parse import quote, urlsplit, urlunsplit

import requests

import sync
from woo_titulos import titulo_base

log = sync.log
from woo_clases import orden

MAX_FOTOS = 2
FOTO_AJENA = {"131", "133", "139", "142"}     # la ficha de FEMA trae la foto de otro producto: van con la Caja FEMA
RECUPERAR = {"W504144", "W500045", "W500035", "W500026", "W500030", "W49253", "W34548", "W500024"}
RELLENO = ("logotienda", "dd384e37ae555d1816f5bd310cccd48dfe041b7c600a78cd5f1eb4a79c695465")   # logo de la tienda en lugar de la foto
INVENTARIOS = {"FEMA": 61608, "EXTRAPOWER": 65209, "JYA": 65457, "TORREON": 66973, "ADV3": 67093,
               "CARISIO": 67146, "JOLDEN": 67524, "DELFABRO": None}   # None = se busca por nombre
ORDEN = ["FEMA", "DELFABRO", "TORREON", "ADV3", "CARISIO", "EXTRAPOWER", "JOLDEN", "JYA"]
FICHAS = {"EXTRAPOWER": ["xp_fichas"], "JYA": ["jya_fichas", "jya_fichas_1611"], "TORREON": ["torreon_fichas"],
          "ADV3": ["adv3_fichas"], "CARISIO": ["carisio_fichas"], "JOLDEN": ["jolden_fichas"], "DELFABRO": ["delfabro_fichas"]}

# ------------------------------------------------------------------ rubros
# Categoría de la web de FEMA -> (rubro de Abasto Market, subrubro). None = usa la subcategoría de FEMA.
FEMA_RUBRO = {
    "REPUESTOS": ("Repuestos", None), "CONSTRUCCION": ("Construcción", None), "JARDINERIA": ("Campo y jardín", None),
    "ABRASIVOS": ("Abrasivos y corte", None), "HERRAMIENTAS MANUALES": ("Herramientas manuales", None),
    "MOTORES": ("Energía y generadores", None), "GENERADORES": ("Energía y generadores", None),
    "ENERGÍA RENOVABLE": ("Energía y generadores", None), "COMPRESORES": ("Compresores", None),
    "MOVIMIENTO DE CARGA": ("Movimiento de carga", None), "APAREJOS": ("Movimiento de carga", None),
    "ADHESIVOS - TEKBOND": ("Adhesivos y pinturas", "Adhesivos y selladores"), "PINTURAS - TEK BOND": ("Adhesivos y pinturas", "Pinturas"),
    "MOTOBOMBAS": ("Bombas de agua", None), "ELECTROBOMBAS": ("Bombas de agua", None),
    "SOLDADORAS Y CONSUMIBLES": ("Soldadura", None), "EQUIPOS Y ACCESORIOS PARA COMBUSTIBLE": ("Taller", "Equipos para combustible"),
    "AUTOMOTRIZ": ("Taller", None), "ESCALERAS": ("Construcción", "Escaleras"), "CANDADOS": ("Ferretería", "Candados y cerraduras"),
    "BOSCH": ("Herramientas eléctricas", None), "CAJAS DE HERRAMIENTAS": ("Taller", "Cajas y gabinetes"),
    "CLIMATIZACION": ("Hogar y aire libre", "Climatización"), "ASPIRADORAS": ("Hogar y aire libre", "Limpieza"),
    "HIDROLAVADORAS": ("Hogar y aire libre", "Hidrolavadoras"), "SEGURIDAD": ("Seguridad", None),
    "AIRE LIBRE": ("Hogar y aire libre", "Aire libre"), "LIMPIEZA": ("Hogar y aire libre", "Limpieza"),
    "TALADROS DE BANCO": ("Taller", "Taladros de banco"), "TORNOS": ("Taller", "Tornos"),
    "SENSITIVA Y AMOLADORAS DE BANCO": ("Taller", "Sensitivas y amoladoras de banco"),
    "HERRAMIENTAS A BATERIA": ("Herramientas eléctricas", "A batería"), "HERRAMIENTAS ELECTRICAS": ("Herramientas eléctricas", None),
    "RAFIA Y NYLON": ("Ferretería", "Sogas, cadenas y cables"),
}
# Demás proveedores: la primera regla que coincide con el título (sin tildes, en minúsculas).
REGLAS = [(re.compile(p), r, s) for p, r, s in [
    (r"^(repuesto|cubierta|camara|masa|reten)\b", "Repuestos", "Herramientas y ruedas"),
    (r"neumatic|^compresor|^inflador|airless|aerografic|pistola (para|p/|de) ?pint|^motocompresor|pulidora impulsor|^balanceador (a|de) (resorte|cable)|regulador de aire|manguera espiral|filtro regulador|^clavadora|sopleteador|^pistola (sopl|inflad|pulver)", "Compresores", "Herramientas neumáticas"),
    (r"^(electrodo|soldad|varilla|mascara|careta|antorcha|torcha|alambre (mig|tubular|flux|para soldar)|estanio|estano|tobera|pinza (porta ?electrodo|masa|de masa))|soldar|\bmig\b|\btig\b|\bplasma\b", "Soldadura", None),
    (r"^(crique|cric|criquet|gato|prensa hidraul|elevador|guinche|pluma|desarmadora|destalonadora|balanceadora|banco de motor|soporte de motor|expansor|torquimetro|engrasadora|grasera|camilla|extractor|cable.* bateria|cables? puente|cargador de bateria|arrancador|lubric|bomba .*(aceite|grasa)|dobladora|conformador|coliza|curvadora|plegadora|morsa|prensa|mesa de trabajo|soporte de chasis|caballete|separador|tubos? magnetic)", "Taller", None),
    (r"^(motor|generador)\b", "Energía y generadores", None),
    (r"^(insecticida|cebo|raticida|hormigui|trampa|podador)", "Campo y jardín", None),
    (r"^pistolas? .*(silicon|sellador|encolar|adhesiv|cartucho|espuma)|^(calafateador|aplicador)", "Adhesivos y pinturas", None),
    (r"^(acoples?|conexion|conex|tapon|receptaculo|lavatorio|desagote)", "Plomería y gas", None),
    (r"^pistolas?\b(?!.*(caliente|calor|electric|recargable|bateria|20v))", "Compresores", "Herramientas neumáticas"),
    (r"^(sierras?(?! (copa|de copa|para))|cepilladora|osciladora|pistolas?|torno)\b", "Herramientas eléctricas", None),
    (r"^(aparejo|carreta|zorra|transpalet|malacate|rueda|horquilla|carretilla|carro|chango|roldana|linga|eslinga|tecle|cinta (con|de|para) (crique|amarre|sujet))", "Movimiento de carga", None),
    (r"^(bomba|electrobomba|presurizador)", "Bombas de agua", None),
    (r"^(disco|discos|lija|lijas|lija-disco|piedra|piedras|mecha|mechas|broca|fresa|fresas|sierra copa|hoja|hojas|muela|copa diamant|rueda (flap|de lija)|esponja abras|set de (discos|mechas|fresas|lijas)|juego de (mechas|sierra)|corona|mandril|tela esmeril)", "Abrasivos y corte", None),
    (r"^(amoladora|taladro|atornillador|rotomartillo|martillo (perforador|demoledor|rotativo|electric)|lijadora|sierra (circular|caladora|sable|ingletadora|sin fin)|ingletadora|caladora|pistola de calor|minitorno|mini ?torno|mini drill|fresadora|cepillo electric|pulidora|lustralijadora|hidrolavadora|aspiradora|soplador|bateria|garlopa|rectificadora|mezclador|kit .*(bateria|inalambric)|accesorios? (para|p/) mini)", "Herramientas eléctricas", None),
    (r"^(tornillo|tornillos|tirafondo|tuerca|arandela|bulon|tarugo|tarugos|remache|remaches|clavo|clavos|grapa|grapas|grampa|grampas|broches|taco|varilla roscada|espiga|cancamo|gancho|perno|insertos?)", "Ferretería", "Tornillos y fijaciones"),
    (r"^(candado|cerradura|cerrojo|portacandado|pasador|traba|bisagra|manija|cierrapuerta|correderas?|picaporte|tope|cilindro|cadena para (moto|bici))", "Ferretería", "Candados y cerraduras"),
    (r"^(soga|cuerda|cadena|cable de acero|alambre|grillete|mosqueton|tensor|guardacabo|prensacable|hilo|piola|tanza|tejido|malla|gota)", "Ferretería", "Sogas, cadenas y cables"),
    (r"^(canilla|griferia|valvula|flotante|flexible|sifon|desborde|deposito|ducha|lluvia|duchador|rejilla|tapa|cinta (teflon|ptfe|destapa)|teflon|termocupla|regulador|calefon|anafe|pantalla|caño|cano|codo|cupla|union|niple|reduccion|conector|sopapa|mochila (de|para) inodoro|asiento|bacha|pileta|destapador|cortaca|terraja|sellarosca|quemador|garrafa|manguera (para|de) gas|toallero|sonda|bidet|sellador de rosca|mecanismo|fuelle|barral|jabonera|portarrollo|percha)", "Plomería y gas", None),
    (r"^(lampara|reflector|linterna|foco|zapatilla|ficha|toma|tomacorriente|prolongacion|prolongador|alargue|cinta aisl|interruptor|tecla|portalampara|velador|cable\b|pasacable|buscapolo|tester|multimetro|pinza amperometrica|luz|farol|tira led|panel led|timbre|precinto|precintos|calentador|adaptador|pila|pilas|transformador|disyuntor|termica|enchufe)", "Electricidad e iluminación", None),
    (r"^(guante|guantes|botin|botines|bota|botas|casco|anteojo|lente|protector|barbijo|respirador|chaleco|faja|delantal|mameluco|capa|arnes|rodillera|cinta de peligro|cono|zapato|zapatilla de seg|overol|semimascara|filtro para mascara)", "Seguridad", None),
    (r"^(pincel|pinceleta|rodillo|bandeja|espatula|latex|esmalte|pintura|membrana|enduido|sellador|silicona|pegamento|adhesivo|cinta|aerosol|barniz|cola|poxi|masilla|diluyente|thinner|removedor|lapiz corrector|pastina|espuma)", "Adhesivos y pinturas", None),
    (r"^(tijera (de )?(pod|cerc|cort)|rastrillo|pala|azada|azadon|machete|macheta|hacha|hachuela|regador|aspersor|pulverizador|manguera|bordeadora|desmalezadora|motosierra|cortadora de ces|cortacesped|podadora|carretel|carrete|lanza|pico|barrehoja|trampera|motoguadana|fumigador|escoba (de|para) jard|serrucho (de )?poda|cloro|sacabicho|sacahoja|barrefondo|boya|cobertor|alguicida|clarificador|maceta|horquilla de jard|hortiquilla)", "Campo y jardín", None),
    (r"^(escalera|andamio|balde|fratacho|llana|cuchara|cortadora (de )?ceram|cortaceram|plomada|carretilla|hormigonera|cortahierro|punta y|nivel|regla|tanque|zaranda|mezcladora|separadores|cuna|cunas|grinfa|tiralinea|chocla)", "Construcción", None),
    (r"^(mosquitero|calefactor|ventilador|estufa|caloventor|tender|carpa|reposera|parrilla|pava|heladera|cooler|conservadora|escobillon|secador|mopa|plumero|cesto|tacho|broche|cepillo (de|para) (ropa|bano|inodoro|piso)|gavetero de|repasador|organizador|estante|percha|picadora|sombrilla|termo|botella|vaso|mate|banqueta|silla|mesa|zocalo|burlete|regaton|felpa|deslizador|pata|escoba|grasa|aceite)", "Hogar y aire libre", None),
    (r"^(llave|llaves|pinza|pinzas|destornillador|destorn|martillo|maza|tenaza|alicate|serrucho|formon|gubia|lima|limas|escofina|nivel|escuadra|sargento|cutter|arco|corta|cortadora|cortavidrio|tubo|tubos|bocallave|puntas?|set|juego|kit|remachadora|engrapadora|calibre|micrometro|medidor|metro|cinta metrica|ruleta|barreta|sacabocado|numeros|letras|crique|cepillo|cepillos|caja|gavetero|portaherramienta|cinturon|mango|iman|pesca|compas|tijera|tijeras|lapiz|plantilla|cortante|espejo|berbiqui|macho|vaso)", "Herramientas manuales", None),
]]
JYA_REGLAS = [(re.compile(p), s) for p, s in [
    (r"mochila|mochla|morral|cartera|carterita|rinonera|bolso|bandolera|valija|portafolio|botinero|neceser|lunchera|portacosmetic|portacelular|portabotella", "Mochilas, bolsos y carteras"),
    (r"billetera|cintur|cintos|tarjet|portavalores|portapasaporte|llavero|hebilla", "Billeteras, cinturones y llaveros"),
    (r"botella|botellon|vaso|taza|termo|mate|jarro|yerbera|azucarera|tetera|salero|bowl|cooler|hielera|lata|canast|mantel|repasador|cubiert|bazar", "Bazar, mates y botellas"),
    (r"cartuchera|carpeta|cuaderno|minicuaderno|fichero|boligrafo|lapicera|roller|sacapunta|blister|glue|flow|sticky|libreria|marcador|resaltador", "Librería"),
    (r"guante|gorr|gorra|bufand|panuelo|paraguas|pantufla|capelina|pashmina|orejera|vicera|visera|piluso|cap\b|sombrero|cuello|pijama|ruana|pareo|media|chalina|boina|manopla|body|piloto|turbante|estola|beach|antifaz|correa", "Indumentaria y accesorios"),
    (r"perfume|eau|cepillo|scunz|collar|pulsera|broche|pinza|espejo|aro|brillo|maquillaje|colgante|invisible|vincha|cadena|brocha|esponja|esmalte|goma|colita|abanico", "Belleza y bijouterie"),
    (r"almohad|toall|frazada|sabana|peluche|plush|funda|organizador|caja|porta|juego|banco|despolvillador", "Hogar y textil"),
]]


def plano(t):
    return unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower().strip()


def prolijo(cat, sub):
    from wix_arbol import SUB_ALIAS
    sub = SUB_ALIAS.get((cat, sub)) or SUB_ALIAS.get(sub) or sub
    return re.sub(r"\bNORTON\b", "Norton", sub) if sub else None


def rubro(prov, f, web):
    if prov == "FEMA":
        w = web or {}
        cat, sub = w.get("categoria"), w.get("subcategoria")
        if not cat and ">" in (f.get("seccion") or ""):
            cat, sub = [x.strip() for x in f["seccion"].split(">", 1)]
        cat = cat or f.get("seccion") or ""
        if plano(f.get("familia")) == "repuestos":
            cat = "REPUESTOS"
        for k, (r, s) in FEMA_RUBRO.items():
            if plano(k) == plano(cat):
                return r, s or prolijo(k, sub)
    t = plano(f.get("titulo") or f.get("nombre"))
    if prov == "JYA":
        for rx, s in JYA_REGLAS:
            if rx.search(plano(f.get("familia"))) or rx.match(t):
                return "Bolsos, bazar y regalos", s
        return "Bolsos, bazar y regalos", "Más productos"
    if prov == "CARISIO":
        fam = (f.get("familia") or "").split(">")[0].strip()
        return ("Soldadura", None) if plano(fam) == "soldadura" else ("Taller", "Dobladoras de caños" if "obladora" in fam else None)
    if prov == "TORREON":
        return "Compresores", "Herramientas neumáticas"
    if prov == "DELFABRO" and plano(f.get("familia")).startswith("olehidraulica"):
        return "Taller", "Oleohidráulica"
    for rx, r, s in REGLAS:
        if rx.search(t):
            return r, s
    return ("Taller", None) if prov == "DELFABRO" else ("Ferretería", "Varios")


# ------------------------------------------------------------------ textos
def titulo(f):
    t = f.get("titulo") or f.get("nombre") or ""
    cod = re.escape(str(f["sku"]))
    t = re.sub(rf"(?<![A-Za-z0-9]){cod}(?![A-Za-z0-9])", "", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip(" -–,/")
    t = re.sub(r"\bFema\b", "FEMA", t)
    return t


def expandir(t):
    """Abreviaturas de los títulos ya redactados: "C/horno" -> "con Horno", "Cad." -> "Cadena"."""
    t = re.sub(r"\b[cC]/\s*([A-Za-zÁ-ú])(?=[a-zá-ú]{2})", lambda m: "con " + m[1].upper(), t)
    t = re.sub(r"\b[pP]/\s*([A-Za-zÁ-ú])(?=[a-zá-ú]{2})", lambda m: "para " + m[1].upper(), t)
    for a, b in ((r"([cs])iónes\b", r"\1iones"), (r"(?<=\d) ?[lL]ts\b\.?", " Litros"), (r"(?<=\d) ?[mM]ts\b\.?", " Metros"), (r"\bExt\.", "Extensible"), (r"\bCaja Met\.", "Caja Metálica"), (r"\bPrecision\b", "Precisión"), (r"\bRefrigeracion\b", "Refrigeración"), (r"\bLiquida\b", "Líquida"), (r"\bLatex\b", "Látex"), (r"\bCad\.", "Cadena"), (r"\bPcs\b\.?", "Piezas"), (r"\bInox\b\.?", "Inoxidable"), (r"\bAutoad\b\.?", "Autoadhesivo"), (r"\bFotosen\b\.?", "Fotosensible"), (r"\bElect\b\.?", "Eléctrico"), (r"\bAlum\.", "Aluminio"), (r"(?<=\d) ?[tT]n\b", " Tn")):
        t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t).strip()


NO_SPEC = {"producto", "descripcion", "codigo", "presentacion de venta", "codigo de repuesto"}
BOSCH = re.compile(r"\bbosch\b", re.I)


def descripcion(prov, f, t):
    e = lambda x: html.escape(str(x), quote=False)
    uso = re.sub(r"\s+", " ", (f.get("uso_pdf") or "")).strip()
    uso = re.sub(r"\s*¡?\s*compr[aá] ya!?", "", uso, flags=re.I)
    if prov == "JYA" or len(uso) < 15:
        uso = ""
    if len(uso) > 700:
        uso = uso[:700].rsplit(".", 1)[0] + "."
    filas = []
    for k, v in (f.get("specs") or {}).items():
        v = str(v).strip()
        if not v or plano(k) in NO_SPEC or (plano(k) == "marca" and plano(v) in ("generica", "generico", "sin marca")):
            continue
        if plano(k) == "marca" and BOSCH.search(t):
            v = "Bosch"        # hay fichas de Bosch cargadas con marca FEMA
        if prov == "JYA" and plano(k) == "peso":
            continue           # los pesos de la web de J&A no son confiables
        filas.append((k, v))
    h = f"<p>{e(uso)}</p>" if uso else ""
    if filas:
        h += "<h2>Características técnicas</h2><table><tbody>" + "".join(
            f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in filas) + "</tbody></table>"
    r = (f.get("rubros") or "").strip().rstrip(".")
    if r:
        h += f"<h2>Dónde se usa</h2><p>{e(r[0].upper() + r[1:])}.</p>"
    return h


def url_limpia(u):
    p = urlsplit(u)
    return urlunsplit((p.scheme, p.netloc, quote(p.path, safe="/%"), p.query, ""))


# ------------------------------------------------------------------ datos
URLS = {}
def leer(f):
    d = json.load(open(f, encoding="utf-8"))
    return [x for x in d if isinstance(x, dict) and x.get("sku")] if isinstance(d, list) else []


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", plano(t)).strip("-")


def titulos_viejos():
    """SKU cuya única ficha es de fichas_clabutor_viejos.json: tienen el nombre cortado ("a Batería", "FEMA")."""
    k = lambda x: re.sub(r"#.*$", "", str(x["sku"]).strip()).upper()
    buenas = {k(x) for f in glob.glob("datos/fichas_*.json") if "viejos" not in f for x in leer(f)}
    return {k(x) for x in leer("datos/fichas_clabutor_viejos.json")} - buenas


def titulos_ml():
    out = {}
    for n in ("titulos_fema", "clabutor_titulos_weg"):
        if os.path.exists(f"datos/{n}.json"):
            for x in leer(f"datos/{n}.json"):
                out[re.sub(r"#.*$", "", str(x["sku"]).strip()).upper()] = x.get("titulo") or ""
    return out


def corregir_titulos(cand, nombres):
    """Títulos cortados de las fichas viejas: el de Mercado Libre (ya revisado) o el nombre de Base, emprolijado."""
    viejos, ml = titulos_viejos(), titulos_ml()
    for k in cand:
        b = k.split("#")[0]
        if b in viejos and (ml.get(b) or nombres.get(k)):
            cand[k]["titulo"] = titulo({"sku": b, "titulo": ml.get(b) or titulo_base(nombres[k])})


MAQUINA = [(re.compile(p), s) for p, s in [
    (r"desmale|motoguad|bordead", "Para desmalezadoras y bordeadoras"), (r"motosierra", "Para motosierras"), (r"soplador|pulveriz|cortacerco|trituradora|motohoy|motocul", "Para equipos de jardín"),
    (r"cortacesped", "Para cortacéspedes y tractores"), (r"hidrolav", "Para hidrolavadoras"), (r"compresor", "Para compresores"), (r"generador", "Para generadores"),
    (r"motosierra|\bcadena\b|\bcad\b|espada|stihl|husqvarna|\bhuter\b|poulan|echo|oleo", "Para motosierras"), (r"compres|\bcabezal\b.*\bhp\b", "Para compresores"),
    (r"hidrola|\bdpw", "Para hidrolavadoras"), (r"desmale|motoguad|bordead|\bbc ?\d{3}|\bdbc|nylon|trimmer|brushcutter", "Para desmalezadoras y bordeadoras"),
    (r"cortac|cesped|tractor|castor|stiga|castel|\btr ?1000|giro (0|zero|cero)|z-beast|ariens|ayp|murray|tornado", "Para cortacéspedes y tractores"),
    (r"solda|plasma|torcha|inverter duca|igbt|\bmig\b|\btig\b", "Para soldadoras"), (r"generad|alternador|\bgen\b|\bavr\b|carbones", "Para generadores"),
    (r"electrobo|bomba|motobomba|\bcpm|sumer|impulsor", "Para bombas"), (r"autoelev|transpal|apilador|plataforma|aparejo|malacate|elevador", "Para elevación y carga"),
    (r"pison|placa|vibrador|hormigon|corta ?piso|alisador|\bjpc", "Para equipos de construcción"), (r"soplador|sopladora|pulveriz|atomiz|motocul|hoyad|motohor|triturad|chipead|cortacerco|podadora", "Para equipos de jardín"),
    (r"motor|\bgxv?\b|\bgcv?\b|honda|b&s|briggs|kohler|loncin|\bohv\b|\b1[5-9]\d ?f\b|carburador|ciguenal|biela|aros|piston|cilindro|leva|\d ?hp", "Para motores"),
    (r"pistola|clavadora|engrampadora|neumatic|grasera", "Para herramientas neumáticas")]]
PIEZA = re.compile(r"^(abrazadera p|adaptador|aguja|alternador|anillo|antivib|arandela|arbol|aro|aros|arranque|asiento|balancin|base|biela|bobina|bolilla|boquilla|botador|brida|bridge|buje|bujia|bulon|bulones|cable|cabezal|campana|caja (?!fuerte|de herr|plast)|cano|capacitor|capuchon|carbon|carburador|carcasa|carter|chain|chaveta|cigu|cilindro|clavija|clutch|cobertor|codo|comando|conector|copa arran|corona|correa|cubeta|cubre|cuchilla|culata|deflector|diafragma|diodo|disipador|eje|electrovalvula|embrague|engranaje|escape|escobilla|espaciador|esparrago|estator|filtro|flap|flotante|fuelle|fusible|gabinete|gatillo|gobernador|guia|impulsor|inducido|inserto|interruptor|juego de junta|junta|juntas|kit|leva|llave de corte|manguera|manija|manillar|manubrio|mariposa|maza|motor (arran|elect.*(compres|hidrol))|multiple|niple|oring|o-ring|palanca|panel|perilla|perno|pata|patin|picos?|pinon|piston|placa (?!compact|vibr)|plaqueta|plato|polea|porta|presostato|prensaestopa|protector|pulsador|racord|radiador|rectificador|regulador|resorte|reten|retenes|rodamiento|rotor|rotula|rotula|rueda|screw|seguro|sello|selector|sensor|shock|silenciador|solenoide|solinoide|soporte|starter|tablero|tacho|tambor|tapa|tapon|tanque(?! combus.*surt)|tensor|tornillo (?!autop)|traba|transferencia|trinquete|tubo|tuerca|turbina|valvula|varilla|ventilador|visor|volante|voltimetro|zapata|washer|bolt|spring|gasket|spacer|nut|seal|repuesto|repuestos)")


def rubro_sin_ficha(sku, t):
    """Productos de FEMA que solo tienen nombre en Base."""
    p, s = plano(t), sku.upper().split("#")[0]
    if re.match(r"weber|pastina", p) or "pegamento" in p:
        return "Adhesivos y pinturas", "Pastinas y adhesivos Weber" if "weber" in p else None
    if re.match(r"(\d+x? |paquete con \d+ |caja con \d+ |juego (con|de) (\d+ )?(unidades de )?)?(unidades |hojas? de |discos? de |cinta de )?lijas?\b", p):
        return "Abrasivos y corte", "Discos y lijas"
    if re.match(r"0?6(01|11|12|13|15|0)\w{5,}", s) and re.search(r"amoladora|taladro|martillo|atornill|sierra|lijadora|caladora|fresadora|cepillo|soplador|medidor|nivel|laser|bateria|kit|aspiradora|pulidora|tupi|router|llave|ingletadora|multi|cortadora", p):
        return "Herramientas eléctricas", None
    if re.match(r"26\d{8}|1600|F016|2607|2608", s):
        if re.search(r"punta|bateria|cargador|adaptador|vaso|dado|maletin", p) and not re.search(r"mecha|broca|cincel|fresa|lija", p):
            return "Herramientas eléctricas", "Accesorios y puntas"
        return "Abrasivos y corte", "Mechas, coronas y hojas" if re.search(r"mecha|broca|corona|sierra|copa|hoja|cincel|fresa|cuchilla", p) else "Discos y lijas"
    if re.match(r"66\d{8}|699\d{8}", s) or re.match(r"(disco|hoja lija|lija|rollo lija|piedra|cepillo circ|esponja|flap)", p) and not re.search(r"embrague|freno", p):
        return "Abrasivos y corte", "Discos y lijas"
    if re.match(r"motor (eexd|electrico|trif|monof|weg|w22)", p) or (re.match(r"W\d{5,}", s) and "motor" in p and not re.search(r"weber|pegam", p)):
        return "Energía y generadores", "Motores eléctricos"
    if re.match(r"tornillo autop", p):
        return "Ferretería", "Tornillos y fijaciones"
    if re.match(r"cerrojo|cerradura|candado", p):
        return "Ferretería", "Candados y cerraduras"
    if re.match(r"weber", p):
        return "Adhesivos y pinturas", "Pastinas y adhesivos Weber"
    if re.match(r"maceta", p):
        return "Campo y jardín", "Macetas"
    equipo = [(r"(motosierra|desmalezadora|cortacesped|tractor|bordeadora|soplador|motocultivador|motohoyadora|podadora|trituradora|pulverizador|cortacerco)", "Campo y jardín"), (r"generador|motor ", "Energía y generadores"), (r"compresor", "Compresores"),
              (r"hidrolavadora", "Hogar y aire libre"), (r"electrobomba|motobomba|bomba (sumer|perif|centr|autoc|combus)", "Bombas de agua"), (r"soldadora|electrodo|alambre|torcha|mascara|careta|cortadora plasma", "Soldadura"),
              (r"transpalet|autoelevador|aparejo|malacate|plataforma|apilador|carretilla|grillete|eslinga|linga|zorra", "Movimiento de carga"), (r"escalera|hormigonera|vibrador|pison comp|pisonador|placa comp|corta ?piso|cortadora|alisadora|zanjeadora|andamio", "Construcción")]
    if not PIEZA.match(p):
        for rx, r in equipo:
            if re.match(rx, p):
                return r, None
        for rx, r, sub in REGLAS:
            if r != "Repuestos" and rx.search(p):
                return r, sub
    for rx, sub in MAQUINA:
        if rx.search(p):
            return "Repuestos", sub
    return "Repuestos", "Otros repuestos"


def candidatos(prov):
    """Productos con ficha del proveedor: {SKU con sufijo: dict}. Fotos de FEMA: de su web."""
    out, suf = collections.OrderedDict(), "#" + prov
    if prov == "FEMA":
        import wix_fema
        fichas = wix_fema.cargar_fichas()
        web = {k.upper(): v for k, v in json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8")).items()}
        mas = {k.upper(): v for k, v in json.load(open("datos/fema_web_fotos.json", encoding="utf-8")).items()}
        lista = [(f, web.get(k), list((web.get(k) or {}).get("fotos") or []) + (mas.get(k) or [])) for k, f in fichas.items()]
    else:
        lista = [(f, None, f.get("fotos") or []) for n in FICHAS[prov] for f in leer(f"datos/{n}.json")]
    for f, w, fotos in lista:
        t = titulo(f)
        if len(t) < 4:
            continue
        r, s = rubro(prov, f, w)
        base = re.sub(r"#.*$", "", str(f["sku"]).strip())
        URLS[(base + suf).upper()] = (w or {}).get("url")
        out[(base + suf).upper()] = {"sku": base + suf, "titulo": t, "rubro": r, "sub": s, "fotos": [url_limpia(u) for u in fotos if str(u).startswith("http") and not any(x in u for x in RELLENO)][:MAX_FOTOS],
                                     "descripcion": descripcion(prov, f, t)}
    return out


def completar(prov, cand, inv):
    """FEMA y EXTRAPOWER van completos: agrega los productos de Base que no tienen ficha, con su nombre emprolijado."""
    titulares = {plano(x) for x in list(FEMA_RUBRO) + ["repuestos", "herramientas a bateria"]}
    malos = 0
    for k, (_, sku, nombre) in inv.items():
        if k in cand:
            continue
        if not k.endswith("#" + prov) or "E+" in k:
            malos += 1        # código roto por Excel (3,50E+04): no se podría sincronizar
            continue
        t = titulo({"sku": k.split("#")[0], "titulo": titulo_base(nombre)})
        if len(re.sub(r"[^A-Za-zÁ-ú]", "", t)) < 3 or plano(nombre) in titulares:
            malos += 1        # renglones sin nombre o títulos de sección de la lista
            continue
        r, s = rubro_sin_ficha(sku, t) if prov == "FEMA" else rubro(prov, {"titulo": t}, None)
        cand[k] = {"sku": sku, "titulo": t, "rubro": r, "sub": s, "fotos": [], "descripcion": ""}
    return malos


def fotos_drive():
    """{SKU: [direcciones]} de la carpeta pública de fotos de FEMA, y la foto genérica Caja_FEMA."""
    from drive.carpeta import listar
    dire = lambda x: f"https://drive.usercontent.google.com/download?id={x['id']}&export=download"
    out, caja = collections.defaultdict(list), None
    for x in sorted((x for x in listar(os.environ["DRIVE_FOTOS"]) if not x["carpeta"]), key=lambda x: x["nombre"]):
        n, ext = os.path.splitext(x["nombre"])
        if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp") or "ficha" in n.lower():
            continue
        if n.lower() == "caja_fema":
            caja = dire(x)
            continue
        n = n.strip().upper()
        for c in {n, re.sub(r"(_\w{1,2}| ?\(\d+\)|_PRODUCTO\d?|-\d)$", "", n)}:
            out[c].append(dire(x))
    return out, caja


def inventario_bl(bl, prov):
    inv = INVENTARIOS[prov]
    if not inv:
        inv = next((int(i["inventory_id"]) for i in bl.llamar("getInventories", {}).get("inventories") or [] if prov in (i.get("name") or "").upper()), None)
        if not inv:
            log(f"{prov}: no encontré su inventario en BaseLinker")
            return {}, None
    return {(p.get("sku") or "").strip().upper(): (pid, p.get("sku").strip(), p.get("name") or "") for pid, p in bl.catalogo(inv).items() if p.get("sku")}, inv


def fotos_bl(bl, inv, ids):
    """Fotos cargadas en Base, sin las genéricas: la misma imagen repetida en varios productos (caja, logo) no sirve."""
    out = {}
    for k in range(0, len(ids), 100):
        d = bl.llamar("getInventoryProductsData", {"inventory_id": inv, "products": [int(x) for x in ids[k:k + 100]]})
        for p in (d.get("products") or {}).values():
            u = [url_limpia(u) for _, u in sorted((p.get("images") or {}).items(), key=lambda x: int(x[0]))][:MAX_FOTOS]
            if u:
                out[(p.get("sku") or "").strip().upper()] = u

    def huella(u):
        try:
            r = requests.get(u, timeout=40)
            return u, hashlib.md5(r.content).hexdigest() if r.ok and len(r.content) > 1500 else None
        except requests.RequestException:
            return u, None
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        h = dict(ex.map(huella, {u for v in out.values() for u in v}))
    veces = collections.Counter(x for v in out.values() for x in {h[u] for u in v if h[u]})
    limpio = {k: [u for u in v if h[u] and veces[h[u]] <= 5] for k, v in out.items()}
    log(f"   fotos en Base: {len(out)} productos, {sum(1 for v in limpio.values() if v)} con foto propia; genéricas descartadas: {[n for _, n in veces.most_common(6) if n > 5]}")
    return limpio


# ------------------------------------------------------------------ WooCommerce
class Woo:
    def __init__(self):
        self.base = os.environ["WOO_URL"].strip().rstrip("/") + "/wp-json/wc/v3"
        self.auth = (os.environ["WOO_KEY"].strip(), os.environ["WOO_SECRET"].strip())
        self.local = threading.local()

    def pedir(self, metodo, ruta, intentos=3, **kw):
        if not hasattr(self.local, "s"):
            self.local.s = requests.Session()
            self.local.s.headers["User-Agent"] = "sync-baselinker"
        r = None
        for i in range(1, intentos + 1):
            try:
                r = self.local.s.request(metodo, self.base + ruta, auth=self.auth, timeout=(20, 180), **kw)
            except requests.RequestException as ex:
                log(f"WooCommerce {metodo} {ruta}: {type(ex).__name__}, intento {i}: {str(ex)[:120]}")
                time.sleep(10 * i)
                continue
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(10 * i)
                continue
            return r
        return r

    def todos(self, ruta, campos, **filtros):
        out, pag = [], 1
        while True:
            r = self.pedir("GET", ruta, params={"per_page": 100, "page": pag, "_fields": campos, **filtros})
            if r is None or r.status_code >= 400:
                raise SystemExit(f"WooCommerce {ruta}: {r.status_code if r is not None else 'sin respuesta'}")
            out += r.json()
            if pag >= int(r.headers.get("X-WP-TotalPages") or 1):
                return out
            pag += 1


def main():
    dry = (os.environ.get("DRY_RUN") or "1").strip() != "0"
    pedido = (os.environ.get("PROVEEDOR") or "todos").strip().upper()
    limite, minutos, hilos = int(os.environ.get("LIMITE") or 0), int(os.environ.get("MINUTOS") or 330), int(os.environ.get("HILOS") or 3)
    fin = time.time() + minutos * 60
    provs = ORDEN if pedido == "TODOS" else [pedido]
    woo, bl = Woo(), sync.BaseLinker(os.environ["BL_TOKEN"])
    existentes, cargado, id_caja = set(), {}, None
    for p in woo.todos("/products", "id,sku,name,images"):
        if p.get("sku"):
            existentes.add(p["sku"].upper())
            cargado[p["sku"].upper()] = p
        for i in p.get("images") or []:
            if i.get("name") == "Caja_FEMA":
                id_caja = i["id"]
    log(f"Productos ya cargados en la web: {len(existentes)}")

    plan, arreglos = [], []
    for prov in provs:
        cand, (inv, inv_id) = candidatos(prov), inventario_bl(bl, prov)
        completo, malos = prov in ("FEMA", "EXTRAPOWER"), 0
        if prov == "FEMA":
            corregir_titulos(cand, {k: v[2] for k, v in inv.items()})
        if completo:
            malos = completar(prov, cand, inv)
        en_base = [k for k in cand if k in inv]
        if completo:                           # nombres de una sola palabra: el de Base, o al menos con su código
            for k in en_base:
                if len(cand[k]["titulo"]) < 9:
                    b = titulo_base(inv[k][2])
                    cand[k]["titulo"] = b if len(b) >= 9 else f"{b or cand[k]['titulo']} {k.split('#')[0]}"
        if prov == "FEMA":
            drive, caja = fotos_drive()
            for k in en_base:
                if not cand[k]["fotos"]:
                    cand[k]["fotos"] = drive.get(k.split("#")[0], [])[:MAX_FOTOS]
                    cand[k]["generica"] = not cand[k]["fotos"]
            log(f"   fotos encontradas en Drive: {sum(1 for k in en_base if any('drive.' in u for u in cand[k]['fotos']))} productos | Caja_FEMA: {'sí' if caja else 'NO ENCONTRADA'}")
            if not caja:
                raise SystemExit("No encontré Caja_FEMA en Drive.")
        ok = en_base if completo else [k for k in en_base if cand[k]["fotos"]]
        if malos:
            log(f"   renglones de Base que no son productos válidos: {malos}")
        nuevos = [k for k in ok if k not in existentes]
        if prov == "EXTRAPOWER":
            for k in ok:
                antes, c, p = cand[k]["titulo"], cand[k], cargado.get(k)
                c["titulo"] = expandir(antes)
                if p and c["titulo"] != antes and html.unescape(p["name"]) == antes:      # solo si nadie lo cambió a mano
                    arreglos.append({"id": p["id"], "name": c["titulo"], "slug": slug(c["titulo"])})
        if prov == "FEMA":
            for k in titulos_viejos():
                k += "#FEMA"
                c, p = cand.get(k), cargado.get(k)
                if c and p and html.unescape(p["name"]) != c["titulo"]:
                    arreglos.append({"id": p["id"], "name": c["titulo"], "slug": slug(c["titulo"])})
        for k in nuevos:
            cand[k]["sku"] = inv[k][1]     # el SKU tal cual figura en Base
            cand[k]["completo"] = completo
        log(f"{prov}: {len(cand)} con ficha | {len(en_base)} están en Base ({len(inv)} en el inventario) | {sum(1 for k in ok if cand[k]['fotos'])} con foto | {len(nuevos)} por cargar")
        if (os.environ.get("VER_TITULOS") or "") == "1" and completo:
            for k in nuevos[::25]:
                log(f"T {cand[k]['titulo']} | {cand[k]['rubro']} > {cand[k]['sub']}")
        plan += [cand[k] for k in (nuevos[:limite] if limite else nuevos)]
    plan.sort(key=lambda p: p["rubro"] == "Repuestos")     # orden estable: repuestos al final
    for r, n in collections.Counter(p["rubro"] for p in plan).most_common():
        log(f"   {r}: {n}")
    log(f"A cargar en esta corrida: {len(plan)} | títulos a corregir en la web: {len(arreglos)}")
    if dry:
        log("Simulación: no se escribió nada en la web.")
        return

    for k in range(0, len(arreglos), 25):
        woo.pedir("POST", "/products/batch", json={"update": arreglos[k:k + 25]})

    # Rubros y subrubros que falten
    cats = {(c["parent"], plano(html.unescape(c["name"]))): c["id"] for c in woo.todos("/products/categories", "id,name,parent")}

    def categoria(nombre, padre=0):
        k = (padre, plano(nombre))
        if k not in cats:
            r = woo.pedir("POST", "/products/categories", json={"name": nombre, "parent": padre})
            d = r.json()
            cats[k] = d.get("id") or (d.get("data") or {}).get("resource_id")
            if not cats[k]:
                raise SystemExit(f"No pude crear el rubro {nombre}: {r.text[:200]}")
        return cats[k]
    for p in plan:
        top = categoria(p["rubro"])
        p["cats"] = [{"id": top}] + ([{"id": categoria(p["sub"], top)}] if p["sub"] else [])

    # Motores que el 24/12 se retiraron por tener el logo de la tienda como foto: se recuperan de la papelera
    recuperar = {p["sku"].upper(): p["id"] for p in woo.todos("/products", "id,sku", status="trash") if p.get("sku", "").split("#")[0] in RECUPERAR}

    def guardar(p, cuerpo):
        pid = recuperar.get(p["sku"].upper())
        return woo.pedir("PUT", f"/products/{pid}", json=cuerpo) if pid else woo.pedir("POST", "/products", json=cuerpo)

    # La Caja FEMA se sube una sola vez y la comparten todos los productos sin foto propia
    if not id_caja and any(p.get("generica") for p in plan):
        p = next(p for p in plan if p.get("generica"))
        r = guardar(p, {"name": p["titulo"], "slug": slug(p["titulo"]), "type": "simple", "status": "publish", "sku": p["sku"], "description": p["descripcion"], "categories": p["cats"],
                                                 "menu_order": 50, "images": [{"src": caja, "name": "Caja_FEMA", "alt": "Producto FEMA"}]})
        if r is None or r.status_code not in (200, 201):
            raise SystemExit(f"No pude subir la Caja FEMA: {r.text[:300] if r is not None else 'sin respuesta'}")
        id_caja = r.json()["images"][0]["id"]
        plan.remove(p)
        log(f"Caja_FEMA subida (imagen {id_caja})")

    cuenta, traba, caidas = collections.Counter(), threading.Lock(), [0]

    for c in FOTO_AJENA if id_caja and not dry else ():
        p = (woo.pedir("GET", "/products", params={"sku": c + "#FEMA", "_fields": "id,images"}).json() or [None])[0]
        if p and [i["id"] for i in p["images"]] != [id_caja]:
            r = woo.pedir("PUT", f"/products/{p['id']}", json={"images": [{"id": id_caja}], "menu_order": 50})
            log(f"{c}#FEMA: foto de otro producto reemplazada ({r.status_code if r is not None else 'sin respuesta'})")

    def crear(p):
        if time.time() > fin or caidas[0] >= 6:
            cuenta["pendientes (sin conexión con el hosting)" if caidas[0] >= 6 else "pendientes por tiempo"] += 1
            return
        cuerpo = {"name": p["titulo"], "type": "simple", "status": "publish", "sku": p["sku"], "description": p["descripcion"], "categories": p["cats"]}
        cuerpo["menu_order"] = orden(p["titulo"], p["rubro"], p["sub"], bool(p["fotos"]), False)[1]      # máquinas primero, repuestos al final
        res = "sin foto disponible"
        intentos = [[{"src": u, "alt": p["titulo"]} for u in fs] for fs in ([p["fotos"]] + ([p["fotos"][:1]] if len(p["fotos"]) > 1 else [])) if fs]   # si falla una foto, prueba solo con la primera
        intentos += [[{"id": id_caja}] if p["sku"].upper().endswith("#FEMA") and id_caja else []] if p.get("completo") else []
        drive = re.search(r"usercontent\.google\.com/download\?id=([\w-]+)", (p["fotos"] or [""])[0])
        if drive:                              # foto muy pesada para el hosting: la versión de 1200 px del mismo Drive
            intentos.insert(1, [{"src": f"https://drive.google.com/thumbnail?id={drive[1]}&sz=w1200", "alt": p["titulo"]}])
        for imagenes in intentos:
            r = guardar(p, {**cuerpo, "images": imagenes})
            if r is None:
                res = "sin respuesta"
                break
            if r.status_code in (200, 201):
                res = "cargados"
                break
            cod = (r.json().get("code") if "json" in r.headers.get("Content-Type", "") else "") or str(r.status_code)
            if "sku" in cod:
                res = "ya estaba"
                break
            if "image" not in cod and not (cod in ("500", "502", "503", "504") and drive):
                res = "error " + cod
                break
            res = "sin foto disponible"
        with traba:
            cuenta[res] += 1
            caidas[0] = caidas[0] + 1 if res == "sin respuesta" else 0
            if res not in ("cargados", "ya estaba"):
                log(f"{p['sku']}: {res} | {p['fotos'][:1]}")
            n = sum(cuenta.values())
            if n % 100 == 0:
                log(f"{n}/{len(plan)} {dict(cuenta)}")

    with concurrent.futures.ThreadPoolExecutor(hilos) as ex:
        list(ex.map(crear, plan))
    log(f"Resultado: {dict(cuenta)}")


if __name__ == "__main__":
    main()
