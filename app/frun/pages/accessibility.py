"""Page accessibilité : lecteur d'écran, loupe, braille et synthèse vocale."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "accessibility"
ORDER = 102
TITLE_KEY = "page.accessibility.title"
HIDE_NAV = False

ITEM_IDS = ["acc-orca", "acc-kmag", "acc-mousetweaks", "acc-brltty", "acc-espeak"]
DEFAULTS: list[str] = []


def build(wizard) -> Gtk.Widget:
    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.accessibility.subtitle"))
    group, _count = base.selection_group(wizard, ID, ITEM_IDS, DEFAULTS)
    box.append(group)

    hint_group = Adw.PreferencesGroup()
    hint_group.add(
        Adw.ActionRow(
            title=T("accessibility.hint_title"),
            subtitle=T("accessibility.hint_body"),
        )
    )
    box.append(hint_group)
    return base.page_scroller(box)


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
