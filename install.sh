#!/usr/bin/env bash
# Raccourci depuis un clone (ou une archive) du dépôt : installe l'application.
# Usage : sudo bash install.sh          (ou simplement : bash install.sh)
# L'application est copiée dans /opt/ps5-first-run ; le dossier du dépôt
# n'est pas modifié.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ ! -f "$HERE/app/install.sh" ]; then
    echo "Dossier app/ introuvable : lance ce script depuis la racine du dépôt." >&2
    echo "Installation à distance :" >&2
    echo "  curl -fsSL https://raw.githubusercontent.com/nexgen999/PS5-Fedora_First-Run-Assistant/main/tools/bootstrap.sh | bash" >&2
    exit 1
fi
exec bash "$HERE/app/install.sh" --source "$HERE/app" "$@"
