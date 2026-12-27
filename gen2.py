import json, os
exec(open("gen.py").read().split("sections = []")[0])  # helpers only
L.clear(); LM.clear(); S.clear(); SM.clear()
D0 = 1265
# ---------- FOOTER ----------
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
""" + "\n".join("                " + rt(c, h) for c, h in [
    ("ft-brand", "<p>Alexis Nalbandian</p>"),
    ("ft-desc", "<p>Distribuidor de productos FEMA · Equipos, herramientas y repuestos</p>"),
    ("ft-wa", '<p>WhatsApp: <a href="https://wa.me/5493515478486" target="_blank" rel="noreferrer noopener">351 547 8486</a></p>'),
    ("ft-copy", "<p>© 2026 Alexis Nalbandian. Todos los derechos reservados.</p>")]) + """
            </InternalContainer>
        </FooterSection>
    </Footer>
)
"""
fl = """.comp-kbgakgyt {
    --spx-ref-width: 1265;
    --spx-resolver-type: scale;
    width: auto;
    height: auto;
    min-width: 0px;
    min-height: 0px;
    max-width: 99999px;
    max-height: 99999px;
    grid-row: 3 / 4;
    grid-column: 1 / 2;
    align-self: stretch;
    justify-self: stretch
}
"""
ic = lambda ref, u: f""".comp-mdr13kdg {{
    --spx-ref-width: {ref};
    --spx-resolver-type: scale;
    width: 100%;
    height: 100%;
    {wrap(['position: relative', 'display: grid', 'grid-template-columns: minmax(0px, 1fr)', 'grid-template-rows: min-content min-content min-content 1fr', f'padding-top: {u(56)}', f'padding-bottom: {u(40)}', f'padding-left: {u(24)}', f'padding-right: {u(24)}', '--content-max-width: var(--contentMaxWidth, 99999999999px)'])}
}}"""
L.append(ic(D, lambda v: f"--spx({v})")); LM.append(ic(M, lambda v: f"{v}px"))
bg_layout("comp-mdr17w8k"); sty("comp-mdr17w8k", fill("var(--wst-base-2-color)"))
for i, (c, mb, slot, col) in enumerate([("ft-brand", 8, "heading-5", "var(--wst-base-1-color)"), ("ft-desc", 8, "paragraph-2", "#CFC8BF"), ("ft-wa", 32, "paragraph-2", "var(--wst-accent-3-color)"), ("ft-copy", 0, "paragraph-3", "#8F877E")]):
    lay(c, leaf("100%", f"{i+1} / {i+2}", js="center", mb=mb), leaf("100%", f"{i+1} / {i+2}", js="center", mb=mb, unit="px"))
    sty(c, quartet(slot, col, ["text-align: center"]))
os.makedirs("out/footer", exist_ok=True)
open("out/footer/structure.jsx", "w").write(fj)
open("out/footer/layout.css", "w").write(fl + "\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n    .comp-kbgakgyt {\n        --spx-ref-width: 390;\n        --spx-resolver-type: scale;\n        visibility: visible\n    }\n" + "\n".join(LM) + "\n}\n")
SMf = [b for b in SM if b.count("\n") > 3]
open("out/footer/style.css", "w").write("\n".join(S) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(SMf) + "\n}\n")
# ---------- HEADER logo rules ----------
L.clear(); LM.clear(); S.clear(); SM.clear()
lay("hdr-logo", ["width: 30%", "height: auto", "min-width: 0px", "grid-row: 1 / 2", "grid-column: 1 / 2", "align-self: center", "justify-self: start", "margin-top: --spx(24)", "margin-bottom: --spx(24)", "margin-left: --spx(40)", "margin-right: --spx(0)", "position: relative"],
                ["width: 72%", "height: auto", "min-width: 0px", "grid-row: 1 / 2", "grid-column: 1 / 2", "align-self: center", "justify-self: start", "margin-top: 20px", "margin-bottom: 20px", "margin-left: 0px", "margin-right: 0px", "position: relative"])
sty("hdr-logo", quartet("heading-5", None, ["text-transform: uppercase"]))
open("out/hdr_layout_add.css", "w").write("\n".join(L) + "\n@media (--variants-mqxfr2bo1) {\n" + "\n".join(LM) + "\n}\n")
open("out/hdr_style_add.css", "w").write("\n".join(S) + "\n")
open("out/hdr_logo.jsx", "w").write(rt("hdr-logo", "<p>Alexis Nalbandian</p>"))
print("ok")
