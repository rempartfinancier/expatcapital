#!/usr/bin/env python3
"""Générateur du site Expat Capital, version 2 : Markdown (contenu/) vers HTML statique (site/).

Aucune dépendance externe. Usage : python3 build.py
Options (pour les tests) : --contenu, --site, --assets, --redirections, --vercel, --anciennes, --gabarits.

Le moteur (ce fichier) lit le contenu, valide les en-têtes, convertit le Markdown et ses blocs, construit
la taxonomie (5 thèmes, 6 zones, articles liés), génère `vercel.json` (redirections) puis applique les
contrôles de la section 7 de docs/refonte/SPEC.md. Tout le HTML des pages vient de `gabarits.py`
(contrat décrit en tête de ce fichier-là).

Si un contrôle échoue, le build sort avec le code 1 et n'écrit RIEN : ni `site/`, ni `vercel.json`
(site/ est versionné et déployé tel quel, un build raté ne doit jamais l'écraser).

En-tête des fichiers (section 4.1 de la spec) :
  title, description, url, type, theme, zones, pays, ordre, parent, maj, prioritaire
  (accueil : hero, h1, surtitre, cta, cta2 en plus)

Blocs reconnus dans le Markdown (lignes `:::nom [argument]` ... `:::`) :
  :::etapes                  sous-titres ### = étapes numérotées
  :::faq                     sous-titres ### = questions repliables
  :::frise                   sous-titres ### = jalons d'une frise
  :::figure fichier.svg      SVG inline ; lignes `Légende : ...` et `Source : ...` (option : large)
  :::encadre type            retenir | attention | exemple | verifier
  :::zones                   six lignes `- Europe : ...`, une par zone
  :::tableau                 ligne `Légende : ...` puis un tableau Markdown (option : large)
  :::rubrique Titre          hub de thème seulement : rubrique de lecture, lignes `- /url/` + introduction facultative
Un premier `:::encadre retenir` placé avant tout titre d'un article devient son résumé encadré (« En bref »).
Tableau Markdown simple : une ligne `Tableau : légende` juste avant le tableau.
Supprimés : :::piliers, :::diagnostic, :::ressources.
"""
import argparse
import csv
import datetime
import html
import importlib.util
import json
import os
import re
import shutil
import sys
import unicodedata

ROOT = os.path.dirname(os.path.abspath(__file__))

SITE_URL = "https://expatcapital.fr"
NOINDEX = False
NOM = "Expat Capital"
CAL_COMPTE = "rempartfinancier"
CAL_SLUG = "capitalexpat"
TEL = "+33 1 84 16 37 91"
ANNEE = datetime.date.today().year
VERSION = datetime.datetime.now().strftime("%Y%m%d%H%M%S")  # évite le cache des feuilles et scripts

TITRE_MAX = 60
DESC_MIN, DESC_MAX = 140, 160
MOTS_MIN = 1200
SVG_MAX_OCTETS = 25 * 1024
CSS_MAX_OCTETS = 25 * 1024
IMAGE_MAX_OCTETS = 150 * 1024
VERCEL_MAX_REDIRECTIONS = 2048

THEMES = [
    {"slug": "epargne-investissement", "titre": "Épargne, investissement et retraite", "court": "Épargne et investissement"},
    {"slug": "protection-prevoyance", "titre": "Protection et prévoyance", "court": "Protection et prévoyance"},
    {"slug": "assurances-rapatriement", "titre": "Assurances de personnes et rapatriement", "court": "Assurances et rapatriement"},
    {"slug": "transmission-succession", "titre": "Transmission et succession", "court": "Transmission et succession"},
    {"slug": "fiscalite-residence", "titre": "Fiscalité et résidence", "court": "Fiscalité et résidence"},
]
ZONES = [
    {"slug": "europe", "nom": "Europe"},
    {"slug": "amerique-latine", "nom": "Amérique latine"},
    {"slug": "amerique-du-nord", "nom": "Amérique du Nord"},
    {"slug": "afrique", "nom": "Afrique"},
    {"slug": "asie-pacifique", "nom": "Asie-Pacifique"},
    {"slug": "moyen-orient", "nom": "Moyen-Orient"},
]
for _t in THEMES:
    _t["url"] = f"/{_t['slug']}/"
for _z in ZONES:
    _z["url"] = f"/{_z['slug']}/"
THEME_SLUGS = [t["slug"] for t in THEMES]
ZONE_SLUGS = [z["slug"] for z in ZONES]

TYPES = ("page", "hub-theme", "zone", "guide-pays", "fiche", "article", "parcours")
TYPES_LONGS = ("article", "guide-pays", "fiche")           # >= 1200 mots, figure ou tableau, FAQ, maj
TYPES_AVEC_MAJ = ("article", "guide-pays", "fiche", "parcours")
TYPES_LISTES = ("article", "fiche", "guide-pays", "parcours")  # entrent dans les listes et les liens croisés
CLES_ENTETE = {"title", "description", "url", "type", "theme", "zones", "pays", "ordre", "parent", "maj",
               "prioritaire", "hero", "h1", "surtitre", "cta", "cta2", "noindex"}
URLS_RESERVEES = {"/plan-du-site/"}
PAGES_REQUISES = ["/", "/zones/"] + [t["url"] for t in THEMES] + [z["url"] for z in ZONES]

ENCADRES = {"retenir": "À retenir", "attention": "Attention", "exemple": "Exemple chiffré", "verifier": "À vérifier", "note": "En marge"}
BLOCS_SUPPRIMES = {"piliers", "diagnostic", "ressources"}

LISTE_NOIRE = [
    "dans un monde en constante évolution", "n'hésitez pas", "il est important de noter", "en conclusion",
    "véritable", "véritables", "incontournable", "incontournables", "sur-mesure", "sur mesure", "clé en main",
    "optimiser votre fiscalité", "rendement garanti", "sans risque", "meilleur placement",
]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]

FONCTIONS_GABARITS = ["gabarit", "page_accueil", "page_hub", "page_zones", "page_zone", "page_article", "page_simple",
                      "page_contact", "page_plan", "page_404", "tableau", "bloc_figure", "bloc_encadre", "bloc_frise",
                      "bloc_etapes", "bloc_faq", "bloc_zones", "frise_retour"]

ETAT = {"fichier": "", "ids": set(), "rapport": None, "type": "", "faq_hub": "", "rubriques": [], "gab": None}


# ---------------------------------------------------------------- rapport d'erreurs

class Rapport:
    """Collecte les erreurs bloquantes et les avertissements, par catégorie."""

    def __init__(self):
        self.erreurs = {}
        self.avertissements = {}

    def erreur(self, cat, msg):
        self.erreurs.setdefault(cat, []).append(msg)

    def alerte(self, cat, msg):
        self.avertissements.setdefault(cat, []).append(msg)

    def total(self):
        return sum(len(v) for v in self.erreurs.values())

    def afficher(self, limite=25):
        for titre, groupe in (("ERREUR", self.erreurs), ("Avertissement", self.avertissements)):
            for cat in sorted(groupe):
                lignes = groupe[cat]
                print(f"{titre} [{cat}] : {len(lignes)}")
                for ligne in lignes[:limite]:
                    print("  -", ligne)
                if len(lignes) > limite:
                    print(f"  ... et {len(lignes) - limite} autres")


def erreur(msg, cat="contenu"):
    ETAT["rapport"].erreur(cat, f"{ETAT['fichier']} : {msg}" if ETAT["fichier"] else msg)


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- Markdown

def front(texte):
    """Sépare le bloc d'en-tête (clé: valeur) du corps Markdown."""
    meta = {}
    if not texte.startswith("---\n"):
        return None, texte
    tete, sep, corps = texte[4:].partition("\n---\n")
    if not sep:
        return None, texte
    for ligne in tete.splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        if ":" in ligne:
            cle, _, val = ligne.partition(":")
            cle, val = cle.strip(), val.strip()
            if cle not in ("title", "description", "h1", "surtitre"):
                val = re.sub(r"\s+#(\s.*)?$", "", val)
            meta[cle] = val
    return meta, corps


def slug(texte):
    texte = re.sub(r"<[^>]+>", "", texte).lower()
    texte = re.sub(r"[^\w\s-]", "", texte)
    return re.sub(r"[\s_-]+", "-", texte).strip("-")


def sans_accents(texte):
    return "".join(c for c in unicodedata.normalize("NFD", texte) if unicodedata.category(c) != "Mn")


def cle_zone(texte):
    return re.sub(r"[^a-z]", "", sans_accents(texte).lower())


def inline(texte):
    """Échappe puis applique images, liens, gras et italique."""
    texte = html.escape(texte, quote=False)

    def image(m):
        alt, src = m.group(1), m.group(2)
        if not alt.strip():
            erreur("image sans texte alternatif", "accessibilité")
        return f'<img src="{src}" alt="{html.escape(alt, quote=True)}" loading="lazy">'

    def lien(m):
        libelle, href = m.group(1), m.group(2)
        ext = ' target="_blank" rel="noopener nofollow"' if href.startswith("http") else ""
        return f'<a href="{href}"{ext}>{libelle}</a>'

    texte = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", image, texte)
    texte = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lien, texte)
    texte = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texte)
    texte = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?![\w*])", r"<em>\1</em>", texte)
    return texte


def id_unique(texte):
    base = slug(texte) or "section"
    candidat, n = base, 2
    while candidat in ETAT["ids"]:
        candidat = f"{base}-{n}"
        n += 1
    ETAT["ids"].add(candidat)
    return candidat


def cellules(ligne):
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def rendre_tableau(entetes, lignes, legende, large=False):
    if not legende:
        erreur("tableau sans légende (ligne « Tableau : légende » juste avant)", "accessibilité")
        legende = ""
    for r in lignes:
        if len(r) != len(entetes):
            erreur(f"ligne de tableau à {len(r)} cellules au lieu de {len(entetes)}", "contenu")
            break
    lignes = [(r + [""] * len(entetes))[:len(entetes)] for r in lignes]
    out = ETAT["gab"].tableau([inline(c) for c in entetes], [[inline(c) for c in r] for r in lignes], inline(legende))
    return out.replace('class="table-wrap"', 'class="table-wrap large"', 1) if large else out


def markdown(corps, legende=None, large_tableau=False):
    """Convertit le sous-ensemble Markdown autorisé en HTML (titres avec ancre, listes, tableaux, citations)."""
    sortie = []
    lignes = corps.splitlines()
    i = 0
    paragraphe = []
    en_attente = [legende]

    def vider():
        if paragraphe:
            sortie.append("<p>" + inline(" ".join(paragraphe)) + "</p>")
            paragraphe.clear()

    def legende_orpheline():
        if en_attente[0] is not None:
            erreur(f"légende de tableau sans tableau : « {en_attente[0]} »", "contenu")
            en_attente[0] = None

    while i < len(lignes):
        ligne = lignes[i].rstrip()
        if not ligne.strip():
            vider()
            i += 1
            continue
        m_leg = re.match(r"^Tableau\s*:\s*(.+)$", ligne.strip())
        est_tableau = ligne.startswith("|") and i + 1 < len(lignes) and re.match(r"^\|[\s:|-]+\|?$", lignes[i + 1].strip())
        if m_leg and not paragraphe:
            legende_orpheline()
            en_attente[0] = m_leg.group(1).strip()
            i += 1
            continue
        if not est_tableau and en_attente[0] is not None and legende is None:
            legende_orpheline()
        if ligne.startswith("#### "):
            erreur("niveau de titre #### non géré", "contenu")
        if ligne.startswith("### "):
            vider()
            sortie.append("<h3>" + inline(ligne[4:]) + "</h3>")
        elif ligne.startswith("## "):
            vider()
            texte = ligne[3:]
            sortie.append(f'<h2 id="{id_unique(texte)}">' + inline(texte) + "</h2>")
        elif ligne.startswith("# "):
            erreur("titre de niveau 1 dans le corps : le h1 est généré par le gabarit, utilisez ##", "structure")
        elif ligne.startswith("- "):
            vider()
            items = []
            while i < len(lignes) and lignes[i].startswith("- "):
                items.append("<li>" + inline(lignes[i][2:].strip()) + "</li>")
                i += 1
            sortie.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif re.match(r"^\d+\. ", ligne):
            vider()
            items = []
            while i < len(lignes) and re.match(r"^\d+\. ", lignes[i]):
                items.append("<li>" + inline(re.sub(r"^\d+\. ", "", lignes[i]).strip()) + "</li>")
                i += 1
            sortie.append("<ol>" + "".join(items) + "</ol>")
            continue
        elif ligne.startswith("> "):
            vider()
            citation = []
            while i < len(lignes) and lignes[i].startswith("> "):
                citation.append(lignes[i][2:].strip())
                i += 1
            sortie.append("<blockquote><p>" + inline(" ".join(citation)) + "</p></blockquote>")
            continue
        elif est_tableau:
            vider()
            entetes = cellules(ligne)
            i += 2
            lignes_tab = []
            while i < len(lignes) and lignes[i].strip().startswith("|"):
                lignes_tab.append(cellules(lignes[i]))
                i += 1
            sortie.append(rendre_tableau(entetes, lignes_tab, en_attente[0], large_tableau))
            en_attente[0] = None
            continue
        else:
            paragraphe.append(ligne.strip())
        i += 1
    vider()
    legende_orpheline()
    return "\n".join(sortie)


# ---------------------------------------------------------------- blocs de mise en page

def decouper_h3(lignes):
    """Découpe des lignes en items : chaque ### ouvre un item (titre, corps)."""
    items = []
    for ligne in lignes:
        if ligne.startswith("### "):
            items.append({"titre": ligne[4:].strip(), "corps": []})
        elif items:
            items[-1]["corps"].append(ligne)
        elif ligne.strip():
            erreur("texte avant le premier sous-titre ### dans un bloc", "contenu")
    return items


def items_h3(lignes):
    return [(inline(it["titre"]), markdown("\n".join(it["corps"]))) for it in decouper_h3(lignes)]


def bloc_etapes(lignes, arg):
    items = items_h3(lignes)
    if not items:
        erreur("bloc :::etapes sans étape ###", "contenu")
    return ETAT["gab"].bloc_etapes(items)


def bloc_frise(lignes, arg):
    items = items_h3(lignes)
    if not items:
        erreur("bloc :::frise sans jalon ###", "contenu")
    if ETAT["fichier"].endswith("retour-en-france-fiscal-patrimonial.md"):
        return ETAT["gab"].frise_retour()
    return ETAT["gab"].bloc_frise(items)


def bloc_faq(lignes, arg):
    items = items_h3(lignes)
    if not items:
        erreur("bloc :::faq sans question ###", "contenu")
    out = ETAT["gab"].bloc_faq(items)
    if ETAT["type"] == "hub-theme":  # le gabarit de hub place la FAQ du thème lui-même
        ETAT["faq_hub"] = out
        return ""
    return out


def bloc_encadre(lignes, arg):
    type_ = (arg or "").strip()
    if type_ not in ENCADRES:
        erreur(f"bloc :::encadre : type « {type_} » inconnu (valides : {', '.join(ENCADRES)})", "contenu")
        type_ = "retenir"
    corps = markdown("\n".join(lignes))
    if type_ == "exemple":
        corps += '<p class="encadre-note">Chiffres fictifs, donnés à titre d\'illustration.</p>'
    return ETAT["gab"].bloc_encadre(type_, corps)


def bloc_rubrique(lignes, arg):
    """Hub de thème : `:::rubrique Titre`, lignes `- /url/` (ordre de lecture) et texte d'introduction facultatif."""
    if ETAT["type"] != "hub-theme":
        erreur(":::rubrique n'est admis que dans une page de type hub-theme", "contenu")
        return ""
    urls = [m.group(1) for m in (re.match(r"^-\s+(/\S*/)\s*$", l.strip()) for l in lignes) if m]
    intro = "\n".join(l for l in lignes if not re.match(r"^-\s+/\S*/\s*$", l.strip()))
    if not (arg or "").strip():
        erreur(":::rubrique sans titre", "contenu")
    ETAT["rubriques"].append({"titre": (arg or "").strip(), "intro": markdown(intro) if intro.strip() else "", "urls": urls})
    return ""


def trouver_svg(nom):
    """Résout `:::figure nom` : chemin sous assets/ ou nom de fichier cherché dans assets/schemas/."""
    assets = ETAT["cfg"].assets
    if nom.startswith("/assets/"):
        chemin = os.path.join(assets, nom[len("/assets/"):])
        return chemin if os.path.isfile(chemin) else None
    if "/" in nom:
        chemin = os.path.join(assets, nom)
        return chemin if os.path.isfile(chemin) else None
    trouves = []
    for racine, _, fichiers in os.walk(os.path.join(assets, "schemas")):
        if nom in fichiers:
            trouves.append(os.path.join(racine, nom))
    if len(trouves) > 1:
        erreur(f"figure « {nom} » ambiguë (présente dans plusieurs dossiers de assets/schemas/)", "figure")
        return None
    return trouves[0] if trouves else None


def verifier_svg(svg, nom):
    """Contrôles d'un SVG inclus : role="img", title et desc non vides, taille, aucune image matricielle."""
    debut = re.search(r"<svg\b[^>]*>", svg)
    if not debut:
        erreur(f"{nom} : balise <svg> absente", "figure")
        return
    if not re.search(r'role\s*=\s*"img"', debut.group(0)):
        erreur(f'{nom} : role="img" manquant sur le <svg>', "figure")
    for balise in ("title", "desc"):
        m = re.search(rf"<{balise}\b[^>]*>(.*?)</{balise}>", svg, re.DOTALL)
        if not m or not m.group(1).strip():
            erreur(f"{nom} : <{balise}> absent ou vide", "figure")
    if len(svg.encode("utf-8")) > SVG_MAX_OCTETS:
        erreur(f"{nom} : plus de 25 Ko", "figure")
    if re.search(r"<image\b|data:image/(png|jpe?g|gif|webp)", svg, re.IGNORECASE):
        erreur(f"{nom} : image matricielle embarquée", "figure")
    if re.search(r"<script\b", svg, re.IGNORECASE):
        erreur(f"{nom} : <script> interdit dans un SVG", "figure")


def bloc_figure(lignes, arg):
    parts = (arg or "").split()
    if not parts:
        erreur("bloc :::figure sans nom de fichier SVG", "figure")
        return ""
    nom, options = parts[0], parts[1:]
    legende, source = "", ""
    for ligne in lignes:
        s = ligne.strip()
        if not s:
            continue
        m = re.match(r"^(Légende|Source)\s*:\s*(.+)$", s)
        if not m:
            erreur(f"bloc :::figure : ligne inattendue « {s[:40]} » (attendu : Légende : ... / Source : ...)", "figure")
        elif m.group(1) == "Légende":
            legende = m.group(2).strip()
        else:
            source = m.group(2).strip()
    if not legende:
        erreur(f"figure {nom} : ligne « Légende : ... » manquante", "figure")
    chemin = trouver_svg(nom)
    if not chemin:
        erreur(f"figure {nom} : fichier SVG introuvable sous assets/", "figure")
        return ""
    svg = lire(chemin)
    svg = re.sub(r"<\?xml[^>]*\?>|<!DOCTYPE[^>]*>|<!--.*?-->", "", svg, flags=re.DOTALL).strip()
    verifier_svg(svg, nom)
    ETAT["svg_textes"].append((ETAT["fichier"], nom, svg))
    source_txt = re.sub(r"[*_]|\[([^\]]+)\]\([^)]*\)", lambda m: m.group(1) or "", source)
    return ETAT["gab"].bloc_figure(svg, inline(legende), source_txt, "large" in options)


def bloc_zones(lignes, arg):
    """Tableau « Ce qui change selon la zone » : six lignes fixes, toujours dans l'ordre canonique."""
    par_cle = {cle_zone(z["nom"]): z for z in ZONES}
    par_cle.update({cle_zone(z["slug"]): z for z in ZONES})
    textes = {}
    for ligne in lignes:
        s = ligne.strip()
        if not s:
            continue
        m = re.match(r"^- (.+?)\s+:\s+(.+)$", s)
        if not m:
            erreur(f"bloc :::zones : ligne invalide « {s[:40]} » (attendu : - Europe : texte)", "zones")
            continue
        z = par_cle.get(cle_zone(m.group(1)))
        if not z:
            erreur(f"bloc :::zones : zone inconnue « {m.group(1)} »", "zones")
        elif z["slug"] in textes:
            erreur(f"bloc :::zones : zone en double « {m.group(1)} »", "zones")
        else:
            textes[z["slug"]] = m.group(2).strip()
    manque = [z["nom"] for z in ZONES if z["slug"] not in textes]
    if manque:
        erreur(f"bloc :::zones : zones manquantes ({', '.join(manque)}) ; les six sont obligatoires", "zones")
    zp = ETAT.get("zones") or []
    initial = next((i for i, z in enumerate(ZONES) if len(zp) == 1 and z["slug"] == zp[0]), 0)
    return ETAT["gab"].bloc_zones([(z["slug"], inline(textes.get(z["slug"], ""))) for z in ZONES], initial)


def bloc_tableau(lignes, arg):
    legende = None
    reste = []
    for ligne in lignes:
        m = re.match(r"^(Légende|Tableau)\s*:\s*(.+)$", ligne.strip())
        if m and legende is None and not reste:
            legende = m.group(2).strip()
        else:
            reste.append(ligne)
    if legende is None:
        erreur("bloc :::tableau sans ligne « Légende : ... »", "accessibilité")
    return markdown("\n".join(reste), legende=legende or "", large_tableau="large" in (arg or "").split())


BLOCS = {"etapes": bloc_etapes, "faq": bloc_faq, "frise": bloc_frise, "encadre": bloc_encadre,
         "figure": bloc_figure, "zones": bloc_zones, "tableau": bloc_tableau, "rubrique": bloc_rubrique}


def markdown_avec_blocs(corps):
    """Découpe le corps en segments Markdown et blocs `:::nom [argument] ... :::`."""
    sortie, tampon, bloc, arg, lignes_bloc = [], [], None, None, []
    for ligne in corps.splitlines():
        s = ligne.strip()
        if bloc is None:
            m = re.match(r"^:::([a-z]+)(?:\s+(.+))?$", s)
            if m:
                nom = m.group(1)
                if nom in BLOCS_SUPPRIMES:
                    erreur(f"bloc :::{nom} supprimé en v2 (voir README)", "contenu")
                    bloc, arg, lignes_bloc = "_ignore", None, []
                elif nom not in BLOCS:
                    erreur(f"bloc :::{nom} inconnu", "contenu")
                    bloc, arg, lignes_bloc = "_ignore", None, []
                else:
                    if tampon:
                        sortie.append(markdown("\n".join(tampon)))
                        tampon = []
                    bloc, arg, lignes_bloc = nom, m.group(2), []
            elif s == ":::":
                erreur("ligne ::: sans bloc ouvert", "contenu")
            else:
                tampon.append(ligne)
        elif s == ":::":
            if bloc != "_ignore":
                sortie.append(BLOCS[bloc](lignes_bloc, arg))
            bloc = None
        else:
            if re.match(r"^:::[a-z]+", s):
                erreur(f"bloc :::{bloc} jamais refermé (ou bloc imbriqué) avant « {s[:30]} »", "contenu")
            lignes_bloc.append(ligne)
    if bloc is not None:
        erreur(f"bloc :::{bloc} jamais refermé", "contenu")
    if tampon:
        sortie.append(markdown("\n".join(tampon)))
    return "\n".join(sortie)


# ---------------------------------------------------------------- chargement et validation des en-têtes

def liste(valeur):
    return [v.strip() for v in (valeur or "").split(",") if v.strip()]


def date_fr(iso):
    a, m, j = iso.split("-")
    return f"{int(j)} {MOIS[int(m) - 1]} {a}" if int(j) > 1 else f"1er {MOIS[int(m) - 1]} {a}"


def charger(cfg, rapport):
    """Charge les documents (hors contenu/archive/ et contenu/_sources/) et valide leur en-tête."""
    docs = []
    for racine, dossiers, fichiers in os.walk(cfg.contenu):
        dossiers[:] = sorted(d for d in dossiers if d not in ("archive", "_sources"))
        for nom in sorted(fichiers):
            if not nom.endswith(".md"):
                continue
            chemin = os.path.join(racine, nom)
            rel = os.path.relpath(chemin, cfg.contenu)
            meta, corps = front(lire(chemin))

            def err(msg):
                rapport.erreur("en-tête", f"{rel} : {msg}")

            if meta is None:
                err("en-tête absent ou non fermé par ---")
                continue
            n_err = len(rapport.erreurs.get("en-tête", []))
            if "section" in meta:
                err("clé « section » de l'ancien schéma ; utilisez « type » (voir README)")
            inconnues = sorted(set(meta) - CLES_ENTETE - {"section"})
            if inconnues:
                err(f"clés inconnues : {', '.join(inconnues)}")
            type_ = meta.get("type", "")
            requis = ["title", "description", "url", "type"]
            if type_ in TYPES_AVEC_MAJ:
                requis.append("maj")
            if type_ in ("article", "fiche"):
                requis.append("theme")
            if type_ in ("article", "fiche", "guide-pays", "zone"):
                requis.append("zones")
            if type_ in ("guide-pays", "fiche"):
                requis.append("pays")
            manque = [c for c in requis if not meta.get(c)]
            if manque:
                err(f"champs manquants : {', '.join(manque)}")
            if type_ and type_ not in TYPES:
                err(f"type inconnu « {type_} » (valides : {', '.join(TYPES)})")
            url = meta.get("url", "")
            if url and (not url.startswith("/") or not url.endswith("/")):
                err("url doit commencer et finir par « / »")
            if meta.get("parent") and (not meta["parent"].startswith("/") or not meta["parent"].endswith("/")):
                err("parent doit commencer et finir par « / »")
            if meta.get("title") and len(meta["title"]) > TITRE_MAX:
                err(f"title de {len(meta['title'])} caractères (maximum {TITRE_MAX})")
            if meta.get("description") and not DESC_MIN <= len(meta["description"]) <= DESC_MAX:
                err(f"description de {len(meta['description'])} caractères (attendu {DESC_MIN} à {DESC_MAX})")
            themes = liste(meta.get("theme"))
            for t in themes:
                if t not in THEME_SLUGS:
                    err(f"theme inconnu « {t} » (valides : {', '.join(THEME_SLUGS)})")
            zones = liste(meta.get("zones"))
            if zones == ["toutes"]:
                zones = list(ZONE_SLUGS)
            else:
                for z in zones:
                    if z not in ZONE_SLUGS:
                        err(f"zone inconnue « {z} » (valides : toutes, {', '.join(ZONE_SLUGS)})")
            ordre = 100
            if meta.get("ordre", "") != "":
                try:
                    ordre = int(meta["ordre"])
                except ValueError:
                    err("ordre doit être un entier")
            maj = meta.get("maj", "")
            if maj:
                try:
                    datetime.date.fromisoformat(maj)
                except ValueError:
                    err(f"maj « {maj} » : date AAAA-MM-JJ attendue")
            prio = meta.get("prioritaire", "non").lower()
            if prio not in ("oui", "non", "true", "false"):
                err("prioritaire : oui ou non")
            # cohérence type / url
            if type_ == "hub-theme" and url and url not in [t["url"] for t in THEMES]:
                err(f"hub-theme : url doit être l'un de {', '.join(t['url'] for t in THEMES)}")
            if type_ == "zone" and url and url not in [z["url"] for z in ZONES]:
                err(f"zone : url doit être l'une de {', '.join(z['url'] for z in ZONES)}")
            if type_ == "zone" and zones and url and zones != [url.strip("/")]:
                err("zone : le champ zones doit contenir la seule zone de la page")
            if type_ in ("article", "fiche") and themes and url and not url.startswith(f"/{themes[0]}/") and type_ == "article":
                err(f"article : url doit commencer par /{themes[0]}/")
            if type_ in ("guide-pays", "fiche") and len(zones) == 1 and url and not url.startswith(f"/{zones[0]}/"):
                err(f"{type_} : url doit commencer par /{zones[0]}/")
            if len(rapport.erreurs.get("en-tête", [])) > n_err:
                continue
            if type_ == "hub-theme":
                themes = [url.strip("/")]
            docs.append({
                "fichier": rel, "titre": meta["title"], "desc": meta["description"], "url": url, "type": type_,
                "theme": themes, "zones": zones, "pays": meta.get("pays", ""), "ordre": ordre,
                "parent": meta.get("parent", ""), "maj": maj, "maj_fr": date_fr(maj) if maj else "",
                "prioritaire": prio in ("oui", "true"), "noindex": meta.get("noindex", "non").lower() in ("oui", "true"),
                "corps": corps, "meta": meta,
            })
    par_url = {}
    for d in docs:
        if d["url"] in par_url:
            rapport.erreur("en-tête", f"{d['fichier']} : url en double {d['url']} (aussi {par_url[d['url']]['fichier']})")
        par_url.setdefault(d["url"], d)
        if d["url"] in URLS_RESERVEES:
            rapport.erreur("en-tête", f"{d['fichier']} : url {d['url']} réservée au générateur")
    for d in docs:
        if d["parent"] and d["parent"] not in par_url:
            rapport.erreur("en-tête", f"{d['fichier']} : parent inconnu {d['parent']}")
    return docs


# ---------------------------------------------------------------- taxonomie

def tri(docs):
    return sorted(docs, key=lambda d: (d["ordre"], d["titre"]))


def parent_effectif(d, par_url, guides_par_pays):
    """Parent explicite, sinon parent logique (hub du thème, page zone, guide du pays, offre)."""
    if d["parent"]:
        return d["parent"]
    candidats = []
    if d["type"] == "fiche" and d["pays"] in guides_par_pays:
        candidats.append(guides_par_pays[d["pays"]]["url"])
    if d["type"] in ("article", "fiche") and d["theme"]:
        candidats.append(f"/{d['theme'][0]}/")
    if d["type"] in ("guide-pays", "fiche") and len(d["zones"]) >= 1:
        candidats.append(f"/{d['zones'][0]}/")
    if d["type"] == "zone":
        candidats.append("/zones/")
    if d["type"] == "parcours":
        candidats.append("/accompagnement/")
    for c in candidats:
        if c in par_url and c != d["url"]:
            return c
    return ""


def construire_taxonomie(docs, rapport):
    par_url = {d["url"]: d for d in docs}
    guides_par_pays = {}
    for d in docs:
        if d["type"] == "guide-pays" and d["pays"]:
            guides_par_pays.setdefault(d["pays"], d)
    for d in docs:
        d["parent_eff"] = parent_effectif(d, par_url, guides_par_pays)
    for d in docs:  # cycles de parents
        vus, p = {d["url"]}, d["parent_eff"]
        while p:
            if p in vus:
                rapport.erreur("en-tête", f"{d['fichier']} : cycle dans la chaîne de parents ({p})")
                break
            vus.add(p)
            p = par_url[p]["parent_eff"] if p in par_url else ""
    par_theme = {t["slug"]: tri([d for d in docs if d["type"] in TYPES_LISTES and t["slug"] in d["theme"]]) for t in THEMES}
    par_zone, guides_zone = {}, {}
    for z in ZONES:
        guides_zone[z["slug"]] = tri([d for d in docs if d["type"] == "guide-pays" and z["slug"] in d["zones"]])
        par_zone[z["slug"]] = {
            t["slug"]: tri([d for d in docs if d["type"] in ("article", "fiche", "guide-pays")
                            and z["slug"] in d["zones"] and t["slug"] in d["theme"]])
            for t in THEMES}
    return par_url, par_theme, par_zone, guides_zone


def articles_lies(d, docs, nb=3):
    """3 contenus liés : même thème, puis même pays, puis même zone ; ordre stable."""
    if d["type"] not in TYPES_LISTES or d["type"] == "parcours":
        return []

    def rang(c):
        if d["theme"] and set(c["theme"]) & set(d["theme"]):
            return 0
        if d["pays"] and c["pays"] == d["pays"]:
            return 1
        if set(c["zones"]) & set(d["zones"]):
            return 2
        return None

    candidats = []
    for c in docs:
        if c["url"] == d["url"] or c["type"] not in ("article", "fiche", "guide-pays"):
            continue
        r = rang(c)
        if r is not None:
            candidats.append((r, 0 if c["prioritaire"] else 1, abs(c["ordre"] - d["ordre"]), c["titre"], c))
    candidats.sort(key=lambda x: x[:4])
    return [c[4] for c in candidats[:nb]]


def pages_voisines(docs, n=2):
    """Anneau par pays d'une même zone (guides) ou par zone et thème (fiches et articles) :
    chaque page reçoit des liens de ses voisines, même si aucun hub ne la met en avant."""
    groupes = {}
    for d in docs:
        if d["type"] in ("article", "fiche", "guide-pays"):
            zone = tuple(d["zones"][:1])
            cle = ("guide", zone) if d["type"] == "guide-pays" else ("contenu", zone, tuple(d["theme"][:1]))
            groupes.setdefault(cle, []).append(d)
    voisines = {}
    for membres in groupes.values():
        membres.sort(key=lambda d: (d["titre"], d["url"]))
        for i, d in enumerate(membres):
            urls = [membres[(i + k) % len(membres)]["url"] for k in range(-n, n + 1) if k]
            voisines[d["url"]] = [u for u in dict.fromkeys(urls) if u != d["url"]]
    return voisines


def libelle_fil(titre):
    if len(titre) <= 40:
        return titre
    return titre[:40].rsplit(" ", 1)[0].rstrip(",:;") + "…"


def fil_ariane(d, par_url):
    ancetres, p = [], d["parent_eff"]
    while p and p in par_url:
        ancetres.insert(0, (p, libelle_fil(par_url[p]["titre"])))
        p = par_url[p]["parent_eff"]
    return [("/", "Accueil")] + ancetres + [(None, libelle_fil(d["titre"]))]


# ---------------------------------------------------------------- contrôles de texte (par document)

def mots_du_corps(corps):
    texte = "\n".join(l for l in corps.splitlines() if not l.strip().startswith(":::"))
    texte = re.sub(r"\]\([^)]*\)", " ", texte)
    return len([t for t in texte.split() if re.search(r"\w", t)])


def temps_lecture(mots):
    return max(1, round(mots / 210))


TU = re.compile(r"(?<![\w/.'\-])(tu|toi|tes|te|ton|ta)(?![\w/.\-])")
AVANT_NON_TU = {"le", "un", "du", "ce", "au", "aux", "de", "d", "en", "sur", "ceci", "même", "bon", "mon", "son",
                "notre", "votre", "leur", "ce", "ni", "ou", "et", "par", "pour", "avec", "sans", "sous", "dans"}


def tutoiement(texte):
    """Premier pronom ou possessif de tutoiement trouvé (« ton » et « ta » après un article ne comptent pas)."""
    visible = re.sub(r"`[^`]*`|\]\([^)]*\)|https?://\S+|<[^>]+>", " ", texte)
    for m in TU.finditer(visible):
        if m.group(1) in ("ton", "ta"):
            avant = re.findall(r"[\w']+", visible[:m.start()])
            if avant and avant[-1].lower() in AVANT_NON_TU:
                continue
        return m.group(0)
    return None


def controles_document(d, rapport):
    ETAT["fichier"] = d["fichier"]
    corps = d["corps"]
    brut = "\n".join([d["titre"], d["desc"], corps])
    if "\u2014" in brut:
        rapport.erreur("typographie", f"{d['fichier']} : tiret cadratin (U+2014)")
    if re.search(r"\s\u2013\s", brut):
        rapport.erreur("typographie", f"{d['fichier']} : demi-cadratin utilisé comme tiret de phrase")
    m = tutoiement(brut)
    if m:
        rapport.erreur("tutoiement", f"{d['fichier']} : « {m} »")
    bas = re.sub(r"\]\([^)]*\)", " ", brut.lower().replace("’", "'"))
    for expr in LISTE_NOIRE:
        if re.search(r"(?<![\w])" + re.escape(expr) + r"(?![\w])", bas):
            rapport.erreur("liste noire", f"{d['fichier']} : « {expr} »")
    if re.search(r"\bcapital expat\b", brut, re.IGNORECASE):
        rapport.erreur("marque", f"{d['fichier']} : « Capital Expat » (la marque est « Expat Capital »)")
    if d["type"] in TYPES_LONGS:
        n = mots_du_corps(corps)
        if n < MOTS_MIN:
            rapport.erreur("longueur", f"{d['fichier']} : {n} mots (minimum {MOTS_MIN})")
        if not re.search(r"^:::faq\s*$", corps, re.MULTILINE):
            rapport.erreur("structure", f"{d['fichier']} : FAQ (:::faq) absente")
        if not (re.search(r"^:::(figure|tableau)\b", corps, re.MULTILINE) or re.search(r"^Tableau\s*:", corps, re.MULTILINE)):
            rapport.erreur("structure", f"{d['fichier']} : ni :::figure ni tableau")
    if re.search(r"\[[^\]]*à compléter", corps, re.IGNORECASE):
        rapport.erreur("a-completer", f"{d['fichier']} : mention « [à compléter] » publiée (rédiger une phrase vraie ou retirer la ligne)")


# ---------------------------------------------------------------- redirections et vercel.json

def lire_redirections(chemin):
    if not os.path.exists(chemin):
        return []
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        for n, ligne in enumerate(csv.DictReader(f), 2):
            a, b = (ligne.get("ancienne_url") or "").strip(), (ligne.get("nouvelle_url") or "").strip()
            if a or b:
                lignes.append((n, a, b))
    return lignes


def sans_fragment(url):
    return url.split("#")[0].split("?")[0]


def aplatir_redirections(lignes, pages, rapport):
    """Aplatit les chaînes, refuse boucles, doublons contradictoires et cibles inexistantes.

    Renvoie (liste de redirections finales, nombre de chaînes aplaties)."""
    table = {}
    for n, a, b in lignes:
        loc = f"redirections.csv ligne {n}"
        if not a.startswith("/") or not b.startswith("/"):
            rapport.erreur("redirections", f"{loc} : URL invalide ({a} -> {b})")
            continue
        if sans_fragment(a) == sans_fragment(b):
            rapport.erreur("redirections", f"{loc} : redirection vers elle-même ({a})")
            continue
        if a in table and table[a] != b:
            rapport.erreur("redirections", f"{loc} : {a} a deux cibles différentes ({table[a]} et {b})")
            continue
        if a in pages:
            rapport.erreur("redirections", f"{loc} : {a} est une page vivante ; la redirection la masquerait")
            continue
        table[a] = b
    finales, aplaties = {}, 0
    for a, cible in table.items():
        courant, vus, etapes = cible, {a}, 1
        while sans_fragment(courant) in table:
            cle = sans_fragment(courant)
            if cle in vus:
                rapport.erreur("redirections", f"boucle de redirections depuis {a}")
                courant = None
                break
            vus.add(cle)
            courant = table[cle]
            etapes += 1
        if courant is None:
            continue
        if etapes > 1:
            aplaties += 1
        if sans_fragment(courant) not in pages:
            rapport.erreur("redirections", f"{a} aboutit à {courant}, page inexistante")
            continue
        finales[a] = courant
    return finales, aplaties


def verifier_anciennes_urls(chemin, pages, finales, rapport):
    """Chaque URL de l'ancien site est soit une page vivante, soit redirigée une seule fois."""
    if not chemin or not os.path.exists(chemin):
        return 0
    n = 0
    for ligne in lire(chemin).splitlines():
        u = ligne.strip()
        if not u or u.startswith("#"):
            continue
        n += 1
        if u not in pages and u not in finales:
            rapport.erreur("redirections", f"ancienne URL sans destination : {u}")
    return n


def vercel_json(finales):
    redirects = [{"source": a, "destination": b, "statusCode": 301} for a, b in sorted(finales.items())]
    return json.dumps({"outputDirectory": "site", "cleanUrls": True, "redirects": redirects},
                      ensure_ascii=False, indent=2) + "\n"


# ---------------------------------------------------------------- contrôles de pages (HTML final)

def extraire_main(page):
    m = re.search(r"<main\b.*?</main>", page, re.DOTALL)
    return m.group(0) if m else page


def controles_landing(url, page, rapport):
    """Page de campagne : noindex obligatoire, une seule h1, aucun script externe ni en-tête ou pied de site."""
    if 'name="robots" content="noindex,nofollow"' not in page:
        rapport.erreur("landing", f"{url} : meta robots noindex,nofollow absente")
    if len(re.findall(r"<h1\b", page)) != 1:
        rapport.erreur("landing", f"{url} : une seule balise h1 attendue")
    for interdit in ("<header", "<footer", "<nav", "<script", "googletagmanager"):
        if interdit in page:
            rapport.erreur("landing", f"{url} : « {interdit} » interdit dans une page de campagne")


def controles_page(url, page, d, ctx, rapport):
    loc = url
    h1 = len(re.findall(r"<h1\b", page))
    if h1 != 1:
        rapport.erreur("structure", f"{loc} : {h1} balises h1 (une seule attendue)")
    precedent = 1
    for niveau in (int(n) for n in re.findall(r"<h([1-6])\b", extraire_main(page))):
        if niveau > precedent + 1:
            rapport.erreur("structure", f"{loc} : saut de titre (h{precedent} puis h{niveau})")
            break
        precedent = niveau
    titre = re.search(r"<title>(.*?)</title>", page, re.DOTALL)
    if not titre:
        rapport.erreur("structure", f"{loc} : balise <title> absente")
    elif len(html.unescape(titre.group(1)).strip()) > TITRE_MAX:
        rapport.erreur("structure", f"{loc} : <title> de plus de {TITRE_MAX} caractères")
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    if not desc or not DESC_MIN <= len(html.unescape(desc.group(1))) <= DESC_MAX:
        rapport.erreur("structure", f"{loc} : meta description absente ou hors de {DESC_MIN} à {DESC_MAX} caractères")
    if 'class="avertissement"' not in page:
        rapport.erreur("conformité", f"{loc} : avertissement réglementaire absent du pied (class=\"avertissement\")")
    for z in ZONES:
        if f'href="{z["url"]}' not in page:
            rapport.erreur("zones", f"{loc} : lien vers la zone {z['nom']} absent (les six zones sont à égalité partout)")
    for img in re.findall(r"<img\b[^>]*>", page):
        m = re.search(r'\balt="([^"]*)"', img)
        if not m or (not m.group(1).strip() and 'role="presentation"' not in img):
            rapport.erreur("accessibilité", f"{loc} : image sans alt : {img[:60]}")
    for svg in re.findall(r"<svg\b.*?</svg>", page, re.DOTALL):
        debut = re.match(r"<svg\b[^>]*>", svg).group(0)
        if 'aria-hidden="true"' in debut:
            continue
        ok = re.search(r'role\s*=\s*"img"', debut)
        for balise in ("title", "desc"):
            m = re.search(rf"<{balise}\b[^>]*>(.*?)</{balise}>", svg, re.DOTALL)
            ok = ok and m and m.group(1).strip()
        if not ok:
            rapport.erreur("accessibilité", f'{loc} : SVG sans role="img", <title> ou <desc> (ou masquez-le avec aria-hidden="true")')
    for table in re.findall(r"<table\b.*?</table>", page, re.DOTALL):
        if not re.search(r"<caption\b[^>]*>\s*\S", table):
            rapport.erreur("accessibilité", f"{loc} : tableau sans <caption>")
    ids = re.findall(r'\bid="([^"]+)"', page)
    doublons = sorted({i for i in ids if ids.count(i) > 1})
    if doublons:
        rapport.alerte("ids", f"{loc} : id en double {', '.join(doublons[:5])}")
    if d is None:
        return
    main = extraire_main(page)
    if d["type"] in ("article", "fiche"):
        cibles = {sans_fragment(h) for h in re.findall(r'href="(/[^"]*)"', main)}
        autres = {c for c in cibles if c in ctx["par_url"] and c != url and ctx["par_url"][c]["type"] in ("article", "fiche", "guide-pays", "parcours")}
        if len(autres) < 3:
            rapport.erreur("maillage", f"{loc} : {len(autres)} lien(s) vers d'autres contenus (minimum 3)")
        if d["theme"] and f"/{d['theme'][0]}/" not in cibles:
            rapport.erreur("maillage", f"{loc} : lien vers le hub /{d['theme'][0]}/ absent")
    if d["type"] == "hub-theme":
        for z in ZONES:
            if f'href="{z["url"]}#{d["theme"][0]}"' not in page:
                rapport.erreur("zones", f"{loc} : lien « Selon votre zone » vers {z['url']}#{d['theme'][0]} absent")
    if d["type"] == "zone":
        for t in THEMES:
            if f'href="{t["url"]}' not in page:
                rapport.erreur("zones", f"{loc} : lien vers le hub {t['url']} absent")
        for t in THEMES:
            if f'id="{t["slug"]}"' not in page:
                rapport.erreur("zones", f"{loc} : section ancrée #{t['slug']} absente")


def controle_liens(pages, ctx, assets, rapport):
    """Liens internes cassés, ancres vers un id absent, fichiers /assets/ manquants."""
    ids = {u: set(re.findall(r'\bid="([^"]+)"', p)) for u, p in pages.items()}
    for url, page in pages.items():
        for attr in ("href", "src"):
            for valeur in re.findall(rf'\b{attr}="([^"]+)"', page):
                if valeur.startswith(("http://", "https://", "mailto:", "tel:", "data:", "//")):
                    continue
                if valeur.startswith("#"):
                    if len(valeur) > 1 and valeur[1:] not in ids[url]:
                        rapport.erreur("liens", f"{url} : ancre {valeur} absente de la page")
                    continue
                if not valeur.startswith("/"):
                    rapport.erreur("liens", f"{url} : lien relatif {valeur}")
                    continue
                chemin, _, frag = valeur.partition("#")
                chemin = chemin.split("?")[0]
                if chemin.startswith("/assets/"):
                    if not os.path.isfile(os.path.join(assets, chemin[len("/assets/"):])):
                        rapport.erreur("liens", f"{url} : fichier absent {chemin}")
                    continue
                if chemin in ("/sitemap.xml", "/robots.txt", "/404.html"):
                    continue
                cible = chemin if chemin.endswith("/") else chemin + "/"
                if cible not in pages:
                    rapport.erreur("liens", f"{url} : lien cassé {valeur}")
                elif frag and frag not in ids[cible]:
                    rapport.erreur("liens", f"{url} : ancre #{frag} absente de {cible}")


def controle_assets(assets, rapport):
    css = os.path.join(assets, "style.css")
    if os.path.isfile(css) and os.path.getsize(css) > CSS_MAX_OCTETS:
        rapport.alerte("poids", f"assets/style.css pèse {os.path.getsize(css) // 1024} Ko (maximum 25 Ko)")
    for racine, _, fichiers in os.walk(assets):
        for nom in fichiers:
            if nom.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif")):
                chemin = os.path.join(racine, nom)
                if os.path.getsize(chemin) > IMAGE_MAX_OCTETS:
                    rapport.alerte("poids", f"{os.path.relpath(chemin, assets)} dépasse 150 Ko")


# ---------------------------------------------------------------- sorties

def sitemap(urls, dates):
    lignes = "\n".join(f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{dates[u]}</lastmod></url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + lignes + "\n</urlset>\n")


def charger_gabarits(cfg):
    chemin = cfg.gabarits or os.path.join(ROOT, "gabarits.py")
    if not os.path.isfile(chemin):
        print(f"ERREUR : {os.path.relpath(chemin, ROOT)} introuvable (gabarits HTML du lot 2).")
        sys.exit(1)
    spec = importlib.util.spec_from_file_location("gabarits", chemin)
    module = importlib.util.module_from_spec(spec)
    sys.modules["gabarits"] = module
    spec.loader.exec_module(module)
    manque = [f for f in FONCTIONS_GABARITS if not callable(getattr(module, f, None))]
    if manque:
        print(f"ERREUR : gabarits.py n'expose pas : {', '.join(manque)} (contrat décrit en tête de gabarits.py).")
        sys.exit(1)
    return module


def lire_args(argv):
    p = argparse.ArgumentParser(description="Génère le site Expat Capital.")
    p.add_argument("--contenu", default=os.path.join(ROOT, "contenu"))
    p.add_argument("--site", default=os.path.join(ROOT, "site"))
    p.add_argument("--assets", default=os.path.join(ROOT, "assets"))
    p.add_argument("--redirections", default=os.path.join(ROOT, "docs", "redirections.csv"))
    p.add_argument("--vercel", default=os.path.join(ROOT, "vercel.json"))
    p.add_argument("--anciennes", default=os.path.join(ROOT, "docs", "refonte", "urls-anciennes.txt"))
    p.add_argument("--gabarits", default=os.environ.get("BUILD_GABARITS", ""))
    return p.parse_args(argv)


PAYS_LIBELLES = {
    "etats-unis": "États-Unis", "emirats-arabes-unis": "Émirats arabes unis", "bresil": "Brésil", "perou": "Pérou",
    "equateur": "Équateur", "republique-tcheque": "République tchèque", "cote-d-ivoire": "Côte d'Ivoire",
    "senegal": "Sénégal", "egypte": "Égypte", "algerie": "Algérie", "ile-maurice": "Île Maurice", "israel": "Israël",
    "koweit": "Koweït", "bahrein": "Bahreïn", "grece": "Grèce", "suede": "Suède", "hong-kong": "Hong Kong",
    "coree-du-sud": "Corée du Sud", "nouvelle-zelande": "Nouvelle-Zélande", "afrique-du-sud": "Afrique du Sud",
    "pays-bas": "Pays-Bas", "royaume-uni": "Royaume-Uni", "costa-rica": "Costa Rica", "new-york": "New York",
    "californie": "Californie", "floride": "Floride", "danemark": "Danemark", "finlande": "Finlande",
    "norvege": "Norvège", "hongrie": "Hongrie", "roumanie": "Roumanie", "bulgarie": "Bulgarie", "croatie": "Croatie",
    "estonie": "Estonie", "lettonie": "Lettonie", "lituanie": "Lituanie", "slovenie": "Slovénie", "slovaquie": "Slovaquie",
    "turquie": "Turquie", "thailande": "Thaïlande", "vietnam": "Viêt Nam", "cambodge": "Cambodge", "malaisie": "Malaisie",
    "indonesie": "Indonésie", "philippines": "Philippines", "japon": "Japon", "chine": "Chine", "inde": "Inde",
    "benin": "Bénin", "tunisie": "Tunisie", "maroc": "Maroc", "cameroun": "Cameroun", "madagascar": "Madagascar",
    "kenya": "Kenya", "ghana": "Ghana", "nigeria": "Nigéria", "gabon": "Gabon", "mali": "Mali", "togo": "Togo",
    "mexique": "Mexique", "colombie": "Colombie", "chili": "Chili", "argentine": "Argentine", "uruguay": "Uruguay",
    "panama": "Panama", "canada": "Canada", "singapour": "Singapour", "suisse": "Suisse", "luxembourg": "Luxembourg",
}


def libelle_pays(valeur):
    """`pays: mexique` (slug) devient « Mexique » ; une valeur déjà rédigée (majuscule ou espace) reste telle quelle."""
    if not valeur:
        return ""
    if valeur != valeur.lower() or " " in valeur:
        return valeur
    return PAYS_LIBELLES.get(valeur, valeur.replace("-", " ").capitalize())


def extraire_resume(corps):
    """Premier bloc `:::encadre retenir` placé avant tout titre : il devient le résumé encadré de tête."""
    m = re.match(r"\s*:::encadre\s+retenir\s*\n(.*?)\n:::[ \t]*(?:\n|$)", corps, re.DOTALL)
    if not m or re.search(r"^## ", m.group(1), re.MULTILINE):
        return "", corps
    return markdown(m.group(1)), corps[m.end():]


def phrase_longueur(texte, nom):
    if not DESC_MIN <= len(texte) <= DESC_MAX:
        raise SystemExit(f"ERREUR interne : description de {nom} hors de {DESC_MIN} à {DESC_MAX} ({len(texte)})")
    return texte


DESC_PLAN = phrase_longueur("Plan complet du site Expat Capital : les cinq thèmes, les six zones, l'offre d'accompagnement et les pages du cabinet, avec un lien vers chaque page.", "plan")
DESC_404 = phrase_longueur("Cette page n'existe pas ou a changé d'adresse. Retrouvez les cinq thèmes, les six zones et le plan complet du site Expat Capital pour poursuivre votre lecture.", "404")


def doc_synthetique(titre, desc, url, fil):
    return {"titre": titre, "desc": desc, "url": url, "type": "page", "fil": fil, "theme": "", "zones": [], "pays": "",
            "maj": "", "corps_html": "", "meta": {}}


def groupes_plan(docs):
    """Plan du site : institutionnel, thèmes (hub puis articles), zones (page puis guides, fiches), offre."""
    def lien(d):
        return (d["url"], d["titre"])
    par_url = {d["url"]: d for d in docs}
    groupes = []
    offre = [lien(d) for d in tri(docs) if d["url"].startswith("/accompagnement/")]
    if offre:
        groupes.append(("Accompagnement", offre))
    for t in THEMES:
        hub = par_url.get(t["url"])
        items = ([lien(hub)] if hub else []) + [lien(d) for d in tri(docs) if d["type"] in ("article", "fiche") and d["theme"][:1] == [t["slug"]]]
        groupes.append((t["titre"], items))
    for z in ZONES:
        page = par_url.get(z["url"])
        items = ([lien(page)] if page else []) + [lien(d) for d in tri(docs)
                                                  if d["type"] in ("guide-pays", "fiche") and d["zones"][:1] == [z["slug"]]]
        groupes.append((z["nom"], items))
    deja = {u for _, items in groupes for u, _ in items}
    reste = [lien(d) for d in tri(docs) if d["url"] not in deja and d["url"] != "/zones/" and not d["noindex"]]
    reste.append(("/zones/", "Carte des zones")) if "/zones/" in par_url else None
    reste.append(("/plan-du-site/", "Plan du site"))
    groupes.append(("Le cabinet et les pages utiles", reste))
    return groupes


def sections_hub(hub, docs_theme, par_url, rapport):
    """Rubriques du hub : blocs :::rubrique du Markdown, sinon découpage automatique en 3 ou 4 parties."""
    if hub["rubriques"]:
        placees, sections = set(), []
        for r in hub["rubriques"]:
            liste_docs = []
            for u in r["urls"]:
                x = par_url.get(u)
                if not x or hub["theme"][0] not in x["theme"]:
                    rapport.erreur("structure", f"{hub['fichier']} : rubrique « {r['titre']} » : {u} n'est pas un contenu du thème")
                else:
                    liste_docs.append(x)
                    placees.add(u)
            sections.append({"titre": r["titre"], "intro": r["intro"], "docs": liste_docs})
        orphelins = [x for x in docs_theme if x["url"] not in placees]
        for x in orphelins:
            rapport.alerte("hub", f"{hub['fichier']} : {x['url']} n'est dans aucune rubrique (ajouté à la dernière)")
        if orphelins and sections:
            sections[-1]["docs"] += orphelins
        return sections
    n = len(docs_theme)
    if not n:
        return []
    k = min(4, max(1, round(n / 5)))
    taille = -(-n // k)
    titres = ["Pour commencer", "Pour approfondir", "Cas particuliers", "Pour compléter"]
    return [{"titre": titres[i], "intro": "", "docs": docs_theme[i * taille:(i + 1) * taille]}
            for i in range(k) if docs_theme[i * taille:(i + 1) * taille]]


def main(argv=None):
    cfg = lire_args(argv)
    rapport = Rapport()
    gab = charger_gabarits(cfg)
    ETAT.update({"rapport": rapport, "cfg": cfg, "svg_textes": [], "gab": gab})
    gab.CONFIG.update({"site_url": SITE_URL, "version": VERSION, "annee": ANNEE, "noindex": NOINDEX, "tel": TEL, "nom": NOM})
    if [t["slug"] for t in gab.THEMES] != THEME_SLUGS or [z["slug"] for z in gab.ZONES] != ZONE_SLUGS:
        print("ERREUR : les thèmes ou les zones de gabarits.py ne correspondent pas à ceux de build.py.")
        sys.exit(1)

    docs = charger(cfg, rapport)
    presentes = {d["url"] for d in docs}
    for u in PAGES_REQUISES:
        if u not in presentes:
            rapport.erreur("structure", f"page requise absente : {u}")
    if rapport.total():
        rapport.afficher()
        print(f"\nÉCHEC : {rapport.total()} erreur(s) ; rien n'a été écrit (site/ et vercel.json intacts).")
        sys.exit(1)

    par_url, par_theme, par_zone, guides_zone = construire_taxonomie(docs, rapport)
    for d in docs:
        controles_document(d, rapport)
        ETAT.update({"fichier": d["fichier"], "ids": set(), "type": d["type"], "zones": d["zones"], "faq_hub": "", "rubriques": []})
        corps = d["corps"]
        d["resume_html"] = ""
        if d["type"] in TYPES_LONGS:
            d["resume_html"], corps = extraire_resume(corps)
        d["corps_html"] = markdown_avec_blocs(corps)
        d["faq_hub"], d["rubriques"] = ETAT["faq_hub"], ETAT["rubriques"]
        d["mots"] = mots_du_corps(d["corps"])
        d["minutes"] = temps_lecture(d["mots"])
        d["sommaire"] = [(i, re.sub(r"<[^>]+>", "", t)) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', d["corps_html"])]
        d["fil"] = fil_ariane(d, par_url)[1:]  # le gabarit ajoute « Accueil »
        d["lies"] = articles_lies(d, docs)
    ETAT["fichier"] = ""
    for fichier, nom, svg in ETAT["svg_textes"]:
        if "\u2014" in svg:
            rapport.erreur("typographie", f"{fichier} : tiret cadratin dans le SVG {nom}")

    def pour_gabarit(d):
        """Vue d'un document pour gabarits.py : theme en chaîne, pays en libellé, clés du contrat."""
        v = dict(d)
        v["theme"] = ", ".join(d["theme"])
        v["pays"] = libelle_pays(d["pays"])
        if sorted(d["zones"]) == sorted(ZONE_SLUGS):
            v["zones"] = ["toutes"]
        return v

    vues = {d["url"]: pour_gabarit(d) for d in docs}
    ctx = {"par_url": par_url}
    liste_hub = {t["slug"]: [x for x in par_theme[t["slug"]] if x["type"] in ("article", "fiche")] for t in THEMES}

    pages = {}
    voisines = pages_voisines(docs)
    for d in docs:
        v = vues[d["url"]]
        if d["url"] == "/":
            themes_docs = {}
            for t in THEMES:
                tous = liste_hub[t["slug"]]
                themes_docs[t["slug"]] = [vues[x["url"]] for x in sorted(tous, key=lambda x: (not x["prioritaire"], x["ordre"], x["titre"]))[:3]]
            pages["/"] = gab.page_accueil(v, themes_docs, [vues[x["url"]] for x in ctx_prioritaires(docs)][:6])
        elif d["url"] == "/zones/":
            pages[d["url"]] = gab.page_zones(v, {z["slug"]: vues.get(z["url"]) for z in ZONES})
        elif d["url"] == "/contact/":
            pages[d["url"]] = gab.page_contact(v)
        elif d["type"] == "hub-theme":
            sections = sections_hub(d, liste_hub[d["theme"][0]], par_url, rapport)
            for s in sections:
                s["docs"] = [vues[x["url"]] for x in s["docs"]]
            pages[d["url"]] = gab.page_hub(v, sections, d["faq_hub"])
        elif d["type"] == "zone":
            z = d["zones"][0]
            par_theme_zone = {t: [vues[x["url"]] for x in xs if x["type"] != "guide-pays"] for t, xs in par_zone[z].items()}
            pages[d["url"]] = gab.page_zone(v, par_theme_zone, [vues[x["url"]] for x in guides_zone[z]])
        elif d["url"] == "/diagnostic-colombie/":
            pages[d["url"]] = gab.page_landing(v)
        elif d["type"] == "page":
            pages[d["url"]] = gab.page_simple(v)
        else:
            hub = vues.get(f"/{d['theme'][0]}/") if d["theme"] else None
            deja = {x["url"] for x in d["lies"]}
            pages[d["url"]] = gab.page_article(v, {"hub": hub, "lies": [vues[x["url"]] for x in d["lies"]],
                                                   "voisines": [vues[u] for u in voisines.get(d["url"], []) if u not in deja]})
    plan = doc_synthetique("Plan du site", DESC_PLAN, "/plan-du-site/", [(None, "Plan du site")])
    pages["/plan-du-site/"] = gab.page_plan(plan, groupes_plan(docs))
    page_404 = gab.page_404(doc_synthetique("Page introuvable", DESC_404, "/404.html", []))

    for url, page in pages.items():
        if par_url.get(url, {}).get("noindex"):  # page de campagne isolée : ni en-tête, ni pied, ni avertissement de site
            controles_landing(url, page, rapport)
            continue
        controles_page(url, page, par_url.get(url), ctx, rapport)
    controles_page("/404.html", page_404, None, ctx, rapport)
    controle_liens(dict(pages), ctx, cfg.assets, rapport)
    if os.path.isdir(cfg.assets):
        controle_assets(cfg.assets, rapport)

    lignes = lire_redirections(cfg.redirections)
    finales, aplaties = aplatir_redirections(lignes, pages, rapport)
    if len(finales) > VERCEL_MAX_REDIRECTIONS:
        rapport.erreur("redirections", f"{len(finales)} redirections : limite Vercel de {VERCEL_MAX_REDIRECTIONS} dépassée")
    n_anciennes = verifier_anciennes_urls(cfg.anciennes, pages, finales, rapport)

    if rapport.total():
        rapport.afficher()
        print(f"\nÉCHEC : {rapport.total()} erreur(s) ; rien n'a été écrit (site/ et vercel.json intacts).")
        sys.exit(1)

    if os.path.isdir(cfg.site):
        shutil.rmtree(cfg.site)
    os.makedirs(cfg.site)
    for url, page in pages.items():
        dossier = os.path.join(cfg.site, url.strip("/")) if url != "/" else cfg.site
        os.makedirs(dossier, exist_ok=True)
        with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
    with open(os.path.join(cfg.site, "404.html"), "w", encoding="utf-8") as f:
        f.write(page_404)
    if os.path.isdir(cfg.assets):
        shutil.copytree(cfg.assets, os.path.join(cfg.site, "assets"))
        # Composants (DESIGN-V3 lot 0) : css/*.css et js/*.js sont ajoutés à style.css et site.js.
        for dossier, cible, ext in (("css", "style.css", ".css"), ("js", "site.js", ".js")):
            src = os.path.join(ROOT, dossier)
            if os.path.isdir(src):
                with open(os.path.join(cfg.site, "assets", cible), "a", encoding="utf-8") as f:
                    for nom in sorted(os.listdir(src)):
                        if nom.endswith(ext):
                            f.write("\n" + lire(os.path.join(src, nom)))
    urls_sitemap = sorted(u for u in pages if u != "/plan-du-site/" and not par_url.get(u, {}).get("noindex"))
    dates = {u: (par_url[u]["maj"] or datetime.date.today().isoformat()) for u in urls_sitemap}
    with open(os.path.join(cfg.site, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(urls_sitemap, dates))
    with open(os.path.join(cfg.site, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\n" + ("Disallow: /\n" if NOINDEX else "Allow: /\n") + f"Sitemap: {SITE_URL}/sitemap.xml\n")
    with open(cfg.vercel, "w", encoding="utf-8") as f:
        f.write(vercel_json(finales))

    rapport.afficher()
    print(f"{len(pages)} pages + 404 générées ; {len(finales)} redirections 301 ({aplaties} chaîne(s) aplatie(s)) ;"
          f" {n_anciennes} ancienne(s) URL vérifiée(s). Aucun contrôle bloquant en échec.")


def ctx_prioritaires(docs):
    return tri([d for d in docs if d["prioritaire"] and d["type"] in ("article", "fiche", "guide-pays", "parcours")])


if __name__ == "__main__":
    main()
