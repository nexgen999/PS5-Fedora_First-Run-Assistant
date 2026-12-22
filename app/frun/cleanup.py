"""Nettoyage final avant redémarrage : mise à jour du système et fichiers inutiles.

Chaque commande est tolérante : si un outil est absent (flatpak, podman, docker),
l'étape le dit et passe à la suivante. Le journal affiche tout le résultat.
"""

from __future__ import annotations

from .catalog import Item, Step

CLEANUP_ID = "__cleanup__"


def cleanup_item() -> Item:
    """Élément technique exécuté par le runner (non présent dans le catalogue)."""
    return Item(
        id=CLEANUP_ID,
        title="Mise à jour et nettoyage",
        title_key="verify.cleanup_switch",
        icon="",
        steps=(
            Step(cmd=("dnf", "upgrade", "--refresh", "-y"), root=True),
            Step(cmd=("dnf", "autoremove", "-y"), root=True),
            Step(cmd=("dnf", "clean", "packages"), root=True),
            Step(
                shell=(
                    "if command -v flatpak >/dev/null 2>&1; then\n"
                    "    flatpak uninstall --unused -y\n"
                    "else\n"
                    "    echo 'flatpak absent : rien à nettoyer'\n"
                    "fi"
                ),
                root=True,
            ),
            Step(
                shell=(
                    "if command -v podman >/dev/null 2>&1; then\n"
                    "    podman image prune -af\n"
                    "else\n"
                    "    echo 'podman absent : rien à nettoyer'\n"
                    "fi"
                ),
                root=True,
            ),
            Step(
                shell=(
                    "if command -v docker >/dev/null 2>&1; then\n"
                    "    docker image prune -af || echo 'Docker non démarré ou image prune en échec'\n"
                    "else\n"
                    "    echo 'docker absent : rien à nettoyer'\n"
                    "fi"
                ),
                root=True,
            ),
        ),
    )
