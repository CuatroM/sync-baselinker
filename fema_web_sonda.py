"""Solo lectura: muestra cómo viene la descripción en la web de FEMA (3 páginas)."""
import json, re, requests
web = json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8"))
for k in ("69510062", "69356748", "13310168"):
    r = requests.get(web[k]["url"], timeout=40, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0"})
    h = r.text
    print("#####", k, r.status_code, r.encoding, r.apparent_encoding, len(h), [m.start() for m in re.finditer("escripci", h)])
    i = next((m.start() for m in re.finditer(r"escripci[^<]{1,12}n del producto", h)), 0)
    print(repr(h[max(0, i - 200):i + 1800]))
