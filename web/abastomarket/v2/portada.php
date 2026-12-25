<?php require __DIR__ . '/header.php';
$abt2_por_sku = function ($sku) { $p = function_exists('wc_get_product_id_by_sku') ? wc_get_product(wc_get_product_id_by_sku($sku)) : null; return $p ? $p->get_permalink() : abt2_tienda(); };
$abt2_escenas = [
    ['Obra', 'Equipá tu obra de punta a punta', 'Hormigoneras, generadores, aparejos y herramientas. Elegí el equipo y consultanos por WhatsApp.', ['hormigonera', 'Hormigonera FEMA de 120 litros', '69510048#FEMA'], ['generador', 'Generador FEMA 6600', '69380574#FEMA']],
    ['Taller', 'El taller completo, en un solo lugar', 'Compresores, soldadoras, elevación y herramientas neumáticas para trabajar todos los días.', ['soldadora', 'Soldadora inverter DUCA 250 A', '69381030#FEMA'], ['compresor', 'Compresor DUCA de 25 litros', '69370010#FEMA']],
    ['Campo', 'Máquinas para el campo y el jardín', 'Motocultivadores, bombas de agua, bordeadoras y los repuestos para mantenerlos andando.', ['motocultivador', 'Motocultivador FEMA 7 HP', '69378894#FEMA'], ['electrobomba', 'Electrobomba FEMA JS100', '69360008#FEMA']],
]; ?>
<section class="portada" data-escenas>
  <div class="tabs" role="group" aria-label="Elegí para qué es"><?php foreach ($abt2_escenas as $i => $e) echo '<button type="button" aria-pressed="' . ($i ? 'false' : 'true') . '">' . esc_html($e[0]) . '</button>'; ?></div>
  <?php foreach ($abt2_escenas as $i => $e) : $h = $i ? 'h2' : 'h1'; ?>
  <div class="escena"<?php if ($i) echo ' hidden'; ?>>
    <div class="escena-texto"><<?php echo $h; ?>><?php echo esc_html($e[1]); ?></<?php echo $h; ?>><p><?php echo esc_html($e[2]); ?></p>
      <div class="acciones"><a class="boton" href="<?php echo esc_url(abt2_tienda()); ?>">Ver productos</a><?php echo abt2_wa('boton claro', 'Consultar por WhatsApp', null, false, false); ?></div></div>
    <div class="escena-foto"><?php foreach ([$e[3], $e[4]] as $k => $f) echo '<a class="f' . $k . '" href="' . esc_url($abt2_por_sku($f[2])) . '"><img src="' . abt2_img($f[0]) . '" alt="' . esc_attr($f[1]) . '" width="640" height="640"' . ($i ? ' loading="lazy"' : ' fetchpriority="high"') . '></a>'; ?></div>
  </div>
  <?php endforeach; ?>
</section>

<section>
  <div class="titulo"><h2>Buscá por rubro</h2><a href="<?php echo esc_url(abt2_tienda()); ?>">Ver los <?php echo count(abt_rubros()); ?> rubros</a></div>
  <div class="arcos"><?php foreach (['herramientas-electricas', 'construccion', 'compresores', 'energia-y-generadores', 'campo-y-jardin', 'soldadura', 'seguridad', 'repuestos'] as $s) {
    $t = get_term_by('slug', $s, 'product_cat');
    if ($t) echo '<a href="' . esc_url(get_term_link($t)) . '"><span class="arco"><img src="' . abt2_img("r-$s") . '" alt="" width="320" height="320" loading="lazy"></span><strong>' . esc_html($t->name) . '</strong><small>' . esc_html(number_format_i18n($t->count)) . ' productos</small></a>';
  } ?></div>
</section>

<?php $abt2_dest = function_exists('wc_get_products') ? wc_get_products(['featured' => true, 'status' => 'publish', 'limit' => 12, 'orderby' => 'menu_order', 'order' => 'ASC']) : [];
if ($abt2_dest) : ?>
<section data-carrusel>
  <div class="titulo"><h2>Productos destacados</h2><div class="flechas"><button type="button" data-mover="-1" aria-label="Ver anteriores"><?php echo abt2_icono('izq', 20); ?></button><button type="button" data-mover="1" aria-label="Ver siguientes"><?php echo abt2_icono('der', 20); ?></button></div></div>
  <div class="pista"><?php foreach ($abt2_dest as $p) echo abt2_tarjeta($p); ?></div>
</section>
<?php endif; ?>

<section class="banners">
  <a class="b1" href="<?php echo esc_url(abt2_rubro('energia-y-generadores')); ?>"><strong>Generadores para no parar nunca</strong><span>Ver generadores</span><img src="<?php echo abt2_img('generador'); ?>" alt="" width="640" height="640" loading="lazy"></a>
  <a class="b2" href="<?php echo esc_url(abt2_rubro('soldadura')); ?>"><strong>Todo para soldar</strong><span>Ver soldadura</span><img src="<?php echo abt2_img('soldadora'); ?>" alt="" width="640" height="640" loading="lazy"></a>
  <a class="b3" href="<?php echo esc_url(abt2_rubro('taller')); ?>"><strong>Equipá tu taller</strong><span>Ver taller</span><img src="<?php echo abt2_img('balanceadora'); ?>" alt="" width="640" height="640" loading="lazy"></a>
</section>

<section>
  <div class="titulo"><h2>Marcas que trabajamos</h2></div>
  <div class="marcas"><?php foreach (['FEMA', 'DUCA', 'Bosch', 'WEG', 'Norton', 'Versa', 'Black Jack', 'Tekbond', 'Weber', 'Mapei', 'Delfabro', 'Carisio'] as $m) echo '<a href="' . esc_url(add_query_arg(['s' => rawurlencode($m), 'post_type' => 'product'], home_url('/'))) . '">' . esc_html($m) . '</a>'; ?></div>
</section>

<section class="como">
  <div><h2>Comprar es mandar un mensaje</h2><?php echo abt2_wa('boton', 'Escribir por WhatsApp', null, false, false); ?></div>
  <ol><li><strong>Elegí el producto</strong>Buscalo por nombre, código o rubro.</li><li><strong>Consultanos</strong>El mensaje ya sale con el producto y su código.</li><li><strong>Coordinamos la entrega</strong>Te confirmamos stock, forma de pago y envío.</li></ol>
</section>
<?php require __DIR__ . '/footer.php';
