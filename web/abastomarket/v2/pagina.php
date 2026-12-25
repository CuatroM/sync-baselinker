<?php require __DIR__ . '/header.php'; ?>
<div class="hoja">
<?php if (have_posts() && !is_404()) : while (have_posts()) : the_post(); ?>
  <h1><?php the_title(); ?></h1><?php the_content(); ?>
<?php endwhile; else : ?>
  <h1>No encontramos esa página</h1><p>Buscá el producto por nombre o código en el buscador de arriba, o escribinos.</p><?php echo abt2_wa('boton', 'Consultar por WhatsApp'); ?>
<?php endif; ?>
</div>
<?php require __DIR__ . '/footer.php';
