"""Page applications recommandées par le développeur (nexgen999)."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gdk, Gtk  # noqa: E402

from .. import paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "devapps"
ORDER = 120
TITLE_KEY = "page.devapps.title"
HIDE_NAV = False

ITEM_IDS = ["devrec-manager", "devrec-gaming-center"]
DEFAULTS: list[str] = []


def _avatar() -> Adw.Avatar:
    """Photo de profil GitHub de nexgen999 dans une bulle ronde (Adw.Avatar)."""
    avatar = Adw.Avatar(size=96, text="nexgen999", show_initials=True)
    avatar.set_halign(Gtk.Align.CENTER)
    avatar.add_css_class("frun-dev-avatar")
    image = paths.ICONS_DIR / "nexgen999.jpg"
    try:
        avatar.set_custom_image(Gdk.Texture.new_from_filename(str(image)))
        avatar.set_show_initials(False)
    except Exception:  # noqa: BLE001 - repli : initiales
        pass
    return avatar


def build(wizard) -> Gtk.Widget:
    box = base.page_box(spacing=16)

    hero = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    hero.set_halign(Gtk.Align.CENTER)
    avatar = _avatar()
    avatar.set_margin_bottom(4)
    hero.append(avatar)

    handle = base.label("nexgen999", "frun-step-label", xalign=0.5, wrap=False)
    handle.set_halign(Gtk.Align.CENTER)
    hero.append(handle)

    title = base.label(
        T("page.devapps.title"), "frun-page-title", xalign=0.5, justify=Gtk.Justification.CENTER
    )
    title.set_halign(Gtk.Align.CENTER)
    title.set_max_width_chars(34)
    hero.append(title)

    subtitle = base.label(
        T("page.devapps.subtitle"),
        "frun-page-subtitle",
        xalign=0.5,
        justify=Gtk.Justification.CENTER,
    )
    subtitle.set_halign(Gtk.Align.CENTER)
    subtitle.set_max_width_chars(54)
    hero.append(subtitle)
    box.append(hero)

    group, _count = base.selection_group(wizard, ID, ITEM_IDS, DEFAULTS)
    box.append(group)
    return base.page_scroller(box, 700)


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
