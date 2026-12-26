(function () {
  var quieto = matchMedia('(prefers-reduced-motion: reduce)');
  /* Banner principal: un rubro con sus productos (2 s cada uno), envíos (10 s) y promo (10 s). En cada vuelta cambia el rubro. */
  document.querySelectorAll('[data-hero]').forEach(function (s) {
    var POR_PIEZA = 2000, POR_LAMINA = 10000;
    var lam = [].slice.call(s.querySelectorAll('.lamina')), bot = [].slice.call(s.querySelectorAll('[data-ir]')), pausa = s.querySelector('[data-pausa]');
    var grupos = bot.map(function (_, g) { return lam.filter(function (l) { return +l.dataset.grupo === g; }); });
    var rubro = 0, grupo = 0, pieza = 0, reloj, vence = 0, resta = 0, frenado = false, encima = false, oculto = document.hidden;
    function piezas() { return [].slice.call(grupos[grupo][grupo ? 0 : rubro].querySelectorAll('.pieza')); }
    function cargar(x) { var i = x && x.querySelector('img[data-src]'); if (i) { i.src = i.dataset.src; i.removeAttribute('data-src'); } }
    function prender(lista, n) { lista.forEach(function (x, i) { x.classList.toggle('activa', i === n); x.inert = i !== n; }); }
    function verPieza(n) { var p = piezas(); pieza = n; prender(p, n); cargar(p[n]); cargar(p[n + 1]); if (!p[n + 1] && grupos[0].length > 1) cargar(grupos[0][(rubro + 1) % grupos[0].length].querySelector('.pieza')); }
    function mostrar(g) {
      grupo = g;
      prender(lam, lam.indexOf(grupos[g][g ? 0 : rubro]));
      if (!g) verPieza(0);
      bot.forEach(function (b, i) {
        b.setAttribute('aria-pressed', i === g); b.classList.remove('corre'); void b.offsetWidth;
        if (i === g) { b.style.setProperty('--dura', (g ? POR_LAMINA : piezas().length * POR_PIEZA) + 'ms'); b.classList.add('corre'); }
      });
      programar(g ? POR_LAMINA : POR_PIEZA);
    }
    function sigue() {
      if (!grupo && pieza + 1 < piezas().length) { verPieza(pieza + 1); programar(POR_PIEZA); return; }
      var g = (grupo + 1) % grupos.length;
      if (!g) rubro = (rubro + 1) % grupos[0].length;
      mostrar(g);
    }
    function parado() { return frenado || encima || oculto; }
    function programar(ms) { clearTimeout(reloj); resta = ms; if (!parado()) { vence = Date.now() + ms; reloj = setTimeout(sigue, ms); } }
    function revisar(antes) {
      var ahora = parado();
      s.classList.toggle('quieta', ahora); s.classList.toggle('pausada', frenado);
      pausa.setAttribute('aria-label', frenado ? 'Reanudar el cambio automático' : 'Pausar el cambio automático');
      if (ahora && !antes) { clearTimeout(reloj); resta = Math.max(200, vence - Date.now()); }
      if (!ahora && antes) programar(resta);
    }
    function cambiar(f) { var antes = parado(); f(); revisar(antes); }
    pausa.addEventListener('click', function () { cambiar(function () { frenado = !frenado; }); });
    bot.forEach(function (b, i) { b.addEventListener('click', function () { if (!i && !grupo) rubro = (rubro + 1) % grupos[0].length; mostrar(i); }); });
    var pila = s.querySelector('.hero-pila');
    pila.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') cambiar(function () { encima = true; }); });
    pila.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') cambiar(function () { encima = false; }); });
    pila.addEventListener('focusin', function (e) { if (e.target.matches(':focus-visible')) cambiar(function () { encima = true; }); });
    pila.addEventListener('focusout', function () { cambiar(function () { encima = false; }); });
    document.addEventListener('visibilitychange', function () { cambiar(function () { oculto = document.hidden; }); });
    frenado = quieto.matches;
    revisar(false);
    mostrar(0);
  });
  document.querySelectorAll('[data-carrusel]').forEach(function (s) {
    var p = s.querySelector('.pista');
    s.querySelectorAll('[data-mover]').forEach(function (x) {
      x.addEventListener('click', function () {
        p.scrollBy({ left: x.dataset.mover * p.clientWidth * 0.8, behavior: quieto.matches ? 'auto' : 'smooth' });
      });
    });
  });
  var a = document.querySelector('.pildoras [aria-current]');
  if (a) a.parentNode.scrollLeft = a.offsetLeft - a.parentNode.offsetLeft - 12;
})();
