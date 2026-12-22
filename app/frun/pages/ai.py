"""Page IA : assistants et modèles locaux."""

from __future__ import annotations

from . import base

ID = "ai"
ORDER = 88
TITLE_KEY = "page.ai.title"
HIDE_NAV = False

ITEM_IDS = [
    "ai-alpaca",
    "ai-claude",
    "ai-opencode",
    "ai-jan",
    "ai-freebuff",
    "ai-ollama",
    "ai-openwebui",
    "ai-openwebui-podman",
]
DEFAULTS = ["ai-alpaca"]


def build(wizard):
    return base.selection_page(wizard, ID, TITLE_KEY, "page.ai.subtitle", ITEM_IDS, DEFAULTS)


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
