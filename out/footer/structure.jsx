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
<WRichText className="ft-brand" richText={{ html: "<p><strong>ALEXIS NALBANDIAN</strong></p><p>Distribuidor de productos FEMA. Equipos, herramientas y repuestos con asesoramiento real.</p>", id: "dataItem-ft-brand", type: "Builder.RichText" }} />
<WRichText className="ft-cat" richText={{ html: "<p><strong>Categorías</strong></p><p>Generadores</p><p>Compresores</p><p>Hidrolavadoras</p><p>Bombas y motobombas</p><p>Herramientas eléctricas</p>", id: "dataItem-ft-cat", type: "Builder.RichText" }} />
<WRichText className="ft-serv" richText={{ html: "<p><strong>Servicios</strong></p><p>Servicio técnico</p><p>Repuestos</p><p>Asesoramiento</p><p>Presupuestos</p>", id: "dataItem-ft-serv", type: "Builder.RichText" }} />
<WRichText className="ft-cont" richText={{ html: "<p><strong>Contacto</strong></p><p>WhatsApp: <a href=\"https://wa.me/5493515478486\" target=\"_blank\" rel=\"noreferrer noopener\">351 547 8486</a></p>", id: "dataItem-ft-cont", type: "Builder.RichText" }} />
<WRichText className="ft-copy" richText={{ html: "<p>© 2026 Alexis Nalbandian. Todos los derechos reservados.</p>", id: "dataItem-ft-copy", type: "Builder.RichText" }} />
            </InternalContainer>
        </FooterSection>
    </Footer>
)
