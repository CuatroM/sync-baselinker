import json, os
exec(open("lib.py").read())
exec(open("gen3.py").read().split("C1 = ")[0].split('exec(open("lib.py").read())')[1])
C1 = "1 / 2"
def R(i): return f"{i} / {i+1}"
# ---------- FOOTER (4 columnas) ----------
L.clear(); LM.clear(); S.clear(); SM.clear()
cols_txt = [
  ("ft-brand", '<p><strong>ALEXIS NALBANDIAN</strong></p><p>Distribuidor de productos FEMA. Equipos, herramientas y repuestos con asesoramiento real.</p>'),
  ("ft-cat", "<p><strong>Categorías</strong></p><p>Construcción</p><p>Compresores</p><p>Jardinería</p><p>Generadores</p><p>Motobombas y electrobombas</p>"),
  ("ft-serv", '<p><strong>Empresa</strong></p><p><a href="/serviciotecnico">Servicio técnico</a></p><p><a href="/acerca-de">Acerca de</a></p><p><a href="/trabaja-con-nosotros">Trabajá con nosotros</a></p><p><a href="/contacto">Contacto</a></p>'),
  ("ft-cont", '<p><strong>Contacto</strong></p><p>WhatsApp: <a href="https://wa.me/5493515478486" target="_blank" rel="noreferrer noopener">+54 9 351 547-8486</a></p><p><a href="mailto:nalbandianalexis@gmail.com">nalbandianalexis@gmail.com</a></p><p>Córdoba Capital, Argentina</p>'),
]
items = []
for i, (c, h) in enumerate(cols_txt):
    lay(c, leaf("100%", "1 / 2", f"{i+1} / {i+2}"), leaf("100%", f"{i+1} / {i+2}", "1 / 2", mb=20, unit="px"))
    sty(c, quartet("paragraph-3", "#CFC8BF", ["line-height: 1.9em"] if False else []))
    items.append(rt(c, h))
lay("ft-copy", leaf("100%", "2 / 3", "1 / 5", mt=40), leaf("100%", "5 / 6", "1 / 2", mt=8, unit="px"))
sty("ft-copy", quartet("paragraph-3", "#8F877E"))
items.append(rt("ft-copy", "<p>© 2026 Alexis Nalbandian. Todos los derechos reservados.</p>"))
fj = """import { Footer } from '@wix/origami-system-components/Footer'
import { FooterSection } from '@wix/origami-system-components/FooterSection'
import { WRichText } from '@origami-wrappers/wixEditorElements/wrichtext'
import { Background } from '@origami-wrappers/wixSystemElements/background'
import InternalContainer from '@wix/origami-system-components/InternalContainer'

export const Structure = ({ id, className }) => (
    <Footer id={id} className={className}>
        <FooterSection id="comp-kbgakgyt" className="comp-kbgakgyt">
            <InternalContainer
                id="comp-mdr13kdg"
                className="comp-mdr13kdg"
                backgroundLayer={[<Background id="comp-mdr17w8k" className="comp-mdr17w8k" />]}
            >
""" + "\n".join(items) + """
            </InternalContainer>
        </FooterSection>
    </Footer>
)
"""
fl = open("out/footer/layout.css").read().split(".comp-mdr13kdg {")[0]
icd = f""".comp-mdr13kdg {{
    --spx-ref-width: 1280;
    --spx-resolver-type: scale;
    width: 100%;
    height: 100%;
    {wrap(['position: relative', 'display: grid', 'grid-template-columns: minmax(0px, 1.6fr) minmax(0px, 1fr) minmax(0px, 1fr) minmax(0px, 1fr)', 'grid-template-rows: min-content 1fr', 'column-gap: --spx(40)', 'row-gap: --spx(0)', 'padding-top: --spx(56)', 'padding-bottom: --spx(32)', 'padding-left: --spx(64)', 'padding-right: --spx(64)', '--content-max-width: var(--contentMaxWidth, 99999999999px)'])}
}}"""
icm = f""".comp-mdr13kdg {{
    --spx-ref-width: 390;
    --spx-resolver-type: scale;
    width: 100%;
    height: 100%;
    {wrap(['position: relative', 'display: grid', 'grid-template-columns: minmax(0px, 1fr)', 'grid-template-rows: min-content min-content min-content min-content 1fr', 'column-gap: 0px', 'row-gap: 0px', 'padding-top: 40px', 'padding-bottom: 28px', 'padding-left: 20px', 'padding-right: 20px', '--content-max-width: var(--contentMaxWidth, 99999999999px)'])}
}}"""
bg_layout("comp-mdr17w8k"); sty("comp-mdr17w8k", fill("var(--wst-base-2-color)"))
os.makedirs("out/footer", exist_ok=True)
open("out/footer/structure.jsx", "w").write(fj)
open("out/footer/layout.css", "w").write(fl + icd + "\n" + "\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n    .comp-kbgakgyt {\n        --spx-ref-width: 390;\n        --spx-resolver-type: scale;\n        visibility: visible\n    }\n" + icm + "\n" + "\n".join(LM) + "\n}\n")
SMf = [b for b in SM if b.count("\n") > 3]
open("out/footer/style.css", "w").write("\n".join(S) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(SMf) + "\n}\n")
# ---------- HEADER add-ons ----------
L.clear(); LM.clear(); S.clear(); SM.clear()
lay("hdr-logo", ["width: 22%", "height: auto", "min-width: 0px", "grid-row: 2 / 3", "grid-column: 1 / 2", "align-self: center", "justify-self: start", "margin-top: --spx(22)", "margin-bottom: --spx(22)", "margin-left: --spx(40)", "margin-right: --spx(0)", "position: relative"],
                ["width: 66%", "height: auto", "min-width: 0px", "grid-row: 2 / 3", "grid-column: 1 / 2", "align-self: center", "justify-self: start", "margin-top: 18px", "margin-bottom: 18px", "margin-left: 20px", "margin-right: 0px", "position: relative"])
sty("hdr-logo", quartet("heading-5", None, ["text-transform: uppercase"]))
top_t = text("hdr-top-t", "<p>Asesoramiento por WhatsApp&nbsp;&nbsp;·&nbsp;&nbsp;Servicio técnico&nbsp;&nbsp;·&nbsp;&nbsp;Repuestos FEMA</p>", "paragraph-3", (R(1), C1), (R(1), C1), js="center", color="var(--wst-base-1-color)", extra=["text-align: center"])
top = gridbox("hdr-top", top_t, ["grid-row: 1 / 2", "grid-column: 1 / 2"], ["grid-row: 1 / 2", "grid-column: 1 / 2"], "minmax(0px, 1fr)", "minmax(0px, 1fr)", "1fr", "1fr", (9, 16, 9, 16), (8, 12, 8, 12), paint="#161412")
lay("hdr-b", ["width: --spx(190)", "height: auto", "min-width: 0px", "grid-row: 2 / 3", "grid-column: 1 / 2", "align-self: center", "justify-self: end", "margin-top: --spx(0)", "margin-bottom: --spx(0)", "margin-left: --spx(0)", "margin-right: --spx(40)", "position: relative", "visibility: visible"],
             ["width: 0px", "height: 0px", "min-width: 0px", "min-height: 0px", "grid-row: 2 / 3", "grid-column: 1 / 2", "align-self: center", "justify-self: end", "margin-top: 0px", "margin-bottom: 0px", "margin-left: 0px", "margin-right: 0px", "position: relative", "visibility: hidden"])
btn_style("hdr-b", "primary")
bjsx = btn("hdr-b", "Pedir presupuesto", wa("Hola! Quiero pedir un presupuesto."))
open("out/hdr_layout_add.css", "w").write("\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(LM) + "\n}\n")
SMf = [b for b in SM if b.count("\n") > 3]
open("out/hdr_style_add.css", "w").write("\n".join(S) + "\n")
open("out/hdr_logo.jsx", "w").write(rt("hdr-logo", "<p>Alexis Nalbandian</p>"))
open("out/hdr_top.jsx", "w").write(top); open("out/hdr_btn.jsx", "w").write(bjsx)
print("ok", SMf)
