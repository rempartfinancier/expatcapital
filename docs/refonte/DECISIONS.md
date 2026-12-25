# Décisions prises en autonomie (refonte)

Branche `refonte-site`. Aucun push, `main` intact. Ces décisions ont été prises sans attendre de validation ; chacune peut être revue. Elles complètent `SPEC.md`, qui fait foi pour le reste.

## Réponses aux points ouverts de la spec

1. **Cookies et GTM** : le gabarit ne charge plus GTM ni aucun outil de mesure tiers, et le faux bandeau « cookies techniques uniquement » est retiré. Motif : sans outil de consentement réel, charger GTM est incompatible avec le discours du site. Une mesure sans cookie (comptage serveur, journaux agrégés de Vercel) pourra être ajoutée plus tard. Le `generate_lead` des formulaires reste une simple trace côté navigateur, sans identifiant.
2. **Statuts du cabinet** : aucune phrase ne dit que le cabinet place lui-même des contrats. L'offre est présentée comme un conseil et une coordination, avec une mise en œuvre confiée à des partenaires habilités, marquée « [statut à confirmer] ».
3. **Tarifs** : aucun montant n'est affiché. Les grilles restent « [à compléter] ».
4. **Dépublication** : appliquée comme prévu par la spec (fiches hors champ ou redondantes, redirigées en 301 vers le hub du thème). Les sources restent dans l'historique git et dans `contenu/archive/`.
5. **Photos** : aucune photo, ni banque d'images ni image générée. Le site n'utilise que des schémas, pictogrammes et cartes en SVG dessinés à la main. Un portrait réel pourra remplacer la signature plus tard, s'il est fourni.

## Autres choix

- Modèles : Opus pour la spécification, la revue du pipeline et la relecture finale ; Sonnet pour le code, le design et la rédaction.
- Polices : système uniquement, Google Fonts retiré.
- Mise en production : la branche `refonte-site` reste locale. Vercel déploie `main` à chaque commit ; une fusion sur `main` est une étape à part, décidée explicitement, jamais faite par les lots.

## Décisions de l'équipe (suite des relectures)

1. **Statut du cabinet** : le cabinet est présenté comme un partenaire habilité, avec la mention « [statut à confirmer] ». Aucune phrase ne dit que le cabinet place lui-même des contrats ; la commission éventuelle est décrite comme versée à l'occasion d'une souscription réalisée par l'intermédiaire d'un partenaire habilité.
2. **Appel de 30 minutes** : il n'est pas présenté comme gratuit tant que le statut n'est pas établi. Il est « sans engagement », et son prix éventuel reste « [à compléter] ».
3. **Hébergeur** : la mention reste « [à compléter] » dans les mentions légales et la politique de confidentialité.
4. **Schémas « carte du thème » des hubs** (SPEC 2.4) : retirés de la spec. Aucun schéma n'est ajouté aux cinq hubs.
5. **Guides Amérique latine** : dix guides, Équateur conservé, Paraguay archivé (voir la décision 7).
6. **Guides hors Amérique latine** : 23 guides réécrits et 38 harmonisés ; New York, Californie et Floride fusionnés dans le guide États-Unis ; section succession ajoutée aux guides Europe concernés ; relecture Opus de chaque réécriture prioritaire ; correction de droit par Opus sur la succession, la fiscalité et l'épargne.

## Décisions prises après la relecture Amérique latine

7. **Paraguay** : revient sur la décision 5 ci-dessus. Le guide Paraguay n'a aucune source suffisante ; il est archivé dans `contenu/archive/amerique-latine/`, avec une redirection 301 de `/amerique-latine/paraguay/` vers `/amerique-latine/`. Le dixième guide est l'Équateur, désormais écrit. Le site compte dix guides Amérique latine.
8. **Marqueur « [à compléter] »** : réservé aux données du cabinet (honoraires, statut, hébergeur, raison sociale). Les seuils publics (visas, commissions, taux) portent « à vérifier à la date de publication ».
9. **Fusion Brésil** : une seule fiche fiscale, `bresil/fiscalite-placements-bresil-residence-france.md`. L'autre est archivée avec une redirection 301. Les autres fusions (placements Colombie, fiche Panama, fiches succession) ne sont pas faites pour l'instant.
10. **Plancher de mots** : 1 200 mots hors en-tête pour tous les guides et fiches, comme le prévoit la spec.
11. **Vérification finale** : les conventions fiscales, les accords de sécurité sociale et la liste française des États non coopératifs sont relus une dernière fois avant publication (relecture finale Opus).

## Dernière intégration

- Build vert : 209 pages, 404, 901 redirections 301 sans chaîne ; 57 tests passent.
- Pages supprimées de la livraison : `composants.md` (démonstration), New York, Californie, Floride (fusionnées dans le guide États-Unis), Paraguay, fiche fiscalité Brésil en double.
- Points qui restent à faire valider par un notaire, un fiscaliste ou un conseiller local sont listés dans les rapports `docs/refonte/relecture-*.md`.

## Décembre 2026 : plus de « [à compléter] » publié

Remplace les décisions 3 (tarifs), 22 et 23 (appel, hébergeur) et 8 (marqueur) : une donnée inconnue n'est pas publiée. La ligne est retirée ou la phrase réécrite, et le build refuse la mention.
