"""Page composants système : runtimes, conteneurs, serveurs et outils web."""

from __future__ import annotations

from . import base

ID = "syscomponents"
ORDER = 32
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
    "sys-php",
    "sys-ruby",
    "sys-docker",
    "sys-podman",
    "sys-podman-desktop",
    "sys-portainer",
    "sys-cockpit",
    "sys-runtipi",
    "sys-forgejo",
    "sys-lamp",
    "sys-nginx",
    "sys-caddy",
    "sys-npm",
    "sys-phpmyadmin",
]
DEFAULTS = ["sys-buildtools", "sys-python"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.syscomponents.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
