"""Infografías para Clabutor: mismo diseño que las de ABASTOTOOLS, en rojo y negro sobre fondo blanco."""
import infografia_html as base

ROJO, NEGRO, ROJO_CLARO = "#D7141A", "#111111", "#FDE8E8"
_CAMBIOS = {"#F7931E": ROJO, "#04551B": NEGRO, "#FFF1E0": ROJO_CLARO}
_ficha, _usos = base.ficha_html, base.usos_html


def _tema(h):
    for a, b in _CAMBIOS.items():
        h = h.replace(a, b)
    return h


base.ficha_html = lambda p, foto: _tema(_ficha(p, foto))
base.usos_html = lambda p, foto: _tema(_usos(p, foto))
render = base.render
