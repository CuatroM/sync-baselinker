<?php require __DIR__ . '/header.php';
woocommerce_breadcrumb(['delimiter' => ' / ', 'home' => 'Inicio']);

if (is_singular('product')) :
    while (have_posts()) : the_post();
    global $product;
    $product = wc_get_product(get_the_ID());
    WC()->structured_data->generate_product_data($product);
    $html = apply_filters('the_content', get_the_content());
    $uso = $intro = '';
    if (preg_match('~<h2[^>]*>\s*Dónde se usa\s*</h2>\s*<p>(.*?)</p>~su', $html, $m)) { $uso = $m[1]; $html = str_replace($m[0], '', $html); }
    if (preg_match('~^\s*<p>(.*?)</p>~su', $html, $m) && mb_strlen(wp_strip_all_tags($m[1])) <= 360) { $intro = $m[1]; $html = substr($html, strlen($m[0])); }
    $html = trim($html);
    $marca = abt2_marca($product->get_name()); ?>
<section class="ficha">
  <div class="ficha-foto"><?php woocommerce_show_product_images(); ?></div>
  <div class="ficha-datos">
    <?php if ($marca) echo '<span class="ficha-marca">' . esc_html($marca) . '</span>'; ?>
    <h1><?php the_title(); ?></h1>
    <div class="precio grande"><?php echo $product->get_price_html(); if ($product->get_price() !== '') echo '<small>IVA incluido</small>'; ?></div>
    <?php if (trim(wp_strip_all_tags($intro)) !== '') echo '<p class="intro">' . wp_kses_post($intro) . '</p>'; ?>
    <?php echo abt2_wa('boton ancho', 'Consultar por WhatsApp', $product); ?>
    <div class="aviso"><strong>Envío a coordinar</strong>Lo cotizamos por WhatsApp según el producto y tu localidad.</div>
    <?php if ($product->get_sku()) echo '<p class="codigo">Código ' . esc_html(abt_codigo($product->get_sku())) . '</p>'; ?>
  </div>
</section>
<section class="ficha-mas<?php if (trim(wp_strip_all_tags($html)) === '') echo ' sin-detalle'; ?>">
  <?php if (trim(wp_strip_all_tags($html)) !== '') echo '<div class="detalle">' . $html . '</div>'; ?>
  <div class="ayuda"><?php if ($uso) echo '<div><h2>Dónde se usa</h2><p>' . wp_kses_post($uso) . '</p></div>'; ?>
    <div class="ayuda-pie"><strong>¿No sabés si es el que necesitás?</strong><p>Contanos qué trabajo vas a hacer y te asesoramos.</p><?php echo abt2_wa('boton claro', 'Preguntar', $product, false, false); ?></div></div>
</section>
<?php $rel = array_filter(array_map('wc_get_product', wc_get_related_products($product->get_id(), 4)));
    if ($rel) { echo '<section><div class="titulo"><h2>También te puede servir</h2></div><div class="rejilla cuatro">'; foreach ($rel as $p) echo abt2_tarjeta($p); echo '</div></section>'; }
    endwhile;

else :
    wc_setup_loop();
    global $wp_query;
    $total = (int) $wp_query->found_posts;
    $actual = is_product_category() ? get_queried_object() : null;
    $raiz = $actual;
    while ($raiz && $raiz->parent) $raiz = get_term($raiz->parent, 'product_cat');
    $foto = $raiz ? (['herramientas-electricas' => 'atornillador', 'construccion' => 'hormigonera', 'compresores' => 'compresor', 'energia-y-generadores' => 'generador', 'campo-y-jardin' => 'motocultivador', 'soldadura' => 'soldadora', 'bombas-de-agua' => 'electrobomba', 'taller' => 'balanceadora'][$raiz->slug] ?? '') : 'atornillador';
    $rubros = abt_rubros();
    $sub = $raiz ? get_terms(['taxonomy' => 'product_cat', 'parent' => $raiz->term_id, 'hide_empty' => true, 'orderby' => 'count', 'order' => 'DESC']) : [];
    if (is_wp_error($sub)) $sub = []; ?>
<section class="rubro-cab">
  <div><h1><?php echo esc_html(is_search() ? 'Resultados para “' . get_search_query(false) . '”' : ($actual ? $actual->name : 'Todos los productos')); ?></h1><p><?php echo esc_html(sprintf(_n('%s producto', '%s productos', $total), number_format_i18n($total))); ?></p></div>
  <?php if ($foto && !is_search()) echo '<div class="rubro-foto"><img src="' . abt2_img($foto) . '" alt="" width="640" height="640"></div>'; ?>
</section>
<div class="listado">
  <aside class="lateral"><h2>Rubros</h2><ul>
    <li><a href="<?php echo esc_url(abt2_tienda()); ?>"<?php if (!$actual && !is_search()) echo ' aria-current="page"'; ?>>Todos</a></li>
    <?php foreach ($rubros as $r) echo '<li><a href="' . esc_url(get_term_link($r)) . '"' . ($raiz && $raiz->term_id === $r->term_id ? ' aria-current="page"' : '') . '>' . esc_html($r->name) . '<span>' . esc_html(number_format_i18n($r->count)) . '</span></a></li>'; ?>
  </ul></aside>
  <div class="listado-cuerpo">
    <?php if ($raiz && $sub) {
        echo '<nav class="pildoras" aria-label="Subrubros"><a href="' . esc_url(get_term_link($raiz)) . '"' . ($actual->term_id === $raiz->term_id ? ' aria-current="page"' : '') . '>Todos</a>';
        foreach ($sub as $s) echo '<a href="' . esc_url(get_term_link($s)) . '"' . ($actual->term_id === $s->term_id ? ' aria-current="page"' : '') . '>' . esc_html($s->name) . '</a>';
        echo '</nav>';
    } elseif (!$raiz) {
        echo '<nav class="pildoras solo-cel" aria-label="Rubros">';
        foreach ($rubros as $r) echo '<a href="' . esc_url(get_term_link($r)) . '">' . esc_html($r->name) . '</a>';
        echo '</nav>';
    }
    if (have_posts()) : ?>
    <div class="barra"><?php woocommerce_result_count(); woocommerce_catalog_ordering(); ?></div>
    <div class="rejilla"><?php while (have_posts()) { the_post(); if ($p = wc_get_product(get_the_ID())) echo abt2_tarjeta($p); } ?></div>
    <?php woocommerce_pagination();
    else : ?>
    <div class="vacio"><h2>No encontramos productos con esa búsqueda</h2><p>Probá con otra palabra o con el código. Si no aparece, escribinos y lo buscamos.</p><?php echo abt2_wa('boton', 'Consultar por WhatsApp'); ?></div>
    <?php endif; ?>
  </div>
</div>
<?php endif;
require __DIR__ . '/footer.php';
