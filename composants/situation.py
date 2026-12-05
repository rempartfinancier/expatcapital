"""Lot E (I3) : sélecteur « Ma situation » (accueil). Aucun montant, aucun appel réseau, rien d'enregistré.
Sans JS : chaque choix est un lien vers la page d'accompagnement. Avec JS (js/situation.js) : boutons radio,
puis liste de pages à lire annoncée dans une région aria-live."""
import json
from html import escape as e

SITUATIONS = [
    ("depart", "Je prépare mon départ", "/accompagnement/avant-le-depart/", [
        ("Avant le départ : l'ordre des décisions", "/accompagnement/avant-le-depart/"),
        ("Cesser d'être résident fiscal français", "/fiscalite-residence/residence-fiscale-cesser-residence-francaise/"),
        ("L'exit tax", "/fiscalite-residence/exit-tax-expatriation/")]),
    ("installe", "Je vis déjà à l'étranger", "/accompagnement/deja-installe/", [
        ("Déjà installé : faire le point", "/accompagnement/deja-installe/"),
        ("Déclarer ses comptes et contrats à l'étranger", "/fiscalite-residence/declarer-comptes-contrats-etranger/"),
        ("Assurance santé internationale", "/assurances-rapatriement/assurance-sante-internationale/")]),
    ("retour", "Je prépare mon retour", "/fiscalite-residence/retour-en-france-fiscal-patrimonial/", [
        ("Retour en France : fiscalité et patrimoine", "/fiscalite-residence/retour-en-france-fiscal-patrimonial/"),
        ("Votre statut fiscal en France", "/fiscalite-residence/non-resident-fiscal-france/"),
        ("L'assurance vie après un départ", "/epargne-investissement/assurance-vie-apres-depart/")]),
    ("epargne", "Je cherche un point sur l'épargne", "/epargne-investissement/", [
        ("Épargne et investissement : vue d'ensemble", "/epargne-investissement/"),
        ("L'assurance vie après un départ", "/epargne-investissement/assurance-vie-apres-depart/"),
        ("Garder son compte en banque française", "/epargne-investissement/banque-francaise-non-resident/")]),
]


def situation_selecteur():
    liens = "".join(f'<li><a href="{e(u)}">{e(t)}</a></li>' for _, t, u, _ in SITUATIONS)
    radios = "".join(
        f'<div class="sit-choix"><input type="radio" name="situation" id="sit-{k}" value="{k}">'
        f'<label for="sit-{k}">{e(t)}</label></div>' for k, t, _, _ in SITUATIONS)
    data = {k: [{"t": t, "u": u} for t, u in pages] for k, _, _, pages in SITUATIONS}
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return (
        '<section class="conteneur bloc situation" id="situation" aria-labelledby="sit-titre">'
        '<h2 id="sit-titre">Ma situation</h2>'
        '<ul class="sit-liens">' + liens + '</ul>'
        '<form class="sit-form" hidden><fieldset><legend>Où en êtes-vous ?</legend>' + radios + '</fieldset></form>'
        '<div class="sit-resultat" role="region" aria-live="polite" aria-labelledby="sit-titre" tabindex="-1"></div>'
        f'<script type="application/json" id="sit-donnees">{js}</script>'
        '</section>')
