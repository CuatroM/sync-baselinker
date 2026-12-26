<?php require __DIR__ . '/header.php';
$abt2_promo = abt2_promo_vigente();
$abt2_vueltas = [];
foreach (abt2_banner_rubros() as $slug => $r) {
    $ps = [];
    foreach ($r[2] as $sku => $n) if ($p = abt2_producto($sku)) $ps[] = [$p, $n];
    if ($ps) $abt2_vueltas[] = [$slug, $r[0], $r[1], $ps];
} ?>
<section class="hero" data-hero aria-roledescription="carrusel" aria-label="Destacados">
  <div class="hero-pila">
  <?php foreach ($abt2_vueltas as $i => $v) : $h = $i ? 'h2' : 'h1'; ?>
    <div class="lamina productos<?php if (!$i) echo ' activa'; ?>" data-grupo="0"<?php if ($i) echo ' inert'; ?>>
      <div class="lamina-texto"><<?php echo $h; ?>><?php echo esc_html($v[1]); ?></<?php echo $h; ?>><p><?php echo esc_html($v[2]); ?></p>
        <div class="acciones"><a class="boton" href="<?php echo esc_url(abt2_rubro($v[0])); ?>">Ver el rubro</a><?php echo abt2_wa('boton borde', 'Consultar', null, false, false); ?></div></div>
      <div class="ruleta"><?php foreach ($v[3] as $k => $x) { list($u, $w, $a) = abt2_foto_datos($x[0]);
        echo '<a class="pieza' . ($k ? '' : ' activa') . '" href="' . esc_url($x[0]->get_permalink()) . '"' . ($k ? ' inert' : '') . '><img ' . ($i || $k ? 'data-src' : 'fetchpriority="high" src') . '="' . esc_url($u) . '" width="' . $w . '" height="' . $a . '" alt=""><span>' . esc_html($x[1]) . '</span></a>'; } ?></div>
    </div>
  <?php endforeach; ?>
    <div class="lamina envios" data-grupo="1" inert>
      <div class="lamina-texto"><h2>Enviamos a todo el país</h2><p>Coordinamos el despacho por WhatsApp y te pasamos el seguimiento.</p>
        <div class="acciones"><?php echo abt2_wa('boton', 'Cotizar mi envío', null, false, false); ?></div></div>
      <div class="transportes"><strong>Andreani</strong><strong>Vía Cargo</strong><strong>Credifin</strong></div>
    </div>
  <?php if ($abt2_promo) : ?>
    <div class="lamina promo" data-grupo="2" inert>
      <div class="lamina-texto"><h2>Promo de verano</h2><p>Con todas las tarjetas bancarizadas. Consultanos el valor de cada cuota y los productos incluidos.</p>
        <div class="acciones"><?php echo abt2_wa('boton negro', 'Quiero la promo', null, false, false); ?></div></div>
      <div class="cifras"><div><b>5%</b><span>de descuento</span></div><div><span>hasta</span><b>6</b><span>cuotas fijas</span></div></div>
    </div>
  <?php endif; ?>
  </div>
  <div class="hero-pie"><?php foreach (array_merge(['Productos', 'Envíos'], $abt2_promo ? ['Promo'] : []) as $i => $n) echo '<button type="button" data-ir="' . $i . '" aria-pressed="' . ($i ? 'false' : 'true') . '">' . esc_html($n) . '<i></i></button>'; ?>
    <button type="button" class="pausa" data-pausa aria-label="Pausar el cambio automático"><span class="ic-pausa"><?php echo abt2_icono('pausa', 18); ?></span><span class="ic-seguir"><?php echo abt2_icono('seguir', 18); ?></span></button></div>
</section>

<section>
  <div class="titulo"><h2>Buscá por rubro</h2><a href="<?php echo esc_url(abt2_tienda()); ?>">Ver los <?php echo count(abt_rubros()); ?> rubros</a></div>
  <div class="arcos"><?php foreach (['herramientas-electricas', 'construccion', 'compresores', 'energia-y-generadores', 'campo-y-jardin', 'soldadura', 'seguridad', 'repuestos'] as $s) {
    $t = get_term_by('slug', $s, 'product_cat');
    if ($t) echo '<a href="' . esc_url(get_term_link($t)) . '"><span class="arco"><img src="' . abt2_img("r-$s") . '" alt="" width="320" height="320" loading="lazy"></span><strong>' . esc_html($t->name) . '</strong><small>' . esc_html(number_format_i18n($t->count)) . ' productos</small></a>';
  } ?></div>
</section>

<?php echo abt2_seccion_rubro('compresores', 'naranja'); ?>

<section class="envio-sec">
  <div><h2>Elegí cómo recibirlo</h2><p>Te cotizamos el envío según el tamaño del equipo y tu localidad, antes de que compres.</p></div>
  <ul><li><strong>Andreani</strong>A domicilio o a sucursal</li><li><strong>Vía Cargo</strong>Lo retirás en la sucursal más cercana</li><li><strong>Credifin</strong>A domicilio o a sucursal</li></ul>
</section>

<?php echo abt2_seccion_rubro('construccion', 'verde', 'derecha'); ?>

<section class="clientes">
  <div class="clientes-texto"><h2>¿Para qué necesitás el equipo?</h2><p>Contanos el trabajo y te recomendamos la máquina justa, sin gastar de más.</p><?php echo abt2_wa('boton', 'Pedir asesoramiento', null, false, false); ?></div>
  <ul><?php foreach ([['construccion', 'r-construccion', 'Constructoras y obras', 'Hormigón, compactación, altura y corte'], ['taller', 'balanceadora', 'Talleres e industria', 'Tornos, prensas, elevación y aire'], ['campo-y-jardin', 'r-campo-y-jardin', 'Campo y parques', 'Labranza, riego, corte y fumigación'], ['hogar-y-aire-libre', 'atornillador', 'Hogar y arreglos', 'Herramientas para resolverlo vos'], ['', 'r-repuestos', 'Comercios y revendedores', 'Consultanos precio por cantidad']] as $c)
    echo '<li><a href="' . esc_url($c[0] ? abt2_rubro($c[0]) : abt_link_wa()) . '"' . ($c[0] ? '' : ' target="_blank" rel="noopener"') . '><span class="disco"><img src="' . abt2_img($c[1]) . '" alt="" width="120" height="120" loading="lazy"></span><span><strong>' . esc_html($c[2]) . '</strong>' . esc_html($c[3]) . '</span>' . abt2_icono('der', 20) . '</a></li>'; ?></ul>
</section>

<?php echo abt2_seccion_rubro('campo-y-jardin', 'verde'); ?>

<?php $abt2_rep = get_term_by('slug', 'repuestos', 'product_cat'); ?>
<section class="respaldo">
  <div class="respaldo-principal"><h2>Servicio técnico y repuestos</h2><p>¿No arranca, pierde fuerza o hace ruido? Mandanos el modelo y un video por WhatsApp. Nosotros gestionamos la reparación con el servicio técnico y te avisamos cada paso.</p>
    <div class="acciones"><?php echo abt2_wa('boton', 'Consultar una reparación', null, false, false); ?><a class="boton claro" href="<?php echo esc_url(abt2_rubro('repuestos')); ?>">Ver <?php echo esc_html($abt2_rep ? number_format_i18n($abt2_rep->count) : ''); ?> repuestos</a></div></div>
  <div class="respaldo-garantia"><b>6</b><h2>meses de garantía</h2><p>En equipos nuevos de todas las marcas, por fallas de fabricación. Guardá la factura: es tu comprobante.</p></div>
</section>

<?php echo abt2_seccion_rubro('taller', 'naranja', 'derecha'); ?>

<?php if ($abt2_op = array_slice(abt2_opiniones(), 0, 6)) : ?>
<section>
  <div class="titulo"><h2>Lo que dicen quienes compraron</h2><a href="<?php echo esc_url(ABT2_ML); ?>" target="_blank" rel="noopener">Ver la tienda en Mercado Libre</a></div>
  <div class="opiniones"><?php foreach ($abt2_op as $o) { $p = !empty($o['sku']) ? abt2_producto($o['sku']) : null; $e = max(1, min(5, (int) $o['estrellas']));
    echo '<figure><div class="estrellas" role="img" aria-label="' . $e . ' de 5 estrellas">' . str_repeat('★', $e) . '<span>' . str_repeat('★', 5 - $e) . '</span></div><blockquote>' . esc_html($o['texto']) . '</blockquote><figcaption>' . ($p ? '<a href="' . esc_url($p->get_permalink()) . '">' . esc_html($o['producto']) . '</a>' : esc_html($o['producto'])) . '<small>Compra en Mercado Libre' . (!empty($o['fecha']) ? ', ' . esc_html($o['fecha']) : '') . '</small></figcaption></figure>'; } ?></div>
</section>
<?php endif; ?>

<section class="ml">
  <div><h2>También vendemos en Mercado Libre</h2><p>Si preferís comprar ahí, nuestra tienda es ABASTOTOOLS. Pagás con Mercado Pago, seguís el envío desde tu cuenta y tu compra está protegida.</p></div>
  <a class="boton negro" href="<?php echo esc_url(ABT2_ML); ?>" target="_blank" rel="noopener">Ir a la tienda en Mercado Libre</a>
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
