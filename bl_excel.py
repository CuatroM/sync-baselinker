"""
Excel para cargar productos en BaseLinker — FORMATO FIJO para TODOS los proveedores (pedido del usuario):
  columnas SKU (con sufijo #PROVEEDOR) | TITULO | PRECIO | IVA | STOCK
  PRECIO y STOCK: números ENTEROS (no texto), sin decimales ni separadores de miles.
Uso: from bl_excel import guardar; guardar("salida/X_BaseLinker.xlsx", [(sku, titulo, precio, iva, stock), ...])
"""
import openpyxl

ENC = ["SKU", "TITULO", "PRECIO", "IVA", "STOCK"]


def guardar(ruta, filas):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "BaseLinker"
    ws.append(ENC)
    for sku, titulo, precio, iva, stock in filas:
        iva = float(str(iva).replace(",", ".").rstrip("%")) if iva not in (None, "") else None
        ws.append([str(sku), str(titulo), int(round(float(precio or 0))), int(iva) if iva is not None and iva == int(iva) else iva,
                   max(0, int(round(float(stock or 0))))])
    for c in ws["C"][1:] + ws["E"][1:]:
        c.number_format = "0"
    for col, w in zip("ABCDE", (26, 62, 12, 8, 8)):
        ws.column_dimensions[col].width = w
    wb.save(ruta)
    return ruta
