/* Lot C (I2) : survol et focus synchronisés entre carte SVG, liste et encart. Aucun appel réseau. */
(function () {
  document.querySelectorAll('[data-carte]').forEach(function (bloc) {
    var encart = bloc.querySelector('.carte-i-encart');
    var liens = bloc.querySelectorAll('a[data-zone]');
    var liste = bloc.querySelectorAll('.carte-i-liste a');
    function allumer(zone) {
      liens.forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-zone') === zone); });
      var src = Array.prototype.find.call(liste, function (a) { return a.getAttribute('data-zone') === zone; });
      if (!src || !encart) return;
      encart.textContent = '';
      var t = document.createElement('strong'); t.textContent = src.getAttribute('data-nom');
      var p = document.createElement('p'); p.textContent = src.getAttribute('data-phrase');
      var l = document.createElement('a'); l.href = src.getAttribute('href'); l.textContent = 'Voir la zone ' + src.getAttribute('data-nom');
      encart.appendChild(t); encart.appendChild(p); encart.appendChild(l);
      encart.hidden = false;
    }
    function eteindre() {
      liens.forEach(function (a) { a.classList.remove('on'); });
    }
    liens.forEach(function (a) {
      var z = a.getAttribute('data-zone');
      a.addEventListener('mouseenter', function () { allumer(z); });
      a.addEventListener('focus', function () { allumer(z); });
      a.addEventListener('mouseleave', function () { if (!bloc.contains(document.activeElement) || document.activeElement.tabIndex < 0) eteindre(); });
    });
    bloc.addEventListener('focusout', function (ev) { if (!bloc.contains(ev.relatedTarget)) eteindre(); });
    bloc.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { eteindre(); if (encart) encart.hidden = true; } });
  });
})();
