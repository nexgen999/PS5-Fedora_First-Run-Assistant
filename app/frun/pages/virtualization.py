"""Page virtualisation : machines virtuelles et conteneurs de bureau."""

from __future__ import annotations

from . import base

ID = "virtualization"
ORDER = 92
TITLE_KEY = "page.virtualization.title"
HIDE_NAV = False

ITEM_IDS = [
    "virt-boxes",
    "virt-virtmanager",
    "virt-virtualbox",
    "virt-distrobox",
    "virt-toolbox",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.virtualization.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
