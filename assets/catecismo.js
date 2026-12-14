/* Índice del catecismo: filtra por número o palabra (sin tener en cuenta tildes),
   deja la pregunta actual a la vista y en el móvil empieza plegado. */
(function () {
  var caja = document.querySelector('[data-cat-buscar]');
  var lista = document.querySelector('[data-cat-lista]');
  if (!caja || !lista) return;
  var vacio = document.querySelector('[data-cat-vacio]');
  var plegable = document.querySelector('.cat-desplegar');
  var movil = window.matchMedia('(max-width: 900px)');
  if (plegable && movil.matches) plegable.removeAttribute('open');

  var limpiar = function (t) {
    return t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  };
  var items = Array.prototype.slice.call(lista.querySelectorAll('li'));
  items.forEach(function (li) { li._t = limpiar(li.getAttribute('data-texto') || ''); });

  caja.addEventListener('input', function () {
    var q = limpiar(caja.value.trim());
    var vistos = 0;
    items.forEach(function (li) {
      var n = li._t.split(' ')[0];
      var ok = !q || (/^\d+$/.test(q) ? n.indexOf(q) === 0 : li._t.indexOf(q) !== -1);
      li.hidden = !ok;
      if (ok) vistos++;
    });
    if (vacio) vacio.hidden = vistos > 0;
  });

  var actual = lista.querySelector('[aria-current]');
  if (actual && !movil.matches) {
    lista.scrollTop = actual.parentNode.offsetTop - lista.clientHeight / 2 + 24;
  }
})();
