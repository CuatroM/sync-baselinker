"""Solo lectura: de la página de cada producto en la web de FEMA, los renglones del bloque "Descripción del producto".
Lee los que en Abasto Market no tienen ficha o la tienen con menos de 3 datos. Se puede cortar y volver a correr.
Salida: salida/fema_web_lineas.json {sku: {"t": título, "l": [renglones]}}"""
import concurrent.futures, html, json, os, re, threading, time

import requests
import woo_catalogo as w

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
SAL = "salida/fema_web_lineas.json"
os.makedirs("salida", exist_ok=True)
hecho = json.load(open(SAL, encoding="utf-8")) if os.path.exists(SAL) else {}
if not any(v["l"] for v in hecho.values()):
    hecho = {}          # la primera lectura no reconoció el bloque
LIM = int(os.environ.get("LIMITE") or 0)
c = w.candidatos("FEMA")
web = {k.upper(): v for k, v in json.load(open("datos_wix/fema_web_categorias.json", encoding="utf-8")).items()}
faltan = [k for k, v in web.items() if v.get("url") and k not in hecho and (k + "#FEMA" not in c or c[k + "#FEMA"]["descripcion"].count("<tr") < 3)]
faltan = faltan[::len(faltan) // LIM][:LIM] if LIM else faltan
print(f"ya leídos {len(hecho)}, faltan {len(faltan)}", flush=True)
loc, traba, fin = threading.local(), threading.Lock(), time.time() + 280 * 60


def leer(k):
    if time.time() > fin:
        return
    if not hasattr(loc, "s"):
        loc.s = requests.Session(); loc.s.headers.update(UA)
    for i in range(3):
        try:
            r = loc.s.get(web[k]["url"], timeout=40)
            if r.status_code == 200:
                break
        except requests.RequestException:
            pass
        time.sleep(3 * (i + 1))
    else:
        return
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>|<!--.*?-->", " ", r.text, flags=re.S | re.I)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    d = re.search(r'id="descProd"[^>]*>(.*?)</div>', h, re.S | re.I)
    b = d[1] if d else ""
    b = re.sub(r"</t[dh]>\s*<t[dh][^>]*>", ": ", b, flags=re.I)
    b = re.sub(r"<(br|/p|/li|/tr|/div|/h\d)[^>]*>", "\n", b, flags=re.I)
    b = html.unescape(re.sub(r"<[^>]*>", " ", b))
    ls = [re.sub(r"\s+", " ", x).strip(" ×\u200b") for x in b.split("\n")]
    ls = [x for x in ls if x and x not in ("-->", "X", "x")]
    with traba:
        hecho[k] = {"t": html.unescape(re.sub(r"<[^>]+>", "", m[1] if m else "")).strip(), "l": ls[:60]}
        if len(hecho) % 250 == 0:
            json.dump(hecho, open(SAL, "w", encoding="utf-8"), ensure_ascii=False)
            print(len(hecho), flush=True)
    time.sleep(0.3)


with concurrent.futures.ThreadPoolExecutor(6) as ex:
    list(ex.map(leer, faltan))
json.dump(hecho, open(SAL, "w", encoding="utf-8"), ensure_ascii=False)
print(f"Listo: {len(hecho)} | con renglones {sum(1 for x in hecho.values() if x['l'])}")
for k in list(hecho)[:12] if LIM else []:
    print(k, hecho[k])
