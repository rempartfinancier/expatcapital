"""Lot D (I4) : accordéons FAQ en <details> natifs, un id par question (ouverture par ancre via js/faq.js)."""
import re
import unicodedata

SEUIL_TOUT_DEPLIER = 6


def _slug(html_q):
    t = re.sub(r"<[^>]+>", "", html_q)
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60] or "question"


def bloc_faq(items):
    vus, out = set(), ""
    for q, r in items:
        base = "q-" + _slug(q)
        i, ident = 2, base
        while ident in vus:
            ident, i = f"{base}-{i}", i + 1
        vus.add(ident)
        out += (f'<details class="qr" id="{ident}"><summary>{q}</summary><div class="reponse">{r}</div></details>')
    outil = ('<p class="faq-outil" hidden><button type="button" class="faq-tout" aria-pressed="false">Tout déplier</button></p>'
             if len(items) > SEUIL_TOUT_DEPLIER else "")
    return f'<div class="faq">{outil}{out}</div>'
