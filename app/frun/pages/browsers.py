"""Page des navigateurs web."""

from __future__ import annotations

from . import base

ID = "browsers"
ORDER = 50
TITLE_KEY = "page.browsers.title"
HIDE_NAV = False

ITEM_IDS = [
    "browser-opera",
    "browser-operagx",
    "browser-firefox",
    "browser-librewolf",
    "browser-brave",
    "browser-chrome",
    "browser-chromium",
    "browser-vivaldi",
]
DEFAULTS = ["browser-firefox"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.browsers.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
