"""Page périphériques et matériel : imprimantes, Bluetooth, webcam, souris, clavier."""

from __future__ import annotations

from . import base

ID = "hardware"
ORDER = 104
TITLE_KEY = "page.hardware.title"
HIDE_NAV = False

ITEM_IDS = [
    "hw-printers",
    "hw-blueman",
    "hw-cheese",
    "hw-solaar",
    "hw-piper",
    "hw-keyd",
    "hw-openrgb",
]
DEFAULTS = ["hw-printers"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.hardware.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
