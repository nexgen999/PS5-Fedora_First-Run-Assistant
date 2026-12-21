"""Page vérification finale : état rapide du système et redémarrage."""

from __future__ import annotations

import glob
import shutil
import subprocess
from pathlib import Path

from . import base

ID = "verify"
ORDER = 120
TITLE_KEY = "page.verify.title"
HIDE_NAV = False

CHECKS = (
    ("network", "verify.network"),
    ("audio", "verify.audio"),
    ("gpu", "verify.gpu"),
    ("controller", "verify.controller"),
    ("fan", "verify.fan"),
)


def _network_ok() -> bool | None:
    if not shutil.which("ip"):
        return None
    try:
        result = subprocess.run(
            ["ip", "route"], capture_output=True, text=True, timeout=5, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return "default" in result.stdout


def _audio_ok() -> bool | None:
    if not (
        shutil.which("pactl")
        or shutil.which("pipewire")
        or shutil.which("pw-play")
        or shutil.which("pulseaudio")
    ):
        return None
    return True


def _gpu_ok() -> bool | None:
    if glob.glob("/dev/dri/renderD*"):
        return True
    path = Path("/dev/dri")
    return path.is_dir() if path.exists() else None


def _controller_ok() -> bool | None:
    try:
        data = Path("/proc/bus/input/devices").read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None
    lowered = data.lower()
    return "sony" in lowered or "dualsense" in lowered or "dualshock" in lowered


def _fan_ok() -> bool | None:
    try:
        from .essentials import essentials_state

        return bool(essentials_state()["tools_ok"])
    except Exception:  # noqa: BLE001 - vérification facultative
        return None


_CHECK_FUNCS = {
    "network": _network_ok,
    "audio": _audio_ok,
    "gpu": _gpu_ok,
    "controller": _controller_ok,
    "fan": _fan_ok,
}


def _refresh(wizard) -> None:
    from ..i18n import T

    labels = getattr(wizard, "verify_labels", None) or {}
    for key, _title_key in CHECKS:
        label = labels.get(key)
        state = _CHECK_FUNCS[key]()
        label.remove_css_class("frun-status-ok")
        label.remove_css_class("frun-status-warn")
        if state is True:
            label.set_text(T("verify.ok"))
            label.add_css_class("frun-status-ok")
        elif state is False:
            label.set_text(T("verify.missing"))
            label.add_css_class("frun-status-warn")
        else:
            label.set_text(T("verify.unknown"))
            label.add_css_class("frun-status-warn")


def _confirm_reboot(wizard) -> None:
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk

    from ..i18n import T

    dialog = Adw.MessageDialog(
        transient_for=wizard,
        heading=T("verify.reboot_title"),
        body=T("verify.reboot_body"),
    )
    dialog.add_response("cancel", T("common.cancel"))
    dialog.add_response("reboot", T("verify.reboot"))
    dialog.set_response_appearance("reboot", Adw.ResponseAppearance.DESTRUCTIVE)

    def on_response(_dialog, response: str) -> None:
        if response != "reboot":
            return
        try:
            subprocess.Popen(["pkexec", "systemctl", "reboot"])  # noqa: S603,S607
        except OSError:
            wizard.toast(T("verify.reboot_failed"))

    dialog.connect("response", on_response)
    dialog.present()


def build(wizard) -> Gtk.Widget:
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk

    from ..i18n import T

    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.verify.subtitle"))

    group = Adw.PreferencesGroup(title=T("verify.group"))
    wizard.verify_labels = {}
    for key, title_key in CHECKS:
        row = Adw.ActionRow(title=T(title_key))
        status = base.label("", "frun-step-label", wrap=False)
        status.set_valign(Gtk.Align.CENTER)
        row.add_suffix(status)
        wizard.verify_labels[key] = status
        group.add(row)
    box.append(group)

    reboot_group = Adw.PreferencesGroup()
    reboot_row = Adw.ActionRow(
        title=T("verify.reboot_row_title"),
        subtitle=T("verify.reboot_row_body"),
    )
    button = Gtk.Button(label=T("verify.reboot"), valign=Gtk.Align.CENTER)
    button.add_css_class("destructive-action")
    button.connect("clicked", lambda *_: _confirm_reboot(wizard))
    reboot_row.add_suffix(button)
    reboot_group.add(reboot_row)
    box.append(reboot_group)

    _refresh(wizard)
    return base.page_scroller(box)


def on_show(wizard) -> None:
    _refresh(wizard)


def collect(wizard):
    return []
