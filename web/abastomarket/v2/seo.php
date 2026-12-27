<?php
/**
 * SEO de Abasto Market: título y resumen para Google, dirección canónica, vista previa al compartir y datos estructurados.
 * El resumen de cada producto es su "Descripción corta" en WooCommerce: se puede editar ahí a mano.
 */
if (!defined('ABSPATH')) exit;

function abt2_recorte($t, $n) {
    $t = trim(preg_replace('/\s+/u', ' ', html_entity_decode(wp_strip_all_tags((string) $t), ENT_QUOTES, 'UTF-8')));
    return mb_strlen($t) <= $n ? $t : rtrim(preg_replace('/\s+\S*$/u', '', mb_substr($t, 0, $n - 1)), ' ,.;:-(/') . '…';
}

/** Rubro actual con su madre: "Repuestos para motores", "Compresores". */
function abt2_nombre_rubro($t) {
    $m = $t->parent ? get_term($t->parent, 'product_cat') : null;
    if (!$m || is_wp_error($m)) return $t->name;
    return $m->slug === 'repuestos' ? (preg_match('/^Para /u', $t->name) ? 'Repuestos ' . mb_strtolower($t->name) : ($t->name === 'Otros repuestos' ? $t->name : 'Repuestos: ' . $t->name)) : $t->name . ' – ' . $m->name;
}

/** [título, resumen, dirección canónica, imagen] de la pantalla actual. */
function abt2_seo() {
    static $r = null;
    if ($r !== null) return $r;
    $pag = max(1, (int) get_query_var('paged'));
    $t = $d = $c = $img = '';
    if (function_exists('is_product') && is_product() && ($p = wc_get_product(get_queried_object_id()))) {
        $n = abt2_recorte($p->get_name(), 200);
        $cod = abt_codigo($p->get_sku());
        // Google muestra unos 60 caracteres: el código entra solo si el nombre es corto (y distingue nombres repetidos)
        $t = $cod !== '' && mb_strlen($n . $cod) <= 48 ? "$n ($cod)" : abt2_recorte($n, 70);
        $d = $p->get_short_description() ?: $n . '. ' . $p->get_description();
        $c = $p->get_permalink();
        if ($p->get_image_id()) $img = wp_get_attachment_image_url($p->get_image_id(), 'full');
    } elseif (is_product_category()) {
        $q = get_queried_object();
        $t = abt2_nombre_rubro($q) . ($pag > 1 ? " – Página $pag" : '');
        $d = $q->description ?: abt2_nombre_rubro($q) . ': ' . number_format_i18n($q->count) . ' productos con ficha técnica y asesoramiento por WhatsApp. Garantía de 6 meses y envíos a todo el país.';
        $c = get_term_link($q);
    } elseif (is_front_page()) {
        $t = 'Abasto Market: máquinas, herramientas y repuestos';
        $d = 'Herramientas eléctricas, compresores, generadores, equipos de obra y jardín, y repuestos. Garantía de 6 meses, hasta 6 cuotas fijas y envíos a todo el país.';
        if (!abt2_promo_vigente()) $d = str_replace(', hasta 6 cuotas fijas', '', $d);
        $c = home_url('/');
    } elseif (function_exists('is_shop') && is_shop() && !is_search()) {
        $t = 'Todos los productos' . ($pag > 1 ? " – Página $pag" : '');
        $d = 'Catálogo completo: máquinas, herramientas, insumos y repuestos para obra, taller, industria y campo. Consultá por WhatsApp. Envíos a todo el país.';
        $c = abt2_tienda();
    } elseif (is_page()) {
        $d = get_post_field('post_content', get_queried_object_id());
    }
    if ($c && !is_wp_error($c) && $pag > 1) $c = trailingslashit($c) . "page/$pag/";
    return $r = [$t, abt2_recorte($d, 160), is_wp_error($c) ? '' : $c, $img ?: get_template_directory_uri() . '/img/icono-180.png'];
}

add_filter('pre_get_document_title', function ($x) {
    $t = is_admin() ? '' : abt2_seo()[0];
    return $t === '' ? $x : (strpos($t, 'Abasto Market') === 0 ? $t : "$t | Abasto Market");
}, 20);

add_action('wp_head', function () {
    if (is_search() || is_404()) return;
    list($t, $d, $c, $img) = abt2_seo();
    if ($d !== '') echo '<meta name="description" content="' . esc_attr($d) . "\">\n";
    if ($c && !is_singular()) echo '<link rel="canonical" href="' . esc_url($c) . "\">\n";   // en las fichas ya lo pone WordPress
    $og = ['og:site_name' => 'Abasto Market', 'og:locale' => 'es_AR', 'og:type' => is_product() ? 'product' : 'website', 'og:title' => $t ?: wp_get_document_title(), 'og:description' => $d, 'og:url' => $c ?: get_permalink(), 'og:image' => $img];
    foreach ($og as $k => $v) if ($v) echo '<meta property="' . $k . '" content="' . esc_attr($v) . "\">\n";
    echo '<meta name="twitter:card" content="' . (is_product() ? 'summary_large_image' : 'summary') . "\">\n";

    $datos = [];
    if (is_front_page()) {
        $datos[] = ['@type' => 'WebSite', 'name' => 'Abasto Market', 'url' => home_url('/'), 'inLanguage' => 'es-AR'];
        $datos[] = ['@type' => 'Organization', 'name' => 'Abasto Market', 'url' => home_url('/'), 'logo' => get_template_directory_uri() . '/img/icono-180.png',
            'contactPoint' => ['@type' => 'ContactPoint', 'contactType' => 'customer service', 'telephone' => '+' . ABT_WHATSAPP, 'areaServed' => 'AR', 'availableLanguage' => 'es']];
    }
    // Google pide precio para mostrar un producto: sin precio no se informa como tal
    if (is_product() && ($p = wc_get_product(get_queried_object_id())) && (float) $p->get_price() > 0) {
        $o = ['@type' => 'Offer', 'url' => $c, 'priceCurrency' => get_woocommerce_currency(), 'price' => wc_format_decimal($p->get_price(), 2), 'itemCondition' => 'https://schema.org/NewCondition', 'seller' => ['@type' => 'Organization', 'name' => 'Abasto Market']];
        if ($p->managing_stock()) $o['availability'] = 'https://schema.org/' . ($p->is_in_stock() ? 'InStock' : 'OutOfStock');   // solo con stock sincronizado
        $x = ['@type' => 'Product', 'name' => $p->get_name(), 'sku' => abt_codigo($p->get_sku()), 'description' => $d, 'image' => array_values(array_filter(array_map(function ($i) { return wp_get_attachment_image_url($i, 'full'); }, array_merge([$p->get_image_id()], $p->get_gallery_image_ids())))), 'offers' => $o];
        if ($m = abt2_marca($p->get_name())) $x['brand'] = ['@type' => 'Brand', 'name' => $m];
        $datos[] = $x;
    }
    if (is_product() || is_product_category()) {
        $via = [['Inicio', home_url('/')]];
        if (is_product()) {
            $ts = get_the_terms(get_queried_object_id(), 'product_cat') ?: [];
            usort($ts, function ($a, $b) { return count(get_ancestors($b->term_id, 'product_cat')) - count(get_ancestors($a->term_id, 'product_cat')); });
            $ult = $ts[0] ?? null;
        } else $ult = get_queried_object();
        if ($ult) foreach (array_merge(array_reverse(get_ancestors($ult->term_id, 'product_cat')), [$ult->term_id]) as $id) { $q = get_term($id, 'product_cat'); $via[] = [$q->name, get_term_link($q)]; }
        if (is_product()) $via[] = [get_the_title(get_queried_object_id()), $c];
        $datos[] = ['@type' => 'BreadcrumbList', 'itemListElement' => array_map(function ($i, $v) { return ['@type' => 'ListItem', 'position' => $i + 1, 'name' => html_entity_decode($v[0], ENT_QUOTES, 'UTF-8'), 'item' => $v[1]]; }, array_keys($via), $via)];
    }
    if ($datos) echo '<script type="application/ld+json">' . wp_json_encode(['@context' => 'https://schema.org', '@graph' => $datos], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG) . "</script>\n";
}, 2);

/* Las listas reordenadas o filtradas repiten los mismos productos: que Google use la lista principal */
add_filter('wp_robots', function ($r) {
    if (isset($_GET['orderby']) || isset($_GET['min_price']) || isset($_GET['max_price'])) { $r['noindex'] = true; $r['follow'] = true; unset($r['max-image-preview']); }
    return $r;
});
/* Los datos estructurados salen de acá: WooCommerce no los repite */
add_filter('woocommerce_structured_data_product', '__return_empty_array');
add_filter('woocommerce_structured_data_breadcrumblist', '__return_empty_array');
