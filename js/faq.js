/* Lot D : ouverture par ancre, bouton « Tout déplier » (affiché seulement avec JS). */
(function () {
  "use strict";
  var d = document;
  function ouvrir() {
    var id = decodeURIComponent(location.hash.slice(1));
    var n = id && d.getElementById(id);
    if (n && n.matches && n.matches("details.qr")) { n.open = true; n.scrollIntoView(); }
  }
  ouvrir();
  window.addEventListener("hashchange", ouvrir);
  d.querySelectorAll(".faq").forEach(function (f) {
    var o = f.querySelector(".faq-outil"), b = f.querySelector(".faq-tout");
    if (!b) return;
    o.hidden = false;
    b.addEventListener("click", function () {
      var tout = b.getAttribute("aria-pressed") !== "true";
      f.querySelectorAll("details.qr").forEach(function (x) { x.open = tout; });
      b.setAttribute("aria-pressed", tout ? "true" : "false");
      b.textContent = tout ? "Tout replier" : "Tout déplier";
    });
  });
})();
