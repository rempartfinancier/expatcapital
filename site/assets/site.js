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
