#!/usr/bin/env python3
"""Migration de contenu/ d'après docs/refonte/migration.csv (lot 3 de la refonte).

Usage :
  python3 outils/migrer.py --simuler    affiche le bilan sans rien modifier
  python3 outils/migrer.py              applique la migration (une seule fois), écrit
                                        outils/migration-journal.csv et docs/redirections.csv
  python3 outils/migrer.py --verifier   contrôle l'état après migration (journal, fichiers, redirections)

Actions du CSV :
  deplacer   guide pays      -> contenu/zones/<zone>/<pays>.md (en-tête réécrit)
  fiche      fiche locale    -> contenu/zones/<zone>/<pays>/<slug>.md (en-tête réécrit)
  refondre   source à refondre -> contenu/_sources/<chemin d'origine> (en-tête réécrit, plus id_article et ancienne_url)
  archiver   hors champ      -> contenu/archive/<chemin d'origine> (fichier inchangé)
  rediriger  page-hub supprimée -> aucun contenu publié ; le fichier part dans contenu/archive/ (rien n'est perdu),
                                  seule la ligne de redirection compte.

Le script conserve la trace de chaque fichier dans outils/migration-journal.csv.
"""
import csv
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_MIGRATION = os.path.join(RACINE, "docs", "refonte", "migration.csv")
CSV_REDIRECTIONS = os.path.join(RACINE, "docs", "redirections.csv")
JOURNAL = os.path.join(RACINE, "outils", "migration-journal.csv")
MAJ = "2026-12-04"

THEMES = ["epargne-investissement", "protection-prevoyance", "assurances-rapatriement",
          "transmission-succession", "fiscalite-residence"]
ZONES = ["europe", "amerique-latine", "amerique-du-nord", "afrique", "asie-pacifique", "moyen-orient"]
PAYS_AL = ["mexique", "bresil", "colombie", "chili", "argentine", "perou", "uruguay", "panama",
           "costa-rica", "equateur"]
# Pages publiées du plan (lots 1 et 4) qui n'ont pas d'entrée « cible » dans migration.csv
PLAN_FIXE = ["/", "/accompagnement/", "/accompagnement/avant-le-depart/", "/accompagnement/deja-installe/",
             "/a-propos/", "/contact/", "/questions/", "/mentions-legales/", "/confidentialite/",
             "/plan-du-site/", "/zones/"] + ["/%s/" % t for t in THEMES] + ["/%s/" % z for z in ZONES] \
            + ["/amerique-latine/%s/" % p for p in PAYS_AL]


def chemin(p):
    return os.path.join(RACINE, p)


def lire_migration():
    with open(CSV_MIGRATION, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def separer(texte):
    """Retourne (liste ordonnée de (clé, valeur) de l'en-tête, corps)."""
    m = re.match(r"---\n(.*?)\n---\n?(.*)", texte, re.S)
    if not m:
        raise ValueError("en-tête absent")
    champs = []
    for ligne in m.group(1).split("\n"):
        if ": " in ligne or ligne.endswith(":"):
            k, _, v = ligne.partition(":")
            champs.append((k.strip(), v.strip()))
    return champs, m.group(2)


def ecrire_entete(champs, corps):
    lignes = ["---"] + ["%s: %s" % (k, v) if v != "" else "%s:" % k for k, v in champs] + ["---"]
    return "\n".join(lignes) + "\n" + corps


def base(url):
    return url.split("#")[0]


def pays_depuis_slug(slug):
    for p in PAYS_AL:
        if p in slug:
            return p
    return ""


def theme_fiche(slug):
    if re.search(r"succession|testament|heritage", slug):
        return "transmission-succession"
    if re.search(r"fiscalite|impot", slug):
        return "fiscalite-residence"
    return "epargne-investissement"


# ---------------------------------------------------------------- redirections

def table_redirections(lignes):
    """Construit ancienne -> cible finale (aplatie) à partir de migration.csv et de l'ancien redirections.csv."""
    directes = {}
    for x in lignes:
        if x["ancienne_url"] != base(x["nouvelle_url"]) or "#" in x["nouvelle_url"]:
            if x["ancienne_url"] != x["nouvelle_url"]:
                directes[x["ancienne_url"]] = x["nouvelle_url"]
    if os.path.exists(CSV_REDIRECTIONS):
        with open(CSV_REDIRECTIONS, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                directes.setdefault(r["ancienne_url"], r["nouvelle_url"])
    finales = {}
    for ancienne in directes:
        cible, vus = directes[ancienne], {ancienne}
        while base(cible) in directes:
            if base(cible) in vus:
                raise ValueError("boucle de redirection : %s" % ancienne)
            vus.add(base(cible))
            suite = directes[base(cible)]
            cible = suite
        finales[ancienne] = cible
    return finales


def reecrire_liens(corps, finales):
    def rempl(m):
        url, ancre = m.group(1), m.group(2) or ""
        if url in finales:
            cible = finales[url]
            return "](%s%s)" % (cible, ancre if "#" not in cible else "")
        return m.group(0)
    return re.sub(r"\]\((/[^)\s#]*)(#[^)\s]*)?\)", rempl, corps)


# ---------------------------------------------------------------- en-têtes

def entete_guide(champs, x):
    d = dict(champs)
    zone = x["source"].split("/")[1]
    pays = x["nouvelle_url"].strip("/").split("/")[-1]
    return [("title", d.get("title", "")), ("description", d.get("description", "")), ("url", x["nouvelle_url"]),
            ("type", "guide-pays"), ("theme", ""), ("zones", zone), ("pays", pays),
            ("ordre", d.get("ordre", "0")), ("parent", "/%s/" % zone), ("maj", MAJ)]


def entete_fiche(champs, x):
    d = dict(champs)
    parts = x["nouvelle_url"].strip("/").split("/")
    zone, pays, slug = parts[0], parts[1], parts[2]
    return [("title", d.get("title", "")), ("description", d.get("description", "")), ("url", x["nouvelle_url"]),
            ("type", "fiche"), ("theme", theme_fiche(slug)), ("zones", zone), ("pays", pays),
            ("ordre", d.get("ordre", "0")), ("parent", "/%s/%s/" % (zone, pays)), ("maj", MAJ)]


def entete_source(champs, x):
    d = dict(champs)
    cible = base(x["nouvelle_url"])
    premier = cible.strip("/").split("/")[0] if cible != "/" else ""
    morceaux = x["source"].split("/")
    zone_origine = morceaux[1] if len(morceaux) > 2 and morceaux[1] in ZONES else ""
    pays = ""
    if x["source"].endswith("colombie.md"):
        typ, pays = "guide-pays", "colombie"
    elif premier in THEMES:
        typ = "article"
    elif cible.startswith("/accompagnement/") and cible != "/accompagnement/":
        typ = "parcours"
    elif cible.strip("/") in ZONES:
        typ = "zone"
    else:
        typ = "page"
    if typ == "article":
        theme = premier
        zones = zone_origine
        pays = pays_depuis_slug(os.path.basename(x["source"])[:-3]) if zone_origine == "amerique-latine" else ""
    elif typ == "guide-pays":
        theme, zones = "", "amerique-latine"
    elif typ == "zone":
        theme, zones = "", cible.strip("/")
    else:
        theme, zones = "", "toutes" if typ == "page" else zone_origine
    champs2 = [("title", d.get("title", "")), ("description", d.get("description", "")), ("url", cible),
               ("type", typ), ("theme", theme), ("zones", zones), ("pays", pays),
               ("ordre", d.get("ordre", "0")), ("parent", d.get("parent", "")), ("maj", MAJ)]
    # traces utiles à la refonte ultérieure + champs d'accueil conservés
    champs2 += [("ancienne_url", x["ancienne_url"]), ("id_article", x["id_article"])]
    for k in ("hero", "h1", "surtitre", "cta", "cta2"):
        if k in d:
            champs2.append((k, d[k]))
    return champs2


# ---------------------------------------------------------------- destinations

def destination(x):
    src = x["source"]
    rel = src[len("contenu/"):]
    dec = x["decision"]
    if dec == "deplacer":
        parts = x["nouvelle_url"].strip("/").split("/")
        return "contenu/zones/%s/%s.md" % (parts[0], parts[1])
    if dec == "fiche":
        parts = x["nouvelle_url"].strip("/").split("/")
        return "contenu/zones/%s/%s/%s.md" % tuple(parts[:3])
    if dec == "refondre":
        return "contenu/_sources/" + rel
    if dec in ("archiver", "rediriger"):
        return "contenu/archive/" + rel
    raise ValueError("décision inconnue : %s" % dec)


def appliquer(simuler=False):
    lignes = lire_migration()
    finales = table_redirections(lignes)
    dests = {}
    for x in lignes:
        d = destination(x)
        if d in dests:
            raise SystemExit("destination en double : %s (%s et %s)" % (d, dests[d], x["source"]))
        dests[d] = x["source"]
        if not os.path.exists(chemin(x["source"])):
            raise SystemExit("source absente (migration déjà exécutée ?) : %s" % x["source"])
        if os.path.exists(chemin(d)):
            raise SystemExit("destination déjà présente : %s" % d)
    journal, nb_capital = [], 0
    for x in lignes:
        d = destination(x)
        if not simuler:
            with open(chemin(x["source"]), encoding="utf-8") as f:
                texte = f.read()
            if x["decision"] in ("deplacer", "fiche", "refondre"):
                champs, corps = separer(texte)
                if x["decision"] == "deplacer":
                    nouveaux = entete_guide(champs, x)
                elif x["decision"] == "fiche":
                    nouveaux = entete_fiche(champs, x)
                else:
                    nouveaux = entete_source(champs, x)
                if x["decision"] != "refondre":
                    corps = reecrire_liens(corps, finales)
                    if "Capital Expat" in corps or "Capital Expat" in "".join(v for _, v in nouveaux):
                        nb_capital += 1
                    corps = corps.replace("Capital Expat", "Expat Capital")
                    nouveaux = [(k, v.replace("Capital Expat", "Expat Capital")) for k, v in nouveaux]
                texte = ecrire_entete(nouveaux, corps)
            os.makedirs(os.path.dirname(chemin(d)), exist_ok=True)
            with open(chemin(d), "w", encoding="utf-8") as f:
                f.write(texte)
            os.remove(chemin(x["source"]))
        journal.append({"source": x["source"], "decision": x["decision"], "destination": d,
                        "ancienne_url": x["ancienne_url"], "nouvelle_url": x["nouvelle_url"],
                        "id_article": x["id_article"]})
    # redirections (anciennes lignes aplaties + lignes issues de migration.csv)
    ordre, vus = [], set()
    if os.path.exists(CSV_REDIRECTIONS):
        with open(CSV_REDIRECTIONS, newline="", encoding="utf-8") as f:
            ordre = [r["ancienne_url"] for r in csv.DictReader(f)]
    ordre += [x["ancienne_url"] for x in lignes]
    sorties = []
    for a in ordre:
        if a in vus or a not in finales:
            continue
        vus.add(a)
        sorties.append((a, finales[a]))
    if not simuler:
        os.makedirs(os.path.dirname(JOURNAL), exist_ok=True)
        with open(JOURNAL, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(journal[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(journal)
        with open(CSV_REDIRECTIONS, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["ancienne_url", "nouvelle_url"])
            w.writerows(sorties)
    bilan = {}
    for j in journal:
        bilan[j["decision"]] = bilan.get(j["decision"], 0) + 1
    print("Bilan par action :", bilan, "total", len(journal))
    print("Redirections écrites :", len(sorties))
    print("Fichiers où « Capital Expat » a été corrigé :", nb_capital)


# ---------------------------------------------------------------- vérification

def verifier():
    erreurs = []
    lignes = lire_migration()
    with open(JOURNAL, newline="", encoding="utf-8") as f:
        journal = list(csv.DictReader(f))
    if len(journal) != len(lignes):
        erreurs.append("journal (%d) et migration.csv (%d) diffèrent" % (len(journal), len(lignes)))
    comptes, absents = {}, []
    for j in journal:
        comptes[j["decision"]] = comptes.get(j["decision"], 0) + 1
        if not os.path.exists(chemin(j["destination"])):
            absents.append(j["destination"])
        if os.path.exists(chemin(j["source"])):
            erreurs.append("source encore en place : %s" % j["source"])
    sources_csv = {x["source"] for x in lignes}
    if sources_csv != {j["source"] for j in journal}:
        erreurs.append("sources du journal différentes de celles du CSV")
    if absents:
        erreurs.append("destinations manquantes : %s" % absents[:5])
    # aucun fichier de contenu orphelin ni inattendu
    attendus = {j["destination"] for j in journal}
    presents = set()
    for racine, _, fichiers in os.walk(chemin("contenu")):
        for n in fichiers:
            if n.endswith(".md"):
                presents.add(os.path.relpath(os.path.join(racine, n), RACINE))
    inattendus = presents - attendus
    perdus = attendus - presents
    if perdus:
        erreurs.append("fichiers attendus absents : %d" % len(perdus))
    # les fichiers non migrés (autres lots) sont tolérés mais comptés
    # redirections
    with open(CSV_REDIRECTIONS, newline="", encoding="utf-8") as f:
        red = list(csv.DictReader(f))
    sources_red = [r["ancienne_url"] for r in red]
    if len(sources_red) != len(set(sources_red)):
        erreurs.append("anciennes URL en double dans redirections.csv")
    plan = {base(x["nouvelle_url"]) for x in lignes if x["decision"] not in ("rediriger", "archiver")} | set(PLAN_FIXE)
    cibles_ok = set(plan)
    for r in red:
        a, n = r["ancienne_url"], r["nouvelle_url"]
        if base(n) == a:
            erreurs.append("boucle directe : %s" % a)
        if base(n) in set(sources_red):
            erreurs.append("chaîne : %s -> %s" % (a, n))
        if base(n) not in cibles_ok:
            erreurs.append("cible hors plan : %s -> %s" % (a, n))
        if a in plan:
            erreurs.append("l'ancienne URL est aussi une page du plan : %s" % a)
    # chaque ancienne URL changée a bien sa ligne
    for x in lignes:
        if x["ancienne_url"] != base(x["nouvelle_url"]) and x["ancienne_url"] not in set(sources_red):
            erreurs.append("redirection manquante : %s" % x["ancienne_url"])
    print("Fichiers par action :", comptes, "total", sum(comptes.values()))
    print("Fichiers .md sous contenu/ hors journal :", len(inattendus), sorted(inattendus)[:20])
    print("Redirections :", len(red))
    if erreurs:
        print("ERREURS :")
        for e in erreurs[:40]:
            print(" -", e)
        sys.exit(1)
    print("Vérifications : OK")


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        verifier()
    else:
        appliquer(simuler="--simuler" in sys.argv)
