# Relecture : thème Épargne, investissement et retraite (A01 à A21)

Branche `refonte-site`, relecture du 4 décembre 2026. Périmètre : `contenu/themes/epargne-investissement/*.md` hors `index.md`. Aucun fichier de contenu modifié.

## Contrôles automatiques (tous conformes)

- Tirets cadratins et demi-cadratins : aucun. Liste noire (SPEC section 7) : aucune occurrence. Tutoiement : aucun.
- Titres ≤ 60 caractères, descriptions entre 141 et 160 caractères, articles entre 1 888 et 3 148 mots.
- Schémas : les 12 `:::figure` renvoient à un fichier présent dans `assets/schemas/epargne-investissement/`, chacun avec `role="img"`, `<title>` et `<desc>`. Les chiffres des SVG concordent avec le texte (moyennes du SVG des versements, indices 123 et 202 du SVG sur le change, montants 325 € et 75 € du SVG sur les virements, frise de carrière 7 + 7 + 8 + 18 = 40 ans).
- Tableaux recalculés sans erreur : A16 (1 980 / 2 127, 2 160 / 1 971, 1 350 / 1 558), A10 (193 500 et 198 500 pesos), A02 (4 000 € de gain, 300 €), A08 (30 300 €), A11 (8 600 €), A12 (880 €), A18 (16 700 / 33 300 €), A07 (62 000 et 126 000 réais).
- Liens internes : tous résolus, sauf un qui ne figure que dans `migration.csv` (voir A19 ci-dessous).

## Défauts

### Bloquants (3)

**B1. `pea-apres-depart.md` lignes 16, 31-40, 120 et 141 (A04) : règle de retrait antérieure à la loi PACTE.**
Texte fautif : « Entre cinq et huit ans : un retrait partiel ne clôture plus le plan, mais interdit ensuite tout nouveau versement » ; « Une confusion fréquente consiste à croire que l'interdiction de verser s'applique après huit ans : c'est l'inverse » ; « Retirer entre cinq et huit ans sans savoir que cela interdit les versements suivants » ; « un retrait mal daté qui interdit de verser ».
Depuis la loi PACTE (2019), un retrait partiel après cinq ans n'entraîne ni la clôture du plan ni l'interdiction de verser. Le seuil de huit ans n'existe plus pour le PEA. La source (`_sources/europe/guides/pea-apres-depart-etranger.md:26`) porte une troisième version, elle aussi périmée.
Correction : remplacer la frise par deux jalons.
> ### Avant cinq ans
> Un retrait entraîne en principe la clôture du plan, sauf exceptions prévues par la loi (par exemple licenciement, invalidité ou création d'entreprise, à vérifier). Un non-résident bénéficie en principe de l'exclusion de l'impôt français sur le gain net.
> ### Après cinq ans
> Les retraits partiels sont possibles sans clôturer le plan, et les versements restent possibles dans la limite du plafond, sous réserve de la politique de l'établissement pour un non-résident.

Ligne 40, remplacer par : « Depuis la loi PACTE de 2019, un retrait partiel après cinq ans ne bloque plus les versements. Les règles se vérifient sur service-public.gouv.fr avant toute décision de retrait. »
Ligne 16, supprimer « Il corrige aussi une confusion fréquente sur les retraits après cinq et huit ans. »
Ligne 120, supprimer la puce. Ligne 141, remplacer « ou un retrait mal daté qui interdit de verser » par « ou un retrait avant cinq ans qui clôture le plan ».

**B2. `crypto-actifs-expatrie.md` ligne 28 (A15) : amende erronée pour les comptes d'actifs numériques.**
Texte fautif : « L'amende pour non-déclaration est de 1 500 euros par compte, et de 10 000 euros si le pays n'a pas de convention d'assistance administrative ». Ces montants sont ceux des comptes bancaires (formulaire 3916). Pour les comptes d'actifs numériques, l'article 1736, X du CGI prévoit un barème distinct.
Correction : « L'amende pour un compte d'actifs numériques non déclaré est de 750 euros par compte, portée à 1 500 euros lorsque la valeur du compte dépasse 50 000 euros (article 1736 du code général des impôts). Ces montants sont à vérifier à la date de publication dans la notice du formulaire de l'année. »

**B3. `compte-titres-non-resident.md` lignes 70 et 79 (A06) : mécanisme conventionnel inversé.**
Texte fautif : « Une convention fiscale peut le réduire, souvent à 15 % » ; « Avec une convention fixant 15 %, il serait de 300 euros. » Une convention plafonne la retenue et ne peut pas l'augmenter. Quand le taux interne (12,8 %) est inférieur au plafond conventionnel (15 %), c'est le taux interne qui s'applique. Le texte suggère au lecteur qu'il paierait davantage.
Correction ligne 70 : « Les conventions fixent souvent un plafond de 15 % ; comme le taux de droit interne est aujourd'hui plus bas pour un particulier, c'est en principe lui qui s'applique, sauf convention plus favorable. À vérifier. »
Correction ligne 79 : supprimer la phrase « Avec une convention fixant 15 %, il serait de 300 euros. »

### Importants (12)

**I1. `credit-immobilier-depuis-etranger.md` ligne 78 (A12) : terme périmé.** Texte fautif : « Le privilège de prêteur de deniers ». Depuis le 1er janvier 2022 (réforme des sûretés), il s'appelle « hypothèque légale spéciale du prêteur de deniers ». Correction : « **L'hypothèque légale spéciale du prêteur de deniers** (ancien privilège de prêteur de deniers) joue pour l'achat d'un bien : la banque est prioritaire sur le bien financé. Elle coûte en général moins cher que l'hypothèque conventionnelle. »

**I2. `scpi-non-resident.md` ligne 77 (A13) : IFI et assurance-vie.** Texte fautif : « Une détention par contrat d'assurance-vie peut être traitée différemment pour la part en unités de compte immobilières ». La formule laisse croire à une exonération, alors que les unités de compte immobilières d'un contrat rachetable entrent en principe dans l'assiette (article 972 du CGI). Correction : « Dans un contrat d'assurance-vie rachetable, la fraction des unités de compte représentative d'immeubles entre aussi, en principe, dans la base de l'IFI (article 972 du code général des impôts). Son application à un non-résident se vérifie avec l'assureur, à la date de publication. »

**I3. `sci-expatrie.md` ligne 24 (A14) : révocabilité de l'option pour l'IS.** Texte fautif : « une option qui est en général irrévocable ». Depuis la loi de finances pour 2019, l'option est révocable jusqu'au cinquième exercice. Correction : « une option qui devient irrévocable après cinq exercices (révocation possible avant, sous conditions, à vérifier) ».

**I4. `assurance-vie-apres-depart.md` ligne 51 (A02) : seuil de 150 000 € omis.** Texte fautif : « il est en principe de 7,5 % après huit ans et de 12,8 % avant ». Correction : « il est en principe de 12,8 % avant huit ans, et de 7,5 % après huit ans pour la part des primes qui n'excède pas 150 000 euros (12,8 % au-delà) : à vérifier à la date de publication. »

**I5. `bien-immobilier-france-expatriation.md` ligne 45 (A11) : surtaxe omise.** La taxe sur les plus-values immobilières élevées (article 1609 nonies G du CGI), qui s'applique aussi aux non-résidents, n'est pas citée. Ajouter après « plus des prélèvements sociaux » : « Une taxe supplémentaire de 2 à 6 % s'applique lorsque la plus-value nette imposable dépasse 50 000 euros (à vérifier à la date de publication). »

**I6. PEA et versements après le départ : quatre articles se contredisent.** `plan-epargne-investissement-expatrie.md` lignes 46, 92 et 117 (A01 : « les versements ne sont plus possibles », « versements fermés ») et `investir-versements-reguliers.md` ligne 72 (A16 : « les versements ne sont plus possibles une fois le domicile fiscal hors de France ») contredisent `pea-apres-depart.md` lignes 44-53 (A04 : la doctrine ne l'exclut pas, l'établissement décide) et `compte-titres-non-resident.md` ligne 111 (A06 : « Versements à confirmer »). Correction, sur la ligne d'A04 : A01 ligne 46, « mais les versements dépendent de la politique de l'établissement, qui les refuse souvent à un non-résident » ; A01 ligne 117, « Conservable en principe, versements à confirmer avec l'établissement » ; A01 ligne 92, « que le PEA peut être conservé » ; A16 ligne 72, « mais les nouveaux versements dépendent de l'établissement, qui peut les refuser à un non-résident : voir… ».

**I7. `retraite-francaise-versee-etranger.md` ligne 76 (A21) : retenue à la source absente.** L'article ne mentionne que le taux minimum. Or la retenue à la source de l'article 182 A du CGI, citée par A05, est le mécanisme principal pour une pension française versée à un non-résident. Remplacer le premier alinéa par : « Sans convention, ou si la convention laisse à la France le droit d'imposer, une pension de source française versée à un non-résident supporte en principe une retenue à la source (article 182 A du code général des impôts), selon un barème à tranches (0 %, 12 % et 20 %, seuils actualisés chaque année). Une déclaration en France reste à déposer. Taux, seuils et caractère libératoire sont à vérifier à la date de publication sur impots.gouv.fr. »

**I8. `risque-de-change-expatrie.md` ligne 86 (A07) : marque « [à compléter] » sur une donnée publique.** Texte fautif : « Le niveau d'inflation se lit sur le site de l'institut statistique du pays, à la date de publication : [à compléter]. Aucun chiffre n'est repris ici faute de lecture à la source. » La marque « [à compléter] » est réservée aux données du cabinet. Correction : « Le niveau d'inflation se lit sur le site de l'institut statistique du pays. »

**I9. `crypto-actifs-expatrie.md` lignes 13, 50 et 128 (A15) : la question centrale reste sans réponse, et le texte parle de sa propre fabrication.** Texte fautif : « n'a pas pu être confirmée à la source officielle pour cet article » (deux fois) ; « Les pages officielles consultées pour cet article ne le disent pas de façon à pouvoir l'affirmer ». Correction, aux lignes 13 et 128 : « Le régime français des plus-values sur actifs numériques (article 150 VH bis du code général des impôts) vise les personnes fiscalement domiciliées en France. Son application à une cession faite par un non-résident, en particulier l'année du départ, est à confirmer pour votre cas avant toute vente. » Même formulation à la ligne 50, en gardant « Ne supposez ni l'exonération, ni l'imposition ».

**I10. Aucune phrase de renvoi au conseil personnalisé en fin d'article dans 11 articles.** Concernés : A01 à A11, soit `plan-epargne-investissement-expatrie` (une simple mention en introduction), `assurance-vie-apres-depart`, `assurance-vie-luxembourgeoise`, `pea-apres-depart`, `per-apres-depart`, `compte-titres-non-resident`, `risque-de-change-expatrie`, `epargne-de-precaution-expatrie`, `banque-francaise-non-resident`, `virements-internationaux-cout-reel` et `bien-immobilier-france-expatriation`. Les 10 autres articles portent la phrase. Ajouter avant le lien de rendez-vous : « Cet article est général : il ne constitue pas un conseil personnalisé, qui n'est délivré qu'après examen de votre situation. »

**I11. `assurance-vie-apres-depart.md` (A02) : pas de bloc « Selon la zone ».** La SPEC l'exige dès que la règle varie, et A02 est le seul article du thème sans `:::zones`. Insérer avant « Quelles erreurs éviter » un bloc de six lignes : accès des assureurs (UE plus simple), Amérique du Nord (contrat étranger mal traité, PFIC, refus fréquents), Moyen-Orient (prélèvement français souvent final), Amérique latine, Afrique et Asie-Pacifique (déclaration locale du contrat et conventions à lire).

**I12. `retraite-francaise-cotiser-etranger.md` ligne 61 (A20) : condition d'accès à l'assurance volontaire probablement inexacte.** Texte fautif : « Elle est destinée à ceux qui n'ont pas d'autre affiliation obligatoire. » L'assurance volontaire vieillesse se cumule en principe avec l'affiliation au régime du pays d'accueil. Correction : « Elle peut en principe se cumuler avec une affiliation au régime du pays d'accueil ; les conditions sont à vérifier auprès de la CFE à la date de publication. »

### Mineurs (20)

1. `placement-local-ou-france.md:79` (A19) : « un plafond propre (à vérifier) » → « un plafond propre, de 70 000 euros par assuré et par assureur (à vérifier à la date de publication) ».
2. `placement-local-ou-france.md:112` (A19) : « un contrat en euros pour son projet de retour » ne correspond pas à l'exemple (« Il laisse les 30 000 € en euros »). Remplacer par « une épargne en euros pour son projet de retour ».
3. `placement-local-ou-france.md:109` (A19) : « Aucun résultat n'est attendu » → « L'exemple n'annonce aucun résultat ».
4. `placement-local-ou-france.md:54` (A19) : le lien `/fiscalite-residence/comparer-deux-pays/` (E14) n'existe que dans `migration.csv`. Le build échouera si E14 n'est pas livré. À retirer si E14 est différé.
5. `placement-local-ou-france.md:25` (A19) : « Un fonds en euros à 2,5 % » → « Un fonds en euros servant par exemple 2,5 % ».
6. `assurance-vie-luxembourgeoise.md:70` (A03) : « diffère d'environ 12 % » est ambigu. Calcul : 200 000 € donnent environ 302 600 € à 2,8 % net et 269 200 € à 2,0 % net. Remplacer par « la valeur du second contrat est inférieure d'environ 11 % à celle du premier après quinze ans (environ 269 000 euros contre 303 000) ».
7. `virements-internationaux-cout-reel.md:50` (A10) : 325 / 10 000 = 3,25 %. Écrire « (3,25 %) ».
8. `epargne-etudes-enfants.md:52-54` et SVG (A17) : les horizons laissent un trou entre trois et quatre ans. Écrire « Entre trois et dix ans » dans le texte et « moyen : 3 à 10 ans » dans le SVG.
9. `epargne-de-precaution-expatrie.md:35` (A08) : une phrase sur la prévoyance renvoie à l'article sur la perte d'emploi. Viser `/protection-prevoyance/prevoyance-expatrie/` ou reformuler en « si une indemnisation couvre la perte d'emploi ».
10. `bien-immobilier-france-expatriation.md:25, 148, 168` (A11) : préciser « ne peuvent plus faire l'objet d'un nouveau bail, d'un renouvellement ou d'une reconduction ».
11. `credit-immobilier-depuis-etranger.md:70` (A12) : un loyer n'entre pas dans le taux d'effort au sens du HCSF. Écrire « Certaines banques comptent le loyer local dans l'endettement ».
12. `sci-expatrie.md:89` (A14) : les 1 500 € de frais annuels ne sont pas déduits du résultat de 9 000 €. Ajouter « (avant ces frais, qui réduisent d'autant le résultat) ».
13. `actions-gratuites-stock-options.md:91` (A18) : viser `/fiscalite-residence/exit-tax-expatriation/`, qui existe. Ligne 60 : citer la retenue à la source de l'article 182 A ter du CGI, qui met en œuvre la répartition au prorata.
14. `plan-epargne-investissement-expatrie.md:17` (A01) : « le meilleur contrat du marché » est proche de la liste noire. Écrire « un contrat bien conçu ».
15. `retraite-francaise-cotiser-etranger.md:73` (A20) : « plafonné, à vérifier » → « plafonné à douze trimestres (à vérifier) ».
16. `retraite-francaise-cotiser-etranger.md:126` et `retraite-francaise-versee-etranger.md:99` : ajouter « ainsi qu'une entente distincte avec le Québec ».
17. `retraite-francaise-versee-etranger.md:84` (A21) : le S1 suppose aussi de ne pas exercer d'activité et de ne pas percevoir de pension du pays de résidence. Ajouter « et si vous ne percevez pas de pension du pays de résidence ».
18. `assurance-vie-apres-depart.md:60` (A02) : écrire « L'abattement annuel, en principe réservé aux contribuables domiciliés en France : son application à un non-résident est à faire confirmer. »
19. Langage de fabrication visible : `pea-apres-depart.md:16` (« Ce qui n'a pas pu être lu sur une source officielle ») et `bien-immobilier-france-expatriation.md:50` (« dans les sources du site »). Écrire « Les points marqués sont à vérifier à la date de publication » et supprimer « dans les sources du site ».
20. `risque-de-change-expatrie.md:46` (A07) : « de 1,37 à 1,58 » se lit comme une évolution. Écrire « entre 1,37 et 1,58 selon les années ».

## Points qui méritent une décision de l'équipe

1. **Taux des prélèvements sociaux selon la catégorie de revenu.** A05 et A15 retiennent 18,6 % (PFU de 31,4 %) et A11 retient 17,2 % pour les plus-values immobilières. C'est cohérent si la hausse de la LFSS 2026 exclut l'immobilier, mais aucun article ne le dit. Faut-il un tableau unique de référence (renvoi vers `/fiscalite-residence/prelevements-sociaux-non-resident/`) relu à la source avant publication ?
2. **Gabarit hétérogène.** Onze articles (A01 à A11) ouvrent par un `> **En bref.**` sans `parent:`. Les dix autres utilisent `:::encadre retenir` et `parent:`. D'après `build.py`, seul le second format produit le résumé encadré. Faut-il harmoniser ?
3. **Versements sur un PEA après le départ (I6).** Il faut trancher la position du site : « possible en droit, souvent refusé par l'établissement », plutôt que « interdit ». Il faut aussi corriger la source `_sources/europe/guides/pea-apres-depart-etranger.md`, qui alimente l'erreur B1.
4. **Crypto-actifs et non-résidents (I9).** Faut-il assumer la lecture de l'article 150 VH bis (régime réservé aux domiciliés en France), avec la réserve d'usage, ou garder l'aveu d'incertitude ? Ce choix engage la valeur réelle de l'article.
5. **Revue fiscale finale avant publication** pour A02, A05, A13, A21 (retenues à la source des articles 182 A et 125-0 A, IFI des non-résidents) : ce sont les règles les plus exposées à un changement par la loi de finances pour 2027.
