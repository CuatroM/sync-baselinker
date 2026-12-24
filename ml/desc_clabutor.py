"""Descripción de Mercado Libre para Clabutor, armada con la ficha del catálogo FEMA."""
import re

from ml import fichas_map as fm

ETIQUETAS = {   # etiquetas del catálogo -> nombre claro
    "cap. max. mecha": "Capacidad máxima de mecha", "cantidad de vel": "Velocidades", "recorrido de usillo": "Recorrido del husillo",
    "tamaño caja(mm)": "Medidas del embalaje (mm)", "tamano caja(mm)": "Medidas del embalaje (mm)", "punta del eje": "Punta del eje",
    "altura del eje a base": "Distancia del eje a la base", "apertura max.": "Apertura máxima", "kva": "Potencia (KVA)",
    "hp": "Potencia (HP)", "watts": "Potencia (W)", "nº cilindros": "Cilindros", "l/min": "Caudal (L/min)",
    "carcasa / cuerpo": "Carcasa", "tension": "Tensión", "tensión": "Tensión",
}
SACAR = {"marca", "tipo", "descripción", "descripcion", "presentación de venta", "modelo comercial"}
PRIMERO = ("potencia", "watts", "kva", "hp", "tensión", "tension", "voltaje", "fases", "velocidad", "cilindrada", "capacidad",
           "mandril", "caudal", "presión", "presion", "tanque", "largo", "diámetro", "diametro", "medida")


def _orden(k):
    kl = k.lower()
    for i, p in enumerate(PRIMERO):
        if kl.startswith(p):
            return i
    if re.search(r"peso|embalaje|caja|medidas", kl):
        return 999
    return 500


def descripcion_clabutor(f):
    uso, rubros = fm.USOS.get(f.get("familia"), ("", ""))
    uso = f.get("uso_pdf") or uso or f"{f.get('titulo') or f['nombre']}, producto original {f.get('marca') or 'FEMA'} de calidad profesional."
    rubros = f.get("rubros") or rubros or fm.RUBROS_FAM.get(f.get("familia"), "talleres, industria, construcción y uso profesional")
    titulo = re.sub(r"\s+", " ", f.get("titulo") or f["nombre"]).strip()
    lineas = [titulo.upper(), "", uso, "", f"Ideal para: {rubros.rstrip('.')}.", "", "CARACTERÍSTICAS TÉCNICAS"]
    specs = [(k, v) for k, v in (f.get("specs") or {}).items() if v not in (None, "", "-") and k.lower() not in SACAR]
    for k, v in sorted(specs, key=lambda kv: _orden(kv[0])):
        et = ETIQUETAS.get(k.lower().strip(), k.strip())
        val = fm.fmt_valor(v)
        m = re.match(r"^(.*?)\s*\(([^)]+)\)$", et)
        if m and not re.search(r"[A-Za-zµ°]", str(val)):   # "Capacidad (kg): 2000" -> "Capacidad: 2000 kg"
            et, val = m.group(1), f"{val} {m.group(2)}"
        elif m and re.search(r"\d", str(val)) and "/" in str(val) and not re.search(r"[A-Za-z]", str(val)):
            et, val = m.group(1), f"{val} {m.group(2)}"
        if str(val).strip().lower() in ("si", "sí"):
            lineas.append(f"• {et}: sí")
        else:
            lineas.append(f"• {et}: {val}")
    for n in f.get("notas") or []:
        lineas.append(f"• {n}")
    marca = f.get("marca") or "FEMA"
    gancho = fm.GANCHOS[sum(map(ord, f["sku"])) % len(fm.GANCHOS)].replace("Producto original FEMA", f"Producto original {marca}")
    lineas += ["", "GARANTÍA", f"Producto original {marca} con 6 meses de garantía.",
               "", "¿POR QUÉ COMPRARNOS?",
               "Somos distribuidores oficiales FEMA, con más de 70 años en el rubro. Atención personalizada antes y después de la compra.",
               gancho, "", "¡Consultanos antes de comprar, respondemos rápido!"]
    return texto_plano("\n".join(lineas))


# Mercado Libre rechaza la descripción ("must be in plain text") con algunos símbolos, como ≤ o ≥
REEMPLAZOS = {"≤": "hasta", "≥": "desde", "±": "+/-", "×": "x", "²": "2", "³": "3", "–": "-", "—": "-", "“": '"', "”": '"',
              "‘": "'", "’": "'", "…": "...", "µ": "u", "Ø": "diámetro", "ø": "diámetro", "Ω": "ohm", "≈": "aprox.", "½": "1/2",
              "¼": "1/4", "¾": "3/4", "\u00a0": " "}


def texto_plano(t):
    for a, b in REEMPLAZOS.items():
        t = t.replace(a, b)
    return "".join(c for c in t if c in "•\n" or (ord(c) < 256 and c.isprintable()))
