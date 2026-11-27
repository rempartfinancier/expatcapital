# Capital Expat : patrimoine et protection des Français qui vivent à l'étranger

Site statique généré par `build.py` (Python 3, aucune dépendance). Il fusionne les deux sites précédents, expateuro (Europe) et expatlatam-fr (Amérique latine), en un seul site. Domaine visé : capitalexpat.com, pas encore validé : le site reste en `noindex` tant que vous ne l'avez pas validé.

## Promesse retenue

> Protéger, faire fructifier et transmettre le patrimoine des Français qui vivent à l'étranger.

Pourquoi celle-ci : elle nomme les deux sujets du cabinet (protéger, transmettre), le public (les Français installés hors de France) et reste vraie pour les deux zones sans citer de pays.

Alternatives écartées :

- « Un seul interlocuteur pour votre patrimoine et votre protection à l'étranger » : juste, mais elle insiste sur le mode de travail, pas sur le résultat pour le client.
- « Votre patrimoine et votre protection, où que vous viviez en Europe ou en Amérique latine » : elle nomme les zones, donc elle deviendrait fausse le jour où le cabinet ouvrira une troisième zone.

## Identité

- Nom : Capital Expat (logo « capital<em>expat</em> »).
- Ton : vouvoiement systématique, phrases sobres, aucune promesse de rendement ni de résultat fiscal.
- Cabinet : les données propres au cabinet (raison sociale, SIREN, ORIAS, adresse, médiateur, hébergeur, DPO, équipe, grille d'honoraires) restent entre crochets « [à compléter] ».
- Rendez-vous : Cal.com uniquement (compte `rempartfinancier`, lien `30min`, `CAL_SLUG` = `capitalexpat`). Téléphone du cabinet : +33 1 84 16 37 91.

## Architecture

```
/                           accueil commun (promesse, deux zones)
/accompagnement/            méthode, pour qui, avant et après le départ (partagée)
/tarifs/  /faq/  /a-propos/  /contact/
/mentions-legales/  /confidentialite/
/patrimoine/  /protection/  hubs partagés (liens vers les deux zones)
/europe/                    zone Europe
    /europe/patrimoine/     6 pages patrimoine
    /europe/protection/     6 pages protection
    /europe/guides/         59 guides par pays
/amerique-latine/           zone Amérique latine
    /amerique-latine/colombie/     guide Colombie
    /amerique-latine/assurances/   13 fiches assurance
    /amerique-latine/blog/         articles retenus
```

Les hubs n'ont pas de liste écrite à la main : chaque page déclare son `parent` dans l'en-tête, et le générateur affiche les cartes des enfants.

Pourquoi des sous-dossiers et non des sous-domaines : un seul domaine, une seule autorité de référence, une navigation commune, et une seule configuration Vercel.

## En-tête des fichiers Markdown

```yaml
---
title: Titre de la page (60 caractères au plus)
description: Description de 140 à 160 caractères.
url: /chemin/
section: page | hub | patrimoine | protection | guide | assurance | colombie | blog
ordre: 1
parent: /url-de-la-page-hub/   # facultatif
---
```

## Commandes

```bash
python3 build.py
```

Le build vérifie les en-têtes, régénère `site/` (pages, sitemap, robots.txt), signale les tirets cadratins, les tutoiements possibles, les descriptions hors 140 à 160 caractères, les titres trop longs, les redirections dont la cible n'existe pas et les liens internes cassés.

## Triage du blog Amérique latine (384 fichiers source)

Détail article par article : `docs/inventaire-blog-amerique-latine.csv`.

- Gardés : 292 articles, centrés sur le patrimoine, la protection, la fiscalité, l'assurance, la banque et l'épargne, la succession, la retraite, les visas et les démarches administratives liées au départ.
- Archivés, hors site : 92 articles, hors sujet pour un cabinet de patrimoine et de protection : guides de villes et de quartiers (28), vie quotidienne (11), pratique quotidienne (18), tourisme et mode de vie (13), mode de vie (11), recherche d'emploi (11). Les fichiers restent dans le dépôt source, intacts, et dans l'historique git.
- Doublons : aucun doublon exact. Les paires proches (visas ou fiscalité par pays, par exemple) sont des articles distincts par pays : elles sont gardées.
- Contrôles automatiques sur les 384 fichiers : aucun article sous 800 mots ; aucun tiret cadratin ; 4 occurrences de « tu / ton / ta » signalées par le contrôle, toutes faux positifs (« ton » au sens de tonalité, « TES » pour titres de dette, une adresse web).

Les en-têtes ne sont pas réécrits à la main pour les 384 fichiers : les titres trop longs sont raccourcis automatiquement par le générateur (`<title>` de 60 caractères au plus), les descriptions hors plage sont réécrites par lots.

## Redirections (non déployées)

`docs/redirections.csv` : 475 correspondances ancienne URL vers nouvelle URL, pour expateuro et expatlatam-fr. Les 92 articles archivés pointent vers le hub du blog Amérique latine. Le build vérifie que chaque cible existe. Ce fichier n'est lu par aucun déploiement : il sert à configurer les redirections au moment de la mise en ligne.

## Avant mise en ligne

1. Valider le nom de domaine capitalexpat.com et la marque « Capital Expat » (dépôt, disponibilité).
2. Compléter tous les champs « [à compléter] » : mentions légales, adresse, éditeur, médiateur, hébergeur, DPO, équipe, grille tarifaire.
3. Faire relire les mentions légales et la politique de confidentialité par un professionnel.
4. Vérifier les seuils et règles cités (visa, fiscalité, santé, successions) à la date de publication.
5. Passer `NOINDEX` à `False` et `SITE_URL` au domaine définitif, puis configurer les redirections de `docs/redirections.csv`.
6. Relancer `python3 build.py` et contrôler qu'aucun lien interne n'est cassé.

## Règles éditoriales

- Vouvoiement systématique dans tous les contenus publics.
- Aucun témoignage, chiffre de satisfaction, diplôme ou partenaire inventé.
- Aucune promesse de rendement ni de résultat fiscal garanti.
- Prise de rendez-vous uniquement via Cal.com.
