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
import { Slideshow } from '@origami-wrappers/wixEditorElements/slideshow'

import { CategoryByIdContextProvider } from '@origami-wrappers/WixStores/categorybyidcontextprovider'
import { useProductContext } from '@origami-wrappers/WixStores/productcontextprovider'
import { ProductItemContextProvider } from '@origami-wrappers/WixStores/productitemcontextprovider'
import { useProductListContext } from '@origami-wrappers/WixStores/productlistcontextprovider'
import { ProductPrice } from '@origami-wrappers/WixStores/productprice'
import { Repeater } from '@origami-wrappers/wixEditorElements/repeater'
import { textToRichText } from '@origami-wrappers/viewer_core_services/datatypeconversions'
import { ctx, fn, textEnum } from '@wix/origami-runtime'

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
<BoxContainer className="hero-box" children={
<InternalContainer className="hero-box-ic" backgroundLayer={[<Background className="hero-box-bg" />]}>
<BoxContainer className="hero-txt" children={
<InternalContainer className="hero-txt-ic">
<WRichText className="hero-chip" richText={{ html: "<p>Distribuidor y service oficial FEMA · GAMMA</p>", id: "dataItem-hero-chip", type: "Builder.RichText" }} />
<WRichText className="hero-tt" richText={{ html: "<h1>Que el trabajo<br><span style=\"color:#FF8C00\">no se detenga.</span></h1>", id: "dataItem-hero-tt", type: "Builder.RichText" }} />
<WRichText className="hero-tx" richText={{ html: "<p>Generadores, compresores, hidrolavadoras, bombas, herramientas y repuestos FEMA. Te asesoramos para que elijas el equipo justo.</p>", id: "dataItem-hero-tx", type: "Builder.RichText" }} />
<BoxContainer className="hero-btns" children={
<InternalContainer className="hero-btns-ic">
<Button className="hero-b1" label="Pedir presupuesto" link={{ type: "ExternalLink", id: "dataItem-hero-b1", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20pedir%20un%20presupuesto.", target: "_blank" }} />
<Button className="hero-b2" label="Ver categorías" link={{ type: "AnchorLink", anchorName: "categorias", pageId: "#c1dmp", anchorDataId: "#anchors-categorias" }} />
</InternalContainer>
} />
<WRichText className="hero-ben" richText={{ html: "<p>✓ Asesoramiento real&nbsp;&nbsp;&nbsp;&nbsp;✓ Servicio técnico&nbsp;&nbsp;&nbsp;&nbsp;✓ Repuestos originales</p>", id: "dataItem-hero-ben", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="hero-pic" children={
<InternalContainer className="hero-pic-ic" backgroundLayer={[<Background className="hero-pic-bg" />]}>
<Image id="hero-img" className="hero-img" displayMode={"fit"} image={{ name: "d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_001d1bd37e4f4db682c7bb02cebedc13~mv2.jpg", width: 1200, height: 1200, alt: "Generador diésel insonorizado FEMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="stof" children={
<InternalContainer className="stof-ic" backgroundLayer={[<Background className="stof-bg" />]}>
<BoxContainer className="stof-l" children={
<InternalContainer className="stof-l-ic">
<WRichText className="stof-e" richText={{ html: "<p>Servicio técnico oficial</p>", id: "dataItem-stof-e", type: "Builder.RichText" }} />
<WRichText className="stof-t" richText={{ html: "<h3>Somos servicio técnico oficial de <span style=\"color:#FF8C00\">FEMA y GAMMA</span></h3>", id: "dataItem-stof-t", type: "Builder.RichText" }} />
<WRichText className="stof-x" richText={{ html: "<p>Reparación y mantenimiento de tus equipos con repuestos originales y garantía de 6 meses.</p>", id: "dataItem-stof-x", type: "Builder.RichText" }} />
<Button className="stof-b" label="Ver servicio técnico" link={{ target: "_self", href: "/serviciotecnico" }} />
</InternalContainer>
} />
<BoxContainer className="stof-r" children={
<InternalContainer className="stof-r-ic">
<BoxContainer className="stof-f" children={
<InternalContainer className="stof-f-ic" backgroundLayer={[<Background className="stof-f-bg" />]}>
<Image id="stof-f-img" className="stof-f-img" displayMode={"fit"} image={{ name: "7a9638_347257d64a234d59aa0cb6be1625a210~mv2.png", uri: "https://static.wixstatic.com/media/7a9638_347257d64a234d59aa0cb6be1625a210~mv2.png", width: 1200, height: 1200, alt: "FEMA Alta Calidad", type: "Builder.Image" }} />
</InternalContainer>
} />
<BoxContainer className="stof-g" children={
<InternalContainer className="stof-g-ic" backgroundLayer={[<Background className="stof-g-bg" />]}>
<Image id="stof-g-img" className="stof-g-img" displayMode={"fit"} image={{ name: "7a9638_557d4a06e18a47e28381819813177a4a~mv2.png", uri: "https://static.wixstatic.com/media/7a9638_557d4a06e18a47e28381819813177a4a~mv2.png", width: 1200, height: 1200, alt: "GAMMA Máquinas", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="categorias" className="categorias">
<InternalContainer className="categorias-ic" backgroundLayer={[<Background className="categorias-bg" />]}>
<WRichText className="cat-tt" richText={{ html: "<h3>Comprá por categoría</h3>", id: "dataItem-cat-tt", type: "Builder.RichText" }} />
<Slideshow id="ctg" className="ctg" autoplay={true} loop={true} autoplayDelay={3} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[
{ name: 'Categorías 1', content: (
<InternalContainer id="cs1-ic" className="cs1-ic" backgroundLayer={[<Background id="cs1-bg" className="cs1-bg" />]}>
<BoxContainer id="ct1" className="ct1" children={
<InternalContainer id="ct1-ic" className="ct1-ic" backgroundLayer={[<Background id="ct1-bg" className="ct1-bg" />]}>
<Image id="ct1-img" className="ct1-img" displayMode={"fit"} image={{ name: "d93d2d_eb2107675feb444891ffa62276cf310a~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_eb2107675feb444891ffa62276cf310a~mv2.jpg", width: 1200, height: 1200, alt: "Construcción", type: "Builder.Image" }} />
<WRichText id="ct1-t" className="ct1-t" richText={{ html: "<p>Construcción</p>", id: "dataItem-ct1-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct2" className="ct2" children={
<InternalContainer id="ct2-ic" className="ct2-ic" backgroundLayer={[<Background id="ct2-bg" className="ct2-bg" />]}>
<Image id="ct2-img" className="ct2-img" displayMode={"fit"} image={{ name: "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", width: 1200, height: 1200, alt: "Compresores", type: "Builder.Image" }} />
<WRichText id="ct2-t" className="ct2-t" richText={{ html: "<p>Compresores</p>", id: "dataItem-ct2-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct3" className="ct3" children={
<InternalContainer id="ct3-ic" className="ct3-ic" backgroundLayer={[<Background id="ct3-bg" className="ct3-bg" />]}>
<Image id="ct3-img" className="ct3-img" displayMode={"fit"} image={{ name: "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", width: 1200, height: 1200, alt: "Jardinería", type: "Builder.Image" }} />
<WRichText id="ct3-t" className="ct3-t" richText={{ html: "<p>Jardinería</p>", id: "dataItem-ct3-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct4" className="ct4" children={
<InternalContainer id="ct4-ic" className="ct4-ic" backgroundLayer={[<Background id="ct4-bg" className="ct4-bg" />]}>
<Image id="ct4-img" className="ct4-img" displayMode={"fit"} image={{ name: "d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_241c9cdf83a44df8ad780e704ddc63de~mv2.jpg", width: 1200, height: 1200, alt: "Generadores", type: "Builder.Image" }} />
<WRichText id="ct4-t" className="ct4-t" richText={{ html: "<p>Generadores</p>", id: "dataItem-ct4-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct5" className="ct5" children={
<InternalContainer id="ct5-ic" className="ct5-ic" backgroundLayer={[<Background id="ct5-bg" className="ct5-bg" />]}>
<Image id="ct5-img" className="ct5-img" displayMode={"fit"} image={{ name: "d93d2d_797d066e4c6d4e899c25f0f80aeb0240~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_797d066e4c6d4e899c25f0f80aeb0240~mv2.jpg", width: 1200, height: 1200, alt: "Motobombas", type: "Builder.Image" }} />
<WRichText id="ct5-t" className="ct5-t" richText={{ html: "<p>Motobombas</p>", id: "dataItem-ct5-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct6" className="ct6" children={
<InternalContainer id="ct6-ic" className="ct6-ic" backgroundLayer={[<Background id="ct6-bg" className="ct6-bg" />]}>
<Image id="ct6-img" className="ct6-img" displayMode={"fit"} image={{ name: "d93d2d_a439e407037845c5afb85e907d1d2294~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_a439e407037845c5afb85e907d1d2294~mv2.jpg", width: 1200, height: 1200, alt: "Electrobombas", type: "Builder.Image" }} />
<WRichText id="ct6-t" className="ct6-t" richText={{ html: "<p>Electrobombas</p>", id: "dataItem-ct6-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct7" className="ct7" children={
<InternalContainer id="ct7-ic" className="ct7-ic" backgroundLayer={[<Background id="ct7-bg" className="ct7-bg" />]}>
<Image id="ct7-img" className="ct7-img" displayMode={"fit"} image={{ name: "d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_a0c68ec448014ef09a5327ffbc502bc6~mv2.jpg", width: 1200, height: 1200, alt: "Soldadoras", type: "Builder.Image" }} />
<WRichText id="ct7-t" className="ct7-t" richText={{ html: "<p>Soldadoras</p>", id: "dataItem-ct7-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct8" className="ct8" children={
<InternalContainer id="ct8-ic" className="ct8-ic" backgroundLayer={[<Background id="ct8-bg" className="ct8-bg" />]}>
<Image id="ct8-img" className="ct8-img" displayMode={"fit"} image={{ name: "d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_b09f4d293d6d4a77a7d62484420b25bb~mv2.jpg", width: 1200, height: 1200, alt: "Hidrolavadoras", type: "Builder.Image" }} />
<WRichText id="ct8-t" className="ct8-t" richText={{ html: "<p>Hidrolavadoras</p>", id: "dataItem-ct8-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
) },
{ name: 'Categorías 2', content: (
<InternalContainer id="cs2-ic" className="cs2-ic" backgroundLayer={[<Background id="cs2-bg" className="cs2-bg" />]}>
<BoxContainer id="ct9" className="ct9" children={
<InternalContainer id="ct9-ic" className="ct9-ic" backgroundLayer={[<Background id="ct9-bg" className="ct9-bg" />]}>
<Image id="ct9-img" className="ct9-img" displayMode={"fit"} image={{ name: "d93d2d_30024e7c806741a29756b900e4f08466~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_30024e7c806741a29756b900e4f08466~mv2.jpg", width: 1200, height: 1200, alt: "Abrasivos", type: "Builder.Image" }} />
<WRichText id="ct9-t" className="ct9-t" richText={{ html: "<p>Abrasivos</p>", id: "dataItem-ct9-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct10" className="ct10" children={
<InternalContainer id="ct10-ic" className="ct10-ic" backgroundLayer={[<Background id="ct10-bg" className="ct10-bg" />]}>
<Image id="ct10-img" className="ct10-img" displayMode={"fit"} image={{ name: "d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_3b46249077784aa28e02e7b8cc9b5653~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas eléctricas", type: "Builder.Image" }} />
<WRichText id="ct10-t" className="ct10-t" richText={{ html: "<p>Herramientas eléctricas</p>", id: "dataItem-ct10-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct11" className="ct11" children={
<InternalContainer id="ct11-ic" className="ct11-ic" backgroundLayer={[<Background id="ct11-bg" className="ct11-bg" />]}>
<Image id="ct11-img" className="ct11-img" displayMode={"fit"} image={{ name: "d93d2d_0b82384d14f241068275d52abd600fd3~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_0b82384d14f241068275d52abd600fd3~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas manuales", type: "Builder.Image" }} />
<WRichText id="ct11-t" className="ct11-t" richText={{ html: "<p>Herramientas manuales</p>", id: "dataItem-ct11-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct12" className="ct12" children={
<InternalContainer id="ct12-ic" className="ct12-ic" backgroundLayer={[<Background id="ct12-bg" className="ct12-bg" />]}>
<Image id="ct12-img" className="ct12-img" displayMode={"fit"} image={{ name: "d93d2d_7135e0892d6c4adc89b2f2ba1550a6cc~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_7135e0892d6c4adc89b2f2ba1550a6cc~mv2.jpg", width: 1200, height: 1200, alt: "Aparejos", type: "Builder.Image" }} />
<WRichText id="ct12-t" className="ct12-t" richText={{ html: "<p>Aparejos</p>", id: "dataItem-ct12-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct13" className="ct13" children={
<InternalContainer id="ct13-ic" className="ct13-ic" backgroundLayer={[<Background id="ct13-bg" className="ct13-bg" />]}>
<Image id="ct13-img" className="ct13-img" displayMode={"fit"} image={{ name: "d93d2d_4cad71650553439286691204f1c46ffb~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_4cad71650553439286691204f1c46ffb~mv2.jpg", width: 1200, height: 1200, alt: "Movimiento de carga", type: "Builder.Image" }} />
<WRichText id="ct13-t" className="ct13-t" richText={{ html: "<p>Movimiento de carga</p>", id: "dataItem-ct13-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct14" className="ct14" children={
<InternalContainer id="ct14-ic" className="ct14-ic" backgroundLayer={[<Background id="ct14-bg" className="ct14-bg" />]}>
<Image id="ct14-img" className="ct14-img" displayMode={"fit"} image={{ name: "d93d2d_d904c42ab5b549789757f8079e406ede~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_d904c42ab5b549789757f8079e406ede~mv2.jpg", width: 1200, height: 1200, alt: "Automotriz", type: "Builder.Image" }} />
<WRichText id="ct14-t" className="ct14-t" richText={{ html: "<p>Automotriz</p>", id: "dataItem-ct14-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct15" className="ct15" children={
<InternalContainer id="ct15-ic" className="ct15-ic" backgroundLayer={[<Background id="ct15-bg" className="ct15-bg" />]}>
<Image id="ct15-img" className="ct15-img" displayMode={"fit"} image={{ name: "d93d2d_8b898bcc22734eb996cae4e1bbe0bd95~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_8b898bcc22734eb996cae4e1bbe0bd95~mv2.jpg", width: 1200, height: 1200, alt: "Escaleras", type: "Builder.Image" }} />
<WRichText id="ct15-t" className="ct15-t" richText={{ html: "<p>Escaleras</p>", id: "dataItem-ct15-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer id="ct16" className="ct16" children={
<InternalContainer id="ct16-ic" className="ct16-ic" backgroundLayer={[<Background id="ct16-bg" className="ct16-bg" />]}>
<Image id="ct16-img" className="ct16-img" displayMode={"fit"} image={{ name: "d93d2d_2c9c47813cd54109ad9a33983355ede8~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_2c9c47813cd54109ad9a33983355ede8~mv2.jpg", width: 1200, height: 1200, alt: "Aspiradoras", type: "Builder.Image" }} />
<WRichText id="ct16-t" className="ct16-t" richText={{ html: "<p>Aspiradoras</p>", id: "dataItem-ct16-t", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
) }
]} />
</InternalContainer>
</Section>
<Section id="promos" className="promos">
<InternalContainer className="promos-ic" backgroundLayer={[<Background className="promos-bg" />]}>
<BoxContainer className="prg" children={
<InternalContainer className="prg-ic">
<BoxContainer className="pr1" children={
<InternalContainer className="pr1-ic" backgroundLayer={[<Background className="pr1-bg" />]}>
<BoxContainer className="pr1-l" children={
<InternalContainer className="pr1-l-ic">
<WRichText className="pr1-e" richText={{ html: "<p>Generadores</p>", id: "dataItem-pr1-e", type: "Builder.RichText" }} />
<WRichText className="pr1-t" richText={{ html: "<h4>Energía para tu obra</h4>", id: "dataItem-pr1-t", type: "Builder.RichText" }} />
<WRichText className="pr1-x" richText={{ html: "<p>Generadores nafta, diésel e inverter.</p>", id: "dataItem-pr1-x", type: "Builder.RichText" }} />
<Button className="pr1-b" label="Consultar" link={{ type: "ExternalLink", id: "dataItem-pr1-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%20generadores.", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="pr1-p" children={
<InternalContainer className="pr1-p-ic" backgroundLayer={[<Background className="pr1-p-bg" />]}>
<Image id="pr1-img" className="pr1-img" displayMode={"fit"} image={{ name: "d93d2d_723f7c48e30848a0b175093ad97af677~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_723f7c48e30848a0b175093ad97af677~mv2.jpg", width: 1200, height: 1200, alt: "Generadores", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="pr2" children={
<InternalContainer className="pr2-ic" backgroundLayer={[<Background className="pr2-bg" />]}>
<BoxContainer className="pr2-l" children={
<InternalContainer className="pr2-l-ic">
<WRichText className="pr2-e" richText={{ html: "<p>Hidrolavadoras</p>", id: "dataItem-pr2-e", type: "Builder.RichText" }} />
<WRichText className="pr2-t" richText={{ html: "<h4>Limpieza a presión</h4>", id: "dataItem-pr2-t", type: "Builder.RichText" }} />
<WRichText className="pr2-x" richText={{ html: "<p>Para el hogar, el taller o la industria.</p>", id: "dataItem-pr2-x", type: "Builder.RichText" }} />
<Button className="pr2-b" label="Consultar" link={{ type: "ExternalLink", id: "dataItem-pr2-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20consultar%20por%20hidrolavadoras.", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="pr2-p" children={
<InternalContainer className="pr2-p-ic" backgroundLayer={[<Background className="pr2-p-bg" />]}>
<Image id="pr2-img" className="pr2-img" displayMode={"fit"} image={{ name: "d93d2d_d179e691ac8541a28aa804346f7920d2~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_d179e691ac8541a28aa804346f7920d2~mv2.jpg", width: 1200, height: 1200, alt: "Hidrolavadoras", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="pr3" children={
<InternalContainer className="pr3-ic" backgroundLayer={[<Background className="pr3-bg" />]}>
<BoxContainer className="pr3-l" children={
<InternalContainer className="pr3-l-ic">
<WRichText className="pr3-e" richText={{ html: "<p>Oficial FEMA y GAMMA</p>", id: "dataItem-pr3-e", type: "Builder.RichText" }} />
<WRichText className="pr3-t" richText={{ html: "<h4>Servicio técnico</h4>", id: "dataItem-pr3-t", type: "Builder.RichText" }} />
<WRichText className="pr3-x" richText={{ html: "<p>Compresores, equipos de obra e industriales y motores.</p>", id: "dataItem-pr3-x", type: "Builder.RichText" }} />
<Button className="pr3-b" label="Ver más" link={{ target: "_self", href: "/serviciotecnico" }} />
</InternalContainer>
} />
<BoxContainer className="pr3-p" children={
<InternalContainer className="pr3-p-ic" backgroundLayer={[<Background className="pr3-p-bg" />]}>
<Image id="pr3-img" className="pr3-img" displayMode={"fit"} image={{ name: "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", width: 1200, height: 1200, alt: "Oficial FEMA y GAMMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="prod-construccion" className="prod-construccion">
<InternalContainer className="prod-construccion-ic" backgroundLayer={[<Background className="prod-construccion-bg" />]}>
<BoxContainer className="pc1-bn" children={
<InternalContainer className="pc1-bn-ic" backgroundLayer={[<Background className="pc1-bn-bg" />]}>
<BoxContainer className="pc1-bl" children={
<InternalContainer className="pc1-bl-ic">
<WRichText className="pc1-e" richText={{ html: "<p>Construcción</p>", id: "dataItem-pc1-e", type: "Builder.RichText" }} />
<WRichText className="pc1-t" richText={{ html: "<h3>Equipá tu obra</h3>", id: "dataItem-pc1-t", type: "Builder.RichText" }} />
<WRichText className="pc1-s" richText={{ html: "<p>Hormigoneras, compactadoras, andamios y todo para la obra.</p>", id: "dataItem-pc1-s", type: "Builder.RichText" }} />
</InternalContainer>
} />
<Button className="pc1-all" label="Ver construcción" link={{ target: "_self", href: "/category/construccion" }} />
<BoxContainer className="pc1-bp" children={
<InternalContainer className="pc1-bp-ic" backgroundLayer={[<Background className="pc1-bp-bg" />]}>
<Image id="pc1-bimg" className="pc1-bimg" displayMode={"fit"} image={{ name: "d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", width: 1200, height: 1200, alt: "Hormigonera FEMA 400 litros", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<Slideshow id="pc1-ss" className="pc1-ss" autoplay={true} loop={true} autoplayDelay={4} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[
{ name: 'Productos 1', content: (
<InternalContainer id="pc1s1-sl-ic" className="pc1s1-sl-ic" backgroundLayer={[<Background id="pc1s1-sl-bg" className="pc1s1-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="0fb3ba82-e67c-4915-b4d9-489ff51ebf49" productsPerPage={5}>
<Repeater id="pc1s1-rep" className="pc1s1-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc1s1-it" className="pc1s1-it" backgroundLayer={[<Background id="pc1s1-itbg" className="pc1s1-itbg" />]}>
<Image id="pc1s1-img" className="pc1s1-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc1s1-nm" className="pc1s1-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc1s1-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc1s1-pr" className="pc1s1-pr" />
<Button id="pc1s1-bt" className="pc1s1-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc1s1-em" className="pc1s1-em" backgroundLayer={[<Background id="pc1s1-embg" className="pc1s1-embg" />]}>
<WRichText id="pc1s1-emt" className="pc1s1-emt" richText={{ id: 'dataItem-pc1s1-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) },
{ name: 'Productos 2', content: (
<InternalContainer id="pc1s2-sl-ic" className="pc1s2-sl-ic" backgroundLayer={[<Background id="pc1s2-sl-bg" className="pc1s2-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="0fb7f0e1-b60b-4e73-ab6f-2837d2aca6d1" productsPerPage={5}>
<Repeater id="pc1s2-rep" className="pc1s2-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc1s2-it" className="pc1s2-it" backgroundLayer={[<Background id="pc1s2-itbg" className="pc1s2-itbg" />]}>
<Image id="pc1s2-img" className="pc1s2-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc1s2-nm" className="pc1s2-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc1s2-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc1s2-pr" className="pc1s2-pr" />
<Button id="pc1s2-bt" className="pc1s2-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc1s2-em" className="pc1s2-em" backgroundLayer={[<Background id="pc1s2-embg" className="pc1s2-embg" />]}>
<WRichText id="pc1s2-emt" className="pc1s2-emt" richText={{ id: 'dataItem-pc1s2-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) }
]} />
</InternalContainer>
</Section>
<Section id="prod-compresores" className="prod-compresores">
<InternalContainer className="prod-compresores-ic" backgroundLayer={[<Background className="prod-compresores-bg" />]}>
<BoxContainer className="pc2-bn" children={
<InternalContainer className="pc2-bn-ic" backgroundLayer={[<Background className="pc2-bn-bg" />]}>
<BoxContainer className="pc2-bl" children={
<InternalContainer className="pc2-bl-ic">
<WRichText className="pc2-e" richText={{ html: "<p>Compresores</p>", id: "dataItem-pc2-e", type: "Builder.RichText" }} />
<WRichText className="pc2-t" richText={{ html: "<h3>Aire para trabajar</h3>", id: "dataItem-pc2-t", type: "Builder.RichText" }} />
<WRichText className="pc2-s" richText={{ html: "<p>Compresores de aire para el taller, la obra y la industria.</p>", id: "dataItem-pc2-s", type: "Builder.RichText" }} />
</InternalContainer>
} />
<Button className="pc2-all" label="Ver compresores" link={{ target: "_self", href: "/category/compresores" }} />
<BoxContainer className="pc2-bp" children={
<InternalContainer className="pc2-bp-ic" backgroundLayer={[<Background className="pc2-bp-bg" />]}>
<Image id="pc2-bimg" className="pc2-bimg" displayMode={"fit"} image={{ name: "d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_248e2f801cb14920a352355fae8ea620~mv2.jpg", width: 1200, height: 1200, alt: "Compresor FEMA a correa", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<Slideshow id="pc2-ss" className="pc2-ss" autoplay={true} loop={true} autoplayDelay={4} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[
{ name: 'Productos 1', content: (
<InternalContainer id="pc2s1-sl-ic" className="pc2s1-sl-ic" backgroundLayer={[<Background id="pc2s1-sl-bg" className="pc2s1-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="0ff25bd7-939d-4d56-a4fc-679935a8fa9d" productsPerPage={5}>
<Repeater id="pc2s1-rep" className="pc2s1-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc2s1-it" className="pc2s1-it" backgroundLayer={[<Background id="pc2s1-itbg" className="pc2s1-itbg" />]}>
<Image id="pc2s1-img" className="pc2s1-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc2s1-nm" className="pc2s1-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc2s1-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc2s1-pr" className="pc2s1-pr" />
<Button id="pc2s1-bt" className="pc2s1-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc2s1-em" className="pc2s1-em" backgroundLayer={[<Background id="pc2s1-embg" className="pc2s1-embg" />]}>
<WRichText id="pc2s1-emt" className="pc2s1-emt" richText={{ id: 'dataItem-pc2s1-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) },
{ name: 'Productos 2', content: (
<InternalContainer id="pc2s2-sl-ic" className="pc2s2-sl-ic" backgroundLayer={[<Background id="pc2s2-sl-bg" className="pc2s2-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="9301ec61-8e8a-46d3-9108-265c22cea54b" productsPerPage={5}>
<Repeater id="pc2s2-rep" className="pc2s2-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc2s2-it" className="pc2s2-it" backgroundLayer={[<Background id="pc2s2-itbg" className="pc2s2-itbg" />]}>
<Image id="pc2s2-img" className="pc2s2-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc2s2-nm" className="pc2s2-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc2s2-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc2s2-pr" className="pc2s2-pr" />
<Button id="pc2s2-bt" className="pc2s2-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc2s2-em" className="pc2s2-em" backgroundLayer={[<Background id="pc2s2-embg" className="pc2s2-embg" />]}>
<WRichText id="pc2s2-emt" className="pc2s2-emt" richText={{ id: 'dataItem-pc2s2-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) }
]} />
</InternalContainer>
</Section>
<Section id="prod-jardineria" className="prod-jardineria">
<InternalContainer className="prod-jardineria-ic" backgroundLayer={[<Background className="prod-jardineria-bg" />]}>
<BoxContainer className="pc3-bn" children={
<InternalContainer className="pc3-bn-ic" backgroundLayer={[<Background className="pc3-bn-bg" />]}>
<BoxContainer className="pc3-bl" children={
<InternalContainer className="pc3-bl-ic">
<WRichText className="pc3-e" richText={{ html: "<p>Jardinería</p>", id: "dataItem-pc3-e", type: "Builder.RichText" }} />
<WRichText className="pc3-t" richText={{ html: "<h3>Tu parque al día</h3>", id: "dataItem-pc3-t", type: "Builder.RichText" }} />
<WRichText className="pc3-s" richText={{ html: "<p>Motosierras, desmalezadoras y equipos para el parque.</p>", id: "dataItem-pc3-s", type: "Builder.RichText" }} />
</InternalContainer>
} />
<Button className="pc3-all" label="Ver jardinería" link={{ target: "_self", href: "/category/jardineria" }} />
<BoxContainer className="pc3-bp" children={
<InternalContainer className="pc3-bp-ic" backgroundLayer={[<Background className="pc3-bp-bg" />]}>
<Image id="pc3-bimg" className="pc3-bimg" displayMode={"fit"} image={{ name: "d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_9e391d5bf3514783b0ea98b75b775dfc~mv2.jpg", width: 1200, height: 1200, alt: "Motosierra FEMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<Slideshow id="pc3-ss" className="pc3-ss" autoplay={true} loop={true} autoplayDelay={4} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[
{ name: 'Productos 1', content: (
<InternalContainer id="pc3s1-sl-ic" className="pc3s1-sl-ic" backgroundLayer={[<Background id="pc3s1-sl-bg" className="pc3s1-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="1acf281b-8037-4e4f-be8c-b34e83d3481d" productsPerPage={5}>
<Repeater id="pc3s1-rep" className="pc3s1-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc3s1-it" className="pc3s1-it" backgroundLayer={[<Background id="pc3s1-itbg" className="pc3s1-itbg" />]}>
<Image id="pc3s1-img" className="pc3s1-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc3s1-nm" className="pc3s1-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc3s1-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc3s1-pr" className="pc3s1-pr" />
<Button id="pc3s1-bt" className="pc3s1-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc3s1-em" className="pc3s1-em" backgroundLayer={[<Background id="pc3s1-embg" className="pc3s1-embg" />]}>
<WRichText id="pc3s1-emt" className="pc3s1-emt" richText={{ id: 'dataItem-pc3s1-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) },
{ name: 'Productos 2', content: (
<InternalContainer id="pc3s2-sl-ic" className="pc3s2-sl-ic" backgroundLayer={[<Background id="pc3s2-sl-bg" className="pc3s2-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="528a1b3d-1bd8-4090-a86b-aa83ac56fd02" productsPerPage={5}>
<Repeater id="pc3s2-rep" className="pc3s2-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc3s2-it" className="pc3s2-it" backgroundLayer={[<Background id="pc3s2-itbg" className="pc3s2-itbg" />]}>
<Image id="pc3s2-img" className="pc3s2-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc3s2-nm" className="pc3s2-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc3s2-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc3s2-pr" className="pc3s2-pr" />
<Button id="pc3s2-bt" className="pc3s2-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc3s2-em" className="pc3s2-em" backgroundLayer={[<Background id="pc3s2-embg" className="pc3s2-embg" />]}>
<WRichText id="pc3s2-emt" className="pc3s2-emt" richText={{ id: 'dataItem-pc3s2-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) }
]} />
</InternalContainer>
</Section>
<Section id="prod-electrobombas" className="prod-electrobombas">
<InternalContainer className="prod-electrobombas-ic" backgroundLayer={[<Background className="prod-electrobombas-bg" />]}>
<BoxContainer className="pc4-bn" children={
<InternalContainer className="pc4-bn-ic" backgroundLayer={[<Background className="pc4-bn-bg" />]}>
<BoxContainer className="pc4-bl" children={
<InternalContainer className="pc4-bl-ic">
<WRichText className="pc4-e" richText={{ html: "<p>Electrobombas</p>", id: "dataItem-pc4-e", type: "Builder.RichText" }} />
<WRichText className="pc4-t" richText={{ html: "<h3>Agua cuando la necesitás</h3>", id: "dataItem-pc4-t", type: "Builder.RichText" }} />
<WRichText className="pc4-s" richText={{ html: "<p>Bombas de agua sumergibles, periféricas y centrífugas.</p>", id: "dataItem-pc4-s", type: "Builder.RichText" }} />
</InternalContainer>
} />
<Button className="pc4-all" label="Ver electrobombas" link={{ target: "_self", href: "/category/electrobombas" }} />
<BoxContainer className="pc4-bp" children={
<InternalContainer className="pc4-bp-ic" backgroundLayer={[<Background className="pc4-bp-bg" />]}>
<Image id="pc4-bimg" className="pc4-bimg" displayMode={"fit"} image={{ name: "d93d2d_a439e407037845c5afb85e907d1d2294~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_a439e407037845c5afb85e907d1d2294~mv2.jpg", width: 1200, height: 1200, alt: "Electrobomba sumergible", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<Slideshow id="pc4-ss" className="pc4-ss" autoplay={true} loop={true} autoplayDelay={4} transitionType={"slide"} transitionDirection={"rtl"} transitionDuration={1} pauseOnHover={true} pauseButtonVisibility={"never"} slides={[
{ name: 'Productos 1', content: (
<InternalContainer id="pc4s1-sl-ic" className="pc4s1-sl-ic" backgroundLayer={[<Background id="pc4s1-sl-bg" className="pc4s1-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="9f56a2fa-7f14-4e84-8e8b-5f14c704edf7" productsPerPage={5}>
<Repeater id="pc4s1-rep" className="pc4s1-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc4s1-it" className="pc4s1-it" backgroundLayer={[<Background id="pc4s1-itbg" className="pc4s1-itbg" />]}>
<Image id="pc4s1-img" className="pc4s1-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc4s1-nm" className="pc4s1-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc4s1-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc4s1-pr" className="pc4s1-pr" />
<Button id="pc4s1-bt" className="pc4s1-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc4s1-em" className="pc4s1-em" backgroundLayer={[<Background id="pc4s1-embg" className="pc4s1-embg" />]}>
<WRichText id="pc4s1-emt" className="pc4s1-emt" richText={{ id: 'dataItem-pc4s1-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) },
{ name: 'Productos 2', content: (
<InternalContainer id="pc4s2-sl-ic" className="pc4s2-sl-ic" backgroundLayer={[<Background id="pc4s2-sl-bg" className="pc4s2-sl-bg" />]}>
<CategoryByIdContextProvider categoryId="652d90b2-dda6-4249-8e15-74139690e51a" productsPerPage={5}>
<Repeater id="pc4s2-rep" className="pc4s2-rep" items={ctx('productItems', { from: useProductListContext })} renderItem={item => (
<ProductItemContextProvider productItem={item}>
<InternalContainer id="pc4s2-it" className="pc4s2-it" backgroundLayer={[<Background id="pc4s2-itbg" className="pc4s2-itbg" />]}>
<Image id="pc4s2-img" className="pc4s2-img" displayMode={'fit'} image={ctx('mainMedia', { from: useProductContext, placeholder: { name: 'Producto', uri: 'ebd955_c345bee0236449f7b7099b641aa74049~mv2.png', width: 460, height: 460, alt: '' } })} link={ctx('link', { from: useProductContext })} />
<WRichText id="pc4s2-nm" className="pc4s2-nm" richText={fn(textToRichText, ctx('name', { from: useProductContext }), textEnum('p'), { placeholder: { id: 'dataItem-pc4s2-nm', type: 'Builder.RichText', html: '<p>Producto</p>' } })} />
<ProductPrice id="pc4s2-pr" className="pc4s2-pr" />
<Button id="pc4s2-bt" className="pc4s2-bt" label={'Ver producto'} link={ctx('link', { from: useProductContext })} />
</InternalContainer>
</ProductItemContextProvider>
)} emptyStateContent={
<InternalContainer id="pc4s2-em" className="pc4s2-em" backgroundLayer={[<Background id="pc4s2-embg" className="pc4s2-embg" />]}>
<WRichText id="pc4s2-emt" className="pc4s2-emt" richText={{ id: 'dataItem-pc4s2-emt', type: 'Builder.RichText', html: '<p>Estamos cargando los productos de esta categoría.</p>' }} />
</InternalContainer>
} />
</CategoryByIdContextProvider>
</InternalContainer>
) }
]} />
</InternalContainer>
</Section>
<Section id="servicios" className="servicios">
<InternalContainer className="servicios-ic" backgroundLayer={[<Background className="servicios-bg" />]}>
<BoxContainer className="stg" children={
<InternalContainer className="stg-ic">
<BoxContainer className="st-left" children={
<InternalContainer className="st-left-ic">
<WRichText className="st-e" richText={{ html: "<p>Servicio técnico oficial FEMA y GAMMA</p>", id: "dataItem-st-e", type: "Builder.RichText" }} />
<WRichText className="st-t" richText={{ html: "<h2>Reparamos y mantenemos<br><span style=\"color:#FF8C00\">tus equipos FEMA</span></h2>", id: "dataItem-st-t", type: "Builder.RichText" }} />
<WRichText className="st-x" richText={{ html: "<p>Más de 20 años de experiencia. Primero diagnóstico y presupuesto, y reparamos solo con tu aprobación. Recibimos equipos de todo el país. Trabajamos con:</p>", id: "dataItem-st-x", type: "Builder.RichText" }} />
<WRichText className="st-l" richText={{ html: "<ul><li><p>Compresores</p></li><li><p>Hormigoneras, compactadoras y generadores</p></li><li><p>Equipos de construcción e industriales</p></li><li><p>Motores nafta, diésel y de combustión</p></li></ul>", id: "dataItem-st-l", type: "Builder.RichText" }} />
<Button className="st-b" label="Ver servicio técnico" link={{ target: "_self", href: "/serviciotecnico" }} />
</InternalContainer>
} />
<BoxContainer className="st-steps" children={
<InternalContainer className="st-steps-ic">
<BoxContainer className="sp1" children={
<InternalContainer className="sp1-ic" backgroundLayer={[<Background className="sp1-bg" />]}>
<WRichText className="sp1-n" richText={{ html: "<p>01</p>", id: "dataItem-sp1-n", type: "Builder.RichText" }} />
<WRichText className="sp1-t" richText={{ html: "<p><strong>Contanos el problema</strong></p>", id: "dataItem-sp1-t", type: "Builder.RichText" }} />
<WRichText className="sp1-x" richText={{ html: "<p>Escribinos por WhatsApp o email con los datos del equipo y la falla.</p>", id: "dataItem-sp1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sp2" children={
<InternalContainer className="sp2-ic" backgroundLayer={[<Background className="sp2-bg" />]}>
<WRichText className="sp2-n" richText={{ html: "<p>02</p>", id: "dataItem-sp2-n", type: "Builder.RichText" }} />
<WRichText className="sp2-t" richText={{ html: "<p><strong>Traé o enviá el equipo</strong></p>", id: "dataItem-sp2-t", type: "Builder.RichText" }} />
<WRichText className="sp2-x" richText={{ html: "<p>Recibimos equipos de todo el país.</p>", id: "dataItem-sp2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sp3" children={
<InternalContainer className="sp3-ic" backgroundLayer={[<Background className="sp3-bg" />]}>
<WRichText className="sp3-n" richText={{ html: "<p>03</p>", id: "dataItem-sp3-n", type: "Builder.RichText" }} />
<WRichText className="sp3-t" richText={{ html: "<p><strong>Diagnóstico y presupuesto</strong></p>", id: "dataItem-sp3-t", type: "Builder.RichText" }} />
<WRichText className="sp3-x" richText={{ html: "<p>Revisamos el equipo y te pasamos el presupuesto.</p>", id: "dataItem-sp3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="sp4" children={
<InternalContainer className="sp4-ic" backgroundLayer={[<Background className="sp4-bg" />]}>
<WRichText className="sp4-n" richText={{ html: "<p>04</p>", id: "dataItem-sp4-n", type: "Builder.RichText" }} />
<WRichText className="sp4-t" richText={{ html: "<p><strong>Retirá tu equipo</strong></p>", id: "dataItem-sp4-t", type: "Builder.RichText" }} />
<WRichText className="sp4-x" richText={{ html: "<p>Con tu aprobación lo reparamos y te avisamos cuando está listo.</p>", id: "dataItem-sp4-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="banner" className="banner">
<InternalContainer className="banner-ic" backgroundLayer={[<Background className="banner-bg" />]}>
<BoxContainer className="bn" children={
<InternalContainer className="bn-ic" backgroundLayer={[<Background className="bn-bg" />]}>
<BoxContainer className="bn-l" children={
<InternalContainer className="bn-l-ic">
<WRichText className="bn-e" richText={{ html: "<p>Trabajo pesado</p>", id: "dataItem-bn-e", type: "Builder.RichText" }} />
<WRichText className="bn-t" richText={{ html: "<h2>Equipos FEMA para<br><span style=\"color:#FF8C00\">tu obra y tu campo</span></h2>", id: "dataItem-bn-t", type: "Builder.RichText" }} />
<WRichText className="bn-x" richText={{ html: "<p>Hormigoneras, generadores, motobombas y más. Te decimos cuál conviene para tu trabajo.</p>", id: "dataItem-bn-x", type: "Builder.RichText" }} />
<Button className="bn-b" label="Pedir presupuesto" link={{ type: "ExternalLink", id: "dataItem-bn-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20pedir%20un%20presupuesto.", target: "_blank" }} />
</InternalContainer>
} />
<BoxContainer className="bn-p" children={
<InternalContainer className="bn-p-ic" backgroundLayer={[<Background className="bn-p-bg" />]}>
<Image id="bn-img" className="bn-img" displayMode={"fit"} image={{ name: "d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", width: 1200, height: 1200, alt: "Hormigonera FEMA 400 litros", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="beneficios" className="beneficios">
<InternalContainer className="beneficios-ic" backgroundLayer={[<Background className="beneficios-bg" />]}>
<BoxContainer className="beg" children={
<InternalContainer className="beg-ic">
<BoxContainer className="be1" children={
<InternalContainer className="be1-ic" backgroundLayer={[<Background className="be1-bg" />]}>
<WRichText className="be1-n" richText={{ html: "<p>01</p>", id: "dataItem-be1-n", type: "Builder.RichText" }} />
<WRichText className="be1-t" richText={{ html: "<p><strong>Asesoramiento real</strong></p>", id: "dataItem-be1-t", type: "Builder.RichText" }} />
<WRichText className="be1-x" richText={{ html: "<p>Te ayudamos a elegir el equipo justo.</p>", id: "dataItem-be1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="be2" children={
<InternalContainer className="be2-ic" backgroundLayer={[<Background className="be2-bg" />]}>
<WRichText className="be2-n" richText={{ html: "<p>02</p>", id: "dataItem-be2-n", type: "Builder.RichText" }} />
<WRichText className="be2-t" richText={{ html: "<p><strong>Servicio técnico</strong></p>", id: "dataItem-be2-t", type: "Builder.RichText" }} />
<WRichText className="be2-x" richText={{ html: "<p>Reparación y mantenimiento FEMA.</p>", id: "dataItem-be2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="be3" children={
<InternalContainer className="be3-ic" backgroundLayer={[<Background className="be3-bg" />]}>
<WRichText className="be3-n" richText={{ html: "<p>03</p>", id: "dataItem-be3-n", type: "Builder.RichText" }} />
<WRichText className="be3-t" richText={{ html: "<p><strong>Repuestos</strong></p>", id: "dataItem-be3-t", type: "Builder.RichText" }} />
<WRichText className="be3-x" richText={{ html: "<p>Para mantener tus máquinas en marcha.</p>", id: "dataItem-be3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="be4" children={
<InternalContainer className="be4-ic" backgroundLayer={[<Background className="be4-bg" />]}>
<WRichText className="be4-n" richText={{ html: "<p>04</p>", id: "dataItem-be4-n", type: "Builder.RichText" }} />
<WRichText className="be4-t" richText={{ html: "<p><strong>Atención por WhatsApp</strong></p>", id: "dataItem-be4-t", type: "Builder.RichText" }} />
<WRichText className="be4-x" richText={{ html: "<p>Respuestas rápidas y directas.</p>", id: "dataItem-be4-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="noticias" className="noticias">
<InternalContainer className="noticias-ic" backgroundLayer={[<Background className="noticias-bg" />]}>
<WRichText className="nwh-tt" richText={{ html: "<h3>Consejos y novedades</h3>", id: "dataItem-nwh-tt", type: "Builder.RichText" }} />
<BoxContainer className="nwg" children={
<InternalContainer className="nwg-ic">
<BoxContainer className="nw1" children={
<InternalContainer className="nw1-ic" backgroundLayer={[<Background className="nw1-bg" />]}>
<WRichText className="nw1-t" richText={{ html: "<h6>Cómo elegir un generador</h6>", id: "dataItem-nw1-t", type: "Builder.RichText" }} />
<WRichText className="nw1-x" richText={{ html: "<p>Potencia, combustible y arranque: qué mirar según el uso que le vas a dar.</p>", id: "dataItem-nw1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="nw2" children={
<InternalContainer className="nw2-ic" backgroundLayer={[<Background className="nw2-bg" />]}>
<WRichText className="nw2-t" richText={{ html: "<h6>Mantenimiento del compresor</h6>", id: "dataItem-nw2-t", type: "Builder.RichText" }} />
<WRichText className="nw2-x" richText={{ html: "<p>Purgar el tanque y revisar el aceite alarga la vida útil del equipo.</p>", id: "dataItem-nw2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="nw3" children={
<InternalContainer className="nw3-ic" backgroundLayer={[<Background className="nw3-bg" />]}>
<WRichText className="nw3-t" richText={{ html: "<h6>¿Qué hidrolavadora necesito?</h6>", id: "dataItem-nw3-t", type: "Builder.RichText" }} />
<WRichText className="nw3-x" richText={{ html: "<p>Presión y caudal: cómo elegir entre uso hogareño, profesional o industrial.</p>", id: "dataItem-nw3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="contacto" className="contacto">
<InternalContainer className="contacto-ic" backgroundLayer={[<Background className="contacto-bg" />]}>
<BoxContainer className="ctb" children={
<InternalContainer className="ctb-ic" backgroundLayer={[<Background className="ctb-bg" />]}>
<WRichText className="ct-t" richText={{ html: "<h4>¿Necesitás un presupuesto?</h4>", id: "dataItem-ct-t", type: "Builder.RichText" }} />
<WRichText className="ct-x" richText={{ html: "<p>Contanos qué equipo buscás y te respondemos con precio y disponibilidad. WhatsApp +54 9 351 547-8486 · nalbandianalexis@gmail.com</p>", id: "dataItem-ct-x", type: "Builder.RichText" }} />
<Button className="ct-b" label="Escribinos por WhatsApp" link={{ type: "ExternalLink", id: "dataItem-ct-b", url: "https://wa.me/5493515478486?text=Hola%21%20Quiero%20pedir%20un%20presupuesto.", target: "_blank" }} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
