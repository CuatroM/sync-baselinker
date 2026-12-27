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
        id="pacer"
        className="pacer"
        data={{
            type: 'Page',
            id: 'pacer',
            title: "Acerca de",
            hideTitle: true,
            icon: '',
            descriptionSEO: "30 años en maquinaria y herramientas para la construcción y la industria. Venta, alquiler y servicio técnico oficial FEMA y GAMMA.",
            metaKeywordsSEO: '',
            pageTitleSEO: "Acerca de | Alexis Nalbandian",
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
<Section id="a1" className="a1">
<InternalContainer className="a1-ic" backgroundLayer={[<Background className="a1-bg" />]}>
<BoxContainer className="ach-box" children={
<InternalContainer className="ach-box-ic" backgroundLayer={[<Background className="ach-box-bg" />]}>
<BoxContainer className="ach-txt" children={
<InternalContainer className="ach-txt-ic">
<WRichText className="ach-e" richText={{ html: "<p>Acerca de</p>", id: "dataItem-ach-e", type: "Builder.RichText" }} />
<WRichText className="ach-t" richText={{ html: "<h1>Maquinaria y herramientas<br><span style=\"color:#FF8C00\">para la construcción y la industria</span></h1>", id: "dataItem-ach-t", type: "Builder.RichText" }} />
<WRichText className="ach-x" richText={{ html: "<p>Tenemos 30 años de experiencia en maquinaria y herramientas para la construcción y la industria, y somos servicio técnico oficial FEMA y GAMMA. Seguimos creciendo para ofrecerte cada vez más opciones en maquinaria y servicio técnico.</p>", id: "dataItem-ach-x", type: "Builder.RichText" }} />
<BoxContainer className="ach-btns" children={
<InternalContainer className="ach-btns-ic">
<Button className="ach-b1" label="Contactanos" link={{ target: "_self", href: "/contacto" }} />
<Button className="ach-b2" label="Servicio técnico" link={{ target: "_self", href: "/serviciotecnico" }} />
</InternalContainer>
} />
</InternalContainer>
} />
<BoxContainer className="ach-pic" children={
<InternalContainer className="ach-pic-ic" backgroundLayer={[<Background className="ach-pic-bg" />]}>
<Image id="ach-img" className="ach-img" displayMode={"fit"} image={{ name: "d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", uri: "https://static.wixstatic.com/media/d93d2d_5d135ea6366d46d1a155eb236315626b~mv2.jpg", width: 1200, height: 1200, alt: "Hormigonera FEMA", type: "Builder.Image" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
<Section id="a2" className="a2">
<InternalContainer className="a2-ic" backgroundLayer={[<Background className="a2-bg" />]}>
<WRichText className="aun-tt" richText={{ html: "<h3>Nuestras unidades de negocio</h3>", id: "dataItem-aun-tt", type: "Builder.RichText" }} />
<BoxContainer className="aung" children={
<InternalContainer className="aung-ic">
<BoxContainer className="aun1" children={
<InternalContainer className="aun1-ic" backgroundLayer={[<Background className="aun1-bg" />]}>
<WRichText className="aun1-n" richText={{ html: "<p>01</p>", id: "dataItem-aun1-n", type: "Builder.RichText" }} />
<WRichText className="aun1-t" richText={{ html: "<p><strong>Venta</strong></p>", id: "dataItem-aun1-t", type: "Builder.RichText" }} />
<WRichText className="aun1-x" richText={{ html: "<p>Maquinaria, herramientas y repuestos para la construcción y la industria.</p>", id: "dataItem-aun1-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="aun2" children={
<InternalContainer className="aun2-ic" backgroundLayer={[<Background className="aun2-bg" />]}>
<WRichText className="aun2-n" richText={{ html: "<p>02</p>", id: "dataItem-aun2-n", type: "Builder.RichText" }} />
<WRichText className="aun2-t" richText={{ html: "<p><strong>Alquiler</strong></p>", id: "dataItem-aun2-t", type: "Builder.RichText" }} />
<WRichText className="aun2-x" richText={{ html: "<p>Equipos para tu obra, por el tiempo que los necesites.</p>", id: "dataItem-aun2-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
<BoxContainer className="aun3" children={
<InternalContainer className="aun3-ic" backgroundLayer={[<Background className="aun3-bg" />]}>
<WRichText className="aun3-n" richText={{ html: "<p>03</p>", id: "dataItem-aun3-n", type: "Builder.RichText" }} />
<WRichText className="aun3-t" richText={{ html: "<p><strong>Servicio técnico</strong></p>", id: "dataItem-aun3-t", type: "Builder.RichText" }} />
<WRichText className="aun3-x" richText={{ html: "<p>Diagnóstico, reparación y mantenimiento. Servicio oficial FEMA y GAMMA.</p>", id: "dataItem-aun3-x", type: "Builder.RichText" }} />
</InternalContainer>
} />
</InternalContainer>
} />
</InternalContainer>
</Section>
    </Page>
)
