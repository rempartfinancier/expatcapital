# Relecture finale : Amérique latine (lot F) et fiches Z01 à Z06

Relecture faite le 4 décembre 2026 sur la branche `refonte-site`. Aucun fichier de contenu, de code ou de configuration n'a été modifié. Aucun commit.

Périmètre : 10 guides Amérique latine (Mexique, Brésil, Chili, Argentine, Uruguay, Colombie, Pérou, Costa Rica, Panama, Équateur), `index.md`, 31 fiches pays, fiches Z01 à Z06. Les chemins sont relatifs à `contenu/zones/`. Les numéros de ligne sont approximatifs.

Cadre appliqué : `SPEC.md` (2.3, 5 F et Z, 7) et `DECISIONS.md`, points 7 à 11. Le point 10 fixe le plancher à 1 200 mots pour les guides comme pour les fiches. Le plancher de 2 500 mots des guides (spec 5 F) n'est donc plus un critère. Le point 9 reporte les fusions Colombie, Panama et succession : elles ne sont pas redemandées ici.

## 0. Résultat des vérifications externes (mission, point 1)

Chaque point a été vérifié par recherche web le 4 décembre 2026. Si la vérification confirme le texte, aucune action n'est demandée.

| Point | Texte du site | Vérification | Verdict |
|---|---|---|---|
| Convention France-Colombie | Signée le 25 juin 2015, en vigueur le 1er janvier 2022, applicable aux impositions nées à partir de 2023 (BOI-INT-CVB-COL) | Confirmé (décret n° 2022-47 du 21 janvier 2022, BOFiP BOI-INT-CVB-COL-20240925, DG Trésor) | RIEN |
| Absence de convention France-Uruguay | Aucune convention en vigueur, accord d'échange de renseignements de 2010 | Confirmé. Accord d'échange signé le 28 janvier 2010, en vigueur le 31 décembre 2010. Question écrite au Sénat du 7 juillet 2022. Des négociations ont été conclues, sans signature ni entrée en vigueur connues | RIEN |
| Pas d'accord de sécurité sociale France-Mexique | `mexique.md:23`, `afore…:67,122` | Confirmé (réponse ministérielle à l'Assemblée nationale : « aucun accord […] ne lie actuellement la France et le Mexique ») | RIEN |
| Accord de sécurité sociale France-Chili | Convention du 25 juin 1999, en vigueur le 1er septembre 2001 | Confirmé (CLEISS ; décret n° 2001-759) | RIEN |
| Convention fiscale France-Chili | Signée le 7 juin 2004, en vigueur le 10 juillet 2006 | Confirmé (BOI-INT-CVB-CHL ; loi n° 2006-612) | RIEN |
| Accord de sécurité sociale France-Argentine | Signé en 2008, en vigueur le 1er novembre 2012 | Confirmé (CLEISS : convention du 22 septembre 2008, en vigueur le 1er novembre 2012) | RIEN |
| Convention France-Panama | Signée le 30 juin 2011, en vigueur le 1er février 2012 | Confirmé (BOFiP ; décret n° 2012-167) | RIEN |
| Panama : liste noire de l'UE et liste française des ETNC | Retiré de la liste de l'UE le 9 octobre 2026 ; maintenu sur la liste française par l'arrêté du 15 avril 2026 | Confirmé. Conseil de l'UE du 9 octobre 2026. Arrêté du 15 avril 2026, publié au JO du 26 avril 2026 : le Panama reste listé au 2° du 2 bis de l'article 238-0 A, qui n'entraîne qu'une partie des mesures (Deloitte, KPMG) | RIEN (précision proposée en section 9) |
| Seuils du Costa Rica | Rentista 2 500 USD par mois sur deux ans ou dépôt d'environ 60 000 USD ; pensionado 1 000 USD ; investisseur 150 000 USD (loi 9996) | Pensionado et rentista confirmés. Investisseur : la fenêtre de cinq ans de la loi 9996 s'est close le 14 juillet 2026. Les sources se contredisent sur le maintien des 150 000 USD ou le retour à 200 000 USD (article 87 de la loi 8764). Le dépôt de 60 000 USD n'apparaît pas dans la liste de pièces de la DGME | Non infirmé, mais à mettre à jour (important, section 7) |
| Seuils du Panama (pensionado) | 1 000 USD par mois, ou 750 USD avec un bien de plus de 100 000 USD ; 250 USD par personne à charge | Confirmé (fiche « Jubilado Pensionado » du Servicio Nacional de Migración, décret-loi 3 de 2008) | RIEN |
| Réduction marocaine de 80 % | Article 76 du CGI marocain : réduction de 80 % de l'impôt dû sur la pension étrangère virée à titre définitif en dirhams non convertibles | Confirmé (article 76, renvoi à l'article 82-III). Il s'agit bien d'une réduction d'impôt, pas d'un abattement | RIEN |
| Uruguay, loi 20.446 | Régime de la loi 19.904 décrit (exonération via l'IRNR l'année d'arrivée et les dix suivantes, ou IRPF à 7 %) ; modification par la loi 20.446 de décembre 2025, « à vérifier » | Confirmé. Loi 20.446 du 16 décembre 2025 (articles 648 et 649, qui modifient les articles 24 et 24 BIS du titre 7). Le choix entre l'option « 10 + 1 » et le taux de 7 % sans limite de durée est maintenu. Les plus-values sont ajoutées au tax holiday. Le décret 188/026 fixe les conditions d'investissement | RIEN (précision facultative en section 6) |
| Brésil, loi 15.270/2025 | Exonération jusqu'à 5 000 reais par mois depuis 2026, avec une réduction dégressive au-delà ; retenue de 10 % sur les dividendes versés à des non-résidents | Confirmé (loi du 26 novembre 2025, DOU du 27 novembre 2025). La réduction dégressive s'arrête à 7 350 reais. La retenue de 10 % s'applique aux non-résidents sans seuil | RIEN (précisions facultatives en section 2) |
| Convention France-Maroc, pensions | Article 17, « d'après les réponses ministérielles consultées, à vérifier » | Confirmé : l'article 17 attribue les pensions privées à l'État du domicile | RIEN sur le fond ; la formule est à retirer (section 11) |
| Z02, article 18 de la convention France-États-Unis | Imposition à la source, aux États-Unis | Confirmé : depuis l'avenant du 8 décembre 2004, l'article 18 réserve l'imposition des pensions à l'État de la source, et la France les prend en compte pour le taux (article 24). **La correction proposée par la relecture précédente (imposition en France) était inexacte. Le texte actuel est juste : ne pas le « re-corriger ».** | RIEN |
| Accord de sécurité sociale France-Uruguay (vérification complémentaire) | Absent du guide Uruguay | Un accord existe, en vigueur depuis le 1er juillet 2014 (CLEISS) | Omission importante (section 6) |
| Convention France-Équateur (vérification complémentaire) | « convention éventuellement applicable (existence et contenu à vérifier) » | La convention a été signée à Quito le 16 mars 1989 et est en vigueur depuis le 25 mars 1992 (BOI-INT-CVB-ECU). Elle figure dans la liste BOFiP des conventions en vigueur au 1er janvier 2026 | **Bloquant** (section 10) |

## 1. Contrôles mécaniques (mission, points 2 et 3)

- **Tirets cadratins et demi-cadratins** : aucun dans le périmètre.
- **Liste noire (section 7 de la spec)** : aucune occurrence.
- **Tutoiement** : aucun. Les seules occurrences de « tes » sont le slug `titres-tes-uvr`.
- **Étiquettes de méthode** (« Résolution. », « Rappel. », « Réintroduction. », « Prochaine étape. ») : aucune. La correction précédente est faite.
- **« [à compléter] »** : il ne reste que des données du cabinet (honoraires et modalités de l'appel) dans `mexique.md:155`, `bresil.md:151`, `chili.md:148`, `argentine.md:149`, `uruguay.md:143` et `equateur.md:180`. C'est conforme à DECISIONS, point 8. Les seuils publics signalés par la relecture précédente portent désormais « à vérifier à la date de publication ». La correction est faite.
- **Paraguay** : aucune mention hors archive. Le guide et le SVG sont dans `contenu/archive/amerique-latine/`. Les trois URL (`/amerique-latine/paraguay/` et les deux URL `visa-residence-paraguay-expatrie`) redirigent en 301 vers `/amerique-latine/`. C'est conforme à DECISIONS, point 7.
- **Liens internes** : un contrôle par script a comparé tous les liens `](/…)` du périmètre aux 208 `url:` de `contenu/`. Aucun lien n'est cassé. `/amerique-latine/equateur/` existe, ainsi que les hubs et `/fiscalite-residence/comparer-deux-pays/`.
- **Fiche Brésil fusionnée** : seule `bresil/fiscalite-placements-bresil-residence-france/` est citée, dans `bresil.md:85` et `previdencia…:110`. Les cinq anciennes URL, dont `/amerique-latine/bresil/fiscalite-francais-resident-bresil/`, redirigent vers elle. Deux défauts restent hors du contenu (section 12).
- **Titres et descriptions** : toutes les descriptions font entre 140 et 160 caractères et tous les titres 60 caractères au plus.
- **Longueur** : aucun guide ni aucune fiche sous 1 200 mots hors en-tête. Le plus court est `colombie/bourse…` (≈ 1 300 mots). Guides : Uruguay ≈ 1 790, Chili ≈ 1 830, Argentine ≈ 1 840, Brésil ≈ 1 950, Pérou ≈ 2 230, Costa Rica, Panama et Équateur ≈ 2 310, Mexique ≈ 2 340, Colombie ≈ 2 640. Fiches Z : de ≈ 1 780 à ≈ 2 190 mots.
- **Formules de recherche** : encore nombreuses, voir section 11.

## 2. Brésil

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `bresil/fiscalite-placements-bresil-residence-france.md:39` | mineur | « exonère les revenus mensuels jusqu'à 5 000 reais, avec une réduction progressive de l'exonération au-delà » | « […] jusqu'à 5 000 reais, avec une réduction dégressive jusqu'à 7 350 reais (loi 15.270/2025, à vérifier à la date de publication). La même loi crée un impôt minimum sur les hauts revenus (IRPFM) et une retenue de 10 % sur les dividendes de plus de 50 000 reais par mois versés à un résident. » |
| `bresil/fiscalite-placements-bresil-residence-france.md:73` | mineur | La retenue de 10 % sur les dividendes versés à des non-résidents est donnée sans préciser son assiette. | Ajouter « quel que soit le montant ». |
| `bresil.md:85` | — | Convention de 1971 et accord de sécurité sociale en vigueur le 1er septembre 2014 : conforme à la fiche. | RIEN |
| `bresil/succession-bresil…:22,34,62` | — | LINDB art. 10, CNJ 571/2024, ITCMD progressif (amendement constitutionnel 132/2023) : corrections précédentes faites. | RIEN |

## 3. Mexique

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `mexique.md:14,134,159` | mineur | « tout seuil, taux ou délai non lu à la source est marqué… » (la méthode de rédaction transparaît) | Garder une seule phrase, dans l'avertissement final : « Les seuils, taux et délais sont à vérifier à la date de publication auprès des sources officielles citées. » Supprimer les deux autres. |
| `mexique/afore…:67` | mineur | « Il n'existe pas, à notre connaissance, d'accord de sécurité sociale » | « Aucun accord de sécurité sociale ne lie la France et le Mexique (liste des accords bilatéraux sur cleiss.fr, consultée le 4 décembre 2026). » |
| `mexique/fonds-inversion…:13,25`, `afore…:39-41`, `immobilier…:22,28,81`, `succession…:57,65` | — | Corrections précédentes faites (fondos de inversión et SIC, loi de 1997, zone restreinte, bénéficiaire substitut, IFI, absence de droits de succession, art. 750 ter). | RIEN |

## 4. Chili

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `chili/afp-chili-retraite-expatrie.md:64` | mineur | « Dépend du statut de résident et de la convention fiscale [à vérifier] » (crochets d'atelier dans un tableau) | « Dépend du statut de résident et de la convention fiscale France-Chili de 2004 (à vérifier à la date de publication) » |
| `chili/succession-chili…:14` | mineur | « auprès du Service de l'état civil (Registro Civil) ou du tribunal civil selon les cas » (l'en-tête est moins précis que la ligne 28) | « au Registro Civil pour une succession sans testament, au tribunal civil s'il y a un testament » |
| `chili/succession-chili…:67` | mineur | « et non, à notre connaissance, les droits de succession » | « et non les droits de succession (champ de la convention, article 2) » |
| `chili.md:13,152` | mineur | « non lu à la source » | Même correction que pour le Mexique. |
| `chili.md:48,80`, `chili/afp…:25`, `chili/fiscalite…:13,25`, `chili/ahorro…:25,31,37` | — | Dates de la convention et de l'accord de sécurité sociale exactes ; APV non bloqué, bonus de 15 % et 600 UF : corrections faites. | RIEN |

## 5. Argentine

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `argentine/succession-argentine…:44,54` | mineur | « à notre connaissance, aucune convention ne répartit… » ; « À notre connaissance, il n'existe pas d'impôt national sur les successions » | « Aucune convention ne répartit les droits de succession entre les deux pays (liste des conventions, BOFiP BOI-ANNX-000306). » ; « L'Argentine ne prélève pas d'impôt national sur les successions. » |
| `argentine.md:13,153` | mineur | « non lu à la source » | Même correction que pour le Mexique. |
| `argentine.md:81` | — | Convention du 4 avril 1979 (en vigueur le 1er mars 1981, avenant de 2001) et accord de sécurité sociale en vigueur le 1er novembre 2012 : exact. | RIEN |

## 6. Uruguay

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `uruguay.md` (section protection sociale, vers la ligne 55) et `index.md:43` | important | L'accord de sécurité sociale France-Uruguay, en vigueur depuis le 1er juillet 2014, n'est pas cité. Les guides Chili, Argentine et Brésil citent pourtant le leur. | Ajouter : « Un accord de sécurité sociale lie la France et l'Uruguay depuis le 1er juillet 2014 : il coordonne les périodes d'assurance et organise le détachement temporaire ([CLEISS](https://www.cleiss.fr/), à vérifier à la date de publication). » |
| `uruguay.md:13,75,80`, `uruguay/uruguay-placements…:27,86`, `index.md:43` | mineur | « aucune convention fiscale n'est en vigueur […] à notre connaissance » (six occurrences) | « Aucune convention fiscale n'est en vigueur entre la France et l'Uruguay (liste BOFiP BOI-ANNX-000306 ; question écrite au Sénat du 7 juillet 2022). Seul un accord d'échange de renseignements, en vigueur depuis le 31 décembre 2010, lie les deux pays. Des négociations ont été conclues : vérifier à la date de publication qu'aucune convention n'a été signée depuis. » |
| `uruguay.md:75`, `uruguay/uruguay-placements…:25` | mineur | « La loi 20.446 […] l'a modifié : conditions, taux et durées sont à vérifier » | Formulation facultative et plus précise : « La loi 20.446 du 16 décembre 2025 maintient le choix entre l'exonération sur l'année d'arrivée et les dix suivantes et l'IRPF à 7 % sans limite de durée, et étend le régime aux plus-values ; les conditions d'investissement sont fixées par décret (à vérifier à la date de publication, DGI). » |
| `uruguay.md:13,147` | mineur | « non lu à la source » | Même correction que pour le Mexique. |

## 7. Costa Rica

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `costa-rica.md:43` | important | « 150 000 USD selon la loi 9996 de 2021 ; des cabinets signalent un retour à 200 000 USD pour les dossiers récents, sans avis officiel retrouvé » | « 150 000 USD selon la loi 9996 de 2021. La fenêtre de cinq ans ouverte par cette loi s'est close le 14 juillet 2026 : pour un dossier déposé après cette date, le montant applicable (150 000 USD ou 200 000 USD selon l'article 87 de la loi 8764) est à confirmer auprès de la DGME avant tout achat. » |
| `costa-rica.md:41` | mineur | « ou dépôt d'environ 60 000 USD dans une banque costaricienne » | La liste de pièces de la DGME ne mentionne pas cette option. Ajouter « (option à confirmer auprès de la DGME) » ou la supprimer. |
| `costa-rica.md:99` | mineur | « Nous n'avons pas trouvé de convention fiscale France-Costa Rica » | « Il n'existe pas de convention fiscale France-Costa Rica (liste BOFiP BOI-ANNX-000306) : seul un accord d'échange de renseignements, signé en 2010 et en vigueur depuis le 14 décembre 2011, lie les deux pays (à vérifier à la date de publication). » |
| `costa-rica.md:9` | mineur | `ordre: 8`, alors que la série des guides est en dizaines (10 à 70) ; clé `theme:` vide | `ordre: 90` ; supprimer `theme:` |
| `costa-rica.md:62,107-116,143` | — | Affiliation à la CCSS avant le DIMEX, dans le tableau et dans le texte : correction faite. | RIEN |

## 8. Pérou

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `perou.md:98`, `perou/afp…:43,45,58,90` | mineur | « à notre connaissance » (cinq occurrences). Le fond est exact : aucune convention fiscale, aucun accord de sécurité sociale. | Retirer « à notre connaissance ». La source citée (BOI-ANNX-000306, cleiss.fr) suffit. |
| `perou/afp…:31` | — | Lois 32123 et 32445 : marquées « à vérifier ». | RIEN, mais à faire valider (section 14). |

## 9. Panama

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `panama/fiscalite-panama…:43` | mineur | « D'après les sources consultées, il y restait dans la version issue de l'arrêté du 15 avril 2026 » | « L'arrêté du 15 avril 2026 (JO du 26 avril 2026) maintient le Panama sur la liste française, au 2° du 2 bis de l'article 238-0 A du CGI, c'est-à-dire avec une partie seulement des mesures attachées à la liste. L'Union européenne l'a retiré de sa propre liste le 9 octobre 2026. Un retrait européen n'entraîne pas de retrait français : vérifier le dernier arrêté sur Légifrance à la date de publication. » |
| `panama.md:102` | mineur | Même sujet, sans la précision sur le 2° du 2 bis | Ajouter « au 2° du 2 bis ». |
| `panama.md:35` | mineur | « dont la France fait partie d'après les guides consultés » | « dont la France fait partie (liste des pays amis du Servicio Nacional de Migración, à vérifier à la date de publication) » |
| `panama.md:9` | mineur | `ordre: 7` ; clé `theme:` vide | `ordre: 80` ; supprimer `theme:` |
| `panama.md:41`, `panama/fiscalite…:31,41` | — | Pensionado (1 000 et 750 USD), convention de 2011 en vigueur le 1er février 2012, critère de l'article 4 B : corrections faites. | RIEN |

## 10. Équateur

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `equateur.md:30,93,145` | **bloquant** | « la convention fiscale éventuellement applicable (existence et contenu à vérifier) » ; FAQ : « la convention éventuellement applicable, dont l'existence et le contenu sont à vérifier » | Une convention existe. Remplacer aux trois endroits par : « La convention fiscale France-Équateur, signée à Quito le 16 mars 1989 et en vigueur depuis le 25 mars 1992 (BOFiP BOI-INT-CVB-ECU), répartit l'imposition des revenus et prévoit des mécanismes contre la double imposition, sans dispenser de déclarer. Elle utilise la notion de domicile retenue par l'Équateur. » FAQ : « Cela dépend de votre résidence fiscale et de la nature de vos revenus ; la convention de 1989 limite la double imposition, mais ne la supprime pas dans tous les cas. » |
| `equateur.md:15,20,51,182` | important | « les montants et seuils ne sont pas repris ici sans lecture à la source » ; « Aucun montant n'est donné ici » | Guide creux sur les faits. Retirer ces phrases de méthode. Ajouter au moins : le taux général de l'ISD de 5 % (déjà dans la fiche, à reprendre au lieu de « par exemple une taxe sur les sorties de devises », ligne 60) ; l'existence ou l'absence d'un accord de sécurité sociale France-Équateur, vérifiée sur cleiss.fr ; le seuil de la visa de jubilado exprimé en salaires de base (SBU), « à vérifier à la date de publication ». |
| `equateur.md:60` | important | « par exemple une taxe sur les sorties de devises […] à vérifier » | Le guide doit dire ce que dit sa fiche : « L'impôt sur la sortie de devises (ISD), de 5 % au taux général, frappe les transferts hors d'Équateur (à vérifier à la date de publication sur sri.gob.ec ; voir la fiche). » |
| `equateur.md` (ensemble) | mineur | Seul guide de la zone sans `:::figure`. Les autres ont un schéma des démarches. | Ajouter `equateur-ordre-demarches.svg` sur le gabarit des autres guides (hauteur 320, `role="img"`, `title`, `desc`). |
| `equateur.md:6,9` | mineur | Clé `theme:` vide ; `ordre: 12` | Supprimer `theme:` ; `ordre: 100` |
| `equateur/dollarisation…:27,32,85` | mineur | « selon la presse économique équatorienne » ; « selon la presse » | « Son taux général est de 5 % depuis avril 2024 (SRI, à vérifier à la date de publication) ; décret exécutif 272 pour les taux réduits depuis le 1er janvier 2026. » |

## 11. Colombie

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `colombie/patrimoine-succession…:46` | important | « Le taux de 15 % cité par plusieurs sources depuis la loi 2277 de 2022 et les exonérations […] varient selon les sources consultées » | « L'héritage est imposé comme gain occasionnel au taux de 15 % depuis la loi 2277 de 2022 (Estatuto Tributario, art. 302 et 314) ; les exonérations s'expriment en UVT (logement du défunt, part de chaque héritier) et sont à vérifier à la date de publication sur dian.gov.co. » |
| `colombie.md:108`, `index.md:39` | mineur | « seuil à vérifier auprès de la DIAN » ; « critère de 183 jours sur douze mois à confirmer » (la fiche fiscalité l'affirme, ligne 13) | « plus de 183 jours, continus ou non, sur douze mois (Estatuto Tributario, art. 10) » |
| `colombie.md:26` | mineur | « la convention fiscale entre les deux pays », sans date | Ajouter « (en vigueur depuis le 1er janvier 2022) ». |
| `colombie/pension-volontaire…:21,127` | — | Loi 2381 de 2024, arrêt C-264 de 2026, entrée en vigueur annoncée au 1er avril 2027 : marqués « à vérifier ». | À faire valider (section 14). |
| `colombie/fiscalite-expatrie-colombie.md:37,51,107,136` | — | Convention datée, impôt sur le patrimoine (72 000 UVT), formulaire 3916-3916-bis, statut du cabinet : corrections faites. | RIEN |
| `colombie/comparatif-cdt…:39`, `colombie/pension-volontaire…:2` | — | GMF ajouté ; titre corrigé. | RIEN |
| `colombie.md`, `perou.md` (en-têtes) | — | Clé `theme:` vide retirée ; `ordre` aligné (60 et 70) : correction faite. | RIEN |

## 12. Index Amérique latine et cohérence

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `index.md:35-47` | mineur | Le Costa Rica n'a pas de ligne dans le tableau « Selon le pays » : il n'est cité qu'en note. | Ajouter : « Costa Rica \| Résidence conditionnée à l'affiliation à la CCSS ; imposition territoriale ; pas de convention fiscale avec la France \| [Guide Costa Rica](/amerique-latine/costa-rica/) ». Supprimer la note. |
| `index.md:47` (ligne Équateur) | important | La ligne ne cite pas la convention | Ajouter « convention fiscale France-Équateur de 1989 ». |
| `contenu/themes/fiscalite-residence/index.md:59,61` | mineur (hors périmètre) | La même URL `/amerique-latine/bresil/fiscalite-placements-bresil-residence-france/` est listée deux fois (reliquat de la fusion). | Supprimer la ligne 61. |
| `docs/refonte/migration.csv:190` | mineur (hors périmètre) | `fiscalite-francais-resident-bresil` reste marqué « fiche » avec sa propre URL, alors que `docs/redirections.csv` le redirige vers la fiche fusionnée | Action « fusionner », cible `/amerique-latine/bresil/fiscalite-placements-bresil-residence-france/` |
| Guides et fiches | — | Les mêmes conventions et les mêmes accords sont cités dans les guides et dans leurs fiches (Mexique, Brésil, Chili, Argentine, Colombie, Pérou, Panama, Uruguay), sauf pour l'Équateur (section 10) et pour l'accord de sécurité sociale uruguayen (section 6). | — |

## 13. Fiches Z01 à Z06

| Fichier:ligne | Gravité | Texte fautif | Correction proposée |
|---|---|---|---|
| `amerique-du-nord/etats-unis/401k…:42` | mineur | « La qualification exacte d'un retrait qualifié d'un compte Roth au regard de cet article n'est pas confirmée à la source » | « L'article 18 prévoit qu'une pension exonérée dans l'État de la source reste exonérée dans l'autre État, ce qui devrait couvrir les retraits qualifiés d'un Roth ; ce point est à faire confirmer par un fiscaliste avant tout retrait. » Rappel : la règle de la ligne 42 (imposition à la source) est exacte, voir section 0. |
| `amerique-du-nord/etats-unis/401k…:77` | mineur | « dont le taux dépend de la qualification du retrait et du formulaire W-8BEN » | La convention donnant aux États-Unis le droit exclusif d'imposer, le W-8BEN ne réduit pas en principe la retenue sur une pension. Écrire : « (aux États-Unis, retenue fixée par le droit américain selon la nature du retrait, à vérifier auprès de l'administrateur du plan) ». |
| `afrique/maroc/comptes-devises…:76` | mineur | « (article 17 d'après les réponses ministérielles consultées, à vérifier) » | « (article 17 de la convention ; BOFiP BOI-INT-CVB-MAR) ». La date de la convention France-Tunisie peut être complétée : « du 28 mai 1973 ». |
| `asie-pacifique/singapour/cpf-mpf…:66` | mineur | « À notre connaissance, aucun accord de sécurité sociale ne lie la France à Singapour ou à Hong Kong » | « Aucun accord de sécurité sociale ne lie la France à Singapour ou à Hong Kong (liste des accords sur cleiss.fr, à vérifier à la date de publication). » |
| `afrique/senegal/epargne-franc-cfa-ou-euro.md:43` | mineur | « La CEMAC reste, à notre connaissance, sur un régime distinct » | « La CEMAC conserve son compte d'opérations auprès du Trésor français, la réforme de 2019 ne visant que l'UEMOA (à vérifier à la date de publication). » |
| `afrique/senegal/epargne…:31` | mineur | « la courbe de la devise flottante est inventée et ne reproduit aucune donnée » | « courbe fictive, à titre d'illustration ». |
| `europe/suisse/2e-3e-pilier-francais.md:49,51,61,80` | — | Logement principal y compris en France, partie obligatoire non versée en espèces, plafonds 2026 : corrections faites. | RIEN |
| `moyen-orient/emirats-arabes-unis/gratuity…:36-43,107` | — | Décret-loi fédéral n° 33 de 2021, 21 puis 30 jours, démission, exemple fictif : corrections faites. | RIEN |

## 14. Valeur et redondances

- **Aucun guide ni aucune fiche sous 1 200 mots.** Le guide le plus pauvre en faits est **l'Équateur** : aucun seuil, convention présentée comme hypothétique (section 10). C'est le seul guide qui mérite un enrichissement avant publication.
- **Redondances maintenues par décision** (DECISIONS, point 9) : les quatre fiches de placement colombiennes (CDT, FIC, TES, Bourse) gardent des sections de risques presque identiques, et les fiches succession Mexique, Brésil, Chili, Argentine et Colombie gardent un squelette procédural commun. Ce n'est pas bloquant. La fusion des fiches colombiennes reste recommandée après la mise en ligne.
- **Phrases de méthode répétées** : « tout seuil […] non lu à la source est marqué… » figure dans l'en-tête et dans le pied de cinq guides (Mexique, Brésil, Chili, Argentine, Uruguay). Une seule mention dans l'avertissement suffit.

## 15. Bloquants prioritaires

1. **`amerique-latine/equateur.md:30,93,145`** : la convention fiscale France-Équateur du 16 mars 1989, en vigueur depuis le 25 mars 1992, est présentée comme « éventuelle ». Corriger les trois passages, puis la ligne Équateur de `index.md`.

Aucun autre point vérifié n'est infirmé. Toutes les corrections de droit de la relecture précédente vérifiées ici sont faites et exactes. Une seule exception : la correction proposée pour Z02 (article 18 France-États-Unis) était fausse, et le texte actuel, qui ne l'a pas suivie, est juste.

Importants à traiter avant publication, sans être bloquants : seuil investisseur du Costa Rica après le 14 juillet 2026 (section 7) ; accord de sécurité sociale France-Uruguay de 2014 (section 6) ; enrichissement factuel du guide Équateur (ISD, sécurité sociale, seuils) (section 10) ; gain occasionnel colombien (section 11) ; formules de recherche (« à notre connaissance », « nous n'avons pas trouvé », « d'après les sources consultées », « selon la presse », « non lu à la source ») dans une vingtaine de passages.

## 16. À faire valider par un professionnel

- **Fiscaliste français (conventions)** : qualification d'un retrait de Roth IRA au regard de l'article 18, paragraphe 1 b, de la convention France-États-Unis ; imposition en France du CELI ; traitement français de l'APV chilien, de la previdência brésilienne et de l'AFORE mexicaine ; effets concrets du maintien du Panama au 2° du 2 bis de l'article 238-0 A (retenues, pénalités, délai de reprise).
- **Avocat en droit des étrangers, Costa Rica** : montant investisseur pour un dossier déposé après le 14 juillet 2026 ; option de dépôt de 60 000 USD pour le rentista.
- **Avocat ou conseil fiscal, Uruguay** : conditions d'accès au régime des nouveaux résidents après la loi 20.446 et le décret 188/026 (seuils d'investissement, présence).
- **Conseil fiscal, Brésil** : traitement de l'assurance-vie française au regard de la loi 14.754/2023 ; application de la retenue de 10 % de la loi 15.270/2025 face au plafond de la convention de 1971.
- **Conseil local, Colombie** : calendrier d'entrée en vigueur de la loi 2381 de 2024 (arrêt C-264 de 2026) ; exonérations en UVT du gain occasionnel sur héritage.
- **Conseil local, Pérou** : portée des lois 32123 et 32445 sur les retraits AFP.
- **Notaires (France et pays)** : fiches succession du Brésil (CNJ 571/2024, ITCMD), du Mexique (bénéficiaire substitut du fideicomiso), du Chili (loi 16.271) et de l'Argentine (ITGB, réserve de l'art. 2445).
- **Fiscaliste marocain** : conditions pratiques de la réduction de 80 % de l'article 76 (virement définitif, attestation bancaire) et cumul avec l'abattement sur pensions.

## Sources des vérifications

- Colombie : [DG Trésor](https://www.tresor.economie.gouv.fr/Pays/CO/convention-fiscale-entre-la-france-et-la-colombie), [BOFiP BOI-INT-CVB-COL](https://bofip.impots.gouv.fr/doctrine/pgp/13929-PGP)
- Uruguay : [Sénat, question du 7 juillet 2022](https://www.senat.fr/questions/base/2022/qSEQ220700015.html), [CLEISS, accord de 2014](https://www.cleiss.fr/actu/2014/1407uruguay.html), [IMPO, loi 20.446](https://www.impo.com.uy/bases/leyes-originales/20446-2025/648), [DGI, tax holidays](https://www.gub.uy/direccion-general-impositiva/comunicacion/publicaciones/tax-holidays-opcion-para-nuevos-residentes-fiscales-uruguay)
- Mexique : [Assemblée nationale, QE 45254](https://www.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE45254.pdf)
- Chili et Argentine : [CLEISS Chili](https://www.cleiss.fr/docs/textes/conv_chili.html), [CLEISS Argentine](https://www.cleiss.fr/docs/textes/conv_argentine.html), [BOFiP BOI-INT-CVB-CHL](https://bofip.impots.gouv.fr/doctrine/BOI-INT-CVB-CHL)
- Panama : [BOFiP](https://bofip.impots.gouv.fr/node/7472), [SEAE, retrait de la liste de l'UE](https://www.eeas.europa.eu/delegations/panama/panama-removed-eu-list-non-cooperative-jurisdictions-tax-purposes_en), [Deloitte, liste ETNC 2026](https://blog.avocats.deloitte.fr/modification-de-la-liste-francaise-des-etnc/), [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/05/france-revised-list-non-cooperative-jurisdictions.html), [SNM, Jubilado Pensionado](https://www.migracion.gob.pa/wp-content/uploads/02-JUBILADO-PENSIONADO.pdf)
- Costa Rica : [AG Legal](https://aglegal.com/es/6-nuevas-razones-para-ser-residente-en-costa-rica/), [Rio Times](https://www.riotimesonline.com/residency-costa-rica-foreigners-2026/), [KPMG, loi 9996](https://kpmg.com/cr/es/home/insights/2021/07/newsflash-boletin-12-1.html)
- Maroc : [Fiscamaroc, article 76](https://www.fiscamaroc.com/limpot-sur-revenu-29/reduction-titre-retraites-source-114.htm), [Assemblée nationale, QE 31742](https://questions.assemblee-nationale.fr/dyn/13/questions/QANR5L13QE31742.pdf)
- Brésil : [Planalto, loi 15.270](https://planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15270.htm), [Mayer Brown](https://www.mayerbrown.com/fr/insights/publications/2025/12/enactment-of-law-no-15270-2025-which-establishes-dividend-taxation-expands-the-exemption-threshold-and-introduces-a-minimum-tax-on-high-incomes)
- Équateur : [BOFiP BOI-INT-CVB-ECU](https://bofip.impots.gouv.fr/doctrine/BOI-INT-CVB-ECU)
- États-Unis : [Sénat, projet de loi sur l'avenant](https://www.senat.fr/leg/pjl08-451.pdf), [Assemblée nationale, QE 32159](https://questions.assemblee-nationale.fr/dyn/14/questions/QANR5L14QE32159.pdf)
