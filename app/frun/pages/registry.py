"""Registre ordonné des pages du setup.

Pour changer l'ordre des pages : modifier la constante ``ORDER`` dans le
module de la page (ex. ``browsers.py``). Pour masquer une page : ajouter son
identifiant dans ``HIDDEN_PAGES`` ci-dessous.

Un utilisateur peut aussi surcharger l'ordre sans toucher au code via
``~/.config/ps5-first-run/config.json`` :

    "pages": {"order": {"browsers": 45}, "hidden": ["utilities"]}
"""

from __future__ import annotations

from types import ModuleType

from .. import paths  # noqa: F401  (garde le module importable seul)
from . import (
    accessibility,
    ai,
    audio,
    backup,
    bazaar,
    browsers,
    coding,
    devapps,
    docker,
    downloads,
    email,
    essentials,
    finance,
    finish,
    gameextras,
    games,
    gnome,
    hardware,
    images,
    language,
    links,
    maintenance,
    messaging,
    mobile,
    multimedia,
    network,
    office,
    organization,
    passwords,
    podman,
    proton,
    reading,
    repos,
    security,
    streaming,
    syscomponents,
    utilities,
    verify,
    virtualization,
    webserver,
    welcome,
)

# Toutes les pages connues. L'ordre d'affichage vient de ``module.ORDER``.
MODULES: list[ModuleType] = [
    welcome,
    language,
    essentials,
    devapps,
    repos,
    docker,
    podman,
    webserver,
    syscomponents,
    bazaar,
    browsers,
    email,
    messaging,
    passwords,
    network,
    downloads,
    office,
    organization,
    finance,
    images,
    audio,
    multimedia,
    streaming,
    reading,
    games,
    proton,
    gameextras,
    ai,
    coding,
    virtualization,
    mobile,
    gnome,
    utilities,
    accessibility,
    hardware,
    backup,
    maintenance,
    security,
    links,
    verify,
    finish,
]

# Pages masquées par défaut (mettre par exemple "utilities" pour la retirer).
HIDDEN_PAGES: set[str] = set()


def ordered_pages(config: dict | None = None) -> list[ModuleType]:
    """Pages visibles, triées par ``ORDER`` puis par l'ordre du registre."""
    pages_config = (config or {}).get("pages") or {}
    overrides = pages_config.get("order") or {}
    hidden = set(HIDDEN_PAGES) | set(pages_config.get("hidden") or [])
    ordered: list[tuple[float, int, ModuleType]] = []
    for index, module in enumerate(MODULES):
        if module.ID in hidden:
            continue
        try:
            order = float(overrides.get(module.ID, module.ORDER))
        except (TypeError, ValueError):
            order = float(module.ORDER)
        ordered.append((order, index, module))
    ordered.sort(key=lambda entry: (entry[0], entry[1]))
    return [module for _order, _index, module in ordered]


def page_ids(config: dict | None = None) -> list[str]:
    return [module.ID for module in ordered_pages(config)]
