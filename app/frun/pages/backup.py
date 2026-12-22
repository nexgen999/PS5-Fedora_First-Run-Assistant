"""Page sauvegarde et synchronisation : points de restauration, sauvegardes, cloud."""

from __future__ import annotations

from . import base

ID = "backup"
ORDER = 108
TITLE_KEY = "page.backup.title"
HIDE_NAV = False

ITEM_IDS = [
    "bak-timeshift",
    "bak-pika",
    "bak-vorta",
    "bak-syncthing",
    "bak-nextcloud",
    "bak-rclone",
    "bak-dejadup",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.backup.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
