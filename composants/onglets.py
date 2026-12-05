"""Lot G (I5) : onglets « selon la zone » (motif ARIA Tabs). Sans JS : tous les panneaux restent affichés, avec leur titre."""
import html
import itertools

_N = itertools.count(1)


def onglets(panneaux, initial=0, etiquette="Ce qui change selon la zone"):
    """panneaux : [(titre, html)] ; initial : index de l'onglet actif (zone de la page) ; renvoie le bloc complet."""
    if not panneaux:
        return ""
    base = f"ong{next(_N)}"
    initial = initial if 0 <= initial < len(panneaux) else 0
    btns, pans = "", ""
    for i, (titre, corps) in enumerate(panneaux):
        sel = i == initial
        btns += (f'<button type="button" role="tab" id="{base}-t{i}" aria-controls="{base}-p{i}" '
                 f'aria-selected="{"true" if sel else "false"}" tabindex="{0 if sel else -1}">{html.escape(titre)}</button>')
        pans += (f'<div role="tabpanel" id="{base}-p{i}" aria-labelledby="{base}-t{i}" tabindex="0" class="onglet-panneau">'
                 f'<h3 class="onglet-titre">{html.escape(titre)}</h3>{corps}</div>')
    return (f'<div class="onglets" data-initial="{initial}">'
            f'<div class="onglets-liste" role="tablist" aria-label="{html.escape(etiquette)}" hidden>{btns}</div>{pans}</div>')
