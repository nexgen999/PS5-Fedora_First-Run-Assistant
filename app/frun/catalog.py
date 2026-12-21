"""Catalogue des éléments installables : source unique de vérité.

Chaque page du setup choisit parmi les éléments déclarés ici. Ajouter une
application revient à ajouter un ``Item`` dans ``ITEMS`` puis à l'inscrire dans
la page voulue (voir ``frun/pages``). Changer l'ordre des pages se fait dans
``frun/pages/registry.py`` ou dans la configuration utilisateur.
"""

from __future__ import annotations

from dataclasses import dataclass

from .i18n import T

FLATHUB_URL = "https://flathub.org/repo/flathub.flatpakrepo"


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
    flathub: str = ""

    def display_title(self) -> str:
        return T(self.title_key) if self.title_key else self.title

    def display_desc(self) -> str:
        return T(self.desc_key) if self.desc_key else ""


def _flatpak(app_id: str) -> Step:
    return Step(
        cmd=(
            "flatpak",
            "install",
            "-y",
            "--system",
            "--noninteractive",
            "--or-update",
            "flathub",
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
    flathub: str = "",
) -> Item:
    return Item(
        id=item_id,
        title=title,
        icon=icon,
        steps=steps,
        title_key=title_key,
        desc_key=desc_key or f"item.{item_id}.desc",
        badge_key=badge_key,
        flathub=flathub,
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
        "system-software-install-symbolic",
        (_dnf("flatpak"),),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-flathub",
        "Flathub",
        "folder-download-symbolic",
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
        "repo-terra",
        "Terra",
        "network-server-symbolic",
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

_register(_flatpak_item("browser-opera", "Opera", "com.opera.Opera"))
_register(_flatpak_item("browser-operagx", "Opera GX", "com.opera.opera-gx"))
_register(
    _flatpak_item("browser-firefox", "Firefox", "org.mozilla.firefox", badge_key="badge.recommended")
)
_register(_flatpak_item("browser-brave", "Brave", "com.brave.Browser"))
_register(_flatpak_item("browser-chrome", "Google Chrome", "com.google.Chrome"))
_register(_flatpak_item("browser-chromium", "Chromium", "org.chromium.Chromium"))
_register(_flatpak_item("browser-vivaldi", "Vivaldi", "com.vivaldi.Vivaldi"))

# ------------------------------------------------------------------ bureautique

_register(
    _flatpak_item(
        "office-libreoffice",
        "LibreOffice",
        "org.libreoffice.LibreOffice",
        badge_key="badge.recommended",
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
        "x-office-document-symbolic",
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
    )
)
_register(
    _flatpak_item(
        "office-obsidian",
        "Obsidian",
        "md.obsidian.Obsidian",
    )
)

# ------------------------------------------------------------------ multimédia

_register(
    _flatpak_item(
        "media-mpv",
        "mpv",
        "io.mpv.Mpv",
    )
)
_register(
    _flatpak_item("media-vlc", "VLC", "org.videolan.VLC", badge_key="badge.recommended")
)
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
        badge_key="badge.needs_rpmfusion",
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

_register(_flatpak_item("proton-protonup", "ProtonUp-Qt", "net.davidotek.pupgui2"))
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
        "applications-engineering-symbolic",
        (_dnf("git"),),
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


def get(item_id: str) -> Item | None:
    return ITEMS.get(item_id)


def items_for(item_ids: list[str] | tuple[str, ...]) -> list[Item]:
    return [ITEMS[item_id] for item_id in item_ids if item_id in ITEMS]
