import Footer_kbgakgyt from '../../global/components/Footer_kbgakgyt'
import Header_mb7ogqqn from '../../global/components/Header_mb7ogqqn'
import { Page } from '@wix/origami-system-components/Page'
import { Section } from '@wix/origami-system-components/Section'
import { Background } from '@origami-wrappers/wixSystemElements/background'
import InternalContainer from '@wix/origami-system-components/InternalContainer'
import { WRichText } from '@origami-wrappers/wixEditorElements/wrichtext'
import { BoxContainer } from '@origami-wrappers/wixEditorElements/boxcontainer'
import { Button } from '@origami-wrappers/wixEditorElements/button'
import { Image } from '@origami-wrappers/wixEditorElements/image'

export const Structure = () => (
    <Page
        id="pcont"
        className="pcont"
        data={{
            type: 'Page',
            id: 'pcont',
            title: "Contacto",
            hideTitle: true,
            icon: '',
            descriptionSEO: "Contactanos por WhatsApp al +54 9 351 547-8486 o por email. Córdoba Capital, Argentina.",
            metaKeywordsSEO: '',
            pageTitleSEO: "Contacto | Alexis Nalbandian",
            hidePage: false,
            underConstruction: false,
            tpaApplicationId: 0,
            pageSecurity: { requireLogin: false },
            pageBackgrounds: {
                desktop: { custom: true, ref: { type: 'BackgroundMedia', color: '{color_11}', alignType: 'top', fittingType: 'fill', scrollType: 'fixed' }, isPreset: true },
                mobile: { custom: true, ref: { type: 'BackgroundMedia', color: '{color_11}', alignType: 'top', fittingType: 'fill', scrollType: 'fixed', colorOverlay: '', colorOverlayOpacity: 0 }, isPreset: true, mediaSizing: 'viewport' },
            },
            translationData: { uriSEOTranslated: false },
            ignoreBottomBottomAnchors: true,
            ogImage: '',
        }
}
        header={<Header_mb7ogqqn id="comp-mb7ogqrp" className="comp-mb7ogqrp" />}
        footer={<Footer_kbgakgyt id="comp-kbgakxmn" className="comp-kbgakxmn" />}
        backgroundLayer={[<Background id="comp-muxt9fxx" className="comp-muxt9fxx" />]}
    >
<Section id="c1" className="c1">
<InternalContainer className="c1-ic" backgroundLayer={[<Background className="c1-bg" />]}>
<BoxContainer className="coh-box" children={
<InternalContainer className="coh-box-ic" backgroundLayer={[<Background className="coh-box-bg" />]}>
<BoxContainer className="coh-txt" children={
<InternalContainer className="coh-txt-ic">
<WRichText className="coh-e" richText={{ html: "<p>Contacto</p>", id: "dataItem-coh-e", type: "Builder.RichText" }} />
<WRichText className="coh-t" richText={{ html: "<h1>Ponete en<br><span style=\"color:#FF8C00\">contacto</span></h1>", id: "dataItem-coh-t", type: "Builder.RichText" }} />
<WRichText className="coh-x" richText={{ html: "<p>Escribinos por consultas, asesoramiento o presupuestos. Te respondemos a la brevedad.</p>", id: "dataItem-coh-x", type: "Builder.RichText" }} />
<BoxContainer className="coh-btns" children={
<InternalContainer className="coh-btns-ic">
<Button className="coh-b1" label="Escribir por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-coh-b1", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20hacer%20una%20consulta.", target: "_blank" }} />
<Button className="coh-b2" label="Enviar email" link={{ type: "EmailLink", id: "dataItem-coh-b2", recipient: "nalbandianalexis@gmail.com", subject: "Consulta desde la web" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="c2" className="c2">
<InternalContainer className="c2-ic" backgroundLayer={[<Background className="c2-bg" />]}>
<WRichText className="cdt-tt" richText={{ html: "<h3>Datos de contacto</h3>", id: "dataItem-cdt-tt", type: "Builder.RichText" }} />
<BoxContainer className="cdtg" children={
<InternalContainer className="cdtg-ic">
<BoxContainer className="cdt1" children={
<InternalContainer className="cdt1-ic" backgroundLayer={[<Background className="cdt1-bg" />]}>
<WRichText className="cdt1-t" richText={{ html: "<p><strong>Teléfono y WhatsApp</strong></p>", id: "dataItem-cdt1-t", type: "Builder.RichText" }} />
<WRichText className="cdt1-x" richText={{ html: "<p><a href=\"https://wa.me/5493515478486\" target=\"_blank\" rel=\"noreferrer noopener\">+54 9 351 547-8486</a></p>", id: "dataItem-cdt1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cdt2" children={
<InternalContainer className="cdt2-ic" backgroundLayer={[<Background className="cdt2-bg" />]}>
<WRichText className="cdt2-t" richText={{ html: "<p><strong>Email</strong></p>", id: "dataItem-cdt2-t", type: "Builder.RichText" }} />
<WRichText className="cdt2-x" richText={{ html: "<p><a href=\"mailto:nalbandianalexis@gmail.com\">nalbandianalexis@gmail.com</a></p>", id: "dataItem-cdt2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cdt3" children={
<InternalContainer className="cdt3-ic" backgroundLayer={[<Background className="cdt3-bg" />]}>
<WRichText className="cdt3-t" richText={{ html: "<p><strong>Ubicación</strong></p>", id: "dataItem-cdt3-t", type: "Builder.RichText" }} />
<WRichText className="cdt3-x" richText={{ html: "<p>Córdoba Capital, Argentina.</p>", id: "dataItem-cdt3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="c3" className="c3">
<InternalContainer className="c3-ic" backgroundLayer={[<Background className="c3-bg" />]}>
<WRichText className="cnd-tt" richText={{ html: "<h3>¿Qué necesitás?</h3>", id: "dataItem-cnd-tt", type: "Builder.RichText" }} />
<BoxContainer className="cng" children={
<InternalContainer className="cng-ic">
<BoxContainer className="cn1" children={
<InternalContainer className="cn1-ic" backgroundLayer={[<Background className="cn1-bg" />]}>
<WRichText className="cn1-t" richText={{ html: "<h4>Maquinaria</h4>", id: "dataItem-cn1-t", type: "Builder.RichText" }} />
<WRichText className="cn1-x" richText={{ html: "<p>Consultá precios y disponibilidad de equipos, herramientas y repuestos.</p>", id: "dataItem-cn1-x", type: "Builder.RichText" }} />
<Button className="cn1-b" label="Consultar por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-cn1-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%20maquinaria.", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="cn2" children={
<InternalContainer className="cn2-ic" backgroundLayer={[<Background className="cn2-bg" />]}>
<WRichText className="cn2-t" richText={{ html: "<h4>Servicio técnico</h4>", id: "dataItem-cn2-t", type: "Builder.RichText" }} />
<WRichText className="cn2-x" richText={{ html: "<p>Pedí un presupuesto de reparación o mantenimiento para tu equipo.</p>", id: "dataItem-cn2-x", type: "Builder.RichText" }} />
<Button className="cn2-b" label="Consultar por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-cn2-b", url: "https://wa.me/5493515478486?text=Hola%21%20Necesito%20servicio%20t%C3%A9cnico%20para%20un%20equipo.", target: "_blank" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
