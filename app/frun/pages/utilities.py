"""Page outils du bureau : gestion Flatpak, extensions GNOME et monitoring."""

from __future__ import annotations

from . import base

ID = "utilities"
ORDER = 100
TITLE_KEY = "page.utilities.title"
HIDE_NAV = False

ITEM_IDS = [
    "util-flatseal",
    "util-extension-manager",
    "util-warehouse",
    "util-ignition",
    "util-gearlever",
    "util-appimagepool",
    "util-missioncenter",
    "util-ashyterm",
    "util-appeditor",
    "util-webapps",
    "util-mousam",
]
DEFAULTS = ["util-extension-manager", "util-appimagepool", "util-webapps", "util-ignition"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.utilities.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
