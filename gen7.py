import json, re
_g3 = open("gen3.py").read()
exec(open("lib.py").read())
exec(_g3.split('exec(open("lib.py").read())')[1].split("# ===== HERO")[0])
L.clear(); LM.clear(); S.clear(); SM.clear()
def bound(cls, key, tag, ph):
    return (f"<WRichText id=\"{cls}\" className=\"{cls}\" richText={{fn(textToRichText, ctx('{key}', {{ from: useCategoryInfoContext }}), textEnum('{tag}'), "
            f"{{ placeholder: {{ id: 'dataItem-{cls}', html: '<{tag}>{ph}</{tag}>' }} }})}} />")
# textos
lay("cbn-e", leaf("100%", R(1), C1, mb=8), leaf("100%", R(1), C1, mb=6, unit="px"))
sty("cbn-e", ["font: normal normal 700 --spx(12)/1.3em archivo", "color: #FF8C00", "letter-spacing: 0.14em", "text-decoration-line: none", "text-transform: uppercase", "text-align: center"],
    ["font: normal normal 700 12px/1.3em archivo"])
lay("cbn-t", leaf("100%", R(2), C1, mb=14), leaf("100%", R(2), C1, mb=12, unit="px"))
sty("cbn-t", ["font: normal normal 800 --spx(26)/1.2em archivo", "color: #FFFFFF", "letter-spacing: -0.01em", "text-decoration-line: none", "text-align: center"],
    ["font: normal normal 800 22px/1.2em archivo"])
lay("cbn-b", leaf("100%", R(3), C1), leaf("100%", R(3), C1, unit="px"))
sty("cbn-b", ["font: normal normal 600 --spx(14)/1.5em archivo", "color: #FFF1E0", "letter-spacing: 0em", "text-decoration-line: none", "text-align: center"],
    ["font: normal normal 600 14px/1.5em archivo"])
inner = "\n".join([bound("cbn-e", "name", "p", "Categoría"), bound("cbn-t", "description", "p", "Equipos para trabajar"),
    f'<WRichText id="cbn-b" className="cbn-b" richText={{{{ html: {json.dumps("<p>🚚 Envíos a todo el país</p><p>💳 Hasta 12 cuotas fijas · a cotizar</p>", ensure_ascii=False)}, id: "dataItem-cbn-b", type: "Builder.RichText" }}}} />'])
jsx = gridbox("cbn", inner, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)",
              "min-content min-content min-content", "min-content min-content min-content", (28, 24, 28, 24), (26, 20, 26, 20), mb_d=24, mb_m=16, paint="#161412")
jsx = re.sub(r'<(BoxContainer|InternalContainer|Background) className="([^"]+)"', lambda m: f'<{m.group(1)} id="{m.group(2)}" className="{m.group(2)}"', jsx)
# desktop: oculto (receta Studio Two: tamaño 0 + visibility hidden)
i = [k for k, b in enumerate(L) if b.startswith(".cbn {")][0]
L[i] = ".cbn {\n    --spx-ref-width: 1280;\n    --spx-resolver-type: scale;\n    width: 0px;\n    min-width: 0px;\n    height: 0px;\n    min-height: 0px;\n    visibility: hidden;\n    grid-row: 1 / 2;\n    grid-column: 1 / 2;\n    align-self: start;\n    justify-self: start;\n    margin-top: 0px;\n    margin-bottom: 0px;\n    margin-left: 0px;\n    margin-right: 0px;\n    position: relative;\n}"
j = [k for k, b in enumerate(L) if b.startswith(".cbn-ic {")][0]
L[j] = L[j].rstrip("}").rstrip() + "\n    @origami-target internal-container-overflow-wrapper {\n        overflow-x: hidden;\n        overflow-y: hidden;\n    }\n}"
m = [k for k, b in enumerate(LM) if b.startswith(".cbn {")][0]
LM[m] = LM[m].replace("position: relative;", "position: relative;\n    visibility: visible;")
mj = [k for k, b in enumerate(LM) if b.startswith(".cbn-ic {")][0]
LM[mj] = LM[mj].rstrip("}").rstrip() + "\n    @origami-target internal-container-overflow-wrapper {\n        overflow-x: visible;\n        overflow-y: visible;\n    }\n}"
open("out/cat_banner.jsx", "w").write(jsx)
open("out/cat_banner_layout.json", "w").write(json.dumps({"d": "\n".join(L), "m": "\n".join(LM)}))
open("out/cat_banner_style.json", "w").write(json.dumps({"d": "\n".join(S), "m": "\n".join(b for b in SM if b.count("\n") > 3)}))
print(jsx[:400]); print([b.split("{")[0] for b in L])
