"""Page jeux : lanceurs, magasins et outils de jeu."""

from __future__ import annotations

from . import base

ID = "games"
ORDER = 80
TITLE_KEY = "page.games.title"
HIDE_NAV = False

ITEM_IDS = [
    "game-steam-rpm",
    "game-steam-flatpak",
    "game-lutris",
    "game-lutris-appimage",
    "game-heroic",
    "game-heroic-appimage",
    "game-universe",
    "game-bottles",
    "game-retroarch",
]
DEFAULTS = ["game-steam-rpm", "game-lutris", "game-heroic", "game-universe"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.games.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
