"""Page audio : musique, lecteurs et création audio."""

from __future__ import annotations

from . import base

ID = "audio"
ORDER = 68
TITLE_KEY = "page.audio.title"
HIDE_NAV = False

ITEM_IDS = [
    "aud-amberol",
    "aud-elisa",
    "aud-audacious",
    "aud-strawberry",
    "aud-lollypop",
    "media-spotify",
    "aud-easyeffects",
    "aud-audacity",
    "aud-ardour",
    "aud-lmms",
    "aud-rufin",
    "aud-shortwave",
    "aud-tuner",
    "aud-podcasts",
]
DEFAULTS = ["aud-easyeffects"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.audio.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
