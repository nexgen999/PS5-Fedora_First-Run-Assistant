"""Page images : retouche, dessin, photo et capture d'écran."""

from __future__ import annotations

from . import base

ID = "images"
ORDER = 65
TITLE_KEY = "page.images.title"
HIDE_NAV = False

ITEM_IDS = [
    "img-gimp",
    "img-krita",
    "img-inkscape",
    "img-darktable",
    "img-rawtherapee",
    "img-digikam",
    "img-shotwell",
    "img-loupe",
    "img-flameshot",
    "img-gradia",
    "img-pinta",
    "img-upscayl",
    "img-upscaler",
]
DEFAULTS = ["img-gimp", "img-loupe", "img-flameshot"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.images.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
