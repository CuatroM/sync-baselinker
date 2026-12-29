import json, os
exec(open("lib.py").read())
def u_(ref): return (lambda v: f"--spx({v})") if ref == D else (lambda v: f"{v}px")
def gridbox(cls, inner, pos_d, pos_m, cols_d, cols_m, rows_d, rows_m, pad_d=(0,0,0,0), pad_m=(0,0,0,0), gap_d=0, gap_m=0, w_d="100%", w_m="100%", mt_d=0, mt_m=0, mb_d=0, mb_m=0, al="start", js="start", paint=None, slot="primary", flex=None):
    """BoxContainer whose IC is a grid (or flex stack if flex=(dir_d,dir_m))."""
    lay(cls, [f"width: {w_d}", "height: auto", "min-width: 0px", "min-height: 0px", *pos_d, f"align-self: {al}", f"justify-self: {js}", f"margin-top: --spx({mt_d})", f"margin-bottom: --spx({mb_d})", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
             [f"width: {w_m}", "height: auto", "min-width: 0px", "min-height: 0px", *pos_m, f"align-self: {al}", f"justify-self: {js}", f"margin-top: {mt_m}px", f"margin-bottom: {mb_m}px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    for lst, ref, c, r, p, g in ((L, D, cols_d, rows_d, pad_d, gap_d), (LM, M, cols_m, rows_m, pad_m, gap_m)):
        u = u_(ref)
        if flex:
            w = ["display: flex", f"flex-direction: {flex[0] if ref == D else flex[1]}"]
        else:
            w = ["display: grid", f"grid-template-columns: {c}", f"grid-template-rows: {r}", f"row-gap: {u(g)}", f"column-gap: {u(g)}"]
        w += [f"padding-top: {u(p[0])}", f"padding-right: {u(p[1])}", f"padding-bottom: {u(p[2])}", f"padding-left: {u(p[3])}"]
        lst.append(f".{cls}-ic {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    min-width: --spx(0);\n    {wrap(w)}\n}}")
    bgcls = None
    if paint:
        bgcls = f"{cls}-bg"; sty(f"{cls}-ic", BOX(slot)); bg_layout(bgcls)
        sty(bgcls, BOXBG(slot) if paint == "slot" else fill(paint))
    return box(cls, inner, bgcls)
def text(cls, html, slot, pos_d, pos_m, w_d="100%", w_m="100%", js="start", mt=(0,0), mb=(0,0), color=None, extra=(), al="start"):
    lay(cls, leaf(w_d, pos_d[0], pos_d[1], al=al, js=js, mt=mt[0], mb=mb[0]), leaf(w_m, pos_m[0], pos_m[1], al=al, js=js, mt=mt[1], mb=mb[1], unit="px"))
    sty(cls, quartet(slot, color, extra)); return rt(cls, html)
def picture(cls, iid, alt, pos_d, pos_m, h_d, h_m, w_d="100%", w_m="100%", js="center", al="center"):
    lay(cls, [f"width: {w_d}", f"height: --spx({h_d})", "min-width: 0px", f"grid-row: {pos_d[0]}", f"grid-column: {pos_d[1]}", f"align-self: {al}", f"justify-self: {js}", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
             [f"width: {w_m}", f"height: {h_m}px", "min-width: 0px", f"grid-row: {pos_m[0]}", f"grid-column: {pos_m[1]}", f"align-self: {al}", f"justify-self: {js}", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    return img(cls, iid, alt)
def button(cls, label, url, slot, pos_d, pos_m, w_d, w_m="100%", js="start", al="start", mt=(0,0), stack=None):
    if stack:  # stack child: (order, margin_right_d, margin_bottom_m)
        o, mr, mbm = stack
        lay(cls, ["align-self: center", f"order: {o}", f"width: --spx({w_d})", "height: auto", f"margin-right: --spx({mr})" if mr else "margin-right: --spx(0)", "position: relative"],
                 ["align-self: stretch", f"order: {o}", f"width: {w_m}", "height: auto", f"margin-bottom: {mbm}px", "position: relative"])
    else:
        lay(cls, [f"width: --spx({w_d})" if isinstance(w_d, int) else f"width: {w_d}", "height: auto", "min-width: 0px", f"grid-row: {pos_d[0]}", f"grid-column: {pos_d[1]}", f"align-self: {al}", f"justify-self: {js}", f"margin-top: --spx({mt[0]})", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                 [f"width: {w_m}", "height: auto", "min-width: 0px", f"grid-row: {pos_m[0]}", f"grid-column: {pos_m[1]}", f"align-self: {al}", f"justify-self: {js}", f"margin-top: {mt[1]}px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    btn_style(cls, slot); return btn(cls, label, url)
C1 = "1 / 2"
def R(i): return f"{i} / {i+1}"
ORANGE = '<span style="color:#FF8C00">{}</span>'
PADS = ((40, 40, 64), (28, 28, 16))
def sec(sid, row, inner, nrows=1, pads=PADS, bg="var(--wst-base-1-color)"):
    section(sid, row, inner, pads[0], pads[1], ["grid-template-columns: minmax(0px, 1fr)", f"grid-template-rows: {rows(nrows)}"],
            ["grid-template-columns: minmax(0px, 1fr)", f"grid-template-rows: {rows(nrows)}"], fill(bg))
def title_row(p, t, sub=None):
    h = text(f"{p}-tt", f"<h3>{t}</h3>", "heading-3", (R(1), C1), (R(1), C1))
    return h
IMG_ID = {k: v for k, v in {
 "gen_diesel": "d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", "gen8000": "d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg",
 "gen24": "d93d2d_723f7c48e30848a0b175093ad97af677~mv2.jpg", "geninv": "d93d2d_fe1d51f597b74c8ca1ab1b9a8027fbf0~mv2.jpg",
 "comp4": "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", "compduca": "d93d2d_f6a6624bb35c45c3b8d1b937ddb02167~mv2.jpg",
 "hidro160": "d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg", "hidro110": "d93d2d_c4cbc0e9c6384e3aa75c0fc999e568ca~mv2.jpg", "hidroind": "d93d2d_d179e691ac8541a28aa804346f7920d2~mv2.jpg",
 "moto": "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", "sold": "d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg", "amol": "d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg",
 "mbomba33": "d93d2d_797d066e4c6d4e899c25f0f80aeb0240~mv2.jpg", "bombasum": "d93d2d_a439e407037845c5afb85e907d1d2294~mv2.jpg",
 "horm10": "d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", "horm7": "d93d2d_eb2107675feb444891ffa62276cf310a~mv2.jpg",
 "desmal": "d93d2d_e0c39c2c4c334929bed755fa48eab269~mv2.jpg", "motorweg": "d93d2d_33cb1da7e836496ca5b9c720e645b673~mv2.jpg", "taladro": "d93d2d_8cab032fde2147fca51d0a9f0a0f32ae~mv2.jpg"}.items()}
IMG_ID.update(json.load(open("img_override.json")) if os.path.exists("img_override.json") else {})
CONSULTA = "Hola! Quiero pedir un presupuesto."

# ===== HERO (banner redondeado) =====
txt = "\n".join([
  text("hero-chip", "<p>Distribuidor y service oficial FEMA · GAMMA</p>", "paragraph-3", (R(1), C1), (R(1), C1), w_d="max-content", w_m="max-content", mb=(18, 12), color="var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
  text("hero-tt", f"<h1>Que el trabajo<br>{ORANGE.format('no se detenga.')}</h1>", "heading-1", (R(2), C1), (R(2), C1), mb=(18, 12)),
  text("hero-tx", "<p>Generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos FEMA. Te asesoramos para que elijas el equipo justo.</p>", "paragraph-1", (R(3), C1), (R(3), C1), w_d="90%", mb=(28, 20), color="var(--wst-shade-3-color)"),
  gridbox("hero-btns", button("hero-b1", "Pedir presupuesto", wa(CONSULTA), "primary", None, None, 210, stack=(1, 12, 10)) + "\n" + button("hero-b2", "Ver categorías", WA, "secondary", None, None, 180, stack=(2, 0, 0)),
          ["grid-row: 4 / 5", "grid-column: 1 / 2"], ["grid-row: 4 / 5", "grid-column: 1 / 2"], None, None, None, None, w_d="max-content", flex=("row", "column"), mb_d=28, mb_m=20),
  text("hero-ben", "<p>✓ Asesoramiento real&nbsp;&nbsp;&nbsp;&nbsp;✓ Servicio técnico&nbsp;&nbsp;&nbsp;&nbsp;✓ Repuestos originales</p>", "paragraph-3", (R(5), C1), (R(5), C1), color="var(--wst-shade-3-color)"),
])
pic = gridbox("hero-pic", picture("hero-img", IMG_ID["gen_diesel"], "Generador diésel insonorizado FEMA", (R(1), C1), (R(1), C1), 380, 240),
              ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 2 / 3", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (20,20,20,20), (12,12,12,12), al="center", paint="slot", slot="secondary")
hero = gridbox("hero-box", gridbox("hero-txt", txt, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                                    "min-content min-content min-content min-content 1fr", "min-content min-content min-content min-content 1fr", al="center") + "\n" + pic,
               [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1fr) minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "min-content 1fr",
               (56, 56, 56, 56), (28, 20, 20, 20), 48, 24, paint="#FFF1E0")
for _lst in (L, LM, S, SM):
    _lst[:] = [b for b in _lst if not b.startswith('.hero-')]
# franja servicio técnico oficial FEMA / GAMMA
LOGO_FEMA, LOGO_GAMMA = "7a9638_347257d64a234d59aa0cb6be1625a210~mv2.png", "7a9638_557d4a06e18a47e28381819813177a4a~mv2.png"
stl = "\n".join([
  text("stof-e", "<p>Servicio técnico oficial</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(8, 6), color="#FF8C00", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
  text("stof-t", f"<h2>Somos servicio técnico oficial de<br>{ORANGE.format('FEMA y GAMMA')}</h2>", "heading-2", (R(2), C1), (R(2), C1), mb=(14, 10), color="#FFFFFF", extra=["font-size: --spx(36)"]),
  text("stof-x", "<p>Reparación y mantenimiento de tus equipos<br>con repuestos originales y garantía de 6 meses.</p>", "paragraph-2", (R(3), C1), (R(3), C1), mb=(18, 14), color="#FFF1E0"),
  button("stof-b", "Ver servicio técnico", "https://x", "primary", (R(4), C1), (R(4), C1), 240, w_m="100%")])
stleft = gridbox("stof-l", stl, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                 "min-content min-content min-content 1fr", "min-content min-content min-content 1fr", al="center")
lg = []
for k, (c, iid, alt, bg) in enumerate((("stof-f", LOGO_FEMA, "FEMA Alta Calidad", "#FFFFFF"), ("stof-g", LOGO_GAMMA, "GAMMA Máquinas", "#1B5AA6"))):
    lg.append(gridbox(c, picture(c + "-img", iid, alt, (R(1), C1), (R(1), C1), 110, 78), [f"grid-row: {k+1} / {k+2}", "grid-column: 1 / 2"], [f"grid-row: 1 / 2", f"grid-column: {k+1} / {k+2}"],
                      "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (20, 22, 20, 22), (12, 12, 12, 12), al="stretch", js="stretch", paint=bg))
stright = gridbox("stof-r", "\n".join(lg), ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 2 / 3", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr) minmax(0px, 1fr)",
                  "auto auto", "auto", gap_d=16, gap_m=10, al="center")
stof = gridbox("stof", stleft + "\n" + stright, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1.7fr) minmax(0px, 1fr)", "minmax(0px, 1fr)",
               "1fr", "min-content min-content", (56, 56, 56, 56), (28, 20, 28, 20), 48, 22, paint="#161412")
sec("hero", 2, stof, nrows=1, pads=((24, 16, 64), (16, 8, 12)))

# ===== CATEGORIAS (tira de 8) =====
cats = [("Construcción", "horm7"), ("Compresores", "comp4"), ("Jardinería", "moto"), ("Generadores", "gen8000"),
        ("Motobombas", "mbomba33"), ("Electrobombas", "bombasum"), ("Soldadoras", "sold"), ("Hidrolavadoras", "hidro160")]
tints = ["#FFF1E0", "#F3F0EB"]
IMG_ID.update({"motores": "d93d2d_4e9c580427444441be621f12e24973ec~mv2.jpg", "hmanual": "d93d2d_0b82384d14f241068275d52abd600fd3~mv2.jpg",
               "aparejo": "d93d2d_7135e0892d6c4adc89b2f2ba1550a6cc~mv2.jpg", "carga": "d93d2d_4cad71650553439286691204f1c46ffb~mv2.jpg",
               "auto": "d93d2d_d904c42ab5b549789757f8079e406ede~mv2.jpg", "escalera": "d93d2d_8b898bcc22734eb996cae4e1bbe0bd95~mv2.jpg", "abras": "d93d2d_30024e7c806741a29756b900e4f08466~mv2.jpg",
               "aspir": "d93d2d_2c9c47813cd54109ad9a33983355ede8~mv2.jpg"})
cats2 = cats + [("Abrasivos", "abras"), ("Herramientas eléctricas", "amol"), ("Herramientas manuales", "hmanual"), ("Aparejos", "aparejo"),
                ("Movimiento de carga", "carga"), ("Automotriz", "auto"), ("Escaleras", "escalera"), ("Aspiradoras", "aspir")]
CAT_SLUG = {"Construcción": "construccion", "Compresores": "compresores", "Jardinería": "jardineria", "Generadores": "generadores", "Motobombas": "motobombas",
            "Electrobombas": "electrobombas", "Soldadoras": "soldadoras-y-consumibles", "Hidrolavadoras": "hidrolavadoras", "Abrasivos": "abrasivos",
            "Herramientas eléctricas": "herramientas-electricas", "Herramientas manuales": "herramientas-manuales", "Aparejos": "aparejos",
            "Movimiento de carga": "movimiento-de-carga", "Automotriz": "automotriz", "Escaleras": "escaleras", "Aspiradoras": "aspiradoras"}
slides = []
for si in range(2):
    tiles = []
    for j, (n, k) in enumerate(cats2[si*8:(si+1)*8]):
        i = si*8 + j; c = f"ct{i+1}"
        lay(f"{c}-t", leaf("100%", R(2), C1, mt=10), leaf("100%", R(2), C1, mt=6, unit="px"))
        rule(S, f"{c}-t", ["font: normal normal 700 --spx(11)/1.3em archivo", "color: var(--wst-paragraph-3-color)", "letter-spacing: 0em", "text-decoration-line: none", "text-align: center", "text-transform: uppercase"], D)
        rule(SM, f"{c}-t", ["font: normal normal 700 10px/1.3em archivo"], M)
        href = "/category/" + CAT_SLUG[n]
        inner = picture(f"{c}-img", IMG_ID[k], n, (R(1), C1), (R(1), C1), 104, 64).replace(" />", f' link={{{{ target: "_self", href: "{href}" }}}} />', 1) + "\n" + rt(f"{c}-t", f'<p><a href="{href}">{n}</a></p>')
        tiles.append(gridbox(c, inner, [f"grid-row: 1 / 2", f"grid-column: {j+1} / {j+2}"], [f"grid-row: {j//3+1} / {j//3+2}", f"grid-column: {j%3+1} / {j%3+2}"],
                             "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content 1fr", "min-content 1fr", (14,5,14,5), (8,3,8,3), al="stretch", js="stretch", paint=tints[i % 2]))
    sc = f"cs{si+1}"
    for lst, ref, cl, rw, g, p, pb in ((L, D, cols(8), "1fr", "--spx(14)", "--spx(2)", "--spx(44)"), (LM, M, cols(3), "auto auto auto", "8px", "2px", "40px")):
        lst.append(f".{sc}-ic {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    min-width: --spx(0);\n    {wrap(['display: grid', f'grid-template-columns: {cl}', f'grid-template-rows: {rw}', f'row-gap: {g}', f'column-gap: {g}', f'padding-top: {p}', f'padding-right: {p}', f'padding-bottom: {pb}', f'padding-left: {p}'])}\n}}")
    bg_layout(f"{sc}-bg"); sty(f"{sc}-bg", ["--backgroundColor: transparent", "--backgroundImage: none", "--backgroundColorOpacity: 1"])
    slides.append(f"{{ name: 'Categorías {si+1}', content: (\n<InternalContainer className=\"{sc}-ic\" backgroundLayer={{[<Background className=\"{sc}-bg\" />]}}>\n" + "\n".join(tiles) + "\n</InternalContainer>\n) }")
lay("ctg", ["width: 100%", "height: --spx(250)", "min-width: 0px", f"grid-row: {R(2)}", f"grid-column: {C1}", "align-self: start", "justify-self: start", "margin-top: --spx(20)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
           ["width: 100%", "height: 400px", "min-width: 0px", f"grid-row: {R(2)}", f"grid-column: {C1}", "align-self: start", "justify-self: start", "margin-top: 14px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
S.append(".ctg {\n    --preset: base;\n    --slide-indicators-position-horizontal: bottom;\n    --controls-padding: 6px;\n}")
S.append(".ctg .slideshow-pagination {\n    --spx-ref-width: 1280;\n    --spx-resolver-type: scale;\n    --dot-bg-color: #D9D2C7;\n    --dot-width: 11px;\n    --dot-height: 11px;\n    --dot-gap: 16px;\n    --dot-border-radius: 50%;\n}")
import re as _re
_ss = '<Slideshow className="ctg" autoplay={true} loop={true} autoplayDelay={3} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[\n' + ",\n".join(slides) + "\n]} />"
_ss = _re.sub(r'<(\w+) className="([^"]+)"', lambda m: f'<{m.group(1)} id="{m.group(2)}" className="{m.group(2)}"' if m.group(1) not in ("Image",) else m.group(0), _ss)
strip = _ss
sec("categorias", 3, title_row("cat", "Comprá por categoría") + "\n" + strip, nrows=2)

# ===== PROMOS (3 banners) =====
promos = [("Energía para tu obra", "Generadores", "Generadores nafta, diésel e inverter.", "gen24", "#FFF1E0", "primary", "Consultar"),
          ("Limpieza a presión", "Hidrolavadoras", "Para el hogar, el taller o la industria.", "hidroind", "#F3F0EB", "primary", "Consultar"),
          ("Servicio técnico", "Oficial FEMA y GAMMA", "Compresores, equipos de obra e industriales y motores.", "moto", "#161412", "primary", "Ver más")]
pcs = []
for i, (t, eye, tx, k, bg, slot, lab) in enumerate(promos):
    c = f"pr{i+1}"; dark = bg == "#161412"
    left = "\n".join([
        text(f"{c}-e", f"<p>{eye}</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(6, 4), color="var(--wst-accent-3-color)" if dark else "var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.12em"]),
        text(f"{c}-t", f"<h4>{t}</h4>", "heading-4", (R(2), C1), (R(2), C1), mb=(8, 6), color="var(--wst-base-1-color)" if dark else None),
        text(f"{c}-x", f"<p>{tx}</p>", "paragraph-3", (R(3), C1), (R(3), C1), mb=(16, 12), color="#CFC8BF" if dark else "var(--wst-shade-3-color)"),
        button(f"{c}-b", lab, wa(f"Hola! Quiero consultar por {eye.lower()}."), slot, (R(4), C1), (R(4), C1), 140, w_m="max-content")])
    lbox = gridbox(f"{c}-l", left, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                   "min-content min-content min-content 1fr", "min-content min-content min-content 1fr", al="center")
    pic = gridbox(f"{c}-p", picture(f"{c}-img", IMG_ID[k], eye, (R(1), C1), (R(1), C1), 150, 120), ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 1 / 2", "grid-column: 2 / 3"],
                  "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (8,8,8,8), (6,6,6,6), al="center", paint="#FFFFFF")
    pcs.append(gridbox(c, lbox + "\n" + pic, [f"grid-row: 1 / 2", f"grid-column: {i+1} / {i+2}"], [f"grid-row: {i+1} / {i+2}", "grid-column: 1 / 2"],
                       "minmax(0px, 1.7fr) minmax(0px, 1fr)", "minmax(0px, 1.2fr) minmax(0px, 1fr)", "1fr", "1fr", (24,20,24,24), (18,14,18,18), 14, 12, al="stretch", js="stretch", paint=bg))
sec("promos", 8, gridbox("prg", "\n".join(pcs), [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], cols(3), cols(1), "auto", "auto auto auto", gap_d=20, gap_m=12),
    pads=((16, 32, 64), (8, 24, 16)))

# ===== SECCIONES DE PRODUCTOS POR CATEGORIA =====
PCATS = [("Construcción", "531d7c5d-7f5e-4ff0-8681-acfae0a09f73", "construccion", "Hormigoneras, compactadoras, andamios y todo para la obra."),
         ("Compresores", "ad0497e3-4f88-4da8-be0d-18397ea484d0", "compresores", "Compresores de aire para el taller, la obra y la industria."),
         ("Jardinería", "297698f1-a892-45bf-832f-91ed5ab27d4f", "jardineria", "Motosierras, desmalezadoras y equipos para el parque."),
         ("Electrobombas", "e83b935c-a1b3-4d45-bcad-40fb993dd2a3", "electrobombas", "Bombas de agua sumergibles, periféricas y centrífugas.")]
PROV = {}
SHOW = {"construccion": ["0fb3ba82-e67c-4915-b4d9-489ff51ebf49", "0fb7f0e1-b60b-4e73-ab6f-2837d2aca6d1"],
        "compresores": ["0ff25bd7-939d-4d56-a4fc-679935a8fa9d", "9301ec61-8e8a-46d3-9108-265c22cea54b"],
        "jardineria": ["1acf281b-8037-4e4f-be8c-b34e83d3481d", "528a1b3d-1bd8-4090-a86b-aa83ac56fd02"],
        "electrobombas": ["9f56a2fa-7f14-4e84-8e8b-5f14c704edf7", "652d90b2-dda6-4249-8e15-74139690e51a"]}
PH = "{ name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' }"
def prod_rep(q):
    """Repeater de 5 productos (una diapositiva). q = prefijo de clases."""
    lay(f"{q}-rep", ["width: 100%", "height: auto", "min-width: 0px", "grid-row: 1 / 2", "grid-column: 1 / 2", "align-self: start", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                    ["width: 100%", "height: auto", "min-width: 0px", "grid-row: 1 / 2", "grid-column: 1 / 2", "align-self: start", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    rule(S, f"{q}-rep", ["padding-top: --spx(0)", "padding-bottom: --spx(0)", "padding-inline-end: --spx(0)", "padding-inline-start: --spx(0)", "--row-gap: --spx(16)", "--column-gap: --spx(16)", "--column-count: 5"], D)
    S.append(f".{q}-rep {{\n    --preset: cards;\n}}")
    rule(SM, f"{q}-rep", ["padding-top: 0px", "padding-bottom: 0px", "padding-inline-end: 0px", "padding-inline-start: 0px", "--row-gap: 8px", "--column-gap: 8px", "--column-count: 1"], M)
    ic_rule(f"{q}-it", ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: min-content min-content min-content 1fr", "row-gap: --spx(0)", "column-gap: --spx(0)", "padding-top: --spx(12)", "padding-bottom: --spx(12)", "padding-left: --spx(12)", "padding-right: --spx(12)"],
                       ["display: grid", "grid-template-columns: 76px minmax(0px, 1fr)", "grid-template-rows: min-content min-content 1fr", "row-gap: 0px", "column-gap: 12px", "padding-top: 8px", "padding-bottom: 8px", "padding-left: 8px", "padding-right: 8px"])
    sty(f"{q}-it", BOX("secondary")); bg_layout(f"{q}-itbg"); sty(f"{q}-itbg", BOXBG("secondary"))
    lay(f"{q}-img", ["width: 100%", "aspect-ratio: 1 / 1", "min-width: 0px", "grid-row: 1 / 2", "grid-column: 1 / 2", "align-self: start", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(10)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                    ["width: 76px", "aspect-ratio: 1 / 1", "min-width: 0px", "grid-row: 1 / 4", "grid-column: 1 / 2", "align-self: center", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    lay(f"{q}-nm", leaf("100%", R(2), C1, mb=4), leaf("100%", "1 / 2", "2 / 3", mb=2, unit="px"))
    sty(f"{q}-nm", quartet("paragraph-3"))
    lay(f"{q}-pr", leaf("100%", R(3), C1, mb=10), leaf("100%", "2 / 3", "2 / 3", mb=6, unit="px"))
    rule(S, f"{q}-pr", ["--row-gap: --spx(2)", "--align-items: start"], D)
    rule(S, f"{q}-pr .price-current-selling-price", ["color: var(--wst-base-2-color)", "font-size: --spx(17)"], D)
    lay(f"{q}-bt", ["width: 100%", "height: auto", "min-width: 0px", f"grid-row: {R(4)}", f"grid-column: {C1}", "align-self: end", "justify-self: start", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
                   ["width: max-content", "height: auto", "min-width: 0px", "grid-row: 3 / 4", "grid-column: 2 / 3", "align-self: end", "justify-self: start", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    btn_style(f"{q}-bt", "primary")
    ic_rule(f"{q}-em", ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: 1fr", "padding-top: --spx(24)", "padding-bottom: --spx(24)", "padding-left: --spx(24)", "padding-right: --spx(24)"],
                       ["display: grid", "grid-template-columns: minmax(0px, 1fr)", "grid-template-rows: 1fr", "padding-top: 16px", "padding-bottom: 16px", "padding-left: 16px", "padding-right: 16px"])
    bg_layout(f"{q}-embg"); sty(f"{q}-embg", fill("var(--wst-shade-1-color)"))
    lay(f"{q}-emt", leaf("100%", R(1), C1, js="center"), leaf("100%", R(1), C1, js="center", unit="px"))
    sty(f"{q}-emt", quartet("paragraph-2", "var(--wst-shade-3-color)", ["text-align: center"]))
    return f"""<Repeater className="{q}-rep" items={{ctx('productItems', {{ from: useProductListContext }})}} renderItem={{item => (
<ProductItemContextProvider productItem={{item}}>
<InternalContainer className="{q}-it" backgroundLayer={{[<Background className="{q}-itbg" />]}}>
<Image className="{q}-img" displayMode={{'fit'}} image={{ctx('mainMedia', {{ from: useProductContext, placeholder: {PH} }})}} link={{ctx('link', {{ from: useProductContext }})}} />
<WRichText className="{q}-nm" richText={{fn(textToRichText, ctx('name', {{ from: useProductContext }}), textEnum('p'), {{ placeholder: {{ id: 'dataItem-{q}-nm', type: 'Builder.RichText', html: '<p>Producto</p>' }} }})}} />
<ProductPrice className="{q}-pr" />
<Button className="{q}-bt" label={{'Ver producto'}} link={{ctx('link', {{ from: useProductContext }})}} />
</InternalContainer>
</ProductItemContextProvider>
)}} emptyStateContent={{
<InternalContainer className="{q}-em" backgroundLayer={{[<Background className="{q}-embg" />]}}>
<WRichText className="{q}-emt" richText={{{{ id: 'dataItem-{q}-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }}}} />
</InternalContainer>
}} />"""
for pi, (pname, pid_, pslug, psub) in enumerate(PCATS):
    p = f"pc{pi+1}"
    BIMG = {"construccion": ("horm10", "Hormigonera FEMA 400 litros"), "compresores": ("comp4", "Compresor FEMA a correa"), "jardineria": ("moto", "Motosierra FEMA"), "electrobombas": ("bombasum", "Electrobomba sumergible")}[pslug]
    BTXT = {"construccion": "Equipá tu obra", "compresores": "Aire para trabajar", "jardineria": "Tu parque al día", "electrobombas": "Agua cuando la necesitás"}[pslug]
    left = "\n".join([
        text(f"{p}-e", f"<p>{pname}</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(6, 4), color="var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
        text(f"{p}-t", f"<h3>{BTXT}</h3>", "heading-3", (R(2), C1), (R(2), C1), mb=(6, 4)),
        text(f"{p}-s", f"<p>{psub}</p>", "paragraph-3", (R(3), C1), (R(3), C1), w_d="95%", mb=(0, 0), color="var(--wst-shade-3-color)")])
    lbox = gridbox(f"{p}-bl", left, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
                   "min-content min-content 1fr", "min-content min-content 1fr", al="center")
    allb = button(f"{p}-all", f"Ver {pname.lower()}", "https://x", "primary", ("1 / 2", "2 / 3"), (R(2), C1), 200, w_m="max-content", al="center", js="end", mt=(0, 12))
    pic = gridbox(f"{p}-bp", picture(f"{p}-bimg", IMG_ID[BIMG[0]], BIMG[1], (R(1), C1), (R(1), C1), 96, 80), ["grid-row: 1 / 2", "grid-column: 3 / 4"], ["grid-row: 1 / 3", "grid-column: 2 / 3"],
                  "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (8,8,8,8), (6,6,6,6), al="center", paint="#FFFFFF")
    head = gridbox(f"{p}-bn", lbox + "\n" + allb + "\n" + pic, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"],
                   "minmax(0px, 1fr) max-content --spx(150)", "minmax(0px, 1fr) 96px", "1fr", "min-content min-content", (20, 24, 20, 36), (16, 14, 16, 16), 28, 12, paint="#F3F0EB" if pi % 2 == 0 else "#FFF1E0")
    slides = []
    for h, scid in enumerate(SHOW[pslug]):
        q = f"{p}s{h+1}"; sc = f"{q}-sl"
        for lst, ref, pd, pbb in ((L, D, "--spx(2)", "--spx(40)"), (LM, M, "2px", "40px")):
            lst.append(f".{sc}-ic {{\n    --spx-ref-width: {ref};\n    --spx-resolver-type: scale;\n    min-width: --spx(0);\n    {wrap(['display: grid', 'grid-template-columns: minmax(0px, 1fr)', 'grid-template-rows: auto', f'padding-top: {pd}', f'padding-right: {pd}', f'padding-bottom: {pbb}', f'padding-left: {pd}'])}\n}}")
        bg_layout(f"{sc}-bg"); sty(f"{sc}-bg", ["--backgroundColor: transparent", "--backgroundImage: none", "--backgroundColorOpacity: 1"])
        slides.append(f"{{ name: 'Productos {h+1}', content: (\n<InternalContainer className=\"{sc}-ic\" backgroundLayer={{[<Background className=\"{sc}-bg\" />]}}>\n<CategoryByIdContextProvider categoryId=\"{scid}\" productsPerPage={{5}}>\n" + prod_rep(q) + "\n</CategoryByIdContextProvider>\n</InternalContainer>\n) }")
    ss = f"{p}-ss"
    lay(ss, ["width: 100%", "height: --spx(445)", "min-width: 0px", f"grid-row: {R(2)}", f"grid-column: {C1}", "align-self: start", "justify-self: start", "margin-top: --spx(16)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(0)", "position: relative"],
            ["width: 100%", "height: 730px", "min-width: 0px", f"grid-row: {R(2)}", f"grid-column: {C1}", "align-self: start", "justify-self: start", "margin-top: 12px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
    S.append(f".{ss} {{\n    --preset: base;\n    --slide-indicators-position-horizontal: bottom;\n    --controls-padding: 6px;\n}}")
    S.append(f".{ss} .slideshow-pagination {{\n    --spx-ref-width: 1280;\n    --spx-resolver-type: scale;\n    --dot-bg-color: #D9D2C7;\n    --dot-width: 11px;\n    --dot-height: 11px;\n    --dot-gap: 16px;\n    --dot-border-radius: 50%;\n}}")
    car = f'<Slideshow className="{ss}" autoplay={{true}} loop={{true}} autoplayDelay={{4}} transitionType={{"slide"}} transitionDirection={{"rtl"}} transitionDuration={{1}} pauseOnHover={{true}} pauseButtonVisibility={{"never"}} slides={{[\n' + ",\n".join(slides) + "\n]} />"
    car = _re.sub(r'<(\w+) className="([^"]+)"', lambda m: f'<{m.group(1)} id="{m.group(2)}" className="{m.group(2)}"', car)
    sid = f"prod-{pslug}"
    sec(sid, 4 + pi, head + "\n" + car, nrows=2, pads=((40 if pi else 48, 24, 64), (24, 16, 16)), bg="var(--wst-base-1-color)")
    PROV[sid] = (pid_, pslug)

# ===== SERVICIO TECNICO =====
left = "\n".join([
    text("st-e", "<p>Servicio técnico oficial FEMA y GAMMA</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(12, 8), color="var(--wst-accent-2-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
    text("st-t", f"<h2>Reparamos y mantenemos<br>{ORANGE.format('tus equipos FEMA')}</h2>", "heading-2", (R(2), C1), (R(2), C1), mb=(16, 12)),
    text("st-x", "<p>Más de 20 años de experiencia. Primero diagnóstico y presupuesto, y reparamos solo con tu aprobación. Recibimos equipos de todo el país. Trabajamos con:</p>", "paragraph-2", (R(3), C1), (R(3), C1), mb=(12, 10), color="var(--wst-shade-3-color)"),
    text("st-l", "<ul><li><p>Compresores</p></li><li><p>Hormigoneras, compactadoras y generadores</p></li><li><p>Equipos de construcción e industriales</p></li><li><p>Motores nafta, diésel y de combustión</p></li></ul>", "paragraph-2", (R(4), C1), (R(4), C1), mb=(24, 18)),
    button("st-b", "Ver servicio técnico", wa("Hola! Necesito servicio técnico para un equipo."), "primary", (R(5), C1), (R(5), C1), 260)])
steps = [("Contanos el problema", "Escribinos por WhatsApp o email con los datos del equipo y la falla."), ("Traé o enviá el equipo", "Recibimos equipos de todo el país."),
         ("Diagnóstico y presupuesto", "Revisamos el equipo y te pasamos el presupuesto."), ("Retirá tu equipo", "Con tu aprobación lo reparamos y te avisamos cuando está listo.")]
scs = []
for i, (t, tx) in enumerate(steps):
    c = f"sp{i+1}"
    inner = "\n".join([text(f"{c}-n", f"<p>0{i+1}</p>", "heading-3", (R(1), C1), (R(1), C1), mb=(8, 6), color="var(--wst-accent-1-color)"),
                       text(f"{c}-t", f"<p><strong>{t}</strong></p>", "paragraph-1", (R(2), C1), (R(2), C1), mb=(6, 4)),
                       text(f"{c}-x", f"<p>{tx}</p>", "paragraph-3", (R(3), C1), (R(3), C1), color="var(--wst-shade-3-color)")])
    scs.append(gridbox(c, inner, [f"grid-row: {i//2+1} / {i//2+2}", f"grid-column: {i%2+1} / {i%2+2}"], [f"grid-row: {i+1} / {i+2}", "grid-column: 1 / 2"],
                       "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content min-content 1fr", "min-content min-content 1fr", (24,22,24,22), (18,16,18,16), al="stretch", js="stretch", paint="slot", slot="secondary"))
lbox = gridbox("st-left", left, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
               "min-content min-content min-content min-content 1fr", "min-content min-content min-content min-content 1fr", al="center")
rbox = gridbox("st-steps", "\n".join(scs), ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 2 / 3", "grid-column: 1 / 2"], cols(2), cols(1), "auto auto", "auto auto auto auto", gap_d=16, gap_m=10, al="center")
sec("servicios", 9, gridbox("stg", lbox + "\n" + rbox, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1fr) minmax(0px, 1.1fr)", "minmax(0px, 1fr)", "1fr", "min-content 1fr", gap_d=48, gap_m=24),
    pads=((56, 56, 64), (40, 40, 16)), bg="var(--wst-shade-1-color)")

# ===== BANNER OSCURO =====
left = "\n".join([
    text("bn-e", "<p>Trabajo pesado</p>", "paragraph-3", (R(1), C1), (R(1), C1), mb=(14, 10), color="var(--wst-accent-3-color)", extra=["text-transform: uppercase", "letter-spacing: 0.14em"]),
    text("bn-t", f"<h2>Equipos FEMA para<br>{ORANGE.format('tu obra y tu campo')}</h2>", "heading-2", (R(2), C1), (R(2), C1), mb=(14, 10), color="var(--wst-base-1-color)"),
    text("bn-x", "<p>Hormigoneras, generadores, motobombas y más. Te decimos cuál conviene para tu trabajo.</p>", "paragraph-2", (R(3), C1), (R(3), C1), w_d="85%", mb=(24, 18), color="#CFC8BF"),
    button("bn-b", "Pedir presupuesto", wa(CONSULTA), "primary", (R(4), C1), (R(4), C1), 220)])
bl = gridbox("bn-l", left, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content min-content min-content 1fr", "min-content min-content min-content 1fr", al="center")
bp = gridbox("bn-p", picture("bn-img", IMG_ID["horm10"], "Hormigonera FEMA 400 litros", (R(1), C1), (R(1), C1), 300, 200), ["grid-row: 1 / 2", "grid-column: 2 / 3"], ["grid-row: 2 / 3", "grid-column: 1 / 2"],
             "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (16,16,16,16), (10,10,10,10), al="center", paint="#FFFFFF")
sec("banner", 10, gridbox("bn", bl + "\n" + bp, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1.2fr) minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "min-content 1fr",
                        (48, 48, 48, 56), (28, 20, 20, 20), 40, 20, paint="#161412"), pads=((16, 32, 64), (8, 24, 16)))

# ===== BENEFICIOS (servicios) =====
bens = [("Asesoramiento real", "Te ayudamos a elegir el equipo justo."), ("Servicio técnico", "Reparación y mantenimiento FEMA."),
        ("Repuestos", "Para mantener tus máquinas en marcha."), ("Atención por WhatsApp", "Respuestas rápidas y directas.")]
bcs = []
for i, (t, tx) in enumerate(bens):
    c = f"be{i+1}"
    inner = "\n".join([text(f"{c}-n", f"<p>0{i+1}</p>", "heading-6", (R(1), C1), (R(1), C1), mb=(6, 4), color="var(--wst-accent-1-color)"),
                       text(f"{c}-t", f"<p><strong>{t}</strong></p>", "paragraph-2", (R(2), C1), (R(2), C1), mb=(4, 2)),
                       text(f"{c}-x", f"<p>{tx}</p>", "paragraph-3", (R(3), C1), (R(3), C1), color="var(--wst-shade-3-color)")])
    bcs.append(gridbox(c, inner, ["grid-row: 1 / 2", f"grid-column: {i+1} / {i+2}"], [f"grid-row: {i//2+1} / {i//2+2}", f"grid-column: {i%2+1} / {i%2+2}"],
                       "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content min-content 1fr", "min-content min-content 1fr", (20,20,20,20), (14,12,14,12), al="stretch", js="stretch", paint="slot", slot="primary"))
sec("beneficios", 11, gridbox("beg", "\n".join(bcs), [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], cols(4), cols(2), "auto", "auto auto", gap_d=16, gap_m=10),
    pads=((16, 32, 64), (8, 24, 16)))

# ===== NOTICIAS =====
news = [("Cómo elegir un generador", "Potencia, combustible y arranque: qué mirar según el uso que le vas a dar."),
        ("Mantenimiento del compresor", "Purgar el tanque y revisar el aceite alarga la vida útil del equipo."),
        ("¿Qué hidrolavadora necesito?", "Presión y caudal: cómo elegir entre uso hogareño, profesional o industrial.")]
ncs = []
for i, (t, tx) in enumerate(news):
    c = f"nw{i+1}"
    inner = text(f"{c}-t", f"<h6>{t}</h6>", "heading-6", (R(1), C1), (R(1), C1), mb=(8, 6)) + "\n" + text(f"{c}-x", f"<p>{tx}</p>", "paragraph-3", (R(2), C1), (R(2), C1), color="var(--wst-shade-3-color)")
    ncs.append(gridbox(c, inner, ["grid-row: 1 / 2", f"grid-column: {i+1} / {i+2}"], [f"grid-row: {i+1} / {i+2}", "grid-column: 1 / 2"],
                       "minmax(0px, 1fr)", "minmax(0px, 1fr)", "min-content 1fr", "min-content 1fr", (22,22,22,22), (16,16,16,16), al="stretch", js="stretch", paint="slot", slot="secondary"))
grid = gridbox("nwg", "\n".join(ncs), [f"grid-row: {R(2)}", f"grid-column: {C1}"], [f"grid-row: {R(2)}", f"grid-column: {C1}"], cols(3), cols(1), "auto", "auto auto auto", gap_d=20, gap_m=10, mt_d=20, mt_m=14)
sec("noticias", 12, title_row("nwh", "Consejos y novedades") + "\n" + grid, nrows=2, pads=((24, 32, 64), (16, 24, 16)))

# ===== CONTACTO (caja tipo newsletter) =====
inner = "\n".join([
    text("ct-t", "<h4>¿Necesitás un presupuesto?</h4>", "heading-4", (R(1), C1), (R(1), C1), mb=(6, 6), color="var(--wst-base-1-color)"),
    text("ct-x", "<p>Contanos qué equipo buscás y te respondemos con precio y disponibilidad. WhatsApp +54 9 351 547-8486 · nalbandianalexis@gmail.com</p>", "paragraph-2", (R(2), C1), (R(2), C1), color="#CFC8BF"),
    button("ct-b", "Escribinos por WhatsApp", wa(CONSULTA), "primary", ("1 / 3", "2 / 3"), (R(3), C1), 260, js="end", al="center", mt=(0, 18))])
sec("contacto", 13, gridbox("ctb", inner, [f"grid-row: {R(1)}", f"grid-column: {C1}"], [f"grid-row: {R(1)}", f"grid-column: {C1}"], "minmax(0px, 1.6fr) minmax(0px, 1fr)", "minmax(0px, 1fr)",
                           "min-content 1fr", "min-content min-content 1fr", (36, 40, 36, 40), (24, 20, 24, 20), 0, 0, paint="#161412"), pads=((16, 56, 64), (8, 40, 16)))

# ===== escribir =====
jsx = open("out/pages/(home)/structure.jsx").read().split("    >\n")[0] + "    >\n" + "\n".join(sections) + "\n    </Page>\n)\n"
open("out/pages/(home)/structure.jsx", "w").write(jsx)

import re as _re
def relink(src, cls, link):
    return _re.sub(r'(<Button className="' + _re.escape(cls) + r'" label=[^>]*? link=)\{\{.*?\}\}( />)', lambda m: m.group(1) + link + m.group(2), src)
if "wixEditorElements/slideshow" not in jsx:
    jsx = jsx.replace("import { Image } from '@origami-wrappers/wixEditorElements/image'", "import { Image } from '@origami-wrappers/wixEditorElements/image'\nimport { Slideshow } from '@origami-wrappers/wixEditorElements/slideshow'", 1)
jsx = relink(jsx, "stof-b", '{{ target: "_self", href: "/serviciotecnico" }}')
jsx = relink(jsx, "st-b", '{{ target: "_self", href: "/serviciotecnico" }}')
jsx = relink(jsx, "pr3-b", '{{ target: "_self", href: "/serviciotecnico" }}')
jsx = relink(jsx, "hero-b2", '{{ type: "AnchorLink", anchorName: "categorias", pageId: "#c1dmp", anchorDataId: "#anchors-categorias" }}')

for _sid, (_cid, _slug) in PROV.items():
    jsx = relink(jsx, f"pc{list(PROV).index(_sid)+1}-all", '{{ target: "_self", href: "/category/' + _slug + '" }}')
_imp = """import { CategoryByIdContextProvider } from '@origami-wrappers/WixStores/categorybyidcontextprovider'
import { useProductContext } from '@origami-wrappers/WixStores/productcontextprovider'
import { ProductItemContextProvider } from '@origami-wrappers/WixStores/productitemcontextprovider'
import { useProductListContext } from '@origami-wrappers/WixStores/productlistcontextprovider'
import { ProductPrice } from '@origami-wrappers/WixStores/productprice'
import { Repeater } from '@origami-wrappers/wixEditorElements/repeater'
import { textToRichText } from '@origami-wrappers/viewer_core_services/datatypeconversions'
import { ctx, fn, textEnum } from '@wix/origami-runtime'
"""
if "categorybyidcontextprovider" not in jsx:
    jsx = jsx.replace("export const Structure", _imp + "\nexport const Structure", 1)
import re as _re2
def _ids(m):
    blk = m.group(0)
    return _re2.sub(r'<(\w+) className="([^"]+)"', lambda t: f'<{t.group(1)} id="{t.group(2)}" className="{t.group(2)}"', blk)
jsx = _re2.sub(r'<CategoryByIdContextProvider[\s\S]*?</CategoryByIdContextProvider>', _ids, jsx)
jsx = jsx.replace('<Section id="prod-', '<Section id="prod-').replace('id="prod-', 'id="prod-')
open("out/pages/(home)/structure.jsx", "w").write(jsx)
pl = open("page_layout.css").read().replace("grid-template-rows: auto auto auto auto auto auto auto auto;", "grid-template-rows: " + " ".join(["auto"]*14) + ";").replace("grid-row: 8 / 9;", "grid-row: 14 / 15;")
open("out/pages/(home)/layout.css", "w").write(pl + "\n" + "\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(LM) + "\n}\n")
SMf = [b for b in SM if b.count("\n") > 3]
open("out/pages/(home)/style.css", "w").write(open("page_style.css").read() + "\n" + "\n".join(S) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(SMf) + "\n}\n")
json.dump({"components": {s: {"anchors": {"type": "AnchorInfo", "id": f"anchors-{s}", "name": s}} for s in ["categorias", "servicios", "contacto", "noticias"]}}, open("out/anchors.json", "w"))
print("ok", len(jsx))
