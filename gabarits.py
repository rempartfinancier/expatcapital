"""Expat Capital : gabarits HTML (système visuel « carnet de conseiller »).

Module importé par build.py. Toutes les fonctions sont pures : elles reçoivent des données, renvoient une
chaîne HTML, et n'écrivent rien. Seule exception : la lecture (mise en cache) des SVG de assets/pictos/ et
de assets/carte-zones.svg. Aucune dépendance. Aucun appel tiers : ni police téléchargée, ni GTM, ni bandeau.

------------------------------------------------------------------------------------------------------
INTERFACE AVEC build.py (lot 1)
------------------------------------------------------------------------------------------------------
Réglages (modifiables avant les appels : gabarits.CONFIG.update(...))
    CONFIG = {"site_url": "https://expatcapital.fr", "version": "", "annee": 2026, "noindex": False,
              "tel": "+33 1 84 16 37 91", "nom": "Expat Capital"}
    THEMES  : liste ordonnée de dicts {slug, libelle, court}; l'URL du hub est "/<slug>/"
    ZONES   : liste ordonnée de dicts {slug, libelle}; l'URL de la zone est "/<slug>/"

Document (dict `d`, ou `doc` pour une carte), clés lues. Tout est optionnel sauf url, titre, desc.
    url, titre, desc            str
    type                        "page" | "hub-theme" | "zone" | "guide-pays" | "fiche" | "article" | "parcours"
    theme                       slug du thème, ou "a, b" (le premier donne la couleur du filet)
    zones                       liste de slugs de zones, ou ["toutes"]
    pays                        str (libellé affichable)
    maj                         "AAAA-MM-JJ"
    minutes                     int, durée de lecture
    corps_html                  HTML du corps rendu par build.py (h2 avec id="…")
    resume_html                 HTML du résumé encadré de tête (article)
    sommaire                    liste de (id, texte), sinon déduit des <h2 id> de corps_html
    fil                         liste de (url ou None, libellé) pour le fil d'Ariane (accueil exclu : ajouté ici)
    h1, surtitre                accueil : titre éditorial, sur-titre
    zone                        slug de la zone (page_zone)
    faq_html                    HTML de la FAQ du thème (page_hub)
    noindex                     True pour exclure la page (composants)

Fonctions de page (renvoient le document HTML complet)
    gabarit(titre, desc, url, corps, classe="", ld=None, fil=None, noindex=None) -> str
    page_accueil(d, themes_docs, prioritaires, parcours=None) -> str
          themes_docs : {slug_theme: [doc, doc, doc]}, prioritaires : [6 docs]
    page_hub(d, sections, faq_html="") -> str
          sections : [{"titre": str, "intro": str|"", "docs": [doc, ...]}, ...]  (3 ou 4 sous-sections)
    page_zones(d, zones_docs) -> str            index des six zones; zones_docs : {slug_zone: doc}
    page_zone(d, par_theme, pays_docs) -> str   par_theme : {slug_theme: [doc, ...]}, pays_docs : [doc, ...]
    page_article(d, liens) -> str               liens : {"hub": doc|None, "lies": [doc, doc, doc]}
    page_simple(d) -> str                       pages institutionnelles, accompagnement, parcours
    page_contact(d) -> str                      page_simple + bloc rendez-vous (façade Cal.com)
    page_plan(d, groupes) -> str                groupes : [(titre, [(url, libellé), ...]), ...]
    page_404(d) -> str

Fragments (pour build.py, qui les appelle en traitant les blocs `:::`)
    cartes(docs, contexte="theme") -> str       liste de cartes article; contexte "theme" | "zone" | "accueil"
    carte_article(doc, contexte="theme") -> str
    picto(slug_theme) -> str                    SVG inline du pictogramme
    carte_zones(actif=None) -> str              SVG inline de la carte; actif = slug de zone mise en avant
    bloc_figure(svg, legende, source="", large=False) -> str       :::figure
    bloc_encadre(genre, corps_html) -> str      :::encadre; genre : retenir | attention | exemple | verifier | note
    bloc_frise(jalons) -> str                   :::frise; jalons : [(titre, corps_html), ...]
    bloc_zones(lignes) -> str                   :::zones; lignes : [(slug_zone, corps_html)] dans l'ordre ZONES
    bloc_etapes(items) -> str                   :::etapes; items : [(titre, corps_html), ...]
    bloc_faq(items) -> str                      :::faq; items : [(question, reponse_html), ...]
    tableau(entetes, lignes, legende) -> str    entetes : [html], lignes : [[html]]; cases « Couvert », « Non couvert »,
                                                « Selon contrat » en tête de cellule : symbole + texte ajoutés
    bloc_cta(titre=None, texte=None, libelle="Réserver un appel", url="/contact/#rendez-vous") -> str
    bloc_rendez_vous() -> str                   façade du calendrier (site.js charge Cal.com au clic)
    date_fr(iso) -> str                         "4 décembre 2026"

Contrat CSS : le HTML produit s'appuie sur assets/style.css. Le corps rendu par build.py doit être posé dans un
élément de classe « prose » (déjà fait ici) : h2 avec id, h3, p, ul, ol, blockquote, table sans classe.
------------------------------------------------------------------------------------------------------
"""
import functools
import hashlib
import html
import json
import os
import re
import importlib.util

ICI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ICI, "assets")

CONFIG = {"site_url": "https://expatcapital.fr", "version": "", "annee": 2026, "noindex": False,
          "tel": "+33 1 84 16 37 91", "nom": "Expat Capital"}

THEMES = [
    {"slug": "epargne-investissement", "libelle": "Épargne et investissement",
     "court": "Épargne, placements, retraite : l'ordre dans lequel les construire quand on change de pays."},
    {"slug": "protection-prevoyance", "libelle": "Protection et prévoyance",
     "court": "Décès, invalidité, arrêt de travail : ce qui protège la famille quand l'employeur ou l'État ne suit plus."},
    {"slug": "assurances-rapatriement", "libelle": "Assurances et rapatriement",
     "court": "Santé, invalidité, assistance et rapatriement : ce qui est couvert, par qui, jusqu'où."},
    {"slug": "transmission-succession", "libelle": "Transmission et succession",
     "court": "Testament, héritiers, droits de succession : ce qui se passe quand deux pays réclament le même dossier."},
    {"slug": "fiscalite-residence", "libelle": "Fiscalité et résidence",
     "court": "Résidence fiscale, conventions, déclarations : savoir où l'on est imposé, et sur quoi."},
]
ZONES = [
    {"slug": "europe", "libelle": "Europe"},
    {"slug": "amerique-latine", "libelle": "Amérique latine"},
    {"slug": "amerique-du-nord", "libelle": "Amérique du Nord"},
    {"slug": "afrique", "libelle": "Afrique"},
    {"slug": "asie-pacifique", "libelle": "Asie-Pacifique"},
    {"slug": "moyen-orient", "libelle": "Moyen-Orient"},
]
PARCOURS_DEFAUT = [
    ("Je prépare mon départ", "Avant de partir, quelques décisions sont difficiles à corriger plus tard.", "/accompagnement/avant-le-depart/"),
    ("Je vis à l'étranger", "Déjà sur place : faire le point, combler les trous, mettre de l'ordre.", "/accompagnement/deja-installe/"),
    ("Je prépare mon retour", "Revenir en France se prépare avec un an d'avance sur les contrats et les impôts.", "/fiscalite-residence/retour-en-france-fiscal-patrimonial/"),
]
LIBELLE_TYPE = {"guide-pays": "Guide pays", "fiche": "Fiche locale", "article": "Article", "parcours": "Parcours",
                "hub-theme": "Thème", "zone": "Zone", "page": ""}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
STATUTS = {"couvert": ("✓", "oui"), "non couvert": ("✕", "non"), "selon contrat": ("~", "sel")}

_T = {t["slug"]: t for t in THEMES}
_Z = {z["slug"]: z for z in ZONES}


def e(s):
    return html.escape(str(s), quote=True)


def _composant(nom):
    """Charge composants/<nom>.py par son chemin (build.py importe ce fichier sans modifier sys.path)."""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "composants", nom + ".py")
    spec = importlib.util.spec_from_file_location("composants_" + nom, chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_MENU = _composant("menu")
_FAQ = _composant("faq")
_CARTE = _composant("carte")
_SITUATION = _composant("situation")
_FRISE = _composant("frise")
_ONGLETS = _composant("onglets")


def date_fr(iso):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", iso or "")
    if not m:
        return ""
    j = int(m.group(3))
    return f"{'1er' if j == 1 else j} {MOIS[int(m.group(2)) - 1]} {m.group(1)}"


def _themes_de(d):
    return [t.strip() for t in str(d.get("theme", "")).split(",") if t.strip() in _T]


def _zones_de(d):
    z = d.get("zones") or []
    if isinstance(z, str):
        z = [x.strip() for x in z.split(",")]
    return [x for x in z if x]


def etiquette_zones(d):
    z = _zones_de(d)
    if not z or "toutes" in z:
        return "Toutes zones" if z else ""
    if len(z) == 1:
        return _Z.get(z[0], {"libelle": z[0]})["libelle"]
    return f"{len(z)} zones"


# ----------------------------------------------------------------------------- SVG inline

@functools.lru_cache(maxsize=None)
def _svg(chemin):
    with open(os.path.join(ASSETS, chemin), encoding="utf-8") as f:
        s = f.read().strip()
    return re.sub(r"^<\?xml[^>]*>\s*", "", s)


def picto(slug):
    try:
        return _svg(f"pictos/{slug}.svg").replace('width="64" height="64" ', "", 1)
    except OSError:
        return ""


def carte_zones(actif=None):
    s = _svg("carte-zones.svg")
    if actif in _Z:
        s = s.replace(f'<a href="/{actif}/" data-zone="{actif}">', f'<a href="/{actif}/" data-zone="{actif}" class="actif" aria-current="true">', 1)
    return s


# ----------------------------------------------------------------------------- cartes et blocs

def carte_article(doc, contexte="theme"):
    t = (_themes_de(doc) or [""])[0]
    sur = []
    if contexte != "theme" and t:
        sur.append(_T[t]["libelle"])
    if doc.get("pays"):
        sur.append(doc["pays"])
    else:
        z = etiquette_zones(doc)
        if z and contexte != "zone":
            sur.append(z)
    if not sur:
        sur.append(LIBELLE_TYPE.get(doc.get("type", ""), "") or "Lecture")
    duree = f'<span class="duree">{int(doc["minutes"])} min</span>' if doc.get("minutes") else ""
    return (f'<article class="carte t-{t or "neutre"}"><p class="sur">{e(" · ".join(sur))}</p>'
            f'<h3><a href="{e(doc["url"])}">{e(doc["titre"])}</a></h3>'
            f'<p class="desc">{e(doc.get("desc", ""))}</p>{duree}</article>')


def cartes(docs, contexte="theme"):
    if not docs:
        return ""
    return '<div class="cartes">' + "".join(carte_article(x, contexte) for x in docs) + "</div>"


def cartes_limitees(docs, contexte="theme", n=4):
    if len(docs) <= n:
        return cartes(docs, contexte)
    return (cartes(docs[:n], contexte) + f'<details class="reste"><summary>Voir les {len(docs) - n} autres</summary>'
            + cartes(docs[n:], contexte) + "</details>")


def bloc_figure(svg, legende, source="", large=False):
    src = f'<span class="source">Source : {e(source)}</span>' if source else ""
    return (f'<figure class="schema{" large" if large else ""}" tabindex="0">{svg}'
            f'<figcaption><span>{legende}</span>{src}</figcaption></figure>')


ENCADRES = {"retenir": "À retenir", "attention": "Attention", "exemple": "Exemple chiffré", "verifier": "À vérifier", "note": "En marge"}


def bloc_encadre(genre, corps_html):
    genre = genre if genre in ENCADRES else "retenir"
    balise = "aside" if genre == "note" else "div"
    return (f'<{balise} class="encadre {genre}"><p class="etiquette">{ENCADRES[genre]}</p>'
            f'<div class="corps">{corps_html}</div></{balise}>')


def bloc_frise(jalons):
    lis = "".join(f'<li><span class="jalon" aria-hidden="true"></span><h3>{t}</h3>{c}</li>' for t, c in jalons)
    return f'<ol class="frise">{lis}</ol>'


def bloc_etapes(items):
    return '<ol class="etapes">' + "".join(f"<li><h3>{t}</h3>{c}</li>" for t, c in items) + "</ol>"


def bloc_faq(items):
    return _FAQ.bloc_faq(items)


def frise_retour():
    return _FRISE.frise_retour()


def bloc_zones(lignes, initial=0):
    panneaux = [(_Z.get(slug, {"libelle": slug})["libelle"], corps) for slug, corps in lignes]
    return _ONGLETS.onglets(panneaux, initial=initial, etiquette="Ce qui change selon la zone")


def _case(c):
    bas = re.sub(r"<[^>]+>", "", c).strip().lower()
    for mot, (sym, cls) in STATUTS.items():
        if bas.startswith(mot):
            return f'<span class="statut {cls}" aria-hidden="true">{sym}</span> {c}'
    return c


def tableau(entetes, lignes, legende):
    th = "".join(f'<th scope="col">{h}</th>' for h in entetes)
    trs = ""
    for l in lignes:
        trs += f'<tr><th scope="row">{l[0]}</th>' + "".join(f"<td>{_case(c)}</td>" for c in l[1:]) + "</tr>"
    return (f'<div class="table-wrap" tabindex="0"><table><caption>{legende}</caption>'
            f"<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>")


def bloc_cta(titre=None, texte=None, libelle="Réserver un appel", url="/contact/#rendez-vous"):
    titre = titre or "Une question sur votre situation ?"
    texte = texte or "Un appel de 30 minutes en visio, sans engagement : nous vous disons si nous pouvons vous aider, et par où commencer."
    return (f'<aside class="cta" aria-label="Prendre rendez-vous"><div><p class="cta-titre">{e(titre)}</p><p>{e(texte)}</p></div>'
            f'<a class="bouton" href="{e(url)}">{e(libelle)}</a></aside>')


def bloc_rendez_vous():
    return (f'<section class="rdv" id="rendez-vous"><h2>Parlons de votre situation en 30 minutes</h2>'
            f"<p>Un appel en visio, sans engagement. Vous choisissez le créneau.</p>"
            f'<div id="cal-contact" class="cal-box"><button type="button" class="bouton" data-cal>Afficher le calendrier</button>'
            f'<p class="note-cal">Le calendrier est fourni par Cal.com. Il ne se charge qu\'après votre clic.</p></div>'
            f'<p class="repli">Sans calendrier : appelez le <a href="tel:{re.sub(r"[^+0-9]", "", CONFIG["tel"])}">{e(CONFIG["tel"])}</a>.</p></section>')


# ----------------------------------------------------------------------------- structure commune

def _liens_theme(cls=""):
    return "".join(f'<li><a href="/{t["slug"]}/">{e(t["libelle"])}</a></li>' for t in THEMES)


def _liens_zone():
    return "".join(f'<li><a href="/{z["slug"]}/">{e(z["libelle"])}</a></li>' for z in ZONES)


def logo():
    return f'<a class="logo" href="/" aria-label="{e(CONFIG["nom"])}, accueil">Expat<em>Capital</em></a>'


def entete_site():
    return f"""<header class="haut"><div class="conteneur barre">
{logo()}
<nav class="menu" aria-label="Principal"><ul>
<li class="mega-li">{_MENU.menu_deroulant("Thèmes", _MENU.panneau_themes(THEMES, picto))}</li>
<li class="mega-li">{_MENU.menu_deroulant("Zones", _MENU.panneau_zones(ZONES))}</li>
<li><a href="/accompagnement/">Accompagnement</a></li>
<li><a href="/a-propos/">À propos</a></li>
</ul></nav>
<a class="bouton petit" href="/contact/#rendez-vous">Prendre rendez-vous</a>
<details class="menu-mobile"><summary>Menu</summary><nav aria-label="Principal, mobile">
<p>Thèmes</p><ul>{_liens_theme()}</ul><p>Zones</p><ul>{_liens_zone()}<li><a href="/zones/">Carte des zones</a></li></ul>
<ul class="plus"><li><a href="/accompagnement/">Accompagnement</a></li><li><a href="/a-propos/">À propos</a></li><li><a href="/contact/#rendez-vous">Prendre rendez-vous</a></li></ul>
</nav></details>
</div></header>"""


def pied_site():
    tel = re.sub(r"[^+0-9]", "", CONFIG["tel"])
    return f"""<footer class="pied"><div class="conteneur">
<div class="plan">
<div><p>Thèmes</p><ul>{_liens_theme()}</ul></div>
<div><p>Zones</p><ul>{_liens_zone()}</ul></div>
<div><p>Accompagnement</p><ul><li><a href="/accompagnement/">L'offre</a></li><li><a href="/accompagnement/#tarifs">Tarifs</a></li><li><a href="/questions/">Questions fréquentes</a></li><li><a href="/contact/#rendez-vous">Prendre rendez-vous</a></li></ul></div>
<div><p>Le cabinet</p><ul><li><a href="/a-propos/">À propos</a></li><li><a href="/contact/">Contact</a></li><li><a href="/plan-du-site/">Plan du site</a></li><li><a href="/mentions-legales/">Mentions légales</a></li><li><a href="/confidentialite/">Confidentialité</a></li></ul></div>
</div>
<p class="avertissement">Les informations publiées sur ce site sont données à titre pédagogique. Elles ne constituent pas un conseil personnalisé. Toute décision fiscale, juridique, patrimoniale ou d'assurance doit être prise après l'examen de votre situation. Les rémunérations éventuelles sont annoncées par écrit, avant toute mission : voir les <a href="/accompagnement/#tarifs">tarifs</a> et les <a href="/mentions-legales/">mentions légales</a>.</p>
<p class="copy">{logo().replace('class="logo"', 'class="logo petit"')} · Téléphone : <a href="tel:{tel}">{e(CONFIG["tel"])}</a> · © {CONFIG["annee"]} {e(CONFIG["nom"])}</p>
</div></footer>"""


def fil_ariane(fil):
    items = [("/", "Accueil")] + list(fil or [])
    lis = "".join(f'<li><a href="{e(u)}">{e(t)}</a></li>' if u else f'<li aria-current="page">{e(t)}</li>' for u, t in items)
    return f'<nav class="conteneur fil" aria-label="Fil d\'Ariane"><ol>{lis}</ol></nav>'


def balises_partage(titre, url):
    """og:image et twitter:image. Images faites par outils/og/generer.mjs ; image de secours sinon."""
    nom = ("accueil" if url == "/" else "--".join(x for x in url.replace(".html", "").split("/") if x)) + ".jpg"
    if not os.path.isfile(os.path.join(ASSETS, "og", nom)):
        nom = "defaut.jpg"
    try:
        with open(os.path.join(ASSETS, "og", nom), "rb") as f:
            v = hashlib.sha1(f.read()).hexdigest()[:8]
    except OSError:
        return ""
    image = e(f"{CONFIG['site_url']}/assets/og/{nom}?v={v}")
    return (f'<meta property="og:image" content="{image}">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{e(titre)}">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:image" content="{image}">\n')


def gabarit(titre, desc, url, corps, classe="", ld=None, fil=None, noindex=None):
    noindex = CONFIG["noindex"] if noindex is None else noindex
    canon = CONFIG["site_url"] + url
    bloc_ld = ""
    if ld:
        bloc_ld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    v = f"?v={CONFIG['version']}" if CONFIG["version"] else ""
    robots = "noindex,nofollow" if noindex else "index,follow,max-image-preview:large"
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canon)}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{e(CONFIG["nom"])}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canon)}">
{balises_partage(titre, url)}<meta name="theme-color" content="#F7F7F7">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css{v}">
{bloc_ld}</head>
<body class="{e(classe)}">
<a class="skip" href="#contenu">Aller au contenu</a>
{entete_site()}
{fil_ariane(fil) if fil else ""}
<main id="contenu">
{corps}
</main>
{pied_site()}
<script src="/assets/site.js{v}" defer></script>
</body>
</html>
"""


def _ld(d, genre="WebPage"):
    return {"@context": "https://schema.org", "@type": genre, "headline": d["titre"], "description": d.get("desc", ""),
            "url": CONFIG["site_url"] + d["url"], "inLanguage": "fr-FR",
            **({"dateModified": d["maj"]} if d.get("maj") else {})}


# Photos d'en-tête : nom de fichier -> (auteur, texte alternatif, largeur, hauteur)
PHOTOS = {
    "hub-epargne": ("Kate Kasiutich", "Image d'ouverture du thème épargne et investissement", 1600, 700),
    "hub-protection": ("freddie marriage", "Image d'ouverture du thème protection et prévoyance", 1600, 800),
    "hub-assurances": ("Johny Goerend", "Image d'ouverture du thème assurances et rapatriement", 1600, 800),
    "hub-transmission": ("Victor Bouton", "Image d'ouverture du thème transmission et succession", 1600, 700),
    "hub-fiscalite": ("Paulina Milde-Jachowska", "Image d'ouverture du thème fiscalité et résidence", 1600, 800),
    "zone-europe": ("Luca Micheli", "Paysage européen, image d'ouverture de la zone Europe", 1600, 700),
    "zone-amerique-latine": ("Raphael Nogueira", "Paysage d'Amérique latine, image d'ouverture de la zone", 1600, 800),
    "zone-amerique-du-nord": ("Luca Bravo", "Paysage d'Amérique du Nord, image d'ouverture de la zone", 1600, 800),
    "zone-afrique": ("Peter Burdon", "Paysage d'Afrique, image d'ouverture de la zone", 1600, 500),
    "zone-asie-pacifique": ("Louie Martinez", "Paysage d'Asie-Pacifique, image d'ouverture de la zone", 1600, 800),
    "zone-moyen-orient": ("David Rodrigo", "Paysage du Moyen-Orient, image d'ouverture de la zone", 1600, 800),
    "article-rapatriement": ("Tasha Kostyuk", "Image d'ouverture de l'article sur le rapatriement sanitaire", 1600, 800),
    "article-retour-france": ("Sugarman Joe", "Image d'ouverture de l'article sur le retour en France", 1600, 800),
    "article-succession": ("Michael D Beckwith", "Image d'ouverture de l'article sur la succession", 1600, 600),
}
PHOTO_ARTICLES = {
    "rapatriement-sanitaire-assistance": "article-rapatriement",
    "retour-en-france-fiscal-patrimonial": "article-retour-france",
    "droits-de-succession-et-de-donation": "article-succession",
}


# ----------------------------------------------------------------------------- médias Colombie (photos et vidéos du collègue sur place)

LEGENDE_COLOMBIE = "Photo : collègue sur place, Colombie"
PHOTOS_COLOMBIE = {
    "zone": ("zone-amerique-latine", "Vue sur une grande ville au pied de montagnes boisées, avec ses immeubles et ses quartiers résidentiels", 1600, 700),
    "cafe": ("cafe-travail", "Table ronde en bois sur une terrasse, avec un ordinateur portable ouvert et une tasse de thé sur sa soucoupe", 1600, 900),
    "quartiers": ("quartiers-colline", "Quartiers de maisons en brique sur une colline, avec des montagnes et un ciel nuageux à l'horizon", 1600, 900),
}
# page (dernier segment de l'url) -> photo
PHOTO_PAGES_COLOMBIE = {"colombie": "quartiers", "vivre-en-colombie-au-quotidien": "cafe"}

VIDEOS_COLOMBIE = {
    "etoile-ville-nuit": ("Une étoile décorative au-dessus des lumières de la ville",
                          "Figures en habits colorés sous une grande étoile ornée de fanions, devant la ville illuminée la nuit.", 720, 1280),
    "escalier-vue-nuit": ("Vue de nuit depuis un escalier couvert",
                          "Au-dessus d'un escalier mécanique, une rue éclairée et une statue sur les hauteurs, de nuit.", 576, 1024),
    "vallee-jour": ("La vallée de jour, depuis un sentier",
                    "Collines, quartiers et immeubles dans la vallée, vus depuis un sentier en hauteur par temps nuageux.", 576, 1024),
    "librairie-cafe": ("Un café-librairie",
                       "Étagères de livres du sol au plafond et ambiance tamisée dans un café.", 352, 624),
    "terrasse-cafe": ("Une salle de café sous verrière",
                      "Grande salle de café avec une verrière bleutée, des plantes et des tableaux au mur.", 720, 405),
    "cafe-lumieres": ("Un café aux lumières chaudes",
                      "Plantes, bougies et petites lumières dans un café, vus depuis la mezzanine.", 720, 405),
    "lanternes-cafe": ("Des lanternes colorées dans un café",
                       "Lanternes en verre coloré, étagères et boule à facettes dans la salle d'un café.", 720, 405),
    "escalier-vert": ("Un escalier de bar en bois",
                      "Escalier en bois entouré de plantes et de guirlandes lumineuses, avec un drapeau jaune, bleu et rouge.", 720, 405),
}
VIDEOS_ZONE_COLOMBIE = ["etoile-ville-nuit", "escalier-vue-nuit", "vallee-jour"]
VIDEOS_GALERIE_COLOMBIE = ["librairie-cafe", "terrasse-cafe", "cafe-lumieres", "lanternes-cafe", "escalier-vert"]
GALERIE_PAGES_COLOMBIE = {"vivre-en-colombie-au-quotidien": VIDEOS_GALERIE_COLOMBIE}


def photo_colombie(cle):
    """Photo du collègue sur place, même gabarit que photo()."""
    if cle not in PHOTOS_COLOMBIE:
        return ""
    nom, alt, w, h = PHOTOS_COLOMBIE[cle]
    return (f'<figure class="photo"><img src="/assets/photos/colombie/{nom}.jpg" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption>{e(LEGENDE_COLOMBIE)}</figcaption></figure>')


def video_colombie(cle):
    """Vidéo lancée au clic seulement : controls, preload="none", sans autoplay, sans piste audio."""
    if cle not in VIDEOS_COLOMBIE:
        return ""
    titre, legende, w, h = VIDEOS_COLOMBIE[cle]
    src = f"/assets/video/colombie/{cle}"
    return (f'<figure class="video-colombie"><video controls preload="none" playsinline poster="{src}.jpg" width="{w}" height="{h}" '
            f'aria-label="{e(titre)}"><source src="{src}.mp4" type="video/mp4">'
            f'Votre navigateur ne lit pas cette vidéo.</video>'
            f'<figcaption><strong>{e(titre)}.</strong> {e(legende)} <span class="credit">Vidéo : collègue sur place, Colombie. Sans son.</span></figcaption></figure>')


def bloc_videos_colombie(cles, titre, niveau=2):
    items = "".join(video_colombie(c) for c in cles)
    if not items:
        return ""
    return f'<section class="videos-colombie"><h{niveau}>{e(titre)}</h{niveau}><div class="videos-grille">{items}</div></section>'


def photo(nom):
    if nom not in PHOTOS:
        return ""
    auteur, alt, w, h = PHOTOS[nom]
    return (f'<figure class="photo"><img src="/assets/photos/{nom}.jpg" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption>Photo : {e(auteur)}, Unsplash</figcaption></figure>')


def _entete(d, picto_theme=None, extra=""):
    p = f'<div class="entete-picto">{picto(picto_theme)}</div>' if picto_theme else ""
    return (f'<header class="entete"><div class="conteneur">{p}<div><h1>{e(d["titre"])}</h1>'
            f'<p class="chapo">{e(d.get("desc", ""))}</p>{extra}</div></div></header>')


def _sommaire(d):
    s = d.get("sommaire")
    if s is None:
        s = [(i, re.sub(r"<[^>]+>", "", t)) for i, t in re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', d.get("corps_html", ""))]
    if len(s) < 3:
        return ""
    lis = "".join(f'<li><a href="#{e(i)}">{e(t)}</a></li>' for i, t in s)
    return f'<nav class="sommaire" aria-label="Sommaire"><details open><summary>Dans cet article</summary><ol>{lis}</ol></details></nav>'


def _meta(d):
    m = []
    for t in _themes_de(d)[:1]:
        m.append(("Thème", f'<a href="/{t}/">{e(_T[t]["libelle"])}</a>'))
    z = etiquette_zones(d)
    if d.get("pays"):
        z = d["pays"]
    if z:
        m.append(("Zone", e(z)))
    if d.get("maj"):
        m.append(("Mis à jour le", f'<time datetime="{e(d["maj"])}">{date_fr(d["maj"])}</time>'))
    if d.get("minutes"):
        m.append(("Lecture", f'{int(d["minutes"])} min'))
    if not m:
        return ""
    return '<dl class="meta">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in m) + "</dl>"


# ----------------------------------------------------------------------------- pages

def page_article(d, liens=None):
    liens = liens or {}
    t = (_themes_de(d) or [""])[0]
    hub = liens.get("hub")
    entete = (f'<header class="entete entete-article t-{t or "neutre"}"><div class="conteneur"><h1>{e(d["titre"])}</h1>'
              f'<p class="chapo">{e(d.get("desc", ""))}</p>{_meta(d)}</div></header>')
    marge = (f'{_sommaire(d)}<p class="lien-marge"><a href="/contact/#rendez-vous">Une question sur ce sujet ? Parlons-en en 30 minutes.</a></p>')
    resume = f'<div class="resume"><p class="etiquette">En bref</p>{d["resume_html"]}</div>' if d.get("resume_html") else ""
    corps = (f'<div class="conteneur"><div class="article"><div class="marge">{marge}</div>'
             f'<div class="texte">{photo(PHOTO_ARTICLES.get(d["url"].strip("/").split("/")[-1], "")) or photo_colombie(PHOTO_PAGES_COLOMBIE.get(d["url"].strip("/").split("/")[-1], ""))}{resume}<div class="prose">{d.get("corps_html", "")}</div></div></div></div>')
    suite = ""
    lies = liens.get("lies") or []
    if lies or hub:
        retour = (f'<p class="retour">Tout le thème : <a href="{e(hub["url"])}">{e(hub["titre"])}</a></p>' if hub else "")
        suite = f'<section class="conteneur suite"><h2>Pour aller plus loin</h2>{cartes(lies, "accueil")}{retour}</section>'
    cta = f'<div class="conteneur">{bloc_cta()}</div>'
    genre = "Article" if d.get("type") in ("article", "guide-pays", "fiche", "parcours") else "WebPage"
    return gabarit(d["titre"], d.get("desc", ""), d["url"], entete + corps + suite + cta, f"page-article t-{t or 'neutre'}",
                   _ld(d, genre), d.get("fil"), d.get("noindex"))


def page_simple(d):
    _slug = d["url"].strip("/").split("/")[-1]
    corps = (f'{_entete(d)}<div class="conteneur"><div class="article"><div class="marge">{_sommaire(d)}</div>'
             f'<div class="texte">{photo_colombie(PHOTO_PAGES_COLOMBIE.get(_slug, ""))}<div class="prose">{d.get("corps_html", "")}</div>'
             f'{bloc_videos_colombie(GALERIE_PAGES_COLOMBIE.get(_slug, []), "Galerie : quelques lieux en vidéo", 2)}</div></div></div>'
             f'<div class="conteneur">{bloc_cta()}</div>')
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, "page-simple", _ld(d), d.get("fil"), d.get("noindex"))


CARTE_LANDING = (
    '<div class="carte-panneau"><svg viewBox="0 0 560 440" role="img" aria-label="Carte stylisée du monde : un trait pointillé d\'avion part de Paris, '
    'avec un tampon « Plan écrit, validé avec vous » et une pastille « 30 minutes en visio »">'
    '<rect width="560" height="440" rx="20" fill="#BFD8FB"/>'
    '<g fill="#fff"><path d="M60 120C60 70 150 50 195 80 215 120 150 190 115 215 80 200 60 160 60 120Z"/>'
    '<ellipse cx="300" cy="105" rx="42" ry="30"/><ellipse cx="420" cy="115" rx="105" ry="55"/>'
    '<path d="M285 180C320 165 355 180 345 230 335 290 310 320 290 300 270 270 265 200 285 180Z"/>'
    '<path d="M120 270C150 255 185 280 175 330 165 375 140 390 120 370 105 340 100 290 120 270Z"/>'
    '<ellipse cx="470" cy="300" rx="40" ry="26"/></g>'
    '<path d="M130 215C170 120 260 80 330 98 380 98 420 112 440 125" fill="none" stroke="#FF5B3A" stroke-width="4" stroke-dasharray="3 10" stroke-linecap="round"/>'
    '<g fill="#1F4FD8"><circle cx="122" cy="120" r="6"/><circle cx="315" cy="215" r="6"/><circle cx="148" cy="315" r="6"/><circle cx="395" cy="170" r="6"/><circle cx="478" cy="296" r="6"/></g>'
    '<circle cx="300" cy="100" r="14" fill="none" stroke="#1F4FD8" stroke-width="3"/><circle cx="300" cy="100" r="5" fill="#1F4FD8"/>'
    '<text x="300" y="62" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="17" fill="#0F1B3D">Paris</text>'
    '<path d="M322 97l26 4-26 5 3-5z M338 101l-8-14 5 0 9 13z M338 101l-8 14 5 0 9-13z" fill="#0F1B3D"/>'
    '<g transform="rotate(-10 440 360)"><rect x="370" y="330" width="150" height="62" rx="8" fill="#fff" fill-opacity=".6" stroke="#FF5B3A" stroke-width="3"/>'
    '<text x="445" y="356" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="20" fill="#FF5B3A">PLAN ÉCRIT</text>'
    '<text x="445" y="378" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="13" fill="#FF5B3A">validé avec vous</text></g>'
    '<circle cx="85" cy="370" r="44" fill="#fff" stroke="#1F4FD8" stroke-width="3"/>'
    '<text x="85" y="372" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="800" font-size="22" fill="#1F4FD8">30 min</text>'
    '<text x="85" y="392" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="700" font-size="13" fill="#1F4FD8">en visio</text>'
    '</svg></div>')


def page_landing(d):
    """Page de campagne /diagnostic-colombie/ : noindex, sans en-tête ni pied de site, sans script. CSS dédié assets/landing.css."""
    v = f"?v={CONFIG['version']}" if CONFIG["version"] else ""
    titre = d.get("meta", {}).get("h1") or d["titre"]
    intro, _, reste = d.get("corps_html", "").partition("<h2")
    reste = "<h2" + reste if reste else ""
    bouton = ('<p class="action"><a class="bouton" href="/contact/#rendez-vous">Réserver mon diagnostic de 30 minutes</a></p>'
              '<p class="sous-bouton">En visio ou par téléphone.</p>')

    def img(src, alt, w, h, cls, eager=False):
        lazy = "" if eager else 'loading="lazy" '
        return (f'<img class="{cls}" src="/assets/{src}" alt="{e(alt)}" width="{w}" height="{h}" '
                f'{lazy}decoding="async">')

    def photo_l(cle, cls, eager=False):
        n, alt, w, h = PHOTOS_COLOMBIE[cle]
        return (f'<figure class="{cls}">{img("photos/colombie/" + n + ".jpg", alt, w, h, "ph", eager)}'
                f'<figcaption>{e(LEGENDE_COLOMBIE)}</figcaption></figure>')

    def dessin(nom, alt, w, h, cls="dessin"):
        return f'<div class="planche">{img("illustrations/" + nom + ".svg", alt, w, h, cls)}</div>'

    morceaux = reste.split("<h2")[1:]
    # section 1 : un grand dessin par sujet (démarches, assurances, patrimoine)
    dessins = [
        ("s1", "Schéma en quatre étapes sur la fiscalité et la résidence : résidence, revenus, convention, déclaration", 720, 220),
        ("s3", "Schéma sur les assurances et le rapatriement : santé, assistance et protection à l'étranger", 720, 220),
        ("s2", "Schéma sur l'épargne et l'investissement : l'organisation du patrimoine", 720, 220),
    ]
    parts = morceaux[0].split("<h3>")
    morceaux[0] = parts[0] + '<div class="trois">' + "".join(
        f'<div class="bloc">{dessin(*d_)}<h3>{p_}</div>' for d_, p_ in zip(dessins, parts[1:])) + "</div>"
    # section 2 : photo pleine largeur puis les deux listes
    h2_fin = morceaux[1].index("</h2>") + 5
    morceaux[1] = morceaux[1][:h2_fin] + photo_l("quartiers", "photo-large") + '<div class="listes">' + "".join(f'<div class="liste"><h3>{x}</div>' for x in morceaux[1][h2_fin:].split("<h3>")[1:]) + "</div>"
    # section 3 : schéma des trois temps, puis photo
    h2_fin = morceaux[2].index("</h2>") + 5
    morceaux[2] = (morceaux[2][:h2_fin]
                   + dessin("s9", "Schéma des trois temps : appel de 30 minutes, plan écrit avec les coûts estimés, mise en œuvre si vous le décidez", 720, 160, "dessin large")
                   + morceaux[2][h2_fin:] + photo_l("cafe", "photo-large"))
    # section 4 : boussole
    h2_fin = morceaux[3].index("</h2>") + 5
    morceaux[3] = (morceaux[3][:h2_fin]
                   + '<div class="faq-tete">' + dessin("s14", "Illustration d'une boussole, pour s'orienter avant le départ", 320, 240) + "</div>"
                   + morceaux[3][h2_fin:])
    classes = [("s-blanc", "sujets"), ("s-blanc", "pour-qui"), ("s-blanc", "parcours"), ("s-blanc", "questions")]
    sections = "".join(f'<section class="{c}" id="{i}"><div class="colonne"><h2{m}</div></section>' for (c, i), m in zip(classes, morceaux))
    pastilles = ('<div class="choix"><p class="choix-titre">Où en êtes-vous ?</p><div class="pastilles">'
                 '<a class="pastille actif" href="#sujets" aria-current="true">Je prépare mon départ</a>'
                 '<a class="pastille" href="#pour-qui">Je suis déjà installé</a>'
                 '<a class="pastille" href="#parcours">Je veux savoir comment ça se passe</a></div></div>')
    carte = CARTE_LANDING
    video = ('<figure class="video"><video controls preload="none" playsinline poster="/assets/video/colombie/escalier-vue-nuit.jpg" '
             'width="576" height="1024" aria-label="Vue de nuit depuis un escalier couvert, en Colombie">'
             '<source src="/assets/video/colombie/escalier-vue-nuit.mp4" type="video/mp4">Votre navigateur ne lit pas cette vidéo.</video>'
             '<figcaption>Une rue éclairée et une statue sur les hauteurs, de nuit. Vidéo sans son, lancée au clic. '
             + e(LEGENDE_COLOMBIE.replace("Photo", "Prise de vue")) + '.</figcaption></figure>')
    mentions = (
        '<div class="mentions"><p>' + e(CONFIG["nom"]) + ', cabinet de conseil en gestion de patrimoine réglementé en France. '
        'La rémunération d\'' + e(CONFIG["nom"]) + ', honoraires, commissions ou les deux, vous est indiquée par écrit avant toute mission.</p>'
        '<p>Cette page est informative et ne constitue pas un conseil personnalisé : toute décision '
        'est prise après examen de votre cas.</p>'
        '<p><a href="/mentions-legales/">Mentions légales</a> · <a href="/confidentialite/">Confidentialité</a></p></div>')
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d["titre"])}</title>
<meta name="description" content="{e(d.get("desc", ""))}">
<link rel="canonical" href="{e(CONFIG["site_url"] + d["url"])}">
<meta name="robots" content="noindex,nofollow">
{balises_partage(d["titre"], d["url"])}<meta name="theme-color" content="#DCEBFD">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/landing.css{v}">
</head>
<body class="landing">
<main id="contenu">
<div class="hero"><div class="colonne duo-hero"><div class="texte-hero"><p class="marque"><span class="point"></span>{e(CONFIG["nom"])}</p><h1>{e(titre)}</h1>
{intro}{bouton.replace("</p><p class=", '</p><p class="secondaire"><a class="bouton contour" href="#parcours">Voir comment ça se passe</a></p><p class=', 1)}</div>{carte}</div></div>
{photo_l("zone", "photo-tete", True)}
<section class="s-blanc choix-bloc"><div class="colonne">{pastilles}</div></section>
{sections}
<section class="s-blanc video-bloc"><div class="colonne"><h2>Un aperçu sur place</h2>{video}</div></section>
<section class="s-final final"><div class="colonne"><h2 id="reserver">Réserver votre diagnostic</h2>{dessin("s13", "Planisphère et carnet de voyage ouvert, pour préparer un départ à l'étranger", 560, 360, "dessin carte")}{bouton}</div></section>
</main>
<div class="s-blanc"><div class="colonne">{mentions}</div></div>
</body>
</html>
"""


def page_contact(d):
    corps = (f'{_entete(d)}<div class="conteneur"><div class="article"><div class="marge"></div><div class="texte">'
             f'<div class="prose">{d.get("corps_html", "")}</div>{bloc_rendez_vous()}</div></div></div>')
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, "page-simple page-contact", _ld(d), d.get("fil"), d.get("noindex"))


def page_hub(d, sections, faq_html=""):
    t = (_themes_de(d) or [""])[0]
    blocs = ""
    for n, s in enumerate(sections, 1):
        intro = f'<div class="intro">{s["intro"]}</div>' if s.get("intro") else ""
        blocs += (f'<section class="rubrique" id="r{n}"><h2><span class="num">{n:02d}</span>{e(s["titre"])}</h2>{intro}'
                  f'{cartes_limitees(s.get("docs", []), "theme", 4)}</section>')
    bande = ('<section class="bande-zones"><h2>Selon votre zone</h2><p>Les règles varient d\'un pays à l\'autre : '
             'retrouvez ce thème dans votre zone.</p><ul>'
             + "".join(f'<li><a href="/{z["slug"]}/#{e(t)}">{e(z["libelle"])}</a></li>' for z in ZONES) + "</ul></section>")
    faq = f'<section class="faq-theme"><h2>Questions fréquentes</h2>{faq_html}</section>' if faq_html else ""
    ph = photo("hub-" + {"epargne-investissement": "epargne", "protection-prevoyance": "protection", "assurances-rapatriement": "assurances", "transmission-succession": "transmission", "fiscalite-residence": "fiscalite"}.get(t, ""))
    corps = (f'{_entete(d, t)}<div class="conteneur">{ph}</div><div class="conteneur hub t-{t or "neutre"}"><div class="prose intro-hub">{d.get("corps_html", "")}</div>'
             f'{blocs}{bande}{faq}{bloc_cta()}</div>')
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, f"page-hub t-{t or 'neutre'}", _ld(d), d.get("fil"), d.get("noindex"))


def page_zones(d, zones_docs):
    cartes_z = "".join(
        f'<li><a href="/{z["slug"]}/"><strong>{e(z["libelle"])}</strong>'
        f'<span>{e((zones_docs.get(z["slug"]) or {}).get("desc", ""))}</span></a></li>' for z in ZONES)
    corps = (f'{_entete(d)}<div class="conteneur"><div class="zones-index"><figure class="carte-wrap">{_CARTE.carte_interactive()}'
             f'<figcaption>Carte simplifiée : six zones, aucune n\'est placée avant les autres.</figcaption></figure>'
             f'</div>'
             f'<div class="prose">{d.get("corps_html", "")}</div>{bloc_cta()}</div>')
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, "page-zones", _ld(d), d.get("fil"), d.get("noindex"))


def page_zone(d, par_theme, pays_docs):
    z = d.get("zone") or d["url"].strip("/").split("/")[0]
    rubriques = ""
    for t in THEMES:
        docs = par_theme.get(t["slug"]) or []
        rubriques += (f'<section class="rubrique t-{t["slug"]}" id="{t["slug"]}"><h2><span class="picto-s">{picto(t["slug"])}</span>'
                      f'{e(t["libelle"])}</h2>'
                      + (cartes(docs[:3], "zone") + (f'<p class="tout-voir"><a href="/{t["slug"]}/">Tout voir</a></p>' if len(docs) > 3 else "")
                         if docs else '<p class="vide">Pas encore de contenu pour ce thème dans cette zone. '
                         f'Voir le <a href="/{t["slug"]}/">thème général</a>.</p>') + "</section>")
    pays = f'<section class="rubrique" id="pays"><h2>Guides pays</h2>{cartes(pays_docs, "zone")}</section>' if pays_docs else ""
    if z == "amerique-latine":
        pays += bloc_videos_colombie(VIDEOS_ZONE_COLOMBIE, "Sur place, en Colombie")
    corps = (f'{_entete(d)}<div class="conteneur">{(photo_colombie("zone") if z == "amerique-latine" else "") or photo("zone-" + z)}<div class="zone-tete"><div class="prose">{d.get("corps_html", "")}</div>'
             f'<figure class="carte-wrap petite">{carte_zones(z)}</figure></div>{pays}{rubriques}{bloc_cta()}</div>')
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, "page-zone", _ld(d), d.get("fil"), d.get("noindex"))


def page_accueil(d, themes_docs, prioritaires, parcours=None):
    parcours = parcours or PARCOURS_DEFAUT
    h1 = d.get("h1") or d["titre"]
    surtitre = e(d.get("surtitre") or "Français de l'étranger")
    hero = (f'<section class="hero"><div class="conteneur"><div class="hero-texte">'
            f'<p class="surtitre">{surtitre}</p><h1>{h1}</h1>'
            f'<p class="chapo">{e(d.get("desc", ""))}</p>'
            f'<p><a class="bouton" href="/contact/#rendez-vous">Réserver un appel de 30 minutes</a> '
            f'<a class="lien-sec" href="/accompagnement/">Voir comment nous travaillons</a></p></div>'
            f'</div></section>')
    ou = _SITUATION.situation_selecteur()
    intro = f'<section class="conteneur bloc"><div class="prose">{d["corps_html"]}</div></section>' if d.get("corps_html") else ""
    th = ""
    for t in THEMES:
        docs = themes_docs.get(t["slug"]) or []
        liste = "".join(f'<li><a href="{e(x["url"])}">{e(x["titre"])}</a></li>' for x in docs[:3])
        th += (f'<article class="theme t-{t["slug"]}"><div class="picto">{picto(t["slug"])}</div>'
               f'<h3><a href="/{t["slug"]}/">{e(t["libelle"])}</a></h3><p>{e(t["court"])}</p><ul>{liste}</ul></article>')
    th += ('<aside class="theme-note"><p>Pas sûr de par où commencer ?</p>'
           '<p>C\'est le rôle de l\'appel de 30 minutes : <a href="/contact/#rendez-vous">choisir un créneau</a>.</p></aside>')
    themes = f'<section class="conteneur bloc"><h2>Cinq thèmes, dans l\'ordre où ils se posent</h2><div class="themes">{th}</div></section>'
    lz = "".join(f'<li><a href="/{z["slug"]}/"><strong>{e(z["libelle"])}</strong></a></li>' for z in ZONES)
    zones = ('<section class="bloc fond-2"><div class="conteneur zones-index"><div><h2>Six zones, à égalité</h2>'
             "<p>Les règles changent d'un pays à l'autre, la méthode non. Choisissez votre zone.</p>"
             f'<ul class="liste-zones">{lz}</ul></div><figure class="carte-wrap">{_CARTE.carte_interactive()}</figure></div></section>')
    etapes = [("Appel de 30 minutes", "Vous exposez votre situation. Nous disons si, et comment, nous pouvons aider."),
              ("Bilan", "Vos contrats, vos garanties et vos impôts, pays par pays, sur une page."),
              ("Plan d'action écrit", "Chaque action a une date, un responsable et un coût."),
              ("Mise en œuvre et suivi", "Vous décidez et signez. Un point chaque année.")]
    frise = (f'<section class="conteneur bloc"><h2>L\'offre en quatre étapes</h2>'
             f'{bloc_frise([(t, f"<p>{e(c)}</p>") for t, c in etapes])}'
             f'<p><a class="lien-sec" href="/accompagnement/">Détail de l\'offre et tarifs</a></p></section>')
    prio = (f'<section class="conteneur bloc"><h2>À lire en premier</h2>{cartes(prioritaires[:6], "accueil")}</section>' if prioritaires else "")
    corps = hero + ou + intro + zones + f'<div class="conteneur">{bloc_cta()}</div>'
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": CONFIG["nom"],
          "description": d.get("desc", ""), "url": CONFIG["site_url"] + "/", "knowsLanguage": "fr"}
    return gabarit(d["titre"], d.get("desc", ""), "/", corps, "page-accueil", ld, None, d.get("noindex"))


def page_plan(d, groupes):
    col = "".join(f'<section><h2>{e(t)}</h2><ul>' + "".join(f'<li><a href="{e(u)}">{e(l)}</a></li>' for u, l in items) + "</ul></section>"
                  for t, items in groupes)
    corps = f'{_entete(d)}<div class="conteneur"><div class="plan-site">{col}</div></div>'
    return gabarit(d["titre"], d.get("desc", ""), d["url"], corps, "page-plan", None, d.get("fil"), d.get("noindex"))


def page_404(d):
    ths = "".join(f'<li><a href="/{t["slug"]}/">{e(t["libelle"])}</a></li>' for t in THEMES)
    corps = (f'<header class="entete"><div class="conteneur"><div><h1>{e(d["titre"])}</h1>'
             f'<p class="chapo">{e(d.get("desc", ""))}</p></div></div></header>'
             f'<div class="conteneur"><div class="prose"><p>Cette page a peut-être changé d\'adresse. Essayez un thème, une zone, ou le plan du site.</p>'
             f'<ul>{ths}<li><a href="/zones/">Les six zones</a></li><li><a href="/plan-du-site/">Plan du site</a></li></ul></div></div>')
    return gabarit(d["titre"], d.get("desc", ""), "/404.html", corps, "page-404", None, None, True)
