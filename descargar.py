"""Solo lectura: baja archivos públicos (URLS separadas por espacio) a salida/ para revisarlos."""
import os
import time
import requests
from urllib.parse import unquote
os.makedirs("salida", exist_ok=True)
urls = (os.environ.get("URLS") or "").split()
if os.environ.get("LISTA"):
    urls += open(os.environ["LISTA"], encoding="utf-8").read().split()
for u in urls:
    n = None
    if "|" in u:   # "url|nombre": guardar con ese nombre (para direcciones que terminan igual)
        u, n = u.split("|", 1)
    n = n or unquote(u.split("?")[0].rsplit("/", 1)[-1]).replace(" ", "_")
    for intento in range(4):
        try:
            r = requests.get(u, timeout=180, headers={"User-Agent": "Mozilla/5.0"})
            open(f"salida/{n}", "wb").write(r.content)
            print(r.status_code, len(r.content), n)
            break
        except Exception as e:
            if intento == 3:
                print("ERROR", type(e).__name__, n)
            time.sleep(3 * (intento + 1))
