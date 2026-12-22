"""Page proton : outils de gestion de Proton (ProtonUp-Qt, ProtonPlus)."""

from __future__ import annotations

from . import base

ID = "proton"
ORDER = 85
TITLE_KEY = "page.proton.title"
HIDE_NAV = False

ITEM_IDS = ["proton-protonup", "proton-protonplus"]
DEFAULTS = ["proton-protonup"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.proton.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
