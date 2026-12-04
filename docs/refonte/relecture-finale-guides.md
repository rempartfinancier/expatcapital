# Relecture finale des guides pays hors Amérique latine

Branche `refonte-site`, relecture du 2026-12-04. Aucun fichier de contenu, de code ou de configuration n'a été modifié.

**Périmètre.** Les 61 guides de `contenu/zones/{europe,afrique,asie-pacifique,moyen-orient,amerique-du-nord}/` (hors `index.md` et hors fiches Z). Les 23 guides réécrits ont été relus sur leurs sections succession, fiscalité et protection sociale. Les 38 guides harmonisés ont été lus en entier par trois relecteurs, par zone. Les points signalés comme écrits « de mémoire » dans le rapport de transfert ont été vérifiés un par un (tableau en section 1).

**Méthode.**
1. Un script (`check.py`, dans le dossier de travail de la session) contrôle les 61 fichiers : liste noire de la SPEC section 7, tirets cadratins et demi-cadratins, tutoiement, formules de recherche, « originaires d'Europe », et liens internes. Chaque lien est comparé aux `url:` des fichiers existants et aux `nouvelle_url` de `docs/refonte/migration.csv`.
2. Les conventions ont été vérifiées sur la liste BOFiP des conventions en vigueur (BOI-ANNX-000306, https://bofip.impots.gouv.fr/node/4307) et sur les textes consolidés publiés par impots.gouv.fr. Les textes marocain et tunisien ont été lus en entier.
3. Les chiffres ont été vérifiés auprès des administrations fiscales et sociales locales. Quand seule une source secondaire était accessible, le chiffre est classé « non confirmé » et son marquage est demandé.

**Gravité.** *Bloquant* : règle fausse, périmée ou inventée, à corriger avant mise en ligne. *Important* : chiffre non confirmé et non marqué, omission de fond, formule de recherche dans une phrase-clé, ou contradiction avec une décision de l'équipe. *Mineur* : ton, précision, remplissage.

**Rappel sur « [à compléter] ».** La décision 8 de `DECISIONS.md` réserve ce marqueur aux données du cabinet. Les « [à compléter] » sur les honoraires et l'appel de 30 minutes sont donc **conformes et ne bloquent pas la mise en ligne**, contrairement à ce que plusieurs relecteurs de zone ont noté. Ils sont non conformes quand ils portent sur une donnée publique (voir section 2).

---

## 1. Points écrits « de mémoire » : verdict

| Affirmation | Fichier | Verdict | Source |
|---|---|---|---|
| Pas d'impôt successoral en Norvège (supprimé en 2014) | norvege.md:99 | **Exact.** Le marquage peut rester. Ajouter qu'il n'existe aucune convention successorale franco-norvégienne (voir la fiche Norvège). | BOFiP BOI-ANNX-000306 : convention du 19/12/1980, IR-IF seulement |
| Pas d'impôt successoral en Suède (supprimé en 2005) | suede.md:102 | **Exact.** En revanche, il est faux de présenter la convention successorale comme hypothétique : elle **existe** (voir la fiche Suède). | BOFiP : conventions du 24/12/1936 (S) et du 8/6/1994 (S-D) |
| Pas d'impôt successoral en Estonie | estonie.md:79 | **Exact.** Aucune convention successorale. | BOFiP : convention du 28/10/1997, IR-IF seulement |
| Convention autrichienne | autriche.md:106, 112 | La convention sur le revenu existe (signée le 26/3/1993). **Une convention successions et donations existe aussi, signée le même jour** : le guide la dit « éventuelle ». L'Autriche n'a plus d'impôt successoral depuis le 1er août 2008, ce que le guide ne dit pas. | BOFiP (Autriche, 26/3/1993, S-D) |
| Convention hongroise | hongrie.md:102, 108 | La convention du 28/4/1980 porte sur le revenu et la fortune. **Il n'y a pas de convention successorale** : écrire qu'elle n'existe pas au lieu de « éventuelle ». | BOFiP |
| Convention tchèque | tchequie.md:102, 110 | La convention du 28/4/2003 porte sur le revenu et la fortune. Il n'y a pas de convention successorale. La Tchéquie a supprimé l'impôt successoral en 2014 (les transmissions relèvent de l'impôt sur le revenu, avec une exonération des proches) : à indiquer avec la mention « à vérifier ». | BOFiP |
| Régime israélien des nouveaux immigrants | israel.md:14, 115, 162 | **Exact** : exonération de 10 ans des revenus de source étrangère (amendement 168). La fin de la dispense de déclaration en 2026 est bien marquée « à vérifier ». Israël ne perçoit pas de droits de succession depuis 1981. La convention du 31/7/1995 porte sur le revenu et la fortune, pas sur les successions. | BOFiP ; Israel Tax Authority |
| Convention franco-allemande de 2006 | allemagne.md:14, 131 | **Exact** : signée le 12/10/2006, successions et donations. | BOFiP |
| Convention franco-belge de 1959 | belgique.md:135 | **Exact** : signée le 20/1/1959, successions et droits d'enregistrement. | BOFiP |
| Régime portugais IFICI | portugal.md:93 | **Exact** : article 58-A de l'EBF, taux de 20 % pendant 10 ans sur les revenus d'activités éligibles, pensions exclues. | Portal das Finanças |
| Maroc, réduction de 80 % | maroc.md:58, 63, 137 | **À corriger** : le taux est exact, mais la condition est mal écrite (voir la fiche Maroc). | CGI marocain, art. 76 ; Guide fiscal MRE 2025 |
| Tunisie, déduction de 80 % | tunisie.md:58, 63, 134 | **Exact** : 80 % du montant des pensions de source étrangère transférées est exclu de l'assiette. Le marquage peut rester. | Code de l'IRPP tunisien |

---

## 2. Constats transversaux (cohérence et scripts)

### 2.1 Résultats des scripts

| Contrôle | Résultat |
|---|---|
| Liste noire (SPEC 7) | 0 occurrence dans les 61 fichiers. Les « sans risque » relevés lors de la relecture précédente ont été corrigés. |
| Tirets cadratins et demi-cadratins | 0. |
| Tutoiement | 0. |
| « expatriés originaires d'Europe », « Français et Européens » | 0. |
| Liens internes | **0 lien cassé.** Tous visent une `url:` existante ou une `nouvelle_url` de `migration.csv`. |
| Liens externes mal formés | 2 URL impots.gouv.fr sans barres obliques ni extension, donc cassées : **etats-unis.md:98** (`https://impots.gouv.fr/10conventionsetats-unis…fd1836pdf`) et **norvege.md:107** (`https://www.impots.gouv.fr/10conventionsnorvege…fd1966pdf`). Remplacer par le chemin réel `https://www.impots.gouv.fr/sites/default/files/media/10_conventions/<pays>/<fichier>.pdf`. |
| Formules de recherche | Un grand nombre dans les guides harmonisés d'Afrique, d'Asie et du Moyen-Orient : « nous préférons le dire », « la source officielle lue », « ce qu'on sait et ce qu'on ignore », « nous n'avons pas trouvé », « d'après nos sources », « selon les éléments relevés ». Le détail est donné fichier par fichier. Les guides réécrits n'en gardent qu'une : le pied de page « tout seuil, taux ou délai **non lu à la source** est marqué… » (mineur, voir 2.4). |

### 2.2 Règlement (UE) 650/2012

L'énoncé est cohérent dans les 26 guides de l'UE. Le Danemark (danemark.md:91, 141) et l'Irlande (irlande.md:127) sont bien présentés comme non liés par le règlement. Trois divergences restent à corriger :

- **canada.md:94** (bloquant) et **suisse.md:87** (important) laissent croire que le règlement ne joue pas pour un pays tiers. Or, pour un notaire ou un juge français, il est d'application universelle (art. 20) et vise l'ensemble des biens.
- **israel.md:14 et 174** : « un juge ou un notaire français *peut* l'appliquer ». Le notaire *applique* le règlement ; il n'a pas le choix. Aligner sur norvege.md:125 (« Un notaire français l'applique néanmoins à votre succession »).
- **Les guides hors UE ne le mentionnent pas** (Royaume-Uni, tous les guides d'Asie, du Moyen-Orient sauf Israël, et d'Afrique sauf Maroc et Tunisie). Pour un public français, c'est la règle de départ.

**Formulation type à reprendre partout :** « Les autorités de [pays] appliquent leurs propres règles. Un notaire ou un juge français applique le règlement (UE) n° 650/2012, même lorsque la loi désignée est celle d'un pays tiers : loi de la dernière résidence habituelle, sauf choix de la loi nationale par testament. Les deux approches peuvent aboutir à des solutions différentes. »

### 2.3 Conventions successorales : « éventuelle » ou « à vérifier » alors que la réponse est connue

La liste BOFiP des conventions en vigueur (BOI-ANNX-000306) tranche chaque cas. Aucun guide ne doit écrire « l'existence d'une convention est à vérifier ».

| Le guide écrit « éventuelle » ou « à vérifier », mais une convention successorale **existe** | Le guide écrit « éventuelle » ou « à vérifier », mais **aucune** convention successorale n'existe |
|---|---|
| Autriche (26/3/1993) ; Suède (1936 et 8/6/1994) ; Espagne (8/1/1963) ; Finlande (25/8/1958) ; Canada (2/5/1975, avenant 1995) ; Côte d'Ivoire (6/4/1966) ; Bénin (27/2/1975, à développer) ; Bahreïn (10/5/1993) ; Qatar (4/12/1990) ; Italie (20/12/1990, non citée par le guide) | Norvège, Estonie, Hongrie, Tchéquie, Pologne, Grèce, Pays-Bas, Luxembourg, Danemark, Kenya, Angola, Turquie, Jordanie |

**Royaume-Uni :** la convention du 21/6/1963 est **en vigueur**. royaume-uni.md:92 écrit qu'elle « a existé » : c'est un bloquant.

### 2.4 Autres points de cohérence

- **Prélèvements sociaux** : aucun taux n'est cité dans les guides. Maroc, Tunisie, Kenya, Rwanda et Arabie saoudite renvoient tous à la situation personnelle : c'est cohérent.
- **Convention franco-suisse dénoncée** : seul suisse.md en parle. La date du 1er janvier 2015 y est exacte.
- **Accords de sécurité sociale** : il faut l'écrire de la même façon partout. Formulation : « Le Cleiss ne recense pas d'accord de sécurité sociale entre la France et [pays] ». Plusieurs guides présentent encore l'absence d'accord comme « à vérifier » (Afrique du Sud, Angola, Égypte, Nigeria, Maurice, Kenya, Malaisie, Singapour, Hong Kong, Oman, Qatar, Koweït, Bahreïn, Arabie saoudite).
- **Paragraphe de marque** : 11 guides écrivent « Expat Capital accompagne les expatriés » ou « les Français qui s'installent à l'étranger » : coree-du-sud:199, hong-kong:205, malaisie:203, singapour:197, thailande:192, arabie-saoudite:206, bahrein:186, emirats-arabes-unis:177, koweit:185, oman:183, qatar:171. Aligner sur « les Français qui vivent à l'étranger » (mineur).
- **« [à compléter] » sur une donnée publique**, contraire à la décision 8 (important) : jordanie.md:138 et 140, koweit.md:137, qatar.md:22, turquie.md:168. Remplacer par le chiffre daté du registre consulaire ou supprimer la phrase.
- **Ligne de tableau vide dans les guides UE harmonisés.** La ligne « Impôt successoral local | Taux, exonérations et délais propres à [pays] » laisse supposer un impôt qui n'existe pas toujours. Elle figure dans bulgarie, chypre, croatie, irlande, italie, lettonie, lituanie, malte, roumanie, slovaquie et slovenie. Il faut la remplir pays par pays (voir les fiches). Important.
- **Paragraphe répété** dans tous les guides réécrits : « Tout taux d'imposition, tout seuil et tout délai cité par un tiers (banque, forum, intermédiaire) est à confirmer… ». Le pied de page « Sources officielles » dit déjà la même chose. Supprimer l'un des deux (mineur, remplissage).

---

## 3. Constats par fichier : guides réécrits

### europe/suisse.md
- **suisse.md:97 : bloquant.** « un accord de 1983 prévoit un traitement particulier pour les frontaliers travaillant à Genève (imposition en France…) ». Les deux régimes sont inversés. **Correction :** « Le régime dépend du canton de travail. Le frontalier qui travaille à Genève est imposé à la source en Suisse ; le canton reverse aux départements de l'Ain et de la Haute-Savoie une compensation de 3,5 % des rémunérations brutes (accord du 29 janvier 1973). Le frontalier qui travaille dans l'un des huit cantons de l'accord du 11 avril 1983 (Berne, Soleure, Bâle-Ville, Bâle-Campagne, Vaud, Valais, Neuchâtel, Jura) est imposé en France, qui reverse 4,5 % des rémunérations brutes à la Suisse. Les autres cantons appliquent la convention de 1966. À vérifier à la date de publication. » Source : réponse ministérielle AN QE 37753 (15e législature).
- **suisse.md:87, 121, 134 : important.** « Le règlement européen sur les successions ne lie pas la Suisse : la loi applicable se détermine par des règles suisses et françaises ». **Correction :** reprendre la formulation type de 2.2. La date du 1er janvier 2015 (fin de la convention de 1953) est exacte.
- **suisse.md:95 : mineur.** Ajouter que la taxation ordinaire ultérieure devient obligatoire au-delà d'un revenu brut de 120 000 CHF (à vérifier à la date de publication).
- **suisse.md:39 : mineur, ton.** « Aucun montant de ressources n'est donné par la page consultée ». **Correction :** « Aucun montant n'est fixé au niveau fédéral : demandez-le à l'autorité cantonale. »

### europe/royaume-uni.md
- **royaume-uni.md:92 : bloquant.** « Une convention franco-britannique en matière de droits de succession a existé depuis 1963 ». **Correction :** « La convention franco-britannique du 21 juin 1963 sur les droits de succession reste en vigueur. Elle repose sur le domicile : son articulation avec le critère de résidence de longue durée appliqué depuis le 6 avril 2025 est à vérifier à la date de publication. »
- **royaume-uni.md:92 : mineur.** Ajouter la formulation type du règlement 650/2012 (2.2).
- **Vérifié sans constat :** IHT fondé sur 10 années de résidence sur 20 depuis le 6/4/2025 ; régime FIG de 4 ans ; ISA de 20 000 £ en 2026-2027 ; test des 183 jours.

### europe/espagne.md
- **espagne.md:88 : important.** « Ce guide ne retient aucune hypothèse sur une convention franco-espagnole… son existence et son périmètre sont à vérifier ». **Correction :** « La convention franco-espagnole du 8 janvier 1963 tend à éviter les doubles impositions en matière de successions ; elle ne couvre pas les donations. Son application à votre patrimoine se fait examiner avant d'agir. »
- **Vérifié sans constat :** certificat sous trois mois ; 183 jours ou centre des intérêts économiques ; régime Beckham, impôt sur la fortune et ISGF déjà marqués.

### europe/portugal.md
- RAS sur le fond. Vérifié : 28 % (CIRS, art. 72) ; droit de timbre de 10 % avec exonération du conjoint, des descendants et des ascendants (marqué) ; IFICI (art. 58-A EBF, 20 %, 10 ans, pensions exclues) ; pensions privées imposables dans l'État de résidence, pensions publiques dans l'État qui les verse.
- **portugal.md:35 : mineur.** « Le texte relevé date de 2023 » expose la recherche. **Correction :** « (taux à vérifier à la date de publication) ».

### europe/belgique.md
- **belgique.md:14, 33, 132 : bloquant (règle périmée).** La taxe de 10 % sur les plus-values d'actifs financiers est présentée comme un projet « discuté pour 2026 », à ne tenir « ni pour acquise ni pour écartée ». Elle a été adoptée (vote définitif début avril 2026, publication au Moniteur belge le 21 avril 2026) et s'applique aux cessions réalisées depuis le 1er janvier 2026 (SPF Finances, https://fin.belgium.be/fr/particuliers/declaration-impot/revenus/taxe-plus-values). **Correction :** « Depuis le 1er janvier 2026, les plus-values sur actifs financiers réalisées par un résident belge sont taxées à 10 %, au-delà d'une exonération annuelle (montant à vérifier à la date de publication sur le site du SPF Finances). »
- **belgique.md:33 : mineur, ton.** « Plusieurs points reviennent dans les discussions entre résidents » et « dans la rédaction habituellement citée ». **Correction :** énoncer la règle, par exemple « Le précompte mobilier est de 30 % (à vérifier…) ».
- **belgique.md:91, 129 : mineur.** Préciser que la convention sur le revenu en vigueur est celle du 10 mars 1964. La nouvelle convention signée le 9 novembre 2021 n'est pas entrée en vigueur (réponse ministérielle AN QE 1362, 17e législature).
- **Vérifié :** convention du 20/1/1959 (successions) ; taxe sur les comptes-titres de 0,15 % (marquée).

### europe/luxembourg.md
- **luxembourg.md:128 (et :90) : bloquant.** « Pour une pension du secteur privé, la règle courante des conventions prévoit l'imposition dans l'État de résidence », en réponse à la question sur la pension française. Selon l'article 17 § 2 de la convention du 20 mars 2018 (en vigueur depuis le 19 août 2019), les pensions versées par un régime légal de sécurité sociale restent imposables dans l'État de source. **Correction :** « Selon la convention du 20 mars 2018, une pension versée par un régime légal de sécurité sociale (régime de base) est imposable dans l'État qui la verse : une pension de base française reste imposable en France. Les pensions privées relèvent en principe de l'État de résidence. Le traitement des retraites complémentaires est à vérifier. » Source : communiqué du gouvernement luxembourgeois du 16/3/2018 ; BOFiP BOI-INT-CVB-LUX.
- **luxembourg.md:14, 82 : important.** Le guide renvoie à une convention successorale à vérifier. Il n'en existe pas. **Correction :** « Il n'existe pas de convention franco-luxembourgeoise sur les successions : chaque pays applique son droit interne, et le crédit d'impôt de l'article 784 A du CGI ne corrige la double imposition qu'en partie. »
- **luxembourg.md:58 : mineur, ton.** « Cette page date de 2014 selon son propre bas de page ». **Correction :** « Les conditions sont à confirmer auprès du Centre commun de la sécurité sociale. »

### europe/allemagne.md
- **allemagne.md:57 : bloquant (chiffre faux).** « si leur revenu reste sous 603 euros par mois ». En 2026, le plafond général de la couverture familiale est de **565 euros** par mois (1/7 de la Bezugsgröße). 603 euros est le plafond en cas de mini-job. **Correction :** « … sous un plafond de revenu (565 euros par mois en 2026, 603 euros pour un mini-job, à vérifier à la date de publication) ». Source : ministère fédéral de la santé, page « gesetzlich Versicherte » ; HEK, fiche 2026.
- **Vérifié :** taux de 14,6 % ; supplément moyen de 2,9 % en 2026 ; Abgeltungsteuer de 25 % ; convention successions du 12/10/2006.

### europe/autriche.md
- **autriche.md:106 : important.** « l'impôt successoral autrichien et ses éventuelles évolutions sont à vérifier… La convention bilatérale éventuelle… ». **Correction :** « L'Autriche ne perçoit plus d'impôt sur les successions et donations depuis le 1er août 2008 (à vérifier à la date de publication sur bmf.gv.at) ; certaines transmissions d'immeubles supportent un droit de mutation. La France et l'Autriche sont liées par une convention en matière de successions et de donations du 26 mars 1993 ; son application à vos biens est à faire examiner. »
- **autriche.md:112 : mineur.** Dater la convention sur le revenu (26 mars 1993).
- **Vérifié :** 25 % sur les intérêts bancaires, 27,5 % sur les autres revenus du capital ; cotisation maladie de 3,87 % et 3,78 % (WKO 2026).
- **autriche.md:14, 132 : mineur, ton.** « non confirmé », « Délai non confirmé ». **Correction :** « à vérifier auprès du bureau des impôts ».

### europe/hongrie.md
- **hongrie.md:102 : important.** **Correction :** « Il n'existe pas de convention franco-hongroise en matière de successions. La Hongrie perçoit un droit de succession dont sont exonérés les héritiers en ligne directe et le conjoint survivant ; taux et exonérations sont à vérifier à la date de publication auprès de NAV. »
- **hongrie.md:108, 110 : important, ton.** « Les pages de NAV lues ne définissent pas la résidence fiscale » ; « Plusieurs synthèses fiscales indiquent… Ces sources sont secondaires et divergent ». **Correction :** « Les revenus du capital sont imposés à 15 %, avec dans certains cas une contribution sociale de 13 % (taux et champ à vérifier à la date de publication auprès de NAV). » Dater la convention : 28 avril 1980.

### europe/tchequie.md
- **tchequie.md:102 : important.** **Correction :** « Il n'existe pas de convention franco-tchèque en matière de successions. La Tchéquie n'a plus d'impôt successoral distinct depuis 2014 ; les biens reçus par héritage relèvent de l'impôt sur le revenu, avec une exonération pour les proches (à vérifier à la date de publication). »
- **tchequie.md:108 : RAS.** 15 % puis 23 % au-delà de 36 fois le salaire moyen, soit 1 762 812 CZK en 2026 : le calcul est cohérent. Le critère des 183 jours est vérifié.
- **tchequie.md:110 : mineur, ton.** « Aucun régime spécial… n'est présenté ici : s'il en existe un, il est à vérifier ». Supprimer la phrase. Dater la convention : 28 avril 2003.

### europe/danemark.md
- **danemark.md:107 (et :112, :147, :168) : bloquant.** « Une convention fiscale entre la France et le Danemark existe pour départager ces cas ». C'est faux : le Danemark a dénoncé la convention de 1957 avec effet au 1er janvier 2009, et aucune autre ne l'a remplacée. **Correction :** « Il n'existe plus de convention fiscale entre la France et le Danemark depuis le 1er janvier 2009. Chaque pays applique son droit interne, sans règle de départage en cas de double résidence : le risque de double imposition s'examine avant l'installation. » Supprimer ensuite toute mention de « la convention ». Source : impots.gouv.fr, PDF « Convention avec le Danemark, sa dénonciation a pris effet au 1er janvier 2009 ».
- **danemark.md:95 : important.** **Correction :** « Aucune convention franco-danoise ne s'applique aux successions. »
- **danemark.md:31, 125 : mineur.** « le compte bancaire danois ne s'ouvre qu'après avoir reçu [la carte d'impôt] » n'est pas confirmé. La page Life in Denmark lie l'ouverture du compte au numéro CPR. Reformuler ou marquer.
- **danemark.md:40 : mineur.** « 366e jour » : à marquer.
- **Vérifié :** aktiesparekonto, 174 200 DKK et 17 % (skat.dk) ; Danemark hors règlement 650/2012.

### europe/finlande.md
- **finlande.md:81 : important.** **Correction :** « La convention franco-finlandaise du 25 août 1958 tend à éviter les doubles impositions en matière de successions (elle ne vise pas les donations). »
- **finlande.md:87 : mineur, ton.** Supprimer « la page de Vero citée à ce sujet ».

### europe/norvege.md
- **norvege.md:99 : important.** « L'existence d'une convention bilatérale franco-norvégienne en matière de succession est à vérifier ». **Correction :** « Il n'existe pas de convention franco-norvégienne en matière de successions. » L'absence d'impôt successoral depuis 2014 est exacte.
- **norvege.md:107 : important.** Le lien de la convention est cassé (voir 2.1).
- **Vérifié :** 183 jours sur 12 mois ou 270 jours sur 36 mois (Skatteetaten) ; 22 % sur les revenus d'actifs virtuels ; convention du 19/12/1980.

### europe/suede.md
- **suede.md:102 : important.** « L'existence d'une convention bilatérale franco-suédoise en matière de succession est à vérifier ». **Correction :** « La France et la Suède sont liées par des conventions en matière de successions (24 décembre 1936) et de successions et donations (8 juin 1994), même si la Suède ne perçoit plus d'impôt successoral depuis 2005. »
- **suede.md:45 : RAS.** L'ISK (franchise de 300 000 SEK, forfait de 3,55 % en 2026) est marqué « à vérifier ».

### europe/estonie.md
- **estonie.md:79 : important.** **Correction :** « Il n'existe pas de convention franco-estonienne en matière de successions. »
- **estonie.md:87 : mineur.** L'abattement de base est de 7 848 euros pour 2024 et 2025. Depuis 2026, l'abattement est uniforme, à 700 euros par mois : à vérifier sur emta.ee et à remplacer. Supprimer « selon la version estonienne de cette page » (formule de recherche) et « s'il en existe un, il est à vérifier ».

### europe/pologne.md
- **pologne.md:76 : important.** **Correction :** « Il n'existe pas de convention franco-polonaise sur les successions. »
- **pologne.md:84 : mineur, ton.** Supprimer « Aucun régime spécial… s'il en existe un ».
- **pologne.md:29, 82 : mineur.** Préciser que les intérêts relèvent du prélèvement de 19 %, et que la résidence fiscale suppose plus de 183 jours ou le centre des intérêts vitaux (à vérifier).

### europe/grece.md
- **grece.md:100 : important.** **Correction :** « Il n'existe pas de convention franco-grecque en matière de successions. »
- **grece.md:112 : important (paragraphe creux).** « Leur existence est largement connue ». **Correction :** nommer les régimes. Article 5A : forfait annuel de 100 000 € sur les revenus étrangers pendant 15 ans, sous condition d'investissement. Article 5B : 7 % sur les revenus étrangers des titulaires d'une pension étrangère, pendant 15 ans. Article 5C : exonération de 50 % des revenus d'activité pendant 7 ans. Conditions modifiées par la loi 5313/2026, à vérifier à la date de publication. Source : AADE, page « alternative taxation 5A, 5B, 5C ».
- **grece.md:35, 71, 106, 108, 189 : mineur, ton.** « Certaines pages officielles datent de 2022 », « plusieurs synthèses comptent les jours… », « relevés en novembre 2026 ». Supprimer.

### europe/pays-bas.md
- **pays-bas.md:102 : important.** « n'est pas citée ici faute de certitude ». **Correction :** « Il n'existe pas de convention franco-néerlandaise en matière de successions. »
- **pays-bas.md:49 : mineur.** Box 3 en 2026 (36 % ; 1,28 % ; 6,00 % ; 2,70 % ; abattement de 59 357 €) : vérifié. Ajouter que les pourcentages sont provisoires.

### amerique-du-nord/canada.md
- **canada.md:94 : bloquant.** « Le règlement européen sur les successions ne s'applique pas à un bien situé au Canada ». **Correction :** formulation type de 2.2.
- **canada.md:94 : important.** « Ce guide ne cite aucune convention France-Canada sur les successions ». **Correction :** « La convention fiscale franco-canadienne du 2 mai 1975, modifiée en 1995, vise aussi les droits de succession. Elle permet, sous conditions et dans une limite, d'imputer l'impôt canadien sur les gains réputés réalisés au décès sur les droits de succession français. » Source : réponse ministérielle AN QE 76478 (14e législature).
- **canada.md:104, 131 : important.** Les revenus antérieurs à l'arrivée « doivent être déclarés ». Selon l'ARC, ils ne sont pas imposés : ils sont seulement indiqués pour calculer les prestations et crédits. **Correction :** « …ne sont pas imposés au Canada, mais ils sont à indiquer pour le calcul de vos prestations et crédits ».

### amerique-du-nord/etats-unis.md
- **etats-unis.md:98 : important.** L'URL de la convention de 1978 est cassée (2.1). Mentionner aussi l'avenant du 8 décembre 2004.
- **Vérifié sans constat :** exonération fédérale de 15 M$ en 2026 ; seuil de New York à 7,35 M$ ; FBAR ; formulaire 8938 ; abattement de 60 000 $ pour un non-résident (marqué) ; exclusion annuelle de 19 000 $.

### afrique/maroc.md
- **maroc.md:56, 60, 140 : bloquant.** « Une pension liée à une fonction publique suit une règle propre, qui renvoie en principe l'imposition à l'État qui la verse, donc à la France » et « Une pension de fonction publique reste imposée en France ». La convention du 29 mai 1970 dit le contraire. Son article 17 prévoit : « Les pensions et les rentes viagères ne sont imposables que dans l'Etat contractant où le bénéficiaire a son domicile fiscal ». L'article 19 (rémunérations publiques) vise les rémunérations « autres que les pensions ». **Correction :** « L'article 17 de la convention rend toutes les pensions, publiques comme privées, imposables seulement dans l'État du domicile fiscal du bénéficiaire. Un retraité de la fonction publique domicilié au Maroc y est donc imposé, à la différence de la plupart des autres conventions. À faire confirmer pour votre cas. » Corriger aussi la FAQ (ligne 140).
- **maroc.md:58 : important.** « la nature du compte de réception (en dirhams convertibles) ». L'article 76 du CGI marocain accorde une réduction de 80 % **de l'impôt** dû sur la pension de source étrangère, à condition que les sommes soient **transférées à titre définitif en dirhams non convertibles**. **Correction :** « …une réduction de 80 % de l'impôt correspondant aux sommes transférées à titre définitif au Maroc en dirhams non convertibles (conditions à vérifier à la date de publication sur tax.gov.ma) ». Ajouter l'abattement forfaitaire sur les pensions (70 % jusqu'à 168 000 MAD par an, puis 40 %, à vérifier).
- **maroc.md:58, 63, 137 : mineur, ton.** « dans la rédaction souvent citée ». **Correction :** « 80 % (à vérifier à la date de publication) ».
- **maroc.md:104 : RAS.** Les critères de départage sont fidèles à l'article 2 (foyer permanent, centre des activités professionnelles, séjour le plus long).
- **maroc.md:100 : RAS.** L'article 26 § 3 sur les valeurs mobilières marocaines est fidèle au texte. Retirer seulement « consultée » de « la convention fiscale consultée ».

### afrique/tunisie.md
- **tunisie.md:56, 137 : important.** « une pension liée à une fonction publique dans l'État qui la verse ». L'article 25 de la convention de 1973 rend les pensions versées « au titre d'un emploi antérieur » imposables seulement dans l'État de résidence. L'article 26 (fonctions publiques) renvoie aux conditions de l'article 22 et ne pose pas de règle d'imposition par l'État payeur. La règle annoncée n'est donc pas dans le texte. **Correction :** « Le traitement des pensions publiques (articles 25 et 26) est à faire confirmer avant le départ : ne présumez pas qu'elles restent imposées en France. » À faire valider par un fiscaliste.
- **tunisie.md:96 : RAS.** Articles 30 à 36 (immeubles, titres, créances) et date d'entrée en vigueur du 1er avril 1975 : fidèles au texte.
- **tunisie.md:58, 134 : mineur, ton.** « la règle habituellement citée ». **Correction :** « 80 % (à vérifier à la date de publication) ».

### moyen-orient/israel.md
- **israel.md:14, 174 : important.** « peut l'appliquer » : voir 2.2.
- **israel.md:103 : mineur.** « il est souvent indiqué qu'Israël ne perçoit pas de droits de succession » et « selon les éléments relevés ». **Correction :** « Israël ne perçoit pas de droits de succession depuis 1981 (à vérifier à la date de publication). La convention du 31 juillet 1995 vise le revenu et la fortune, pas les successions. »
- **israel.md:109 : mineur, ton.** « D'après les éléments relevés sur le site de l'administration fiscale française ». Supprimer.
- **israel.md:115 : mineur.** « Une grande partie des Français installés en Israël en relèvent » : affirmation non sourcée, à supprimer.

---

## 4. Constats par fichier : guides harmonisés

### Europe

- **bulgarie.md:141 : important.** La ligne « Impôt successoral » est vide. **Correction :** « Impôt communal ; conjoint et descendants exonérés ; autres héritiers taxés à des taux faibles fixés par la commune, à vérifier à la date de publication. »
- **bulgarie.md:77 : important.** La cotisation minimale de 24,81 € « annoncée par la presse » n'est pas confirmée. Renvoyer à la CNAM.
- **bulgarie.md:20, 32, 43, 67, 102, 181 : mineur.** Formules de recherche (« sources secondaires », « échanges d'agents relayés sur migration.bg »). À retirer.
- **chypre.md:134 : important.** Chypre a supprimé les droits de succession en 2000. **Correction :** « Pas d'impôt successoral à Chypre depuis 2000 ; frais de transfert immobilier ; à vérifier à la date de publication. »
- **chypre.md:~99-126 et 67 : important.** Barème 2026, dividendes à 5 % et GESY (2,65 %, 4 %) : à marquer « à vérifier ». La nouvelle convention du 11/12/2023 n'est pas en vigueur : à marquer.
- **croatie.md:134 : important.** Impôt croate sur les successions : proches exonérés, autres héritiers imposés. À écrire avec la mention « à vérifier ».
- **croatie.md:95 : important.** Les taux de 15 à 23 % et de 25 à 33 % ne sont pas confirmés (sources divergentes). Marquer et renvoyer à porezna-uprava.gov.hr.
- **croatie.md:69, 97 : mineur.** « pages officielles consultées », « la source consultée ». À retirer.
- **irlande.md:134 : important.** **Correction :** « Capital Acquisitions Tax de 33 % au-delà d'un seuil fixé selon le lien de parenté (groupe A : 420 000 € depuis le 7 octobre 2026 ; conjoint exonéré ; à vérifier sur revenue.ie). »
- **irlande.md:~84, 146 : important.** Exit tax de 38 % en 2026, ramenée à 35 % à partir du 1er janvier 2027 (Revenue eBrief 16/26). Supprimer « Des sources plus anciennes mentionnent 41 % ». Le DIRT de 33 % est à marquer.
- **italie.md:134 et section succession : important.** L'impôt successoral italien est national, pas local. Citer la convention franco-italienne du 20 décembre 1990 (successions et donations), que le guide omet.
- **italie.md:91 : important.** Forfait de 300 000 € (50 000 € par membre de la famille) pour les transferts de résidence à partir du 1er janvier 2026 (loi 199/2025) : à préciser et à marquer.
- **italie.md:67 : important.** « Des sources secondaires décrivent un taux de 7,5 %… ». Supprimer les taux, garder le minimum de 2 000 € avec la mention « à vérifier ».
- **italie.md:65, 87, 95, 20 : mineur.** Formules de recherche à retirer.
- **lettonie.md:125 : important.** Pas d'impôt successoral en Lettonie. **Correction :** l'écrire avec la mention « à vérifier ».
- **lettonie.md:67 : important.** « Une presse locale de novembre 2025 annonçait… ». **Correction :** « Les conditions d'accès aux soins financés par l'État sont à vérifier auprès du NVD. »
- **lettonie.md:89, 93, 147 : important.** Le taux de 25,5 % est énoncé comme certain à la ligne 93 et « à confirmer » à la ligne 89. Harmoniser avec la mention « à vérifier » et retirer « sources secondaires ».
- **lituanie.md:131 : important.** Impôt successoral lituanien de 5 à 10 %, proches exonérés : à écrire avec la mention « à vérifier ».
- **lituanie.md:20, 42, 51, 62 : mineur.** Formules de recherche.
- **malte.md:122 : important.** **Correction :** « Pas d'impôt successoral, mais un droit de 5 % sur les immeubles hérités, avec des exonérations (mtca.gov.mt), à vérifier à la date de publication. »
- **malte.md:91 : important, paragraphe creux.** Préciser le régime d'imposition sur la base des sommes rapatriées (remittance basis) ou supprimer la phrase.
- **roumanie.md:133 : important.** Pas d'impôt successoral général en Roumanie : à écrire avec la mention « à vérifier ».
- **roumanie.md:65-71, 94, 116 : important.** Montants de 2025 (salaire minimum, seuils de pension) et dividendes à 16 % : marquer « montants de 2025, à vérifier ».
- **roumanie.md:48 : mineur.** « faute de source claire consultée ».
- **slovaquie.md:131 : important.** Impôt successoral supprimé (2004) : à écrire.
- **slovaquie.md:15, 28, 147 : important.** Délais de 10 jours, 30 jours et 8 jours incohérents entre eux : à harmoniser et marquer.
- **slovaquie.md:73, 150 : important.** « amende de 331 euros qui circule » : formule de recherche.
- **slovenie.md:130 : important.** Impôt slovène sur les successions : conjoint et enfants exonérés, autres héritiers imposés (fu.gov.si). À écrire.
- **slovenie.md:71, 93, 113 : mineur.** Formules de recherche ; chiffres de 2021 à marquer.

### Afrique

- **cote-d-ivoire.md:109, 189 : important.** « une éventuelle convention fiscale ». **Correction :** « La France et la Côte d'Ivoire sont liées par une convention du 6 avril 1966, modifiée trois fois, qui vise l'impôt sur le revenu, la fortune, les successions et les droits d'enregistrement. » Compléter la ligne 142 (successions).
- **cote-d-ivoire.md:70, 186 : important.** Un accord de sécurité sociale existe (Cleiss) : l'écrire.
- **cote-d-ivoire.md (ensemble) : important.** Peu de contenu sourcé ; l'encadré :155 « Zones déconseillées » ne cite aucune zone (paragraphe creux). Compléter à partir de diplomatie.gouv.fr ou retirer.
- **egypte.md:108, 180 : important.** « une éventuelle convention ». **Correction :** « Convention du 19 juin 1980, impôt sur le revenu et fortune, sans les successions. »
- **egypte.md:15, 98, 159 : important.** « L'Égypte n'est pas un pays à fiscalité attractive » : jugement non sourcé, qui contredit le « barème non confirmé ». **Correction :** « Aucun régime de faveur n'est confirmé ; barème à vérifier. »
- **egypte.md:64 : important.** Absence d'accord de sécurité sociale : à écrire (2.4).
- **egypte.md:20, 24, 56, 98, 174, 198 : mineur.** Formules de recherche, dont « plutôt qu'un chiffre avancé de mémoire ».
- **afrique-du-sud.md:146 : important.** Seuil du Master : 250 000 R (et non 125 000 R), à marquer.
- **afrique-du-sud.md:121 : important.** Allocation discrétionnaire de 2 M R (circulaire SARB 6/2026). Supprimer « alors que les éditions plus anciennes indiquent 1 million ».
- **afrique-du-sud.md:106 : important.** Entrée en vigueur au 27/9/1995 non confirmée : la marquer ou citer seulement la signature (8/11/1993).
- **afrique-du-sud.md:66 : important.** Statistiques de santé (73,1 %, 25,4 %, 15,7 %) non confirmées : marquer.
- **afrique-du-sud.md:15, 20, 26, 62, 106, 119, 165 : mineur.** Formules de recherche. Ligne 26 : « Deux précisions » est suivi de quatre puces.
- **angola.md:66, 109, 147, 205 : important.** Écrire à plat : aucun accord de sécurité sociale, aucune convention fiscale, aucune convention successorale.
- **angola.md:107, 145, 146 : important.** Note KPMG sur le nouveau code IRS ; taux de 2 % et délais de 60 et 90 jours : marquer « à vérifier ».
- **angola.md (9 lignes) : mineur.** Formules de recherche.
- **benin.md:137 : important.** La convention du 27/2/1975 couvre les successions (en vigueur depuis le 8/11/1977) : l'écrire.
- **benin.md:66, 68 : important.** Détail de l'accord de sécurité sociale de 1979 à marquer.
- **benin.md:24, 36, 57, 78, 100, 117 : mineur.** Formules de recherche, dont « nous préférons le dire ».
- **gabon.md:143 : important.** L'article 611 est exact, mais le guide omet le prélèvement libératoire de 10 % sur les liquidités de l'actif successoral (art. 612-613 du CGI gabonais 2025) : l'ajouter.
- **gabon.md:15, 216 : important.** L'encadré dit que la fiscalité n'est pas confirmée, alors qu'elle est détaillée plus bas : incohérence à corriger.
- **gabon.md:67 : important.** Détail de l'accord de sécurité sociale à marquer.
- **gabon.md (10 lignes) : mineur.** Formules de recherche.
- **kenya.md:95, 132, 186 : important.** **Correction :** « La convention (4/12/2007, en vigueur le 1/11/2010) ne vise que l'impôt sur le revenu : aucune convention ne règle les successions. »
- **kenya.md:36, 192 : important.** 1 993 inscrits, selon un résumé de l'UFE (source privée) : citer le mémento officiel ou marquer.
- **kenya.md (9 lignes) : mineur.** Formules de recherche.
- **maurice.md:53 : important.** Seuils du permis permanent non marqués.
- **maurice.md:57, 140 : important.** Écrire à plat l'absence d'accord de sécurité sociale. Absence d'impôt successoral : « non confirmée par la MRA, à vérifier ».
- **maurice.md (9 lignes) : mineur.** Formules de recherche, dont « Nous ne les décrivons pas de mémoire ».
- **nigeria.md:120, 213 : important.** **Correction :** « Convention du 27 février 1990, impôt sur le revenu seulement. »
- **nigeria.md:71 : important.** Absence d'accord de sécurité sociale à écrire.
- **nigeria.md:155 : important.** Paragraphe succession creux.
- **nigeria.md (9 lignes) : mineur.** Formules de recherche.
- **rwanda.md:127 : important.** Quotité d'un cinquième non marquée.
- **rwanda.md:129 : important.** Absence d'impôt successoral non confirmée : marquer.
- **rwanda.md:35, 186 : mineur.** Circonscription consulaire incohérente avec afrique-du-sud.md:165.
- **rwanda.md (9 lignes) : mineur.** Formules de recherche.
- **senegal.md:56 : important.** Loi n° 2026-19 du 3/9/2026 non confirmée : la marquer.
- **senegal.md:119 : important.** Articles 841 à 851 du Code de la famille : marquer.
- **senegal.md:80 : mineur.** Barème IR confirmé (CGI 2025) : ajouter « à vérifier ».
- **senegal.md (10 lignes) : mineur.** Formules de recherche.
- **Vérifiés en Afrique :** barème SARS 2027 ; estate duty (3,5 M R, 20 %, 25 %) ; Sénégal (abattement de 200 M FCFA, 2 %, 5 %) ; PAYE du Kenya et du Rwanda ; barème de Maurice ; IRPP du Gabon ; convention du Rwanda signée le 22/6/2023 et non en vigueur.

### Asie-Pacifique

- **hong-kong.md:101 : bloquant (règle périmée).** « La page du Trésor mentionne un taux plafonné à 15 % ». Depuis l'année d'imposition 2024-2025, le taux standard est de 15 % sur les premiers 5 M HKD et de 16 % au-delà. **Correction :** « Le contribuable paie le moindre du barème progressif et du taux standard (15 % jusqu'à 5 M HKD de revenu net, 16 % au-delà), à vérifier sur ird.gov.hk. »
- **hong-kong.md:67, 107, 22 : mineur.** Absence d'accord de sécurité sociale à écrire à plat ; dates de l'accord de 2010 et du décret de 2011 à marquer ; repère sans chiffre.
- **australie.md:133 : bloquant (règle périmée).** « pour les salariés gagnant plus de 450 dollars par mois ». Ce seuil de la superannuation a été supprimé au 1er juillet 2022. **Correction :** « l'employeur verse 12 % du salaire ordinaire à un fonds de pension (taux de l'année 2026-2027 à vérifier sur ato.gov.au) ».
- **australie.md:151 : important.** Écrire que l'Australie ne prélève pas de droits de succession, mais qu'un héritage peut produire des effets de plus-value (CGT) : à vérifier.
- **australie.md:127, 45, 48 : mineur.** Taux de retenue sur dividendes à préciser (0 %, 5 %, 15 %) ; niveau de titre ### à corriger en ## ; formule de recherche.
- **japon.md:71 : important.** Le seuil de cinq salariés ne concerne que les entreprises individuelles, et les taux de 9,735 % à 10,42 % ne sont pas marqués.
- **japon.md:138 : important.** Règle d'assujettissement de l'héritier étranger approximative : la resserrer d'après la page 15001 de la NTA.
- **japon.md:106, 149 : mineur.** Surtaxe de 2,1 % à marquer ; formule de recherche.
- **singapour.md:122 : important.** La retenue de 24 % sur les retraits du SRS porte sur 50 % du montant, avec une concession à 15 % possible (IRAS). Reformuler.
- **singapour.md:186 : important.** « 11 498 inscrits… d'après la presse spécialisée » contredit le chiffre d'environ 13 000 cité ensuite. Garder un seul chiffre officiel daté.
- **singapour.md:18, 177, ~108 : mineur.** Formules de recherche ; « rarement » est vague.
- **malaisie.md:~143 : important.** L'absence de droits de succession (abolis en 1991) n'est pas indiquée : l'ajouter avec la mention « à vérifier ».
- **malaisie.md:15, 83 : mineur.** « Nous n'avons trouvé aucun accord ». **Correction :** absence d'accord écrite à plat.
- **coree-du-sud.md:101, 111, 134 : important.** Formules de recherche sur les taux et la loi successorale ; « signalée dans la presse spécialisée ». Ajouter la formulation type du règlement 650/2012.
- **coree-du-sud.md:22, 152, 203 : mineur.** Formules de recherche.
- **nouvelle-zelande.md:~30 : important.** Les demandes de visa vacances-travail sont suspendues jusqu'au 7 décembre 2026 (page INZ) : l'indiquer.
- **nouvelle-zelande.md:38, 67 : important.** Formules de recherche (« n'ont pas été lues pour cet article », « Le Sénat n'avait publié aucune réponse »).
- **thailande.md:66, 126 : important.** Formules de recherche dans des phrases-clés (règle foncière des étrangers).
- **thailande.md:~101 : mineur.** La réserve « peut avoir été modifié » peut tomber : la convention de 1974 n'a pas d'avenant.

### Moyen-Orient

- **qatar.md:118 : important.** Omission : la convention du 4/12/1990 (avenant du 14/1/2008) vise les successions. Les immeubles sont imposables là où ils sont situés ; les meubles dans l'État de résidence du défunt. L'ajouter.
- **qatar.md:22 : important.** « [à compléter] » sur une donnée publique (voir 2.4).
- **qatar.md:57, 99, 126 : mineur.** Formules de recherche.
- **bahrein.md:108 : important.** « contenu à vérifier ». **Correction :** « La convention du 10 mai 1993 (avenant du 7 mai 2009) vise les successions. Les immeubles sont imposables là où ils sont situés ; les biens meubles dans l'État de résidence du défunt. »
- **bahrein.md:104 : important.** Projet d'impôt sur les sociétés « au statut pas clair » : spéculation à retirer.
- **bahrein.md:15, 36, 69, 73, 75, 100, 153, 165, 180 : important.** Formules de recherche (« d'après nos sources ») dans l'encadré et la FAQ.
- **arabie-saoudite.md:105, 107, 145 : important.** Formules de recherche dans les phrases-clés. Énoncer la règle (pas d'impôt sur le revenu des personnes physiques sur les salaires, pas de droits de succession) avec la mention « à vérifier ».
- **arabie-saoudite.md:109 : important.** Ajouter l'avenant de 2011 ; remplacer « d'après les résumés » par une référence au texte consolidé.
- **arabie-saoudite.md:66, 72, 77, 79, 180 : mineur.** Formules de recherche ; absence d'accord de sécurité sociale à écrire.
- **koweit.md:15, 71, 94, 123, 143 : important.** Formules de recherche en série.
- **koweit.md:137 : important.** « [à compléter] » sur une donnée publique.
- **koweit.md:98 : mineur.** « protocole en 1989 » : il s'agit d'un avenant du 27 septembre 1989.
- **koweit.md:18 : mineur.** Double date de fiche.
- **oman.md:57 : important.** « Partez du principe… que vous relevez du régime omanais » : la consigne est imprécise. Distinguer le contrat local du détachement.
- **oman.md:15, 144, 166, 187 : important.** Formules de recherche (absence d'accord de sécurité sociale).
- **oman.md:20, 22, 63, 65, 90-94, 137 : mineur.** Formules de recherche ; espace avant un point.
- **turquie.md:27 : important.** Le lien France-Visas concerne l'entrée en France, pas l'entrée en Turquie. Remplacer par la fiche diplomatie.gouv.fr.
- **turquie.md:97 : important.** « Une loi publiée en juin 2026 aurait modifié… » : la citer ou retirer la phrase.
- **turquie.md:136 : important.** **Correction :** « La convention du 18 février 1987 ne vise que l'impôt sur le revenu : il n'existe pas de convention successorale. La Turquie perçoit un impôt sur les successions et donations (taux à vérifier). »
- **turquie.md:101-103 : important.** Supprimer « synthèse professionnelle » ; citer la GİB.
- **turquie.md:168 : important.** « [à compléter] » sur une donnée publique.
- **turquie.md:71 : mineur.** Incohérence avec la FAQ sur l'accord de 1972.
- **turquie.md:20, 119, 150 : mineur.** Formules de recherche.
- **jordanie.md:136 : important.** Deux lectures contradictoires de la fiche de sécurité sont laissées dans le texte. Garder une version datée.
- **jordanie.md:138, 140 : important.** « [à compléter] » sur des données publiques.
- **jordanie.md:126, 20 : mineur.** Formule de recherche ; point manquant.
- **emirats-arabes-unis.md:69 : mineur.** Dater la convention (19/7/1989, avenant de 1993) ; ses articles 4 et 17 sont fidèlement rendus.
- **emirats-arabes-unis.md:41 : mineur.** Conditions du Golden visa à marquer.

---

## 5. Bloquants à corriger en priorité (10)

| # | Fichier:ligne | Erreur |
|---|---|---|
| 1 | europe/suisse.md:97 | Régimes des frontaliers inversés : Genève impose à la source en Suisse (accord de 1973) ; les huit cantons de l'accord de 1983 imposent en France. |
| 2 | europe/luxembourg.md:128 et 90 | Pension de base française présentée comme imposable au Luxembourg ; la convention de 2018 (art. 17 § 2) l'impose en France. |
| 3 | europe/danemark.md:107, 112, 147, 168 | Convention fiscale franco-danoise présentée comme en vigueur ; dénoncée avec effet au 1/1/2009. |
| 4 | afrique/maroc.md:56, 60, 140 | Pension publique dite imposable en France ; l'art. 17 de la convention de 1970 impose toutes les pensions dans l'État du domicile. |
| 5 | europe/royaume-uni.md:92 | Convention successorale de 1963 présentée comme passée ; elle est en vigueur. |
| 6 | amerique-du-nord/canada.md:94 | « Le règlement européen ne s'applique pas à un bien situé au Canada » ; il s'applique devant le notaire français. |
| 7 | europe/belgique.md:14, 33, 132 | Taxe de 10 % sur les plus-values présentée comme projet ; elle est en vigueur depuis le 1/1/2026. |
| 8 | europe/allemagne.md:57 | Plafond de la couverture familiale : 565 € en 2026 (603 € = mini-job). |
| 9 | asie-pacifique/hong-kong.md:101 | Taux standard de 15 % périmé (15 %, puis 16 % au-delà de 5 M HKD depuis 2024-2025). |
| 10 | asie-pacifique/australie.md:133 | Seuil de 450 AUD de la superannuation, supprimé en 2022. |

Viennent ensuite les « important » à traiter avant publication : les conventions successorales dites « éventuelles » (2.3), les lignes « Impôt successoral local » vides des 11 guides UE harmonisés, la condition des dirhams non convertibles (Maroc), la pension publique en Tunisie, les « [à compléter] » sur données publiques, et les formules de recherche dans les encadrés et les FAQ (Bahreïn, Koweït, Oman, Arabie saoudite, Afrique francophone).

## 6. À faire valider par un professionnel

- **Fiscaliste international :**
  - imposition des pensions publiques françaises versées à un résident tunisien (art. 25 et 26 de la convention de 1973) et marocain (art. 17), avant toute promesse dans la FAQ ;
  - pensions de retraite complémentaire au Luxembourg (convention de 2018) ;
  - articulation de la convention franco-britannique de 1963 avec l'IHT fondé sur la résidence ;
  - application de l'imputation de l'impôt canadien au décès (avenant de 1995) ;
  - double résidence France-Danemark sans convention.
- **Notaire :** formulation type du règlement 650/2012 pour les pays tiers ; effets des conventions successorales citées (Autriche, Suède, Espagne, Finlande, Italie, Côte d'Ivoire, Bénin, Sénégal, Gabon, Golfe) sur les biens meubles et immeubles.
- **Conseils locaux :**
  - impôts successoraux non confirmés à une source officielle : Hongrie, Croatie, Lituanie, Slovénie, Turquie, Bulgarie ;
  - absence d'impôt successoral non confirmée à la source : Maurice, Rwanda, Kenya, Malaisie, Arabie saoudite ;
  - régimes grecs 5A, 5B et 5C après la loi 5313/2026 ;
  - réduction marocaine de 80 % (art. 76) ;
  - abattement estonien 2026 ;
  - réformes de santé en Lettonie et au Sénégal (loi 2026-19).
- **Sécurité sociale (Cleiss) :** conditions et durée des détachements pour le Bénin, la Côte d'Ivoire, le Gabon, le Sénégal, la Tunisie, Israël et la Turquie.

Ces validations s'ajoutent aux listes des rapports `relecture-succession-fiscalite.md` et `relecture-guides-hors-al.md` (décision 11 de `DECISIONS.md`).
