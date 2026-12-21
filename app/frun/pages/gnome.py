"""Page personnalisation GNOME : extensions, thèmes, curseurs et clavier virtuel."""

from __future__ import annotations

from . import base

ID = "gnome"
ORDER = 99
TITLE_KEY = "page.gnome.title"
HIDE_NAV = False

# Outils (thèmes, curseurs, clavier virtuel), puis extensions GNOME Shell.
# Les extensions marquées actives par défaut sont cochées par défaut.
ITEM_IDS = [
    "gn-tweaks",
    "gn-dconf",
    "gn-onboard",
    "gn-adwgtk3",
    "gn-papirus",
    "gn-bibata",
    "gn-fonts",
    "gx-dock",
    "gx-perfection",
    "gx-tiling",
    "gx-vitals",
    "gx-clipboard",
    "gx-btmon",
    "gx-blur",
    "gx-arcmenu",
    "gx-dhruva",
    "gx-eepreset",
    "gx-appindicator",
    "gx-gsconnect",
]
DEFAULTS = [
    "gx-dock",
    "gx-perfection",
    "gx-tiling",
    "gx-vitals",
    "gx-clipboard",
    "gx-btmon",
]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.gnome.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
