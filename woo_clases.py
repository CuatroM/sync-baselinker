"""Clasificación de los productos de Abasto Market para el orden de los listados (se guarda en menu_order)."""
import re
import unicodedata

# Primera palabra del título de un equipo o máquina
MAQUINAS = set("""abrillantadora aireador alineadora alisadora amoladora andamio aparejo arrancador aspiradora atornillador autoelevador balanceadora barredora bordeadora
caladora calefactor calefon caloventor cargador cepilladora clavadora clavadora/engrampadora compactadora compresor cortacerco cortacercos cortacesped cortadora chango desarmadora desarmador
desmalezadora destalonadora dobladora electroboomba electrobomba electrosierra elevador engrampadora engrapadora engrasadora equipo escarificador esmeriladora estufa excavadora fratasadora fresadora
generador grupo guinche hidrolavadora hoyadora hormigonera humidificador ingletadora inflador lijadora llana(electrica) lustralijadora lustradora malacate mezclador minifresadora minipulidora minitorno
motobomba motocompresor motocultivador motoguadaña motohoyadora motosierra multicortadora osciladora perforadora picadora picareta pisonador placa(compactadora) podadora podador presurizador pulidora
pulverizador rectificadora remachadora revocadora robot roladora rotomartillo secador secarropas sensitiva soldadora soplador sopladora taladro termotanque torno tractor transpaleta transpalet trituradora triturador
turbina ventilador vibrador vibroapisonador zanjeadora zorra""".split())
# En estos rubros la palabra nombra una herramienta manual o un producto, no una máquina
SALVO = {"Herramientas manuales": {"cortadora", "engrapadora", "engrampadora", "remachadora", "desarmador"}, "Ferretería": {"cortadora"}, "Soldadura": {"cortadora"}, "Bolsos, bazar y regalos": MAQUINAS}
ACCESORIOS = set("""accesorio accesorios adaptador adaptadores empuñadura exhibidor extension funda mandril mandril, repuesto repuestos rueda ruedas rueda/rodillo soporte starter filtro manija tapa tapon junta valvula
acople punta puntas vaso cable correa resorte rodamiento carburador bobina piston cabezal cabezales carretel carrete tanza cuchilla reten polea perno buje eje base regulador manguera grampas clavos clavo aceite grasa grasera
roldana cobertor regaton interruptor protector piñon cadena lanza pico sonda cartel sticker calco""".split())
PIEZA = re.compile(r"\b(repuestos?|cartucho|kit de reparaci[oó]n)\b", re.I)


def plano(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn" or c == "\u0303")


def clase(titulo, top):
    t = unicodedata.normalize("NFC", plano(titulo))
    w = t.split()
    p = w[0] if w else ""
    if p == "mini" and len(w) > 1:
        p = w[1]
    if top == "Repuestos":
        firme = MAQUINAS - {"turbina", "ventilador", "cargador", "arrancador", "elevador", "equipo", "torno", "podador", "secador", "mezclador", "taladro", "bomba", "robot", "tractor", "vibrador", "grupo", "placa", "chango", "transpalet"}
        return "maquina" if p in firme and re.search(r"\d", t) and not PIEZA.search(t) else "repuesto"
    if PIEZA.search(t) and p not in MAQUINAS:
        return "accesorio"
    if p in MAQUINAS - SALVO.get(top, set()):
        return "maquina"
    if p == "maquina" and top != "Bolsos, bazar y regalos":
        return "maquina"
    if p == "bomba" and top == "Bombas de agua":
        return "maquina"
    if p in ("martillo", "cepillo") and top == "Herramientas eléctricas":
        return "maquina"
    if p == "martillo" and top == "Compresores":
        return "maquina"
    if p == "sierra" and re.search(r"^sierra (circular|caladora|ingleteadora|ingletadora|sable|sensitiva|sin fin|de banco|de mesa|inalambrica|a bateria)\b", t) and re.search(r"\d ?(w|v|hp)\b", t):
        return "maquina"
    if p == "placa" and re.search(r"compactadora|vibradora", t):
        return "maquina"
    if p == "transpalets" and top == "Movimiento de carga":
        return "maquina"
    if top == "Compresores" and p in ("llave", "tijera", "sierra", "kit"):
        return "equipo"
    if p in ("carretilla", "carro", "carreta", "plataforma", "horquilla", "patin") and top == "Movimiento de carga":
        return "equipo"
    if p in ("prensa", "crique", "criquet", "extractor", "mesa", "banco", "pistola", "tanque") and top in ("Taller", "Compresores"):
        return "equipo"
    if p == "motor":
        return "equipo"
    if p in ("regla", "carretilla", "escalera", "bomba") and top in ("Construcción", "Taller"):
        return "equipo"
    if p in ACCESORIOS and top not in ("Bolsos, bazar y regalos", "Abrasivos y corte", "Plomería y gas", "Ferretería"):
        return "accesorio"
    return "producto"


# Equipos que encabezan cada rubro
PRINCIPAL = {"Compresores": "compresor motocompresor", "Energía y generadores": "generador grupo", "Construcción": "hormigonera", "Bombas de agua": "electrobomba motobomba",
             "Campo y jardín": "motosierra desmalezadora cortacesped tractor motocultivador", "Taller": "elevador balanceadora desarmadora", "Movimiento de carga": "aparejo autoelevador transpaleta transpalet transpalets",
             "Hogar y aire libre": "hidrolavadora aspiradora"}
NIVEL = {("maquina", 1): 100, ("maquina", 0): 200, ("equipo", 1): 300, ("equipo", 0): 400, ("producto", 1): 500, ("producto", 0): 600,
         ("accesorio", 1): 700, ("accesorio", 0): 800, ("repuesto", 1): 900, ("repuesto", 0): 1000}


def orden(titulo, top, sub, foto, destacado):
    c = clase(titulo, top)
    p = (plano(titulo).split() or [""])[0]
    principal = c == "maquina" and p in PRINCIPAL.get(top, "").split()
    return c, 10 if destacado else NIVEL[c, int(foto)] - (10 if principal else 0)
