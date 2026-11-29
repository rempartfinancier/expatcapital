#!/usr/bin/env python3
"""Générateur du site Expat Capital : Markdown (contenu/) vers HTML statique (site/).

Aucune dépendance externe. Usage : python3 build.py

Structure des zones : contenu/pages (pages communes et zones), contenu/europe/, contenu/amerique-latine/.
Chaque document porte un en-tête `title`, `description`, `url`, `section`, `ordre` et, s'il est rangé
sous une page-hub, `parent` (url de la page-hub). Les pages qui ont des enfants affichent
automatiquement leurs cartes.

Blocs de mise en page reconnus dans le Markdown (lignes `:::nom` ... `:::`) :
  :::piliers    sous-titres ### = cartes numérotées
  :::etapes     sous-titres ### = étapes numérotées (méthode)
  :::faq        sous-titres ### = questions repliables (la réponse suit)
  :::ressources lignes `- [titre](/url/) | description` = cartes de ressources
  :::diagnostic une ligne `Q: question`, puis `- libellé | texte de résultat [lien](/url/)`
En-tête facultatif : `hero: oui` (bloc d'accueil), `cta: libellé|/url/` et `cta2: libellé|/url/`.

Contrôles en fin de build : en-têtes, liens internes cassés, titres (60 caractères au plus),
descriptions (140 à 160), tirets cadratins, tutoiement, redirections.
"""
import csv
import datetime
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENU = os.path.join(ROOT, "contenu")
SITE = os.path.join(ROOT, "site")
ASSETS = os.path.join(ROOT, "assets")
REDIRECTIONS = os.path.join(ROOT, "docs", "redirections.csv")

SITE_URL = "https://expatcapital.fr"  # domaine retenu
# Tant que le domaine n'est pas validé, le site reste masqué des moteurs de recherche.
NOINDEX = False
GTM_ID = "GTM-5N27RRKG"
GTM_HEAD = ("<!-- Google Tag Manager -->\n<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':\n"
            "new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],\n"
            "j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=\n"
            "'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);\n"
            "})(window,document,'script','dataLayer','" + GTM_ID + "');</script>\n<!-- End Google Tag Manager -->")
GTM_BODY = ('<!-- Google Tag Manager (noscript) -->\n<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=' + GTM_ID
            + '"\nheight="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n<!-- End Google Tag Manager (noscript) -->')
NOM = "Expat Capital"
CAL_COMPTE = "rempartfinancier"  # compte Cal.com unique
CAL_SLUG = "capitalexpat"        # slug du site, seule valeur propre à ce site
TEL = "+33 1 84 16 37 91"
AUJOURDHUI = datetime.date.today().isoformat()
ANNEE = datetime.date.today().year
VERSION = datetime.datetime.now().strftime("%Y%m%d%H%M%S")  # évite le cache des feuilles et scripts

CHAMPS_OBLIGATOIRES = ("title", "description", "url", "section", "ordre")
SECTIONS_VALIDES = {"page", "hub", "patrimoine", "protection", "guide", "assurance", "colombie", "blog"}
LIBELLE_SECTION = {"patrimoine": "Patrimoine", "protection": "Protection", "guide": "Guide pays",
                   "assurance": "Assurance", "colombie": "Colombie", "blog": "Article"}
NAV = [
    ("/accompagnement/", "Accompagnement"),
    ("/patrimoine/", "Patrimoine"),
    ("/protection/", "Protection"),
    ("/zones/", "Zones"),
    ("/tarifs/", "Tarifs"),
    ("/faq/", "Questions"),
]
TITRE_MAX = 60
DESC_MIN, DESC_MAX = 140, 160

NAVIGATION_CACHE = {}
DOCS_CACHE = []


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def front(texte):
    """Sépare le bloc d'en-tête (clé: valeur) du corps Markdown."""
    meta = {}
    if not texte.startswith("---\n"):
        return meta, texte
    tete, _, corps = texte[4:].partition("\n---\n")
    for ligne in tete.splitlines():
        if ":" in ligne:
            cle, _, val = ligne.partition(":")
            meta[cle.strip()] = val.strip()
    return meta, corps


def slug(texte):
    texte = re.sub(r"<[^>]+>", "", texte).lower()
    texte = re.sub(r"[^\w\s-]", "", texte)
    return re.sub(r"[\s_-]+", "-", texte).strip("-")


def inline(texte):
    """Échappe puis applique liens, gras et italique."""
    texte = html.escape(texte, quote=False)

    def lien(m):
        libelle, href = m.group(1), m.group(2)
        ext = ' target="_blank" rel="noopener nofollow"' if href.startswith("http") else ""
        return f'<a href="{href}"{ext}>{libelle}</a>'

    texte = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lien, texte)
    texte = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texte)
    texte = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?![\w*])", r"<em>\1</em>", texte)
    return texte


def markdown(corps):
    """Convertit le sous-ensemble Markdown autorisé en HTML (titres avec ancre, listes, tableaux, citations)."""
    sortie = []
    lignes = corps.splitlines()
    i = 0
    paragraphe = []

    def vider():
        if paragraphe:
            sortie.append("<p>" + inline(" ".join(paragraphe)) + "</p>")
            paragraphe.clear()

    while i < len(lignes):
        ligne = lignes[i].rstrip()
        if not ligne.strip():
            vider()
            i += 1
            continue
        if ligne.startswith("### "):
            vider()
            sortie.append("<h3>" + inline(ligne[4:]) + "</h3>")
        elif ligne.startswith("## ") or ligne.startswith("# "):
            vider()
            texte = ligne[3:] if ligne.startswith("## ") else ligne[2:]
            sortie.append(f'<h2 id="{slug(texte)}">' + inline(texte) + "</h2>")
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
        elif ligne.startswith("|") and i + 1 < len(lignes) and re.match(r"^\|[\s:|-]+\|?$", lignes[i + 1].strip()):
            vider()
            entetes = [c.strip() for c in ligne.strip().strip("|").split("|")]
            i += 2
            lignes_tab = []
            while i < len(lignes) and lignes[i].strip().startswith("|"):
                lignes_tab.append([c.strip() for c in lignes[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in entetes)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in lignes_tab)
            sortie.append(f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        else:
            paragraphe.append(ligne.strip())
        i += 1
    vider()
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
    return items


def bloc_piliers(lignes):
    cartes = []
    for n, it in enumerate(decouper_h3(lignes), 1):
        cartes.append(f'<article class="pilier"><span class="num">{n:02d}</span>'
                      f'<h3>{inline(it["titre"])}</h3>{markdown(chr(10).join(it["corps"]))}</article>')
    return f'<div class="piliers">{"".join(cartes)}</div>'


def bloc_etapes(lignes):
    items = []
    for it in decouper_h3(lignes):
        items.append(f'<li><h3>{inline(it["titre"])}</h3>{markdown(chr(10).join(it["corps"]))}</li>')
    return f'<ol class="etapes">{"".join(items)}</ol>'


def bloc_faq(lignes):
    items = []
    for it in decouper_h3(lignes):
        items.append(f'<details><summary>{inline(it["titre"])}</summary>'
                     f'<div class="reponse">{markdown(chr(10).join(it["corps"]))}</div></details>')
    return f'<div class="faq">{"".join(items)}</div>'


def bloc_ressources(lignes):
    cartes = []
    for ligne in lignes:
        m = re.match(r"^- \[([^\]]+)\]\(([^)\s]+)\)\s*\|\s*(.+)$", ligne.strip())
        if not m:
            continue
        titre, url, desc = m.group(1), m.group(2), m.group(3)
        cartes.append(f'<li><a class="ressource" href="{url}"><span class="tag">Lecture</span>'
                      f'<strong>{html.escape(titre)}</strong><span class="desc">{inline(desc)}</span>'
                      f'<span class="fleche">Lire →</span></a></li>')
    return f'<ul class="ressources">{"".join(cartes)}</ul>'


def bloc_diagnostic(lignes):
    question = ""
    options = []
    for ligne in lignes:
        s = ligne.strip()
        if s.startswith("Q:"):
            question = s[2:].strip()
        elif s.startswith("- ") and "|" in s:
            libelle, _, resultat = s[2:].partition("|")
            options.append({"libelle": libelle.strip(), "resultat": inline(resultat.strip())})
    if not question or not options:
        return ""
    donnees = html.escape(json.dumps({"question": question, "options": options}, ensure_ascii=False), quote=True)
    repli = "".join(f'<li>{html.escape(o["libelle"])} : {o["resultat"]}</li>' for o in options)
    return (f'<div class="quiz" data-diagnostic="{donnees}">'
            f'<p class="quiz-titre">Diagnostic en un clic</p>'
            f'<p class="quiz-question">{html.escape(question)}</p>'
            f'<div class="quiz-options"></div>'
            f'<div class="quiz-resultat" role="status" aria-live="polite"></div>'
            f'<noscript><ul>{repli}</ul></noscript></div>')


BLOCS = {"piliers": bloc_piliers, "etapes": bloc_etapes, "faq": bloc_faq,
         "ressources": bloc_ressources, "diagnostic": bloc_diagnostic}


def markdown_avec_blocs(corps):
    """Découpe le corps en segments Markdown et blocs `:::nom ... :::`."""
    sortie = []
    tampon = []
    bloc = None
    lignes_bloc = []
    for ligne in corps.splitlines():
        s = ligne.strip()
        if bloc is None:
            m = re.match(r"^:::([a-z]+)\s*$", s)
            if m and m.group(1) in BLOCS:
                if tampon:
                    sortie.append(markdown("\n".join(tampon)))
                    tampon = []
                bloc = m.group(1)
                lignes_bloc = []
            else:
                tampon.append(ligne)
        else:
            if s == ":::":
                sortie.append(BLOCS[bloc](lignes_bloc))
                bloc = None
            else:
                lignes_bloc.append(ligne)
    if tampon:
        sortie.append(markdown("\n".join(tampon)))
    return "\n".join(sortie)


# ---------------------------------------------------------------- chargement

def titre_seo(titre):
    """Titre de balise <title> : 60 caractères au plus, suffixe de marque si la place le permet."""
    if len(f"{titre} | {NOM}") <= TITRE_MAX:
        return f"{titre} | {NOM}"
    if len(titre) <= TITRE_MAX:
        return titre
    avant_deux_points = titre.split(" : ")[0]
    if len(avant_deux_points) <= TITRE_MAX:
        return avant_deux_points
    coupe = titre[:TITRE_MAX].rsplit(" ", 1)[0]
    return coupe


def description_seo(desc):
    """Description : 160 caractères au plus, coupée à la fin d'une phrase ou d'un mot."""
    if len(desc) <= DESC_MAX:
        return desc
    phrase = desc[:DESC_MAX].rsplit(". ", 1)[0]
    if len(phrase) >= DESC_MIN:
        return phrase + "."
    return desc[:DESC_MAX - 1].rsplit(" ", 1)[0] + "…"


def charger():
    """Charge tous les documents (récursif) et contrôle leur en-tête."""
    docs = []
    erreurs = []
    for racine, _, fichiers in os.walk(CONTENU):
        for nom in sorted(fichiers):
            if not nom.endswith(".md"):
                continue
            chemin = os.path.join(racine, nom)
            rel = os.path.relpath(chemin, CONTENU)
            meta, corps = front(lire(chemin))
            manque = [c for c in CHAMPS_OBLIGATOIRES if not meta.get(c)]
            if manque:
                erreurs.append(f"{rel} : champs manquants {', '.join(manque)}")
                continue
            if meta["section"] not in SECTIONS_VALIDES:
                erreurs.append(f"{rel} : section inconnue « {meta['section']} »")
                continue
            if not meta["url"].startswith("/") or not meta["url"].endswith("/"):
                erreurs.append(f"{rel} : url doit commencer et finir par « / »")
                continue
            if meta.get("parent") and (not meta["parent"].startswith("/") or not meta["parent"].endswith("/")):
                erreurs.append(f"{rel} : parent doit commencer et finir par « / »")
                continue
            try:
                ordre = int(meta["ordre"])
            except ValueError:
                erreurs.append(f"{rel} : ordre doit être un entier")
                continue
            docs.append({
                "fichier": rel, "titre": meta["title"], "desc": meta["description"],
                "url": meta["url"], "section": meta["section"], "parent": meta.get("parent", ""),
                "ordre": ordre, "corps": corps, "meta": meta,
            })
    urls = [d["url"] for d in docs]
    for d in docs:
        if urls.count(d["url"]) > 1:
            erreurs.append(f"{d['fichier']} : url en double {d['url']}")
        if d["parent"] and d["parent"] not in urls:
            erreurs.append(f"{d['fichier']} : parent inconnu {d['parent']}")
    return docs, erreurs


def tri(docs):
    return sorted(docs, key=lambda d: (d["ordre"], d["titre"]))


def enfants(docs, url):
    return tri([d for d in docs if d["parent"] == url])


def cartes_ressources(items):
    if not items:
        return ""
    lis = "".join(
        f'<li><a class="ressource" href="{d["url"]}"><span class="tag">{LIBELLE_SECTION.get(d["section"], "Lecture")}</span>'
        f'<strong>{html.escape(d["titre"])}</strong><span class="desc">{inline(description_seo(d["desc"]))}</span>'
        f'<span class="fleche">Lire →</span></a></li>'
        for d in items
    )
    return f'<ul class="ressources">{lis}</ul>'


def bloc_rendez_vous():
    return f"""<section class="cal" id="rendez-vous">
<h2>Parlons de votre situation en 30 minutes</h2>
<p>Un appel visio de 30 minutes, sans engagement, pour faire le point sur votre patrimoine et votre protection. Vous choisissez le créneau qui vous convient.</p>
<div id="cal-contact" class="cal-box" data-cal-namespace="30min"></div>
<p class="repli">Le calendrier ne s'affiche pas ? Appelez-nous au {TEL} ou écrivez-nous depuis cette page.</p>
</section>"""


def bloc_cta(d=None):
    titre = "Besoin d'un avis sur votre situation ?"
    texte = "Réservez un appel visio de 30 minutes. Vous repartez avec les points à traiter, dans l'ordre."
    return (f'<aside class="cta"><div><strong>{titre}</strong><p>{texte}</p></div>'
            f'<a class="bouton or" href="/contact/#rendez-vous">Réserver un appel</a></aside>')


def navigation(mobile=False):
    liens = []
    for url, libelle in NAV:
        liens.append(f'<a href="{url}">{libelle}</a>')
    return "".join(liens)


def pied(docs):
    return f"""<footer class="pied"><div class="conteneur">
<div class="colonnes">
<div class="marque"><a class="logo" href="/">expat<em>capital</em></a>
<p>Protéger, faire fructifier et transmettre le patrimoine des Français qui vivent à l'étranger.</p></div>
<div><strong>Accompagnement</strong><ul><li><a href="/accompagnement/">Méthode en quatre étapes</a></li><li><a href="/tarifs/">Tarifs et honoraires</a></li><li><a href="/faq/">Questions fréquentes</a></li></ul></div>
<div><strong>Expertises</strong><ul><li><a href="/patrimoine/">Patrimoine</a></li><li><a href="/protection/">Protection</a></li><li><a href="/zones/">Les six zones</a></li></ul></div>
<div><strong>Contact</strong><ul><li><a href="/a-propos/">À propos</a></li><li><a href="/contact/">Contact</a></li><li><a href="/contact/#rendez-vous">Prendre rendez-vous</a></li><li><a href="/mentions-legales/">Mentions légales</a></li><li><a href="/confidentialite/">Confidentialité</a></li></ul></div>
</div>
<p class="avertissement">Les informations publiées sur ce site sont données à titre pédagogique. Elles ne constituent pas un conseil personnalisé. Toute décision fiscale, juridique, patrimoniale ou d'assurance doit être prise après l'examen de votre situation. Les rémunérations éventuelles sont annoncées par écrit, avant toute mission : voir les <a href="/tarifs/">tarifs</a> et les <a href="/mentions-legales/">mentions légales</a>.</p>
<p class="copy">© {ANNEE} {NOM}. Tous droits réservés.</p>
</div></footer>"""


BANDEAU_COOKIES = """<div class="bandeau-cookies" id="bandeau-cookies" hidden>
<p>Ce site n'utilise que des cookies techniques nécessaires à son fonctionnement. Le calendrier de rendez-vous se charge à votre demande. <a href="/confidentialite/">En savoir plus</a>.</p>
<button type="button" id="accepter-cookies">J'ai compris</button>
</div>"""


def hero_accueil(meta):
    cta1 = meta.get("cta", "Réserver un appel de 30 minutes|/contact/#rendez-vous").split("|")
    cta2 = meta.get("cta2", "Découvrir la méthode|/accompagnement/").split("|")
    svg = """<svg viewBox="0 0 460 300" role="img" aria-label="Schéma : votre résidence, votre patrimoine et votre protection, reliés entre eux">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#d9c49a" stop-opacity=".2"/><stop offset="1" stop-color="#d9c49a" stop-opacity=".9"/></linearGradient></defs>
<path d="M70 150 L230 70 L390 150 L230 230 Z" fill="none" stroke="url(#g)" stroke-width="1.4" stroke-dasharray="4 6"/>
<path d="M70 150 L230 150 L390 150" fill="none" stroke="#d9c49a" stroke-opacity=".5" stroke-width="1"/>
<path d="M230 70 L230 230" fill="none" stroke="#d9c49a" stroke-opacity=".35" stroke-width="1"/>
<circle cx="230" cy="150" r="46" fill="#1c2e47" stroke="#d9c49a" stroke-width="1.4"/>
<text x="230" y="146" text-anchor="middle" font-family="Playfair Display, Georgia, serif" font-size="17" fill="#ffffff">Vous</text>
<text x="230" y="168" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#d9c49a" letter-spacing="1.4">AU CENTRE</text>
<g font-family="Inter, sans-serif" font-size="11" fill="#e6ebf2" letter-spacing="1.2">
<circle cx="70" cy="150" r="7" fill="#d9c49a"/><text x="70" y="186" text-anchor="middle">RÉSIDENCE</text>
<circle cx="230" cy="70" r="7" fill="#d9c49a"/><text x="230" y="52" text-anchor="middle">PATRIMOINE</text>
<circle cx="390" cy="150" r="7" fill="#d9c49a"/><text x="390" y="186" text-anchor="middle">PROTECTION</text>
<circle cx="230" cy="230" r="7" fill="#d9c49a"/><text x="230" y="262" text-anchor="middle">CALENDRIER</text>
</g></svg>"""
    return f"""<section class="hero"><div class="conteneur"><div class="hero-grille">
<div>
<p class="eyebrow">{html.escape(meta.get("surtitre", "Expatriés français"))}</p>
<h1>{inline(meta.get("h1", "")) if meta.get("h1") else ""}</h1>
<p class="chapo-hero">{inline(description_seo(meta["description"]))}</p>
<div class="hero-actions"><a class="bouton" href="{cta1[1]}">{html.escape(cta1[0])}</a><a class="bouton ghost" href="{cta2[1]}">{html.escape(cta2[0])}</a></div>
<ul class="hero-coches"><li>Une seule équipe, un seul fil conducteur</li><li>Rémunération annoncée par écrit</li><li>Rien ne démarre sans votre accord</li></ul>
</div>
<figure class="hero-visu"><h3>Votre situation, vue d'ensemble</h3><p class="legende">Trois sujets, traités ensemble parce qu'ils se répondent.</p>{svg}</figure>
</div></div></section>"""


def chaine_fil(d, par_url):
    """Fil d'Ariane : accueil, puis chaîne des parents, puis la page."""
    ancetres = []
    parent = d.get("parent")
    while parent and parent in par_url:
        p = par_url[parent]
        ancetres.insert(0, (p["url"], p["titre"][:40]))
        parent = p.get("parent")
    return [("/", "Accueil")] + ancetres + [(None, d["titre"][:60])]


def gabarit(titre, desc, url, corps, classe, ld=None, fil=None):
    canon = SITE_URL + url
    bloc_ld = ""
    if ld:
        bloc_ld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    fil_html = ""
    if fil:
        fil_html = ('<nav class="conteneur fil" aria-label="Fil d\'Ariane"><ol>'
                    + "".join(f'<li><a href="{u}">{html.escape(t)}</a></li>' if u else f'<li>{html.escape(t)}</li>' for u, t in fil)
                    + "</ol></nav>")
    return f"""<!doctype html>
<html lang="fr">
<head>
{GTM_HEAD}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{'noindex,nofollow' if NOINDEX else 'index,follow,max-image-preview:large'}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{NOM}">
<meta property="og:title" content="{html.escape(titre, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#0f1c2e">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={VERSION}">
{bloc_ld}
</head>
<body class="{classe}">
{GTM_BODY}
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="annonce"><div class="conteneur">
<span class="gauche">Consultation en visio de 30 minutes, sans engagement</span>
<span>Téléphone du cabinet : <a class="tel" href="tel:+33184163791">{html.escape(TEL)}</a></span>
</div></div>
<header class="haut"><div class="conteneur barre">
<a class="logo" href="/">expat<em>capital</em></a>
<nav class="menu" aria-label="Principal">{NAVIGATION_CACHE["bureau"]}</nav>
<div class="actions-haut">
<a class="bouton petit" href="/contact/#rendez-vous">Prendre rendez-vous</a>
<details class="repli-menu"><summary>Menu</summary><nav class="menu-mobile" aria-label="Principal, téléphone">{NAVIGATION_CACHE["mobile"]}</nav></details>
</div>
</div></header>
{fil_html}
<main id="contenu">
{corps}
</main>
{pied(DOCS_CACHE)}
{BANDEAU_COOKIES}
<script src="/assets/site.js?v={VERSION}" defer></script>
</body>
</html>
"""


def temps_lecture(corps):
    mots = len(re.sub(r"[#*>|\-:\[\]()]", " ", corps).split())
    return max(1, round(mots / 210))


def page_contenu(d, docs, par_url):
    """Page de contenu : en-tête, sommaire d'article, corps, appel à l'action."""
    meta = d["meta"]
    if d["url"] == "/" and meta.get("hero") == "oui":
        corps = hero_accueil(meta) + f'<div class="conteneur accueil-corps">{markdown_avec_blocs(d["corps"])}{bloc_cta(d)}</div>'
        ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": NOM,
              "description": d["desc"], "url": SITE_URL + "/", "areaServed": ["France", "Europe", "Amérique latine"],
              "knowsLanguage": "fr"}
        return gabarit(titre_seo(d["titre"]), description_seo(d["desc"]), d["url"], corps, "page-accueil", ld)

    corps_md = markdown_avec_blocs(d["corps"])
    if d["url"] == "/contact/":
        corps_md += bloc_rendez_vous()
    else:
        corps_md += bloc_cta(d)

    titres = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corps_md)
    sommaire = ""
    if len(titres) >= 3:
        liens = "".join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for i, t in titres)
        sommaire = f'<aside class="sommaire" aria-label="Sommaire"><p>Dans cette page</p><ol>{liens}</ol></aside>'
    pleine = "" if sommaire else " pleine"

    minutes = temps_lecture(d["corps"])
    libelle = LIBELLE_SECTION.get(d["section"], "")
    meta_html = f'<div class="meta-article"><span>{minutes} min de lecture</span>'
    if libelle:
        meta_html += f'<span>{libelle}</span>'
    meta_html += "</div>"

    entete = (f'<header class="entete"><div class="conteneur"><div class="entete-texte">'
              f'<h1>{html.escape(d["titre"])}</h1><p class="chapo">{inline(description_seo(d["desc"]))}</p>{meta_html}</div></div></header>')
    contenu = (f'<div class="conteneur"><div class="article{pleine}">'
               f'<div class="corps-texte">{corps_md}</div>{sommaire}</div></div>')
    fil = chaine_fil(d, par_url)
    ld = {"@context": "https://schema.org", "@type": "Article" if d["section"] in ("guide", "blog", "assurance") else "WebPage",
          "headline": d["titre"], "description": description_seo(d["desc"]), "url": SITE_URL + d["url"],
          "inLanguage": "fr-FR", "dateModified": AUJOURDHUI}
    classe = "page-" + d["section"]
    return gabarit(titre_seo(d["titre"]), description_seo(d["desc"]), d["url"], entete + contenu, classe, ld, fil)


def page_hub(d, docs, par_url):
    """Page avec des enfants : texte de présentation, puis cartes des sous-pages."""
    kids = enfants(docs, d["url"])
    corps_md = markdown_avec_blocs(d["corps"])
    if kids:
        corps_md += (f'<section class="section-liste"><div class="entete-section"><h2>Sur ce thème</h2></div>'
                     f'{cartes_ressources(kids)}</section>')
    corps_md += bloc_cta(d)
    entete = (f'<header class="entete"><div class="conteneur"><div class="entete-texte">'
              f'<h1>{html.escape(d["titre"])}</h1><p class="chapo">{inline(description_seo(d["desc"]))}</p></div></div></header>')
    contenu = f'<div class="conteneur"><div class="article pleine"><div class="corps-texte">{corps_md}</div></div></div>'
    fil = chaine_fil(d, par_url)
    return gabarit(titre_seo(d["titre"]), description_seo(d["desc"]), d["url"], entete + contenu, "page-hub", None, fil)


def sitemap(urls):
    lignes = "\n".join(f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{AUJOURDHUI}</lastmod></url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + lignes + "\n</urlset>\n")


def liens_internes(pages):
    """Liste les liens internes qui ne pointent vers aucune page générée."""
    connues = set(pages.keys())
    casses = []
    for url, page in pages.items():
        for href in re.findall(r'href="([^"]+)"', page):
            if href.startswith(("http", "mailto:", "tel:", "#", "data:")):
                continue
            cible = href.split("#")[0]
            if not cible:
                continue
            if not cible.endswith("/") and "." not in cible.rsplit("/", 1)[-1]:
                cible += "/"
            if cible not in connues and not cible.startswith("/assets/"):
                casses.append((url, href))
    return casses


def controles_texte(docs):
    """Contrôles éditoriaux : tirets cadratins, tutoiement, longueurs des balises."""
    alertes = {"cadratin": [], "tutoiement": [], "titre": [], "description_courte": [], "description_coupee": []}
    tu = re.compile(r"(?<![\w/.-])(tu|ton|ta|tes|toi|te)(?![\w/.-])", re.IGNORECASE)
    for d in docs:
        texte = d["titre"] + " " + d["desc"] + " " + d["corps"]
        if "\u2014" in texte:
            alertes["cadratin"].append(d["fichier"])
        visible = re.sub(r"\]\([^)]*\)|href=\"[^\"]*\"", " ", d["corps"])
        m = tu.search(visible)
        if m:
            alertes["tutoiement"].append(f'{d["fichier"]} : « {m.group(0)} » (à relire)')
        if len(titre_seo(d["titre"])) > TITRE_MAX:
            alertes["titre"].append(d["fichier"])
        if len(d["desc"]) < DESC_MIN:
            alertes["description_courte"].append(f'{d["fichier"]} ({len(d["desc"])} car.)')
        elif len(d["desc"]) > DESC_MAX:
            alertes["description_coupee"].append(d["fichier"])
    return alertes


def controle_redirections(urls_pages):
    """Vérifie que chaque nouvelle URL de la table de redirections existe ; ne déploie rien."""
    if not os.path.exists(REDIRECTIONS):
        return [], 0
    manquantes = []
    total = 0
    with open(REDIRECTIONS, encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            total += 1
            cible = ligne["nouvelle_url"]
            if cible not in urls_pages:
                manquantes.append(f'{ligne["ancienne_url"]} -> {cible}')
    return manquantes, total


def main():
    docs, erreurs = charger()
    if erreurs:
        print("Erreurs d'en-tête :")
        for e in erreurs:
            print("  -", e)
        sys.exit(1)

    DOCS_CACHE.clear()
    DOCS_CACHE.extend(docs)
    par_url = {d["url"]: d for d in docs}
    NAVIGATION_CACHE["bureau"] = navigation()
    NAVIGATION_CACHE["mobile"] = navigation(mobile=True)

    pages = {}
    for d in docs:
        if enfants(docs, d["url"]):
            pages[d["url"]] = page_hub(d, docs, par_url)
        else:
            pages[d["url"]] = page_contenu(d, docs, par_url)

    if os.path.isdir(SITE):
        shutil.rmtree(SITE)
    os.makedirs(SITE)
    for url, page in pages.items():
        dossier = os.path.join(SITE, url.strip("/"))
        os.makedirs(dossier, exist_ok=True)
        with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)

    shutil.copytree(ASSETS, os.path.join(SITE, "assets"))
    with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(sorted(pages.keys())))
    with open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\n" + ("Disallow: /\n" if NOINDEX else "Allow: /\n") + f"Sitemap: {SITE_URL}/sitemap.xml\n")

    print(f"{len(pages)} pages générées dans site/.")
    alertes = controles_texte(docs)
    for cle, libelle in [("cadratin", "Tirets cadratins"), ("tutoiement", "Tutoiement possible"),
                         ("titre", "Titres encore trop longs"), ("description_courte", "Descriptions sous 140 caractères (à rédiger)"),
                         ("description_coupee", "Descriptions au-delà de 160 caractères (coupées automatiquement)")]:
        if alertes[cle]:
            print(f"{libelle} ({len(alertes[cle])}) :")
            for a in alertes[cle][:60]:
                print("  -", a)
    manquantes, total_redir = controle_redirections(set(pages.keys()))
    print(f"Redirections prévues : {total_redir} ; cibles absentes : {len(manquantes)}")
    for m in manquantes[:20]:
        print("  -", m)

    casses = liens_internes(pages)
    if casses:
        print("Liens internes cassés :")
        for source, cible in casses:
            print(f"  - {source} -> {cible}")
        sys.exit(2)
    print("Aucun lien interne cassé.")


if __name__ == "__main__":
    main()
