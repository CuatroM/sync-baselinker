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
        id="pstec"
        className="pstec"
        data={{
            type: 'Page',
            id: 'pstec',
            title: "Servicio técnico",
            hideTitle: true,
            icon: '',
            descriptionSEO: "Servicio técnico autorizado FEMA y GAMMA en Córdoba: compresores, equipos de construcción e industriales y motores. Recibimos equipos de todo el país.",
            metaKeywordsSEO: '',
            pageTitleSEO: "Servicio técnico oficial FEMA y GAMMA | Alexis Nalbandian",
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
<Section id="s1" className="s1">
<InternalContainer className="s1-ic" backgroundLayer={[<Background className="s1-bg" />]}>
<BoxContainer className="sth-box" children={
<InternalContainer className="sth-box-ic" backgroundLayer={[<Background className="sth-box-bg" />]}>
<BoxContainer className="sth-txt" children={
<InternalContainer className="sth-txt-ic">
<WRichText className="sth-e" richText={{ html: "<p>Servicio técnico oficial FEMA y GAMMA</p>", id: "dataItem-sth-e", type: "Builder.RichText" }} />
<WRichText className="sth-t" richText={{ html: "<h1>Servicio técnico<br><span style=\"color:#FF8C00\">autorizado</span></h1>", id: "dataItem-sth-t", type: "Builder.RichText" }} />
<WRichText className="sth-x" richText={{ html: "<p>Más de 20 años reparando compresores, equipos de construcción e industriales y motores nafta y diésel. Recibimos equipos de todo el país.</p>", id: "dataItem-sth-x", type: "Builder.RichText" }} />
<BoxContainer className="sth-btns" children={
<InternalContainer className="sth-btns-ic">
<Button className="sth-b1" label="Pedir presupuesto" link={{ type: "ExternalLink", id: "dataItem-sth-b1", url: "https://wa.me/5493515478486?text=Hola%21%20Necesito%20servicio%20t%C3%A9cnico%20para%20un%20equipo.", target: "_blank" }} />
<Button className="sth-b2" label="Escribir un email" link={{ type: "EmailLink", id: "dataItem-sth-b2", recipient: "nalbandianalexis@gmail.com", subject: "Consulta servicio técnico" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="sth-pic" children={
<InternalContainer className="sth-pic-ic" backgroundLayer={[<Background className="sth-pic-bg" />]}>
<Image id="sth-img" className="sth-img" displayMode={"fit"} image={{ name: "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", width: 1200, height: 1200, alt: "Compresor FEMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="s2" className="s2">
<InternalContainer className="s2-ic" backgroundLayer={[<Background className="s2-bg" />]}>
<WRichText className="spe-tt" richText={{ html: "<h3>Especialidades</h3>", id: "dataItem-spe-tt", type: "Builder.RichText" }} />
<BoxContainer className="speg" children={
<InternalContainer className="speg-ic">
<BoxContainer className="spe1" children={
<InternalContainer className="spe1-ic" backgroundLayer={[<Background className="spe1-bg" />]}>
<WRichText className="spe1-t" richText={{ html: "<p><strong>Compresores</strong></p>", id: "dataItem-spe1-t", type: "Builder.RichText" }} />
<WRichText className="spe1-x" richText={{ html: "<p>Reparación y mantenimiento de compresores de todas las capacidades.</p>", id: "dataItem-spe1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="spe2" children={
<InternalContainer className="spe2-ic" backgroundLayer={[<Background className="spe2-bg" />]}>
<WRichText className="spe2-t" richText={{ html: "<p><strong>Construcción e industria</strong></p>", id: "dataItem-spe2-t", type: "Builder.RichText" }} />
<WRichText className="spe2-x" richText={{ html: "<p>Hormigoneras, compactadoras, generadores y otros equipos de obra e industriales.</p>", id: "dataItem-spe2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="spe3" children={
<InternalContainer className="spe3-ic" backgroundLayer={[<Background className="spe3-bg" />]}>
<WRichText className="spe3-t" richText={{ html: "<p><strong>Motores</strong></p>", id: "dataItem-spe3-t", type: "Builder.RichText" }} />
<WRichText className="spe3-x" richText={{ html: "<p>Motores nafta, diésel y de combustión.</p>", id: "dataItem-spe3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="s3" className="s3">
<InternalContainer className="s3-ic" backgroundLayer={[<Background className="s3-bg" />]}>
<WRichText className="ssv-tt" richText={{ html: "<h3>Qué hacemos</h3>", id: "dataItem-ssv-tt", type: "Builder.RichText" }} />
<BoxContainer className="ssvg" children={
<InternalContainer className="ssvg-ic">
<BoxContainer className="ssv1" children={
<InternalContainer className="ssv1-ic" backgroundLayer={[<Background className="ssv1-bg" />]}>
<WRichText className="ssv1-t" richText={{ html: "<p><strong>Puesta en marcha</strong></p>", id: "dataItem-ssv1-t", type: "Builder.RichText" }} />
<WRichText className="ssv1-x" richText={{ html: "<p>Dejamos listos los equipos nuevos para trabajar.</p>", id: "dataItem-ssv1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ssv2" children={
<InternalContainer className="ssv2-ic" backgroundLayer={[<Background className="ssv2-bg" />]}>
<WRichText className="ssv2-t" richText={{ html: "<p><strong>Mantenimiento preventivo</strong></p>", id: "dataItem-ssv2-t", type: "Builder.RichText" }} />
<WRichText className="ssv2-x" richText={{ html: "<p>Revisiones periódicas para evitar fallas y alargar la vida útil.</p>", id: "dataItem-ssv2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ssv3" children={
<InternalContainer className="ssv3-ic" backgroundLayer={[<Background className="ssv3-bg" />]}>
<WRichText className="ssv3-t" richText={{ html: "<p><strong>Reparaciones</strong></p>", id: "dataItem-ssv3-t", type: "Builder.RichText" }} />
<WRichText className="ssv3-x" richText={{ html: "<p>Primero diagnóstico y presupuesto; reparamos solo con tu aprobación.</p>", id: "dataItem-ssv3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ssv4" children={
<InternalContainer className="ssv4-ic" backgroundLayer={[<Background className="ssv4-bg" />]}>
<WRichText className="ssv4-t" richText={{ html: "<p><strong>Repuestos</strong></p>", id: "dataItem-ssv4-t", type: "Builder.RichText" }} />
<WRichText className="ssv4-x" richText={{ html: "<p>Repuestos para tus equipos FEMA y GAMMA.</p>", id: "dataItem-ssv4-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ssv5" children={
<InternalContainer className="ssv5-ic" backgroundLayer={[<Background className="ssv5-bg" />]}>
<WRichText className="ssv5-t" richText={{ html: "<p><strong>Asesoramiento</strong></p>", id: "dataItem-ssv5-t", type: "Builder.RichText" }} />
<WRichText className="ssv5-x" richText={{ html: "<p>Te ayudamos a decidir si conviene reparar o reemplazar.</p>", id: "dataItem-ssv5-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ssv6" children={
<InternalContainer className="ssv6-ic" backgroundLayer={[<Background className="ssv6-bg" />]}>
<WRichText className="ssv6-t" richText={{ html: "<p><strong>Envíos a todo el país</strong></p>", id: "dataItem-ssv6-t", type: "Builder.RichText" }} />
<WRichText className="ssv6-x" richText={{ html: "<p>Recibimos equipos de cualquier punto del país.</p>", id: "dataItem-ssv6-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="s4" className="s4">
<InternalContainer className="s4-ic" backgroundLayer={[<Background className="s4-bg" />]}>
<WRichText className="spa-tt" richText={{ html: "<h3>Cómo pedir un presupuesto</h3>", id: "dataItem-spa-tt", type: "Builder.RichText" }} />
<BoxContainer className="spag" children={
<InternalContainer className="spag-ic">
<BoxContainer className="spa1" children={
<InternalContainer className="spa1-ic" backgroundLayer={[<Background className="spa1-bg" />]}>
<WRichText className="spa1-n" richText={{ html: "<p>01</p>", id: "dataItem-spa1-n", type: "Builder.RichText" }} />
<WRichText className="spa1-t" richText={{ html: "<p><strong>Contanos el problema</strong></p>", id: "dataItem-spa1-t", type: "Builder.RichText" }} />
<WRichText className="spa1-x" richText={{ html: "<p>Escribinos por WhatsApp o email con los datos del equipo y la falla. Fotos o un video corto ayudan.</p>", id: "dataItem-spa1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="spa2" children={
<InternalContainer className="spa2-ic" backgroundLayer={[<Background className="spa2-bg" />]}>
<WRichText className="spa2-n" richText={{ html: "<p>02</p>", id: "dataItem-spa2-n", type: "Builder.RichText" }} />
<WRichText className="spa2-t" richText={{ html: "<p><strong>Traé o enviá el equipo</strong></p>", id: "dataItem-spa2-t", type: "Builder.RichText" }} />
<WRichText className="spa2-x" richText={{ html: "<p>Si es por garantía, tené a mano la factura de compra.</p>", id: "dataItem-spa2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="spa3" children={
<InternalContainer className="spa3-ic" backgroundLayer={[<Background className="spa3-bg" />]}>
<WRichText className="spa3-n" richText={{ html: "<p>03</p>", id: "dataItem-spa3-n", type: "Builder.RichText" }} />
<WRichText className="spa3-t" richText={{ html: "<p><strong>Diagnóstico y presupuesto</strong></p>", id: "dataItem-spa3-t", type: "Builder.RichText" }} />
<WRichText className="spa3-x" richText={{ html: "<p>Revisamos el equipo y te pasamos el presupuesto.</p>", id: "dataItem-spa3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="spa4" children={
<InternalContainer className="spa4-ic" backgroundLayer={[<Background className="spa4-bg" />]}>
<WRichText className="spa4-n" richText={{ html: "<p>04</p>", id: "dataItem-spa4-n", type: "Builder.RichText" }} />
<WRichText className="spa4-t" richText={{ html: "<p><strong>Retirá tu equipo</strong></p>", id: "dataItem-spa4-t", type: "Builder.RichText" }} />
<WRichText className="spa4-x" richText={{ html: "<p>Con tu aprobación lo reparamos y te avisamos cuando está listo.</p>", id: "dataItem-spa4-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="s5" className="s5">
<InternalContainer className="s5-ic" backgroundLayer={[<Background className="s5-bg" />]}>
<WRichText className="sga-tt" richText={{ html: "<h3>Garantía y envíos</h3>", id: "dataItem-sga-tt", type: "Builder.RichText" }} />
<BoxContainer className="sgag" children={
<InternalContainer className="sgag-ic">
<BoxContainer className="sga1" children={
<InternalContainer className="sga1-ic" backgroundLayer={[<Background className="sga1-bg" />]}>
<WRichText className="sga1-t" richText={{ html: "<p><strong>Garantía</strong></p>", id: "dataItem-sga1-t", type: "Builder.RichText" }} />
<WRichText className="sga1-x" richText={{ html: "<p>Los productos tienen 6 meses de garantía. La aprobación del reclamo la define el fabricante o distribuidor, y el diagnóstico demora de 15 a 25 días hábiles.</p><p>No cubre consumibles, mal uso, reparaciones no autorizadas, sobrecargas o daños por la red eléctrica, ni falta de mantenimiento.</p>", id: "dataItem-sga1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sga2" children={
<InternalContainer className="sga2-ic" backgroundLayer={[<Background className="sga2-bg" />]}>
<WRichText className="sga2-t" richText={{ html: "<p><strong>Envíos</strong></p>", id: "dataItem-sga2-t", type: "Builder.RichText" }} />
<WRichText className="sga2-x" richText={{ html: "<p>Recibimos equipos de todo el país. El costo del envío depende de si se trata de un mantenimiento, una garantía aprobada o una garantía rechazada.</p>", id: "dataItem-sga2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="s6" className="s6">
<InternalContainer className="s6-ic" backgroundLayer={[<Background className="s6-bg" />]}>
<BoxContainer className="stc" children={
<InternalContainer className="stc-ic" backgroundLayer={[<Background className="stc-bg" />]}>
<WRichText className="stc-t" richText={{ html: "<h4>¿Tu equipo necesita servicio técnico?</h4>", id: "dataItem-stc-t", type: "Builder.RichText" }} />
<WRichText className="stc-x" richText={{ html: "<p>Escribinos con los datos del equipo y una descripción de la falla.</p>", id: "dataItem-stc-x", type: "Builder.RichText" }} />
<BoxContainer className="stc-btns" children={
<InternalContainer className="stc-btns-ic">
<Button className="stc-b1" label="WhatsApp" link={{ type: "ExternalLink", id: "dataItem-stc-b1", url: "https://wa.me/5493515478486?text=Hola%21%20Necesito%20servicio%20t%C3%A9cnico%20para%20un%20equipo.", target: "_blank" }} />
<Button className="stc-b2" label="Email" link={{ type: "EmailLink", id: "dataItem-stc-b2", recipient: "nalbandianalexis@gmail.com", subject: "Consulta servicio técnico" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
