"""Page Podman : tout ce qui va avec Podman sur une seule page."""

from __future__ import annotations

from . import base

ID = "podman"
ORDER = 33
TITLE_KEY = "page.podman.title"
HIDE_NAV = False

ITEM_IDS = ["sys-podman", "sys-podman-desktop", "sys-pods"]
DEFAULTS = ["sys-podman", "sys-podman-desktop"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.podman.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
