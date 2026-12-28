import json, os, re
_g5 = open("gen5.py").read()
exec(_g5.split("PADS_P = ")[0])

CATS = [  # (nombre, slug, imagen)
 ("Construcción", "construccion", "7a9638_a840913016044974b72ae61fc4baf1b4~mv2.jpg"),
 ("Compresores", "compresores", "7a9638_2cfc72e057734e348f08a0c0e78e5cb8~mv2.jpg"),
 ("Jardinería", "jardineria", "7a9638_87909ba2a42a468ea6b19fc9a752869d~mv2.jpg"),
 ("Generadores", "generadores", "7a9638_9e44ebe0b0c541d89eb9c0b09cccf1d2~mv2.jpg"),
 ("Motobombas", "motobombas", "7a9638_fac6328fb2dd49a4b6b439377963d0e5~mv2.jpg"),
 ("Electrobombas", "electrobombas", "7a9638_346956203f4d48c3860a4ac5a3f559c8~mv2.jpg"),
 ("Soldadoras y consumibles", "soldadoras-y-consumibles", "7a9638_481b9ca64ec34c55aaec30c3ebe36a48~mv2.jpg"),
 ("Hidrolavadoras", "hidrolavadoras", "7a9638_c256d9e19f954f84bb1c19a64c3da510~mv2.jpg"),
 ("Herramientas eléctricas", "herramientas-electricas", "7a9638_551f501953994c68a0f6fb36de8ac3eb~mv2.jpg"),
 ("Herramientas manuales", "herramientas-manuales", "7a9638_62711cd7ce884ad6b27b625ac686762a~mv2.jpg"),
 ("Herramientas a batería", "herramientas-a-bateria", "d93d2d_8cab032fde2147fca51d0a9f0a0f32ae~mv2.jpg"),
 ("Abrasivos", "abrasivos", "7a9638_63effc720b9d4283b5d1ecfd59347980~mv2.jpg"),
 ("Motores", "motores", "7a9638_15a45422f02a4aeab34bcea63f3f7837~mv2.jpg"),
 ("Movimiento de carga", "movimiento-de-carga", "7a9638_c1416eef1af741b5ba266aae58a89001~mv2.jpg"),
 ("Aparejos", "aparejos", "7a9638_2c317a52ec934fe79b9e7c0c0b41f125~mv2.jpg"),
 ("Automotriz", "automotriz", "7a9638_57f72203e63a455db6d510b23d7dea44~mv2.jpg"),
 ("Escaleras", "escaleras", "7a9638_a3e44ebe01144d17bfe9c56bbad240f2~mv2.jpg"),
 ("Aspiradoras", "aspiradoras", "7a9638_9f480dc0286e40eda6f0f1153ee2dadd~mv2.jpg"),
 ("Energía renovable", "energía-renovable", "7a9638_1e40c204e5cd46dfb205055131d0011d~mv2.jpg"),
 ("Equipos para combustible", "equipos-y-accesorios-para-combustible", "7a9638_75038f6ce4204369835e314b4ea210b4~mv2.jpg"),
 ("Climatización", "climatizacion", "7a9638_3483a81ee9b94dc3a3d98af965594b87~mv2.jpg"),
 ("Sensitivas y amoladoras de banco", "sensitiva-y-amoladoras-de-banco", "7a9638_8345a96515ef4b2eaa22826a42b6962a~mv2.jpg"),
 ("Taladros de banco", "taladros-de-banco", "7a9638_72bf9509dcbb44e09653671b80258b24~mv2.jpg"),
 ("Tornos", "tornos", "7a9638_465392135a74426c8c01a14a55a2ccab~mv2.jpg"),
 ("Cajas de herramientas", "cajas-de-herramientas", "7a9638_fc618252f2bf45fe8670dcc5b7687de8~mv2.jpg"),
 ("Bosch", "bosch", "7a9638_7f2c23d1b41d43b8bf956677bf052709~mv2.jpg"),
 ("Adhesivos Tekbond", "adhesivos-tekbond", "7a9638_ddeca7fc63ad483a93429ba4f5ef4b5c~mv2.jpg"),
 ("Pinturas Tekbond", "pinturas-tek-bond", "7a9638_c3709803ee4548028294432aabbd9574~mv2.jpg"),
 ("Candados", "candados", "7a9638_8b8117e61db04a48a46113b29dd83043~mv2.jpg"),
 ("Seguridad", "seguridad", "7a9638_2a69525b333e4e83ab5eb98264c81af3~mv2.jpg"),
 ("Limpieza", "limpieza", "7a9638_473d825052f44b3ab64a83662963abb6~mv2.jpg"),
 ("Aire libre", "aire-libre", "7a9638_bb009d359e2a48688612167a1e64e475~mv2.jpg"),
 ("Rafia y nylon", "rafia-y-nylon", "7a9638_1f8dd2580fcb467e9bc91457b53f53f0~mv2.jpg"),
 ("Repuestos", "repuestos", "7a9638_8bd2d046650d4760bff2fa93c58e2f58~mv2.jpg"),
]
json.dump([[n, s] for n, s, _ in CATS], open("out/prod_cats.json", "w"), ensure_ascii=False)

reset()
# encabezado
head = "\n".join([
    text("pph-e", "<p>Catálogo</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(10, 6), color="var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
    text("pph-t", f"<h1>Productos por {ORANGE.format('categoría')}</h1>", "heading-2", (R(2), C1), (R(2), C1), mb=(10, 8)),
    text("pph-x", "<p>Elegí una categoría para ver todos sus productos y sus subcategorías.</p>", "paragraph-2", (R(3), C1), (R(3), C1), color="var(--wst-shade-3-color)")])
hl = gridbox("pph-l", head, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
             "min-content min-content 1fr", "min-content min-content 1fr", al="center")
allb = button2("pph-all", "Ver todos los productos", page_link("pph-all", "/category/all-products"), "primary", ("1 / 2", "2 / 3"), (R(2), C1), 240, w_m="max-content", al="center", js="end", mt=(0, 14))
hdr = gridbox("pph", hl + "\n" + allb, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"],
              "minmax(0px, 1fr) max-content", "minmax(0px, 1fr)", "1fr", "min-content min-content", (32, 40, 32, 40), (22, 18, 22, 18), 24, 0, paint="#FFF1E0")
sec("pp1", 2, hdr, pads=((24, 12, 64), (16, 8, 12)))

# grilla de categorías
ND, NM = 4, 2
tiles = []
for i, (n, slug, iid) in enumerate(CATS):
    c = f"pc{i+1:02d}"; href = f"/category/{slug}"
    pic = picture(f"{c}-img", iid, n, (R(1), C1), (R(1), C1), 200, 130)
    pic = pic.replace(' />', f' link={{{{ target: "_self", href: "{href}" }}}} />', 1)
    inner = "\n".join([pic,
        text(f"{c}-t", f"<p><strong>{n}</strong></p>", "paragraph-1", (R(2), C1), (R(2), C1), mt=(12, 8), mb=(10, 8)),
        button2(f"{c}-b", "Ver productos", page_link(f"{c}-b", href), "secondary", (R(3), C1), (R(3), C1), "100%", al="end")])
    rd, cd = divmod(i, ND); rm, cm = divmod(i, NM)
    tiles.append(gridbox(c, inner, [f"grid-row: {rd+1} / {rd+2}", f"grid-column: {cd+1} / {cd+2}"], [f"grid-row: {rm+1} / {rm+2}", f"grid-column: {cm+1} / {cm+2}"],
                         "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content min-content 1fr", "min-content min-content 1fr", (16, 16, 16, 16), (10, 10, 10, 10),
                         al="stretch", js="stretch", paint="slot", slot="secondary"))
n = len(CATS)
grid = gridbox("ppg", "\n".join(tiles), [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], cols(ND), cols(NM),
               " ".join(["auto"] * -(-n // ND)), " ".join(["auto"] * -(-n // NM)), gap_d=18, gap_m=10)
sec("pp2", 3, grid, pads=((16, 56, 64), (8, 40, 16)))
write_page("productos", "pprod", "Productos", "Productos por categoría | Alexis Nalbandian",
           "Equipos, herramientas y repuestos FEMA por categoría: construcción, compresores, jardinería, generadores, bombas y más.", 2)
print("ok", n)
