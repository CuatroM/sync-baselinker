import { Footer } from '@wix/origami-system-components/Footer'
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
                <WRichText className="ft-brand" richText={{ html: "<p>Alexis Nalbandian</p>", id: "dataItem-ft-brand", type: "Builder.RichText" }} />
                <WRichText className="ft-desc" richText={{ html: "<p>Distribuidor de productos FEMA · Equipos, herramientas y repuestos</p>", id: "dataItem-ft-desc", type: "Builder.RichText" }} />
                <WRichText className="ft-wa" richText={{ html: "<p>WhatsApp: <a href=\"https://wa.me/5493515478486\" target=\"_blank\" rel=\"noreferrer noopener\">351 547 8486</a></p>", id: "dataItem-ft-wa", type: "Builder.RichText" }} />
                <WRichText className="ft-copy" richText={{ html: "<p>© 2026 Alexis Nalbandian. Todos los derechos reservados.</p>", id: "dataItem-ft-copy", type: "Builder.RichText" }} />
            </InternalContainer>
        </FooterSection>
    </Footer>
)
