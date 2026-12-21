"""Page sécurité et confidentialité : chiffrement, navigation privée, anti-virus."""

from __future__ import annotations

from . import base

ID = "security"
ORDER = 106
TITLE_KEY = "page.security.title"
HIDE_NAV = False

ITEM_IDS = [
    "sec-cryptomator",
    "sec-kleopatra",
    "sec-tor",
    "sec-onionshare",
    "sec-clamtk",
    "sec-clamui",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.security.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
