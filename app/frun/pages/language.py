"""Page de choix de la langue de l'interface."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import i18n, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "language"
ORDER = 20
TITLE_KEY = "page.language.title"
HIDE_NAV = False


def build(wizard) -> Gtk.Widget:
    languages = i18n.available_languages()
    codes = list(languages.keys())
    names = list(languages.values())
    current = str(wizard.config.get("language") or i18n.LANG)
    if current not in codes:
        current = codes[0] if codes else "fr"
    wizard.language_choice = current

    box = base.page_box()
    box.append(base.page_header("page.language.title", "page.language.subtitle"))

    group = Adw.PreferencesGroup()
    combo = Adw.ComboRow(
        title=T("page.language.label"),
        subtitle=T("page.language.hint"),
        model=Gtk.StringList.new(names),
    )
    combo.add_prefix(base_icon("preferences-desktop-locale-symbolic"))
    if current in codes:
        combo.set_selected(codes.index(current))

    def on_selected(row, _pspec) -> None:
        index = int(row.get_selected())
        if 0 <= index < len(codes):
            wizard.language_choice = codes[index]

    combo.connect("notify::selected", on_selected)
    group.add(combo)
    box.append(group)

    note_group = Adw.PreferencesGroup()
    note = Adw.ActionRow(
        title=T("page.language.note_title"),
        subtitle=T("page.language.note_body"),
    )
    note.set_subtitle_lines(2)
    note.add_prefix(base_icon("dialog-information-symbolic"))
    note_group.add(note)
    box.append(note_group)

    return base.page_scroller(box, 680)


def base_icon(name: str) -> Gtk.Image:
    image = Gtk.Image.new_from_icon_name(name)
    image.set_pixel_size(22)
    return image


def on_next(wizard) -> bool:
    """Applique la langue puis reconstruit l'interface dans la nouvelle langue."""
    language = getattr(wizard, "language_choice", "fr")
    i18n.set_language(language)
    wizard.config["language"] = language
    paths.save_config(wizard.config)
    next_id = wizard.next_page_id() or ID
    wizard.rebuild_ui(next_id)
    wizard.toast(T("page.language.applied"))
    return True
