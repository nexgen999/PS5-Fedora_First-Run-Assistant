"""Page email : clients de messagerie électronique."""

from __future__ import annotations

from . import base

ID = "email"
ORDER = 55
TITLE_KEY = "page.email.title"
HIDE_NAV = False

ITEM_IDS = [
    "mail-thunderbird",
    "mail-betterbird",
    "mail-evolution",
    "mail-geary",
    "mail-stamp",
    "mail-mailspring",
    "mail-protonmail",
    "mail-protonbridge",
]
DEFAULTS = ["mail-thunderbird"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.email.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
