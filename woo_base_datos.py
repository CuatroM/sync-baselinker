"""Solo lectura: tamaño de cada tabla de la base de la web (informe de estado de WooCommerce)."""
from woo_catalogo import Woo, log

d = Woo().pedir("GET", "/system_status", params={"_fields": "database,environment"}).json()
db = d["database"]
log(f"total {db.get('database_size')}")
t = [(float(v["data"]), float(v["index"]), k, v.get("engine")) for g in db["database_tables"].values() for k, v in g.items()]
for a, i, k, e in sorted(t, key=lambda x: -x[0] - x[1])[:16]:
    log(f"{a + i:9.1f} MB  datos {a:.1f} índices {i:.1f}  {k} {e}")
e = d["environment"]
log(str({k: e.get(k) for k in ("version", "wp_version", "wp_cron", "log_directory_writable", "external_object_cache")}))
