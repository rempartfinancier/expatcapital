# Relecture : transmission-succession (D01 à D13) et fiscalite-residence (E01 à E13)

Branche `refonte-site`, relecture du 2026-12-04. Aucun fichier de contenu ni de code modifié. Les numéros de ligne sont ceux du fichier source, à quelques lignes près.

Contrôles automatiques effectués sur les 26 articles :
- liens internes : tous résolus vers une URL existante (aucun lien cassé), ancre `/contact/#rendez-vous` présente dans `gabarits.py` ;
- schémas : les 9 SVG référencés existent, avec `role="img"`, `<title>`, `<desc>` et `aria-labelledby` ;
- aucun tiret cadratin ni demi-cadratin de phrase, aucun tutoiement, aucune formule de la liste noire ;
- tous les articles dépassent 1 200 mots, chacun a au moins un tableau légendé (« Tableau : ») et une FAQ.

Bilan : **10 bloquants, 16 importants, 24 mineurs.**

---

## 1. Bloquants

### B1. `transmission-succession/droits-de-succession-et-de-donation.md:43` (D04)
Lecture fausse de l'article 750 ter, 3° du CGI : la condition « six ans sur dix » ne joue que si l'héritier est **domicilié en France au jour de la transmission**. Un héritier parti à Londres il y a quatre ans n'est plus domicilié en France : le cas 2 ne s'applique pas.
- Texte fautif : « Un héritier qui est parti à Londres il y a quatre ans, après avoir vécu en France, la remplit : six des dix dernières années. Un héritier parti il y a huit ans ne la remplit plus : seules deux années sur dix sont en France. »
- Remplacement : « Un héritier domicilié en France au jour du décès, revenu il y a sept ans après trois ans à Londres, la remplit : sept des dix dernières années. Un héritier revenu en France il y a quatre ans ne la remplit pas : quatre années sur dix seulement. Un héritier domicilié à l'étranger au jour du décès ne la remplit jamais, quelle que soit la durée de ses années passées en France : seuls les biens situés en France sont alors visés (cas 3), si le défunt n'était pas lui-même domicilié en France. »

### B2. `droits-de-succession-et-de-donation.md:79` (D04, exemple)
- Texte fautif : « Si la fille vivait à Londres depuis plus de cinq ans, elle ne remplirait plus la condition des six ans sur dix. »
- Remplacement : « Si la fille était domiciliée à Londres au jour du décès, même depuis peu, la condition du cas 2 ne serait pas remplie. »
(Les calculs de l'exemple, environ 123 000 € et 78 000 €, sont justes au barème actuel.)

### B3. `droits-de-succession-et-de-donation.md:132` (D04, FAQ)
Le « ou » rend les deux conditions alternatives ; elles sont cumulatives.
- Texte fautif : « Si un héritier reste domicilié en France, ou l'a été six des dix dernières années, la France peut taxer tous les biens reçus. »
- Remplacement : « Si un héritier est domicilié en France au jour du décès et l'a été au moins six des dix dernières années, la France peut taxer tous les biens qu'il reçoit. »

### B4. `droits-de-succession-et-de-donation.md:134` (D04, FAQ)
- Texte fautif : « S'il n'est plus domicilié en France depuis assez longtemps, la France ne taxe que les biens situés en France. »
- Remplacement : « S'il n'est pas domicilié en France au jour du décès, et si le défunt ne l'était pas non plus, la France ne taxe que les biens situés en France. »

### B5. `droits-de-succession-et-de-donation.md:70` (D04, tableau des abattements)
31 865 € est l'abattement des **donations** aux petits-enfants (art. 790 B). En **succession**, un petit-enfant qui hérite de son chef n'a que l'abattement général de 1 594 € (art. 788 IV), sauf représentation d'un parent prédécédé (il partage alors l'abattement de 100 000 €). L'article traite des deux ; la ligne induit en erreur sur la succession.
- Texte fautif : « | Petit-enfant | 31 865 € | À vérifier | »
- Remplacement : « | Petit-enfant | Donation : 31 865 €. Succession : 1 594 €, sauf s'il vient en représentation de son parent prédécédé (abattement de ce parent partagé) | À vérifier à la date de publication | »
Ajouter aussi à la ligne « Sans lien de parenté » : « 1 594 € en succession, aucun en donation ; taux de 60 % ».

### B6. `transmission-succession/conventions-fiscales-successions.md:60` (D05, tableau)
La convention franco-suisse de 1953 sur les successions a été dénoncée par la France et ne s'applique plus aux successions ouvertes depuis le 1er janvier 2015.
- Texte fautif : « | Suisse | Oui, à vérifier à la date de publication | Cantons, champ, méthode | »
- Remplacement : « | Suisse | Non : convention de 1953 dénoncée, sans effet pour les successions ouvertes depuis le 1er janvier 2015 | Droit interne des deux pays, imputation de l'article 784 A, impôts cantonaux | »

### B7. `transmission-succession/regime-matrimonial-expatrie.md:84` (D09)
Le délai de deux ans de l'article 1397 du Code civil a été supprimé par la loi n° 2019-222 du 23 mars 2019.
- Texte fautif : « Le changement de régime est possible en droit français après deux ans de mariage, par acte notarié (article 1397 du Code civil), avec une procédure d'opposition ouverte aux créanciers et aux enfants majeurs, et une homologation judiciaire dans certains cas. »
- Remplacement : « Le changement de régime est possible en droit français à tout moment du mariage, par acte notarié (article 1397 du Code civil, dans sa rédaction issue de la loi du 23 mars 2019). Les enfants majeurs et les créanciers sont informés et peuvent s'opposer ; l'homologation par le juge n'est alors nécessaire qu'en cas d'opposition, ou dans certaines situations impliquant des enfants mineurs. Conditions à vérifier à la date de publication. »

### B8. `fiscalite-residence/non-resident-fiscal-france.md:60` et `:63` (E03)
L'article 197 A ne pose aucune condition de 75 % pour le taux moyen : le non-résident peut toujours demander le taux moyen s'il justifie qu'il est inférieur au taux minimum. La règle des 75 % relève du régime « Schumacker » des non-résidents de l'UE et de l'EEE (assimilation aux résidents pour les charges et réductions), sans rapport avec le taux moyen.
- L60, texte fautif : « si vos revenus de source française représentent au moins 75 % de votre revenu mondial. Cette condition, ainsi que les justificatifs à fournir […] »
- L60, remplacement : « si vous justifiez que ce taux, calculé sur l'ensemble de vos revenus français et étrangers, est inférieur au taux minimum. Les justificatifs à fournir (avis d'imposition étranger, attestation de revenus) sont à lire dans le BOFiP. »
- L63, texte fautif : « Il ne remplit pas la condition des 75 % : le taux minimum s'applique. »
- L63, remplacement : « Rapporté à ses 98 000 euros de revenus mondiaux, le barème français donnerait un taux moyen supérieur à 20 % : le taux minimum, plus favorable ici, s'applique. »

### B9. `fiscalite-residence/revenus-fonciers-non-resident.md:33`, `:40`, `:43`, `:45`, `:101`, `:137` (E06)
Même erreur que B8, déclinée dans tout l'article.
- L33, remplacement de « si vous justifiez des conditions de l'article 197 A, notamment une part minimale de vos revenus de source française dans votre revenu mondial (75 % selon l'état du droit à vérifier). Dans ce cas, l'impôt sur les loyers peut être inférieur au taux minimum. » par : « si vous justifiez que ce taux est inférieur au taux minimum (article 197 A). L'option n'exige aucune part minimale de revenus français ; elle est intéressante quand vos revenus mondiaux sont modestes. »
- L40 : « Demande à justifier ; part des revenus français dans le revenu mondial à contrôler » devient « Demande à justifier par vos revenus mondiaux ».
- L43 : « Inaccessible si les revenus français sont minoritaires » devient « Défavorable si vos revenus mondiaux sont élevés ».
- L45 : remplacer « Pour la plupart des propriétaires bailleurs expatriés dont les revenus principaux viennent de l'étranger, le taux minimum s'applique. » par « Pour la plupart des propriétaires bailleurs expatriés aux revenus mondiaux confortables, le taux moyen dépasse 20 % et le taux minimum reste le plus favorable. »
- L101 : « Ne pas comparer les taux quand les revenus français représentent l'essentiel de vos revenus mondiaux » devient « Ne pas comparer taux minimum et taux moyen quand vos revenus mondiaux sont modestes ».
- L137 : « en testant l'accès au taux moyen si vos revenus français sont majoritaires » devient « en testant le taux moyen si vos revenus mondiaux sont modestes ».

### B10. `fiscalite-residence/vendre-bien-france-non-resident.md:45`, `:53`, `:70` (E07)
Deux dispositifs distincts de l'article 150 U, II sont confondus, et la condition de résidence est inexacte.
1. Exonération **totale** de l'ancienne résidence principale (150 U, II, 1° bis) : cession au plus tard le 31 décembre de l'année suivant le départ, transfert du domicile dans l'UE ou dans un État lié à la France par des conventions d'assistance administrative et de recouvrement, bien non mis à disposition de tiers entre-temps. Absente de l'article.
2. Exonération **plafonnée à 150 000 €** de plus-value nette (150 U, II, 2°) : réservée aux ressortissants de l'UE ou de l'EEE (la nationalité, pas le pays de résidence ; un Français installé au Mexique peut en bénéficier), domiciliés en France au moins deux ans de façon continue, une seule cession, vente avant le 31 décembre de la cinquième année suivant le départ **ou** sans délai si le bien est à libre disposition depuis le 1er janvier de l'année précédente. Pas de condition « non loué » dans la branche des cinq ans.
- L45, remplacement de la ligne du tableau par deux lignes :
  « | Ancienne résidence principale vendue vite | Exonération totale | Vente au plus tard le 31 décembre de l'année suivant le départ, départ vers l'UE ou un État lié par des conventions d'assistance, bien laissé vacant entre-temps | »
  « | Logement en France d'un ressortissant de l'UE ou de l'EEE | Exonération dans la limite de 150 000 € de plus-value nette, une seule fois | Deux ans de domicile en France ; vente avant la fin de la cinquième année suivant le départ, ou bien laissé à votre libre disposition depuis le 1er janvier de l'année précédente | »
  Les deux lignes suivies de « conditions à vérifier à la date de publication ».
- L53, remplacement : « Ces dispositifs ont des délais stricts : fin de l'année suivant le départ pour l'exonération totale, fin de la cinquième année pour l'exonération plafonnée, sauf libre disposition du bien. Datez votre départ avant de fixer la date de la vente. »
- L70, remplacer « éligibles à l'exonération de 150 000 euros sous conditions » par « éligibles, sous conditions, à l'exonération totale de l'ancienne résidence principale vendue dans l'année qui suit le départ ».

---

## 2. Importants

### I1. `transmission-expatrie-vue-densemble.md:47` (D01)
Les quotités de réserve figurent à l'article 913 ; l'article 912 ne fait que définir la réserve. Le Québec reconnaît aussi la liberté de tester (art. 703 C.c.Q.).
- Texte fautif : « selon l'article 912 du Code civil » ; « (Royaume-Uni, plusieurs États américains, Australie, Canada hors Québec) ».
- Remplacement : « selon l'article 913 du Code civil » ; « (Royaume-Uni, la plupart des États américains, Australie, Canada, Québec compris) ».

### I2. `succession-union-europeenne.md:36` (D02)
Le renvoi (article 34) n'est pas mentionné : face à la loi d'un État tiers, il peut ramener la loi française, notamment pour un immeuble situé en France.
- Remplacement : « Cette loi s'applique même si elle n'est pas celle d'un État membre. Le règlement a une portée universelle : un notaire français qui traite la succession d'un résident du Canada applique en principe la loi de la province concernée, sous réserve du renvoi prévu à l'article 34, qui peut ramener la loi française, par exemple pour un immeuble situé en France. »

### I3. `droits-de-succession-et-de-donation.md:41` (D04)
Définition incomplète, à l'origine de B1 à B4.
- Remplacement : « La règle des six ans sur dix vise l'héritier ou le donataire qui est domicilié fiscalement en France au jour du décès ou de la donation. Elle compte en outre les années de domicile en France au cours des dix années précédant celle de la transmission : il en faut au moins six, consécutives ou non. »

### I4. `clause-beneficiaire-assurance-vie.md:72` et `:75` (D07)
Le prélèvement de l'article 990 I ne s'applique pas si l'assuré et le bénéficiaire sont tous deux non-résidents (sauf bénéficiaire domicilié en France au décès et six ans sur dix). L'exemple chiffré, sans hypothèse de domicile, laisse croire à une taxation française systématique.
- L72, ajouter : « Par exemple, si l'assuré n'est pas domicilié en France au décès, le prélèvement de l'article 990 I ne s'applique que si le bénéficiaire est domicilié en France au décès et l'a été au moins six des dix années précédentes. »
- L75, après « Un souscripteur de 55 ans » : insérer « , domicilié en France au jour de son décès comme ses deux enfants, ».

### I5. `clause-beneficiaire-assurance-vie.md:24` et `:120` (D07)
Un testament peut modifier la désignation du bénéficiaire (article L132-8 du Code des assurances).
- L24, remplacer « Si le testament dit autre chose, la clause l'emporte pour ce contrat. » par « Si le testament dit autre chose sans modifier expressément la désignation du contrat, la clause l'emporte. »
- L120, remplacer la réponse par : « Pour le capital du contrat, oui. Un testament ne la change que s'il modifie expressément la désignation du bénéficiaire de ce contrat, et l'assureur ne l'applique que s'il en a connaissance à temps. »

### I6. `donation-depuis-etranger.md:75` (D08, exemple)
Le père réside à Dubaï : sans choix de la loi française, sa succession ne relève pas forcément du droit français du rapport. Par ailleurs, une somme donnée pour acheter un bien se rapporte pour la valeur de ce bien au partage (article 860-1 du Code civil), pas pour 100 000 €. Enfin la formule « est rapportée » précède la condition qui la rend vraie.
- Remplacement : « Exemple fictif, chiffres inventés, en supposant la loi française applicable à la succession (choix de loi par testament). Un père de deux enfants, résident à Dubaï, donne 100 000 € à son fils aîné pour acheter un appartement. À son décès, huit ans plus tard, si la donation a été faite en avancement de part, elle est rapportée : comme la somme a servi à acheter un bien, le rapport porte en principe sur la valeur de cet appartement au jour du partage. Si le père avait voulu éviter le rapport, il devait le prévoir dans l'acte ; la donation s'impute alors sur la quotité disponible, et l'autre enfant peut demander la réduction si sa réserve n'est pas respectée. »

### I7. `residence-fiscale-cesser-residence-francaise.md:61` (E01)
L'article 4 B ne contient pas cette règle ; la primauté vient de la convention elle-même (article 55 de la Constitution).
- Texte fautif : « Le droit français le reconnaît : l'article 4 B écarte le domicile fiscal en France si une convention vous rattache à l'autre État. »
- Remplacement : « Le droit français le reconnaît : la convention prime sur la loi interne (article 55 de la Constitution). Si elle vous rattache à l'autre État, la France ne peut plus vous traiter comme résident pour l'application du traité. »

### I8. `residence-fiscale-cesser-residence-francaise.md:121-123` (E01, exemple)
La famille ne part qu'en septembre : jusqu'à cette date, le foyer peut être resté en France. L'exemple conclut trop vite.
- Ajouter après « Le foyer a suivi la famille. » : « Pour l'année du départ, la date retenue peut toutefois être celle de l'arrivée de la famille, en septembre, et non celle du départ de la salariée. »

### I9. `non-resident-fiscal-france.md:72` (E03)
La retenue spécifique de l'article 182 A (tranches 0 %, 12 %, 20 %) a fait l'objet d'une suppression programmée au profit du prélèvement à la source de droit commun, plusieurs fois reportée. Son existence même au 4 décembre 2026 est à contrôler, pas seulement ses seuils.
- Remplacement : « Une retenue spécifique (article 182 A du CGI, tranches de 0 %, 12 % et 20 %) a longtemps visé ces salaires et pensions ; sa suppression au profit du prélèvement à la source a été programmée. Régime en vigueur à vérifier à la date de publication. »

### I10. `vendre-bien-france-non-resident.md:65` (E07)
Il manque les dispenses de représentant fiscal prévues par l'article 244 bis A : prix de cession inférieur ou égal à 150 000 €, ou plus-value exonérée par la durée de détention.
- Ajouter : « Le représentant n'est pas exigé, en principe, si le prix de cession ne dépasse pas 150 000 euros ou si la plus-value est exonérée en raison de la durée de détention (à vérifier à la date de publication). »

### I11. `ifi-non-resident.md:36` et `:82` (E08)
Depuis 2018, la déclaration distincte au-delà d'un seuil (règle de l'ancien ISF) n'existe plus : tout redevable de l'IFI, résident ou non, déclare sur l'annexe 2042-IFI avec sa déclaration de revenus.
- L36 : « Avec la déclaration de revenus ou, au-delà d'un seuil, déclaration distincte » devient « Annexe 2042-IFI jointe à la déclaration de revenus ».
- L82, remplacement : « Le non-résident redevable déclare son IFI sur l'annexe 2042-IFI, jointe à sa déclaration de revenus, auprès du service des non-résidents. Formulaires et dates à vérifier sur impots.gouv.fr à la date de publication. »

### I12. `exit-tax-expatriation.md:98` (E09, exemple)
En cas de cession avant le terme, l'impôt exigible reste celui calculé au départ ; il n'est réduit que si la plus-value réalisée est inférieure à la plus-value latente.
- Texte fautif : « l'impôt devient exigible, sur la base de la plus-value effectivement réalisée. »
- Remplacement : « l'impôt calculé au départ devient exigible ; il est réduit si la plus-value effectivement réalisée est inférieure à la plus-value latente. »

### I13. `exit-tax-expatriation.md:39-45` (E09)
L'article omet les plus-values en report d'imposition (apport-cession, article 150-0 B ter), imposées au départ indépendamment des seuils de 50 % et 800 000 € (sous la seule condition des six ans sur dix).
- Ajouter après la liste : « S'y ajoutent les plus-values dont l'imposition a été reportée, par exemple après un apport de titres à une société (article 150-0 B ter). Elles sont imposées au départ même si vous ne franchissez aucun des deux seuils. À vérifier au BOFiP. »

### I14. `exit-tax-expatriation.md:96` (E09)
Le taux de 30 % suppose des prélèvements sociaux à 17,2 %. La loi de financement de la sécurité sociale pour 2026 a relevé la CSG sur certains revenus du capital (l'article E10 le dit, ligne 48) ; les plus-values mobilières sont a priori concernées.
- Remplacement : « Avec un taux global supposé de 30 % pour l'illustration (12,8 % plus 17,2 % ; le taux des prélèvements sociaux a été relevé pour 2026, à vérifier) : 390 000 euros. »

### I15. `exit-tax-expatriation-1.svg` et `exit-tax-expatriation.md:59` (E09)
Le schéma limite le sursis de plein droit à l'UE et à l'EEE, alors que le texte l'étend aux États liés par des conventions d'assistance administrative et de recouvrement.
- Remplacer dans le SVG « De plein droit dans l'UE ou l'EEE ; » par « De plein droit dans l'UE, l'EEE ou un État lié par des conventions d'assistance ; ».

### I16. `vendre-bien-france-non-resident.md:86`, `revenus-fonciers-non-resident.md:70`, `prelevements-sociaux-non-resident.md:13`, `:40` et `:48` (E06, E07, E10)
Ces articles ne traitent pas le taux global de la même façon : E07 l'emploie sans réserve, E06 et E10 signalent une hausse votée pour 2026 « à vérifier ». Le périmètre de la hausse de la LFSS 2026 (revenus fonciers et plus-values immobilières a priori exclus) doit être lu à la source, puis la même phrase reprise dans les trois articles.
- Phrase commune proposée : « Taux global de 17,2 % pour les revenus fonciers et les plus-values immobilières ; la hausse de la CSG votée pour 2026 vise d'autres revenus du capital. À vérifier à la date de publication. »

---

## 3. Mineurs

| Fichier:ligne | Texte fautif | Correction proposée |
|---|---|---|
| `transmission-expatrie-vue-densemble.md:18-20` | « et peu de familles savent lesquels. » puis « Peu de familles d'expatriés peuvent répondre avec certitude. » | Supprimer « et peu de familles savent lesquels » : finir la phrase L18 à « dépendrait de plusieurs droits. » |
| `succession-union-europeenne.md:47` | « La Cour de justice de l'Union européenne a rappelé en 2020 » | « La Cour de justice de l'Union européenne l'a rappelé (arrêt du 16 juillet 2020, E.E., C-80/19) » |
| `succession-union-europeenne.md:95-97` | « Autre limite » puis « Troisième limite » après « Quatre exclusions » | « Deux autres limites s'ajoutent. La première tient aux pays qui n'appliquent pas le règlement […]. La seconde est l'ordre public […] » |
| `succession-hors-union-europeenne.md:18` | « Le notaire parisien lui dit » (« lui » renvoie au défunt) | « Le notaire parisien dit à sa fille » |
| `droits-de-succession-et-de-donation.md:69` | « Les donations entre époux restent taxables dans certaines limites » | « Les donations entre époux bénéficient d'un abattement de 80 724 €, à vérifier » |
| `droits-de-succession-et-de-donation-1.svg` | « domicilié en France depuis 6 ans sur les 10 derniers ? » | « domicilié en France au jour de la transmission, et 6 ans sur les 10 derniers ? » |
| `conventions-fiscales-successions.md:62` et `:92` | « Souvent aucune » ; « peu ou pas de convention successorale » (Moyen-Orient) | « Peu de conventions (Liban, Arabie saoudite notamment, à vérifier) » |
| `testament-international.md:65` | « et se revoit en cas de changement de nationalité. Un changement ultérieur de nationalité justifie, lui aussi, une relecture avec votre notaire. » | Supprimer la seconde phrase. |
| `donation-depuis-etranger.md:54-55` | « Année 16 […] Plus de quinze ans se sont écoulés » (quinze ans tout juste entre l'année 1 et l'année 16) | « Année 17 » |
| `regime-matrimonial-expatrie.md:124` | « Pour les situations de rupture, voir aussi le thème Fiscalité et résidence. » | Supprimer, ou renvoyer vers l'article divorce (D14) quand il sera publié. |
| `enfants-mineurs-tutelle.md:19` | « l'un des plus gratuits » | « l'un des moins coûteux » |
| `enfants-mineurs-tutelle.md:75` | « (article 384 du Code civil) » | « (articles 384 et 386-4 du Code civil) » |
| `demembrement-propriete.md:50` | « Plus de 91 ans » | « 91 ans et plus » |
| `comptes-contrats-defunt-etranger.md:25` | Recherche d'assurance-vie par l'AGIRA seulement | Ajouter : « Le notaire peut aussi interroger le fichier FICOVIE des contrats d'assurance-vie. » |
| `actifs-numeriques-succession.md:60` | « selon un calendrier d'application à vérifier » | « applicable aux prestataires depuis le 30 décembre 2024, période transitoire comprise, à vérifier à la date de publication » |
| `residence-fiscale-cesser-residence-francaise.md:18` | « et vous payez deux fois avant d'obtenir un remboursement » | « et vous risquez de payer deux fois avant d'obtenir un remboursement » |
| `residence-fiscale-cesser-residence-francaise-1.svg` | « Votre logement permanent ou votre séjour principal » (notion conventionnelle, pas celle du 4 B) | « Votre foyer (lieu où vit votre famille) ou votre séjour principal » |
| `lire-convention-fiscale.md:80` | « (c'est la « progressivité ») » | « (c'est la « règle du taux effectif ») » |
| `declarer-comptes-contrats-etranger.md:50` | Montants non donnés, seulement « à vérifier » | « 1 500 € par compte et par année, 10 000 € pour un État non coopératif, 5 % du solde si celui-ci atteint 50 000 € (article 1736 IV), à vérifier à la date de publication » |
| `revenus-fonciers-non-resident.md:91` | « Les prélèvements sociaux sont appelés à part. » | « Les prélèvements sociaux sont inclus dans les acomptes du prélèvement à la source. » (à vérifier) |
| `vendre-bien-france-non-resident.md:131` | « Le taux de 19 % est proche de celui des résidents » | « Le taux de 19 % est le même que pour les résidents » |
| `frontalier-suisse-luxembourg.md:29` | « Bâle » | « Bâle-Ville, Bâle-Campagne » |
| `retour-en-france-fiscal-patrimonial.md:97` | « évite un retrait anticipé pénalisé au Canada » (le REER ne comporte pas de pénalité, mais une retenue de non-résident) | « évite une retenue canadienne sur un retrait fait après le départ » |
| Série E, en-tête de chaque article | « > **En résumé.** » en citation, alors que la série D emploie `:::encadre retenir` | Aligner sur `:::encadre retenir` (voir décision 4) |

Remarque générale de valeur (mineur, non compté) : les sections « Selon la zone » et plusieurs questions de FAQ se répètent presque mot pour mot d'un article D à l'autre (« Mon testament rédigé avant mon départ reste-t-il valable ? » figure dans D01, D02 et D06 ; la ligne « Moyen-Orient : droit religieux… » revient dans sept articles). Chaque article gagnerait à ne garder que la nuance propre à son sujet.

---

## 4. Points qui méritent une décision de l'équipe

1. **Taux des prélèvements sociaux en 2026.** Faire lire la LFSS 2026 à la source une seule fois, puis inscrire le taux exact pour chaque catégorie (revenus fonciers, plus-values immobilières, plus-values mobilières et exit tax) dans E03, E06, E07, E09 et E10. Aujourd'hui, ces articles se contredisent (I14, I16).
2. **Chiffres « à vérifier » ou chiffres donnés.** La série D cite les abattements et barèmes, la série E en tait plusieurs (sanctions du 3916, seuils du taux minimum, seuil de la retenue). Choisir une règle unique : citer le chiffre lu à la source avec sa date, ou ne rien citer. Les tableaux sans montant ont peu de valeur.
3. **Relecture juridique avant publication.** Quatre bloquants touchent des règles de base (750 ter, article 1397, article 197 A, article 150 U). Faire relire D04, D07, D09, E03, E06 et E07 par un notaire ou un fiscaliste avant toute mise en ligne.
4. **Encadré de tête.** Unifier `> **En résumé.**` (E) et `:::encadre retenir` (D), avec un rendu identique.
5. **Répétitions entre articles.** Garder les blocs « Selon la zone » et les FAQ communes dans un seul article (D01, E01), et ne laisser ailleurs que ce qui est propre au sujet, avec un lien.
