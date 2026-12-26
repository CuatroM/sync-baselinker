<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class('v2'); ?>>
<?php wp_body_open(); ?>
<a class="saltar" href="#contenido">Ir al contenido</a>
<div class="franja"><div class="caja"><span>Envíos a todo el país</span><span class="solo-pc">Precios con IVA incluido</span><span class="solo-pc">Más de <?php echo esc_html(number_format_i18n(floor((int) wp_count_posts('product')->publish / 500) * 500)); ?> productos</span><?php if (abt2_promo_vigente()) echo '<span>Hasta 6 cuotas fijas</span>'; ?></div></div>
<header class="cab">
  <div class="caja cab-fila">
    <a class="logo" href="<?php echo esc_url(home_url('/')); ?>"><img src="<?php echo esc_url(get_template_directory_uri()); ?>/img/logo.svg" width="338" height="400" alt=""><span>ABASTO<br>MARKET</span></a>
    <form class="buscar" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>">
      <label class="screen-reader-text" for="abt-q">Buscar productos</label>
      <input id="abt-q" type="search" name="s" placeholder="Buscar por nombre o código" value="<?php echo esc_attr(get_search_query()); ?>">
      <input type="hidden" name="post_type" value="product">
      <button type="submit" aria-label="Buscar"><?php echo abt2_icono('lupa', 20); ?></button>
    </form>
    <a class="cab-wa" href="<?php echo esc_url(abt_link_wa()); ?>" target="_blank" rel="noopener" aria-label="WhatsApp <?php echo esc_attr(ABT_WHATSAPP_VISIBLE); ?>"><?php echo abt2_icono('wa', 20); ?><span class="solo-pc"><?php echo esc_html(ABT_WHATSAPP_VISIBLE); ?></span></a>
  </div>
  <nav class="caja nav" aria-label="Principal">
    <a class="nav-rubros" href="<?php echo esc_url(abt2_tienda()); ?>"><?php echo abt2_icono('menu', 20); ?>Todos los rubros</a>
    <?php
    foreach (['herramientas-electricas' => 'Herramientas eléctricas', 'construccion' => 'Construcción', 'energia-y-generadores' => 'Generadores', 'campo-y-jardin' => 'Campo y jardín', 'repuestos' => 'Repuestos'] as $s => $n)
        echo '<a href="' . esc_url(abt2_rubro($s)) . '"' . (is_tax('product_cat', $s) ? ' aria-current="page"' : '') . '>' . esc_html($n) . '</a>';
    foreach (['como-comprar' => 'Cómo comprar', 'contacto' => 'Contacto'] as $s => $n)
        echo '<a href="' . esc_url(home_url("/$s/")) . '"' . (is_page($s) ? ' aria-current="page"' : '') . '>' . esc_html($n) . '</a>';
    ?>
  </nav>
</header>
<main id="contenido" class="caja">
