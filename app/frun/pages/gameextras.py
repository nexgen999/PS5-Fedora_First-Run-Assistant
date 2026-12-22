"""Page outils jeux vidéo : performances, affichage et manettes."""

from __future__ import annotations

from . import base

ID = "gameextras"
ORDER = 86
TITLE_KEY = "page.gameextras.title"
HIDE_NAV = False

ITEM_IDS = [
    "ge-mangohud",
    "ge-goverlay",
    "ge-gamemode",
    "ge-gamescope",
    "ge-vkbasalt",
    "ge-antimicrox",
    "ge-adwsteam",
]
DEFAULTS = ["ge-mangohud", "ge-gamescope", "ge-goverlay"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.gameextras.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
