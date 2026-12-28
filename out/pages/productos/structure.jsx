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
        id="pprod"
        className="pprod"
        data={{
            type: 'Page',
            id: 'pprod',
            title: "Productos",
            hideTitle: true,
            icon: '',
            descriptionSEO: "Equipos, herramientas y repuestos FEMA por categoría: construcción, compresores, jardinería, generadores, bombas y más.",
            metaKeywordsSEO: '',
            pageTitleSEO: "Productos por categoría | Alexis Nalbandian",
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
<Section id="pp1" className="pp1">
<InternalContainer className="pp1-ic" backgroundLayer={[<Background className="pp1-bg" />]}>
<BoxContainer className="pph" children={
<InternalContainer className="pph-ic" backgroundLayer={[<Background className="pph-bg" />]}>
<BoxContainer className="pph-l" children={
<InternalContainer className="pph-l-ic">
<WRichText className="pph-e" richText={{ html: "<p>Catálogo</p>", id: "dataItem-pph-e", type: "Builder.RichText" }} />
<WRichText className="pph-t" richText={{ html: "<h1>Productos por <span style=\"color:#FF8C00\">categoría</span></h1>", id: "dataItem-pph-t", type: "Builder.RichText" }} />
<WRichText className="pph-x" richText={{ html: "<p>Elegí una categoría para ver todos sus productos y sus subcategorías.</p>", id: "dataItem-pph-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<Button className="pph-all" label="Ver todos los productos" link={{ target: "_self", href: "/category/all-products" }} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="pp2" className="pp2">
<InternalContainer className="pp2-ic" backgroundLayer={[<Background className="pp2-bg" />]}>
<BoxContainer className="ppg" children={
<InternalContainer className="ppg-ic">
<BoxContainer className="pc01" children={
<InternalContainer className="pc01-ic" backgroundLayer={[<Background className="pc01-bg" />]}>
<Image id="pc01-img" className="pc01-img" displayMode={"fit"} image={{ name: "7a9638_a840913016044974b72ae61fc4baf1b4~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_a840913016044974b72ae61fc4baf1b4~mv2.jpg", width: 1200, height: 1200, alt: "Construcción", type: "Builder.Image" }} link={{ target: "_self", href: "/category/construccion" }} />
<WRichText className="pc01-t" richText={{ html: "<p><strong>Construcción</strong></p>", id: "dataItem-pc01-t", type: "Builder.RichText" }} />
<Button className="pc01-b" label="Ver productos" link={{ target: "_self", href: "/category/construccion" }} />
</InternalContainer>
} />
<BoxContainer className="pc02" children={
<InternalContainer className="pc02-ic" backgroundLayer={[<Background className="pc02-bg" />]}>
<Image id="pc02-img" className="pc02-img" displayMode={"fit"} image={{ name: "7a9638_2cfc72e057734e348f08a0c0e78e5cb8~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_2cfc72e057734e348f08a0c0e78e5cb8~mv2.jpg", width: 1200, height: 1200, alt: "Compresores", type: "Builder.Image" }} link={{ target: "_self", href: "/category/compresores" }} />
<WRichText className="pc02-t" richText={{ html: "<p><strong>Compresores</strong></p>", id: "dataItem-pc02-t", type: "Builder.RichText" }} />
<Button className="pc02-b" label="Ver productos" link={{ target: "_self", href: "/category/compresores" }} />
</InternalContainer>
} />
<BoxContainer className="pc03" children={
<InternalContainer className="pc03-ic" backgroundLayer={[<Background className="pc03-bg" />]}>
<Image id="pc03-img" className="pc03-img" displayMode={"fit"} image={{ name: "7a9638_87909ba2a42a468ea6b19fc9a752869d~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_87909ba2a42a468ea6b19fc9a752869d~mv2.jpg", width: 1200, height: 1200, alt: "Jardinería", type: "Builder.Image" }} link={{ target: "_self", href: "/category/jardineria" }} />
<WRichText className="pc03-t" richText={{ html: "<p><strong>Jardinería</strong></p>", id: "dataItem-pc03-t", type: "Builder.RichText" }} />
<Button className="pc03-b" label="Ver productos" link={{ target: "_self", href: "/category/jardineria" }} />
</InternalContainer>
} />
<BoxContainer className="pc04" children={
<InternalContainer className="pc04-ic" backgroundLayer={[<Background className="pc04-bg" />]}>
<Image id="pc04-img" className="pc04-img" displayMode={"fit"} image={{ name: "7a9638_9e44ebe0b0c541d89eb9c0b09cccf1d2~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_9e44ebe0b0c541d89eb9c0b09cccf1d2~mv2.jpg", width: 1200, height: 1200, alt: "Generadores", type: "Builder.Image" }} link={{ target: "_self", href: "/category/generadores" }} />
<WRichText className="pc04-t" richText={{ html: "<p><strong>Generadores</strong></p>", id: "dataItem-pc04-t", type: "Builder.RichText" }} />
<Button className="pc04-b" label="Ver productos" link={{ target: "_self", href: "/category/generadores" }} />
</InternalContainer>
} />
<BoxContainer className="pc05" children={
<InternalContainer className="pc05-ic" backgroundLayer={[<Background className="pc05-bg" />]}>
<Image id="pc05-img" className="pc05-img" displayMode={"fit"} image={{ name: "7a9638_fac6328fb2dd49a4b6b439377963d0e5~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_fac6328fb2dd49a4b6b439377963d0e5~mv2.jpg", width: 1200, height: 1200, alt: "Motobombas", type: "Builder.Image" }} link={{ target: "_self", href: "/category/motobombas" }} />
<WRichText className="pc05-t" richText={{ html: "<p><strong>Motobombas</strong></p>", id: "dataItem-pc05-t", type: "Builder.RichText" }} />
<Button className="pc05-b" label="Ver productos" link={{ target: "_self", href: "/category/motobombas" }} />
</InternalContainer>
} />
<BoxContainer className="pc06" children={
<InternalContainer className="pc06-ic" backgroundLayer={[<Background className="pc06-bg" />]}>
<Image id="pc06-img" className="pc06-img" displayMode={"fit"} image={{ name: "7a9638_346956203f4d48c3860a4ac5a3f559c8~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_346956203f4d48c3860a4ac5a3f559c8~mv2.jpg", width: 1200, height: 1200, alt: "Electrobombas", type: "Builder.Image" }} link={{ target: "_self", href: "/category/electrobombas" }} />
<WRichText className="pc06-t" richText={{ html: "<p><strong>Electrobombas</strong></p>", id: "dataItem-pc06-t", type: "Builder.RichText" }} />
<Button className="pc06-b" label="Ver productos" link={{ target: "_self", href: "/category/electrobombas" }} />
</InternalContainer>
} />
<BoxContainer className="pc07" children={
<InternalContainer className="pc07-ic" backgroundLayer={[<Background className="pc07-bg" />]}>
<Image id="pc07-img" className="pc07-img" displayMode={"fit"} image={{ name: "7a9638_481b9ca64ec34c55aaec30c3ebe36a48~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_481b9ca64ec34c55aaec30c3ebe36a48~mv2.jpg", width: 1200, height: 1200, alt: "Soldadoras y consumibles", type: "Builder.Image" }} link={{ target: "_self", href: "/category/soldadoras-y-consumibles" }} />
<WRichText className="pc07-t" richText={{ html: "<p><strong>Soldadoras y consumibles</strong></p>", id: "dataItem-pc07-t", type: "Builder.RichText" }} />
<Button className="pc07-b" label="Ver productos" link={{ target: "_self", href: "/category/soldadoras-y-consumibles" }} />
</InternalContainer>
} />
<BoxContainer className="pc08" children={
<InternalContainer className="pc08-ic" backgroundLayer={[<Background className="pc08-bg" />]}>
<Image id="pc08-img" className="pc08-img" displayMode={"fit"} image={{ name: "7a9638_c256d9e19f954f84bb1c19a64c3da510~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_c256d9e19f954f84bb1c19a64c3da510~mv2.jpg", width: 1200, height: 1200, alt: "Hidrolavadoras", type: "Builder.Image" }} link={{ target: "_self", href: "/category/hidrolavadoras" }} />
<WRichText className="pc08-t" richText={{ html: "<p><strong>Hidrolavadoras</strong></p>", id: "dataItem-pc08-t", type: "Builder.RichText" }} />
<Button className="pc08-b" label="Ver productos" link={{ target: "_self", href: "/category/hidrolavadoras" }} />
</InternalContainer>
} />
<BoxContainer className="pc09" children={
<InternalContainer className="pc09-ic" backgroundLayer={[<Background className="pc09-bg" />]}>
<Image id="pc09-img" className="pc09-img" displayMode={"fit"} image={{ name: "7a9638_551f501953994c68a0f6fb36de8ac3eb~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_551f501953994c68a0f6fb36de8ac3eb~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas eléctricas", type: "Builder.Image" }} link={{ target: "_self", href: "/category/herramientas-electricas" }} />
<WRichText className="pc09-t" richText={{ html: "<p><strong>Herramientas eléctricas</strong></p>", id: "dataItem-pc09-t", type: "Builder.RichText" }} />
<Button className="pc09-b" label="Ver productos" link={{ target: "_self", href: "/category/herramientas-electricas" }} />
</InternalContainer>
} />
<BoxContainer className="pc10" children={
<InternalContainer className="pc10-ic" backgroundLayer={[<Background className="pc10-bg" />]}>
<Image id="pc10-img" className="pc10-img" displayMode={"fit"} image={{ name: "7a9638_62711cd7ce884ad6b27b625ac686762a~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_62711cd7ce884ad6b27b625ac686762a~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas manuales", type: "Builder.Image" }} link={{ target: "_self", href: "/category/herramientas-manuales" }} />
<WRichText className="pc10-t" richText={{ html: "<p><strong>Herramientas manuales</strong></p>", id: "dataItem-pc10-t", type: "Builder.RichText" }} />
<Button className="pc10-b" label="Ver productos" link={{ target: "_self", href: "/category/herramientas-manuales" }} />
</InternalContainer>
} />
<BoxContainer className="pc11" children={
<InternalContainer className="pc11-ic" backgroundLayer={[<Background className="pc11-bg" />]}>
<Image id="pc11-img" className="pc11-img" displayMode={"fit"} image={{ name: "d93d2d_8cab032fde2147fca51d0a9f0a0f32ae~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_8cab032fde2147fca51d0a9f0a0f32ae~mv2.jpg", width: 1200, height: 1200, alt: "Herramientas a batería", type: "Builder.Image" }} link={{ target: "_self", href: "/category/herramientas-a-bateria" }} />
<WRichText className="pc11-t" richText={{ html: "<p><strong>Herramientas a batería</strong></p>", id: "dataItem-pc11-t", type: "Builder.RichText" }} />
<Button className="pc11-b" label="Ver productos" link={{ target: "_self", href: "/category/herramientas-a-bateria" }} />
</InternalContainer>
} />
<BoxContainer className="pc12" children={
<InternalContainer className="pc12-ic" backgroundLayer={[<Background className="pc12-bg" />]}>
<Image id="pc12-img" className="pc12-img" displayMode={"fit"} image={{ name: "7a9638_63effc720b9d4283b5d1ecfd59347980~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_63effc720b9d4283b5d1ecfd59347980~mv2.jpg", width: 1200, height: 1200, alt: "Abrasivos", type: "Builder.Image" }} link={{ target: "_self", href: "/category/abrasivos" }} />
<WRichText className="pc12-t" richText={{ html: "<p><strong>Abrasivos</strong></p>", id: "dataItem-pc12-t", type: "Builder.RichText" }} />
<Button className="pc12-b" label="Ver productos" link={{ target: "_self", href: "/category/abrasivos" }} />
</InternalContainer>
} />
<BoxContainer className="pc13" children={
<InternalContainer className="pc13-ic" backgroundLayer={[<Background className="pc13-bg" />]}>
<Image id="pc13-img" className="pc13-img" displayMode={"fit"} image={{ name: "7a9638_15a45422f02a4aeab34bcea63f3f7837~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_15a45422f02a4aeab34bcea63f3f7837~mv2.jpg", width: 1200, height: 1200, alt: "Motores", type: "Builder.Image" }} link={{ target: "_self", href: "/category/motores" }} />
<WRichText className="pc13-t" richText={{ html: "<p><strong>Motores</strong></p>", id: "dataItem-pc13-t", type: "Builder.RichText" }} />
<Button className="pc13-b" label="Ver productos" link={{ target: "_self", href: "/category/motores" }} />
</InternalContainer>
} />
<BoxContainer className="pc14" children={
<InternalContainer className="pc14-ic" backgroundLayer={[<Background className="pc14-bg" />]}>
<Image id="pc14-img" className="pc14-img" displayMode={"fit"} image={{ name: "7a9638_c1416eef1af741b5ba266aae58a89001~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_c1416eef1af741b5ba266aae58a89001~mv2.jpg", width: 1200, height: 1200, alt: "Movimiento de carga", type: "Builder.Image" }} link={{ target: "_self", href: "/category/movimiento-de-carga" }} />
<WRichText className="pc14-t" richText={{ html: "<p><strong>Movimiento de carga</strong></p>", id: "dataItem-pc14-t", type: "Builder.RichText" }} />
<Button className="pc14-b" label="Ver productos" link={{ target: "_self", href: "/category/movimiento-de-carga" }} />
</InternalContainer>
} />
<BoxContainer className="pc15" children={
<InternalContainer className="pc15-ic" backgroundLayer={[<Background className="pc15-bg" />]}>
<Image id="pc15-img" className="pc15-img" displayMode={"fit"} image={{ name: "7a9638_2c317a52ec934fe79b9e7c0c0b41f125~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_2c317a52ec934fe79b9e7c0c0b41f125~mv2.jpg", width: 1200, height: 1200, alt: "Aparejos", type: "Builder.Image" }} link={{ target: "_self", href: "/category/aparejos" }} />
<WRichText className="pc15-t" richText={{ html: "<p><strong>Aparejos</strong></p>", id: "dataItem-pc15-t", type: "Builder.RichText" }} />
<Button className="pc15-b" label="Ver productos" link={{ target: "_self", href: "/category/aparejos" }} />
</InternalContainer>
} />
<BoxContainer className="pc16" children={
<InternalContainer className="pc16-ic" backgroundLayer={[<Background className="pc16-bg" />]}>
<Image id="pc16-img" className="pc16-img" displayMode={"fit"} image={{ name: "7a9638_57f72203e63a455db6d510b23d7dea44~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_57f72203e63a455db6d510b23d7dea44~mv2.jpg", width: 1200, height: 1200, alt: "Automotriz", type: "Builder.Image" }} link={{ target: "_self", href: "/category/automotriz" }} />
<WRichText className="pc16-t" richText={{ html: "<p><strong>Automotriz</strong></p>", id: "dataItem-pc16-t", type: "Builder.RichText" }} />
<Button className="pc16-b" label="Ver productos" link={{ target: "_self", href: "/category/automotriz" }} />
</InternalContainer>
} />
<BoxContainer className="pc17" children={
<InternalContainer className="pc17-ic" backgroundLayer={[<Background className="pc17-bg" />]}>
<Image id="pc17-img" className="pc17-img" displayMode={"fit"} image={{ name: "7a9638_a3e44ebe01144d17bfe9c56bbad240f2~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_a3e44ebe01144d17bfe9c56bbad240f2~mv2.jpg", width: 1200, height: 1200, alt: "Escaleras", type: "Builder.Image" }} link={{ target: "_self", href: "/category/escaleras" }} />
<WRichText className="pc17-t" richText={{ html: "<p><strong>Escaleras</strong></p>", id: "dataItem-pc17-t", type: "Builder.RichText" }} />
<Button className="pc17-b" label="Ver productos" link={{ target: "_self", href: "/category/escaleras" }} />
</InternalContainer>
} />
<BoxContainer className="pc18" children={
<InternalContainer className="pc18-ic" backgroundLayer={[<Background className="pc18-bg" />]}>
<Image id="pc18-img" className="pc18-img" displayMode={"fit"} image={{ name: "7a9638_9f480dc0286e40eda6f0f1153ee2dadd~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_9f480dc0286e40eda6f0f1153ee2dadd~mv2.jpg", width: 1200, height: 1200, alt: "Aspiradoras", type: "Builder.Image" }} link={{ target: "_self", href: "/category/aspiradoras" }} />
<WRichText className="pc18-t" richText={{ html: "<p><strong>Aspiradoras</strong></p>", id: "dataItem-pc18-t", type: "Builder.RichText" }} />
<Button className="pc18-b" label="Ver productos" link={{ target: "_self", href: "/category/aspiradoras" }} />
</InternalContainer>
} />
<BoxContainer className="pc19" children={
<InternalContainer className="pc19-ic" backgroundLayer={[<Background className="pc19-bg" />]}>
<Image id="pc19-img" className="pc19-img" displayMode={"fit"} image={{ name: "7a9638_1e40c204e5cd46dfb205055131d0011d~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_1e40c204e5cd46dfb205055131d0011d~mv2.jpg", width: 1200, height: 1200, alt: "Energía renovable", type: "Builder.Image" }} link={{ target: "_self", href: "/category/energía-renovable" }} />
<WRichText className="pc19-t" richText={{ html: "<p><strong>Energía renovable</strong></p>", id: "dataItem-pc19-t", type: "Builder.RichText" }} />
<Button className="pc19-b" label="Ver productos" link={{ target: "_self", href: "/category/energía-renovable" }} />
</InternalContainer>
} />
<BoxContainer className="pc20" children={
<InternalContainer className="pc20-ic" backgroundLayer={[<Background className="pc20-bg" />]}>
<Image id="pc20-img" className="pc20-img" displayMode={"fit"} image={{ name: "7a9638_75038f6ce4204369835e314b4ea210b4~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_75038f6ce4204369835e314b4ea210b4~mv2.jpg", width: 1200, height: 1200, alt: "Equipos para combustible", type: "Builder.Image" }} link={{ target: "_self", href: "/category/equipos-y-accesorios-para-combustible" }} />
<WRichText className="pc20-t" richText={{ html: "<p><strong>Equipos para combustible</strong></p>", id: "dataItem-pc20-t", type: "Builder.RichText" }} />
<Button className="pc20-b" label="Ver productos" link={{ target: "_self", href: "/category/equipos-y-accesorios-para-combustible" }} />
</InternalContainer>
} />
<BoxContainer className="pc21" children={
<InternalContainer className="pc21-ic" backgroundLayer={[<Background className="pc21-bg" />]}>
<Image id="pc21-img" className="pc21-img" displayMode={"fit"} image={{ name: "7a9638_3483a81ee9b94dc3a3d98af965594b87~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_3483a81ee9b94dc3a3d98af965594b87~mv2.jpg", width: 1200, height: 1200, alt: "Climatización", type: "Builder.Image" }} link={{ target: "_self", href: "/category/climatizacion" }} />
<WRichText className="pc21-t" richText={{ html: "<p><strong>Climatización</strong></p>", id: "dataItem-pc21-t", type: "Builder.RichText" }} />
<Button className="pc21-b" label="Ver productos" link={{ target: "_self", href: "/category/climatizacion" }} />
</InternalContainer>
} />
<BoxContainer className="pc22" children={
<InternalContainer className="pc22-ic" backgroundLayer={[<Background className="pc22-bg" />]}>
<Image id="pc22-img" className="pc22-img" displayMode={"fit"} image={{ name: "7a9638_8345a96515ef4b2eaa22826a42b6962a~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_8345a96515ef4b2eaa22826a42b6962a~mv2.jpg", width: 1200, height: 1200, alt: "Sensitivas y amoladoras de banco", type: "Builder.Image" }} link={{ target: "_self", href: "/category/sensitiva-y-amoladoras-de-banco" }} />
<WRichText className="pc22-t" richText={{ html: "<p><strong>Sensitivas y amoladoras de banco</strong></p>", id: "dataItem-pc22-t", type: "Builder.RichText" }} />
<Button className="pc22-b" label="Ver productos" link={{ target: "_self", href: "/category/sensitiva-y-amoladoras-de-banco" }} />
</InternalContainer>
} />
<BoxContainer className="pc23" children={
<InternalContainer className="pc23-ic" backgroundLayer={[<Background className="pc23-bg" />]}>
<Image id="pc23-img" className="pc23-img" displayMode={"fit"} image={{ name: "7a9638_72bf9509dcbb44e09653671b80258b24~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_72bf9509dcbb44e09653671b80258b24~mv2.jpg", width: 1200, height: 1200, alt: "Taladros de banco", type: "Builder.Image" }} link={{ target: "_self", href: "/category/taladros-de-banco" }} />
<WRichText className="pc23-t" richText={{ html: "<p><strong>Taladros de banco</strong></p>", id: "dataItem-pc23-t", type: "Builder.RichText" }} />
<Button className="pc23-b" label="Ver productos" link={{ target: "_self", href: "/category/taladros-de-banco" }} />
</InternalContainer>
} />
<BoxContainer className="pc24" children={
<InternalContainer className="pc24-ic" backgroundLayer={[<Background className="pc24-bg" />]}>
<Image id="pc24-img" className="pc24-img" displayMode={"fit"} image={{ name: "7a9638_465392135a74426c8c01a14a55a2ccab~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_465392135a74426c8c01a14a55a2ccab~mv2.jpg", width: 1200, height: 1200, alt: "Tornos", type: "Builder.Image" }} link={{ target: "_self", href: "/category/tornos" }} />
<WRichText className="pc24-t" richText={{ html: "<p><strong>Tornos</strong></p>", id: "dataItem-pc24-t", type: "Builder.RichText" }} />
<Button className="pc24-b" label="Ver productos" link={{ target: "_self", href: "/category/tornos" }} />
</InternalContainer>
} />
<BoxContainer className="pc25" children={
<InternalContainer className="pc25-ic" backgroundLayer={[<Background className="pc25-bg" />]}>
<Image id="pc25-img" className="pc25-img" displayMode={"fit"} image={{ name: "7a9638_fc618252f2bf45fe8670dcc5b7687de8~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_fc618252f2bf45fe8670dcc5b7687de8~mv2.jpg", width: 1200, height: 1200, alt: "Cajas de herramientas", type: "Builder.Image" }} link={{ target: "_self", href: "/category/cajas-de-herramientas" }} />
<WRichText className="pc25-t" richText={{ html: "<p><strong>Cajas de herramientas</strong></p>", id: "dataItem-pc25-t", type: "Builder.RichText" }} />
<Button className="pc25-b" label="Ver productos" link={{ target: "_self", href: "/category/cajas-de-herramientas" }} />
</InternalContainer>
} />
<BoxContainer className="pc26" children={
<InternalContainer className="pc26-ic" backgroundLayer={[<Background className="pc26-bg" />]}>
<Image id="pc26-img" className="pc26-img" displayMode={"fit"} image={{ name: "7a9638_7f2c23d1b41d43b8bf956677bf052709~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_7f2c23d1b41d43b8bf956677bf052709~mv2.jpg", width: 1200, height: 1200, alt: "Bosch", type: "Builder.Image" }} link={{ target: "_self", href: "/category/bosch" }} />
<WRichText className="pc26-t" richText={{ html: "<p><strong>Bosch</strong></p>", id: "dataItem-pc26-t", type: "Builder.RichText" }} />
<Button className="pc26-b" label="Ver productos" link={{ target: "_self", href: "/category/bosch" }} />
</InternalContainer>
} />
<BoxContainer className="pc27" children={
<InternalContainer className="pc27-ic" backgroundLayer={[<Background className="pc27-bg" />]}>
<Image id="pc27-img" className="pc27-img" displayMode={"fit"} image={{ name: "7a9638_ddeca7fc63ad483a93429ba4f5ef4b5c~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_ddeca7fc63ad483a93429ba4f5ef4b5c~mv2.jpg", width: 1200, height: 1200, alt: "Adhesivos Tekbond", type: "Builder.Image" }} link={{ target: "_self", href: "/category/adhesivos-tekbond" }} />
<WRichText className="pc27-t" richText={{ html: "<p><strong>Adhesivos Tekbond</strong></p>", id: "dataItem-pc27-t", type: "Builder.RichText" }} />
<Button className="pc27-b" label="Ver productos" link={{ target: "_self", href: "/category/adhesivos-tekbond" }} />
</InternalContainer>
} />
<BoxContainer className="pc28" children={
<InternalContainer className="pc28-ic" backgroundLayer={[<Background className="pc28-bg" />]}>
<Image id="pc28-img" className="pc28-img" displayMode={"fit"} image={{ name: "7a9638_c3709803ee4548028294432aabbd9574~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_c3709803ee4548028294432aabbd9574~mv2.jpg", width: 1200, height: 1200, alt: "Pinturas Tekbond", type: "Builder.Image" }} link={{ target: "_self", href: "/category/pinturas-tek-bond" }} />
<WRichText className="pc28-t" richText={{ html: "<p><strong>Pinturas Tekbond</strong></p>", id: "dataItem-pc28-t", type: "Builder.RichText" }} />
<Button className="pc28-b" label="Ver productos" link={{ target: "_self", href: "/category/pinturas-tek-bond" }} />
</InternalContainer>
} />
<BoxContainer className="pc29" children={
<InternalContainer className="pc29-ic" backgroundLayer={[<Background className="pc29-bg" />]}>
<Image id="pc29-img" className="pc29-img" displayMode={"fit"} image={{ name: "7a9638_8b8117e61db04a48a46113b29dd83043~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_8b8117e61db04a48a46113b29dd83043~mv2.jpg", width: 1200, height: 1200, alt: "Candados", type: "Builder.Image" }} link={{ target: "_self", href: "/category/candados" }} />
<WRichText className="pc29-t" richText={{ html: "<p><strong>Candados</strong></p>", id: "dataItem-pc29-t", type: "Builder.RichText" }} />
<Button className="pc29-b" label="Ver productos" link={{ target: "_self", href: "/category/candados" }} />
</InternalContainer>
} />
<BoxContainer className="pc30" children={
<InternalContainer className="pc30-ic" backgroundLayer={[<Background className="pc30-bg" />]}>
<Image id="pc30-img" className="pc30-img" displayMode={"fit"} image={{ name: "7a9638_2a69525b333e4e83ab5eb98264c81af3~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_2a69525b333e4e83ab5eb98264c81af3~mv2.jpg", width: 1200, height: 1200, alt: "Seguridad", type: "Builder.Image" }} link={{ target: "_self", href: "/category/seguridad" }} />
<WRichText className="pc30-t" richText={{ html: "<p><strong>Seguridad</strong></p>", id: "dataItem-pc30-t", type: "Builder.RichText" }} />
<Button className="pc30-b" label="Ver productos" link={{ target: "_self", href: "/category/seguridad" }} />
</InternalContainer>
} />
<BoxContainer className="pc31" children={
<InternalContainer className="pc31-ic" backgroundLayer={[<Background className="pc31-bg" />]}>
<Image id="pc31-img" className="pc31-img" displayMode={"fit"} image={{ name: "7a9638_473d825052f44b3ab64a83662963abb6~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_473d825052f44b3ab64a83662963abb6~mv2.jpg", width: 1200, height: 1200, alt: "Limpieza", type: "Builder.Image" }} link={{ target: "_self", href: "/category/limpieza" }} />
<WRichText className="pc31-t" richText={{ html: "<p><strong>Limpieza</strong></p>", id: "dataItem-pc31-t", type: "Builder.RichText" }} />
<Button className="pc31-b" label="Ver productos" link={{ target: "_self", href: "/category/limpieza" }} />
</InternalContainer>
} />
<BoxContainer className="pc32" children={
<InternalContainer className="pc32-ic" backgroundLayer={[<Background className="pc32-bg" />]}>
<Image id="pc32-img" className="pc32-img" displayMode={"fit"} image={{ name: "7a9638_bb009d359e2a48688612167a1e64e475~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_bb009d359e2a48688612167a1e64e475~mv2.jpg", width: 1200, height: 1200, alt: "Aire libre", type: "Builder.Image" }} link={{ target: "_self", href: "/category/aire-libre" }} />
<WRichText className="pc32-t" richText={{ html: "<p><strong>Aire libre</strong></p>", id: "dataItem-pc32-t", type: "Builder.RichText" }} />
<Button className="pc32-b" label="Ver productos" link={{ target: "_self", href: "/category/aire-libre" }} />
</InternalContainer>
} />
<BoxContainer className="pc33" children={
<InternalContainer className="pc33-ic" backgroundLayer={[<Background className="pc33-bg" />]}>
<Image id="pc33-img" className="pc33-img" displayMode={"fit"} image={{ name: "7a9638_1f8dd2580fcb467e9bc91457b53f53f0~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_1f8dd2580fcb467e9bc91457b53f53f0~mv2.jpg", width: 1200, height: 1200, alt: "Rafia y nylon", type: "Builder.Image" }} link={{ target: "_self", href: "/category/rafia-y-nylon" }} />
<WRichText className="pc33-t" richText={{ html: "<p><strong>Rafia y nylon</strong></p>", id: "dataItem-pc33-t", type: "Builder.RichText" }} />
<Button className="pc33-b" label="Ver productos" link={{ target: "_self", href: "/category/rafia-y-nylon" }} />
</InternalContainer>
} />
<BoxContainer className="pc34" children={
<InternalContainer className="pc34-ic" backgroundLayer={[<Background className="pc34-bg" />]}>
<Image id="pc34-img" className="pc34-img" displayMode={"fit"} image={{ name: "7a9638_8bd2d046650d4760bff2fa93c58e2f58~mv2.jpg", uri: "https://static.wixstatic.com/media/7a9638_8bd2d046650d4760bff2fa93c58e2f58~mv2.jpg", width: 1200, height: 1200, alt: "Repuestos", type: "Builder.Image" }} link={{ target: "_self", href: "/category/repuestos" }} />
<WRichText className="pc34-t" richText={{ html: "<p><strong>Repuestos</strong></p>", id: "dataItem-pc34-t", type: "Builder.RichText" }} />
<Button className="pc34-b" label="Ver productos" link={{ target: "_self", href: "/category/repuestos" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
