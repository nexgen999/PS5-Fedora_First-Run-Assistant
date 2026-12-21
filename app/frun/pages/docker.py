"""Page Docker : moteur Docker, Portainer et Runtipi."""

from __future__ import annotations

from . import base

ID = "docker"
ORDER = 32
TITLE_KEY = "page.docker.title"
HIDE_NAV = False

ITEM_IDS = ["sys-docker", "sys-portainer", "sys-runtipi"]
DEFAULTS = ["sys-docker"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.docker.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
