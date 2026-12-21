"""Page bureautique : suites office."""

from __future__ import annotations

from . import base

ID = "office"
ORDER = 60
TITLE_KEY = "page.office.title"
HIDE_NAV = False

ITEM_IDS = [
    "office-libreoffice",
    "office-onlyoffice",
    "office-openoffice",
    "office-notepadqq",
    "office-notepadnext",
    "office-obsidian",
]
DEFAULTS = ["office-libreoffice"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.office.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
