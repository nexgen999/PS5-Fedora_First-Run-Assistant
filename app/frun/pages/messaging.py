"""Page messagerie : chat, appels et visioconférence."""

from __future__ import annotations

from . import base

ID = "messaging"
ORDER = 56
TITLE_KEY = "page.messaging.title"
HIDE_NAV = False

ITEM_IDS = [
    "msg-signal",
    "msg-telegram",
    "msg-element",
    "msg-discord",
    "msg-fractal",
    "msg-dino",
    "msg-halloy",
    "msg-keet",
    "msg-zoom",
    "msg-slack",
    "msg-protonmeet",
]
DEFAULTS = ["msg-signal"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.messaging.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
