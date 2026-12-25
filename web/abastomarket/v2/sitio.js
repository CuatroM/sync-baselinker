(function () {
  var quieto = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-escenas]').forEach(function (s) {
    var b = s.querySelectorAll('.tabs button'), e = s.querySelectorAll('.escena');
    b.forEach(function (x, i) {
      x.addEventListener('click', function () {
        b.forEach(function (y, k) { y.setAttribute('aria-pressed', k === i); e[k].hidden = k !== i; });
      });
    });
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
