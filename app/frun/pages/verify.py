"""Page vérification finale : état du système, résumé, nettoyage et redémarrage."""

from __future__ import annotations

import glob
import shutil
import subprocess
from pathlib import Path

from .. import catalog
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
    ("engines", "verify.engines"),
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


def _engines_ok() -> bool | None:
    """OK si Docker et Podman ne sont pas installés ensemble."""
    from .. import conflicts

    docker, podman = conflicts.engines_installed()
    if docker and podman:
        return False
    if docker or podman:
        return True
    return None


_CHECK_FUNCS = {
    "network": _network_ok,
    "audio": _audio_ok,
    "gpu": _gpu_ok,
    "controller": _controller_ok,
    "fan": _fan_ok,
    "engines": _engines_ok,
}


# ------------------------------------------------------------------ résumé


def services_enabled_count() -> int | None:
    """Nombre de services systemd activés, ou ``None`` si non vérifiable."""
    if not shutil.which("systemctl"):
        return None
    try:
        result = subprocess.run(
            [
                "systemctl",
                "list-unit-files",
                "--type=service",
                "--state=enabled",
                "--no-legend",
                "--no-pager",
            ],
            capture_output=True,
            text=True,
            timeout=6,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return len(lines)


def disk_info() -> tuple[float, float, float] | None:
    """(utilisé, total, libre) en Go, ou ``None`` si non vérifiable."""
    try:
        usage = shutil.disk_usage(Path.home())
    except OSError:
        try:
            usage = shutil.disk_usage("/")
        except OSError:
            return None
    return (usage.used / 1e9, usage.total / 1e9, usage.free / 1e9)


def _installed_ids(wizard) -> list[str]:
    return [str(x) for x in (wizard.config.get("installed") or [])]


def _refresh_summary(wizard) -> None:
    from ..i18n import T

    labels = getattr(wizard, "verify_summary", None) or {}
    installed = _installed_ids(wizard)
    if "installed" in labels:
        labels["installed"].set_text(T("verify.summary_installed", count=len(installed)))
    if "services" in labels:
        count = services_enabled_count()
        labels["services"].set_text(
            T("verify.summary_services", count=count)
            if count is not None
            else T("verify.unknown")
        )
    if "disk" in labels:
        info = disk_info()
        if info is None:
            labels["disk"].set_text(T("verify.unknown"))
        else:
            used, total, free = info
            labels["disk"].set_text(
                T(
                    "verify.summary_disk",
                    used=f"{used:.1f}",
                    total=f"{total:.1f}",
                    free=f"{free:.1f}",
                )
            )


def _refresh_apps(wizard, force: bool = False) -> None:
    """Met à jour les listes « installées » et « non installées »."""
    from ..i18n import T

    state = getattr(wizard, "verify_apps", None)
    if not state:
        return
    installed = set(_installed_ids(wizard))
    for key, title_key in (("installed", "verify.apps_installed"), ("missing", "verify.apps_not_installed")):
        expander = state[key]["expander"]
        count = len([i for i in catalog.ITEMS if (i in installed) == (key == "installed")])
        try:
            expander.set_title(T(title_key, count=count))
        except AttributeError:
            pass
        try:
            expanded = expander.get_expanded()
        except AttributeError:
            expanded = True
        if not force and not expanded:
            state[key]["dirty"] = True
            continue
        _populate_expander(wizard, key, expander)
        state[key]["dirty"] = False


def _populate_expander(wizard, key: str, expander) -> None:
    from gi.repository import Gtk

    from .. import catalog
    from ..i18n import T

    # Retire les lignes déjà ajoutées (Adw.ExpanderRow.remove, libadwaita 1.4+).
    for row in list(getattr(wizard, f"_verify_rows_{key}", [])):
        try:
            expander.remove(row)
        except (AttributeError, TypeError, ValueError):
            break
    rows: list = []
    installed = set(_installed_ids(wizard))
    if key == "installed":
        items = [catalog.ITEMS[i] for i in catalog.ITEMS if i in installed]
    else:
        items = [catalog.get(i) for i in catalog.ITEMS if i not in installed]
        items = [item for item in items if item is not None]
    if not items:
        row = Gtk.ListBoxRow(activatable=False, selectable=False)
        row.set_child(base.label(T("verify.apps_empty"), "dim-label"))
        try:
            expander.add_row(row)
            rows.append(row)
        except AttributeError:
            pass
    for item in items:
        row = Gtk.ListBoxRow(activatable=False, selectable=False)
        line = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        line.set_margin_top(6)
        line.set_margin_bottom(6)
        line.set_margin_start(10)
        line.set_margin_end(10)
        from .. import icons

        large = item.icon.startswith(("flathub:", "dash:", "flatpark:", "file:"))
        icon = icons.item_image(item.icon, 30 if large else 24)
        icon.set_valign(Gtk.Align.CENTER)
        line.append(icon)
        title = base.label(item.display_title(), wrap=False)
        title.set_hexpand(True)
        title.set_ellipsize(3)  # Pango.EllipsizeMode.END
        line.append(title)
        status = base.label(
            T("verify.apps_status_installed" if key == "installed" else "verify.apps_status_missing"),
            "frun-step-label",
            wrap=False,
        )
        status.set_valign(Gtk.Align.CENTER)
        line.append(status)
        row.set_child(line)
        try:
            expander.add_row(row)
            rows.append(row)
        except AttributeError:
            break
    setattr(wizard, f"_verify_rows_{key}", rows)


def _refresh(wizard) -> None:
    from ..i18n import T

    labels = getattr(wizard, "verify_labels", None) or {}
    for key, _title_key in CHECKS:
        label = labels.get(key)
        if label is None:
            continue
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
    _refresh_summary(wizard)
    _refresh_apps(wizard)


def _confirm_reboot(wizard) -> None:
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk  # noqa: F401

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


def _summary_row(title: str, subtitle: str) -> tuple:
    import gi

    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk

    row = Adw.ActionRow(title=title, subtitle=subtitle)
    value = base.label("", "frun-step-label", wrap=False)
    value.set_valign(Gtk.Align.CENTER)
    row.add_suffix(value)
    return row, value


def _build_apps_expander(wizard, key: str, title_key: str):
    import gi

    gi.require_version("Adw", "1")
    from gi.repository import Adw

    from ..i18n import T

    expander = Adw.ExpanderRow(title=T(title_key, count=0))
    try:
        expander.connect("notify::expanded", lambda row, _pspec: _on_expand(wizard, key, row))
    except Exception:  # noqa: BLE001 - signal facultatif
        pass
    return expander


def _on_expand(wizard, key: str, expander) -> None:
    state = getattr(wizard, "verify_apps", None)
    if not state:
        return
    try:
        if not expander.get_expanded():
            return
    except AttributeError:
        return
    if state[key].get("dirty", True):
        _populate_expander(wizard, key, expander)
        state[key]["dirty"] = False


def build(wizard) -> Gtk.Widget:
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    from gi.repository import Adw, Gtk

    from ..i18n import T

    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.verify.subtitle"))

    # --- résumé : applications, services, disque
    summary_group = Adw.PreferencesGroup(title=T("verify.summary_group"))
    wizard.verify_summary = {}
    for key in ("installed", "services", "disk"):
        row, value = _summary_row(T(f"verify.summary_{key}_title"), "")
        wizard.verify_summary[key] = value
        summary_group.add(row)
    box.append(summary_group)

    # --- état du système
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

    # --- applications installées / non installées
    apps_group = Adw.PreferencesGroup(title=T("verify.apps_group"))
    wizard.verify_apps = {}
    for key in ("installed", "missing"):
        title_key = "verify.apps_installed" if key == "installed" else "verify.apps_not_installed"
        expander = _build_apps_expander(wizard, key, title_key)
        wizard.verify_apps[key] = {"expander": expander, "dirty": True}
        apps_group.add(expander)
    box.append(apps_group)

    # --- nettoyage avant redémarrage
    cleanup_group = Adw.PreferencesGroup(title=T("verify.cleanup_group"))
    switch = Gtk.Switch(
        active=bool(wizard.config.get("cleanup_before_reboot")),
        valign=Gtk.Align.CENTER,
    )
    cleanup_row = Adw.ActionRow(
        title=T("verify.cleanup_switch"), subtitle=T("verify.cleanup_hint")
    )

    def on_cleanup(widget, _pspec) -> None:
        wizard.config["cleanup_before_reboot"] = bool(widget.get_active())
        from .. import paths

        paths.save_config(wizard.config)

    switch.connect("notify::active", on_cleanup)
    cleanup_row.add_suffix(switch)
    try:
        cleanup_row.set_activatable_widget(switch)
    except AttributeError:
        cleanup_row.set_activatable(True)
    cleanup_group.add(cleanup_row)

    cleanup_action = Adw.ActionRow(
        title=T("verify.cleanup_run"), subtitle=T("verify.cleanup_run_body")
    )
    cleanup_button = Gtk.Button(label=T("verify.cleanup_button"), valign=Gtk.Align.CENTER)
    cleanup_button.connect("clicked", lambda *_: _run_cleanup(wizard))
    cleanup_action.add_suffix(cleanup_button)
    cleanup_group.add(cleanup_action)
    box.append(cleanup_group)

    # --- redémarrage (séparé du nettoyage)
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


def _run_cleanup(wizard) -> None:
    starter = getattr(wizard, "start_cleanup", None)
    if callable(starter):
        starter()


def on_show(wizard) -> None:
    _refresh(wizard)
    # Libère les listes dépliées pour qu'elles se reconstruisent à l'ouverture.
    state = getattr(wizard, "verify_apps", None)
    if state:
        for key in ("installed", "missing"):
            state[key]["dirty"] = True


def collect(wizard):
    return []
