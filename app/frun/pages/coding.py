"""Page développement : éditeurs de code et outils Git."""

from __future__ import annotations

from . import base

ID = "coding"
ORDER = 90
TITLE_KEY = "page.coding.title"
HIDE_NAV = False

ITEM_IDS = ["dev-vscodium", "dev-vscode", "dev-github-desktop", "dev-git"]
DEFAULTS = ["dev-vscodium", "dev-git"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.coding.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
