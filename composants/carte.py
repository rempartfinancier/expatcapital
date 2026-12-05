"""Lot C (I2) : carte des zones réactive. Fonction pure, sans dépendance au build.

Sans JavaScript : la carte SVG reste cliquable et la liste de six liens est le chemin clavier.
Avec js/carte.js : survol et focus mettent la zone en évidence (SVG et liste) et affichent un encart.
Les phrases viennent du champ description de contenu/zones/<slug>/index.md.
"""
import html
import os
import re

_RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ZONES = [
    ("europe", "Europe"),
    ("amerique-latine", "Amérique latine"),
    ("amerique-du-nord", "Amérique du Nord"),
    ("afrique", "Afrique"),
    ("asie-pacifique", "Asie-Pacifique"),
    ("moyen-orient", "Moyen-Orient"),
]


def _e(s):
    return html.escape(str(s), quote=True)


def _description(slug):
    try:
        with open(os.path.join(_RACINE, "contenu", "zones", slug, "index.md"), encoding="utf-8") as f:
            m = re.search(r'^description:\s*(.+?)\s*$', f.read(), re.M)
    except OSError:
        return ""
    return m.group(1).strip("\"'") if m else ""


def _svg():
    with open(os.path.join(_RACINE, "assets", "carte-zones.svg"), encoding="utf-8") as f:
        s = f.read()
    s = s.replace('role="img" aria-labelledby="cz-t cz-d"', 'aria-hidden="true" focusable="false"', 1)
    for slug, lib in _ZONES:
        s = s.replace(f'<a href="/{slug}/" data-zone="{slug}">',
                      f'<a href="/{slug}/" data-zone="{slug}" tabindex="-1" aria-label="{_e(lib)}">', 1)
    return s


def carte_interactive():
    items = "".join(
        f'<li><a href="/{s}/" data-zone="{s}" data-nom="{_e(lib)}" data-phrase="{_e(_description(s))}" '
        f'aria-label="Zone {_e(lib)}">{_e(lib)}</a></li>'
        for s, lib in _ZONES)
    return (f'<div class="carte-i" data-carte><figure class="carte-i-fig">{_svg()}</figure>'
            f'<div class="carte-i-encart" role="status" aria-live="polite" hidden></div>'
            f'<ul class="carte-i-liste">{items}</ul></div>')
