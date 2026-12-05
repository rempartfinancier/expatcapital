/* Lot G : onglets ARIA (flèches, Début/Fin, tabindex itinérant). Sans JS, tous les panneaux restent visibles. */
(function () {
  "use strict";
  document.querySelectorAll(".onglets").forEach(function (o) {
    var liste = o.querySelector('[role="tablist"]');
    if (!liste) return;
    var tabs = Array.prototype.slice.call(liste.querySelectorAll('[role="tab"]'));
    var pans = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    function choisir(i, focus) {
      tabs.forEach(function (t, j) {
        var s = j === i;
        t.setAttribute("aria-selected", s ? "true" : "false");
        t.tabIndex = s ? 0 : -1;
        if (pans[j]) pans[j].hidden = !s;
      });
      if (focus) tabs[i].focus();
      if (tabs[i].scrollIntoView) { try { tabs[i].scrollIntoView({ block: "nearest", inline: "nearest" }); } catch (e) {} }
    }
    liste.hidden = false;
    o.classList.add("actif");
    var ini = tabs.findIndex(function (t) { return t.getAttribute("aria-selected") === "true"; });
    choisir(ini < 0 ? 0 : ini, false);
    tabs.forEach(function (t, i) { t.addEventListener("click", function () { choisir(i, false); }); });
    liste.addEventListener("keydown", function (ev) {
      var i = tabs.indexOf(document.activeElement), n = tabs.length, k = ev.key;
      if (i < 0) return;
      if (k === "ArrowRight") i = (i + 1) % n;
      else if (k === "ArrowLeft") i = (i - 1 + n) % n;
      else if (k === "Home") i = 0;
      else if (k === "End") i = n - 1;
      else return;
      ev.preventDefault();
      choisir(i, true);
    });
  });
})();
