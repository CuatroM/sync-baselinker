<?php
/**
 * Contenido de la portada. Para cambiar un producto alcanza con cambiar su SKU: la foto, el precio y el enlace salen solos.
 * El orden de cada rubro sale de las publicaciones de Mercado Libre con más visitas; el primero va destacado en color.
 */
if (!defined('ABSPATH')) exit;

const ABT2_ML = 'https://www.mercadolibre.com.ar/pagina/abastotools';
const ABT2_PROMO_HASTA = '2027-03-20';   // último día de la promo de verano: después se deja de mostrar sola

/** rubro => [título del banner principal, bajada, [productos del banner principal: SKU => nombre corto]] */
function abt2_banner_rubros() {
    return [
        'compresores' => ['Compresores para trabajar sin pausa', 'De 24 a 500 litros, para el taller, la obra y la industria.', [
            '69370024#FEMA' => 'Compresor DUCA 3 HP, 100 litros', '69370216#FEMA' => 'Compresor FEMA a correa 3 HP, 180 litros', '69370106#FEMA' => 'Compresor silencioso DUCA 1 HP, 24 litros', '69370226#FEMA' => 'Compresor FEMA a correa 5,5 HP, 500 litros', '69370029#FEMA' => 'Compresor DUCA PRO 3 HP, 180 litros']],
        'construccion' => ['Equipá tu obra de punta a punta', 'Hormigoneras, compactación, corte y terminación.', [
            '69510215#FEMA' => 'Pisonador FEMA con motor de 3 HP', '69510048#FEMA' => 'Hormigonera FEMA de 120 litros', '69379188#FEMA' => 'Excavadora FEMA de 9 HP', '69510412#FEMA' => 'Alisadora de hormigón FEMA 7 HP', '69510158#FEMA' => 'Cortadora de pisos con motor Honda']],
        'campo-y-jardin' => ['Máquinas para el campo y el jardín', 'Motocultivadores, tractores, desmalezadoras y cortacésped.', [
            '69378980#FEMA' => 'Motocultivador FEMA 6,5 HP', '69382322#FEMA' => 'Tractor Castel Garden 11,5 HP', '69382221#FEMA' => 'Cortacésped Castel Garden 4,5 HP', '69372070#FEMA' => 'Desmalezadora FEMA 43 cc', '69515020#FEMA' => 'Mochila pulverizadora a batería, 20 litros']],
        'taller' => ['El taller completo, en un solo lugar', 'Tornos, prensas, taladros, elevación y organización.', [
            '69330160#FEMA' => 'Taladro de pie FEMA 1500 W', '69350220#FEMA' => 'Sensitiva DUCA 355 mm, 1850 W', '69354736#FEMA' => 'Gabinete Vanguard de 8 cajones', '69381830#FEMA' => 'Soldadora DUCA MIG, MMA y TIG 200 A', '69351070#FEMA' => 'Aspiradora industrial de 60 litros']],
        'energia-y-generadores' => ['Energía donde la necesites', 'Generadores y motores nafteros, diésel e inverter.', [
            '69380560#FEMA' => 'Generador FEMA 1200 W', '69380580#FEMA' => 'Generador FEMA 6,5 kW, 16 HP', '69380331#FEMA' => 'Generador inverter portátil', '69366121#FEMA' => 'Motor FEMA 7 HP', '69380466#FEMA' => 'Grupo electrógeno insonorizado 30 kVA']],
    ];
}

/** Secciones por rubro: [slug, título del banner horizontal, bajada, SKU de la foto del banner, productos SKU => nombre corto] */
function abt2_secciones() {
    return [
        'compresores' => ['Aire comprimido para cada trabajo', 'Compresores, clavadoras y equipos para pintar', '69370213#FEMA', [
            '69370216#FEMA' => 'Compresor a correa FEMA 3 HP, 180 litros, monofásico', '69370213#FEMA' => 'Compresor a correa 3 HP, 120 litros, 220 V', '69370217#FEMA' => 'Compresor a correa FEMA 3 HP, 180 litros, trifásico', '69370029#FEMA' => 'Compresor DUCA PRO 3 HP, 180 litros, 220 V', '69370024#FEMA' => 'Compresor DUCA 3 HP, 100 litros, 220 V', '800060#FEMA' => 'Clavadora neumática industrial', '80035220#FEMA' => 'Máquina eléctrica para pintar 470 W']],
        'construccion' => ['De la zanja a la terminación', 'Máquinas para excavar, compactar, mezclar y alisar', '69510412#FEMA', [
            'F126#FEMA' => 'Zanjadora FEMA con motor Honda 5,5 HP, 50 cm de profundidad', '69510504#FEMA' => 'Fratacho de 1,22 m con altura regulable', '69502230-1#FEMA' => 'Carretilla FEMA doble rueda, 150 kg', '69379188#FEMA' => 'Excavadora FEMA de 9 HP', '69501132#FEMA' => 'Andamio y escalera de aluminio 3 en 1', '69510058#FEMA' => 'Hormigonera FEMA de 200 litros, 800 W', '69510536#FEMA' => 'Regla vibratoria de 2 m con motor GX35']],
        'campo-y-jardin' => ['Tierra, pasto y monte, bajo control', 'Todo para preparar, cortar y fumigar', '69382322#FEMA', [
            '69382026#FEMA' => 'Cortacésped Castel Garden 4 HP con tracción y bolsa', '69378916#FEMA' => 'Motocultivador FEMA 7 HP, ancho 90 cm', '69372250#FEMA' => 'Desmalezadora FEMA de dos ruedas, 52 cc', '69382221#FEMA' => 'Cortacésped Castel Garden 4,5 HP con tracción', '69378980#FEMA' => 'Motocultivador FEMA 6,5 HP, ancho 50 cm', '69372070#FEMA' => 'Desmalezadora FEMA 415, 43 cc', '69515020#FEMA' => 'Mochila pulverizadora a batería, 20 litros']],
        'taller' => ['Un taller que rinde todos los días', 'Perforado, prensado, corte y orden', '69354736#FEMA', [
            '69550178#FEMA' => 'Torno paralelo de 700 mm entre puntas, 750 W', '69354518#FEMA' => 'Caja de herramientas de chapa, tipo fuelle', '69330132#FEMA' => 'Taladro de pie FEMA 550 W, 16 velocidades', '69504160#FEMA' => 'Prensa hidráulica de 20 toneladas', '69550155#FEMA' => 'Torno paralelo de 400 mm entre puntas', '69503328#FEMA' => 'Desarmadora de cubiertas, 12 a 24 pulgadas', '69350220#FEMA' => 'Sensitiva 355 mm, 1850 W']],
    ];
}

/** Opiniones reales de compradores: ['texto' =>, 'estrellas' =>, 'producto' =>, 'sku' =>, 'fecha' =>]. Si no hay, la sección no se muestra. */
function abt2_opiniones() {
    $f = __DIR__ . '/opiniones.json';
    $o = is_file($f) ? json_decode((string) file_get_contents($f), true) : [];
    return is_array($o) ? $o : [];
}

function abt2_promo_vigente() { return current_time('Y-m-d') <= ABT2_PROMO_HASTA; }
