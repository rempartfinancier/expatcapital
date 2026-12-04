# Relecture des pages (lot 4) : pages, parcours, hubs, zones

Relecture du 4 décembre 2026, branche `refonte-site`, sur l'état des fichiers à 23 h 05 (les hubs épargne, assurances, transmission et fiscalité ont été modifiés pendant la relecture ; ils ont été relus dans leur dernière version).

Contrôles automatiques passés sans défaut : aucun tiret cadratin ou demi-cadratin, aucune formule de la liste noire, aucun tutoiement ; tous les `title` ≤ 60 caractères et toutes les descriptions entre 140 et 160 caractères ; aucun article orphelin dans les hubs ; « [à compléter] » et « [statut à confirmer] » conservés partout. Les liens internes ont été vérifiés par script (liens `](/…)` et lignes `- /…/` des rubriques, comparés aux `url:` de `contenu/` puis à `migration.csv`).

**Bilan : 3 bloquants, 10 importants, 13 mineurs.**

## Bloquants

**1. `contenu/pages/faq.md:50`**, conformité (DECISIONS n° 2)
Texte : « Par des honoraires et, lorsque nous mettons en place un contrat à votre demande, par une commission éventuelle de l'assureur ou de l'établissement. »
Correction : « Par des honoraires et, lorsqu'un contrat est souscrit à votre demande par l'intermédiaire d'un partenaire habilité ([statut à confirmer]), par une commission éventuelle versée par l'assureur ou l'établissement. »

**2. Liens vers des articles pas encore écrits (prévus dans `migration.csv`)**, le build échoue tant qu'ils n'existent pas (lien cassé, et `:::rubrique` qui vise un contenu absent est une erreur de `build.py`)
- `contenu/themes/protection-prevoyance/index.md:38` : `/protection-prevoyance/enfants-garde-pension-alimentaire/` (B14)
- `contenu/themes/transmission-succession/index.md:40` : `/transmission-succession/divorce-expatrie/` (D14)
- `contenu/themes/fiscalite-residence/index.md:15, 23` et `contenu/zones/index.md:43` : `/fiscalite-residence/comparer-deux-pays/` (E14)
- `contenu/themes/fiscalite-residence/index.md:42` : `/fiscalite-residence/micro-entreprise-depuis-etranger/` (E15)
Correction : livrer B14, D14, E14 et E15 avant l'intégration ; à défaut, retirer ces lignes des rubriques et remplacer dans `zones/index.md:43` par « Vous ne savez pas encore où vous installer ? Lisez [résidence fiscale : quand cessez-vous d'être résident français](/fiscalite-residence/residence-fiscale-cesser-residence-francaise/), puis [réservez un appel de 30 minutes](/contact/#rendez-vous). »

**3. `contenu/zones/amerique-latine/index.md:45`**, lien cassé et liste de guides fausse
Texte : « | Équateur | Le dollar américain est la monnaie depuis 2000 … | [Guide Équateur](/amerique-latine/equateur/) | »
Constat : aucun `equateur.md` (le dossier ne contient qu'une fiche). À l'inverse, `paraguay.md` existe alors que `migration.csv` déclare le Paraguay « hors des 10 guides », et la page zone ne le cite pas.
Correction : écrire le guide Équateur prévu par SPEC section 5 F. En attendant : remplacer le lien par la fiche existante, « [Fiche dollarisation](/amerique-latine/equateur/dollarisation-equateur-vivre-au-quotidien/) », et trancher le sort de `paraguay.md` (voir décisions).

## Importants

**4. `contenu/pages/accompagnement.md:118`**, conformité (même motif que le n° 1)
Texte : « | Commission éventuelle | L'assureur ou l'établissement | La mise en place d'un contrat à votre demande | … »
Correction : « | Commission éventuelle | L'assureur ou l'établissement | La souscription d'un contrat que vous avez choisi, par l'intermédiaire d'un partenaire habilité ([statut à confirmer]) | … »

**5. `contenu/pages/a-propos.md:20` et `contenu/pages/mentions-legales.md:24`**, donnée cabinet non établie, contraire à SPEC section 3 (« Expat Capital est une marque distincte »)
Texte : « Expat Capital est présenté sous la marque du cabinet Le Rempart Financier. »
Correction (a-propos) : « Le lien entre la marque Expat Capital et son éditeur, la raison sociale de l'éditeur et les statuts réglementés sont [à compléter] avant la mise en ligne définitive. » ; (mentions légales) supprimer la phrase et garder « Le lien juridique entre la marque et l'éditeur est [à compléter]. »

**6. `contenu/themes/epargne-investissement/index.md:13`**, exactitude, contredit l'article A04 (`pea-apres-depart.md:44` : les sources ne tranchent pas)
Texte : « un PEA ne s'alimente plus »
Correction : « un PEA peut être conservé, mais son alimentation dépend de ce qu'accepte l'établissement »

**7. `contenu/zones/moyen-orient/index.md:29`** (et `contenu/themes/fiscalite-residence/index.md:76`), exactitude, contredit les guides Qatar et Arabie saoudite
Texte : « convention fiscale avec la France pour la Turquie et Israël. » / « La Turquie a une convention avec la France. »
Correction : « conventions fiscales avec la France pour la plupart des pays de la zone (Émirats, Qatar, Arabie saoudite, Koweït, Oman, Bahreïn, Jordanie, Turquie, Israël), à lire pays par pays. » ; dans le hub : « La France a signé une convention fiscale avec la plupart des pays de la zone, à lire pays par pays. »

**8. `contenu/zones/afrique/index.md:29`**, exactitude (le guide Maurice cite la convention franco-mauricienne)
Texte : « Conventions avec la France pour certains pays (Maroc, Tunisie), barèmes locaux à lire à la source (Maurice, Sénégal). »
Correction : « Conventions fiscales avec la France pour la plupart des pays de la zone (Maroc, Tunisie, Maurice, Sénégal, Côte d'Ivoire, par exemple), à lire pays par pays ; barèmes locaux à lire à la source. »

**9. `contenu/themes/parcours/p02-deja-installe.md:2` et corps**, promesse du titre non tenue : le titre annonce « les douze premiers mois », le texte ne traite que du point annuel.
Correction : ajouter après le chapô (ligne 20) une section :
« ## Que vérifier pendant les douze premiers mois ?
:::frise
### Premier mois
La couverture santé est active et couvre le pays où vous vivez ; l'assistance rapatriement aussi.
### Troisième mois
Votre résidence fiscale est documentée dans le pays d'arrivée (bail, contrat de travail, inscription locale), et les résiliations en France sont confirmées par écrit.
### Sixième mois
Chaque compte français a été informé de votre adresse à l'étranger ; vos contrats de prévoyance et de responsabilité civile ont été relus.
### Avant la première déclaration
La déclaration de l'année du départ et celle des comptes ouverts à l'étranger sont prêtes dans les deux pays ([l'année du départ](/fiscalite-residence/annee-du-depart-declarations/)).
### Douzième mois
Premier point annuel, avec la liste de contrôle ci-dessous.
::: »

**10. `contenu/themes/parcours/p01-avant-le-depart.md:157`**, exactitude
Texte : « En principe, un non-résident reste imposable dans le pays où ses revenus ont leur source, par exemple pour les loyers d'un logement situé en France. »
Correction : « En principe, un non-résident reste imposable en France sur ses revenus de source française, par exemple les loyers d'un logement situé en France. »

**11. Les cinq `contenu/themes/*/index.md`**, écart à SPEC section 2.4 : aucun schéma « carte du thème » (comment les sujets s'enchaînent).
Correction : ajouter après le chapô de chaque hub un `:::figure <theme>/carte-du-theme.svg` avec `Légende :` et `Source : Expat Capital`, ou acter le retrait de ce schéma (voir décisions).

**12. `contenu/themes/fiscalite-residence/index.md:73` et `contenu/zones/amerique-du-nord/index.md:41`**, ton et crédibilité
Texte : « pas d'impôt d'État sur le revenu en Floride à notre connaissance »
Correction : « pas d'impôt d'État sur le revenu des personnes physiques en Floride (Florida Department of Revenue, à vérifier à la date de publication) »

**13. `contenu/zones/europe/index.md:40`**, phrase obscure
Texte : « régimes spéciaux pour nouveaux résidents qui ont beaucoup bougé »
Correction : « régime fiscal des nouveaux résidents réformé en 2024 (fin du régime des résidents non habituels pour les nouvelles demandes), à vérifier à la date de publication »

## Mineurs

**14. `contenu/pages/accompagnement.md:26`** : « Cela fait cinq [thèmes](/epargne-investissement/) » pointe vers un seul thème. Correction : « Cela fait cinq thèmes, traités dans les six [zones](/zones/) du site » (sans lien sur « thèmes »).

**15. `contenu/pages/accompagnement.md:144`** : « Sa gratuité est [à compléter]. » Correction : « Son prix éventuel : [à compléter]. »

**16. `contenu/pages/faq.md:59`** : « si votre foyer y reste » omet le second critère de l'article 4 B. Correction : « si votre foyer ou votre lieu de séjour principal y reste ».

**17. `contenu/themes/protection-prevoyance/index.md:56`** : « aux États-Unis, il n'existe aucune installation libre » est hors sujet dans une ligne « protection ». Correction : « aux États-Unis, la couverture santé et la prévoyance passent surtout par l'employeur, sans régime public universel pour un actif. »

**18. `contenu/themes/transmission-succession/index.md:15`** : « bien rédigés évitent les mauvaises surprises » (promesse de résultat, formule convenue). Correction : « rédigés en tenant compte des deux pays limitent les contradictions entre les lois applicables. »

**19. `contenu/themes/transmission-succession/index.md:68`** et **`contenu/zones/moyen-orient/index.md:28`** : ligne Moyen-Orient sans information concrète. Correction : « Les règles locales de succession diffèrent des règles françaises ; aux Émirats, un non-musulman peut enregistrer un testament auprès de juridictions dédiées (DIFC à Dubaï, département judiciaire d'Abou Dhabi), à vérifier à la date de publication avec un avocat local. »

**20. `contenu/themes/transmission-succession/index.md:67`, `contenu/zones/asie-pacifique/index.md:28, 39`** : « la succession japonaise peut s'appliquer à tout le patrimoine mondial » confond loi et impôt. Correction : « l'impôt japonais sur les successions peut viser tout le patrimoine mondial ».

**21. `contenu/zones/amerique-du-nord/index.md:29`** : la ligne fiscalité ne cite que le Canada. Correction : ajouter « ; avec les États-Unis, convention fiscale de 1994 et accord de sécurité sociale, à lire au cas par cas ».

**22. `contenu/themes/assurances-rapatriement/index.md:58`, `contenu/zones/amerique-du-nord/index.md:27, 38`** : délai de carence au Québec sans la nuance du guide Canada (exemptions liées à l'entente France-Québec). Ajouter : « sauf exemption prévue par l'entente France-Québec, à vérifier auprès de la RAMQ ».

**23. `contenu/zones/europe/index.md:42`** : « fiscalité des placements lourde et changeante » est un jugement. Correction : « fiscalité des placements réformée à plusieurs reprises, à vérifier à la date de publication ».

**24. Les six `contenu/zones/*/index.md` (encadré final, l. 44 à 50)** : le lien « réservez un appel de 30 minutes » double le CTA généré par `page_zone()` (SPEC 3.5 : un seul CTA). Correction : supprimer la dernière phrase de chaque encadré.

**25. `contenu/pages/accueil.md:59-65`** : « Par où commencer ? » répète le bloc « Où en êtes-vous ? » généré par `page_accueil()`, avec une cible différente pour le retour (E13 ici, `/accompagnement/#parcours` dans `gabarits.py:103`). Correction : supprimer la section du Markdown et aligner le gabarit sur `/fiscalite-residence/retour-en-france-fiscal-patrimonial/`.

**26. `contenu/pages/confidentialite.md:50`** : droits incomplets en droit français. Ajouter après « portabilité » : « , ainsi que le droit de définir des directives sur le sort de vos données après votre décès ».

## À décider par l'équipe

1. **Statut et rémunération** : le cabinet est-il lui-même intermédiaire (ORIAS) ou passe-t-il par un partenaire ? La réponse fixe la rédaction des n° 1 et 4, et la gratuité de l'appel de 30 minutes.
2. **Lien Expat Capital / Le Rempart Financier** : l'afficher ou non (SPEC le décrit comme une marque distincte).
3. **Hébergeur** : le site est déployé sur Vercel ; renseigner « Vercel Inc. » dans les mentions légales et la politique de confidentialité, ou laisser « [à compléter] » jusqu'à validation.
4. **Dixième guide Amérique latine** : Équateur (SPEC) ou Paraguay (fichier présent) ; mettre `migration.csv` en accord.
5. **Schéma « carte du thème » des hubs** : le commander au lot design ou le retirer de SPEC 2.4.
