"""Page organisation : notes, tâches et calendrier."""

from __future__ import annotations

from . import base

ID = "organization"
ORDER = 61
TITLE_KEY = "page.organization.title"
HIDE_NAV = False

ITEM_IDS = [
    "org-joplin",
    "org-logseq",
    "org-superproductivity",
    "org-notes",
    "org-todo",
    "org-calendar",
    "org-planify",
]
DEFAULTS = ["org-joplin"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.organization.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
