"""Page vidéo : lecteurs, montage, capture d'écran et codecs."""

from __future__ import annotations

from . import base

ID = "multimedia"
ORDER = 72
TITLE_KEY = "page.multimedia.title"
HIDE_NAV = False

ITEM_IDS = [
    "media-vlc",
    "media-mpv",
    "media-cine",
    "media-kodi",
    "vid-celluloid",
    "vid-handbrake",
    "vid-kdenlive",
    "vid-shotcut",
    "vid-losslesscut",
    "vid-obs",
    "vid-kooha",
    "media-codecs",
]
DEFAULTS = ["media-mpv", "vid-kooha", "media-codecs"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.multimedia.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
