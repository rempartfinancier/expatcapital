# Relecture finale : pages, parcours, hubs et zones

Branche `refonte-site`, relecture du 4 décembre 2026. Périmètre : `contenu/pages/*.md` (7), `contenu/themes/parcours/*.md` (2), `contenu/themes/*/index.md` (5 hubs), `contenu/zones/index.md` et `contenu/zones/*/index.md` (6 zones), lus avec `gabarits.py` et le rendu actuel de `site/`. Aucun fichier modifié hors de ce rapport.

## Contrôles mécaniques (21 fichiers)

| Contrôle | Résultat |
|---|---|
| Tirets cadratins et demi-cadratins | Aucun |
| Liste noire (SPEC 7), « Capital Expat », tutoiement, « gratuit » appliqué à l'appel | Aucun (« gratuitement » n'apparaît que pour le médiateur, mentions légales l.41 : conforme) |
| Mention de Le Rempart Financier | Aucune |
| `title` ≤ 60 caractères, `description` 140 à 160 | Tous conformes (P02 à 60 pile, hub assurances à 159) |
| Liens internes (420 liens : Markdown et lignes `- /url/` des rubriques) | Tous visent une `url:` existante dans `contenu/` ; ancres `#tarifs`, `#parcours`, `#rendez-vous` et `#<theme>` des zones générées |
| Hébergeur (décision 3) | « [à compléter] » dans les mentions légales (l.48) et la confidentialité (l.37) : conforme |
| Appel de 30 minutes (décision 2) | Jamais dit gratuit ; « sans engagement » ; prix « [à compléter] » (accompagnement l.103 et l.144) : conforme |
| Placement de contrats par le cabinet (décision 1) | Aucune phrase ne le dit ; mise en œuvre « confiée à des partenaires habilités » avec « [statut à confirmer] » ; commission décrite comme versée lors d'une souscription par un partenaire habilité : conforme |
| Paraguay | Absent de toutes les pages publiques du périmètre ; « dix guides » partout ; `contenu/zones/amerique-latine/` contient bien 10 guides, Paraguay dans `contenu/archive/` |
| Volumétrie annoncée dans `/zones/` | Europe 29, Amérique latine 10, Afrique 13, Asie-Pacifique 8, Moyen-Orient 9 : exact. Amérique du Nord : faux (voir B1) |

Affirmations chiffrées vérifiées contre les guides et articles, sans écart : règlement 650/2012 (articles 21 et 22, Danemark et Irlande), convention franco-colombienne (en vigueur au 1er janvier 2022), convention France-Chili 2004 et accord de sécurité sociale 2001, absence de convention avec l'Uruguay (accord de 2010), dollar en Équateur depuis 2000, Panama territorial, convention franco-américaine de 1978 (successions) et de 1994 (revenu), carence de trois mois au Québec et entente France-Québec, LAMal sous trois mois et annonce sous 14 jours en Suisse, fin du régime RNH au Portugal, Sénégal (un million de francs CFA), Afrique du Sud (déclaration en ligne au 1er juillet 2026), convention Kenya (2007, en vigueur 2010), convention de succession franco-tunisienne de 1973, Thaïlande (30 jours, revenus rapatriés depuis 2024), Singapour, Hong Kong, Japon (accord limité aux pensions), Australie (aucune convention de sécurité sociale), PEA conservable (sauf ETNC), fin de la convention franco-suisse sur les successions au 1er janvier 2015 (`zones/europe/suisse.md` l.87).

---

## contenu/pages/accueil.md

**B2. accueil.md:41-49 · bloquant.** Le texte annonce « Cinq étapes » (appel, bilan, plan, mise en œuvre, suivi annuel), comme `/accompagnement/`. Le gabarit (`gabarits.py` l.505-511) affiche plus bas sur la même page « L'offre en quatre étapes » (mise en œuvre et suivi fusionnés). Le visiteur lit deux offres différentes sur la page d'accueil.
Correction : supprimer la section « Comment nous travaillons » du Markdown, puisque le gabarit l'affiche déjà, et garder seulement la phrase « Rien ne démarre sans votre accord écrit. Les honoraires sont annoncés par écrit avant tout engagement (grille : [à compléter], voir les tarifs). » dans la section « Ce que nous ne faisons pas ». Dans `gabarits.py`, passer la frise à cinq jalons (« Mise en œuvre » : « Vous décidez et signez. Nous préparons et suivons chaque action. » ; « Suivi annuel » : « Un point par an, ou plus tôt si votre situation change. ») et le titre à « L'offre en cinq étapes ».

**accueil.md:23-35 · important (doublon avec le gabarit).** « Comment ce site est organisé » liste les cinq thèmes et les six zones. Le gabarit affiche juste après « Cinq thèmes, dans l'ordre où ils se posent » (avec pictogrammes et articles), puis « Six zones, à égalité ». Les libellés divergent aussi : « Épargne, investissement et retraite » et « Assurances de personnes et rapatriement » ici, « Épargne et investissement » et « Assurances et rapatriement » dans le gabarit.
Correction : supprimer la section l.23-35. Si une phrase doit rester, garder uniquement : « Le site classe d'abord par sujet, parce qu'un même sujet se pose dans tous les pays ; chaque article indique ensuite ce qui change selon l'endroit où vous vivez. »

**accueil.md:59 · mineur (doublon avec le CTA).** Le dernier paragraphe redit le bloc CTA du gabarit (appel de 30 minutes, téléphone). Correction : ne garder que la partie utile, « Pour préparer l'appel, notez votre pays de résidence, votre situation familiale et professionnelle, et la question qui vous préoccupe le plus. Aucun document n'est à envoyer avant. »

**accueil.md:12 · mineur.** Le sur-titre « Français de l'étranger : six zones, un seul interlocuteur » répète l'annotation du gabarit (« six zones, cinq thèmes, un seul interlocuteur »), placée dans le même hero. Correction : sur-titre « Français de l'étranger ».

**accueil.md:11 · mineur, sans correction obligatoire.** « Faire fructifier » est la promesse choisie (commit 2a72b3d). Elle reste acceptable parce que la page dit plus bas « Nous ne promettons aucun rendement ». Ne pas raccourcir cette dernière phrase.

## contenu/pages/accompagnement.md

**accompagnement.md:145-146 · important (contradiction).** « Puis-je ne commander que le bilan ? Vous décidez à l'issue du bilan de poursuivre ou non. La possibilité de ne commander que le bilan est [à compléter]. » La première phrase répond oui, la seconde dit que ce n'est pas décidé ; l.109 parle déjà de « le bilan seul, ou la chaîne complète ».
Correction : « La possibilité de ne commander que le bilan, et son prix, sont [à compléter]. » et, l.109, remplacer « (le bilan seul, ou la chaîne complète) » par « (le nombre d'étapes retenues) ».

**accompagnement.md:93 · important (décision 1 de la suite des relectures).** La décision présente « le cabinet » comme partenaire habilité avec « [statut à confirmer] » ; la page présente les partenaires comme des tiers et ne donne pas le statut du cabinet lui-même. Ce n'est pas une infraction aux décisions (aucune phrase ne dit que le cabinet place des contrats), mais la formulation de la décision est ambiguë. À trancher par Alexandre. Correction minimale : ajouter avant la phrase actuelle « Statut du cabinet : [statut à confirmer]. »

**accompagnement.md:155-157 · mineur (doublon).** « Comment commencer ? » est suivi du CTA de `page_simple` qui dit la même chose. Correction : garder la section (elle ajoute la liste de préparation) et retirer « Réservez un appel visio de 30 minutes » pour commencer par « Avant l'appel, préparez trois informations : … ».

**Gabarit, CTA de toutes les pages (`gabarits.py` l.255) · important (hors Markdown, signalé car il s'affiche sur chaque page du périmètre).** « Un appel de 30 minutes en visio : vous repartez avec les points à traiter, dans l'ordre. » Cette phrase promet un résultat de l'appel, alors que contact.md l.31 dit « Aucune solution n'est avancée avant qu'un bilan ait été réalisé ». Correction : « Un appel de 30 minutes en visio, sans engagement : nous vous disons si nous pouvons vous aider, et par quoi commencer. »

## contenu/pages/a-propos.md

**B3. a-propos.md:36 · bloquant (affirmation inexacte).** « Chaque page porte sa date de dernière vérification. » Seuls les articles, guides et fiches affichent « Mis à jour le » (`_meta`, `gabarits.py` l.391). Les pages institutionnelles, les hubs et les zones n'affichent aucune date, et une date de mise à jour n'est pas une date de vérification.
Correction : « Chaque article et chaque guide indique sa date de mise à jour. »

**a-propos.md:20 et 24 · mineur (statut).** Le statut réglementé du cabinet est marqué « [à compléter] ». Pour suivre la décision 1 de la suite des relectures : « Statuts réglementés : [statut à confirmer] ; numéros d'immatriculation : [à compléter] ».

**a-propos.md:33 · mineur.** « La grille est décrite à la rubrique tarifs » : la grille n'existe pas encore. Correction : « La structure des tarifs est décrite à la rubrique tarifs ; les montants sont [à compléter]. »

**a-propos.md:14-16 · mineur (répétition).** Le premier paragraphe et la liste des zones et des thèmes reprennent mot pour mot l'accueil, la FAQ et la page zones. Correction : réduire à une phrase et entrer tout de suite dans « Qui est derrière ce site ? », la vraie question de cette page.

## contenu/pages/contact.md

**contact.md:12-14 · mineur (doublon).** La section reprend le bloc `rendez-vous` du gabarit (« Parlons de votre situation en 30 minutes. Un appel en visio, sans engagement. »). Correction : remplacer l.14 par « Décrivez votre situation (départ à préparer, installation déjà faite ou retour en France) : le calendrier de réservation est plus bas. »

Aucun problème de conformité.

## contenu/pages/faq.md

**faq.md:50 · mineur (grammaire).** « Dans les deux cas, elle vous est déclarée par écrit » : « elle » renvoie à la seule commission alors que la phrase vise les deux modes. Correction : « Dans les deux cas, la rémunération vous est annoncée par écrit avant toute signature. »

**faq.md:12-16 · mineur (creux).** L'encadré « À retenir » se contente d'annoncer le sommaire de la page, et « Il est normal de vouloir des réponses précises avant de réserver un appel » ne dit rien. Correction : supprimer l'encadré ; l.16 devient « Si votre question n'y figure pas, posez-la pendant l'appel ou écrivez-nous depuis la page contact. »

**faq.md:22 · mineur.** « Si votre pays n'est pas couvert, nous vous le disons dès le premier appel » : la même phrase figure aussi dans accompagnement.md l.157 et zones/index.md l.41. Une seule occurrence suffit (garder celle de `/zones/`).

## contenu/pages/mentions-legales.md

**B3 (suite). mentions-legales.md:60 · bloquant (affirmation inexacte dans une page légale).** « chaque page porte sa date de dernière vérification » : même problème que dans a-propos.md l.36. Correction : « les articles et guides portent leur date de mise à jour ».

**mentions-legales.md:31 · mineur (statut).** « Statuts exercés : [à compléter] » : écrire « Statuts exercés : [statut à confirmer] », comme l.35 et la décision 1.

L'hébergeur reste « [à compléter] » : conforme à la décision 3. Aucun lien avec Le Rempart Financier : conforme.

## contenu/pages/confidentialite.md

**confidentialite.md:21 · important (exactitude).** « le site n'utilise aucun outil de mesure d'audience ». C'est vrai, puisque GTM est retiré. Mais `assets/site.js` l.47 pousse encore `dataLayer.push({event: "generate_lead"})`. Le code est inerte sans GTM et reste conforme à la décision 1 des points ouverts. Il suffira pourtant d'ajouter un jour un script de mesure pour que cette phrase devienne fausse sans que personne s'en aperçoive. Correction côté texte : rien à changer aujourd'hui ; ajouter une note dans DECISIONS.md, ou retirer la ligne de `site.js`.

**confidentialite.md:60 · mineur.** « Date de dernière mise à jour du texte : [à compléter] » alors que l'en-tête porte `maj: 2026-12-04`. Correction : retirer « [à compléter] » et afficher la date au moment de la mise en ligne définitive, ou garder le champ si le texte juridique n'est pas encore validé (à préférer).

Hébergeur « [à compléter] » : conforme.

## contenu/themes/parcours/p01-avant-le-depart.md

Conforme : aucune promesse, exit tax correctement décrite (six des dix années, sursis, seuils « à vérifier »), modes de rémunération présentés sans parti pris, grille « [à compléter] ».

**p01:157 · mineur (excès de prudence).** « par exemple les loyers d'un logement situé en France (à vérifier à la date de publication) » : l'imposition en France des loyers d'un bien français est un principe établi, pas un chiffre. Correction : retirer la parenthèse et garder « Chaque cas se confirme séparément » plus loin.

**p01:172-176 · mineur (doublon).** L'encadré final « note » répète l'avertissement réglementaire du pied de page, et le dernier paragraphe répète le CTA généré. Correction : supprimer l'encadré ; dans l.172, garder « la page accompagnement montre ce que contient chaque étape » et retirer la phrase de réservation.

## contenu/themes/parcours/p02-deja-installe.md

**p02:70-81 et 89-99 · important (hors champ, promesse implicite de service).** Le texte donne le visa et les démarches administratives comme principaux motifs d'appel : « Une démarche bloquée… une administration vous renvoie d'un service à l'autre », « Un conflit ou un litige avec un bailleur », « La date d'échéance de votre titre de séjour » placée en premier élément à préparer, et un « journal de démarche » de 8 lignes. La SPEC (section 1) a retiré la vie pratique du champ, et le cabinet ne traite ni les visas ni les litiges. Le visiteur peut croire le contraire.
Correction : remplacer les deux premières puces l.74-75 par « **Un contrat qui ne suit plus.** Une assurance santé, une prévoyance ou un compte français restreint depuis votre départ. » et « **Une échéance patrimoniale proche.** Un renouvellement de contrat, une première déclaration dans deux pays, un bien à vendre. ». Supprimer la puce « Un conflit ou un litige » (l.79). Dans la liste l.91-95, passer le titre de séjour en dernière position, en le motivant : « (il conditionne votre résidence et certains contrats) ». Réduire le journal de démarche (l.99) à une phrase : « Gardez la date et l'objet de chaque courrier reçu d'une administration ou d'un assureur, et apportez-les à l'appel. »

**p02:42-68 · mineur (incohérence interne).** Le texte annonce « cinq blocs ». Le tableau en compte six (Statut, Fiscalité, Comptes, Protection, Transmission, Documents), la liste détaillée cinq autres (Protection et transmission fusionnées), et l'encadré l.14 encore cinq autres (« résidence, statut, famille, contrats, déclarations »). Correction : dans le tableau, renommer « Protection » et « Transmission » en « Protection et transmission » ; dans l'encadré, écrire « statut, fiscalité, comptes, protection et transmission, documents ».

**p02:114 · mineur.** « C'est souvent le meilleur moment pour régulariser des sujets reportés » : formule commerciale, et « régulariser » laisse entendre une issue favorable. Correction : « Les sujets reportés se traitent dans le même ordre, en commençant par la résidence fiscale. »

## contenu/themes/epargne-investissement/index.md

**epargne-investissement/index.md:13 · important (exactitude et lisibilité).** « un PEA peut être conservé, mais la possibilité de l'alimenter dépend de l'établissement, à vérifier, un revenu… » : les virgules s'enchaînent et l'exception ETNC, centrale dans l'article PEA (l.13 et 22-25), manque. Correction : « Une assurance-vie ouverte en France peut voir ses nouveaux versements restreints. Un PEA se conserve, sauf départ vers un État ou territoire non coopératif, et les nouveaux versements dépendent de l'établissement. Un revenu en monnaie locale rend l'euro moins évident, et le bien resté en France demande une décision. »

**epargne-investissement/index.md:94 · mineur.** Sénégal : l'article précise que la déclaration des devises vise le non-résident qui entre dans le pays. Correction : « … des devises au-delà d'un million de francs CFA se déclarent à l'entrée pour un non-résident. »

**Hubs, rubrique « Ce que ce thème change selon la zone » (les cinq hubs) · mineur (doublon avec le gabarit).** Le tableau à six lignes, chacune avec son lien vers la zone, est suivi par la bande générée « Selon votre zone », qui contient les mêmes six liens. Correction : garder le tableau (il apporte du contenu) et retirer la bande dans `page_hub`, ou au minimum son paragraphe « Les règles varient d'un pays à l'autre ».

## contenu/themes/protection-prevoyance/index.md

Conforme. Les affirmations par zone (Luxembourg, Suisse, Québec, Arabie saoudite, Cleiss et Singapour, Australie, Thaïlande, accord franco-japonais) correspondent aux guides.

**protection-prevoyance/index.md:13 · mineur.** « vous perdez souvent des protections que vous ne voyiez pas » : formule juste, mais « souvent » affaiblit. Correction : « vous perdez des protections que vous ne voyiez pas, si elles venaient de votre employeur ou du régime français : … ».

## contenu/themes/assurances-rapatriement/index.md

Conforme. LAMal, contribution de santé britannique, carence québécoise avec exemption, Medicare selon le visa, Émirats et SGK correspondent aux guides. Aucune promesse de couverture.

**assurances-rapatriement/index.md:59 · mineur (creux).** Afrique : « La couverture locale est inégale et n'a pas toujours pu être confirmée à la source : chaque guide le signale. » La ligne parle du site, pas du lecteur. Correction : « Couverture locale inégale selon le pays ; au Sénégal ou au Maroc, une convention de sécurité sociale existe, ailleurs non : l'assistance et le rapatriement font partie du dossier dès le départ. » (Maroc confirmé par `zones/afrique/maroc.md` l.14 ; pour le Sénégal, vérifier dans le guide avant de l'écrire, sinon citer seulement le Maroc.)

## contenu/themes/transmission-succession/index.md

Conforme. Règlement 650/2012 (Danemark, Irlande), convention franco-américaine de 1978, seuil de l'État de New York, convention franco-tunisienne de 1973, Japon, Singapour, Hong Kong, testaments DIFC et Abou Dhabi : cohérent avec les guides et l'article D02.

**transmission-succession/index.md:63 · important (valeur).** « la Suisse et le Royaume-Uni sont hors de l'Union, donc à vérifier séparément » : vague, alors que le guide Suisse établit un fait décisif. Correction : « … ; la convention franco-suisse sur les successions a pris fin le 1er janvier 2015, ce qui expose à une double imposition ; le Royaume-Uni applique ses propres règles, liées à la durée de résidence. »

## contenu/themes/fiscalite-residence/index.md

**fiscalite-residence/index.md:59 et 61 · important (doublon de lien).** `/amerique-latine/bresil/fiscalite-placements-bresil-residence-france/` figure deux fois dans la rubrique « Ce qui se joue pays par pays » : la même carte s'affiche deux fois. Correction : supprimer l.61.

**fiscalite-residence/index.md:52-57 · mineur.** La rubrique annonce « Résidence fiscale, imposition des revenus et conventions » mais commence par des fiches d'épargne (401(k), gratuity, comptes en devises, franc CFA). Correction : intitulé « Fiches locales : fiscalité des comptes, de l'épargne et des revenus », ou retirer les fiches CFA et Maghreb, déjà présentes dans le hub épargne.

**fiscalite-residence/index.md:76 · important (affirmation non étayée).** « La France a signé une convention fiscale avec la plupart des pays de la zone ». La page zone Moyen-Orient (l.29) nomme les neuf pays, ce qui contredit « la plupart ». Le guide Bahreïn ne mentionne d'ailleurs aucune convention fiscale (seule l'absence de convention de sécurité sociale y figure). Correction : vérifier la convention franco-bahreïnienne sur impots.gouv.fr et la citer dans `zones/moyen-orient/bahrein.md`. Selon le résultat, écrire « avec chacun des neuf pays de la zone » ou retirer Bahreïn de la liste.

**fiscalite-residence/index.md:73 · mineur (forme).** Les parenthèses s'imbriquent : « (… en Floride (Florida Department of Revenue, à vérifier …)) ». Correction : « … pas d'impôt d'État sur le revenu des personnes physiques en Floride, selon le Florida Department of Revenue (à vérifier à la date de publication). »

## contenu/zones/index.md

**B1. zones/index.md:24 · bloquant (fait inexact).** « États-Unis, Canada, et trois États américains » : les guides New York, Californie et Floride ont été fusionnés dans le guide États-Unis (décision 6) et `contenu/zones/amerique-du-nord/` ne contient que deux guides. Correction : « 2 pays (le guide États-Unis traite New York, la Californie et la Floride) ».

**zones/index.md:37 · mineur (creux).** « Le Mexique est dans la zone Amérique latine » : personne ne le cherche ailleurs. Correction : supprimer la puce, ou la remplacer par « **Israël** et la **Turquie** sont dans la zone Moyen-Orient », un cas réellement ambigu (et fusionner avec la puce l.35).

## contenu/zones/europe/index.md

Conforme : Luxembourg, Suisse, Royaume-Uni, Portugal, Espagne, Belgique, Danemark et Irlande correspondent aux guides.

**europe/index.md:26 · mineur (creux).** « Prévoyance liée à l'employeur ou à un régime national » vaut pour toutes les zones. Correction : « Prévoyance liée à l'employeur ou au régime du pays d'emploi ; au Luxembourg, l'employeur affilie le salarié ; en Suisse, trois piliers de prévoyance. » (repris du hub protection, l.54).

**europe/index.md:28 · mineur (valeur).** Ajouter le fait établi par le guide Suisse : « Suisse : plus de convention successorale avec la France depuis le 1er janvier 2015 ; Royaume-Uni : règles propres. »

## contenu/zones/amerique-latine/index.md

Conforme. Dix guides, Équateur présent, Paraguay absent ; Colombie, Chili, Uruguay, Panama, Équateur, Mexique et Pérou correspondent aux guides et aux fiches.

**amerique-latine/index.md:44 · mineur (valeur).** Panama : la fiche locale établit qu'une convention fiscale France-Panama existe (signée le 30 juin 2011, en vigueur le 1er février 2012). La mentionner nuance utilement « conventions moins nombreuses ». Correction : « … ce qui ne dit rien de vos obligations en France ; convention fiscale avec la France en vigueur depuis 2012. »

**amerique-latine/index.md:42 · mineur (creux).** Argentine : « l'inflation pèse sur l'épargne en pesos, à vérifier à la date de publication » : le « à vérifier » n'a pas d'objet. Correction : « Une fiche détaille la succession d'un Français ; épargne en pesos exposée à l'inflation et aux règles de change, qui changent souvent. »

## contenu/zones/amerique-du-nord/index.md

Conforme. Conventions de 1978 et 1994, accord de sécurité sociale franco-américain, carence au Québec, seuil de New York, Californie et Floride correspondent au guide États-Unis et au guide Canada. La description (« un tableau par pays et par État ») reste exacte : les lignes New York, Californie et Floride renvoient au guide États-Unis.

**amerique-du-nord/index.md:15 · mineur.** « doit déclarer ses comptes étrangers chaque année auprès du Trésor américain » : préciser au moins une fois le nom du formulaire, comme le guide (FBAR, formulaire 8938), avec « seuils à vérifier à la date de publication ».

## contenu/zones/afrique/index.md

Conforme pour le Maroc, le Sénégal, l'Afrique du Sud, la Tunisie, le Kenya et l'Angola.

**afrique/index.md:42 · important (creux).** Côte d'Ivoire : « Entrée et séjour à régler avec l'ambassade, puis statut de travail, santé et fiscalité ; avis aux voyageurs à consulter avant tout projet » vaut pour n'importe quel pays. Le guide lui-même laisse la convention fiscale « à vérifier » (l.109). Correction : remplacer la ligne par un pays dont le guide fournit un fait sourcé, par exemple le Kenya : « Permis de résident au-delà de six mois (Work Permit, Dependant Pass, Class N pour le travail à distance) ; convention fiscale en vigueur depuis le 1er novembre 2010 ; aucune convention de sécurité sociale recensée par le Cleiss ». Sinon, compléter le guide Côte d'Ivoire avec la convention fiscale et la convention de sécurité sociale lues à la source.

**afrique/index.md:38 · mineur (creux).** Maurice : « couverture santé locale non confirmée à la source, signalée comme telle » parle du site, pas du pays. Correction : retenir un fait du guide, ou réduire à « Permis de séjour ou de travail à demander avant le départ, auprès du Passport and Immigration Office ».

**afrique/index.md:17 · mineur.** « et marque le reste « à vérifier à la date de publication », jamais deviné » : autopromotion. Correction : supprimer « jamais deviné ».

## contenu/zones/asie-pacifique/index.md

Conforme : Singapour, Hong Kong, Japon, Australie et Thaïlande correspondent aux guides.

**asie-pacifique/index.md:29 · mineur (creux).** « Fiscalité territoriale, mondiale ou mixte selon le pays ; résidence fiscale à prouver. » Correction : « Territoriale à Hong Kong, revenus mondiaux au Japon, revenus étrangers imposés à leur rapatriement en Thaïlande depuis 2024 ; la résidence fiscale française reste à examiner dans tous les cas. »

## contenu/zones/moyen-orient/index.md

**moyen-orient/index.md:29 · important (affirmation non étayée, contradiction).** « conventions fiscales avec la France pour la plupart des pays de la zone (Émirats, Qatar, Arabie saoudite, Koweït, Oman, Bahreïn, Jordanie, Turquie, Israël) » : la liste compte les neuf pays de la zone, ce qui contredit « la plupart », et le guide Bahreïn ne mentionne aucune convention fiscale. Les huit autres pays sont confirmés par leur guide. Correction : comme pour le hub fiscalité l.76, sourcer Bahreïn dans son guide puis écrire « avec chacun des neuf pays de la zone », ou retirer Bahreïn.

**moyen-orient/index.md:41 · mineur.** « Assurance nationale » prend une majuscule en milieu de phrase. Correction : « assurance nationale (Bituah Leumi) ».

**moyen-orient/index.md:17 · mineur (creux).** « La transmission et les placements se pensent avant le départ » vaut pour toutes les zones. Correction : « Aux Émirats, un testament de non-musulman s'enregistre auprès de juridictions dédiées ; l'Arabie saoudite a une convention fiscale avec la France qui couvre aussi les successions (à vérifier dans le guide). » Si le guide Arabie saoudite ne confirme pas le volet successions, garder seulement la première partie.

---

## Hors périmètre, signalé pour cohérence

- `docs/refonte/DECISIONS.md` l.338 (décision 5 de la suite) dit encore « onze guides, Équateur et Paraguay conservés tous les deux ». Les pages publiques disent dix, et Paraguay est archivé. À mettre à jour pour que la trace des décisions corresponde au site (fichier interne, non publié).
- `docs/refonte/migration.csv` l.17, 20 et 21 donnent encore `/amerique-du-nord/new-york/`, `/californie/` et `/floride/` comme nouvelles URL, alors que les guides sont fusionnés. `vercel.json` traite bien ces sources : seul le CSV est périmé.

## Bloquants prioritaires

1. **B1** `contenu/zones/index.md:24` : « trois États américains » est faux depuis la fusion des guides. Écrire « 2 pays (le guide États-Unis traite New York, la Californie et la Floride) ».
2. **B2** `contenu/pages/accueil.md:41-49` avec `gabarits.py` l.505-511 : la page d'accueil annonce cinq étapes dans le texte et quatre dans la frise. Supprimer la section du Markdown et passer la frise du gabarit à cinq étapes.
3. **B3** `contenu/pages/mentions-legales.md:60` et `contenu/pages/a-propos.md:36` : « chaque page porte sa date de dernière vérification » est inexact (pages, hubs et zones n'affichent aucune date). Écrire « les articles et guides portent leur date de mise à jour ».

Importants à traiter ensuite : contradiction « bilan seul » (accompagnement l.145-146 et l.109), champ de P02 (visa, litiges, l.70-99), Bahreïn et « la plupart » (moyen-orient l.29, hub fiscalité l.76), lien Brésil en double (hub fiscalité l.59 et 61), PEA sans l'exception ETNC (hub épargne l.13), CTA du gabarit qui promet un résultat de l'appel, ligne Côte d'Ivoire creuse (afrique l.42), succession franco-suisse (hub transmission l.63), statut du cabinet à aligner sur « [statut à confirmer] ».
