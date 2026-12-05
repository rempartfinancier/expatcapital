# Refonte Expat Capital : spécification

Branche `refonte-site`. Aucun push, `main` intact. Ce document fait foi pour tous les lots ; en cas de doute, il prime sur le README actuel (qui sera réécrit au lot 1).

---

## 1. Diagnostic

**État mesuré** : 435 fichiers Markdown, dont 292 articles de blog Amérique latine (70 sur la seule Colombie), 64 guides pays, 26 guides thématiques rangés par erreur dans `/europe/guides/`, 12 pages thématiques sous `/europe/patrimoine/` et `/europe/protection/`, 13 fiches assurance Amérique latine de 300 à 400 mots. Le site est en ligne et indexé (`NOINDEX = False`, GTM actif) : tout changement d'URL exige une redirection 301.

**Ce qui doit disparaître**
- L'architecture par zone d'abord : un même sujet (prévoyance, assurance-vie, succession) existe en 2 à 4 versions selon la zone (`/europe/protection/prevoyance-…`, `/amerique-latine/assurances/prevoyance/`, articles de blog). Les thèmes deviennent l'axe principal, les zones l'axe secondaire.
- Les hubs `/patrimoine/` et `/protection/` (deux catégories fourre-tout), les hubs `guides.md` de chaque zone (pages de 120 mots qui ne font que lister), `/amerique-latine/blog/` (le mot « blog » ne classe rien), `/amerique-latine/assurances/` (13 fiches minces, doublons des pages Europe).
- Les incohérences : la zone « Europe » annoncée comme incluant Canada, Maroc et Émirats (accueil) ; « Capital Expat » contre « Expat Capital » (7 fichiers) ; le guide `s-installer-en-france` (hors cible) ; le bandeau cookies qui affirme « uniquement des cookies techniques » alors que GTM est chargé.
- Le design actuel : Playfair Display + Inter chargés depuis Google Fonts (gabarit vu partout, appel tiers, sujet RGPD), accent laiton, ombres portées, pilules, bandeau d'annonce, cartes « Lire → » toutes identiques, hero avec schéma décoratif sans information, quiz JS à une question.
- Environ 200 articles de blog Amérique latine hors champ ou redondants (logement, permis, école, employée de maison, démarches de la première semaine, variantes génériques d'un même sujet d'assurance).

**Ce qui se garde**
- Le pipeline `build.py` : sans dépendance, déjà muni de contrôles utiles (cadratins, tutoiement, longueurs, liens cassés, redirections). Il évolue (section 4).
- Les 64 guides pays (2 300 à 4 500 mots, sourcés, blocs « réponse en bref ») : déplacés et harmonisés, pas réécrits.
- Les 12 pages Europe thématiques et les 26 guides thématiques (≈ 2 300 à 3 100 mots) : socle des articles « R » du plan éditorial.
- Environ 25 articles Amérique latine à forte valeur locale (produits d'épargne, retraite, succession, fiscalité par pays) ; le reste est fusionné ou redirigé.
- Le ton (vouvoiement, sobriété, sources officielles, « à vérifier à la date de publication »), l'intégration Cal.com, les champs « [à compléter] ».

---

## 2. Architecture de l'information

### 2.1 Principes
- **Thème d'abord, zone ensuite, moment de vie en accès rapide.** Un sujet = une URL. La zone se traite dans l'article (tableau « Ce qui change selon la zone ») et sur la page zone, qui regroupe par thème tout ce qui la concerne.
- **Les six zones sont à égalité** : même gabarit, même place dans la navigation, même poids sur la carte (aucune zone en avant sur l'accueil).
- Pas de pages croisées thème × zone (30 pages minces) : le croisement est fait par le générateur (étiquettes `theme` et `zones`).
- Zones gardées à la racine (`/europe/`) pour limiter les redirections ; le segment `/guides/` disparaît.

### 2.2 Arbre d'URL

```
/                                   accueil
/accompagnement/                    offre globale (parcours, livrables, étapes, tarifs)
    /accompagnement/avant-le-depart/        parcours : avant de partir (article P01)
    /accompagnement/deja-installe/          parcours : déjà sur place (article P02)
/a-propos/  /contact/  /questions/  /mentions-legales/  /confidentialite/  /plan-du-site/  /404.html

/epargne-investissement/<slug>/     hub + 21 articles (bloc A)
/protection-prevoyance/<slug>/      hub + 14 articles (bloc B)
/assurances-rapatriement/<slug>/    hub + 16 articles (bloc C) « assurances de personnes et rapatriement »
/transmission-succession/<slug>/    hub + 14 articles (bloc D)
/fiscalite-residence/<slug>/        hub + 15 articles (bloc E)

/zones/                             carte des six zones (index)
/europe/                /europe/<pays>/                29 guides
/amerique-latine/       /amerique-latine/<pays>/       10 guides (nouveaux)
                        /amerique-latine/<pays>/<slug>/ ≈ 25 fiches locales reprises du blog
/amerique-du-nord/      /amerique-du-nord/<pays-ou-etat>/  5 guides (États-Unis, Canada, New York, Californie, Floride)
/afrique/               /afrique/<pays>/               13 guides
/asie-pacifique/        /asie-pacifique/<pays>/        8 guides
/moyen-orient/          /moyen-orient/<pays>/          9 guides
```

`/tarifs/` est fusionnée dans `/accompagnement/#tarifs` (301). `/faq/` devient `/questions/` (301). Les 6 fiches locales du bloc Z (section 5) se rangent sous la zone et le pays concernés.

### 2.3 Volumétrie

| Bloc | Pages | Dont nouvelles ou réécrites |
|---|---|---|
| Pages institutionnelles (accueil, offre + 2 parcours, à propos, contact, questions, légal ×2, plan, 404) | 11 | 11 réécrites |
| Hubs thèmes | 5 | 5 nouvelles |
| Index zones + pages zones | 7 | 7 réécrites (gabarit commun) |
| Articles thématiques A à E | 80 | 80 (≈ 11 nouveaux, 69 refondus à partir de 2 à 4 sources) |
| Fiches locales bloc Z | 6 | 6 nouvelles |
| Guides pays | 74 | 10 nouveaux (Amérique latine), 64 déplacés et harmonisés |
| Fiches Amérique latine reprises | ≈ 25 | relues, rattachées à leur pays |
| **Total** | **≈ 208** (contre 435) | |

### 2.4 Navigation
- **En-tête** (une ligne, sans bandeau d'annonce) : logo · Thèmes (menu `<details>` à 5 entrées, sans JS) · Zones · Accompagnement · À propos · bouton « Prendre rendez-vous ». Mobile : un seul `<details>` « Menu ».
- **Fil d'Ariane** sur toutes les pages sauf l'accueil.
- **Pied** : plan complet (5 thèmes, 6 zones, offre, institutionnel), téléphone, avertissement réglementaire actuel conservé.
- **Accueil**, dans l'ordre : promesse (h1) + une phrase · « Où en êtes-vous ? » (3 entrées : je prépare mon départ / je vis à l'étranger / je prépare mon retour) · 5 thèmes (pictogramme dessiné, 3 articles phares chacun) · carte des zones · l'offre en frise de 4 étapes · 6 articles prioritaires · CTA.
- **Hub thème** : chapô de 150 mots, schéma « carte du thème » (comment les sujets s'enchaînent), articles groupés en 3 ou 4 sous-sections (ordre de lecture conseillé), bande « Selon votre zone » (6 liens vers `/<zone>/#<theme>`), questions fréquentes du thème, CTA.
- **Page zone** : ce qui distingue la zone en 5 lignes (tableau par thème), carte de la zone, guides pays, puis 5 sections ancrées `#epargne-investissement` … listant les guides, fiches et articles transverses étiquetés pour la zone.
- **Article** : fil, h1, chapô, méta (thème, zones, mise à jour le, durée), résumé encadré, sommaire, corps, « Ce qui change selon la zone » si pertinent, FAQ, sources, 3 articles liés (même thème, puis même zone), CTA de fin.

### 2.5 Offre d'accompagnement globale (`/accompagnement/`)
1. Ce que couvre l'offre : épargne, investissement, retraite, prévoyance, garanties, assurances de personnes (santé, invalidité, décès), rapatriement et assistance, transmission, coordination fiscale avec les professionnels locaux. Ce qu'elle ne couvre pas (avocat, notaire, expert-comptable local : coordination seulement).
2. Pour qui, par moment de vie (3 parcours).
3. Les étapes, en frise : appel de 30 min → bilan → plan d'action écrit → mise en œuvre → suivi annuel.
4. Les livrables, montrés (maquettes SVG anonymisées) : cartographie du patrimoine sur une page, tableau des garanties (ce qui est couvert, par qui, jusqu'où, les trous), plan d'action daté, calendrier des échéances (déclarations, renouvellements).
5. Tarifs (`#tarifs`) : tableau étape par étape, montants « [à compléter] », mode de rémunération (honoraires, commissions déclarées), reprise du contenu solide de l'actuelle `/tarifs/`.
6. Ce que nous ne faisons pas · questions · prise de rendez-vous.

---

## 3. Système de design

**Direction** : un carnet de conseiller. Papier écru, encre bleu nuit, schémas tracés à la plume, annotations au crayon rouge. L'âme vient des dessins et de la mise en page, pas des effets.

**Charte Rempart Financier** : on reprend le bleu nuit `#0A1628` et la gamme de bleus des schémas, mais pas le fond sombre ni Montserrat. Justification : la charte est pensée pour la vidéo et l'écran sombre ; un site de lecture longue exige un fond clair, et Expat Capital est une marque distincte qui garde un lien de famille par l'encre.

### 3.1 Couleurs (tokens)
```css
:root{
  --papier:#F6F3EC;   /* fond */
  --papier-2:#EDE8DC; /* fonds alternés, encadrés */
  --blanc:#FFFDF8;    /* tableaux, cartes */
  --encre:#0A1628;    /* titres, logo, traits forts (charte) */
  --texte:#1C2433;    /* corps : contraste ≈ 14:1 sur papier */
  --gris:#5A6474;     /* méta, légendes : ≈ 5,6:1 */
  --filet:#D9D1C1;    /* filets, bordures */
  --bleu:#1F5476;     /* liens, accent texte (charte, nuance 4) : ≈ 7,9:1 */
  --bleu-2:#3A7FA3;   /* schémas */
  --ciel:#8BCFF2;     /* aplats de schémas, jamais du texte sur papier */
  --ciel-pale:#DCEFF9;/* surlignage, fond « à retenir » */
  --crayon:#A8402A;   /* annotations, « attention » : ≈ 5,6:1 */
  --crayon-pale:#F4E1DA;
  --vert:#2F6B4F;     /* « ce qui est couvert » dans les tableaux */
}
```
Pas d'ombre portée, pas de dégradé, rayons de 4 px maximum. Contraste AA vérifié pour toute paire texte/fond utilisée.

### 3.2 Typographies
Piles système, aucune police téléchargée :
- Texte et titres : `Charter, "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif` (Charter est fourni par macOS et iOS, Sitka et Cambria par Windows).
- Interface, libellés, tableaux, schémas : `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.
- Chiffres tabulaires dans les tableaux : `font-variant-numeric: tabular-nums`.

Justification : zéro requête, zéro appel à Google (RGPD), rendu immédiat ; une serif de lecture sobre fait plus « cabinet » qu'Inter. Si Alexandre veut une police signature plus tard, une seule fonte auto-hébergée (woff2, sous-ensemble latin, ≤ 60 Ko) pour les titres, rien d'autre.

### 3.3 Échelle et rythme
Base 18 px (article), 16 px (interface). Rapport 1,25 : 14,4 · 16 · 18 · 22,5 · 28 · 35 · 44 px. h1 `clamp(2rem, 4vw, 2.75rem)`, h2 28 px, h3 22,5 px. Interligne 1,6 (texte), 1,2 (titres). Mesure 66 caractères. Espacements sur une échelle de 8 px.

### 3.4 Grille
Conteneur 1 160 px, 12 colonnes, gouttière 24 px. Article : colonne de texte 680 px + marge latérale de 280 px (sommaire collant, notes, encadrés « en marge ») à partir de 1 100 px ; une colonne en dessous. Figures et tableaux larges peuvent déborder sur la marge (classe `.large`). Points de rupture : 600 / 900 / 1 100 px.

### 3.5 Composants
| Composant | Forme | Syntaxe Markdown |
|---|---|---|
| Carte article | filet haut 2 px couleur du thème, sur-titre (thème · zone), titre serif, une ligne de description, durée ; aucune flèche, aucune ombre | générée |
| Tableau comparatif | `caption` obligatoire, en-têtes `th scope`, première colonne collante en mobile, zébrure `--papier-2`, cases « couvert / non couvert / selon contrat » en texte + symbole, jamais la couleur seule | tableau Markdown + ligne `Tableau : légende` juste avant |
| Schéma | `figure` + SVG inline + `figcaption` (légende + source) | `:::figure fichier.svg` / `Légende :` / `Source :` |
| Encadré | 4 types : « À retenir » (ciel pâle), « Attention » (filet crayon), « Exemple chiffré » (papier-2, chiffres fictifs signalés), « À vérifier » (dates, seuils) | `:::encadre retenir|attention|exemple|verifier` |
| Frise | liste ordonnée, jalons au trait, horizontale ≥ 900 px, verticale sinon, CSS seul | `:::frise` puis `### jalon` |
| Étapes, FAQ | conservés (`:::etapes`, `:::faq`), restylés | inchangé |
| Selon la zone | tableau à 6 lignes fixes (une par zone, toujours dans le même ordre) | `:::zones` puis `- Europe : …` |
| CTA | un seul par page, en fin de contenu : phrase concrète + bouton plein bleu ; un lien discret dans la marge des articles | généré |

Supprimés : `:::piliers` (remplacé par cartes et schémas), `:::diagnostic` (remplacé par des arbres de décision statiques), `:::ressources` (cartes générées).

### 3.6 Images et schémas
- **Faits à la main (SVG écrit à la main)** : tous les schémas d'articles (arbres de décision, frises, flux, comparatifs visuels, tableaux annotés), les 5 pictogrammes de thèmes, la carte des six zones (contours volontairement simplifiés, poids visuel égal par zone, pas de précision cartographique), les maquettes de livrables, le logo texte.
- **Style** : `viewBox` de 720 de large (hauteur 320 à 560), trait 1,75 px, `stroke-linecap/linejoin: round`, courbes de Bézier légèrement irrégulières posées à la main (pas de filtre `feTurbulence`), hachures en `pattern` pour les zones à risque, texte en `system-ui` ≥ 13 px à l'échelle 1, couleurs par `var(--…)` ou `currentColor` (le SVG est inline, donc il hérite des tokens). ≤ 25 Ko par fichier, aucune image matricielle embarquée.
- **Accessibilité** : `role="img"`, `<title>` court + `<desc>` qui donne l'information du schéma en une ou deux phrases, `aria-labelledby` vers les deux ; si le schéma porte des données, le tableau équivalent figure dans le texte ou dans un `<details>` « Voir les données ».
- **Graphiques chiffrés** : SVG statique généré une fois (barres ou courbes, axe à zéro pour les barres), source et date sous le graphique, hypothèses écrites pour tout exemple illustratif. Aucun rendement projeté présenté comme attendu.
- **Photos** : uniquement réelles et fournies par le cabinet (portrait d'Alexandre pour À propos et contact ; éventuelles photos de terrain). WebP, 1 600 et 800 px de large en `srcset`, ≤ 150 Ko, `loading="lazy"` sauf au-dessus de la ligne de flottaison, `alt` descriptif. Aucune banque d'images, aucune image générée par IA. Sans photo fournie, le site n'en a pas.
- Emplacement : `assets/schemas/<theme-ou-zone>/<slug-article>-<n>.svg`, pictos dans `assets/pictos/`, carte dans `assets/carte-zones.svg`.

---

## 4. Pipeline

**Décision : garder `build.py` et le faire évoluer.** Il fonctionne, n'a aucune dépendance, est déjà déployé sur Vercel tel quel et porte des contrôles utiles. Un générateur tiers (Hugo, Eleventy, Astro) apporterait une chaîne d'outils à maintenir sur trois machines pour un besoin couvert à 80 %. On sépare seulement le gabarit HTML du moteur pour que deux lots puissent travailler sans conflit.

### 4.1 En-tête des fichiers (nouveau schéma)
```yaml
---
title: ≤ 60 caractères
description: 140 à 160 caractères (erreur bloquante hors plage)
url: /theme-ou-zone/slug/
type: page | hub-theme | zone | guide-pays | fiche | article | parcours
theme: epargne-investissement | protection-prevoyance | assurances-rapatriement | transmission-succession | fiscalite-residence   # articles, fiches ; liste séparée par des virgules acceptée
zones: toutes | europe, afrique, …                # étiquettes de croisement
pays: mexique                                      # guides et fiches
ordre: 10
parent: /url/                                      # facultatif, fil d'Ariane
maj: 2026-12-04                                    # date de vérification affichée
prioritaire: oui                                   # facultatif, mise en avant accueil et hub
---
```

### 4.2 Fichiers
| Fichier | Action |
|---|---|
| `build.py` | modifier : nouveau schéma d'en-tête, taxonomie (hubs thèmes, pages zones par thème, articles liés), blocs `:::figure` (inclusion du SVG inline + contrôle `title`/`desc`), `:::encadre`, `:::frise`, `:::zones`, légende de tableau ; suppression de `:::piliers`, `:::diagnostic`, `:::ressources` ; génération du bloc `redirects` de `vercel.json` à partir de `docs/redirections.csv` ; `plan-du-site` et `404.html` ; nouveaux contrôles (section 7) en erreurs bloquantes |
| `gabarits.py` | créer : `gabarit()`, en-tête, pied, cartes, CTA, accueil, hub, zone, article (tout le HTML, importé par `build.py`) |
| `assets/style.css` | réécrire (tokens section 3, ≤ 25 Ko non minifié) |
| `assets/site.js` | réduire : Cal.com chargé au clic sur « Afficher le calendrier » (façade), mesure `generate_lead` conservée ; suppression du quiz et du bandeau tant que la question cookies n'est pas tranchée |
| `assets/carte-zones.svg`, `assets/pictos/*.svg`, `assets/schemas/**` | créer |
| `vercel.json` | régénéré par le build (`outputDirectory`, `cleanUrls`, `redirects`) |
| `docs/redirections.csv` | mettre à jour : anciennes URL (expateuro, expatlatam-fr) et URL actuelles du site vers les nouvelles ; chaînes aplaties (aucune redirection vers une redirection) |
| `docs/refonte/migration.csv` | créer : fichier source → nouvelle URL → décision (déplacer, refondre dans X, fiche, rediriger) |
| `outils/migrer.py` | créer : déplacement des fichiers et réécriture des en-têtes d'après `migration.csv` (exécuté une fois, conservé pour trace) |
| `contenu/` | nouvelle arborescence : `contenu/pages/`, `contenu/themes/<theme>/`, `contenu/zones/<zone>/` (`index.md`, `<pays>.md`, `<pays>/<fiche>.md`) |
| `contenu/archive/` | les fichiers non publiés (ignorés par le build), pour ne rien perdre |
| `README.md` | réécrire (architecture, schéma d'en-tête, blocs, commandes) |

---

## 5. Plan éditorial

**Règles communes à tous les articles** : structure du skill `endless-customers-article` (résumé en tête, introduction qui part du problème du lecteur, H2 formulés comme les questions réelles, au moins un tableau, FAQ, conclusion avec prochaines étapes) ; un visuel au minimum, celui listé ; ≥ 1 200 mots pour tout article de fond ; tableau « Selon la zone » dès que la règle varie ; sources officielles datées ; prudence CGP : aucune promesse de rendement, aucun résultat fiscal garanti, toute règle fiscale renvoyée à l'examen du cas particulier, seuils et taux marqués « à vérifier à la date de publication » s'ils n'ont pas été lus à la source ; exemples chiffrés fictifs et signalés comme tels ; vouvoiement ; aucun tiret cadratin ; aucune formule creuse (liste noire en section 7).

**R** = refonte à partir des fichiers cités (fusion, réécriture au nouveau standard, généralisation à toutes les zones), **N** = nouveau. ★ = prioritaire (vague 1). Chemins abrégés : `eu/` = `contenu/europe/`, `al/` = `contenu/amerique-latine/`, `blog/` = `al/blog/`.

### Parcours (`/accompagnement/…`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| P01★ | Avant le départ : le bilan patrimonial et les décisions à prendre dans l'ordre | « préparer expatriation patrimoine » | futurs partants · ce qui est irréversible d'abord | frise J-6 mois à J+3 mois | 2 500 | R `eu/guides/bilan-patrimonial…`, `blog/checklist-depart-expatriation`, `blog/checklist-assurances-avant-depart`, `blog/bilan-expatriation-avant-decision` |
| P02 | Déjà installé : le point patrimonial des douze premiers mois | « expatrié que faire après arrivée » | installés depuis peu · ce qui a été fait dans l'urgence | liste de contrôle en tableau | 1 500 | R `blog/patrimoine-diagnostic-annuel`, `blog/quand-appeler-accompagnateur-deja-sur-place`, `docs/anciennes-pages/deja-sur-place.md` |

### A. Épargne, investissement et retraite (`/epargne-investissement/`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| A01★ | Épargner et investir quand on vit à l'étranger : le plan d'ensemble | « où placer son argent expatrié » | tous · l'ordre des décisions (précaution, devise, enveloppe, horizon) | escalier des décisions | 2 500 | R `eu/patrimoine/epargne-et-placements` |
| A02★ | Assurance-vie après un départ : garder, alimenter, racheter | « assurance vie non résident » | détenteurs d'un contrat français · ce que l'assureur peut refuser, fiscalité du rachat | tableau opérations × résidence UE / hors UE | 2 200 | R `eu/guides/assurance-vie-apres-expatriation`, `blog/assurance-vie-expatrie-fiscalite`, `blog/assurance-vie-changement-residence` |
| A03★ | Assurance-vie luxembourgeoise : fonctionnement, garanties et limites | « assurance vie luxembourgeoise expatrié » | patrimoines mobiles · triangle de sécurité, frais, ticket d'entrée, sans promesse | schéma du triangle de sécurité | 2 000 | N (+ `blog/assurance-vie-luxembourg-ou-epargne-*`) |
| A04 | PEA après un départ : ce qui change pour vous | « PEA expatrié » | détenteurs de PEA · conserver ou clôturer | frise des étapes | 1 600 | R `eu/guides/pea-apres-depart-etranger`, `blog/pea-expatrie-conserver…` |
| A05 | PER après un départ : garder, transférer ou débloquer | « PER expatrié déblocage » | épargnants retraite · cas de déblocage, fiscalité à la sortie | arbre de décision | 1 600 | R `eu/guides/per-epargne-retraite…`, `al/assurances/per-expatrie` |
| A06 | Compte-titres depuis l'étranger : qui accepte les non-résidents | « compte titre non résident » | investisseurs · critères d'acceptation, fiscalité des dividendes | tableau des critères | 1 400 | R `blog/compte-titres-depuis-letranger` |
| A07★ | Risque de change : épargner quand vos revenus ne sont pas en euros | « risque de change expatrié » | salariés payés localement · répartir par usage futur de l'argent | graphique de taux de change historiques (source BCE) | 1 800 | R `eu/patrimoine/devises-et-revenus-etrangers`, `blog/change-devises-expatrie-gestion`, `blog/argentine-epargne-inflation-expatrie` |
| A08 | Épargne de précaution à l'étranger : combien, où, en quelle devise | « épargne de précaution expatrié » | tous · nombre de mois selon couverture santé et emploi | tableau de scénarios | 1 300 | R `blog/epargne-de-precaution-expatrie` |
| A09 | Banque française et non-résident : qui garde vos comptes | « banque ferme compte expatrié » | tous · droit au compte, banques en ligne | tableau par type d'établissement | 1 500 | R `eu/guides/compte-bancaire-depuis-letranger`, `blog/finances-banque-france-fermeture-compte` |
| A10 | Virements internationaux : le coût réel et la marge de change | « frais virement international » | tous · décomposer frais affichés et marge cachée | schéma de décomposition du coût | 1 200 | R `blog/finances-virements-internationaux-comparatif`, `blog/finances-change-taux-marge` |
| A11★ | Bien immobilier en France pendant l'expatriation : garder, louer ou vendre | « louer sa maison expatriation » | propriétaires · décision et conséquences fiscales | arbre de décision | 2 200 | R `eu/guides/louer-ou-garder-son-bien…`, `eu/patrimoine/immobilier-et-biens-en-europe`, `blog/immobilier-france-gerer-depuis-letranger` |
| A12 | Crédit immobilier depuis l'étranger : ce que les banques vérifient | « prêt immobilier non résident » | acquéreurs · devise des revenus, pièces, assurance | tableau des pièces exigées | 1 600 | R `eu/guides/credit-immobilier…`, `blog/pret-immobilier-expatrie-financement` |
| A13 | SCPI et immobilier papier quand on est non-résident | « SCPI non résident » | investisseurs · détention directe, en assurance-vie ou en société | tableau des trois modes de détention | 1 500 | N |
| A14 | SCI pour un expatrié : quand elle sert, quand elle complique | « SCI expatrié » | propriétaires, familles · flux et obligations déclaratives | schéma des flux | 1 400 | R `blog/sci-immobilier-expatrie-structure` |
| A15 | Crypto-actifs à l'étranger : déclarations et risques | « crypto expatrié déclaration » | détenteurs · obligations dans deux pays | tableau des obligations | 1 500 | R `eu/guides/crypto-actifs…`, `blog/cryptoactifs-expatrie-declaration` |
| A16 | Investir par versements réguliers depuis l'étranger | « investir petit à petit expatrié » | épargnants · méthode, pas de rendement promis | graphique illustratif, hypothèses affichées | 1 300 | R `blog/finances-investissement-progressif` |
| A17 | Épargner pour les études des enfants quand on vit à l'étranger | « épargne études enfants expatrié » | parents · horizon et devise du pays d'études | frise âge de l'enfant / besoins | 1 300 | R `blog/patrimoine-epargne-enfants-etude` |
| A18 | Actions gratuites, stock-options et épargne salariale après un départ | « stock options expatrié impôt » | salariés de groupes · période d'acquisition répartie entre pays | frise attribution / acquisition / cession | 1 600 | R `blog/patrimoine-actions-gratuites-expatrie` |
| A19★ | Placement local ou placement en France : la grille de comparaison | « placer son argent au Mexique ou en France » | installés durablement · 6 critères (devise, fiscalité, liquidité, garantie des dépôts, transmission, sortie) | grille + exemples dans chaque zone | 2 000 | R `blog/assurance-vie-luxembourg-ou-epargne-*` (4 fichiers), généralisé |
| A20★ | Retraite française quand on vit à l'étranger : droits, CFE, rachat de trimestres | « retraite expatrié cotiser » | 35 à 60 ans · carrière multi-pays | frise de carrière | 2 200 | R `eu/patrimoine/retraite-et-epargne-retraite`, `blog/optimiser-cotisations-retraite-expatrie`, `blog/cumul-retraite-cotisations-etranger` |
| A21 | Retraite française versée à l'étranger : démarches et impôts | « toucher sa retraite à l'étranger » | retraités · certificat de vie, imposition selon convention | tableau par zone | 1 600 | R `eu/guides/retraite-francaise-versee…`, `blog/retraite-francaise-pays-amerique-latine-comparer` |

### B. Protection et prévoyance (`/protection-prevoyance/`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| B01★ | Prévoyance d'un expatrié : décès, invalidité, arrêt de travail | « prévoyance expatrié » | tous actifs · ce qui tombe en quittant le régime français | schéma avant / après le départ | 2 500 | R `eu/protection/prevoyance-invalidite-deces`, `al/assurances/prevoyance` |
| B02★ | Capital décès : calculer le montant qui protège votre famille | « combien assurance décès » | parents · méthode pas à pas | exemple chiffré + barres besoins / ressources | 1 800 | N (+ `blog/assurance-deces-famille-expatrie`) |
| B03 | Garantie invalidité : barèmes, définitions et exclusions | « invalidité barème fonctionnel professionnel » | actifs, indépendants · lire la définition avant le prix | tableau des barèmes | 1 500 | R `blog/garantie-invalidite-expatrie`, `blog/assurances-invalidite-independant` |
| B04★ | Prévoyance de l'employeur : ce que votre contrat d'expatriation couvre | « contrat expatriation prévoyance » | salariés · grille de lecture avant signature | liste de contrôle en tableau | 1 600 | R `eu/guides/salarie-detache-ou-expatrie-contrat`, `blog/assurances-prevoyance-salarie-france`, `blog/travail-negociation-contrat-expatriation` |
| B05 | Indépendant à l'étranger : vous protéger vous-même | « indépendant expatrié protection sociale » | indépendants · aucune garantie par défaut | tableau risques / garanties | 1 800 | R `eu/guides/independant-expatrie-protection`, `blog/assurance-independant-expatrie-responsabilite-pro` |
| B06 | Perdre son emploi à l'étranger : droits et protections | « chômage expatrié » | salariés · ce qui s'applique selon le contrat | frise des démarches | 1 500 | R `eu/guides/perte-emploi-expatrie`, `blog/assurance-chomage-perte-emploi-expatrie` |
| B07 | Dépendance : anticiper la perte d'autonomie à l'étranger | « assurance dépendance expatrié » | 55 ans et plus · coût et financement | tableau coûts / financements | 1 600 | R `eu/protection/dependance`, `al/assurances/assurance-dependance` |
| B08 | Responsabilité civile et protection juridique à l'étranger | « responsabilité civile expatrié » | familles · situations concrètes | tableau situations / garanties | 1 500 | R `eu/protection/responsabilite-civile-et-juridique`, `al/assurances/responsabilite-civile`, `al/assurances/protection-juridique` |
| B09 | Habitation : le logement à l'étranger et le bien laissé en France | « assurance maison vide expatrié » | propriétaires, locataires · vacance, vol | tableau | 1 400 | R `eu/protection/habitation-et-biens`, `al/assurances/assurance-habitation`, `blog/assurances-vol-domicile-france-vacant` |
| B10 | Assurance emprunteur quand on vit à l'étranger | « assurance prêt non résident » | emprunteurs · pays exclus, délégation | tableau | 1 400 | R `al/assurances/assurance-emprunteur`, `blog/assurance-emprunteur-expatrie` |
| B11★ | Famille expatriée : protéger le conjoint et les enfants | « protéger sa famille expatriation » | couples avec enfants · conjoint sans revenu | schéma « qui protège qui » | 2 000 | R `eu/guides/famille-expatriee-protection-enfants`, `blog/patrimoine-protection-famille-revenu` |
| B12 | Couple non marié ou pacsé à l'étranger : protéger l'autre | « pacs expatrié succession » | couples non mariés · droits comparés | tableau marié / pacsé / concubin | 1 500 | N (+ `blog/patrimoine-pacs-expatrie`) |
| B13 | Mandat de protection future et procurations depuis l'étranger | « procuration depuis l'étranger » | tous · qui agit pour vous si vous ne pouvez pas | schéma | 1 300 | R `blog/patrimoine-mandat-protection-future`, `blog/procuration-mandataire-gestion-depuis-etranger` |
| B14 | Enfants, garde et pension alimentaire après un départ | « pension alimentaire expatrié » | parents séparés · règles applicables | frise | 1 400 | R `eu/guides/enfants-garde-pension-apres-depart` |

### C. Assurances de personnes et rapatriement (`/assurances-rapatriement/`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| C01★ | Quitter la Sécurité sociale : quelle couverture santé choisir | « sécurité sociale expatrié » | futurs partants · trois options | arbre CFE / international / local | 2 500 | R `eu/guides/couverture-sante-quitter-securite-sociale`, `blog/carte-vitale-cpam-expatrie-droits` |
| C02★ | Assurance santé internationale : comment elle fonctionne | « assurance santé internationale » | tous · premier euro, complément CFE, contrat local | tableau des types de contrats | 2 200 | R `eu/protection/sante-internationale`, `al/assurances/sante-internationale` |
| C03★ | CFE, contrat international ou assurance locale : le tableau de décision | « CFE ou assurance privée » | partants · critères selon âge, pays, famille | tableau comparatif | 1 800 | N |
| C04★ | Rapatriement sanitaire et assistance : ce qui est couvert, qui décide | « rapatriement sanitaire expatrié » | tous · chaîne de décision médicale | schéma de la chaîne de décision | 2 200 | R `eu/protection/rapatriement-et-assistance`, `al/assurances/rapatriement-sanitaire` |
| C05 | Combien coûte un rapatriement sanitaire | « prix rapatriement sanitaire » | tous · ordres de grandeur sourcés | graphique par distance ou zone | 1 300 | R `blog/rapatriement-cout-reel` |
| C06★ | Lire un tableau de garanties : franchises, plafonds, carences, exclusions | « franchise plafond assurance santé » | tous · apprendre à lire avant de comparer | tableau de garanties annoté au crayon | 1 800 | R `blog/assurances-franchise-comprendre`, `blog/franchises-plafonds-lire-contrat-expatrie`, `blog/assurances-garantie-decouverte-comprendre` |
| C07 | Comparer des devis d'assurance expatrié : la méthode | « comparer assurance expatrié » | partants · comparer à garanties égales | grille de comparaison | 1 600 | R `eu/guides/comparer-devis-assurance-expatrie`, `blog/assurances-comparer-devis-methode` |
| C08 | Assurance santé après 60 ans à l'étranger | « assurance santé senior étranger » | retraités · âge limite d'adhésion | tableau | 1 500 | R `blog/assurance-sante-senior-expatrie-plus-60-ans` |
| C09 | Grossesse et naissance à l'étranger : carences et couverture | « maternité expatriée assurance » | jeunes couples · délais de carence | frise | 1 400 | R `blog/assurances-maternite-expatriee`, `blog/naissance-a-letranger-declarer-enfant-assurance` |
| C10 | Traitement au long cours : partir sans rupture de soins | « traitement chronique expatriation » | malades chroniques · dossier, médicaments, exclusions | liste de contrôle | 1 500 | R `eu/guides/dossier-medical-expatrie-transfert`, `blog/assurances-medicaments-chroniques` |
| C11 | Assurance voyage ou assurance expatriation : la vraie différence | « assurance voyage ou expatriation » | partants · durée et résidence | tableau | 1 200 | R `blog/assurance-voyage-ou-expatriation`, `al/assurances/assurance-voyage` |
| C12 | Décès à l'étranger : rapatriement du corps, coûts et premiers gestes | « décès à l'étranger rapatriement corps » | proches · les 72 premières heures | frise | 1 800 | R `eu/guides/deces-expatrie-premiers-gestes`, `blog/assurances-deces-rapatriement-depouille` |
| C13 | Étudiant à l'étranger : santé, assistance, responsabilité civile | « assurance étudiant étranger » | étudiants et parents | tableau | 1 500 | R `eu/guides/etudiant-francais-a-l-etranger` |
| C14 | Enfants scolarisés à l'étranger : santé et assurance scolaire | « assurance scolaire étranger » | parents | tableau | 1 200 | R `blog/assurances-sante-enfant-expatrie`, `blog/assurance-scolaire-enfants-expatries` |
| C15 | Revenir en France : réaffiliation santé et période de transition | « retour en France sécurité sociale » | rentrants | frise | 1 300 | R `blog/assurance-retour-en-france-expatrie` |
| C16 | Accident et sports à risque : ce que les contrats excluent | « assurance sport extrême expatrié » | actifs sportifs · exclusions | tableau | 1 200 | R `blog/assurance-accident-expatrie`, `blog/assurances-accident-sport-colombie` |

### D. Transmission et succession (`/transmission-succession/`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| D01★ | Transmettre son patrimoine quand on vit à l'étranger : vue d'ensemble | « succession expatrié » | tous · trois questions : quelle loi, quel impôt, quels biens où | schéma des trois questions | 2 500 | R `eu/patrimoine/transmission-et-succession`, `blog/succession-expatrie` |
| D02★ | Succession dans l'Union européenne : le règlement 650/2012 | « règlement européen succession » | résidents UE · résidence habituelle ou loi nationale | schéma de rattachement | 2 200 | R `eu/guides/succession-expatrie-reglement-europeen` |
| D03★ | Succession hors Union européenne : quelle loi s'applique | « succession française décès à l'étranger » | résidents hors UE · grands systèmes, avec renvoi au notaire local | tableau par zone | 2 200 | N (+ `blog/succession-mexique…`, `-bresil…`, `-chili…`, `-argentine…`) |
| D04★ | Droits de succession et de donation : quand la France taxe encore | « droits de succession non résident » | tous · résidence du défunt, de l'héritier, situation des biens | arbre de décision | 2 000 | N |
| D05 | Conventions fiscales sur les successions : ce qu'elles changent | « convention fiscale succession France » | héritiers · liste des conventions et effet | tableau des conventions | 1 500 | N |
| D06 | Testament international et choix de la loi nationale | « testament international » | tous · forme et choix de loi | schéma | 1 600 | R `blog/patrimoine-testament-international`, `blog/testament-amerique-latine-francais` |
| D07★ | Clause bénéficiaire d'assurance-vie quand on vit à l'étranger | « clause bénéficiaire expatrié » | détenteurs · formulations et pièges | tableau de formulations | 1 500 | R `blog/patrimoine-assurance-vie-beneficiaire`, `blog/assurance-vie-mexique-beneficiaires` |
| D08 | Donner de son vivant depuis l'étranger | « donation depuis l'étranger » | parents · formes de donation et règles fiscales | frise du rappel fiscal | 1 700 | R `blog/transmission-patrimoine-donation-expatrie`, `blog/patrimoine-dons-manuels-anticipation`, `blog/finances-donation-immobilier-expatrie` |
| D09 | Régime matrimonial du couple expatrié | « régime matrimonial expatrié » | couples mariés · loi applicable selon la date du mariage | tableau par période | 1 600 | R `blog/patrimoine-conjoints-regime-matrimonial` |
| D10 | Enfants mineurs héritiers : tutelle et désignation d'un tuteur | « tuteur enfant décès parents expatriés » | parents · désigner avant d'en avoir besoin | schéma | 1 300 | R `blog/heritage-et-mineurs-expatrie`, `blog/patrimoine-tutelle-enfants-mineurs` |
| D11 | Démembrement de propriété vu de l'étranger | « usufruit nue-propriété non résident » | propriétaires · effets dans deux pays | schéma usufruit / nue-propriété | 1 300 | R `blog/patrimoine-usufruit-nue-propriete` |
| D12 | Comptes et contrats d'un défunt à l'étranger : les débloquer | « compte bancaire défunt étranger » | proches · pièces et délais | frise | 1 300 | R `blog/finances-deces-compte-etranger` |
| D13 | Actifs numériques et succession | « succession crypto comptes en ligne » | tous · inventaire et accès | tableau | 1 200 | R `blog/patrimoine-actifs-numeriques-deces` |
| D14 | Divorce d'un couple expatrié : conséquences patrimoniales | « divorce expatrié partage » | couples · juge, loi, partage | schéma | 1 400 | R `blog/patrimoine-divorce-expatrie` |

### E. Fiscalité et résidence (`/fiscalite-residence/`)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| E01★ | Résidence fiscale : quand cessez-vous d'être résident français | « résidence fiscale expatrié » | tous · critères français puis règle conventionnelle | arbre des critères | 2 500 | R `eu/guides/changer-de-residence-fiscale`, `blog/residence-fiscale-francais-expatrie` |
| E02★ | Lire une convention fiscale en quatre questions | « convention fiscale comment lire » | tous · méthode, exemple d'une convention | schéma en quatre questions | 1 800 | R `eu/patrimoine/fiscalite-multi-pays`, `blog/convention-fiscale-france-colombie` |
| E03★ | Non-résident fiscal : ce que vous payez encore en France | « impôt non résident France » | partis · revenus de source française | tableau revenus / règles | 2 200 | R `blog/statut-non-resident-france-consequences` |
| E04 | L'année du départ : déclarer dans deux pays | « déclaration impôt année départ » | partants · calendrier de l'année | frise de l'année | 1 500 | R `blog/declaration-revenus-etranger-france` |
| E05★ | Déclarer ses comptes et contrats à l'étranger | « formulaire 3916 » | installés · quoi, quand, sanctions | tableau | 1 500 | R `eu/guides/declarer-comptes-contrats-etranger`, `blog/finances-declaration-patrimoine-etranger` |
| E06 | Revenus fonciers français d'un non-résident | « revenus fonciers non résident taux » | propriétaires bailleurs · taux minimum ou taux moyen | exemple chiffré | 1 600 | N |
| E07 | Vendre un bien en France quand on est non-résident | « plus-value immobilière non résident » | vendeurs · exonérations, représentant fiscal | tableau | 1 600 | R `blog/vendre-bien-immobilier-france-expatrie-plus-value` |
| E08 | IFI pour un non-résident | « IFI non résident » | patrimoines immobiliers | tableau | 1 300 | R `blog/finances-ifi-expatrie` |
| E09 | Exit tax : qui est concerné en partant | « exit tax expatriation » | détenteurs de participations | schéma des conditions | 1 400 | N |
| E10 | Prélèvements sociaux d'un non-résident : UE ou hors UE | « prélèvements sociaux non résident » | non-résidents · selon le régime d'affiliation | tableau | 1 300 | N |
| E11 | Télétravail depuis l'étranger : statut, impôts, protection | « télétravail depuis l'étranger impôt » | salariés à distance | tableau des risques | 1 800 | R `eu/guides/teletravail-depuis-l-etranger`, `blog/teletravail-salarie-depuis-colombie` (généralisé) |
| E12 | Frontalier Suisse ou Luxembourg : impôt, santé, retraite | « frontalier impôt » | frontaliers | tableau Suisse / Luxembourg | 1 800 | R `eu/guides/travailleur-frontalier-suisse-luxembourg` |
| E13★ | Revenir en France : préparer son retour fiscal et patrimonial | « retour en France fiscalité » | rentrants · 12 mois avant, 12 mois après | frise | 2 000 | R `eu/guides/retour-en-europe-patrimoine`, `blog/retour-en-france-fiscalite`, `blog/preparer-son-retour-patrimoine` |
| E14★ | Choisir entre deux pays : comparer fiscalité et protection | « comparer pays expatriation » | indécis · grille de comparaison | grille | 1 800 | R `eu/guides/comparer-deux-pays-fiscalite-protection`, `blog/fiscalite-residence-amerique-latine-comparer` |
| E15 | Micro-entreprise française depuis l'étranger : possible ou non | « auto-entrepreneur à l'étranger » | indépendants | arbre de décision | 1 300 | R `blog/micro-entreprise-france-depuis-letranger` |

### Z. Fiches locales des zones hors Amérique latine (équilibre entre zones)
| ID | Titre | Intention | Public · angle | Visuel | Mots | Base |
|---|---|---|---|---|---|---|
| Z01 | Suisse : 2e et 3e piliers pour un Français | « 3e pilier frontalier français » | résidents et frontaliers | schéma des trois piliers | 1 500 | N |
| Z02 | 401(k), IRA, REER, CELI : vos comptes nord-américains vus de France | « 401k retour en France » | résidents ou rentrants d'Amérique du Nord | tableau des comptes | 1 800 | N |
| Z03 | Maroc et Tunisie : comptes en devises et transfert des fonds | « compte convertible Maroc » | résidents du Maghreb | schéma des flux | 1 400 | N |
| Z04 | Singapour et Hong Kong : CPF, MPF et épargne retraite locale | « MPF français Hong Kong » | salariés en Asie | tableau | 1 400 | N |
| Z05 | Golfe : indemnité de fin de service et épargne sans impôt local | « gratuity Dubaï épargne » | salariés au Moyen-Orient | exemple chiffré | 1 400 | N |
| Z06 | Afrique subsaharienne : épargner en franc CFA ou en euro | « franc CFA épargne expatrié » | résidents de la zone CFA | graphique de parité | 1 300 | N |

### F. Guides pays et fiches
- **10 guides Amérique latine nouveaux** (même gabarit que les guides existants, 2 500 à 3 500 mots, carte de la zone avec le pays signalé) : Mexique★, Brésil★, Colombie★ (réécriture de `al/colombie.md`), Chili, Argentine, Pérou, Uruguay, Panama, Costa Rica, Équateur. Matière : articles de blog du pays (visa, santé, fiscalité, banque) fusionnés.
- **≈ 25 fiches locales gardées** sous `/amerique-latine/<pays>/<slug>/` : celles qui décrivent un produit, un régime ou une règle propre au pays et dépassent 1 200 mots (candidates : `afore-mexique…`, `cetes-mexique…`, `udibonos-mexique…`, `fonds-inversion-mexique…`, `tesouro-direto…`, `cdb-lci-lca…`, `fii-fonds-immobiliers…`, `previdencia-privee…`, `afp-chili…`, `ahorro-previsional…`, `afp-perou…`, `comparatif-cdt…`, `titres-tes-uvr…`, `fonds-collectifs-colombie…`, `pension-volontaire-colombie…`, `fiscalite-francais-resident-{bresil,chili,mexique}`, `fiscalite-panama…`, `succession-{argentine,bresil,chili,mexique}…`, `uruguay-placements…`, `dollarisation-equateur…`). Le lot F tranche avec la règle ci-dessous et le note dans `migration.csv`.
- **Règle de tri des 292 articles** : (1) produit ou règle propre à un pays et substantiel → fiche ; (2) sujet générique → fusionné dans l'article A à E cité en « Base », puis 301 ; (3) démarches pays (visa, banque, santé) → fusionné dans le guide pays, puis 301 ; (4) hors champ patrimoine et protection (logement, permis, école, employée de maison, vie pratique, business local) → `contenu/archive/`, 301 vers le guide pays.
- **64 guides existants** : déplacement, nouvel en-tête, remplacement de `:::piliers`/`:::diagnostic`, ajout d'un lien vers les 5 hubs, correction « Capital Expat ». `s-installer-en-france` → archive, 301 vers E13.

**Total** : 2 parcours + 80 articles thématiques + 6 fiches Z + 10 guides = **98 contenus à produire**, dont **31 prioritaires** (★).

---

## 6. Découpage en lots

Modèles : **sonnet** pour le code et l'écriture, **opus** pour la relecture finale (conformité CGP, exactitude, ton) et la revue de code du pipeline. Chaque lot n'écrit que dans ses fichiers ; personne d'autre n'y touche.

### Vague 0 (séquentielle, un seul agent, courte)
| Lot | Contenu | Fichiers |
|---|---|---|
| 0 | Figer le schéma d'en-tête et les noms de blocs (ce document), créer `docs/refonte/migration.csv` complet (une ligne par fichier existant : source, nouvelle URL, décision, ID d'article cible) | `docs/refonte/migration.csv` |

### Vague 1 (parallèle, 3 agents)
| Lot | Contenu | Fichiers (exclusifs) |
|---|---|---|
| 1 Pipeline | `build.py` v2, `vercel.json` généré, contrôles, `plan-du-site`, `404`, README | `build.py`, `vercel.json`, `README.md` |
| 2 Design | `gabarits.py`, CSS, JS, carte des zones, 5 pictos, 3 maquettes de livrables, page de démonstration de tous les composants | `gabarits.py`, `assets/style.css`, `assets/site.js`, `assets/carte-zones.svg`, `assets/pictos/`, `assets/livrables/`, `contenu/pages/composants.md` (non indexée, supprimée avant livraison) |
| 3 Migration | `outils/migrer.py`, exécution : déplacement des 64 guides et des fiches gardées, archivage, mise à jour de `docs/redirections.csv` (chaînes aplaties) ; les sources des articles R restent en place dans `contenu/_sources/` jusqu'à leur refonte | `outils/`, `contenu/zones/**` (guides existants), `contenu/archive/`, `contenu/_sources/`, `docs/redirections.csv` |

Interface entre lots 1 et 2 : `gabarits.py` expose des fonctions pures (`page_article(doc, liens) -> str`, etc.) dont les signatures sont fixées par le lot 1 en début de vague, dans un commentaire en tête de `gabarits.py`. Fin de vague : `python3 build.py` passe sans erreur sur le contenu migré.

### Vague 2 (parallèle, 9 à 11 agents, 8 à 10 contenus chacun)
| Lot | Contenu | Fichiers (exclusifs) |
|---|---|---|
| 4 Pages | accueil, offre + P01, P02, à propos, contact, questions, légal (reprise), 5 hubs thèmes, index zones, 6 pages zones | `contenu/pages/`, `contenu/themes/*/index.md`, `contenu/zones/*/index.md` |
| 5a, 5b | Bloc A (A01 à A11 ; A12 à A21) | `contenu/themes/epargne-investissement/`, `assets/schemas/epargne-investissement/` |
| 6 | Bloc B | `contenu/themes/protection-prevoyance/`, `assets/schemas/protection-prevoyance/` |
| 7a, 7b | Bloc C (C01 à C08 ; C09 à C16) | `contenu/themes/assurances-rapatriement/`, `assets/schemas/assurances-rapatriement/` |
| 8 | Bloc D | `contenu/themes/transmission-succession/`, `assets/schemas/transmission-succession/` |
| 9 | Bloc E | `contenu/themes/fiscalite-residence/`, `assets/schemas/fiscalite-residence/` |
| 10a, 10b | Guides Amérique latine (5 + 5), tri final des fiches, bloc Z | `contenu/zones/amerique-latine/**`, fiches Z dans leur zone, `assets/schemas/zones/` |

Ordre interne : chaque lot commence par ses ★. Les liens vers des articles pas encore écrits utilisent l'URL prévue (section 5) ; le contrôle des liens se fait en vague 3. Dans les sous-lots a/b, les noms de fichiers sont préfixés par l'ID (évite toute collision). Chaque lot met à jour sa propre colonne `statut` dans une copie `docs/refonte/statut-<lot>.csv`, jamais dans un fichier partagé.

### Vague 3 (séquentielle)
| Lot | Contenu |
|---|---|
| 11 Relecture opus | Par bloc : conformité CGP, exactitude des règles citées, sources, ton, valeur concrète ; retours écrits dans `docs/refonte/relecture-<bloc>.md` |
| 12 Corrections (sonnet) | Application des retours, par bloc, mêmes fichiers que la vague 2 |
| 13 Intégration | build complet, liens, redirections, contrôle visuel mobile et bureau, suppression de `composants.md` et `contenu/_sources/`, commit sur `refonte-site` (pas de push) |

---

## 7. Critères d'acceptation

Bloquants (le build échoue sinon) :
- `python3 build.py` sort avec le code 0 ; aucun lien interne cassé ; aucune ancre `#…` vers un id absent.
- Chaque URL de l'ancien site (pages actuelles + `docs/redirections.csv`) aboutit en une seule redirection 301 à une page existante ; aucune boucle, aucune chaîne.
- Aucun tiret cadratin (U+2014) ni demi-cadratin employé comme tiret de phrase ; aucun tutoiement.
- Toutes les descriptions entre 140 et 160 caractères ; tous les `title` ≤ 60 caractères ; un seul h1 par page ; titres hiérarchisés sans saut.
- Articles de type `article`, `guide-pays`, `fiche` : ≥ 1 200 mots (hors en-tête), au moins un `:::figure` ou un tableau, une FAQ, une date `maj`.
- Chaque SVG inclus a `role="img"`, `<title>` et `<desc>` non vides ; chaque tableau a une légende ; chaque image matricielle a un `alt`.
- Liste noire absente du texte : « dans un monde en constante évolution », « n'hésitez pas », « il est important de noter », « en conclusion », « véritable », « incontournable », « sur-mesure », « clé en main », « optimiser votre fiscalité », « rendement garanti », « sans risque », « meilleur placement ».
- Les mentions « [à compléter] » restent présentes là où elles le sont aujourd'hui (aucune donnée cabinet inventée).

Vérifiés en vague 3 :
- Contraste AA de toutes les paires utilisées ; focus visible ; lien d'évitement ; repères `header/nav/main/footer` ; menus en `<details>` utilisables au clavier et sans JS ; cibles tactiles ≥ 44 px ; `prefers-reduced-motion` respecté.
- Responsive : aucune barre de défilement horizontale de 320 à 1 440 px ; tableaux défilants dans leur conteneur, première colonne visible.
- Performance : aucune police téléchargée ; CSS ≤ 25 Ko ; JS propre au site ≤ 3 Ko, chargé en `defer` ; Cal.com chargé seulement au clic ; poids d'une page article ≤ 150 Ko hors scripts tiers ; aucune image au-dessus de 150 Ko.
- Contenu : six zones présentes à égalité sur l'accueil, `/zones/` et dans le pied ; chaque hub thème pointe vers les 6 zones et chaque page zone vers les 5 thèmes ; chaque article lie au moins 3 autres contenus et son hub.
- Conformité : aucune promesse de rendement ni de résultat fiscal ; toute règle fiscale renvoie à l'examen de la situation ; chiffres réglementaires sourcés et datés ou marqués « à vérifier à la date de publication » ; avertissement réglementaire en pied de chaque page.
- Marque unique « Expat Capital » partout (logo, textes, `site.js`, métadonnées).
