"""Page téléchargements : torrents et téléchargements directs."""

from __future__ import annotations

from . import base

ID = "downloads"
ORDER = 59
TITLE_KEY = "page.downloads.title"
HIDE_NAV = False

ITEM_IDS = [
    "dl-qbittorrent",
    "dl-deluge",
    "dl-transmission",
    "dl-motrix",
    "dl-fdm",
    "dl-jdownloader",
    "dl-ytdn",
    "dl-abdownload",
    "dl-aria2",
]
DEFAULTS = ["dl-qbittorrent"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.downloads.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
