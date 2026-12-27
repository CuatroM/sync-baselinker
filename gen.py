import json, urllib.parse, os
D, M = 1280, 390
WA = "https://wa.me/5493515478486"
def wa(txt): return WA + "?text=" + urllib.parse.quote(txt)
IMG = lambda i: f"https://static.wixstatic.com/media/{i}"
L, S = [], []          # desktop layout/style blocks
LM, SM = [], []        # mobile
def rule(lst, cls, body, ref):
    lst.append(f".{cls} {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n" + "".join(f"    {l};\n" for l in body) + "}")
def lay(cls, d, m): rule(L, cls, d, D); rule(LM, cls, m, M)
def sty(cls, d, m=None): rule(S, cls, d, D); rule(SM, cls, m or [], M)
def wrap(lines): return "@origami-target internal-container-content-wrapper {\n" + "".join(f"        {l};\n" for l in lines) + "    }"
def ic_rule(cls, lines_d, lines_m):
    # InternalContainer with wrapper block
    for lst, ref, lines in ((L, D, lines_d), (LM, M, lines_m)):
        lst.append(f".{cls} {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    min-width: --spx(0);\n    {wrap(lines)}\n}}")
def bg_layout(cls):
    b = ["width: auto", "height: auto", "align-self: stretch", "justify-self: stretch", "grid-row: 1 / -1", "grid-column: 1 / -1", "position: relative"]
    lay(cls, b, b)
def pos(r, c="1 / 2"): return [f"grid-row: {r}", f"grid-column: {c}"]
def leaf(w, r, c="1 / 2", al="start", js="start", mt=0, mb=0, ml=0, mr=0, unit="spx"):
    f = (lambda v: f"--spx({v})") if unit == "spx" else (lambda v: f"{v}px")
    return [f"width: {w}", "height: auto", "min-width: 0px", *pos(r, c), f"align-self: {al}", f"justify-self: {js}",
            f"margin-top: {f(mt)}", f"margin-bottom: {f(mb)}", f"margin-left: {f(ml)}", f"margin-right: {f(mr)}", "position: relative"]
def quartet(slot, color=None, extra=()):
    return [f"font: var(--wst-{slot}-font)", f"color: {color or f'var(--wst-{slot}-color)'}",
            f"letter-spacing: var(--wst-{slot}-letter-spacing)", f"text-decoration-line: var(--wst-{slot}-text-decoration)", *extra]
BOX = lambda s: [f"--borderBottomStyle: var(--wst-box-{s}-border-bottom-style)", f"--backdropFilter: var(--wst-box-{s}-backdrop-filter)",
    f"--borderBottomWidth: var(--wst-box-{s}-border-bottom-width)", f"--borderBottomColor: var(--wst-box-{s}-border-bottom-color)",
    f"--borderStartEndRadius: var(--wst-box-{s}-border-top-right-radius)", f"--boxShadow: var(--wst-box-{s}-box-shadow)",
    f"--borderInlineEndWidth: var(--wst-box-{s}-border-right-width)", f"--borderTopWidth: var(--wst-box-{s}-border-top-width)",
    f"--borderInlineStartColor: var(--wst-box-{s}-border-left-color)", f"--borderStartStartRadius: var(--wst-box-{s}-border-top-left-radius)",
    f"--borderInlineStartWidth: var(--wst-box-{s}-border-left-width)", f"--borderTopStyle: var(--wst-box-{s}-border-top-style)",
    f"--borderEndStartRadius: var(--wst-box-{s}-border-bottom-left-radius)", f"--borderInlineStartStyle: var(--wst-box-{s}-border-left-style)",
    f"--borderInlineEndStyle: var(--wst-box-{s}-border-right-style)", f"--borderInlineEndColor: var(--wst-box-{s}-border-right-color)",
    f"--borderTopColor: var(--wst-box-{s}-border-top-color)", f"--borderEndEndRadius: var(--wst-box-{s}-border-bottom-right-radius)"]
BOXBG = lambda s: [f"--backgroundColor: var(--wst-box-{s}-background-color)", f"--backgroundImage: var(--wst-box-{s}-background-image)", f"--backgroundColorOpacity: var(--wst-box-{s}-background-color-opacity)"]
def fill(color): return [f"--backgroundColor: {color}", "--backgroundImage: none", "--backgroundColorOpacity: 1"]

def rt(cls, html): return f'<WRichText className="{cls}" richText={{{{ html: {json.dumps(html, ensure_ascii=False)}, id: "dataItem-{cls}", type: "Builder.RichText" }}}} />'
def img(cls, iid, alt): return (f'<Image id="{cls}" className="{cls}" displayMode={{"fit"}} image={{{{ name: "{iid}", uri: "{IMG(iid)}", width: 1200, height: 1200, alt: {json.dumps(alt, ensure_ascii=False)}, type: "Builder.Image" }}}} />')
def btn(cls, label, url):
    return f'<Button className="{cls}" label={json.dumps(label, ensure_ascii=False)} link={{{{ type: "ExternalLink", id: "dataItem-{cls}", url: {json.dumps(url)}, target: "_blank" }}}} />'
def btn_style(cls, slot):
    S.append(f".{cls} {{\n    @apply --button-{slot};\n    --preset: baseButton;\n}}")
    S.append(f".{cls} .label {{\n    @apply --button-{slot}-label;\n}}")
def box(cls, inner_jsx, bgcls=None):
    bl = f' backgroundLayer={{[<Background className="{bgcls}" />]}}' if bgcls else ""
    return f'<BoxContainer className="{cls}" children={{\n<InternalContainer className="{cls}-ic"{bl}>\n{inner_jsx}\n</InternalContainer>\n}} />'
def cols(n): return " ".join(["minmax(0px, 1fr)"] * n)
def rows(n, last="1fr", band="min-content"): return " ".join([band] * (n - 1) + [last]) if n > 1 else last

sections = []
def section(sid, row, inner, pads_d, pads_m, canvas_d, canvas_m, bg_style):
    sections.append(f'<Section id="{sid}" className="{sid}">\n<InternalContainer className="{sid}-ic" backgroundLayer={{[<Background className="{sid}-bg" />]}}>\n{inner}\n</InternalContainer>\n</Section>')
    b = ["width: auto", "height: auto", "min-width: 0px", "min-height: 0px", f"grid-row: {row} / {row+1}", "grid-column: 1 / 2", "align-self: stretch", "justify-self: stretch", "position: relative"]
    lay(sid, b, b)
    for lst, ref, pads, canvas in ((L, D, pads_d, canvas_d), (LM, M, pads_m, canvas_m)):
        u = (lambda v: f"--spx({v})") if ref == D else (lambda v: f"{v}px")
        w = ["display: grid", *canvas, f"padding-top: {u(pads[0])}", f"padding-bottom: {u(pads[1])}", f"padding-left: {u(pads[2])}", f"padding-right: {u(pads[2])}", "--content-max-width: var(--contentMaxWidth, 99999999999px)"]
        lst.append(f".{sid}-ic {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    width: 100%;\n    min-height: 0px;\n    {wrap(w)}\n}}")
    bg_layout(f"{sid}-bg"); sty(f"{sid}-bg", bg_style)

def heading_block(p, eyebrow, title, light=False, center=False, title_w="70%"):
    js = "center" if center else "start"
    ta = ["text-align: center"] if center else []
    lay(f"{p}-eye", leaf("100%", "1 / 2", js=js, mb=12), leaf("100%", "1 / 2", js=js, mb=8, unit="px"))
    lay(f"{p}-tt", leaf(title_w, "2 / 3", js=js), leaf("100%", "2 / 3", js=js, unit="px"))
    sty(f"{p}-eye", quartet("paragraph-3", "var(--wst-accent-3-color)" if light else "var(--wst-accent-2-color)", ["text-transform: uppercase", "letter-spacing: 0.14em", *ta]))
    sty(f"{p}-tt", quartet("heading-2", "var(--wst-base-1-color)" if light else None, ta))
    return rt(f"{p}-eye", f"<p>{eyebrow}</p>") + "\n" + rt(f"{p}-tt", f"<h2>{title}</h2>")

def card_grid(p, items, ncols_d, ncols_m, row, make_card, gap_d=24, gap_m=12, mt=40):
    n = len(items); rd = -(-n // ncols_d); rm = -(-n // ncols_m)
    lay(p, leaf("100%", f"{row} / {row+1}", mt=mt), leaf("100%", f"{row} / {row+1}", mt=24, unit="px"))
    ic_rule(f"{p}-ic", [f"grid-template-columns: {cols(ncols_d)}", f"grid-template-rows: {' '.join(['auto']*rd)}", f"row-gap: --spx({gap_d})", f"column-gap: --spx({gap_d})", "padding-top: --spx(0)", "padding-bottom: --spx(0)", "padding-left: --spx(0)", "padding-right: --spx(0)"],
                       ["display: grid" if False else f"grid-template-columns: {cols(ncols_m)}", f"grid-template-rows: {' '.join(['auto']*rm)}", f"row-gap: {gap_m}px", f"column-gap: {gap_m}px", "padding-top: 0px", "padding-bottom: 0px", "padding-left: 0px", "padding-right: 0px"])
    # fix: ensure display grid first
    for lst in (L, LM):
        lst[-1] = lst[-1].replace("internal-container-content-wrapper {\n", "internal-container-content-wrapper {\n        display: grid;\n", 1) if "display: grid" not in lst[-1] else lst[-1]
    cards = []
    for i, it in enumerate(items):
        c = f"{p}{i+1}"
        rdi, cdi = divmod(i, ncols_d); rmi, cmi = divmod(i, ncols_m)
        bx = lambda r, cc: ["width: 100%", "height: auto", "min-width: 0px", f"grid-row: {r+1} / {r+2}", f"grid-column: {cc+1} / {cc+2}", "align-self: stretch", "justify-self: stretch", "position: relative"]
        lay(c, bx(rdi, cdi), bx(rmi, cmi))
        cards.append(make_card(c, it))
    return box(p, "\n".join(cards))

def card_ic(c, nrows, pad_d=16, pad_m=12, slot="secondary", bgcolor=None):
    ic_rule(f"{c}-ic", ["display: grid", "grid-template-columns: minmax(0px, 1fr)", f"grid-template-rows: {rows(nrows)}", f"padding-top: --spx({pad_d})", f"padding-bottom: --spx({pad_d})", f"padding-left: --spx({pad_d})", f"padding-right: --spx({pad_d})"],
                      ["display: grid", "grid-template-columns: minmax(0px, 1fr)", f"grid-template-rows: {rows(nrows)}", f"padding-top: {pad_m}px", f"padding-bottom: {pad_m}px", f"padding-left: {pad_m}px", f"padding-right: {pad_m}px"])
    sty(f"{c}-ic", BOX(slot))
    bg_layout(f"{c}-bg"); sty(f"{c}-bg", fill(bgcolor) if bgcolor else BOXBG(slot))

# ---------- S1 HERO ----------
p = "hero"
lay("hero-c1", ["width: auto", "height: auto", "min-width: 0px", "min-height: 0px", "max-width: 99999px", "max-height: 99999px", *pos("1 / 2", "1 / 2"), "align-self: stretch", "justify-self: stretch", "position: relative"],
               ["width: auto", "height: auto", "min-width: 0px", "min-height: 0px", "max-width: 99999px", "max-height: 99999px", *pos("1 / 2", "1 / 2"), "align-self: stretch", "justify-self: stretch", "position: relative"])
lay("hero-c2", ["width: auto", "height: auto", "min-width: 0px", "min-height: 0px", "max-width: 99999px", "max-height: 99999px", *pos("1 / 2", "2 / 3"), "align-self: stretch", "justify-self: stretch", "position: relative"],
               ["width: auto", "height: auto", "min-width: 0px", "min-height: 0px", "max-width: 99999px", "max-height: 99999px", *pos("2 / 3", "1 / 2"), "align-self: stretch", "justify-self: stretch", "position: relative"])
ic_rule("hero-c1-ic", ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content min-content 1fr", "align-content: center", "padding-top: --spx(0)", "padding-bottom: --spx(0)", "padding-left: --spx(0)", "padding-right: --spx(0)"],
                      ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content min-content 1fr", "padding-top: 0px", "padding-bottom: 0px", "padding-left: 0px", "padding-right: 0px"])
ic_rule("hero-c2-ic", ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: 1fr", "padding-top: --spx(24)", "padding-bottom: --spx(24)", "padding-left: --spx(24)", "padding-right: --spx(24)"],
                      ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: 1fr", "padding-top: 16px", "padding-bottom: 16px", "padding-left: 16px", "padding-right: 16px"])
sty("hero-c2-ic", BOX("secondary")); bg_layout("hero-c2-bg"); sty("hero-c2-bg", BOXBG("secondary"))
lay("hero-eye", leaf("100%", "1 / 2", mt=40, mb=16), leaf("100%", "1 / 2", mb=10, unit="px"))
lay("hero-tt", leaf("100%", "2 / 3", mb=20), leaf("100%", "2 / 3", mb=14, unit="px"))
lay("hero-tx", leaf("92%", "3 / 4", mb=32), leaf("100%", "3 / 4", mb=24, unit="px"))
sty("hero-eye", quartet("paragraph-3", "var(--wst-accent-2-color)", ["text-transform: uppercase", "letter-spacing: 0.14em"]))
sty("hero-tt", quartet("heading-1")); sty("hero-tx", quartet("paragraph-1", "var(--wst-shade-3-color)"))
lay("hero-btns", ["width: max-content", "height: auto", "min-height: 0px", *pos("4 / 5"), "align-self: start", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(40)", "position: relative"],
                 ["width: 100%", "height: auto", "min-height: 0px", *pos("4 / 5"), "align-self: start", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "position: relative"])
for lst, ref, fd in ((L, D, "row"), (LM, M, "column")):
    u = "--spx(0)" if ref == D else "0px"
    lst.append(f".hero-btns-ic {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    min-width: --spx(0);\n    {wrap(['display: flex', f'flex-direction: {fd}', f'padding-top: {u}', f'padding-bottom: {u}', f'padding-left: {u}', f'padding-right: {u}'])}\n}}")
lay("hero-b1", ["align-self: center", "order: 1", "width: --spx(230)", "height: auto", "margin-right: --spx(12)", "position: relative"], ["align-self: stretch", "order: 1", "width: 100%", "height: auto", "margin-bottom: 12px", "position: relative"])
lay("hero-b2", ["align-self: center", "order: 2", "width: --spx(210)", "height: auto", "position: relative"], ["align-self: stretch", "order: 2", "width: 100%", "height: auto", "position: relative"])
btn_style("hero-b1", "primary"); btn_style("hero-b2", "secondary")
lay("hero-img", ["width: 100%", "height: --spx(460)", "min-width: 0px", *pos("1 / 2"), "align-self: center", "justify-self: center", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                ["width: 100%", "height: 280px", "min-width: 0px", *pos("1 / 2"), "align-self: center", "justify-self: center", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
hero_c1 = "\n".join([rt("hero-eye", "<p>Distribuidor de productos FEMA</p>"), rt("hero-tt", "<h1>Que el trabajo no se detenga.</h1>"),
    rt("hero-tx", "<p>Generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos FEMA. Te asesoramos para que elijas el equipo justo para tu trabajo.</p>"),
    box("hero-btns", btn("hero-b1", "Pedir presupuesto", wa("Hola! Quiero pedir un presupuesto.")) + "\n" + btn("hero-b2", "Escribinos por WhatsApp", WA))])
hero_c2 = img("hero-img", "d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", "Generador diésel insonorizado FEMA")
section("hero", 2, box("hero-c1", hero_c1) + "\n" + box("hero-c2", hero_c2, "hero-c2-bg"), (64, 80, 64), (32, 48, 16),
        ["grid-template-columns: minmax(0px, 1fr) minmax(0px, 1fr)", "grid-template-rows: 1fr", "column-gap: --spx(56)", "row-gap: --spx(0)"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content 1fr", "column-gap: 0px", "row-gap: 32px"], fill("var(--wst-shade-1-color)"))

# ---------- S2 CATEGORIAS ----------
cats = [("Generadores", "d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg"), ("Compresores", "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg"),
        ("Hidrolavadoras", "d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg"), ("Motosierras y jardín", "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg"),
        ("Soldadoras", "d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg"), ("Herramientas eléctricas", "d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg"),
        ("Bombas y motobombas", "d93d2d_ff8459ccfd054eb6a828074af20700aa~mv2.jpg"), ("Construcción", "d93d2d_11dc0f57e03446e6a411087700330816~mv2.jpg")]
def cat_card(c, it):
    name, iid = it
    card_ic(c, 2)
    lay(f"{c}-img", ["width: 100%", "height: --spx(210)", "min-width: 0px", *pos("1 / 2"), "align-self: start", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                    ["width: 100%", "height: 130px", "min-width: 0px", *pos("1 / 2"), "align-self: start", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    lay(f"{c}-t", leaf("100%", "2 / 3", mt=14, mb=4), leaf("100%", "2 / 3", mt=10, unit="px"))
    sty(f"{c}-t", quartet("heading-6", None, ["text-align: center"]))
    return box(c, img(f"{c}-img", iid, name) + "\n" + rt(f"{c}-t", f"<h6>{name}</h6>"), f"{c}-bg")
inner = heading_block("cat", "Catálogo", "Comprá por categoría") + "\n" + card_grid("cg", cats, 4, 2, 3, cat_card)
section("categorias", 3, inner, (88, 88, 64), (48, 48, 16), ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"], fill("var(--wst-base-1-color)"))

# ---------- S3 DESTACADOS ----------
feat = [("Generador inverter 212 cc con ruedas", "d93d2d_fe1d51f597b74c8ca1ab1b9a8027fbf0~mv2.jpg"),
        ("Compresor silencioso FEMA 1,3 HP 50 L", "d93d2d_bd56fa9c55ae4809bcd64878cfb86dc9~mv2.jpg"),
        ("Hidrolavadora FEMA 110 bar 1400 W", "d93d2d_c4cbc0e9c6384e3aa75c0fc999e568ca~mv2.jpg"),
        ("Motobomba 2\" alta presión doble turbina", "d93d2d_76c40a9052b84d6691a3bdcc090ce297~mv2.jpg")]
def feat_card(c, it):
    name, iid = it
    card_ic(c, 3)
    lay(f"{c}-img", ["width: 100%", "height: --spx(230)", "min-width: 0px", *pos("1 / 2"), "align-self: start", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                    ["width: 100%", "height: 140px", "min-width: 0px", *pos("1 / 2"), "align-self: start", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    lay(f"{c}-t", leaf("100%", "2 / 3", mt=16, mb=16), leaf("100%", "2 / 3", mt=10, mb=10, unit="px"))
    lay(f"{c}-b", ["width: 100%", "height: auto", "min-width: 0px", *pos("3 / 4"), "align-self: end", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                  ["width: 100%", "height: auto", "min-width: 0px", *pos("3 / 4"), "align-self: end", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    sty(f"{c}-t", quartet("paragraph-2"))
    btn_style(f"{c}-b", "primary")
    return box(c, img(f"{c}-img", iid, name) + "\n" + rt(f"{c}-t", f"<p><strong>{name}</strong></p>") + "\n" + btn(f"{c}-b", "Consultar precio", wa(f"Hola! Quiero consultar por: {name}")), f"{c}-bg")
inner = heading_block("fe", "Destacados", "Equipos más consultados") + "\n" + card_grid("fg", feat, 4, 2, 3, feat_card)
section("destacados", 4, inner, (88, 88, 64), (48, 48, 16), ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"], fill("var(--wst-shade-1-color)"))

# ---------- S4 SERVICIOS (oscuro) ----------
serv = [("Servicio técnico", "Reparación y mantenimiento de equipos FEMA, con repuestos originales y diagnóstico claro."),
        ("Asesoramiento real", "Te ayudamos a elegir el equipo justo para tu trabajo, sin vueltas y con respuestas rápidas."),
        ("Repuestos y accesorios", "Repuestos para mantener tus máquinas en marcha. Consultá disponibilidad por WhatsApp.")]
def serv_card(c, it):
    t, tx = it
    card_ic(c, 2, 32, 24, "primary", "#26221F")
    lay(f"{c}-t", leaf("100%", "1 / 2", mb=12), leaf("100%", "1 / 2", mb=8, unit="px"))
    lay(f"{c}-x", leaf("100%", "2 / 3"), leaf("100%", "2 / 3", unit="px"))
    sty(f"{c}-t", quartet("heading-5", "var(--wst-base-1-color)")); sty(f"{c}-x", quartet("paragraph-2", "#CFC8BF"))
    return box(c, rt(f"{c}-t", f"<h5>{t}</h5>") + "\n" + rt(f"{c}-x", f"<p>{tx}</p>"), f"{c}-bg")
inner = heading_block("sv", "Por qué elegirnos", "Mucho más que vender equipos", light=True) + "\n" + card_grid("sg", serv, 3, 1, 3, serv_card)
section("servicios", 5, inner, (88, 88, 64), (48, 48, 16), ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"], fill("var(--wst-base-2-color)"))

# ---------- S5 CTA (naranja) ----------
lay("cta-tt", leaf("70%", "1 / 2", js="center", mb=16), leaf("100%", "1 / 2", js="center", mb=12, unit="px"))
lay("cta-tx", leaf("60%", "2 / 3", js="center", mb=32), leaf("100%", "2 / 3", js="center", mb=24, unit="px"))
lay("cta-b", ["width: --spx(260)", "height: auto", "min-width: 0px", *pos("3 / 4"), "align-self: start", "justify-self: center", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
             ["width: 100%", "height: auto", "min-width: 0px", *pos("3 / 4"), "align-self: start", "justify-self: center", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
sty("cta-tt", quartet("heading-2", None, ["text-align: center"])); sty("cta-tx", quartet("paragraph-1", None, ["text-align: center"]))
btn_style("cta-b", "secondary")
inner = "\n".join([rt("cta-tt", "<h2>¿Necesitás un presupuesto?</h2>"), rt("cta-tx", "<p>Contanos qué equipo buscás y te respondemos por WhatsApp con precio y disponibilidad.</p>"),
                   btn("cta-b", "Pedir presupuesto por WhatsApp", wa("Hola! Quiero pedir un presupuesto."))])
section("contacto", 6, inner, (80, 80, 64), (48, 48, 16), ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"], fill("var(--wst-accent-1-color)"))

# ---------- S6 NOTICIAS ----------
news = [("Cómo elegir un generador", "Potencia, tipo de combustible y arranque: qué mirar según el uso que le vas a dar."),
        ("Mantenimiento del compresor", "Purgar el tanque y revisar el aceite alarga la vida útil del equipo."),
        ("¿Qué hidrolavadora necesito?", "Presión y caudal: cómo elegir entre uso hogareño, profesional o industrial.")]
def news_card(c, it):
    t, tx = it
    card_ic(c, 2, 28, 20, "primary")
    lay(f"{c}-t", leaf("100%", "1 / 2", mb=10), leaf("100%", "1 / 2", mb=8, unit="px"))
    lay(f"{c}-x", leaf("100%", "2 / 3"), leaf("100%", "2 / 3", unit="px"))
    sty(f"{c}-t", quartet("heading-6")); sty(f"{c}-x", quartet("paragraph-2", "var(--wst-shade-3-color)"))
    return box(c, rt(f"{c}-t", f"<h6>{t}</h6>") + "\n" + rt(f"{c}-x", f"<p>{tx}</p>"), f"{c}-bg")
inner = heading_block("nw", "Noticias", "Consejos y novedades") + "\n" + card_grid("ng", news, 3, 1, 3, news_card)
section("noticias", 7, inner, (88, 96, 64), (48, 56, 16), ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"],
        ["grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr"], fill("var(--wst-base-1-color)"))

# ---------- write home ----------
page_data = open("page_data.txt").read()
jsx = f"""import Footer_kbgakgyt from '../../global/components/Footer_kbgakgyt'
import Header_mb7ogqqn from '../../global/components/Header_mb7ogqqn'
import {{ Page }} from '@wix/origami-system-components/Page'
import {{ Section }} from '@wix/origami-system-components/Section'
import {{ Background }} from '@origami-wrappers/wixSystemElements/background'
import InternalContainer from '@wix/origami-system-components/InternalContainer'
import {{ WRichText }} from '@origami-wrappers/wixEditorElements/wrichtext'
import {{ BoxContainer }} from '@origami-wrappers/wixEditorElements/boxcontainer'
import {{ Button }} from '@origami-wrappers/wixEditorElements/button'
import {{ Image }} from '@origami-wrappers/wixEditorElements/image'

export const Structure = () => (
    <Page
        id="c1dmp"
        className="c1dmp"
        data={{{page_data}}}
        header={{<Header_mb7ogqqn id="comp-mb7ogqrp" className="comp-mb7ogqrp" />}}
        footer={{<Footer_kbgakgyt id="comp-kbgakxmn" className="comp-kbgakxmn" />}}
        backgroundLayer={{[<Background id="comp-muxt9fxx" className="comp-muxt9fxx" />]}}
    >
{chr(10).join(sections)}
    </Page>
)
"""
os.makedirs("out/pages/(home)", exist_ok=True)
open("out/pages/(home)/structure.jsx", "w").write(jsx)
page_layout = open("page_layout.css").read()
open("out/pages/(home)/layout.css", "w").write(page_layout + "\n" + "\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(LM) + "\n}\n")
page_style = open("page_style.css").read()
SM_f = [b for b in SM if b.count("\n") > 3]
open("out/pages/(home)/style.css", "w").write(page_style + "\n" + "\n".join(S) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(SM_f) + "\n}\n")
json.dump({"components": {s: {"anchors": {"type": "AnchorInfo", "id": f"anchors-{s}", "name": s}} for s in ["categorias", "destacados", "servicios", "contacto", "noticias"]}}, open("out/anchors.json", "w"))
print("ok", len(jsx), sum(len(x) for x in L + LM), sum(len(x) for x in S + SM))
