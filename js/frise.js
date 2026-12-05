/* Lot F : frise du retour. Boutons réels, aria-expanded/aria-controls. Desktop : une étape ouverte à la fois. */
(function () {
  var f = document.querySelector('.frise-retour');
  if (!f) return;
  var bts = [].slice.call(f.querySelectorAll('.frise-bt'));
  var mq = window.matchMedia('(min-width:56rem)');
  function etat(b, ouvert) {
    b.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
    document.getElementById(b.getAttribute('aria-controls')).hidden = !ouvert;
  }
  f.setAttribute('data-js', '');
  bts.forEach(function (b, i) {
    etat(b, i === 0);
    b.addEventListener('click', function () {
      var ouvrir = b.getAttribute('aria-expanded') !== 'true';
      if (mq.matches && ouvrir) bts.forEach(function (o) { etat(o, false); });
      etat(b, ouvrir);
    });
  });
  var cb = function () {
    if (!mq.matches) return;
    var ouverts = bts.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; });
    bts.forEach(function (b) { etat(b, b === (ouverts[0] || bts[0])); });
  };
  if (mq.addEventListener) mq.addEventListener('change', cb); else mq.addListener(cb);
  cb();
  window.addEventListener('beforeprint', function () { bts.forEach(function (b) { etat(b, true); }); });
})();
