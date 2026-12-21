"""Page entretien et mises à jour : mises à jour automatiques, firmware, nettoyage."""

from __future__ import annotations

from . import base

ID = "maintenance"
ORDER = 109
TITLE_KEY = "page.maintenance.title"
HIDE_NAV = False

ITEM_IDS = ["mnt-dnfauto", "mnt-fwupd", "mnt-flatpak", "mnt-bleachbit", "mnt-trim"]
DEFAULTS = ["mnt-dnfauto", "mnt-fwupd"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.maintenance.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
