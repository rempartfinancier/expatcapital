# Design V3 : plus vivant, toujours crédible

Objectif : des choses à cliquer et des illustrations qui aident à **trouver** ou à **comprendre**, jamais à retenir ou impressionner. Contraintes : contenu lisible sans JavaScript, aucun cookie ni stockage local, `prefers-reduced-motion` respecté, cibles de 44 px, focus visible, JS total sous 15 Ko non minifié. DECISIONS.md point 5 (« aucune photo ») est à mettre à jour (lot 0).

## 0. Charte (remplace papier écru et serif)

Variables à créer dans `style.css` : `--nuit #14163F`, `--royal #1F2470`, `--bleu #3338A0`, `--clair #F7F7F7`, `--blanc #FFFFFF`, `--jaune #FCC61D`, `--brun #3A2C02`, `--sable #C59560`, `--bord #E3E3E3`, `--bord-sombre #2E3486`. Titres en Archivo Black (un seul poids, pas d'italique : supprimer l'italique de `.hero h1 em` et des numéros de frise), texte en Inter. Polices auto-hébergées en WOFF2, `font-display: swap`, aucune requête Google Fonts.

Contrastes mesurés (WCAG 2.1, AA = 4,5:1 texte courant, 3:1 grand texte et éléments graphiques) :

| Texte / élément | Fond | Ratio | Usage |
|---|---|---|---|
| Bleu #3338A0 | clair / blanc | 8,85 / 9,48 | Texte courant : OK |
| Royal #1F2470 | clair / blanc | 12,7 / 13,6 | Titres, texte fort : OK |
| Clair #F7F7F7 | nuit / royal | 16,1 / 12,7 | Texte sur sombre : OK |
| Jaune | nuit / royal | 10,9 / 8,6 | Accent, liens sur sombre : OK |
| Brun #3A2C02 | jaune | 8,6 | Texte des boutons : OK |
| Sable | nuit / royal | 6,5 / 5,1 | Texte secondaire sur sombre : OK |
| **Sable** | **clair / blanc** | **2,5 / 2,7** | **Échec, même en graphique : décor seul** |
| **Jaune** | **clair / blanc** | **1,5 / 1,6** | **Échec : jamais texte, trait porteur de sens ni anneau de focus** |
| **Bleu #3338A0** | **nuit** | **1,8** | **Échec : interdit sur sombre** |
| Bordures #E3E3E3 / #2E3486 | leur fond | 1,2 à 1,6 | Décoratives seulement |

Conséquences : bouton jaune sur fond clair acceptable (le texte brun l'identifie), mais focus en `outline: 3px solid var(--royal)` sur clair et `var(--jaune)` sur sombre ; champs de formulaire et boutons radio bordés en `--bleu` (pas `--bord`) ; le sable ne porte jamais d'information sur fond clair.

## 1. Interactions (7)

| # | Interaction | Où | Verdict |
|---|---|---|---|
| I1 | Méga-menu Thèmes / Zones | `entete_site()` | Oui, faible coût |
| I2 | Carte des zones réactive | `carte-zones.svg`, `page_zones`, `page_accueil` | Oui |
| I3 | Sélecteur « Ma situation » | `page_accueil` | Oui, priorité 2 |
| I4 | Accordéons avec ancres | `bloc_faq` | Oui, quasi gratuit |
| I5 | Onglets « selon la zone » | `bloc_zones` seulement | Oui, limité |
| I6 | Frise du retour en France | `bloc_frise`, article retour, parcours | Oui |
| I7 | Liste de vérification avant départ | `p01-avant-le-depart` | Facultatif, en dernier |

**I1.** On garde `<details class="deroule">`, ouverture au clic (jamais au survol). Panneau sombre (`--nuit`, cartes `--royal`, texte `--clair`). Thèmes : cinq colonnes, picto 32 px, phrase `court`, trois liens. Zones : six vignettes (S10) et « Carte des zones ». Échap ferme et rend le focus au `summary` (ajout dans `site.js`). Pas de `role="menu"`. Sans JS : identique.

**I2.** Survol ou focus d'une zone : aplat `--jaune` sur le SVG (fond de carte sombre) et mise en évidence de la ligne de `.liste-zones`, et inversement via `data-zone`. Chaque lien SVG reçoit un `aria-label` (« Europe, 27 guides pays »). Sans JS : `:hover`/`:focus` CSS sur la zone seule.

**I3.** `<form>` avec deux `fieldset` de boutons radio : moment (départ / installé / retour), zone (facultatif). Le résultat, dans une région `aria-live="polite"`, liste trois liens tirés d'un JSON généré au build depuis `accueil.md`. Aucun texte calculé, aucun appel réseau, aucun événement GTM contenant les choix. Sans JS : les trois parcours actuels en liens, rendus côté serveur.

**I4.** FAQ déjà en `<details>`. Ajouts : `id` par question, ouverture si l'URL cible la question, bouton « Tout déplier » au-delà de 6 questions. Sans JS : identique hors ouverture par ancre.

**I5.** Motif ARIA Tabs complet (flèches, Début/Fin, `aria-selected`, panneaux `tabindex="0"`), onglet initial = zone de la page. **Non** pour les tableaux comparatifs des guides pays : toutes les colonnes doivent rester visibles ensemble. Sans JS : le tableau actuel.

**I6.** Chaque jalon (12 mois avant, 6 mois, 1 mois, arrivée, première déclaration) contient un `<details>` d'actions. Desktop : frise horizontale, un jalon ouvert à la fois. Mobile : verticale. Sans JS : `details` natifs.

**I7. Calculatrice ou quiz : non.** Un montant d'impôt, de capital décès ou de rapatriement serait lu comme un conseil, sans convention fiscale, régime matrimonial ni contrats : risque de conformité supérieur au gain. Un quiz qui « note » a le même défaut. À la place : 12 cases à cocher, compteur « 7 points vérifiés sur 12 », bouton Imprimer, aucun montant, aucun stockage.

## 2. Illustrations SVG

Règles : schémas en `viewBox` de largeur 720 ; couleurs en `var(--nom, #hex)` ; trait 2 px `--royal` sur clair, `--clair` sur sombre ; aplats `--blanc`, `--clair` ou `--royal` ; un seul accent `--jaune` par pièce, uniquement en aplat ou sur fond sombre ; `--sable` en décor secondaire. Pas de dégradé, d'ombre ni de personnage. Texte SVG en Inter, 14 px minimum, en `--royal` ou `--bleu` sur clair. `role="img"` + `title` + `desc` pour les schémas, `aria-hidden="true"` sinon. Les ~50 schémas de `assets/schemas/`, les 5 pictos, les 3 livrables et `carte-zones.svg` utilisent les anciennes variables (`--crayon`, `--ciel`…) : à recolorer (lot A0). Dossier des nouvelles pièces : `assets/illustrations/`.

**Explicatifs (prioritaires)**

| # | Sujet | Où | Forme | viewBox |
|---|---|---|---|---|
| S1–S5 | Le thème en un coup d'œil | `page_hub`, un par thème | 4 à 6 boîtes reliées, numéros sur pastille jaune | 720×220 |
| S6 | Trois moments : départ, installé, retour | Accueil (I3), parcours | Trois étapes sur ligne pointillée | 720×180 |
| S7 | Frise du retour | I6 (secours sans JS, impression) | Ligne, 5 jalons, premier jaune | 720×240 |
| S8 | Circuit de l'argent : vous, conseiller, assureur ou banque | `a-propos`, `accompagnement` | Trois blocs, mention « le conseiller ne détient jamais les fonds » | 720×260 |
| S9 | L'appel de 30 minutes en trois temps | `contact` | Trois cartouches | 720×160 |

**Signalétique**

| # | Sujet | Où | viewBox | Règle |
|---|---|---|---|---|
| S10 | Vignettes des six zones | I1, `liste-zones` | 120×80 | Extraites de la carte, jamais redessinées |
| S11 | Icônes valise, maison, retour | I3, parcours | 48×48 | Toujours avec libellé |
| S12 | Icônes des encadrés (retenir, attention, exemple, vérifier) | `bloc_encadre` | 24×24 | Une par genre |

**Ambiance (à limiter)**

| # | Sujet | Où | viewBox | Règle |
|---|---|---|---|---|
| S13 | Planisphère pointillé et carnet, au trait clair sur nuit | Hero de l'accueil | 560×360 | Seule ambiance au-dessus de la ligne de flottaison |
| S14 | Boussole au trait | 404 | 320×240 | 404 uniquement |

Toute nouvelle pièce d'ambiance doit en remplacer une.

## 3. Placement photo et SVG

- **Photo** : lieu ou situation, sur les hubs, les zones et trois articles seulement, une par page, sous l'en-tête. Ratio 16:7 dès 700 px, 4:3 en dessous. Légende : « Photo : Auteur, Unsplash » ; le sens passe par l'`alt`. Jamais dans les cartes ni le menu.
- **SVG** : tout ce qui explique et la signalétique. Un schéma a toujours une légende `bloc_figure` (ce qu'il faut lire, plus la source si chiffre).
- **Jamais photo et SVG ensemble au-dessus de la ligne de flottaison** (1280×800 et 390×844), pictos de 64 px exceptés. Donc : S1–S5 après l'intro du hub ; carte `petite` des zones sous la photo ; S13 autorisé car l'accueil n'a pas de photo.
- Photo sur fond sombre : filet `--bord-sombre`, pas de surimpression de texte.

## 4. Ce qu'on ne fait pas

- Animations décoratives, apparitions au défilement, parallaxe.
- Confettis, badges, scores, progression « gamifiée ».
- Compteurs animés et chiffres de rendement.
- Vidéo en fond ou en lecture automatique, carrousels.
- Pop-up de capture d'e-mail, minuteur, « places limitées ».
- Simulateurs produisant un montant.
- Jaune en texte sur fond clair, menus au survol.

## 5. Lots

Le lot 0 crée des fichiers par composant pour éviter les conflits sur `gabarits.py`, `style.css` et `site.js`.

| Lot | Contenu | Fichiers possédés | Après | Critère de fin |
|---|---|---|---|---|
| 0. Socle et charte | Variables, polices, recoloration des composants existants ; `build.py` concatène `css/*.css` et `js/*.js` ; `gabarits.py` importe `composants/*.py` ; DECISIONS.md | `style.css`, `build.py`, `gabarits.py` (imports), `assets/fonts/` | — | Build vert, contrastes du tableau §0 vérifiés sur chaque gabarit |
| A0. Recoloration SVG | Schémas, pictos, livrables, carte | `assets/schemas/`, `pictos/`, `livrables/`, `carte-zones.svg` | 0 | Plus aucune ancienne variable (`grep`) |
| A. Illustrations | S1–S14 | `assets/illustrations/` | charte figée | SVG valides, < 8 Ko, variables, `title`/`desc` relus |
| B. Méga-menu | I1 | `composants/menu.py`, `css/menu.css`, `js/menu.js` | 0, S10 | Parcours clavier complet, Échap rend le focus |
| C. Carte | I2 | `css/carte.css`, `js/carte.js` | A0 | Survol et focus synchronisés, six `aria-label` |
| D. Accordéons | I4 | `composants/faq.py`, `js/faq.js` | 0 | Ouverture par ancre, bouton annoncé |
| E. Sélecteur | I3 | `composants/situation.py`, `css/situation.css`, `js/situation.js`, `accueil.md` | 0, S6, S11 | Repli sans JS, aucun appel réseau, `aria-live` OK |
| F. Frise | I6 | `composants/frise.py`, `css/frise.css`, `js/frise.js` | 0, S7 | Mobile, desktop et impression lisibles |
| G. Onglets | I5 | `composants/onglets.py`, `css/onglets.css`, `js/onglets.js` | 0 | Testé clavier et VoiceOver |
| H. Placement | Intégration des illustrations | appels dans `page_*` | A à G | Captures 1280×800 et 390×844 conformes au §3 |
| I. Liste | I7 | `composants/checklist.py`, `js/checklist.js` | H | Validée par le conseiller |

Ordre : 0 → A0, A, B, D en parallèle → C, E, F, G en parallèle → H → I. Recette : axe sans erreur, navigation JS désactivé, budget JS tenu, relecture des textes visibles par le conseiller.
