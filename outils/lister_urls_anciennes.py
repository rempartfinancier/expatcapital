#!/usr/bin/env python3
"""Liste les URL du site actuellement publié (fichiers site/**/index.html d'une révision git).

Usage : python3 outils/lister_urls_anciennes.py [révision]   (défaut : main)
Écrit docs/refonte/urls-anciennes.txt. build.py lit ce fichier : chaque URL listée doit rester une page
vivante ou aboutir à une page par une seule redirection 301.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rev = sys.argv[1] if len(sys.argv) > 1 else "main"
noms = subprocess.run(["git", "ls-tree", "-r", "--name-only", rev, "site/"], cwd=ROOT, capture_output=True,
                      text=True, check=True).stdout.splitlines()
urls = set()
for nom in noms:
    if nom == "site/index.html":
        urls.add("/")
    elif nom.endswith("/index.html"):
        urls.add("/" + nom[len("site/"):-len("index.html")])
chemin = os.path.join(ROOT, "docs", "refonte", "urls-anciennes.txt")
with open(chemin, "w", encoding="utf-8") as f:
    f.write("\n".join(sorted(urls)) + "\n")
print(f"{len(urls)} URL écrites dans {os.path.relpath(chemin, ROOT)} (révision {rev}).")
