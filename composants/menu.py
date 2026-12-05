"""Lot B (I1) : méga-menu Thèmes / Zones. Fonctions pures, HTML sans dépendance.

Ouverture au clic ou à Entrée/Espace sur le <summary> (jamais au survol, DESIGN-V3 §1 I1 et §4).
Sans JavaScript, le <details> natif reste fonctionnel ; /zones/ et les hubs restent des liens ordinaires.
"""
import html


def _e(s):
    return html.escape(str(s), quote=True)


def menu_deroulant(libelle, panneau_html, classe=""):
    cls = ("deroule mega " + classe).strip()
    return (f'<details class="{cls}"><summary aria-haspopup="true">{_e(libelle)}</summary>'
            f'<div class="panneau">{panneau_html}</div></details>')


def panneau_themes(themes, picto):
    cols = "".join(
        f'<li><a href="/{_e(t["slug"])}/"><span class="pic" aria-hidden="true">{picto(t["slug"])}</span>'
        f'<span class="lib">{_e(t["libelle"])}</span><span class="court">{_e(t["court"])}</span></a></li>'
        for t in themes)
    return f'<ul class="mega-themes">{cols}</ul>'


def panneau_zones(zones):
    lis = "".join(f'<li><a href="/{_e(z["slug"])}/">{_e(z["libelle"])}</a></li>' for z in zones)
    return f'<ul class="mega-zones">{lis}<li class="tout"><a href="/zones/">Carte des zones</a></li></ul>'
