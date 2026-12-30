"""
Conexión con la API de Mercado Libre — modo "a demanda".

Cada ejecución recibe el código TG-... de una autorización recién hecha (vale ~10 minutos
y un solo uso), lo canjea por un access token y trabaja con él. No se guarda ninguna llave.

Secrets usados: ML_CLIENT_ID, ML_CLIENT_SECRET
"""
import os
import time
from datetime import datetime

import requests

API = "https://api.mercadolibre.com"
REDIRECT_URI = "https://github.com/CuatroM/sync-baselinker"


def log(msg):
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


def _guardar_refresh(t):
    """Si el proceso lo pide (ML_NUEVO_REFRESH), deja la llave nueva en un archivo privado para guardarla en
    GitHub Secrets. Nunca se imprime."""
    destino = os.environ.get("ML_NUEVO_REFRESH")
    if destino and t.get("refresh_token"):
        with open(destino, "w") as f:
            f.write(t["refresh_token"])
        os.chmod(destino, 0o600)


def access_token(codigo):
    # ML_TOKEN_FILE: para que varios pasos de un mismo workflow usen una sola autorización (el código es de un solo uso)
    archivo = os.environ.get("ML_TOKEN_FILE")
    if archivo and os.path.exists(archivo):
        import json
        t = json.load(open(archivo))
        log(f"Conectado a Mercado Libre (usuario {t['user_id']}, autorización del paso anterior)")
        return t["access_token"], t["user_id"]
    codigo = (codigo or "").strip()
    refresh = (os.environ.get("ML_REFRESH_TOKEN") or "").strip()
    if not codigo and refresh:   # modo automático: renueva el acceso con la llave guardada en GitHub Secrets
        r = requests.post(f"{API}/oauth/token", timeout=30, headers={"accept": "application/json"},
                          data={"grant_type": "refresh_token", "client_id": os.environ["ML_CLIENT_ID"],
                                "client_secret": os.environ["ML_CLIENT_SECRET"], "refresh_token": refresh})
        if r.status_code != 200:
            raise SystemExit(f"Mercado Libre rechazó la llave guardada ({r.status_code}). Hay que conectar de nuevo "
                             "con el proceso «Conectar sincronización automática».")
        t = r.json()
        _guardar_refresh(t)
        log(f"Conectado a Mercado Libre (usuario {t.get('user_id')}, automático)")
        if archivo:
            import json
            json.dump({"access_token": t["access_token"], "user_id": t["user_id"]}, open(archivo, "w"))
            os.chmod(archivo, 0o600)
        return t["access_token"], t["user_id"]
    if "code=" in codigo:                      # por si pegan la dirección completa
        codigo = codigo.split("code=", 1)[1].split("&", 1)[0]
    if not codigo.startswith("TG-"):
        raise SystemExit("Falta el código: pegá el texto que empieza con TG- (está en la "
                         "dirección del navegador después de autorizar, luego de 'code=').")
    for v in ("ML_CLIENT_ID", "ML_CLIENT_SECRET"):
        if not os.environ.get(v):
            raise SystemExit(f"Falta el secret {v} en GitHub.")
    r = requests.post(f"{API}/oauth/token", timeout=30,
                      headers={"accept": "application/json"},
                      data={"grant_type": "authorization_code",
                            "client_id": os.environ["ML_CLIENT_ID"],
                            "client_secret": os.environ["ML_CLIENT_SECRET"],
                            "code": codigo, "redirect_uri": REDIRECT_URI})
    if r.status_code != 200:
        raise SystemExit(f"Mercado Libre rechazó el código ({r.status_code}): {r.text}\n"
                         "El código vale ~10 minutos y un solo uso: autorizá de nuevo y "
                         "corré el proceso enseguida.")
    t = r.json()
    esperado = (os.environ.get("ML_USER_ESPERADO") or "").strip()
    if esperado and str(t.get("user_id")) != esperado:
        raise SystemExit(f"Cuenta equivocada: se autorizó el usuario {t.get('user_id')} y este "
                         f"proceso es para el usuario {esperado}. No se tocó nada. Autorizá de "
                         "nuevo iniciando sesión con la cuenta correcta (ventana de incógnito).")
    log(f"Conectado a Mercado Libre (usuario {t.get('user_id')})")
    _guardar_refresh(t)
    if archivo:
        import json
        json.dump({"access_token": t["access_token"], "user_id": t["user_id"]}, open(archivo, "w"))
        os.chmod(archivo, 0o600)
    return t["access_token"], t["user_id"]


class ML:
    def __init__(self, codigo):
        self.token, self.user_id = access_token(codigo)
        self.ses = requests.Session()
        self.ses.headers["Authorization"] = f"Bearer {self.token}"

    def pedir(self, metodo, ruta, reintentos=4, **kw):
        for intento in range(1, reintentos + 1):
            r = self.ses.request(metodo, f"{API}{ruta}", timeout=60, **kw)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(5 * intento)
                continue
            if r.status_code == 403 and metodo == "GET" and intento < reintentos:   # bloqueo pasajero de ML al leer mucho
                time.sleep(10 * intento)
                continue
            return r
        return r

    def put(self, ruta, cuerpo):
        return self.pedir("PUT", ruta, json=cuerpo)

    def get(self, ruta, **params):
        r = self.pedir("GET", ruta, params=params)
        r.raise_for_status()
        return r.json()

    def ids_publicaciones(self, **filtros):
        """Todos los IDs de publicaciones del vendedor (búsqueda con scroll)."""
        ids, scroll = [], None
        while True:
            params = {"search_type": "scan", "limit": 100, **filtros}
            if scroll:
                params["scroll_id"] = scroll
            d = self.get(f"/users/{self.user_id}/items/search", **params)
            lote = d.get("results") or []
            if not lote:
                break
            ids += lote
            scroll = d.get("scroll_id")
        return ids

    def _item(self, iid, atributos):
        """Una publicación sola (GET /items/{id}); reintenta solo ante 429/5xx."""
        for intento in range(1, 5):
            r = self.ses.get(f"{API}/items/{iid}", params={"attributes": atributos}, timeout=60)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(3 * intento)
                continue
            return r.json() if r.status_code == 200 else None
        return None

    def publicaciones(self, ids, atributos="id,title,status,price,available_quantity,"
                                           "seller_custom_field,attributes,variations,shipping"):
        """Detalle de publicaciones. Usa el pedido múltiple (de a 20); si Mercado Libre lo rechaza
        con 'ResourceDeprecated' (ya no lo permite para esta app/cuenta), pasa a pedirlas de a una,
        en paralelo, sin esperas largas."""
        from concurrent.futures import ThreadPoolExecutor
        for i in range(0, len(ids), 20):
            tramo = ids[i:i + 20]
            lote = None
            if getattr(self, "multiget", True):
                for intento in range(4):   # 403 pasajero: espera y reintenta; si sigue, saltea el tramo
                    r = self.ses.get(f"{API}/items", params={"ids": ",".join(tramo), "attributes": atributos},
                                     timeout=60)
                    if r.status_code == 200:
                        lote = [x["body"] for x in r.json() if x.get("code") == 200]
                        break
                    if r.status_code == 410 or (r.status_code == 403 and "deprecated" in r.text.lower()):
                        log("   Mercado Libre ya no permite el pedido múltiple (/items?ids=) en esta cuenta: "
                            "se leen las publicaciones de a una")
                        self.multiget = False
                        break
                    log(f"   aviso: ML rechazó un tramo de publicaciones ({r.status_code} {r.text[:200]}); "
                        f"reintento {intento + 1}/3")
                    time.sleep(30 * (intento + 1))
            if lote is None and not getattr(self, "multiget", True):
                with ThreadPoolExecutor(max_workers=5) as ex:
                    lote = [x for x in ex.map(lambda iid: self._item(iid, atributos), tramo) if x]
                if len(lote) < len(tramo):
                    log(f"   no se pudieron leer {len(tramo) - len(lote)} publicaciones de este tramo")
            if lote is None:
                log(f"   se saltean {len(tramo)} publicaciones que ML no devolvió")
                continue
            yield from lote


def sku_de(item):
    """SKU de una publicación: atributo SELLER_SKU o, si no, seller_custom_field."""
    for a in item.get("attributes") or []:
        if a.get("id") == "SELLER_SKU" and a.get("value_name"):
            return a["value_name"]
    return item.get("seller_custom_field") or ""
