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
        id="ptrab"
        className="ptrab"
        data={{
            type: 'Page',
            id: 'ptrab',
            title: "Trabajá con nosotros",
            hideTitle: true,
            icon: '',
            descriptionSEO: "Sumate al equipo de Alexis Nalbandian en Córdoba. Enviá tus datos y tu CV.",
            metaKeywordsSEO: '',
            pageTitleSEO: "Trabajá con nosotros | Alexis Nalbandian",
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
<Section id="t1" className="t1">
<InternalContainer className="t1-ic" backgroundLayer={[<Background className="t1-bg" />]}>
<BoxContainer className="twh-box" children={
<InternalContainer className="twh-box-ic" backgroundLayer={[<Background className="twh-box-bg" />]}>
<BoxContainer className="twh-txt" children={
<InternalContainer className="twh-txt-ic">
<WRichText className="twh-e" richText={{ html: "<p>Trabajá con nosotros</p>", id: "dataItem-twh-e", type: "Builder.RichText" }} />
<WRichText className="twh-t" richText={{ html: "<h1>¡Formá parte<br><span style=\"color:#FF8C00\">del equipo!</span></h1>", id: "dataItem-twh-t", type: "Builder.RichText" }} />
<WRichText className="twh-x" richText={{ html: "<p>Si te interesa sumarte, mandanos tus datos y tu CV por email o WhatsApp.</p>", id: "dataItem-twh-x", type: "Builder.RichText" }} />
<BoxContainer className="twh-btns" children={
<InternalContainer className="twh-btns-ic">
<Button className="twh-b1" label="Enviar por email" link={{ type: "EmailLink", id: "dataItem-twh-b1", recipient: "nalbandianalexis@gmail.com", subject: "Trabajá con nosotros" }} />
<Button className="twh-b2" label="Escribir por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-twh-b2", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20postularme%20para%20trabajar%20con%20ustedes.", target: "_blank" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="t2" className="t2">
<InternalContainer className="t2-ic" backgroundLayer={[<Background className="t2-bg" />]}>
<WRichText className="tdt-tt" richText={{ html: "<h3>Qué incluir en tu mensaje</h3>", id: "dataItem-tdt-tt", type: "Builder.RichText" }} />
<BoxContainer className="tdtg" children={
<InternalContainer className="tdtg-ic">
<BoxContainer className="tdt1" children={
<InternalContainer className="tdt1-ic" backgroundLayer={[<Background className="tdt1-bg" />]}>
<WRichText className="tdt1-n" richText={{ html: "<p>01</p>", id: "dataItem-tdt1-n", type: "Builder.RichText" }} />
<WRichText className="tdt1-t" richText={{ html: "<p><strong>Tus datos</strong></p>", id: "dataItem-tdt1-t", type: "Builder.RichText" }} />
<WRichText className="tdt1-x" richText={{ html: "<p>Nombre y apellido, teléfono y dirección.</p>", id: "dataItem-tdt1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="tdt2" children={
<InternalContainer className="tdt2-ic" backgroundLayer={[<Background className="tdt2-bg" />]}>
<WRichText className="tdt2-n" richText={{ html: "<p>02</p>", id: "dataItem-tdt2-n", type: "Builder.RichText" }} />
<WRichText className="tdt2-t" richText={{ html: "<p><strong>Tu experiencia</strong></p>", id: "dataItem-tdt2-t", type: "Builder.RichText" }} />
<WRichText className="tdt2-x" richText={{ html: "<p>Contanos en qué trabajaste y qué sabés hacer.</p>", id: "dataItem-tdt2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="tdt3" children={
<InternalContainer className="tdt3-ic" backgroundLayer={[<Background className="tdt3-bg" />]}>
<WRichText className="tdt3-n" richText={{ html: "<p>03</p>", id: "dataItem-tdt3-n", type: "Builder.RichText" }} />
<WRichText className="tdt3-t" richText={{ html: "<p><strong>Tu CV</strong></p>", id: "dataItem-tdt3-t", type: "Builder.RichText" }} />
<WRichText className="tdt3-x" richText={{ html: "<p>Adjuntalo en el email si lo tenés.</p>", id: "dataItem-tdt3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="t3" className="t3">
<InternalContainer className="t3-ic" backgroundLayer={[<Background className="t3-bg" />]}>
<BoxContainer className="ttc" children={
<InternalContainer className="ttc-ic" backgroundLayer={[<Background className="ttc-bg" />]}>
<WRichText className="ttc-t" richText={{ html: "<h4>¿Listo para postularte?</h4>", id: "dataItem-ttc-t", type: "Builder.RichText" }} />
<WRichText className="ttc-x" richText={{ html: "<p>Escribinos a nalbandianalexis@gmail.com.</p>", id: "dataItem-ttc-x", type: "Builder.RichText" }} />
<BoxContainer className="ttc-btns" children={
<InternalContainer className="ttc-btns-ic">
<Button className="ttc-b1" label="Enviar email" link={{ type: "EmailLink", id: "dataItem-ttc-b1", recipient: "nalbandianalexis@gmail.com", subject: "Trabajá con nosotros" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
