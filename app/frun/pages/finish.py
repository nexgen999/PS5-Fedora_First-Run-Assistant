"""Page finale : récapitulatif, relance du setup, désinstallation."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import catalog, icons, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "finish"
ORDER = 130
TITLE_KEY = "page.finish.title"
HIDE_NAV = True


def build(wizard) -> Gtk.Widget:
    box = base.page_box(spacing=16)

    hero = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    hero.set_halign(Gtk.Align.CENTER)
    logo = icons.local_image("ps5-first-run", 104)
    logo.set_halign(Gtk.Align.CENTER)
    hero.append(logo)
    title = base.label(T("finish.title"), "frun-hero-title", xalign=0.5, justify=Gtk.Justification.CENTER)
    title.set_halign(Gtk.Align.CENTER)
    title.set_max_width_chars(34)
    hero.append(title)
    installed = [str(x) for x in (wizard.config.get("installed") or [])]
    if installed:
        subtitle = base.label(
            T("finish.installed_count", count=len(installed)),
            "frun-hero-subtitle",
            xalign=0.5,
            justify=Gtk.Justification.CENTER,
        )
    else:
        subtitle = base.label(
            T("finish.none"), "frun-hero-subtitle", xalign=0.5, justify=Gtk.Justification.CENTER
        )
    subtitle.set_halign(Gtk.Align.CENTER)
    subtitle.set_max_width_chars(48)
    hero.append(subtitle)
    box.append(hero)

    if installed:
        group = Adw.PreferencesGroup(title=T("finish.installed_title"))
        for item_id in installed:
            item = catalog.get(item_id)
            row = Adw.ActionRow(title=item.display_title() if item else item_id)
            if item is not None:
                icon = icons.item_image(item.icon, 30)
                icon.set_valign(Gtk.Align.CENTER)
                row.add_prefix(icon)
            group.add(row)
        box.append(group)

    options = Adw.PreferencesGroup()
    switch = Gtk.Switch(active=bool(wizard.config.get("hide_autostart")), valign=Gtk.Align.CENTER)
    row = Adw.ActionRow(title=T("finish.hide_autostart"), subtitle=T("finish.hide_hint"))

    def on_hide(widget, _pspec) -> None:
        wizard.config["hide_autostart"] = bool(widget.get_active())
        paths.save_config(wizard.config)

    switch.connect("notify::active", on_hide)
    row.add_suffix(switch)
    try:
        row.set_activatable_widget(switch)
    except AttributeError:
        row.set_activatable(True)
    options.add(row)
    box.append(options)

    buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    buttons.set_halign(Gtk.Align.CENTER)
    buttons.set_margin_top(6)

    relaunch = Gtk.Button(label=T("finish.relaunch"))
    relaunch.add_css_class("pill")
    relaunch.connect("clicked", lambda *_: _relaunch_setup(wizard))
    buttons.append(relaunch)

    uninstall = Gtk.Button(label=T("finish.uninstall"))
    uninstall.add_css_class("pill")
    uninstall.add_css_class("destructive-action")
    uninstall.connect("clicked", lambda *_: _confirm_uninstall(wizard))
    buttons.append(uninstall)

    done = Gtk.Button(label=T("common.finish"))
    done.add_css_class("pill")
    done.add_css_class("suggested-action")
    done.connect("clicked", lambda *_: _finish(wizard))
    buttons.append(done)
    box.append(buttons)

    version = base.label(T("finish.version", version=paths.APP_VERSION), "frun-step-label", xalign=0.5, wrap=False)
    version.set_halign(Gtk.Align.CENTER)
    version.set_margin_top(6)
    box.append(version)

    return base.page_scroller(box, 700)


def on_show(wizard) -> None:
    paths.save_config(wizard.config)


def _finish(wizard) -> None:
    wizard.config["completed"] = True
    paths.save_config(wizard.config)
    wizard.close()


def _relaunch_setup(wizard) -> None:
    wizard.config["completed"] = False
    wizard.config["hide_autostart"] = False
    wizard.config["selections"] = {}
    wizard.config["installed"] = []
    paths.save_config(wizard.config)
    wizard.selected = {}
    first = wizard.pages[0].ID if wizard.pages else "welcome"
    wizard.rebuild_ui(first)
    wizard.toast(T("finish.relaunched"))


def _confirm_uninstall(wizard) -> None:
    dialog = Adw.AlertDialog()
    dialog.set_heading(T("finish.uninstall_confirm_title"))
    dialog.set_body(T("finish.uninstall_confirm_body"))
    dialog.add_response("cancel", T("common.cancel"))
    dialog.add_response("uninstall", T("finish.uninstall"))
    dialog.set_response_appearance("uninstall", Adw.ResponseAppearance.DESTRUCTIVE)
    dialog.set_default_response("cancel")
    dialog.set_close_response("cancel")

    def on_response(_dialog, response: str) -> None:
        if response == "uninstall":
            wizard.start_uninstall()

    dialog.connect("response", on_response)
    dialog.present(wizard)
