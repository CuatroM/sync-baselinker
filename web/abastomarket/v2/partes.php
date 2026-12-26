<?php
/** Diseño nuevo de Abasto Market (diciembre 2026): piezas que comparten las pantallas. */
if (!defined('ABSPATH')) exit;

require_once __DIR__ . '/contenido.php';

const ABT2_IMAGENES = ['hormigonera', 'generador', 'soldadora', 'compresor', 'motocultivador', 'electrobomba', 'balanceadora', 'atornillador',
    'r-herramientas-electricas', 'r-construccion', 'r-compresores', 'r-energia-y-generadores', 'r-campo-y-jardin', 'r-soldadura', 'r-seguridad', 'r-repuestos'];
const ABT2_ORIGEN = 'https://raw.githubusercontent.com/CuatroM/sync-baselinker/main/web/abastomarket/v2/img/';

/** Baja una sola vez las imágenes del diseño a la carpeta de subidas. */
add_action('init', function () {
    if (get_option('abt2_imagenes') || get_transient('abt2_bajando')) return;
    set_transient('abt2_bajando', 1, 120);
    $dir = wp_upload_dir()['basedir'] . '/diseno';
    wp_mkdir_p($dir);
    foreach (ABT2_IMAGENES as $n) {
        if (is_file("$dir/$n.webp")) continue;
        $r = wp_remote_get(ABT2_ORIGEN . $n . '.webp', ['timeout' => 15]);
        $b = is_wp_error($r) || wp_remote_retrieve_response_code($r) !== 200 ? '' : wp_remote_retrieve_body($r);
        if (substr($b, 0, 4) !== 'RIFF' || substr($b, 8, 4) !== 'WEBP') return;   // se reintenta en la próxima visita
        file_put_contents("$dir/$n.webp", $b);
    }
    update_option('abt2_imagenes', 1);
}, 120);

function abt2_img($nombre) { return esc_url(set_url_scheme(wp_upload_dir()['baseurl']) . "/diseno/$nombre.webp"); }

function abt2_icono($n, $t = 22) {
    $d = [
        'wa' => '<path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.7-5.1A8.5 8.5 0 1 1 21 11.5z"/>',
        'lupa' => '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
        'menu' => '<path d="M4 6h16M4 12h16M4 18h16"/>',
        'pausa' => '<path d="M9 5v14M15 5v14"/>', 'seguir' => '<path d="M8 5l11 7-11 7z"/>',
        'izq' => '<path d="M15 5l-7 7 7 7"/>', 'der' => '<path d="M9 5l7 7-7 7"/>',
    ][$n];
    return '<svg width="' . $t . '" height="' . $t . '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $d . '</svg>';
}

function abt2_wa($clase, $rotulo, $producto = null, $solo_icono = false, $icono = true) {
    $aria = $producto ? 'Consultar por WhatsApp: ' . $producto->get_name() : ($solo_icono ? $rotulo : '');
    return '<a class="' . esc_attr($clase) . '" href="' . esc_url(abt_link_wa($producto)) . '" target="_blank" rel="noopener"' . ($aria ? ' aria-label="' . esc_attr($aria) . '"' : '') . '>'
        . ($icono ? abt2_icono('wa') : '') . ($solo_icono ? '' : '<span>' . esc_html($rotulo) . '</span>') . '</a>';
}

function abt2_tienda() { return function_exists('wc_get_page_permalink') ? wc_get_page_permalink('shop') : home_url('/'); }
function abt2_rubro($slug) { $l = get_term_link($slug, 'product_cat'); return is_wp_error($l) ? abt2_tienda() : $l; }

/** Marca que figura en el título. Las de compatibilidad de repuestos (Honda, Stihl...) no se toman como marca. */
function abt2_marca($titulo) {
    return preg_match('/(?<![\p{L}\d])(FEMA|DUCA|Bosch|WEG|Norton|Versa Max|Versa|Black Jack|Tekbond|Weber|Mapei|Delfabro|Carisio|Torreon|VTB|Adv3|Lacatus|Ekron|Tacsa|Pampero|Vanguard|Pruner|Isolant|Airon|Power)(?![\p{L}\d])/u', $titulo, $m) ? str_replace('Adv3', 'ADV3', $m[1]) : '';
}

function abt2_producto($sku) {
    static $c = [];
    if (!array_key_exists($sku, $c)) {
        $p = function_exists('wc_get_product_id_by_sku') ? wc_get_product(wc_get_product_id_by_sku($sku)) : null;
        $c[$sku] = $p && $p->get_status() === 'publish' ? $p : null;
    }
    return $c[$sku];
}

/** Dirección y medidas de la foto completa del producto (la miniatura cuadrada recorta las fotos apaisadas). */
function abt2_foto_datos($p) {
    $i = $p->get_image_id() ? wp_get_attachment_image_src($p->get_image_id(), 'full') : null;
    return $i ? [$i[0], max(1, (int) $i[1]), max(1, (int) $i[2])] : [wc_placeholder_img_src(), 500, 500];
}

/** Foto para las tarjetas: la miniatura si la foto es cuadrada; si no, la foto entera para que no se corte. */
function abt2_foto($p, $alt = '') {
    list($u, $w, $h) = abt2_foto_datos($p);
    if ($w / $h > .93 && $w / $h < 1.08) return $p->get_image('woocommerce_thumbnail', ['alt' => $alt, 'loading' => 'lazy']);
    return '<img src="' . esc_url($u) . '" width="' . $w . '" height="' . $h . '" alt="' . esc_attr($alt) . '" loading="lazy" decoding="async">';
}

function abt2_tarjeta($p, $nombre = '', $destacada = '') {
    $marca = abt2_marca($p->get_name());
    $precio = $p->get_price_html();
    return '<article class="tarjeta' . ($destacada ? ' destacada ' . esc_attr($destacada) : '') . '"><a class="tarjeta-foto" href="' . esc_url($p->get_permalink()) . '">' . abt2_foto($p)
        . '<div class="tarjeta-datos">' . ($destacada ? '<span class="sello-visto">El más visto</span>' : '') . '<span class="marca-p">' . esc_html($marca) . '</span><h3>' . esc_html($nombre ?: $p->get_name()) . '</h3></div></a>'
        . '<div class="tarjeta-pie"><div class="precio">' . $precio . ($p->get_price() !== '' ? '<small>IVA incluido</small>' : '') . '</div>' . abt2_wa('wa-chico', 'Consultar', $p, true) . '</div></article>';
}

/** Banner horizontal de un rubro con su grilla de productos. */
function abt2_seccion_rubro($slug, $color, $lado = '') {
    $s = abt2_secciones()[$slug] ?? null;
    $t = get_term_by('slug', $slug, 'product_cat');
    if (!$s || !$t) return '';
    $foto = abt2_producto($s[2]);
    $h = '<section class="rubro-sec ' . esc_attr($lado) . '"><a class="franja-rubro ' . esc_attr($color) . '" href="' . esc_url(get_term_link($t)) . '"><div class="franja-texto"><h2>' . esc_html($s[0]) . '</h2><span>' . esc_html($s[1]) . '</span><strong>Ver ' . esc_html(number_format_i18n($t->count)) . ' productos de ' . esc_html(mb_strtolower($t->name)) . '</strong></div>';
    if ($foto) $h .= '<div class="franja-foto">' . abt2_foto($foto) . '</div>';
    $h .= '</a><div class="grilla">';
    $n = 0;
    foreach ($s[3] as $sku => $nombre) if ($p = abt2_producto($sku)) $h .= abt2_tarjeta($p, $nombre, $n++ ? '' : $color);
    return $h . '</div></section>';
}
