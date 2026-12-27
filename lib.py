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

