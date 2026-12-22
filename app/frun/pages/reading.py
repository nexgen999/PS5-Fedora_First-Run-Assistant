"""Page lecture : livres numériques et documents."""

from __future__ import annotations

from . import base

ID = "reading"
ORDER = 76
TITLE_KEY = "page.reading.title"
HIDE_NAV = False

ITEM_IDS = [
    "read-rssguardlite",
    "read-chaski",
    "read-calibre",
    "read-foliate",
    "read-okular",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.reading.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
