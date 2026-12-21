"""Page multimédia : lecteurs, Kodi et codecs."""

from __future__ import annotations

from . import base

ID = "multimedia"
ORDER = 70
TITLE_KEY = "page.multimedia.title"
HIDE_NAV = False

ITEM_IDS = ["media-mpv", "media-vlc", "media-cine", "media-kodi", "media-spotify", "media-codecs"]
DEFAULTS = ["media-vlc"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.multimedia.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
