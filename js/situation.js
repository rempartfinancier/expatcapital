/* Sélecteur « Ma situation » : aucun appel réseau, rien d'enregistré, aucun événement de suivi. */
(function () {
  var s = document.getElementById('situation'); if (!s) return;
  var d = s.querySelector('#sit-donnees'), f = s.querySelector('.sit-form'),
      r = s.querySelector('.sit-resultat'), l = s.querySelector('.sit-liens');
  if (!d || !f || !r) return;
  var data; try { data = JSON.parse(d.textContent); } catch (x) { return; }
  if (l) l.hidden = true;
  f.hidden = false;
  f.addEventListener('change', function (ev) {
    var k = ev.target && ev.target.value, p = data[k]; if (!p) return;
    var h = document.createElement('p'), o = document.createElement('ol');
    h.textContent = 'À lire dans cet ordre :';
    p.forEach(function (x) {
      var li = document.createElement('li'), a = document.createElement('a');
      a.href = x.u; a.textContent = x.t; li.appendChild(a); o.appendChild(li);
    });
    r.textContent = ''; r.appendChild(h); r.appendChild(o);
    r.focus({ preventScroll: true });
  });
})();
