"""Page mobile : lien entre le PC et le téléphone."""

from __future__ import annotations

from . import base

ID = "mobile"
ORDER = 95
TITLE_KEY = "page.mobile.title"
HIDE_NAV = False

ITEM_IDS = [
    "mob-kdeconnect",
    "mob-localsend",
    "mob-scrcpy",
    "mob-androidtools",
    "mob-waydroid",
]
DEFAULTS = ["mob-kdeconnect", "mob-localsend"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.mobile.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
