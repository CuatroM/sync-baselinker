"""
Carga en la web de ABASTO TOOLS (WooCommerce) los productos de todos los proveedores, SIN precio ni stock:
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

log = sync.log
MAX_FOTOS = 2
RELLENO = ("logotienda", "dd384e37ae555d1816f5bd310cccd48dfe041b7c600a78cd5f1eb4a79c695465")   # logo de la tienda en lugar de la foto
INVENTARIOS = {"FEMA": 61608, "EXTRAPOWER": 65209, "JYA": 65457, "TORREON": 66973, "ADV3": 67093,
               "CARISIO": 67146, "JOLDEN": 67524, "DELFABRO": None}   # None = se busca por nombre
ORDEN = ["FEMA", "DELFABRO", "TORREON", "ADV3", "CARISIO", "EXTRAPOWER", "JOLDEN", "JYA"]
FICHAS = {"EXTRAPOWER": ["xp_fichas"], "JYA": ["jya_fichas", "jya_fichas_1611"], "TORREON": ["torreon_fichas"],
          "ADV3": ["adv3_fichas"], "CARISIO": ["carisio_fichas"], "JOLDEN": ["jolden_fichas"], "DELFABRO": ["delfabro_fichas"]}

# ------------------------------------------------------------------ rubros
# Categoría de la web de FEMA -> (rubro de ABASTO TOOLS, subrubro). None = usa la subcategoría de FEMA.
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
    (r"^(ventilador|estufa|caloventor|tender|carpa|reposera|parrilla|pava|heladera|cooler|conservadora|escobillon|secador|mopa|plumero|cesto|tacho|broche|cepillo (de|para) (ropa|bano|inodoro|piso)|gavetero de|repasador|organizador|estante|percha|picadora|sombrilla|termo|botella|vaso|mate|banqueta|silla|mesa|zocalo|burlete|regaton|felpa|deslizador|pata|escoba|grasa|aceite)", "Hogar y aire libre", None),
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


def titulo_web(url):
    """Título completo de la página del producto: el texto de la página que coincide con su dirección."""
    clave = slug(url.rsplit("/", 1)[-1].rsplit(".", 1)[0])
    for i in range(3):
        try:
            r = requests.get(url, timeout=40, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36"})
            if r.ok:
                for x in re.findall(r">([^<>]{6,200})<", r.text) + re.findall(r'(?:content|title|alt)="([^"]{6,200})"', r.text):
                    x = re.sub(r"\s+", " ", html.unescape(x)).strip()
                    if slug(x) == clave:
                        return x
                return ""
        except requests.RequestException:
            pass
        time.sleep(3 * (i + 1))
    return ""


def acomodar(t):
    t = re.sub(r"\s*-{2,}\s*|\s+-\s*|\s*-\s+", " ", " " + t + " ")
    t = re.sub(r"(?<=\s)[cC]/\s*(?=[A-Za-z])", "con ", t)
    t = re.sub(r"(?<=\s)[pP]/\s*(?=[A-Za-z])", "para ", t)
    t = re.sub(r"\s+", " ", t).strip(" -.,*")
    if len(t) > 80:
        t = t[:80].rsplit(" ", 1)[0].strip(" -.,*(")
        t = re.sub(r"\s+(de|en|con|para|y|a|x)$", "", t, flags=re.I)
    letras = [c for c in t if c.isalpha()]
    if letras and sum(c.isupper() for c in letras) / len(letras) > 0.7:
        t = " ".join(p if any(c.isdigit() for c in p) or len(p) <= 2 else p.capitalize() for p in t.split())
        t = re.sub(r"\b(De|Del|Con|Sin|Para|Por|Y|A|O|En|El|La|X)\b", lambda m: m.group().lower(), t)
    t = re.sub(r"(?<=\s)(DE|EN|EL|LA|CON|SIN|PARA)(?=\s)", lambda m: m.group().lower(), t)
    t = re.sub(r"\b(fema|weg)\b", lambda m: m.group().upper(), t, flags=re.I)
    return t[:1].upper() + t[1:]


def corregir_titulos(cand, urls, nombres):
    """Reemplaza los títulos cortados: el de Mercado Libre (ya revisado) o el de la web de FEMA. Sin título bueno, no se carga."""
    viejos, ml = titulos_viejos(), titulos_ml()
    base = lambda k: k.split("#")[0]
    malos = [k for k in cand if base(k) in viejos and cand[k]["fotos"]]
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        web = dict(ex.map(lambda k: (k, "" if ml.get(base(k)) else titulo_web(urls[k]) if urls.get(k) else ""), malos))
    sin = 0
    for k in malos:
        t = ml.get(base(k)) or acomodar(web[k] or re.sub(r"\s+", " ", nombres.get(k) or "").strip())
        t = titulo({"sku": base(k), "titulo": t})
        if len(t) < 8:
            cand[k]["fotos"], sin = [], sin + 1
            continue
        cand[k]["titulo"] = t
        if (os.environ.get("VER_TITULOS") or "") == "1":
            log(f"T {cand[k]['sku']} | {t} | {'ML' if ml.get(base(k)) else 'web' if web[k] else 'Base'}")
    log(f"   títulos corregidos: {len(malos) - sin} | sin título completo (no se cargan): {sin}")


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
        if f.get("excluir") in ("nombre sin descripción", "sin fotos en la web"):
            continue
        t = titulo(f)
        if len(t) < 4:
            continue
        r, s = rubro(prov, f, w)
        base = re.sub(r"#.*$", "", str(f["sku"]).strip())
        URLS[(base + suf).upper()] = (w or {}).get("url")
        out[(base + suf).upper()] = {"sku": base + suf, "titulo": t, "rubro": r, "sub": s, "fotos": [url_limpia(u) for u in fotos if str(u).startswith("http") and not any(x in u for x in RELLENO)][:MAX_FOTOS],
                                     "descripcion": descripcion(prov, f, t)}
    return out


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

    def todos(self, ruta, campos):
        out, pag = [], 1
        while True:
            r = self.pedir("GET", ruta, params={"per_page": 100, "page": pag, "_fields": campos})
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
    existentes, cargado = set(), {}
    for p in woo.todos("/products", "id,sku,name,images"):
        if not p.get("sku"):
            if not dry:
                woo.pedir("DELETE", f"/products/{p['id']}")      # quedó a medio crear por un corte
            continue
        cargado[p["sku"].upper()] = p
        if any(x in (i.get("src") or "") for i in p.get("images") or [] for x in RELLENO):
            log(f"{p['sku']}: tenía una imagen de relleno, " + ("se rehace" if not dry else "se rehará"))
            if not dry:
                woo.pedir("DELETE", f"/products/{p['id']}")      # va a la papelera
            continue
        existentes.add((p.get("sku") or "").upper())
    log(f"Productos ya cargados en la web: {len(existentes)}")

    plan, arreglos = [], []
    for prov in provs:
        cand, (inv, inv_id) = candidatos(prov), inventario_bl(bl, prov)
        en_base = [k for k in cand if k in inv]
        sin_foto = [k for k in en_base if not cand[k]["fotos"] and k not in existentes]
        if sin_foto and inv_id:
            for k, v in fotos_bl(bl, inv_id, [inv[k][0] for k in sin_foto]).items():
                if k in cand:
                    cand[k]["fotos"] = v
        if prov == "FEMA":
            corregir_titulos(cand, URLS, {k: v[2] for k, v in inv.items()})
        ok = [k for k in en_base if cand[k]["fotos"]]
        nuevos = [k for k in ok if k not in existentes]
        if prov == "FEMA":
            for k in titulos_viejos():
                k += "#FEMA"
                c, p = cand.get(k), cargado.get(k)
                if c and p and html.unescape(p["name"]) != c["titulo"]:
                    arreglos.append({"id": p["id"], "name": c["titulo"], "slug": slug(c["titulo"])} if c["fotos"] else {"id": p["id"], "status": "draft"})
        for k in nuevos:
            cand[k]["sku"] = inv[k][1]     # el SKU tal cual figura en Base
        log(f"{prov}: {len(cand)} con ficha | {len(en_base)} están en Base ({len(inv)} en el inventario) | {len(ok)} con foto | {len(nuevos)} por cargar")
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

    cuenta, traba, caidas = collections.Counter(), threading.Lock(), [0]

    def crear(p):
        if time.time() > fin or caidas[0] >= 6:
            cuenta["pendientes (sin conexión con el hosting)" if caidas[0] >= 6 else "pendientes por tiempo"] += 1
            return
        cuerpo = {"name": p["titulo"], "type": "simple", "status": "publish", "sku": p["sku"], "description": p["descripcion"], "categories": p["cats"]}
        res = "sin foto disponible"
        for fotos in ([p["fotos"]] + ([p["fotos"][:1]] if len(p["fotos"]) > 1 else [])):   # si falla una foto, prueba solo con la primera
            r = woo.pedir("POST", "/products", json={**cuerpo, "images": [{"src": u, "alt": p["titulo"]} for u in fotos]})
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
            if "image" not in cod:
                res = "error " + cod
                break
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
