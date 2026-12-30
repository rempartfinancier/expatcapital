# Expat Capital : patrimoine et protection des Français qui vivent à l'étranger

Site statique généré par `build.py` (Python 3, aucune dépendance). Le contenu est en Markdown (`contenu/`), le HTML vient de `gabarits.py`, la sortie est `site/`, déployée telle quelle par Vercel. Spécification de la refonte : `docs/refonte/SPEC.md` (elle fait foi), décisions : `docs/refonte/DECISIONS.md`.

## Architecture de l'information

Le thème est l'axe principal, la zone l'axe secondaire. Un sujet = une URL ; le croisement thème x zone est fait par le générateur à partir des étiquettes `theme` et `zones`.

```
/                              accueil
/accompagnement/               offre globale (+ /avant-le-depart/, /deja-installe/)
/a-propos/ /contact/ /questions/ /mentions-legales/ /confidentialite/
/plan-du-site/ et /404.html    générés par le build

/epargne-investissement/       5 hubs thèmes (type hub-theme), articles en /<theme>/<slug>/
/protection-prevoyance/
/assurances-rapatriement/
/transmission-succession/
/fiscalite-residence/

/zones/                        index des six zones
/europe/  /amerique-latine/  /amerique-du-nord/  /afrique/  /asie-pacifique/  /moyen-orient/
    /<zone>/<pays>/            guides pays (type guide-pays)
    /<zone>/<pays>/<slug>/     fiches locales (type fiche)
```

Arborescence du contenu : `contenu/pages/`, `contenu/themes/<theme>/`, `contenu/zones/<zone>/`. Les dossiers `contenu/archive/` et `contenu/_sources/` sont ignorés par le build.

## En-tête des fichiers Markdown

```yaml
---
title: 60 caractères au plus
description: 140 à 160 caractères
url: /theme-ou-zone/slug/
type: page | hub-theme | zone | guide-pays | fiche | article | parcours
theme: epargne-investissement          # article, fiche ; plusieurs thèmes séparés par des virgules
zones: toutes | europe, afrique        # étiquettes de croisement
pays: mexique                          # guide-pays, fiche
ordre: 10
parent: /url/                          # facultatif ; sinon déduit (hub du thème, page zone, guide du pays, offre)
maj: 2026-12-04                        # obligatoire pour article, guide-pays, fiche, parcours
prioritaire: oui                       # facultatif : mise en avant sur l'accueil
---
```

Champs obligatoires selon le type : `title`, `description`, `url`, `type` partout ; `maj` (article, guide-pays, fiche, parcours) ; `theme` (article, fiche) ; `zones` (article, guide-pays, fiche, zone) ; `pays` (guide-pays, fiche). Une page `hub-theme` a l'URL `/<theme>/`, une page `zone` l'URL `/<zone>/` avec `zones: <zone>`. Clés propres à l'accueil : `hero`, `h1`, `surtitre`, `cta`, `cta2`. Toute autre clé est une erreur (l'ancienne clé `section` aussi).

Un `theme` inconnu fait échouer le build. Thèmes : `epargne-investissement`, `protection-prevoyance`, `assurances-rapatriement`, `transmission-succession`, `fiscalite-residence`. Zones : `europe`, `amerique-latine`, `amerique-du-nord`, `afrique`, `asie-pacifique`, `moyen-orient`.

## Blocs de mise en page

Lignes `:::nom [argument]` ... `:::`, sans imbrication.

| Bloc | Syntaxe | Rendu |
|---|---|---|
| `:::etapes` | sous-titres `###` | étapes numérotées |
| `:::faq` | sous-titres `###` = questions | questions repliables (dans un hub, la FAQ est posée par le gabarit du hub) |
| `:::frise` | sous-titres `###` = jalons | frise |
| `:::figure fichier.svg [large]` | lignes `Légende : ...` (obligatoire) et `Source : ...` | SVG inline dans un `figure`. Le fichier est cherché dans `assets/schemas/` (par son nom) ou donné en chemin sous `assets/`. Contrôles : `role="img"`, `<title>` et `<desc>` non vides, 25 Ko au plus, aucune image matricielle |
| `:::encadre type` | `retenir`, `attention`, `exemple`, `verifier`, `note` | encadré ; « exemple » ajoute la mention de chiffres fictifs |
| `:::zones` | six lignes `- Europe : texte`, une par zone | tableau « Ce qui change selon la zone », toujours dans l'ordre fixe ; les six zones sont obligatoires |
| `:::tableau [large]` | ligne `Légende : ...` puis un tableau Markdown | tableau avec `caption` |
| `:::rubrique Titre` | hub de thème seulement : lignes `- /url/` (ordre de lecture) et texte d'introduction | rubrique du hub ; sans rubrique, le build découpe les articles en 3 ou 4 parties |

Un tableau Markdown simple exige une ligne `Tableau : légende` juste avant. Un premier `:::encadre retenir` placé avant tout titre d'un article devient son résumé encadré. Le h1 est généré par le gabarit : le corps commence aux titres `##`. Supprimés : `:::piliers`, `:::diagnostic`, `:::ressources` (erreur si utilisés).

## Gabarits

`gabarits.py` produit tout le HTML ; son interface (fonctions `page_*`, fragments `bloc_*`, `tableau`) est décrite en tête du fichier. `build.py` ne fabrique aucun HTML de page. Il lui passe, pour chaque document, un dictionnaire enrichi : `corps_html`, `resume_html`, `sommaire`, `minutes`, `fil`, `lies` (3 articles liés : même thème, puis même pays, puis même zone), `theme` en chaîne, `pays` en libellé, `zones` (`["toutes"]` si les six). Les pages `/plan-du-site/` et `/404.html` sont construites avec des documents synthétiques.

## Commandes

```bash
python3 build.py                      # génère site/, vercel.json ; sortie non nulle si un contrôle échoue
python3 outils/tests/test_build.py    # 57 tests : un contenu valide passe, chaque défaut fait échouer le build
python3 outils/lister_urls_anciennes.py main   # régénère docs/refonte/urls-anciennes.txt (URL du site publié)
```

Un build en échec n'écrit rien : ni `site/` (versionné et déployé tel quel), ni `vercel.json`. Options de `build.py` (utilisées par les tests) : `--contenu`, `--site`, `--assets`, `--redirections`, `--vercel`, `--anciennes`, `--gabarits`.

## Redirections

`docs/redirections.csv` (colonnes `ancienne_url,nouvelle_url`) alimente le bloc `redirects` de `vercel.json`, régénéré à chaque build (statut 301, source avec barre finale comme dans les anciens sitemaps). Le build aplatit les chaînes (A vers B vers C devient A vers C et B vers C), refuse les boucles, les redirections vers soi-même, deux cibles différentes pour une même source, une source qui est encore une page vivante, et toute cible inexistante. Limite Vercel : 2 048 redirections dans `vercel.json`. Si `docs/refonte/urls-anciennes.txt` existe, chaque ancienne URL listée doit rester une page ou être redirigée.

## Contrôles bloquants (section 7 de la spec)

Liens internes, ancres et fichiers `/assets/` ; un h1 par page et titres sans saut dans `<main>` ; `title` de 60 caractères au plus ; `description` de 140 à 160 caractères ; aucun tiret cadratin ni demi-cadratin de phrase ; aucun tutoiement ; liste noire de formules ; marque « Expat Capital » (pas « Capital Expat ») ; articles, guides pays et fiches : 1 200 mots au moins, un tableau ou une figure, une FAQ, une date `maj` ; SVG avec `role="img"`, `<title>`, `<desc>` ; tableaux avec légende ; images avec `alt` ; mention « [à compléter] » conservée dans `/mentions-legales/` et `/accompagnement/` ; avertissement réglementaire (`class="avertissement"`) en pied ; six zones liées depuis chaque page ; chaque article lie son hub et au moins trois autres contenus ; chaque hub lie les six zones (`/<zone>/#<theme>`) ; chaque page zone expose les cinq thèmes en sections ancrées ; pages requises (accueil, `/zones/`, cinq hubs, six zones). Avertissements non bloquants : ids en double, CSS au-dessus de 25 Ko, image au-dessus de 150 Ko, article absent des rubriques d'un hub.

## Règles éditoriales

- Vouvoiement systématique, phrases sobres, sources officielles, règles et seuils « à vérifier à la date de publication ».
- Aucune promesse de rendement ni de résultat fiscal ; exemples chiffrés fictifs et signalés.
- Aucun témoignage, chiffre de satisfaction, diplôme ou partenaire inventé ; données du cabinet entre crochets « [à compléter] ».
- Prise de rendez-vous uniquement via Cal.com (compte `rempartfinancier`, slug `capitalexpat`), chargé au clic.

## Avant mise en ligne

1. Compléter tous les champs « [à compléter] » (mentions légales, adresse, éditeur, médiateur, hébergeur, DPO, équipe, tarifs).
2. Faire relire les mentions légales et la politique de confidentialité par un professionnel.
3. Vérifier les seuils et règles cités à la date de publication.
4. `python3 build.py` doit sortir avec le code 0 ; contrôler visuellement mobile et bureau.
5. La branche `refonte-site` reste locale : Vercel déploie `main`, la fusion est une décision à part.

## Images de partage (og:image, twitter:image)

Une image 1200×630 par page, dans `assets/og/`. Après l'ajout d'une page ou un changement de titre : `node outils/og/generer.mjs` (Node 22+, Google Chrome), puis committer `assets/og/`, `outils/og/manifeste.json` et `site/`. Sans cela la page reprend `assets/og/defaut.jpg`. Photos, choix par page et mentions de risque : `outils/og/regles.mjs` ; la page `/credits-photos/` est régénérée à partir de cette table. Un produit à capital exposé doit être ajouté à la liste `RISQUES`.
