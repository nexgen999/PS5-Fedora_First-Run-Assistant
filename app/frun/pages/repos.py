"""Page des dépôts RPM et Flatpak, suivie de l'actualisation des dépôts."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import catalog  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "repos"
ORDER = 30
TITLE_KEY = "page.repos.title"
HIDE_NAV = False

ITEM_IDS = [
    "repo-rpmfusion-free",
    "repo-rpmfusion-nonfree",
    "repo-openh264",
    "repo-flatpak",
    "repo-flathub",
    "repo-flatpark",
    "repo-terra",
    "repo-negativo17",
]
REFRESH_ID = "repo-refresh"
DEFAULTS = [
    "repo-rpmfusion-free",
    "repo-rpmfusion-nonfree",
    "repo-openh264",
    "repo-flatpak",
    "repo-flathub",
    "repo-flatpark",
    REFRESH_ID,
]
REFRESH_DEFAULT = True


def build(wizard) -> Gtk.Widget:
    box = base.page_box()
    box.append(base.page_header("page.repos.title", "page.repos.subtitle"))

    group, _count = base.selection_group(wizard, ID, ITEM_IDS, DEFAULTS)
    box.append(group)

    refresh_group = Adw.PreferencesGroup()
    refresh_row = base.switch_row(
        T("item.repo-refresh.title"),
        T("item.repo-refresh.desc"),
        REFRESH_ID in wizard.selection(ID, DEFAULTS),
        lambda active: wizard.set_selected(ID, REFRESH_ID, active, DEFAULTS),
    )
    refresh_group.add(refresh_row)
    box.append(refresh_group)

    return base.page_scroller(box)


def collect(wizard) -> list[catalog.Item]:
    items = base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
    if REFRESH_ID in wizard.selection(ID, DEFAULTS) and REFRESH_ID in catalog.ITEMS:
        items.append(catalog.ITEMS[REFRESH_ID])
    return items
