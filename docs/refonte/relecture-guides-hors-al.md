# Relecture des guides pays hors Amérique latine

Branche `refonte-site`, relecture du 2026-12-04. Périmètre : les 64 guides déplacés vers `contenu/zones/{europe,afrique,asie-pacifique,amerique-du-nord,moyen-orient}/`. Il n'y a pas d'autre fiche locale dans ces zones que Z01 à Z06, qui sont exclues. `s-installer-en-france` est déjà dans `contenu/archive/europe/guides/` (301 vers E13 dans `migration.csv`) : rien à faire.

Méthode : un script couvre les 64 fichiers (blocs anciens, liste noire, tirets, tutoiement, liens internes résolus contre les `url:` existantes et `migration.csv`, figures, mots, présence d'un résumé, d'un tableau, d'une FAQ, de liens vers les hubs et vers les fiches Z, couverture des thèmes, lignes copiées d'un guide à l'autre). J'ai ensuite lu en entier Floride, Californie, New York et États-Unis, et par sections Suisse, Royaume-Uni, Espagne, Portugal, Belgique, Luxembourg, Italie, Canada, Maroc, Tunisie, Israël, Oman, Émirats et Chypre. Les autres guides ont été contrôlés par recherches ciblées, sans lecture intégrale : leur exactitude n'est donc pas garantie ligne par ligne.

## Constats communs aux 64 guides

| Contrôle | Résultat |
|---|---|
| `:::piliers`, `:::diagnostic`, `:::ressources`, `[[CTA]]` | Aucun. Seuls `:::etapes` et `:::faq` sont utilisés. |
| Tiret cadratin, tutoiement | Aucun (les 6 alertes de tutoiement sont des URL espagnoles et lettones). |
| Liste noire | 2 occurrences bloquent le build (« sans risque » : afrique-du-sud:119, maurice:53). Une troisième, sous forme négative, n'est pas relevée par le build (bulgarie:111). |
| Liens internes | 0 lien cassé vers une URL inconnue. 4 liens pointent vers `/fiscalite-residence/comparer-deux-pays/` (E14, pas encore écrit) : le build les rejette tant qu'E14 n'existe pas. |
| Schémas | Aucun `:::figure` dans les 64 guides, donc aucun schéma manquant. Il n'y a pas non plus de visuel (les guides Amérique latine ont une carte et un schéma). |
| Mots, tableau, FAQ, `maj` | Tous au-dessus de 1 200 mots (minimum : New York, 1 498). Tous ont un tableau et une FAQ. `maj` vaut 2026-12-04 partout. |
| Résumé | Les 64 guides ont un `> **La réponse en bref.**` en citation, pas le `:::encadre retenir` qui produit l'encadré « En bref » du gabarit. |
| `theme:` | Vide dans les 64 en-têtes. |
| Lien vers les 5 hubs (spec F) | Aucun guide ne lie les 5 hubs. 0 lien exact dans 47 guides, 1 ou 2 dans les 17 autres. |
| Lien vers la fiche Z de la zone | 0 sur 17 guides concernés (Suisse vers Z01 ; États-Unis et Canada vers Z02 ; Maroc et Tunisie vers Z03 ; Singapour et Hong Kong vers Z04 ; 6 pays du Golfe vers Z05 ; Sénégal, Côte d'Ivoire, Bénin et Gabon vers Z06). |
| Formule de marque | Tous les guides ont un paragraphe « **Où nous intervenons.** Expat Capital accompagne… avec un seul interlocuteur et un ordre clair des décisions ». Il apparaît en 8 variantes. « les expatriés originaires d'Europe » revient dans 29 guides (les 28 guides Europe sauf Malte, plus Canada:170), « les Français et Européens » dans jordanie:178. Les deux contredisent le positionnement (« Français qui vivent à l'étranger »). La mention « toute commission éventuelle » ou « toute rémunération éventuelle » varie aussi d'un guide à l'autre. |
| Le processus de recherche est exposé | 37 guides écrivent « nous n'avons pas pu lire », « à notre connaissance », « des sources privées citent », « notre tentative de confirmation n'a pas abouti », etc. Les plus touchés : Oman (10), Turquie, Bahreïn, Côte d'Ivoire, Angola (6), Hongrie, Floride, Californie (5). C'est honnête, mais cela n'a pas le ton d'un cabinet. Il faut vérifier, ou écrire « à vérifier à la date de publication » avec la source à consulter. |
| Tableaux répétés | 37 guides reprennent le même tableau « Assurance, ce qu'elle couvre, ce qui tranche la décision » et 29 le même tableau « Dispositif… ». Les lignes génériques (dépendance, responsabilité civile, prévoyance) se répètent à l'identique. |
| Structure | Les guides sont des guides d'installation : formalités, séjour, santé, assurances, placements, erreurs, FAQ. Ce n'est pas le gabarit à cinq thèmes des nouveaux guides (épargne, protection, assurances, succession, fiscalité, démarches, sources officielles), et ils n'ont pas de section « Sources officielles ». |
| Succession | Le mot « succession » est absent de 16 guides Europe sur 29 (Allemagne, Autriche, Belgique, Danemark, Espagne, Estonie, Finlande, Grèce, Hongrie, Norvège, Pays-Bas, Pologne, Royaume-Uni, Suède, Suisse, Tchéquie) et de Canada. Le règlement (UE) 650/2012 n'est cité dans aucun guide, y compris pour les 26 pays de l'UE. C'est le plus gros défaut de fond pour un cabinet de transmission. |
| Caisse des Français de l'étranger (CFE) | Citée dans 6 guides seulement. Les FAQ « Ma carte Vitale fonctionne-t-elle ? Non. » (New York, Californie, Floride) n'indiquent pas l'option CFE. |
| Conformité CGP | Aucune promesse de rendement ni de résultat fiscal. L'avertissement « ne constitue pas un conseil personnalisé » est présent partout. Aucune phrase ne laisse croire que le cabinet place lui-même des contrats. Point à surveiller : « La bonne nouvelle » (floride:112) promet « une vie hors de l'impôt sur le revenu d'État, si ce point se confirme ». |

## Tableaux par zone

Recommandations possibles : garder (avec la seule harmonisation commune H, définie dans les points de décision), réécrire (P1 urgent, P2 ensuite), fusionner, archiver. « Bloquant » veut dire : bloque le build, ou contient une erreur de fond à corriger avant la mise en ligne.

### Europe (29)

| Guide | Mots | Défauts bloquants | Recommandation |
|---|---|---|---|
| allemagne | 2 580 | Aucune section succession ; la convention franco-allemande sur les successions de 2006 n'est pas citée | Réécrire P1 |
| autriche | 2 364 | Aucune section succession | Réécrire P2 |
| belgique | 2 324 | Aucune section succession (droits belges élevés) ; taxe sur les plus-values probablement périmée (96-98) | Réécrire P1 |
| bulgarie | 2 756 | Passage à l'euro au 1er janvier 2026 absent | Garder + H |
| chypre | 2 563 | Aucun | Garder + H |
| croatie | 2 415 | Aucun | Garder + H |
| danemark | 2 640 | Ni succession ni section fiscale | Réécrire P2 |
| espagne | 2 463 | Ni section fiscalité ni section succession (ISD régional, impôt sur la fortune, régime des impatriés absents) | Réécrire P1 |
| estonie | 2 489 | Aucune section succession | Réécrire P2 |
| finlande | 2 645 | Ni succession ni section fiscale ; aucune source officielle | Réécrire P2 |
| grece | 2 500 | Ni succession ni section fiscale ; régimes des nouveaux résidents et des retraités absents | Réécrire P2 |
| hongrie | 2 340 | Ni succession ni section fiscale ; 5 aveux de source non lue | Réécrire P2 |
| irlande | 2 946 | Aucun | Garder + H |
| italie | 2 721 | Aucun (forfait de 300 000 € sourcé) | Garder + H |
| lettonie | 2 578 | Aucun | Garder + H |
| lituanie | 2 740 | Aucun | Garder + H |
| luxembourg | 2 387 | Aucun taux confirmé (91), frontaliers absents | Réécrire P1 |
| malte | 2 222 | Aucun | Garder + H |
| norvege | 2 618 | Aucune section succession | Réécrire P2 |
| pays-bas | 2 609 | Ni succession ni section fiscale (box 3 traité dans les placements) | Réécrire P2 |
| pologne | 2 421 | Ni succession ni section fiscale ; convention non citée | Réécrire P2 |
| portugal | 2 480 | Pas de section fiscale ; IFICI et pensions laissés dans le flou (79) ; convention non citée | Réécrire P1 |
| roumanie | 2 782 | Aucun | Garder + H |
| royaume-uni | 2 864 | Aucune section succession (IHT fondé sur la résidence depuis le 6 avril 2025) | Réécrire P1 |
| slovaquie | 2 521 | Aucun | Garder + H |
| slovenie | 2 443 | Aucun | Garder + H |
| suede | 3 022 | Aucune section succession ; 1 seule source officielle | Réécrire P2 |
| suisse | 2 606 | Convention non vérifiée, aveu en clair (97) ; pas de succession (aucune convention depuis 2015) ; pas de frontaliers ni de forfait ; pas de lien vers Z01 | Réécrire P1 |
| tchequie | 2 592 | Ni succession ni section fiscale | Réécrire P2 |

### Afrique (13)

| Guide | Mots | Défauts bloquants | Recommandation |
|---|---|---|---|
| afrique-du-sud | 4 493 | « sans risque » (119), qui bloque le build | Garder + H |
| angola | 4 043 | Lien vers E14, pas encore écrit (99) | Garder + H |
| benin | 3 815 | Lien vers E14 (94) ; pas de lien vers Z06 | Garder + H |
| cote-d-ivoire | 3 141 | 16 « à vérifier », aucune date de source ; pas de lien vers Z06 | Garder + H (sources à dater) |
| egypte | 3 105 | Lien vers E14 (92) | Garder + H |
| gabon | 3 983 | Lien vers E14 (96) ; pas de lien vers Z06 | Garder + H |
| kenya | 3 973 | Aucun | Garder + H |
| maroc | 2 770 | Régime fiscal des pensions de source étrangère transférées au Maroc absent ; pas de lien vers Z03 | Réécrire P1 (sections) |
| maurice | 4 198 | « sans risque » (53), qui bloque le build | Garder + H |
| nigeria | 3 851 | Aucun | Garder + H |
| rwanda | 4 028 | 23 « à vérifier », valeur concrète faible par endroits | Garder + H |
| senegal | 4 387 | 25 « à vérifier » ; pas de lien vers Z06 | Garder + H |
| tunisie | 3 757 | Abattement sur les pensions de source étrangère transférées absent ; pas de lien vers Z03 | Réécrire P1 (sections) |

### Asie-Pacifique (8)

| Guide | Mots | Défauts bloquants | Recommandation |
|---|---|---|---|
| australie | 3 192 | Aucun | Garder + H |
| coree-du-sud | 3 107 | Aucun | Garder + H |
| hong-kong | 3 080 | Pas de lien vers Z04 | Garder + H |
| japon | 3 179 | Aucun | Garder + H |
| malaisie | 3 215 | Aucun | Garder + H |
| nouvelle-zelande | 3 144 | Aucun | Garder + H |
| singapour | 3 524 | Pas de lien vers Z04 | Garder + H |
| thailande | 2 984 | Aucun | Garder + H |

### Amérique du Nord (5)

| Guide | Mots | Défauts bloquants | Recommandation |
|---|---|---|---|
| etats-unis | 2 992 | Le guide est écrit pour un citoyen américain et non pour un Français devenu résident fiscal (76-82) ; seuils du formulaire 8938 erronés pour un résident (80) ; abattement de 60 000 $ des non-résidents et conjoint non américain absents (103) ; pas de lien vers Z02 | Réécrire P1 |
| canada | 2 813 | Ni impôt de départ ni régime au décès ; délai de carence au Québec à nuancer (14, 66) ; « originaires d'Europe » (170) ; pas de lien vers Z02 | Réécrire P1 |
| new-york | 1 498 | Même cadrage « citoyen américain » (14, 44) | Fusionner dans etats-unis |
| californie | 1 593 | « À notre connaissance » sur des faits établis (79, 96, 102) ; cadrage « citoyen » (44) | Fusionner dans etats-unis |
| floride | 1 576 | Absence d'impôt sur le revenu d'État présentée comme non confirmée (14, 42, 92, 104, 112) ; cadrage « citoyen » (44) | Fusionner dans etats-unis |

### Moyen-Orient (9)

| Guide | Mots | Défauts bloquants | Recommandation |
|---|---|---|---|
| arabie-saoudite | 3 588 | Pas de lien vers Z05 ; 2 sources officielles seulement | Garder + H |
| bahrein | 3 181 | Pas de lien vers Z05 ; 6 aveux de source non lue | Garder + H |
| emirats-arabes-unis | 2 728 | Pas de lien vers Z05 | Garder + H |
| israel | 3 491 | Régime des nouveaux immigrants et des résidents de retour absent (89) | Réécrire P2 |
| jordanie | 3 225 | « Français et Européens » (178) | Garder + H |
| koweit | 3 449 | Pas de lien vers Z05 | Garder + H |
| oman | 3 252 | 10 aveux de source non lue (18, 55, 59, 90, 92…) ; pas de lien vers Z05 | Garder + H (nettoyage du ton) |
| qatar | 3 210 | Pas de lien vers Z05 | Garder + H |
| turquie | 3 447 | 6 aveux de source non lue | Garder + H |

**Bilan : 38 à garder (avec H), 23 à réécrire (11 en P1, 12 en P2), 3 à fusionner, 0 à archiver** (`s-installer-en-france` est déjà archivé).

## Défauts détaillés

Chemins relatifs à `contenu/zones/`. Gravité : B = bloquant, M = majeur (fond), m = mineur.

### Build

- `afrique/afrique-du-sud.md:119` B. Texte : « Une conséquence se déduit sans risque ». Correction : « Une conséquence s'en déduit ».
- `afrique/maurice.md:53` B. Texte : « Quelques principes se déduisent sans risque de la fiche du ministère ». Correction : « La fiche du ministère permet d'en déduire quelques principes ».
- `afrique/angola.md:99`, `afrique/benin.md:94`, `afrique/egypte.md:92`, `afrique/gabon.md:96` B (tant qu'E14 n'est pas écrit). Lien `/fiscalite-residence/comparer-deux-pays/`. Correction : garder le lien si E14 est livré avant l'intégration, sinon le pointer vers `/fiscalite-residence/lire-convention-fiscale/`.
- `europe/bulgarie.md:111` m. Texte : « Aucun placement n'offre de rendement garanti ». La formule de la liste noire y figure, même niée. Correction : « Tout placement comporte un risque de perte et des frais ».

### Amérique du Nord

- `amerique-du-nord/etats-unis.md:76-78` M. Le guide part de « Les États-Unis imposent leurs citoyens… », puis un paragraphe entier porte sur « un citoyen américain résidant en France » (exclusion des revenus étrangers). Le lecteur est un Français qui s'installe : il devient « resident alien » (carte verte ou test de présence substantielle) et il est imposé sur ses revenus mondiaux comme un citoyen. Correction : ouvrir sur le statut de résident fiscal (carte verte, test des 183 jours pondéré, départage par la convention de 1994) et renvoyer le cas des binationaux en encadré.
- `amerique-du-nord/etats-unis.md:80` M. Texte : « Des sources privées citent, pour les personnes vivant à l'étranger, 200 000 dollars… ». Ce sont les seuils des contribuables vivant hors des États-Unis. Pour un résident, les instructions du formulaire 8938 (IRS) donnent 50 000 $ en fin d'année ou 75 000 $ à tout moment pour une personne seule. Correction : citer les deux seuils avec leur source, les instructions IRS du formulaire 8938.
- `amerique-du-nord/etats-unis.md:82` M. Texte : « …PFIC… pour un citoyen américain. Ce point ne figure pas dans un texte officiel que nous avons lu ». Le régime PFIC (IRC §1291 à 1298, formulaire 8621) vise toute « US person », résidents compris. Correction : « Si vous êtes résident fiscal américain, vos OPCVM et certaines unités de compte peuvent relever du régime PFIC (formulaire 8621) » et supprimer « pour un résident français non américain ».
- `amerique-du-nord/etats-unis.md:103` M. Le seuil des non-résidents est laissé « à vérifier ». Il s'agit d'un abattement de 60 000 $ sur les actifs situés aux États-Unis (IRC §2102), ajusté au prorata par la convention de 1978. Le conjoint non américain n'a pas droit à la déduction maritale illimitée (QDOT), point capital pour un couple franco-américain. Correction : ajouter les deux points, avec un tableau citoyen, résident et non-résident. Ligne 105 : la convention vise les personnes domiciliées en France **ou** aux États-Unis.
- `amerique-du-nord/etats-unis.md:49` m. « Le détachement… se négocie ». L'accord franco-américain de sécurité sociale de 1987 encadre le détachement (5 ans). Correction : le citer avec le lien Cleiss correspondant.
- `amerique-du-nord/floride.md:14, 42, 92, 104, 112` M. Texte : « à notre connaissance », « Notre tentative de confirmation… n'a pas abouti », « si ce point se confirme ». L'absence d'impôt sur le revenu des personnes physiques est inscrite dans la Constitution de Floride (art. VII, §5), et il n'y a pas de droit de succession d'État. Correction : l'affirmer avec la source et supprimer les réserves. Ligne 112 : retirer « une vie hors de l'impôt… si ce point se confirme ».
- `amerique-du-nord/californie.md:79, 96, 102` M. Même problème pour l'absence de droit de succession d'État. Ligne 14 : préciser le taux marginal, 12,3 % plus 1 % de surtaxe au-delà d'un million de dollars, à vérifier à la date de publication.
- `amerique-du-nord/new-york.md:14, 44`, `californie.md:44`, `floride.md:44` M. Texte : « L'impôt fédéral s'applique toujours à un citoyen américain ». Correction : « à tout résident fiscal américain, citoyen ou non ».
- `amerique-du-nord/new-york.md` (FAQ « carte vitale »), `californie.md:104-105`, `floride.md:97-98` m. Répondre aussi sur l'option CFE.
- `amerique-du-nord/canada.md:14, 66` M. Le délai de carence de trois mois au Québec est présenté comme général. L'Entente France-Québec permet, sous conditions (salariés détachés, étudiants, pensionnés, etc.), d'en être exempté. Correction : nuancer et renvoyer à la page Cleiss de l'Entente.
- `amerique-du-nord/canada.md` (sections 93-127) M. Ni l'impôt de départ (disposition présumée des biens en quittant le Canada) ni la disposition présumée au décès ne sont traités. Il n'y a pas de section succession. Correction : ajouter les deux, avec un lien vers Z02.
- `amerique-du-nord/canada.md:170` M. « les expatriés originaires d'Europe ». Voir H.

### Europe

- `europe/suisse.md:97` M. Texte : « Nous n'avons pas vérifié la convention fiscale pour cet article. » Correction : lire la convention franco-suisse de 1966 (et l'accord de 1983 sur les frontaliers des cantons concernés) et la résumer.
- `europe/suisse.md` (entier) M. Manquent : la succession (la convention franco-suisse sur les successions a pris fin le 1er janvier 2015, d'où un risque de double imposition), le statut de frontalier, l'imposition d'après la dépense (forfait), les 2e et 3e piliers au départ et le lien vers `/europe/suisse/2e-3e-pilier-francais/` (Z01).
- `europe/royaume-uni.md:94-107` M. L'IHT est passé à un critère de résidence de longue durée (10 années sur 20) au 6 avril 2025. Rien sur l'IHT ni sur la succession, pour un pays où le patrimoine des Français est élevé. Correction : ajouter une section succession. Le régime FIG (104) est juste.
- `europe/espagne.md` M. Il n'y a ni H2 fiscalité ni H2 succession. Manquent l'ISD (droits de succession par communauté autonome), l'impôt sur la fortune et l'impôt de solidarité, le régime des impatriés (« loi Beckham ») et la convention franco-espagnole. Le modèle 720 (93) est bien traité.
- `europe/portugal.md:79` M. Texte : « Les sources que nous avons consultées divergent sur certaines dates et sur le traitement des pensions. » Correction : décrire l'IFICI (art. 58-A de l'EBF : 20 % sur les revenus d'activités éligibles pendant 10 ans, pensions exclues) et rappeler le partage des pensions dans la convention franco-portugaise (pensions publiques en France, privées au Portugal), à vérifier à la date de publication. Il faut un H2 fiscalité.
- `europe/belgique.md:96-98` M. La taxe de 10 % sur les plus-values est présentée comme « pas encore votée » d'après une page du 27 janvier 2026, alors que `maj` vaut 2026-12-04. Correction : revérifier l'état de la loi et dater. Il faut aussi une section succession (droits régionaux, convention franco-belge de 1959 sur les successions).
- `europe/luxembourg.md:91` M. Texte : « nous n'avons pas confirmé de taux ». Correction : barème, classes d'impôt, frontaliers (seuil de télétravail fixé par la convention), avec les sources de l'administration luxembourgeoise.
- `europe/allemagne.md` M. Aucune mention de la succession. La convention franco-allemande du 12 octobre 2006 sur les successions et donations doit être citée.
- 16 guides Europe sans le mot « succession » et 26 guides UE sans le règlement 650/2012 (loi de la dernière résidence habituelle, choix de la loi nationale par testament, certificat successoral européen) M. Correction : ajouter une section « Succession : quelle loi s'applique ? » à chaque guide UE, avec renvoi à `/transmission-succession/succession-union-europeenne/`.
- `europe/bulgarie.md` m. Le passage à l'euro au 1er janvier 2026 n'est pas mentionné. Une phrase suffit dans la section placements et devises.
- Guides Europe et `canada.md:170` M. Texte : « Expat Capital accompagne les expatriés originaires d'Europe ». Lignes : allemagne:153, autriche:153, belgique:150, bulgarie:160, chypre:162, croatie:153, danemark:145, espagne:148, estonie:146, finlande:154, grece:153, hongrie:148, irlande:156, italie:156, lettonie:147, lituanie:150, luxembourg:145, malte:141, norvege:165, pays-bas:152, pologne:151, portugal:147, roumanie:155, royaume-uni:166, slovaquie:153, slovenie:152, suede:167, suisse:159, tchequie:151 ; jordanie:178 (« Français et Européens »). Correction : voir H.

### Afrique

- `afrique/maroc.md:90-110` M. Il manque le régime marocain des pensions de retraite de source étrangère transférées en dirhams non convertibles (réduction d'impôt prévue par le CGI marocain), qui est la question n° 1 des retraités. Correction : l'ajouter avec la source (DGI marocaine), taux à vérifier à la date de publication, et un lien vers Z03.
- `afrique/tunisie.md:73-89` M. Même manque : la part des pensions de source étrangère transférées en Tunisie qui n'est pas imposée (80 % selon la règle habituellement citée, à vérifier). Ajouter aussi un lien vers Z03.
- `afrique/cote-d-ivoire.md`, `senegal.md`, `rwanda.md`, `tunisie.md` m. Il y a 16 à 25 « à vérifier » par guide et la Côte d'Ivoire n'a aucune source datée. Correction : vérifier en priorité le séjour, la convention fiscale et la sécurité sociale, puis dater les sources.
- `afrique/senegal.md`, `cote-d-ivoire.md`, `benin.md`, `gabon.md` m. Ajouter le lien vers `/afrique/senegal/epargne-franc-cfa-ou-euro/` (Z06).

### Asie-Pacifique

- `asie-pacifique/singapour.md:69` et `hong-kong.md` (section MPF) m. Ajouter le lien vers `/asie-pacifique/singapour/cpf-mpf-epargne-retraite-locale/` (Z04).
- Pas d'erreur de fond relevée par les sondages (régime thaïlandais des revenus rapatriés depuis 2024, MM2H, CPF réservé aux citoyens et résidents permanents, succession japonaise sur le patrimoine mondial, accord fiscal France–Hong Kong de 2010).

### Moyen-Orient

- `moyen-orient/israel.md:89-110` M. L'exonération de 10 ans sur les revenus de source étrangère des nouveaux immigrants et des résidents de retour de longue durée est absente, alors qu'une grande partie des Français installés en Israël en relèvent. Il faut aussi vérifier la fin de leur dispense de déclaration annoncée pour 2026, à la date de publication.
- `moyen-orient/oman.md:18, 55, 59, 90, 92` m. « Nous n'avons pas pu… » revient dix fois. Correction : « à vérifier à la date de publication auprès de [organisme] ». Le fond est à jour (impôt de 5 % au 1er janvier 2028, décret royal 56/2025).
- Golfe (`emirats-arabes-unis`, `qatar`, `arabie-saoudite`, `koweit`, `bahrein`, `oman`) m. Ajouter le lien vers `/moyen-orient/emirats-arabes-unis/gratuity-epargne-golfe/` (Z05).

## Points de décision (5)

1. **Harmonisation H, à appliquer aux 64 guides en une passe mécanique, avant toute réécriture.**
   - Remplacer le paragraphe « Où nous intervenons » par une phrase unique alignée sur le positionnement (« Français qui vivent à l'étranger »), sans « un seul interlocuteur ». Unifier « toute rémunération éventuelle » et garder « [à compléter] ».
   - Convertir « La réponse en bref » en `:::encadre retenir`.
   - Renseigner `theme:`.
   - Ajouter un bloc de liens vers les 5 hubs, et vers la fiche Z pour les 17 guides concernés.
   - Corriger les 2 « sans risque » et les 4 liens vers E14.
   - Remplacer les aveux de recherche (« nous n'avons pas pu lire ») par « à vérifier à la date de publication » suivi de l'organisme.
2. **Succession dans les guides Europe.** Il faut choisir entre :
   - (a) réécrire les 18 guides Europe marqués P1 et P2 au gabarit à cinq thèmes des guides Amérique latine ;
   - (b) insérer seulement une section « Succession » normalisée (règlement 650/2012 plus convention bilatérale éventuelle) dans les 29 guides. C'est plus rapide, mais le gabarit reste « installation ».
   Je recommande (b) pour les P2 et (a) pour les 7 P1 Europe.
3. **États américains.** Fusionner New York, Californie et Floride dans `/amerique-du-nord/etats-unis/`, avec une section « Ce qui change selon l'État » sous forme de tableau, et des 301 vers ce guide. L'autre choix est de les garder comme fiches réécrites. Ces pages sont minces, dépendent du guide fédéral et portent les mêmes erreurs de cadrage. La fusion supprime 3 pages faibles.
4. **Ordre de réécriture P1** : États-Unis, Suisse, Royaume-Uni, Espagne, Portugal, Canada, Belgique, Luxembourg, Allemagne, Maroc, Tunisie. Ce sont les volumes d'expatriés français et les enjeux patrimoniaux les plus forts. Chaque réécriture P1 doit être relue par opus (fiscalité et succession) avant intégration.
5. **Visuel.** Aucun des 64 guides n'a de schéma. Le build n'exige qu'un tableau, donc ils passent. Faut-il imposer aux guides réécrits la carte de zone avec le pays signalé, comme pour l'Amérique latine (spec F), pour que les six zones soient traitées à égalité ? Il faut le trancher avant de lancer les réécritures.
