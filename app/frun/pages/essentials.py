"""Page PS5 Essentiel : ps5-linux-tools (obligatoire) et PS5 Hardware Control.

La page vérifie l'état réel du système (binaire ps5_control, services systemd,
ps5-hwcon-gui). Si ps5-linux-tools n'est pas installé ou pas actif, il est
obligatoirement installé avant de passer à la suite.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from . import base

ID = "essentials"
ORDER = 25
TITLE_KEY = "page.essentials.title"
HIDE_NAV = False

ITEM_IDS = ["essential-tools", "essential-hwcon"]
DEFAULTS = ["essential-hwcon"]

TOOLS_BINARY = Path("/usr/local/sbin/ps5_control")
TOOLS_SERVICES = ("ps5fan.service", "ps5boost.service", "ps5-performance.service")
HWCON_BIN = Path("/usr/local/bin/ps5-hwcon-gui")
HWCON_MARKER = Path("/opt/ps5-hwcon-gui/passwordless")


def _systemctl(flag: str, unit: str) -> bool:
    if not shutil.which("systemctl"):
        return False
    try:
        result = subprocess.run(
            ["systemctl", flag, "--quiet", unit],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=6,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0


def essentials_state() -> dict[str, bool]:
    """État réel : outils ventilateur/boost installés et actifs, hwcon installé."""
    tools_ok = TOOLS_BINARY.is_file() and all(
        _systemctl("is-active", unit) and _systemctl("is-enabled", unit)
        for unit in TOOLS_SERVICES
    )
    hwcon_ok = HWCON_BIN.is_file() and HWCON_MARKER.is_file()
    return {"tools_ok": tools_ok, "hwcon_ok": hwcon_ok}


def _icon(name: str, tile: bool = False):
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    from .. import icons

    image = icons.item_image(f"file:{name}", 26 if tile else 30)
    if not tile:
        image.set_valign(Gtk.Align.CENTER)
        return image
    # Logo PS5 blanc (variante « dark ») posé sur une petite tuile sombre.
    box = Gtk.Box(valign=Gtk.Align.CENTER, halign=Gtk.Align.CENTER)
    box.add_css_class("frun-ps5-tile")
    box.append(image)
    return box


def _refresh_status(wizard) -> None:
    from ..i18n import T

    state = essentials_state()
    tools_label = getattr(wizard, "essentials_tools_status", None)
    if tools_label is not None:
        tools_label.remove_css_class("frun-status-ok")
        tools_label.remove_css_class("frun-status-warn")
        if state["tools_ok"]:
            tools_label.set_text(T("essentials.status_ok"))
            tools_label.add_css_class("frun-status-ok")
        else:
            tools_label.set_text(T("essentials.status_missing"))
            tools_label.add_css_class("frun-status-warn")
    hw_label = getattr(wizard, "essentials_hw_status", None)
    if hw_label is not None:
        hw_label.remove_css_class("frun-status-ok")
        hw_label.remove_css_class("frun-status-warn")
        if state["hwcon_ok"]:
            hw_label.set_text(T("essentials.status_ok"))
            hw_label.add_css_class("frun-status-ok")
        else:
            hw_label.set_text(T("essentials.status_optional"))
            hw_label.add_css_class("frun-status-warn")


def build(wizard):
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk

    from ..i18n import T

    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.essentials.subtitle"))

    # Obligatoire : ps5-linux-tools (ventilation + boost).
    group = Adw.PreferencesGroup(title=T("essentials.group_tools"))
    tools_row = Adw.ActionRow(
        title=T("item.essential-tools.title"),
        subtitle=T("item.essential-tools.desc"),
    )
    tools_row.set_subtitle_lines(4)
    tools_row.add_prefix(_icon("playstation5", tile=True))
    badge = base.label(T("badge.required"), "frun-badge", wrap=False)
    badge.set_valign(Gtk.Align.CENTER)
    tools_row.add_suffix(badge)
    wizard.essentials_tools_status = base.label("", "frun-step-label", wrap=False)
    wizard.essentials_tools_status.set_valign(Gtk.Align.CENTER)
    tools_row.add_suffix(wizard.essentials_tools_status)
    group.add(tools_row)
    box.append(group)

    # Optionnel (coché par défaut) : PS5 Hardware Control, sans mot de passe.
    hw_group = Adw.PreferencesGroup()
    hw_row = Adw.ActionRow(
        title="PS5 Hardware Control",
        subtitle=T("item.essential-hwcon.desc"),
    )
    hw_row.set_subtitle_lines(4)
    hw_row.add_prefix(_icon("ps5-hwcon"))
    wizard.essentials_hw_status = base.label("", "frun-step-label", wrap=False)
    wizard.essentials_hw_status.set_valign(Gtk.Align.CENTER)
    hw_row.add_suffix(wizard.essentials_hw_status)
    check = Gtk.CheckButton(
        active="essential-hwcon" in wizard.selection(ID, DEFAULTS),
        valign=Gtk.Align.CENTER,
        tooltip_text="PS5 Hardware Control",
    )
    check.connect(
        "toggled",
        lambda button: wizard.set_selected(ID, "essential-hwcon", button.get_active(), DEFAULTS),
    )
    hw_row.add_suffix(check)
    try:
        hw_row.set_activatable_widget(check)
    except AttributeError:
        hw_row.set_activatable(True)
    hw_group.add(hw_row)
    box.append(hw_group)

    _refresh_status(wizard)
    return base.page_scroller(box)


def on_show(wizard) -> None:
    _refresh_status(wizard)


def collect(wizard):
    from .. import catalog

    state = essentials_state()
    items = []
    if not state["tools_ok"]:
        items.append(catalog.ITEMS["essential-tools"])
    chosen = set(wizard.selection(ID, DEFAULTS))
    if "essential-hwcon" in chosen and not state["hwcon_ok"]:
        items.append(catalog.ITEMS["essential-hwcon"])
    return items
