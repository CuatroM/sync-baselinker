<BoxContainer id="cbn" className="cbn" children={
<InternalContainer id="cbn-ic" className="cbn-ic" backgroundLayer={[<Background id="cbn-bg" className="cbn-bg" />]}>
<WRichText id="cbn-e" className="cbn-e" richText={fn(textToRichText, ctx('name', { from: useCategoryInfoContext }), textEnum('p'), { placeholder: { id: 'dataItem-cbn-e', html: '<p>Categoría</p>' } })} />
<WRichText id="cbn-t" className="cbn-t" richText={fn(textToRichText, ctx('description', { from: useCategoryInfoContext }), textEnum('p'), { placeholder: { id: 'dataItem-cbn-t', html: '<p>Equipos para trabajar</p>' } })} />
<WRichText id="cbn-b" className="cbn-b" richText={{ html: "<p>🚚 Envíos a todo el país</p><p>💳 Hasta 12 cuotas fijas · a cotizar</p>", id: "dataItem-cbn-b", type: "Builder.RichText" }} />
</InternalContainer>
} />