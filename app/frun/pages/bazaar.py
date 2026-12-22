"""Page Bazaar : la boutique d'applications Flatpak."""

from __future__ import annotations

from . import base

ID = "bazaar"
ORDER = 40
TITLE_KEY = "page.bazaar.title"
HIDE_NAV = False

ITEM_IDS = ["bazaar"]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.bazaar.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
