/* capitalexpat : widget Cal.com (même compte et même composant que CalWidget.tsx de rempartfinancier, adapté en JS) */
(function () {
  "use strict";

  var CAL_LINK = "rempartfinancier/30min";   // compte Cal.com unique
  var CAL_NAMESPACE = "30min";
  var SITE_SLUG = "capitalexpat";              // seul paramètre propre à ce site

  // Pousse la conversion dans le dataLayer (mesure)
  function mesurerReservation() {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: "generate_lead", lead_source: "cal_booking" });
  }

  function demarrerCal(conteneur) {
    var params = new URLSearchParams();
    // Attribution : le webhook Cal.com du CRM lit metadata[site] et metadata[page]
    params.set("metadata[site]", SITE_SLUG);
    params.set("metadata[page]", window.location.pathname);
    var calLink = CAL_LINK + "?" + params.toString();
    var id = conteneur.id;

    // Snippet officiel d'embed Cal.com, gardé tel quel (file d'attente interne)
    var code = '(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if(typeof namespace === "string"){cal.ns[namespace] = cal.ns[namespace] || api;p(cal.ns[namespace], ar);p(cal, ["initNamespace", namespace]);} else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");' +
      'Cal("init", "' + CAL_NAMESPACE + '", {origin:"https://cal.com"});' +
      'Cal.ns["' + CAL_NAMESPACE + '"]("inline", { elementOrSelector: "#' + id + '", config: { "layout": "month_view" }, calLink: ' + JSON.stringify(calLink) + ' });' +
      'Cal.ns["' + CAL_NAMESPACE + '"]("ui", {"hideEventTypeDetails": false, "layout": "month_view"});' +
      'Cal.ns["' + CAL_NAMESPACE + '"]("on", {action: "bookingSuccessful", callback: function () { window.dispatchEvent(new CustomEvent("cal:bookingSuccessful")); }});';

    var script = document.createElement("script");
    script.type = "text/javascript";
    script.text = code;
    document.body.appendChild(script);
    window.addEventListener("cal:bookingSuccessful", mesurerReservation);
  }

  /* Diagnostic interactif : une question, des réponses qui renvoient vers le bon sujet */
  function initDiagnostic(bloc) {
    var donnees;
    try { donnees = JSON.parse(bloc.getAttribute("data-diagnostic")); } catch (e) { return; }
    var zoneOptions = bloc.querySelector(".quiz-options");
    var zoneResultat = bloc.querySelector(".quiz-resultat");
    if (!zoneOptions || !zoneResultat || !donnees) return;
    zoneOptions.innerHTML = "";
    donnees.options.forEach(function (option) {
      var bouton = document.createElement("button");
      bouton.type = "button";
      bouton.className = "quiz-option";
      bouton.setAttribute("aria-pressed", "false");
      bouton.textContent = option.libelle;
      bouton.addEventListener("click", function () {
        zoneOptions.querySelectorAll(".quiz-option").forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
        bouton.setAttribute("aria-pressed", "true");
        zoneResultat.innerHTML = "<p>" + option.resultat + "</p>";
        zoneResultat.classList.add("visible");
      });
      zoneOptions.appendChild(bouton);
    });
  }

  /* Bannière d'information cookies : mémorisée localement, sans suivi publicitaire */
  function initBandeauCookies() {
    var bandeau = document.getElementById("bandeau-cookies");
    var bouton = document.getElementById("accepter-cookies");
    if (!bandeau || !bouton) return;
    var deja = false;
    try { deja = window.localStorage.getItem("capitalexpat-cookies") === "ok"; } catch (e) { deja = false; }
    if (!deja) bandeau.hidden = false;
    bouton.addEventListener("click", function () {
      try { window.localStorage.setItem("capitalexpat-cookies", "ok"); } catch (e) { /* navigation privée : on masque seulement */ }
      bandeau.hidden = true;
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("[data-diagnostic]").forEach(initDiagnostic);
    initBandeauCookies();
    var conteneur = document.getElementById("cal-contact");
    if (conteneur) {
      demarrerCal(conteneur);
    }
  });
})();
