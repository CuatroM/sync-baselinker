"""Infografías 1200x1200 (ficha técnica y usos) con el diseño de las de TORREON/ADV3, renderizadas con Chromium."""
import base64, json, sys, html, os
from pathlib import Path
from playwright.sync_api import sync_playwright

I = {  # íconos estilo Lucide (stroke)
 "flecha": '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "eslabon": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
 "presion": '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
 "herramienta": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 "casa": '<path d="M3 10 12 3l9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 "fabrica": '<path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M17 18h1"/><path d="M12 18h1"/><path d="M7 18h1"/>',
 "medida": '<path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"/><path d="m14.5 12.5 2-2"/><path d="m11.5 9.5 2-2"/><path d="m8.5 6.5 2-2"/><path d="m17.5 15.5 2-2"/>',
 "peso": '<circle cx="12" cy="5" r="3"/><path d="M6.5 8a2 2 0 0 0-1.9 1.46L2.1 18.5A2 2 0 0 0 4 21h16a2 2 0 0 0 1.93-2.54L19.4 9.5A2 2 0 0 0 17.48 8Z"/>',
 "tipo": '<path d="M12 2H2v10l9.29 9.29c.94.94 2.48.94 3.42 0l6.58-6.58c.94-.94.94-2.48 0-3.42L12 2Z"/><circle cx="7" cy="7" r="1.5"/>',
 "capas": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
 "escudo": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "maletin": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "llama": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
 "rayo": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
 "casco": '<path d="M2 18a1 1 0 0 0 1 1h18a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v2z"/><path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"/><path d="M4 15v-3a6 6 0 0 1 6-6"/><path d="M14 6a6 6 0 0 1 6 6v3"/>',
 "largo": '<path d="m18 8 4 4-4 4"/><path d="M2 12h20"/><path d="m6 8-4 4 4 4"/>',
 "caja": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
 "curva": '<path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/>',
 "gota": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
 "auto": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
 "hoja": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
}
CSS = """
*{box-sizing:border-box;margin:0;padding:0} body{width:1200px;height:1200px;font-family:'Inter',sans-serif;background:#fff;position:relative;overflow:hidden}
.top{position:absolute;left:0;top:0;width:1200px;height:143px;background:#04551B;border-bottom:7px solid #F7931E}
.kick{position:absolute;left:60px;top:38px;color:#F7931E;font-weight:700;font-size:20px;letter-spacing:6px}
.tit{position:absolute;left:60px;top:66px;color:#fff;font-weight:800;font-size:46px;letter-spacing:-.5px;white-space:nowrap;max-width:900px;overflow:hidden}
.pill{position:absolute;right:60px;top:50px;background:#fff;color:#04551B;font-weight:800;font-size:22px;padding:12px 30px;border-radius:30px;letter-spacing:1px}
.foot{position:absolute;left:0;bottom:0;width:1200px;height:92px;background:#04551B;color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center}
.card{border:1px solid #E5E7EB;border-left:5px solid #F7931E;border-radius:16px;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.04);display:flex;align-items:center}
.ic{border-radius:12px;display:flex;align-items:center;justify-content:center;flex:none}
.ic svg{fill:none;stroke-linecap:round;stroke-linejoin:round}
.lab{color:#4B5563;font-size:21px;font-weight:500;margin-bottom:2px}
.val{color:#111;font-size:30px;font-weight:800;line-height:1.1}
"""
def svg(n, color, size):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" stroke="{color}" stroke-width="2">{I.get(n, I["check"])}</svg>'
def esc(t): return html.escape(str(t))
def img64(p):
    return "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()

def ficha_html(p, foto):
    filas = p["ficha"][:6]
    n = len(filas); h = 96 if n >= 6 else 96; gap = 18
    total = n * h + (n - 1) * gap; y0 = 200 + max(0, (760 - total) // 2) - 0
    y0 = 200
    cards = "".join(f'<div class="card" style="position:absolute;left:630px;top:{y0 + i*(h+gap)}px;width:520px;height:{h}px;padding-left:22px">'
                    f'<div class="ic" style="width:64px;height:64px;background:#FFF1E0">{svg(ic, "#F7931E", 30)}</div>'
                    f'<div style="margin-left:22px;min-width:0"><div class="lab">{esc(lab)}</div><div class="val" style="font-size:{30 if len(str(val))<=22 else 25 if len(str(val))<=28 else 21}px">{esc(val)}</div></div></div>'
                    for i, (ic, lab, val) in enumerate(filas))
    return f"""<html><head><style>{CSS}</style></head><body>
<div class="top"><div class="kick">FICHA TÉCNICA</div><div class="tit" style="font-size:{46 if len(p['titulo'])<=26 else 40 if len(p['titulo'])<=31 else 34}px">{esc(p['titulo'])}</div><div class="pill">{esc(p['marca'])}</div></div>
<div style="position:absolute;left:40px;top:180px;width:560px;height:860px;display:flex;align-items:center;justify-content:center"><img src="{foto}" style="max-width:540px;max-height:760px;object-fit:contain"></div>
{cards}
<div class="foot">{esc(p['pie'])}</div></body></html>"""

def usos_html(p, foto):
    us = p["usos"][:4]
    cards = "".join(f'<div class="card" style="position:absolute;left:{60 + (i%2)*552}px;top:{735 + (i//2)*144}px;width:528px;height:120px;padding-left:26px">'
                    f'<div class="ic" style="width:76px;height:76px;background:#F7931E">{svg(ic, "#fff", 34)}</div>'
                    f'<div style="margin-left:22px;font-size:{30 if len(t)<=20 else 26}px;font-weight:800;color:#111">{esc(t)}</div></div>'
                    for i, (ic, t) in enumerate(us))
    return f"""<html><head><style>{CSS}</style></head><body>
<div class="top"><div class="kick">USOS RECOMENDADOS</div><div class="tit" style="font-size:{46 if len(p['titulo2'])<=26 else 40 if len(p['titulo2'])<=31 else 34}px">{esc(p['titulo2'])}</div><div class="pill">{esc(p['marca'])}</div></div>
<div style="position:absolute;left:0;top:175px;width:1200px;height:530px;display:flex;align-items:center;justify-content:center"><img src="{foto}" style="max-width:820px;max-height:500px;object-fit:contain"></div>
{cards}
<div class="foot">{esc(p['pie'])}</div></body></html>"""

def render(prods, fotos_dir, out_dir, archivo=lambda p, suf: f"{p['sku']}_{suf}.jpg"):
    """prods: lista con titulo, titulo2, marca, pie, foto (archivo en fotos_dir), ficha, usos."""
    os.makedirs(out_dir, exist_ok=True)
    hechos = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 1200})
        for p in prods:
            try:
                foto = img64(Path(fotos_dir) / p["foto"])
                for suf, fn in (("1_ficha", ficha_html), ("2_usos", usos_html)):
                    pg.set_content(fn(p, foto)); pg.wait_for_timeout(30)
                    pg.screenshot(path=os.path.join(out_dir, archivo(p, suf)), type="jpeg", quality=88)
                hechos.append(p)
            except Exception as e:
                print("ERROR al dibujar", p.get("sku"), e, flush=True)
        b.close()
    return hechos


def main(prods_json, fotos_dir, out_dir):
    render(json.load(open(prods_json, encoding="utf-8")), fotos_dir, out_dir)


if __name__ == "__main__":
    main(*sys.argv[1:4])
