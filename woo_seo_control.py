"""Solo lectura: título, resumen, canónica y datos estructurados de algunas páginas de Abasto Market."""
import html, json, os, re, time, requests
U = "https://abastomarket.com.ar"
P = (os.environ.get("PAGINAS") or "/,/productos/,/rubro/compresores/,/rubro/repuestos/,/contacto/,/producto/taladro-de-pie-fema-550-w-mandril-3-a-16-mm-16-velocidades/,/producto/clavadora-neumatica-industrial-presion-85-a-115-psi-taller/").split(",")
for p in P:
    for i in range(4):
        try:
            r = requests.get(U + p + ("&" if "?" in p else "?") + f"n={int(time.time())}", timeout=40, headers={"User-Agent": "Mozilla/5.0"}); break
        except requests.RequestException: time.sleep(20)
    else: print(p, "sin respuesta"); continue
    h = r.text; g = lambda rx: [html.unescape(x) for x in re.findall(rx, h, re.S)]
    print("==", p, r.status_code, len(h), "| error PHP" if re.search(r"Fatal error|Warning:|critical error|error crítico", h) else "")
    print("  título:", g(r"<title>(.*?)</title>"), "| h1:", len(g(r"<h1")), "| robots:", g(r'name=.robots. content=.([^"\']+)'))
    print("  resumen:", g(r'<meta name="description" content="([^"]*)"'), "| canónica:", g(r'<link rel="canonical" href="([^"]*)"'), "| og:", len(g(r'property="og:')))
    for x in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        d = json.loads(x); print("  datos:", json.dumps(d, ensure_ascii=False)[:900])
