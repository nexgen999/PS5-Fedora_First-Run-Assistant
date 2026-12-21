"""Page streaming : serveurs multimédias et vidéo en ligne."""

from __future__ import annotations

from . import base

ID = "streaming"
ORDER = 74
TITLE_KEY = "page.streaming.title"
HIDE_NAV = False

ITEM_IDS = [
    "str-jellyfin",
    "str-jellyfinserver",
    "str-moonfin",
    "str-plex",
    "str-stremio",
    "str-freetube",
    "str-streamlink",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.streaming.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
