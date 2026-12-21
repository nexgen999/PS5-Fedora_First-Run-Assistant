"""Page personnalisation GNOME : outils et extensions GNOME Shell regroupés."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "gnome"
ORDER = 99
TITLE_KEY = "page.gnome.title"
HIDE_NAV = False

# Outils (thèmes, curseurs, clavier virtuel), puis extensions GNOME Shell.
# Les extensions marquées actives par défaut sont cochées par défaut.
TOOL_IDS = [
    "gn-tweaks",
    "gn-dconf",
    "gn-onboard",
    "gn-adwgtk3",
    "gn-papirus",
    "gn-bibata",
    "gn-fonts",
    "gn-wardrobe",
]
EXTENSION_IDS = [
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
ITEM_IDS = TOOL_IDS + EXTENSION_IDS
DEFAULTS = [
    "gx-dock",
    "gx-perfection",
    "gx-tiling",
    "gx-vitals",
    "gx-clipboard",
    "gx-btmon",
]


def build(wizard) -> Gtk.Widget:
    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.gnome.subtitle"))

    tools_group, _tools_count = base.selection_group(
        wizard, ID, TOOL_IDS, DEFAULTS
    )
    tools_group.set_title(T("gnome.group_tools"))
    box.append(tools_group)

    extensions_group, _ext_count = base.selection_group(
        wizard, ID, EXTENSION_IDS, DEFAULTS
    )
    extensions_group.set_title(T("gnome.group_extensions"))
    box.append(extensions_group)

    return base.page_scroller(box)


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
