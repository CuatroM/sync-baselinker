"""Infografías para Clabutor: mismo diseño que las de ABASTOTOOLS, sobre fondo blanco,
con la franja de arriba roja y el pie negro."""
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


base.ficha_html = lambda p, foto: _tema(_ficha(p, foto))
base.usos_html = lambda p, foto: _tema(_usos(p, foto))
render = base.render
