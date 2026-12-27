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
        id="c1dmp"
        className="c1dmp"
        data={{
            type: 'Page',
            id: 'c1dmp',
            title: 'Home',
            hideTitle: true,
            icon: '',
            descriptionSEO: 'Distribuidor de productos FEMA: generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos. Pedí tu presupuesto por WhatsApp.',
            metaKeywordsSEO: '',
            pageTitleSEO: 'Alexis Nalbandian | Productos FEMA: equipos, herramientas y repuestos',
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
<Section id="hero" className="hero">
<InternalContainer className="hero-ic" backgroundLayer={[<Background className="hero-bg" />]}>
<BoxContainer className="hero-c1" children={
<InternalContainer className="hero-c1-ic">
<WRichText className="hero-eye" richText={{ html: "<p>Distribuidor de productos FEMA</p>", id: "dataItem-hero-eye", type: "Builder.RichText" }} />
<WRichText className="hero-tt" richText={{ html: "<h1>Que el trabajo no se detenga.</h1>", id: "dataItem-hero-tt", type: "Builder.RichText" }} />
<WRichText className="hero-tx" richText={{ html: "<p>Generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos FEMA. Te asesoramos para que elijas el equipo justo para tu trabajo.</p>", id: "dataItem-hero-tx", type: "Builder.RichText" }} />
<BoxContainer className="hero-btns" children={
<InternalContainer className="hero-btns-ic">
<Button className="hero-b1" label="Pedir presupuesto" link={{ type: "ExternalLink", id: "dataItem-hero-b1", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20pedir%20un%20presupuesto.", target: "_blank" }} />
<Button className="hero-b2" label="Escribinos por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-hero-b2", url: "https://wa.me/5493515478486", target: "_blank" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="hero-c2" children={
<InternalContainer className="hero-c2-ic" backgroundLayer={[<Background className="hero-c2-bg" />]}>
<Image id="hero-img" className="hero-img" displayMode={"fit"} image={{ name: "d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", width: 1200, height: 1200, alt: "Generador diésel insonorizado FEMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="categorias" className="categorias">
<InternalContainer className="categorias-ic" backgroundLayer={[<Background className="categorias-bg" />]}>
<WRichText className="cat-eye" richText={{ html: "<p>Catálogo</p>", id: "dataItem-cat-eye", type: "Builder.RichText" }} />
<WRichText className="cat-tt" richText={{ html: "<h2>Comprá por categoría</h2>", id: "dataItem-cat-tt", type: "Builder.RichText" }} />
<BoxContainer className="cg" children={
<InternalContainer className="cg-ic">
<BoxContainer className="cg1" children={
<InternalContainer className="cg1-ic" backgroundLayer={[<Background className="cg1-bg" />]}>
<Image id="cg1-img" className="cg1-img" displayMode={"fit"} image={{ name: "d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg", width: 1200, height: 1200, alt: "Generadores", type: "Builder.Image" }} />
<WRichText className="cg1-t" richText={{ html: "<h6>Generadores</h6>", id: "dataItem-cg1-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg2" children={
<InternalContainer className="cg2-ic" backgroundLayer={[<Background className="cg2-bg" />]}>
<Image id="cg2-img" className="cg2-img" displayMode={"fit"} image={{ name: "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", width: 1200, height: 1200, alt: "Compresores", type: "Builder.Image" }} />
<WRichText className="cg2-t" richText={{ html: "<h6>Compresores</h6>", id: "dataItem-cg2-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg3" children={
<InternalContainer className="cg3-ic" backgroundLayer={[<Background className="cg3-bg" />]}>
<Image id="cg3-img" className="cg3-img" displayMode={"fit"} image={{ name: "d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg", width: 1200, height: 1200, alt: "Hidrolavadoras", type: "Builder.Image" }} />
<WRichText className="cg3-t" richText={{ html: "<h6>Hidrolavadoras</h6>", id: "dataItem-cg3-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg4" children={
<InternalContainer className="cg4-ic" backgroundLayer={[<Background className="cg4-bg" />]}>
<Image id="cg4-img" className="cg4-img" displayMode={"fit"} image={{ name: "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", width: 1200, height: 1200, alt: "Motosierras y jardín", type: "Builder.Image" }} />
<WRichText className="cg4-t" richText={{ html: "<h6>Motosierras y jardín</h6>", id: "dataItem-cg4-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg5" children={
<InternalContainer className="cg5-ic" backgroundLayer={[<Background className="cg5-bg" />]}>
<Image id="cg5-img" className="cg5-img" displayMode={"fit"} image={{ name: "d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg", width: 1200, height: 1200, alt: "Soldadoras", type: "Builder.Image" }} />
<WRichText className="cg5-t" richText={{ html: "<h6>Soldadoras</h6>", id: "dataItem-cg5-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg6" children={
<InternalContainer className="cg6-ic" backgroundLayer={[<Background className="cg6-bg" />]}>
<Image id="cg6-img" className="cg6-img" displayMode={"fit"} image={{ name: "d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas eléctricas", type: "Builder.Image" }} />
<WRichText className="cg6-t" richText={{ html: "<h6>Herramientas eléctricas</h6>", id: "dataItem-cg6-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg7" children={
<InternalContainer className="cg7-ic" backgroundLayer={[<Background className="cg7-bg" />]}>
<Image id="cg7-img" className="cg7-img" displayMode={"fit"} image={{ name: "d93d2d_ff8459ccfd054eb6a828074af20700aa~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_ff8459ccfd054eb6a828074af20700aa~mv2.jpg", width: 1200, height: 1200, alt: "Bombas y motobombas", type: "Builder.Image" }} />
<WRichText className="cg7-t" richText={{ html: "<h6>Bombas y motobombas</h6>", id: "dataItem-cg7-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="cg8" children={
<InternalContainer className="cg8-ic" backgroundLayer={[<Background className="cg8-bg" />]}>
<Image id="cg8-img" className="cg8-img" displayMode={"fit"} image={{ name: "d93d2d_11dc0f57e03446e6a411087700330816~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_11dc0f57e03446e6a411087700330816~mv2.jpg", width: 1200, height: 1200, alt: "Construcción", type: "Builder.Image" }} />
<WRichText className="cg8-t" richText={{ html: "<h6>Construcción</h6>", id: "dataItem-cg8-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="destacados" className="destacados">
<InternalContainer className="destacados-ic" backgroundLayer={[<Background className="destacados-bg" />]}>
<WRichText className="fe-eye" richText={{ html: "<p>Destacados</p>", id: "dataItem-fe-eye", type: "Builder.RichText" }} />
<WRichText className="fe-tt" richText={{ html: "<h2>Equipos más consultados</h2>", id: "dataItem-fe-tt", type: "Builder.RichText" }} />
<BoxContainer className="fg" children={
<InternalContainer className="fg-ic">
<BoxContainer className="fg1" children={
<InternalContainer className="fg1-ic" backgroundLayer={[<Background className="fg1-bg" />]}>
<Image id="fg1-img" className="fg1-img" displayMode={"fit"} image={{ name: "d93d2d_fe1d51f597b74c8ca1ab1b9a8027fbf0~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_fe1d51f597b74c8ca1ab1b9a8027fbf0~mv2.jpg", width: 1200, height: 1200, alt: "Generador inverter 212 cc con ruedas", type: "Builder.Image" }} />
<WRichText className="fg1-t" richText={{ html: "<p><strong>Generador inverter 212 cc con ruedas</strong></p>", id: "dataItem-fg1-t", type: "Builder.RichText" }} />
<Button className="fg1-b" label="Consultar precio" link={{ type: "ExternalLink", id: "dataItem-fg1-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%3A%20Generador%20inverter%20212%20cc%20con%20ruedas", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="fg2" children={
<InternalContainer className="fg2-ic" backgroundLayer={[<Background className="fg2-bg" />]}>
<Image id="fg2-img" className="fg2-img" displayMode={"fit"} image={{ name: "d93d2d_bd56fa9c55ae4809bcd64878cfb86dc9~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_bd56fa9c55ae4809bcd64878cfb86dc9~mv2.jpg", width: 1200, height: 1200, alt: "Compresor silencioso FEMA 1,3 HP 50 L", type: "Builder.Image" }} />
<WRichText className="fg2-t" richText={{ html: "<p><strong>Compresor silencioso FEMA 1,3 HP 50 L</strong></p>", id: "dataItem-fg2-t", type: "Builder.RichText" }} />
<Button className="fg2-b" label="Consultar precio" link={{ type: "ExternalLink", id: "dataItem-fg2-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%3A%20Compresor%20silencioso%20FEMA%201%2C3%20HP%2050%20L", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="fg3" children={
<InternalContainer className="fg3-ic" backgroundLayer={[<Background className="fg3-bg" />]}>
<Image id="fg3-img" className="fg3-img" displayMode={"fit"} image={{ name: "d93d2d_c4cbc0e9c6384e3aa75c0fc999e568ca~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_c4cbc0e9c6384e3aa75c0fc999e568ca~mv2.jpg", width: 1200, height: 1200, alt: "Hidrolavadora FEMA 110 bar 1400 W", type: "Builder.Image" }} />
<WRichText className="fg3-t" richText={{ html: "<p><strong>Hidrolavadora FEMA 110 bar 1400 W</strong></p>", id: "dataItem-fg3-t", type: "Builder.RichText" }} />
<Button className="fg3-b" label="Consultar precio" link={{ type: "ExternalLink", id: "dataItem-fg3-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%3A%20Hidrolavadora%20FEMA%20110%20bar%201400%20W", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="fg4" children={
<InternalContainer className="fg4-ic" backgroundLayer={[<Background className="fg4-bg" />]}>
<Image id="fg4-img" className="fg4-img" displayMode={"fit"} image={{ name: "d93d2d_76c40a9052b84d6691a3bdcc090ce297~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_76c40a9052b84d6691a3bdcc090ce297~mv2.jpg", width: 1200, height: 1200, alt: "Motobomba 2\" alta presión doble turbina", type: "Builder.Image" }} />
<WRichText className="fg4-t" richText={{ html: "<p><strong>Motobomba 2\" alta presión doble turbina</strong></p>", id: "dataItem-fg4-t", type: "Builder.RichText" }} />
<Button className="fg4-b" label="Consultar precio" link={{ type: "ExternalLink", id: "dataItem-fg4-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%3A%20Motobomba%202%22%20alta%20presi%C3%B3n%20doble%20turbina", target: "_blank" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="servicios" className="servicios">
<InternalContainer className="servicios-ic" backgroundLayer={[<Background className="servicios-bg" />]}>
<WRichText className="sv-eye" richText={{ html: "<p>Por qué elegirnos</p>", id: "dataItem-sv-eye", type: "Builder.RichText" }} />
<WRichText className="sv-tt" richText={{ html: "<h2>Mucho más que vender equipos</h2>", id: "dataItem-sv-tt", type: "Builder.RichText" }} />
<BoxContainer className="sg" children={
<InternalContainer className="sg-ic">
<BoxContainer className="sg1" children={
<InternalContainer className="sg1-ic" backgroundLayer={[<Background className="sg1-bg" />]}>
<WRichText className="sg1-t" richText={{ html: "<h5>Servicio técnico</h5>", id: "dataItem-sg1-t", type: "Builder.RichText" }} />
<WRichText className="sg1-x" richText={{ html: "<p>Reparación y mantenimiento de equipos FEMA, con repuestos originales y diagnóstico claro.</p>", id: "dataItem-sg1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sg2" children={
<InternalContainer className="sg2-ic" backgroundLayer={[<Background className="sg2-bg" />]}>
<WRichText className="sg2-t" richText={{ html: "<h5>Asesoramiento real</h5>", id: "dataItem-sg2-t", type: "Builder.RichText" }} />
<WRichText className="sg2-x" richText={{ html: "<p>Te ayudamos a elegir el equipo justo para tu trabajo, sin vueltas y con respuestas rápidas.</p>", id: "dataItem-sg2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sg3" children={
<InternalContainer className="sg3-ic" backgroundLayer={[<Background className="sg3-bg" />]}>
<WRichText className="sg3-t" richText={{ html: "<h5>Repuestos y accesorios</h5>", id: "dataItem-sg3-t", type: "Builder.RichText" }} />
<WRichText className="sg3-x" richText={{ html: "<p>Repuestos para mantener tus máquinas en marcha. Consultá disponibilidad por WhatsApp.</p>", id: "dataItem-sg3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="contacto" className="contacto">
<InternalContainer className="contacto-ic" backgroundLayer={[<Background className="contacto-bg" />]}>
<WRichText className="cta-tt" richText={{ html: "<h2>¿Necesitás un presupuesto?</h2>", id: "dataItem-cta-tt", type: "Builder.RichText" }} />
<WRichText className="cta-tx" richText={{ html: "<p>Contanos qué equipo buscás y te respondemos por WhatsApp con precio y disponibilidad.</p>", id: "dataItem-cta-tx", type: "Builder.RichText" }} />
<Button className="cta-b" label="Pedir presupuesto por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-cta-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20pedir%20un%20presupuesto.", target: "_blank" }} />
</InternalContainer>
</Section>
<Section id="noticias" className="noticias">
<InternalContainer className="noticias-ic" backgroundLayer={[<Background className="noticias-bg" />]}>
<WRichText className="nw-eye" richText={{ html: "<p>Noticias</p>", id: "dataItem-nw-eye", type: "Builder.RichText" }} />
<WRichText className="nw-tt" richText={{ html: "<h2>Consejos y novedades</h2>", id: "dataItem-nw-tt", type: "Builder.RichText" }} />
<BoxContainer className="ng" children={
<InternalContainer className="ng-ic">
<BoxContainer className="ng1" children={
<InternalContainer className="ng1-ic" backgroundLayer={[<Background className="ng1-bg" />]}>
<WRichText className="ng1-t" richText={{ html: "<h6>Cómo elegir un generador</h6>", id: "dataItem-ng1-t", type: "Builder.RichText" }} />
<WRichText className="ng1-x" richText={{ html: "<p>Potencia, tipo de combustible y arranque: qué mirar según el uso que le vas a dar.</p>", id: "dataItem-ng1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ng2" children={
<InternalContainer className="ng2-ic" backgroundLayer={[<Background className="ng2-bg" />]}>
<WRichText className="ng2-t" richText={{ html: "<h6>Mantenimiento del compresor</h6>", id: "dataItem-ng2-t", type: "Builder.RichText" }} />
<WRichText className="ng2-x" richText={{ html: "<p>Purgar el tanque y revisar el aceite alarga la vida útil del equipo.</p>", id: "dataItem-ng2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="ng3" children={
<InternalContainer className="ng3-ic" backgroundLayer={[<Background className="ng3-bg" />]}>
<WRichText className="ng3-t" richText={{ html: "<h6>¿Qué hidrolavadora necesito?</h6>", id: "dataItem-ng3-t", type: "Builder.RichText" }} />
<WRichText className="ng3-x" richText={{ html: "<p>Presión y caudal: cómo elegir entre uso hogareño, profesional o industrial.</p>", id: "dataItem-ng3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
