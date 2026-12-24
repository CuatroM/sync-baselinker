"""Infografías para Clabutor: mismo diseño que las de ABASTOTOOLS, sobre fondo blanco,
con la franja de arriba roja y el pie negro."""
import re

import infografia_html as base

ROJO, NEGRO, ROJO_CLARO = "#D7141A", "#111111", "#FDE8E8"
_ficha, _usos = base.ficha_html, base.usos_html


def _tema(h):
    h = h.replace(".top{position:absolute;left:0;top:0;width:1200px;height:143px;background:#04551B;border-bottom:7px solid #F7931E}",
                  f".top{{position:absolute;left:0;top:0;width:1200px;height:143px;background:{ROJO};border-bottom:7px solid {NEGRO}}}")
    h = h.replace(".kick{position:absolute;left:60px;top:38px;color:#F7931E;", ".kick{position:absolute;left:60px;top:38px;color:#FFE1E1;")
    h = h.replace("background:#fff;color:#04551B;", f"background:#fff;color:{ROJO};")      # sello de la marca
    h = h.replace("height:92px;background:#04551B;", f"height:92px;background:{NEGRO};")   # pie negro
    for a, b in {"#F7931E": ROJO, "#04551B": NEGRO, "#FFF1E0": ROJO_CLARO}.items():   # tarjetas e íconos
        h = h.replace(a, b)
    return h


def _ficha_centrada(p, foto):
    """Como la de ABASTOTOOLS, pero con las tarjetas centradas a la altura de la foto."""
    h = _tema(_ficha(p, foto))
    n = len(p["ficha"][:6])
    if n:
        corr = 610 - (n * 96 + (n - 1) * 18) // 2 - 200   # tarjetas centradas a la altura de la foto
        h = re.sub(r"left:630px;top:(\d+)px", lambda m: f"left:630px;top:{int(m.group(1)) + corr}px", h)
    if len(p["titulo"]) > 34:   # títulos largos: letra un poco más chica para que entren enteros
        h = h.replace("font-size:34px\">", "font-size:30px\">")
    return h


base.ficha_html = _ficha_centrada
def _usos2(p, foto):
    h = _tema(_usos(p, foto))
    return h.replace("font-size:34px\">", "font-size:30px\">") if len(p["titulo2"]) > 34 else h


base.usos_html = _usos2
render = base.render
