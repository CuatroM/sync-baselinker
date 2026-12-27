import json, os
exec(open("lib.py").read())
_g3 = open("gen3.py").read()
exec(_g3.split('exec(open("lib.py").read())')[1].split("# ===== HERO")[0])   # helpers + IMG_ID
EMAIL = "nalbandianalexis@gmail.com"
def email_link(cls, subject): return f'{{{{ type: "EmailLink", id: "dataItem-{cls}", recipient: "{EMAIL}", subject: {json.dumps(subject, ensure_ascii=False)} }}}}'
def btn_any(cls, label, link_jsx): return f'<Button className="{cls}" label={json.dumps(label, ensure_ascii=False)} link={link_jsx} />'
def page_link(cls, href): return f'{{{{ target: "_self", href: "{href}" }}}}'
def button2(cls, label, link_jsx, slot, pos_d, pos_m, w_d, w_m="100%", js="start", al="start", mt=(0, 0), stack=None):
    s = button(cls, label, "https://x", slot, pos_d, pos_m, w_d, w_m, js, al, mt, stack)
    return btn_any(cls, label, link_jsx)
def reset():
    L.clear(); LM.clear(); S.clear(); SM.clear(); sections.clear()

def page_hero(p, eyebrow, title_html, text_html, buttons, img_key=None, alt=""):
    """buttons: list of (cls,label,link_jsx,slot,width)"""
    bl = []
    for j, (c, lab, lk, slot, w) in enumerate(buttons):
        bl.append(button2(c, lab, lk, slot, None, None, w, stack=(j + 1, 12 if j < len(buttons) - 1 else 0, 10 if j < len(buttons) - 1 else 0)))
    txt = "\n".join([
        text(f"{p}-e", f"<p>{eyebrow}</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(16, 10), color="var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
        text(f"{p}-t", title_html, "heading-1", (R(2), C1), (R(2), C1), mb=(18, 12)),
        text(f"{p}-x", text_html, "paragraph-1", (R(3), C1), (R(3), C1), w_d="92%", mb=(28, 20), color="var(--wst-shade-3-color)"),
        gridbox(f"{p}-btns", "\n".join(bl), ["grid-row: 4 / 5", "grid-column: 1 / 2"], ["grid-row: 4 / 5", "grid-column: 1 / 2"], None, None, None, None, w_d="max-content", flex=("row", "column"))])
    inner = gridbox(f"{p}-txt", txt, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                    "min-content min-content min-content 1fr", "min-content min-content min-content 1fr", al="center")
    two = img_key is not None
    if two:
        inner += "\n" + gridbox(f"{p}-pic", picture(f"{p}-img", IMG_ID[img_key], alt, (R(1), C1), (R(1), C1), 320, 220), ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 2 / 3", "grid-column: 1 / 2"],
                                "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (20, 20, 20, 20), (12, 12, 12, 12), al="center", paint="slot", slot="secondary")
    box_ = gridbox(f"{p}-box", inner, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"],
                   "minmax(0px, 1fr) minmax(0px, 1fr)" if two else "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "min-content 1fr" if two else "1fr",
                   (56, 56, 56, 56), (28, 20, 24, 20), 48, 24, paint="#FFF1E0")
    return box_

def cards(p, items, ncols_d, ncols_m, slot="secondary", numbered=False, title_slot="heading-6"):
    cs = []
    for i, (t, tx) in enumerate(items):
        c = f"{p}{i+1}"; parts = []; r = 1
        if numbered:
            parts.append(text(f"{c}-n", f"<p>0{i+1}</p>", "heading-3", (R(r), C1), (R(r), C1), mb=(8, 6), color="var(--wst-accent-1-color)")); r += 1
        parts.append(text(f"{c}-t", f"<p><strong>{t}</strong></p>", "paragraph-1", (R(r), C1), (R(r), C1), mb=(8, 6))); r += 1
        parts.append(text(f"{c}-x", tx if tx.startswith("<") else f"<p>{tx}</p>", "paragraph-2", (R(r), C1), (R(r), C1), color="var(--wst-shade-3-color)"))
        rd, cd = divmod(i, ncols_d); rm, cm = divmod(i, ncols_m)
        nr = r
        cs.append(gridbox(c, "\n".join(parts), [f"grid-row: {rd+1} / {rd+2}", f"grid-column: {cd+1} / {cd+2}"], [f"grid-row: {rm+1} / {rm+2}", f"grid-column: {cm+1} / {cm+2}"],
                          "minmax(0px, 1fr)", "minmax(0px, 1fr)", rows(nr), rows(nr), (24, 22, 24, 22), (18, 16, 18, 16), al="stretch", js="stretch", paint="slot", slot=slot))
    n = len(items); rd = -(-n // ncols_d); rm = -(-n // ncols_m)
    return gridbox(f"{p}g", "\n".join(cs), [f"grid-row: {R(2)}", f"grid-column: {C1}"], [f"grid-row: {R(2)}", f"grid-column: {C1}"], cols(ncols_d), cols(ncols_m),
                   " ".join(["auto"] * rd), " ".join(["auto"] * rm), gap_d=18, gap_m=10, mt_d=20, mt_m=14)

def cta(p, title, txt, buttons):
    inner = [text(f"{p}-t", f"<h4>{title}</h4>", "heading-4", (R(1), C1), (R(1), C1), mb=(6, 6), color="var(--wst-base-1-color)"),
             text(f"{p}-x", f"<p>{txt}</p>", "paragraph-2", (R(2), C1), (R(2), C1), color="#CFC8BF")]
    bl = [button2(c, lab, lk, slot, None, None, w, stack=(j + 1, 12 if j < len(buttons) - 1 else 0, 10 if j < len(buttons) - 1 else 0)) for j, (c, lab, lk, slot, w) in enumerate(buttons)]
    lay_btn = gridbox(f"{p}-btns", "\n".join(bl), ["grid-row: 1 / 3", "grid-column: 2 / 3"], ["grid-row: 3 / 4", "grid-column: 1 / 2"], None, None, None, None, w_d="max-content", js="end", al="center", flex=("row", "column"), mt_m=18)
    return gridbox(p, "\n".join(inner) + "\n" + lay_btn, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1.4fr) minmax(0px, 1fr)", "minmax(0px, 1fr)",
                   "min-content 1fr", "min-content min-content 1fr", (36, 40, 36, 40), (24, 20, 24, 20), 0, 0, paint="#161412")

WA_LINK = lambda c, msg: f'{{{{ type: "ExternalLink", id: "dataItem-{c}", url: {json.dumps(wa(msg))}, target: "_blank" }}}}'

def write_page(slug, pid, title, seo_title, seo_desc, nsec):
    pd = open("page_data.txt").read().replace("id: 'c1dmp'", f"id: '{pid}'").replace("title: 'Home'", f"title: {json.dumps(title, ensure_ascii=False)}")
    pd = pd.replace("pageTitleSEO: 'Alexis Nalbandian | Productos FEMA: equipos, herramientas y repuestos'", f"pageTitleSEO: {json.dumps(seo_title, ensure_ascii=False)}")
    pd = pd.replace("descriptionSEO: 'Distribuidor de productos FEMA: generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos. Pedí tu presupuesto por WhatsApp.'", f"descriptionSEO: {json.dumps(seo_desc, ensure_ascii=False)}")
    head = open("out/pages/(home)/structure.jsx").read().split("export const Structure")[0]
    jsx = head + f"""export const Structure = () => (
    <Page
        id="{pid}"
        className="{pid}"
        data={{{pd}}}
        header={{<Header_mb7ogqqn id="comp-mb7ogqrp" className="comp-mb7ogqrp" />}}
        footer={{<Footer_kbgakgyt id="comp-kbgakxmn" className="comp-kbgakxmn" />}}
        backgroundLayer={{[<Background id="comp-muxt9fxx" className="comp-muxt9fxx" />]}}
    >
{chr(10).join(sections)}
    </Page>
)
"""
    d = f"out/pages/{slug}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/structure.jsx", "w").write(jsx)
    rowsdef = " ".join(["auto"] * (nsec + 2))
    pl = open("page_layout.css").read().replace(".c1dmp {", f".{pid} {{").replace("grid-template-rows: auto auto auto auto auto auto auto auto;", f"grid-template-rows: {rowsdef};").replace("grid-row: 8 / 9;", f"grid-row: {nsec+2} / {nsec+3};")
    open(f"{d}/layout.css", "w").write(pl + "\n" + "\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(LM) + "\n}\n")
    SMf = [b for b in SM if b.count("\n") > 3]
    open(f"{d}/style.css", "w").write(open("page_style.css").read() + "\n" + "\n".join(S) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(SMf) + "\n}\n")
    json.dump({"components": {}}, open(f"{d}/unmapped.json", "w"))

PADS_P = ((24, 16, 64), (16, 8, 12)); PADS_C = ((24, 24, 64), (16, 16, 16)); PADS_E = ((16, 56, 64), (8, 40, 16))
# ================= SERVICIO TECNICO =================
reset()
sec("s1", 2, page_hero("sth", "Servicio técnico oficial FEMA y GAMMA", f"<h1>Servicio técnico<br>{ORANGE.format('autorizado')}</h1>",
    "<p>Más de 20 años reparando compresores, equipos de construcción e industriales y motores nafta y diésel. Recibimos equipos de todo el país.</p>",
    [("sth-b1", "Pedir presupuesto", WA_LINK("sth-b1", "Hola! Necesito servicio técnico para un equipo."), "primary", 210), ("sth-b2", "Escribir un email", email_link("sth-b2", "Consulta servicio técnico"), "secondary", 190)],
    "comp4", "Compresor FEMA"), pads=PADS_P)
sec("s2", 3, title_row("spe", "Especialidades") + "\n" + cards("spe", [
    ("Compresores", "Reparación y mantenimiento de compresores de todas las capacidades."),
    ("Construcción e industria", "Hormigoneras, compactadoras, generadores y otros equipos de obra e industriales."),
    ("Motores", "Motores nafta, diésel y de combustión.")], 3, 1), nrows=2, pads=PADS_C)
sec("s3", 4, title_row("ssv", "Qué hacemos") + "\n" + cards("ssv", [
    ("Puesta en marcha", "Dejamos listos los equipos nuevos para trabajar."),
    ("Mantenimiento preventivo", "Revisiones periódicas para evitar fallas y alargar la vida útil."),
    ("Reparaciones", "Primero diagnóstico y presupuesto; reparamos solo con tu aprobación."),
    ("Repuestos", "Repuestos para tus equipos FEMA y GAMMA."),
    ("Asesoramiento", "Te ayudamos a decidir si conviene reparar o reemplazar."),
    ("Envíos a todo el país", "Recibimos equipos de cualquier punto del país.")], 3, 1, slot="primary"), nrows=2, pads=PADS_C, bg="var(--wst-base-1-color)")
sec("s4", 5, title_row("spa", "Cómo pedir un presupuesto") + "\n" + cards("spa", [
    ("Contanos el problema", "Escribinos por WhatsApp o email con los datos del equipo y la falla. Fotos o un video corto ayudan."),
    ("Traé o enviá el equipo", "Si es por garantía, tené a mano la factura de compra."),
    ("Diagnóstico y presupuesto", "Revisamos el equipo y te pasamos el presupuesto."),
    ("Retirá tu equipo", "Con tu aprobación lo reparamos y te avisamos cuando está listo.")], 4, 1, numbered=True), nrows=2, pads=PADS_C)
sec("s5", 6, title_row("sga", "Garantía y envíos") + "\n" + cards("sga", [
    ("Garantía", "<p>Los productos tienen 6 meses de garantía. La aprobación del reclamo la define el fabricante o distribuidor, y el diagnóstico demora de 15 a 25 días hábiles.</p><p>No cubre consumibles, mal uso, reparaciones no autorizadas, sobrecargas o daños por la red eléctrica, ni falta de mantenimiento.</p>"),
    ("Envíos", "<p>Recibimos equipos de todo el país. El costo del envío depende de si se trata de un mantenimiento, una garantía aprobada o una garantía rechazada.</p>")], 2, 1, slot="primary"), nrows=2, pads=PADS_C)
sec("s6", 7, cta("stc", "¿Tu equipo necesita servicio técnico?", "Escribinos con los datos del equipo y una descripción de la falla.",
    [("stc-b1", "WhatsApp", WA_LINK("stc-b1", "Hola! Necesito servicio técnico para un equipo."), "primary", 160), ("stc-b2", "Email", email_link("stc-b2", "Consulta servicio técnico"), "primary", 140)]), pads=PADS_E)
write_page("serviciotecnico", "pstec", "Servicio técnico", "Servicio técnico oficial FEMA y GAMMA | Alexis Nalbandian",
           "Servicio técnico autorizado FEMA y GAMMA en Córdoba: compresores, equipos de construcción e industriales y motores. Recibimos equipos de todo el país.", 6)
# ================= TRABAJA CON NOSOTROS =================
reset()
sec("t1", 2, page_hero("twh", "Trabajá con nosotros", f"<h1>¡Formá parte<br>{ORANGE.format('del equipo!')}</h1>",
    "<p>Si te interesa sumarte, mandanos tus datos y tu CV por email o WhatsApp.</p>",
    [("twh-b1", "Enviar por email", email_link("twh-b1", "Trabajá con nosotros"), "primary", 200), ("twh-b2", "Escribir por WhatsApp", WA_LINK("twh-b2", "Hola! Quiero postularme para trabajar con ustedes."), "secondary", 220)]), pads=PADS_P)
sec("t2", 3, title_row("tdt", "Qué incluir en tu mensaje") + "\n" + cards("tdt", [
    ("Tus datos", "Nombre y apellido, teléfono y dirección."), ("Tu experiencia", "Contanos en qué trabajaste y qué sabés hacer."), ("Tu CV", "Adjuntalo en el email si lo tenés.")], 3, 1, numbered=True), nrows=2, pads=PADS_C)
sec("t3", 4, cta("ttc", "¿Listo para postularte?", f"Escribinos a {EMAIL}.", [("ttc-b1", "Enviar email", email_link("ttc-b1", "Trabajá con nosotros"), "primary", 180)]), pads=PADS_E)
write_page("trabaja-con-nosotros", "ptrab", "Trabajá con nosotros", "Trabajá con nosotros | Alexis Nalbandian", "Sumate al equipo de Alexis Nalbandian en Córdoba. Enviá tus datos y tu CV.", 3)
# ================= CONTACTO =================
reset()
sec("c1", 2, page_hero("coh", "Contacto", f"<h1>Ponete en<br>{ORANGE.format('contacto')}</h1>",
    "<p>Escribinos por consultas, asesoramiento o presupuestos. Te respondemos a la brevedad.</p>",
    [("coh-b1", "Escribir por WhatsApp", WA_LINK("coh-b1", "Hola! Quiero hacer una consulta."), "primary", 220), ("coh-b2", "Enviar email", email_link("coh-b2", "Consulta desde la web"), "secondary", 170)]), pads=PADS_P)
sec("c2", 3, title_row("cdt", "Datos de contacto") + "\n" + cards("cdt", [
    ("Teléfono y WhatsApp", '<p><a href="https://wa.me/5493515478486" target="_blank" rel="noreferrer noopener">+54 9 351 547-8486</a></p>'),
    ("Email", f'<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>'), ("Ubicación", "<p>Córdoba Capital, Argentina.</p>")], 3, 1), nrows=2, pads=PADS_C)
need = []
for i, (t, tx, msg) in enumerate([("Maquinaria", "Consultá precios y disponibilidad de equipos, herramientas y repuestos.", "Hola! Quiero consultar por maquinaria."),
                                  ("Servicio técnico", "Pedí un presupuesto de reparación o mantenimiento para tu equipo.", "Hola! Necesito servicio técnico para un equipo.")]):
    c = f"cn{i+1}"
    inner = "\n".join([text(f"{c}-t", f"<h4>{t}</h4>", "heading-4", (R(1), C1), (R(1), C1), mb=(8, 6)),
                       text(f"{c}-x", f"<p>{tx}</p>", "paragraph-2", (R(2), C1), (R(2), C1), mb=(18, 14), color="var(--wst-shade-3-color)"),
                       button2(f"{c}-b", "Consultar por WhatsApp", WA_LINK(f"{c}-b", msg), "primary", (R(3), C1), (R(3), C1), 240, al="end")])
    need.append(gridbox(c, inner, ["grid-row: 1 / 2", f"grid-column: {i+1} / {i+2}"], [f"grid-row: {i+1} / {i+2}", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                        "min-content min-content 1fr", "min-content min-content 1fr", (28, 28, 28, 28), (20, 18, 20, 18), al="stretch", js="stretch", paint="slot", slot="primary"))
sec("c3", 4, title_row("cnd", "¿Qué necesitás?") + "\n" + gridbox("cng", "\n".join(need), [f"grid-row: {R(2)}", f"grid-column: {C1}"], [f"grid-row: {R(2)}", f"grid-column: {C1}"], cols(2), cols(1), "auto", "auto auto", gap_d=18, gap_m=10, mt_d=20, mt_m=14),
    nrows=2, pads=((24, 56, 64), (16, 40, 16)))
write_page("contacto", "pcont", "Contacto", "Contacto | Alexis Nalbandian", "Contactanos por WhatsApp al +54 9 351 547-8486 o por email. Córdoba Capital, Argentina.", 3)
# ================= ACERCA DE =================
reset()
sec("a1", 2, page_hero("ach", "Acerca de", f"<h1>Maquinaria y herramientas<br>{ORANGE.format('para la construcción y la industria')}</h1>",
    "<p>Tenemos 30 años de experiencia en maquinaria y herramientas para la construcción y la industria, y somos servicio técnico oficial FEMA y GAMMA. Seguimos creciendo para ofrecerte cada vez más opciones en maquinaria y servicio técnico.</p>",
    [("ach-b1", "Contactanos", page_link("ach-b1", "/contacto"), "primary", 180), ("ach-b2", "Servicio técnico", page_link("ach-b2", "/serviciotecnico"), "secondary", 180)], "horm10", "Hormigonera FEMA"), pads=PADS_P)
sec("a2", 3, title_row("aun", "Nuestras unidades de negocio") + "\n" + cards("aun", [
    ("Venta", "Maquinaria, herramientas y repuestos para la construcción y la industria."), ("Alquiler", "Equipos para tu obra, por el tiempo que los necesites."),
    ("Servicio técnico", "Diagnóstico, reparación y mantenimiento. Servicio oficial FEMA y GAMMA.")], 3, 1, numbered=True), nrows=2, pads=((24, 56, 64), (16, 40, 16)))
write_page("acerca-de", "pacer", "Acerca de", "Acerca de | Alexis Nalbandian", "30 años en maquinaria y herramientas para la construcción y la industria. Venta, alquiler y servicio técnico oficial FEMA y GAMMA.", 2)
print("ok")
