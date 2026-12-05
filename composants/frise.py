"""Lot F (I6) : frise dépliable du retour en France. Étapes tirées de
contenu/themes/fiscalite-residence/retour-en-france-fiscal-patrimonial.md.
Sans JS : tout est déroulé (js/frise.js masque les panneaux). Appel : frise_retour()."""

ETAPES = [
    ("Douze mois avant", "Faites l'inventaire de ce que vous avez constitué à l'étranger : retraite privée, comptes, titres, assurance-vie, immobilier. Notez le traitement de chaque produit dans le pays quitté et en France. Interrogez votre administration locale sur un éventuel impôt de départ."),
    ("Six mois avant", "Prenez les décisions qui sont plus simples depuis le pays quitté : clôture ou transfert d'un compte, vente d'un bien si vous l'avez décidée, rachat ou conservation d'un contrat. Demandez les relevés de carrière et de cotisations de retraite dans chaque pays."),
    ("Trois mois avant", "Fixez la date d'arrivée et le logement. Demandez par écrit à la caisse d'assurance maladie française la date de reprise de vos droits. Prévoyez la couverture de transition. Rassemblez les justificatifs : fin de bail, fin de contrat, attestation de résidence fiscale du pays quitté si elle existe."),
    ("Le jour du retour", "Notez la date, conservez les preuves, mettez à jour votre adresse auprès de vos banques et de vos organismes. Ouvrez, si besoin, un compte bancaire en France."),
    ("Les trois premiers mois", "Déclarez votre arrivée aux services concernés, affiliez-vous à la sécurité sociale, inscrivez les enfants. Ouvrez votre espace sur impots.gouv.fr et indiquez votre nouvelle situation. Vérifiez l'effet du retour sur vos contrats d'assurance et de prévoyance."),
    ("Le printemps suivant", "Déposez la déclaration de revenus française de l'année du retour, avec les revenus de la seconde période, et déclarez les comptes et contrats à l'étranger que vous conservez. Déposez la déclaration du pays quitté, pour la première période."),
    ("Douze mois après", "Faites le point sur la première année : impôt payé dans chaque pays, crédits d'impôt demandés, produits étrangers conservés ou clôturés. Actualisez votre testament, vos clauses bénéficiaires et votre régime matrimonial."),
]


def frise_retour(etapes=None):
    out = ""
    for i, (titre, texte) in enumerate(etapes or ETAPES, 1):
        pid = f"frise-p{i}"
        out += (f'<li class="frise-etape"><h3 class="frise-titre">'
                f'<button type="button" class="frise-bt" aria-expanded="true" aria-controls="{pid}">'
                f'<span class="frise-point" aria-hidden="true"></span><span class="frise-lib">{titre}</span></button></h3>'
                f'<div class="frise-panneau" id="{pid}" role="region" aria-label="{titre}"><p>{texte}</p></div></li>')
    return f'<ol class="frise-retour">{out}</ol>'
