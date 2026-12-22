"""Page langages et outils : compilation, Python, Node.js, Java, Go, Rust, Ruby."""

from __future__ import annotations

from . import base

ID = "syscomponents"
ORDER = 35
TITLE_KEY = "page.syscomponents.title"
HIDE_NAV = False

ITEM_IDS = [
    "sys-buildtools",
    "sys-python",
    "sys-node",
    "sys-pnpm",
    "sys-bun",
    "sys-java",
    "sys-go",
    "sys-rust",
    "sys-ruby",
]
DEFAULTS = ["sys-buildtools", "sys-python", "sys-node"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.syscomponents.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
