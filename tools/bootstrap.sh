#!/usr/bin/env bash
# Installation à distance de PS5 Fedora - First Run Assistant.
# Usage : curl -fsSL https://raw.githubusercontent.com/nexgen999/PS5-Fedora_First-Run-Assistant/main/tools/bootstrap.sh | bash
# Télécharge l'archive de la branche main (toujours à jour) et lance son
# install.sh. Seuls les fichiers de app/ sont installés (pas la documentation).
set -euo pipefail

REPO="nexgen999/PS5-Fedora_First-Run-Assistant"
API="https://api.github.com/repos/${REPO}/releases/latest"
MAIN_ARCHIVE="https://github.com/${REPO}/archive/refs/heads/main.tar.gz"

if ! command -v curl >/dev/null 2>&1; then
    echo "curl est requis pour télécharger l'application." >&2
    exit 1
fi

# Par défaut : archive de la branche main, toujours à jour. Mettre
# PS5FR_USE_RELEASE=1 pour prendre l'archive de la dernière release.
url="$MAIN_ARCHIVE"
if [ "${PS5FR_USE_RELEASE:-0}" = "1" ] && command -v python3 >/dev/null 2>&1; then
    release_url="$(curl -fsSL "$API" 2>/dev/null | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    raise SystemExit(0)
for asset in data.get("assets") or []:
    name = str(asset.get("name") or "")
    if name.endswith(".tar.gz") and "sha" not in name.lower():
        print(asset.get("browser_download_url") or "")
        break
' 2>/dev/null || true)"
    if [ -n "$release_url" ]; then
        url="$release_url"
    fi
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

echo "Téléchargement de PS5 Fedora - First Run Assistant…"
curl -fsSL "$url" -o "$tmp/app.tar.gz"
tar -xzf "$tmp/app.tar.gz" -C "$tmp"

script="$(find "$tmp" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
if [ -z "$script" ]; then
    echo "Archive invalide : install.sh introuvable." >&2
    exit 1
fi
source_dir="$(dirname "$script")"
bash "$script" --source "$source_dir"
