#!/usr/bin/env python3
"""Tests du build v2 : un contenu valide passe, chaque en-tête ou contenu invalide fait échouer le build.

Usage : python3 outils/tests/test_build.py     (ou : python3 -m unittest discover outils/tests)

Chaque test fabrique un petit site complet dans un dossier temporaire (5 hubs, 6 zones, accueil, pages
institutionnelles, 5 articles, 1 guide pays, 1 fiche, 2 parcours), le modifie, lance `build.py` en sous-processus
avec des chemins de test et vérifie le code de sortie et le message. `site/` et `vercel.json` réels ne sont
jamais touchés. Les gabarits utilisés sont ceux de la racine (gabarits.py).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THEMES = ["epargne-investissement", "protection-prevoyance", "assurances-rapatriement", "transmission-succession",
          "fiscalite-residence"]
ZONES = [("europe", "Europe"), ("amerique-latine", "Amérique latine"), ("amerique-du-nord", "Amérique du Nord"),
         ("afrique", "Afrique"), ("asie-pacifique", "Asie-Pacifique"), ("moyen-orient", "Moyen-Orient")]
PHRASES = [
    "La règle applicable dépend de votre résidence, de votre contrat et de la date de l'opération.",
    "Un conseiller examine chaque situation avant toute décision, car les cas particuliers sont nombreux.",
    "Les seuils cités sont à vérifier à la date de publication auprès de la source officielle indiquée.",
    "Cette étape se prépare plusieurs mois à l'avance et se documente par écrit pour chaque pays concerné.",
    "Les exemples chiffrés de cette page sont fictifs et ne constituent aucune promesse de résultat.",
]
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 320" role="img" aria-labelledby="t d">'
       '<title id="t">Schéma de test</title><desc id="d">Deux cases reliées par une flèche.</desc>'
       '<rect x="20" y="20" width="200" height="80" fill="none" stroke="currentColor"/></svg>')


def desc(n):
    base = f"Page de test numéro {n} pour vérifier le générateur du site Expat Capital, avec une description à la bonne longueur pour les contrôles. "
    return (base + "Mots de remplissage utiles. " * 10)[:150].rstrip(" .") + "."


def paragraphes(mots=1300):
    sortie, n, i = [], 0, 0
    while n < mots:
        p = " ".join(PHRASES[(i + k) % len(PHRASES)] for k in range(3))
        sortie.append(p)
        n += len(p.split())
        i += 1
    return "\n\n".join(sortie)


def entete(**kw):
    return "---\n" + "".join(f"{k}: {v}\n" for k, v in kw.items()) + "---\n"


def corps_article(mots=1300):
    p = paragraphes(mots // 3)
    zones = "\n".join(f"- {nom} : règle locale de test." for _, nom in ZONES)
    return f""":::encadre retenir
Résumé de test : l'essentiel tient en trois phrases.
:::

## Première question du lecteur

{p}

Tableau : Les règles par situation, valeurs fictives

| Situation | Règle | Délai |
|---|---|---|
| Départ | À vérifier | 3 mois |
| Retour | À vérifier | 6 mois |

:::figure schema-test.svg
Légende : Un schéma de test
Source : Source de test
:::

## Deuxième question du lecteur

{p}

:::zones
{zones}
:::

## Troisième question du lecteur

{p}

:::frise
### Six mois avant
Premier jalon.
### Le jour du départ
Second jalon.
:::

:::encadre exemple
Un exemple fictif pour la démonstration.
:::

## Questions fréquentes

:::faq
### Une question de test ?
Une réponse de test.
:::
"""


class Site:
    """Site de test dans un dossier temporaire ; `ecrire` crée ou remplace un fichier de contenu."""

    def __init__(self):
        self.dir = tempfile.mkdtemp(prefix="expat-test-")
        self.contenu = os.path.join(self.dir, "contenu")
        self.assets = os.path.join(self.dir, "assets")
        self.site = os.path.join(self.dir, "site")
        self.vercel = os.path.join(self.dir, "vercel.json")
        self.redirections = os.path.join(self.dir, "redirections.csv")
        self.anciennes = os.path.join(self.dir, "anciennes.txt")
        os.makedirs(os.path.join(self.assets, "schemas", "test"))
        for nom, texte in (("style.css", "body{}"), ("site.js", ""), ("favicon.svg", "<svg xmlns='http://www.w3.org/2000/svg'/>")):
            with open(os.path.join(self.assets, nom), "w") as f:
                f.write(texte)
        self.ecrire_brut(os.path.join(self.assets, "schemas", "test", "schema-test.svg"), SVG)
        racine_photos = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "photos")
        os.makedirs(os.path.join(self.assets, "photos"))
        for nom in os.listdir(racine_photos):
            if nom.endswith(".jpg"):
                self.ecrire_brut(os.path.join(self.assets, "photos", nom), "x")
        racine_assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets")
        for sous in ("photos/colombie", "video/colombie"):
            os.makedirs(os.path.join(self.assets, sous), exist_ok=True)
            for nom in os.listdir(os.path.join(racine_assets, sous)):
                self.ecrire_brut(os.path.join(self.assets, sous, nom), "x")
        self.ecrire_brut(self.redirections, "ancienne_url,nouvelle_url\n/ancien-article/,/epargne-investissement/article-test/\n")
        self.fabriquer()

    def ecrire_brut(self, chemin, texte):
        os.makedirs(os.path.dirname(chemin), exist_ok=True)
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte)

    def ecrire(self, rel, texte):
        self.ecrire_brut(os.path.join(self.contenu, rel), texte)

    def lire(self, rel):
        with open(os.path.join(self.contenu, rel), encoding="utf-8") as f:
            return f.read()

    def modifier(self, rel, ancien, nouveau):
        t = self.lire(rel)
        assert ancien in t, f"{ancien!r} absent de {rel}"
        self.ecrire(rel, t.replace(ancien, nouveau, 1))

    def fabriquer(self):
        n = 0

        def page(rel, **kw):
            nonlocal n
            n += 1
            kw.setdefault("description", desc(n))
            kw.setdefault("ordre", n)
            corps = kw.pop("_corps", "## Section\n\nTexte de la page de test.\n")
            self.ecrire(rel, entete(**kw) + corps)

        page("pages/accueil.md", title="Accueil de test", url="/", type="page", h1="Protéger, faire fructifier et transmettre",
             hero="oui")
        page("pages/zones.md", title="Les six zones", url="/zones/", type="page")
        page("pages/accompagnement.md", title="Accompagnement", url="/accompagnement/", type="page",
             _corps="## Parcours\n\nTexte.\n\n## Tarifs\n\nGrille : [à compléter]\n")
        page("pages/a-propos.md", title="À propos", url="/a-propos/", type="page")
        page("pages/contact.md", title="Contact", url="/contact/", type="page")
        page("pages/questions.md", title="Questions", url="/questions/", type="page")
        page("pages/confidentialite.md", title="Confidentialité", url="/confidentialite/", type="page")
        page("pages/mentions-legales.md", title="Mentions légales", url="/mentions-legales/", type="page",
             _corps="## Éditeur\n\nRaison sociale : [à compléter]\n")
        page("pages/avant.md", title="Avant le départ", url="/accompagnement/avant-le-depart/", type="parcours",
             zones="toutes", maj="2026-12-04")
        page("pages/apres.md", title="Déjà installé", url="/accompagnement/deja-installe/", type="parcours",
             zones="toutes", maj="2026-12-04")
        for t in THEMES:
            titre = t.replace("-", " ").capitalize()
            page(f"themes/{t}/index.md", title=f"Thème {titre}", url=f"/{t}/", type="hub-theme",
                 _corps="Chapô du thème de test.\n")
            page(f"themes/{t}/article-test.md", title=f"Article de test {titre}", url=f"/{t}/article-test/", type="article",
                 theme=t, zones="toutes", maj="2026-12-04", prioritaire="oui", _corps=corps_article())
        page("themes/fiscalite-residence/retour-en-france-fiscal-patrimonial.md", title="Retour en France de test",
             url="/fiscalite-residence/retour-en-france-fiscal-patrimonial/", type="article", theme="fiscalite-residence",
             zones="toutes", maj="2026-12-04", _corps=corps_article())
        for z, nom in ZONES:
            page(f"zones/{z}/index.md", title=f"Zone {nom}", url=f"/{z}/", type="zone", zones=z)
        page("zones/europe/allemagne.md", title="S'installer en Allemagne", url="/europe/allemagne/", type="guide-pays",
             zones="europe", pays="allemagne", maj="2026-12-04", _corps=corps_article())
        page("zones/europe/allemagne/fiche-test.md", title="Fiche locale de test", url="/europe/allemagne/fiche-test/",
             type="fiche", theme="epargne-investissement", zones="europe", pays="allemagne", maj="2026-12-04",
             _corps=corps_article())

    def build(self, gabarits=None):
        cmd = [sys.executable, os.path.join(RACINE, "build.py"), "--contenu", self.contenu, "--site", self.site,
               "--assets", self.assets, "--redirections", self.redirections, "--vercel", self.vercel,
               "--anciennes", self.anciennes]
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=self.dir)
        return r.returncode, r.stdout + r.stderr

    def nettoyer(self):
        shutil.rmtree(self.dir, ignore_errors=True)


ARTICLE = f"themes/{THEMES[0]}/article-test.md"
HUB = f"themes/{THEMES[0]}/index.md"


class TestBuild(unittest.TestCase):
    def setUp(self):
        self.s = Site()
        self.addCleanup(self.s.nettoyer)

    def echec(self, *morceaux):
        code, sortie = self.s.build()
        self.assertNotEqual(code, 0, "le build aurait dû échouer :\n" + sortie)
        for m in morceaux:
            self.assertIn(m, sortie)
        self.assertFalse(os.path.exists(self.s.site), "un build raté ne doit pas écrire site/")
        self.assertFalse(os.path.exists(self.s.vercel), "un build raté ne doit pas écrire vercel.json")
        return sortie

    # ------------------------------------------------------------ cas valide
    def test_contenu_valide_passe(self):
        code, sortie = self.s.build()
        self.assertEqual(code, 0, sortie)
        for page in ("index.html", "plan-du-site/index.html", "404.html", "sitemap.xml", "robots.txt",
                     f"{THEMES[0]}/article-test/index.html", "europe/allemagne/fiche-test/index.html"):
            self.assertTrue(os.path.exists(os.path.join(self.s.site, page)), page)
        with open(os.path.join(self.s.site, THEMES[0], "article-test", "index.html"), encoding="utf-8") as f:
            page = f.read()
        self.assertEqual(page.count("<h1"), 1)
        self.assertIn("<caption>Les règles par situation", page)       # légende de tableau
        self.assertIn('class="encadre exemple"', page)                 # encadré, avec mention de chiffres fictifs
        self.assertIn("Chiffres fictifs", page)
        self.assertIn('class="frise"', page)
        self.assertIn('<svg', page)
        self.assertIn('class="resume"', page)                          # premier encadré « retenir » = résumé
        self.assertIn("Pour aller plus loin", page)                    # articles liés
        with open(self.s.vercel, encoding="utf-8") as f:
            v = json.load(f)
        self.assertEqual(v["outputDirectory"], "site")
        self.assertEqual(v["redirects"], [{"source": "/ancien-article/",
                                           "destination": f"/{THEMES[0]}/article-test/", "statusCode": 301}])

    # ------------------------------------------------------------ en-têtes invalides
    def test_theme_inconnu(self):
        self.s.modifier(ARTICLE, f"theme: {THEMES[0]}", "theme: finances-diverses")
        self.echec("theme inconnu", "finances-diverses")

    def test_champ_obligatoire_manquant(self):
        self.s.modifier(ARTICLE, "maj: 2026-12-04\n", "")
        self.echec("champs manquants", "maj")

    def test_type_inconnu(self):
        self.s.modifier(ARTICLE, "type: article", "type: billet")
        self.echec("type inconnu")

    def test_ancien_schema_section(self):
        self.s.modifier(ARTICLE, "type: article", "type: article\nsection: patrimoine")
        self.echec("section")

    def test_cle_inconnue(self):
        self.s.modifier(ARTICLE, "type: article", "type: article\nthemes: x")
        self.echec("clés inconnues")

    def test_zone_inconnue(self):
        self.s.modifier(ARTICLE, "zones: toutes", "zones: europe, atlantide")
        self.echec("zone inconnue", "atlantide")

    def test_date_maj_invalide(self):
        self.s.modifier(ARTICLE, "maj: 2026-12-04", "maj: 04/12/2026")
        self.echec("date AAAA-MM-JJ")

    def test_description_trop_courte(self):
        t = self.s.lire(ARTICLE)
        self.s.ecrire(ARTICLE, re.sub(r"description: .*", "description: Trop courte.", t, count=1))
        self.echec("description de 12 caractères")

    def test_description_trop_longue(self):
        t = self.s.lire(ARTICLE)
        self.s.ecrire(ARTICLE, re.sub(r"description: .*", "description: " + "x" * 170, t, count=1))
        self.echec("description de 170 caractères")

    def test_titre_trop_long(self):
        t = self.s.lire(ARTICLE)
        self.s.ecrire(ARTICLE, re.sub(r"title: .*", "title: " + "T" * 61, t, count=1))
        self.echec("title de 61 caractères")

    def test_url_en_double(self):
        self.s.modifier("pages/a-propos.md", "url: /a-propos/", "url: /contact/")
        self.echec("url en double")

    def test_parent_inconnu(self):
        self.s.modifier(ARTICLE, "type: article", "type: article\nparent: /nulle-part/")
        self.echec("parent inconnu")

    def test_en_tete_absent(self):
        self.s.ecrire("pages/sans-entete.md", "Texte sans en-tête.\n")
        self.echec("en-tête absent")

    def test_hub_sur_mauvaise_url(self):
        self.s.modifier(HUB, f"url: /{THEMES[0]}/", "url: /autre-chose/")
        self.echec("hub-theme : url doit être")

    def test_page_requise_absente(self):
        os.remove(os.path.join(self.s.contenu, "zones", "afrique", "index.md"))
        self.echec("page requise absente : /afrique/")

    # ------------------------------------------------------------ contenu invalide
    def test_tiret_cadratin(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé \u2014 de test")
        self.echec("tiret cadratin")

    def test_demi_cadratin_de_phrase(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé \u2013 de test")
        self.echec("demi-cadratin")

    def test_tutoiement(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé : tu dois vérifier")
        self.echec("tutoiement")

    def test_liste_noire(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé d'un placement sans risque")
        self.echec("liste noire", "sans risque")

    def test_marque_incorrecte(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé du cabinet Capital Expat")
        self.echec("Capital Expat")

    def test_article_trop_court(self):
        t = self.s.lire(ARTICLE)
        debut = t.split("## Première question")[0]
        self.s.ecrire(ARTICLE, debut + "## Première question\n\nTrop bref.\n\n:::faq\n### Q ?\nR.\n:::\n\nTableau : T\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")
        self.echec("mots (minimum 1200)")

    def test_article_sans_faq(self):
        t = self.s.lire(ARTICLE)
        self.s.ecrire(ARTICLE, t.replace(":::faq", ":::etapes"))
        self.echec("FAQ (:::faq) absente")

    def test_article_sans_figure_ni_tableau(self):
        t = self.s.lire(ARTICLE)
        t = re.sub(r":::figure.*?\n:::\n", "", t, flags=re.DOTALL)
        t = t.replace("Tableau : Les règles par situation, valeurs fictives\n\n", "").replace("| Situation | Règle | Délai |\n|---|---|---|\n| Départ | À vérifier | 3 mois |\n| Retour | À vérifier | 6 mois |\n", "")
        self.s.ecrire(ARTICLE, t)
        self.echec("ni :::figure ni tableau")

    def test_tableau_sans_legende(self):
        self.s.modifier(ARTICLE, "Tableau : Les règles par situation, valeurs fictives\n\n", "")
        self.echec("tableau sans légende")

    def test_legende_sans_tableau(self):
        self.s.modifier(ARTICLE, "## Troisième question du lecteur", "Tableau : légende orpheline\n\n## Troisième question du lecteur")
        self.echec("légende de tableau sans tableau")

    def test_bloc_tableau_avec_legende(self):
        self.s.modifier(ARTICLE, "## Troisième question du lecteur",
                        ":::tableau\nLégende : Tableau en bloc\n\n| A | B |\n|---|---|\n| 1 | 2 |\n:::\n\n## Troisième question du lecteur")
        code, sortie = self.s.build()
        self.assertEqual(code, 0, sortie)

    def test_bloc_tableau_sans_legende(self):
        self.s.modifier(ARTICLE, "## Troisième question du lecteur",
                        ":::tableau\n| A | B |\n|---|---|\n| 1 | 2 |\n:::\n\n## Troisième question du lecteur")
        self.echec("sans ligne « Légende")

    def test_blocs_supprimes(self):
        for bloc in ("piliers", "diagnostic", "ressources"):
            with self.subTest(bloc=bloc):
                s = Site()
                self.addCleanup(s.nettoyer)
                s.modifier(ARTICLE, "## Troisième question du lecteur", f":::{bloc}\n### x\ny\n:::\n\n## Troisième question du lecteur")
                code, sortie = s.build()
                self.assertNotEqual(code, 0)
                self.assertIn(f"bloc :::{bloc} supprimé", sortie)

    def test_bloc_inconnu(self):
        self.s.modifier(ARTICLE, "## Troisième question du lecteur", ":::carrousel\nx\n:::\n\n## Troisième question du lecteur")
        self.echec("bloc :::carrousel inconnu")

    def test_bloc_non_referme(self):
        self.s.modifier(ARTICLE, ":::encadre exemple\nUn exemple fictif pour la démonstration.\n:::", ":::encadre exemple\nUn exemple fictif.")
        self.echec("jamais refermé")

    def test_encadre_type_inconnu(self):
        self.s.modifier(ARTICLE, ":::encadre exemple", ":::encadre astuce")
        self.echec("type « astuce » inconnu")

    def test_zones_incomplet(self):
        self.s.modifier(ARTICLE, "- Moyen-Orient : règle locale de test.\n", "")
        self.echec("zones manquantes", "Moyen-Orient")

    def test_zones_zone_inconnue(self):
        self.s.modifier(ARTICLE, "- Afrique : règle locale de test.", "- Antarctique : règle locale de test.")
        self.echec("zone inconnue « Antarctique »")

    def test_h1_dans_le_corps(self):
        self.s.modifier(ARTICLE, "## Première question du lecteur", "# Un titre de niveau un")
        self.echec("titre de niveau 1 dans le corps")

    def test_saut_de_titre(self):
        self.s.modifier(ARTICLE, "## Première question du lecteur", "### Trop tôt")
        self.echec("saut de titre")

    def test_a_completer_disparu(self):
        self.s.modifier("pages/mentions-legales.md", "[à compléter]", "ACME SAS")
        self.echec("[à compléter]")

    # ------------------------------------------------------------ figures et SVG
    def test_figure_svg_introuvable(self):
        self.s.modifier(ARTICLE, ":::figure schema-test.svg", ":::figure inexistant.svg")
        self.echec("fichier SVG introuvable")

    def test_svg_sans_desc(self):
        chemin = os.path.join(self.s.assets, "schemas", "test", "schema-test.svg")
        with open(chemin, encoding="utf-8") as f:
            svg = f.read()
        self.s.ecrire_brut(chemin, re.sub(r"<desc.*?</desc>", "", svg))
        self.echec("<desc> absent ou vide")

    def test_svg_sans_title(self):
        chemin = os.path.join(self.s.assets, "schemas", "test", "schema-test.svg")
        self.s.ecrire_brut(chemin, SVG.replace('<title id="t">Schéma de test</title>', '<title id="t"> </title>'))
        self.echec("<title> absent ou vide")

    def test_svg_sans_role_img(self):
        chemin = os.path.join(self.s.assets, "schemas", "test", "schema-test.svg")
        self.s.ecrire_brut(chemin, SVG.replace(' role="img"', ""))
        self.echec('role="img" manquant')

    def test_svg_avec_image_matricielle(self):
        chemin = os.path.join(self.s.assets, "schemas", "test", "schema-test.svg")
        self.s.ecrire_brut(chemin, SVG.replace("</svg>", '<image href="data:image/png;base64,AAAA"/></svg>'))
        self.echec("image matricielle")

    def test_figure_sans_legende(self):
        self.s.modifier(ARTICLE, "Légende : Un schéma de test\n", "")
        self.echec("Légende")

    # ------------------------------------------------------------ liens
    def test_lien_interne_casse(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé avec un [lien cassé](/page-inexistante/)")
        self.echec("lien cassé /page-inexistante/")

    def test_ancre_inexistante(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé avec une [ancre](/accompagnement/#absente)")
        self.echec("ancre #absente")

    def test_image_sans_alt(self):
        self.s.modifier(ARTICLE, "Résumé de test", "Résumé ![](/assets/favicon.svg)")
        self.echec("image sans texte alternatif")

    # ------------------------------------------------------------ redirections
    def csv(self, *lignes):
        self.s.ecrire_brut(self.s.redirections, "ancienne_url,nouvelle_url\n" + "".join(l + "\n" for l in lignes))

    def test_redirection_cible_absente(self):
        self.csv("/ancien/,/cible-inexistante/")
        self.echec("page inexistante", "/ancien/")

    def test_redirection_boucle(self):
        self.csv("/a/,/b/", "/b/,/a/")
        self.echec("boucle de redirections")

    def test_redirection_vers_elle_meme(self):
        self.csv("/a/,/a/")
        self.echec("vers elle-même")

    def test_redirection_masque_une_page_vivante(self):
        self.csv(f"/a-propos/,/{THEMES[0]}/")
        self.echec("page vivante")

    def test_redirection_deux_cibles(self):
        self.csv("/a/,/contact/", "/a/,/a-propos/")
        self.echec("deux cibles différentes")

    def test_chaine_aplatie(self):
        self.csv("/a/,/b/", "/b/,/c/", "/c/,/contact/")
        code, sortie = self.s.build()
        self.assertEqual(code, 0, sortie)
        with open(self.s.vercel, encoding="utf-8") as f:
            r = {x["source"]: x["destination"] for x in json.load(f)["redirects"]}
        self.assertEqual(r, {"/a/": "/contact/", "/b/": "/contact/", "/c/": "/contact/"})
        self.assertIn("2 chaîne(s) aplatie(s)", sortie)

    def test_ancienne_url_sans_destination(self):
        self.s.ecrire_brut(self.s.anciennes, "/contact/\n/ancien-article/\n/orpheline/\n")
        self.echec("ancienne URL sans destination : /orpheline/")

    def test_anciennes_urls_couvertes(self):
        self.s.ecrire_brut(self.s.anciennes, "/contact/\n/ancien-article/\n")
        code, sortie = self.s.build()
        self.assertEqual(code, 0, sortie)

    # ------------------------------------------------------------ hubs et zones
    def test_hub_rubriques(self):
        self.s.modifier(HUB, "Chapô du thème de test.\n",
                        f"Chapô du thème de test.\n\n:::rubrique Les bases\nIntroduction de rubrique.\n- /{THEMES[0]}/article-test/\n:::\n")
        code, sortie = self.s.build()
        self.assertEqual(code, 0, sortie)
        with open(os.path.join(self.s.site, THEMES[0], "index.html"), encoding="utf-8") as f:
            self.assertIn("Les bases", f.read())

    def test_hub_rubrique_url_hors_theme(self):
        self.s.modifier(HUB, "Chapô du thème de test.\n",
                        f"Chapô du thème de test.\n\n:::rubrique Les bases\n- /{THEMES[1]}/article-test/\n:::\n")
        self.echec("n'est pas un contenu du thème")

    def test_rubrique_hors_hub(self):
        self.s.modifier("pages/a-propos.md", "Texte de la page de test.", ":::rubrique X\n:::\n")
        self.echec(":::rubrique n'est admis")


if __name__ == "__main__":
    unittest.main(verbosity=2)
