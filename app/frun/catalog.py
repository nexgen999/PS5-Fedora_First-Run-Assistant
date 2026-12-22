"""Catalogue des éléments installables : source unique de vérité.

Chaque page du setup choisit parmi les éléments déclarés ici. Ajouter une
application revient à ajouter un ``Item`` dans ``ITEMS`` puis à l'inscrire dans
la page voulue (voir ``frun/pages``). Changer l'ordre des pages se fait dans
``frun/pages/registry.py`` ou dans la configuration utilisateur.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, replace

from .i18n import T

FLATHUB_URL = "https://flathub.org/repo/flathub.flatpakrepo"
FLATPARK_URL = "https://dl.flatpark.org/flatpark.flatpakrepo"


@dataclass(frozen=True)
class Step:
    """Une commande du terminal. ``cmd`` (argv) ou ``shell`` (script bash)."""

    cmd: tuple[str, ...] | None = None
    shell: str | None = None
    root: bool = True
    label: str = ""


@dataclass(frozen=True)
class Item:
    id: str
    title: str
    icon: str
    steps: tuple[Step, ...]
    title_key: str = ""
    desc_key: str = ""
    badge_key: str = ""
    extra_badge_key: str = ""
    flathub: str = ""
    ports: tuple[int, ...] = ()

    def display_title(self) -> str:
        return T(self.title_key) if self.title_key else self.title

    def display_desc(self) -> str:
        return T(self.desc_key) if self.desc_key else ""


def _flatpak(app_id: str, remote: str = "flathub") -> Step:
    return Step(
        cmd=(
            "flatpak",
            "install",
            "-y",
            "--system",
            "--noninteractive",
            "--or-update",
            remote,
            app_id,
        ),
        root=True,
    )


def _dnf(*packages: str) -> Step:
    return Step(cmd=("dnf", "install", "-y", "--skip-unavailable", *packages), root=True)


def _item(
    item_id: str,
    title: str,
    icon: str,
    steps: tuple[Step, ...],
    *,
    title_key: str = "",
    desc_key: str = "",
    badge_key: str = "",
    extra_badge_key: str = "",
    flathub: str = "",
    ports: tuple[int, ...] = (),
) -> Item:
    return Item(
        id=item_id,
        title=title,
        icon=icon,
        steps=steps,
        title_key=title_key,
        desc_key=desc_key or f"item.{item_id}.desc",
        badge_key=badge_key,
        extra_badge_key=extra_badge_key,
        flathub=flathub,
        ports=ports,
    )


def _flatpak_item(
    item_id: str,
    title: str,
    app_id: str,
    *,
    desc_key: str = "",
    badge_key: str = "",
) -> Item:
    return _item(
        item_id,
        title,
        f"flathub:{app_id}",
        (_flatpak(app_id),),
        desc_key=desc_key,
        badge_key=badge_key,
        flathub=app_id,
    )


def _flatpark_item(
    item_id: str,
    title: str,
    app_id: str,
    *,
    desc_key: str = "",
    badge_key: str = "",
) -> Item:
    """Application Flatpak du dépôt FlatPark (icône https://flatpark.org/icons)."""
    return _item(
        item_id,
        title,
        f"flatpark:{app_id}",
        (_flatpak(app_id, "flatpark"),),
        desc_key=desc_key,
        badge_key=badge_key,
    )


# Script d'installation d'Apache OpenOffice : dernière version publiée sur
# downloads.apache.org, paquets RPM officiels, lanceurs ajoutés au menu.
OPENOFFICE_SCRIPT = r"""
set -e
BASE="https://downloads.apache.org/openoffice"
VER="$(curl -fsSL "$BASE/" | grep -oE 'href="[0-9]+(\.[0-9]+)+/"' | grep -oE '[0-9]+(\.[0-9]+)+' | sort -V | tail -n 1)"
[ -n "$VER" ] || { echo "Version OpenOffice introuvable"; exit 1; }
echo "Apache OpenOffice $VER"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL "$BASE/$VER/binaries/en-US/Apache_OpenOffice_${VER}_Linux_x86-64_install-rpm_en-US.tar.gz" -o "$TMP/oo.tar.gz"
tar -xzf "$TMP/oo.tar.gz" -C "$TMP"
dnf install -y "$TMP"/en-US/RPMS/*.rpm
for f in /opt/openoffice4/share/applications/*.desktop; do
    [ -f "$f" ] && install -m 0644 "$f" /usr/share/applications/
done
update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
"""

CODECS_SCRIPT = (
    "dnf install -y --allowerasing --skip-unavailable "
    "ffmpeg libavcodec-freeworld gstreamer1-plugins-bad-freeworld "
    "gstreamer1-plugins-ugly gstreamer1-plugins-bad-free-extras gstreamer1-plugin-openh264"
)

# Script d'installation d'une AppImage depuis la dernière release GitHub :
# télécharge l'AppImage x86_64, l'installe dans /opt/appimages, crée le
# lanceur /usr/local/bin/<nom> et l'entrée du menu avec l'icône Flathub.
APPIMAGE_SCRIPT = r"""
set -e
REPO="__REPO__"
NAME="__NAME__"
TITLE="__TITLE__"
ICON_ID="__ICON_ID__"
DESKTOP_ID="__DESKTOP_ID__"
URL="$(curl -fsSL "https://api.github.com/repos/$REPO/releases/latest" | python3 -c '
import json, sys
data = json.load(sys.stdin)
for asset in data.get("assets") or []:
    name = str(asset.get("name") or "")
    if "x86_64" in name and name.endswith(".AppImage"):
        print(asset.get("browser_download_url") or "")
        break
')"
[ -n "$URL" ] || { echo "AppImage introuvable pour $REPO"; exit 1; }
echo "Téléchargement de $URL"
dnf install -y fuse-libs >/dev/null 2>&1 || true
install -d -m 0755 /opt/appimages
curl -fsSL "$URL" -o "/opt/appimages/$NAME.AppImage"
chmod 0755 "/opt/appimages/$NAME.AppImage"
ln -sfn "/opt/appimages/$NAME.AppImage" "/usr/local/bin/$NAME"
curl -fsSL "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/$ICON_ID.png" -o "/opt/appimages/$NAME.png" || true
cat > "/usr/share/applications/$DESKTOP_ID.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=$TITLE
Exec=/opt/appimages/$NAME.AppImage %U
Icon=/opt/appimages/$NAME.png
Categories=Game;
Terminal=false
EOF
update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
"""


def _appimage_item(
    item_id: str,
    title: str,
    repo: str,
    name: str,
    icon_app_id: str,
) -> Item:
    script = (
        APPIMAGE_SCRIPT.replace("__REPO__", repo)
        .replace("__NAME__", name)
        .replace("__TITLE__", title)
        .replace("__ICON_ID__", icon_app_id)
        .replace("__DESKTOP_ID__", name)
    )
    return _item(item_id, title, f"flathub:{icon_app_id}", (Step(shell=script, root=True),))

# Script PS5 Essentiel : ps5-linux-tools (wiki PS5 Fedora, section fan-boost) :
# dépendances, compilation, install.sh (ps5fan.service + ps5boost.service),
# service ps5-performance.service (ventilateur + boost au démarrage) et
# activation immédiate du ventilateur et du boost.
ESSENTIAL_TOOLS_SCRIPT = r"""
set -e
dnf install -y git make gcc zlib-devel
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone --depth=1 https://github.com/ps5-linux/ps5-linux-tools "$TMP/tools"
cd "$TMP/tools"
make
./install.sh
cat > /etc/systemd/system/ps5-performance.service <<'EOF'
[Unit]
Description=PS5 Fan Control and Boost Mode
After=multi-user.target

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/ps5_control --fan on
ExecStartPost=/usr/local/sbin/ps5_control --boost on
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now ps5fan.service ps5boost.service
systemctl enable --now ps5-performance.service
/usr/local/sbin/ps5_control --fan on
/usr/local/sbin/ps5_control --boost on
"""

# Script PS5 Hardware Control (wiki PS5 Fedora, section hardware-control) : le
# script officiel refuse de tourner en root et appelle sudo. Depuis pkexec
# (déjà root), on simule le compte normal pour « id » et on exécute « sudo »
# directement, puis on installe avec --passwordless (sans mot de passe).
ESSENTIAL_HWCON_SCRIPT = r"""
set -e
REAL_USER="$(getent passwd "${PKEXEC_UID:-0}" | cut -d: -f1)"
if [ -z "$REAL_USER" ] || [ "$REAL_USER" = "root" ]; then
    REAL_USER="${SUDO_USER:-$(logname 2>/dev/null || echo root)}"
fi
REAL_UID="$(/usr/bin/id -u "$REAL_USER" 2>/dev/null || echo 1000)"
REAL_HOME="$(getent passwd "$REAL_USER" | cut -d: -f6)"
SHIM="$(mktemp -d)"
trap 'rm -rf "$SHIM"' EXIT
mkdir -p "$SHIM/bin"
cat > "$SHIM/bin/id" <<SHIMEOF
#!/bin/bash
if [ "\$1" = "-u" ]; then echo $REAL_UID; exit 0; fi
if [ "\$1" = "-un" ] || [ "\$1" = "-nu" ]; then echo $REAL_USER; exit 0; fi
exec /usr/bin/id "\$@"
SHIMEOF
cat > "$SHIM/bin/sudo" <<'SHIMEOF'
#!/bin/bash
while [ $# -gt 0 ]; do
    case "$1" in
        -n|-E) shift ;;
        *) break ;;
    esac
done
exec "$@"
SHIMEOF
chmod 0755 "$SHIM/bin/id" "$SHIM/bin/sudo"
curl -fsSL https://raw.githubusercontent.com/NotHavocc/ps5-hwcon-gui/main/install.sh -o "$SHIM/install.sh"
env HOME="$REAL_HOME" USER="$REAL_USER" LOGNAME="$REAL_USER" XDG_CONFIG_HOME="$REAL_HOME/.config" \
    PATH="$SHIM/bin:$PATH" bash "$SHIM/install.sh" --passwordless
if [ -f "$REAL_HOME/.config/autostart/ps5-hwcon-gui.desktop" ]; then
    chown "$REAL_USER:" "$REAL_HOME/.config/autostart/ps5-hwcon-gui.desktop" 2>/dev/null || true
fi
"""

# PS5 Fedora Manager : archive de main + install.sh (GTK4 / Libadwaita).
MANAGER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/ps5-fedora-manager/archive/refs/heads/main.tar.gz -o "$TMP/manager.tar.gz"
tar -xzf "$TMP/manager.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 3 -type f -name install.sh | head -n 1)"
[ -n "$SCRIPT" ] || { echo "install.sh introuvable dans l'archive PS5 Fedora Manager"; exit 1; }
bash "$SCRIPT"
"""

# PS5 Fedora Gaming Center : archive de main + app/install.sh.
GAMING_CENTER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz -o "$TMP/gc.tar.gz"
tar -xzf "$TMP/gc.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive Gaming Center"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
"""

# PS5 Fedora System Manager : archive de main + app/install.sh.
SYSTEM_MANAGER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_System-Manager/archive/refs/heads/main.tar.gz -o "$TMP/sm.tar.gz"
tar -xzf "$TMP/sm.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive System Manager"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
"""

ITEMS: dict[str, Item] = {}


def _register(item: Item) -> Item:
    ITEMS[item.id] = item
    return item


# ------------------------------------------------------------------ PS5 Essentiel

_register(
    _item(
        "essential-tools",
        "ps5-linux-tools",
        "file:playstation5",
        (Step(shell=ESSENTIAL_TOOLS_SCRIPT, root=True),),
        title_key="item.essential-tools.title",
        desc_key="item.essential-tools.desc",
        badge_key="badge.required",
    )
)
_register(
    _item(
        "essential-hwcon",
        "PS5 Hardware Control",
        "file:ps5-hwcon",
        (Step(shell=ESSENTIAL_HWCON_SCRIPT, root=True),),
        desc_key="item.essential-hwcon.desc",
    )
)


# ------------------------------------------------------------------ dépôts

_register(
    _item(
        "repo-rpmfusion-free",
        "RPM Fusion Free",
        "network-server-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y https://mirrors.rpmfusion.org/free/fedora/"
                    "rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-rpmfusion-nonfree",
        "RPM Fusion Nonfree",
        "network-server-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y https://mirrors.rpmfusion.org/nonfree/fedora/"
                    "rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm"
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-openh264",
        "Fedora Cisco OpenH264",
        "video-x-generic-symbolic",
        (
            Step(
                shell=(
                    "dnf config-manager setopt fedora-cisco-openh264.enabled=1 || true; "
                    "dnf makecache -y --repo fedora-cisco-openh264 || true"
                ),
                root=True,
            ),
        ),
    )
)
_register(
    _item(
        "repo-flatpak",
        "Flatpak",
        "dash:flatpak",
        (_dnf("flatpak"),),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-flathub",
        "Flathub",
        "dash:flathub",
        (
            Step(
                cmd=(
                    "flatpak",
                    "remote-add",
                    "--if-not-exists",
                    "--system",
                    "flathub",
                    FLATHUB_URL,
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-flatpark",
        "FlatPark",
        "file:flatpark",
        (
            Step(
                cmd=(
                    "flatpak",
                    "remote-add",
                    "--if-not-exists",
                    "--system",
                    "flatpark",
                    FLATPARK_URL,
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-terra",
        "Terra",
        "file:terra",
        (
            Step(
                shell=(
                    "dnf install -y --nogpgcheck "
                    "--repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' "
                    "terra-release terra-gpg-keys"
                ),
                root=True,
            ),
        ),
        badge_key="badge.optional",
    )
)
_register(
    _item(
        "repo-negativo17",
        "negativo17 Multimedia",
        "video-x-generic-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y dnf-plugins-core && "
                    "dnf config-manager addrepo --from-repofile="
                    "https://negativo17.org/repos/fedora-multimedia.repo"
                ),
                root=True,
            ),
        ),
        badge_key="badge.codecs",
    )
)
_register(
    _item(
        "repo-refresh",
        "Actualiser les dépôts",
        "view-refresh-symbolic",
        (
            Step(shell="dnf makecache --refresh -y", root=True, label="dnf makecache"),
            Step(
                shell="flatpak update --appstream -y --system || true",
                root=True,
                label="flatpak appstream",
            ),
        ),
        title_key="item.repo-refresh.title",
    )
)

# ------------------------------------------------------------------ Bazaar

_register(
    _flatpak_item(
        "bazaar",
        "Bazaar",
        "io.github.kolunmi.Bazaar",
        badge_key="badge.recommended",
    )
)

# ------------------------------------------------------------------ navigateurs

_register(_flatpak_item("browser-opera", "Opera", "com.opera.Opera", badge_key="badge.recommended"))
_register(_flatpak_item("browser-operagx", "Opera GX", "com.opera.opera-gx"))
_register(
    _flatpak_item("browser-firefox", "Firefox", "org.mozilla.firefox", badge_key="badge.recommended")
)
_register(_flatpak_item("browser-librewolf", "LibreWolf", "io.gitlab.librewolf-community"))
_register(_flatpak_item("browser-brave", "Brave", "com.brave.Browser", badge_key="badge.recommended"))
_register(_flatpak_item("browser-chrome", "Google Chrome", "com.google.Chrome"))
_register(_flatpak_item("browser-chromium", "Chromium", "org.chromium.Chromium"))
_register(_flatpak_item("browser-vivaldi", "Vivaldi", "com.vivaldi.Vivaldi"))

# ------------------------------------------------------------------ bureautique

_register(
    _flatpak_item(
        "office-libreoffice",
        "LibreOffice",
        "org.libreoffice.LibreOffice",
    )
)
_register(
    _item(
        "office-onlyoffice",
        "ONLYOFFICE",
        "flathub:org.onlyoffice.desktopeditors",
        (_flatpak("org.onlyoffice.desktopeditors"),),
        flathub="org.onlyoffice.desktopeditors",
    )
)
_register(
    _item(
        "office-openoffice",
        "Apache OpenOffice",
        "dash:apache-openoffice",
        (Step(shell=OPENOFFICE_SCRIPT, root=True),),
    )
)
_register(
    _flatpak_item(
        "office-notepadqq",
        "Notepadqq",
        "com.notepadqq.Notepadqq",
    )
)
_register(
    _flatpak_item(
        "office-notepadnext",
        "Notepad Next",
        "com.github.dail8859.NotepadNext",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "office-obsidian",
        "Obsidian",
        "md.obsidian.Obsidian",
        badge_key="badge.recommended",
    )
)

# ------------------------------------------------------------------ multimédia

_register(
    _flatpak_item(
        "media-mpv",
        "mpv",
        "io.mpv.Mpv",
        badge_key="badge.recommended",
    )
)
_register(_flatpak_item("media-vlc", "VLC", "org.videolan.VLC"))
_register(
    _flatpak_item(
        "media-cine",
        "Cine",
        "io.github.diegopvlk.Cine",
    )
)
_register(_flatpak_item("media-kodi", "Kodi", "tv.kodi.Kodi"))
_register(_flatpak_item("media-spotify", "Spotify", "com.spotify.Client"))
_register(
    _item(
        "media-codecs",
        "Codecs multimédias",
        "audio-x-generic-symbolic",
        (Step(shell=CODECS_SCRIPT, root=True),),
        title_key="item.media-codecs.title",
        badge_key="badge.recommended",
        extra_badge_key="badge.needs_rpmfusion",
    )
)

# ------------------------------------------------------------------ jeux

# Steam : la version RPM (RPM Fusion) est recommandée ; la version Flatpak
# reste proposée en choix.
_register(
    _item(
        "game-steam-rpm",
        "Steam (RPM)",
        "flathub:com.valvesoftware.Steam",
        (Step(cmd=("dnf", "install", "-y", "steam"), root=True),),
        badge_key="badge.recommended",
    )
)
_register(_flatpak_item("game-steam-flatpak", "Steam (Flatpak)", "com.valvesoftware.Steam"))
_register(_flatpak_item("game-lutris", "Lutris (Flatpak)", "net.lutris.Lutris"))
_register(
    _appimage_item(
        "game-lutris-appimage",
        "Lutris (AppImage)",
        "lutris/lutris",
        "lutris-appimage",
        "net.lutris.Lutris",
    )
)
_register(_flatpak_item("game-heroic", "Heroic (Flatpak)", "com.heroicgameslauncher.hgl"))
_register(
    _appimage_item(
        "game-heroic-appimage",
        "Heroic (AppImage)",
        "Heroic-Games-Launcher/HeroicGamesLauncher",
        "heroic-appimage",
        "com.heroicgameslauncher.hgl",
    )
)
# Universe : dépôt COPR Fedora (voir https://github.com/ilyasturki/universe).
_register(
    _item(
        "game-universe",
        "Universe",
        "file:universe",
        (
            Step(
                shell=(
                    "dnf copr enable -y ilyasturki/universe && "
                    "dnf install -y universe universe-desktop gamescope"
                ),
                root=True,
            ),
        ),
    )
)
_register(_flatpak_item("game-bottles", "Bottles", "com.usebottles.bottles"))
_register(_flatpak_item("game-retroarch", "RetroArch", "org.libretro.RetroArch"))

# ------------------------------------------------------------------ proton

_register(
    _flatpak_item(
        "proton-protonup", "ProtonUp-Qt", "net.davidotek.pupgui2", badge_key="badge.recommended"
    )
)
_register(_flatpak_item("proton-protonplus", "ProtonPlus", "com.vysp3r.ProtonPlus"))

# ------------------------------------------------------------------ développement

_register(
    _flatpak_item(
        "dev-vscodium",
        "VSCodium",
        "com.vscodium.codium",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "dev-vscode",
        "Visual Studio Code",
        "com.visualstudio.code",
    )
)
_register(
    _flatpak_item(
        "dev-github-desktop",
        "GitHub Desktop",
        "io.github.shiftey.Desktop",
    )
)
_register(
    _item(
        "dev-git",
        "Git",
        "dash:git",
        (_dnf("git"),),
        badge_key="badge.recommended",
    )
)

# ------------------------------------------------------------------ outils du bureau

_register(
    _flatpak_item(
        "util-flatseal",
        "Flatseal",
        "com.github.tchx84.Flatseal",
        desc_key="item.util-flatseal.desc",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "util-extension-manager",
        "Extension Manager",
        "com.mattjakeman.ExtensionManager",
        desc_key="item.util-extension-manager.desc",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "util-warehouse",
        "Warehouse",
        "io.github.flattool.Warehouse",
        desc_key="item.util-warehouse.desc",
    )
)
_register(
    _flatpak_item(
        "util-ignition",
        "Ignition",
        "io.github.flattool.Ignition",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "util-gearlever",
        "Gear Lever",
        "it.mijorus.gearlever",
        desc_key="item.util-gearlever.desc",
    )
)
_register(
    _flatpak_item(
        "util-missioncenter",
        "Mission Center",
        "io.missioncenter.MissionCenter",
        desc_key="item.util-missioncenter.desc",
    )
)


# ------------------------------------------------------------------ applications recommandées

_register(
    _item(
        "devrec-manager",
        "PS5 Fedora Manager",
        "file:ps5-manager",
        (Step(shell=MANAGER_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "devrec-gaming-center",
        "PS5 Fedora Gaming Center",
        "file:gaming-center",
        (Step(shell=GAMING_CENTER_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "devrec-system-manager",
        "PS5 Fedora System Manager",
        "file:system-manager",
        (Step(shell=SYSTEM_MANAGER_SCRIPT, root=True),),
    )
)


# ================================================================== composants système

# Docker CE : dépôt officiel Docker, moteur + Compose, utilisateur réel ajouté
# au groupe docker.
DOCKER_SCRIPT = r"""
set -e
dnf install -y dnf-plugins-core
dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
REAL_USER="$(getent passwd "${PKEXEC_UID:-0}" | cut -d: -f1)"
if [ -n "$REAL_USER" ] && [ "$REAL_USER" != "root" ]; then
    usermod -aG docker "$REAL_USER" || true
fi
"""

PORTAINER_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
docker volume create portainer_data >/dev/null
docker run -d --name portainer --restart=always -p 9443:9443 -p 8000:8000 \
    -v /var/run/docker.sock:/var/run/docker.sock -v portainer_data:/data \
    portainer/portainer-ce:lts >/dev/null
"""

NGINX_PROXY_MANAGER_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
install -d /opt/nginx-proxy-manager/data /opt/nginx-proxy-manager/letsencrypt
docker run -d --name nginx-proxy-manager --restart=always \
    -p 80:80 -p 81:81 -p 443:443 \
    -v /opt/nginx-proxy-manager/data:/data \
    -v /opt/nginx-proxy-manager/letsencrypt:/etc/letsencrypt \
    jc21/nginx-proxy-manager:latest >/dev/null
"""

RUNTIPI_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
curl -fsSL https://setup.runtipi.io | bash
"""

FORGEJO_SCRIPT = r"""
set -e
VER="$(curl -fsSL https://codeberg.org/api/v1/repos/forgejo/forgejo/releases/latest | grep -oE '"tag_name": *"[^"]+"' | head -n 1 | cut -d'"' -f4)"
VER="${VER#v}"
[ -n "$VER" ] || { echo "Version Forgejo introuvable"; exit 1; }
ARCH="$(uname -m)"
case "$ARCH" in
    x86_64) A=amd64 ;;
    aarch64) A=arm64 ;;
    *) echo "Architecture non gérée : $ARCH"; exit 1 ;;
esac
id git >/dev/null 2>&1 || useradd --system --shell /bin/bash --home-dir /var/lib/forgejo --create-home git
install -d -m 0750 -o git -g git /etc/forgejo /var/lib/forgejo
curl -fsSL "https://codeberg.org/forgejo/forgejo/releases/download/v${VER}/forgejo-${VER}-linux-${A}" -o /usr/local/bin/forgejo
chmod 0755 /usr/local/bin/forgejo
if [ ! -f /etc/forgejo/app.ini ]; then
    cat > /etc/forgejo/app.ini <<'EOF'
APP_NAME = Forgejo
RUN_USER = git
RUN_MODE = prod
[server]
HTTP_PORT = 3000
DOMAIN = localhost
ROOT_URL = http://localhost:3000/
[database]
DB_TYPE = sqlite3
PATH = /var/lib/forgejo/forgejo.db
EOF
    chown git:git /etc/forgejo/app.ini
fi
cat > /etc/systemd/system/forgejo.service <<'EOF'
[Unit]
Description=Forgejo (Git auto-hébergé)
After=network.target

[Service]
User=git
Group=git
WorkingDirectory=/var/lib/forgejo
Environment=USER=git HOME=/var/lib/forgejo FORGEJO_WORK_DIR=/var/lib/forgejo GITEA_WORK_DIR=/var/lib/forgejo
ExecStart=/usr/local/bin/forgejo web --config /etc/forgejo/app.ini
Restart=always

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now forgejo.service
"""

# ------------------------------------------------------------------ serveur web

# Fichiers de site générés par le micro-assistant de la page Serveur web :
# domaine, email, racine et cible du reverse proxy (bloc optionnel) sont
# validés par ``web_config`` puis insérés ici.
APACHE_SITE_TEMPLATE = """<VirtualHost *:80>
    ServerName __DOMAIN__
    ServerAlias www.__DOMAIN__
    ServerAdmin __EMAIL__
    DocumentRoot "__ROOT__"

    DirectoryIndex index.php index.html
    <Directory "__ROOT__">
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>

    <FilesMatch \\.php$>
        SetHandler "proxy:unix:/run/php-fpm/www.sock|fcgi://localhost"
    </FilesMatch>
__PROXY_BLOCK__
    ErrorLog /var/log/httpd/__DOMAIN__-error.log
    CustomLog /var/log/httpd/__DOMAIN__-access.log combined
</VirtualHost>
"""

APACHE_PROXY_TEMPLATE = """    ProxyPass "/app/" "__PROXY__/"
    ProxyPassReverse "/app/" "__PROXY__/"
    <Location "/app/">
        Require all granted
    </Location>
"""

NGINX_SITE_TEMPLATE = """server {
    listen 80;
    server_name __DOMAIN__ www.__DOMAIN__;

    root __ROOT__;
    index index.php index.html;
    server_tokens off;

    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \\.php$ {
        try_files $uri =404;
        fastcgi_pass unix:/run/php-fpm/www.sock;
        fastcgi_index index.php;
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
    }
__PROXY_BLOCK__
}
"""

NGINX_PROXY_TEMPLATE = """    location /app/ {
        proxy_pass __PROXY__/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
"""

APACHE_WEB_TEMPLATE = r"""
set -e
dnf install -y httpd mod_ssl php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "__ROOT__"
cat > "__ROOT__/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>__DOMAIN__ — Apache</p></body>
</html>
EOF
cat > "__ROOT__/info.php" <<'EOF'
<?php phpinfo();
EOF
cat > /etc/httpd/conf.d/ps5-site.conf <<'EOF'
__SITE_CONF__
EOF
systemctl enable --now php-fpm
httpd -t
systemctl enable --now httpd
systemctl restart php-fpm httpd
chcon -R -t httpd_sys_content_t "__ROOT__" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "Apache configuré : http://__DOMAIN__/ (racine __ROOT__)"
"""

NGINX_WEB_TEMPLATE = r"""
set -e
dnf install -y nginx php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "__ROOT__"
cat > "__ROOT__/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>__DOMAIN__ — Nginx</p></body>
</html>
EOF
cat > "__ROOT__/info.php" <<'EOF'
<?php phpinfo();
EOF
if [ -f /etc/php-fpm.d/www.conf ]; then
    sed -i 's/^user = .*/user = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^group = .*/group = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.owner = .*/listen.owner = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.group = .*/listen.group = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.acl_users = .*/listen.acl_users = apache,nginx/' /etc/php-fpm.d/www.conf
fi
cat > /etc/nginx/conf.d/ps5-site.conf <<'EOF'
__SITE_CONF__
EOF
rm -f /etc/nginx/conf.d/default.conf
nginx -t
systemctl enable --now php-fpm nginx
systemctl restart php-fpm nginx
chcon -R -t httpd_sys_content_t "__ROOT__" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "Nginx configuré : http://__DOMAIN__/ (racine __ROOT__)"
"""

LAMP_TEMPLATE = r"""
set -e
dnf install -y httpd mod_ssl mariadb-server mariadb php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "__ROOT__"
cat > "__ROOT__/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>__DOMAIN__ — LAMP (Apache, MariaDB, PHP)</p></body>
</html>
EOF
cat > "__ROOT__/info.php" <<'EOF'
<?php phpinfo();
EOF
cat > /etc/httpd/conf.d/ps5-site.conf <<'EOF'
__SITE_CONF__
EOF
systemctl enable --now php-fpm mariadb
httpd -t
systemctl enable --now httpd
systemctl restart php-fpm httpd
chcon -R -t httpd_sys_content_t "__ROOT__" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "LAMP configuré : http://__DOMAIN__/ (racine __ROOT__)"
"""

WEB_DEFAULTS = {
    "domain": "ps5.local",
    "admin": "admin@ps5.local",
    "root": "/var/www/ps5-site",
    "proxy": "",
}
_SAFE_DOMAIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9.-]{0,251}[A-Za-z0-9])?$")
_SAFE_EMAIL = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+$")
_SAFE_ROOT = re.compile(r"^/[A-Za-z0-9._/-]*$")
_SAFE_PROXY = re.compile(r"^https?://[A-Za-z0-9._:-]+$")


def web_config(raw: dict | None = None) -> dict[str, str]:
    """Valeurs validées du micro-assistant Serveur web (repli sur les défauts)."""
    raw = raw if isinstance(raw, dict) else {}
    values = dict(WEB_DEFAULTS)
    domain = str(raw.get("domain") or "").strip().lower()
    if _SAFE_DOMAIN.match(domain):
        values["domain"] = domain
    admin = str(raw.get("admin") or "").strip()
    if _SAFE_EMAIL.match(admin):
        values["admin"] = admin
    root = str(raw.get("root") or "").strip().rstrip("/")
    if _SAFE_ROOT.match(root) and root not in ("", "/") and ".." not in root.split("/"):
        values["root"] = root
    proxy = str(raw.get("proxy") or "").strip().rstrip("/")
    if _SAFE_PROXY.match(proxy):
        values["proxy"] = proxy
    return values


def _site_config(server: str, values: dict[str, str]) -> str:
    proxy = values["proxy"]
    if server == "nginx":
        block = NGINX_PROXY_TEMPLATE.replace("__PROXY__", proxy) if proxy else ""
        return (
            NGINX_SITE_TEMPLATE.replace("__PROXY_BLOCK__", block)
            .replace("__DOMAIN__", values["domain"])
            .replace("__ROOT__", values["root"])
        )
    block = APACHE_PROXY_TEMPLATE.replace("__PROXY__", proxy) if proxy else ""
    return (
        APACHE_SITE_TEMPLATE.replace("__PROXY_BLOCK__", block)
        .replace("__DOMAIN__", values["domain"])
        .replace("__EMAIL__", values["admin"])
        .replace("__ROOT__", values["root"])
    )


def render_web_script(template: str, server: str, values: dict | None = None) -> str:
    """Remplace les placeholders d'un script Apache/Nginx par les valeurs validées."""
    v = web_config(values)
    site = _site_config(server, v)
    return (
        template.replace("__SITE_CONF__", site)
        .replace("__DOMAIN__", v["domain"])
        .replace("__EMAIL__", v["admin"])
        .replace("__ROOT__", v["root"])
    )


WEB_ITEM_TEMPLATES: dict[str, tuple[str, str]] = {
    "sys-apache": ("apache", APACHE_WEB_TEMPLATE),
    "sys-nginx": ("nginx", NGINX_WEB_TEMPLATE),
    "sys-lamp": ("apache", LAMP_TEMPLATE),
}


def configured_item(item_id: str, values: dict | None = None) -> Item:
    """Élément avec le script de configuration web du micro-assistant."""
    item = ITEMS[item_id]
    spec = WEB_ITEM_TEMPLATES.get(item_id)
    if spec is None:
        return item
    server, template = spec
    script = render_web_script(template, server, values)
    return replace(item, steps=(Step(shell=script, root=True),))


MARIADB_SCRIPT = r"""
set -e
dnf install -y mariadb-server mariadb
systemctl enable --now mariadb
"""
MYSQL_SCRIPT = r"""
set -e
dnf install -y community-mysql-server community-mysql
systemctl enable --now mysqld
"""
PHP_SCRIPT = "dnf install -y php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl"
PHP_FPM_SCRIPT = r"""
set -e
dnf install -y php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
systemctl enable --now php-fpm
"""
PHPMYADMIN_SCRIPT = r"""
set -e
dnf install -y phpmyadmin php-mysqlnd php-mbstring php-json
if systemctl is-active --quiet httpd; then systemctl restart httpd; fi
if systemctl is-active --quiet nginx; then systemctl restart nginx; fi
"""
WEBMIN_SCRIPT = r"""
set -e
cat > /etc/yum.repos.d/webmin.repo <<'EOF'
[Webmin]
name=Webmin Distribution Neutral
baseurl=https://download.webmin.com/download/yum
enabled=1
gpgcheck=1
gpgkey=https://download.webmin.com/download/yum/RPM-GPG-KEY-webmin
EOF
dnf install -y webmin
systemctl enable --now webmin
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-port=10000/tcp >/dev/null
    firewall-cmd --reload >/dev/null
fi
"""

CADDY_SCRIPT = "dnf install -y caddy && systemctl enable --now caddy"
COCKPIT_SCRIPT = r"""
set -e
dnf install -y cockpit cockpit-podman cockpit-storaged cockpit-networkmanager
systemctl enable --now cockpit.socket
systemctl enable --now podman.socket 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=cockpit >/dev/null
    firewall-cmd --reload >/dev/null
fi
"""

# --- Docker
_register(_item("sys-docker", "Docker CE", "dash:docker", (Step(shell=DOCKER_SCRIPT, root=True),)))
_register(
    _item(
        "sys-portainer",
        "Portainer",
        "dash:portainer",
        (Step(shell=PORTAINER_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)
_register(
    _item(
        "sys-runtipi",
        "Runtipi",
        "dash:tipi",
        (Step(shell=RUNTIPI_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)

# --- Podman (tout Podman sur la page Podman)
_register(_item("sys-podman", "Podman", "dash:podman", (_dnf("podman", "podman-compose"),)))
_register(_flatpak_item("sys-podman-desktop", "Podman Desktop", "io.podman_desktop.PodmanDesktop"))
_register(_flatpak_item("sys-pods", "Pods", "com.github.marhkb.Pods"))

# --- Serveur web (configuration complète Apache / Nginx via le micro-assistant)
_register(
    _item(
        "sys-apache",
        "Apache (configuration complète)",
        "dash:apache",
        (Step(shell=render_web_script(APACHE_WEB_TEMPLATE, "apache"), root=True),),
    )
)
_register(
    _item(
        "sys-nginx",
        "Nginx (configuration complète)",
        "dash:nginx",
        (Step(shell=render_web_script(NGINX_WEB_TEMPLATE, "nginx"), root=True),),
    )
)
_register(
    _item(
        "sys-lamp",
        "LAMP (Apache, MariaDB, PHP)",
        "dash:apache",
        (Step(shell=render_web_script(LAMP_TEMPLATE, "apache"), root=True),),
    )
)
_register(_item("sys-mariadb", "MariaDB", "dash:mariadb", (Step(shell=MARIADB_SCRIPT, root=True),)))
_register(_item("sys-mysql", "MySQL", "dash:mysql", (Step(shell=MYSQL_SCRIPT, root=True),)))
_register(_item("sys-php", "PHP et extensions", "dash:php", (Step(shell=PHP_FPM_SCRIPT, root=True),)))
_register(
    _item(
        "sys-phpmyadmin",
        "phpMyAdmin",
        "dash:phpmyadmin",
        (Step(shell=PHPMYADMIN_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "sys-npm",
        "Nginx Proxy Manager (reverse proxy)",
        "dash:nginx-proxy-manager",
        (Step(shell=NGINX_PROXY_MANAGER_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)
_register(_item("sys-caddy", "Caddy", "dash:caddy", (Step(shell=CADDY_SCRIPT, root=True),)))
_register(_item("sys-cockpit", "Cockpit", "dash:cockpit", (Step(shell=COCKPIT_SCRIPT, root=True),)))
_register(_item("sys-webmin", "Webmin", "dash:webmin", (Step(shell=WEBMIN_SCRIPT, root=True),)))
_register(_item("sys-forgejo", "Forgejo", "dash:forgejo", (Step(shell=FORGEJO_SCRIPT, root=True),)))

# --- Langages et outils (après les conteneurs et le serveur web)
_register(
    _item(
        "sys-buildtools",
        "Outils de compilation",
        "applications-engineering-symbolic",
        (_dnf("gcc", "gcc-c++", "make", "cmake", "git"),),
    )
)
_register(
    _item(
        "sys-python",
        "Python 3 et pip",
        "dash:python",
        (_dnf("python3", "python3-pip", "python3-virtualenv"),),
    )
)
_register(_item("sys-node", "Node.js et npm", "dash:nodejs", (_dnf("nodejs", "npm"),)))
_register(
    _item(
        "sys-pnpm",
        "pnpm",
        "file:pnpm",
        (Step(shell="set -e\ndnf install -y nodejs npm\nnpm install -g pnpm", root=True),),
    )
)
_register(
    _item(
        "sys-bun",
        "Bun",
        "file:bun",
        (Step(shell="set -e\ndnf install -y nodejs npm\nnpm install -g bun", root=True),),
    )
)
_register(_item("sys-java", "OpenJDK 21", "dash:java", (_dnf("java-21-openjdk"),)))
_register(_item("sys-go", "Go", "dash:go", (_dnf("golang"),)))
_register(_item("sys-rust", "Rust et Cargo", "dash:rust", (_dnf("rust", "cargo"),)))
_register(_item("sys-ruby", "Ruby", "dash:ruby", (_dnf("ruby", "ruby-devel"),)))


# ------------------------------------------------------------------ applications Flatpak


def _register_flatpaks(entries: list[tuple[str, str, str, str]]) -> None:
    """Enregistre une liste (id, titre, app-id Flathub, badge) d'applications."""
    for item_id, title, app_id, badge in entries:
        _register(_flatpak_item(item_id, title, app_id, badge_key=badge))


_register_flatpaks(
    [
        # Email
        ("mail-thunderbird", "Thunderbird", "org.mozilla.Thunderbird", "badge.recommended"),
        ("mail-betterbird", "Betterbird", "eu.betterbird.Betterbird", "badge.optional"),
        ("mail-evolution", "Evolution", "org.gnome.Evolution", ""),
        ("mail-geary", "Geary", "org.gnome.Geary", ""),
        ("mail-stamp", "Stamp", "org.tabos.stamp", ""),
        ("mail-mailspring", "Mailspring", "com.getmailspring.Mailspring", ""),
        ("mail-protonmail", "Proton Mail", "me.proton.Mail", ""),
        ("mail-protonbridge", "Proton Mail Bridge", "ch.protonmail.protonmail-bridge", ""),
        # Messagerie
        ("msg-signal", "Signal", "org.signal.Signal", ""),
        ("msg-telegram", "Telegram", "org.telegram.desktop", ""),
        ("msg-element", "Element", "im.riot.Riot", ""),
        ("msg-discord", "Discord", "com.discordapp.Discord", "badge.recommended"),
        ("msg-fractal", "Fractal", "org.gnome.Fractal", ""),
        ("msg-dino", "Dino", "im.dino.Dino", ""),
        ("msg-halloy", "Halloy", "org.squidowl.halloy", "badge.recommended"),
        ("msg-keet", "Keet", "io.keet.Keet", "badge.recommended"),
        ("msg-zoom", "Zoom", "us.zoom.Zoom", ""),
        ("msg-slack", "Slack", "com.slack.Slack", ""),
        ("msg-protonmeet", "Proton Meet", "me.proton.Meet", ""),
        # Mots de passe
        ("pw-keepassxc", "KeePassXC", "org.keepassxc.KeePassXC", "badge.recommended"),
        ("pw-bitwarden", "Bitwarden", "com.bitwarden.desktop", "badge.recommended"),
        ("pw-protonpass", "Proton Pass", "me.proton.Pass", ""),
        ("pw-secrets", "Secrets", "org.gnome.World.Secrets", ""),
        ("pw-onepassword", "1Password", "com.onepassword.OnePassword", ""),
        ("pw-authenticator", "Authenticator", "com.belmoussaoui.Authenticator", ""),
        ("pw-keyguard", "Keyguard", "com.artemchep.keyguard", ""),
        ("pw-protonauthenticator", "Proton Authenticator", "me.proton.Authenticator", ""),
        # Réseau et VPN
        ("net-protonvpn-flatpak", "Proton VPN (Flatpak)", "com.protonvpn.www", ""),
        ("net-remmina", "Remmina", "org.remmina.Remmina", ""),
        ("net-rustdesk", "RustDesk", "com.rustdesk.RustDesk", "badge.recommended"),
        ("net-filezilla", "FileZilla", "org.filezillaproject.Filezilla", "badge.recommended"),
        ("net-termius", "Termius", "com.termius.Termius", "badge.recommended"),
        ("net-sshstudio", "SSH Studio", "io.github.BuddySirJava.SSH-Studio", ""),
        ("net-sshpilot", "SSH Pilot", "io.github.mfat.sshpilot", ""),
        ("net-wireshark", "Wireshark", "org.wireshark.Wireshark", ""),
        # Téléchargements
        ("dl-qbittorrent", "qBittorrent", "org.qbittorrent.qBittorrent", ""),
        ("dl-transmission", "Transmission", "com.transmissionbt.Transmission", ""),
        ("dl-motrix", "Motrix", "net.agalwood.Motrix", ""),
        ("dl-fdm", "Free Download Manager", "org.freedownloadmanager.Manager", ""),
        ("dl-jdownloader", "JDownloader", "org.jdownloader.JDownloader", "badge.recommended"),
        ("dl-ytdn", "ytDownloader", "io.github.aandrew_me.ytdn", "badge.recommended"),
        ("dl-abdownload", "AB Download Manager", "com.abdownloadmanager.abdownloadmanager", "badge.recommended"),
        ("dl-deluge", "Deluge", "org.deluge_torrent.deluge", "badge.recommended"),
        # Organisation
        ("org-joplin", "Joplin", "net.cozic.joplin_desktop", ""),
        ("org-logseq", "Logseq", "com.logseq.Logseq", ""),
        ("org-superproductivity", "Super Productivity", "com.super_productivity.SuperProductivity", ""),
        ("org-notes", "Notes", "org.gnome.Notes", ""),
        ("org-todo", "Endeavour", "org.gnome.Todo", ""),
        ("org-calendar", "Calendrier GNOME", "org.gnome.Calendar", ""),
        ("org-planify", "Planify", "io.github.alainm23.planify", ""),
        # Finances
        ("fin-gnucash", "GnuCash", "org.gnucash.GnuCash", ""),
        ("fin-kmymoney", "KMyMoney", "org.kde.kmymoney", ""),
        # Images
        ("img-gimp", "GIMP", "org.gimp.GIMP", ""),
        ("img-krita", "Krita", "org.kde.krita", ""),
        ("img-inkscape", "Inkscape", "org.inkscape.Inkscape", ""),
        ("img-darktable", "Darktable", "org.darktable.Darktable", ""),
        ("img-rawtherapee", "RawTherapee", "com.rawtherapee.RawTherapee", ""),
        ("img-digikam", "digiKam", "org.kde.digikam", ""),
        ("img-shotwell", "Shotwell", "org.gnome.Shotwell", ""),
        ("img-loupe", "Loupe", "org.gnome.Loupe", ""),
        ("img-flameshot", "Flameshot", "org.flameshot.Flameshot", ""),
        ("img-gradia", "Gradia", "be.alexandervanhee.gradia", "badge.recommended"),
        ("img-pinta", "Pinta", "com.github.PintaProject.Pinta", "badge.recommended"),
        ("img-upscayl", "Upscayl", "org.upscayl.Upscayl", ""),
        ("img-upscaler", "Upscaler", "io.gitlab.theevilskeleton.Upscaler", "badge.recommended"),
        # Audio
        ("aud-amberol", "Amberol", "io.bassi.Amberol", ""),
        ("aud-elisa", "Elisa", "org.kde.elisa", ""),
        ("aud-audacious", "Audacious", "org.atheme.audacious", ""),
        ("aud-strawberry", "Strawberry", "org.strawberrymusicplayer.strawberry", ""),
        ("aud-lollypop", "Lollypop", "org.gnome.Lollypop", ""),
        ("aud-easyeffects", "EasyEffects", "com.github.wwmm.easyeffects", "badge.recommended"),
        ("aud-audacity", "Audacity", "org.audacityteam.Audacity", ""),
        ("aud-ardour", "Ardour", "org.ardour.Ardour", ""),
        ("aud-lmms", "LMMS", "io.lmms.LMMS", ""),
        ("aud-rufin", "Rufin", "app.rufin.rufin", "badge.recommended"),
        ("aud-shortwave", "Shortwave", "de.haeckerfelix.Shortwave", ""),
        ("aud-tuner", "Tuner", "io.github.tuner_labs.tuner", ""),
        ("aud-podcasts", "Podcasts", "org.gnome.Podcasts", ""),
        # Vidéo
        ("vid-celluloid", "Celluloid", "io.github.celluloid_player.Celluloid", ""),
        ("vid-handbrake", "HandBrake", "fr.handbrake.ghb", ""),
        ("vid-kdenlive", "Kdenlive", "org.kde.kdenlive", ""),
        ("vid-shotcut", "Shotcut", "org.shotcut.Shotcut", ""),
        ("vid-losslesscut", "LosslessCut", "no.mifi.losslesscut", ""),
        ("vid-obs", "OBS Studio", "com.obsproject.Studio", ""),
        ("vid-kooha", "Kooha", "io.github.seadve.Kooha", "badge.recommended"),
        # Streaming et lecture
        ("str-jellyfin", "Jellyfin Media Player", "com.github.iwalton3.jellyfin-media-player", ""),
        ("str-plex", "Plex", "tv.plex.PlexDesktop", ""),
        ("str-stremio", "Stremio", "com.stremio.Stremio", ""),
        ("str-freetube", "FreeTube", "io.freetubeapp.FreeTube", ""),
        ("str-moonfin", "Moonfin", "io.moonfin.moonfin", ""),
        ("str-jellyfinserver", "Jellyfin Server", "org.jellyfin.JellyfinServer", ""),
        ("read-rssguardlite", "RSS Guard Lite", "io.github.martinrotter.rssguardlite", ""),
        ("read-chaski", "Chaski", "com.a_chacon.chaski", ""),
        ("read-calibre", "Calibre", "com.calibre_ebook.calibre", ""),
        ("read-foliate", "Foliate", "com.github.johnfactotum.Foliate", ""),
        ("read-okular", "Okular", "org.kde.okular", ""),
        # Outils jeux vidéo
        ("ge-goverlay", "Goverlay", "io.github.benjamimgois.goverlay", "badge.recommended"),
        ("ge-antimicrox", "AntiMicroX", "io.github.antimicrox.antimicrox", ""),
        ("ge-adwsteam", "AdwSteamGtk", "io.github.Foldex.AdwSteamGtk", ""),
        # IA
        ("ai-alpaca", "Alpaca", "com.jeffser.Alpaca", ""),
        ("ai-opencode", "OpenCode", "ai.opencode.opencode", ""),
        ("ai-jan", "Jan", "ai.jan.Jan", ""),
        # Virtualisation
        ("virt-boxes", "GNOME Boxes", "org.gnome.Boxes", ""),
        # Mobile
        ("mob-localsend", "LocalSend", "org.localsend.localsend_app", "badge.recommended"),
        # Outils du bureau
        ("util-appimagepool", "AppImage Pool", "io.github.prateekmedia.appimagepool", "badge.recommended"),
        ("util-appeditor", "AppEditor", "com.github.donadigo.appeditor", ""),
        ("util-ashyterm", "Ashy Terminal", "org.communitybig.ashyterm", "badge.recommended"),
        ("util-webapps", "Web Apps", "net.codelogistics.webapps", "badge.recommended"),
        ("util-mousam", "Mousam", "io.github.amit9838.mousam", ""),
        # Personnalisation GNOME
        ("gn-dconf", "dconf Editor", "ca.desrt.dconf-editor", ""),
        ("gn-wardrobe", "Wardrobe", "io.github.swordpuffin.wardrobe", "badge.recommended"),
        # Périphériques
        ("hw-cheese", "Cheese (webcam)", "org.gnome.Cheese", ""),
        ("hw-openrgb", "OpenRGB", "org.openrgb.OpenRGB", ""),
        # Sécurité
        ("sec-cryptomator", "Cryptomator", "org.cryptomator.Cryptomator", ""),
        ("sec-kleopatra", "Kleopatra (GnuPG)", "org.kde.kleopatra", ""),
        ("sec-tor", "Tor Browser", "org.torproject.torbrowser-launcher", ""),
        ("sec-onionshare", "OnionShare", "org.onionshare.OnionShare", ""),
        # Sauvegarde
        ("bak-pika", "Pika Backup", "org.gnome.World.PikaBackup", ""),
        ("bak-vorta", "Vorta", "com.borgbase.Vorta", ""),
        ("bak-syncthing", "Syncthing", "me.kozec.syncthingtk", ""),
        ("bak-nextcloud", "Nextcloud Desktop", "com.nextcloud.desktopclient.nextcloud", ""),
        ("bak-dejadup", "Déjà Dup", "org.gnome.DejaDup", ""),
        # Entretien
        ("mnt-bleachbit", "BleachBit", "org.bleachbit.BleachBit", ""),
    ]
)

# Réseau
PROTONVPN_SCRIPT = r"""
set -e
dnf install -y "https://repo.protonvpn.com/fedora-$(rpm -E %fedora)-stable/protonvpn-stable-release/protonvpn-stable-release-1.0.3-1.noarch.rpm"
dnf install -y proton-vpn-gnome-desktop
"""
MULLVAD_SCRIPT = r"""
set -e
curl -fsSL https://repository.mullvad.net/rpm/mullvad.repo -o /etc/yum.repos.d/mullvad.repo
dnf install -y mullvad-vpn
"""
TAILSCALE_SCRIPT = "curl -fsSL https://tailscale.com/install.sh | sh"
ZEROTIER_SCRIPT = "curl -fsSL https://install.zerotier.com | bash"

_register(_item("net-protonvpn", "Proton VPN", "dash:proton-vpn", (Step(shell=PROTONVPN_SCRIPT, root=True),)))
_register(_item("net-mullvad", "Mullvad VPN", "dash:mullvad-vpn", (Step(shell=MULLVAD_SCRIPT, root=True),)))
_register(_item("net-wireguard", "WireGuard", "dash:wireguard", (_dnf("wireguard-tools"),)))
_register(_item("net-tailscale", "Tailscale", "dash:tailscale", (Step(shell=TAILSCALE_SCRIPT, root=True),)))
_register(_item("net-zerotier", "ZeroTier", "dash:zerotier", (Step(shell=ZEROTIER_SCRIPT, root=True),)))
_register(_item("net-nmap", "Nmap", "file:nmap", (_dnf("nmap"),)))

# Téléchargements
_register(_item("dl-aria2", "aria2", "folder-download-symbolic", (_dnf("aria2"),)))

# Jeux vidéo (outils)
_register(
    _item(
        "ge-mangohud",
        "MangoHud",
        "applications-games-symbolic",
        (_dnf("mangohud"),),
        badge_key="badge.recommended",
    )
)
_register(_item("ge-gamemode", "GameMode", "applications-games-symbolic", (_dnf("gamemode"),)))
_register(
    _item(
        "ge-gamescope",
        "gamescope",
        "applications-games-symbolic",
        (_dnf("gamescope"),),
        badge_key="badge.recommended",
    )
)
_register(_item("ge-vkbasalt", "vkBasalt", "applications-games-symbolic", (_dnf("vkBasalt"),)))

# IA
OLLAMA_SCRIPT = "curl -fsSL https://ollama.com/install.sh | sh"
OPENWEBUI_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
docker run -d --name open-webui --restart=always -p 3000:8080 \
    -v open-webui:/app/backend/data ghcr.io/open-webui/open-webui:main >/dev/null
"""
FREEBUFF_SCRIPT = r"""
set -e
dnf install -y nodejs npm
npm install -g freebuff
"""
_register(_flatpark_item("ai-claude", "Claude Desktop", "com.anthropic.ClaudeDesktop"))
_register(_item("ai-freebuff", "Freebuff", "file:freebuff", (Step(shell=FREEBUFF_SCRIPT, root=True),)))
_register(
    _item(
        "ai-ollama",
        "Ollama",
        "dash:ollama",
        (Step(shell=OLLAMA_SCRIPT, root=True),),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "ai-openwebui",
        "Open WebUI",
        "dash:open-webui",
        (Step(shell=OPENWEBUI_SCRIPT, root=True),),
        badge_key="badge.recommended",
    )
)
# Open WebUI avec Podman : installation du guide PS5 Fedora (réseau hôte pour
# joindre Ollama sur 127.0.0.1:11434, volume open-webui, redémarrage auto).
OPENWEBUI_PODMAN_SCRIPT = r"""
set -e
command -v podman >/dev/null 2>&1 || dnf install -y podman
podman pull ghcr.io/open-webui/open-webui:main
podman rm -f open-webui >/dev/null 2>&1 || true
podman run -d --name open-webui --network=host \
    -v open-webui:/app/backend/data --restart always \
    ghcr.io/open-webui/open-webui:main >/dev/null
systemctl enable podman-restart.service 2>/dev/null || true
"""
_register(
    _item(
        "ai-openwebui-podman",
        "Open WebUI (Podman)",
        "dash:open-webui",
        (Step(shell=OPENWEBUI_PODMAN_SCRIPT, root=True),),
        badge_key="badge.recommended",
        ports=(8080,),
    )
)

# Streaming et lecture
_register(_item("str-streamlink", "Streamlink", "file:streamlink", (_dnf("streamlink"),)))

# Virtualisation
_register(_item("virt-virtmanager", "virt-manager", "file:virt-manager", (_dnf("virt-manager"),)))
_register(_item("virt-virtualbox", "VirtualBox", "dash:virtualbox", (_dnf("VirtualBox"),)))
_register(_item("virt-distrobox", "Distrobox", "file:distrobox", (_dnf("distrobox"),)))
_register(_item("virt-toolbox", "Toolbox", "system-run-symbolic", (_dnf("toolbox"),)))

# Mobile
WAYDROID_SCRIPT = r"""
set -e
dnf copr enable -y aleasto/waydroid
dnf install -y waydroid
systemctl enable --now waydroid-container.service
"""
_register(
    _item(
        "mob-kdeconnect",
        "KDE Connect",
        "file:kdeconnect",
        (_dnf("kde-connect"),),
        badge_key="badge.recommended",
    )
)
_register(_item("mob-scrcpy", "scrcpy", "dash:scrcpy", (_dnf("scrcpy"),)))
_register(
    _item(
        "mob-androidtools",
        "Outils Android (adb/fastboot)",
        "dash:android",
        (_dnf("android-tools"),),
        badge_key="badge.recommended",
    )
)
_register(_item("mob-waydroid", "Waydroid", "file:waydroid", (Step(shell=WAYDROID_SCRIPT, root=True),), badge_key="badge.optional"))

# ------------------------------------------------------------------ personnalisation GNOME

_register(_item("gn-tweaks", "GNOME Tweaks", "file:tweaks", (_dnf("gnome-tweaks"),)))
_register(_item("gn-onboard", "Onboard (clavier virtuel)", "file:onboard", (_dnf("onboard"),)))
_register(
    _item(
        "gn-adwgtk3",
        "adw-gtk3 (thème)",
        "preferences-desktop-theme-symbolic",
        (_dnf("adw-gtk3-theme"),),
    )
)
_register(
    _item(
        "gn-papirus",
        "Papirus (icônes)",
        "preferences-desktop-theme-symbolic",
        (_dnf("papirus-icon-theme"),),
    )
)
_register(
    _item(
        "gn-bibata",
        "Bibata (curseurs)",
        "preferences-desktop-theme-symbolic",
        (_dnf("bibata-cursor-theme"),),
    )
)
_register(
    _item(
        "gn-fonts",
        "Polices de programmation",
        "preferences-desktop-font-symbolic",
        (_dnf("jetbrains-mono-fonts", "fira-code-fonts", "rsms-inter-fonts"),),
    )
)

# Extension GNOME Shell : téléchargement de la version compatible avec le shell
# depuis extensions.gnome.org, installation système et activation via dconf.
GNOME_EXTENSION_SCRIPT = r"""
set -e
UUID="__UUID__"
command -v unzip >/dev/null 2>&1 || dnf install -y unzip >/dev/null 2>&1 || true
command -v dconf >/dev/null 2>&1 || dnf install -y dconf >/dev/null 2>&1 || true
mkdir -p /usr/share/gnome-shell/extensions
TARGET="/usr/share/gnome-shell/extensions/$UUID"
if [ ! -f "$TARGET/metadata.json" ]; then
    SHELL_MAJOR="$(gnome-shell --version 2>/dev/null | sed -n 's/.*GNOME Shell \([0-9][0-9]*\).*/\1/p' || true)"
    if [ -z "$SHELL_MAJOR" ]; then
        SHELL_MAJOR="$(rpm -q --qf '%{VERSION}\n' gnome-shell 2>/dev/null | cut -d. -f1 || true)"
    fi
    [ -n "$SHELL_MAJOR" ] || { echo "Version de GNOME Shell introuvable"; exit 1; }
    INFO="$(curl -fsSL -A 'Mozilla/5.0' "https://extensions.gnome.org/extension-info/?uuid=$UUID&shell_version=$SHELL_MAJOR" || true)"
    DL="$(printf '%s' "$INFO" | python3 -c 'import sys,json; d=json.load(sys.stdin); major=sys.argv[1]; print((d.get("download_url") or "") if major in d.get("shell_version_map", {}) else "")' "$SHELL_MAJOR" 2>/dev/null || true)"
    [ -n "$DL" ] || { echo "Extension $UUID non compatible avec GNOME $SHELL_MAJOR"; exit 1; }
    TMP="$(mktemp -d)"
    trap 'rm -rf "$TMP"' EXIT
    curl -fsSL -A 'Mozilla/5.0' -o "$TMP/ext.zip" "https://extensions.gnome.org$DL"
    unzip -q "$TMP/ext.zip" -d "$TMP/ext"
    rm -rf "$TARGET"
    mkdir -p "$TARGET"
    cp -a "$TMP/ext/." "$TARGET/"
    chown -R root:root "$TARGET"
    chmod -R u+rwX,go+rX,go-w "$TARGET"
    if [ -d "$TARGET/schemas" ]; then
        glib-compile-schemas "$TARGET/schemas" || true
    fi
fi
SYSTEM_CONF="/etc/dconf/db/local.d/00-ps5-extensions"
install -d /etc/dconf/db/local.d /etc/dconf/profile
python3 - "$SYSTEM_CONF" "$UUID" <<'PY'
import ast
import os
import re
import sys

path, uuid = sys.argv[1], sys.argv[2]
old = ""
if os.path.exists(path):
    with open(path, encoding="utf-8") as handle:
        old = handle.read()
match = re.search(r"enabled-extensions=(.*)", old) if old else None
raw = (match.group(1) if match else "").strip()
try:
    current = ast.literal_eval(raw) if raw else []
    if not isinstance(current, list):
        current = []
except Exception:
    current = []
if uuid not in current:
    current.append(uuid)
value = "[" + ", ".join("'" + str(x).replace("'", "\\'") + "'" for x in current) + "]"
if match:
    old = old[:match.start()] + "enabled-extensions=" + value + old[match.end():]
else:
    old = (old.rstrip("\n") + "\n" if old else "") + "[org/gnome/shell]\nenabled-extensions=" + value + "\n"
with open(path, "w", encoding="utf-8") as handle:
    handle.write(old)
PY
if [ ! -f /etc/dconf/profile/user ]; then
    printf 'user-db:user\nsystem-db:local\n' > /etc/dconf/profile/user
elif ! grep -qx 'system-db:local' /etc/dconf/profile/user; then
    printf '\nsystem-db:local\n' >> /etc/dconf/profile/user
fi
dconf update || true
echo "Extension $UUID installée et activée."
"""


def _extension_item(
    item_id: str, title: str, uuid: str, *, active_default: bool = False, rpm: str = ""
) -> Item:
    steps: list[Step] = []
    if rpm:
        steps.append(_dnf(rpm))
    steps.append(Step(shell=GNOME_EXTENSION_SCRIPT.replace("__UUID__", uuid), root=True))
    icon = f"file:{item_id}" if item_id in _EXTENSION_ICONS else "preferences-system-symbolic"
    return _item(
        item_id,
        title,
        icon,
        tuple(steps),
        badge_key="badge.active_default" if active_default else "",
    )


# Extensions GNOME Shell avec icône locale dans app/icons (récupérée depuis
# extensions.gnome.org) ; les autres gardent l'icône système.
_EXTENSION_ICONS = {
    "gx-arcmenu",
    "gx-blur",
    "gx-clipboard",
    "gx-dock",
    "gx-dhruva",
    "gx-gsconnect",
    "gx-eepreset",
    "gx-perfection",
    "gx-tiling",
    "gx-vitals",
}

for _ext_id, _ext_title, _ext_uuid, _ext_active, _ext_rpm in (
    ("gx-arcmenu", "ArcMenu", "arcmenu@arcmenu.com", False, ""),
    ("gx-btmon", "Bluetooth Battery Monitor", "bluetooth-battery-monitor@v8v88v8v88.com", True, ""),
    ("gx-blur", "Blur my Shell", "blur-my-shell@aunetx", False, ""),
    ("gx-clipboard", "Clipboard Indicator", "clipboard-indicator@tudmotu.com", True, ""),
    ("gx-dock", "Dash to Dock", "dash-to-dock@micxgx.gmail.com", True, ""),
    ("gx-dhruva", "Dhruva", "dhruva@narkagni", False, ""),
    ("gx-eepreset", "EasyEffects Preset Selector", "eepresetselector@ulville.github.io", False, ""),
    ("gx-perfection", "Just Perfection", "just-perfection-desktop@just-perfection", True, ""),
    ("gx-tiling", "Tiling Shell", "tilingshell@ferrarodomenico.com", True, ""),
    ("gx-vitals", "Vitals", "Vitals@CoreCoding.com", True, ""),
    (
        "gx-appindicator",
        "AppIndicator Support",
        "appindicatorsupport@rgcjonas.gmail.com",
        False,
        "gnome-shell-extension-appindicator",
    ),
    (
        "gx-gsconnect",
        "GSConnect",
        "gsconnect@andyholmes.github.io",
        False,
        "gnome-shell-extension-gsconnect",
    ),
):
    _register(_extension_item(_ext_id, _ext_title, _ext_uuid, active_default=_ext_active, rpm=_ext_rpm))

# ------------------------------------------------------------------ accessibilité

_register(_item("acc-orca", "Orca (lecteur d'écran)", "file:orca", (_dnf("orca"),)))
_register(_item("acc-kmag", "KMagnifier (loupe)", "file:kmag", (_dnf("kmag"),)))
_register(_item("acc-mousetweaks", "Mousetweaks", "input-mouse-symbolic", (_dnf("mousetweaks"),)))
_register(_item("acc-brltty", "BRLTTY (plage braille)", "preferences-desktop-accessibility-symbolic", (_dnf("brltty"),)))
_register(_item("acc-espeak", "eSpeak NG (synthèse vocale)", "audio-x-generic-symbolic", (_dnf("espeak-ng"),)))

# ------------------------------------------------------------------ périphériques et matériel

PRINTERS_SCRIPT = r"""
set -e
dnf install -y cups hplip sane-airscan simple-scan system-config-printer
systemctl enable --now cups
"""
_register(_item("hw-printers", "Pilotes d'imprimante et scanner", "dash:cups", (Step(shell=PRINTERS_SCRIPT, root=True),)))
_register(_item("hw-blueman", "Blueman", "dash:bluetooth", (_dnf("blueman"),)))
_register(_item("hw-solaar", "Solaar (Logitech)", "dash:solaar", (_dnf("solaar"),)))
_register(_item("hw-piper", "Piper (souris)", "file:piper", (_dnf("piper"),)))
_register(_item("hw-keyd", "keyd (clavier)", "input-keyboard-symbolic", (_dnf("keyd"),)))

# ------------------------------------------------------------------ sécurité et confidentialité

# ClamUI n'embarque pas le moteur : ClamAV et freshclam sont installés sur l'hôte.
CLAMAV_SCRIPT = r"""
set -e
dnf install -y --skip-unavailable clamav clamav-freshclam clamd
freshclam || true
systemctl enable --now clamav-freshclam 2>/dev/null || true
if [ -f /etc/clamd.d/scan.conf ]; then
    sed -i 's/^#LocalSocket /LocalSocket /' /etc/clamd.d/scan.conf
fi
systemctl enable --now clamd@scan 2>/dev/null || true
"""
_register(_item("sec-clamtk", "ClamTk", "file:clamtk", (_dnf("clamtk"),)))
_register(
    _item(
        "sec-clamui",
        "ClamUI",
        "flathub:io.github.linx_systems.ClamUI",
        (Step(shell=CLAMAV_SCRIPT, root=True), _flatpak("io.github.linx_systems.ClamUI")),
        flathub="io.github.linx_systems.ClamUI",
    )
)

# ------------------------------------------------------------------ sauvegarde et synchronisation

_register(
    _item(
        "bak-timeshift",
        "Timeshift",
        "file:timeshift",
        (_dnf("timeshift"),),
        badge_key="badge.needs_terra",
    )
)
_register(_item("bak-rclone", "rclone", "dash:rclone", (_dnf("rclone"),)))

# ------------------------------------------------------------------ entretien et mises à jour

DNF_AUTOMATIC_SCRIPT = r"""
set -e
dnf install -y dnf-automatic
systemctl enable --now dnf-automatic.timer
"""
FLATPAK_AUTO_SCRIPT = r"""
set -e
cat > /etc/systemd/system/flatpak-update.service <<'EOF'
[Unit]
Description=Mise à jour automatique des applications Flatpak

[Service]
Type=oneshot
ExecStart=/usr/bin/flatpak update -y --noninteractive --system
EOF
cat > /etc/systemd/system/flatpak-update.timer <<'EOF'
[Unit]
Description=Mise à jour Flatpak quotidienne

[Timer]
OnCalendar=daily
Persistent=true

[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl enable --now flatpak-update.timer
"""
TRIM_SCRIPT = "systemctl enable --now fstrim.timer"
_register(_item("mnt-dnfauto", "Mises à jour automatiques DNF", "software-update-available-symbolic", (Step(shell=DNF_AUTOMATIC_SCRIPT, root=True),)))
_register(_item("mnt-flatpak", "Mises à jour automatiques Flatpak", "dash:flatpak", (Step(shell=FLATPAK_AUTO_SCRIPT, root=True),)))
_register(_item("mnt-trim", "TRIM SSD", "drive-harddisk-symbolic", (Step(shell=TRIM_SCRIPT, root=True),)))


def get(item_id: str) -> Item | None:
    return ITEMS.get(item_id)


def items_for(item_ids: list[str] | tuple[str, ...]) -> list[Item]:
    return [ITEMS[item_id] for item_id in item_ids if item_id in ITEMS]
