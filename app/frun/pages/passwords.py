"""Page mots de passe : gestionnaires de mots de passe."""

from __future__ import annotations

from . import base

ID = "passwords"
ORDER = 57
TITLE_KEY = "page.passwords.title"
HIDE_NAV = False

ITEM_IDS = [
    "pw-keepassxc",
    "pw-bitwarden",
    "pw-protonpass",
    "pw-secrets",
    "pw-onepassword",
    "pw-authenticator",
    "pw-keyguard",
    "pw-protonauthenticator",
]
DEFAULTS = ["pw-keepassxc"]


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.passwords.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
