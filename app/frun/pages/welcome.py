"""Page d'accueil : message de bienvenue à la manière de GNOME Setup."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import icons, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "welcome"
ORDER = 10
TITLE_KEY = ""
HIDE_NAV = False


def build(wizard) -> Gtk.Widget:
    content = Gtk.Box(
        orientation=Gtk.Orientation.VERTICAL,
        spacing=14,
        valign=Gtk.Align.CENTER,
        hexpand=True,
        vexpand=True,
    )
    content.set_margin_top(24)
    content.set_margin_bottom(24)
    content.set_margin_start(24)
    content.set_margin_end(24)

    logo = icons.local_image("fedora-logo", 132)
    logo.set_halign(Gtk.Align.CENTER)
    logo.add_css_class("frun-hero-logo")
    content.append(logo)

    title = base.label(T("welcome.title"), "frun-hero-title", xalign=0.5, justify=Gtk.Justification.CENTER)
    title.set_halign(Gtk.Align.CENTER)
    title.set_max_width_chars(34)
    content.append(title)

    subtitle = base.label(
        T("welcome.subtitle"), "frun-hero-subtitle", xalign=0.5, justify=Gtk.Justification.CENTER
    )
    subtitle.set_halign(Gtk.Align.CENTER)
    subtitle.set_max_width_chars(46)
    content.append(subtitle)

    body = base.label(T("welcome.body"), "dim-label", xalign=0.5, justify=Gtk.Justification.CENTER)
    body.set_halign(Gtk.Align.CENTER)
    body.set_max_width_chars(56)
    content.append(body)

    chips = base.label(T("welcome.chips"), "frun-badge", xalign=0.5, wrap=True)
    chips.set_halign(Gtk.Align.CENTER)
    chips.set_margin_top(6)
    content.append(chips)

    version = base.label(T("welcome.version", version=paths.APP_VERSION), "frun-step-label", xalign=0.5, wrap=False)
    version.set_halign(Gtk.Align.CENTER)
    version.set_margin_top(10)
    content.append(version)

    clamp = Adw.Clamp(maximum_size=660, tightening_threshold=100, vexpand=True, child=content)
    outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, vexpand=True, hexpand=True)
    outer.append(clamp)
    return outer


def show_back(wizard) -> bool:
    return False


def next_label(wizard) -> str:
    return T("common.start")
