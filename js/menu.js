/* Lot B : Échap referme le menu ouvert et rend le focus au bouton ; aria-expanded synchronisé. */
(function () {
  "use strict";
  var d = document;
  function sync(det) { var s = det.querySelector("summary"); if (s) s.setAttribute("aria-expanded", det.open ? "true" : "false"); }
  var menus = d.querySelectorAll(".deroule");
  menus.forEach(function (det) {
    sync(det);
    det.addEventListener("toggle", function () { sync(det); });
  });
  d.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    var ouvert = d.querySelector(".deroule[open],.menu-mobile[open]");
    if (!ouvert) return;
    var s = ouvert.querySelector("summary");
    ouvert.removeAttribute("open");
    if (s) s.focus();
  }, true); // phase de capture : passe avant le gestionnaire d'Échap de site.js
  // Le focus qui quitte le panneau (Tab au-delà du dernier lien) le referme.
  d.addEventListener("focusin", function (ev) {
    d.querySelectorAll(".deroule[open]").forEach(function (det) { if (!det.contains(ev.target)) det.removeAttribute("open"); });
  });
})();
