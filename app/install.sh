#!/usr/bin/env bash
# Installation de PS5 Fedora - First Run Assistant (Fedora, GTK4 / Libadwaita).
# Usage : sudo ./app/install.sh [--source DIR] [--uninstall]
# Seuls les fichiers utiles au fonctionnement sont copiés (pas la documentation).
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$SRC"
PREFIX="${PS5FR_PREFIX:-/opt/ps5-first-run}"
BIN="${PS5FR_BIN:-/usr/local/bin/ps5-first-run}"
DESKTOP="${PS5FR_DESKTOP:-/usr/share/applications/ps5-first-run.desktop}"
AUTOSTART="${PS5FR_AUTOSTART:-/etc/xdg/autostart/ps5-first-run.desktop}"
ICON_ROOT="${PS5FR_ICON_ROOT:-/usr/share/icons/hicolor}"
ICON="${PS5FR_ICON:-/usr/share/pixmaps/ps5-first-run.svg}"
SKIP_DEPS="${PS5FR_SKIP_DEPS:-0}"
SLUG="ps5-first-run"
MODE="install"

usage() {
    cat <<'EOF'
Usage : install.sh [options]

  --source DIR   dossier de l'application à installer (défaut : ce dossier)
  --uninstall    supprime First Run Assistant du système
  -h, --help     affiche cette aide
EOF
}

while [ $# -gt 0 ]; do
    case "$1" in
        --source)
            SOURCE="$(cd "$2" && pwd)"
            shift 2
            ;;
        --uninstall)
            MODE="uninstall"
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Option inconnue : $1" >&2
            usage >&2
            exit 2
            ;;
    esac
done

# PS5FR_PREFIX et les autres variables PS5FR_* servent aux tests : elles
# permettent d'installer dans un dossier choisi sans être root.
if [ "$(id -u)" -ne 0 ] && [ -z "${PS5FR_PREFIX:-}" ]; then
    if command -v pkexec >/dev/null 2>&1; then
        exec pkexec bash "$0" "$@"
    fi
    echo "Cette installation demande les droits root : lance-la avec sudo." >&2
    exit 1
fi

stop_instances() {
    # Arrête les instances en cours (dont les anciennes restées bloquées sans
    # fenêtre, qui gardaient l'identifiant de l'application). Les processus
    # parents (l'application qui lance sa propre mise à jour ou sa
    # désinstallation) sont épargnés : elle se ferme elle-même proprement.
    command -v pgrep >/dev/null 2>&1 || return 0
    local ancestors=" " pid="$PPID" guard=0 pattern
    while [ -n "$pid" ] && [ "$pid" -gt 1 ] && [ "$guard" -lt 25 ]; do
        ancestors="${ancestors}${pid} "
        pid="$(sed 's/.*) //' "/proc/$pid/stat" 2>/dev/null | awk '{print $2}' || true)"
        guard=$((guard + 1))
    done
    for pattern in '[p]ython3 -m frun' '[p]ython3 [^ ]*ps5-first-run' 'bin/ps5-first-run' 'app/ps5-first-run'; do
        for pid in $(pgrep -f "$pattern" 2>/dev/null || true); do
            case "$ancestors" in
                *" $pid "*) continue ;;
            esac
            kill "$pid" 2>/dev/null || true
        done
    done
    return 0
}

# ------------------------------------------------------------------ désinstallation

if [ "$MODE" = "uninstall" ]; then
    stop_instances
    rm -rf "$PREFIX"
    rm -f "$BIN" "$DESKTOP" "$AUTOSTART" "$ICON"
    rm -f "$ICON_ROOT/scalable/apps/${SLUG}.svg"
    gtk-update-icon-cache -f -t "$ICON_ROOT" >/dev/null 2>&1 || true
    update-desktop-database "$(dirname "$DESKTOP")" >/dev/null 2>&1 || true
    echo "PS5 Fedora - First Run Assistant désinstallé."
    echo "Les réglages personnels (~/.config/${SLUG}) sont conservés."
    exit 0
fi

# ------------------------------------------------------------------------ installation

gtk_ready() {
    python3 -c 'import gi; gi.require_version("Gtk", "4.0"); gi.require_version("Adw", "1"); from gi.repository import Gtk, Adw' >/dev/null 2>&1
}

if [ "$SKIP_DEPS" != "1" ] && ! gtk_ready; then
    if command -v dnf >/dev/null 2>&1; then
        echo "Installation des dépendances GTK4 / Libadwaita / PyGObject…"
        dnf install -y --skip-unavailable \
            python3 python3-gobject gtk4 libadwaita polkit desktop-file-utils curl
    else
        echo "Dépendances manquantes : installe python3-gobject, gtk4 et libadwaita." >&2
        exit 1
    fi
    if ! gtk_ready; then
        echo "Les bibliothèques GTK4 / Libadwaita pour Python restent introuvables." >&2
        echo "Test : python3 -c 'import gi; gi.require_version(\"Adw\", \"1\"); from gi.repository import Gtk, Adw'" >&2
        exit 1
    fi
fi

if [ ! -f "$SOURCE/${SLUG}" ] || [ ! -d "$SOURCE/frun" ]; then
    echo "Source invalide : $SOURCE (dossier app/ attendu)" >&2
    exit 1
fi

# Seuls les fichiers utiles au fonctionnement sont copiés dans $PREFIX/app :
# lanceur, code (frun), traductions (langs), icônes et numéro de version.
rm -rf "$PREFIX/app"
install -d -m 0755 "$PREFIX/app"
install -m 0755 "$SOURCE/${SLUG}" "$PREFIX/app/${SLUG}"
if [ -f "$SOURCE/install.sh" ]; then
    install -m 0755 "$SOURCE/install.sh" "$PREFIX/app/install.sh"
fi
install -m 0644 "$SOURCE/${SLUG}.desktop" "$PREFIX/app/${SLUG}.desktop"
if [ -f "$SOURCE/version.txt" ]; then
    install -m 0644 "$SOURCE/version.txt" "$PREFIX/app/version.txt"
fi
cp -a "$SOURCE/frun" "$PREFIX/app/frun"
cp -a "$SOURCE/langs" "$PREFIX/app/langs"
if [ -d "$SOURCE/changelogs" ]; then
    cp -a "$SOURCE/changelogs" "$PREFIX/app/changelogs"
fi
install -d -m 0755 "$PREFIX/app/icons"
for name in fedora-logo.svg "${SLUG}.svg" universe.svg ps5-manager.png gaming-center.png system-manager.png playstation5.png ps5-hwcon.png nexgen999.jpg; do
    if [ -f "$SOURCE/icons/$name" ]; then
        install -m 0644 "$SOURCE/icons/$name" "$PREFIX/app/icons/$name"
    fi
done
find "$PREFIX/app" -name "__pycache__" -type d -prune -exec rm -rf {} + 2>/dev/null || true
# Une ancienne instance en mémoire ferait tourner l'ancien code : on l'arrête.
stop_instances

# ------------------------------------------------------------------ intégration système

install -d -m 0755 "$(dirname "$BIN")"
ln -sfn "$PREFIX/app/${SLUG}" "$BIN"
install -d -m 0755 "$(dirname "$DESKTOP")"
install -m 0644 "$PREFIX/app/${SLUG}.desktop" "$DESKTOP"

install -d -m 0755 "$(dirname "$ICON_ROOT")"
install -Dm0644 "$PREFIX/app/icons/${SLUG}.svg" "$ICON_ROOT/scalable/apps/${SLUG}.svg"
install -d -m 0755 "$(dirname "$ICON")"
install -m 0644 "$PREFIX/app/icons/${SLUG}.svg" "$ICON"
gtk-update-icon-cache -f -t "$ICON_ROOT" >/dev/null 2>&1 || true
update-desktop-database "$(dirname "$DESKTOP")" >/dev/null 2>&1 || true

# Démarrage automatique à la première ouverture de session. L'application
# décide elle-même de s'afficher ou non (option « ne plus afficher »).
install -d -m 0755 "$(dirname "$AUTOSTART")"
cat > "$AUTOSTART" <<EOF
[Desktop Entry]
Type=Application
Name=PS5 Fedora - First Run Assistant
Comment=Complete the Fedora installation
Exec=${BIN} --autostart
Icon=${SLUG}
Terminal=false
NoDisplay=true
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=3
EOF
chmod 0644 "$AUTOSTART"

VERSION="$(cat "$PREFIX/app/version.txt" 2>/dev/null || echo "0.0.0")"
echo "PS5 Fedora - First Run Assistant $VERSION installé dans $PREFIX."
LAUNCH_OUTPUT="$(PS5FR_NO_DIALOG=1 PYTHONDONTWRITEBYTECODE=1 "$BIN" --version 2>&1)"
if [ "$LAUNCH_OUTPUT" = "$VERSION" ]; then
    echo "Lanceur vérifié : $SLUG $VERSION"
else
    echo "Attention : le lanceur n'a pas répondu correctement." >&2
    printf '%s\n' "$LAUNCH_OUTPUT" >&2
    echo "Diagnostic : python3 -c 'import gi; gi.require_version(\"Adw\", \"1\"); from gi.repository import Gtk, Adw'" >&2
fi
echo "Lance-le depuis le menu des applications ou avec : $SLUG"
echo "Désinstallation : sudo $PREFIX/app/install.sh --uninstall"
