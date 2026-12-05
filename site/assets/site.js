/* Expat Capital : menus et calendrier. Aucun suivi, aucun cookie. */
(function () {
  "use strict";
  var d = document;

  // Un seul menu déroulant ouvert à la fois ; Échap ou clic ailleurs le referme.
  function fermer(sauf) {
    d.querySelectorAll(".deroule[open],.menu-mobile[open]").forEach(function (n) { if (n !== sauf) n.removeAttribute("open"); });
  }
  d.addEventListener("click", function (ev) {
    var s = ev.target.closest && ev.target.closest(".deroule,.menu-mobile");
    fermer(s);
  });
  d.addEventListener("keydown", function (ev) { if (ev.key === "Escape") fermer(null); });

  // Sommaire d'article : replié sur téléphone, ouvert dans la marge sur grand écran.
  var som = d.querySelector(".sommaire details");
  if (som && window.matchMedia("(max-width:1099px)").matches) som.removeAttribute("open");

  // Calendrier Cal.com : chargé seulement au clic sur « Afficher le calendrier ».
  var b = d.querySelector("[data-cal]");
  if (!b) return;
  b.addEventListener("click", function () {
    var box = d.getElementById("cal-contact");
    var lien = "rempartfinancier/30min?metadata[site]=expatcapital&metadata[page]=" + encodeURIComponent(location.pathname);
    box.textContent = "";
    box.classList.add("actif");
    (function (C, A, L) {
      var p = function (a, ar) { a.q.push(ar); };
      C.Cal = C.Cal || function () {
        var cal = C.Cal, ar = arguments;
        if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; }
        if (ar[0] === L) {
          var api = function () { p(api, arguments); }, n = ar[1];
          api.q = api.q || [];
          if (typeof n === "string") { cal.ns[n] = cal.ns[n] || api; p(cal.ns[n], ar); p(cal, ["initNamespace", n]); } else p(cal, ar);
          return;
        }
        p(cal, ar);
      };
    })(window, "https://app.cal.com/embed/embed.js", "init");
    Cal("init", "30min", { origin: "https://cal.com" });
    Cal.ns["30min"]("inline", { elementOrSelector: "#cal-contact", config: { layout: "month_view" }, calLink: lien });
    Cal.ns["30min"]("ui", { hideEventTypeDetails: false, layout: "month_view" });
    // Trace locale de la réservation, sans identifiant.
    Cal.ns["30min"]("on", { action: "bookingSuccessful", callback: function () {
      (window.dataLayer = window.dataLayer || []).push({ event: "generate_lead", lead_source: "cal_booking" });
    } });
  });
})();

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
