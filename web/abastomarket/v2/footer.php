</main>
<footer class="pie"><div class="caja">
  <div><span class="sello"><img src="<?php echo esc_url(get_template_directory_uri()); ?>/img/logo.svg" width="338" height="400" alt="Abasto Market"></span><p>Equipos y herramientas para obra, taller y campo.</p></div>
  <div><h2>Rubros</h2><ul><?php foreach (['herramientas-electricas' => 'Herramientas eléctricas', 'herramientas-manuales' => 'Herramientas manuales', 'construccion' => 'Construcción', 'compresores' => 'Compresores', 'soldadura' => 'Soldadura', 'repuestos' => 'Repuestos'] as $s => $n) echo '<li><a href="' . esc_url(abt2_rubro($s)) . '">' . esc_html($n) . '</a></li>'; ?><li><a href="<?php echo esc_url(abt2_tienda()); ?>">Ver todos</a></li></ul></div>
  <div><h2>Ayuda</h2><ul>
    <li><a href="<?php echo esc_url(home_url('/como-comprar/')); ?>">Cómo comprar</a></li>
    <li><a href="<?php echo esc_url(home_url('/contacto/')); ?>">Contacto</a></li>
    <li><a href="<?php echo esc_url(abt_link_wa()); ?>" target="_blank" rel="noopener">WhatsApp <?php echo esc_html(ABT_WHATSAPP_VISIBLE); ?></a></li></ul></div>
</div></footer>
<?php wp_footer(); ?>
</body></html>
