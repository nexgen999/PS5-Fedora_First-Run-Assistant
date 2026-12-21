"""Page finances : gestion des comptes personnels."""

from __future__ import annotations

from . import base

ID = "finance"
ORDER = 64
TITLE_KEY = "page.finance.title"
HIDE_NAV = False

ITEM_IDS = ["fin-gnucash", "fin-kmymoney"]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.finance.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
